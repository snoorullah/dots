"""`model-bench replay`: recorded request bodies, sent to a pinned and priced OpenRouter cell through the bridge, the shaper and the ledger.

The bodies are what `bridge.py host --capture-bodies DIR` wrote while a local model ran a task. Re-sending them upstream measures
caching, batching and cost on requests a real agent really sent. The replay is a client of the bridge host and nothing else: it
gets the same preflight as a run (key, pin, price, every cap, a halted ledger), the host reserves each request in the ledger before it
is sent and shapes it (the cell's model and pin, the token caps), and the key is read by the host alone. There is no other path to
the upstream: this module imports no HTTP client for it and never opens the key file.

The run cap is the caller's (`--max-usd`, required: money is never a default) and the request cap is the number of bodies sent.
"""
import json
import shutil
import socket
from pathlib import Path
from typing import List, Optional, Tuple

from . import ledger as ledgermod, paths, preflight, record, remote, runtime as rtmod, usage as usagemod
from .bridge import capture_source
from .matrix import Cell
from .sandbox import SandboxError

ROUTES = {"chat": "/v1/chat/completions", "messages": "/v1/messages"}
READ_LIMIT = 8 << 20


def post_unix(sock_path: Path, route: str, body: bytes, timeout: float = 600.0) -> Tuple[int, bytes]:
    """POST `body` to the bridge host's unix socket; (status, the answer's text after its head). The whole answer is read, so a stream is
    followed to its end. A bridge that cannot be reached raises OSError."""
    s = socket.socket(socket.AF_UNIX)
    s.settimeout(timeout)
    try:
        s.connect(str(sock_path))
        s.sendall(f"POST {route} HTTP/1.1\r\nHost: bridge\r\nContent-Type: application/json\r\nContent-Length: {len(body)}\r\n"
                  f"Connection: close\r\n\r\n".encode() + body)
        data = bytearray()
        while len(data) < READ_LIMIT:
            chunk = s.recv(65536)
            if not chunk:
                break
            data += chunk
    finally:
        s.close()
    head, _, rest = bytes(data).partition(b"\r\n\r\n")
    parts = head.split(b"\r\n", 1)[0].split(b" ", 2)
    return (int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0), rest


def _message(raw: bytes) -> str:
    try:
        return str(json.loads(raw)["error"]["message"])[:200]
    except (ValueError, KeyError, TypeError):
        return raw[:120].decode("utf-8", "replace")


def run(bench, cell: Cell, bodies_dir: Path, max_usd: float, route: str, limit: Optional[int], out) -> int:
    """Replay the bodies of `bodies_dir` in order against `cell`. Exit code: 0 all sent, 1 a request failed (the replay stops there), 3
    refused before sending, 4 the bench halted (a limit, a leak, ledger drift)."""
    files: List[Path] = sorted(bodies_dir.glob("*.body"))[:limit]
    if not files:
        out(f"error: no *.body files in {bodies_dir}")
        return 2
    source = capture_source(bodies_dir)
    if source != "public":
        out(f"REFUSED  {cell.id}  (replay of {len(files)} bodies)")
        out(f"          - lane: the capture in {bodies_dir} is recorded as {source!r}; a replay goes to a public endpoint, so every body must "
            f"come from a public task (capture with `bridge.py host --capture-bodies DIR --capture-source public`)")
        return 3
    b = bench.m.budget
    task = f"replay:{bodies_dir.name}"
    rt = rtmod.make_runtime(cell.runtime, cell.model_name, bench.m.sampling, paths.state_dir() / "cells" / "replay")
    facts = remote.gather(cell, bench.sandbox, [paths.work_dir()], b)
    rt.seed_supported, rt.reasoning_supported = facts.seed_supported, facts.reasoning_supported
    ok, why = preflight.decide_remote(facts)
    extra, info = bench.budget_reasons(cell, task, rt, run_cap=max_usd)
    why = [*why, *extra]
    if not ok or extra:
        out(f"REFUSED  {cell.id}  (replay of {len(files)} bodies, at most {max_usd:g} USD)")
        for w in why:
            out(f"          - {w}")
        return 3

    run_id = "replay-" + record.new_run_id()
    rdir = paths.run_dir(run_id)
    rdir.mkdir(parents=True, exist_ok=True)
    shape = remote.shape_for(cell, bench.m.sampling, f"mb-{run_id}", rt.seed_supported, b, rt.reasoning_supported)
    (rdir / "shape.json").write_text(shape.to_json())
    (rdir / "budget.json").write_text(ledgermod.RunBudget(
        run=run_id, cell=cell.id, task=task, session=bench.session, total=b.total_usd, session_cap=b.session_usd, week=b.week_usd,
        run_cap=max_usd, max_requests=len(files), retries=b.retries, free_rpm=b.free_rpm if shape.free else None).to_json())
    (rdir / "usage.jsonl").touch(mode=0o600)
    base = bench.ledger.anchor_at(info.get("usage")) if info else None
    bridge_dir = paths.work_dir() / run_id / "bridge"
    bench.watch_key(cell, rt.log_dir)
    sent, failed = 0, None
    try:
        with bench.sandbox.bridge(bridge_dir, None, cell.runtime["kind"], rdir / "bridge.jsonl", **rt.bridge_args(), shape=rdir / "shape.json",
                                  usage=rdir / "usage.jsonl", ledger=bench.ledger.path, budget=rdir / "budget.json") as sock:
            for i, f in enumerate(files, 1):
                status, rest = post_unix(sock, ROUTES[route], f.read_bytes())
                sent += 1
                out(f"{i}/{len(files)}  {f.name}  HTTP {status}")
                if status != 200:
                    failed = f"{f.name}: HTTP {status}: {_message(rest)}"
                    out(f"          stopped: {failed}")
                    break
    except (SandboxError, OSError) as e:
        failed = f"bridge: {e}"
        out(f"error: {failed}")
    finally:
        shutil.rmtree(bridge_dir.parent, ignore_errors=True)
    lines = [json.loads(l) for l in (rdir / "usage.jsonl").read_text().splitlines() if l.strip()]
    bench.ledger.settle_late(run_id, lines)
    s = usagemod.summarize(lines, shape.pin)
    v = usagemod.verdict(lines, "fail_gate" if failed else "pass", cell.lane.value)
    leak = bench.leak_check({}, rdir)
    if leak:
        bench.halted = bench.halted or leak
    if v and v.halt:
        bench.halted = bench.halted or v.halt
    if base and not bench.halted:
        bench.drift_check(cell, base)
    m = s.metrics
    settled, held = bench.ledger.totals()
    out(f"{sent} of {len(files)} bodies sent, {m.get('requests', 0)} requests, "
        + (f"cost {m['cost_usd']:.6f} USD" if "cost_usd" in m else "cost not fully reported (open reservations stay charged)")
        + f"; ledger: {settled:.6f} settled + {held:.6f} reserved USD; artifacts in {rdir}")
    if s.mismatch:
        out(f"WARNING  {s.mismatch}")
    if bench.halted:
        out(f"HALT: {bench.halted}")
        return 4
    return 1 if failed else 0
