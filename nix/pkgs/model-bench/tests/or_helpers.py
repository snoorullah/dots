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


def write_shape(dir_: Path, name="shape.json", **kw) -> Path:
    """A shape file for the stub's default model and pin; `kw` overrides any Shape field."""
    from model_bench.matrix import Lane
    from model_bench.shaper import Shape
    base = dict(model="stub/model", pin="siliconflow/fp8", lane=Lane.PUBLIC, quantization="fp8", price_prompt=0.07, price_completion=0.28,
                temperature=0.0, seed=None, session_id="mb-test-run")
    p = Path(dir_) / name
    p.write_text(Shape(**{**base, **kw}).to_json())
    return p


class FakeOpenRouter:
    def __init__(self, tmp: Path, mode="ok", sse_delay=0.01, endpoints=None, zdr=None):
        self.port = runtime.free_port()
        self.reqlog = Path(tmp) / f"or-requests-{self.port}.jsonl"
        self.reqlog.write_text("")
        self.proc = subprocess.Popen([sys.executable, str(HERE / "fake_openrouter.py"), "--port", str(self.port), "--reqlog", str(self.reqlog),
                                      "--mode", mode, "--sse-delay", str(sse_delay),
                                      *(["--endpoints", json.dumps(endpoints)] if endpoints is not None else []),
                                      *(["--zdr", json.dumps(zdr)] if zdr is not None else [])],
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


def or_matrix_text(upstream: str, models=None, agents=None, runtime_extra="") -> str:
    """A matrix with one openrouter runtime (pointing at the stub over plain http, loopback), `models` (dicts: id, name, tag,
    quant, lane, price; a key set to None is left out of the matrix) and `agents` (dicts: id, mode, extra argv text, tasks).
    Every field a test does not name takes the plain public default."""
    t = f"""[[runtime]]
id = "openrouter"
kind = "openrouter"
endpoint = "http://127.0.0.1:{{port}}"
health = "/v1/models"
upstream = "{upstream}"
key_env = "{KEY_ENV}"
insecure_upstream = true
{runtime_extra}
"""
    for i, m in enumerate(models or [{}]):
        lane, price = m.get("lane", "public"), m.get("price", {"prompt": 0.07, "completion": 0.28})
        t += f"""
[[model]]
id = "{m.get("id", f"or-model-{i}")}"
quant = "{m.get("quant", "fp8")}"
names = {{ openrouter = "{m.get("name", "stub/model")}" }}
endpoint_tag = {{ openrouter = "{m.get("tag", "siliconflow/fp8")}" }}
"""
        if lane is not None:
            t += f'lane = {{ openrouter = "{lane}" }}\n'
        if price is not None:
            t += f"price_per_m = {{ openrouter = {{ prompt = {price['prompt']}, completion = {price['completion']} }} }}\n"
    for a in agents or [{}]:
        t += f"""
[[agent]]
id = "{a.get("id", "a")}"
kind = "generic"
turns = "pi-json"
ro_paths = ["{a.get("tasks", "/nonexistent-tasks")}"]
launch = ["{sys.executable}", "{HERE / "fake_agent.py"}", "--mode", "{a.get("mode", "noop")}", "--endpoint", "{{endpoint}}", "--workdir", "{{workdir}}", {a.get("extra", "")}"{{prompt}}"]
"""
    return t
