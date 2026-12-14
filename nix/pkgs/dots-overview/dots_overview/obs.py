"""Observability for the offload setup: a daily rollup, a weekly report with flags, a bench-case seed.

`dots-overview obs rollup`   write STATE/obs/YYYY-MM-DD.json for today and any missing recent day
`dots-overview obs report`   KPIs with week-on-week deltas and FLAGS (rules in data/obs_rules.json)
`dots-overview obs candidates`  the failed delegate runs waiting to become bench tasks

Read-only on every source, local only, no network, no paid runs. It reuses the parsers that feed the models block:
Claude usage from agent_metrics (transcript usage fields, counts only), pi sessions and model-bench results from
model_metrics. No prompt or message text is read or written; candidates keep ids and hashes only.

The rollup of a closed day is written once and never rewritten; today's is rewritten on every run.
Estimates are labelled: the savings figure prices offloaded tokens at a Claude tier.
"""
import argparse
import json
import os
import statistics
import time
from datetime import date, datetime, timedelta
from pathlib import Path

from . import agent_metrics as am
from . import atomic, config, limits
from . import jobs as jobsmod
from . import model_metrics as mm

VERSION = 2          # 2: adds `jobs`, `coverage`, a filled `escalations`; load_rollups still reads 1
SETTLE_DAYS = 2      # a day's job outcomes keep arriving for about a day: v2 days are refreshed until then
RULES = Path(__file__).resolve().parent / "data" / "obs_rules.json"
BACKFILL_DAYS = 14
ROUTES = ("claude", "local", "openrouter")


def obs_dir():
    return config.STATE_DIR / "obs"


USER_RULES = config.HOME / ".config" / "dots-overview" / "obs-rules.json"


def load_rules(extra=None):
    """The rules file, with an optional override of its top-level keys (e.g. `claudeWeeklyCapFresh`).

    `claudeWeeklyCapFresh` is a PROXY for Anthropic's own weekly limit, which cannot be read from here. Set it in
    ~/.config/dots-overview/obs-rules.json: {"claudeWeeklyCapFresh": 100000000}. A bad override is ignored.
    `model-bench delegate` reads the newest rollup's claude.weekly_fraction (fresh week to date / this cap)."""
    rules = json.loads(RULES.read_text())
    path = Path(extra) if extra else (USER_RULES if USER_RULES.is_file() else None)
    if path and path.is_file():
        try:
            over = json.loads(path.read_text())
            cap = over.get("claudeWeeklyCapFresh")
            if isinstance(cap, (int, float)) and not isinstance(cap, bool) and cap > 0:
                rules["claudeWeeklyCapFresh"] = int(cap)
            if isinstance(over.get("minSamples"), dict):
                rules["minSamples"].update({k: v for k, v in over["minSamples"].items() if isinstance(v, int)})
        except (ValueError, OSError, AttributeError):
            pass
    return rules


def wilson(passed, n, z=1.96):
    """Wilson score interval for a binomial proportion. Returns (lo, hi) in [0, 1] or None when n == 0."""
    if n == 0:
        return None
    p = passed / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    margin = z / denom * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5
    return (max(0.0, centre - margin), min(1.0, centre + margin))


def _fresh(in_, out, cw):
    return in_ + out + cw


# ---------------------------------------------------------------- rollup

def _route_block(evs):
    """One offload route (local or openrouter) for one day: per task, then per model."""
    tasks = {}
    for e in evs:
        t = tasks.setdefault(e.get("task") or id(e), {"model": e["model"], "wall": 0.0, "gated": False, "ok": True, "usd": 0.0,
                                                         "requests": 0, "prompt": 0, "cached": 0, "out": 0})
        t["wall"] += e["wall"]
        t["usd"] += e["usd"]
        t["requests"] += e["requests"]
        t["prompt"] += e["prompt"]
        t["cached"] += e["cached"]
        t["out"] += e["out"]
        t["gated"] = t["gated"] or bool(e.get("gated"))
        t["ok"] = t["ok"] and bool(e["ok"])

    def agg(ts):
        gated = [t for t in ts if t["gated"]]
        passed = [t for t in gated if t["ok"]]
        fresh = sum(t["prompt"] - min(t["cached"], t["prompt"]) + t["out"] for t in ts)
        return {"tasks": len(ts), "requests": sum(t["requests"] for t in ts),
                "tokens": {"prompt": sum(t["prompt"] for t in ts), "cached": sum(t["cached"] for t in ts),
                           "out": sum(t["out"] for t in ts), "fresh": fresh},
                "usd": round(sum(t["usd"] for t in ts), 6), "gated": len(gated), "passed": len(passed),
                "passRate": (len(passed) / len(gated)) if gated else None,
                "failures": sum(1 for t in ts if not t["ok"]),
                "medianWallSec": round(statistics.median(t["wall"] for t in ts), 1) if ts else None}

    out = agg(list(tasks.values()))
    by = {}
    for t in tasks.values():
        by.setdefault(t["model"], []).append(t)
    out["models"] = sorted(({"key": m, **agg(ts)} for m, ts in by.items()), key=lambda r: (-r["tasks"], r["key"]))
    return out


def rollup_day(day, events, claude_days, prices, daymap, now, rules, cands_added=0, limit=None, jobs=None):
    """The one daily record. `claude_days` is agent_metrics.claude_days(cache).

    `limit` is limits.project(): today's real weekly percentage, which replaces the token-count proxy.
    `jobs` is jobs.build_jobs(): delegated work with its outcomes; the day keeps the jobs that started on it."""
    today = daymap(now)
    dev = [e for e in events if daymap(e["ts"]) == day]
    off = [e for e in dev if e["offloaded"]]
    routes = {ln: _route_block([e for e in off if e["lane"] == ln]) for ln in ("local", "openrouter")}

    cd = claude_days.get(day) or {"models": {}, "sessions": {}}
    tot = [0] * 5
    models = []
    usd = 0.0
    for m, v in cd["models"].items():
        c = am.cost_usd(m, *v[:4])
        usd += c or 0.0
        models.append({"key": m, "turns": v[4], "usd": round(c, 4) if c is not None else None,
                       "tokens": {"in": v[0], "out": v[1], "cacheWrite": v[2], "cacheRead": v[3], "fresh": _fresh(v[0], v[1], v[2])}})
        for i in range(5):
            tot[i] += v[i]
    models.sort(key=lambda r: -r["tokens"]["fresh"])
    claude_fresh = _fresh(tot[0], tot[1], tot[2])
    routes["claude"] = {"tasks": sum(1 for v in cd["sessions"].values() if v[4] > 0), "turns": tot[4], "usd": round(usd, 4),
                        "tokens": {"in": tot[0], "out": tot[1], "cacheWrite": tot[2], "cacheRead": tot[3], "fresh": claude_fresh},
                        "models": models}

    cheap_tasks = routes["local"]["tasks"] + routes["openrouter"]["tasks"]
    all_tasks = cheap_tasks + routes["claude"]["tasks"]
    cheap_fresh = routes["local"]["tokens"]["fresh"] + routes["openrouter"]["tokens"]["fresh"]
    d = date.fromisoformat(day)
    monday = (d - timedelta(days=d.weekday())).isoformat()
    wtd = sum(_fresh(*(sum(v[i] for v in x["models"].values()) for i in range(3)))
              for dd, x in claude_days.items() if monday <= dd <= day)

    bench = [e for e in dev if not e["offloaded"]]
    sav = mm.savings_tally(mm.countable(dev), prices["perMTok"])
    sav.update({"tier": prices["tier"], "isEstimate": True, "isUpperBound": True})
    claude = {"freshTokens": claude_fresh, "weekFreshToDate": wtd, "weekCap": rules["claudeWeeklyCapFresh"],
              "weekly_fraction": round(wtd / rules["claudeWeeklyCapFresh"], 6), "capIsProxy": True,
              "limitSource": "proxy", "limit": None}
    if day == today and isinstance(limit, dict):
        claude.update({"weekly_fraction": round(limit["pct"] / 100, 6), "capIsProxy": False, "limitSource": "limits", "limit": limit})
    min_n = rules["minSamples"].get("rates", 20)
    js = [j for j in (jobs or []) if daymap(j["ts"]) == day]
    jm = jobsmod.metrics(js, min_n)
    coverage = {"instrumentation": VERSION, "outcomes": jm["coverage"], "jobFields": jobsmod.rate(sum(1 for j in js if j["explicit"]), len(js), min_n),
                "limits": claude["limitSource"]}
    return {"v": VERSION, "day": day, "ts": int(now), "final": day < today,
            "settled": day <= (date.fromisoformat(today) - timedelta(days=SETTLE_DAYS)).isoformat(),
            "routes": {k: routes[k] for k in ROUTES},
            "cheapShare": {"tokens": (cheap_fresh / (cheap_fresh + claude_fresh)) if (cheap_fresh + claude_fresh) else None},
            "claude": claude,
            "savings": sav,
            "bench": {"runs": len(bench), "passed": sum(1 for e in bench if e["ok"])},
            "candidates": {"added": cands_added},
            "escalations": jm["escalation"], "jobs": jm, "coverage": coverage}


def _keep_closed(path, day, today):
    """True when a closed day's file stays as written: a v1 file is never upgraded; a v2 file is refreshed until its outcomes settle."""
    if day <= (date.fromisoformat(today) - timedelta(days=SETTLE_DAYS)).isoformat():
        return True
    doc = atomic.read_json(path)
    return not (isinstance(doc, dict) and doc.get("v") == VERSION)


def write_rollups(events, claude_days, prices, daymap, now, rules, outdir, backfill_days=BACKFILL_DAYS, cands_by_day=None, limit=None, jobs=None):
    """Write today's rollup and any missing day in the last `backfill_days` that has data. A closed day is written once, except
    that a v2 day is refreshed for SETTLE_DAYS while its job outcomes arrive."""
    outdir = Path(outdir)
    today = daymap(now)
    t = date.fromisoformat(today)
    have_events = {daymap(e["ts"]) for e in events}
    wrote = []
    for n in range(backfill_days, -1, -1):
        day = (t - timedelta(days=n)).isoformat()
        path = outdir / f"{day}.json"
        if day < today and path.exists() and _keep_closed(path, day, today):
            continue
        if day < today and day not in claude_days and day not in have_events:
            continue
        doc = rollup_day(day, events, claude_days, prices, daymap, now, rules, (cands_by_day or {}).get(day, 0), limit, jobs)
        atomic.write_json(path, doc)
        wrote.append(day)
    return wrote


# ---------------------------------------------------------------- candidates

def read_candidates(path):
    """The seed file, oldest first."""
    rows = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if isinstance(r, dict) and r.get("run"):
                    rows.append(r)
    except OSError:
        pass
    return sorted(rows, key=lambda r: r.get("ts") or 0)


def harvest_candidates(events, path):
    """Append every non-passing delegate run not yet in the file. Returns how many were added. Ids and hashes only."""
    path = Path(path)
    have = {r["run"] for r in read_candidates(path)}
    new = []
    for e in events:
        c = e.get("cand")
        if e.get("src") == "delegate" and not e.get("ok") and c and c.get("run") and c["run"] not in have:
            have.add(c["run"])
            new.append({"v": VERSION, "ts": int(e["ts"]), **c})
    if new:
        path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        with os.fdopen(fd, "a", encoding="utf-8") as fh:
            for r in new:
                fh.write(json.dumps(r, sort_keys=True) + "\n")
    return len(new)


# ---------------------------------------------------------------- report

def _window(rolls, first, last):
    rs = [r for r in rolls if first <= r["day"] <= last]
    cheap = lambda r: r["routes"]["local"]["tasks"] + r["routes"]["openrouter"]["tasks"]
    tasks_cheap = sum(cheap(r) for r in rs)
    tasks_claude = sum(r["routes"]["claude"]["tasks"] for r in rs)
    gated = sum(r["routes"][k]["gated"] for r in rs for k in ("local", "openrouter"))
    passed = sum(r["routes"][k]["passed"] for r in rs for k in ("local", "openrouter"))
    usd = sum(r["routes"][k]["usd"] for r in rs for k in ("local", "openrouter"))
    cf = sum(r["routes"]["claude"]["tokens"]["fresh"] for r in rs)
    ct = sum(r["routes"][k]["tokens"]["fresh"] for r in rs for k in ("local", "openrouter"))
    total = tasks_cheap + tasks_claude
    models = {}
    for r in rs:
        for k in ("local", "openrouter"):
            for m in r["routes"][k].get("models", []):
                x = models.setdefault((k, m["key"]), {"route": k, "key": m["key"], "tasks": 0, "failures": 0, "usd": 0.0, "gated": 0, "passed": 0})
                x["tasks"] += m.get("tasks", 0)
                x["failures"] += m.get("failures", 0)
                x["usd"] += m.get("usd", 0.0) or 0.0
                x["gated"] += m.get("gated", 0)
                x["passed"] += m.get("passed", 0)
    sav = {k: sum(r["savings"].get(k, 0) for r in rs) for k in ("savedUsd", "claudeUsd", "actualUsd", "claudeTokenEquiv", "runs")}
    return {"days": len(rs), "tasks": total, "cheapTasks": tasks_cheap, "claudeTasks": tasks_claude,
            "cheapShareTokens": (ct / (ct + cf)) if (ct + cf) else None,
            "gated": gated, "passed": passed, "passRate": (passed / gated) if gated else None,
            "usd": usd, "costPerTask": (usd / tasks_cheap) if tasks_cheap else None,
            "claudeFresh": cf, "claudeUsd": sum(r["routes"]["claude"]["usd"] for r in rs),
            "savings": sav, "models": sorted(models.values(), key=lambda x: (-x["tasks"], x["key"]))}


def _merge_jobs(rs, min_n):
    """The `jobs` blocks of the v2 days in `rs` added up (counts, then rates recomputed); None when no day has one."""
    ds = [r["jobs"] for r in rs if isinstance(r.get("jobs"), dict)]
    if not ds:
        return None

    def agg(get):
        return jobsmod.rate(sum(get(d)["k"] for d in ds), sum(get(d)["n"] for d in ds), min_n)

    def total(get):
        out = {}
        for d in ds:
            for k, v in get(d).items():
                out[k] = out.get(k, 0) + v
        return out

    kinds = {}
    for d in ds:
        for kind, x in d["byKind"].items():
            y = kinds.setdefault(kind, {})
            for k, v in x.items():
                y[k] = y.get(k, 0) + v
    out = {"days": len(ds), "jobs": sum(d["jobs"] for d in ds), "dispositions": total(lambda d: d["dispositions"]), "byKind": kinds}
    for key in ("coverage", "acceptance", "fpy", "editRate", "discardRate", "retryRate", "escalation"):
        out[key] = agg(lambda d, key=key: d[key])
    out["routing"] = {"attempts": sum(d["routing"]["attempts"] for d in ds), "auto": sum(d["routing"]["auto"] for d in ds),
                      "fallback": agg(lambda d: d["routing"]["fallback"]), "byCode": total(lambda d: d["routing"]["byCode"])}
    return out


def _delta(cur, prev):
    return None if cur is None or prev is None else cur - prev


def build_report(rollups, candidates, rules, now):
    today = datetime.fromtimestamp(now).date()
    iso = lambda n: (today - timedelta(days=n)).isoformat()
    cur, prev = _window(rollups, iso(6), iso(0)), _window(rollups, iso(13), iso(7))
    rep = {"v": VERSION, "day": iso(0), "empty": not rollups, "windows": {"cur": [iso(6), iso(0)], "prev": [iso(13), iso(7)]}}
    keys = ("tasks", "cheapShareTokens", "passRate", "costPerTask", "claudeFresh", "usd")
    rep["kpis"] = {k: {"cur": cur[k], "prev": prev[k], "delta": _delta(cur[k], prev[k])} for k in keys}
    rep["kpis"]["passRate"]["ci"] = wilson(cur["passed"], cur["gated"])
    rep["kpis"]["passRate"]["n"] = cur["gated"]
    rep["kpis"]["passRate"]["passed"] = cur["passed"]
    rep["kpis"]["passRate"]["prevN"] = prev["gated"]
    rep["kpis"]["passRate"]["prevPassed"] = prev["passed"]
    rep["kpis"]["costPerTask"]["n"] = cur["cheapTasks"]
    rep["kpis"]["costPerTask"]["prevN"] = prev["cheapTasks"]
    rep["models"] = cur["models"]
    rep["savings"] = {"week": cur["savings"], "prevWeek": prev["savings"], "all": _window(rollups, "0000-00-00", "9999-99-99")["savings"],
                      "today": next((r["savings"] for r in rollups if r["day"] == iso(0)), None),
                      "isEstimate": True, "isUpperBound": True, "tier": next((r["savings"].get("tier") for r in rollups if r["savings"].get("tier")), None)}
    latest = max((r for r in rollups if r["day"] <= iso(0)), key=lambda r: r["day"], default=None)
    cap = rules["claudeWeeklyCapFresh"]
    elapsed = today.weekday() + 1
    wtd = latest["claude"]["weekFreshToDate"] if latest and latest["day"] == iso(0) else 0
    proj = int(round(wtd / elapsed * 7)) if elapsed else 0
    rep["claude"] = {"weekFreshToDate": wtd, "projectedWeek": proj, "cap": cap, "daysElapsed": elapsed,
                     "weeklyFraction": round(wtd / cap, 6) if cap else 0.0,
                     "limit": (latest["claude"].get("limit") if latest and latest["day"] == iso(0) else None)}
    lim = rep["claude"]["limit"]
    rep["candidates"] = {"count": len(candidates), "oldest": candidates[:5]}
    in_win = lambda lo, hi: [r for r in rollups if lo <= r["day"] <= hi]
    jcur, jprev = _merge_jobs(in_win(iso(6), iso(0)), rules["minSamples"].get("rates", 20)), _merge_jobs(in_win(iso(13), iso(7)), rules["minSamples"].get("rates", 20))
    rep["jobs"] = {"cur": jcur, "prev": jprev}
    rep["escalations"] = jcur["escalation"] if jcur else None
    cov = [r["coverage"] for r in in_win(iso(6), iso(0)) if isinstance(r.get("coverage"), dict)]
    rep["coverage"] = ({"instrumentation": VERSION, "days": len(cov), "outcomes": jcur["coverage"], "limits": cov[-1]["limits"],
                        "jobFields": jobsmod.rate(sum(c["jobFields"]["k"] for c in cov), sum(c["jobFields"]["n"] for c in cov), rules["minSamples"].get("rates", 20))}
                       if cov and jcur else None)

    rep["minSamples"] = rules["minSamples"]
    ms, rs = rules["minSamples"], {r["id"]: r for r in rules["flags"]}
    flags = []

    def flag(rid, **kw):
        r = rs[rid]
        flags.append({"id": rid, "text": r["text"].format(**kw), "action": r["action"].format(**kw)})

    if "pass_rate_down" in rs and cur["gated"] >= ms["passRate"] and prev["gated"] >= ms["passRate"]:
        d = (cur["passRate"] - prev["passRate"]) * 100
        if -d > rs["pass_rate_down"]["threshold"]:
            flag("pass_rate_down", delta=-d, prev=prev["passRate"] * 100, cur=cur["passRate"] * 100)
    if cur["cheapTasks"] >= ms["costPerTask"] and prev["cheapTasks"] >= ms["costPerTask"] and prev["costPerTask"]:
        up = (cur["costPerTask"] - prev["costPerTask"]) / prev["costPerTask"]
        if up > rs["cost_per_task_up"]["threshold"]:
            flag("cost_per_task_up", delta=up, prev=prev["costPerTask"], cur=cur["costPerTask"])
    cs, ps = cur["cheapShareTokens"], prev["cheapShareTokens"]
    if cs is not None and ps is not None and cur["cheapTasks"] >= ms["cheapShare"] and cs <= ps and cs < rs["cheap_share_flat"]["ceiling"]:
        flag("cheap_share_flat", prev=ps * 100, cur=cs * 100)
    if lim:
        resets = datetime.fromtimestamp(lim["resetsAt"]).strftime("%a %H:%M")
        if "claude_limit_level" in rs and lim["pct"] >= min(rs["claude_limit_level"]["levels"]):
            level = max(v for v in rs["claude_limit_level"]["levels"] if lim["pct"] >= v)
            flag("claude_limit_level", pct=lim["pct"], level=level, resets=resets)
        if "claude_limit_pace" in rs and lim["projectedAtReset"] >= 100 and lim["pct"] < 95:
            flag("claude_limit_pace", proj=lim["projectedAtReset"], resets=resets)
    elif elapsed >= ms["capDays"] and proj > cap:
        flag("claude_cap_pace", wtd=wtd, proj=proj, cap=cap)
    if jcur:
        fb = jcur["routing"]["fallback"]
        if "gpu_fallback" in rs and fb["n"] >= ms.get("fallback", 10) and fb["rate"] > rs["gpu_fallback"]["threshold"]:
            flag("gpu_fallback", k=fb["k"], n=fb["n"], pct=fb["rate"] * 100, limit=rs["gpu_fallback"]["threshold"] * 100,
                 gpu=jcur["routing"]["byCode"].get("gpu_held", 0))
        cv = jcur["coverage"]
        if "coverage_low" in rs and cv["n"] >= rs["coverage_low"].get("minN", 5) and cv["rate"] < rs["coverage_low"]["threshold"]:
            flag("coverage_low", k=cv["k"], n=cv["n"], pct=cv["rate"] * 100)
    for m in cur["models"]:
        if m["failures"] >= rs["model_failures"]["threshold"]:
            flag("model_failures", model=m["key"], n=m["failures"])
    if candidates:
        flag("candidates_waiting", n=len(candidates))
    rep["flags"] = flags
    return rep


def _pct(x):
    return "  missing" if x is None else f"{x * 100:4.0f}%"


def _arrow(d, pct=False, money=False):
    if d is None:
        return ""
    if pct:
        return f"{d * 100:+.0f}pt"
    if money:
        return f"{d:+.4f}"
    return f"{d:+,.0f}"


def _rate_cell(r):
    if not r or r["n"] == 0:
        return "missing"
    if not r["enough"]:
        return f"too few ({r['k']}/{r['n']})"
    lo, hi = r["ci"]
    return f"{r['rate'] * 100:.0f}% ({r['k']}/{r['n']}), {lo * 100:.0f}-{hi * 100:.0f}%"


def _render_jobs(j):
    """The delegated-work block of the report; honest about missing data (a rate with too few jobs says so)."""
    L = ["", "JOBS this week (delegated work)"]
    if not j:
        L.append("  no v2 rollup day yet: needs model-bench with job fields")
        return L
    d = j["dispositions"]
    L.append(f"  {j['jobs']} jobs: {d.get('applied', 0)} applied, {d.get('edited', 0)} edited, {d.get('discarded', 0)} discarded,")
    L.append(f"  {d.get('unknown', 0)} unknown, {d.get('open', 0)} open, {d.get('no_diff', 0)} no diff")
    for label, key in (("first-pass yield", "fpy"), ("acceptance", "acceptance"), ("edit rate", "editRate"), ("discard rate", "discardRate"),
                       ("retry rate", "retryRate"), ("escalation", "escalation"), ("outcome coverage", "coverage")):
        L.append(f"  {label:17s}{_rate_cell(j[key])}")
    r = j["routing"]
    L.append(f"  cloud fallback   {_rate_cell(r['fallback'])} auto-routed")
    if r["byCode"]:
        L.append("  route causes     " + ", ".join(f"{k} {v}" for k, v in sorted(r["byCode"].items(), key=lambda kv: -kv[1])))
    return L


def render(rep, week=False):
    L = []
    if rep["empty"]:
        return "obs report\nno rollups yet. run: dots-overview obs rollup\n"
    k = rep["kpis"]
    w = rep["windows"]["cur"]
    sv = rep["savings"]
    ms = rep["minSamples"]
    L.append(f"obs report {rep['day']}   week {w[0]} .. {w[1]}")
    L.append("-" * 60)
    s = sv["week"]
    L.append(f"SAVINGS this week  <= ${s['savedUsd']:.2f}  (upper bound, {sv['tier']} prices)")
    L.append(f"  spec, review and redo costs are not subtracted yet")
    L.append(f"  Claude would cost ${s['claudeUsd']:.2f}, actual ${s['actualUsd']:.2f}")
    L.append(f"  {s['claudeTokenEquiv']:,} tokens kept off Claude over {s['runs']} runs")
    if sv["today"]:
        L.append(f"  today ${sv['today']['savedUsd']:.2f}   all time ${sv['all']['savedUsd']:.2f}")
    L.append("")
    L.append("KPI                   this wk   prev wk   change")

    def _fmt9(x):
        return "  missing" if x is None else f"{x:9,.0f}"

    def _pct9(x):
        return "  missing" if x is None else f"{x * 100:4.0f}%".rjust(9)

    # tasks
    L.append(f"{'tasks':21s}{_fmt9(k['tasks']['cur'])} {_fmt9(k['tasks']['prev'])}   {_arrow(k['tasks']['delta'])}")

    # cheap share (tokens)
    L.append(f"{'cheap share (tokens)':21s}{_pct9(k['cheapShareTokens']['cur'])} {_pct9(k['cheapShareTokens']['prev'])}   {_arrow(k['cheapShareTokens']['delta'], pct=True)}")

    # gated pass rate
    pr = k["passRate"]
    cur_n, cur_passed = pr["n"], pr["passed"]
    prev_n, prev_passed = pr["prevN"], pr["prevPassed"]

    def _pr_cell(n, passed):
        if n is None or n == 0:
            return "  missing"
        if n < ms["passRate"]:
            return f"too few ({passed}/{n})"
        rate = passed / n
        return f"{rate * 100:4.0f}%"

    cur_pr_str = _pr_cell(cur_n, cur_passed)
    prev_pr_str = _pr_cell(prev_n, prev_passed)
    ci_str = ""
    if pr["ci"] is not None and cur_n is not None and cur_n >= ms["passRate"]:
        lo, hi = pr["ci"]
        ci_str = f" ({int(lo * 100)}-{int(hi * 100)}%)"
    L.append(f"{'gated pass rate':21s}{cur_pr_str} {prev_pr_str}   {_arrow(pr['delta'], pct=True)}{ci_str}")

    # cost per cheap task $
    cpt = k["costPerTask"]

    def _cpt_cell(val, n):
        if val is None:
            return "  missing"
        if n is not None and n < ms["costPerTask"]:
            return f"too few ({n})"
        return f"{val:9.4f}"

    L.append(f"{'cost per cheap task $':21s}{_cpt_cell(cpt['cur'], cpt['n'])} {_cpt_cell(cpt['prev'], cpt['prevN'])}   {_arrow(cpt['delta'], money=True)}")

    # Claude fresh tokens
    L.append(f"{'Claude fresh tokens':21s}{_fmt9(k['claudeFresh']['cur'])} {_fmt9(k['claudeFresh']['prev'])}   {_arrow(k['claudeFresh']['delta'])}")

    c = rep["claude"]
    L.append("")
    lim = c.get("limit")
    if lim:
        L.append(f"Claude week: {lim['pct']:.0f}% of the weekly limit (real), resets "
                 f"{datetime.fromtimestamp(lim['resetsAt']).strftime('%a %H:%M')}")
        L.append(f"  on course for {lim['projectedAtReset']:.0f}% at reset")
    else:
        L.append(f"Claude week: {c['weekFreshToDate']:,} fresh so far (proxy)")
        L.append(f"  on course for {c['projectedWeek']:,} of {c['cap']:,}")
    if week and rep["models"]:
        L.append("")
        L.append("MODELS this week     tasks fail   $")
        for m in rep["models"][:12]:
            L.append(f"  {m['key'][:24]:24s}{m['tasks']:4d}{m['failures']:5d}  {m['usd']:.4f}")
    L.extend(_render_jobs(rep.get("jobs", {}).get("cur")))
    L.append("")
    L.append(f"FLAGS ({len(rep['flags'])})")
    if not rep["flags"]:
        L.append("  none")
    for f in rep["flags"]:
        L.append(f"  ! {f['text']}")
        L.append(f"    next: {f['action']}")
    cd = rep["candidates"]
    L.append("")
    L.append(f"CANDIDATES waiting: {cd['count']}")
    for r in cd["oldest"]:
        day = datetime.fromtimestamp(r.get("ts") or 0).strftime("%Y-%m-%d")
        L.append(f"  {str(r['run'])[:22]} {day} {r.get('status', '?')} {r.get('cell', '')}")
    return "\n".join(textwrap_lines(L)) + "\n"


def textwrap_lines(lines, width=78):
    import textwrap
    out = []
    for l in lines:
        if len(l) <= width:
            out.append(l)
        else:
            ind = len(l) - len(l.lstrip())
            out.extend(textwrap.wrap(l, width, subsequent_indent=" " * (ind + 2)) or [""])
    return out


def load_rollups(outdir, days=BACKFILL_DAYS * 2):
    out = []
    for p in sorted(Path(outdir).glob("????-??-??.json"))[-days:]:
        d = atomic.read_json(p)
        if isinstance(d, dict) and d.get("v") in (1, VERSION):
            out.append(d)
    return out


# ---------------------------------------------------------------- entry points

def _gather(now):
    cache, daymap = am.refresh(now)
    evs, infos = mm.all_events()
    return (evs, infos), am.claude_days(cache), daymap


def _job_list(now):
    bench = mm.BENCH_DIR
    return jobsmod.build_jobs(jobsmod.read_jsonl(bench / "runs.jsonl"), jobsmod.read_jsonl(bench / "delegate-outcomes.jsonl"), now)


def main(argv=None, now=None, events=None, claude=None, outdir=None, daymap=None, limit_rows=None, job_list=None):
    """`events`, `claude`, `outdir`, `daymap`, `limit_rows`, `job_list` let tests inject sources; production reads the real ones."""
    ap = argparse.ArgumentParser(prog="dots-overview obs")
    sub = ap.add_subparsers(dest="what", required=True)
    sub.add_parser("rollup", help="write today's rollup and any missing recent day")
    r = sub.add_parser("report", help="KPIs, week-on-week deltas and flags")
    r.add_argument("--week", action="store_true", help="add the per-model table")
    r.add_argument("--write", action="store_true", help="write report-latest.md instead of printing")
    sub.add_parser("candidates", help="failed delegate runs waiting to become bench tasks")
    a = ap.parse_args(argv)
    now = int(now or time.time())
    outdir = Path(outdir or obs_dir())
    if events is None:
        events, claude, daymap = _gather(now)
        job_list = _job_list(now) if job_list is None else job_list
    else:
        daymap = daymap or am.DayMap()
    evs = events[0]
    rules = load_rules()
    added = harvest_candidates(evs, outdir / "candidates.jsonl")
    if a.what == "rollup" or a.what == "report":
        by_day = {}
        for c in read_candidates(outdir / "candidates.jsonl"):
            by_day[daymap(c.get("ts") or 0)] = by_day.get(daymap(c.get("ts") or 0), 0) + 1
        rows = limits.read_rows(limits.PATH) if limit_rows is None else limit_rows
        wrote = write_rollups(evs, claude or {}, mm.load_prices(), daymap, now, rules, outdir, cands_by_day=by_day,
                              limit=limits.project(rows, now), jobs=job_list)
        if a.what == "rollup":
            print(f"obs rollup: wrote {len(wrote)} day(s) {', '.join(wrote)}; candidates +{added}")
            return 0
    if a.what == "candidates":
        for c in read_candidates(outdir / "candidates.jsonl"):
            print(c["run"], datetime.fromtimestamp(c.get("ts") or 0).strftime("%Y-%m-%d"), c.get("status"), c.get("cell"), c.get("reason", "")[:60])
        return 0
    rep = build_report(load_rollups(outdir), read_candidates(outdir / "candidates.jsonl"), rules, now)
    txt = render(rep, week=a.week)
    if a.write:
        outdir.mkdir(parents=True, exist_ok=True)
        path = outdir / "report-latest.md"
        path.write_text(txt)
        os.chmod(path, 0o600)
        atomic.write_json(outdir / "report-latest.json", rep)       # the Control Centre's Offload card reads this
        print(f"obs report: wrote {path}")
    else:
        print(txt, end="")
    return 0
