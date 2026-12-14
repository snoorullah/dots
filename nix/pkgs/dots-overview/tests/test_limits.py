"""limits: the status line tee keeps five fields only; project/latest read the weekly window. Synthetic data only."""
import json
import os
import stat
import unittest

import helpers
from dots_overview import limits

NOW = 1_797_000_000
DAY = 86400


def doc(five=12.5, seven=61.0, resets=NOW + 4 * DAY, **extra):
    d = {"session_id": "abc-123", "model": {"id": "claude-opus-5"}, "rate_limits": {}}
    if five is not None:
        d["rate_limits"]["five_hour"] = {"used_percentage": five, "resets_at": NOW + 3600}
    if seven is not None:
        d["rate_limits"]["seven_day"] = {"used_percentage": seven, "resets_at": resets}
    d.update(extra)
    return d


def row(ts, pct, resets):
    return {"ts": ts, "sess": "s", "model": "m", "five_hour": None, "seven_day": {"pct": pct, "resets_at": resets}}


class TestParse(unittest.TestCase):
    def test_row_has_only_the_allowed_keys(self):
        r = limits.parse(doc(cwd="/home/x", transcript_path="/t.jsonl", workspace={"current_dir": "/p"}), NOW)
        self.assertEqual(set(r), {"ts", "sess", "model", "five_hour", "seven_day"})
        self.assertEqual(r["sess"], "abc-123")
        self.assertEqual(r["model"], "claude-opus-5")
        self.assertEqual(r["seven_day"], {"pct": 61.0, "resets_at": NOW + 4 * DAY})

    def test_none_without_rate_limits_or_with_a_bad_window(self):
        self.assertIsNone(limits.parse({"session_id": "a"}, NOW))
        self.assertIsNone(limits.parse(["x"], NOW))
        r = limits.parse(doc(five=140, seven=50), NOW)
        self.assertIsNone(r["five_hour"])
        self.assertEqual(r["seven_day"]["pct"], 50.0)
        self.assertIsNone(limits.parse(doc(five=140, seven=-1), NOW))

    def test_ids_with_odd_characters_are_dropped(self):
        d = doc()
        d["session_id"] = "/home/x/secret"
        self.assertEqual(limits.parse(d, NOW)["sess"], "")


class TestTee(helpers.Scratch):
    def setUp(self):
        super().setUp()
        self.path = self.root / "state" / "limits.jsonl"

    def test_writes_once_dedupes_then_writes_a_change(self):
        text = json.dumps(doc(cwd="/home/x", transcript_path="/t.jsonl", workspace={"current_dir": "/p"}))
        self.assertTrue(limits.tee(text, self.path, NOW))
        self.assertFalse(limits.tee(text, self.path, NOW + 60))
        self.assertEqual(len(limits.read_rows(self.path)), 1)
        raw = self.path.read_text()
        for bad in ("cwd", "transcript_path", "workspace", "/home/x"):
            self.assertNotIn(bad, raw)
        self.assertTrue(limits.tee(json.dumps(doc(seven=62.0)), self.path, NOW + 120))
        self.assertEqual(len(limits.read_rows(self.path)), 2)
        self.assertEqual(stat.S_IMODE(os.stat(self.path).st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(os.stat(self.path.parent).st_mode), 0o700)

    def test_same_values_after_ten_minutes_are_written_again(self):
        text = json.dumps(doc())
        self.assertTrue(limits.tee(text, self.path, NOW))
        self.assertTrue(limits.tee(text, self.path, NOW + 600))

    def test_invalid_json_creates_nothing(self):
        self.assertFalse(limits.tee("not json{", self.path, NOW))
        self.assertFalse(limits.tee(json.dumps({"a": 1}), self.path, NOW))
        self.assertFalse(self.path.exists())

    def test_read_rows_skips_bad_lines_and_missing_file(self):
        self.assertEqual(limits.read_rows(self.root / "nope"), [])
        self.path.parent.mkdir(parents=True)
        self.path.write_text('garbage\n{"ts": 1}\n[1]\n')
        self.assertEqual(limits.read_rows(self.path), [{"ts": 1}])


class TestProject(unittest.TestCase):
    def test_rate_from_first_to_current_row(self):
        resets = NOW + 4 * DAY
        start = resets - 7 * DAY
        now = start + 3 * DAY
        rows = [row(start + DAY, 10.0, resets), row(start + 3 * DAY, 30.0, resets)]
        p = limits.project(rows, now)
        self.assertEqual(p["projectedAtReset"], 70.0)          # 10%/day, 4 days left
        self.assertEqual(p["pct"], 30.0)
        self.assertEqual((p["resetsAt"], p["sampleTs"], p["source"]), (resets, now, "limits"))

    def test_short_history_uses_the_average_rate(self):
        resets = NOW + 4 * DAY
        now = resets - 7 * DAY + DAY
        p = limits.project([row(now, 10.0, resets)], now)
        self.assertEqual(p["projectedAtReset"], round(10.0 + 10.0 / DAY * (6 * DAY), 1))

    def test_rows_from_before_the_window_start_do_not_crash(self):
        resets = NOW + 30 * DAY
        p = limits.project([row(NOW - 60, 5.0, resets)], NOW)
        self.assertEqual(p["pct"], 5.0)

    def test_latest_ignores_stale_and_expired_rows(self):
        resets = NOW + DAY
        self.assertIsNone(limits.latest([row(NOW - 6 * 3600 - 1, 5.0, resets)], NOW))
        self.assertIsNone(limits.latest([row(NOW - 60, 5.0, NOW - 1)], NOW))
        self.assertIsNone(limits.project([], NOW))
        rows = [row(NOW - 600, 5.0, resets), row(NOW - 60, 6.0, resets), row(NOW - 30, 9.0, NOW - 5)]
        self.assertEqual(limits.latest(rows, NOW)["seven_day"]["pct"], 6.0)


if __name__ == "__main__":
    unittest.main()
