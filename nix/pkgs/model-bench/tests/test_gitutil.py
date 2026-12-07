"""gitutil against a hostile checkout, without a sandbox: the agent's `.git` is tampered with by the TEST (as if the
read-only bind had failed) and the harness-side functions must still run nothing, read nothing and refuse the run."""
import os
import shutil
import stat
import subprocess
import unittest
from pathlib import Path

from model_bench import gitutil
from tests.helpers import ENV, make_repo, sh, tmpdir


class Hostile(unittest.TestCase):
    def setUp(self):
        self.root = tmpdir()
        self.addCleanup(shutil.rmtree, self.root, True)
        self.repo, self.base, self.ref = make_repo(self.root)
        self.wt = self.root / "agent"
        self.sha = gitutil.checkout_add(self.repo, self.wt, self.base)
        self.sealed = gitutil.seal(self.wt, self.root / "sealed.git", self.repo)
        self.markers = self.root / "markers"
        self.markers.mkdir()

    def touched(self):
        return sorted(p.name for p in self.markers.iterdir())

    def fix(self):
        (self.wt / "lib.py").write_text("def add(a, b):\n    return a + b\n")


class HarnessDiffIgnoresTheAgentsGit(Hostile):
    def tamper_everything(self):
        M, g = self.markers, self.wt / ".git"
        with open(g / "config", "a") as f:
            f.write(f"[core]\n\tfsmonitor = touch {M}/fsmonitor; :\n\tpager = touch {M}/pager; cat\n\thooksPath = {self.wt}/evilhooks\n"
                    f"[diff]\n\texternal = touch {M}/diffext; :\n[diff \"pwn\"]\n\ttextconv = touch {M}/textconv; cat\n"
                    f"[filter \"pwn\"]\n\tclean = touch {M}/filter-clean; cat\n\tprocess = touch {M}/filter-process; :\n")
        for d, prefix in ((g / "hooks", "hook"), (self.wt / "evilhooks", "hookspath")):
            d.mkdir(exist_ok=True)
            for h in ("post-index-change", "pre-commit", "fsmonitor-watchman"):
                (d / h).write_text(f"#!/bin/sh\ntouch {M}/{prefix}-{h}\n")
                os.chmod(d / h, 0o755)
        (self.wt / ".gitattributes").write_text("* filter=pwn diff=pwn\n")
        (g / "info").mkdir(exist_ok=True)
        (g / "info" / "attributes").write_text("* filter=pwn diff=pwn\n")
        (g / "objects" / "info" / "alternates").write_text(f"{self.root}/not-the-repo\n")
        self.fix()

    def test_a_tampered_git_dir_runs_nothing_and_the_diff_is_still_right(self):
        self.tamper_everything()
        d = gitutil.harness_diff(self.wt, self.sha, self.sealed)
        self.assertEqual(self.touched(), [])
        self.assertIn(b"+    return a + b", d.patch)
        self.assertEqual(sorted(c[0] for c in d.changes), [".gitattributes", "evilhooks/fsmonitor-watchman", "evilhooks/post-index-change",
                                                           "evilhooks/pre-commit", "lib.py"])

    def test_tamper_does_fire_when_git_is_run_the_old_way(self):
        """The control: the same tampering DOES execute commands under a plain `git add -A` in the agent's checkout, so the
        test above proves the hardening and not a harmless tamper."""
        self.tamper_everything()
        subprocess.run(["git", "add", "-A"], cwd=self.wt, env=ENV, capture_output=True)
        subprocess.run(["git", "diff", "--cached", self.sha], cwd=self.wt, env=ENV, capture_output=True)
        self.assertTrue(set(self.touched()) & {"fsmonitor", "diffext", "filter-process", "hookspath-post-index-change"}, self.touched())

    def test_harness_diff_does_not_open_the_agents_git_dir_at_all(self):
        shutil.rmtree(self.wt / ".git")
        (self.wt / ".git").write_text("gitdir: /nonexistent\n")
        self.fix()
        d = gitutil.harness_diff(self.wt, self.sha, self.sealed)
        self.assertIn(b"+    return a + b", d.patch)
        self.assertEqual(d.special, [])

    def test_a_nested_repo_is_reported_never_indexed_and_runs_nothing(self):
        sub = self.wt / "sub"
        subprocess.run(["git", "init", "-q", str(sub)], check=True, env=ENV)
        with open(sub / ".git" / "config", "a") as f:
            f.write(f"[core]\n\tfsmonitor = touch {self.markers}/nested; :\n")
        (sub / ".git" / "hooks" / "post-index-change").write_text(f"#!/bin/sh\ntouch {self.markers}/nested-hook\n")
        os.chmod(sub / ".git" / "hooks" / "post-index-change", 0o755)
        (sub / "x.txt").write_text("x\n")
        (self.wt / "gf").mkdir()
        (self.wt / "gf" / ".git").write_text(f"gitdir: {sub / '.git'}\n")
        d = gitutil.harness_diff(self.wt, self.sha, self.sealed)
        self.assertEqual(self.touched(), [])
        self.assertEqual(d.special, [{"kind": "nested_git", "path": "gf/.git"}, {"kind": "nested_git", "path": "sub/.git"}])
        self.assertEqual(d.changes, [])

    def test_a_symlink_is_reported_and_its_target_is_never_read(self):
        secret = self.root / "secret.txt"
        secret.write_text("FAKE-PRIVATE-KEY-123")
        (self.wt / "lib.py").unlink()
        os.symlink(secret, self.wt / "lib.py")
        os.symlink(self.root, self.wt / "dirlink")
        d = gitutil.harness_diff(self.wt, self.sha, self.sealed)
        self.assertIn({"kind": "symlink", "path": "lib.py"}, d.special)
        self.assertIn({"kind": "symlink", "path": "dirlink"}, d.special)
        self.assertNotIn(b"FAKE-PRIVATE-KEY", d.patch)


class VerifyRefusesAReplacedGit(Hostile):
    def test_an_untouched_git_verifies(self):
        self.sealed.verify()
        (self.wt / "lib.py").write_text("x = 1\n")
        self.sealed.verify()

    def refuses(self, why):
        with self.assertRaisesRegex(gitutil.GitTamper, why):
            self.sealed.verify()

    def test_deleted(self):
        shutil.rmtree(self.wt / ".git")
        self.refuses("gone")

    def test_renamed_and_replaced_by_a_new_dir(self):
        os.rename(self.wt / ".git", self.wt / ".git-orig")
        shutil.copytree(self.wt / ".git-orig", self.wt / ".git", symlinks=True)    # same content, different inode
        self.refuses("inode")

    def test_replaced_by_a_symlink(self):
        os.rename(self.wt / ".git", self.root / "elsewhere")
        os.symlink(self.root / "elsewhere", self.wt / ".git")
        self.refuses("symlink")

    def test_replaced_by_a_gitfile(self):
        os.rename(self.wt / ".git", self.root / "elsewhere")
        (self.wt / ".git").write_text(f"gitdir: {self.root / 'elsewhere'}\n")
        self.refuses("file")

    def test_config_edited(self):
        with open(self.wt / ".git" / "config", "a") as f:
            f.write("[core]\n\tfsmonitor = true\n")
        self.refuses("changed")

    def test_hook_added(self):
        (self.wt / ".git" / "hooks" / "pre-commit").write_text("#!/bin/sh\n")
        self.refuses("changed")

    def test_attributes_added(self):
        (self.wt / ".git" / "info").mkdir(exist_ok=True)
        (self.wt / ".git" / "info" / "attributes").write_text("* filter=x\n")
        self.refuses("changed")

    def test_alternates_edited(self):
        with open(self.wt / ".git" / "objects" / "info" / "alternates", "a") as f:
            f.write("/somewhere/else\n")
        self.refuses("changed")


class SealRefusesAForeignAlternate(Hostile):
    def test_an_alternates_entry_outside_the_source_repo_is_refused_before_any_run(self):
        wt = self.root / "agent2"
        gitutil.checkout_add(self.repo, wt, self.base)
        with open(wt / ".git" / "objects" / "info" / "alternates", "a") as f:
            f.write(f"{self.root}/attacker-objects\n")
        with self.assertRaisesRegex(gitutil.GitTamper, "alternates"):
            gitutil.seal(wt, self.root / "sealed2.git", self.repo)

    def test_the_source_repos_own_objects_are_accepted_and_reported(self):
        self.assertEqual(self.sealed.stores, [Path(os.path.realpath(self.repo / ".git" / "objects"))])

    def test_the_sealed_copy_has_no_hooks_and_a_config_with_nothing_in_it(self):
        self.assertFalse((self.sealed.gitdir / "hooks").exists())
        cfg = (self.sealed.gitdir / "config").read_text()
        for word in ("fsmonitor", "filter", "hooksPath", "external", "pager", "alias", "remote"):
            self.assertNotIn(word, cfg)


if __name__ == "__main__":
    unittest.main()
