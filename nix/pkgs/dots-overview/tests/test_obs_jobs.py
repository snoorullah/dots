"""obs rollup v2: the jobs block, filled escalations, the coverage block, the report section and its two flags. Synthetic data only."""
import json
import time
import unittest
from datetime import datetime

import helpers
from dots_overview import agent_metrics as am
from dots_overview import jobs, obs
from dots_overview import model_metrics as mm

NOW = int(datetime(2026, 3, 11, 15, 0, 0).timestamp())
D0 = "2026-03-11"


def iso(ago_h):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(NOW - int(ago_h * 3600)))


def run(rid, ago_h=1, reason="chosen: --tier local", routed="local", **kw):
    r = {"kind": "delegate", "run_id": rid, "ts": iso(ago_h), "routed": routed, "route_reason": reason,
         "outcome": {"status": "pass", "files": ["a"]}, "stack": {"model_name": "m1"}}
    r.update(kw)
    return r


def done(rid, disp, **kw):
    return {"v": 1, "run_id": rid, "job_id": rid, "disposition": disp, "ts": NOW, "by": "cli", **kw}


def build(runs, outs=()):
    return jobs.build_jobs(runs, list(outs), NOW)


GPU = "local preflight fails now: ollama is already serving another model: x"
LOAD = "local preflight fails now: load average 14.84 above 12.00"


class Rollup(unittest.TestCase):
    R = obs.load_rules()
    P = mm.load_prices()

    def day(self, js, day=D0):
        return obs.rollup_day(day, [], {}, self.P, am.DayMap(), NOW, self.R, 0, None, js)

    def test_the_day_holds_its_jobs_escalations_and_a_coverage_block(self):
        js = build([run("a", 5, job_id="a"), run("b", 5, job_id="b"), run("old", 80)], [done("a", "applied"), done("b", "discarded", escalated_to="big")])
        r = self.day(js)
        self.assertEqual(r["v"], 2)
        self.assertEqual(r["jobs"]["jobs"], 2)                                     # the 80 h old job started on another day
        self.assertEqual((r["jobs"]["dispositions"]["applied"], r["jobs"]["dispositions"]["discarded"]), (1, 1))
        self.assertEqual((r["escalations"]["k"], r["escalations"]["n"]), (1, 2))
        self.assertEqual(r["coverage"]["instrumentation"], 2)
        self.assertEqual((r["coverage"]["outcomes"]["k"], r["coverage"]["outcomes"]["n"]), (2, 2))
        self.assertEqual((r["coverage"]["jobFields"]["k"], r["coverage"]["jobFields"]["n"]), (2, 2))
        self.assertEqual(r["coverage"]["limits"], "proxy")
        json.dumps(r)

    def test_no_jobs_is_an_honest_zero(self):
        r = self.day(None)
        self.assertEqual((r["jobs"]["jobs"], r["jobs"]["fpy"]["rate"], r["escalations"]["n"]), (0, None, 0))


class Report(helpers.Scratch):
    def rollups(self, js):
        return [obs.rollup_day(d, [], {}, mm.load_prices(), am.DayMap(), NOW, obs.load_rules(), 0, None, js) for d in ("2026-03-10", D0)]

    def rep(self, js):
        return obs.build_report(self.rollups(js), [], obs.load_rules(), NOW)

    def test_twelve_of_thirteen_falling_back_raises_the_flag_but_the_rate_says_too_few(self):
        runs = [run("ok", routed="local", reason="the local preflight passes now")]
        runs += [run(f"g{i}", routed="cloud", reason=GPU) for i in range(10)] + [run(f"l{i}", routed="cloud", reason=LOAD) for i in range(2)]
        rep = self.rep(build(runs))
        ids = {f["id"]: f for f in rep["flags"]}
        self.assertIn("gpu_fallback", ids)
        self.assertIn("12 of 13", ids["gpu_fallback"]["text"])
        txt = obs.render(rep)
        self.assertIn("JOBS this week", txt)
        self.assertIn("too few (12/13)", txt)
        self.assertIn("gpu_held 10", txt)

    def test_low_outcome_coverage_raises_a_flag(self):
        runs = [run(f"r{i}", 30, job_id=f"r{i}") for i in range(6)]
        rep = self.rep(build(runs, [done("r0", "applied"), done("r1", "discarded")]))
        self.assertIn("coverage_low", {f["id"] for f in rep["flags"]})
        self.assertEqual((rep["coverage"]["outcomes"]["k"], rep["coverage"]["outcomes"]["n"]), (2, 6))
        self.assertEqual((rep["escalations"]["k"], rep["escalations"]["n"]), (0, 2))

    def test_enough_outcomes_and_no_fallback_raise_neither(self):
        runs = [run(f"r{i}", 30, job_id=f"r{i}") for i in range(6)]
        rep = self.rep(build(runs, [done(f"r{i}", "applied") for i in range(6)]))
        self.assertFalse({"gpu_fallback", "coverage_low"} & {f["id"] for f in rep["flags"]})

    def test_a_v1_only_history_prints_the_missing_data_line_and_does_not_break(self):
        v1 = {**self.rollups(None)[1], "v": 1}
        for k in ("jobs", "coverage", "settled"):
            v1.pop(k)
        v1["escalations"] = None
        rep = obs.build_report([v1], [], obs.load_rules(), NOW)
        self.assertIsNone(rep["jobs"]["cur"])
        self.assertIsNone(rep["escalations"])
        self.assertIn("no v2 rollup day yet", obs.render(rep))

    def test_main_writes_v2_days_from_injected_jobs_and_the_report_json_carries_the_blocks(self):
        out = self.root / "obs"
        js = build([run("a", 5, job_id="a")], [done("a", "applied")])
        self.assertEqual(obs.main(["report", "--write"], now=NOW, events=([], {}), claude={}, outdir=out, job_list=js), 0)
        self.assertEqual(json.loads((out / f"{D0}.json").read_text())["jobs"]["dispositions"]["applied"], 1)
        j = json.loads((out / "report-latest.json").read_text())
        self.assertEqual(j["jobs"]["cur"]["dispositions"]["applied"], 1)
        self.assertIn("coverage", j)


if __name__ == "__main__":
    unittest.main()
