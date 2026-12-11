"""Paid-stage hardening of the openrouter runtime: each test is a reviewer's probe turned into a regression test.

Every class is one finding: cost-bearing request keys, the key's own limit, a short ledger write, the lane guard and the nits.
"""
import http.server
import json
import os
import shutil
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from model_bench import cli, ledger as L, preflight, remote, shaper
from model_bench.bridge import Capture, Upstream, capture_source
from model_bench.matrix import Lane
from model_bench.shaper import Denied, Shape, shape
from model_bench.sandbox import Sandbox
from tests.or_helpers import KEY_ENV, RemoteBenchCase, NoLocalReadings, make_key, or_matrix_text, spend_args, write_shape
from tests.test_bridge import exchange, req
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


class SearchEnablingBodies(unittest.TestCase):
    """Every shape that could make OpenRouter or a provider run a search is denied before anything is sent (docs cited in shaper.py)."""
    def test_each_search_enabling_body_is_denied(self):
        bodies = {
            "plugins web": {"plugins": [{"id": "web", "max_results": 3}]},
            "web_search_options": {"web_search_options": {"search_context_size": "low"}},
            "openrouter server tool": {"tools": [{"type": "openrouter:web_search", "parameters": {"max_results": 3}}]},
            "openai web_search": {"tools": [{"type": "web_search"}]},
            "openai web_search_preview": {"tools": [{"type": "web_search_preview"}]},
            "anthropic web_search": {"tools": [{"type": "web_search_20250305", "name": "web_search", "max_uses": 5}]},
            "other hosted tool": {"tools": [{"type": "code_interpreter"}]},
            "tool_choice web search": {"tools": [{"type": "function", "function": {"name": "f"}}], "tool_choice": {"type": "web_search"}},
            "web_search key": {"web_search": True},
            "search_parameters": {"search_parameters": {"mode": "on"}},
            "online suffix": {"model": "stub/model:online"},
            "online suffix, upper": {"model": "stub/model:ONLINE"},
        }
        for name, extra in bodies.items():
            with self.subTest(name), self.assertRaises(Denied):
                shape({**BODY, **extra}, spec())

    def test_function_tools_and_function_tool_choice_still_pass(self):
        b = {**BODY, "tools": [{"type": "function", "function": {"name": "f", "parameters": {"type": "object"}}}],
             "tool_choice": {"type": "function", "function": {"name": "f"}}}
        self.assertEqual(shape(b, spec())["tool_choice"], b["tool_choice"])
        self.assertEqual(shape({**BODY, "tool_choice": "auto"}, spec())["tool_choice"], "auto")


def facts(**kw):
    eps = [{"tag": "relace/fp4", "quantization": "fp4", "pricing": {"prompt": "0.00000004", "completion": "0.000000078"}}]
    base = dict(lane=Lane.PUBLIC, free=False, pin_tag="relace/fp4", quant="fp4", key_problem=None, key_limit_remaining=1.0,
                key_limit=5.0, key_limit_max=5.0,
                endpoints=eps, zdr_tags=None, sandbox=[], pinned_price=(0.04, 0.078))
    base.update(kw)
    return preflight.RemoteFacts(**base)


class EndpointExtraPrices(unittest.TestCase):
    def test_an_endpoint_with_a_per_request_or_image_price_is_refused(self):
        for k in ("request", "image"):
            f = facts()
            f.endpoints[0]["pricing"][k] = "0.01"
            ok, why = preflight.decide_remote(f)
            self.assertFalse(ok, k)
            self.assertTrue(any(k in w for w in why), why)

    def test_an_endpoint_with_only_a_web_search_price_passes_and_is_noted(self):
        f = facts()
        f.endpoints[0]["pricing"]["web_search"] = "0.01"
        self.assertEqual(preflight.decide_remote(f), (True, []))
        self.assertTrue(preflight.lists_web_search(f))
        self.assertFalse(preflight.lists_web_search(facts()))

    def test_a_web_search_price_does_not_excuse_a_request_or_image_price(self):
        for k in ("request", "image"):
            f = facts()
            f.endpoints[0]["pricing"].update({"web_search": "0.01", k: "0.01"})
            ok, why = preflight.decide_remote(f)
            self.assertFalse(ok, k)
            self.assertTrue(any(k in w for w in why), why)

    def test_zero_extras_are_fine(self):
        f = facts()
        f.endpoints[0]["pricing"].update({"request": "0", "image": "0", "web_search": "0"})
        self.assertEqual(preflight.decide_remote(f), (True, []))


class KeyLimitEndToEnd(RemoteBenchCase):
    def run_with(self, limit):
        f = self.fake(args=["--key-limit", limit])
        rc, recs, _ = self.run_bench(f)
        posts = [r for r in f.received() if r["method"] == "POST"]
        return recs, posts

    def test_a_key_without_a_limit_refuses_the_run_and_sends_nothing(self):
        recs, posts = self.run_with("null")
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertIn("limit", " ".join(recs[0]["preflight"]["reasons"]))
        self.assertEqual(posts, [])

    def test_a_key_limit_over_five_dollars_refuses_the_run(self):
        recs, posts = self.run_with("20")
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertEqual(posts, [])

    def test_a_five_dollar_key_runs(self):
        recs, posts = self.run_with("5")
        self.assertEqual(recs[0]["outcome"]["status"], "pass", recs[0])


class KeyLimit(unittest.TestCase):
    """probe_nolimit: a key with no spending limit passed preflight; a key with a big one did too."""

    def decide(self, **kw):
        return preflight.decide_remote(facts(**kw))

    def test_a_key_with_no_limit_is_refused_and_the_numbers_are_said(self):
        ok, why = self.decide(key_limit=None, key_limit_remaining=None)
        self.assertFalse(ok)
        self.assertTrue(any("no spending limit" in w and "5" in w for w in why), why)

    def test_a_key_limit_over_the_budget_plus_a_quarter_is_refused(self):
        ok, why = self.decide(key_limit=20.0, key_limit_remaining=20.0)
        self.assertFalse(ok)
        self.assertTrue(any("20" in w and "5" in w and "limit" in w for w in why), why)

    def test_a_limit_at_the_ceiling_passes_and_a_free_cell_needs_none(self):
        self.assertEqual(self.decide(key_limit=5.0, key_limit_remaining=5.0), (True, []))
        self.assertEqual(self.decide(free=True, pinned_price=None, key_limit=None, key_limit_remaining=None,
                                     endpoints=[{"tag": "relace/fp4", "quantization": "fp4", "pricing": {"prompt": "0", "completion": "0"}}])[0], True)

    def test_no_known_ceiling_refuses_a_paid_cell(self):
        ok, why = preflight.decide_remote(facts(key_limit=5.0, key_limit_max=None))
        self.assertFalse(ok)


class ShortWrite(unittest.TestCase):
    """probe_shortwrite: a short os.write left half a line that the next load cut off, after the request had been sent."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mb-short-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.led = L.Ledger(self.tmp / "spend.jsonl")
        self.rb = L.RunBudget(run="r1", cell="c", task="t", session="s", total=4.75, session_cap=3, week=15, run_cap=1.0, max_requests=30, retries=2)
        self.real = os.write

    def test_a_partial_write_is_finished_so_the_reservation_is_whole(self):
        with mock.patch.object(L.os, "write", lambda fd, data: self.real(fd, data[: max(1, len(data) // 2)])):
            self.led.reserve("req1", self.rb, "m", 0.9)
        self.assertEqual(self.led.totals(), (0.0, 0.9))

    def test_a_write_that_makes_no_progress_raises_and_leaves_no_half_line(self):
        calls = []

        def stall(fd, data):
            calls.append(len(data))
            return self.real(fd, data[: len(data) // 2]) if len(calls) == 1 else 0
        with mock.patch.object(L.os, "write", stall):
            with self.assertRaises(L.LedgerError):
                self.led.reserve("req1", self.rb, "m", 0.9)
        self.assertEqual(self.led.totals(), (0.0, 0.0))
        self.assertEqual(self.led.path.read_bytes(), b"", "the half line was cut back out")

    def test_a_failed_reserve_does_not_count_against_nor_hide_the_next(self):
        def full(fd, data):
            raise OSError(28, "No space left on device")
        with mock.patch.object(L.os, "write", full):
            with self.assertRaises(L.LedgerError):
                self.led.reserve("req1", self.rb, "m", 0.9)
        self.led.reserve("req2", self.rb, "m", 0.9)
        self.assertEqual(self.led.totals(), (0.0, 0.9))

    def test_a_failed_fsync_raises(self):
        with mock.patch.object(L.os, "fsync", side_effect=OSError(5, "I/O error")):
            with self.assertRaises(L.LedgerError):
                self.led.reserve("req1", self.rb, "m", 0.9)


class LaneGuard(RemoteBenchCase):
    """A private task's prompts (its repo, its spec) must not go to a public-lane endpoint, however the cell was pinned."""

    def with_task_source(self, private: bool):
        empty = self.tmp / "empty"
        empty.mkdir(exist_ok=True)
        roots = {"MODEL_BENCH_PUBLIC_TASKS": str(empty), "MODEL_BENCH_PRIVATE_TASKS": str(self.tmp / "tasks")} if private else {}
        p = mock.patch.dict(os.environ, roots)
        p.start()
        self.addCleanup(p.stop)

    def test_a_private_task_on_a_public_lane_cell_is_refused_and_nothing_is_sent(self):
        self.with_task_source(private=True)
        f = self.fake()
        rc, recs, _ = self.run_bench(f)
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "refused")
        why = " ".join(r["preflight"]["reasons"])
        self.assertIn("private", why)
        self.assertIn("public", why)
        self.assertEqual([x for x in f.received() if x["method"] == "POST"], [])

    def test_a_public_task_on_a_public_lane_cell_still_runs(self):
        self.with_task_source(private=False)
        rc, recs, _ = self.run_bench(self.fake())
        self.assertEqual(recs[0]["outcome"]["status"], "pass", recs[0])

    def test_a_private_task_on_a_company_lane_cell_is_not_refused_for_its_source(self):
        self.with_task_source(private=True)
        rc, recs, _ = self.run_bench(self.fake(zdr=["siliconflow/fp8"]), [{"lane": "company"}])
        self.assertNotIn("private", " ".join(recs[0]["preflight"]["reasons"]))


class CaptureSource(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mb-capsrc-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_the_capture_records_the_source_of_the_task_that_made_it(self):
        Capture(self.tmp / "c", "public").save(b"{}")
        self.assertEqual(capture_source(self.tmp / "c"), "public")

    def test_a_capture_fed_by_two_sources_is_mixed_and_one_without_a_record_is_unknown(self):
        Capture(self.tmp / "c", "public")
        Capture(self.tmp / "c", "private")
        self.assertEqual(capture_source(self.tmp / "c"), "mixed")
        (self.tmp / "bare").mkdir()
        self.assertEqual(capture_source(self.tmp / "bare"), "unknown")
        Capture(self.tmp / "d")
        self.assertEqual(capture_source(self.tmp / "d"), "unknown")


class ReplayLane(RemoteBenchCase):
    def replay(self, source):
        bodies = self.tmp / "bodies"
        bodies.mkdir()
        (bodies / "000001.body").write_bytes(b'{"model":"qwen","messages":[{"role":"user","content":"hi"}]}')
        if source is not None:
            (bodies / "capture.json").write_text(json.dumps({"source": source}))
        f = self.fake()
        mf = self.tmp / "matrix.toml"
        mf.write_text(or_matrix_text(f.upstream))
        out = []
        rc = cli.main(["replay", "--matrix", str(mf), "--bodies", str(bodies), "--max-usd", "0.01", "--ledger-path", str(self.tmp / "state" / "spend.jsonl")],
                      probe=NoLocalReadings(), out=out.append)
        return rc, out, [r for r in f.received() if r["method"] == "POST"]

    def test_a_capture_from_a_private_mixed_or_unrecorded_task_is_refused(self):
        for source in ("private", "mixed", "unknown", None):
            with self.subTest(source=source):
                shutil.rmtree(self.tmp / "bodies", True)
                rc, out, posts = self.replay(source)
                self.assertEqual(rc, 3, out)
                self.assertTrue(any("public" in l for l in out), out)
                self.assertEqual(posts, [])

    def test_a_capture_from_a_public_task_replays(self):
        rc, out, posts = self.replay("public")
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(posts), 1)


class RedirectHandler(http.server.BaseHTTPRequestHandler):
    seen = []

    def log_message(self, *a):
        pass

    def do_GET(self):
        RedirectHandler.seen.append((self.path, self.headers.get("Authorization")))
        if self.path.endswith("/key") or "/generation" in self.path:
            self.send_response(302)
            self.send_header("Location", f"http://127.0.0.1:{self.server.server_port}/elsewhere")
            self.send_header("Content-Length", "0")
            self.end_headers()
        else:
            body = json.dumps({"data": {"limit": 5, "total_cost": 0.1}}).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)


class Redirects(unittest.TestCase):
    """5e: an upstream that redirects must not be followed with the key attached."""

    def setUp(self):
        RedirectHandler.seen = []
        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), RedirectHandler)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.addCleanup(self.srv.shutdown)
        self.addCleanup(self.srv.server_close)
        self.tmp = Path(tempfile.mkdtemp(prefix="mb-redir-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.keyfile, self.key = make_key(self.tmp)
        self.up = f"http://127.0.0.1:{self.srv.server_port}/api"

    def test_the_key_check_refuses_a_redirect_and_never_follows_it(self):
        with self.assertRaises(remote.KeyRefused):
            remote.check_key(self.up, self.keyfile, insecure=True)
        self.assertEqual([p for p, _ in RedirectHandler.seen], ["/api/v1/key"])

    def test_the_generation_lookup_refuses_a_redirect_and_never_follows_it(self):
        cfg = {"upstream": self.up, "insecure_upstream": True}
        self.assertIsNone(remote.fetch_generation_cost(cfg, self.keyfile, "gen-1"))
        self.assertEqual(len(RedirectHandler.seen), 1)


class FreeEndpointListing(RemoteBenchCase):
    def test_a_free_cell_reads_the_free_variants_own_endpoint_listing(self):
        """The base model's listing holds the PAID endpoints; a `:free` pin lives only in the `:free` listing."""
        f = self.fake()
        with mock.patch("model_bench.remote._public_get", wraps=remote._public_get) as get:
            remote.fetch_endpoints({"upstream": f.upstream}, "recursive/flint-v1.1:free")
            remote.fetch_endpoints({"upstream": f.upstream}, "z-ai/glm-5.3-flash")
        urls = [c.args[0] for c in get.call_args_list]
        self.assertTrue(urls[0].endswith("/models/recursive/flint-v1.1:free/endpoints"), urls)
        self.assertTrue(urls[1].endswith("/models/z-ai/glm-5.3-flash/endpoints"), urls)


class ShippedFreeCells(unittest.TestCase):
    """The stage-0 cells of the shipped matrix: free, public lane, one pin each, and never the router."""

    @classmethod
    def setUpClass(cls):
        from model_bench import matrix as mx, paths
        cls.cells = [c for c in mx.expand(mx.load_matrix(paths.default_matrix())) if c.runtime["kind"] == "openrouter"]

    def test_every_shipped_openrouter_cell_is_a_free_public_one_named_after_its_model(self):
        self.assertTrue(self.cells)
        for c in self.cells:
            with self.subTest(cell=c.id):
                self.assertTrue(c.model_name.endswith(":free"))
                self.assertIs(c.lane, Lane.PUBLIC)
                self.assertTrue(c.model["id"].endswith("-free"))
                self.assertNotIn("price_per_m", c.model)

    def test_the_router_and_the_down_endpoint_are_not_cells(self):
        names = {c.model_name for c in self.cells}
        self.assertNotIn("perplexity/pplx-decider-v1.3:free", names)
        self.assertNotIn("scaledown/toolcall:free", names)
        self.assertEqual(len(names), 6)


class Nits(RemoteBenchCase):
    def test_5d_the_cache_write_factor_is_the_worst_case_two(self):
        self.assertEqual(L.CACHE_WRITE_FACTOR, 2.0)
        usd = L.reservation_usd(3000, 100, 1.0, 2.0, 1.0)      # 1000 input tokens at 2x of 1.0 USD/M, 100 output at 2.0 USD/M
        self.assertAlmostEqual(usd, (1000 * 1.0 * 2.0 + 100 * 2.0) / 1e6)

    def test_5f_a_mid_stream_error_that_echoes_the_key_is_redacted_in_the_usage_and_bridge_logs(self):
        f = self.fake(mode="midstream-echo")
        log, usage_f = self.tmp / "bridge.jsonl", self.tmp / "usage.jsonl"
        with Sandbox().bridge(self.tmp / "br", None, "openrouter", log, upstream=f.upstream, key_env=KEY_ENV, insecure_upstream=True,
                              shape=write_shape(self.tmp), ledger=self.tmp / "spend.jsonl", usage=usage_f,
                              budget=spend_args(self.tmp)["budget"]) as sock:
            exchange(sock, req("POST", "/v1/chat/completions", json.dumps({"model": "m", "stream": True, "messages": [{"role": "user", "content": "x"}]}).encode()))
        self.assertIn("Provider disconnected", usage_f.read_text(), "the line exists, so the check below means something")
        for name, text in (("usage", usage_f.read_text()), ("bridge log", log.read_text()), ("ledger", (self.tmp / "spend.jsonl").read_text())):
            self.assertNotIn(self.key, text, name)
        self.assertIn("[redacted]", usage_f.read_text())


    def test_5a_replay_max_usd_must_be_a_finite_positive_number(self):
        f = self.fake()
        mf = self.tmp / "matrix.toml"
        mf.write_text(or_matrix_text(f.upstream))
        bodies = self.tmp / "bodies"
        bodies.mkdir()
        (bodies / "000001.body").write_bytes(b"{}")
        for bad in ("nan", "inf", "-inf", "0", "-1"):
            with self.subTest(max_usd=bad), self.assertRaises(SystemExit):
                with mock.patch("sys.stderr"):
                    cli.main(["replay", "--matrix", str(mf), "--bodies", str(bodies), "--max-usd", bad], out=lambda *_: None)
        self.assertEqual([r for r in f.received() if r["method"] == "POST"], [])

    def test_5a_a_ledger_with_a_non_finite_cap_refuses_instead_of_never_stopping(self):
        led = L.Ledger(self.tmp / "nan.jsonl")
        nan = float("nan")
        for field in ("run_cap", "total", "session_cap", "week"):
            rb = L.RunBudget(run="r", cell="c", task="t", session="s", total=4.75, session_cap=3, week=15, run_cap=1.0, max_requests=30, retries=2)
            rb = L.RunBudget(**{**rb.__dict__, field: nan})
            with self.subTest(field=field), self.assertRaises(L.Refused):
                led.reserve("req", rb, "m", 0.25)

    def test_5b_a_remote_cell_refuses_a_ledger_that_is_not_the_default_unless_it_was_asked_for(self):
        f = self.fake()
        rc, recs, _ = self.run_bench(f, ledger_flag=False)
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        why = " ".join(recs[0]["preflight"]["reasons"])
        self.assertIn("--ledger-path", why)
        self.assertEqual([r for r in f.received() if r["method"] == "POST"], [])

    def test_5b_an_explicit_ledger_path_is_the_one_that_is_used(self):
        other = self.tmp / "elsewhere" / "spend.jsonl"
        f = self.fake()
        rc, recs, _ = self.run_bench(f, ledger_flag=False, argv=["--ledger-path", str(other)])
        self.assertEqual(recs[0]["outcome"]["status"], "pass", recs[0])
        self.assertTrue(other.exists() and other.read_text().strip())
        self.assertFalse((self.tmp / "state" / "spend.jsonl").exists())


if __name__ == "__main__":
    unittest.main()
