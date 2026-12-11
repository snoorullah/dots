"""llama-server on a machine where it only sees the GPU through a wrapper (nixglhost): the wrapper's path is found
at launch (never written into the matrix), and a server that fell back to the CPU is refused, recorded."""
import os
import stat
import sys
import textwrap
import unittest
from pathlib import Path
from unittest import mock

from model_bench import cli, record, runtime
from model_bench.runtime import InfraError, resolve_wrapper
from tests.gguf_fixture import build_gguf
from tests.helpers import make_repo, make_task, tmpdir
from tests.test_e2e import AGENT, FakeProbe, matrix_text


def script(path: Path, body: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("#!/bin/sh\n" + textwrap.dedent(body))
    path.chmod(path.stat().st_mode | stat.S_IXUSR)
    return path


class Resolve(unittest.TestCase):
    def setUp(self):
        self.tmp = tmpdir()
        self.real = script(self.tmp / "store" / "bin" / "nixglhost", "exec \"$@\"\n")
        self.hint = script(self.tmp / "profile" / "quickshell", f'exec "{self.real}"  /somewhere/quickshell "$@"\n')
        p = mock.patch.dict(os.environ, {"PATH": "/usr/bin:/bin"})
        p.start()
        self.addCleanup(p.stop)
        os.environ.pop("MODEL_BENCH_GPU_WRAPPER", None)

    def test_the_path_is_read_from_a_wrapper_script_that_names_it(self):
        self.assertEqual(resolve_wrapper("nixglhost", [str(self.hint)]), str(self.real))

    def test_an_explicit_path_wins(self):
        other = script(self.tmp / "other" / "nixglhost", "exec \"$@\"\n")
        self.assertEqual(resolve_wrapper("nixglhost", [str(self.hint)], explicit=str(other)), str(other))

    def test_the_environment_wins_over_hints_and_path_wins_over_hints(self):
        other = script(self.tmp / "other" / "nixglhost", "exec \"$@\"\n")
        with mock.patch.dict(os.environ, {"MODEL_BENCH_GPU_WRAPPER": str(other)}):
            self.assertEqual(resolve_wrapper("nixglhost", [str(self.hint)]), str(other))
        with mock.patch.dict(os.environ, {"PATH": f"{other.parent}:/usr/bin"}):
            self.assertEqual(resolve_wrapper("nixglhost", [str(self.hint)]), str(other))

    def test_a_tilde_in_a_hint_is_the_home_directory(self):
        with mock.patch.dict(os.environ, {"HOME": str(self.tmp)}):
            self.assertEqual(resolve_wrapper("nixglhost", ["~/profile/quickshell"]), str(self.real))

    def test_not_found_says_where_it_looked(self):
        with self.assertRaisesRegex(InfraError, r"nixglhost.*not found.*quickshell"):
            resolve_wrapper("nixglhost", [str(self.tmp / "profile" / "quickshell-missing")])
        self.hint.write_text("#!/bin/sh\nexec /usr/bin/true\n")        # a hint that does not name it
        with self.assertRaisesRegex(InfraError, "nixglhost"):
            resolve_wrapper("nixglhost", [str(self.hint)])

    def test_a_named_path_that_is_not_executable_is_not_used(self):
        self.real.chmod(0o644)
        with self.assertRaisesRegex(InfraError, "nixglhost"):
            resolve_wrapper("nixglhost", [str(self.hint)])


class GpuProbe(FakeProbe):
    """nvidia-smi as the test wants it: a compute process for the stub's pid (GPU in use), none (fell back to CPU),
    or unreadable."""

    def __init__(self, marker: Path, mode="gpu", mib=4000):
        super().__init__()
        self.marker, self.mode, self.mib = marker, mode, mib

    def gpu_processes(self):
        if self.mode == "unreadable":
            return None
        if self.mode == "cpu" or not self.marker.exists():
            return [{"pid": 1, "name": "/usr/bin/other", "mib": 3000}]       # somebody else's, never ours
        return [{"pid": int(self.marker.read_text().split()[0]), "name": "/x/llama-server", "mib": self.mib}]


class Launch(unittest.TestCase):
    def setUp(self):
        self.tmp = tmpdir()
        repo, base, ref = make_repo(self.tmp)
        self.task_dir = make_task(self.tmp, repo, base, ref, timeout_s=3, max_turns=4)
        self.model = self.tmp / "model.gguf"
        build_gguf(self.model)
        self.marker = self.tmp / "runtime-started"
        self.used = self.tmp / "wrapper-used"
        script(self.tmp / "bin" / "nixglhost", f'echo "$@" >> "{self.used}"\nexec "$@"\n')
        script(self.tmp / "profile" / "wrapper", f'exec "{self.tmp}/bin/nixglhost"  /usr/bin/true "$@"\n')
        env = {"MODEL_BENCH_STATE": str(self.tmp / "state"), "MODEL_BENCH_PUBLIC_TASKS": str(self.tmp / "tasks"),
               "MODEL_BENCH_PRIVATE_TASKS": str(self.tmp / "none"), "PATH": "/usr/bin:/bin"}
        p = mock.patch.dict(os.environ, env)
        p.start()
        self.addCleanup(p.stop)
        os.environ.pop("MODEL_BENCH_GPU_WRAPPER", None)
        self.lines = []

    def run_bench(self, mode="gpu", extra='gpu_wrapper = "nixglhost"\ngpu_wrapper_hints = ["PROFILE"]', repeat=1):
        extra = extra.replace("PROFILE", str(self.tmp / "profile" / "wrapper"))
        patch = self.task_dir / "reference.patch"
        agents = {"ok": ("reference", f'"--patch", "{patch}", ')}
        mf = self.tmp / "matrix.toml"
        mf.write_text(matrix_text(self.tmp, self.model, agents, self.marker, extra_runtime="require_gpu = true\n" + extra))
        rc = cli.main(["run", "--matrix", str(mf), "--repeat", str(repeat)], probe=GpuProbe(self.marker, mode), out=self.lines.append)
        return rc, record.read_records(self.tmp / "state" / "runs.jsonl")

    def test_the_server_is_started_through_the_wrapper_and_the_gpu_use_is_recorded(self):
        rc, recs = self.run_bench()
        self.assertEqual([r["outcome"]["status"] for r in recs], ["pass"], self.lines)
        self.assertTrue(self.used.exists(), "the stub must have been launched through the wrapper")
        self.assertIn("llama", " ".join(self.used.read_text().split()))
        rt = recs[0]["stack"]["runtime"]
        self.assertEqual((rt["gpu_wrapper"], rt["gpu_mib"]), ("nixglhost", 4000))

    def test_a_server_that_fell_back_to_the_cpu_refuses_the_cell(self):
        rc, recs = self.run_bench(mode="cpu", repeat=2)
        self.assertEqual([r["outcome"]["status"] for r in recs], ["refused", "refused"])
        for r in recs:
            self.assertFalse(r["preflight"]["ok"])
            self.assertRegex(" ".join(r["preflight"]["reasons"]), "not using the GPU")
            self.assertEqual(r["outcome"]["gates"], [])
        pid = int(self.marker.read_text().split()[0])
        import time
        time.sleep(0.3)
        with self.assertRaises(ProcessLookupError):
            os.kill(pid, 0)                    # and the server that was running on the CPU is stopped

    def test_an_unreadable_nvidia_smi_cannot_confirm_so_it_refuses(self):
        rc, recs = self.run_bench(mode="unreadable")
        self.assertEqual([r["outcome"]["status"] for r in recs], ["refused"])
        self.assertRegex(" ".join(recs[0]["preflight"]["reasons"]), "cannot confirm")

    def test_a_wrapper_that_cannot_be_found_is_an_infra_error_with_where_it_looked(self):
        rc, recs = self.run_bench(extra='gpu_wrapper = "nixglhost"\ngpu_wrapper_hints = ["/nonexistent/hint"]')
        self.assertEqual([r["outcome"]["status"] for r in recs], ["infra_error"])
        self.assertIn("/nonexistent/hint", recs[0]["outcome"]["reason"])
        self.assertFalse(self.marker.exists())

    def test_without_a_wrapper_the_gpu_is_still_checked(self):
        rc, recs = self.run_bench(mode="cpu", extra="")
        self.assertEqual([r["outcome"]["status"] for r in recs], ["refused"])
        self.assertFalse(self.used.exists())


if __name__ == "__main__":
    unittest.main()
