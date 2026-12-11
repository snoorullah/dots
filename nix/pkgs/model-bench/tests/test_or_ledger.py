"""The spend ledger (T23-T26, T28-T31, L1-L8): write-ahead reservations under one lock, caps checked before anything is sent.

This file tests the ledger as a library with an injected clock. test_or_spend.py runs it inside the real bridge host and runner.
"""
import json
import multiprocessing
import os
import shutil
import tempfile
import time
import unittest
from pathlib import Path

from model_bench import ledger as L
from model_bench.ledger import Budget, Ledger, LedgerError, Refused, RunBudget

T0 = 1_796_000_000.0        # Monday 2026-11-30 00:53:20 UTC, ISO week 2026-W49


def rb(**kw) -> RunBudget:
    base = dict(run="run-1", cell="m/openrouter/a", task="t1", session="s1", total=4.75, session_cap=3.0, week=15.0, run_cap=0.05,
                max_requests=30, retries=2)
    base.update(kw)
    return RunBudget(**base)


class Clock:
    def __init__(self, t=T0):
        self.t = t

    def __call__(self):
        return self.t


class LedgerCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mb-ledger-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.clock = Clock()
        self.path = self.tmp / "state" / "spend.jsonl"
        self.led = Ledger(self.path, self.clock)
        self.n = 0

    def reserve(self, usd, run=None, **kw):
        self.n += 1
        req = f"req{self.n}"
        r = rb(**({"run": run} if run else {}), **kw)
        self.led.reserve(req, r, "stub/model", usd)
        return req

    def lines(self):
        return [json.loads(l) for l in self.path.read_text().splitlines()]


class Caps(unittest.TestCase):
    def test_a_budget_table_needs_its_three_caps(self):
        b = Budget.from_table({"total_usd": 4.75, "session_usd": 3, "week_usd": 15})
        self.assertEqual((b.total_usd, b.max_tokens, b.reasoning_max_tokens, b.max_requests_per_run), (4.75, 4096, 2048, 30))
        for missing in ("total_usd", "session_usd", "week_usd"):
            t = {"total_usd": 4.75, "session_usd": 3, "week_usd": 15}
            del t[missing]
            with self.assertRaises(ValueError) as cm:
                Budget.from_table(t)
            self.assertIn(missing, str(cm.exception))

    def test_a_budget_table_refuses_what_makes_no_sense(self):
        ok = {"total_usd": 4.75, "session_usd": 3, "week_usd": 15}
        for bad in ({"total_usd": 0}, {"session_usd": -1}, {"max_tokens": 0}, {"max_tokens": 1.5}, {"reasoning_max_tokens": 4096},
                    {"week_usd": "15"}, {"surprise": 1}, {"max_cost_per_run_usd": 3.5}, {"run_cap_factor": 0.5}, {"max_requests_per_run": 0}):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    Budget.from_table({**ok, **bad})
        with self.assertRaises(ValueError):
            Budget.from_table("nope")

    def test_the_run_cap_is_three_times_the_unpadded_profile_and_at_least_half_a_cent(self):
        b = Budget.from_table({"total_usd": 4.75, "session_usd": 3, "week_usd": 15})
        self.assertAlmostEqual(b.run_cap(0.04, 0.078, reasoning=True), 0.0076, places=4)     # glm-5.3-flash in PLAN-v2 section 4
        self.assertEqual(b.run_cap(0.02, 0.20, reasoning=False), 0.005)                       # 3 x 0.0016 is under the floor
        self.assertAlmostEqual(b.run_cap(0.26, 0.38, reasoning=False), 3 * (40_000 * 0.26 + 4_000 * 0.38) / 1e6, places=9)
        self.assertEqual(b.run_cap(None, None, reasoning=False), 0.0, "a free model may cost nothing at all")
        self.assertEqual(b.run_cap(0, 0, reasoning=True), 0.0)
        explicit = Budget.from_table({"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "max_cost_per_run_usd": 0.02})
        self.assertEqual(explicit.run_cap(0.26, 0.38, reasoning=True), 0.02)

    def test_the_reservation_is_the_worst_case_with_the_price_margin(self):
        got = L.reservation_usd(3000, 100, 0.07, 0.28, 1.10)
        self.assertAlmostEqual(got, 1.10 * (1000 * 0.07 * 2.0 + 100 * 0.28) / 1e6, places=10)
        self.assertGreater(L.reservation_usd(3001, 100, 0.07, 0.28, 1.10), got, "the input estimate rounds up")
        self.assertEqual(L.reservation_usd(10_000, 4096, None, None, 1.10), 0.0, "free")

    def test_a_run_budget_round_trips_and_a_broken_one_is_refused(self):
        self.assertEqual(RunBudget.from_json(rb().to_json()), rb())
        with self.assertRaises(ValueError):
            RunBudget.from_json('{"run": "x"}')


class Reserving(LedgerCase):
    def test_a_reservation_is_a_line_and_counts_as_spent_until_it_settles(self):
        req = self.reserve(0.01)
        (line,) = self.lines()
        self.assertEqual((line["t"], line["req"], line["usd"], line["session"], line["run"]), ("reserve", req, 0.01, "s1", "run-1"))
        self.assertEqual(self.led.state().split(), (0.0, 0.01))
        self.led.settle(req, 0.004, "usage")
        self.assertEqual(self.led.state().split(), (0.004, 0.0), "the real cost replaces the reservation, below it or above it")
        req2 = self.reserve(0.01)
        self.led.settle(req2, 0.03, "usage")
        self.assertEqual(self.led.totals(), (0.034, 0.0))

    def test_a_void_releases_a_request_that_was_never_sent(self):
        req = self.reserve(0.01)
        self.led.void(req, "connect failed")
        self.assertEqual(self.led.totals(), (0.0, 0.0))

    # L2
    def test_crash_keeps_reservation_charged(self):
        code = ("import sys; from model_bench.ledger import Ledger, RunBudget; import os\n"
                "rb = RunBudget(run='r', cell='c', task='t', session='s', total=5, session_cap=3, week=15, run_cap=1, max_requests=30, retries=0)\n"
                f"Ledger({str(self.path)!r}).reserve('crashed', rb, 'm', 0.5)\nos._exit(9)\n")
        import subprocess
        import sys
        p = subprocess.run([sys.executable, "-c", code], cwd=Path(L.__file__).parent.parent)
        self.assertEqual(p.returncode, 9)
        self.assertEqual(self.led.totals(), (0.0, 0.5), "no settle line was ever written: the half dollar stays charged")

    def test_a_torn_last_line_is_cut_off_and_the_ledger_carries_on(self):
        self.reserve(0.01)
        with open(self.path, "ab") as f:
            f.write(b'{"t":"reserve","req":"torn","us')          # a crash in the middle of a write
        self.reserve(0.02)
        self.assertEqual(self.led.totals(), (0.0, 0.03))
        for l in self.path.read_text().splitlines():
            json.loads(l)

    def test_a_corrupt_line_in_the_middle_refuses_every_spend(self):
        self.reserve(0.01)
        with open(self.path, "ab") as f:
            f.write(b"not json\n")
        with self.assertRaises(LedgerError):
            self.reserve(0.01)
        with self.assertRaises(LedgerError):
            self.led.state()

    def test_settling_a_request_nobody_reserved_is_an_error(self):
        with self.assertRaises(LedgerError):
            self.led.settle("ghost", 0.1, "usage")

    # the caps, each one a refusal that names its numbers
    def test_the_request_cap_counts_every_http_request(self):
        for _ in range(3):
            self.reserve(0.001, max_requests=3)
        with self.assertRaises(Refused) as cm:
            self.reserve(0.001, max_requests=3)
        self.assertEqual(cm.exception.scope, "requests")
        self.assertIn("3", str(cm.exception))
        self.reserve(0.001, run="run-2", max_requests=3)

    def test_a_voided_request_does_not_count_against_the_request_cap(self):
        for _ in range(3):
            self.led.void(self.reserve(0.001, max_requests=3), "never sent")
        self.reserve(0.001, max_requests=3)

    def test_the_run_cap_holds_charges_plus_the_next_reservation(self):
        self.led.settle(self.reserve(0.01, run_cap=0.025), 0.01, "usage")
        self.reserve(0.01, run_cap=0.025)
        with self.assertRaises(Refused) as cm:
            self.reserve(0.01, run_cap=0.025)
        self.assertEqual(cm.exception.scope, "run")
        self.assertIn("0.020000 charged", str(cm.exception))
        self.reserve(0.025, run="run-2", run_cap=0.025)         # another run starts fresh

    def test_a_cap_reached_exactly_is_still_allowed_and_one_cent_more_is_not(self):
        big = dict(run_cap=9, session_cap=9)
        self.reserve(4.74, run="r1", **big)
        self.reserve(0.01, run="r2", **big)
        with self.assertRaises(Refused) as cm:
            self.reserve(0.0001, run="r3", **big)
        self.assertEqual(cm.exception.scope, "total")

    # T26
    def test_guard_refuses_when_total_cap_would_be_exceeded(self):
        self.reserve(2.0, session="a", run_cap=5)
        self.reserve(2.0, session="b", run_cap=5, run="r2")
        with self.assertRaises(Refused) as cm:
            self.reserve(1.0, session="c", run_cap=5, run="r3")
        self.assertEqual(cm.exception.scope, "total")
        self.assertIn("total cap 4.7500 USD: 0.000000 settled + 4.000000 reserved + 1.000000 for this request", str(cm.exception))

    # L7
    def test_a_work_session_is_its_own_window(self):
        self.reserve(2.5, session="monday-am", run_cap=5)
        with self.assertRaises(Refused) as cm:
            self.reserve(0.6, session="monday-am", run_cap=5, run="r2")
        self.assertEqual(cm.exception.scope, "session")
        self.reserve(2.0, session="monday-pm", run_cap=5, run="r3")           # a new session starts at zero, the total still counts

    # L8
    def test_a_week_is_an_iso_week_in_utc_monday_to_sunday(self):
        wk = L.week_key(self.clock.t)
        self.assertEqual(wk, "2026-W49")
        self.reserve(3.0, session="s1", run_cap=5, week=3.5, total=50)
        self.reserve(0.4, session="s2", run_cap=5, week=3.5, total=50, run="r2")
        with self.assertRaises(Refused) as cm:
            self.reserve(0.2, session="s3", run_cap=5, week=3.5, total=50, run="r3")
        self.assertEqual(cm.exception.scope, "week")
        self.clock.t += 7 * 86400
        self.assertNotEqual(L.week_key(self.clock.t), wk)
        self.reserve(3.0, session="s4", run_cap=5, week=3.5, total=50, run="r4")   # next week: the week window is empty

    def test_week_keys_turn_over_on_monday_midnight_utc(self):
        sunday_end, monday_start = 1_796_601_599.0, 1_796_601_600.0           # 2026-12-06 23:59:59 and 2026-12-07 00:00:00 UTC
        self.assertEqual(time.strftime("%a %H:%M:%S", time.gmtime(monday_start)), "Mon 00:00:00")
        self.assertNotEqual(L.week_key(sunday_end), L.week_key(monday_start))
        self.assertEqual(L.week_key(monday_start), L.week_key(monday_start + 6 * 86400 + 86399))

    def test_halt_refuses_everything_until_a_human_clears_it(self):
        self.led.halt("402 from the upstream")
        with self.assertRaises(Refused) as cm:
            self.reserve(0.0)
        self.assertEqual(cm.exception.scope, "halt")
        self.assertIn("402", str(cm.exception))
        self.led.clear_halt("topped up by hand")
        self.reserve(0.0)

    # T30
    def test_free_rate_limiter_keeps_under_20_rpm(self):
        stamps = []
        for i in range(25):
            while True:
                try:
                    self.led.reserve(f"f{i}", rb(free_rpm=20, run=f"run-{i // 10}", max_requests=99, run_cap=0.0), "x:free", 0.0)
                    stamps.append(self.clock.t)
                    break
                except Refused as r:
                    self.assertEqual(r.scope, "rate")
                    self.clock.t += max(r.wait, 0.01)           # what the bridge does: sleep, then ask again
            self.clock.t += 0.5
        self.assertEqual(len(stamps), 25)
        for s in stamps:
            self.assertLessEqual(len([x for x in stamps if s <= x < s + 60]), 20, "no 60 s window holds more than 20")
        self.assertGreater(stamps[-1] - stamps[0], 60, "the 21st waited for the first to leave the window")

    def test_a_paid_cell_is_not_rate_limited(self):
        for i in range(25):
            self.led.reserve(f"p{i}", rb(free_rpm=None, run=f"r{i}", max_requests=99), "x", 0.0)


class Preflight(LedgerCase):
    def budget(self, **kw):
        return Budget.from_table({"total_usd": 4.75, "session_usd": 3, "week_usd": 15, **kw})

    def test_a_run_that_fits_is_not_refused(self):
        self.assertEqual(self.led.check_run(self.budget(), "s1", 0.05, 0.01), [])

    def test_each_cap_refuses_with_settled_reserved_and_projected(self):
        self.led.settle(self.reserve(2.0, run_cap=5, run="a", session="s1"), 2.0, "usage")
        self.reserve(0.5, run_cap=5, run="b", session="s1")
        why = self.led.check_run(self.budget(), "s1", 1.0, 0.6)
        self.assertEqual(len(why), 1, why)
        self.assertIn("session cap 3.0000", why[0])
        self.assertIn("2.000000 settled + 0.500000 reserved + 0.600000 projected = 3.100000", why[0])
        why = self.led.check_run(self.budget(total_usd=2.6), "other", 1.0, 0.2)
        self.assertEqual([w.split(":")[0] for w in why], ["budget"])
        self.assertIn("total cap 2.6000", why[0])
        self.assertEqual(self.led.check_run(self.budget(), "other", 1.0, 0.6), [], "another session has its own $3")

    def test_a_projection_above_the_run_cap_is_refused(self):
        why = self.led.check_run(self.budget(), "s1", 0.01, 0.02)
        self.assertIn("per-run cap 0.010000", why[0])

    def test_a_halted_ledger_refuses_the_run(self):
        self.led.halt("key limit")
        self.assertIn("halted: key limit", self.led.check_run(self.budget(), "s1", 0.05, 0.0)[0])

    # T24
    def test_projection_uses_max_prior_cost_of_same_cell_task(self):
        for run, cost in (("r1", 0.004), ("r2", 0.009), ("r3", 0.002)):
            self.led.settle(self.reserve(0.02, run=run, run_cap=1), cost, "usage")
        other = self.reserve(0.02, run="r4", run_cap=1, task="other")
        self.led.settle(other, 0.5, "usage")
        self.assertEqual(self.led.projection("m/openrouter/a", "t1", 0.05, 8), (0.009, 1), "the max, not the mean, and only this task")

    # T25
    def test_projection_falls_back_to_declared_ceiling_on_first_run(self):
        self.assertEqual(self.led.projection("m/openrouter/a", "t1", 0.05, 8), (0.05, 8))
        self.led.void(self.reserve(0.02), "never sent")
        self.assertEqual(self.led.projection("m/openrouter/a", "t1", 0.05, 8), (0.05, 8), "a request that never left is no history")

    def test_a_prior_run_still_held_at_its_reservation_projects_at_the_reservation(self):
        self.reserve(0.02, run="r1", run_cap=1)
        self.assertEqual(self.led.projection("m/openrouter/a", "t1", 0.05, 8), (0.02, 1))


class Drift(unittest.TestCase):
    # T31
    def test_key_usage_drift_over_what_the_ledger_can_account_for_is_reported_with_both_numbers(self):
        why = L.drift(settled=0.10, held=0.01, key_delta=0.22)
        self.assertIn("0.220000", why)
        self.assertIn("0.110000", why)

    def test_agreement_within_ten_percent_and_a_lagging_key_pass(self):
        self.assertIsNone(L.drift(0.10, 0.0, 0.105))
        self.assertIsNone(L.drift(0.10, 0.0, 0.0), "the key's usage can lag; reading less than the ledger is not unsafe")
        self.assertIsNone(L.drift(0.0, 0.0, 0.00005), "rounding noise on nothing")
        self.assertIsNone(L.drift(0.10, 0.05, 0.16), "open reservations are spend the ledger may still owe")

    def test_a_flat_five_cents_is_too_much_whatever_the_ratio(self):
        self.assertTrue(L.drift(10.0, 0.0, 10.06))


class Anchor(LedgerCase):
    """Drift is measured from one anchor per key, not per cell: a cost that reaches the key's usage late stays late, never unseen."""

    def test_the_first_reading_anchors_and_later_ones_keep_it(self):
        req = self.reserve(0.01)
        self.led.settle(req, 0.004, "usage")
        self.assertEqual(self.led.anchor_at(0.5), (0.5, 0.004, 0.0))
        self.reserve(0.02)
        self.assertEqual(self.led.anchor_at(0.9), (0.5, 0.004, 0.0), "a higher reading measures from the same anchor")
        self.assertEqual([l["t"] for l in map(json.loads, self.path.read_text().splitlines())].count("anchor"), 1)

    def test_a_key_that_reads_below_its_anchor_anchors_again(self):
        self.led.anchor_at(0.5)
        self.reserve(0.02)
        self.assertEqual(self.led.anchor_at(0.0), (0.0, 0.0, 0.02), "a new key, or a reset: measure from here")

    def test_a_reading_that_is_not_a_number_anchors_nothing(self):
        for v in (None, "0.1", True, float("nan")):
            self.assertIsNone(self.led.anchor_at(v))
        self.assertIsNone(self.led.state().anchor)


class SettleLate(LedgerCase):
    """A host stopped between writing a request's usage line and settling it (the run's last answer) leaves its cost on disk; the
    runner settles from that line after the host is gone."""

    def test_an_open_request_with_a_complete_cost_is_settled_from_its_line(self):
        req = self.reserve(0.01, run="r1", run_cap=1)
        got = self.led.settle_late("r1", [{"req": req, "status": 200, "complete": True, "cost": 0.000075}])
        self.assertEqual(got, [(req, 0.000075)])
        self.assertEqual(self.led.totals(), (0.000075, 0.0))

    def test_only_this_runs_open_requests_and_only_known_costs(self):
        mine, other, done = self.reserve(0.01, run="r1", run_cap=1), self.reserve(0.01, run="r2", run_cap=1), self.reserve(0.01, run="r1", run_cap=1)
        self.led.settle(done, 0.002, "usage")
        cut = self.reserve(0.01, run="r1", run_cap=1)
        lines = [{"req": other, "complete": True, "cost": 0.001}, {"req": done, "complete": True, "cost": 0.009},
                 {"req": cut, "status": 200, "complete": False}, {"req": mine, "status": 200, "complete": True, "cost": 0.003}]
        self.assertEqual(self.led.settle_late("r1", lines), [(mine, 0.003)])
        self.assertEqual(self.led.totals(), (0.005, 0.02), "the other run's and the cut-off request stay held at their reservations")

    def test_a_retried_request_is_settled_by_its_last_attempt(self):
        req = self.reserve(0.01, run="r1", run_cap=1)
        lines = [{"req": req, "status": 429, "err": {"status": 429}, "retried": True}, {"req": req, "status": 200, "complete": True, "cost": 0.004}]
        self.assertEqual(self.led.settle_late("r1", lines), [(req, 0.004)])
        req2 = self.reserve(0.01, run="r1", run_cap=1)
        self.assertEqual(self.led.settle_late("r1", [{"req": req2, "status": 400, "err": {"status": 400}}]), [(req2, 0.0)], "a 4xx ran nothing")


class Reconcile(LedgerCase):
    # L5
    def test_generation_reconcile_settles(self):
        a, b, c = self.reserve(0.02, run="a", run_cap=1), self.reserve(0.02, run="b", run_cap=1), self.reserve(0.02, run="c", run_cap=1)
        self.led.note_gen(a, "gen-a")
        self.led.note_gen(b, "gen-b")
        seen = []

        def fetch(gen):
            seen.append(gen)
            return {"gen-a": 0.003, "gen-b": None}[gen]

        self.assertEqual(self.led.reconcile(fetch), [(a, 0.003)])
        self.assertEqual(sorted(seen), ["gen-a", "gen-b"], "only requests with a known generation are asked about")
        self.assertEqual(self.led.totals(), (0.003, 0.04), "b (unreadable) and c (no generation) stay charged at their reservations")
        seen.clear()
        self.assertEqual(self.led.reconcile(fetch), [])
        self.assertEqual(seen, ["gen-b"], "a settled request is not asked about twice")


class Concurrent(unittest.TestCase):
    # T23
    def test_ledger_appends_one_locked_line_per_run(self):
        tmp = Path(tempfile.mkdtemp(prefix="mb-ledger-mp-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        path = tmp / "spend.jsonl"
        ctx = multiprocessing.get_context("fork")
        procs = [ctx.Process(target=_hammer, args=(str(path), w, 25)) for w in range(6)]
        for p in procs:
            p.start()
        for p in procs:
            p.join(60)
            self.assertEqual(p.exitcode, 0)
        rows = [json.loads(l) for l in path.read_text().splitlines()]          # a torn or interleaved line would not parse
        self.assertEqual(len(rows), 6 * 25 * 2)
        self.assertEqual(len({r["req"] for r in rows}), 6 * 25)
        st = Ledger(path).state()
        self.assertEqual(st.split(), (round(6 * 25 * 0.001, 10), 0.0))
        before = path.read_bytes()
        Ledger(path).reserve("late", rb(run="late"), "m", 0.0)
        self.assertTrue(path.read_bytes().startswith(before), "append-only: earlier lines are never rewritten")

    def test_concurrent_dispatchers_never_overspend_a_shared_cap(self):
        """The check and the append are one step under the lock: with room for exactly 50 reservations, six dispatchers racing for 20
        each get exactly 50 between them. Without the lock two of them would read the same headroom and both take it."""
        tmp = Path(tempfile.mkdtemp(prefix="mb-ledger-race-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        path = tmp / "spend.jsonl"
        ctx = multiprocessing.get_context("fork")
        won = ctx.Queue()
        procs = [ctx.Process(target=_race, args=(str(path), w, 20, won)) for w in range(6)]
        for p in procs:
            p.start()
        got = sum(won.get(timeout=60) for _ in procs)
        for p in procs:
            p.join(60)
        self.assertEqual(got, 50)
        self.assertEqual(Ledger(path).totals(), (0.0, 0.5))


def _race(path, worker, n, won):
    led, ok = Ledger(path), 0
    for i in range(n):
        try:
            led.reserve(f"w{worker}-{i}", rb(run=f"run-{worker}", max_requests=99, run_cap=9, total=0.5, session_cap=9, week=9), "m", 0.01)
            ok += 1
        except Refused:
            pass
    won.put(ok)


def _hammer(path, worker, n):
    led = Ledger(path)
    for i in range(n):
        req = f"w{worker}-{i}"
        led.reserve(req, rb(run=f"run-{worker}", max_requests=99, run_cap=1, total=100, session_cap=100, week=100), "m", 0.002)
        led.settle(req, 0.001, "usage")


if __name__ == "__main__":
    unittest.main()
