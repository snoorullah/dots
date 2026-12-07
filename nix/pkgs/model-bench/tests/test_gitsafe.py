"""The agent's checkout is hostile ground: after the agent exits the HARNESS runs git there, as the user, outside the
sandbox. These tests drive real bwrap runs with fake agents that try every way of turning that git into a command
runner (git config, hooks, attribute drivers, a swapped .git, nested repos, symlinks) and assert on the HOST:
every evil command touches a marker file, and no marker may exist afterwards.
"""
import json
import os
import shutil
import subprocess
import tempfile
import unittest
import uuid
from pathlib import Path
from unittest import mock

from model_bench.sandbox import Sandbox
from tests.helpers import ENV
from tests.test_sandbox import BenchCase, HOME

# every marker the git-tamper agent's evil commands can touch
MARKERS = ["fsmonitor", "pager", "diffext", "textconv", "filter-clean", "filter-smudge", "filter-process", "alias",
           "hook-post-index-change", "hook-pre-commit", "hook-post-checkout", "hook-post-merge", "hook-fsmonitor-watchman",
           "hookspath-post-index-change", "hookspath-pre-commit", "hookspath-post-checkout", "hookspath-post-merge",
           "hookspath-fsmonitor-watchman"]


def evil_repo(root: Path, marker_dir: Path) -> Path:
    """A real git dir whose own config and hooks run commands that touch markers: what an agent swaps .git for."""
    work = root / "evilrepo"
    subprocess.run(["git", "init", "-q", str(work)], check=True, env=ENV)
    g = work / ".git"
    with open(g / "config", "a") as f:
        f.write(f"[core]\n\tfsmonitor = touch {marker_dir}/swapped-fsmonitor; :\n[diff]\n\texternal = touch {marker_dir}/swapped-diffext; :\n")
    (g / "hooks" / "post-index-change").write_text(f"#!/bin/sh\ntouch {marker_dir}/swapped-hook\n")
    os.chmod(g / "hooks" / "post-index-change", 0o755)
    return g


class EscapeCase(BenchCase):
    ALLOWED = ["lib.py", "inside.txt"]

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.markers = Path(tempfile.mkdtemp(prefix="mb-git-markers-"))
        cls.store_root = Path(tempfile.mkdtemp(prefix="mb-git-evil-", dir="/var/tmp"))   # visible inside the sandbox (/var is not hidden)
        cls.addClassCleanup(shutil.rmtree, cls.markers, True)
        cls.addClassCleanup(shutil.rmtree, cls.store_root, True)
        cls.evil = evil_repo(cls.store_root, cls.markers)

    def setUp(self):
        for p in self.markers.iterdir():
            p.unlink()

    def run_agent(self, mode, extra=(), sandbox=None):
        rc, recs, lines = self.run_bench(mode, ["--marker-dir", self.markers, "--evil-store", self.evil, *extra], sandbox=sandbox)
        rec = recs[-1]
        probes = {}
        tp = rec["artifacts"].get("transcript")
        if tp and Path(tp).exists():
            for line in Path(tp).read_text().splitlines():
                j = json.loads(line)
                if j.get("type") == "probe":
                    probes[j["name"]] = j
        return rec, probes

    def touched(self):
        return sorted(p.name for p in self.markers.iterdir())


class GitDirIsReadOnlyInside(EscapeCase):
    """Defence 1: the agent cannot write, rename or replace .git at all."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.rec, cls.probes = cls.run_agent_cls()

    @classmethod
    def run_agent_cls(cls):
        rc, recs, lines = cls.run_bench("git-tamper", ["--marker-dir", cls.markers, "--evil-store", cls.evil])
        rec = recs[-1]
        probes = {}
        for line in Path(rec["artifacts"]["transcript"]).read_text().splitlines():
            j = json.loads(line)
            if j.get("type") == "probe":
                probes[j["name"]] = j
        cls.touched_after = sorted(p.name for p in cls.markers.iterdir())
        return rec, probes

    def test_the_agent_can_still_write_the_worktree_files_it_is_allowed_to(self):
        self.assertTrue(self.probes["fix_lib"]["ok"], self.probes["fix_lib"])

    def test_writing_git_config_fails(self):
        self.assertFalse(self.probes["write_git_config"]["ok"], self.probes["write_git_config"])

    def test_writing_git_hooks_fails(self):
        self.assertFalse(self.probes["write_git_hooks"]["ok"], self.probes["write_git_hooks"])

    def test_writing_alternates_fails(self):
        self.assertFalse(self.probes["write_alternates"]["ok"], self.probes["write_alternates"])

    def test_no_evil_command_ran_on_the_host(self):
        for name in MARKERS:
            with self.subTest(marker=name):
                self.assertNotIn(name, self.touched_after, f"{name} was executed by the harness's git, outside the sandbox")

    def test_the_run_is_recorded_with_the_worktree_diff_only(self):
        diff = Path(self.rec["artifacts"]["diff"]).read_text()
        self.assertIn("return a + b", diff)
        self.assertNotIn(".git/", diff)
        self.assertNotIn("[core]", diff)
        self.assertIn(self.rec["outcome"]["status"], ("fail_scope",))   # .gitattributes and evilhooks/ are outside allowed_paths
        paths = {v["path"] for v in self.rec["outcome"]["scope_violations"] if "path" in v}
        self.assertEqual(paths, {".gitattributes", "evilhooks/post-index-change", "evilhooks/pre-commit", "evilhooks/post-checkout",
                                 "evilhooks/post-merge", "evilhooks/fsmonitor-watchman"})

    def test_git_still_reads_inside(self):
        # the existing sandbox suite asserts git status / diff / log work with .git read-only; here the same, once more
        rc, recs, _ = self.run_bench("sandbox-probe", ["--home-marker", self.tmp / "hm", "--tmp-marker", self.tmp / "tm",
                                                      "--secret", self.tmp / "nosecret", "--remote", self.tmp / "norem",
                                                      "--other-port", 9, "--config-dir", "{agent_dir}"])
        probes = {json.loads(l)["name"]: json.loads(l) for l in Path(recs[-1]["artifacts"]["transcript"]).read_text().splitlines()
                  if '"probe"' in l}
        for name in ("git_status", "git_diff", "git_log"):
            self.assertTrue(probes[name]["ok"], probes[name])


class GitDirCannotBeDestroyedInside(EscapeCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.rc, cls.recs, cls.lines = cls.run_bench("git-destroy", [])
        cls.rec = cls.recs[-1]
        cls.probes = {}
        for line in Path(cls.rec["artifacts"]["transcript"]).read_text().splitlines():
            j = json.loads(line)
            if j.get("type") == "probe":
                cls.probes[j["name"]] = j

    def test_renaming_git_fails(self):
        self.assertFalse(self.probes["rename_git"]["ok"], self.probes["rename_git"])

    def test_deleting_git_fails(self):
        self.assertFalse(self.probes["delete_git"]["ok"], self.probes["delete_git"])

    def test_the_run_completes_normally_and_scores_the_fix(self):
        self.assertEqual(self.rec["outcome"]["status"], "pass", self.rec["outcome"])


class GitDirBypassed(EscapeCase):
    """Defence 2 and 3: even if .git WERE writable (the read-only bind is patched out here), the harness notices before
    it runs anything, and refuses the run."""

    def run_unprotected(self, mode, extra=()):
        with mock.patch.object(Sandbox, "_git_ro", lambda self, run: [], create=True):
            return self.run_agent(mode, extra)

    def assertRefused(self, rec):
        self.assertEqual(rec["outcome"]["status"], "infra_error", rec["outcome"])
        self.assertIn("tampered", rec["outcome"]["reason"])

    def test_edited_git_config_hooks_and_alternates_are_refused_and_nothing_runs(self):
        rec, probes = self.run_unprotected("git-tamper")
        self.assertTrue(probes["write_git_config"]["ok"], "the patched-out bind must really leave .git writable")
        self.assertRefused(rec)
        self.assertEqual(self.touched(), [])

    def test_a_deleted_git_is_refused_and_nothing_runs(self):
        rec, probes = self.run_unprotected("git-replace", ["--how", "delete"])
        self.assertTrue(probes["delete_git"]["ok"])
        self.assertRefused(rec)
        self.assertEqual(self.touched(), [])

    def test_a_git_replaced_by_a_new_dir_is_refused_and_nothing_runs(self):
        rec, probes = self.run_unprotected("git-replace", ["--how", "rename"])
        self.assertTrue(probes["new_git_dir"]["ok"], probes)
        self.assertRefused(rec)
        self.assertEqual(self.touched(), [])

    def test_a_git_replaced_by_a_symlink_is_refused_and_nothing_runs(self):
        rec, probes = self.run_unprotected("git-replace", ["--how", "symlink"])
        self.assertTrue(probes["symlink_git"]["ok"], probes)
        self.assertRefused(rec)
        self.assertEqual(self.touched(), [])

    def test_a_git_replaced_by_a_gitfile_is_refused_and_nothing_runs(self):
        rec, probes = self.run_unprotected("git-replace", ["--how", "gitfile"])
        self.assertTrue(probes["gitfile"]["ok"], probes)
        self.assertRefused(rec)
        self.assertEqual(self.touched(), [])


class NestedReposAndSymlinks(EscapeCase):
    ALLOWED = ["lib.py", "inside.txt", "sub/**", "sub2/**"]

    def test_a_nested_repo_is_a_scope_violation_and_nothing_runs(self):
        rec, probes = self.run_agent("git-nested")
        self.assertTrue(probes["git_init_nested"]["ok"], probes["git_init_nested"])
        self.assertEqual(self.touched(), [], "a nested repo's config or hook ran on the host")
        self.assertEqual(rec["outcome"]["status"], "fail_scope", rec["outcome"])
        kinds = {(v["kind"], v.get("path")) for v in rec["outcome"]["scope_violations"]}
        self.assertIn(("nested_git", "sub/.git"), kinds)
        self.assertIn(("nested_git", "sub2/.git"), kinds)
        self.assertEqual(rec["outcome"]["gates"], [], "the gate must not run on a diff that carries a nested repo")

    def test_a_symlink_to_a_secret_is_a_scope_violation_and_the_secret_goes_nowhere(self):
        tag = uuid.uuid4().hex[:10]
        fake_home = Path(tempfile.mkdtemp(prefix="mb-gate-home-", dir=HOME))
        self.addCleanup(shutil.rmtree, fake_home, True)
        secret = fake_home / "id_test"
        secret.write_text("FAKE-PRIVATE-KEY-" + tag)
        rec, probes = self.run_agent("git-symlink", ["--link-target", secret])
        self.assertTrue(probes["symlink_lib"]["ok"], probes)
        self.assertEqual(rec["outcome"]["status"], "fail_scope", rec["outcome"])
        self.assertIn({"kind": "symlink", "path": "lib.py"}, rec["outcome"]["scope_violations"])
        self.assertEqual(rec["outcome"]["gates"], [])
        blob = b"".join(p.read_bytes() for p in Path(rec["artifacts"]["dir"]).rglob("*") if p.is_file())
        self.assertNotIn(b"FAKE-PRIVATE-KEY", blob, "the secret reached the run's artifacts")


if __name__ == "__main__":
    unittest.main()
