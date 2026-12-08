"""Error classes (T32-T35, test_402_and_403_with_limit_source_both_hard_stop, and the company lane's refusals).

What an upstream error means for a run decides whether a number is about the model or about the plumbing:

  402, or 403 naming a limit      our money ran out: HALT the whole bench (a ledger line every dispatcher sees), the run is infra_error
  429, 5xx (after the retries)    capacity: infra_error, with the Retry-After in the reason
  mid-stream error chunk          a 200 was already sent; without this rule it reads as a short, wrong answer: infra_error, and the
                                  request stays charged at its reservation
  company lane 403 / 404          no zero-data-retention endpoint answered: refused, never retried, never re-routed
  the model writes text, no diff  a real failure: fail_gate
"""
import json
import unittest

from model_bench import usage
from model_bench.ledger import Ledger
from tests.or_helpers import RemoteBenchCase


def err(status, **kw):
    return {"req": "r", "status": status, "complete": False, "err": {"status": status, **kw}}


OK = {"req": "r2", "status": 200, "complete": True, "cost": 0.001, "prompt_tokens": 1, "completion_tokens": 1}
MID = {"req": "r3", "status": 200, "complete": False, "err": {"code": "server_error", "message": "Provider disconnected", "midstream": True}}


class Verdicts(unittest.TestCase):
    """usage.verdict: pure, from a run's usage lines and the status the agent run would have had."""

    def test_an_unrecovered_429_is_infra_error_with_the_retry_after(self):
        v = usage.verdict([err(429, retry_after=7)], "fail_gate")
        self.assertEqual((v.status, v.halt), ("infra_error", None))
        self.assertEqual(v.reason, "rate_limited: Retry-After 7 s")
        self.assertEqual(usage.verdict([err(429)], "agent_error").reason, "rate_limited: no Retry-After given")

    def test_a_429_the_bridge_retried_is_not_a_failure_of_the_run(self):
        self.assertIsNone(usage.verdict([{**err(429, retry_after=0), "retried": True}, OK], "fail_gate"))

    def test_an_unrecovered_5xx_is_infra_error(self):
        v = usage.verdict([err(502, message="Bad Gateway")], "timeout")
        self.assertEqual(v.status, "infra_error")
        self.assertIn("upstream 502", v.reason)
        self.assertIn("Bad Gateway", v.reason)

    # T33
    def test_mid_stream_error_chunk_is_infra_error_not_fail_gate(self):
        v = usage.verdict([MID], "fail_gate")
        self.assertEqual(v.status, "infra_error")
        self.assertIn("mid-stream", v.reason)
        self.assertIn("server_error", v.reason)
        self.assertIn("Provider disconnected", v.reason)

    def test_a_run_that_passed_keeps_its_pass_despite_an_upstream_error_it_survived(self):
        for lines in ([err(429)], [MID], [err(502), OK]):
            self.assertIsNone(usage.verdict(lines, "pass"))

    # T34, both halves
    def test_402_and_403_with_limit_source_are_both_a_hard_stop(self):
        v402 = usage.verdict([err(402, code=402, limit_source="openrouter_key_limit", message="Key limit exceeded")], "fail_gate")
        v403 = usage.verdict([err(403, code=403, limit_source="openrouter_guardrail_budget", message="Budget exceeded")], "fail_gate")
        for v, source in ((v402, "openrouter_key_limit"), (v403, "openrouter_guardrail_budget")):
            self.assertEqual(v.status, "infra_error")
            self.assertIn(source, v.halt)
            self.assertEqual(v.reason, v.halt)
        self.assertIn("402", v402.halt)
        self.assertIn("403", v403.halt)

    def test_a_402_with_no_limit_source_still_stops_the_bench(self):
        self.assertTrue(usage.verdict([err(402, message="Insufficient credits")], "fail_gate").halt)

    def test_a_limit_halts_even_a_run_that_passed(self):
        v = usage.verdict([err(402, limit_source="openrouter_credits")], "pass")
        self.assertEqual(v.status, "pass")
        self.assertTrue(v.halt)

    def test_a_403_that_names_no_limit_is_not_a_bench_halt(self):
        self.assertIsNone(usage.verdict([err(403, message="moderation")], "fail_gate"))

    def test_the_limit_outranks_a_rate_limit_in_the_same_run(self):
        v = usage.verdict([err(429), err(402, limit_source="openrouter_credits")], "fail_gate")
        self.assertTrue(v.halt)

    # the company lane
    def test_company_lane_403_and_404_are_refused_with_the_privacy_reason(self):
        for status in (403, 404):
            with self.subTest(status=status):
                v = usage.verdict([err(status, message="No endpoints found matching your data policy")], "fail_gate", "company")
                self.assertEqual(v.status, "refused")
                self.assertTrue(v.reason.startswith("privacy:"), v.reason)
                self.assertIn(str(status), v.reason)
                self.assertIn("data policy", v.reason)
                self.assertIsNone(v.halt)

    def test_the_same_404_on_the_public_lane_is_nothing_special(self):
        self.assertIsNone(usage.verdict([err(404)], "fail_gate", "public"))
        self.assertIsNone(usage.verdict([err(403)], "fail_gate", "public"))

    def test_a_403_that_names_a_limit_is_a_halt_even_on_the_company_lane(self):
        v = usage.verdict([err(403, limit_source="openrouter_key_limit")], "fail_gate", "company")
        self.assertEqual(v.status, "infra_error")
        self.assertTrue(v.halt)


class ErrorRuns(RemoteBenchCase):
    """The real runner and bridge against a stub that fails in each way."""

    def ledger(self):
        return Ledger(self.tmp / "state" / "spend.jsonl")

    def ledger_lines(self):
        f = self.tmp / "state" / "spend.jsonl"
        return [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []

    def survivor(self, extra):
        """An agent that sends its requests, survives whatever comes back, and writes nothing: its own result would be fail_gate."""
        return self.agent("noop", f'"--hit", "--tolerate-errors", {extra}')

    def one(self, fake, extra='', models=None, **kw):
        rc, recs, _ = self.run_bench(fake, models, agents=[self.survivor(extra)], **kw)
        return rc, recs

    # T32
    def test_429_before_tokens_is_infra_error_with_retry_after(self):
        f = self.fake(mode="status", args=["--status", "429", "--retry-after", "0"])
        rc, (r,) = self.one(f)
        self.assertEqual(r["outcome"]["status"], "infra_error", r)
        self.assertEqual(r["outcome"]["reason"], "rate_limited: Retry-After 0 s")
        self.assertEqual(r["outcome"]["upstream_errors"], 3, "the request and its two retries")
        self.assertEqual(rc, 0, "a rate limit is not a halt")
        self.assertEqual(self.ledger().totals(), (0.0, 0.0), "a 429 ran nothing, so it cost nothing")

    def test_a_429_that_clears_on_retry_is_not_even_an_error_of_the_run(self):
        f = self.fake(mode="status", args=["--status", "429", "--retry-after", "0", "--fail-first", "1"])
        rc, recs, _ = self.run_bench(f, agents=[self.agent()])
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "pass", r)
        self.assertEqual(r["metrics"]["requests"], 2)

    def test_a_retried_429_does_not_turn_a_real_failure_into_infra_error(self):
        f = self.fake(mode="status", args=["--status", "429", "--retry-after", "0", "--fail-first", "1"])
        rc, (r,) = self.one(f)
        self.assertEqual(r["outcome"]["status"], "fail_gate", "the retry got an answer; the model then changed nothing: that is the measurement")
        self.assertEqual(r["outcome"]["upstream_errors"], 1, "but the 429 is on the record")

    def test_the_retry_policy_is_bounded_by_the_run_caps(self):
        f = self.fake(mode="status", args=["--status", "503", "--retry-after", "0"])
        rc, (r,) = self.one(f, budget={"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "retries": 9, "max_requests_per_run": 4})
        self.assertEqual(len([x for x in f.received() if x["method"] == "POST"]), 4, "nine retries were allowed, the request cap said four")
        self.assertEqual(r["outcome"]["status"], "infra_error")

    def test_a_5xx_is_infra_error_and_stays_charged_until_reconciled(self):
        f = self.fake(mode="status", args=["--status", "502", "--retry-after", "0"])
        rc, (r,) = self.one(f, budget={"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "retries": 1})
        self.assertEqual(r["outcome"]["status"], "infra_error", r)
        self.assertIn("upstream 502", r["outcome"]["reason"])
        settled, held = self.ledger().totals()
        self.assertEqual(settled, 0.0)
        self.assertGreater(held, 0, "a 5xx may have been billed: both attempts stay at their reservations")

    # T33
    def test_mid_stream_error_is_infra_error_and_its_reservation_stays_charged(self):
        f = self.fake(mode="midstream-error")
        rc, (r,) = self.one(f, '"--stream", ')
        self.assertEqual(r["outcome"]["status"], "infra_error", "not fail_gate: the model never finished")
        self.assertIn("mid-stream", r["outcome"]["reason"])
        self.assertEqual(r["outcome"]["upstream_errors"], 1)
        (res,) = [l for l in self.ledger_lines() if l["t"] == "reserve"]
        self.assertEqual(self.ledger().totals(), (0.0, res["usd"]))
        self.assertNotIn("cost_usd", r["metrics"])
        self.assertEqual(r["metrics"]["cost_source"], "incomplete")

    def test_a_mid_stream_error_on_the_messages_route_too(self):
        f = self.fake(mode="midstream-error")
        rc, (r,) = self.one(f, '"--route", "messages", "--stream", ')
        self.assertEqual(r["outcome"]["status"], "infra_error")
        self.assertIn("api_error", r["outcome"]["reason"])

    # T34
    def test_402_and_403_with_limit_source_both_hard_stop(self):
        for status, source in ((402, "openrouter_key_limit"), (403, "openrouter_guardrail_budget")):
            with self.subTest(status=status):
                self.setUp()
                f = self.fake(mode="status", args=["--status", str(status), "--limit-source", source])
                rc, recs = self.one(f, models=[{"id": "m-one"}, {"id": "m-two"}])
                self.assertEqual(len(recs), 1, "the second cell never ran: the whole bench stopped")
                r = recs[0]
                self.assertEqual(r["outcome"]["status"], "infra_error")
                self.assertIn(source, r["outcome"]["reason"])
                self.assertIn(str(status), r["outcome"]["reason"])
                self.assertEqual(rc, 4)
                self.assertTrue(any(l.startswith("HALT") and source in l for l in self.lines), self.lines)
                halts = [l for l in self.ledger_lines() if l["t"] == "halt"]
                self.assertEqual(len(halts), 1, "one halt line, written by the bridge the moment the 402 came back")
                self.assertIn(source, halts[0]["reason"])
                self.assertEqual(len([x for x in f.received() if x["method"] == "POST"]), 1, "and not one request was retried or sent after it")

    def test_the_halt_is_sticky_across_dispatchers_until_a_human_clears_it(self):
        f = self.fake(mode="status", args=["--status", "402", "--limit-source", "openrouter_credits"])
        self.one(f)
        g = self.fake()                                  # a healthy upstream, a brand new bench process
        rc, recs, _ = self.run_bench(g)
        self.assertEqual(recs[-1]["outcome"]["status"], "refused")
        self.assertTrue(any(w.startswith("halted:") for w in recs[-1]["preflight"]["reasons"]), recs[-1]["preflight"])
        self.assertEqual([x for x in g.received() if x["method"] == "POST"], [])
        self.ledger().clear_halt("topped up by hand")
        rc, recs, _ = self.run_bench(g)
        self.assertEqual(recs[-1]["outcome"]["status"], "pass", recs[-1])

    def test_a_plain_403_is_not_a_halt(self):
        f = self.fake(mode="status", args=["--status", "403"])
        rc, recs = self.one(f, models=[{"id": "m-one"}, {"id": "m-two"}])
        self.assertEqual(len(recs), 2, "no limit named, no halt")
        self.assertEqual(rc, 0)
        self.assertEqual([l for l in self.ledger_lines() if l["t"] == "halt"], [])

    # the company lane: refused, never a fallback
    def test_company_lane_403_404_is_refused_never_a_fallback(self):
        for status in (403, 404):
            with self.subTest(status=status):
                self.setUp()
                f = self.fake(mode="status", args=["--status", str(status), "--retry-after", "0"])
                rc, (r,) = self.one(f, models=[{"lane": "company"}])
                self.assertEqual(r["outcome"]["status"], "refused", r)
                self.assertFalse(r["preflight"]["ok"])
                self.assertTrue(r["preflight"]["reasons"][0].startswith("privacy:"), r["preflight"])
                self.assertEqual(len([x for x in f.received() if x["method"] == "POST"]), 1, "never retried")
                sent = json.loads([x for x in f.received() if x["method"] == "POST"][0]["body"])
                self.assertEqual(sent["provider"]["only"], ["siliconflow/fp8"])
                self.assertIs(sent["provider"]["allow_fallbacks"], False)
                self.assertIs(sent["provider"]["zdr"], True)
                self.assertEqual(sent["provider"]["data_collection"], "deny")
                self.assertEqual(rc, 0)

    # T35
    def test_text_refusal_with_no_diff_is_fail_gate(self):
        f = self.fake()
        rc, recs, _ = self.run_bench(f, agents=[self.agent("noop", '"--hit", "--stream", "--print-response", ')])
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "fail_gate", "the upstream answered fine and the model changed nothing: that is the measurement")
        self.assertEqual(r["outcome"]["diff_lines"], 0)
        self.assertNotIn("reason", r["outcome"])
        self.assertNotIn("upstream_errors", r["outcome"])

    def test_a_model_that_never_calls_a_tool_is_fail_gate(self):
        f = self.fake()
        rc, recs, _ = self.run_bench(f, agents=[self.agent("noop", '"--hit", "--hits", "3", ')])
        self.assertEqual(recs[0]["outcome"]["status"], "fail_gate")


if __name__ == "__main__":
    unittest.main()
