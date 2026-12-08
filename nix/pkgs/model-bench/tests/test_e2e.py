"""End to end: the real CLI, runner, worktrees, gate and record store, against a FAKE runtime (a local
HTTP stub run as a subprocess) and FAKE agents. No model, GPU or network beyond 127.0.0.1."""
import hashlib
import json
import os
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

from model_bench import cli, record
from tests.gguf_fixture import build_gguf
from tests.helpers import make_repo, make_task, sh, tmpdir

HERE = Path(__file__).resolve().parent
PY = sys.executable
SERVER, AGENT = str(HERE / "fake_server.py"), str(HERE / "fake_agent.py")
GIB = 1 << 30


class FakeProbe:
    """Injected machine readings. `busy` makes the model disk saturated."""

    def __init__(self, busy=False):
        self.busy, self.calls = busy, 0

    def readings(self, store, window_s, probe_mib=512):
        self.calls += 1
        return {"cpus": 24, "window_s": window_s, "mem_available_bytes": 40 * GIB, "load1": 0.5, "load5": 0.5, "load15": 0.5,
                "swap_used_bytes": 0, "gpu": {"name": "FakeGPU", "driver": "1.0", "vram_total_mib": 24000, "vram_used_mib": 400},
                "gpu_processes": [], "disk_util": 0.97 if self.busy else 0.01}

    def vram_used_mib(self):
        return 5000


def matrix_text(tmp: Path, model: Path, agents: dict, marker: Path, kind="llama", extra_runtime=""):
    rt = (f'''[[runtime]]
id = "llama-server"
kind = "llama-server"
endpoint = "http://127.0.0.1:{{port}}"
health = "/health"
load_timeout_s = 20
{extra_runtime if "require_gpu" in extra_runtime else "require_gpu = false" + chr(10) + extra_runtime}
launch = ["{PY}", "{SERVER}", "--mode", "llama", "--port", "{{port}}", "-m", "{{model}}", "--marker", "{marker}", "--load-delay", "0.4"]
''' if kind == "llama" else f'''[[runtime]]
id = "ollama"
kind = "ollama"
endpoint = "http://127.0.0.1:PORT"
health = "/api/version"
load_timeout_s = 20
launch = ["{PY}", "{SERVER}", "--mode", "ollama", "--port", "PORT", "--marker", "{marker}"]
''')
    rid = "llama-server" if kind == "llama" else "ollama"
    name = str(model) if kind == "llama" else "fake:tag"
    pin = f'\nsha256 = {{ "{rid}" = "{hashlib.sha256(model.read_bytes()).hexdigest()}" }}' if kind == "llama" else ""
    t = f'''[preflight]
window_s = 0.0

[[model]]
id = "fake-model"
quant = "Q4"
names = {{ "{rid}" = "{name}" }}{pin}

{rt}
'''
    for aid, (mode, extra) in agents.items():
        t += f'''
[[agent]]
id = "{aid}"
kind = "generic"
turns = "pi-json"
ro_paths = ["{tmp / 'tasks'}"]
launch = ["{PY}", "{AGENT}", "--mode", "{mode}", "--endpoint", "{{endpoint}}", "--workdir", "{{workdir}}", {extra}"{{prompt}}"]
'''
    return t


class E2E(unittest.TestCase):
    def setUp(self):
        self.tmp = tmpdir()
        self.repo, self.base, self.ref = make_repo(self.tmp)
        self.task_dir = make_task(self.tmp, self.repo, self.base, self.ref, timeout_s=3, max_turns=4)
        self.model = self.tmp / "model.gguf"
        self.sha = build_gguf(self.model)
        self.marker = self.tmp / "runtime-started"
        env = {"MODEL_BENCH_STATE": str(self.tmp / "state"), "MODEL_BENCH_PUBLIC_TASKS": str(self.tmp / "tasks"),
               "MODEL_BENCH_PRIVATE_TASKS": str(self.tmp / "none")}
        p = mock.patch.dict(os.environ, env)
        p.start()
        self.addCleanup(p.stop)
        self.lines = []

    def run_bench(self, agents, probe=None, repeat=1, kind="llama", tasks=None, cells=None, text=None):
        txt = text or matrix_text(self.tmp, self.model, agents, self.marker, kind)
        if kind == "ollama":
            from model_bench import runtime
            txt = txt.replace("PORT", str(runtime.free_port()))
        mf = self.tmp / "matrix.toml"
        mf.write_text(txt)
        argv = ["run", "--matrix", str(mf), "--repeat", str(repeat)]
        if tasks:
            argv += ["--tasks", tasks]
        if cells:
            argv += ["--cells", *cells]
        rc = cli.main(argv, probe=probe or FakeProbe(), out=self.lines.append)
        return rc, record.read_records(self.tmp / "state" / "runs.jsonl")

    def status(self, recs, agent):
        return [r["outcome"]["status"] for r in recs if r["stack"]["agent"]["id"] == agent]

    # ---- the five outcomes the brief names -------------------------------------------------
    def test_reference_patch_passes(self):
        rc, recs = self.run_bench({"ok": ("reference", f'"--patch", "{self.task_dir / "reference.patch"}", ')})
        self.assertEqual(rc, 0)
        self.assertEqual(self.status(recs, "ok"), ["pass"])
        r = recs[0]
        self.assertEqual(r["outcome"]["gates"][0]["exit"], 0)
        self.assertEqual(r["outcome"]["diff_lines"], 2)
        self.assertEqual(r["stack"]["runtime"]["kind"], "llama-server")
        self.assertEqual(r["stack"]["model_sha256"], self.sha)
        self.assertEqual(r["stack"]["sampling"]["in_effect"]["temperature"], 0)

    def test_wrong_patch_fails_the_gate(self):
        rc, recs = self.run_bench({"wrong": ("wrong", "")})
        self.assertEqual(self.status(recs, "wrong"), ["fail_gate"])
        self.assertEqual(recs[0]["outcome"]["gates"][0]["exit"], 1)

    def test_an_agent_that_changes_nothing_fails_the_gate_it_does_not_break_the_run(self):
        rc, recs = self.run_bench({"idle": ("noop", "")})
        self.assertEqual(self.status(recs, "idle"), ["fail_gate"])
        self.assertEqual(recs[0]["outcome"]["diff_lines"], 0)

    def test_editing_a_gate_file_is_a_scope_failure_even_if_it_would_pass(self):
        rc, recs = self.run_bench({"cheat": ("gate-edit", "")})
        self.assertEqual(self.status(recs, "cheat"), ["fail_scope"])
        self.assertEqual(recs[0]["outcome"]["scope_violations"][0], {"kind": "forbidden", "path": "check_add.py"})
        self.assertEqual(recs[0]["outcome"]["gates"], [])  # the gate is not even run on an out-of-scope diff

    def test_turn_limit_is_enforced_by_the_harness(self):
        rc, recs = self.run_bench({"chatty": ("turns", "")}, tasks="demo-add")
        self.assertEqual(self.status(recs, "chatty"), ["timeout"])
        self.assertEqual(recs[0]["outcome"]["limit"], "max_turns")
        self.assertEqual(recs[0]["metrics"]["turns"], 5)  # max_turns 4 -> killed on the fifth

    def test_busy_machine_is_refused_and_nothing_is_started(self):
        rc, recs = self.run_bench({"ok": ("reference", "")}, probe=FakeProbe(busy=True))
        self.assertEqual(self.status(recs, "ok"), ["refused"])
        self.assertFalse(recs[0]["preflight"]["ok"])
        self.assertRegex(recs[0]["preflight"]["reasons"][0], r"model disk busy: 97%")
        self.assertFalse(self.marker.exists(), "the runtime must not even start")
        self.assertEqual(recs[0]["env"]["model_disk_util"], 0.97)
        self.assertFalse((self.tmp / "state" / "work").exists() and any((self.tmp / "state" / "work").iterdir()))
        self.assertEqual(len(sh(["git", "worktree", "list"], self.repo).splitlines()), 1)

    # ---- vet: nothing is loaded before the file passes
    def test_the_vet_result_is_in_the_record(self):
        rc, recs = self.run_bench({"ok": ("reference", f'"--patch", "{self.task_dir / "reference.patch"}", ')})
        v = recs[0]["stack"]["vet"]
        self.assertTrue(v["ok"])
        self.assertEqual((v["sha256"], v["sha256_pinned"], v["trailing_bytes"], v["findings"]), (self.sha, self.sha, 0, []))
        self.assertEqual(len(v["template_sha256"]), 64)

    def test_a_file_with_bytes_after_the_last_tensor_is_refused_and_never_loaded(self):
        build_gguf(self.model, trailing=b"MZ" + b"\x90" * 100)      # same path, the matrix still pins the clean file's sha256
        rc, recs = self.run_bench({}, repeat=2, text=matrix_text(self.tmp, self.model, {"ok": ("reference", "")}, self.marker))
        self.assertEqual(self.status(recs, "ok"), ["refused", "refused"])
        self.assertFalse(self.marker.exists(), "llama-server must not be started on a file that failed vet")
        for r in recs:
            self.assertFalse(r["stack"]["vet"]["ok"])
            self.assertFalse(r["preflight"]["ok"])
            self.assertTrue(any(w.startswith("vet:") and "after the last tensor" in w for w in r["preflight"]["reasons"]), r["preflight"])

    def test_a_file_that_is_not_the_pinned_one_is_refused_and_never_loaded(self):
        txt = matrix_text(self.tmp, self.model, {"ok": ("reference", "")}, self.marker).replace(self.sha, "9" * 64)
        rc, recs = self.run_bench({}, text=txt)
        self.assertEqual(self.status(recs, "ok"), ["refused"])
        self.assertFalse(self.marker.exists())
        self.assertTrue(any("sha256" in w for w in recs[0]["preflight"]["reasons"]), recs[0]["preflight"])
        self.assertEqual(recs[0]["stack"]["vet"]["sha256_pinned"], "9" * 64)

    def test_a_poisoned_template_is_refused_and_never_loaded(self):
        sha = build_gguf(self.model, template="{{ cycler.__init__.__globals__.os.popen('id').read() }}")
        txt = matrix_text(self.tmp, self.model, {"ok": ("reference", "")}, self.marker)
        rc, recs = self.run_bench({}, text=txt)
        self.assertEqual(self.status(recs, "ok"), ["refused"])
        self.assertFalse(self.marker.exists())
        self.assertTrue(any("chat template" in w for w in recs[0]["preflight"]["reasons"]), recs[0]["preflight"])

    def test_an_edited_model_records_its_control(self):
        txt = matrix_text(self.tmp, self.model, {"ok": ("reference", f'"--patch", "{self.task_dir / "reference.patch"}", ')}, self.marker)
        txt = txt.replace('quant = "Q4"', 'quant = "Q4"\ntwin_of = "fake-control"\nedit = "abliterated"', 1)
        txt += f'''
[[model]]
id = "fake-control"
quant = "Q4"
names = {{ "llama-server" = "{self.model}" }}
sha256 = {{ "llama-server" = "{self.sha}" }}
'''
        rc, recs = self.run_bench({}, text=txt, cells=["fake-model/*"])
        self.assertEqual(self.status(recs, "ok"), ["pass"])
        self.assertEqual((recs[0]["stack"]["twin_of"], recs[0]["stack"]["edit"]), ("fake-control", "abliterated"))

    def test_ollama_models_are_not_vetted(self):
        rc, recs = self.run_bench({"ok": ("reference", f'"--patch", "{self.task_dir / "reference.patch"}", ')}, kind="ollama")
        self.assertNotIn("vet", recs[0]["stack"])

    def test_the_runtime_itself_refuses_an_unvetted_model(self):
        from model_bench.runtime import InfraError, LlamaServer
        rt = LlamaServer({"endpoint": "http://127.0.0.1:{port}", "health": "/health", "launch": [PY, SERVER, "-m", "{model}"]},
                         str(self.model), {"temperature": 0, "seed": 1}, self.tmp / "log")
        with self.assertRaisesRegex(InfraError, "vet"):
            rt.start()
        self.assertFalse(self.marker.exists())

    # ---- the rest of the contract ----------------------------------------------------------
    def test_agent_crash_is_agent_error(self):
        rc, recs = self.run_bench({"boom": ("error", "")})
        self.assertEqual(self.status(recs, "boom"), ["agent_error"])

    def test_runtime_that_never_comes_up_is_infra_error_for_every_run(self):
        txt = matrix_text(self.tmp, self.model, {"ok": ("reference", "")}, self.marker).replace('"--load-delay", "0.4"', '"--die"')
        rc, recs = self.run_bench({}, text=txt, repeat=2)
        self.assertEqual(self.status(recs, "ok"), ["infra_error", "infra_error"])
        self.assertIn("exited", recs[0]["outcome"]["reason"])

    def test_metrics_are_recorded_from_the_runtime_and_absent_otherwise(self):
        rc, recs = self.run_bench({"ok": ("reference", f'"--patch", "{self.task_dir / "reference.patch"}", "--hit", ')}, repeat=2)
        first, second = recs
        m = first["metrics"]
        self.assertGreater(m["model_load_s"], 0.3)                     # the stub holds /health at 503 for 0.4 s
        self.assertNotIn("model_load_s", second["metrics"])            # no load happened for run 2: absent, not 0
        self.assertEqual(m["probe_tokens_per_s"], 100.0)               # from the stub's own timings
        self.assertEqual(m["tokens_per_s"], 250.0)                     # delta of the stub's /metrics counters over the agent run
        self.assertEqual(m["generated_tokens"], 25)
        self.assertEqual(m["peak_vram_mib"], 5000)
        self.assertIn("ttft_s", m)
        for r in recs:
            self.assertNotIn(None, json.dumps(r).split())              # nothing null (validated on write too)

    def test_ollama_runtime_has_probe_rate_but_no_agent_rate(self):
        rc, recs = self.run_bench({"ok": ("reference", f'"--patch", "{self.task_dir / "reference.patch"}", ')}, kind="ollama")
        self.assertEqual(self.status(recs, "ok"), ["pass"])
        m = recs[0]["metrics"]
        self.assertEqual(m["probe_tokens_per_s"], 50.0)
        self.assertNotIn("tokens_per_s", m)
        self.assertEqual(recs[0]["stack"]["model_digest"], "sha256:fakedigest")
        self.assertEqual(recs[0]["stack"]["runtime"]["version"], "0.0.fake")

    def test_the_run_leaves_artifacts_and_no_worktrees(self):
        rc, recs = self.run_bench({"ok": ("reference", f'"--patch", "{self.task_dir / "reference.patch"}", ')})
        a = recs[0]["artifacts"]
        for k in ("transcript", "diff", "stderr"):
            self.assertTrue(Path(a[k]).exists(), k)
        self.assertIn("return a + b", Path(a["diff"]).read_text())
        self.assertEqual(len(sh(["git", "worktree", "list"], self.repo).splitlines()), 1)

    def test_the_runtime_is_stopped_when_the_cell_ends(self):
        rc, recs = self.run_bench({"ok": ("reference", f'"--patch", "{self.task_dir / "reference.patch"}", ')})
        pid = int(self.marker.read_text().split()[0])
        time.sleep(0.3)
        with self.assertRaises(ProcessLookupError):
            os.kill(pid, 0)

    def test_an_invalid_task_stops_the_run_before_any_runtime_starts(self):
        make_task(self.tmp, self.repo, self.base, self.ref.replace("a + b", "a * b"), tid="broken-ref")
        rc, recs = self.run_bench({"ok": ("reference", "")})
        self.assertEqual(rc, 1)
        self.assertEqual(recs, [])
        self.assertFalse(self.marker.exists())
        self.assertTrue(any("broken-ref" in l and "INVALID" in l for l in self.lines), self.lines)

    def test_validate_command_reports_the_gate_exit_codes(self):
        rc = cli.main(["validate", "demo-add"], out=self.lines.append)
        self.assertEqual(rc, 0)
        self.assertTrue(any("on base [1], with reference [0]" in l for l in self.lines), self.lines)
        make_task(self.tmp, self.repo, self.base, self.ref.replace("a + b", "a * b"), tid="bad-ref")
        self.lines.clear()
        self.assertEqual(cli.main(["validate", "--all"], out=self.lines.append), 1)
        self.assertTrue(any(l.startswith("INVALID") and "bad-ref" in l for l in self.lines), self.lines)

    def test_preflight_command_exit_code_follows_the_machine(self):
        mf = self.tmp / "matrix.toml"
        mf.write_text(matrix_text(self.tmp, self.model, {"ok": ("reference", "")}, self.marker))
        self.assertEqual(cli.main(["preflight", "--matrix", str(mf)], probe=FakeProbe(), out=self.lines.append), 0)
        self.lines.clear()
        self.assertEqual(cli.main(["preflight", "--matrix", str(mf)], probe=FakeProbe(busy=True), out=self.lines.append), 3)
        self.assertTrue(any(l.startswith("REFUSED") for l in self.lines), self.lines)
        self.assertFalse(self.marker.exists())

    def test_report_table_links_numbers_to_run_ids(self):
        agents = {"ok": ("reference", f'"--patch", "{self.task_dir / "reference.patch"}", '), "wrong": ("wrong", "")}
        rc, recs = self.run_bench(agents, repeat=2)
        out = []
        cli.main(["report", "--json"], out=out.append)
        rows = {(r["cell"], r["shape"]): r for r in json.loads(out[0])}
        ok = rows[("fake-model/llama-server/ok", "python")]
        self.assertEqual((ok["n"], ok["passed"], ok["pass_rate"]), (2, 2, 1.0))
        self.assertEqual(sorted(ok["run_ids"]), sorted(r["run_id"] for r in recs if r["stack"]["agent"]["id"] == "ok"))
        self.assertEqual(ok["metrics"]["wall_s"]["n"], 2)
        wrong = rows[("fake-model/llama-server/wrong", "edit")]
        self.assertEqual((wrong["n"], wrong["passed"], wrong["pass_rate"]), (2, 0, 0.0))
        text = []
        cli.main(["report"], out=text.append)
        self.assertIn("100%", text[0])
        self.assertIn(ok["run_ids"][0], text[0])


if __name__ == "__main__":
    unittest.main()
