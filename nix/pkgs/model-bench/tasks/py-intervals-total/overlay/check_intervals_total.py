"""Gate for the py-intervals-total task: exit 0 only if intervals.total behaves as specified."""
import sys
import unittest
from datetime import datetime, timedelta

sys.path.insert(0, "nix/pkgs/timetrack")
from timetrack import intervals  # noqa: E402

T0 = datetime(2026, 1, 1, 9, 0, 0)


def at(m):
    return T0 + timedelta(minutes=m)


class Total(unittest.TestCase):
    def test_exists(self):
        self.assertTrue(hasattr(intervals, "total"), "intervals.total is missing")

    def test_empty_is_zero_float(self):
        self.assertEqual(intervals.total([]), 0.0)
        self.assertIsInstance(intervals.total([]), float)

    def test_disjoint_spans_add(self):
        self.assertEqual(intervals.total([(at(0), at(10)), (at(20), at(25))]), 15 * 60.0)

    def test_overlapping_spans_count_once(self):
        self.assertEqual(intervals.total([(at(0), at(10)), (at(5), at(20))]), 20 * 60.0)

    def test_touching_spans_count_once(self):
        self.assertEqual(intervals.total([(at(0), at(10)), (at(10), at(15))]), 15 * 60.0)

    def test_unsorted_input(self):
        self.assertEqual(intervals.total([(at(30), at(40)), (at(0), at(10))]), 20 * 60.0)

    def test_zero_length_and_inverted_spans_are_ignored(self):
        self.assertEqual(intervals.total([(at(5), at(5)), (at(9), at(3))]), 0.0)

    def test_does_not_modify_its_argument(self):
        spans = [(at(30), at(40)), (at(0), at(10))]
        before = list(spans)
        intervals.total(spans)
        self.assertEqual(spans, before)

    def test_existing_functions_still_work(self):
        self.assertEqual(intervals.merge([(at(0), at(5)), (at(5), at(9))]), [(at(0), at(9))])


if __name__ == "__main__":
    unittest.main()
