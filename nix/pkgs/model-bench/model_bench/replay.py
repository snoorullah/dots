"""`model-bench replay`: recorded request bodies, sent to a pinned and priced OpenRouter cell through the bridge, the shaper and the ledger.

The bodies are what `bridge.py host --capture-bodies DIR` wrote while a local model ran a task. Re-sending them upstream measures
caching, batching and cost on requests a real agent really sent. The replay is a client of the bridge host and nothing else: it
gets the same preflight as a run (key, pin, price, every cap, a halted ledger), the host reserves each request in the ledger before it
is sent and shapes it (the cell's model and pin, the token caps), and the key is read by the host alone. There is no other path to
the upstream: this module imports no HTTP client for it and never opens the key file.

The run cap is the caller's (`--max-usd`, required: money is never a default) and the request cap is the number of bodies sent.
"""
import dataclasses
import json
import shutil
import socket
import uuid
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


def bust(raw: bytes, route: str, nonce: str) -> bytes:
    """`raw` with `[nonce N]` as the first line of its system prompt: the cache-buster arm. Every request then differs from the first
    token on, so no provider can reuse a prefix. The rest of the body is untouched."""
    body = json.loads(raw)
    tag = f"[nonce {nonce}]"
    if route == "messages":
        sysp = body.get("system")
        if isinstance(sysp, str):
            body["system"] = f"{tag}\n{sysp}"
        elif isinstance(sysp, list) and sysp and isinstance(sysp[0], dict) and isinstance(sysp[0].get("text"), str):
            sysp[0]["text"] = f"{tag}\n{sysp[0]['text']}"
        else:
            body["system"] = tag
    else:
        msgs = body.setdefault("messages", [])
        if msgs and msgs[0].get("role") == "system" and isinstance(msgs[0].get("content"), str):
            msgs[0]["content"] = f"{tag}\n{msgs[0]['content']}"
        elif msgs and msgs[0].get("role") == "system" and isinstance(msgs[0].get("content"), list) and msgs[0]["content"] \
                and isinstance(msgs[0]["content"][0], dict) and isinstance(msgs[0]["content"][0].get("text"), str):
            msgs[0]["content"][0]["text"] = f"{tag}\n{msgs[0]['content'][0]['text']}"
        else:
            msgs.insert(0, {"role": "system", "content": tag})
    return json.dumps(body, separators=(",", ":")).encode()


def _ratio(lines: List[dict]) -> Optional[str]:
    """`cached/prompt X (warm turns Y)` from the usage lines that report both, or None."""
    rows = [l for l in lines if "denied" not in l and l.get("prompt_tokens")]
    if not rows:
        return None
    def r(ls):
        p = sum(l["prompt_tokens"] for l in ls)
        return sum(l.get("cached_tokens", 0) for l in ls) / p if p else 0.0
    warm = f", warm turns (all but the first) {r(rows[1:]):.2f}" if len(rows) > 1 else ""
    return f"cached/prompt {r(rows):.2f}{warm}"


def run(bench, cell: Cell, bodies_dir: Path, max_usd: float, route: str, limit: Optional[int], out, session_id: bool = True,
        bust_cache: bool = False, response_cache: bool = False, repeat: int = 1) -> int:
    """Replay the bodies of `bodies_dir` in order against `cell`, each `repeat` times in a row. Exit code: 0 all sent, 1 a request failed
    (the replay stops there), 3 refused before sending, 4 the bench halted (a limit, a leak, ledger drift).
    The experiment switches, all off by default: `session_id=False` sends no session id, `bust_cache` puts a fresh nonce at the head
    of every system prompt, `response_cache` asks OpenRouter's response cache (the host adds the header; a hit is billed 0)."""
    files: List[Path] = [f for f in sorted(bodies_dir.glob("*.body"))[:limit] for _ in range(max(1, repeat))]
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
    shape = dataclasses.replace(remote.shape_for(cell, bench.m.sampling, f"mb-{run_id}", rt.seed_supported, b, rt.reasoning_supported),
                                send_session_id=session_id, response_cache=response_cache)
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
                raw = f.read_bytes()
                if bust_cache:
                    raw = bust(raw, route, uuid.uuid4().hex[:12])
                status, rest = post_unix(sock, ROUTES[route], raw)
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
    ratio = _ratio(lines)
    hits = sum(l.get("cache_status") == "HIT" for l in lines)
    if ratio:
        out(ratio)
    if any("cache_status" in l for l in lines):
        out(f"cache HIT {hits} of {len(lines)}")
    if s.mismatch:
        out(f"WARNING  {s.mismatch}")
    if bench.halted:
        out(f"HALT: {bench.halted}")
        return 4
    return 1 if failed else 0
