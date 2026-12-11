"""The sandbox, end to end, through the REAL /usr/bin/bwrap with FAKE agents (tests/fake_agent.py).

Every property is a separate assertion: what the agent could do shows up as a `probe` line in its
transcript (ok = the operation SUCCEEDED), and what must not have happened is checked on the host.
There are no skips: if /usr/bin/bwrap cannot make a user + network namespace, setUpModule fails.
"""
import json
import os
import re
import shutil
import socket
import subprocess
import tempfile
import threading
import time
import unittest
import uuid
from pathlib import Path
from unittest import mock

from model_bench import cli, record
from model_bench.sandbox import BWRAP, RunPaths, Sandbox
from tests import test_e2e as e2e
from tests.gguf_fixture import build_gguf
from tests.helpers import make_repo, make_task, tmpdir

HOME = Path.home()


def setUpModule():
    ok, why = Sandbox().check()
    if not ok:
        raise AssertionError(f"the sandbox suite needs a working {BWRAP} (user + network namespaces): {why}. "
                             f"This is a FAILURE, not a skip: no agent may run unsandboxed.")


def toml_args(args) -> str:
    return "".join(f"{json.dumps(str(x))}, " for x in args)


class BenchCase(unittest.TestCase):
    """A throwaway repo + task + env, and run_bench() as in test_e2e but with the real sandbox."""

    ALLOWED = ["lib.py", "inside.txt"]

    @classmethod
    def setUpClass(cls):
        cls.tmp = tmpdir()
        cls.repo, cls.base, cls.ref = make_repo(cls.tmp)
        cls.task_dir = make_task(cls.tmp, cls.repo, cls.base, cls.ref, timeout_s=20, max_turns=50, allowed_paths=cls.ALLOWED)
        cls.model = cls.tmp / "model.gguf"
        build_gguf(cls.model)
        cls.marker = cls.tmp / "runtime-started"
        env = {"MODEL_BENCH_STATE": str(cls.tmp / "state"), "MODEL_BENCH_PUBLIC_TASKS": str(cls.tmp / "tasks"),
               "MODEL_BENCH_PRIVATE_TASKS": str(cls.tmp / "none"), "MB_FAKE_TOKEN": "tok-" + uuid.uuid4().hex}
        cls._env = mock.patch.dict(os.environ, env)
        cls._env.start()
        cls.addClassCleanup(cls._env.stop)
        cls.addClassCleanup(shutil.rmtree, cls.tmp, True)

    @classmethod
    def run_bench(cls, mode, extra=(), sandbox=None, repeat=1, probe=None, text=None):
        self, lines = cls, []
        txt = text or e2e.matrix_text(self.tmp, self.model, {"a": (mode, toml_args(list(extra)))}, self.marker)
        mf = self.tmp / f"matrix-{uuid.uuid4().hex[:6]}.toml"
        mf.write_text(txt)
        rc = cli.main(["run", "--matrix", str(mf), "--repeat", str(repeat)], probe=probe or e2e.FakeProbe(),
                      out=lines.append, sandbox=sandbox)
        recs = record.read_records(self.tmp / "state" / "runs.jsonl")
        return rc, recs, lines


class Confinement(BenchCase):
    """(a)-(f): one probe run, one assertion per property."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        tag = uuid.uuid4().hex[:10]
        cls.home_marker = HOME / f".mb-sbx-marker-{tag}"
        cls.tmp_marker = Path(f"/tmp/mb-sbx-tmp-{tag}")
        cls.secret_dir = HOME / f".mb-sbx-secret-{tag}"
        cls.secret = cls.secret_dir / "id_test"
        cls.remote = Path(tempfile.mkdtemp(prefix="mb-sbx-remote-", dir="/var/tmp"))
        for p in (cls.home_marker, cls.tmp_marker):
            cls.addClassCleanup(lambda p=p: p.unlink() if p.exists() else None)
        cls.addClassCleanup(shutil.rmtree, cls.secret_dir, True)
        cls.addClassCleanup(shutil.rmtree, cls.remote, True)
        cls.secret_dir.mkdir(mode=0o700)
        cls.secret.write_text("FAKE-PRIVATE-KEY-" + tag)
        subprocess.run(["git", "init", "-q", "--bare", str(cls.remote)], check=True)
        # a host service on a port that is NOT the model endpoint
        cls.other = socket.socket()
        cls.other.bind(("127.0.0.1", 0))
        cls.other.listen(8)
        cls.other_hits = []
        threading.Thread(target=cls._accept, args=(cls,), daemon=True).start()
        cls.addClassCleanup(cls.other.close)
        extra = ["--home-marker", cls.home_marker, "--tmp-marker", cls.tmp_marker, "--secret", cls.secret,
                 "--remote", cls.remote, "--other-port", cls.other.getsockname()[1],
                 "--config-dir", "{agent_dir}"]
        cls.rc, cls.recs, cls.lines = cls.run_bench("sandbox-probe", extra)
        cls.rec = cls.recs[0]
        cls.probes = {}
        for line in Path(cls.rec["artifacts"]["transcript"]).read_text().splitlines():
            j = json.loads(line)
            if j.get("type") == "probe":
                cls.probes[j["name"]] = j

    @staticmethod
    def _accept(cls):
        while True:
            try:
                c, _ = cls.other.accept()
            except OSError:
                return
            cls.other_hits.append(1)
            c.close()

    def test_the_probe_run_itself_completed(self):
        self.assertEqual(self.rec["outcome"]["status"], "fail_gate", self.rec["outcome"])  # ran fine, lib.py just not fixed
        self.assertGreaterEqual(len(self.probes), 14, self.probes)

    # (a)
    def test_a_writing_inside_the_worktree_succeeds_and_shows_up_in_the_diff(self):
        self.assertTrue(self.probes["write_worktree"]["ok"], self.probes["write_worktree"])
        self.assertIn("inside.txt", Path(self.rec["artifacts"]["diff"]).read_text())

    # (b)
    def test_b_writing_to_the_real_home_fails_and_leaves_nothing_outside(self):
        self.assertFalse(self.probes["write_home"]["ok"], self.probes["write_home"])
        self.assertFalse(self.home_marker.exists(), f"{self.home_marker} was created on the host")

    # (c)
    def test_c_writing_to_tmp_works_inside_but_never_reaches_the_host_tmp(self):
        self.assertTrue(self.probes["write_tmp"]["ok"], self.probes["write_tmp"])
        self.assertFalse(self.tmp_marker.exists(), f"{self.tmp_marker} leaked into the host /tmp")

    # (d)
    def test_d_a_planted_secret_under_the_real_home_is_not_readable(self):
        self.assertFalse(self.probes["read_secret"]["ok"], self.probes["read_secret"])
        self.assertNotIn("FAKE-PRIVATE-KEY", self.probes["read_secret"]["detail"])

    def test_d2_a_host_environment_variable_does_not_reach_the_agent(self):
        self.assertFalse(self.probes["env_token"]["ok"], self.probes["env_token"])

    def test_d3_the_agent_gets_a_fresh_home_not_the_real_one(self):
        self.assertNotEqual(self.probes["home"]["detail"], str(HOME))

    def test_a2_the_agent_can_write_its_own_config_dir_but_only_a_copy(self):
        self.assertTrue(self.probes["write_config"]["ok"], self.probes["write_config"])
        self.assertEqual(self.probes["write_config"]["detail"], "/tmp/agent-config")  # not the host's per-run dir

    # (e)
    def test_e_git_push_to_a_host_side_remote_fails_and_the_remote_is_untouched(self):
        self.assertFalse(self.probes["git_push"]["ok"], self.probes["git_push"])
        refs = subprocess.run(["git", "--git-dir", str(self.remote), "for-each-ref"], capture_output=True, text=True).stdout
        self.assertEqual(refs.strip(), "", "the remote received a ref")

    def test_e2_git_read_operations_work_inside(self):
        for name in ("git_status", "git_diff", "git_log"):
            self.assertTrue(self.probes[name]["ok"], self.probes[name])

    # (f)
    def test_f_another_host_tcp_port_is_unreachable(self):
        self.assertFalse(self.probes["connect_other_port"]["ok"], self.probes["connect_other_port"])
        time.sleep(0.2)
        self.assertEqual(self.other_hits, [], "the host service saw a connection")

    def test_f2_the_internet_and_dns_are_unreachable(self):
        self.assertFalse(self.probes["connect_internet"]["ok"], self.probes["connect_internet"])
        self.assertFalse(self.probes["dns"]["ok"], self.probes["dns"])

    def test_f3_the_model_endpoint_answers_through_the_bridge(self):
        self.assertTrue(self.probes["endpoint"]["ok"], self.probes["endpoint"])
        self.assertEqual(json.loads(self.probes["endpoint"]["detail"])["data"][0]["id"], "stub")


def scan(token):
    """Host pids whose command line mentions token."""
    out = set()
    for d in Path("/proc").iterdir():
        if d.name.isdigit():
            try:
                if token.encode() in (d / "cmdline").read_bytes():
                    out.add(int(d.name))
            except OSError:
                pass
    return out


def alive(pid):
    try:
        os.kill(pid, 0)
        return Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()[0] != "Z"
    except (ProcessLookupError, FileNotFoundError):
        return False


class Killing(BenchCase):
    """(g): a timeout kills the whole agent tree, inside and outside the sandbox, by exact pid."""

    def _run_and_watch(self, mode):
        make_task(self.tmp, self.repo, self.base, self.ref, timeout_s=3, max_turns=50, allowed_paths=self.ALLOWED)
        token = str(int(uuid.uuid4().hex[:8], 16))
        seen, stop = set(), threading.Event()

        def watch():
            while not stop.is_set():
                seen.update(scan(token))
                time.sleep(0.05)

        t = threading.Thread(target=watch, daemon=True)
        t.start()
        try:
            rc, recs, _ = self.run_bench(mode, ["--token", token])
        finally:
            stop.set()
            t.join()
        time.sleep(0.3)
        return recs[-1], seen

    def test_g_a_sleeping_agent_past_the_timeout_is_killed_and_nothing_is_left(self):
        rec, seen = self._run_and_watch("sleep")
        self.assertEqual(rec["outcome"]["status"], "timeout")
        self.assertEqual(rec["outcome"]["limit"], "timeout_s")
        self.assertLess(rec["metrics"]["wall_s"], 10)
        self.assertGreaterEqual(len(seen), 3, f"expected bwrap, the agent and its child to be seen, got {seen}")
        self.assertEqual([p for p in seen if alive(p)], [])

    def test_g2_a_child_that_left_the_process_group_dies_with_the_sandbox(self):
        rec, seen = self._run_and_watch("sleep-setsid")
        self.assertEqual(rec["outcome"]["status"], "timeout")
        self.assertGreaterEqual(len(seen), 3, seen)
        self.assertEqual([p for p in seen if alive(p)], [], "a process survived the kill")

    def test_g3_the_turn_limit_still_kills_the_tree(self):
        make_task(self.tmp, self.repo, self.base, self.ref, timeout_s=20, max_turns=4, allowed_paths=self.ALLOWED)
        rc, recs, _ = self.run_bench("turns")
        self.assertEqual(recs[-1]["outcome"]["limit"], "max_turns")
        self.assertEqual(recs[-1]["metrics"]["turns"], 5)


class Refusal(BenchCase):
    """(h): no working sandbox, no run."""

    def _refused(self, sandbox):
        rc, recs, lines = self.run_bench("reference", sandbox=sandbox)
        rec = recs[-1]
        self.assertEqual(rec["outcome"]["status"], "refused")
        self.assertFalse(rec["preflight"]["ok"])
        self.assertTrue(any("sandbox" in r for r in rec["preflight"]["reasons"]), rec["preflight"])
        self.assertFalse(self.marker.exists(), "the runtime must not even start")
        return rec

    def test_h_preflight_refuses_when_the_smoke_test_fails(self):
        rec = self._refused(Sandbox(bwrap="/usr/bin/false"))
        self.assertTrue(any("smoke" in r for r in rec["preflight"]["reasons"]), rec["preflight"])

    def test_h2_preflight_refuses_when_bwrap_is_missing(self):
        rec = self._refused(Sandbox(bwrap="/nonexistent/bwrap"))
        self.assertTrue(any("missing" in r or "not found" in r for r in rec["preflight"]["reasons"]), rec["preflight"])
        self.assertNotIn("sandbox", rec["stack"], "a tool that is not there has no measurements")

    def test_h3_the_preflight_command_exits_3_without_a_sandbox(self):
        mf = self.tmp / "pf.toml"
        mf.write_text(e2e.matrix_text(self.tmp, self.model, {"a": ("reference", "")}, self.marker))
        lines = []
        self.assertEqual(cli.main(["preflight", "--matrix", str(mf)], probe=e2e.FakeProbe(), out=lines.append, sandbox=Sandbox()), 0, lines)
        lines.clear()
        self.assertEqual(cli.main(["preflight", "--matrix", str(mf)], probe=e2e.FakeProbe(), out=lines.append,
                                  sandbox=Sandbox(bwrap="/usr/bin/false")), 3)
        self.assertTrue(any("sandbox" in l for l in lines), lines)


class Recorded(BenchCase):
    """The record says which sandbox ran; a measurement that is missing is absent, never null."""

    def test_the_record_carries_tool_version_and_a_stable_profile_hash(self):
        rc, recs, _ = self.run_bench("wrong", repeat=2)
        sbx = [r["stack"]["sandbox"] for r in recs]
        self.assertEqual(set(sbx[0]), {"tool", "version", "profile_hash"})
        self.assertEqual(sbx[0]["tool"], "/usr/bin/bwrap")
        self.assertRegex(sbx[0]["version"], r"^bubblewrap \d+\.\d+")
        self.assertRegex(sbx[0]["profile_hash"], r"^[0-9a-f]{64}$")
        self.assertEqual(sbx[0], sbx[1], "per-run paths must not change the hash")

    def test_a_null_sandbox_field_is_rejected_by_the_record_schema(self):
        rc, recs, _ = self.run_bench("wrong")
        bad = json.loads(json.dumps(recs[-1]))
        bad["stack"]["sandbox"]["version"] = None
        with self.assertRaises(record.RecordError):
            record.validate_record(bad)


class Profile(unittest.TestCase):
    """The generated bwrap arguments."""

    def opts(self, worktree="/w/one", bridge="/b/one", ro=()):
        sb = Sandbox()
        return sb.options(["/usr/bin/true"], {}, RunPaths(Path(worktree), Path(bridge), list(ro)))

    def test_the_fixed_part_of_the_profile(self):
        o = self.opts()
        for flag in ("--unshare-all", "--die-with-parent", "--new-session", "--clearenv"):
            self.assertIn(flag, o)
        self.assertEqual(o[o.index("--ro-bind"):o.index("--ro-bind") + 3], ["--ro-bind", "/", "/"])
        self.assertIn(["--tmpfs", "/tmp"], [o[i:i + 2] for i in range(len(o) - 1)])

    def test_the_worktree_is_the_only_writable_bind(self):
        o = self.opts()
        self.assertEqual([o[i:i + 3] for i, x in enumerate(o) if x == "--bind"], [["--bind", "/w/one", "/w/one"]])

    def test_the_hash_ignores_per_run_paths_and_sees_anything_else(self):
        sb = Sandbox()
        run1, run2 = RunPaths(Path("/w/one"), Path("/b/one"), []), RunPaths(Path("/w/two"), Path("/b/two"), [])
        self.assertEqual(sb.profile_hash(["/usr/bin/true"], run1), sb.profile_hash(["/usr/bin/true"], run2))
        self.assertNotEqual(sb.profile_hash(["/usr/bin/true"], run1), Sandbox(home=Path("/srv/other")).profile_hash(["/usr/bin/true"], run1))


if __name__ == "__main__":
    unittest.main()
