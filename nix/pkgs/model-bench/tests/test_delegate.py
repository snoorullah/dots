"""`model-bench delegate`: one ad-hoc task, the pi agent in the bench's sandbox, a diff handed back. Fake runtime, fake agent, fake
OpenRouter: no model, no GPU, no network beyond 127.0.0.1."""
import hashlib
import json
import os
import socket
import subprocess
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

from model_bench import cli, delegate, ledger, matrix as mx, record
from tests.helpers import make_repo, sh, tmpdir
from tests.or_helpers import KEY_ENV, RemoteBenchCase, or_matrix_text
from tests.test_e2e import FakeProbe, matrix_text

PROMPT = "Fix lib.add so it adds. Change only lib.py."


def apply_line(lines):
    return next(l for l in reversed(lines) if l.lstrip().startswith("apply"))


class DelegateCase(unittest.TestCase):
    """Local cells: an Ollama stub and the fake agent."""

    def setUp(self):
        self.tmp = tmpdir()
        self.repo, self.base, self.ref = make_repo(self.tmp)
        self.patch = self.tmp / "tasks" / "ref.patch"      # the matrix binds this directory read-only for the agent
        self.patch.parent.mkdir(exist_ok=True)
        self.patch.write_text(self.ref)
        self.marker = self.tmp / "runtime-started"
        env = {"MODEL_BENCH_STATE": str(self.tmp / "state"), "MODEL_BENCH_PUBLIC_TASKS": str(self.tmp / "none"),
               "MODEL_BENCH_PRIVATE_TASKS": str(self.tmp / "none")}
        p = mock.patch.dict(os.environ, env)
        p.start()
        self.addCleanup(p.stop)
        self.lines = []

    def agents(self, mode="reference"):
        return {"ok": (mode, f'"--patch", "{self.patch}", ')}

    def delegate(self, argv=(), probe=None, agents=None, prompt=PROMPT, text=None):
        from model_bench import runtime
        txt = text or matrix_text(self.tmp, self.tmp / "unused.gguf", agents or self.agents(), self.marker, "ollama")
        mf = self.tmp / "matrix.toml"
        mf.write_text(txt.replace("PORT", str(runtime.free_port())))
        base = ["delegate", "--repo", str(self.repo), "--matrix", str(mf), "--cell", "fake-model/ollama/ok", "--max-turns", "10", "--timeout", "20"]
        rc = cli.main([*base, *argv, *([] if "--prompt-file" in argv else ["--prompt", prompt])], probe=probe or FakeProbe(), out=self.lines.append)
        return rc, record.read_records(self.tmp / "state" / "runs.jsonl")

    def test_a_local_run_returns_a_diff_and_exits_0(self):
        rc, recs = self.delegate()
        self.assertEqual(rc, 0, self.lines)
        (r,) = recs
        self.assertEqual((r["kind"], r["outcome"]["status"]), ("delegate", "pass"))
        self.assertEqual(r["outcome"]["files"], ["lib.py"])
        self.assertEqual(r["outcome"]["diff_lines"], 2)
        diff = Path(r["artifacts"]["diff"])
        self.assertTrue(diff.is_absolute() and diff.read_text().startswith("diff --git"))
        self.assertTrue((Path(r["artifacts"]["dir"]) / "transcript.jsonl").exists())
        self.assertEqual(self.lines[-1].strip(), f"apply     git -C {self.repo} apply {diff}")
        self.assertEqual(self.lines[-2].strip(), f"diff.patch {diff}")
        sh(["git", "-C", str(self.repo), "apply", "--check", str(diff)], self.tmp)        # the printed command would work
        self.assertEqual(sh(["git", "status", "--porcelain"], self.repo), "", "delegate never touches the repo itself")

    def test_the_record_holds_the_prompts_hash_never_the_prompt(self):
        rc, recs = self.delegate()
        sha = hashlib.sha256(PROMPT.encode()).hexdigest()
        self.assertEqual((recs[0]["prompt_sha256"], recs[0]["task_hash"]), (sha, sha))
        self.assertEqual(recs[0]["base"], self.base)
        self.assertNotIn("Fix lib.add", (self.tmp / "state" / "runs.jsonl").read_text())

    def test_job_fields_are_written_with_the_run(self):
        rc, recs = self.delegate(["--task-ref", "TASK-2026-00001", "--task-kind", "fix"])
        self.assertEqual(rc, 0, self.lines)
        (r,) = recs
        self.assertRegex(r["job_id"], r"^job-\d{8}T\d{6}Z-[0-9a-f]{8}$")
        self.assertEqual((r["attempt"], r["task_ref"], r["task_kind"], r["route_reason_code"]), (1, "TASK-2026-00001", "fix", "chosen"))
        self.assertIsInstance(r["queue_wait_s"], float)
        self.assertNotIn("sess", r)                       # no work session was given: nothing is invented

    def test_no_task_flags_leave_those_keys_out_and_a_bad_task_ref_is_refused(self):
        rc, (r,) = self.delegate()
        self.assertEqual(rc, 0, self.lines)
        self.assertFalse({"task_ref", "task_kind"} & set(r))
        self.assertEqual(self.delegate(["--task-ref", "has space"])[0], 2)

    def test_route_code_names_every_reason(self):
        for text, code in (("chosen: --tier cloud", "chosen"), ("the local preflight passes now", "local_ok"),
                           ("local attempt x was refused: y", "local_failed"), ("no local cell: z", "no_local_cell"),
                           ("local preflight fails now: ollama is already serving another model: m", "gpu_held"),
                           ("local preflight fails now: load average 14.84 above 12.00 (0.5 per CPU x 24); foreign GPU process pid 1 (x) holds 9 MiB, limit 0", "gpu_held"),
                           ("local preflight fails now: load average 14.84 above 12.00", "load_avg"),
                           ("not enough RAM: 1 MiB available", "ram"), ("model disk busy: 90% utilised", "disk"),
                           ("ollama is not answering at http://x", "ollama_down"), ("sandbox unusable: no bwrap", "sandbox"), ("something new", "other")):
            self.assertEqual(delegate.route_code(text), code, text)

    def test_a_prompt_file_works_and_a_huge_prompt_is_refused(self):
        pf = self.tmp / "p.txt"
        pf.write_text(PROMPT)
        rc, recs = self.delegate(["--prompt-file", str(pf)])
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual(recs[0]["prompt_sha256"], hashlib.sha256(PROMPT.encode()).hexdigest())
        rc, recs = self.delegate(prompt="x" * 200_000)
        self.assertEqual(rc, 2)
        self.assertEqual(len(recs), 1, "nothing was run")

    def test_the_base_ref_is_resolved_to_a_sha(self):
        (self.repo / "NOTES.md").write_text("later\n")
        sh(["git", "add", "-A"], self.repo)
        sh(["git", "-c", "commit.gpgsign=false", "commit", "-q", "-m", "later"], self.repo)
        rc, recs = self.delegate(["--base", "HEAD~1"])
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual(recs[0]["base"], self.base)

    def test_a_failing_gate_makes_the_exit_non_zero_and_keeps_the_diff(self):
        rc, recs = self.delegate(["--gate", f"{sys.executable} -c 'import sys; sys.exit(1)'"])
        self.assertNotEqual(rc, 0)
        r = recs[0]
        self.assertEqual(r["outcome"]["status"], "fail_gate")
        self.assertEqual(r["outcome"]["gate_result"], "fail")
        self.assertTrue(Path(r["artifacts"]["diff"]).read_text())
        self.assertFalse([l for l in self.lines if l.lstrip().startswith("apply")], "no apply command for a diff the gate rejected")

    def test_a_passing_gate_runs_on_the_result_and_is_recorded(self):
        gate = f"{sys.executable} -c 'import lib; assert lib.add(2, 3) == 5'"
        rc, recs = self.delegate(["--gate", gate])
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual((recs[0]["outcome"]["gate_result"], recs[0]["outcome"]["gates"][0]["exit"]), ("pass", 0))
        rc, recs = self.delegate(["--gate", f"{sys.executable} -c 'import lib; assert lib.add(2, 3) == 6'"])
        self.assertNotEqual(rc, 0)

    def test_a_run_that_changes_nothing_exits_non_zero(self):
        rc, recs = self.delegate(agents=self.agents("noop"))
        self.assertEqual(rc, 1)
        self.assertEqual(recs[0]["outcome"]["status"], "agent_error")
        self.assertIn("changed nothing", recs[0]["outcome"]["reason"])

    def test_a_symlink_in_the_diff_is_never_handed_back(self):
        rc, recs = self.delegate(agents={"ok": ("git-symlink", '"--link-target", "/etc/passwd", ')})
        self.assertNotEqual(rc, 0)
        self.assertEqual(recs[0]["outcome"]["status"], "fail_scope")

    def test_a_busy_machine_is_refused_with_the_reason(self):
        rc, recs = self.delegate(probe=FakeProbe(busy=True))
        self.assertEqual(rc, 3)
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertTrue(any("model disk busy" in l for l in self.lines), self.lines)
        self.assertNotIn("transcript", recs[0]["artifacts"], "the agent never ran")
        self.assertIn("refused", " ".join(self.lines))

    def test_a_dirty_repo_is_said_out_loud(self):
        (self.repo / "lib.py").write_text("# edited, not committed\n")
        self.delegate()
        self.assertTrue(any("uncommitted" in l for l in self.lines), self.lines)

    def test_no_cell_and_a_wrong_repo_are_usage_errors(self):
        self.delegate()
        mf = self.tmp / "matrix.toml"
        for argv in (["delegate", "--repo", str(self.repo), "--matrix", str(mf), "--cell", "nope/*", "--prompt", "x"],
                     ["delegate", "--repo", str(self.tmp), "--matrix", str(mf), "--cell", "fake-model/ollama/ok", "--prompt", "x"],
                     ["delegate", "--repo", str(self.repo), "--matrix", str(mf), "--cell", "fake-model/ollama/ok", "--prompt", "x", "--base", "nonesuch"]):
            self.lines.clear()
            self.assertEqual(cli.main(argv, probe=FakeProbe(), out=self.lines.append), 2, argv)


class Tiers(unittest.TestCase):
    def test_tiers_name_the_measured_cells(self):
        self.assertEqual(delegate.TIERS, {"cloud": "deepseek-v4.1-flash/openrouter/pi", "local": "qwen3.6-27b-coding/ollama/pi"})

    def test_the_default_matrix_is_the_paid_one_when_it_exists(self):
        d = tmpdir()
        with mock.patch.dict(os.environ, {"XDG_CONFIG_HOME": str(d)}, clear=False):
            os.environ.pop("MODEL_BENCH_MATRIX", None)
            self.assertEqual(delegate.default_matrix(), Path(__file__).resolve().parent.parent / "matrix.toml")
            (d / "model-bench").mkdir()
            (d / "model-bench" / "matrix-paid.toml").write_text("")
            self.assertEqual(delegate.default_matrix(), d / "model-bench" / "matrix-paid.toml")

    def test_the_shipped_matrix_holds_the_local_tier_cell(self):
        m = mx.load_matrix(Path(__file__).resolve().parent.parent / "matrix.toml")
        self.assertIn(delegate.TIERS["local"], [c.id for c in mx.expand(m)])

    def test_the_public_matrix_carries_no_paid_cell(self):
        m = mx.load_matrix(Path(__file__).resolve().parent.parent / "matrix.toml")
        self.assertFalse([mod["id"] for mod in m.models if mod.get("price_per_m")], "paid cells live in the private matrix only")


class Cloud(RemoteBenchCase):
    """The real bridge host and ledger against the OpenRouter stub. Holds no tests itself."""

    def setUp(self):
        super().setUp()
        self.patch = self.tmp / "tasks" / "ref.patch"
        self.patch.parent.mkdir(exist_ok=True)
        self.patch.write_text(self.ref)
        self.ledger = self.tmp / "state" / "spend.jsonl"

    def agent(self, mode="reference", extra='"--hit", '):
        return {"mode": mode, "extra": f'"--patch", "{self.patch}", {extra}', "tasks": str(self.tmp / "tasks")}

    def delegate(self, fake, models=None, argv=(), agents=None, probe=None, ledger_flag=True, **kw):
        mf = self.tmp / "matrix.toml"
        mf.write_text(or_matrix_text(fake.upstream, models, agents or [self.agent()], **kw))
        rc = cli.main(["delegate", "--repo", str(self.repo), "--matrix", mf.as_posix(), "--cell", "*/openrouter/a", "--prompt", PROMPT,
                       "--max-turns", "10", "--timeout", "30", *(["--ledger-path", str(self.ledger)] if ledger_flag else []), *argv],
                      probe=probe or mock.MagicMock(), out=self.lines.append)
        return rc, record.read_records(self.tmp / "state" / "runs.jsonl")

    def ledger_lines(self):
        return [json.loads(l) for l in self.ledger.read_text().splitlines()] if self.ledger.exists() else []



class DelegateRemote(Cloud):
    """A cloud cell."""

    def test_a_cloud_run_reserves_and_settles_in_the_ledger_and_records_its_cost(self):
        f = self.fake(zdr=["siliconflow/fp8"], args=["--cost", "0.0042"])
        rc, recs = self.delegate(f, argv=["--session", "work-1"])
        self.assertEqual(rc, 0, self.lines)
        kinds = [l["t"] for l in self.ledger_lines()]
        self.assertIn("reserve", kinds)
        self.assertIn("settle", kinds)
        self.assertEqual({l["session"] for l in self.ledger_lines() if l["t"] == "reserve"}, {"work-1"})
        r = recs[0]
        self.assertEqual((r["kind"], r["outcome"]["status"]), ("delegate", "pass"))
        self.assertAlmostEqual(r["metrics"]["cost_usd"], 0.0042)
        self.assertGreater(r["metrics"]["prompt_tokens"], 0)
        self.assertTrue(any("0.0042" in l for l in self.lines), self.lines)
        self.assertTrue(Path(r["artifacts"]["diff"]).read_text())

    def test_the_default_lane_is_company_and_overrides_a_public_cell(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f, models=[{"lane": "public"}])
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual(recs[0]["stack"]["lane"], "company")
        shape = json.loads(Path(recs[0]["artifacts"]["shape"]).read_text())
        self.assertEqual(shape["lane"], "company")
        sent = [json.loads(x["body"]) for x in f.received() if x["method"] == "POST"]
        self.assertTrue(sent and all(b["provider"]["zdr"] is True for b in sent), sent)

    def test_company_lane_refuses_a_pin_that_is_not_on_the_zdr_list_before_sending(self):
        f = self.fake(zdr=["somebody/else"])
        rc, recs = self.delegate(f, models=[{"lane": "public"}])
        self.assertEqual(rc, 3)
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertTrue(any("zero-data-retention" in w for w in recs[0]["preflight"]["reasons"]), recs[0]["preflight"])
        self.assertEqual([x for x in f.received() if x["method"] == "POST"], [], "nothing was sent")
        self.assertTrue(any("zero-data-retention" in l for l in self.lines), self.lines)

    def test_the_public_lane_is_opt_in(self):
        f = self.fake(zdr=["somebody/else"])
        rc, recs = self.delegate(f, models=[{"lane": "company"}], argv=["--lane", "public"])
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual(recs[0]["stack"]["lane"], "public")

    def test_the_key_never_appears_in_the_run_dir(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f)
        self.assertEqual(rc, 0, self.lines)
        hits = [p for base in (Path(recs[0]["artifacts"]["dir"]), self.tmp / "state" / "runs.jsonl", self.ledger)
                for p in ([base] if base.is_file() else base.rglob("*")) if p.is_file() and self.key.encode() in p.read_bytes()]
        self.assertEqual(hits, [])
        self.assertNotIn(self.key, "\n".join(self.lines))

    def test_a_halted_ledger_refuses(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        ledger.Ledger(self.ledger).halt("402 from the upstream")
        rc, recs = self.delegate(f)
        self.assertEqual(rc, 3)
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertTrue(any("halted" in w for w in recs[0]["preflight"]["reasons"]), recs[0]["preflight"])
        self.assertEqual([x for x in f.received() if x["method"] == "POST"], [])

    def test_max_usd_sets_the_run_cap(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f, argv=["--max-usd", "0.02"])
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual(json.loads(Path(recs[0]["artifacts"]["budget"]).read_text())["run_cap"], 0.02)

    def test_a_session_cap_below_the_run_cap_refuses(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f, argv=["--max-usd", "0.5"], budget={"total_usd": 4.75, "session_usd": 0.4, "week_usd": 15.0})
        self.assertEqual(rc, 3)
        self.assertTrue(any("session cap" in w for w in recs[0]["preflight"]["reasons"]), recs[0]["preflight"])

    def test_delegate_runs_stay_out_of_the_bench_report(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f)
        from model_bench import report
        self.assertEqual(report.build(recs, {}), [])


class AutoProbe(FakeProbe):
    """`foreign`: a process outside the bench holds the GPU. `busy_after`: the disk saturates from that readings call on (the GPU is
    taken between the router's look and the run's own preflight)."""

    def __init__(self, foreign=False, busy_after=None):
        super().__init__()
        self.foreign, self.busy_after = foreign, busy_after

    def readings(self, store, window_s, probe_mib=512):
        r = super().readings(store, window_s, probe_mib)
        if self.busy_after is not None and self.calls > self.busy_after:
            r["disk_util"] = 0.97
        r["gpu_processes"] = [{"pid": 4242, "name": "/usr/bin/other-gpu-job", "mib": 9000}] if self.foreign else []
        return r


class ReserveModels(Cloud):
    """A model with `reserve = "claude-weekly-90"` does work only when Claude's weekly limit is >=90% spent; benching it is never gated."""
    RES = [{"reserve": "claude-weekly-90"}]

    def setUp(self):
        super().setUp()
        self.obs = self.tmp / "xdg" / "dots-overview" / "obs"
        self.obs.mkdir(parents=True)
        env = mock.patch.dict(os.environ, {"XDG_STATE_HOME": str(self.tmp / "xdg")})
        env.start()
        self.addCleanup(env.stop)

    def rollup(self, fraction, day="2026-12-11"):
        (self.obs / f"{day}.json").write_text(json.dumps({"claude": {"weekly_fraction": fraction}}))

    def refused(self, f, rc, recs):
        self.assertEqual(rc, 2, self.lines)
        self.assertEqual(recs, [])
        self.assertEqual([x for x in f.received() if x["method"] == "POST"], [], "nothing was sent")
        self.assertTrue(any("reserve model" in l and "claude-weekly-90" in l and "--claude-limit-reached" in l for l in self.lines), self.lines)

    def test_refused_by_default_with_the_rule_and_the_override_named(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f, models=self.RES)
        self.refused(f, rc, recs)

    def test_refused_with_a_rollup_at_half(self):
        self.rollup(0.5)
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f, models=self.RES)
        self.refused(f, rc, recs)

    def test_allowed_with_the_flag(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f, models=self.RES, argv=["--claude-limit-reached"])
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual(recs[0]["reserve_override"], "flag")

    def test_allowed_with_a_reading_at_92_percent_in_the_newest_file(self):
        self.rollup(0.1, day="2026-12-09")
        self.rollup(0.92, day="2026-12-11")
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f, models=self.RES)
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual(recs[0]["reserve_override"], "reading")

    def test_a_model_that_is_no_reserve_records_none(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs = self.delegate(f)
        self.assertEqual((rc, recs[0]["reserve_override"]), (0, "none"))

    def test_an_unknown_rule_is_a_matrix_error(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, _ = self.delegate(f, models=[{"reserve": "whenever"}])
        self.assertEqual(rc, 2)

    def test_a_bench_run_is_not_gated(self):
        f = self.fake(zdr=["siliconflow/fp8"])
        rc, recs, _ = self.run_bench(f, models=self.RES)
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual(recs[0]["outcome"]["status"], "pass")


class DelegateAuto(Cloud):
    """--tier auto: the local cell when its preflight passes now, else the cloud cell; one cloud retry after a local infra failure."""

    def setUp(self):
        super().setUp()
        self.zdr = ["siliconflow/fp8"]

    def ollama(self, *args):
        from model_bench import runtime
        port = runtime.free_port()
        proc = subprocess.Popen([sys.executable, str(Path(__file__).resolve().parent / "fake_server.py"), "--mode", "ollama", "--port", str(port), *args],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        self.addCleanup(lambda: (proc.kill(), proc.wait()))
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1", port), timeout=0.2).close()
                break
            except OSError:
                time.sleep(0.05)
        return port

    def auto(self, port, probe, argv=(), twins=""):
        f = self.fake(zdr=self.zdr)
        mf = self.tmp / "matrix.toml"
        locals_ = "".join('[[model]]\nid = "%s"\nquant = "Q4_K_M"\nnames = { ollama = "fake:tag" }\n\n' % i for i in ("qwen3.6-27b-coding", "qwen3.5-4b", "qwen3.8-27b"))
        mf.write_text(or_matrix_text(f.upstream, [{"id": "deepseek-v4.1-flash"}, {"id": "qwen3.5-9b-cloud"}], [{**self.agent(), "id": "pi"}]) + f"""
[[runtime]]
id = "ollama"
kind = "ollama"
endpoint = "http://127.0.0.1:{port}"
health = "/api/version"
load_timeout_s = 20

{locals_}
[twins]
"qwen3.5-4b" = "qwen3.5-9b-cloud"
"qwen3.8-27b" = "qwen3.8-27b-cloud"
{twins}

[preflight]
window_s = 0.0
""")
        rc = cli.main(["delegate", "--repo", str(self.repo), "--matrix", str(mf), "--prompt", PROMPT, "--max-turns", "10", "--timeout", "30",
                       "--ledger-path", str(self.ledger), *argv], probe=probe, out=self.lines.append)
        return rc, record.read_records(self.tmp / "state" / "runs.jsonl"), f

    def posts(self, f):
        return [x for x in f.received() if x["method"] == "POST"]

    def test_a_free_gpu_runs_locally_and_sends_nothing_to_the_cloud(self):
        rc, recs, f = self.auto(self.ollama(), AutoProbe())
        self.assertEqual(rc, 0, self.lines)
        (r,) = recs
        self.assertEqual((r["routed"], r["stack"]["cell"], r["outcome"]["status"]), ("local", delegate.TIERS["local"], "pass"))
        self.assertIn("passes", r["route_reason"])
        self.assertEqual(self.posts(f), [])
        self.assertTrue(any(l.startswith("route     local") for l in self.lines), self.lines)

    def test_a_foreign_gpu_process_sends_the_task_to_the_cloud(self):
        rc, recs, f = self.auto(self.ollama(), AutoProbe(foreign=True))
        self.assertEqual(rc, 0, self.lines)
        (r,) = recs
        self.assertEqual((r["routed"], r["stack"]["cell"], r["stack"]["lane"]), ("cloud", delegate.TIERS["cloud"], "company"))
        self.assertIn("foreign GPU process pid 4242", r["route_reason"])
        self.assertTrue(any("route     cloud" in l and "4242" in l for l in self.lines), self.lines)

    def test_an_ollama_that_serves_another_model_sends_the_task_to_the_cloud(self):
        rc, recs, f = self.auto(self.ollama("--resident", "someone-elses:model"), AutoProbe())
        self.assertEqual(rc, 0, self.lines)
        self.assertEqual((recs[0]["routed"], len(recs)), ("cloud", 1))
        self.assertIn("someone-elses:model", recs[0]["route_reason"])

    def test_a_local_infra_failure_retries_once_on_the_cloud_and_records_both(self):
        probe = AutoProbe(busy_after=1)           # the router's look passes; the run's own preflight finds the disk taken
        rc, recs, f = self.auto(self.ollama(), probe)
        self.assertEqual(rc, 0, self.lines)
        first, second = recs
        self.assertEqual((first["routed"], first["outcome"]["status"], first["stack"]["cell"]), ("local", "refused", delegate.TIERS["local"]))
        self.assertEqual((second["routed"], second["outcome"]["status"], second["stack"]["cell"]), ("cloud", "pass", delegate.TIERS["cloud"]))
        self.assertEqual(second["retry_of"], first["run_id"])
        self.assertIn(first["run_id"], second["route_reason"])
        self.assertEqual(len(self.posts(f)) > 0, True)
        self.assertEqual(first["job_id"], second["job_id"])
        self.assertEqual((first["attempt"], second["attempt"]), (1, 2))
        self.assertEqual((first["route_reason_code"], second["route_reason_code"]), ("local_ok", "local_failed"))

    def test_a_busy_gpu_routes_a_model_to_its_cloud_twin(self):
        rc, recs, f = self.auto(self.ollama(), AutoProbe(foreign=True), ["--model", "qwen3.5-4b"])
        self.assertEqual(rc, 0, self.lines)
        (r,) = recs
        self.assertEqual((r["routed"], r["requested_model"], r["stack"]["cell"]), ("cloud", "qwen3.5-4b", "qwen3.5-9b-cloud/openrouter/pi"))
        self.assertIn("cloud twin of qwen3.5-4b", r["route_reason"])
        self.assertIn("foreign GPU process", r["route_reason"])

    def test_a_free_gpu_still_runs_the_requested_local_model(self):
        rc, recs, f = self.auto(self.ollama(), AutoProbe(), ["--model", "qwen3.5-4b"])
        self.assertEqual((rc, recs[0]["routed"], recs[0]["stack"]["cell"], recs[0]["requested_model"]), (0, "local", "qwen3.5-4b/ollama/pi", "qwen3.5-4b"))

    def test_a_model_without_a_twin_falls_back_to_deepseek_and_says_so(self):
        rc, recs, f = self.auto(self.ollama(), AutoProbe(foreign=True))        # the default model, qwen3.6-27b-coding, has no entry here
        self.assertEqual((rc, recs[0]["stack"]["cell"], recs[0]["requested_model"]), (0, delegate.TIERS["cloud"], "qwen3.6-27b-coding"))
        self.assertIn("qwen3.6-27b-coding has no twin in [twins]; using deepseek-v4.1-flash", recs[0]["route_reason"])

    def test_a_twin_missing_from_the_matrix_falls_back_with_the_reason(self):
        rc, recs, f = self.auto(self.ollama(), AutoProbe(foreign=True), ["--model", "qwen3.8-27b"])
        self.assertEqual((rc, recs[0]["stack"]["cell"]), (0, delegate.TIERS["cloud"]))
        self.assertIn("twin qwen3.8-27b-cloud of qwen3.8-27b is not in the matrix; using deepseek-v4.1-flash", recs[0]["route_reason"])

    def test_an_unknown_local_model_is_a_usage_error(self):
        rc, recs, f = self.auto(self.ollama(), AutoProbe(), ["--model", "nonesuch"])
        self.assertEqual((rc, recs), (2, []))

    def test_an_explicit_tier_does_not_route(self):
        rc, recs, f = self.auto(self.ollama(), AutoProbe(foreign=True), ["--tier", "local"])
        self.assertEqual(rc, 3)
        self.assertEqual((len(recs), recs[0]["routed"], recs[0]["outcome"]["status"]), (1, "local", "refused"))
        self.assertEqual(self.posts(f), [], "an explicit local tier never falls back to the cloud")
        rc, recs, f = self.auto(self.ollama(), AutoProbe(), ["--tier", "cloud"])
        self.assertEqual((rc, recs[-1]["routed"]), (0, "cloud"))


if __name__ == "__main__":
    unittest.main()
