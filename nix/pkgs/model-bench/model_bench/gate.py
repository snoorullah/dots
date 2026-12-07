"""The gate: argv lists, all must exit 0. Run by the harness in a clean worktree, never by the agent."""
import time
from pathlib import Path
from typing import List

from .proc import clean_env, run_group


def run_gate(worktree: Path, gate: List[List[str]], timeout_s: int, log_dir: Path) -> List[dict]:
    """Stops at the first failing argv. A timeout counts as a failure (exit recorded as absent)."""
    log_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for i, argv in enumerate(gate):
        log = log_dir / f"gate-{i}.log"
        t0 = time.monotonic()
        try:
            r = run_group(argv, worktree, clean_env(), timeout_s, log, err_path=log_dir / f"gate-{i}.err")
            res = {"argv": argv, "seconds": round(r.wall_s, 3), "log": str(log)}
            if r.killed:
                res["timed_out"] = True
            else:
                res["exit"] = r.returncode
        except OSError as e:  # the command does not exist: a failed gate, with the reason on record
            res = {"argv": argv, "seconds": round(time.monotonic() - t0, 3), "error": str(e)}
        results.append(res)
        if res.get("exit") != 0:
            break
    return results


def gate_passed(results: List[dict], gate: List[List[str]]) -> bool:
    return len(results) == len(gate) and all(r.get("exit") == 0 for r in results)
