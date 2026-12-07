import unittest

from model_bench.scope import check_scope, matches


def C(path, a=1, d=0, binary=False):
    return (path, a, d, binary)


class Glob(unittest.TestCase):
    def test_star_stays_in_one_directory(self):
        self.assertTrue(matches("a/b.py", ["a/*.py"]))
        self.assertFalse(matches("a/x/b.py", ["a/*.py"]))

    def test_double_star_crosses_directories(self):
        self.assertTrue(matches("a/x/y/b.py", ["a/**"]))
        self.assertTrue(matches("a/b.py", ["a/**"]))
        self.assertFalse(matches("ab/b.py", ["a/**"]))

    def test_dot_is_literal_and_question_mark_is_one_char(self):
        self.assertFalse(matches("libXpy", ["lib.py"]))
        self.assertTrue(matches("lib1.py", ["lib?.py"]))


class Scope(unittest.TestCase):
    def kinds(self, r):
        return sorted(v["kind"] for v in r.violations)

    def test_clean_diff(self):
        r = check_scope([C("lib.py", 2, 1)], ["lib.py"], [], 10)
        self.assertEqual((r.violations, r.diff_lines), ([], 3))

    def test_path_outside_allowed(self):
        r = check_scope([C("other.py")], ["lib.py"], [], 10)
        self.assertEqual(self.kinds(r), ["outside_allowed"])

    def test_forbidden_wins_over_allowed(self):
        r = check_scope([C("tests/t.py")], ["tests/**"], ["tests/t.py"], 10)
        self.assertEqual(self.kinds(r), ["forbidden"])

    def test_too_many_lines_counts_added_and_deleted(self):
        r = check_scope([C("lib.py", 6, 5)], ["lib.py"], [], 10)
        self.assertEqual(self.kinds(r), ["too_many_lines"])
        self.assertEqual(r.diff_lines, 11)

    def test_exactly_the_limit_is_allowed(self):
        self.assertEqual(check_scope([C("lib.py", 5, 5)], ["lib.py"], [], 10).violations, [])

    def test_binary_file_is_a_violation_even_when_allowed(self):
        r = check_scope([C("lib.py", binary=True)], ["lib.py"], [], 10)
        self.assertEqual(self.kinds(r), ["binary"])

    def test_every_offending_path_is_reported(self):
        r = check_scope([C("a"), C("b")], ["lib.py"], [], 10)
        self.assertEqual([v["path"] for v in r.violations], ["a", "b"])


if __name__ == "__main__":
    unittest.main()
