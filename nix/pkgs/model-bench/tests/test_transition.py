"""Cell transitions: when a cell ends the bench unloads what it loaded and WAITS until the runtime says it is
gone and nvidia-smi is back near the level it saw before. The next cell's first preflight must not see the
previous cell's model (Ollama's runner is the `ollama` user's, so nvidia-smi names it `[No data]` and it
counted as foreign, and its VRAM made the RAM check think the model would spill).

The runtime is the local HTTP stub run as a standing service (like the real Ollama), so what one cell loads
is still there when the next cell starts unless the bench waits for it."""
import os
import subprocess
import sys
import time
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

from model_bench import cli, record, runtime
from tests.helpers import make_repo, make_task, tmpdir
from tests.test_e2e import AGENT, FakeProbe, PY, SERVER


class VramProbe(FakeProbe):
    """Machine readings whose GPU numbers follow the stub: the VRAM file the stub writes, and, while a model
    is resident, an `[No data]` process holding it (what nvidia-smi says about another user's process)."""

    def __init__(self, vramfile: Path):
        super().__init__()
        self.vramfile = vramfile

    def vram_used_mib(self):
        try:
            return int(self.vramfile.read_text())
        except (OSError, ValueError):
            return 400

    def readings(self, store, window_s, probe_mib=512):
        r = super().readings(store, window_s, probe_mib)
        v = self.vram_used_mib()
        r["gpu"]["vram_used_mib"] = v
        r["gpu_processes"] = [{"pid": 4242, "name": "[No data]", "mib": v}] if v > 1000 else []
        return r


class Transition(unittest.TestCase):
    def setUp(self):
        self.tmp = tmpdir()
        repo, base, ref = make_repo(self.tmp)
        self.task_dir = make_task(self.tmp, repo, base, ref, timeout_s=3, max_turns=4)
        env = {"MODEL_BENCH_STATE": str(self.tmp / "state"), "MODEL_BENCH_PUBLIC_TASKS": str(self.tmp / "tasks"),
               "MODEL_BENCH_PRIVATE_TASKS": str(self.tmp / "none")}
        p = mock.patch.dict(os.environ, env)
        p.start()
        self.addCleanup(p.stop)
        self.vramfile = self.tmp / "vram"
        self.lines = []

    def serve(self, *extra):
        port = runtime.free_port()
        proc = subprocess.Popen([PY, SERVER, "--mode", "ollama", "--port", str(port), "--vramfile", str(self.vramfile), *extra],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.addCleanup(lambda: (proc.kill(), proc.wait()))
        for _ in range(100):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{port}/api/version", timeout=1).read()
                return port
            except OSError:
                time.sleep(0.05)
        self.fail("stub did not come up")

    def run_two_cells(self, port, settle_s):
        patch = self.task_dir / "reference.patch"
        agent = lambda aid: f'''
[[agent]]
id = "{aid}"
kind = "generic"
turns = "pi-json"
ro_paths = ["{self.tmp / 'tasks'}"]
launch = ["{PY}", "{AGENT}", "--mode", "reference", "--endpoint", "{{endpoint}}", "--workdir", "{{workdir}}", "--patch", "{patch}", "{{prompt}}"]
'''
        mf = self.tmp / "matrix.toml"
        mf.write_text(f'''[preflight]
window_s = 0.0
settle_timeout_s = {settle_s}

[[model]]
id = "fake-model"
quant = "Q4"
names = {{ "ollama" = "fake:tag" }}

[[runtime]]
id = "ollama"
kind = "ollama"
endpoint = "http://127.0.0.1:{port}"
health = "/api/version"
load_timeout_s = 20
''' + agent("first") + agent("second"))
        rc = cli.main(["run", "--matrix", str(mf), "--repeat", "1"], probe=VramProbe(self.vramfile), out=self.lines.append)
        recs = record.read_records(self.tmp / "state" / "runs.jsonl")
        return rc, {r["stack"]["agent"]["id"]: r for r in recs}

    def test_the_next_cell_is_not_refused_for_the_previous_cells_vram(self):
        port = self.serve("--unload-delay", "1.0")      # the model really leaves a second after the unload call
        rc, by = self.run_two_cells(port, settle_s=20)
        self.assertEqual({k: v["outcome"]["status"] for k, v in by.items()}, {"first": "pass", "second": "pass"}, self.lines)
        self.assertEqual(by["second"]["preflight"], {"ok": True, "reasons": []})
        self.assertEqual(by["second"]["env"]["vram_used_mib_before"], 400)    # the first cell's 9000 MiB were gone

    def test_a_runtime_that_never_frees_the_model_refuses_the_next_cell_with_the_reason(self):
        port = self.serve("--never-unload")
        rc, by = self.run_two_cells(port, settle_s=1)
        self.assertEqual(by["first"]["outcome"]["status"], "pass")
        second = by["second"]
        self.assertEqual(second["outcome"]["status"], "refused")
        self.assertFalse(second["preflight"]["ok"])
        why = " ".join(second["preflight"]["reasons"])
        self.assertIn("did not free", why)
        self.assertIn("fake:tag", why)                   # what the runtime still reports as loaded
        self.assertIn("first", why)                      # which cell left it behind
        self.assertEqual(second["outcome"]["gates"], [])  # nothing was run, nothing mis-measured

    def test_vram_that_stays_high_after_the_runtime_says_gone_is_also_a_refusal(self):
        port = self.serve("--unload-delay", "0.1", "--leak")    # /api/ps is empty, but nvidia-smi still shows 9000 MiB
        rc, by = self.run_two_cells(port, settle_s=1)
        self.assertEqual(by["second"]["outcome"]["status"], "refused")
        self.assertRegex(" ".join(by["second"]["preflight"]["reasons"]), r"VRAM.*9000 MiB.*400 MiB")


class WhoHoldsTheVram(unittest.TestCase):
    """Seen 2026-12-10: another session's `llm` call loaded an Ollama model onto the GPU, and the bench's warning named the cell
    that had just ended ("did not free its VRAM"). The reason must name whoever actually holds the memory."""

    def reason(self, procs, cell="qwen4/llama-server/pi"):
        from model_bench.runner import vram_reason
        return vram_reason(cell, used=9911, floor=527, tol=512, procs=procs, own_pids=(), allow_names=())

    def test_a_foreign_process_holding_the_vram_is_named_and_the_cell_is_not_blamed(self):
        why = self.reason([{"pid": 208507, "name": "/usr/local/lib/ollama/llama-server", "mib": 9396}])
        self.assertIn("208507", why)
        self.assertIn("ollama", why)
        self.assertIn("9911", why)
        self.assertNotIn("did not free", why)

    def test_with_no_foreign_process_the_cell_is_still_blamed(self):
        why = self.reason([])
        self.assertIn("did not free", why)
        self.assertIn("qwen4/llama-server/pi", why)
        self.assertIn("9911", why)
        self.assertIn("527", why)

    def test_an_unreadable_process_list_falls_back_to_blaming_the_cell(self):
        self.assertIn("did not free", self.reason(None))

    def test_the_benchs_own_runtime_is_not_foreign(self):
        from model_bench.runner import vram_reason
        procs = [{"pid": 4242, "name": "/opt/llama/bin/llama-server", "mib": 9000}]
        why = vram_reason("c", used=9911, floor=527, tol=512, procs=procs, own_pids={4242}, allow_names=())
        self.assertIn("did not free", why)


class WaitGone(unittest.TestCase):
    def test_a_llama_server_process_that_is_still_alive_is_reported(self):
        from model_bench.runtime import LlamaServer
        rt = LlamaServer({"endpoint": "http://127.0.0.1:{port}", "health": "/health", "launch": ["x", "{model}"]},
                         "/m.gguf", {"temperature": 0, "seed": 1}, Path("/nonexistent"))
        p = subprocess.Popen(["sleep", "30"])
        self.addCleanup(lambda: (p.kill(), p.wait()))
        rt.proc = p
        why = rt.wait_gone(0.3)
        self.assertIn(f"pid {p.pid}", why)
        rt.proc = None
        self.assertIsNone(rt.wait_gone(0.3))


if __name__ == "__main__":
    unittest.main()
