"""model-bench preflight | validate | vet | run | report"""
import argparse
import json
import math
import os
import sys
from pathlib import Path
from typing import List, Optional

from .bridge import Capture
from . import SCHEMA_VERSION, delegate as delegatemod, ledger as ledgermod, matrix as mx, outcomes, paths, preflight, record, remote, replay as replaymod, report as rp, runtime as rtmod, synth, vet as vetmod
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
        if not rt.local:        # nothing on this machine to read: the pin, the key, the sandbox and the lane
            ok, why = preflight.decide_remote(remote.gather(c, sandbox, [paths.work_dir()], m.budget))
            led, explicit = _ledger(a, out)
            extra, _ = Bench(m, probe, out=out, sandbox=sandbox, ledger=led, ledger_explicit=explicit).budget_reasons(c, "-", rt)       # the caps, for a run of a task never run before
            why = [*why, *extra]
            ok = ok and not extra
            out(f"{'ok     ' if ok else 'REFUSED'}  {c.model['id']} on {c.runtime['id']}  (remote, lane {c.lane.value})")
            for w in why:
                out(f"          - {w}")
            worst |= (not ok)
            continue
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


def cmd_vet(a, out, probe, sandbox) -> int:
    """Exit 0 when the file passes every check, 1 with the findings when it does not. Reads the file, never writes it."""
    f = Path(a.file).expanduser()
    pin, tpl = a.sha256, None
    if pin is None:     # the pin comes from the matrix, by the file's path
        pins = mx.gguf_pins(mx.load_matrix(Path(a.matrix)))
        hit = next((v for k, v in pins.items() if k.resolve() == f.resolve()), None)
        if hit:
            pin, tpl = hit["sha256"], hit.get("template")
    v = vetmod.vet_file(f, pin, tpl)
    if a.json:
        out(json.dumps(v, indent=2, sort_keys=True))
        return 0 if v["ok"] else 1
    out(f"{'ok     ' if v['ok'] else 'FAILED '}  {f.name}")
    for k in ("size", "sha256", "sha256_pinned", "gguf_version", "arch", "name", "tensors", "kv", "alignment", "data_end",
              "trailing_bytes", "template_sha256", "template_sha256_pinned"):
        if k in v:
            out(f"          {k:22} {v[k]}")
    for name, h in sorted(v.get("named_template_sha256", {}).items()):
        out(f"          {'template ' + name:22} {h}")
    if "template_sha256" in v or v.get("named_template_sha256"):
        out(f"          {'template_flags':22} {', '.join(v['template_flags']) or 'none'}")
    for x in v["findings"]:
        out(f"          - {x}")
    return 0 if v["ok"] else 1


def _ledger(a, out):
    """(the ledger, whether the path was asked for): `--ledger-path` or the state dir's own spend.jsonl."""
    if getattr(a, "ledger_path", None):
        path = Path(a.ledger_path).expanduser()
        if path != paths.default_ledger():
            out(f"WARNING  spend ledger is {path}, not the shared default {paths.default_ledger()}: the caps count only what this file holds")
        return ledgermod.Ledger(path), True
    return ledgermod.Ledger(paths.state_dir() / "spend.jsonl"), False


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
    led, explicit = _ledger(a, out)
    bench = Bench(m, probe, out=out, sandbox=sandbox, session=a.session, ledger=led, ledger_explicit=explicit)
    n = 0
    for c in cells:
        n += len(bench.run_cell(c, tasks, a.repeat))
        if bench.halted:
            out(f"HALT: {bench.halted}. {n} run(s) recorded in {paths.runs_file()}; the rest of the matrix was not run")
            return 4
    out(f"{n} run(s) recorded in {paths.runs_file()}")
    return 0


def cmd_delegate(a, out, probe, sandbox) -> int:
    """One ad-hoc task for the pi agent, in the bench's sandbox, against a local or a cheap cloud cell; a diff comes back."""
    return delegatemod.run(a, out, probe, sandbox, _ledger)


def cmd_delegate_result(a, out, probe, sandbox) -> int:
    """Record what happened to a delegate run's diff; --scan finds applied commits in a repo, --age marks every job still open past AGE_HOURS unknown."""
    if a.scan:
        n = outcomes.scan_repo(Path(a.scan).expanduser().resolve(), runs_path=paths.runs_file(), out_path=paths.outcomes_file())
        out(f"scanned: {n} applied")
    if a.age:
        n = outcomes.age_open_jobs(runs_path=paths.runs_file(), out_path=paths.outcomes_file())
        out(f"aged {n} job(s) to unknown")
        return 0
    if a.scan:
        return 0
    outcomes.record_result(a.run, a.disposition, runs_path=paths.runs_file(), out_path=paths.outcomes_file(),
                           commit=a.commit, edited_lines=a.edited_lines, escalated_to=a.escalated_to)
    out(f"recorded {a.disposition} for {a.run}")
    return 0


def cmd_replay(a, out, probe, sandbox) -> int:
    """Send recorded request bodies (bridge --capture-bodies) to ONE remote cell through the bridge, the shaper and the ledger."""
    m = mx.load_matrix(Path(a.matrix))
    cells = mx.expand(m, a.cells)
    if len(cells) != 1:
        out(f"error: replay needs exactly one cell, {len(cells)} match: {[c.id for c in cells]}; name it with --cells")
        return 2
    cell = cells[0]
    if cell.runtime["kind"] not in mx.REMOTE_KINDS:
        out(f"error: {cell.id} is not a remote cell: there is nothing to replay recorded bodies against")
        return 2
    bodies = Path(a.bodies).expanduser()
    if not bodies.is_dir():
        out(f"error: {bodies} is not a directory")
        return 2
    why = sandbox.verdict()
    if why:
        for w in why:
            out(f"REFUSED  {w}")
        return 3
    led, explicit = _ledger(a, out)
    return replaymod.run(Bench(m, probe, out=out, sandbox=sandbox, session=a.session, ledger=led, ledger_explicit=explicit), cell, bodies, a.max_usd, a.route, a.limit, out,
                          a.session_id == "run", a.bust_cache, a.response_cache, a.repeat)


def cmd_ledger(a, out, probe, sandbox) -> int:
    """show: what the spend ledger holds. clear-halt: the only way out of a halt (a 402/403 limit, ledger drift), with the reason on
    record. reconcile: settle open reservations from the upstream's own per-generation figure, read host side with the key."""
    led, _ = _ledger(a, out)
    if a.action == "show":
        st = led.state()
        settled, held = st.split()
        out(f"settled {settled:.6f} USD, reserved {held:.6f} USD, total {settled + held:.6f} USD  ({sum(e.is_open for e in st.entries.values())} open of {len(st.entries)} requests)")
        for name, key in (("session", lambda e: e.session), ("week", lambda e: e.week)):
            for k in sorted({key(e) for e in st.entries.values()}):
                out(f"  {name} {k}: {st.spent(lambda e, k=k, key=key: key(e) == k):.6f}")
        out(f"halted: {st.halt}" if st.halt else "not halted")
        return 0
    if a.action == "clear-halt":
        if not led.state().halt:
            out("not halted: nothing to clear")
            return 1
        led.clear_halt(a.why)
        out(f"halt cleared: {a.why}")
        return 0
    m = mx.load_matrix(Path(a.matrix))
    rt = next((r for r in m.runtimes if r["kind"] in mx.REMOTE_KINDS), None)
    path = os.environ.get(rt["key_env"]) if rt else None
    if not rt or not path:
        out("reconcile needs a remote runtime in the matrix and its key file variable set")
        return 2
    done = led.reconcile(lambda gen: remote.fetch_generation_cost(rt, path, gen))
    for req, usd in done:
        out(f"settled {req} at {usd:.6f} USD")
    out(f"{len(done)} settled")
    return 0


def cmd_report(a, out, probe, sandbox) -> int:
    recs = record.read_records(Path(a.runs) if a.runs else paths.runs_file())
    tags = {t.id: t.tags for t in discover(paths.public_tasks(), paths.private_tasks())}
    rows = rp.build(recs, tags)
    out(json.dumps(rows, indent=2, sort_keys=True) if a.json else rp.render(rows).rstrip("\n"))
    return 0


def cmd_synth(a, out, probe, sandbox) -> int:
    spec = a.spec
    if a.task:
        task = next((t for t in discover(paths.public_tasks(), paths.private_tasks()) if t.id == a.task), None)
        if task is None:
            out(f"error: no task {a.task!r}")
            return 2
        if task.source != "public":
            out(f"error: task {a.task} is not public: a synthetic body series goes to a public endpoint, so it is built from public tasks only")
            return 2
        spec = task.spec
    out_dir = Path(a.out).expanduser()
    if out_dir.exists() and any(out_dir.glob("*.body")):
        out(f"error: {out_dir} already holds bodies; use a new directory")
        return 2
    try:
        bodies = synth.build(spec, a.turns, a.prefix_tokens, a.seed)
    except ValueError as e:
        out(f"error: {e}")
        return 2
    cap = Capture(str(out_dir), "public")
    for b in bodies:
        cap.save(b)
    out(f"{len(bodies)} bodies in {out_dir} (first {len(bodies[0])} bytes, last {len(bodies[-1])} bytes, seed {a.seed!r}); capture marked public")
    return 0


def _positive_usd(text: str) -> float:
    try:
        v = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a number")
    if not (math.isfinite(v) and v > 0):
        raise argparse.ArgumentTypeError(f"{text!r} must be a finite number above 0 (nan and inf compare false with every cap)")
    return v


def main(argv: Optional[List[str]] = None, probe=None, out=print, sandbox=None) -> int:
    ap = argparse.ArgumentParser(prog="model-bench", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    mdef = str(paths.default_matrix())
    p = sub.add_parser("preflight", help="read the machine, say whether a run would be refused")
    p.add_argument("--matrix", default=mdef)
    p.add_argument("--cells", nargs="*")
    p.add_argument("--ledger-path", metavar="FILE", help="the spend ledger (default: the shared one in the state dir); a remote cell refuses any other unless this is given")
    p = sub.add_parser("validate", help="prove a task: gate fails on base, passes with the reference, reference in scope")
    p.add_argument("task", nargs="?")
    p.add_argument("--all", action="store_true")
    p = sub.add_parser("vet", help="check a GGUF before it is loaded: sha256 pin, bytes after the last tensor, chat template")
    p.add_argument("file")
    p.add_argument("--matrix", default=mdef, help="where the sha256 pin is read from")
    p.add_argument("--sha256", help="pin to use instead of the matrix's")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("run", help="run cells x tasks x repeat, record every run")
    p.add_argument("--matrix", default=mdef)
    p.add_argument("--tasks", help="comma-separated task ids (default: all)")
    p.add_argument("--cells", nargs="*", help="cell id globs, e.g. 'qwen*/llama-server/pi'")
    p.add_argument("--repeat", type=int, default=3)
    p.add_argument("--session", help="the work session (login to logout) the spend counts against; default $MODEL_BENCH_SESSION, else one shared 'unattributed' session")
    p.add_argument("--ledger-path", metavar="FILE", help="the spend ledger (default: the shared one in the state dir); a remote cell refuses any other unless this is given")
    p = sub.add_parser("replay", help="send recorded request bodies (bridge --capture-bodies) to one OpenRouter cell, through the bridge, the shaper and the ledger")
    p.add_argument("--bodies", required=True, metavar="DIR", help="the capture directory: 000001.body, 000002.body, ... sent in order")
    p.add_argument("--max-usd", required=True, type=_positive_usd, help="the run cap, USD: money is never a default")
    p.add_argument("--matrix", default=mdef)
    p.add_argument("--cells", nargs="*", help="the one cell to replay against (a glob)")
    p.add_argument("--route", choices=sorted(replaymod.ROUTES), default="chat", help="chat: /v1/chat/completions (pi), messages: /v1/messages (Claude Code)")
    p.add_argument("--limit", type=int, help="send only the first N bodies")
    p.add_argument("--repeat", type=int, default=1, help="send each body N times in a row (the identical-request check of the response cache); default 1")
    p.add_argument("--session-id", choices=("run", "none"), default="run", help="run: the run's session_id goes upstream (default); none: no session_id is sent")
    p.add_argument("--bust-cache", action="store_true", help="a fresh nonce at the head of every system prompt, so no prefix can be cached")
    p.add_argument("--response-cache", action="store_true", help="the bridge host adds X-OpenRouter-Cache: true to every request (a hit is billed 0); off by default")
    p.add_argument("--session", help="the work session the spend counts against (default $MODEL_BENCH_SESSION)")
    p.add_argument("--ledger-path", metavar="FILE", help="the spend ledger (default: the shared one in the state dir); a remote cell refuses any other unless this is given")
    p = sub.add_parser("delegate", help="run one ad-hoc task with the pi agent in the bench's sandbox, hand back a diff (never applies it)")
    p.add_argument("--repo", required=True, metavar="DIR", help="the git repository; the agent works on a fresh clone of --base")
    p.add_argument("--base", default="HEAD", metavar="REF", help="the commit the clone is made at (default HEAD; uncommitted changes are not seen)")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--tier", choices=["auto", *sorted(delegatemod.TIERS)], default="auto",
                   help=f"auto (default): local when its preflight passes now and Ollama is idle, else cloud, one cloud retry if local is refused or fails for infra; cloud: {delegatemod.TIERS['cloud']}; local: {delegatemod.TIERS['local']}")
    g.add_argument("--cell", metavar="GLOB", help="one cell id (a glob that matches exactly one) instead of a tier")
    p.add_argument("--model", metavar="LOCAL_ID", help=f"a local model id from the matrix (default {delegatemod.DEFAULT_MODEL}); auto routes it to its cloud twin ([twins] in the matrix) when the local preflight fails, "
                   f"else to {delegatemod.TIERS['cloud'].split('/')[0]}")
    p.add_argument("--lane", choices=[l.value for l in mx.Lane], default="company",
                   help="company (default): zero data retention forced, no fallback; the pin must be on the ZDR list. public: opt in, public repos only. Overrides the cell's own lane")
    p.add_argument("--matrix", help=f"default: {delegatemod.paid_matrix()} when it exists, else the shipped matrix")
    p.add_argument("--max-turns", type=int, default=delegatemod.DEFAULT_MAX_TURNS)
    p.add_argument("--timeout", type=int, default=delegatemod.DEFAULT_TIMEOUT_S, metavar="S", help="seconds for the agent, and for each gate command")
    p.add_argument("--max-usd", type=_positive_usd, help="the run's own spend cap, USD (a priced cell); the ledger's caps apply as ever")
    p.add_argument("--claude-limit-reached", action="store_true", help="assert that Claude's weekly limit is >=90%% spent, which lets a reserve model (`reserve = \"claude-weekly-90\"` in the matrix) run; "
                   "without it the newest dots-overview obs file's claude.weekly_fraction must read >= 0.90")
    p.add_argument("--gate", action="append", metavar="CMD", help="a command (one string, split like a shell would) run in the gate sandbox on a clean clone with the diff applied; repeatable, all must exit 0")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--prompt", help="the task, as text")
    g.add_argument("--prompt-file", metavar="FILE")
    p.add_argument("--session", help="the work session the spend counts against (default $MODEL_BENCH_SESSION)")
    p.add_argument("--ledger-path", metavar="FILE", help="the spend ledger (default: the shared one in the state dir)")
    p.add_argument("--task-ref", metavar="REF", help="the ticket or task this job is for (an id only, [A-Za-z0-9:_.#-], 64 at most); recorded for the observability rollup")
    p.add_argument("--task-kind", choices=record.TASK_KINDS, help="what kind of job this is; recorded for the observability rollup")
    p = sub.add_parser("delegate-result", help="record what happened to a delegate run's diff: applied, edited or discarded; --age marks stale open jobs unknown")
    p.add_argument("run", nargs="?", help="the delegate run's id")
    p.add_argument("disposition", nargs="?", choices=["applied", "edited", "discarded"])
    p.add_argument("--commit", metavar="SHA", help="the commit the change landed as")
    p.add_argument("--edited-lines", type=int, metavar="N", help="how many lines changed when the diff was edited before applying")
    p.add_argument("--escalated-to", metavar="MODEL", help="the model the job was escalated to")
    p.add_argument("--age", action="store_true", help=f"mark every delegate run still waiting for a verdict after {outcomes.AGE_HOURS}h as unknown")
    p.add_argument("--scan", metavar="REPO", help="scan a git repository's history for commits carrying a delegate diff (trailer or patch-id) and record them applied")
    p = sub.add_parser("synth-bodies", help="write a numbered series of pi-shaped request bodies from a public task's spec, for replay (no model, no network)")
    p.add_argument("--out", required=True, metavar="DIR", help="an empty or new directory; it is marked as a public capture")
    p.add_argument("--task", help="a PUBLIC task id: its spec is the user prompt (a private task is refused)")
    p.add_argument("--spec", default="Fix the failing check with the smallest change.", help="the prompt text when no --task is given")
    p.add_argument("--turns", type=int, default=10)
    p.add_argument("--prefix-tokens", type=int, default=30000, help="approximate size of the shared prefix (4 characters per token)")
    p.add_argument("--seed", default="0", help="changes the prefix: give every experiment arm its own seed so one arm cannot warm another's cache")
    p = sub.add_parser("ledger", help="show the spend ledger, clear a halt, or settle open reservations from the upstream's own figures")
    p.add_argument("action", choices=["show", "clear-halt", "reconcile"])
    p.add_argument("--why", help="clear-halt: why it is safe to carry on (written into the ledger)")
    p.add_argument("--matrix", default=mdef, help="reconcile: where the remote runtime and its key variable are read from")
    p.add_argument("--ledger-path", metavar="FILE", help="the spend ledger (default: the shared one in the state dir); a remote cell refuses any other unless this is given")
    p = sub.add_parser("report", help="cell x task-shape table from the recorded runs")
    p.add_argument("--runs", help=f"runs.jsonl (default {paths.runs_file()})")
    p.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "ledger" and a.action == "clear-halt" and not a.why:
        ap.error("clear-halt needs --why: the reason goes on record")
    if a.cmd == "delegate-result" and not a.age and not a.scan and (not a.run or not a.disposition):
        ap.error("delegate-result needs RUN_ID and a disposition (applied, edited, discarded), or --age, or --scan REPO")
    if probe is None:
        probe = preflight.SysProbe()
    sandbox = sandbox or Sandbox()
    try:
        return {"preflight": cmd_preflight, "validate": cmd_validate, "vet": cmd_vet, "run": cmd_run, "report": cmd_report, "ledger": cmd_ledger, "replay": cmd_replay, "synth-bodies": cmd_synth, "delegate": cmd_delegate, "delegate-result": cmd_delegate_result}[a.cmd](a, out, probe, sandbox)
    except (TaskError, delegatemod.DelegateError, mx.MatrixError, record.RecordError, ledgermod.LedgerError, outcomes.OutcomeError) as e:
        out(f"error: {e}")
        return 2
