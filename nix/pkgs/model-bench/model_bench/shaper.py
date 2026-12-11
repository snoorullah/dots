"""The request shaper: one pure function, body -> body, over a typed view of what the agent sent.

The bridge host applies it to every POST it forwards to OpenRouter. The agents cannot express OpenRouter's `provider` block
(pi's models.json has sampling params only; Claude Code sends plain Anthropic bodies), and they must not widen it: the cell's
pin (one endpoint, no fallback, a price ceiling), its caps and its session come from the shape file the runner wrote for this run,
and the agent's own values for those keys are discarded, not merged. Keys the shaper does not own pass through untouched.

Refused outright (Denied, never forwarded): `plugins`, a `models` fallback list, `preset`, `route`, `web_search_options`,
`mcp_servers`, `container`, `web_search`, `search_parameters`, more than one choice (`n`, `best_of`), a tool whose type is not "function", a file/image/audio
content part, and a model id with a routing suffix (:online :nitro :floor :exacto). Reasoning keys (`reasoning`,
`reasoning_effort`, `thinking`) are stripped unless the pinned endpoint lists reasoning, and clamped under the output cap if it does. Kept pure and free of I/O so every rule is a unit test.
"""
import json
from dataclasses import asdict, dataclass, field, fields
from typing import Any, Dict, Optional

from .matrix import DENIED_SUFFIXES, Lane

MAX_TOKENS = 4096        # per request: no single request may ask for more
PRICE_MARGIN = 1.10      # the provider's max_price is the pinned price plus 10%: a drift past that is refused upstream
# keys the agent may not send at all (not "overwritten": their presence means it tried to route, bill or extend the run itself)
# Web search is enabled in OpenRouter's current docs (openrouter.ai/docs/guides/features/server-tools/web-search and /plugins) by:
#   `plugins: [{id: "web"}]` (deprecated), the `:online` model suffix (deprecated), `tools: [{type: "openrouter:web_search"}]` (the
#   server tool), and `web_search_options` (the chat-completions search-context field). A provider-native search tool arrives as a
#   `tools` entry too (OpenAI `web_search`/`web_search_preview`, Anthropic `web_search_20250305`). All of these are denied: plugins,
#   web_search_options and the suffix below, every tool whose type is not function/custom, and a tool_choice of any other type.
#   `web_search` and `search_parameters` are not documented request keys; they are denied as well, as a cheap belt over the braces.
DENIED_KEYS = ("plugins", "models", "preset", "route", "web_search_options", "mcp_servers", "container", "web_search", "search_parameters")
TOOL_TYPES = ("function", "custom")            # the only tool types a request may carry (an Anthropic client tool names no type)
CHOICE_TYPES = ("auto", "none", "any", "tool", "function", "required", "custom", "allowed_tools")
# content parts that carry a file, an image or audio: each is billed per page, per image or per second beyond its text
DENIED_PARTS = ("file", "image_url", "input_audio", "image", "document", "video_url", "input_video", "audio")
# keys that ask for reasoning; they cost output tokens, so they pass only where the pinned endpoint lists `reasoning`
REASONING_KEYS = ("reasoning", "reasoning_effort", "thinking")
# keys the shape owns: whatever the agent sent for them is dropped
OWNED = ("provider", "temperature", "seed", "session_id", "usage")


class Denied(Exception):
    """The request is refused whole; the message says why and never holds the body."""


@dataclass(frozen=True)
class Shape:
    """What one run is pinned to. Written by the runner per run, read by the bridge host, kept as an artifact of the run."""
    model: str                         # the OpenRouter id the cell runs; the agent cannot pick another
    pin: str                           # the endpoint slug: provider[/variant][/region][/tier]
    lane: Lane
    quantization: Optional[str]        # the quantization the pinned endpoint serves
    price_prompt: Optional[float]      # USD per 1M tokens, the pinned endpoint's price (None only for a :free model)
    price_completion: Optional[float]
    temperature: float
    seed: Optional[int]                # None: the endpoint does not list `seed`, so none is sent
    session_id: str                    # one per run: the cache-affinity key
    max_tokens: int = MAX_TOKENS       # from the matrix's [budget]
    price_margin: float = PRICE_MARGIN
    reasoning_max_tokens: Optional[int] = None    # sent as reasoning.max_tokens where the pinned endpoint lists reasoning
    reasoning_supported: bool = False             # the pinned endpoint lists `reasoning`: only then do the agent's reasoning keys pass
    send_session_id: bool = True                  # False: no session_id goes upstream (the cache-affinity experiment's control arm; replay only)
    response_cache: bool = False                  # True: the host adds `X-OpenRouter-Cache: true` to every POST (replay only; a hit is billed 0)

    def __post_init__(self):
        if not self.model or not self.pin or not self.session_id:
            raise ValueError("model, pin and session_id are required")
        if _suffix(self.model) in DENIED_SUFFIXES:
            raise ValueError(f"model {self.model} carries a routing suffix the bench never uses")
        if not self.free and (self.price_prompt is None or self.price_completion is None):
            raise ValueError("a paid model needs price_prompt and price_completion (the max_price ceiling comes from them)")
        if self.max_tokens < 1 or self.price_margin < 1 or (self.reasoning_max_tokens is not None and self.reasoning_max_tokens < 1):
            raise ValueError("max_tokens must be >= 1, price_margin >= 1 and reasoning_max_tokens, when set, >= 1")

    @property
    def reasoning_ok(self) -> bool:
        return self.reasoning_supported or self.reasoning_max_tokens is not None

    @property
    def free(self) -> bool:
        return self.model.endswith(":free")

    def to_json(self) -> str:
        return json.dumps({**asdict(self), "lane": self.lane.value}, sort_keys=True)

    @classmethod
    def from_json(cls, text: str) -> "Shape":
        try:
            d = json.loads(text)
        except ValueError as e:
            raise ValueError(f"shape file is not JSON: {e}")
        names = {f.name for f in fields(cls)}
        if not isinstance(d, dict) or set(d) - names or any(k not in d for k in ("model", "pin", "lane", "session_id", "temperature")):
            raise ValueError("shape file must be an object with model, pin, lane, session_id, temperature and the optional pricing fields")
        try:
            d["lane"] = Lane(d["lane"])
        except ValueError:
            raise ValueError(f"shape lane must be one of {[l.value for l in Lane]}")
        for k in ("quantization", "price_prompt", "price_completion", "seed"):
            d.setdefault(k, None)
        return cls(**d)


@dataclass
class Request:
    """The agent's body as the shaper sees it: the keys it owns or refuses, typed, and everything else untouched."""
    model: Optional[str]
    max_tokens: Optional[int]
    max_completion_tokens: Optional[int]
    rest: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def parse(cls, body: Any) -> "Request":
        if not isinstance(body, dict):
            raise Denied("the request body must be a JSON object")
        for k in DENIED_KEYS:
            if k in body:
                raise Denied(f"`{k}` is not allowed: it can re-route or extend the run")
        model = body.get("model")
        if model is not None:
            if not isinstance(model, str):
                raise Denied("model must be a string")
            if _suffix(model) in DENIED_SUFFIXES:
                raise Denied(f"model suffix :{_suffix(model)} is not allowed: it changes routing or billing")
        caps = {}
        for k in ("max_tokens", "max_completion_tokens"):
            v = body.get(k)
            if k in body and (isinstance(v, bool) or not isinstance(v, int) or v < 1):
                raise Denied(f"{k} must be a positive integer")
            caps[k] = v
        for k in ("n", "best_of"):
            if k in body and (isinstance(body[k], bool) or not isinstance(body[k], int) or body[k] != 1):
                raise Denied(f"`{k}` must be 1: more than one choice multiplies the cost of a request")
        for t in body.get("tools") or []:
            if not isinstance(t, dict) or t.get("type", "function") not in TOOL_TYPES:
                raise Denied("only function tools are allowed: a server-side tool (web search, code execution, ...) is billed per use")
        tc = body.get("tool_choice")
        if isinstance(tc, dict) and tc.get("type", "function") not in CHOICE_TYPES:
            raise Denied("tool_choice may only pick a function tool: a server-side tool (web search, ...) is billed per use")
        _check_parts(body.get("messages"))
        owned = {"model", "max_tokens", "max_completion_tokens", *OWNED}
        return cls(model, caps["max_tokens"], caps["max_completion_tokens"], {k: v for k, v in body.items() if k not in owned})


def _check_parts(node: Any, depth: int = 0) -> None:
    """Refuse a file, image or audio content part anywhere in the messages (tool results nest parts, so this walks them)."""
    if depth > 8:
        raise Denied("messages are nested too deeply")
    if isinstance(node, list):
        for x in node:
            _check_parts(x, depth + 1)
    elif isinstance(node, dict):
        if node.get("type") in DENIED_PARTS:
            raise Denied(f"a `{node['type']}` content part is not allowed: files, images and audio are billed beyond their text")
        for k in ("content", "messages"):
            if k in node:
                _check_parts(node[k], depth + 1)


def _suffix(model: str) -> str:
    return model.rpartition(":")[2].lower() if ":" in model else ""


def _provider(s: Shape) -> Dict[str, Any]:
    p: Dict[str, Any] = {"only": [s.pin], "allow_fallbacks": False}
    if s.quantization:
        p["quantizations"] = [s.quantization]
    if s.lane is Lane.COMPANY:
        p["zdr"] = True
        p["data_collection"] = "deny"
    # a :free cell may never be billed; a paid one is held to its pinned price (USD per 1M tokens) plus the margin
    p["max_price"] = ({"prompt": 0, "completion": 0, "request": 0, "image": 0} if s.free
                      else {"prompt": s.price_prompt * s.price_margin, "completion": s.price_completion * s.price_margin,
                            "request": 0, "image": 0})
    return p


def shape(body: Any, spec: Shape) -> Dict[str, Any]:
    """The body to forward, or Denied. Pure: `body` is not modified and the result shares nothing with it."""
    req = Request.parse(body)
    out: Dict[str, Any] = json.loads(json.dumps(req.rest))        # a deep copy of what passes through
    out["model"] = spec.model
    if req.max_completion_tokens is not None:
        out["max_completion_tokens"] = min(req.max_completion_tokens, spec.max_tokens)
        if req.max_tokens is not None:
            out["max_tokens"] = min(req.max_tokens, spec.max_tokens)
    else:
        out["max_tokens"] = min(req.max_tokens if req.max_tokens is not None else spec.max_tokens, spec.max_tokens)
    room = min(out[k] for k in ("max_tokens", "max_completion_tokens") if k in out) - 1
    if not spec.reasoning_ok:                     # the endpoint lists no reasoning: none of the agent's reasoning keys is forwarded
        for k in REASONING_KEYS:
            out.pop(k, None)
    else:                                         # the output cap includes the reasoning, so every reasoning cap sits under it
        for k, cap in (("reasoning", "max_tokens"), ("thinking", "budget_tokens")):
            if isinstance(out.get(k), dict) and isinstance(out[k].get(cap), int):
                if room >= 1:
                    out[k][cap] = min(out[k][cap], room)
                else:
                    out.pop(k)
        if spec.reasoning_max_tokens is not None:
            out.pop("reasoning", None)
            if min(spec.reasoning_max_tokens, room) >= 1:
                out["reasoning"] = {"max_tokens": min(spec.reasoning_max_tokens, room)}
    out["temperature"] = spec.temperature
    if spec.seed is not None:
        out["seed"] = spec.seed
    if spec.send_session_id:
        out["session_id"] = spec.session_id
    out["usage"] = {"include": True}
    out["provider"] = _provider(spec)
    return out
