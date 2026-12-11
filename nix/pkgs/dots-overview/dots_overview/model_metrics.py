"""The `models` block of agent-metrics.json: local models, OpenRouter models, the queue, and offload savings.

Read-only, local files and loopback only. Inputs:
  * pi session logs        ~/.pi/agent/sessions/*/*.jsonl  (assistant `usage` per turn; provider tells local from cloud)
  * model-bench results    ~/.local/state/model-bench/runs.jsonl  (`kind: delegate` = real offloaded work, else a bench run)
  * model-bench ledger     ~/.local/state/model-bench/spend.jsonl  (OpenRouter dollars, reserved and settled)
  * matrix [budget]        ~/.config/model-bench/matrix-paid.toml  (the ledger caps; numbers only)
  * Ollama                 http://127.0.0.1:11434/api/ps          (what is loaded now)

NEVER stored: prompt or message text, cwd, file paths, the API key. Model names, counts, tokens and dollars only.
The savings figure prices an offloaded run's tokens at a Claude tier from data/offload_prices.json. It is an estimate.
"""
import json
import os
import re
import subprocess
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import config

VERSION = 1
DATA = Path(__file__).resolve().parent / "data" / "offload_prices.json"
USER_PRICES = config.HOME / ".config" / "dots-overview" / "offload-prices.json"
BENCH_DIR = config.HOME / ".local" / "state" / "model-bench"
PI_DIR = config.HOME / ".pi" / "agent" / "sessions"
BUDGET_PATHS = (config.HOME / ".config" / "model-bench" / "matrix-paid.toml",
                config.HOME / ".config" / "model-bench" / "matrix.toml")
OLLAMA_PS = "http://127.0.0.1:11434/api/ps"

LOCAL_PROVIDERS = {"ollama", "llama-server", "llamacpp", "lmstudio", "local"}
REMOTE_PROVIDERS = {"openrouter"}
LOCAL_RUNTIMES = {"ollama", "llama-server"}
WALL_CAP_SEC = 900          # one model turn is never counted longer than this
SESSION_WINDOW_SEC = 24 * 3600
ACTIVE_CAP_SEC = 3 * 3600   # an open prompt older than this is not "working"
INFLIGHT_MAX_AGE_SEC = 1800

NOTES = [
    "Ollama keeps no persistent token log; local tokens are counted only where pi or model-bench saw them.",
    "Direct `llm` CLI calls keep no log and cannot be counted.",
    "Local runs report tokens only when the runtime did; rows without them add a request but no tokens (sources.runs.untokened).",
    "No workflow run record exists on this machine, so the queue shows sessions, in-flight model-bench runs and herdr agents only.",
    "Ollama exposes no queue length; busy is inferred from in-flight runs and GPU utilisation.",
    "Local runs cost 0 here: electricity and the GPU are not priced.",
    "Savings is an estimate: offloaded tokens priced at the Claude tier shown, minus the actual cost. Bench runs and failed runs are excluded.",
]


# ---------------------------------------------------------------- prices

def _tiers_of(doc):
    out = {}
    for name, t in ((doc or {}).get("tiers") or {}).items():
        p = (t or {}).get("perMTok") or {}
        if all(isinstance(p.get(k), (int, float)) for k in ("in", "out", "cacheRead")):
            out[name] = {"label": t.get("label") or name,
                         "perMTok": {k: float(p[k]) for k in ("in", "out", "cacheRead")}}
    return out


def load_prices(extra=None):
    """-> {tier, label, perMTok, tiers}. A missing or bad override file is ignored."""
    base = json.loads(DATA.read_text())
    tiers = _tiers_of(base)
    tier = base.get("defaultTier") or "sonnet"
    path = Path(extra) if extra else None
    if path and path.is_file():
        try:
            over = json.loads(path.read_text())
            tiers.update(_tiers_of(over))
            if over.get("defaultTier") in tiers:
                tier = over["defaultTier"]
        except (ValueError, OSError, AttributeError):
            pass
    if tier not in tiers:
        tier = "sonnet"
    return {"tier": tier, "label": tiers[tier]["label"], "perMTok": tiers[tier]["perMTok"], "tiers": tiers}


def claude_equiv_usd(ev, per_mtok):
    """What this run's tokens would have cost at the Claude tier. Cached prompt tokens use the cache-read rate."""
    prompt = max(int(ev.get("prompt") or 0), 0)
    cached = min(max(int(ev.get("cached") or 0), 0), prompt)
    out = max(int(ev.get("out") or 0), 0)
    return ((prompt - cached) * per_mtok["in"] + cached * per_mtok["cacheRead"] + out * per_mtok["out"]) / 1e6


# ---------------------------------------------------------------- parsers

def _iso_ts(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00")).timestamp()
    except (ValueError, TypeError):
        return None


def _jsonl(path):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if isinstance(r, dict):
                    yield r
    except OSError:
        return


def _model_name(name):
    """A GGUF path keeps only its file stem: no directory leaves this module."""
    name = str(name or "")
    if name.endswith(".gguf"):
        return Path(name).stem
    return name


def pi_events(root, since_ts):
    """Assistant turns from pi session logs -> (events, info). Local providers are the local lane, openrouter the cloud lane."""
    evs, files, skipped = [], 0, 0
    root = Path(root)
    paths = sorted(root.glob("*/*.jsonl")) if root.is_dir() else []
    for p in paths:
        try:
            if p.stat().st_mtime < since_ts:
                continue
        except OSError:
            continue
        files += 1
        prev = None
        for r in _jsonl(p):
            ts = _iso_ts(r.get("timestamp"))
            m = r.get("message")
            if not isinstance(m, dict) or m.get("role") != "assistant" or not isinstance(m.get("usage"), dict) or ts is None:
                prev = ts if ts is not None else prev
                continue
            provider = str(m.get("provider") or "").lower()
            u = m["usage"]
            lane = "local" if provider in LOCAL_PROVIDERS else "openrouter" if provider in REMOTE_PROVIDERS else None
            wall = min(max(ts - prev, 0.0), WALL_CAP_SEC) if prev is not None else 0.0
            prev = ts
            if lane is None:
                skipped += 1
                continue
            cr = int(u.get("cacheRead") or 0)
            cost = (u.get("cost") or {}).get("total") if isinstance(u.get("cost"), dict) else 0
            evs.append({"src": "pi", "ts": ts, "model": _model_name(m.get("model")), "lane": lane,
                        "prompt": int(u.get("input") or 0) + cr, "cached": cr, "out": int(u.get("output") or 0),
                        "usd": float(cost or 0.0), "wall": wall, "requests": 1, "offloaded": True, "ok": True,
                        "task": p.stem, "gated": False})
    return evs, {"ok": files > 0, "files": files, "skipped": skipped}


def run_events(path):
    """model-bench result rows -> (events, info). `kind: delegate` rows are offloaded work; the rest are bench runs."""
    evs, rows, untokened = [], 0, 0
    for r in _jsonl(path):
        rows += 1
        stack = r.get("stack") or {}
        rt = ((stack.get("runtime") or {}).get("kind") or "").lower()
        lane = "local" if rt in LOCAL_RUNTIMES else "openrouter" if rt == "openrouter" else None
        ts = _iso_ts(r.get("ts"))
        if lane is None or ts is None:
            continue
        mt = r.get("metrics") or {}
        status = (r.get("outcome") or {}).get("status")
        if "prompt_tokens" not in mt and "generated_tokens" not in mt and status not in ("refused", "infra_error"):
            untokened += 1
        delegate = r.get("kind") == "delegate"
        evs.append({"src": "delegate" if delegate else "bench", "ts": ts, "model": _model_name(stack.get("model_name")),
                    "lane": lane, "prompt": int(mt.get("prompt_tokens") or 0), "cached": int(mt.get("cached_tokens") or 0),
                    "out": int(mt.get("generated_tokens") or 0), "usd": float(mt.get("cost_usd") or 0.0),
                    "wall": float(mt.get("wall_s") or 0.0), "requests": int(mt.get("requests") or mt.get("turns") or 1),
                    "offloaded": delegate, "ok": status == "pass", "task": r.get("run_id") or "",
                    "gated": bool((r.get("outcome") or {}).get("gates"))})
        if delegate and status != "pass":      # the seed of a bench case: ids and hashes, never the prompt
            o = r.get("outcome") or {}
            evs[-1]["cand"] = {"run": r.get("run_id"), "repo": r.get("repo"), "base": r.get("base"),
                               "promptSha256": r.get("prompt_sha256"), "cell": stack.get("cell"), "routed": r.get("routed"),
                               "status": status, "reason": str(o.get("reason") or "")[:300],
                               "gateArgv": [g.get("argv") for g in (o.get("gates") or []) if isinstance(g, dict)]}
    return evs, {"ok": rows > 0, "rows": rows, "untokened": untokened}


def spend_requests(path):
    """The OpenRouter ledger -> ({req: {model, ts, settled, reserved, week, session, free}}, info)."""
    reqs, halted, seen = {}, False, False
    for r in _jsonl(path):
        seen = True
        t = r.get("t")
        if t == "reserve" and r.get("req"):
            reqs[r["req"]] = {"model": r.get("model") or "?", "ts": float(r.get("ts") or 0), "settled": None,
                              "reserved": float(r.get("usd") or 0.0), "week": r.get("week"),
                              "session": r.get("session"), "free": bool(r.get("free"))}
        elif t == "settle" and r.get("req") in reqs:
            reqs[r["req"]]["settled"] = float(r.get("usd") or 0.0)
        elif t == "halt":
            halted = True
        elif t == "clear":
            halted = False
    open_ = [x for x in reqs.values() if x["settled"] is None]
    return reqs, {"ok": seen, "requests": len(reqs), "open": len(open_),
                  "reservedOpen": round(sum(x["reserved"] for x in open_), 6), "halted": halted}


def read_budget(path):
    """The [budget] caps (numbers only) from the matrix, or None."""
    try:
        text = Path(path).read_text()
    except OSError:
        return None
    sec, out = None, {}
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        h = re.match(r"^\[([^\]]+)\]$", line)
        if h:
            sec = h.group(1)
            continue
        kv = re.match(r"^(total_usd|session_usd|week_usd)\s*=\s*([0-9.]+)$", line)
        if sec == "budget" and kv:
            out[kv.group(1)] = float(kv.group(2))
    if "total_usd" not in out:
        return None
    return {"totalUsd": out["total_usd"], "sessionUsd": out.get("session_usd"), "weekUsd": out.get("week_usd")}


def parse_ollama_ps(raw):
    try:
        doc = json.loads(raw)
        models = doc["models"]
    except (ValueError, TypeError, KeyError):
        return {"reachable": False, "loaded": []}
    loaded = [{"model": m.get("name") or m.get("model") or "?", "vramMib": int(m.get("size_vram") or 0) // 1048576,
               "expiresTs": _iso_ts(m.get("expires_at"))} for m in models if isinstance(m, dict)]
    return {"reachable": True, "loaded": loaded}


def fetch_ollama(timeout=2):
    try:
        with urllib.request.urlopen(OLLAMA_PS, timeout=timeout) as r:      # loopback only
            return r.read().decode("utf-8", "replace")
    except (OSError, ValueError):
        return ""


def fetch_gpu(timeout=2):
    try:
        cp = subprocess.run(["nvidia-smi", "--query-gpu=utilization.gpu", "--format=csv,noheader,nounits"],
                            capture_output=True, text=True, timeout=timeout)
        return int(cp.stdout.split()[0])
    except (OSError, subprocess.SubprocessError, ValueError, IndexError):
        return None


def fetch_herdr(timeout=3):
    try:
        cp = subprocess.run(["herdr", "agent", "list"], capture_output=True, text=True, timeout=timeout)
        return json.loads(cp.stdout)["result"]["agents"]
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
        return None


# ---------------------------------------------------------------- queue

def herdr_by_kind(agents):
    out = defaultdict(lambda: defaultdict(int))
    for a in agents:
        out[a.get("agent") or "unknown"][a.get("agent_status") or "unknown"] += 1
    return {k: dict(v) for k, v in out.items()}


def claude_sessions(rows, now):
    """Sessions with ledger activity in the last day that have not ended -> [{agent, state, sinceTs}]."""
    last, names = {}, {}
    for r in sorted(rows, key=lambda r: r["ts"]):
        last[r["sess"]] = r
        if r.get("agent"):
            names[r["sess"]] = r["agent"]
    out = []
    for s, r in last.items():
        ts = r["ts"]
        if r.get("action") == "end" or now - ts > SESSION_WINDOW_SEC:
            continue
        working = r.get("action") == "prompt" and now - ts < ACTIVE_CAP_SEC
        out.append({"agent": names.get(s) or s[:8], "state": "working" if working else "idle", "sinceTs": int(ts)})
    return sorted(out, key=lambda x: (x["state"] != "working", -x["sinceTs"]))


def inflight_runs(runs_dir, done_ids, now, max_age=INFLIGHT_MAX_AGE_SEC):
    """model-bench run dirs touched recently that have no result row yet."""
    out = []
    runs_dir = Path(runs_dir)
    if not runs_dir.is_dir():
        return out
    for d in runs_dir.iterdir():
        if d.name in done_ids or d.name.startswith("replay-"):
            continue
        try:
            age = now - d.stat().st_mtime
            if not d.is_dir() or age > max_age:
                continue
            b = json.loads((d / "budget.json").read_text())
        except (OSError, ValueError):
            continue
        parts = str(b.get("cell") or "").split("/")
        rt = parts[-2] if len(parts) >= 2 else ""
        out.append({"kind": "delegate" if str(b.get("task") or "").startswith("delegate-") else "bench",
                    "lane": "local" if rt in LOCAL_RUNTIMES else "openrouter" if rt == "openrouter" else "unknown",
                    "model": parts[0], "ageSec": int(age)})
    return sorted(out, key=lambda x: x["ageSec"])


# ---------------------------------------------------------------- aggregation

def _slice(model_events, extra=None):
    s = {"requests": 0, "prompt": 0, "cached": 0, "out": 0, "wallSec": 0.0}
    for e in model_events:
        s["requests"] += e["requests"]
        s["prompt"] += e["prompt"]
        s["cached"] += e["cached"]
        s["out"] += e["out"]
        s["wallSec"] += e["wall"]
    s["wallSec"] = round(s["wallSec"], 1)
    return s


def _week_label(now):
    y, w, _ = datetime.fromtimestamp(now, timezone.utc).isocalendar()
    return f"{y}-W{w:02d}"


def savings_tally(evs, per_mtok):
    """Claude-equivalent cost of these offloaded events minus what they actually cost. An estimate."""
    claude_usd = sum(claude_equiv_usd(e, per_mtok) for e in evs)
    actual = sum(e["usd"] for e in evs)
    return {"runs": len(evs), "promptTokens": sum(e["prompt"] for e in evs), "outTokens": sum(e["out"] for e in evs),
            "claudeTokenEquiv": sum(e["prompt"] + e["out"] for e in evs),
            "claudeUsd": round(claude_usd, 6), "actualUsd": round(actual, 6), "savedUsd": round(claude_usd - actual, 6)}


def countable(events):
    """Offloaded runs that finished OK and moved tokens: the only ones that count as savings."""
    return [e for e in events if e["offloaded"] and e["ok"] and (e["prompt"] or e["out"])]


def all_events(bench_dir=None, pi_dir=None):
    """Every usage event from pi sessions and model-bench results -> (events, infos). One reader per source."""
    bench = Path(bench_dir or BENCH_DIR)
    pe, pinfo = pi_events(pi_dir or PI_DIR, 0)
    re_, rinfo = run_events(bench / "runs.jsonl")
    return pe + re_, {"pi": pinfo, "runs": rinfo}


def build(events, spend, budget, queue, daymap, now, prices, claude=None):
    today = daymap(now)
    today_d = datetime.strptime(today, "%Y-%m-%d").date()
    week_first = (today_d - timedelta(days=6)).isoformat()
    reqs, spend_info = spend

    def spans(ts):
        d = daymap(ts)
        return [n for n, ok in (("today", d == today), ("week", week_first <= d <= today), ("all", True)) if ok]

    def bucket(evs):
        """{today, week, all} -> events in each."""
        b = {"today": [], "week": [], "all": []}
        for e in evs:
            for n in spans(e["ts"]):
                b[n].append(e)
        return b

    def lane_block(lane):
        by_model = defaultdict(list)
        for e in events:
            if e["lane"] == lane:
                by_model[e["model"]].append(e)
        ledger = defaultdict(list)
        if lane == "openrouter":
            for r in reqs.values():
                ledger[r["model"]].append(r)
            for m in ledger:
                by_model.setdefault(m, [])
        rows = []
        for m, evs in by_model.items():
            row = {"key": m}
            b = bucket(evs)
            lb = {"today": [], "week": [], "all": []}
            for r in ledger.get(m, []):
                for n in spans(r["ts"]):
                    lb[n].append(r)
            for n in ("today", "week", "all"):
                s = _slice(b[n])
                if lane == "openrouter":
                    s["requests"] = len(lb[n]) + sum(e["requests"] for e in b[n] if e["src"] == "pi")
                    s["usd"] = round(sum(r["settled"] or 0.0 for r in lb[n]) + sum(e["usd"] for e in b[n] if e["src"] == "pi"), 6)
                    s["usdReserved"] = round(sum(r["reserved"] for r in lb[n] if r["settled"] is None), 6)
                row[n] = s
            if lane == "openrouter":
                row["free"] = bool(ledger.get(m)) and all(r["free"] for r in ledger[m])
            rows.append(row)
        rows.sort(key=lambda r: (-(r["all"]["prompt"] + r["all"]["out"]), -r["all"]["requests"], r["key"]))
        tot = {}
        lane_evs = [e for e in events if e["lane"] == lane]
        tb = bucket(lane_evs)
        for n in ("today", "week", "all"):
            t = _slice(tb[n])
            if lane == "openrouter":
                t["requests"] = sum(r[n]["requests"] for r in rows)
                t["usd"] = round(sum(r[n]["usd"] for r in rows), 6)
            tot[n] = t
        return {"byModel": rows, "totals": tot}

    local = lane_block("local")
    orr = lane_block("openrouter")

    # budget / headroom (the ledger is the truth for OpenRouter dollars)
    wk = _week_label(now)
    sess = max(reqs.values(), key=lambda r: r["ts"])["session"] if reqs else None
    settled = lambda f: round(sum((r["settled"] or 0.0) for r in reqs.values() if f(r)), 6)
    b = {"caps": budget, "settledTotal": settled(lambda r: True), "settledWeek": settled(lambda r: r["week"] == wk),
         "settledSession": settled(lambda r: sess is not None and r["session"] == sess),
         "reserved": spend_info["reservedOpen"], "openRequests": spend_info["open"], "halted": spend_info["halted"],
         "week": wk, "headroom": None}
    if budget:
        res = spend_info["reservedOpen"]
        h = {"total": round(budget["totalUsd"] - b["settledTotal"] - res, 6)}
        h["week"] = round(budget["weekUsd"] - b["settledWeek"] - res, 6) if budget.get("weekUsd") is not None else None
        h["session"] = round(budget["sessionUsd"] - b["settledSession"] - res, 6) if budget.get("sessionUsd") is not None else None
        b["headroom"] = h
    orr["budget"] = b

    # savings
    per = prices["perMTok"]
    off = countable(events)
    excluded = {"benchEvents": sum(1 for e in events if not e["offloaded"]),
                "failedRuns": sum(1 for e in events if e["offloaded"] and not e["ok"])}

    tally = lambda evs: savings_tally(evs, per)

    ob = bucket(off)
    savings = {"isEstimate": True, "tier": prices["tier"], "tierLabel": prices["label"], "perMTok": per,
               "today": tally(ob["today"]), "week": tally(ob["week"]), "all": tally(ob["all"]),
               "byLane": {ln: tally([e for e in off if e["lane"] == ln]) for ln in ("local", "openrouter")},
               "excluded": excluded}

    # lanes: where the work went, fresh tokens (cache reads left out so Claude and the rest compare)
    lanes = {}
    for n in ("today", "week"):
        c = (claude or {}).get(n) or {}
        row = {"claude": {"tokens": int(c.get("in") or 0) + int(c.get("out") or 0), "usd": c.get("costUsd")}}
        for ln in ("local", "openrouter"):
            evs = [e for e in ob[n] if e["lane"] == ln]
            row[ln] = {"tokens": sum(e["prompt"] - min(e["cached"], e["prompt"]) + e["out"] for e in evs),
                       "usd": round(sum(e["usd"] for e in evs), 6)}
        lanes[n] = row

    return {"v": VERSION, "ts": int(now), "today": today, "isEstimate": True,
            "local": local, "openrouter": orr, "savings": savings, "lanes": lanes, "queue": queue}


# ---------------------------------------------------------------- entry points

def collect(now, am_doc, bench_dir=None, pi_dir=None, budget_path=None, ledger=(), daymap=None, ollama_raw=None,
            herdr_agents=None, gpu=None, prices_path=None):
    """Read every source and build the block. A missing source degrades to an empty one, flagged in `sources`."""
    from . import agent_metrics as am
    bench = Path(bench_dir or BENCH_DIR)
    daymap = daymap or am.DayMap()
    evs, infos = all_events(bench, pi_dir)
    pinfo, rinfo = infos["pi"], infos["runs"]
    spend = spend_requests(bench / "spend.jsonl")
    budget = None
    for p in ([Path(budget_path)] if budget_path else BUDGET_PATHS):
        budget = read_budget(p)
        if budget:
            break
    ollama = parse_ollama_ps(ollama_raw if ollama_raw is not None else fetch_ollama())
    flight = inflight_runs(bench / "runs", {r.get("run_id") for r in _jsonl(bench / "runs.jsonl")}, now)
    agents = herdr_agents
    queue = {
        "claudeSessions": claude_sessions(list(ledger), now),
        "inflight": flight,
        "herdr": ({"agents": len(agents), "byKind": herdr_by_kind(agents)} if agents is not None else None),
        "ollama": {"reachable": ollama["reachable"], "loaded": ollama["loaded"], "gpuUtilPct": gpu,
                   "localRunsInFlight": sum(1 for f in flight if f["lane"] == "local")},
        "workflows": None,
    }
    periods = (am_doc or {}).get("periods") or {}
    claude = {n: {"in": (periods.get(n) or {}).get("tokens", {}).get("in", 0),
                  "out": (periods.get(n) or {}).get("tokens", {}).get("out", 0),
                  "costUsd": (periods.get(n) or {}).get("costUsd")} for n in ("today", "week")}
    out = build(evs, spend, budget, queue, daymap, now, load_prices(prices_path or (USER_PRICES if USER_PRICES.is_file() else None)), claude)
    out["sources"] = {"pi": pinfo, "runs": rinfo, "spend": spend[1], "budget": {"ok": budget is not None},
                      "ollama": {"ok": ollama["reachable"]}, "herdr": {"ok": agents is not None}}
    out["notes"] = NOTES
    return out


def live_collect(now, am_doc, ledger, daymap):
    """The production call: real sources, real loopback probes."""
    return collect(now, am_doc, ledger=ledger, daymap=daymap, herdr_agents=fetch_herdr(), gpu=fetch_gpu())
