"""What a run cost, read from the answers the bridge host relays: the usage tee, and its sum for the run record.

The host already sees every response byte of an OpenRouter call. UsageTee reads them as they pass (line by line over the SSE it is
forwarding, or the JSON body of a plain answer): a tee, never a buffer in front of the agent. It produces one line per request
for `usage.jsonl`. `summarize` sums a run's lines into the metrics the record holds.

The rule is the record's: a number the upstream did not give is ABSENT, from a line and from the sums. A cost summed over a
partial set of requests is a lie, so a request that lacks its cost (no usage, a cut-off stream, a mid-stream error) makes the
run's `cost_usd` absent and `cost_source` say `incomplete`. Pure stdlib: bridge.py loads this file from a script run too.
"""
import json
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional

MAX_BODY = 8 << 20
MAX_MESSAGE = 300
TOKENS_SOURCE = "openrouter usage field, summed per request"
COST_SOURCE = "openrouter usage.cost, summed per request"


def _num(v) -> Optional[float]:
    """`v` when it is a real, non-negative number; anything else (a string, a bool, null, a negative) is not a measurement."""
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0 else None


def _text(v, limit=MAX_MESSAGE) -> Optional[str]:
    return v[:limit] if isinstance(v, str) and v else None


class _Dechunk:
    """HTTP/1.1 chunked framing removed from a stream of slices. Malformed framing ends the stream quietly: the tee is a reader
    on the side, it never decides what the agent receives."""

    def __init__(self):
        self.buf, self.left, self.state = b"", 0, "size"

    def feed(self, data: bytes) -> bytes:
        self.buf += data
        out = bytearray()
        while True:
            if self.state == "size":
                i = self.buf.find(b"\r\n")
                if i < 0:
                    if len(self.buf) > 1024:
                        self.state = "done"
                    break
                try:
                    n = int(self.buf[:i].split(b";", 1)[0], 16)
                except ValueError:
                    self.state = "done"
                    continue
                self.buf = self.buf[i + 2:]
                if n == 0:
                    self.state = "done"
                    continue
                self.left, self.state = n, "data"
            elif self.state == "data":
                take = self.buf[:self.left]
                if not take:
                    break
                out += take
                self.buf, self.left = self.buf[len(take):], self.left - len(take)
                if self.left:
                    break
                self.state = "crlf"
            elif self.state == "crlf":
                if len(self.buf) < 2:
                    break
                self.buf, self.state = self.buf[2:], "size"
            else:
                self.buf = b""
                break
        return bytes(out)


class UsageTee:
    """Fed the response body as it passes; `line()` is what was seen so far, as a dict with only the keys that were measured."""

    def __init__(self, sse: bool, chunked: bool = False):
        self.sse = sse
        self._dechunk = _Dechunk() if chunked else None
        self._buf = b""
        self._body = bytearray()
        self._partial: Dict[str, dict] = {}     # usage the stream announced early (Messages `message_start`): never the final word
        self._final: Dict[str, dict] = {}       # usage of the closing event or the JSON body
        self.provider: Optional[str] = None
        self.gen: Optional[str] = None
        self.err: Optional[dict] = None

    def feed(self, data: bytes) -> None:
        if self._dechunk is not None:
            data = self._dechunk.feed(data)
        if not self.sse:
            if len(self._body) < MAX_BODY:
                self._body += data
            return
        self._buf += data
        while True:
            i = self._buf.find(b"\n")
            if i < 0:
                if len(self._buf) > MAX_BODY:
                    self._buf = b""
                return
            line, self._buf = self._buf[:i].rstrip(b"\r"), self._buf[i + 1:]
            if line.startswith(b"data:"):
                self._payload(line[5:].strip())

    def _payload(self, raw: bytes) -> None:
        if not raw or raw == b"[DONE]":
            return
        try:
            d = json.loads(raw)
        except ValueError:
            return
        if isinstance(d, dict):
            self._event(d)

    def _event(self, d: dict) -> None:
        msg = d["message"] if isinstance(d.get("message"), dict) else {}
        for src in (msg, d):
            self.provider = _text(src.get("provider")) or self.provider
            if self.gen is None:
                self.gen = _text(src.get("id"), 100)
        if isinstance(msg.get("usage"), dict):
            self._merge(self._partial, msg["usage"])
        if isinstance(d.get("usage"), dict):
            self._merge(self._final, d["usage"])
        err = d.get("error") if isinstance(d.get("error"), dict) else None
        if err is None and d.get("type") == "error":
            err = {}
        if err is None and any(isinstance(c, dict) and c.get("finish_reason") == "error" for c in d.get("choices") or []):
            err = {"code": "error", "message": "finish_reason: error"}
        if err is not None and self.err is None:
            code = err.get("code", err.get("type"))
            self.err = {"midstream": True}
            if isinstance(code, (str, int)) and not isinstance(code, bool):
                self.err["code"] = code
            if _text(err.get("message")):
                self.err["message"] = _text(err["message"])
            self.err = dict(sorted(self.err.items()))

    @staticmethod
    def _merge(into: dict, u: dict) -> None:
        for k, v in u.items():
            if isinstance(v, dict) and isinstance(into.get(k), dict):
                into[k].update(v)
            else:
                into[k] = dict(v) if isinstance(v, dict) else v

    def line(self) -> dict:
        if not self.sse and self._body:
            try:
                d = json.loads(bytes(self._body))
            except ValueError:
                d = None
            if isinstance(d, dict):
                self._event(d)
                self._body.clear()
        u = {**self._partial, **self._final}
        for k, v in self._partial.items():          # a nested block (token details) is merged, not replaced
            if isinstance(v, dict) and isinstance(self._final.get(k), dict):
                u[k] = {**v, **self._final[k]}
        out: dict = {}
        pt, ct = u.get("prompt_tokens_details") or {}, u.get("completion_tokens_details") or {}
        prompt = _first(u.get("prompt_tokens"))
        if prompt is None and _first(u.get("input_tokens")) is not None:     # Messages: input_tokens excludes the cache read and write
            prompt = sum(_first(u.get(k)) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
        for name, value in (("prompt_tokens", prompt),
                            ("completion_tokens", _first(u.get("completion_tokens"), u.get("output_tokens"))),
                            ("reasoning_tokens", _first(ct.get("reasoning_tokens"))),
                            ("cached_tokens", _first(pt.get("cached_tokens"), u.get("cache_read_input_tokens"))),
                            ("cache_write_tokens", _first(pt.get("cache_write_tokens"), u.get("cache_creation_input_tokens"))),
                            ("cost", _first(u.get("cost"))),
                            ("cost_upstream", _first((u.get("cost_details") or {}).get("upstream_inference_cost")))):
            if value is not None:
                out[name] = value
        searches = _searches(u)
        if searches:
            out["web_searches"] = searches
        if self.provider:
            out["provider"] = self.provider
        if self.gen:
            out["gen"] = self.gen
        if self.err:
            out["err"] = self.err
        out["complete"] = bool(self._final) and ("prompt_tokens" in out or "completion_tokens" in out) and self.err is None
        return out


def _searches(u: dict) -> int:
    """How many web searches the usage object says the request ran (0: none reported). OpenRouter's docs
    (openrouter.ai/docs/guides/features/server-tools, /web-search): `usage.server_tool_use_details.web_search_requests` counts searches
    by server tools, provider-native search may report only that counter, and `usage.cost` includes the search charge. The Anthropic
    Messages shape carries `usage.server_tool_use.web_search_requests`. A `cost_details` line whose name mentions search and is above
    zero is read as one search too (OpenRouter documents no such key; it is here so a charge shown only as a cost line still halts)."""
    n = 0
    for blk in ("server_tool_use_details", "server_tool_use"):
        d = u.get(blk)
        n = max(n, int(_first((d or {}).get("web_search_requests") if isinstance(d, dict) else None) or 0))
    n = max(n, int(_first(u.get("web_search_requests")) or 0))
    cd = u.get("cost_details")
    if isinstance(cd, dict) and any("search" in str(k).lower() and (_first(v) or 0) > 0 for k, v in cd.items()):
        n = max(n, 1)
    return n


def _first(*vals):
    return next((v for v in map(_num, vals) if v is not None), None)


def error_line(status: int, body: bytes, retry_after: Optional[str] = None) -> dict:
    """The usage line of an upstream HTTP error: its status, and what its body says (already redacted) about why."""
    err: dict = {"status": status}
    try:
        e = json.loads(body).get("error")
    except (ValueError, AttributeError):
        e = None
    if isinstance(e, dict):
        if isinstance(e.get("code"), (str, int)) and not isinstance(e["code"], bool):
            err["code"] = e["code"]
        if _text(e.get("message")):
            err["message"] = _text(e["message"])
        meta = e.get("metadata")
        if isinstance(meta, dict) and _text(meta.get("limit_source"), 80):
            err["limit_source"] = _text(meta["limit_source"], 80)
    if retry_after is not None and retry_after.strip().isdigit():
        err["retry_after"] = int(retry_after)
    return {"complete": False, "err": dict(sorted(err.items()))}


# ------------------------------------------------------------------------------------------------------ the run's sum
def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def provider_matches(pin: str, served: str) -> bool:
    """The pin names an endpoint slug (`siliconflow/fp8`), a response names the provider's display name (`SiliconFlow`). They match
    when one normalised name starts with the other (`google-vertex` / `Google`); a different provider does not."""
    a, b = _norm(pin.split("/", 1)[0]), _norm(served)
    return bool(a and b) and (a.startswith(b) or b.startswith(a))


@dataclass
class Summary:
    metrics: dict = field(default_factory=dict)
    providers: List[str] = field(default_factory=list)
    errors: int = 0
    mismatch: Optional[str] = None      # the reason, when a provider other than the pin served a request


def _billing_unknown(l: dict) -> bool:
    """True when what this request cost cannot be said: it was served (or may have been) and gave no cost. An answer the upstream
    refused with a 4xx before running anything is known to cost nothing."""
    status = (l.get("err") or {}).get("status", l.get("status", 200))
    if isinstance(status, int) and 400 <= status < 500:
        return False
    return "cost" not in l


@dataclass
class Verdict:
    """What the usage lines say about how a run ended, when that is not the agent's doing: the status to record, why, and (when a cap
    shared with other dispatchers was hit) the reason to halt the whole bench."""
    status: str
    reason: str
    halt: Optional[str] = None


# the caps more than one dispatcher spends against: hitting one stops the whole bench, not just this run
SHARED_SCOPES = ("total", "session", "week", "halt")


def is_limit(err: dict) -> bool:
    """An upstream error that says OUR money ran out: every 402, and a 403 that names the limit it hit. Both stop the whole bench. (A 402
    for the in-flight budget is transient on OpenRouter's side; the bench stops on it all the same: it never guesses which is which.)"""
    s = err.get("status")
    return s == 402 or (s == 403 and bool(err.get("limit_source")))


def search_reason(line: dict) -> str:
    """The halt reason for an answer that reports a web search: the bench never requests one, so a search means something upstream
    ran it anyway and may have billed it."""
    return (f"web search: request {line.get('req', '?')} reported {line['web_searches']} web search(es) in its usage; "
            f"the bench never requests a search (a per-search charge is outside max_price)")


def limit_reason(err: dict) -> str:
    return " ".join(["limit: HTTP", str(err.get("status")), *([err["limit_source"]] if err.get("limit_source") else []),
                     *([f"({err['message']})"] if err.get("message") else [])])


def _unrecovered(l: dict) -> Optional[str]:
    """Why an error line is capacity, not the model: a 429, a 5xx or a mid-stream error that nothing retried (the bridge marks the lines
    it re-sent as `retried`; a stream that broke after its first token cannot be re-sent)."""
    e = l.get("err") or {}
    if l.get("retried"):
        return None
    s = e.get("status")
    if s == 429:
        return f"rate_limited: Retry-After {e['retry_after']} s" if "retry_after" in e else "rate_limited: no Retry-After given"
    if isinstance(s, int) and s >= 500:
        return f"upstream {s}" + (f": {e['message']}" if e.get("message") else "")
    if e.get("midstream"):
        return " ".join(["upstream error mid-stream:", *(str(e[k]) for k in ("code", "message") if k in e)])
    return None


def verdict(lines: List[dict], status: str, lane: str = "public") -> Optional[Verdict]:
    """How the usage lines say a run really ended, when that is not the agent's doing (None: take the agent's result as it is).
    In order: our money ran out (halt the bench); the ledger refused a request (the run's own cap, or a shared one); the company lane
    got a 403/404, meaning no zero-data-retention endpoint answered (refused, never re-routed); a 429, 5xx or mid-stream error nothing
    recovered. A run that PASSED keeps its pass through all but the limit, which halts regardless: the agent survived what the
    upstream threw at it, and the pass is about the model."""
    errs = [l["err"] for l in lines if "err" in l]
    limit = next((e for e in errs if is_limit(e)), None)
    if limit:
        why = limit_reason(limit)
        return Verdict("infra_error" if status != "pass" else status, why, why)
    searched = next((l for l in lines if l.get("web_searches")), None)
    if searched:
        why = search_reason(searched)
        return Verdict("infra_error" if status != "pass" else status, why, why)
    denied = [l for l in lines if "denied" in l]
    if denied:
        first = next((l for l in denied if l.get("scope") in SHARED_SCOPES), denied[0])
        halt = first["denied"] if first.get("scope") in SHARED_SCOPES else None
        if status != "pass" or halt:
            return Verdict("infra_error" if status != "pass" else status, first["denied"], halt)
    if status == "pass":
        return None
    if lane == "company":
        e = next((e for e in errs if e.get("status") in (403, 404)), None)
        if e:
            return Verdict("refused", f"privacy: HTTP {e['status']}" + (f": {e['message']}" if e.get("message") else "")
                           + " (no zero-data-retention endpoint answered; the company lane never falls back)")
    why = next(filter(None, map(_unrecovered, lines)), None)
    return Verdict("infra_error", why) if why else None


def summarize(lines: List[dict], pin_tag: str) -> Summary:
    """The run's metrics from its usage lines (a line the bridge denied is not a request): token classes summed where any request
    carried them, `cost_usd` only when every request's cost is known."""
    sent = [l for l in lines if "denied" not in l]
    m: dict = {"requests": len(sent)}
    for key, name in (("prompt_tokens", "prompt_tokens"), ("completion_tokens", "generated_tokens"), ("reasoning_tokens", "reasoning_tokens"),
                      ("cached_tokens", "cached_tokens"), ("cache_write_tokens", "cache_write_tokens"), ("cost_upstream", "cost_usd_upstream")):
        vals = [l[key] for l in sent if key in l]
        if vals:
            m[name] = round(sum(vals), 10) if name == "cost_usd_upstream" else sum(vals)
    if any("prompt_tokens" in l or "completion_tokens" in l for l in sent):
        m["tokens_source"] = TOKENS_SOURCE
    if sent:
        if any(_billing_unknown(l) for l in sent):
            m["cost_source"] = "incomplete"
        else:
            m["cost_usd"] = round(sum(l.get("cost", 0) for l in sent), 10)
            m["cost_source"] = COST_SOURCE
    served = sorted({l["provider"] for l in sent if "provider" in l})
    bad = [p for p in served if not provider_matches(pin_tag, p)]
    return Summary(m, served, sum("err" in l for l in sent),
                   f"provider: pinned {pin_tag}, served {', '.join(bad)}" if bad else None)
