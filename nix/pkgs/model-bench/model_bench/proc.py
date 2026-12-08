"""Run a command in its own process group; the HARNESS enforces timeouts and turn limits.

Kills go to the exact process group id (os.killpg), never to a name pattern.
"""
import os
import signal
import subprocess
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional


@dataclass
class ProcResult:
    returncode: Optional[int]
    wall_s: float
    killed: Optional[str]  # None | "timeout" | "turns" (the reason the harness killed the group)


def kill_group(pgid: int) -> None:
    try:
        os.killpg(pgid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def is_secret_env(name: str) -> bool:
    """A variable that names a credential FILE (the OpenRouter key file). Only the bridge host may hold it: no other child
    of the harness gets it, and a matrix may not hand it to an agent or a gate."""
    return name.endswith("_KEY_FILE")


def clean_env(extra: Optional[dict] = None) -> dict:
    """The caller's environment minus git's own variables (a hook run would leak them) and minus any key-file variable."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and not is_secret_env(k)}
    env.update(extra or {})
    return env


def run_group(argv, cwd, env, timeout_s: float, out_path: Path, err_path: Optional[Path] = None,
              on_line: Optional[Callable[[str], bool]] = None) -> ProcResult:
    """stdout is teed to out_path line by line; on_line(line) returning True asks for a kill ("turns").

    stdin is /dev/null: Claude Code waits 3 s for piped input otherwise.
    """
    t0 = time.monotonic()
    err = open(err_path, "wb") if err_path else subprocess.DEVNULL
    p = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=err, start_new_session=True)
    pgid = p.pid  # start_new_session makes the child its own group leader
    why: dict = {}

    def pump():
        with open(out_path, "wb") as f:
            for raw in p.stdout:
                f.write(raw)
                f.flush()
                if on_line and not why and on_line(raw.decode("utf-8", "replace")):
                    why["r"] = "turns"
                    kill_group(pgid)

    th = threading.Thread(target=pump, daemon=True)
    th.start()
    try:
        p.wait(timeout=timeout_s)
    except subprocess.TimeoutExpired:
        why.setdefault("r", "timeout")
        kill_group(pgid)
        p.wait()
    kill_group(pgid)  # stragglers of a normal exit
    th.join(timeout=5)
    if not th.is_alive():  # a process that left the group can still hold the pipe open; closing under the reader would block
        p.stdout.close()
    if err_path:
        err.close()
    return ProcResult(p.returncode, time.monotonic() - t0, why.get("r"))
