"""bridge.py host --capture-bodies DIR: one file per forwarded request body, for local runtime kinds only.

The bodies are what the C0 context-ownership check and the P1-P3 pre-checks read. A remote kind never captures:
a captured body would hold the prompts of a run that leaves the machine, and the capture dir is a second copy.
"""
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from model_bench import bridge
from model_bench.sandbox import Sandbox
from tests.test_bridge import CHAT, Stub, exchange, req

BRIDGE = Path(bridge.__file__)


class CaptureBodies(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="mb-capture-"))
        cls.addClassCleanup(shutil.rmtree, cls.tmp, True)
        cls.stub = Stub(cls.tmp, sse_delay=0.01)
        cls.addClassCleanup(cls.stub.stop)
        cls.dir = cls.tmp / "bodies"
        cls.log = cls.tmp / "bridge.jsonl"
        cm = Sandbox().bridge(cls.tmp / "br", cls.stub.port, "llama-server", cls.log, capture_dir=cls.dir)
        cls.sock = cm.__enter__()
        cls.addClassCleanup(cm.__exit__, None, None, None)

    def setUp(self):
        for f in self.dir.glob("*"):
            f.unlink()

    def files(self):
        return sorted(self.dir.iterdir())

    def test_capture_bodies_one_file_per_request(self):
        a, b = CHAT, json.dumps({"model": "abc", "messages": [{"role": "user", "content": "second"}]}).encode()
        self.assertEqual(exchange(self.sock, req("POST", "/v1/chat/completions", a))[0], 200)
        self.assertEqual(exchange(self.sock, req("POST", "/v1/messages?beta=true", b))[0], 200)
        got = [f.read_bytes() for f in self.files()]
        self.assertEqual(got, [a, b], "one file per request, byte-identical, in request order")
        self.assertEqual(len({f.name for f in self.files()}), 2)

    def test_a_chunked_body_is_captured_decoded(self):
        chunks = b"".join(f"{len(p):x}\r\n".encode() + p + b"\r\n" for p in (CHAT[:20], CHAT[20:])) + b"0\r\n\r\n"
        payload = b"POST /v1/chat/completions HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n" + chunks
        self.assertEqual(exchange(self.sock, payload)[0], 200)
        self.assertEqual([f.read_bytes() for f in self.files()], [CHAT])

    def test_denied_and_bodyless_requests_are_not_captured(self):
        exchange(self.sock, req("GET", "/v1/models"))
        exchange(self.sock, req("DELETE", "/api/delete", b'{"model":"m"}'))
        exchange(self.sock, req("POST", "/v1/whatever", b"{}"))
        self.assertEqual(self.files(), [])

    def test_the_capture_dir_and_its_files_are_private_and_the_log_names_the_file(self):
        exchange(self.sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertEqual(stat.S_IMODE(self.dir.stat().st_mode), 0o700)
        (f,) = self.files()
        self.assertEqual(stat.S_IMODE(f.stat().st_mode), 0o600)
        rows = [json.loads(l) for l in self.log.read_text().splitlines()]
        self.assertEqual(rows[-1]["captured"], f.name)
        self.assertNotIn("hi", json.dumps(rows), "the log still never holds a body")


class CaptureRefusal(unittest.TestCase):
    def host(self, *args):
        tmp = Path(tempfile.mkdtemp(prefix="mb-capture-refuse-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        p = subprocess.run([sys.executable, str(BRIDGE), "host", "--sock", str(tmp / "s"), *args],
                           capture_output=True, text=True, timeout=20, stdin=subprocess.DEVNULL)
        return p, tmp

    def test_capture_refused_for_openrouter_kind(self):
        p, tmp = self.host("--kind", "openrouter", "--capture-bodies", str(Path(tempfile.gettempdir()) / "mb-never"))
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("--capture-bodies", p.stderr)
        self.assertIn("openrouter", p.stderr)
        self.assertFalse((tmp / "s").exists(), "the host must refuse before it listens")
        self.assertFalse((Path(tempfile.gettempdir()) / "mb-never").exists(), "and before it creates the dir")

    def test_the_capture_flag_needs_a_local_kind_to_be_accepted(self):
        self.assertEqual({"ollama", "llama-server"}, set(bridge.ALLOW) - set(bridge.REMOTE_KINDS))
        self.assertIn("openrouter", bridge.REMOTE_KINDS)


if __name__ == "__main__":
    unittest.main()
