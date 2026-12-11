"""The one table. Every number is computed from recorded runs and carries the run ids behind it.

Pass rate = pass / (pass + fail_gate + fail_scope + timeout + agent_error). `refused` and
`infra_error` runs say nothing about the model, so they are counted beside the rate, not in it.
A run counts under every tag of its task (a task tagged python+edit appears in both shapes).
A model with `twin_of` (an uncensored or abliterated file beside its unedited control) is listed right after
its control, same runtime and agent, and its row names the control in `vs`.
"""
import statistics
from collections import defaultdict
from typing import Dict, List

SCORED = ("pass", "fail_gate", "fail_scope", "timeout", "agent_error")
# (column, metrics key); load time only exists on the run that loaded the model
METRICS = (("probe tok/s", "probe_tokens_per_s"), ("agent tok/s", "tokens_per_s"),
           ("wall s", "wall_s"), ("load s", "model_load_s"))


def _stat(runs: List[dict], key: str) -> dict:
    vals = [(r["metrics"][key], r["run_id"]) for r in runs if key in r["metrics"]]
    if not vals:
        return {}
    xs = [v for v, _ in vals]
    return {"median": statistics.median(xs), "min": min(xs), "max": max(xs), "n": len(xs), "run_ids": [i for _, i in vals]}


def build(records: List[dict], tags: Dict[str, List[str]]) -> List[dict]:
    """tags maps task_id -> shapes. A task with no entry (task file gone) is grouped under its id."""
    groups: Dict[tuple, List[dict]] = defaultdict(list)
    for r in records:
        if r.get("kind") == "delegate":       # an ad-hoc run has no task, no validity check and no shape: it is not a measurement
            continue
        for shape in tags.get(r["task_id"], ["task:" + r["task_id"]]):
            groups[(r["stack"].get("cell", "?"), shape)].append(r)
    rows = []
    def order(item):    # a model and its control stay together; everything else sorts as before
        (cell, shape), runs = item
        model, _, rest = cell.partition("/")
        twin = next((r["stack"]["twin_of"] for r in runs if r["stack"].get("twin_of")), None)
        return (twin or model, rest, shape, twin is not None)

    for (cell, shape), runs in sorted(groups.items(), key=order):
        scored = [r for r in runs if r["outcome"]["status"] in SCORED]
        passed = [r for r in scored if r["outcome"]["status"] == "pass"]
        row = {"cell": cell, "shape": shape, "n": len(scored), "passed": len(passed),
               "pass_rate": (len(passed) / len(scored)) if scored else None,
               "refused": sum(r["outcome"]["status"] == "refused" for r in runs),
               "infra_error": sum(r["outcome"]["status"] == "infra_error" for r in runs),
               "run_ids": [r["run_id"] for r in runs],
               "pass_run_ids": [r["run_id"] for r in passed],
               "metrics": {key: _stat(runs, key) for _, key in METRICS}}
        twin = next((r["stack"]["twin_of"] for r in runs if r["stack"].get("twin_of")), None)
        if twin:
            row["twin_of"] = twin
        rows.append(row)
    return rows


def _fmt(s: dict) -> str:
    if not s:
        return "-"
    if s["min"] == s["max"]:
        return f"{s['median']:.1f} (n={s['n']})"
    return f"{s['median']:.1f} [{s['min']:.1f}-{s['max']:.1f}] (n={s['n']})"


def render(rows: List[dict]) -> str:
    if not rows:
        return "no runs recorded\n"
    paired = any("twin_of" in r for r in rows)
    head = ["cell", "shape", "pass", "n", *[c for c, _ in METRICS], "refused", "infra", *(["vs"] if paired else [])]
    body = []
    for r in rows:
        rate = "-" if r["pass_rate"] is None else f"{r['pass_rate']:.0%}"
        body.append([r["cell"], r["shape"], rate, str(r["n"]), *[_fmt(r["metrics"][k]) for _, k in METRICS],
                     str(r["refused"]), str(r["infra_error"]), *([r.get("twin_of", "")] if paired else [])])
    w = [max(len(h), *(len(b[i]) for b in body)) for i, h in enumerate(head)]
    line = lambda cols: "  ".join(c.ljust(w[i]) for i, c in enumerate(cols)).rstrip()
    out = [line(head), line(["-" * x for x in w])] + [line(b) for b in body]
    out.append("")
    out.append("pass = passed / scored runs (refused and infra_error are not scored). Medians with [min-max]; (n=) is the number of runs that measured it.")
    out.append("")
    out.append("runs behind each row")
    for r in rows:
        out.append(f"  {r['cell']} | {r['shape']}")
        out.append(f"    all   {' '.join(r['run_ids'])}")
        for col, key in METRICS:
            if r["metrics"][key]:
                out.append(f"    {col}  {' '.join(r['metrics'][key]['run_ids'])}")
    return "\n".join(out) + "\n"
