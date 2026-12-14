"""jobs: per-job outcomes from model-bench run rows and the outcome log. Synthetic data only."""
import json
import time
import unittest

import helpers
from dots_overview import jobs

NOW = 1_765_713_600           # 2026-12-14T12:00:00Z


def iso(ago_h):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(NOW - int(ago_h * 3600)))


def run(rid, ago_h=1, files=("a",), status="pass", **kw):
    r = {"kind": "delegate", "run_id": rid, "ts": iso(ago_h), "routed": "local", "route_reason": "chosen: --tier local",
         "outcome": {"status": status, "files": list(files)}, "stack": {"model_name": "m1"}}
    r.update(kw)
    return r


def out(rid, disp, ts=NOW, **kw):
    return {"v": 1, "run_id": rid, "job_id": "job-" + rid, "disposition": disp, "ts": ts, "by": "cli", **kw}


class Readers(helpers.Scratch):
    def test_read_jsonl_is_tolerant(self):
        p = self.root / "x.jsonl"
        self.assertEqual(jobs.read_jsonl(p), [])
        p.write_text('{"a":1}\nnot json\n[1]\n{"b":2}\n')
        self.assertEqual(jobs.read_jsonl(p), [{"a": 1}, {"b": 2}])


class Codes(unittest.TestCase):
    def test_legacy_code_maps_every_reason(self):
        for text, code in (("chosen: --tier cloud", "chosen"), ("the local preflight passes now", "local_ok"),
                           ("local attempt x was refused", "local_failed"), ("no local cell: z", "no_local_cell"),
                           ("local preflight fails now: ollama is already serving another model: m", "gpu_held"),
                           ("local preflight fails now: foreign GPU process pid 1", "gpu_held"),
                           ("local preflight fails now: load average 14.84 above 12.00", "load_avg"),
                           ("not enough RAM", "ram"), ("model disk busy", "disk"), ("ollama is not answering", "ollama_down"),
                           ("sandbox unusable: x", "sandbox"), ("new thing", "other"), (None, "other")):
            self.assertEqual(jobs.legacy_code(text), code, text)


class Build(unittest.TestCase):
    def test_old_rows_group_through_retry_of(self):
        js = jobs.build_jobs([run("r1", 2, status="refused", files=()), run("r2", 2, retry_of="r1", routed="cloud")], [], NOW)
        self.assertEqual(len(js), 1)
        self.assertEqual((js[0]["attempts"], js[0]["run_ids"], js[0]["explicit"], js[0]["routed"]), (2, ["r1", "r2"], False, "cloud"))

    def test_explicit_job_ids_group_and_carry_fields(self):
        rs = [run("r1", 3, job_id="job-x", attempt=1, task_kind="fix", queue_wait_s=1.5), run("r2", 2, job_id="job-x", attempt=2, queue_wait_s=0.5, task_ref="T-1")]
        (j,) = jobs.build_jobs(rs, [], NOW)
        self.assertEqual((j["job_id"], j["attempts"], j["task_kind"], j["task_ref"], j["queue_wait_s"], j["explicit"]), ("job-x", 2, "fix", "T-1", 2.0, True))

    def test_dispositions(self):
        rs = [run("applied", 5), run("nodiff", 40, files=(), status="fail_gate"), run("old", 30), run("young", 2), run("sup", 5)]
        os = [out("applied", "applied"), out("sup", "applied", ts=NOW - 100), out("sup", "discarded", ts=NOW)]
        got = {j["run_ids"][0]: j["disposition"] for j in jobs.build_jobs(rs, os, NOW)}
        self.assertEqual(got, {"applied": "applied", "nodiff": "no_diff", "old": "unknown", "young": "open", "sup": "discarded"})

    def test_escalation_comes_from_the_outcome_and_bad_ts_is_dropped(self):
        (j,) = jobs.build_jobs([run("r1"), run("bad", ts="nope")], [out("r1", "discarded", escalated_to="big-model")], NOW)
        self.assertTrue(j["escalated"])


class Metrics(unittest.TestCase):
    def fixture(self):
        rs, os = [], []
        plan = ["applied"] * 5 + ["edited"] * 2 + ["discarded"] * 2 + ["unknown"] + ["open"] + ["no_diff"]
        for i, d in enumerate(plan):
            rid = f"r{i}"
            if d == "no_diff":
                rs.append(run(rid, 40, files=(), status="fail_gate"))
            else:
                rs.append(run(rid, 2 if d == "open" else 30, job_id="job-" + rid, task_kind="fix" if i % 2 else "docs"))
            if d in ("applied", "edited", "discarded"):
                os.append(out(rid, d, **({"escalated_to": "big"} if i == 4 else {})))
        rs.append(run("r2b", 30, job_id="job-r2", attempt=2))
        return jobs.build_jobs(rs, os, NOW)

    def test_numbers_on_a_fixture(self):
        m = jobs.metrics(self.fixture(), min_n=5)
        self.assertEqual(m["jobs"], 12)
        self.assertEqual(m["dispositions"], {"applied": 5, "edited": 2, "discarded": 2, "unknown": 1, "open": 1, "no_diff": 1})
        self.assertEqual((m["acceptance"]["k"], m["acceptance"]["n"]), (7, 9))
        self.assertEqual((m["fpy"]["k"], m["fpy"]["n"]), (3, 9))             # of 5 applied: one escalated, one retried
        self.assertEqual((m["editRate"]["k"], m["editRate"]["n"]), (2, 7))
        self.assertEqual((m["discardRate"]["k"], m["discardRate"]["n"]), (2, 9))
        self.assertEqual((m["coverage"]["k"], m["coverage"]["n"]), (9, 10))
        self.assertEqual((m["retryRate"]["k"], m["retryRate"]["n"]), (1, 12))
        self.assertEqual((m["escalation"]["k"], m["escalation"]["n"]), (1, 9))
        self.assertTrue(m["acceptance"]["enough"])
        self.assertFalse(jobs.metrics(self.fixture())["acceptance"]["enough"])      # n 9 < 20
        self.assertEqual(set(m["byKind"]), {"fix", "docs", "unspecified"})     # the no_diff job and the retry carry none

    def test_routing_fallback_counts_cloud_rows_with_a_local_cause(self):
        rs = [run("ok", routed="local", route_reason="the local preflight passes now")]
        rs += [run(f"c{i}", routed="cloud", route_reason="local preflight fails now: ollama is already serving another model: x") for i in range(10)]
        rs += [run(f"l{i}", routed="cloud", route_reason="local preflight fails now: load average 14.84 above 12.00") for i in range(2)]
        m = jobs.metrics(jobs.build_jobs(rs, [], NOW))["routing"]
        self.assertEqual((m["attempts"], m["auto"], m["fallback"]["k"], m["fallback"]["n"]), (13, 13, 12, 13))
        self.assertEqual(m["byCode"], {"local_ok": 1, "gpu_held": 10, "load_avg": 2})

    def test_empty_input_never_raises(self):
        m = jobs.metrics([])
        self.assertEqual((m["jobs"], m["fpy"]["n"], m["fpy"]["rate"], m["routing"]["auto"]), (0, 0, None, 0))
        self.assertNotIn("ci", m["fpy"])

    def test_wilson_interval(self):
        self.assertEqual(jobs.rate(5, 10, 5)["ci"], [0.2366, 0.7634])


if __name__ == "__main__":
    unittest.main()
