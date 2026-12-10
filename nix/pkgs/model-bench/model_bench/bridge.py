"""The model-endpoint bridge. Pure stdlib, runs as a script (it is also executed INSIDE the sandbox).

The sandbox has an empty network namespace, so the agent cannot reach the model endpoint directly. Two
halves of a pipe cross the boundary through a unix socket in the run's bridge directory:

  host    python bridge.py host   --sock S --target PORT --kind KIND [--log F] [--capture-bodies DIR]
                                                                   listens on S, speaks HTTP to 127.0.0.1:PORT, and
                                                                   forwards ONLY the method + path pairs ALLOW lists
                                                                   for KIND (everything else gets a 403 and a log line);
                                                                   --capture-bodies writes each forwarded request body
                                                                   to DIR (local kinds only)
          python bridge.py host   --sock S --kind openrouter --upstream https://HOST[/PREFIX] --key-env NAME --shape F
                                  [--usage F] [--log F]
                                                                   the remote kind: forwards the allowlisted routes over TLS with
                                                                   the key from the file whose path is in $NAME, after the
                                                                   shaper (shaper.py) has pinned every POST body per F;
                                                                   --usage appends one line per forwarded request (tokens, cost,
                                                                   serving provider: usage.py) read from the answer as it passes
  inside  python bridge.py inside --sock S --port PORT [--seed SRC DST] -- CMD...
                                                                   copies SRC (read-only) to DST (writable) first,
                                                                   listens on 127.0.0.1:PORT (same port, so
                                                                   the agent's endpoint URL is unchanged),
                                                                   connects to S, runs CMD, exits with its code

Nothing but that one port is reachable from inside: no DNS, no internet, no other host service. The host half is the
trust boundary: the inside half is a dumb byte pipe, so what an agent can ask the runtime for is decided here, outside
the sandbox. A runtime's API also has routes that delete or pull models (Ollama's /api/delete and /api/pull) or administer
the server; an agent needs inference only.

The host half parses each request head, checks method and path, forwards the head with `Connection: close` and exactly the
body the framing announces (Content-Length or chunked), then streams the response back as it arrives, chunk by chunk, so
SSE passes through unbuffered. One request per connection: a second request can never ride behind an allowed one.
"""
import argparse
import base64
import importlib
import json
import os
import re
import shutil
import socket
import ssl
import stat
import subprocess
import sys
import threading
import time
import uuid
from dataclasses import dataclass
from typing import Callable, Optional
from urllib.parse import urlsplit


def _pump(src: socket.socket, dst: socket.socket) -> None:
    try:
        while True:
            data = src.recv(65536)
            if not data:
                break
            dst.sendall(data)
    except OSError:
        pass
    finally:
        try:
            dst.shutdown(socket.SHUT_WR)
        except OSError:
            pass


def _splice(a: socket.socket, b: socket.socket) -> None:
    t = threading.Thread(target=_pump, args=(a, b), daemon=True)
    t.start()
    _pump(b, a)
    t.join()
    a.close()
    b.close()


def _serve(listener: socket.socket, connect) -> None:
    def one(conn):
        try:
            other = connect()
        except OSError:
            conn.close()
            return
        _splice(conn, other)

    while True:
        try:
            conn, _ = listener.accept()
        except OSError:
            return
        threading.Thread(target=one, args=(conn,), daemon=True).start()


# ---------------------------------------------------------------------------------------------------------- the allowlist
# Per runtime kind, the (method, path) pairs an agent may use. Exact match on the path without its query string; no
# percent-encoding, `//`, `.` or `..` segments are accepted at all. Evidence for each entry: tests/observed-requests.jsonl
# (what the real `pi` and `claude` binaries sent through this bridge against a request-logging stub).
_INFERENCE = frozenset({
    ("POST", "/v1/chat/completions"),     # pi (OpenAI-compatible provider); the OpenAI route of both runtimes
    ("POST", "/v1/messages"),             # Claude Code (Anthropic route, sent as /v1/messages?beta=true)
    ("POST", "/v1/messages/count_tokens"),  # Anthropic token counting: read-only compute, same family as /v1/messages
    ("GET", "/v1/models"),                # model listing: read-only
})
ALLOW = {
    "ollama": _INFERENCE,       # NOT /api/delete, /api/pull, /api/push, /api/create, /api/copy, /api/generate, /api/show, ...
    "llama-server": _INFERENCE,  # NOT /completion, /slots, /props, /metrics, /health, /lora-adapters, /v1/completions, ...
    # OpenRouter: the three routes the agents use. Everything else, above all /key /keys /credits /generation (balance,
    # key minting, per-request charges), is a 403 and never leaves the machine. The upstream's own prefix (`/api`) is
    # added by the Upstream, so the agent's configured URL stays http://127.0.0.1:PORT and `/v1` is never doubled.
    "openrouter": frozenset({("POST", "/v1/chat/completions"), ("POST", "/v1/messages"), ("GET", "/v1/models")}),
}
# Kinds whose upstream is not on this machine. They get no body capture: a captured body is a second copy of a prompt
# that leaves the machine anyway.
REMOTE_KINDS = ("openrouter",)
MAX_HEAD = 64 * 1024
_HOP = {"connection", "proxy-connection", "keep-alive", "te", "trailer", "upgrade", "expect", "transfer-encoding", "content-length"}


class BadRequest(Exception):
    def __init__(self, status: int, why: str):
        super().__init__(why)
        self.status, self.why = status, why


def _read_head(rfile):
    """(method, target, version, [(name, value)]) from a buffered reader, or BadRequest. Strict: CRLF only, no folding."""
    first = rfile.readline(MAX_HEAD + 1)
    if not first:
        raise BadRequest(0, "closed before a request")
    if len(first) > MAX_HEAD or not first.endswith(b"\r\n"):
        raise BadRequest(400, "bad request line")
    try:
        method, target, version = first[:-2].decode("ascii").split(" ")
    except (ValueError, UnicodeDecodeError):
        raise BadRequest(400, "bad request line")
    if version not in ("HTTP/1.1", "HTTP/1.0"):
        raise BadRequest(400, "unsupported HTTP version")
    headers, size = [], len(first)
    while True:
        line = rfile.readline(MAX_HEAD + 1)
        size += len(line)
        if size > MAX_HEAD or not line.endswith(b"\r\n"):
            raise BadRequest(431 if size > MAX_HEAD else 400, "bad or oversized headers")
        if line == b"\r\n":
            return method, target, version, headers
        if line[:1] in (b" ", b"\t"):
            raise BadRequest(400, "obsolete header folding")
        name, sep, value = line[:-2].partition(b":")
        if not sep or not name or name != name.strip() or b" " in name or b"\t" in name:
            raise BadRequest(400, "bad header")
        try:
            headers.append((name.decode("ascii"), value.decode("latin-1").strip()))
        except UnicodeDecodeError:
            raise BadRequest(400, "bad header")


def _route(method: str, target: str, kind: str):
    """(path, None) when allowed, (path, reason) when not."""
    path = target.split("?", 1)[0]
    if not target.startswith("/") or "#" in target:
        return path, "only origin-form request targets are accepted"
    if any(c in path for c in ("%", "\\", ";")) or "//" in path or "/./" in path or "/../" in path or path.endswith(("/.", "/..")) \
            or not path.isprintable() or " " in path:
        return path, "path is not in canonical form"
    if (method, path) not in ALLOW[kind]:
        return path, f"{method} {path} is not on the allowlist for {kind}"
    return path, None


def _body_plan(headers):
    """('none'|'length'|'chunked', n). BadRequest on anything ambiguous (request smuggling)."""
    cl = [v for n, v in headers if n.lower() == "content-length"]
    te = [v for n, v in headers if n.lower() == "transfer-encoding"]
    if te:
        if cl or [t.strip().lower() for v in te for t in v.split(",")] != ["chunked"]:
            raise BadRequest(400, "ambiguous or unsupported message framing")
        return "chunked", 0
    if cl:
        if len(set(cl)) != 1 or not cl[0].isdigit():
            raise BadRequest(400, "bad Content-Length")
        return "length", int(cl[0])
    return "none", 0


class _Null:
    def sendall(self, data):
        pass


def _copy_body(rfile, up, plan, n, sink: Optional[bytearray] = None, limit: Optional[int] = None):
    """Forward exactly the body the head announced, nothing more. `sink` collects the body as the sender meant it
    (chunked framing removed); with a `limit`, a body longer than that is a BadRequest(413)."""
    if plan == "length":
        if limit is not None and n > limit:
            raise BadRequest(413, f"request body over {limit} bytes")
        while n:
            data = rfile.read(min(n, 65536))
            if not data:
                raise BadRequest(400, "body ended early")
            up.sendall(data)
            if sink is not None:
                sink += data
            n -= len(data)
    elif plan == "chunked":
        while True:
            line = rfile.readline(MAX_HEAD)
            if not line.endswith(b"\r\n"):
                raise BadRequest(400, "bad chunk framing")
            up.sendall(line)
            try:
                size = int(line[:-2].split(b";", 1)[0], 16)
            except ValueError:
                raise BadRequest(400, "bad chunk size")
            if size == 0:
                while True:      # trailers, then the final blank line
                    t = rfile.readline(MAX_HEAD)
                    if not t.endswith(b"\r\n"):
                        raise BadRequest(400, "bad chunk trailer")
                    up.sendall(t)
                    if t == b"\r\n":
                        return
            left, payload = size + 2, size
            while left:
                data = rfile.read(min(left, 65536))
                if not data:
                    raise BadRequest(400, "body ended early")
                up.sendall(data)
                if sink is not None and payload:
                    sink += data[:payload]
                    payload -= min(payload, len(data))
                    if limit is not None and len(sink) > limit:
                        raise BadRequest(413, f"request body over {limit} bytes")
                left -= len(data)


class Log:
    def __init__(self, path):
        self.path, self.lock = path, threading.Lock()

    def write(self, **kv):
        if not self.path:
            return
        kv = {"ts": round(time.time(), 3), **kv}
        with self.lock, open(self.path, "a") as f:
            f.write(json.dumps(kv, sort_keys=True) + "\n")


# ---------------------------------------------------------------------------------------------------------- the upstream
# Header names never forwarded to a remote upstream: any credential-looking name (the bridge sets its own Authorization),
# anything that names this machine, and the encodings the bridge does not decode. Matching is on the lowercase name.
_CRED_WORDS = ("authorization", "api-key", "apikey", "token", "cookie", "secret", "openrouter")
_DROP_REMOTE = {"anthropic-beta", "host", "referer", "http-referer", "origin", "x-title", "accept-encoding", "forwarded", "via"}
_LOOPBACK = ("127.0.0.1", "localhost", "::1")


class UpstreamError(Exception):
    pass


@dataclass
class Upstream:
    """Where a request goes. Local: 127.0.0.1:PORT, the head passes through. Remote: host:port over TLS, the path gets the
    upstream's prefix, client credentials are dropped and `key` becomes the Bearer token."""
    host: str
    port: int
    tls: bool = False
    prefix: str = ""
    key: Optional[str] = None

    def connect(self) -> socket.socket:
        sk = socket.create_connection((self.host, self.port), timeout=10)
        if not self.tls:
            return sk
        try:
            return ssl.create_default_context().wrap_socket(sk, server_hostname=self.host)
        except OSError:
            sk.close()
            raise

    def target(self, target: str) -> str:
        return self.prefix + target

    def headers(self, headers):
        if self.key is None:
            return [(k, v) for k, v in headers if k.lower() not in _HOP]
        keep = [(k, v) for k, v in headers if k.lower() not in _HOP and k.lower() not in _DROP_REMOTE
                and not any(w in k.lower() for w in _CRED_WORDS)]
        default = 443 if self.tls else 80
        return [("Host", self.host if self.port == default else f"{self.host}:{self.port}"), *keep,
                ("Authorization", f"Bearer {self.key}"), ("Accept-Encoding", "identity"), ("X-Title", "model-bench")]


def load_key_file(path: str) -> str:
    """The key from a file, or UpstreamError. The file must not be readable by group or other (mode 0600), and its one line is
    either the key or `NAME=key` (an env file, optionally `export`ed and quoted). No message ever holds the key."""
    try:
        fd = os.open(path, os.O_RDONLY)
    except OSError as e:
        raise UpstreamError(f"cannot read the key file: {e.strerror}")
    with os.fdopen(fd, "rb") as f:
        st = os.fstat(f.fileno())
        if not stat.S_ISREG(st.st_mode):
            raise UpstreamError("the key file is not a regular file")
        if st.st_mode & 0o077:
            raise UpstreamError(f"the key file has mode {stat.S_IMODE(st.st_mode):04o}; it must be 0600 (no group or other access)")
        text = f.read(8192).decode("utf-8", "replace")
    lines = [l.strip() for l in text.splitlines() if l.strip() and not l.strip().startswith("#")]
    if not lines:
        raise UpstreamError("the key file is empty")
    if len(lines) != 1:
        raise UpstreamError("the key file must hold one line: the key, or NAME=key")
    line = lines[0]
    if line.startswith("export "):
        line = line[7:].strip()
    name, eq, value = line.partition("=")
    if eq and name.replace("_", "").isalnum() and name[:1].isalpha():
        line = value.strip().strip("'\"")
    if not line:
        raise UpstreamError("the key file is empty")
    if any(c.isspace() or not c.isprintable() for c in line):
        raise UpstreamError("the key file's value holds whitespace or control characters")
    return line


def parse_upstream(url: str, key: str, insecure: bool) -> Upstream:
    u = urlsplit(url)
    if u.scheme not in ("http", "https") or not u.hostname or u.query or u.fragment or u.username:
        raise UpstreamError(f"upstream must be https://HOST[:PORT][/PREFIX] with no query or credentials, not {url!r}")
    if u.scheme == "http":
        if not insecure:
            raise UpstreamError("upstream must be https:// (the key travels in it); --insecure-upstream is for tests")
        if u.hostname not in _LOOPBACK:
            raise UpstreamError("--insecure-upstream is for a loopback host only: the key must never cross a network in clear")
    return Upstream(u.hostname, u.port or (443 if u.scheme == "https" else 80), u.scheme == "https", u.path.rstrip("/"), key)


# ---------------------------------------------------------------------------------------------------------- redaction
def key_forms(key: str) -> list:
    """Every byte string a copy of `key` can show up as: raw, and base64 (standard and URL-safe, unpadded) at each of the three
    alignments a base64 stream can place it at, with the characters that depend on the neighbouring bytes cut off."""
    raw = key.encode()
    out = {raw}
    for pad in range(3):
        data = b"\0" * pad + raw
        std = base64.b64encode(data).rstrip(b"=")
        for enc in (std, std.translate(bytes.maketrans(b"+/", b"-_"))):
            e = enc[(0, 2, 3)[pad]:]
            if (len(data)) % 3:
                e = e[:-1]
            if len(e) >= 8:
                out.add(e)
    return sorted(out, key=len, reverse=True)


_BEARER = re.compile(rb"(?i)(bearer\s+)[A-Za-z0-9._~+/=-]+")
_SK = re.compile(rb"sk-or-[A-Za-z0-9_-]{6,}")


def redact(data: bytes, key: str) -> bytes:
    """`data` with the key (in any form key_forms knows), any `Bearer <token>` and anything shaped like a key replaced."""
    for f in key_forms(key):
        data = data.replace(f, b"[redacted]")
    return _SK.sub(b"[redacted]", _BEARER.sub(rb"\1[redacted]", data))


MAX_ERROR_BODY = 1 << 20
_NOT_KEPT = _HOP | {"content-encoding"}


def _dechunk(raw: bytes) -> bytes:
    out, i = bytearray(), 0
    while True:
        j = raw.find(b"\r\n", i)
        if j < 0:
            return bytes(out)
        try:
            n = int(raw[i:j].split(b";", 1)[0], 16)
        except ValueError:
            return bytes(out)
        if n == 0:
            return bytes(out)
        out += raw[j + 2:j + 2 + n]
        i = j + 2 + n + 2


@dataclass
class Response:
    """An upstream answer read up to its head: the bytes so far, the status, and the headers (lowercase names)."""
    buf: bytes
    rest: bytes
    status: int
    lines: list
    hdr: dict


def _read_response(up, host: "Host") -> Optional[Response]:
    buf = b""
    while b"\r\n\r\n" not in buf and len(buf) <= MAX_HEAD:
        data = up.recv(65536)
        if not data:
            break
        buf += data
    head, sep, rest = buf.partition(b"\r\n\r\n")
    first = head.split(b"\r\n", 1)[0].split(b" ", 2)
    if not sep or len(first) < 2 or not first[1].isdigit():
        host.log.write(verdict="error", reason="upstream: unreadable response head")
        return None
    lines = head.decode("latin-1").split("\r\n")
    hdr = {n.strip().lower(): v.strip() for n, _, v in (l.partition(":") for l in lines[1:]) if n.strip()}
    host.log.write(verdict="response", status=int(first[1]))
    return Response(buf, rest, int(first[1]), lines, hdr)


def _redact_obj(v, key: Optional[str]):
    """`v` with the key redacted out of every string in it (nested), for what an upstream said that the logs will keep."""
    if key is None:
        return v
    if isinstance(v, str):
        return redact(v.encode("utf-8", "replace"), key).decode("utf-8", "replace")
    if isinstance(v, dict):
        return {k: _redact_obj(x, key) for k, x in v.items()}
    if isinstance(v, list):
        return [_redact_obj(x, key) for x in v]
    return v


def clean_cache_status(v: Optional[str]) -> Optional[str]:
    """The response cache's verdict (HIT, MISS) from `X-OpenRouter-Cache-Status`, or `other` for any value that is not a short plain word:
    an upstream header is never copied into the usage line as it came."""
    if v is None:
        return None
    return v.strip().upper() if re.fullmatch(r"[A-Za-z]{1,12}", v.strip()) else "other"


def _usage_line(host: "Host", ctx: dict, status: int, line: dict) -> None:
    if host.usage is not None and ctx["method"] == "POST":      # a listing is not a billed request
        host.usage.write(req=ctx["req"], path=ctx["path"], status=status, stream=ctx["stream"], attempt=ctx["attempt"], **line)


def _relay_local(conn, up) -> None:
    """A local runtime's answer passes through byte for byte, as it arrives."""
    while True:
        data = up.recv(65536)
        if not data:
            return
        conn.sendall(data)


def _relay(conn, up, host: "Host", ctx: dict, r: Response) -> None:
    """A remote upstream's 2xx/3xx answer streams on unbuffered, and is read on the side by the usage tee. When it is done (or the
    agent hung up, or the upstream dropped the stream) the request is accounted: its usage line, and its settlement in the ledger."""
    tee = None
    if ctx["method"] == "POST" and (host.usage is not None or host.spend is not None):
        tee = _load("usage").UsageTee(sse="text/event-stream" in r.hdr.get("content-type", "").lower(),
                                      chunked="chunked" in r.hdr.get("transfer-encoding", "").lower())
    try:
        if tee:
            tee.feed(r.rest)
        conn.sendall(r.buf)
        while True:
            data = up.recv(65536)
            if not data:
                break
            if tee:
                tee.feed(data)
            conn.sendall(data)      # as it arrives: no buffering, SSE passes through chunk by chunk
    finally:
        if tee:
            line = _redact_obj(tee.line(), host.upstream.key)       # a mid-stream error may echo the credential back, as an error body may
            status = clean_cache_status(r.hdr.get("x-openrouter-cache-status"))
            if status:
                line["cache_status"] = status
            _usage_line(host, ctx, r.status, line)
            if host.spend is not None:
                host.spend.account(ctx["req"], line, host.log)


def _error_answer(up, host: "Host", r: Response):
    """(body, header lines) of an upstream 4xx/5xx with the key redacted out of everything the agent or the log will see: an
    upstream may echo the credential back."""
    key = host.upstream.key
    body = r.rest
    while len(body) < MAX_ERROR_BODY:
        data = up.recv(65536)
        if not data:
            break
        body += data
    truncated = len(body) >= MAX_ERROR_BODY
    hdrs = [(n.strip(), v.strip()) for n, _, v in (l.partition(":") for l in r.lines[1:]) if n.strip()]
    reason = redact(" ".join(r.lines[0].split(" ", 2)[2:]).encode("latin-1", "replace"), key).decode("latin-1") or "Error"
    if "chunked" in r.hdr.get("transfer-encoding", "").lower():
        body = _dechunk(body)
    if r.hdr.get("content-encoding", "identity").lower() != "identity":
        body = json.dumps({"error": {"message": f"upstream error {r.status}; the body was encoded and is withheld"}}).encode()
    else:
        if truncated:
            body = body[:max(0, len(body) - len(key) * 2)]     # a cut-off copy of the key must not survive the cut
        body = redact(body, key)
    out = [f"HTTP/1.1 {r.status} {reason}"]
    out += [f"{n}: {redact(v.encode('latin-1', 'replace'), key).decode('latin-1')}" for n, v in hdrs if n.lower() not in _NOT_KEPT]
    out += [f"Content-Length: {len(body)}", "Connection: close"]
    return body, out


def _account_error(host: "Host", ctx: dict, r: Response, body: bytes, retried: bool = False) -> None:
    host.log.write(verdict="response", status=r.status, body=body[:500].decode("utf-8", "replace"))
    line = _load("usage").error_line(r.status, body, r.hdr.get("retry-after"))
    if retried:
        line["retried"] = True           # the bridge is sending this request again: the run did not end on this error
    _usage_line(host, ctx, r.status, line)
    if host.spend is not None and ctx["method"] == "POST":
        host.spend.account(ctx["req"], line, host.log)


def _relay_error(conn, up, host: "Host", ctx: dict, r: Response) -> None:
    body, out = _error_answer(up, host, r)
    _account_error(host, ctx, r, body)
    conn.sendall(("\r\n".join(out) + "\r\n\r\n").encode("latin-1") + body)


class Capture:
    """One file per forwarded request body: `000001.body`, `000002.body`, ... in the order the bodies were complete."""

    META = "capture.json"      # {"source": "public" | "private" | "mixed" | "unknown"}: whose prompts the bodies hold

    def __init__(self, path, source: Optional[str] = None):
        self.dir, self.lock = path, threading.Lock()
        os.makedirs(path, mode=0o700, exist_ok=True)
        os.chmod(path, 0o700)
        self._record_source(source or "unknown")
        self.n = max([int(f[:-5]) for f in os.listdir(path) if f.endswith(".body") and f[:-5].isdigit()] or [0])

    def _record_source(self, source: str) -> None:
        """Note which kind of task fed this directory. A directory fed by two different sources is `mixed`; replay trusts only `public`."""
        meta = os.path.join(self.dir, self.META)
        prior = capture_source(self.dir) if os.path.exists(meta) else None
        merged = source if prior is None or prior == source else "mixed"
        fd = os.open(meta, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w") as f:
            json.dump({"source": merged}, f)

    def save(self, body: bytes) -> str:
        with self.lock:
            self.n += 1
            name = f"{self.n:06d}.body"
            fd = os.open(os.path.join(self.dir, name), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(body)
        return name


def capture_source(path) -> str:
    """The source recorded for a capture directory: public, private, mixed, or `unknown` (no record, or one that cannot be read)."""
    try:
        with open(os.path.join(path, Capture.META)) as f:
            v = json.load(f).get("source")
    except (OSError, ValueError, AttributeError):
        return "unknown"
    return v if v in ("public", "private", "mixed") else "unknown"


@dataclass
class Host:
    """What one host half serves: the runtime kind (its allowlist), where it forwards, where it logs."""
    kind: str
    upstream: Upstream
    log: Log
    capture: Optional[Capture] = None
    rewrite: Optional[Callable[[bytes], bytes]] = None    # remote kinds: the shaper, applied to every POST body before it is forwarded
    max_body: int = 8 << 20
    usage: Optional[Log] = None                           # remote kinds: one line per forwarded request, read from its answer
    spend: Optional[object] = None                        # remote kinds: ledger.Spend, the write-ahead reservation of every billed request
    extra_headers: tuple = ()                             # remote kinds: headers the HOST adds to every POST (never copied from the agent: see _CRED_WORDS)


def _reply(conn, status, reason, body):
    data = json.dumps({"error": {"message": body, "type": "model-bench-bridge"}}).encode()
    conn.sendall(f"HTTP/1.1 {status} {reason}\r\nContent-Type: application/json\r\nContent-Length: {len(data)}\r\n"
                 f"Connection: close\r\n\r\n".encode() + data)


_REASON = {400: "Bad Request", 403: "Forbidden", 413: "Payload Too Large"}


def _load(name: str):
    """model_bench.<name>, from a script run (`python bridge.py host`, where the package is not on sys.path) or an import."""
    try:
        return importlib.import_module(f"model_bench.{name}")
    except ImportError:
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        return importlib.import_module(f"model_bench.{name}")


def make_rewrite(shape_file: str) -> Callable[[bytes], bytes]:
    """The function the host applies to every POST body: parse, shape (pure), serialize. Raises UpstreamError for a shape file that
    cannot be used, BadRequest per request (400 not JSON, 403 refused by the shaper). Returns (rewrite, the Shape it applies)."""
    shaper = _load("shaper")
    try:
        with open(shape_file) as f:
            spec = shaper.Shape.from_json(f.read())
    except (OSError, ValueError) as e:
        raise UpstreamError(f"cannot use the shape file: {e}")

    def rewrite(raw: bytes) -> bytes:
        try:
            body = json.loads(raw)
        except ValueError:
            raise BadRequest(400, "request body is not valid JSON")
        try:
            out = shaper.shape(body, spec)
        except shaper.Denied as e:
            raise BadRequest(403, str(e))
        return json.dumps(out, separators=(",", ":")).encode()

    return rewrite, spec


def _send_head(up, host: Host, method: str, target: str, headers, plan: str, n: int) -> None:
    extra = host.extra_headers if method == "POST" and host.upstream.key is not None else ()
    out = [f"{method} {host.upstream.target(target)} HTTP/1.1"] + [f"{k}: {v}" for k, v in (*host.upstream.headers(headers), *extra)]
    if plan == "length":
        out.append(f"Content-Length: {n}")
    elif plan == "chunked":
        out.append("Transfer-Encoding: chunked")
    out.append("Connection: close")
    up.sendall(("\r\n".join(out) + "\r\n\r\n").encode("latin-1"))


def _watch_hangup(conn, holder: list) -> None:
    """The agent hung up (or sent a second request): stop the runtime working for nobody. `holder[0]` is the upstream socket in use."""
    def watch():
        try:
            conn.recv(1)
        except OSError:
            return
        try:
            holder[0].shutdown(socket.SHUT_RDWR)
        except OSError:
            pass

    threading.Thread(target=watch, daemon=True).start()


MAX_RETRY_WAIT = 10.0


def _retry_wait(r: Response, attempt: int) -> float:
    ra = r.hdr.get("retry-after", "")
    return min(float(ra), MAX_RETRY_WAIT) if ra.isdigit() else min(2.0 ** attempt, MAX_RETRY_WAIT)


def _deny_budget(conn, host: Host, ctx: dict, why) -> None:
    """A request the ledger refused: it never leaves the machine. The agent sees a 403 that names the cap; the usage line records the
    denial (the runner reads its scope to classify the run and to halt the matrix when a shared cap was hit)."""
    host.log.write(method=ctx["method"], path=ctx["path"], verdict="deny", reason=str(why))
    if host.usage is not None:
        host.usage.write(req=ctx["req"], path=ctx["path"], denied=str(why), scope=getattr(why, "scope", "ledger"))
    _reply(conn, 403, "Forbidden", f"model-bench bridge: {why}")


def _forward_remote(conn, host: Host, method: str, target: str, headers, shaped: Optional[bytes], path: str):
    """One agent request to the remote upstream, with its money kept honest. Per attempt: reserve the worst case in the ledger BEFORE
    anything is sent (a refusal is a 403 and nothing leaves), send, read the answer's head. A 429 or 5xx before any token is
    re-sent (at most `retries` times, each attempt with its own reservation inside the same caps, so the run cap and the request cap
    bound the retries); every other answer is relayed, and accounted when it ends. Returns the last upstream socket."""
    log, spend = host.log, host.spend
    billed = method == "POST"
    holder: list = [None]
    stream = bool(shaped is not None and json.loads(shaped).get("stream") is True)
    attempt = 0
    ledger = _load("ledger")
    while True:
        ctx = {"req": uuid.uuid4().hex[:16], "method": method, "path": path, "stream": stream, "attempt": attempt}
        if billed:
            try:
                spend.reserve(ctx["req"], shaped)
            except ledger.Refused as why:
                _deny_budget(conn, host, ctx, why)
                return holder[0]
            except (ledger.LedgerError, OSError) as e:      # a ledger that cannot be written is a bridge that sends nothing
                log.write(method=method, path=path, verdict="error", reason=f"ledger: {e}")
                _reply(conn, 503, "Service Unavailable", "model-bench bridge: the spend ledger cannot be written, so nothing is sent")
                return holder[0]
        try:
            up = host.upstream.connect()
        except OSError as e:
            if billed:
                spend.void(ctx["req"], f"connect failed: {e.__class__.__name__}", log)      # not a byte left the machine
            log.write(method=method, path=path, verdict="error", reason=f"upstream: {e.__class__.__name__}")
            _reply(conn, 502, "Bad Gateway", "model-bench bridge: the model runtime is not reachable")
            return holder[0]
        up.settimeout(None)
        first = holder[0] is None
        holder[0] = up
        try:
            _send_head(up, host, method, target, headers, "length" if shaped is not None else "none", len(shaped or b""))
            if shaped is not None:
                up.sendall(shaped)
        except OSError as e:                       # it may have arrived: the reservation stays
            log.write(method=method, path=path, verdict="error", reason=f"upstream: send failed ({e.__class__.__name__})")
            _reply(conn, 502, "Bad Gateway", "model-bench bridge: the model runtime dropped the request")
            return up
        log.write(method=method, path=path, verdict="allow", **({"attempt": attempt} if attempt else {}))
        if first:
            conn.settimeout(None)
            _watch_hangup(conn, holder)
        r = _read_response(up, host)
        if r is None:
            _reply(conn, 502, "Bad Gateway", "model-bench bridge: the upstream answer was not HTTP")
            if billed:
                spend.account(ctx["req"], {"complete": False}, log)
            return up
        if r.status >= 400:
            if billed and attempt < spend.rb.retries and (r.status == 429 or r.status >= 500):
                body, _ = _error_answer(up, host, r)
                _account_error(host, ctx, r, body, retried=True)
                try:
                    up.close()
                except OSError:
                    pass
                time.sleep(_retry_wait(r, attempt))
                attempt += 1
                continue
            _relay_error(conn, up, host, ctx, r)
        else:
            _relay(conn, up, host, ctx, r)
        return up


def _handle(conn, host: Host) -> None:
    kind, log = host.kind, host.log
    up = None
    try:
        conn.settimeout(120)
        rfile = conn.makefile("rb", buffering=65536)
        try:
            method, target, version, headers = _read_head(rfile)
            path, denied = _route(method, target, kind)
            if denied:
                log.write(method=method, path=path, verdict="deny", reason=denied)
                _reply(conn, 403, "Forbidden", f"model-bench bridge: {denied}")
                return
            plan, n = _body_plan(headers)
            if any(name.lower() == "upgrade" for name, _ in headers):
                raise BadRequest(400, "Upgrade is not supported")
        except BadRequest as e:
            if e.status:
                log.write(method="?", path="?", verdict="deny", reason=e.why)
                _reply(conn, e.status, "Bad Request", f"model-bench bridge: {e.why}")
            return
        shaped = None
        if host.rewrite is not None and method == "POST":      # the body is read whole, shaped, and forwarded with its new length
            if any(k.lower() == "expect" and v.lower() == "100-continue" for k, v in headers):
                conn.sendall(b"HTTP/1.1 100 Continue\r\n\r\n")
            try:
                raw = bytearray()
                _copy_body(rfile, _Null(), plan, n, raw, host.max_body)
                shaped = host.rewrite(bytes(raw))
            except BadRequest as e:
                log.write(method=method, path=path, verdict="deny", reason=e.why)
                _reply(conn, e.status, _REASON.get(e.status, "Bad Request"), f"model-bench bridge: {e.why}")
                return
            plan, n = "length", len(shaped)
        if host.spend is not None:           # remote kinds: reserve, send, read the answer, retry what is safe to retry, settle
            up = _forward_remote(conn, host, method, target, headers, shaped, path)
            return
        try:
            up = host.upstream.connect()
        except OSError as e:
            log.write(method=method, path=path, verdict="error", reason=f"upstream: {e.__class__.__name__}")
            _reply(conn, 502, "Bad Gateway", "model-bench bridge: the model runtime is not reachable")
            return
        up.settimeout(None)
        _send_head(up, host, method, target, headers, plan, n)
        if shaped is None and any(k.lower() == "expect" and v.lower() == "100-continue" for k, v in headers):
            conn.sendall(b"HTTP/1.1 100 Continue\r\n\r\n")
        sink = bytearray() if host.capture and plan != "none" else None
        try:
            _copy_body(rfile, up, plan, n, sink)
        except BadRequest as e:
            log.write(method=method, path=path, verdict="deny", reason=e.why)
            _reply(conn, 400, "Bad Request", f"model-bench bridge: {e.why}")
            return
        extra = {"captured": host.capture.save(bytes(sink))} if sink is not None else {}
        log.write(method=method, path=path, verdict="allow", **extra)
        conn.settimeout(None)
        _watch_hangup(conn, [up])
        _relay_local(conn, up)
    except OSError:
        pass
    finally:
        for sk in (up, conn):
            if sk:
                try:
                    sk.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass
                sk.close()


def _serve_http(listener, host: Host) -> None:
    while True:
        try:
            conn, _ = listener.accept()
        except OSError:
            return
        threading.Thread(target=_handle, args=(conn, host), daemon=True).start()


def _watch_parent() -> None:
    """Exit when the process that started us is gone (the harness killed it)."""
    parent = os.getppid()

    def loop():
        while os.getppid() == parent:
            time.sleep(0.5)
        os._exit(1)

    threading.Thread(target=loop, daemon=True).start()


def _unix(path: str):
    def connect():
        s = socket.socket(socket.AF_UNIX)
        s.connect(path)
        return s
    return connect


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="side", required=True)
    h = sub.add_parser("host")
    h.add_argument("--sock", required=True)
    h.add_argument("--target", type=int, help="port on 127.0.0.1 of the local runtime (local kinds)")
    h.add_argument("--upstream", help="remote kinds: https://HOST[/PREFIX], the one origin the host forwards to")
    h.add_argument("--key-env", help="remote kinds: NAME of the environment variable that holds the PATH of the key file")
    h.add_argument("--shape", help="remote kinds: the per-run shape file (provider pin, caps, session) the shaper applies to every POST")
    h.add_argument("--usage", help="remote kinds: append one JSON line per forwarded request (tokens, cost, serving provider)")
    h.add_argument("--ledger", help="remote kinds: the spend ledger (spend.jsonl): every billed request is reserved in it before it is sent")
    h.add_argument("--budget", help="remote kinds: the per-run budget file (run, cell, session, caps) the ledger holds this host to")
    h.add_argument("--max-body-bytes", type=int, default=8 << 20, help="remote kinds: the largest request body the host will shape")
    h.add_argument("--insecure-upstream", action="store_true", help="tests only: allow a plain-http loopback upstream")
    h.add_argument("--kind", required=True, choices=sorted(ALLOW), help="runtime kind: selects the allowlist")
    h.add_argument("--log", help="append one JSON line per request: method, path, verdict (allow/deny), reason")
    h.add_argument("--capture-bodies", metavar="DIR", help="write every forwarded request body to DIR (local kinds only)")
    h.add_argument("--capture-source", choices=("public", "private"), help="with --capture-bodies: whose task the bodies come from; replay refuses anything but public")
    i = sub.add_parser("inside")
    i.add_argument("--sock", required=True)
    i.add_argument("--port", type=int, required=True)
    i.add_argument("--seed", nargs=2, metavar=("SRC", "DST"), help="copy SRC to DST before the command starts")
    argv = sys.argv[1:] if argv is None else list(argv)
    cmd = []
    if "--" in argv:  # everything after the first `--` is the command, untouched by argparse
        k = argv.index("--")
        argv, cmd = argv[:k], argv[k + 1:]
    a = ap.parse_args(argv)
    if a.side == "host":
        if a.capture_bodies and a.kind in REMOTE_KINDS:
            ap.error(f"--capture-bodies is not allowed for the remote kind {a.kind}: a captured body is a second copy of a prompt that leaves the machine")
        if a.kind in REMOTE_KINDS:
            if a.target is not None:
                ap.error(f"--target is for local kinds; the {a.kind} host forwards to --upstream")
            need = {"--upstream": a.upstream, "--key-env": a.key_env, "--shape": a.shape, "--usage": a.usage, "--ledger": a.ledger, "--budget": a.budget}
            missing = [k for k, v in need.items() if not v]
            if missing:
                ap.error(f"the {a.kind} host needs {', '.join(need)}; missing {', '.join(missing)} (an unshaped, unmetered request has no pin and no cap)")
            path = os.environ.get(a.key_env)
            if not path:
                ap.error(f"{a.key_env} is not set: it must hold the path of the key file")
            try:
                upstream = parse_upstream(a.upstream, load_key_file(path), a.insecure_upstream)
                rewrite, spec = make_rewrite(a.shape)
                ledger = _load("ledger")
                try:
                    with open(a.budget) as f:
                        rb = ledger.RunBudget.from_json(f.read())
                except OSError as e:
                    raise UpstreamError(f"cannot use the budget file: {e.strerror}")
                except ValueError as e:
                    raise UpstreamError(str(e))
                spend = ledger.Spend(ledger.Ledger(a.ledger), rb, spec.model, spec.price_prompt, spec.price_completion, spec.price_margin)
            except UpstreamError as e:
                ap.error(str(e))
        else:
            rewrite = spend = spec = None
            if a.target is None:
                ap.error(f"--target is required for the local kind {a.kind}")
            upstream = Upstream("127.0.0.1", a.target)
        _watch_parent()
        if os.path.exists(a.sock):
            os.unlink(a.sock)
        ls = socket.socket(socket.AF_UNIX)
        ls.bind(a.sock)
        os.chmod(a.sock, 0o600)
        ls.listen(64)
        _serve_http(ls, Host(a.kind, upstream, Log(a.log), Capture(a.capture_bodies, a.capture_source) if a.capture_bodies else None,
                                rewrite, a.max_body_bytes, Log(a.usage) if a.usage else None, spend,
                                (("X-OpenRouter-Cache", "true"),) if spec is not None and spec.response_cache else ()))
        return 0
    if not cmd:
        ap.error("inside needs `-- CMD...`")
    if a.seed:  # an agent writes into its own config dir (credential store); the original stays read-only
        shutil.copytree(a.seed[0], a.seed[1], dirs_exist_ok=True)
    ls = socket.socket()
    ls.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    ls.bind(("127.0.0.1", a.port))
    ls.listen(64)
    threading.Thread(target=_serve, args=(ls, _unix(a.sock)), daemon=True).start()
    try:
        rc = subprocess.run(cmd).returncode
    except OSError as e:
        print(f"bridge: cannot run {cmd[:1]}: {e}", file=sys.stderr)
        return 127
    return rc if rc >= 0 else 128 - rc


if __name__ == "__main__":
    sys.exit(main())
