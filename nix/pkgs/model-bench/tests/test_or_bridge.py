"""OpenRouter host mode of the bridge (T1-T9): path map, Bearer injection from a key FILE, the denied routes.

Upstream is tests/fake_openrouter.py on 127.0.0.1 and the key is a throwaway file in a temp dir: no network, no real key.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from model_bench import bridge
from model_bench.sandbox import Sandbox
from tests.or_helpers import KEY_ENV, FakeOpenRouter, make_key, spend_args, spend_argv, write_shape
from tests.test_bridge import CHAT, exchange, req

BRIDGE = Path(bridge.__file__)


class OrHost(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="mb-or-"))
        cls.addClassCleanup(shutil.rmtree, cls.tmp, True)
        cls.fake = FakeOpenRouter(cls.tmp)
        cls.addClassCleanup(cls.fake.stop)
        cls.keyfile, cls.key = make_key(cls.tmp)
        env = mock.patch.dict(os.environ, {KEY_ENV: str(cls.keyfile)})
        env.start()
        cls.addClassCleanup(env.stop)
        cls.log = cls.tmp / "bridge.jsonl"
        cm = Sandbox().bridge(cls.tmp / "br", None, "openrouter", cls.log, upstream=cls.fake.upstream, key_env=KEY_ENV, insecure_upstream=True,
                              shape=write_shape(cls.tmp), **spend_args(cls.tmp))
        cls.sock = cm.__enter__()
        cls.addClassCleanup(cm.__exit__, None, None, None)

    def setUp(self):
        self.fake.clear()

    def upstream_paths(self):
        return [(r["method"], r["path"]) for r in self.fake.received()]

    # T1
    def test_or_bridge_maps_v1_messages_to_api_v1_messages(self):
        status, _, body, _ = exchange(self.sock, req("POST", "/v1/messages?beta=true", CHAT))
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["type"], "message")
        self.assertEqual(self.upstream_paths(), [("POST", "/api/v1/messages?beta=true")])

    # T2
    def test_or_bridge_maps_chat_completions_and_models(self):
        self.assertEqual(exchange(self.sock, req("POST", "/v1/chat/completions", CHAT))[0], 200)
        self.assertEqual(exchange(self.sock, req("GET", "/v1/models"))[0], 200)
        self.assertEqual(self.upstream_paths(), [("POST", "/api/v1/chat/completions"), ("GET", "/api/v1/models")])

    # T3
    def test_or_bridge_injects_bearer_from_key_file(self):
        exchange(self.sock, req("POST", "/v1/chat/completions", CHAT))
        (r,) = self.fake.received()
        self.assertEqual(r["headers"]["authorization"], f"Bearer {self.key}")

    # T4
    def test_or_bridge_strips_client_credentials(self):
        extra = ["Authorization: Bearer client-secret-1", "x-api-key: client-secret-2", "Cookie: sid=client-secret-3",
                 "Proxy-Authorization: Basic client-secret-4", "OpenRouter-Whatever: client-secret-5", "HTTP-Referer: http://my.host.example",
                 "anthropic-version: 2023-06-01", "Content-Type: application/json"]
        exchange(self.sock, req("POST", "/v1/messages", CHAT, extra))
        (r,) = self.fake.received()
        self.assertNotIn("client-secret", json.dumps(r["headers"]))
        for h in ("x-api-key", "cookie", "proxy-authorization", "openrouter-whatever", "http-referer"):
            self.assertNotIn(h, r["headers"])
        self.assertEqual(r["headers"]["authorization"], f"Bearer {self.key}")
        self.assertEqual(r["headers"]["anthropic-version"], "2023-06-01", "protocol headers pass")
        self.assertEqual(r["headers"]["content-type"], "application/json")
        self.assertEqual(r["headers"]["host"], f"127.0.0.1:{self.fake.port}", "Host names the upstream, not the client's")
        self.assertEqual(json.loads(r["body"])["messages"], json.loads(CHAT)["messages"], "the body is shaped (see test_or_shaper), the conversation is untouched")

    # T5
    def test_or_bridge_never_writes_the_key_anywhere(self):
        exchange(self.sock, req("POST", "/v1/chat/completions", CHAT))
        exchange(self.sock, req("GET", "/api/v1/key"))
        for p in self.tmp.rglob("*"):
            if p.is_file() and p != self.keyfile and not p.name.startswith("or-requests-"):
                self.assertNotIn(self.key.encode(), p.read_bytes(), p)

    # T8
    def test_or_bridge_denies_key_and_credits_routes(self):
        for m, p in (("GET", "/api/v1/key"), ("GET", "/api/v1/credits"), ("POST", "/api/v1/keys"), ("GET", "/api/v1/keys"),
                     ("GET", "/api/v1/generation?id=gen-1"), ("GET", "/v1/key"), ("GET", "/v1/credits"), ("GET", "/v1/generation"),
                     ("POST", "/v1/keys"), ("POST", "/api/v1/chat/completions"), ("POST", "/v1/messages/count_tokens")):
            with self.subTest(route=f"{m} {p}"):
                self.assertEqual(exchange(self.sock, req(m, p, b"{}" if m == "POST" else b""))[0], 403)
        self.assertEqual(self.fake.received(), [], "a denied route never reaches upstream")
        rows = [json.loads(l) for l in self.log.read_text().splitlines()]
        self.assertTrue(all(r["verdict"] == "deny" for r in rows[-11:]))
        self.assertTrue(any(r["path"] == "/api/v1/key" for r in rows))


class OrHostRefusals(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mb-or-refuse-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.sock = self.tmp / "s"

    def host(self, env=None, upstream="https://openrouter.ai/api", extra=()):
        e = {"PATH": os.environ["PATH"], **(env or {})}
        p = subprocess.run([sys.executable, str(BRIDGE), "host", "--sock", str(self.sock), "--kind", "openrouter", "--upstream", upstream,
                            "--key-env", KEY_ENV, "--shape", str(write_shape(self.tmp)), *spend_argv(self.tmp), *extra], capture_output=True, text=True, timeout=20, stdin=subprocess.DEVNULL, env=e)
        return p

    def assert_refused(self, p, *words):
        self.assertNotEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertFalse(self.sock.exists(), "the host must refuse before it listens")
        for w in words:
            self.assertIn(w, p.stderr)

    # T6
    def test_or_bridge_refuses_world_readable_key_file(self):
        kf, key = make_key(self.tmp, mode=0o644)
        p = self.host({KEY_ENV: str(kf)})
        self.assert_refused(p, "0644", "0600")
        self.assertNotIn(key, p.stdout + p.stderr)
        kf2, _ = make_key(self.tmp, "g.key", mode=0o640)
        self.assert_refused(self.host({KEY_ENV: str(kf2)}), "0640")

    # T7
    def test_or_bridge_refuses_missing_key_env(self):
        self.assert_refused(self.host({}), KEY_ENV)

    def test_or_bridge_refuses_a_missing_or_empty_or_ambiguous_key_file(self):
        self.assert_refused(self.host({KEY_ENV: str(self.tmp / "nope")}), "cannot read")
        empty, _ = make_key(self.tmp, "e.key", text="\n")
        self.assert_refused(self.host({KEY_ENV: str(empty)}), "empty")
        two, key = make_key(self.tmp, "t.key", text="a\nb\n")
        p = self.host({KEY_ENV: str(two)})
        self.assert_refused(p, "one line")

    def test_an_env_file_line_NAME_equals_value_is_accepted_and_the_value_is_the_key(self):
        from model_bench import bridge as b
        p, _ = make_key(self.tmp, "x.env", text='export OPENROUTER_API_KEY="sk-or-v1-abc123"\n')
        self.assertEqual(b.load_key_file(str(p)), "sk-or-v1-abc123")
        p2, _ = make_key(self.tmp, "y.env", text="# note\nOPENROUTER_API_KEY=sk-or-v1-zzz\n")
        self.assertEqual(b.load_key_file(str(p2)), "sk-or-v1-zzz")

    # T9
    def test_or_bridge_refuses_plain_http_upstream_without_flag(self):
        kf, _ = make_key(self.tmp)
        self.assert_refused(self.host({KEY_ENV: str(kf)}, upstream="http://127.0.0.1:9/api"), "https", "--insecure-upstream")

    def test_insecure_upstream_is_for_loopback_only(self):
        kf, _ = make_key(self.tmp)
        self.assert_refused(self.host({KEY_ENV: str(kf)}, upstream="http://example.org/api", extra=["--insecure-upstream"]), "loopback")

    def test_the_upstream_must_have_a_host_and_no_query(self):
        kf, _ = make_key(self.tmp)
        for bad in ("https:///api", "https://openrouter.ai/api?x=1", "openrouter.ai/api"):
            with self.subTest(upstream=bad):
                self.assert_refused(self.host({KEY_ENV: str(kf)}, upstream=bad), "upstream")

    def test_openrouter_host_needs_an_upstream_and_never_a_target(self):
        kf, _ = make_key(self.tmp)
        p = subprocess.run([sys.executable, str(BRIDGE), "host", "--sock", str(self.sock), "--kind", "openrouter", "--key-env", KEY_ENV,
                            "--shape", str(write_shape(self.tmp)), *spend_argv(self.tmp)],
                           capture_output=True, text=True, timeout=20, env={"PATH": os.environ["PATH"], KEY_ENV: str(kf)})
        self.assert_refused(p, "--upstream")
        p = self.host({KEY_ENV: str(kf)}, extra=["--target", "9"])
        self.assert_refused(p, "--target")


if __name__ == "__main__":
    unittest.main()
