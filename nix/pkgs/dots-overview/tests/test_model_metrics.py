"""model_metrics: local / OpenRouter usage, queue, and the offload savings arithmetic. Fixtures are synthetic."""
import json
import os
import unittest
from datetime import datetime, timezone

import helpers
from dots_overview import agent_metrics as am
from dots_overview import model_metrics as mm

NOW = int(datetime(2026, 3, 10, 15, 0, 0).timestamp())
TODAY = "2026-03-10"


def iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def jl(path, rows):
    with open(path, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def pi_msg(ts, provider, model, i, o, cr=0, cost=0.0):
    return {"type": "message", "timestamp": iso(ts), "message": {
        "role": "assistant", "provider": provider, "model": model, "content": [{"type": "text", "text": "SECRET"}],
        "usage": {"input": i, "output": o, "cacheRead": cr, "cacheWrite": 0, "cost": {"total": cost}}}}


class TestPrices(unittest.TestCase):
    def test_default_tier_is_sonnet_two_ten(self):
        p = mm.load_prices()
        self.assertEqual(p["tier"], "sonnet")
        self.assertEqual((p["perMTok"]["in"], p["perMTok"]["out"]), (2.0, 10.0))

    def test_override_file_changes_tier_and_adds_rows(self, ):
        s = helpers.Scratch()
        s.setUp()
        extra = s.root / "p.json"
        extra.write_text(json.dumps({"defaultTier": "opus", "tiers": {"mine": {"perMTok": {"in": 1, "out": 2, "cacheRead": 0.5}}}}))
        p = mm.load_prices(extra)
        self.assertEqual(p["tier"], "opus")
        self.assertIn("mine", p["tiers"])
        self.assertEqual(p["perMTok"]["out"], 25.0)
        extra.write_text("not json")
        self.assertEqual(mm.load_prices(extra)["tier"], "sonnet")     # a bad override never breaks the producer


class TestClaudeEquivalent(unittest.TestCase):
    P = {"in": 2.0, "out": 10.0, "cacheRead": 0.2}

    def test_uncached_prompt_and_output(self):
        ev = {"prompt": 1_000_000, "cached": 0, "out": 100_000}
        self.assertAlmostEqual(mm.claude_equiv_usd(ev, self.P), 2.0 + 1.0)

    def test_cached_part_is_priced_at_cache_read(self):
        ev = {"prompt": 1_000_000, "cached": 600_000, "out": 0}
        self.assertAlmostEqual(mm.claude_equiv_usd(ev, self.P), 0.4 * 2.0 + 0.6 * 0.2)

    def test_cached_never_exceeds_prompt(self):
        ev = {"prompt": 100, "cached": 500, "out": 0}
        self.assertAlmostEqual(mm.claude_equiv_usd(ev, self.P), 100 * 0.2 / 1e6)


class TestParsers(helpers.Scratch):
    def test_pi_sessions_split_local_and_remote_and_skip_claude(self):
        d = self.root / "pi" / "--proj--"
        d.mkdir(parents=True)
        t = NOW - 600
        jl(d / "a.jsonl", [
            {"type": "session", "timestamp": iso(t - 10)},
            {"type": "message", "timestamp": iso(t - 5), "message": {"role": "user", "content": "SECRET"}},
            pi_msg(t, "ollama", "m-local", 100, 20, cr=900),
            pi_msg(t + 30, "openrouter", "vendor/m-cloud", 50, 10, cost=0.001),
            pi_msg(t + 60, "anthropic", "claude-x", 5, 5),
            "not an object",
        ])
        (d / "b.jsonl").write_text("{broken\n")
        evs, info = mm.pi_events(self.root / "pi", 0)
        self.assertEqual(info["files"], 2)
        self.assertEqual(info["skipped"], 1)
        by = {e["model"]: e for e in evs}
        loc, cl = by["m-local"], by["vendor/m-cloud"]
        self.assertEqual((loc["lane"], loc["prompt"], loc["cached"], loc["out"], loc["usd"]), ("local", 1000, 900, 20, 0.0))
        self.assertEqual((cl["lane"], cl["prompt"], cl["out"], cl["usd"]), ("openrouter", 50, 10, 0.001))
        self.assertAlmostEqual(loc["wall"], 5)               # message time minus the entry before it
        self.assertTrue(loc["offloaded"])
        self.assertNotIn("SECRET", json.dumps(evs))

    def test_pi_since_filter_skips_old_files(self):
        d = self.root / "pi" / "p"
        d.mkdir(parents=True)
        jl(d / "a.jsonl", [pi_msg(NOW - 100, "ollama", "m", 1, 1)])
        os.utime(d / "a.jsonl", (NOW - 9e6, NOW - 9e6))
        self.assertEqual(mm.pi_events(self.root / "pi", NOW - 86400)[0], [])

    def run_row(self, kind=None, cell="m/ollama/pi", model="m", rt="ollama", status="pass", metrics=None, ts=None, task="t"):
        r = {"run_id": "r" + str(abs(hash((kind, cell, ts, task))) % 9999), "ts": iso(ts or NOW - 300), "task_id": task,
             "stack": {"cell": cell, "model_name": model, "runtime": {"kind": rt}},
             "outcome": {"status": status}, "metrics": metrics or {}}
        if kind:
            r["kind"] = kind
        return r

    def test_runs_delegate_is_offloaded_bench_is_not(self):
        p = self.root / "runs.jsonl"
        jl(p, [
            self.run_row("delegate", metrics={"prompt_tokens": 1000, "generated_tokens": 50, "cached_tokens": 400,
                                              "wall_s": 12.5, "requests": 3}),
            self.run_row(None, model="m2", metrics={"prompt_tokens": 7, "generated_tokens": 3, "wall_s": 1}),
            self.run_row("delegate", cell="x/openrouter/pi", model="v/x", rt="openrouter",
                         metrics={"prompt_tokens": 10, "generated_tokens": 5, "cost_usd": 0.01, "requests": 2}),
            self.run_row("delegate", status="agent_error", metrics={}),
            self.run_row("delegate", model="/home/u/models/gguf/Big-Q4.gguf", rt="llama-server", cell="big/llama-server/pi",
                         metrics={"prompt_tokens": 5, "generated_tokens": 5}),
        ])
        evs, info = mm.run_events(p)
        self.assertEqual(info["rows"], 5)
        a, b, c, d, e = evs
        self.assertEqual((a["src"], a["lane"], a["offloaded"], a["prompt"], a["cached"], a["out"], a["wall"], a["requests"]),
                         ("delegate", "local", True, 1000, 400, 50, 12.5, 3))
        self.assertEqual((b["src"], b["offloaded"]), ("bench", False))
        self.assertEqual((c["lane"], c["usd"], c["model"]), ("openrouter", 0.01, "v/x"))
        self.assertFalse(d["ok"])
        self.assertEqual(e["model"], "Big-Q4")              # a model path never leaves the file name
        self.assertNotIn("/home", json.dumps(evs))
        self.assertEqual(info["untokened"], 1)

    def test_spend_settles_reserves_and_flags_open_ones(self):
        p = self.root / "spend.jsonl"
        jl(p, [
            {"t": "reserve", "req": "a", "model": "v/m", "ts": NOW - 100, "usd": 0.5, "week": "2026-W11", "session": "s1", "free": False},
            {"t": "settle", "req": "a", "ts": NOW - 90, "usd": 0.02, "source": "usage"},
            {"t": "reserve", "req": "b", "model": "v/free:free", "ts": NOW - 80, "usd": 0.0, "week": "2026-W11", "session": "s1", "free": True},
            {"t": "settle", "req": "b", "ts": NOW - 79, "usd": 0},
            {"t": "reserve", "req": "c", "model": "v/m", "ts": NOW - 5, "usd": 0.3, "week": "2026-W11", "session": "s1", "free": False},
            {"t": "gen", "req": "a", "gen": "g"}, {"t": "halt", "reason": "drift", "ts": NOW - 50},
        ])
        reqs, info = mm.spend_requests(p)
        self.assertEqual(reqs["a"]["settled"], 0.02)
        self.assertIsNone(reqs["c"]["settled"])
        self.assertEqual(info["open"], 1)
        self.assertEqual(info["reservedOpen"], 0.3)
        self.assertTrue(info["halted"])
        self.assertTrue(reqs["b"]["free"])

    def test_spend_clear_after_halt_unhalts(self):
        p = self.root / "spend.jsonl"
        jl(p, [{"t": "halt", "reason": "x", "ts": 1}, {"t": "clear", "reason": "y", "ts": 2}])
        self.assertFalse(mm.spend_requests(p)[1]["halted"])

    def test_budget_caps_from_toml(self):
        p = self.root / "m.toml"
        p.write_text("[preflight]\nx = 1\n[budget]\ntotal_usd = 4.75\nsession_usd = 3.0\nweek_usd = 15.0\n")
        self.assertEqual(mm.read_budget(p), {"totalUsd": 4.75, "sessionUsd": 3.0, "weekUsd": 15.0})
        self.assertIsNone(mm.read_budget(self.root / "none.toml"))
        p.write_text("[preflight]\nx = 1\n")
        self.assertIsNone(mm.read_budget(p))

    def test_ollama_ps_parse(self):
        raw = json.dumps({"models": [{"name": "m:1", "size_vram": 5 * 1048576, "expires_at": "2026-03-10T15:05:00Z"}]})
        o = mm.parse_ollama_ps(raw)
        self.assertEqual(o["loaded"][0]["model"], "m:1")
        self.assertEqual(o["loaded"][0]["vramMib"], 5)
        self.assertEqual(mm.parse_ollama_ps("")["reachable"], False)
        self.assertEqual(mm.parse_ollama_ps('{"models":[]}')["loaded"], [])


def ev(**k):
    base = dict(src="pi", ts=NOW - 60, model="m", lane="local", prompt=0, cached=0, out=0, usd=0.0, wall=0.0,
                requests=1, offloaded=True, ok=True)
    base.update(k)
    return base


class TestBuild(unittest.TestCase):
    P = mm.load_prices()
    DM = am.DayMap()

    def build(self, events, **k):
        kw = dict(spend=({}, {"open": 0, "reservedOpen": 0.0, "halted": False}), budget=None, queue=None,
                  daymap=self.DM, now=NOW, prices=self.P)
        kw.update(k)
        return mm.build(events, **kw)

    def test_periods_today_week_all(self):
        d = 86400
        out = self.build([ev(prompt=100, out=10, wall=2), ev(ts=NOW - 3 * d, prompt=50, out=5, wall=1),
                          ev(ts=NOW - 20 * d, prompt=1, out=1)])
        t = out["local"]["totals"]
        self.assertEqual((t["today"]["prompt"], t["week"]["prompt"], t["all"]["prompt"]), (100, 150, 151))
        self.assertEqual((t["today"]["requests"], t["week"]["requests"], t["all"]["requests"]), (1, 2, 3))
        self.assertEqual(out["local"]["byModel"][0]["all"]["wallSec"], 3)

    def test_bench_runs_count_as_usage_but_not_as_savings(self):
        out = self.build([ev(src="bench", offloaded=False, prompt=1_000_000, out=0),
                          ev(src="delegate", prompt=1_000_000, out=0)])
        self.assertEqual(out["local"]["totals"]["all"]["prompt"], 2_000_000)
        s = out["savings"]["all"]
        self.assertEqual(s["runs"], 1)
        self.assertAlmostEqual(s["claudeUsd"], 2.0)
        self.assertEqual(out["savings"]["excluded"]["benchEvents"], 1)

    def test_failed_delegate_runs_are_not_savings(self):
        out = self.build([ev(src="delegate", prompt=1_000_000, ok=False)])
        self.assertEqual(out["savings"]["all"]["runs"], 0)
        self.assertEqual(out["savings"]["excluded"]["failedRuns"], 1)

    def test_savings_is_claude_cost_minus_actual_and_labelled_estimate(self):
        out = self.build([ev(prompt=1_000_000, out=100_000),
                          ev(lane="openrouter", model="v/c", prompt=1_000_000, out=100_000, usd=0.5)])
        s = out["savings"]
        self.assertTrue(s["isEstimate"])
        self.assertEqual(s["tier"], "sonnet")
        self.assertAlmostEqual(s["all"]["claudeUsd"], 6.0)
        self.assertAlmostEqual(s["all"]["actualUsd"], 0.5)
        self.assertAlmostEqual(s["all"]["savedUsd"], 5.5)
        self.assertEqual(s["all"]["claudeTokenEquiv"], 2_200_000)
        self.assertAlmostEqual(s["byLane"]["local"]["savedUsd"], 3.0)
        self.assertAlmostEqual(s["byLane"]["openrouter"]["savedUsd"], 2.5)

    def test_savings_can_be_negative_when_cloud_costs_more(self):
        out = self.build([ev(lane="openrouter", prompt=10, out=1, usd=5.0)])     # dearer than Claude would have been
        self.assertAlmostEqual(out["savings"]["all"]["savedUsd"], -5.0 + 0.00003, places=4)

    def test_openrouter_dollars_come_from_the_ledger_not_the_runs(self):
        reqs = {"a": dict(model="v/m", ts=NOW - 10, settled=0.02, reserved=0.5, week="2026-W11", session="s", free=False),
                "b": dict(model="v/m", ts=NOW - 5 * 86400, settled=0.03, reserved=0.5, week="2026-W10", session="s", free=False),
                "c": dict(model="v/m", ts=NOW - 2, settled=None, reserved=0.3, week="2026-W11", session="s", free=False)}
        out = self.build([ev(src="delegate", lane="openrouter", model="v/m", prompt=100, out=10, usd=99.0)],
                         spend=(reqs, {"open": 1, "reservedOpen": 0.3, "halted": False}),
                         budget={"totalUsd": 1.0, "weekUsd": 0.5, "sessionUsd": 0.4})
        row = out["openrouter"]["byModel"][0]
        self.assertAlmostEqual(row["all"]["usd"], 0.05)
        self.assertAlmostEqual(row["today"]["usd"], 0.02)
        self.assertEqual(row["all"]["requests"], 3)
        self.assertEqual(row["all"]["prompt"], 100)
        b = out["openrouter"]["budget"]
        self.assertAlmostEqual(b["settledTotal"], 0.05)
        self.assertAlmostEqual(b["reserved"], 0.3)
        self.assertAlmostEqual(b["headroom"]["total"], 1.0 - 0.05 - 0.3)
        self.assertAlmostEqual(b["headroom"]["week"], 0.5 - 0.02 - 0.3)

    def test_no_budget_means_null_headroom(self):
        out = self.build([])
        self.assertIsNone(out["openrouter"]["budget"]["headroom"])
        self.assertEqual(out["local"]["byModel"], [])

    def test_lanes_share_uses_claude_periods(self):
        claude = {"today": {"in": 1000, "out": 500, "costUsd": 1.5}, "week": {"in": 4000, "out": 2000, "costUsd": 6.0}}
        out = self.build([ev(prompt=300, out=100)], claude=claude)
        ln = out["lanes"]["today"]
        self.assertEqual(ln["claude"]["tokens"], 1500)
        self.assertEqual(ln["local"]["tokens"], 400)
        self.assertEqual(ln["openrouter"]["tokens"], 0)
        self.assertEqual(out["lanes"]["week"]["claude"]["usd"], 6.0)

    def test_no_text_or_paths_in_output(self):
        out = json.dumps(self.build([ev(prompt=1)]))
        self.assertNotIn("SECRET", out)
        self.assertNotIn("/home", out)


class TestQueue(helpers.Scratch):
    def test_claude_sessions_state_from_ledger(self):
        rows = [dict(action="prompt", ts=NOW - 300, sess="s1", agent="Alpha"),
                dict(action="prompt", ts=NOW - 900, sess="s2", agent="Beta"), dict(action="stop", ts=NOW - 800, sess="s2", agent="Beta"),
                dict(action="prompt", ts=NOW - 900, sess="s3", agent="Gone"), dict(action="end", ts=NOW - 700, sess="s3", agent="Gone"),
                dict(action="stop", ts=NOW - 40 * 3600, sess="s4", agent="Old")]
        got = {r["agent"]: r["state"] for r in mm.claude_sessions(rows, NOW)}
        self.assertEqual(got, {"Alpha": "working", "Beta": "idle"})

    def test_stale_open_prompt_is_not_working(self):
        rows = [dict(action="prompt", ts=NOW - 5 * 3600, sess="s1", agent="Alpha")]
        self.assertEqual(mm.claude_sessions(rows, NOW)[0]["state"], "idle")

    def test_inflight_runs_are_dirs_without_a_result_row(self):
        runs = self.root / "runs"
        for name, task, cell, age in (("r1", "delegate-ab", "m/ollama/pi", 60), ("r2", "t1", "m/openrouter/pi", 90),
                                      ("r3", "t2", "m/ollama/pi", 60), ("r4", "t3", "m/ollama/pi", 99999),
                                      ("replay-x", "replay:rc", "m/openrouter/pi", 30)):
            (runs / name).mkdir(parents=True)
            (runs / name / "budget.json").write_text(json.dumps({"task": task, "cell": cell, "run": name}))
            os.utime(runs / name, (NOW - age, NOW - age))
        got = mm.inflight_runs(runs, {"r3"}, NOW)
        self.assertEqual({(r["kind"], r["lane"]) for r in got}, {("delegate", "local"), ("bench", "openrouter")})
        self.assertEqual(len(got), 2)

    def test_herdr_by_kind_has_no_names(self):
        agents = [{"agent": "claude", "agent_status": "working", "display_agent": "NAME"},
                  {"agent": "pi", "agent_status": "done"}, {"agent": "claude", "agent_status": "done"}]
        got = mm.herdr_by_kind(agents)
        self.assertEqual(got, {"claude": {"working": 1, "done": 1}, "pi": {"done": 1}})


class TestCollect(helpers.Scratch):
    def test_collect_end_to_end_and_degrades(self):
        mb = self.root / "mb"
        (mb / "runs").mkdir(parents=True)
        jl(mb / "runs.jsonl", [{"run_id": "r1", "ts": iso(NOW - 100), "kind": "delegate", "task_id": "delegate-1",
                                "stack": {"cell": "m/ollama/pi", "model_name": "m", "runtime": {"kind": "ollama"}},
                                "outcome": {"status": "pass"}, "metrics": {"prompt_tokens": 1000, "generated_tokens": 100}}])
        jl(mb / "spend.jsonl", [])
        out = mm.collect(NOW, self.am_doc(), bench_dir=mb, pi_dir=self.root / "nope", budget_path=self.root / "none.toml",
                         ledger=[], daymap=am.DayMap(), ollama_raw="", herdr_agents=None, gpu=None)
        self.assertEqual(out["v"], 1)
        self.assertEqual(out["local"]["totals"]["today"]["prompt"], 1000)
        self.assertEqual(out["sources"]["pi"]["ok"], False)
        self.assertEqual(out["sources"]["runs"]["ok"], True)
        self.assertEqual(out["sources"]["ollama"]["ok"], False)
        self.assertIn("cannot", " ".join(out["notes"]).lower())
        json.dumps(out)

    def test_agent_metrics_run_carries_models_and_survives_a_broken_producer(self):
        proj = self.root / "projects"
        proj.mkdir()
        doc = am.run(now=NOW, projects_dir=proj, with_live=False)
        self.assertEqual(doc["models"]["v"], 1)
        self.assertEqual(doc["models"]["savings"]["all"]["runs"], 0)
        real = mm.live_collect
        mm.collect, saved = (lambda *a, **k: 1 / 0), mm.collect
        try:
            doc = am.run(now=NOW, projects_dir=proj, with_live=False)
        finally:
            mm.collect = saved
        self.assertEqual(doc["models"], {"v": 1, "error": "ZeroDivisionError"})
        self.assertIn("periods", doc)

    def am_doc(self):
        return {"periods": {"today": {"tokens": {"in": 1, "out": 2}, "costUsd": 0.1},
                            "week": {"tokens": {"in": 3, "out": 4}, "costUsd": 0.2}}}


if __name__ == "__main__":
    unittest.main()
