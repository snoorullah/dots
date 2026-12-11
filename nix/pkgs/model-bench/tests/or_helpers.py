"""Shared pieces for the OpenRouter tests: the stub process, a throwaway key file, and the host half of the bridge."""
import json
import os
import shutil
import socket
import subprocess
import sys
import time
import unittest
import uuid
from pathlib import Path
from unittest import mock

from model_bench import cli, record, runtime
from tests.helpers import make_repo, make_task, tmpdir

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
    PRICING = {"prompt": "0.00000007", "completion": "0.00000028"}      # the default matrix model's price, per token

    def __init__(self, tmp: Path, mode="ok", sse_delay=0.01, endpoints=None, zdr=None, args=()):
        self.port = runtime.free_port()
        if endpoints is not None:     # an endpoint that names no price is listed at the matrix model's price
            endpoints = [{"pricing": self.PRICING, **e} for e in endpoints]
        self.reqlog = Path(tmp) / f"or-requests-{self.port}.jsonl"
        self.reqlog.write_text("")
        self.proc = subprocess.Popen([sys.executable, str(HERE / "fake_openrouter.py"), "--port", str(self.port), "--reqlog", str(self.reqlog),
                                      "--mode", mode, "--sse-delay", str(sse_delay),
                                      *(["--endpoints", json.dumps(endpoints)] if endpoints is not None else []),
                                      *(["--zdr", json.dumps(zdr)] if zdr is not None else []), *map(str, args)],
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


BUDGET = {"total_usd": 4.75, "session_usd": 3.0, "week_usd": 15.0}


def spend_args(dir_: Path, **over) -> dict:
    """The ledger, usage and budget files a remote bridge host needs, for a test that starts the host itself (Sandbox.bridge kwargs)."""
    from model_bench.ledger import RunBudget
    rb = dict(run="run-1", cell="m/openrouter/a", task="t1", session="s1", total=4.75, session_cap=3.0, week=15.0, run_cap=0.05, max_requests=30, retries=0)
    rb.update(over)
    d = Path(dir_)
    budget = d / "budget.json"
    budget.write_text(RunBudget(**rb).to_json())
    return {"ledger": d / "spend.jsonl", "usage": d / "usage.jsonl", "budget": budget}


def spend_argv(dir_: Path, **over) -> list:
    """The same as host argv, for a test that runs `bridge.py host` itself."""
    a = spend_args(dir_, **over)
    return ["--ledger", str(a["ledger"]), "--usage", str(a["usage"]), "--budget", str(a["budget"])]


def or_matrix_text(upstream: str, models=None, agents=None, runtime_extra="", budget=BUDGET) -> str:
    """A matrix with one openrouter runtime (pointing at the stub over plain http, loopback), `models` (dicts: id, name, tag,
    quant, lane, price; a key set to None is left out of the matrix) and `agents` (dicts: id, mode, extra argv text, tasks).
    Every field a test does not name takes the plain public default."""
    t = ""
    if budget is not None:
        t += "[budget]\n" + "".join(f"{k} = {v}\n" for k, v in budget.items()) + "\n"
    t += f"""[[runtime]]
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
        if m.get("reserve"):
            t += f'reserve = "{m["reserve"]}"\n'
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


class NoLocalReadings:
    """A probe that records every use: a remote cell must make none."""

    def __init__(self):
        self.touched = []

    def readings(self, *a, **k):
        self.touched.append("readings")
        raise AssertionError("a remote cell read the machine")

    def vram_used_mib(self):
        self.touched.append("vram_used_mib")
        raise AssertionError("a remote cell read VRAM")


class RemoteBenchCase(unittest.TestCase):
    """The real CLI, runner, sandbox and bridge against the OpenRouter stub; fake agent; no network. Holds no tests itself."""

    def setUp(self):
        self.tmp = tmpdir()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.repo, self.base, self.ref = make_repo(self.tmp)
        self.task_dir = make_task(self.tmp, self.repo, self.base, self.ref, timeout_s=20, max_turns=10)
        self.keyfile, self.key = make_key(self.tmp)
        env = {"MODEL_BENCH_STATE": str(self.tmp / "state"), "MODEL_BENCH_PUBLIC_TASKS": str(self.tmp / "tasks"),
               "MODEL_BENCH_PRIVATE_TASKS": str(self.tmp / "none"), KEY_ENV: str(self.keyfile)}
        p = mock.patch.dict(os.environ, env)
        p.start()
        self.addCleanup(p.stop)
        self.lines = []

    def fake(self, **kw):
        f = FakeOpenRouter(self.tmp, **kw)
        self.addCleanup(f.stop)
        return f

    def agent(self, mode="reference", extra='"--hit", '):
        """One fake-agent entry: applies the reference patch (mode 'reference') after its `extra` flags."""
        return {"mode": mode, "extra": f'"--patch", "{self.task_dir / "reference.patch"}", {extra}', "tasks": str(self.tmp / "tasks")}

    def run_bench(self, fake, models=None, agents=None, probe=None, cells=None, argv=(), ledger_flag=True, **matrix_kw):
        mf = self.tmp / "matrix.toml"
        agents = agents or [self.agent()]
        mf.write_text(or_matrix_text(fake.upstream, models, agents, **matrix_kw))
        probe = probe or NoLocalReadings()
        rc = cli.main(["run", "--matrix", str(mf), "--repeat", "1", *(["--cells", *cells] if cells else []),
                      *(["--ledger-path", str(self.tmp / "state" / "spend.jsonl")] if ledger_flag else []), *argv], probe=probe, out=self.lines.append)
        return rc, record.read_records(self.tmp / "state" / "runs.jsonl"), probe
