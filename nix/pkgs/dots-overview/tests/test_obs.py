"""obs: daily rollup, candidates seed, report flags, systemd units. Synthetic data only."""
import json
import os
import re
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import helpers
from dots_overview import agent_metrics as am
from dots_overview import config, obs
from dots_overview import model_metrics as mm

NOW = int(datetime(2026, 3, 11, 15, 0, 0).timestamp())        # a Wednesday
D0 = "2026-03-11"
DAY = 86400


def ev(**k):
    base = dict(src="delegate", ts=NOW - 600, model="loc-a", lane="local", prompt=1000, cached=400, out=100, usd=0.0, wall=10.0,
                requests=2, offloaded=True, ok=True, task="t1", gated=True)
    base.update(k)
    return base


def cdays(day=D0, models=None, sessions=None):
    return {day: {"models": models or {"claude-sonnet-5-5": [100, 200, 300, 4000, 7]}, "sessions": sessions or {"s1": [100, 200, 300, 4000, 7]}}}


class TestClaudeDays(helpers.Scratch):
    def test_folds_models_and_sessions_and_counts_turns(self):
        proj = self.root / "p"
        (proj / "pr" / "sA" / "subagents").mkdir(parents=True)
        line = lambda mid, m, i, o: json.dumps({"type": "assistant", "timestamp": "2026-03-11T10:00:00.000Z", "message": {
            "id": mid, "model": m, "usage": {"input_tokens": i, "output_tokens": o, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 2},
            "content": [{"type": "text", "text": "SECRET"}]}}) + "\n"
        (proj / "pr" / "sA.jsonl").write_text(line("a", "claude-opus-5", 10, 20) + line("b", "claude-sonnet-5-5", 1, 2))
        (proj / "pr" / "sA" / "subagents" / "x.jsonl").write_text(line("c", "claude-sonnet-5-5", 5, 5))
        cache = {}
        am.scan_transcripts(proj, cache, am.DayMap(), 0, workers=1)
        d = am.claude_days(cache)
        day = next(iter(d))
        self.assertEqual(list(d[day]["sessions"]), ["sA"])                     # the subagent folds into its parent
        self.assertEqual(d[day]["sessions"]["sA"], [16, 27, 3, 6, 3])
        self.assertEqual(d[day]["models"]["claude-sonnet-5-5"], [6, 7, 2, 4, 2])
        self.assertNotIn("SECRET", json.dumps(d))


class TestRollup(unittest.TestCase):
    P = mm.load_prices()
    R = obs.load_rules()

    def day(self, events, cd=None, cands=0):
        return obs.rollup_day(D0, events, cd or cdays(), self.P, am.DayMap(), NOW, self.R, cands)

    def test_routes_tasks_tokens_pass_rate_median_wall(self):
        evs = [ev(task="a", wall=10), ev(task="a", wall=5, requests=1), ev(task="b", wall=100, ok=False, status="x"),
               ev(task="c", wall=40),
               ev(lane="openrouter", model="v/m", task="d", usd=0.01, prompt=500, cached=0, out=50, wall=7)]
        r = self.day(evs)
        loc, orr = r["routes"]["local"], r["routes"]["openrouter"]
        self.assertEqual(loc["tasks"], 3)
        self.assertEqual((loc["gated"], loc["passed"]), (3, 2))
        self.assertAlmostEqual(loc["passRate"], 2 / 3)
        self.assertEqual(loc["medianWallSec"], 40)                    # per-task wall sums: a=15, b=100, c=40
        self.assertEqual(loc["tokens"]["fresh"], 4 * (600 + 100))
        self.assertEqual(loc["models"][0]["failures"], 1)
        self.assertEqual((orr["tasks"], orr["usd"]), (1, 0.01))
        self.assertEqual(r["v"], 2)

    def test_pass_rate_is_null_without_a_gate(self):
        r = self.day([ev(src="pi", gated=False, task="s")])
        self.assertIsNone(r["routes"]["local"]["passRate"])
        self.assertEqual(r["routes"]["local"]["gated"], 0)

    def test_bench_runs_are_kept_apart(self):
        r = self.day([ev(src="bench", offloaded=False, ok=False, task="b1"), ev(src="bench", offloaded=False, task="b2")])
        self.assertEqual(r["routes"]["local"]["tasks"], 0)
        self.assertEqual((r["bench"]["runs"], r["bench"]["passed"]), (2, 1))

    def test_claude_route_and_cheap_share(self):
        r = self.day([ev(task="a"), ev(task="b")], cdays(sessions={"s1": [1, 1, 1, 1, 1], "s2": [1, 1, 1, 1, 1]}))
        self.assertEqual(r["routes"]["claude"]["tasks"], 2)
        self.assertEqual(r["routes"]["claude"]["turns"], 7)
        self.assertEqual(r["routes"]["claude"]["tokens"], {"in": 100, "out": 200, "cacheWrite": 300, "cacheRead": 4000, "fresh": 600})
        self.assertAlmostEqual(r["cheapShare"]["tokens"], 1400 / (1400 + 600))
        self.assertGreater(r["routes"]["claude"]["usd"], 0)

    def test_no_work_gives_null_shares(self):
        r = obs.rollup_day(D0, [], {}, self.P, am.DayMap(), NOW, self.R, 0)
        self.assertIsNone(r["cheapShare"]["tokens"])
        self.assertEqual(r["routes"]["claude"]["tasks"], 0)

    def test_claude_fresh_week_to_date_and_cap(self):
        cd = {}
        for n, d in enumerate(("2026-03-09", "2026-03-10", D0)):          # Mon Tue Wed
            cd.update(cdays(d, {"claude-sonnet-5-5": [10, 20, 30, 999, 1]}))
        cd.update(cdays("2026-03-08", {"claude-sonnet-5-5": [1000, 0, 0, 0, 1]}))   # last week's Sunday: not in this week
        r = self.day([], cd)
        self.assertEqual(r["claude"]["freshTokens"], 60)
        self.assertEqual(r["claude"]["weekFreshToDate"], 180)
        self.assertEqual(r["claude"]["weekCap"], 120_000_000)

    def test_weekly_fraction_is_week_to_date_over_the_cap(self):
        cd = {}
        for d in ("2026-03-09", D0):
            cd.update(cdays(d, {"claude-sonnet-5-5": [30_000_000, 0, 0, 5, 1]}))
        r = self.day([], cd)
        self.assertEqual(r["claude"]["weekly_fraction"], 0.5)
        self.assertTrue(r["claude"]["capIsProxy"])
        self.assertEqual(obs.rollup_day(D0, [], {}, self.P, am.DayMap(), NOW, self.R, 0)["claude"]["weekly_fraction"], 0.0)

    def test_cap_override_file(self):
        s = helpers.Scratch()
        s.setUp()
        f = s.root / "r.json"
        f.write_text(json.dumps({"claudeWeeklyCapFresh": 60_000_000}))
        rules = obs.load_rules(f)
        self.assertEqual(rules["claudeWeeklyCapFresh"], 60_000_000)
        cd = cdays(D0, {"claude-sonnet-5-5": [30_000_000, 0, 0, 0, 1]})
        r = obs.rollup_day(D0, [], cd, self.P, am.DayMap(), NOW, rules, 0)
        self.assertEqual(r["claude"]["weekly_fraction"], 0.5)
        for bad in ("nope", json.dumps({"claudeWeeklyCapFresh": -5}), json.dumps({"claudeWeeklyCapFresh": "x"})):
            f.write_text(bad)
            self.assertEqual(obs.load_rules(f)["claudeWeeklyCapFresh"], 120_000_000)

    def test_savings_use_countable_runs_only(self):
        r = self.day([ev(prompt=1_000_000, cached=0, out=0), ev(ok=False, prompt=5_000_000), ev(src="bench", offloaded=False, prompt=9_000_000)])
        self.assertAlmostEqual(r["savings"]["claudeUsd"], 2.0)
        self.assertTrue(r["savings"]["isEstimate"])
        self.assertTrue(r["savings"]["isUpperBound"])
        self.assertEqual(r["savings"]["tier"], "sonnet")

    def test_escalations_say_no_jobs_and_candidates_counted(self):
        r = self.day([], cands=3)
        self.assertEqual((r["escalations"]["n"], r["escalations"]["rate"]), (0, None))
        self.assertEqual(r["candidates"]["added"], 3)

    def test_no_text_or_paths(self):
        s = json.dumps(self.day([ev()]))
        self.assertNotIn("/home", s)


class TestWriter(helpers.Scratch):
    def setUp(self):
        super().setUp()
        self.od = self.root / "obs"
        self.R = obs.load_rules()
        self.P = mm.load_prices()

    def write(self, events, cd, now=NOW):
        return obs.write_rollups(events, cd, self.P, am.DayMap(), now, self.R, self.od, backfill_days=3)

    def test_backfills_missing_days_and_never_rewrites_a_settled_day(self):
        y = (datetime.fromtimestamp(NOW) - timedelta(days=obs.SETTLE_DAYS)).strftime("%Y-%m-%d")
        cd = {**cdays(y), **cdays(D0)}
        w = self.write([ev(ts=NOW - DAY)], cd)
        self.assertIn(y, w)
        self.assertTrue((self.od / f"{y}.json").exists())
        first = (self.od / f"{y}.json").read_text()
        self.write([ev(ts=NOW - DAY), ev(ts=NOW - DAY, task="more")], cd)
        self.assertEqual((self.od / f"{y}.json").read_text(), first)            # settled: written once
        self.assertTrue(json.loads((self.od / f"{D0}.json").read_text())["final"] is False)

    def test_yesterdays_v2_day_is_refreshed_but_a_v1_day_is_never_upgraded(self):
        y = (datetime.fromtimestamp(NOW) - timedelta(days=1)).strftime("%Y-%m-%d")
        cd = {**cdays(y), **cdays(D0)}
        self.write([ev(ts=NOW - DAY)], cd)
        self.write([ev(ts=NOW - DAY), ev(ts=NOW - DAY, task="more")], cd)
        self.assertEqual(json.loads((self.od / f"{y}.json").read_text())["routes"]["local"]["tasks"], 2)    # outcomes still arriving
        (self.od / f"{y}.json").write_text(json.dumps({"v": 1, "day": y}))
        self.write([ev(ts=NOW - DAY)], cd)
        self.assertEqual(json.loads((self.od / f"{y}.json").read_text()), {"v": 1, "day": y})

    def test_load_rollups_reads_v1_and_v2_and_skips_the_rest(self):
        for day, v in (("2026-03-09", 1), ("2026-03-10", 2), ("2026-03-08", 3)):
            (self.od).mkdir(exist_ok=True)
            (self.od / f"{day}.json").write_text(json.dumps({"v": v, "day": day}))
        self.assertEqual([r["day"] for r in obs.load_rollups(self.od)], ["2026-03-09", "2026-03-10"])

    def test_today_is_rewritten_and_files_are_0600(self):
        self.write([ev()], cdays())
        a = json.loads((self.od / f"{D0}.json").read_text())["routes"]["local"]["tasks"]
        self.write([ev(), ev(task="t2")], cdays())
        self.assertEqual(json.loads((self.od / f"{D0}.json").read_text())["routes"]["local"]["tasks"], a + 1)
        self.assertEqual(os.stat(self.od / f"{D0}.json").st_mode & 0o777, 0o600)

    def test_days_with_no_data_get_no_file(self):
        self.write([], {})
        self.assertEqual([p.name for p in self.od.glob("*.json")], [f"{D0}.json"])


class TestCandidates(helpers.Scratch):
    def cand(self, run, **k):
        c = {"run": run, "repo": "/r/x", "base": "abc", "promptSha256": "ff", "cell": "m/ollama/pi", "routed": "local",
             "status": "fail_gate", "reason": "gate failed", "gateArgv": [["pytest", "-q"]]}
        c.update(k)
        return ev(ok=False, task=run, cand=c, ts=NOW - 100)

    def test_harvest_appends_once_and_keeps_no_prompt(self):
        p = self.root / "obs" / "candidates.jsonl"
        evs = [self.cand("r1"), ev(task="ok"), ev(src="bench", offloaded=False, ok=False, task="b")]
        self.assertEqual(obs.harvest_candidates(evs, p), 1)
        self.assertEqual(obs.harvest_candidates(evs + [self.cand("r2")], p), 1)             # r1 is not added twice
        rows = [json.loads(l) for l in p.read_text().splitlines()]
        self.assertEqual([r["run"] for r in rows], ["r1", "r2"])
        r = rows[0]
        for k in ("run", "ts", "repo", "base", "promptSha256", "cell", "routed", "status", "reason", "gateArgv"):
            self.assertIn(k, r)
        self.assertEqual(r["gateArgv"], [["pytest", "-q"]])

    def test_read_lists_oldest_first(self):
        p = self.root / "obs" / "candidates.jsonl"
        obs.harvest_candidates([self.cand("r2", status="x"), ev(ok=False, task="r1", ts=NOW - 5000, cand={"run": "r1", "status": "y"})], p)
        got = obs.read_candidates(p)
        self.assertEqual([c["run"] for c in got], ["r1", "r2"])
        self.assertEqual(obs.read_candidates(self.root / "none"), [])


def roll(day, local_tasks=0, orr_tasks=0, claude_tasks=0, passed=0, gated=0, usd=0.0, fresh=0, wtd=0, models=None, claude_usd=0.0):
    mk = lambda t, g, ps, u, ms: {"tasks": t, "gated": g, "passed": ps, "passRate": (ps / g if g else None), "usd": u,
                                  "tokens": {"fresh": 1000 * t}, "models": ms or []}
    return {"v": 1, "day": day, "final": True,
            "routes": {"claude": {"tasks": claude_tasks, "turns": 0, "usd": claude_usd, "tokens": {"fresh": fresh}},
                       "local": mk(local_tasks, gated, passed, 0.0, models), "openrouter": mk(orr_tasks, 0, 0, usd, None)},
            "cheapShare": {}, "claude": {"freshTokens": fresh, "weekFreshToDate": wtd, "weekCap": 120_000_000},
            "savings": {"savedUsd": 1.0, "claudeUsd": 1.5, "actualUsd": 0.5, "claudeTokenEquiv": 10, "runs": 1, "tier": "sonnet", "isEstimate": True},
            "candidates": {"added": 0}, "bench": {"runs": 0, "passed": 0}}


def week(end, **k):
    d = date.fromisoformat(end)
    return [roll((d - timedelta(days=i)).isoformat(), **k) for i in range(7)]


class TestFlags(unittest.TestCase):
    R = obs.load_rules()
    TODAY = D0

    def flags(self, cur, prev, cands=(), now=NOW):
        rep = obs.build_report(cur + prev, list(cands), self.R, now)
        return {f["id"]: f for f in rep["flags"]}, rep

    def prev_week(self, **k):
        return week("2026-03-04", **k)

    def test_pass_rate_down_more_than_five_points(self):
        f, _ = self.flags(week(D0, local_tasks=1, gated=4, passed=4), self.prev_week(local_tasks=1, gated=4, passed=4))
        self.assertNotIn("pass_rate_down", f)
        cur = week(D0, local_tasks=2, gated=4, passed=2)          # 50% over 28 gated
        prev = self.prev_week(local_tasks=1, gated=4, passed=4)   # 100%
        f, _ = self.flags(cur, prev)
        self.assertIn("pass_rate_down", f)
        self.assertTrue(f["pass_rate_down"]["action"])

    def test_pass_rate_needs_enough_samples(self):
        cur = week(D0, local_tasks=0)
        cur[0] = roll(D0, local_tasks=1, gated=1, passed=0)
        f, _ = self.flags(cur, self.prev_week(local_tasks=1, gated=1, passed=1))
        self.assertNotIn("pass_rate_down", f)

    def test_cost_per_task_up_twenty_percent(self):
        f, _ = self.flags(week(D0, orr_tasks=4, usd=0.011), self.prev_week(orr_tasks=4, usd=0.010))
        self.assertNotIn("cost_per_task_up", f)
        f, _ = self.flags(week(D0, orr_tasks=4, usd=0.013), self.prev_week(orr_tasks=4, usd=0.010))
        self.assertIn("cost_per_task_up", f)

    def test_cheap_share_must_rise(self):
        f, _ = self.flags(week(D0, local_tasks=4, fresh=2000), self.prev_week(local_tasks=3, fresh=2000))
        self.assertNotIn("cheap_share_flat", f)
        f, _ = self.flags(week(D0, local_tasks=3, fresh=2000), self.prev_week(local_tasks=3, fresh=2000))
        self.assertIn("cheap_share_flat", f)

    def test_claude_cap_pace_projects_the_iso_week(self):
        cur = week(D0, local_tasks=1)
        cur[0] = roll(D0, local_tasks=1, fresh=1, wtd=60_000_000)    # Wed = day 3: 60M * 7/3 = 140M > 120M
        f, rep = self.flags(cur, self.prev_week(local_tasks=1))
        self.assertIn("claude_cap_pace", f)
        self.assertEqual(rep["claude"]["projectedWeek"], 140_000_000)
        cur[0] = roll(D0, local_tasks=1, fresh=1, wtd=30_000_000)
        f, _ = self.flags(cur, self.prev_week(local_tasks=1))
        self.assertNotIn("claude_cap_pace", f)

    def test_model_with_three_failures_this_week(self):
        ms = [{"key": "bad", "failures": 1, "tasks": 1}]
        cur = week(D0, local_tasks=1, models=ms)                       # 7 days x 1 = 7 failures
        f, _ = self.flags(cur, self.prev_week(local_tasks=1))
        self.assertIn("model_failures", f)
        self.assertIn("bad", f["model_failures"]["text"])
        self.assertIn("bad", f["model_failures"]["action"])
        cur = week(D0, local_tasks=1, models=[{"key": "ok", "failures": 0, "tasks": 1}])
        self.assertNotIn("model_failures", self.flags(cur, self.prev_week(local_tasks=1))[0])

    def test_candidates_waiting(self):
        f, _ = self.flags(week(D0), self.prev_week(), cands=[{"run": "r1"}, {"run": "r2"}])
        self.assertIn("candidates_waiting", f)
        self.assertIn("2 failed", f["candidates_waiting"]["text"])
        self.assertNotIn("candidates_waiting", self.flags(week(D0), self.prev_week())[0])

    def test_report_carries_weekly_fraction(self):
        cur = week(D0, local_tasks=1)
        cur[0] = roll(D0, local_tasks=1, fresh=1, wtd=60_000_000)
        f, rep = self.flags(cur, self.prev_week(local_tasks=1))
        self.assertEqual(rep["claude"]["weeklyFraction"], 0.5)

    def test_every_flag_has_one_action(self):
        for r in self.R["flags"]:
            self.assertTrue(r["action"] and r["text"] and r["id"])


class TestReport(unittest.TestCase):
    R = obs.load_rules()

    def rep(self, **k):
        cur = week(D0, local_tasks=2, orr_tasks=1, claude_tasks=3, gated=2, passed=2, usd=0.02, fresh=5_000_000, wtd=10_000_000)
        prev = week("2026-03-04", local_tasks=1, orr_tasks=1, claude_tasks=3, gated=1, passed=1, usd=0.01)
        cands = [{"run": f"r{i}", "ts": NOW - i * 100, "status": "fail_gate", "cell": "m/ollama/pi"} for i in range(7)]
        return obs.build_report(cur + prev, cands, self.R, NOW)

    def test_kpis_and_deltas(self):
        r = self.rep()
        k = r["kpis"]
        self.assertEqual(k["tasks"]["cur"], 7 * 6)
        self.assertEqual(k["tasks"]["prev"], 7 * 5)
        self.assertIn("cheapShareTokens", k)
        self.assertNotIn("cheapShareTasks", k)
        self.assertAlmostEqual(r["savings"]["week"]["savedUsd"], 7.0)
        self.assertIn("ci", k["passRate"])
        self.assertIn("n", k["passRate"])
        self.assertIn("passed", k["passRate"])
        self.assertIn("prevN", k["passRate"])
        self.assertIn("prevPassed", k["passRate"])
        self.assertIn("n", k["costPerTask"])
        self.assertIn("prevN", k["costPerTask"])

    def test_render_has_headline_flags_and_five_oldest(self):
        txt = obs.render(self.rep())
        self.assertIn("SAVINGS", txt.upper())
        self.assertIn("upper bound", txt.lower())
        self.assertNotIn("estimate", txt.lower())
        self.assertNotIn("n/a", txt)
        self.assertIn("FLAGS", txt)
        self.assertLessEqual(max(len(l) for l in txt.splitlines()), 78)
        self.assertEqual(txt.count("fail_gate"), 5)           # the oldest five, not all seven
        self.assertNotIn("cheap share (tasks)", txt)

    def test_empty_data_still_renders(self):
        txt = obs.render(obs.build_report([], [], self.R, NOW))
        self.assertIn("no rollups", txt.lower())

    def test_week_view_has_per_model_table(self):
        ms = [{"key": "loc-a", "tasks": 2, "failures": 0, "usd": 0.0, "passRate": 1.0}]
        cur = week(D0, local_tasks=1, models=ms)
        txt = obs.render(obs.build_report(cur, [], self.R, NOW), week=True)
        self.assertIn("loc-a", txt)


class TestMain(helpers.Scratch):
    def test_rollup_and_report_write_files(self):
        cache = self.root / "obs"
        rc = obs.main(["rollup"], now=NOW, events=([ev()], {}), claude=cdays(), outdir=cache)
        self.assertEqual(rc, 0)
        self.assertTrue((cache / f"{D0}.json").exists())
        rc = obs.main(["report", "--write"], now=NOW, events=([ev()], {}), claude=cdays(), outdir=cache)
        self.assertEqual(rc, 0)
        self.assertIn("FLAGS", (cache / "report-latest.md").read_text())
        j = json.loads((cache / "report-latest.json").read_text())
        self.assertIn("flags", j)
        self.assertIn("savings", j)


class TestRealLimit(unittest.TestCase):
    P = mm.load_prices()
    R = obs.load_rules()
    RESETS = NOW + 3 * DAY

    def lim(self, pct=61.0, proj=88.0):
        return {"pct": pct, "resetsAt": self.RESETS, "projectedAtReset": proj, "sampleTs": NOW - 60, "source": "limits"}

    def report(self, pct=72.0, proj=88.0):
        cur = week(D0, local_tasks=1)
        cur[0] = roll(D0, local_tasks=1, wtd=60_000_000)         # the proxy alone would raise claude_cap_pace
        cur[0]["claude"]["limit"] = self.lim(pct, proj)
        return obs.build_report(cur + week("2026-03-04", local_tasks=1), [], self.R, NOW)

    def test_rollup_uses_the_real_fraction_for_today_only(self):
        r = obs.rollup_day(D0, [], cdays(), self.P, am.DayMap(), NOW, self.R, limit=self.lim())
        self.assertEqual(r["claude"]["weekly_fraction"], 0.61)
        self.assertIs(r["claude"]["capIsProxy"], False)
        self.assertEqual(r["claude"]["limitSource"], "limits")
        self.assertEqual(r["claude"]["limit"]["pct"], 61.0)
        old = obs.rollup_day("2026-03-10", [], cdays("2026-03-10"), self.P, am.DayMap(), NOW, self.R, limit=self.lim())
        self.assertIs(old["claude"]["capIsProxy"], True)
        self.assertEqual((old["claude"]["limitSource"], old["claude"]["limit"]), ("proxy", None))

    def test_rollup_without_a_limit_keeps_the_proxy(self):
        r = obs.rollup_day(D0, [], cdays(), self.P, am.DayMap(), NOW, self.R)
        self.assertIs(r["claude"]["capIsProxy"], True)
        self.assertEqual((r["claude"]["limitSource"], r["claude"]["limit"]), ("proxy", None))

    def test_level_flag_replaces_the_proxy_flag(self):
        f = {x["id"]: x for x in self.report(72.0)["flags"]}
        self.assertIn("claude_limit_level", f)
        self.assertIn("past 70%", f["claude_limit_level"]["text"])
        self.assertNotIn("claude_cap_pace", f)
        self.assertNotIn("claude_limit_pace", f)
        f = {x["id"]: x for x in self.report(96.0)["flags"]}
        self.assertIn("past 95%", f["claude_limit_level"]["text"])
        self.assertNotIn("claude_limit_level", {x["id"] for x in self.report(69.0)["flags"]})

    def test_pace_flag_needs_a_projection_of_100_and_pct_under_95(self):
        f = {x["id"] for x in self.report(60.0, 104.0)["flags"]}
        self.assertIn("claude_limit_pace", f)
        self.assertNotIn("claude_limit_pace", {x["id"] for x in self.report(96.0, 104.0)["flags"]})

    def test_render_says_real_or_proxy(self):
        txt = obs.render(self.report(61.0, 88.0))
        self.assertIn("(real)", txt)
        self.assertIn("on course for 88% at reset", txt)
        self.assertLessEqual(max(len(l) for l in txt.splitlines()), 78)
        cur = week(D0, local_tasks=1)
        self.assertIn("(proxy)", obs.render(obs.build_report(cur + week("2026-03-04", local_tasks=1), [], self.R, NOW)))

    def test_main_reads_injected_limit_rows(self):
        import tempfile
        out = Path(tempfile.mkdtemp())
        rows = [{"ts": NOW - 60, "sess": "s", "model": "m", "five_hour": None, "seven_day": {"pct": 40.0, "resets_at": self.RESETS}}]
        self.assertEqual(obs.main(["rollup"], now=NOW, events=([ev()], {}), claude=cdays(), outdir=out, limit_rows=rows), 0)
        j = json.loads((out / f"{D0}.json").read_text())
        self.assertEqual(j["claude"]["weekly_fraction"], 0.4)


class TestUnits(unittest.TestCase):
    U = Path(__file__).resolve().parents[4] / "home/private_dot_config/systemd/private_user"

    def test_service_and_timer(self):
        svc = (self.U / "dots-overview-obs.service").read_text()
        tmr = (self.U / "dots-overview-obs.timer").read_text()
        self.assertIn("Type=oneshot", svc)
        self.assertIn("obs rollup", svc)
        self.assertIn("obs report --write", svc)
        self.assertNotIn("network", svc.lower().replace("no network", ""))
        self.assertRegex(tmr, r"OnCalendar=.*\d\d:\d\d")
        self.assertRegex(tmr, r"OnStartupSec=\d+")
        self.assertIn("Persistent=true", tmr)
        self.assertIn("Unit=dots-overview-obs.service", tmr)
        self.assertIn("[Install]", tmr)


class TestWilson(unittest.TestCase):
    def test_wilson_basic(self):
        lo, hi = obs.wilson(10, 10)
        self.assertAlmostEqual(lo, 0.722, places=3)
        self.assertAlmostEqual(hi, 1.0, places=2)

    def test_wilson_half(self):
        lo, hi = obs.wilson(50, 100)
        self.assertAlmostEqual(lo, 0.40, places=2)
        self.assertAlmostEqual(hi, 0.60, places=2)
        self.assertAlmostEqual((lo + hi) / 2, 0.5, places=2)

    def test_wilson_zero_pass(self):
        lo, hi = obs.wilson(0, 10)
        self.assertAlmostEqual(lo, 0.0, places=2)
        self.assertGreater(hi, 0.0)

    def test_wilson_perfect(self):
        lo, hi = obs.wilson(10, 10)
        self.assertGreater(lo, 0.0)
        self.assertAlmostEqual(hi, 1.0, places=2)

    def test_wilson_wider_z(self):
        lo95, hi95 = obs.wilson(50, 100, z=1.96)
        lo99, hi99 = obs.wilson(50, 100, z=2.576)
        self.assertLess(hi95 - lo95, hi99 - lo99)

    def test_wilson_small_n(self):
        lo, hi = obs.wilson(1, 3)
        self.assertGreaterEqual(lo, 0.0)
        self.assertLessEqual(hi, 1.0)


class TestReportNew(unittest.TestCase):
    R = obs.load_rules()

    def rep(self, **k):
        cur = week(D0, local_tasks=2, orr_tasks=1, claude_tasks=3, gated=2, passed=2, usd=0.02, fresh=5_000_000, wtd=10_000_000)
        prev = week("2026-03-04", local_tasks=1, orr_tasks=1, claude_tasks=3, gated=1, passed=1, usd=0.01)
        cands = [{"run": f"r{i}", "ts": NOW - i * 100, "status": "fail_gate", "cell": "m/ollama/pi"} for i in range(7)]
        return obs.build_report(cur + prev, cands, self.R, NOW)

    def test_min_samples_in_report(self):
        r = self.rep()
        self.assertIn("minSamples", r)
        self.assertEqual(r["minSamples"]["passRate"], 20)
        self.assertEqual(r["minSamples"]["costPerTask"], 20)

    def test_savings_is_upper_bound(self):
        r = self.rep()
        self.assertTrue(r["savings"]["isUpperBound"])

    def test_pass_rate_ci_is_tuple(self):
        r = self.rep()
        ci = r["kpis"]["passRate"]["ci"]
        self.assertIsInstance(ci, tuple)
        self.assertEqual(len(ci), 2)
        self.assertLessEqual(ci[0], ci[1])

    def test_pass_rate_n_and_passed(self):
        r = self.rep()
        pr = r["kpis"]["passRate"]
        self.assertIsInstance(pr["n"], int)
        self.assertIsInstance(pr["passed"], int)
        self.assertIsInstance(pr["prevN"], int)
        self.assertIsInstance(pr["prevPassed"], int)

    def test_cost_per_task_n(self):
        r = self.rep()
        cpt = r["kpis"]["costPerTask"]
        self.assertIn("n", cpt)
        self.assertIn("prevN", cpt)

    def test_render_missing_for_none(self):
        cur = week(D0, local_tasks=0)
        prev = week("2026-03-04", local_tasks=0)
        r = obs.build_report(cur + prev, [], self.R, NOW)
        txt = obs.render(r)
        self.assertIn("missing", txt.lower())

    def test_render_too_few_for_low_samples(self):
        cur = week(D0, local_tasks=1, gated=1, passed=1, usd=0.01)
        prev = week("2026-03-04", local_tasks=1, gated=1, passed=1, usd=0.01)
        r = obs.build_report(cur + prev, [], self.R, NOW)
        txt = obs.render(r)
        self.assertIn("too few", txt.lower())

    def test_render_wilson_ci_in_pass_rate(self):
        cur = week(D0, local_tasks=4, gated=4, passed=3, usd=0.01)
        prev = week("2026-03-04", local_tasks=4, gated=4, passed=4, usd=0.01)
        r = obs.build_report(cur + prev, [], self.R, NOW)
        txt = obs.render(r)
        self.assertRegex(txt, r"\(\d+-\d+%\)")

    def test_render_no_n_a(self):
        r = self.rep()
        txt = obs.render(r)
        self.assertNotIn("n/a", txt)
        self.assertNotIn("N/A", txt)

    def test_render_upper_bound_headline(self):
        r = self.rep()
        txt = obs.render(r)
        self.assertIn("upper bound", txt.lower())
        self.assertIn("<= $", txt)

    def test_render_no_cheap_share_tasks(self):
        r = self.rep()
        txt = obs.render(r)
        self.assertNotIn("cheap share (tasks)", txt)


class TestHonestNumbers(unittest.TestCase):
    R = obs.load_rules()
    P = mm.load_prices()

    def test_wilson_known_value(self):
        self.assertEqual([round(x, 3) for x in obs.wilson(7, 11)], [0.354, 0.848])
        self.assertIsNone(obs.wilson(0, 0))
        self.assertEqual(obs.wilson(5, 5)[1], 1.0)

    def test_render_too_few_pass_rate(self):
        cur = week(D0, local_tasks=0)
        cur[0] = roll(D0, local_tasks=11, gated=11, passed=7)
        prev = week("2026-03-04", local_tasks=0)
        rep = obs.build_report(cur + prev, [], self.R, NOW)
        self.assertIn("too few (7/11)", obs.render(rep))

    def test_report_has_no_task_share(self):
        cur = week(D0, local_tasks=2, gated=2, passed=2)
        prev = week("2026-03-04", local_tasks=1, gated=1, passed=1)
        rep = obs.build_report(cur + prev, [], self.R, NOW)
        self.assertNotIn("cheapShareTasks", rep["kpis"])
        r = obs.rollup_day(D0, [ev()], cdays(), self.P, am.DayMap(), NOW, self.R, 0)
        self.assertNotIn("tasks", r["cheapShare"])
        self.assertNotIn("cheap share (tasks)", obs.render(rep))

    def test_savings_line_says_upper_bound(self):
        cur = week(D0, local_tasks=2, gated=2, passed=2)
        prev = week("2026-03-04", local_tasks=1, gated=1, passed=1)
        rep = obs.build_report(cur + prev, [], self.R, NOW)
        txt = obs.render(rep)
        self.assertIn("upper bound", txt)
        self.assertIn("<= $", txt)
        self.assertTrue(rep["savings"]["isUpperBound"])

    def test_missing_value_prints_missing(self):
        cur = week(D0, local_tasks=0)
        prev = week("2026-03-04", local_tasks=0)
        rep = obs.build_report(cur + prev, [], self.R, NOW)
        txt = obs.render(rep)
        lines = txt.splitlines()
        kpi_start = next(i for i, l in enumerate(lines) if "KPI" in l)
        kpi_end = next(i for i in range(kpi_start + 1, len(lines)) if lines[i].strip() == "")
        kpi_section = "\n".join(lines[kpi_start:kpi_end + 1])
        self.assertIn("missing", kpi_section.lower())
        self.assertNotIn("n/a", kpi_section)


if __name__ == "__main__":
    unittest.main()
