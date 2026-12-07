"""The gate: argv lists, all must exit 0. Run by the harness in a clean checkout, never by the agent.

The gate executes what the agent wrote (the agent's diff is applied to the checkout first), so it runs inside the
agent sandbox profile, with no network at all and only its own checkout writable. `validate` and `run` both call this one
function, so a task whose gate only passes outside the sandbox is caught when the task is validated.
"""
import time
from pathlib import Path
from typing import List, Optional

from . import gitutil
from .proc import run_group
from .sandbox import RunPaths, Sandbox, SandboxError


def run_gate(worktree: Path, gate: List[List[str]], timeout_s: int, log_dir: Path, sandbox: Optional[Sandbox] = None) -> List[dict]:
    """Stops at the first failing argv. A timeout counts as a failure (exit recorded as absent)."""
    sandbox = sandbox or Sandbox()
    log_dir.mkdir(parents=True, exist_ok=True)
    # the clone was made by the harness and nothing has run in it yet, so its alternates can be read here
    run = RunPaths(worktree, None, [(p, "object store the shared clone reads") for p in gitutil.object_stores(worktree)])
    results = []
    for i, argv in enumerate(gate):
        log = log_dir / f"gate-{i}.log"
        t0 = time.monotonic()
        try:
            w = sandbox.wrap_gate(argv, run)
            r = run_group(w.argv, worktree, w.env, timeout_s, log, err_path=log_dir / f"gate-{i}.err")
            res = {"argv": argv, "seconds": round(r.wall_s, 3), "log": str(log)}
            if r.killed:
                res["timed_out"] = True
            else:
                res["exit"] = r.returncode
        except (OSError, SandboxError) as e:  # the command does not exist: a failed gate, with the reason on record
            res = {"argv": argv, "seconds": round(time.monotonic() - t0, 3), "error": str(e)}
        results.append(res)
        if res.get("exit") != 0:
            break
    return results


def gate_passed(results: List[dict], gate: List[List[str]]) -> bool:
    return len(results) == len(gate) and all(r.get("exit") == 0 for r in results)
