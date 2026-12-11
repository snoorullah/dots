import unittest
from pathlib import Path

from model_bench import task as T
from tests.helpers import make_repo, make_task, tmpdir


class Fixture(unittest.TestCase):
    def setUp(self):
        self.root = tmpdir()
        self.repo, self.base, self.ref = make_repo(self.root)

    def task(self, **over):
        return T.load_task(make_task(self.root, self.repo, self.base, self.ref, **over))


class Schema(Fixture):
    def test_loads_all_fields(self):
        t = self.task()
        self.assertEqual((t.id, t.max_turns, t.gate), ("demo-add", 10, [["python3", "check_add.py"]]))

    def test_unknown_key_is_rejected(self):
        with self.assertRaisesRegex(T.TaskError, "unknown"):
            self.task(surprise=1)

    def test_missing_key_is_rejected(self):
        d = make_task(self.root, self.repo, self.base, self.ref)
        (d / "task.toml").write_text((d / "task.toml").read_text().replace('title = "Fix add"\n', ""))
        with self.assertRaisesRegex(T.TaskError, "title"):
            T.load_task(d)

    def test_base_must_be_a_full_sha_not_a_ref(self):
        with self.assertRaisesRegex(T.TaskError, "base"):
            self.task(base="main")

    def test_empty_gate_is_rejected(self):
        with self.assertRaisesRegex(T.TaskError, "gate"):
            self.task(gate=[])

    def test_limits_must_be_positive(self):
        with self.assertRaisesRegex(T.TaskError, "max_turns"):
            self.task(max_turns=0)

    def test_hash_changes_with_the_spec(self):
        a = self.task().hash
        b = self.task(spec="Do something else").hash
        self.assertNotEqual(a, b)


class Implicit(Fixture):
    def test_gate_files_and_overlay_are_always_forbidden(self):
        t = self.task(gate=[["python3", "check_add.py"], ["python3", "-m", "unittest", "tests"]])
        (self.repo / "tests").mkdir()
        forb = T.implicit_forbidden(t, self.repo)
        self.assertIn("check_add.py", forb)       # overlay file, named in the gate
        self.assertIn("tests/**", forb)           # an existing directory named in the gate

    def test_flags_and_missing_names_are_not_paths(self):
        t = self.task(gate=[["python3", "-m", "unittest", "no_such_dir"]])
        self.assertEqual(sorted(g for g in T.implicit_forbidden(t, self.repo) if "unittest" in g or g.startswith("-")), [])


class Validate(Fixture):
    def test_valid_task(self):
        r = T.validate_task(self.task())
        self.assertEqual(r.problems, [])
        self.assertTrue(r.ok)
        self.assertEqual(r.checks["gate_on_base"]["passed"], False)
        self.assertEqual(r.checks["gate_on_reference"]["passed"], True)

    def test_gate_that_already_passes_on_base_is_invalid(self):
        (self.repo / "lib.py").write_text("def add(a, b):\n    return a + b\n")
        from tests.helpers import sh
        sh(["git", "-c", "commit.gpgsign=false", "commit", "-qam", "fixed"], self.repo)
        base = sh(["git", "rev-parse", "HEAD"], self.repo)
        d = make_task(self.root, self.repo, base, self.ref, tid="already")
        # the reference patch no longer applies, but the first failure reported must be the base gate
        r = T.validate_task(T.load_task(d))
        self.assertFalse(r.ok)
        self.assertTrue(any("passes on base" in p for p in r.problems), r.problems)

    def test_reference_that_does_not_fix_the_gate_is_invalid(self):
        bad = self.ref.replace("+    return a + b", "+    return a * b")
        r = T.validate_task(T.load_task(make_task(self.root, self.repo, self.base, bad, tid="wrongref")))
        self.assertFalse(r.ok)
        self.assertTrue(any("fails with the reference" in p for p in r.problems), r.problems)

    def test_reference_outside_allowed_paths_is_invalid(self):
        r = T.validate_task(self.task(allowed_paths=["README.md"]))
        self.assertTrue(any("scope" in p for p in r.problems), r.problems)

    def test_reference_over_max_diff_lines_is_invalid(self):
        r = T.validate_task(self.task(max_diff_lines=1))
        self.assertTrue(any("too_many_lines" in p for p in r.problems), r.problems)

    def test_reference_that_edits_the_gate_is_invalid(self):
        patch = self.ref + ("diff --git a/check_add.py b/check_add.py\n--- a/check_add.py\n+++ b/check_add.py\n"
                            "@@ -1,4 +1,5 @@\n import unittest\n+# touched\n from lib import add\n \n \n")
        r = T.validate_task(T.load_task(make_task(self.root, self.repo, self.base, patch, tid="gated",
                                                  allowed_paths=["lib.py", "check_add.py"])))
        self.assertFalse(r.ok)
        self.assertTrue(any("forbidden" in p for p in r.problems), r.problems)

    def test_unknown_base_is_invalid(self):
        r = T.validate_task(self.task(base="0" * 40))
        self.assertFalse(r.ok)
        self.assertTrue(any("base" in p for p in r.problems), r.problems)

    def test_validate_leaves_no_worktree_behind(self):
        T.validate_task(self.task())
        from tests.helpers import sh
        self.assertEqual(len(sh(["git", "worktree", "list"], self.repo).splitlines()), 1)


class Discover(Fixture):
    def test_reads_public_and_private_and_marks_source(self):
        priv = tmpdir()
        make_task(self.root, self.repo, self.base, self.ref, tid="pub")
        make_task(priv, self.repo, self.base, self.ref, tid="priv")
        got = {t.id: t.source for t in T.discover(self.root / "tasks", priv / "tasks")}
        self.assertEqual(got, {"pub": "public", "priv": "private"})

    def test_duplicate_id_across_roots_is_an_error(self):
        priv = tmpdir()
        make_task(self.root, self.repo, self.base, self.ref, tid="same")
        make_task(priv, self.repo, self.base, self.ref, tid="same")
        with self.assertRaisesRegex(T.TaskError, "duplicate"):
            T.discover(self.root / "tasks", priv / "tasks")

    def test_missing_private_dir_is_fine(self):
        make_task(self.root, self.repo, self.base, self.ref, tid="pub")
        self.assertEqual(len(T.discover(self.root / "tasks", self.root / "nope")), 1)


if __name__ == "__main__":
    unittest.main()
