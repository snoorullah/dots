"""Shared pieces for the OpenRouter tests: the stub process, a throwaway key file, and the host half of the bridge."""
import json
import os
import socket
import subprocess
import sys
import time
import uuid
from pathlib import Path

from model_bench import runtime

HERE = Path(__file__).resolve().parent
KEY_ENV = "MODEL_BENCH_OPENROUTER_KEY_FILE"


def make_key(dir_: Path, name="or.key", mode=0o600, text=None) -> tuple:
    """(path, key): a throwaway key file. The key is random per call and never a real credential."""
    key = "sk-or-v1-test" + uuid.uuid4().hex
    p = Path(dir_) / name
    p.write_text(text if text is not None else key + "\n")
    os.chmod(p, mode)
    return p, key


class FakeOpenRouter:
    def __init__(self, tmp: Path, mode="ok", sse_delay=0.01):
        self.port = runtime.free_port()
        self.reqlog = Path(tmp) / f"or-requests-{self.port}.jsonl"
        self.reqlog.write_text("")
        self.proc = subprocess.Popen([sys.executable, str(HERE / "fake_openrouter.py"), "--port", str(self.port), "--reqlog", str(self.reqlog),
                                      "--mode", mode, "--sse-delay", str(sse_delay)],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1", self.port), timeout=0.2).close()
                break
            except OSError:
                time.sleep(0.05)

    @property
    def upstream(self) -> str:
        return f"http://127.0.0.1:{self.port}/api"

    def received(self) -> list:
        return [json.loads(l) for l in self.reqlog.read_text().splitlines()]

    def clear(self):
        self.reqlog.write_text("")

    def stop(self):
        self.proc.kill()
        self.proc.wait()
