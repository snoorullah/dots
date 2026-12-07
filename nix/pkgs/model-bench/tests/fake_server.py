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
args = ap.parse_args()
if args.die:
    sys.exit(5)

READY_AT = time.monotonic() + args.load_delay
LOCK = threading.Lock()
C = {"pt": 0.0, "ps": 0.0, "gt": 0.0, "gs": 0.0}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else (body if isinstance(body, str) else json.dumps(body)).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def stream(self, lines):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        for l in lines:
            self.wfile.write((l + "\n").encode())
            self.wfile.flush()
            time.sleep(0.01)

    def do_GET(self):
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
            if self.path == "/api/tags":
                return self.send(200, {"models": [{"name": "fake:tag", "digest": "sha256:fakedigest", "size": 12345}]})
        self.send(404, {"error": "not found"})

    def do_POST(self):
        b = self.body()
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
                return self.send(200, {"done": True})
            if b.get("prompt") == "":
                return self.send(200, {"done": True, "load_duration": 300000000})
            final = {"done": True, "eval_count": 100, "eval_duration": 2000000000, "prompt_eval_count": 10, "prompt_eval_duration": 100000000}
            return self.stream([json.dumps({"response": "x", "done": False})] * 2 + [json.dumps(final)])
        if args.mode == "ollama" and self.path == "/api/show":
            return self.send(200, {"parameters": "temperature 0"})
        self.send(404, {"error": "not found"})


srv = ThreadingHTTPServer(("127.0.0.1", args.port), H)
if args.marker:
    with open(args.marker, "w") as f:
        f.write(f"{os.getpid()}\n")
srv.serve_forever()
