"""The usage tee and the run record (T16-T22 and test_record_counts_reasoning_and_cache_write_tokens).

The bridge host sees every response byte. For each request it forwards it writes one line to usage.jsonl: the tokens (prompt,
completion, reasoning, cached-read, cache-write), the cost OpenRouter charged and the provider that served it, read from the SSE
it is already relaying (Chat Completions: the final chunk; Messages: `message_delta`) or from the JSON body. The runner sums the
lines into the run record. A number the upstream did not give is ABSENT from a line and from the record, never 0 and never null.
"""
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from model_bench import usage
from model_bench.sandbox import Sandbox
from tests.or_helpers import KEY_ENV, FakeOpenRouter, RemoteBenchCase, make_key, spend_args, write_shape
from tests.test_bridge import exchange, req

CHAT_STREAM = json.dumps({"model": "m", "stream": True, "messages": [{"role": "user", "content": "x"}]}).encode()
MSG_STREAM = CHAT_STREAM
JSON_BODY = json.dumps({"model": "m", "messages": [{"role": "user", "content": "x"}]}).encode()


def chunked(raw: bytes, size=7) -> bytes:
    out = b""
    for i in range(0, len(raw), size):
        part = raw[i:i + size]
        out += f"{len(part):x}\r\n".encode() + part + b"\r\n"
    return out + b"0\r\n\r\n"


CHAT_SSE = (b'data: {"id":"gen-1","provider":"DeepInfra","choices":[{"delta":{"content":"hi"}}]}\n\n'
            b': OPENROUTER PROCESSING\n\n'
            b'data: {"id":"gen-1","provider":"DeepInfra","choices":[{"delta":{},"finish_reason":"stop"}],"usage":{"prompt_tokens":11,'
            b'"completion_tokens":4,"total_tokens":15,"cost":0.0004,"cost_details":{"upstream_inference_cost":0.0003},'
            b'"prompt_tokens_details":{"cached_tokens":6,"cache_write_tokens":2},"completion_tokens_details":{"reasoning_tokens":3}}}\n\n'
            b'data: [DONE]\n\n')
MSG_SSE = (b'event: message_start\ndata: {"type":"message_start","message":{"id":"msg-1","provider":"Anthropic","usage":{"input_tokens":9,"output_tokens":0}}}\n\n'
           b'event: message_delta\ndata: {"type":"message_delta","delta":{"stop_reason":"end_turn"},"provider":"Anthropic","usage":{"input_tokens":9,'
           b'"output_tokens":5,"cache_read_input_tokens":4,"cache_creation_input_tokens":1,"cost":0.002}}\n\n'
           b'event: message_stop\ndata: {"type":"message_stop"}\n\n')


def tee(raw, sse=True, is_chunked=False, step=13):
    t = usage.UsageTee(sse=sse, chunked=is_chunked)
    data = chunked(raw) if is_chunked else raw
    for i in range(0, len(data), step):       # fed in arbitrary slices: a read boundary can fall anywhere
        t.feed(data[i:i + step])
    return t.line()


class TeeParsing(unittest.TestCase):
    # T16
    def test_or_usage_from_chat_completions_final_chunk(self):
        for is_chunked in (False, True):
            with self.subTest(chunked=is_chunked):
                got = tee(CHAT_SSE, is_chunked=is_chunked)
                self.assertEqual({k: got[k] for k in ("prompt_tokens", "completion_tokens", "reasoning_tokens", "cached_tokens", "cache_write_tokens", "cost")},
                                 {"prompt_tokens": 11, "completion_tokens": 4, "reasoning_tokens": 3, "cached_tokens": 6, "cache_write_tokens": 2, "cost": 0.0004})
                self.assertEqual(got["cost_upstream"], 0.0003)
                self.assertTrue(got["complete"])
                self.assertEqual(got["gen"], "gen-1")

    # T17
    def test_or_usage_from_anthropic_message_delta(self):
        # The Messages shape's input_tokens leaves out the cache read and write; the Chat shape's prompt_tokens holds them.
        # prompt_tokens is the Chat meaning on both routes (seen live 2026-12-10: input_tokens 1 + cache_read 36 = chat's 37).
        got = tee(MSG_SSE)
        self.assertEqual((got["prompt_tokens"], got["completion_tokens"], got["cached_tokens"], got["cache_write_tokens"], got["cost"]),
                         (14, 5, 4, 1, 0.002))
        self.assertNotIn("reasoning_tokens", got, "the Messages shape carries none: absent, not 0")
        self.assertTrue(got["complete"])

    # T18
    def test_or_usage_records_serving_provider(self):
        self.assertEqual(tee(CHAT_SSE)["provider"], "DeepInfra")
        self.assertEqual(tee(MSG_SSE)["provider"], "Anthropic")

    def test_a_json_body_is_read_the_same_way(self):
        body = json.dumps({"id": "gen-9", "provider": "Together", "choices": [], "usage": {"prompt_tokens": 3, "completion_tokens": 2, "cost": 0.1}}).encode()
        got = tee(body, sse=False)
        self.assertEqual((got["provider"], got["prompt_tokens"], got["completion_tokens"], got["cost"], got["complete"]), ("Together", 3, 2, 0.1, True))
        msg = json.dumps({"type": "message", "usage": {"input_tokens": 3, "output_tokens": 2}}).encode()
        got = tee(msg, sse=False)
        self.assertEqual((got["prompt_tokens"], got["completion_tokens"]), (3, 2))
        self.assertNotIn("cost", got, "usage without cost: the key is absent")

    def test_a_stream_without_usage_is_not_complete(self):
        got = tee(b'data: {"id":"g","provider":"X","choices":[{"delta":{"content":"a"}}]}\n\n')
        self.assertFalse(got["complete"])
        for k in ("prompt_tokens", "completion_tokens", "cost"):
            self.assertNotIn(k, got)

    def test_a_mid_stream_error_chunk_is_recorded_with_its_code(self):
        raw = (b'data: {"id":"g","provider":"X","choices":[{"delta":{"content":"a"}}]}\n\n'
               b'data: {"id":"g","provider":"X","error":{"code":"server_error","message":"Provider disconnected"},'
               b'"choices":[{"delta":{"content":""},"finish_reason":"error"}]}\n\n')
        got = tee(raw)
        self.assertEqual(got["err"], {"code": "server_error", "message": "Provider disconnected", "midstream": True})
        self.assertFalse(got["complete"])
        anth = tee(b'event: error\ndata: {"type":"error","error":{"type":"api_error","message":"boom"}}\n\n')
        self.assertEqual(anth["err"], {"code": "api_error", "message": "boom", "midstream": True})

    def test_junk_values_are_dropped_not_zeroed(self):
        got = tee(b'data: {"usage":{"prompt_tokens":"7","completion_tokens":-1,"cost":null,"total_tokens":true}}\n\n')
        for k in ("prompt_tokens", "completion_tokens", "cost"):
            self.assertNotIn(k, got)

    def test_a_body_that_is_not_json_or_sse_leaves_an_incomplete_line(self):
        got = tee(b"<html>nope</html>", sse=False)
        self.assertFalse(got["complete"])


def L(**kw):
    """One usage line as the bridge writes it."""
    base = {"req": "r", "status": 200, "complete": True, "provider": "siliconflow"}
    return {**base, **kw}


FULL = dict(prompt_tokens=10, completion_tokens=4, reasoning_tokens=1, cached_tokens=3, cache_write_tokens=2, cost=0.001)


class Summing(unittest.TestCase):
    def test_every_token_class_and_the_cost_are_summed_per_run(self):
        s = usage.summarize([L(**FULL), L(**FULL, cost_upstream=0.0005)], "siliconflow/fp8")
        self.assertEqual(s.metrics, {"requests": 2, "prompt_tokens": 20, "generated_tokens": 8, "reasoning_tokens": 2, "cached_tokens": 6,
                                     "cache_write_tokens": 4, "cost_usd": 0.002, "cost_usd_upstream": 0.0005,
                                     "tokens_source": "openrouter usage field, summed per request",
                                     "cost_source": "openrouter usage.cost, summed per request"})
        self.assertEqual(s.providers, ["siliconflow"])
        self.assertIsNone(s.mismatch)

    # T20
    def test_or_record_omits_cost_when_any_usage_lacks_it(self):
        s = usage.summarize([L(**FULL), L(**{k: v for k, v in FULL.items() if k != "cost"})], "siliconflow/fp8")
        self.assertNotIn("cost_usd", s.metrics, "a sum over a partial set is a lie: absent, not 0")
        self.assertEqual(s.metrics["cost_source"], "incomplete")
        self.assertEqual(s.metrics["prompt_tokens"], 20)

    def test_an_aborted_or_mid_stream_request_makes_the_cost_incomplete(self):
        s = usage.summarize([L(**FULL), L(complete=False)], "siliconflow/fp8")
        self.assertNotIn("cost_usd", s.metrics)
        self.assertEqual(s.metrics["cost_source"], "incomplete")
        s = usage.summarize([L(**FULL), L(complete=False, err={"code": "server_error", "message": "x", "midstream": True})], "siliconflow/fp8")
        self.assertEqual(s.metrics["cost_source"], "incomplete")
        self.assertEqual(s.errors, 1)

    def test_a_request_the_upstream_refused_cost_nothing_and_counts_as_a_request(self):
        s = usage.summarize([L(**FULL), {"req": "r2", "status": 429, "complete": False, "err": {"status": 429, "message": "slow down"}}], "siliconflow/fp8")
        self.assertEqual(s.metrics["requests"], 2)
        self.assertEqual(s.metrics["cost_usd"], 0.001)
        self.assertEqual(s.errors, 1)

    def test_a_token_class_no_request_carried_is_absent(self):
        s = usage.summarize([L(prompt_tokens=3, completion_tokens=1, cost=0.1)], "siliconflow/fp8")
        for k in ("reasoning_tokens", "cached_tokens", "cache_write_tokens", "cost_usd_upstream"):
            self.assertNotIn(k, s.metrics)

    def test_no_requests_leaves_only_the_count(self):
        s = usage.summarize([], "siliconflow/fp8")
        self.assertEqual(s.metrics, {"requests": 0})
        self.assertEqual(s.providers, [])

    def test_a_request_the_bridge_denied_is_not_a_request(self):
        s = usage.summarize([L(**FULL), {"req": "x", "denied": "budget: run cap"}], "siliconflow/fp8")
        self.assertEqual(s.metrics["requests"], 1)

    # T22
    def test_or_provider_mismatch_is_infra_error_not_fail_gate(self):
        s = usage.summarize([L(provider="SomebodyElse", **FULL)], "siliconflow/fp8")
        self.assertEqual(s.mismatch, "provider: pinned siliconflow/fp8, served SomebodyElse")
        self.assertEqual(s.providers, ["SomebodyElse"])

    def test_provider_names_match_the_pin_loosely_but_not_wildly(self):
        for pin, served, ok in (("siliconflow/fp8", "SiliconFlow", True), ("deepinfra/fp4", "DeepInfra", True),
                                ("google-vertex/global", "Google", True), ("sail-research/fp4", "Sail Research", True),
                                ("siliconflow/fp8", "Together", False), ("deepinfra/fp4", "DeepSeek", False)):
            with self.subTest(pin=pin, served=served):
                self.assertEqual(bool(usage.summarize([L(provider=served, **FULL)], pin).mismatch), not ok)


class Bridge(unittest.TestCase):
    """The tee inside the real bridge host, against the stub."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="mb-usage-"))
        cls.addClassCleanup(shutil.rmtree, cls.tmp, True)
        cls.keyfile, cls.key = make_key(cls.tmp)
        env = mock.patch.dict(os.environ, {KEY_ENV: str(cls.keyfile)})
        env.start()
        cls.addClassCleanup(env.stop)

    def host(self, mode="ok", args=()):
        fake = FakeOpenRouter(self.tmp, mode=mode, args=args)
        self.addCleanup(fake.stop)
        d = self.tmp / f"h{fake.port}"
        d.mkdir()
        spend = spend_args(d)
        self.usage = spend["usage"]
        cm = Sandbox().bridge(self.tmp / f"br{fake.port}", None, "openrouter", self.tmp / f"b{fake.port}.jsonl", upstream=fake.upstream, key_env=KEY_ENV,
                              insecure_upstream=True, shape=write_shape(self.tmp), **spend)
        sock = cm.__enter__()
        self.addCleanup(cm.__exit__, None, None, None)
        return fake, sock

    def lines(self):
        return [json.loads(l) for l in self.usage.read_text().splitlines()] if self.usage.exists() else []

    def test_a_streamed_chat_completion_leaves_one_usage_line(self):
        fake, sock = self.host()
        status, _, body, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT_STREAM))
        self.assertEqual(status, 200)
        self.assertIn(b"data: [DONE]", body, "the stream still reaches the agent whole")
        (u,) = self.lines()
        self.assertEqual((u["path"], u["status"], u["stream"], u["complete"]), ("/v1/chat/completions", 200, True, True))
        self.assertEqual((u["prompt_tokens"], u["completion_tokens"], u["reasoning_tokens"], u["cached_tokens"], u["cache_write_tokens"]), (5, 2, 1, 3, 1))
        self.assertEqual(u["provider"], "siliconflow", "the stub names the pinned provider")
        self.assertEqual(u["cost"], 0.000001)
        self.assertTrue(u["req"])

    def test_a_streamed_messages_call_leaves_the_message_delta_usage(self):
        fake, sock = self.host()
        status, _, body, _ = exchange(sock, req("POST", "/v1/messages", MSG_STREAM))
        self.assertEqual(status, 200)
        (u,) = self.lines()
        self.assertEqual((u["path"], u["prompt_tokens"], u["completion_tokens"], u["cached_tokens"], u["cache_write_tokens"]), ("/v1/messages", 9, 2, 3, 1))

    def test_a_json_answer_leaves_a_usage_line_too(self):
        fake, sock = self.host()
        exchange(sock, req("POST", "/v1/chat/completions", JSON_BODY))
        (u,) = self.lines()
        self.assertEqual((u["stream"], u["complete"], u["prompt_tokens"], u["completion_tokens"]), (False, True, 5, 1))

    def test_a_models_listing_is_not_a_billed_request(self):
        fake, sock = self.host()
        exchange(sock, req("GET", "/v1/models"))
        self.assertEqual(self.lines(), [])

    def test_usage_without_cost_leaves_the_cost_key_out(self):
        fake, sock = self.host("no-cost")
        exchange(sock, req("POST", "/v1/chat/completions", CHAT_STREAM))
        (u,) = self.lines()
        self.assertNotIn("cost", u)
        self.assertEqual(u["prompt_tokens"], 5)

    def test_a_mid_stream_error_is_a_line_with_its_error_and_no_usage(self):
        fake, sock = self.host("midstream-error")
        exchange(sock, req("POST", "/v1/chat/completions", CHAT_STREAM))
        (u,) = self.lines()
        self.assertEqual(u["err"]["code"], "server_error")
        self.assertTrue(u["err"]["midstream"])
        self.assertFalse(u["complete"])
        self.assertNotIn("cost", u)

    def test_a_dropped_stream_still_writes_its_line(self):
        fake, sock = self.host("abort")
        try:
            exchange(sock, req("POST", "/v1/chat/completions", CHAT_STREAM))
        except OSError:
            pass
        (u,) = self.lines()
        self.assertFalse(u["complete"])

    def test_an_upstream_error_status_is_a_line_with_its_status(self):
        fake, sock = self.host("status", ["--status", "429", "--retry-after", "0"])
        exchange(sock, req("POST", "/v1/chat/completions", JSON_BODY))
        (u,) = self.lines()
        self.assertEqual((u["status"], u["err"]["status"]), (429, 429))
        self.assertFalse(u["complete"])


class RecordIntegration(RemoteBenchCase):
    """The runner reads usage.jsonl after the agent run and puts the sums in the record."""

    def one(self, fake, **kw):
        rc, recs, _ = self.run_bench(fake, **kw)
        (r,) = recs
        return r

    # T19
    def test_or_record_has_cost_and_tokens(self):
        r = self.one(self.fake(), agents=[self.agent(extra='"--hit", "--hits", "3", "--stream", ')])
        m = r["metrics"]
        self.assertEqual(r["outcome"]["status"], "pass", r)
        self.assertEqual((m["requests"], m["prompt_tokens"], m["generated_tokens"]), (3, 15, 6))
        self.assertAlmostEqual(m["cost_usd"], 0.000003, places=9)
        self.assertEqual(m["tokens_source"], "openrouter usage field, summed per request")
        self.assertEqual(r["stack"]["runtime"]["providers_served"], ["siliconflow"])
        self.assertTrue((Path(r["artifacts"]["usage"])).is_file())

    def test_record_counts_reasoning_and_cache_write_tokens(self):
        r = self.one(self.fake(), agents=[self.agent(extra='"--hit", "--hits", "2", "--stream", ')])
        m = r["metrics"]
        self.assertEqual((m["reasoning_tokens"], m["cached_tokens"], m["cache_write_tokens"]), (2, 6, 2))

    def test_the_messages_route_is_counted_too(self):
        r = self.one(self.fake(), agents=[self.agent(extra='"--hit", "--route", "messages", "--stream", ')])
        m = r["metrics"]
        self.assertEqual((m["prompt_tokens"], m["generated_tokens"], m["cached_tokens"], m["cache_write_tokens"]), (9, 2, 3, 1))  # input 5 + cache read 3 + cache write 1
        self.assertNotIn("reasoning_tokens", m)

    # T20
    def test_or_record_omits_cost_when_any_usage_lacks_it_end_to_end(self):
        r = self.one(self.fake(mode="no-cost"), agents=[self.agent(extra='"--hit", "--stream", ')])
        self.assertNotIn("cost_usd", r["metrics"])
        self.assertEqual(r["metrics"]["cost_source"], "incomplete")
        self.assertEqual(r["metrics"]["prompt_tokens"], 5)

    # T21
    def test_or_record_omits_load_and_vram(self):
        r = self.one(self.fake(), agents=[self.agent(extra='"--hit", "--stream", ')])
        for k in ("model_load_s", "peak_vram_mib", "probe_source", "probe_tokens_per_s", "probe_prompt_tokens_per_s", "ttft_s"):
            self.assertNotIn(k, r["metrics"])
        self.assertNotIn("vet", r["stack"])

    # T22
    def test_or_provider_mismatch_is_infra_error(self):
        r = self.one(self.fake(args=["--serve-as", "SomebodyElse"]), agents=[self.agent(extra='"--hit", "--stream", ')])
        self.assertEqual(r["outcome"]["status"], "infra_error", "the patch was right and the gate passes, but the run is not comparable")
        self.assertIs(r["outcome"]["provider_mismatch"], True)
        self.assertIn("pinned siliconflow/fp8, served SomebodyElse", r["outcome"]["reason"])
        self.assertEqual(r["stack"]["runtime"]["providers_served"], ["SomebodyElse"])

    def test_a_run_that_sent_no_request_has_a_count_and_no_cost(self):
        r = self.one(self.fake(), agents=[self.agent(extra="")])
        self.assertEqual(r["metrics"]["requests"], 0)
        for k in ("cost_usd", "prompt_tokens", "cost_source"):
            self.assertNotIn(k, r["metrics"])
        self.assertNotIn("providers_served", r["stack"]["runtime"])


if __name__ == "__main__":
    unittest.main()


class SearchSignals(unittest.TestCase):
    """What usage carries for a web search (OpenRouter server-tools docs): server_tool_use_details / server_tool_use .web_search_requests,
    or a search line in cost_details."""
    def chat(self, extra):
        return json.dumps({"id": "g", "choices": [{"delta": {}, "finish_reason": "stop"}],
                           "usage": {"prompt_tokens": 3, "completion_tokens": 1, "cost": 0.01, **extra}}).encode()

    def test_each_signal_reads_as_a_search(self):
        for extra in ({"server_tool_use_details": {"tool_calls_requested": 1, "web_search_requests": 2}},
                      {"server_tool_use": {"web_search_requests": 1}}, {"web_search_requests": 1},
                      {"cost_details": {"web_search_cost": 0.01}}):
            with self.subTest(extra):
                self.assertGreaterEqual(tee(b"data: " + self.chat(extra) + b"\n\n")["web_searches"], 1)

    def test_no_search_signal_leaves_the_line_clean(self):
        for extra in ({}, {"server_tool_use_details": {"tool_calls_requested": 0}}, {"server_tool_use": {"web_search_requests": 0}},
                      {"cost_details": {"upstream_inference_cost": 0.002, "web_search_cost": 0}}):
            with self.subTest(extra):
                self.assertNotIn("web_searches", tee(b"data: " + self.chat(extra) + b"\n\n"))

    def test_the_verdict_halts_and_names_the_request(self):
        v = usage.verdict([{"req": "r7", "complete": True, "cost": 0.01, "web_searches": 1}], "pass")
        self.assertEqual(v.status, "pass")
        self.assertIn("r7", v.halt)
        self.assertIn("web search", v.halt)
