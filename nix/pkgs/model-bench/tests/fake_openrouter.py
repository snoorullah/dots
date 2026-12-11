"""A stub for the OpenRouter API under /api/v1: stdlib only, 127.0.0.1 only, no network.

Every request it RECEIVES is appended to --reqlog as {method, path, headers (lowercased names), body (text)}, whatever the
answer, so a test can say "never reached upstream" on the stub's own log. Modes (--mode):

  ok        chat completions (SSE with a final usage chunk, or JSON), Anthropic messages, /models, /key
  echo-401  every POST answers 401 and echoes the request's Authorization header in the body, the way a careless upstream might
  mgmt      like ok, but /api/v1/key says is_management_key: true
  echo-200  like ok, but chat completions answer 200 with the request's Authorization header echoed in the body
  midstream-echo  like midstream-error, but the error message echoes the request's Authorization header
  midstream-error  a stream that sends one chunk, then an error chunk (finish_reason "error", an `error` object), then ends; no usage
  no-cost   like ok, but `usage` carries tokens and no `cost`
  abort     a stream that sends one chunk and then drops the connection: no usage, no end
  status    every POST answers --status (402, 403, 404, 429, 500, ...) with an OpenRouter error body; --limit-source adds
            error.metadata.limit_source, --retry-after adds a Retry-After header, --fail-first N makes only the first N POSTs fail

The provider a response names is the pin's provider (the first `provider.only` of the request, "siliconflow/fp8" -> "siliconflow")
unless --serve-as names another one. --cost is the `usage.cost` of every answer; GET /api/v1/key reports `usage` as the sum of
the costs served, times --key-usage-scale; with --first-cost-from-read R the first answer's cost shows there only from the R-th key read
on (OpenRouter's counter can show a cost minutes after the answer). GET /api/v1/generation?id=ID answers --generation-cost.

Public listings (no key needed): GET /api/v1/models/<author>/<slug>/endpoints answers --endpoints (a JSON list of
{tag, quantization, pricing?}); GET /api/v1/endpoints/zdr answers --zdr (a JSON list of tags).
"""
import argparse
import json
import socket
import struct
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ap = argparse.ArgumentParser()
ap.add_argument("--port", type=int, required=True)
ap.add_argument("--reqlog")
ap.add_argument("--mode", default="ok", choices=["ok", "echo-401", "mgmt", "echo-200", "midstream-error", "no-cost", "abort", "status", "midstream-echo"])
ap.add_argument("--status", type=int, default=500)
ap.add_argument("--limit-source")
ap.add_argument("--retry-after")
ap.add_argument("--fail-first", type=int, default=0)
ap.add_argument("--serve-as")
ap.add_argument("--cost", type=float, default=0.000001)
ap.add_argument("--key-usage-scale", type=float, default=1.0)
ap.add_argument("--first-cost-from-read", type=int, default=0)
ap.add_argument("--generation-cost", type=float, default=0.000001)
ap.add_argument("--peek", help="a file whose text at the moment each POST arrives is stored in that request's reqlog row as `peek`")
ap.add_argument("--key-limit", default="5", help="GET /api/v1/key reports this `limit` (a number, or `null` for a key with no spending limit)")
ap.add_argument("--free-remaining", type=int, help="GET /api/v1/key reports free_model_daily_requests.remaining = N")
ap.add_argument("--endpoints", default='[{"tag": "siliconflow/fp8", "quantization": "fp8", "pricing": {"prompt": "0.00000007", "completion": "0.00000028"}}]')
ap.add_argument("--zdr", default='["siliconflow/fp8"]')
ap.add_argument("--search", type=int, default=0, help="every answer's usage reports this many web searches")
ap.add_argument("--search-as", default="details", choices=["details", "anthropic", "cost"], help="where usage reports them: server_tool_use_details, server_tool_use, or a cost_details line")
ap.add_argument("--sse-delay", type=float, default=0.01)
args = ap.parse_args()
KEY_LIMIT = None if args.key_limit == "null" else float(args.key_limit)
LOCK = threading.Lock()
SERVED = {"cost": 0.0, "posts": 0, "key_reads": 0, "log": []}   # log: the cost of each answer, in order
CACHED = set()      # body hashes the response cache has seen (only requests that sent X-OpenRouter-Cache: true use it)


def provider_of(body):
    """The provider a response names: --serve-as, else the pin's provider from the request ("only": ["siliconflow/fp8"])."""
    if args.serve_as:
        return args.serve_as
    only = (body.get("provider") or {}).get("only") or []
    return only[0].split("/")[0] if only else "StubProvider"


def usage(prompt=5, completion=2, anthropic=False):
    """The usage object of one answer. Chat Completions shape by default, the Anthropic Messages shape when asked."""
    cost = {} if args.mode == "no-cost" else {"cost": 0 if CACHE_STATUS[0] == "HIT" else args.cost, "cost_details": {"upstream_inference_cost": None}}
    if args.search:
        if args.search_as == "cost":
            cost["cost_details"] = {"upstream_inference_cost": None, "web_search_cost": 0.01 * args.search}
        else:
            cost["server_tool_use" if args.search_as == "anthropic" else "server_tool_use_details"] = {"web_search_requests": args.search}
    if anthropic:
        return {"input_tokens": prompt, "output_tokens": completion, "cache_read_input_tokens": 3, "cache_creation_input_tokens": 1, **cost}
    return {"prompt_tokens": prompt, "completion_tokens": completion, "total_tokens": prompt + completion,
            "prompt_tokens_details": {"cached_tokens": 3, "cache_write_tokens": 1},
            "completion_tokens_details": {"reasoning_tokens": 1}, **cost}


def served(u):
    with LOCK:
        SERVED["cost"] += u.get("cost", 0.0)
        SERVED["log"].append(u.get("cost", 0.0))


CACHE_STATUS = [None]     # set per request in do_POST: HIT or MISS when the request asked for the response cache, else None
ECHO = [""]      # set per request in do_POST: the Authorization header, for midstream-echo


def chat_chunks(model, provider):
    base = {"id": "gen-stub", "object": "chat.completion.chunk", "created": 0, "model": model, "provider": provider}
    words = [f"data: {json.dumps({**base, 'choices': [{'index': 0, 'delta': {'role': 'assistant', 'content': w}, 'finish_reason': None}]})}\n"
             for w in ("one ", "two ")]
    if args.mode == "abort":
        return words[:1]
    if args.mode in ("midstream-error", "midstream-echo"):
        err = {**base, "error": {"code": "server_error", "message": "Provider disconnected unexpectedly" + ECHO[0]},
               "choices": [{"index": 0, "delta": {"content": ""}, "finish_reason": "error"}]}
        return words[:1] + [f"data: {json.dumps(err)}\n"]
    u = usage()
    served(u)
    return words + [f"data: {json.dumps({**base, 'choices': [{'index': 0, 'delta': {}, 'finish_reason': 'stop'}], 'usage': u})}\n", "data: [DONE]\n"]


def messages_events(model, provider):
    """The Anthropic Messages stream: usage arrives in message_delta, before message_stop."""
    def ev(name, d):
        return [f"event: {name}", f"data: {json.dumps(d)}", ""]
    start = {"type": "message_start", "message": {"id": "msg_stub", "type": "message", "role": "assistant", "model": model, "provider": provider,
                                                  "content": [], "usage": {"input_tokens": 5, "output_tokens": 0}}}
    delta = {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "one "}}
    out = ev("message_start", start) + ev("content_block_delta", delta)
    if args.mode == "abort":
        return out
    if args.mode == "midstream-error":
        return out + ev("error", {"type": "error", "error": {"type": "api_error", "message": "Provider disconnected unexpectedly"}, "provider": provider})
    u = usage(anthropic=True)
    served(u)
    return out + ev("message_delta", {"type": "message_delta", "delta": {"stop_reason": "end_turn"}, "usage": u, "provider": provider}) \
        + ev("message_stop", {"type": "message_stop"})


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def read_body(self):
        return self.rfile.read(int(self.headers.get("Content-Length") or 0))

    def note(self, method, raw=b""):
        if args.reqlog:
            row = {"method": method, "path": self.path, "headers": {k.lower(): v for k, v in self.headers.items()},
                   "body": raw.decode("utf-8", "replace")}
            if args.peek and method == "POST":
                try:
                    row["peek"] = open(args.peek).read()
                except OSError:
                    row["peek"] = None
            with LOCK, open(args.reqlog, "a") as f:
                f.write(json.dumps(row) + "\n")

    def send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        if CACHE_STATUS[0] and code == 200:
            self.send_header("X-OpenRouter-Cache-Status", CACHE_STATUS[0])
        self.end_headers()
        self.wfile.write(data)

    def stream(self, lines, abort=False):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        if CACHE_STATUS[0]:
            self.send_header("X-OpenRouter-Cache-Status", CACHE_STATUS[0])
        self.end_headers()
        for l in lines:
            self.wfile.write((l + "\n").encode())
            self.wfile.flush()
            time.sleep(args.sse_delay)
        if abort:      # the connection drops mid-stream: RST rather than a clean end
            self.connection.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
            self.close_connection = True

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
        if path == "/api/v1/generation":
            return self.send(200, {"data": {"id": self.path.partition("id=")[2], "total_cost": args.generation_cost}})
        if path == "/api/v1/key":
            with LOCK:
                SERVED["key_reads"] += 1
                late = SERVED["log"][:1] if SERVED["key_reads"] < args.first_cost_from_read else []
                seen = SERVED["cost"] - sum(late)
                used = seen * args.key_usage_scale
            extra = {"free_model_daily_requests": {"used": 0, "limit": 1000, "remaining": args.free_remaining}} if args.free_remaining is not None else {}
            return self.send(200, {"data": {"label": "stub", "limit": KEY_LIMIT, "usage": used,
                                            "limit_remaining": None if KEY_LIMIT is None else KEY_LIMIT - used,
                                            "is_free_tier": False, "is_management_key": args.mode == "mgmt", **extra}})
        self.send(404, {"error": {"message": "not found"}})

    def fail(self):
        meta = {"limit_source": args.limit_source} if args.limit_source else {}
        body = json.dumps({"error": {"code": args.status, "message": f"stub error {args.status}", **({"metadata": meta} if meta else {})}}).encode()
        self.send_response(args.status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if args.retry_after is not None:
            self.send_header("Retry-After", args.retry_after)
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        raw = self.read_body()
        self.note("POST", raw)
        path = self.path.split("?")[0]
        if args.mode == "echo-401":
            return self.send(401, {"error": {"message": "invalid credentials", "echo": {"Authorization": self.headers.get("Authorization", "")}}})
        with LOCK:
            SERVED["posts"] += 1
            n = SERVED["posts"]
        if args.mode == "status" and (n <= args.fail_first or not args.fail_first):
            return self.fail()
        try:
            b = json.loads(raw or b"{}")
        except ValueError:
            b = {}
        model, provider = b.get("model", "stub/model"), provider_of(b)
        CACHE_STATUS[0] = None
        if self.headers.get("X-OpenRouter-Cache", "").lower() == "true":
            h = hash(raw)
            with LOCK:
                CACHE_STATUS[0] = "HIT" if h in CACHED else "MISS"
                CACHED.add(h)
        ECHO[0] = f" (Authorization: {self.headers.get('Authorization', '')})" if args.mode == "midstream-echo" else ""
        if path == "/api/v1/chat/completions":
            if args.mode == "echo-200":
                return self.send(200, {"id": "gen-stub", "model": model, "provider": provider, "choices": [],
                                       "echo": {"Authorization": self.headers.get("Authorization", "")}})
            if b.get("stream"):
                return self.stream(chat_chunks(model, provider), abort=args.mode == "abort")
            u = usage(5, 1)
            served(u)
            return self.send(200, {"id": "gen-stub", "object": "chat.completion", "model": model, "provider": provider,
                                   "choices": [{"index": 0, "message": {"role": "assistant", "content": "done"}, "finish_reason": "stop"}],
                                   "usage": u})
        if path == "/api/v1/messages":
            if b.get("stream"):
                return self.stream(messages_events(model, provider), abort=args.mode == "abort")
            u = usage(5, 1, anthropic=True)
            served(u)
            return self.send(200, {"id": "msg_stub", "type": "message", "role": "assistant", "model": model, "provider": provider,
                                   "content": [{"type": "text", "text": "done"}], "stop_reason": "end_turn", "usage": u})
        self.send(404, {"error": {"message": "not found"}})


ThreadingHTTPServer(("127.0.0.1", args.port), H).serve_forever()
