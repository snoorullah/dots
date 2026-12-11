"""Key-leak hardening for the OpenRouter lane (K1-K6): the key is reachable from the bridge host only.

K1 the key file sits under a root the sandbox hides, proven with the real bwrap; K2 no child gets the variable that names
the file; K3 an upstream error that echoes the credential is redacted before the log or the agent sees it; K4 every run
artifact is searched for the key (raw and base64); K5 a management key is refused; K6 these tests run in the local suite.
"""
import base64
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from model_bench import bridge, remote
from model_bench.sandbox import BWRAP, RunPaths, Sandbox, SandboxError
from tests.or_helpers import KEY_ENV, FakeOpenRouter, make_key, spend_args, write_shape
from tests.test_bridge import CHAT, exchange, req

REPO_TESTS = Path(__file__).resolve().parents[4] / "tests"


class K1KeyFileIsHiddenInsideTheSandbox(unittest.TestCase):
    def cat_inside(self, keyfile: Path) -> subprocess.CompletedProcess:
        tmp = Path(tempfile.mkdtemp(prefix="mb-k1-wt-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        run = RunPaths(tmp, None, protect_git=False)
        sbx = Sandbox()
        cmd = ["/usr/bin/sh", "-c", f"cat '{keyfile}'"]      # argv[1] naming a file would make the sandbox bind it as a script
        argv = [BWRAP, *sbx.options(cmd, {}, run), "--chdir", str(tmp), "--", *cmd]
        return subprocess.run(argv, capture_output=True, text=True, timeout=30, env={"PATH": "/usr/bin:/bin"})

    def test_key_file_invisible_inside_sandbox(self):
        home_dir = Path(tempfile.mkdtemp(prefix="mb-k1-", dir=Path.home()))      # the real shape: a file under $HOME
        self.addCleanup(shutil.rmtree, home_dir, True)
        tmp_dir = Path(tempfile.mkdtemp(prefix="mb-k1-"))                         # and one under /tmp
        self.addCleanup(shutil.rmtree, tmp_dir, True)
        for d in (home_dir, tmp_dir):
            kf, key = make_key(d)
            with self.subTest(where=str(d.parent)):
                self.assertEqual(kf.read_text().strip(), key, "visible on the host")
                p = self.cat_inside(kf)
                self.assertNotEqual(p.returncode, 0)
                self.assertIn("No such file", p.stderr)
                self.assertNotIn(key, p.stdout + p.stderr)

    def test_preflight_refuses_a_key_path_outside_the_hidden_roots_or_inside_any_bind(self):
        sbx = Sandbox()
        self.assertIsNone(sbx.key_path_problem(Path.home() / ".config" / "somewhere" / "k"))
        self.assertIsNone(sbx.key_path_problem(Path(tempfile.gettempdir()) / "k"))
        self.assertIn("visible", sbx.key_path_problem(Path("/usr/share/k")))
        self.assertIn("visible", sbx.key_path_problem(Path("/etc/k")))
        inside = Path.home() / ".local" / "share" / "bench" / "run" / "k"
        self.assertIn("bind", sbx.key_path_problem(inside, binds=[inside.parent]))
        self.assertIsNone(sbx.key_path_problem(inside, binds=[Path.home() / "elsewhere"]))

    def test_a_key_path_through_a_symlink_is_judged_by_where_it_really_is(self):
        tmp = Path(tempfile.mkdtemp(prefix="mb-k1-link-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        link = tmp / "link"
        link.symlink_to("/usr/share")
        self.assertIn("visible", Sandbox().key_path_problem(link / "k"))


class K2KeyEnvNameIsStrippedFromChildren(unittest.TestCase):
    def test_key_env_name_stripped_from_children(self):
        run = RunPaths(Path(tempfile.mkdtemp(prefix="mb-k2-")), Path(tempfile.mkdtemp(prefix="mb-k2-b-")), protect_git=False)
        self.addCleanup(shutil.rmtree, run.worktree, True)
        self.addCleanup(shutil.rmtree, run.bridge_dir, True)
        with mock.patch.dict(os.environ, {KEY_ENV: "/some/where/key-file-path"}):
            sbx = Sandbox()
            for name, w in (("agent", sbx.wrap(["/usr/bin/true"], {}, run, 1234)), ("gate", sbx.wrap_gate(["/usr/bin/true"], run))):
                with self.subTest(child=name):
                    self.assertNotIn(KEY_ENV, w.env)
                    self.assertFalse([a for a in w.argv if KEY_ENV in a or "key-file-path" in a], w.argv)
            from model_bench.proc import clean_env
            self.assertNotIn(KEY_ENV, clean_env(), "the env every other harness child gets")

    def test_a_matrix_agent_env_that_names_the_key_variable_is_refused(self):
        run = RunPaths(Path(tempfile.mkdtemp(prefix="mb-k2-")), Path(tempfile.mkdtemp(prefix="mb-k2-b-")), protect_git=False)
        self.addCleanup(shutil.rmtree, run.worktree, True)
        self.addCleanup(shutil.rmtree, run.bridge_dir, True)
        with self.assertRaises(SandboxError):
            Sandbox().wrap(["/usr/bin/true"], {KEY_ENV: "x"}, run, 1234)

    def test_the_bridge_host_alone_gets_the_variable_and_nothing_else_of_the_harness_env(self):
        tmp = Path(tempfile.mkdtemp(prefix="mb-k2-host-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        fake = FakeOpenRouter(tmp)
        self.addCleanup(fake.stop)
        kf, _ = make_key(tmp)
        with mock.patch.dict(os.environ, {KEY_ENV: str(kf), "SOME_HARNESS_TOKEN": "tok-harness"}):
            with mock.patch("model_bench.sandbox.subprocess.Popen", wraps=subprocess.Popen) as popen:
                with Sandbox().bridge(tmp / "br", None, "openrouter", upstream=fake.upstream, key_env=KEY_ENV, insecure_upstream=True,
                                                shape=write_shape(tmp), **spend_args(tmp)):
                    env = popen.call_args.kwargs["env"]
        self.assertEqual(env[KEY_ENV], str(kf))
        self.assertNotIn("SOME_HARNESS_TOKEN", env)


class K3UpstreamErrorBodiesAreRedacted(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="mb-k3-"))
        cls.addClassCleanup(shutil.rmtree, cls.tmp, True)
        cls.fake = FakeOpenRouter(cls.tmp, mode="echo-401")
        cls.addClassCleanup(cls.fake.stop)
        cls.keyfile, cls.key = make_key(cls.tmp)
        env = mock.patch.dict(os.environ, {KEY_ENV: str(cls.keyfile)})
        env.start()
        cls.addClassCleanup(env.stop)
        cls.log = cls.tmp / "bridge.jsonl"
        cm = Sandbox().bridge(cls.tmp / "br", None, "openrouter", cls.log, upstream=cls.fake.upstream, key_env=KEY_ENV, insecure_upstream=True,
                              shape=write_shape(cls.tmp), **spend_args(cls.tmp))
        cls.sock = cm.__enter__()
        cls.addClassCleanup(cm.__exit__, None, None, None)

    def test_upstream_error_body_redacted(self):
        status, headers, body, _ = exchange(self.sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertEqual(status, 401, "the status still reaches the agent")
        self.assertIn(b"[redacted]", body)
        self.assertNotIn(self.key.encode(), body)
        self.assertEqual(json.loads(body)["error"]["message"], "invalid credentials", "the rest of the body is kept")
        self.assertEqual(int([h for h in headers if h.lower().startswith("content-length")][0].split(":")[1]), len(body), "Content-Length matches the rewritten body")
        log = self.log.read_text()
        self.assertNotIn(self.key, log)
        rows = [json.loads(l) for l in log.splitlines()]
        resp = [r for r in rows if r.get("verdict") == "response"][-1]
        self.assertEqual(resp["status"], 401)
        self.assertIn("[redacted]", resp["body"])

    def test_redact_covers_the_raw_base64_and_bearer_forms(self):
        key = "sk-or-v1-abcdef0123456789"
        b64 = base64.b64encode(key.encode()).decode()
        b64u = base64.urlsafe_b64encode(key.encode()).decode()
        text = f"raw {key} b64 {b64} b64u {b64u} header Authorization: Bearer {key} other Bearer zzz.yyy-1 done".encode()
        out = bridge.redact(text, key)
        for needle in (key, b64, b64u, "zzz.yyy-1"):
            self.assertNotIn(needle.encode(), out)
        self.assertTrue(out.endswith(b"done"))


class K4HostSearchesArtifactsForTheKey(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mb-k4-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.keyfile, self.key = make_key(self.tmp, "key")
        self.run_dir = self.tmp / "run"
        (self.run_dir / "gate").mkdir(parents=True)

    def test_host_greps_artifacts_for_key_on_exit(self):
        (self.run_dir / "transcript.jsonl").write_text('{"ok": true}\n')
        (self.run_dir / "gate" / "out.txt").write_text("clean\n")
        runs = self.tmp / "runs.jsonl"
        runs.write_text('{"v": 1}\n')
        self.assertEqual(remote.scan_artifacts(self.keyfile, [self.run_dir, runs, self.tmp / "missing.jsonl"]), [])
        (self.run_dir / "transcript.jsonl").write_text(f'{{"echo": "{self.key}"}}\n')
        self.assertEqual(remote.scan_artifacts(self.keyfile, [self.run_dir, runs]), [self.run_dir / "transcript.jsonl"])

    def test_the_base64_forms_count_as_a_leak_too(self):
        (self.run_dir / "gate" / "a.txt").write_text(base64.b64encode(self.key.encode()).decode())
        (self.run_dir / "b.log").write_bytes(base64.urlsafe_b64encode(self.key.encode()))
        (self.run_dir / "c.bin").write_bytes(b"\x00\x01" + self.key.encode() + b"\xff")
        hits = remote.scan_artifacts(self.keyfile, [self.run_dir])
        self.assertEqual(sorted(p.name for p in hits), ["a.txt", "b.log", "c.bin"])

    def test_a_key_that_is_a_prefix_of_the_scan_chunk_boundary_is_still_found(self):
        pad = b"x" * (remote.SCAN_CHUNK - 5)
        (self.run_dir / "big.log").write_bytes(pad + self.key.encode() + b"y" * 100)
        self.assertEqual([p.name for p in remote.scan_artifacts(self.keyfile, [self.run_dir])], ["big.log"])

    def test_the_scan_reports_paths_never_the_key(self):
        (self.run_dir / "t").write_text(self.key)
        self.assertNotIn(self.key, " ".join(str(p) for p in remote.scan_artifacts(self.keyfile, [self.run_dir])))


class K5ManagementKeyIsRefused(unittest.TestCase):
    def info(self, mode):
        tmp = Path(tempfile.mkdtemp(prefix="mb-k5-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        fake = FakeOpenRouter(tmp, mode=mode)
        self.addCleanup(fake.stop)
        kf, key = make_key(tmp)
        return fake, kf, key

    def test_refuses_management_key(self):
        fake, kf, key = self.info("mgmt")
        with self.assertRaises(remote.KeyRefused) as cm:
            remote.check_key(fake.upstream, kf, insecure=True)
        self.assertIn("management", str(cm.exception))
        self.assertNotIn(key, str(cm.exception))

    def test_an_ordinary_key_passes_and_its_limits_come_back(self):
        fake, kf, key = self.info("ok")
        info = remote.check_key(fake.upstream, kf, insecure=True)
        self.assertEqual(info["limit"], 5)
        (r,) = fake.received()
        self.assertEqual((r["method"], r["path"]), ("GET", "/api/v1/key"))
        self.assertEqual(r["headers"]["authorization"], f"Bearer {key}")

    def test_an_unreadable_key_answer_refuses_rather_than_assuming_ordinary(self):
        fake, kf, _ = self.info("echo-401")
        fake.proc.kill()
        fake.proc.wait()
        with self.assertRaises(remote.KeyRefused):
            remote.check_key(fake.upstream, kf, insecure=True)


class K6TheLeakTestsRunInTheLocalSuite(unittest.TestCase):
    def test_the_local_suite_discovers_this_file(self):
        script = (REPO_TESTS / "model-bench.sh").read_text()
        self.assertIn("unittest discover -s tests", script)
        self.assertTrue(Path(__file__).name.startswith("test"))
        self.assertTrue((REPO_TESTS / "model-bench.sh").is_file())
        self.assertTrue((REPO_TESTS / "all.sh").is_file())


if __name__ == "__main__":
    unittest.main()
