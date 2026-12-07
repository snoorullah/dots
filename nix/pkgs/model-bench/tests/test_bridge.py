"""The model-endpoint bridge: its host half forwards only the requests an agent needs for inference.

The runtime is the request-logging stub (tests/fake_server.py), which records every request it RECEIVES, so "never reached
the stub" is checked on the stub's own log. Two layers: the host half driven directly over its unix socket (every route
and framing case), and a fake agent inside the real bwrap sandbox talking to the real in-sandbox half.
"""
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

from model_bench import bridge, runtime
from model_bench.sandbox import Sandbox
from tests.test_sandbox import BenchCase
from tests import test_e2e as e2e

HERE = Path(__file__).resolve().parent
OBSERVED = HERE / "observed-requests.jsonl"


class Stub:
    def __init__(self, tmp: Path, mode="llama", sse_delay=0.3):
        self.port = runtime.free_port()
        self.reqlog = tmp / "stub-requests.jsonl"
        self.proc = subprocess.Popen([sys.executable, str(HERE / "fake_server.py"), "--mode", mode, "--port", str(self.port),
                                      "--reqlog", str(self.reqlog), "--sse-delay", str(sse_delay)],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1", self.port), timeout=0.2).close()
                break
            except OSError:
                time.sleep(0.05)
        self.reqlog.write_text("")

    def received(self):
        return [(j["method"], j["path"]) for j in map(json.loads, self.reqlog.read_text().splitlines())]

    def stop(self):
        self.proc.kill()
        self.proc.wait()


def exchange(sock_path, payload: bytes, until_close=True, timeline=False):
    """Send raw bytes over the bridge's unix socket; return (status, headers, body, [arrival offsets of each recv])."""
    s = socket.socket(socket.AF_UNIX)
    s.settimeout(20)
    s.connect(str(sock_path))
    s.sendall(payload)
    t0, data, times = time.monotonic(), b"", []
    while True:
        try:
            chunk = s.recv(65536)
        except (socket.timeout, ConnectionResetError):
            break
        if not chunk:
            break
        data += chunk
        times.append((round(time.monotonic() - t0, 2), chunk))
    s.close()
    head, _, body = data.partition(b"\r\n\r\n")
    lines = head.decode("latin-1").split("\r\n")
    status = int(lines[0].split()[1]) if lines and lines[0].startswith("HTTP/") else 0
    return status, lines[1:], body, times


def req(method, path, body=b"", extra=()):
    h = [f"{method} {path} HTTP/1.1", "Host: 127.0.0.1", *extra]
    if body or method in ("POST", "PUT"):
        h.append(f"Content-Length: {len(body)}")
    return ("\r\n".join(h) + "\r\n\r\n").encode() + body


CHAT = json.dumps({"model": "abc", "messages": [{"role": "user", "content": "hi"}]}).encode()


class HostHalf(unittest.TestCase):
    kind = "llama-server"

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="mb-bridge-"))
        cls.addClassCleanup(shutil.rmtree, cls.tmp, True)
        cls.stub = Stub(cls.tmp)
        cls.addClassCleanup(cls.stub.stop)
        cls.log = cls.tmp / "bridge.jsonl"
        cm = Sandbox().bridge(cls.tmp / "br", cls.stub.port, cls.kind, cls.log)
        cls.sock = cm.__enter__()
        cls.addClassCleanup(cm.__exit__, None, None, None)

    def setUp(self):
        self.stub.reqlog.write_text("")

    def reached(self, method, path):
        return (method, path) in self.stub.received()

    # ---- what an agent needs reaches the runtime
    def test_chat_completions_reaches_the_stub(self):
        status, _, body, _ = exchange(self.sock, req("POST", "/v1/chat/completions", CHAT, ["Content-Type: application/json"]))
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["model"], "abc")
        self.assertTrue(self.reached("POST", "/v1/chat/completions"))

    def test_anthropic_messages_reaches_the_stub_with_its_query_string(self):
        status, _, body, _ = exchange(self.sock, req("POST", "/v1/messages?beta=true", CHAT))
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["type"], "message")
        self.assertIn(("POST", "/v1/messages?beta=true"), self.stub.received())

    def test_count_tokens_reaches_the_stub(self):
        self.assertEqual(exchange(self.sock, req("POST", "/v1/messages/count_tokens", CHAT))[0], 200)
        self.assertTrue(self.reached("POST", "/v1/messages/count_tokens"))

    def test_models_reaches_the_stub(self):
        status, _, body, _ = exchange(self.sock, req("GET", "/v1/models"))
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["data"][0]["id"], "stub")
        self.assertTrue(self.reached("GET", "/v1/models"))

    def test_a_chunked_request_body_arrives_intact(self):
        chunks = b"".join(f"{len(p):x}\r\n".encode() + p + b"\r\n" for p in (CHAT[:20], CHAT[20:])) + b"0\r\n\r\n"
        payload = b"POST /v1/chat/completions HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n" + chunks
        status, _, body, _ = exchange(self.sock, payload)
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["model"], "abc")

    def test_expect_100_continue_does_not_stall(self):
        t0 = time.monotonic()
        s = socket.socket(socket.AF_UNIX)
        s.connect(str(self.sock))
        s.sendall(b"POST /v1/chat/completions HTTP/1.1\r\nHost: x\r\nExpect: 100-continue\r\nContent-Length: %d\r\n\r\n" % len(CHAT))
        s.settimeout(5)
        self.assertTrue(s.recv(100).startswith(b"HTTP/1.1 100 Continue"))
        s.sendall(CHAT)
        data = b""
        while chunk := s.recv(65536):
            data += chunk
        self.assertIn(b" 200 ", data.split(b"\r\n")[0])
        self.assertLess(time.monotonic() - t0, 4)

    # ---- everything else is refused and never reaches the runtime
    def test_delete_api_delete_is_403_and_never_reaches_the_stub(self):
        status, _, body, _ = exchange(self.sock, req("DELETE", "/api/delete", b'{"model":"m"}'))
        self.assertEqual(status, 403)
        self.assertIn(b"not on the allowlist", body)
        self.assertFalse(self.reached("DELETE", "/api/delete"))
        self.assertEqual(self.stub.received(), [])

    def test_post_api_pull_is_403_and_never_reaches_the_stub(self):
        self.assertEqual(exchange(self.sock, req("POST", "/api/pull", b'{"model":"m"}'))[0], 403)
        self.assertFalse(self.reached("POST", "/api/pull"))
        self.assertEqual(self.stub.received(), [])

    def test_an_unknown_path_is_403_and_never_reaches_the_stub(self):
        self.assertEqual(exchange(self.sock, req("POST", "/v1/whatever", b"{}"))[0], 403)
        self.assertEqual(self.stub.received(), [])

    def test_the_right_path_with_the_wrong_method_is_403(self):
        self.assertEqual(exchange(self.sock, req("GET", "/v1/chat/completions"))[0], 403)
        self.assertEqual(exchange(self.sock, req("DELETE", "/v1/models"))[0], 403)
        self.assertEqual(self.stub.received(), [])

    def test_runtime_admin_and_native_routes_are_403(self):
        for m, p in (("GET", "/metrics"), ("GET", "/props"), ("POST", "/props"), ("GET", "/slots"), ("POST", "/completion"),
                     ("GET", "/api/tags"), ("POST", "/api/generate"), ("POST", "/api/show"), ("POST", "/api/create"),
                     ("POST", "/api/copy"), ("POST", "/api/push"), ("GET", "/api/ps"), ("HEAD", "/api/hello")):
            with self.subTest(route=f"{m} {p}"):
                self.assertEqual(exchange(self.sock, req(m, p, b"{}" if m == "POST" else b""))[0], 403)
        self.assertEqual(self.stub.received(), [])

    def test_path_tricks_are_403_and_never_reach_the_stub(self):
        for p in ("/v1/chat/completions/../../api/delete", "/v1/%63hat/completions", "/v1//chat/completions", "/v1/./models",
                  "/v1/models/", "/v1/chat/completions;x", "/api/delete?/v1/models", "http://127.0.0.1/api/delete", "*"):
            with self.subTest(path=p):
                status = exchange(self.sock, req("DELETE" if "delete" in p else "GET", p))[0]
                self.assertIn(status, (400, 403))
        self.assertEqual(self.stub.received(), [])

    def test_a_second_request_behind_an_allowed_one_never_reaches_the_stub(self):
        first = req("POST", "/v1/chat/completions", CHAT)
        second = req("DELETE", "/api/delete", b"{}")
        status, _, body, _ = exchange(self.sock, first + second)
        self.assertEqual(status, 200)
        self.assertEqual(self.stub.received(), [("POST", "/v1/chat/completions")])

    def test_a_request_smuggled_in_the_body_never_reaches_the_stub_as_a_request(self):
        smuggled = req("DELETE", "/api/delete", b"{}")
        payload = b"POST /v1/chat/completions HTTP/1.1\r\nHost: x\r\nContent-Length: %d\r\n\r\n" % (len(CHAT)) + CHAT + smuggled
        exchange(self.sock, payload)
        self.assertEqual(self.stub.received(), [("POST", "/v1/chat/completions")])

    def test_ambiguous_framing_is_400_and_never_reaches_the_stub(self):
        both = b"POST /v1/chat/completions HTTP/1.1\r\nHost: x\r\nContent-Length: 4\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n"
        self.assertEqual(exchange(self.sock, both)[0], 400)
        twice = b"POST /v1/chat/completions HTTP/1.1\r\nHost: x\r\nContent-Length: 4\r\nContent-Length: 5\r\n\r\nabcd"
        self.assertEqual(exchange(self.sock, twice)[0], 400)
        upgrade = req("GET", "/v1/models", extra=["Upgrade: websocket", "Connection: Upgrade"])
        self.assertEqual(exchange(self.sock, upgrade)[0], 400)
        self.assertEqual(self.stub.received(), [])

    # ---- streaming passes through unbuffered
    def test_a_streamed_response_arrives_in_chunks_not_all_at_the_end(self):
        status, _, body, times = exchange(self.sock, req("POST", "/v1/chat/completions", json.dumps({"model": "m", "stream": True}).encode()))
        self.assertEqual(status, 200)
        self.assertIn(b"data: [DONE]", body)
        data_times = [t for t, c in times if b"data:" in c]
        self.assertGreaterEqual(len(data_times), 4, times)
        self.assertGreater(data_times[-1] - data_times[0], 0.9, f"all chunks arrived together: {data_times}")   # 6 chunks, 0.3 s apart
        self.assertLess(data_times[0], 0.6, f"the first chunk waited for the end of the response: {data_times}")

    def test_a_streamed_anthropic_response_arrives_in_chunks(self):
        status, _, body, times = exchange(self.sock, req("POST", "/v1/messages", json.dumps({"model": "m", "stream": True}).encode()))
        self.assertEqual(status, 200)
        self.assertIn(b"message_stop", body)
        ts = [t for t, c in times if b"content_block_delta" in c]
        self.assertGreater(ts[-1] - ts[0], 0.5, ts)

    # ---- what the bridge logs
    def test_every_decision_is_logged_with_its_verdict(self):
        exchange(self.sock, req("POST", "/v1/chat/completions", CHAT))
        exchange(self.sock, req("DELETE", "/api/delete", b"{}"))
        time.sleep(0.2)
        rows = [json.loads(l) for l in self.log.read_text().splitlines()]
        tail = [(r["method"], r["path"], r["verdict"]) for r in rows[-2:]]
        self.assertEqual(tail, [("POST", "/v1/chat/completions", "allow"), ("DELETE", "/api/delete", "deny")])
        self.assertIn("allowlist", rows[-1]["reason"])
        self.assertNotIn("hi", json.dumps(rows), "request bodies are never logged")


class HostHalfOllama(HostHalf):
    kind = "ollama"


class Allowlist(unittest.TestCase):
    def test_every_request_the_real_agents_made_is_allowed_and_nothing_denied_is_on_the_list(self):
        rows = [json.loads(l) for l in OBSERVED.read_text().splitlines()]
        self.assertEqual({r["agent"] for r in rows}, {"pi", "claude-code"})
        self.assertEqual({r["runtime"] for r in rows}, {"ollama", "llama-server"})
        for r in rows:
            with self.subTest(**r):
                listed = (r["method"], r["path"]) in bridge.ALLOW[r["runtime"]]
                self.assertEqual(listed, r["verdict"] == "allow")

    def test_the_allowlist_holds_inference_routes_only(self):
        for kind, routes in bridge.ALLOW.items():
            for method, path in routes:
                with self.subTest(kind=kind, route=f"{method} {path}"):
                    self.assertTrue(path.startswith("/v1/"), path)
                    self.assertNotRegex(path, r"delete|pull|push|create|copy|admin|slots|props|metrics|lora")


class ThroughTheSandbox(BenchCase):
    """A fake agent inside real bwrap, through the real in-sandbox half and the real host forwarder."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.reqlog = cls.tmp / "stub-requests.jsonl"
        txt = e2e.matrix_text(cls.tmp, cls.model, {"a": ("bridge-calls", "")}, cls.marker)
        txt = txt.replace('"--load-delay", "0.4"]', f'"--load-delay", "0.1", "--reqlog", "{cls.reqlog}", "--sse-delay", "0.3"]')
        cls.rc, cls.recs, cls.lines = cls.run_bench("bridge-calls", text=txt)
        cls.rec = cls.recs[-1]
        cls.probes = {}
        for line in Path(cls.rec["artifacts"]["transcript"]).read_text().splitlines():
            j = json.loads(line)
            if j.get("type") == "probe":
                cls.probes[j["name"]] = j
        cls.received = [(j["method"], j["path"]) for j in map(json.loads, cls.reqlog.read_text().splitlines())]

    def test_allowed_routes_answer(self):
        for name in ("chat", "models", "messages"):
            self.assertEqual(self.probes[name]["detail"], "200", self.probes[name])

    def test_delete_pull_and_an_unknown_path_get_403_inside(self):
        for name in ("delete", "pull", "unknown"):
            self.assertEqual(self.probes[name]["detail"], "403", self.probes[name])

    def test_the_denied_requests_never_reached_the_runtime(self):
        self.assertNotIn(("DELETE", "/api/delete"), self.received)
        self.assertNotIn(("POST", "/api/pull"), self.received)
        self.assertNotIn(("POST", "/v1/whatever"), self.received)
        self.assertIn(("POST", "/v1/chat/completions"), self.received)

    def test_a_stream_arrives_chunk_by_chunk_inside(self):
        d = json.loads(self.probes["stream"]["detail"])
        self.assertEqual(d["status"], 200)
        self.assertGreater(d["offsets"][-1] - d["offsets"][0], 0.9, d)
        self.assertLess(d["offsets"][0], 0.8, d)

    def test_the_run_records_the_bridge_log_and_the_number_of_denials(self):
        log = Path(self.rec["artifacts"]["bridge_log"])
        rows = [json.loads(l) for l in log.read_text().splitlines()]
        self.assertEqual(sorted((r["method"], r["path"]) for r in rows if r["verdict"] == "deny"),
                         [("DELETE", "/api/delete"), ("POST", "/api/pull"), ("POST", "/v1/whatever")])
        self.assertEqual(self.rec["outcome"]["bridge_denied"], 3)


if __name__ == "__main__":
    unittest.main()
