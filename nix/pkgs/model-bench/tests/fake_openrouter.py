"""A stub for the OpenRouter API under /api/v1: stdlib only, 127.0.0.1 only, no network.

Every request it RECEIVES is appended to --reqlog as {method, path, headers (lowercased names), body (text)}, whatever the
answer, so a test can say "never reached upstream" on the stub's own log. Modes (--mode):

  ok        chat completions (SSE with a final usage chunk, or JSON), Anthropic messages, /models, /key
  echo-401  every POST answers 401 and echoes the request's Authorization header in the body, the way a careless upstream might
  mgmt      like ok, but /api/v1/key says is_management_key: true
  echo-200  like ok, but chat completions answer 200 with the request's Authorization header echoed in the body

Public listings (no key needed): GET /api/v1/models/<author>/<slug>/endpoints answers --endpoints (a JSON list of
{tag, quantization}); GET /api/v1/endpoints/zdr answers --zdr (a JSON list of tags).
"""
import argparse
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ap = argparse.ArgumentParser()
ap.add_argument("--port", type=int, required=True)
ap.add_argument("--reqlog")
ap.add_argument("--mode", default="ok", choices=["ok", "echo-401", "mgmt", "echo-200"])
ap.add_argument("--endpoints", default='[{"tag": "siliconflow/fp8", "quantization": "fp8"}]')
ap.add_argument("--zdr", default='["siliconflow/fp8"]')
ap.add_argument("--sse-delay", type=float, default=0.01)
args = ap.parse_args()
LOCK = threading.Lock()
PROVIDER = "StubProvider"


def chat_chunks(model):
    base = {"id": "gen-stub", "object": "chat.completion.chunk", "created": 0, "model": model, "provider": PROVIDER}
    return [f"data: {json.dumps({**base, 'choices': [{'index': 0, 'delta': {'role': 'assistant', 'content': w}, 'finish_reason': None}]})}\n"
            for w in ("one ", "two ")] + [
        f"data: {json.dumps({**base, 'choices': [{'index': 0, 'delta': {}, 'finish_reason': 'stop'}], 'usage': {'prompt_tokens': 5, 'completion_tokens': 2, 'total_tokens': 7, 'cost': 0.000001}})}\n",
        "data: [DONE]\n"]


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def read_body(self):
        return self.rfile.read(int(self.headers.get("Content-Length") or 0))

    def note(self, method, raw=b""):
        if args.reqlog:
            row = {"method": method, "path": self.path, "headers": {k.lower(): v for k, v in self.headers.items()},
                   "body": raw.decode("utf-8", "replace")}
            with LOCK, open(args.reqlog, "a") as f:
                f.write(json.dumps(row) + "\n")

    def send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def stream(self, lines):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        for l in lines:
            self.wfile.write((l + "\n").encode())
            self.wfile.flush()
            time.sleep(args.sse_delay)

    def do_GET(self):
        self.note("GET")
        path = self.path.split("?")[0]
        if path == "/api/v1/models":
            return self.send(200, {"data": [{"id": "stub/model"}]})
        if path.startswith("/api/v1/models/") and path.endswith("/endpoints"):
            _, _, _, _, author, slug, _ = path.split("/")
            return self.send(200, {"data": {"id": f"{author}/{slug}", "endpoints": json.loads(args.endpoints)}})
        if path == "/api/v1/endpoints/zdr":
            return self.send(200, {"data": [{"tag": t} for t in json.loads(args.zdr)]})
        if path == "/api/v1/key":
            return self.send(200, {"data": {"label": "stub", "limit": 5, "usage": 0.0, "limit_remaining": 5,
                                            "is_free_tier": False, "is_management_key": args.mode == "mgmt"}})
        self.send(404, {"error": {"message": "not found"}})

    def do_POST(self):
        raw = self.read_body()
        self.note("POST", raw)
        path = self.path.split("?")[0]
        if args.mode == "echo-401":
            return self.send(401, {"error": {"message": "invalid credentials", "echo": {"Authorization": self.headers.get("Authorization", "")}}})
        try:
            b = json.loads(raw or b"{}")
        except ValueError:
            b = {}
        model = b.get("model", "stub/model")
        if path == "/api/v1/chat/completions":
            if args.mode == "echo-200":
                return self.send(200, {"id": "gen-stub", "model": model, "provider": PROVIDER, "choices": [],
                                       "echo": {"Authorization": self.headers.get("Authorization", "")}})
            if b.get("stream"):
                return self.stream(chat_chunks(model))
            return self.send(200, {"id": "gen-stub", "object": "chat.completion", "model": model, "provider": PROVIDER,
                                   "choices": [{"index": 0, "message": {"role": "assistant", "content": "done"}, "finish_reason": "stop"}],
                                   "usage": {"prompt_tokens": 5, "completion_tokens": 1, "total_tokens": 6, "cost": 0.000001}})
        if path == "/api/v1/messages":
            return self.send(200, {"id": "msg_stub", "type": "message", "role": "assistant", "model": model, "provider": PROVIDER,
                                   "content": [{"type": "text", "text": "done"}], "stop_reason": "end_turn",
                                   "usage": {"input_tokens": 5, "output_tokens": 1, "cost": 0.000001}})
        self.send(404, {"error": {"message": "not found"}})


ThreadingHTTPServer(("127.0.0.1", args.port), H).serve_forever()
