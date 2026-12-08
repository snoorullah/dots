"""Paid-stage hardening of the openrouter runtime: each test is a reviewer's probe turned into a regression test.

Every class is one finding: cost-bearing request keys, the key's own limit, a short ledger write, the lane guard and the nits.
"""
import unittest

from model_bench import preflight, shaper
from model_bench.bridge import Upstream
from model_bench.matrix import Lane
from model_bench.shaper import Denied, Shape, shape
from tests.test_or_shaper import BODY, spec


def msg(content):
    return {**BODY, "messages": [{"role": "user", "content": content}]}


class CostBearingKeys(unittest.TestCase):
    def test_more_than_one_choice_is_refused(self):
        for k in ("n", "best_of"):
            with self.assertRaises(Denied, msg=k):
                shape({**BODY, k: 8}, spec())
        for k in ("n", "best_of"):
            self.assertEqual(shape({**BODY, k: 1}, spec())[k], 1)

    def test_a_non_integer_n_is_refused(self):
        for bad in (True, "2", 1.5, 0):
            with self.assertRaises(Denied, msg=repr(bad)):
                shape({**BODY, "n": bad}, spec())

    def test_only_function_tools_pass(self):
        with self.assertRaises(Denied):
            shape({**BODY, "tools": [{"type": "web_search_20250305", "name": "web_search", "max_uses": 50}]}, spec())
        with self.assertRaises(Denied):
            shape({**BODY, "tools": ["bash"]}, spec())
        self.assertEqual(shape(BODY, spec())["tools"], BODY["tools"])
        plain = [{"name": "bash", "input_schema": {"type": "object"}}]          # an Anthropic client tool names no type
        self.assertEqual(shape({**BODY, "tools": plain}, spec())["tools"], plain)

    def test_server_side_features_are_refused(self):
        for k, v in (("web_search_options", {"search_context_size": "high"}), ("mcp_servers", [{"type": "url", "url": "https://example.invalid"}]),
                     ("container", {"id": "x"})):
            with self.assertRaises(Denied, msg=k):
                shape({**BODY, k: v}, spec())

    def test_non_text_content_parts_are_refused(self):
        for part in ({"type": "file", "file": {"file_data": "https://example.invalid/a.pdf"}},
                     {"type": "image_url", "image_url": {"url": "https://example.invalid/a.png"}},
                     {"type": "input_audio", "input_audio": {"data": "AAAA", "format": "wav"}}):
            with self.assertRaises(Denied, msg=part["type"]):
                shape(msg([{"type": "text", "text": "hi"}, part]), spec())
        with self.assertRaises(Denied, msg="nested in a tool result"):
            shape(msg([{"type": "tool_result", "tool_use_id": "x", "content": [{"type": "image_url", "image_url": {"url": "u"}}]}]), spec())
        self.assertEqual(shape(msg([{"type": "text", "text": "hi"}]), spec())["messages"][0]["content"], [{"type": "text", "text": "hi"}])

    def test_reasoning_keys_are_stripped_where_the_endpoint_lists_no_reasoning(self):
        agent = {**BODY, "reasoning": {"max_tokens": 32000, "effort": "high"}, "reasoning_effort": "high",
                 "thinking": {"type": "enabled", "budget_tokens": 32000}}
        out = shape(agent, spec())
        for k in ("reasoning", "reasoning_effort", "thinking"):
            self.assertNotIn(k, out)

    def test_thinking_budget_is_clamped_below_max_tokens_where_reasoning_is_listed(self):
        out = shape({**BODY, "max_tokens": 4000, "thinking": {"type": "enabled", "budget_tokens": 32000}}, spec(reasoning_supported=True))
        self.assertEqual(out["thinking"]["budget_tokens"], 3999)
        out = shape({**BODY, "max_tokens": 4000, "reasoning": {"max_tokens": 32000}}, spec(reasoning_supported=True))
        self.assertEqual(out["reasoning"]["max_tokens"], 3999)

    def test_per_request_and_per_image_prices_are_capped_at_zero(self):
        for s in (spec(), spec(model="stub/model:free", price_prompt=None, price_completion=None)):
            mp = shape(BODY, s)["provider"]["max_price"]
            self.assertEqual((mp["request"], mp["image"]), (0, 0))

    def test_the_anthropic_beta_header_is_not_forwarded(self):
        up = Upstream("openrouter.ai", 443, True, "/api", key="sk-or-v1-fake")
        names = {k.lower() for k, _ in up.headers([("anthropic-beta", "web-search-2025-03-05"), ("Content-Type", "application/json")])}
        self.assertNotIn("anthropic-beta", names)
        self.assertIn("content-type", names)


def facts(**kw):
    eps = [{"tag": "relace/fp4", "quantization": "fp4", "pricing": {"prompt": "0.00000004", "completion": "0.000000078"}}]
    base = dict(lane=Lane.PUBLIC, free=False, pin_tag="relace/fp4", quant="fp4", key_problem=None, key_limit_remaining=1.0,
                endpoints=eps, zdr_tags=None, sandbox=[], pinned_price=(0.04, 0.078))
    base.update(kw)
    return preflight.RemoteFacts(**base)


class EndpointExtraPrices(unittest.TestCase):
    def test_an_endpoint_with_a_per_request_image_or_search_price_is_refused(self):
        for k in ("request", "image", "web_search"):
            f = facts()
            f.endpoints[0]["pricing"][k] = "0.01"
            ok, why = preflight.decide_remote(f)
            self.assertFalse(ok, k)
            self.assertTrue(any(k in w for w in why), why)

    def test_zero_extras_are_fine(self):
        f = facts()
        f.endpoints[0]["pricing"].update({"request": "0", "image": "0", "web_search": "0"})
        self.assertEqual(preflight.decide_remote(f), (True, []))


if __name__ == "__main__":
    unittest.main()
