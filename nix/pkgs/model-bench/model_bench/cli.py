"""model-bench preflight | validate | run | report"""
import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from . import SCHEMA_VERSION, matrix as mx, paths, preflight, record, report as rp, runtime as rtmod
from .runner import Bench
from .sandbox import Sandbox
from .task import TaskError, discover, validate_task


def _tasks(selected: Optional[List[str]]):
    tasks = discover(paths.public_tasks(), paths.private_tasks())
    if selected:
        by_id = {t.id: t for t in tasks}
        missing = [s for s in selected if s not in by_id]
        if missing:
            raise TaskError(f"unknown task(s) {missing}; known: {sorted(by_id)}")
        tasks = [by_id[s] for s in selected]
    return tasks


def cmd_validate(a, out, probe, sandbox) -> int:
    if not a.task and not a.all:
        out("validate needs a task id or --all")
        return 2
    tasks = _tasks(None if a.all else [a.task])
    why = sandbox.verdict()   # the gate runs in the sandbox: without one a gate result would be about the sandbox, not the task
    if why:
        for w in why:
            out(f"REFUSED  {w}")
        return 3
    bad = 0
    for t in tasks:
        v = validate_task(t, sandbox=sandbox)
        out(f"{'ok     ' if v.ok else 'INVALID'}  {t.id}  [{t.source}]  {t.title}")
        for p in v.problems:
            out(f"          - {p}")
        if "gate_on_base" in v.checks:
            exits = lambda c: [g.get("exit", "timeout") for g in v.checks[c]["results"]] if c in v.checks else "not run"
            out(f"          gate exit codes: on base {exits('gate_on_base')}, with reference {exits('gate_on_reference')}")
        bad += not v.ok
    if not tasks:
        out("no tasks found")
        return 1
    return 1 if bad else 0


def cmd_preflight(a, out, probe, sandbox) -> int:
    m = mx.load_matrix(Path(a.matrix))
    cells = mx.expand(m, a.cells)
    th = preflight.Thresholds.from_table(m.preflight)
    worst = 0
    seen = set()
    for c in cells:
        key = (c.model["id"], c.runtime["id"])
        if key in seen:
            continue
        seen.add(key)
        rt = rtmod.make_runtime(c.runtime, c.model_name, m.sampling, paths.state_dir() / "cells" / "preflight")
        store = rt.model_store() or (Path(c.model_name) if c.runtime["kind"] == "llama-server" else None)
        size = None
        try:
            size = rt.model_size()
        except rtmod.InfraError:
            pass
        r = probe.readings(store, th.window_s, th.probe_mib)
        ok, why = preflight.decide(r, th, size, (), ())
        why = [*why, *sandbox.verdict()]
        ok = not why
        out(f"{'ok     ' if ok else 'REFUSED'}  {c.model['id']} on {c.runtime['id']}  (model size {'?' if size is None else f'{size / (1 << 30):.1f} GiB'})")
        for w in why:
            out(f"          - {w}")
        out("          readings " + json.dumps(preflight.env_record(r), sort_keys=True))
        worst |= (not ok)
    return 3 if worst else 0


def cmd_run(a, out, probe, sandbox) -> int:
    m = mx.load_matrix(Path(a.matrix))
    cells = mx.expand(m, a.cells)
    tasks = _tasks(a.tasks.split(",") if a.tasks else None)
    if not tasks:
        out("no tasks found")
        return 1
    for t in tasks:  # an invalid task never reaches a model (with no working sandbox every run is refused below, with the reason recorded)
        if sandbox.verdict():
            break
        v = validate_task(t, sandbox=sandbox)
        if not v.ok:
            out(f"task {t.id} is INVALID, nothing was run:")
            for p in v.problems:
                out(f"  - {p}")
            return 1
    bench = Bench(m, probe, out=out, sandbox=sandbox)
    n = 0
    for c in cells:
        n += len(bench.run_cell(c, tasks, a.repeat))
    out(f"{n} run(s) recorded in {paths.runs_file()}")
    return 0


def cmd_report(a, out, probe, sandbox) -> int:
    recs = record.read_records(Path(a.runs) if a.runs else paths.runs_file())
    tags = {t.id: t.tags for t in discover(paths.public_tasks(), paths.private_tasks())}
    rows = rp.build(recs, tags)
    out(json.dumps(rows, indent=2, sort_keys=True) if a.json else rp.render(rows).rstrip("\n"))
    return 0


def main(argv: Optional[List[str]] = None, probe=None, out=print, sandbox=None) -> int:
    ap = argparse.ArgumentParser(prog="model-bench", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    mdef = str(paths.default_matrix())
    p = sub.add_parser("preflight", help="read the machine, say whether a run would be refused")
    p.add_argument("--matrix", default=mdef)
    p.add_argument("--cells", nargs="*")
    p = sub.add_parser("validate", help="prove a task: gate fails on base, passes with the reference, reference in scope")
    p.add_argument("task", nargs="?")
    p.add_argument("--all", action="store_true")
    p = sub.add_parser("run", help="run cells x tasks x repeat, record every run")
    p.add_argument("--matrix", default=mdef)
    p.add_argument("--tasks", help="comma-separated task ids (default: all)")
    p.add_argument("--cells", nargs="*", help="cell id globs, e.g. 'qwen*/llama-server/pi'")
    p.add_argument("--repeat", type=int, default=3)
    p = sub.add_parser("report", help="cell x task-shape table from the recorded runs")
    p.add_argument("--runs", help=f"runs.jsonl (default {paths.runs_file()})")
    p.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if probe is None:
        probe = preflight.SysProbe()
    sandbox = sandbox or Sandbox()
    try:
        return {"preflight": cmd_preflight, "validate": cmd_validate, "run": cmd_run, "report": cmd_report}[a.cmd](a, out, probe, sandbox)
    except (TaskError, mx.MatrixError, record.RecordError) as e:
        out(f"error: {e}")
        return 2
