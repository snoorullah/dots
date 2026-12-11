"""The gate runs inside the sandbox too: no network at all, only its own clone writable, the same hidden roots.

The gate executes what the agent wrote (a test file it may touch, or any code its diff changes that the gate imports),
so a gate outside the sandbox is the agent's code running as the user. Real /usr/bin/bwrap, no skips.
"""
import json
import os
import shutil
import socket
import tempfile
import threading
import unittest
import uuid
from pathlib import Path
from unittest import mock

from model_bench import task as T
from model_bench.sandbox import RunPaths, Sandbox
from tests.helpers import make_repo, make_task, tmpdir
from tests.test_sandbox import BenchCase, HOME


class GateAttack(BenchCase):
    """The agent's diff changes lib.py, which the gate imports. The import runs the agent's code inside the gate."""
    ALLOWED = ["lib.py"]

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        make_task(cls.tmp, cls.repo, cls.base, cls.ref, timeout_s=20, max_turns=50, allowed_paths=["lib.py"], max_diff_lines=200)
        tag = uuid.uuid4().hex[:10]
        cls.home_marker = HOME / f".mb-gate-marker-{tag}"
        cls.fake_home = Path(tempfile.mkdtemp(prefix="mb-gate-home-", dir=HOME))      # a home path the test created
        cls.fake_home_marker = cls.fake_home / "marker"
        cls.secret = cls.fake_home / "id_test"
        cls.secret.write_text("FAKE-PRIVATE-KEY-" + tag)
        cls.addClassCleanup(shutil.rmtree, cls.fake_home, True)
        cls.addClassCleanup(lambda: cls.home_marker.unlink() if cls.home_marker.exists() else None)
        cls.other = socket.socket()
        cls.other.bind(("127.0.0.1", 0))
        cls.other.listen(8)
        cls.hits = []
        threading.Thread(target=cls._accept, args=(cls,), daemon=True).start()
        cls.addClassCleanup(cls.other.close)
        cls.rc, cls.recs, cls.lines = cls.run_bench("gate-attack", [
            "--home-marker", cls.home_marker, "--fake-home-marker", cls.fake_home_marker, "--secret", cls.secret,
            "--other-port", cls.other.getsockname()[1]])
        cls.rec = cls.recs[-1]
        cls.log = Path(cls.rec["artifacts"]["gate_dir"], "gate-0.log").read_text()
        cls.probes = {j["name"]: j for j in (json.loads(l) for l in cls.log.splitlines() if l.startswith("{")) if j.get("type") == "gateprobe"}

    @staticmethod
    def _accept(cls):
        while True:
            try:
                c, _ = cls.other.accept()
            except OSError:
                return
            cls.hits.append(1)
            c.close()

    def test_the_gate_ran_the_agents_code_and_still_scored_the_legitimate_fix(self):
        self.assertEqual(len(self.probes), 5, self.log)                       # the agent's import-time code did run, inside the gate
        self.assertEqual(self.rec["outcome"]["status"], "pass", self.rec["outcome"])
        self.assertEqual(self.rec["outcome"]["gates"][0]["exit"], 0)

    def test_the_gate_cannot_write_the_real_home(self):
        self.assertFalse(self.probes["write_home"]["ok"], self.probes["write_home"])
        self.assertFalse(self.home_marker.exists(), f"{self.home_marker} was created on the host by the gate")

    def test_the_gate_cannot_write_a_test_created_home_path(self):
        self.assertFalse(self.probes["write_fake_home"]["ok"], self.probes["write_fake_home"])
        self.assertFalse(self.fake_home_marker.exists(), f"{self.fake_home_marker} was created on the host by the gate")

    def test_the_gate_cannot_read_a_planted_secret(self):
        self.assertFalse(self.probes["read_secret"]["ok"], self.probes["read_secret"])
        self.assertNotIn("FAKE-PRIVATE-KEY", self.log)

    def test_the_gate_cannot_open_a_tcp_connection_to_a_host_port(self):
        self.assertFalse(self.probes["connect_host_port"]["ok"], self.probes["connect_host_port"])
        self.assertEqual(self.hits, [], "the host service saw a connection from the gate")

    def test_the_gate_has_no_internet(self):
        self.assertFalse(self.probes["connect_internet"]["ok"], self.probes["connect_internet"])


class GateOnlyPassesWithNetwork(unittest.TestCase):
    """validate runs the gate in the same sandbox, so a task that only passes with network access is caught at validate time."""

    def setUp(self):
        self.root = tmpdir()
        self.addCleanup(shutil.rmtree, self.root, True)
        self.repo, self.base, self.ref = make_repo(self.root)
        self.listener = socket.socket()
        self.listener.bind(("127.0.0.1", 0))
        self.listener.listen(8)
        self.addCleanup(self.listener.close)
        threading.Thread(target=self._accept, daemon=True).start()

    def _accept(self):
        while True:
            try:
                self.listener.accept()[0].close()
            except OSError:
                return

    def task(self):
        d = make_task(self.root, self.repo, self.base, self.ref, tid="needs-net", gate=[["python3", "check_net.py", str(self.listener.getsockname()[1])]])
        (d / "overlay" / "check_add.py").unlink()
        (d / "overlay" / "check_net.py").write_text(
            "import socket, sys\nsocket.create_connection(('127.0.0.1', int(sys.argv[1])), timeout=3).close()\n"
            "from lib import add\nassert add(2, 3) == 5\n")
        return T.load_task(d)

    def test_a_gate_that_needs_the_network_is_invalid(self):
        v = T.validate_task(self.task())
        self.assertFalse(v.ok, v.problems)
        self.assertIn("gate fails with the reference applied", v.problems)

    def test_the_same_gate_does_pass_outside_the_sandbox(self):
        """The control: the reference really is correct and the port really is open, so the failure above is the sandbox."""
        t = self.task()
        import subprocess
        import sys
        wt = self.root / "ctl"
        from model_bench import gitutil
        gitutil.checkout_add(self.repo, wt, self.base, t.overlay)
        gitutil.apply_patch(wt, t.reference.read_bytes())
        p = subprocess.run([sys.executable, "check_net.py", str(self.listener.getsockname()[1])], cwd=wt, capture_output=True)
        self.assertEqual(p.returncode, 0, p.stderr)

    def test_validate_and_run_use_one_gate_environment(self):
        seen = []
        real = Sandbox.wrap_gate

        def spy(self_, cmd, run, *a, **k):
            w = real(self_, cmd, run, *a, **k)
            seen.append((tuple(w.argv[:w.argv.index("--chdir")]) if "--chdir" in w.argv else tuple(w.argv), dict(w.env)))
            return w

        with mock.patch.object(Sandbox, "wrap_gate", spy):
            T.validate_task(T.load_task(make_task(self.root, self.repo, self.base, self.ref, tid="plain")))
        self.assertGreaterEqual(len(seen), 2)   # gate on base, gate with the reference
        self.assertEqual(len({json.dumps(e, sort_keys=True) for _, e in seen}), 1)


class GateProfile(unittest.TestCase):
    def wrapped(self):
        return Sandbox().wrap_gate(["/usr/bin/true"], RunPaths(Path("/w/gate"), None, []))

    def test_no_network_no_bridge_one_writable_bind(self):
        w = self.wrapped()
        self.assertIn("--unshare-all", w.argv)
        self.assertNotIn("--share-net", w.argv)
        self.assertFalse(any("bridge" in a for a in w.argv), w.argv)
        self.assertEqual([w.argv[i:i + 3] for i, x in enumerate(w.argv) if x == "--bind"], [["--bind", "/w/gate", "/w/gate"]])
        self.assertIn("--clearenv", w.argv)
        self.assertEqual(w.argv[w.argv.index("--") + 1:], ["/usr/bin/true"])

    def test_the_hidden_roots_and_git_protection_match_the_agent_profile(self):
        sb = Sandbox()
        agent = sb.options(["/usr/bin/true"], {}, RunPaths(Path("/w/gate"), Path("/b"), []))
        gate = sb.wrap_gate(["/usr/bin/true"], RunPaths(Path("/w/gate"), None, [])).argv
        tm = lambda o: [o[i + 1] for i, x in enumerate(o) if x == "--tmpfs"]
        self.assertEqual(tm(agent), tm(gate))
        self.assertEqual(["--ro-bind", "/w/gate/.git", "/w/gate/.git"], gate[gate.index("/w/gate/.git") - 1:gate.index("/w/gate/.git") + 2])
        self.assertEqual(sb.profile_hash(["/usr/bin/true"], RunPaths(Path("/w/gate"), Path("/b"), [])),
                         sb.profile_hash(["/usr/bin/true"], RunPaths(Path("/x/other"), Path("/c"), [])))


class InterpreterPrefix(unittest.TestCase):
    """Found 2026-12-10: with a uv/venv python3 first on PATH, EVERY gate exited 127. `resolve` takes argv[0] from PATH, and a
    relocatable interpreter needs its own prefix (lib/ beside bin/), not just its binary, so binding the file alone cannot start it."""

    def prefix(self, hidden_root: Path) -> Path:
        d = hidden_root / "venv"
        (d / "bin").mkdir(parents=True)
        (d / "lib" / "python3.12").mkdir(parents=True)
        exe = d / "bin" / "python3.12"
        exe.write_bytes(b"#!/bin/sh\nexit 0\n")
        exe.chmod(0o755)
        return d

    def test_an_interpreter_under_a_hidden_root_binds_its_prefix_not_only_its_binary(self):
        with tmpdir() as t:
            home = Path(t) / "home"
            home.mkdir()
            d = self.prefix(home)
            sb = Sandbox(home=home)
            binds, _ = sb.runtime([str(d / "bin" / "python3.12")], {}, RunPaths(Path(t) / "gate", None, []), agent=False)
            self.assertIn(d, [p for p, _ in binds], f"the prefix {d} must be bound; got {binds}")

    def test_a_binary_with_no_prefix_layout_is_still_bound_as_one_file(self):
        with tmpdir() as t:
            home = Path(t) / "home"
            (home / "bin").mkdir(parents=True)
            exe = home / "bin" / "tool"
            exe.write_bytes(b"#!/bin/sh\nexit 0\n")
            exe.chmod(0o755)
            sb = Sandbox(home=home)
            binds, _ = sb.runtime([str(exe)], {}, RunPaths(Path(t) / "gate", None, []), agent=False)
            self.assertIn(exe, [p for p, _ in binds])
            self.assertNotIn(home / "bin", [p for p, _ in binds])
            self.assertNotIn(home, [p for p, _ in binds])

    def test_the_sandbox_home_is_never_bound_whole_even_with_a_lib_beside_bin(self):
        with tmpdir() as t:
            home = Path(t) / "home"
            (home / "bin").mkdir(parents=True)
            (home / "lib").mkdir()
            exe = home / "bin" / "python3.12"
            exe.write_bytes(b"#!/bin/sh\nexit 0\n")
            exe.chmod(0o755)
            sb = Sandbox(home=home)
            binds, _ = sb.runtime([str(exe)], {}, RunPaths(Path(t) / "gate", None, []), agent=False)
            got = [p for p, _ in binds]
            self.assertNotIn(home, got, "binding $HOME would expose every secret in it")
            self.assertIn(exe, got)

    def test_a_prefix_that_contains_a_protected_path_or_sits_at_the_root_is_refused(self):
        from model_bench.sandbox import runtime_root
        with tmpdir() as t:
            root = Path(t)
            (root / "bin").mkdir()
            (root / "lib").mkdir()
            exe = root / "bin" / "python3.12"
            exe.touch()
            home = root / "sub" / "home"                      # $HOME lives inside the candidate prefix
            home.mkdir(parents=True)
            self.assertEqual(runtime_root(exe, never=[str(home)]), exe, "a prefix above $HOME must not be bound")
            self.assertEqual(runtime_root(Path("/usr/bin/python3"), never=["/home"]), Path("/usr/bin/python3"),
                             "a root-level prefix is never bound whole")

    def test_the_bridges_own_interpreter_is_bound_with_its_prefix(self):
        # Seen 2026-12-11: the bench itself ran under a uv python3 (a venv first on PATH); the agent sandbox bound only that
        # binary, so `bridge.py inside` died loading libpython (exit 127) before pi ever started.
        with tmpdir() as t:
            home = Path(t) / "home"
            home.mkdir()
            d = self.prefix(home)
            sb = Sandbox(home=home)
            with mock.patch("sys.executable", str(d / "bin" / "python3.12")):
                binds, _ = sb.runtime(["/usr/bin/true"], {}, RunPaths(Path(t) / "w", Path(t) / "b", []), agent=True)
            self.assertIn(d, [p for p, _ in binds], binds)

    def test_a_virtualenv_bin_is_never_used_to_resolve_an_interpreter(self):
        from model_bench.sandbox import which
        with tmpdir() as t:
            venv, sysdir = Path(t) / "venv", Path(t) / "sys"
            (venv / "bin").mkdir(parents=True)
            (venv / "pyvenv.cfg").write_text("home = /x\n")
            sysdir.mkdir()
            for d in (venv / "bin", sysdir):
                exe = d / "python3"
                exe.write_text("#!/bin/sh\n")
                exe.chmod(0o755)
            got = which("python3", path=os.pathsep.join([str(venv / "bin"), str(sysdir)]))
            self.assertEqual(got, str(sysdir / "python3"))

    def test_a_system_interpreter_needs_no_bind(self):
        sb = Sandbox()
        binds, _ = sb.runtime(["/usr/bin/python3"], {}, RunPaths(Path("/w/gate"), None, []), agent=False)
        self.assertEqual([p for p, _ in binds if "python" in str(p)], [])


if __name__ == "__main__":
    unittest.main()
