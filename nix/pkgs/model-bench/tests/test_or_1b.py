"""Stage 1b tooling: the three arms of the cache-prefix experiment (IDEAS #1), the opt-in response cache (IDEAS #6), and the body
generator that feeds them. Every test runs against tests/fake_openrouter.py: no network, no real key.
"""
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from model_bench import cli, shaper, synth
from model_bench.matrix import Lane
from model_bench.sandbox import Sandbox
from tests.or_helpers import KEY_ENV, FakeOpenRouter, NoLocalReadings, RemoteBenchCase, make_key, or_matrix_text, spend_args, write_shape
from tests.test_bridge import exchange, req

CHAT = json.dumps({"model": "m", "messages": [{"role": "user", "content": "hi"}], "max_tokens": 50}).encode()


class ShaperSession(unittest.TestCase):
    def spec(self, **kw):
        return shaper.Shape(model="stub/model", pin="siliconflow/fp8", lane=Lane.PUBLIC, quantization="fp8", price_prompt=0.07,
                            price_completion=0.28, temperature=0.0, seed=None, session_id="mb-run-1", **kw)

    def test_session_id_is_sent_by_default(self):
        self.assertEqual(shaper.shape(json.loads(CHAT), self.spec())["session_id"], "mb-run-1")

    def test_a_shape_without_a_session_sends_none_and_drops_the_agents_own(self):
        out = shaper.shape({**json.loads(CHAT), "session_id": "agent-picked"}, self.spec(send_session_id=False))
        self.assertNotIn("session_id", out)

    def test_the_new_switches_default_off_and_survive_the_shape_file(self):
        s = self.spec()
        self.assertEqual((s.send_session_id, s.response_cache), (True, False))
        t = shaper.Shape.from_json(self.spec(send_session_id=False, response_cache=True).to_json())
        self.assertEqual((t.send_session_id, t.response_cache), (False, True))


class HostCacheHeader(unittest.TestCase):
    """The host adds X-OpenRouter-Cache only when the shape says so; a client's own openrouter header never passes."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mb-1b-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.fake = FakeOpenRouter(self.tmp)
        self.addCleanup(self.fake.stop)
        keyfile, self.key = make_key(self.tmp)
        p = mock.patch.dict(os.environ, {KEY_ENV: str(keyfile)})
        p.start()
        self.addCleanup(p.stop)

    def host(self, **shape_kw):
        cm = Sandbox().bridge(self.tmp / "br", None, "openrouter", self.tmp / "bridge.jsonl", upstream=self.fake.upstream, key_env=KEY_ENV,
                              insecure_upstream=True, shape=write_shape(self.tmp, **shape_kw), **spend_args(self.tmp))
        sock = cm.__enter__()
        self.addCleanup(cm.__exit__, None, None, None)
        return sock

    def usage(self):
        return [json.loads(l) for l in (self.tmp / "usage.jsonl").read_text().splitlines()]

    def test_default_sends_no_cache_header_even_if_the_client_asks(self):
        sock = self.host()
        exchange(sock, req("POST", "/v1/chat/completions", CHAT, ["X-OpenRouter-Cache: true"]))
        (r,) = self.fake.received()
        self.assertNotIn("x-openrouter-cache", r["headers"])
        self.assertNotIn("cache_status", self.usage()[0])

    def test_opt_in_sends_the_header_and_the_usage_line_records_the_status(self):
        sock = self.host(response_cache=True)
        for _ in range(2):
            self.assertEqual(exchange(sock, req("POST", "/v1/chat/completions", CHAT))[0], 200)
        self.assertEqual([r["headers"].get("x-openrouter-cache") for r in self.fake.received()], ["true", "true"])
        first, second = self.usage()
        self.assertEqual((first["cache_status"], second["cache_status"]), ("MISS", "HIT"))
        self.assertEqual(second["cost"], 0, "a hit is billed nothing")

    def test_a_response_cache_header_that_is_not_a_plain_word_is_not_recorded_verbatim(self):
        from model_bench import bridge
        self.assertEqual(bridge.clean_cache_status("HIT"), "HIT")
        self.assertEqual(bridge.clean_cache_status("miss"), "MISS")
        self.assertEqual(bridge.clean_cache_status("sk-or-v1-abc\r\nx"), "other")
        self.assertIsNone(bridge.clean_cache_status(None))


class Synth(unittest.TestCase):
    def test_bodies_grow_by_whole_turns_and_share_one_prefix(self):
        bodies = [json.loads(b) for b in synth.build("fix the bug in lib.py", turns=5, prefix_tokens=2000, seed="a")]
        self.assertEqual(len(bodies), 5)
        for prev, nxt in zip(bodies, bodies[1:]):
            self.assertEqual(nxt["messages"][:len(prev["messages"])], prev["messages"], "turn n+1 begins with all of turn n")
            self.assertGreater(len(nxt["messages"]), len(prev["messages"]))
        self.assertEqual(bodies[0]["messages"][0]["role"], "system")
        self.assertIn("fix the bug in lib.py", json.dumps(bodies[0]["messages"]))
        self.assertTrue(all(b["tools"] and b["max_tokens"] <= 256 for b in bodies), "tools present, output kept tiny")

    def test_the_prefix_is_about_the_asked_size_and_the_seed_changes_it(self):
        a = synth.build("t", turns=1, prefix_tokens=3000, seed="a")[0]
        b = synth.build("t", turns=1, prefix_tokens=3000, seed="b")[0]
        self.assertGreaterEqual(len(a), 3000 * 4)
        self.assertLess(len(a), 3000 * 4 * 1.3)
        self.assertNotEqual(a, b, "arms use different seeds so one arm never warms another's cache")
        self.assertEqual(a, synth.build("t", turns=1, prefix_tokens=3000, seed="a")[0], "deterministic")

    def test_cli_writes_numbered_bodies_and_marks_the_capture_public(self):
        tmp = Path(tempfile.mkdtemp(prefix="mb-1b-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        out = tmp / "cap"
        lines = []
        rc = cli.main(["synth-bodies", "--out", str(out), "--turns", "4", "--prefix-tokens", "1500", "--seed", "x", "--spec", "do a thing"],
                      probe=NoLocalReadings(), out=lines.append)
        self.assertEqual(rc, 0, lines)
        self.assertEqual(sorted(p.name for p in out.glob("*.body")), [f"{i:06d}.body" for i in range(1, 5)])
        from model_bench.bridge import capture_source
        self.assertEqual(capture_source(out), "public")

    def test_cli_takes_the_spec_from_a_public_task_and_refuses_a_private_one(self):
        from tests.helpers import make_repo, make_task
        tmp = Path(tempfile.mkdtemp(prefix="mb-1b-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        repo, base, ref = make_repo(tmp)
        make_task(tmp, repo, base, ref)
        priv = tmp / "priv"
        shutil.copytree(tmp / "tasks" / "demo-add", priv / "demo-priv")
        (priv / "demo-priv" / "task.toml").write_text((priv / "demo-priv" / "task.toml").read_text().replace('"demo-add"', '"demo-priv"'))
        env = {"MODEL_BENCH_STATE": str(tmp / "s"), "MODEL_BENCH_PUBLIC_TASKS": str(tmp / "tasks"), "MODEL_BENCH_PRIVATE_TASKS": str(priv)}
        with mock.patch.dict(os.environ, env):
            lines = []
            self.assertEqual(cli.main(["synth-bodies", "--out", str(tmp / "o1"), "--task", "demo-add", "--turns", "2", "--prefix-tokens", "500"],
                                      probe=NoLocalReadings(), out=lines.append), 0, lines)
            self.assertIn("Fix lib.add", (next((tmp / "o1").glob("000001.body"))).read_text())
            lines.clear()
            self.assertEqual(cli.main(["synth-bodies", "--out", str(tmp / "o2"), "--task", "demo-priv", "--turns", "2"],
                                      probe=NoLocalReadings(), out=lines.append), 2, lines)
            self.assertFalse((tmp / "o2").exists(), "a private task writes nothing")


class ReplayArms(RemoteBenchCase):
    def setUp(self):
        super().setUp()
        self.bodies = self.tmp / "bodies"
        self.bodies.mkdir()
        for i, b in enumerate(synth.build("fix it", turns=3, prefix_tokens=400, seed="s"), 1):
            (self.bodies / f"{i:06d}.body").write_bytes(b)
        (self.bodies / "capture.json").write_text(json.dumps({"source": "public"}))

    def replay(self, fake, *argv):
        mf = self.tmp / "matrix.toml"
        mf.write_text(or_matrix_text(fake.upstream))
        self.out = []
        return cli.main(["replay", "--matrix", str(mf), "--bodies", str(self.bodies), "--max-usd", "0.01",
                         "--ledger-path", str(self.tmp / "state" / "spend.jsonl"), *argv], probe=NoLocalReadings(), out=self.out.append)

    def sent(self, f):
        return [json.loads(r["body"]) for r in f.received() if r["method"] == "POST"]

    def test_default_arm_is_todays_behaviour(self):
        f = self.fake()
        self.assertEqual(self.replay(f), 0, self.out)
        posts = [r for r in f.received() if r["method"] == "POST"]
        self.assertEqual(len(posts), 3)
        self.assertEqual({json.loads(r["body"])["session_id"] for r in posts}, {json.loads(posts[0]["body"])["session_id"]}, "one session per run")
        self.assertTrue(all("x-openrouter-cache" not in r["headers"] for r in posts))
        bodies = self.sent(f)
        self.assertEqual(bodies[0]["messages"][0], json.loads((self.bodies / "000001.body").read_bytes())["messages"][0], "system prompt untouched")

    def test_session_id_none_arm_sends_no_session_id(self):
        f = self.fake()
        self.assertEqual(self.replay(f, "--session-id", "none"), 0, self.out)
        self.assertTrue(all("session_id" not in b for b in self.sent(f)))

    def test_bust_cache_arm_puts_a_fresh_nonce_first_in_every_system_prompt(self):
        f = self.fake()
        self.assertEqual(self.replay(f, "--bust-cache"), 0, self.out)
        sys_texts = [b["messages"][0]["content"] for b in self.sent(f)]
        orig = json.loads((self.bodies / "000001.body").read_bytes())["messages"][0]["content"]
        self.assertEqual(len(set(sys_texts)), 3, "a different nonce per request")
        for t in sys_texts:
            self.assertTrue(t.startswith("[nonce "), t[:30])
            self.assertTrue(t.endswith(orig), "the rest of the system prompt is untouched")
        self.assertTrue(all("session_id" in b for b in self.sent(f)), "the nonce arm keeps the session id: only the prefix changes")

    def test_bust_cache_handles_the_messages_route_system_field(self):
        from model_bench.replay import bust
        a = json.loads(bust(json.dumps({"system": "base", "messages": []}).encode(), "messages", "n1"))
        self.assertEqual(a["system"], "[nonce n1]\nbase")
        b = json.loads(bust(json.dumps({"system": [{"type": "text", "text": "base"}], "messages": []}).encode(), "messages", "n1"))
        self.assertEqual(b["system"][0]["text"], "[nonce n1]\nbase")
        c = json.loads(bust(json.dumps({"messages": [{"role": "user", "content": "u"}]}).encode(), "chat", "n1"))
        self.assertEqual(c["messages"][0], {"role": "system", "content": "[nonce n1]"})

    def test_response_cache_opt_in_with_repeat_gives_a_hit_on_the_second_send(self):
        f = self.fake()
        self.assertEqual(self.replay(f, "--response-cache", "--limit", "1", "--repeat", "2"), 0, self.out)
        posts = [r for r in f.received() if r["method"] == "POST"]
        self.assertEqual(len(posts), 2)
        self.assertEqual([r["headers"]["x-openrouter-cache"] for r in posts], ["true", "true"])
        self.assertEqual(posts[0]["body"], posts[1]["body"], "identical requests")
        self.assertTrue(any("cache HIT 1 of 2" in l for l in self.out), self.out)
        lines = [json.loads(l) for l in next((self.tmp / "state").glob("runs/*replay*/usage.jsonl")).read_text().splitlines()]
        self.assertEqual([l["cache_status"] for l in lines], ["MISS", "HIT"])

    def test_summary_reports_the_cached_share_of_the_prompt(self):
        f = self.fake()
        self.assertEqual(self.replay(f), 0, self.out)
        self.assertTrue(any("cached/prompt 0.60" in l for l in self.out), self.out)    # the stub reports 3 cached of 5 prompt tokens per request

    def test_the_request_cap_counts_repeats(self):
        f = self.fake()
        self.assertEqual(self.replay(f, "--repeat", "2"), 0, self.out)
        self.assertEqual(len([r for r in f.received() if r["method"] == "POST"]), 6)
        budgets = list((self.tmp / "state").glob("runs/*replay*/budget.json"))
        self.assertEqual(json.loads(budgets[0].read_text())["max_requests"], 6)


if __name__ == "__main__":
    unittest.main()
