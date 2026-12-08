"""Gate for py-calendar-working-days: exit 0 only if calendar_.working_days behaves as specified."""
import sys
import unittest
from datetime import date

sys.path.insert(0, "nix/pkgs/timetrack")
from timetrack import calendar_  # noqa: E402

SAT_SUN = {5, 6}


class WorkingDays(unittest.TestCase):
    def test_exists(self):
        self.assertTrue(hasattr(calendar_, "working_days"), "calendar_.working_days is missing")

    def test_plain_month(self):
        # November 2026 starts on a Sunday: 30 days, 5 Sundays, 4 Saturdays
        self.assertEqual(calendar_.working_days(2026, 11, set(), SAT_SUN), 21)

    def test_returns_int(self):
        self.assertIsInstance(calendar_.working_days(2026, 11, set(), SAT_SUN), int)

    def test_weekday_holiday_is_removed(self):
        self.assertEqual(calendar_.working_days(2026, 11, {date(2026, 11, 2)}, SAT_SUN), 20)

    def test_holiday_on_a_weekend_is_not_counted_twice(self):
        self.assertEqual(calendar_.working_days(2026, 11, {date(2026, 11, 7)}, SAT_SUN), 21)

    def test_holidays_outside_the_month_are_ignored(self):
        h = {date(2026, 10, 30), date(2026, 12, 1), date(2025, 11, 3)}
        self.assertEqual(calendar_.working_days(2026, 11, h, SAT_SUN), 21)

    def test_holidays_may_be_a_list(self):
        self.assertEqual(calendar_.working_days(2026, 11, [date(2026, 11, 2), date(2026, 11, 3)], SAT_SUN), 19)

    def test_leap_february(self):
        self.assertEqual(calendar_.working_days(2024, 2, [], SAT_SUN), 21)
        self.assertEqual(calendar_.working_days(2025, 2, [], SAT_SUN), 20)

    def test_no_weekend_means_every_day(self):
        self.assertEqual(calendar_.working_days(2026, 11, set(), set()), 30)
        self.assertEqual(calendar_.working_days(2026, 12, set(), set()), 31)

    def test_other_week_off_days(self):
        h = {date(2026, 12, 25), date(2026, 12, 24), date(2027, 1, 1)}
        self.assertEqual(calendar_.working_days(2026, 12, h, {4, 5}), 22)

    def test_all_days_off(self):
        self.assertEqual(calendar_.working_days(2026, 11, set(), set(range(7))), 0)

    def test_classify_is_unchanged(self):
        self.assertEqual(calendar_.classify(date(2026, 11, 2), set(), SAT_SUN, 8), ("working", None, 480))
        self.assertEqual(calendar_.classify(date(2026, 11, 7), set(), SAT_SUN, 8), ("weekend", None, 0))
        self.assertEqual(calendar_.classify(date(2026, 11, 2), {date(2026, 11, 2)}, SAT_SUN, 8), ("holiday", None, 0))


if __name__ == "__main__":
    unittest.main()
