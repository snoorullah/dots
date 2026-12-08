"""The request shaper (T10-T15 and the named tests of build step 5).

The shaper is one pure function over a typed request: body in, body out (or a refusal). The bridge host applies it to every
POST it forwards to OpenRouter, so the agent cannot widen the provider pin, raise a token cap or a price cap, change the session,
add plugins or a model fallback list, or reach a variant that routes or bills differently (:online, :nitro, :floor, :exacto).
"""
import copy
import json
import os
import shutil
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from model_bench import matrix as M, shaper
from model_bench.matrix import Lane
from model_bench.sandbox import Sandbox
from model_bench.shaper import Denied, Shape, shape
from tests.or_helpers import KEY_ENV, FakeOpenRouter, make_key, or_matrix_text, spend_args, spend_argv
from tests.test_bridge import exchange, req
from tests.test_matrix import load_text

BODY = {"model": "stub/model", "messages": [{"role": "user", "content": "hi"}], "stream": True,
        "tools": [{"type": "function", "function": {"name": "bash", "parameters": {"type": "object"}}}], "max_tokens": 100_000}


def spec(**kw) -> Shape:
    base = dict(model="stub/model", pin="siliconflow/fp8", lane=Lane.PUBLIC, quantization="fp8",
                price_prompt=0.07, price_completion=0.28, temperature=0.0, seed=None, session_id="mb-run-1")
    base.update(kw)
    return Shape(**base)


class ShaperPure(unittest.TestCase):
    def test_the_reasoning_cap_is_set_where_the_shape_has_one_and_the_agents_own_is_dropped(self):
        out = shape({**BODY, "reasoning": {"effort": "high", "max_tokens": 30_000}}, spec(reasoning_max_tokens=2048))
        self.assertEqual(out["reasoning"], {"max_tokens": 2048})
        self.assertNotIn("reasoning", shape(BODY, spec()), "no cap in the shape, none invented")
        self.assertEqual(shape({**BODY, "reasoning": {"effort": "low"}}, spec(reasoning_supported=True))["reasoning"], {"effort": "low"}, "and the agent's own passes where the endpoint lists reasoning but the shape has no cap")

    def test_the_reasoning_cap_stays_below_the_output_cap(self):
        out = shape({**BODY, "max_tokens": 100}, spec(reasoning_max_tokens=2048))
        self.assertEqual((out["max_tokens"], out["reasoning"]["max_tokens"]), (100, 99), "the output cap includes the reasoning, so the reasoning cap is under it")
        self.assertNotIn("reasoning", shape({**BODY, "max_tokens": 1}, spec(reasoning_max_tokens=2048)))

    def test_max_tokens_comes_from_the_shape_not_a_constant(self):
        self.assertEqual(shape(BODY, spec(max_tokens=600))["max_tokens"], 600)
        self.assertEqual(shape({**BODY, "max_tokens": 50}, spec(max_tokens=600))["max_tokens"], 50)

    # T10
    def test_or_shaper_merges_provider_pin_and_temperature(self):
        out = shape(BODY, spec())
        self.assertEqual(out["provider"]["only"], ["siliconflow/fp8"])
        self.assertIs(out["provider"]["allow_fallbacks"], False)
        self.assertEqual(out["provider"]["quantizations"], ["fp8"])
        self.assertEqual(out["temperature"], 0)
        self.assertEqual(out["model"], "stub/model", "the agent cannot pick another model")
        self.assertEqual(shape({**BODY, "model": "other/model"}, spec())["model"], "stub/model")

    # T11
    def test_or_shaper_omits_seed_when_endpoint_lacks_support(self):
        self.assertNotIn("seed", shape(BODY, spec(seed=None)))
        self.assertNotIn("seed", shape({**BODY, "seed": 7}, spec(seed=None)), "an agent's own seed is not passed where it is not honoured")
        self.assertEqual(shape(BODY, spec(seed=42))["seed"], 42)
        self.assertEqual(shape({**BODY, "seed": 7}, spec(seed=42))["seed"], 42, "the shape wins")

    # T12
    def test_or_shaper_preserves_messages_tools_and_stream(self):
        extra = {**BODY, "stop": ["x"], "metadata": {"k": "v"}}
        out = shape(extra, spec())
        for k in ("messages", "tools", "stream", "stop", "metadata"):
            self.assertEqual(out[k], extra[k], k)
        self.assertEqual(json.dumps(out["messages"]), json.dumps(extra["messages"]))

    # T13
    def test_or_shaper_denies_models_fallback_array_for_free_cell(self):
        for s in (spec(model="stub/model:free", price_prompt=None, price_completion=None), spec()):
            with self.assertRaises(Denied) as cm:
                shape({**BODY, "models": ["stub/model:free", "paid/model"]}, s)
            self.assertIn("models", str(cm.exception))

    def test_shaper_denies_plugins_online_nitro_floor_exacto(self):
        for key, val in (("plugins", [{"id": "web"}]), ("plugins", []), ("preset", "@preset/x"), ("route", "fallback")):
            with self.subTest(key=key):
                with self.assertRaises(Denied):
                    shape({**BODY, key: val}, spec())
        for suffix in ("online", "nitro", "floor", "exacto"):
            with self.subTest(suffix=suffix):
                with self.assertRaises(Denied) as cm:
                    shape({**BODY, "model": f"stub/model:{suffix}"}, spec())
                self.assertIn(suffix, str(cm.exception))
        with self.assertRaises(Denied):
            shape({**BODY, "model": "stub/model:NITRO"}, spec())
        shape({**BODY, "model": "stub/model"}, spec())

    def test_a_cell_whose_own_model_carries_a_denied_suffix_is_not_a_valid_shape(self):
        for suffix in ("online", "nitro", "floor", "exacto"):
            with self.assertRaises(ValueError):
                spec(model=f"stub/model:{suffix}")
            with self.assertRaises(M.MatrixError):
                load_text(or_matrix_text("http://127.0.0.1:9/api", [{"name": f"stub/model:{suffix}"}]))

    def test_shaper_clamps_max_tokens(self):
        self.assertEqual(shape(BODY, spec())["max_tokens"], 4096)
        self.assertEqual(shape({**BODY, "max_tokens": 100}, spec())["max_tokens"], 100)
        no_cap = {k: v for k, v in BODY.items() if k != "max_tokens"}
        self.assertEqual(shape(no_cap, spec())["max_tokens"], 4096, "an absent cap becomes the clamp")
        self.assertEqual(shape({**no_cap, "max_completion_tokens": 99_999}, spec())["max_completion_tokens"], 4096)
        self.assertEqual(shape(BODY, spec(max_tokens=512))["max_tokens"], 512)
        for bad in ("big", 1.5, True, -1, 0, None):
            with self.subTest(max_tokens=bad):
                with self.assertRaises(Denied):
                    shape({**BODY, "max_tokens": bad}, spec())

    def test_shaper_sets_max_price_from_pin(self):
        mp = shape(BODY, spec(price_prompt=0.07, price_completion=0.28))["provider"]["max_price"]
        self.assertAlmostEqual(mp["prompt"], 0.07 * 1.10)
        self.assertAlmostEqual(mp["completion"], 0.28 * 1.10)
        self.assertEqual(set(mp), {"prompt", "completion", "request", "image"})

    def test_shaper_injects_session_id_per_run(self):
        a, b = shape(BODY, spec(session_id="mb-run-A")), shape(BODY, spec(session_id="mb-run-B"))
        self.assertEqual((a["session_id"], b["session_id"]), ("mb-run-A", "mb-run-B"))
        self.assertEqual(shape({**BODY, "session_id": "agent-chose"}, spec())["session_id"], "mb-run-1")

    def test_free_cell_forces_max_price_zero(self):
        s = spec(model="stub/model:free", price_prompt=None, price_completion=None)
        out = shape({**BODY, "model": "stub/model:free"}, s)
        self.assertEqual(out["provider"]["max_price"], {"prompt": 0, "completion": 0, "request": 0, "image": 0})
        s2 = spec(model="stub/model:free", price_prompt=5.0, price_completion=5.0)
        self.assertEqual(shape(BODY, s2)["provider"]["max_price"], {"prompt": 0, "completion": 0, "request": 0, "image": 0}, "a price in the matrix never lifts a free cell's cap")

    def test_a_paid_shape_needs_both_prices(self):
        with self.assertRaises(ValueError):
            spec(price_prompt=None)

    # P2
    def test_company_lane_forces_zdr_and_deny(self):
        hostile = {**BODY, "provider": {"zdr": False, "data_collection": "allow", "allow_fallbacks": True, "order": ["evil/x"],
                                        "only": ["evil/x"], "max_price": {"prompt": 1000}, "sort": "price"}}
        out = shape(hostile, spec(lane=Lane.COMPANY))
        p = out["provider"]
        self.assertIs(p["zdr"], True)
        self.assertEqual(p["data_collection"], "deny")
        self.assertIs(p["allow_fallbacks"], False)
        self.assertEqual(p["only"], ["siliconflow/fp8"])
        self.assertNotIn("order", p)
        self.assertNotIn("sort", p)
        self.assertLess(p["max_price"]["prompt"], 1)

    def test_the_agents_provider_block_is_replaced_not_merged_on_the_public_lane_too(self):
        out = shape({**BODY, "provider": {"order": ["evil/x"], "allow_fallbacks": True, "ignore": ["good/y"]}}, spec())
        self.assertEqual(set(out["provider"]), {"only", "allow_fallbacks", "quantizations", "max_price"})
        self.assertNotIn("zdr", out["provider"], "the public lane asks for nothing it was not given")

    def test_shape_is_pure(self):
        b = copy.deepcopy(BODY)
        s = spec()
        first = shape(b, s)
        self.assertEqual(b, BODY, "the input is not modified")
        self.assertEqual(shape(b, s), first)
        first["provider"]["only"].append("x")
        self.assertEqual(shape(b, s)["provider"]["only"], ["siliconflow/fp8"], "the output shares nothing with an earlier output")

    def test_a_body_that_is_not_an_object_is_denied(self):
        for bad in ([], "x", 3, None):
            with self.assertRaises(Denied):
                shape(bad, spec())

    def test_shape_round_trips_through_json_for_the_bridge(self):
        s = spec(seed=42, lane=Lane.COMPANY)
        self.assertEqual(Shape.from_json(s.to_json()), s)
        with self.assertRaises(ValueError):
            Shape.from_json('{"model": "x"}')
        with self.assertRaises(ValueError):
            Shape.from_json(spec().to_json().replace('"public"', '"private"'))


class ShapedBridge(unittest.TestCase):
    """The host half applies the shaper: what reaches upstream is the shaped body."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="mb-shape-"))
        cls.addClassCleanup(shutil.rmtree, cls.tmp, True)
        cls.fake = FakeOpenRouter(cls.tmp, sse_delay=0.3)
        cls.addClassCleanup(cls.fake.stop)
        cls.keyfile, cls.key = make_key(cls.tmp)
        env = mock.patch.dict(os.environ, {KEY_ENV: str(cls.keyfile)})
        env.start()
        cls.addClassCleanup(env.stop)
        cls.shapefile = cls.tmp / "shape.json"
        cls.shapefile.write_text(spec(seed=None).to_json())
        cls.log = cls.tmp / "bridge.jsonl"
        cm = Sandbox().bridge(cls.tmp / "br", None, "openrouter", cls.log, upstream=cls.fake.upstream, key_env=KEY_ENV,
                              insecure_upstream=True, shape=cls.shapefile, max_body_bytes=4096, **spend_args(cls.tmp))
        cls.sock = cm.__enter__()
        cls.addClassCleanup(cm.__exit__, None, None, None)

    def setUp(self):
        self.fake.clear()

    def post(self, path, body, extra=()):
        raw = body if isinstance(body, bytes) else json.dumps(body).encode()
        return exchange(self.sock, req("POST", path, raw, ["Content-Type: application/json", *extra]))

    def test_the_upstream_body_is_the_shaped_one_for_both_routes(self):
        for path, upstream_path in (("/v1/chat/completions", "/api/v1/chat/completions"), ("/v1/messages?beta=true", "/api/v1/messages?beta=true")):
            self.fake.clear()
            status, _, _, _ = self.post(path, {**BODY, "stream": False, "provider": {"order": ["evil/x"]}})
            self.assertEqual(status, 200)
            (r,) = self.fake.received()
            self.assertEqual(r["path"], upstream_path)
            sent = json.loads(r["body"])
            self.assertEqual(sent["provider"]["only"], ["siliconflow/fp8"])
            self.assertEqual(sent["max_tokens"], 4096)
            self.assertEqual(sent["session_id"], "mb-run-1")
            self.assertEqual(sent["messages"], BODY["messages"])
            self.assertEqual(int(r["headers"]["content-length"]), len(r["body"].encode()), "Content-Length is the new body's")

    def test_a_chunked_agent_body_is_shaped_too(self):
        raw = json.dumps({**BODY, "stream": False}).encode()
        chunks = b"".join(f"{len(p):x}\r\n".encode() + p + b"\r\n" for p in (raw[:30], raw[30:])) + b"0\r\n\r\n"
        payload = b"POST /v1/chat/completions HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n" + chunks
        self.assertEqual(exchange(self.sock, payload)[0], 200)
        (r,) = self.fake.received()
        self.assertEqual(json.loads(r["body"])["provider"]["only"], ["siliconflow/fp8"])
        self.assertNotIn("transfer-encoding", r["headers"])

    def test_a_denied_body_is_403_and_never_reaches_upstream(self):
        for bad in ({**BODY, "plugins": [{"id": "web"}]}, {**BODY, "model": "stub/model:online"}, {**BODY, "models": ["a/b"]}):
            status, _, body, _ = self.post("/v1/chat/completions", bad)
            self.assertEqual(status, 403)
        self.assertEqual(self.fake.received(), [])
        rows = [json.loads(l) for l in self.log.read_text().splitlines()]
        self.assertIn("plugins", rows[-3]["reason"])

    # T14
    def test_or_shaper_rejects_oversized_or_invalid_body(self):
        self.assertEqual(self.post("/v1/chat/completions", b"{not json")[0], 400)
        self.assertEqual(self.post("/v1/chat/completions", b"[1, 2]")[0], 403)
        big = {**BODY, "messages": [{"role": "user", "content": "x" * 5000}]}
        self.assertEqual(self.post("/v1/chat/completions", big)[0], 413)
        chunked_big = json.dumps(big).encode()
        payload = b"POST /v1/chat/completions HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n" + \
            b"".join(f"{len(chunked_big[i:i + 1000]):x}\r\n".encode() + chunked_big[i:i + 1000] + b"\r\n" for i in range(0, len(chunked_big), 1000)) + b"0\r\n\r\n"
        self.assertEqual(exchange(self.sock, payload)[0], 413)
        self.assertEqual(self.fake.received(), [])

    # T15
    def test_or_bridge_streams_sse_unbuffered(self):
        status, _, body, times = self.post("/v1/chat/completions", {**BODY, "stream": True})
        self.assertEqual(status, 200)
        ts = [t for t, c in times if b"data:" in c]
        self.assertGreaterEqual(len(ts), 3, times)
        self.assertGreater(ts[-1] - ts[0], 0.5, f"the response was buffered: {ts}")
        self.assertLess(ts[0], 0.6)

    def test_a_get_is_not_shaped_and_a_shape_file_is_required_by_the_host(self):
        self.assertEqual(exchange(self.sock, req("GET", "/v1/models"))[0], 200)
        import subprocess, sys
        from model_bench import bridge
        p = subprocess.run([sys.executable, str(Path(bridge.__file__)), "host", "--sock", str(self.tmp / "s2"), "--kind", "openrouter",
                            "--upstream", "https://openrouter.ai/api", "--key-env", KEY_ENV],
                           capture_output=True, text=True, env={"PATH": os.environ["PATH"], KEY_ENV: str(self.keyfile)}, timeout=20)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("--shape", p.stderr)
        p = subprocess.run([sys.executable, str(Path(bridge.__file__)), "host", "--sock", str(self.tmp / "s3"), "--kind", "openrouter",
                            "--upstream", "https://openrouter.ai/api", "--key-env", KEY_ENV, "--shape", str(self.tmp / "missing.json"), *spend_argv(self.tmp)],
                           capture_output=True, text=True, env={"PATH": os.environ["PATH"], KEY_ENV: str(self.keyfile)}, timeout=20)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("shape", p.stderr)
        self.assertFalse((self.tmp / "s2").exists() or (self.tmp / "s3").exists())


if __name__ == "__main__":
    unittest.main()
