"""Per-job outcomes of delegated work: the join of model-bench's run rows and its outcome log.

A job is one `model-bench delegate` call: one run row, or two when a failed local attempt was retried on the cloud.
`build_jobs` folds the rows into jobs, `metrics` turns jobs into the rates the observability rollup carries
(first-pass yield, acceptance, edit and discard rate, retries, escalation, routing fallback, outcome coverage).
Read-only, ids and counts only: no prompt, diff or path is ever read.
"""
import json
from datetime import datetime, timezone

AGE_SEC = 24 * 3600
FALLBACK_CODES = ("gpu_held", "load_avg", "ram", "disk", "ollama_down", "sandbox")


def read_jsonl(path):
    """Rows of a JSONL file; a missing file is [], a bad line or a non-object is skipped."""
    rows = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if isinstance(r, dict):
                    rows.append(r)
    except OSError:
        pass
    return rows


def legacy_code(reason):
    """The route-reason code for a run row written before `route_reason_code` existed (same mapping as model-bench)."""
    s = reason if isinstance(reason, str) else ""
    if s.startswith("chosen"):
        return "chosen"
    if s.startswith("the local preflight passes"):
        return "local_ok"
    if s.startswith("local attempt"):
        return "local_failed"
    if s.startswith("no local cell"):
        return "no_local_cell"
    if "foreign GPU process" in s or "already serving another model" in s:
        return "gpu_held"
    if "load average" in s:
        return "load_avg"
    if "not enough RAM" in s:
        return "ram"
    if "model disk" in s:
        return "disk"
    if "ollama is not answering" in s or "/api/ps is unreadable" in s:
        return "ollama_down"
    if "sandbox unusable" in s:
        return "sandbox"
    return "other"


def _ts(s):
    try:
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()
    except (TypeError, ValueError):
        return None


def build_jobs(run_rows, outcome_rows, now):
    """One dict per job, oldest first. Old rows (no job_id) group through `retry_of`; unparsable timestamps are dropped."""
    groups = {}
    for r in run_rows:
        if r.get("kind") != "delegate" or not r.get("run_id"):
            continue
        ts = _ts(r.get("ts"))
        if ts is None:
            continue
        groups.setdefault(r.get("job_id") or r.get("retry_of") or r["run_id"], []).append((ts, r))
    by_run = {}
    for o in outcome_rows:
        for key in (o.get("run_id"), o.get("job_id")):
            if key and (key not in by_run or (o.get("ts") or 0) >= (by_run[key].get("ts") or 0)):
                by_run[key] = o
    jobs = []
    for jid, rows in groups.items():
        rows.sort(key=lambda t: (t[0], t[1]["run_id"]))
        rs = [r for _, r in rows]
        first, last = rs[0], rs[-1]
        cands = [o for o in [by_run.get(jid)] + [by_run.get(r["run_id"]) for r in rs] if o]
        out = max(cands, key=lambda o: o.get("ts") or 0) if cands else None
        has_diff = any((r.get("outcome") or {}).get("status") == "pass" and (r.get("outcome") or {}).get("files") for r in rs)
        if out and out.get("disposition"):
            disp = out["disposition"]
        elif not has_diff:
            disp = "no_diff"
        elif now - rows[0][0] > AGE_SEC:
            disp = "unknown"
        else:
            disp = "open"
        j = {"job_id": jid, "ts": rows[0][0], "attempts": len(rs), "run_ids": [r["run_id"] for r in rs], "disposition": disp,
             "has_diff": has_diff, "escalated": bool(out and out.get("escalated_to")), "explicit": bool(first.get("job_id")),
             "task_kind": next((r["task_kind"] for r in rs if r.get("task_kind")), "unspecified"),
             "codes": [r.get("route_reason_code") or legacy_code(r.get("route_reason")) for r in rs],
             "routes": [r.get("routed") or "?" for r in rs]}
        for k, v in (("routed", last.get("routed")), ("status", (last.get("outcome") or {}).get("status")),
                     ("model", (last.get("stack") or {}).get("model_name")), ("task_ref", next((r["task_ref"] for r in rs if r.get("task_ref")), None))):
            if v:
                j[k] = v
        waits = [r["queue_wait_s"] for r in rs if isinstance(r.get("queue_wait_s"), (int, float))]
        if waits:
            j["queue_wait_s"] = sum(waits)
        jobs.append(j)
    return sorted(jobs, key=lambda j: (j["ts"], j["job_id"]))


def rate(k, n, min_n):
    """{k, n, rate, enough[, ci]}: a proportion with its Wilson 95% interval; enough says n reached `min_n`."""
    out = {"k": k, "n": n, "rate": (k / n) if n else None, "enough": n >= min_n}
    if n:
        z, p = 1.96, k / n
        d = 1 + z * z / n
        c = (p + z * z / (2 * n)) / d
        m = z / d * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5
        out["ci"] = [round(max(0.0, c - m), 4), round(min(1.0, c + m), 4)]
    return out


def metrics(jobs, min_n=20):
    """The headline numbers over `jobs` (see module doc). Nothing raises on empty input: every rate then has n 0 and rate None."""
    disp = {k: 0 for k in ("applied", "edited", "discarded", "unknown", "open", "no_diff")}
    for j in jobs:
        disp[j["disposition"]] = disp.get(j["disposition"], 0) + 1
    a, e, d, u = disp["applied"], disp["edited"], disp["discarded"], disp["unknown"]
    known = a + e + d
    first_pass = sum(1 for j in jobs if j["disposition"] == "applied" and j["attempts"] == 1 and not j["escalated"])
    rows = [(c, r) for j in jobs for c, r in zip(j["codes"], j["routes"])]
    auto = [(c, r) for c, r in rows if c not in ("chosen", "no_local_cell")]
    fallback = sum(1 for c, r in auto if c in FALLBACK_CODES and r == "cloud")
    by_code = {}
    for c, _ in rows:
        by_code[c] = by_code.get(c, 0) + 1
    by_kind = {}
    for j in jobs:
        x = by_kind.setdefault(j["task_kind"], {"jobs": 0, "applied": 0, "edited": 0, "discarded": 0, "unknown": 0})
        x["jobs"] += 1
        if j["disposition"] in x:
            x[j["disposition"]] += 1
    return {"jobs": len(jobs), "dispositions": disp,
            "coverage": rate(known, known + u, min_n), "acceptance": rate(a + e, known, min_n),
            "fpy": rate(first_pass, known, min_n), "editRate": rate(e, a + e, min_n), "discardRate": rate(d, known, min_n),
            "retryRate": rate(sum(1 for j in jobs if j["attempts"] > 1), len(jobs), min_n),
            "escalation": rate(sum(1 for j in jobs if j["escalated"]), known, min_n),
            "routing": {"attempts": len(rows), "auto": len(auto), "fallback": rate(fallback, len(auto), min_n), "byCode": by_code},
            "byKind": by_kind}
