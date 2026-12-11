"""A stub for llama-server (--mode llama) or ollama (--mode ollama): just the endpoints model-bench uses.

The probe reports 100 tok/s in its `timings` and the Prometheus counters imply 250 tok/s, so a test can
tell which source a metric was read from. 127.0.0.1 only.
"""
import argparse
import json
import os
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ap = argparse.ArgumentParser()
ap.add_argument("--mode", choices=["llama", "ollama"], required=True)
ap.add_argument("--port", type=int, required=True)
ap.add_argument("-m", "--model", default="")
ap.add_argument("--marker")
ap.add_argument("--load-delay", type=float, default=0.0)
ap.add_argument("--die", action="store_true")
ap.add_argument("--reqlog", help="append one JSON line per request received: {method, path}, whatever the answer")
ap.add_argument("--vramfile", help="ollama mode: write the VRAM the loaded model holds (MiB) here; the test probe reads it")
ap.add_argument("--vram-mib", type=int, default=9000)
ap.add_argument("--idle-mib", type=int, default=400)
ap.add_argument("--unload-delay", type=float, default=0.0, help="ollama mode: seconds between keep_alive 0 and the model really leaving")
ap.add_argument("--never-unload", action="store_true", help="ollama mode: keep_alive 0 is ignored, the model stays resident")
ap.add_argument("--leak", action="store_true", help="ollama mode: after the first load the VRAM never drops, whatever /api/ps says")
ap.add_argument("--resident", action="append", default=[], help="ollama mode: a model /api/ps already lists when the server starts (another session's)")
ap.add_argument("--sse-delay", type=float, default=0.01, help="seconds between streamed chunks")
args = ap.parse_args()
if args.die:
    sys.exit(5)

READY_AT = time.monotonic() + args.load_delay
LOCK = threading.Lock()
C = {"pt": 0.0, "ps": 0.0, "gt": 0.0, "gs": 0.0}
RESIDENT = set(args.resident)          # ollama mode: names of the models /api/ps lists
LEAKED = [False]


def set_vram():
    if args.vramfile:
        with open(args.vramfile, "w") as f:
            LEAKED[0] = LEAKED[0] or (args.leak and bool(RESIDENT))
            f.write(str(args.vram_mib if RESIDENT or LEAKED[0] else args.idle_mib))


def unload(name):
    with LOCK:
        RESIDENT.discard(name)
        set_vram()


def record(method, path):
    if args.reqlog:
        with LOCK, open(args.reqlog, "a") as f:
            f.write(json.dumps({"method": method, "path": path}) + "\n")


def chat_chunks(model):
    base = {"id": "chatcmpl-stub", "object": "chat.completion.chunk", "created": 0, "model": model}
    return [f"data: {json.dumps({**base, 'choices': [{'index': 0, 'delta': {'role': 'assistant', 'content': w}, 'finish_reason': None}]})}\n"
            for w in ("one ", "two ", "three ", "four ")] + [
        f"data: {json.dumps({**base, 'choices': [{'index': 0, 'delta': {}, 'finish_reason': 'stop'}], 'usage': {'prompt_tokens': 5, 'completion_tokens': 4, 'total_tokens': 9}})}\n",
        "data: [DONE]\n"]


def message_events(model):
    ev = lambda name, d: f"event: {name}\ndata: {json.dumps(d)}\n"
    return [ev("message_start", {"type": "message_start", "message": {"id": "msg_stub", "type": "message", "role": "assistant", "model": model, "content": [],
                                                                  "stop_reason": None, "usage": {"input_tokens": 5, "output_tokens": 0}}}),
            ev("content_block_start", {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}}),
            *[ev("content_block_delta", {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": w}}) for w in ("one ", "two ", "three ", "four ")],
            ev("content_block_stop", {"type": "content_block_stop", "index": 0}),
            ev("message_delta", {"type": "message_delta", "delta": {"stop_reason": "end_turn"}, "usage": {"output_tokens": 4}}),
            ev("message_stop", {"type": "message_stop"})]


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_DELETE(self):
        record("DELETE", self.path)
        self.send(200, {"deleted": True})

    def openai_and_anthropic(self, method, b):
        """The routes both runtimes serve for agents (OpenAI and Anthropic compatible). True when answered."""
        path = self.path.split("?")[0]
        model = b.get("model", "stub")
        if method == "GET" and path == "/v1/models":
            self.send(200, {"object": "list", "data": [{"id": "stub", "object": "model", "created": 0, "owned_by": "stub"}]})
        elif method == "POST" and path == "/v1/chat/completions":
            if args.mode == "llama":     # llama-server counts every generated token, whichever route asked for it
                n = int(b.get("max_tokens", 8))
                with LOCK:
                    C["gt"] += n
                    C["gs"] += n / 250.0
                    C["pt"] += 10
                    C["ps"] += 0.1
            if b.get("stream"):
                self.stream(chat_chunks(model), delay=args.sse_delay)
            else:
                self.send(200, {"id": "chatcmpl-stub", "object": "chat.completion", "created": 0, "model": model,
                                "choices": [{"index": 0, "message": {"role": "assistant", "content": "done"}, "finish_reason": "stop"}],
                                "usage": {"prompt_tokens": 5, "completion_tokens": 1, "total_tokens": 6}})
        elif method == "POST" and path == "/v1/messages":
            if b.get("stream"):
                self.stream(message_events(model), delay=args.sse_delay)
            else:
                self.send(200, {"id": "msg_stub", "type": "message", "role": "assistant", "model": model, "content": [{"type": "text", "text": "done"}],
                                "stop_reason": "end_turn", "usage": {"input_tokens": 5, "output_tokens": 1}})
        elif method == "POST" and path == "/v1/messages/count_tokens":
            self.send(200, {"input_tokens": 5})
        else:
            return False
        return True

    def send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else (body if isinstance(body, str) else json.dumps(body)).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def body(self):
        if "chunked" in (self.headers.get("Transfer-Encoding") or "").lower():
            raw = b""
            while True:
                n = int(self.rfile.readline().split(b";")[0].strip() or b"0", 16)
                if n == 0:
                    while self.rfile.readline() not in (b"\r\n", b"\n", b""):
                        pass
                    break
                raw += self.rfile.read(n)
                self.rfile.readline()
        else:
            raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        try:
            return json.loads(raw or b"{}")
        except ValueError:
            return {}

    def stream(self, lines, delay=0.01):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        for l in lines:
            self.wfile.write((l + "\n").encode())
            self.wfile.flush()
            time.sleep(delay)

    def do_GET(self):
        record("GET", self.path)
        if self.openai_and_anthropic("GET", {}):
            return
        if args.mode == "llama":
            if self.path == "/health":
                return self.send(200 if time.monotonic() >= READY_AT else 503, {"status": "ok"})
            if self.path == "/props":
                return self.send(200, {"build_info": "b0-fake", "default_generation_settings": {"params": {"temperature": 0.0, "seed": 42}}})
            if self.path == "/metrics":
                with LOCK:
                    t = (f"llamacpp:prompt_tokens_total {C['pt']}\nllamacpp:prompt_seconds_total {C['ps']}\n"
                         f"llamacpp:tokens_predicted_total {C['gt']}\nllamacpp:tokens_predicted_seconds_total {C['gs']}\n")
                return self.send(200, t, "text/plain")
        else:
            if self.path == "/api/version":
                return self.send(200, {"version": "0.0.fake"})
            if self.path == "/api/ps":
                with LOCK:
                    return self.send(200, {"models": [{"name": n, "model": n} for n in sorted(RESIDENT)]})
            if self.path == "/api/tags":
                return self.send(200, {"models": [{"name": "fake:tag", "digest": "sha256:fakedigest", "size": 12345}]})
        self.send(404, {"error": "not found"})

    def do_POST(self):
        record("POST", self.path)
        b = self.body()
        if self.openai_and_anthropic("POST", b):
            return
        if self.path == "/api/pull":
            return self.send(200, {"status": "success"})
        if args.mode == "llama" and self.path == "/completion":
            n = int(b.get("n_predict", 8))
            with LOCK:
                C["gt"] += n
                C["gs"] += n / 250.0
                C["pt"] += 10
                C["ps"] += 0.1
            final = {"content": "", "stop": True, "timings": {"prompt_n": 10, "prompt_per_second": 400.0,
                                                              "predicted_n": n, "predicted_per_second": 100.0}}
            if b.get("stream"):
                return self.stream([f'data: {json.dumps({"content": "tok", "stop": False})}'] * 3 + [f"data: {json.dumps(final)}"])
            return self.send(200, final)
        if args.mode == "ollama" and self.path == "/api/generate":
            if b.get("keep_alive") == 0:
                if not args.never_unload:
                    threading.Timer(args.unload_delay, unload, [b.get("model", "")]).start()
                return self.send(200, {"done": True})
            if b.get("prompt") == "":
                with LOCK:
                    RESIDENT.add(b.get("model", ""))
                    set_vram()
                return self.send(200, {"done": True, "load_duration": 300000000})
            final = {"done": True, "eval_count": 100, "eval_duration": 2000000000, "prompt_eval_count": 10, "prompt_eval_duration": 100000000}
            return self.stream([json.dumps({"response": "x", "done": False})] * 2 + [json.dumps(final)])
        if args.mode == "ollama" and self.path == "/api/show":
            return self.send(200, {"parameters": "temperature 0"})
        self.send(404, {"error": "not found"})


set_vram()
srv = ThreadingHTTPServer(("127.0.0.1", args.port), H)
if args.marker:
    with open(args.marker, "w") as f:
        f.write(f"{os.getpid()}\n")
srv.serve_forever()
