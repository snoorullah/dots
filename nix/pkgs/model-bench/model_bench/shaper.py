"""The request shaper: one pure function, body -> body, over a typed view of what the agent sent.

The bridge host applies it to every POST it forwards to OpenRouter. The agents cannot express OpenRouter's `provider` block
(pi's models.json has sampling params only; Claude Code sends plain Anthropic bodies), and they must not widen it: the cell's
pin (one endpoint, no fallback, a price ceiling), its caps and its session come from the shape file the runner wrote for this run,
and the agent's own values for those keys are discarded, not merged. Keys the shaper does not own pass through untouched.

Refused outright (Denied, never forwarded): `plugins`, a `models` fallback list, `preset`, `route`, and a model id with a
routing suffix (:online :nitro :floor :exacto). Kept pure and free of I/O so every rule is a unit test.
"""
import json
from dataclasses import asdict, dataclass, field, fields
from typing import Any, Dict, Optional

from .matrix import DENIED_SUFFIXES, Lane

MAX_TOKENS = 4096        # per request: no single request may ask for more
PRICE_MARGIN = 1.10      # the provider's max_price is the pinned price plus 10%: a drift past that is refused upstream
# keys the agent may not send at all (not "overwritten": their presence means it tried to route, bill or extend the run itself)
DENIED_KEYS = ("plugins", "models", "preset", "route")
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
        owned = {"model", "max_tokens", "max_completion_tokens", *OWNED}
        return cls(model, caps["max_tokens"], caps["max_completion_tokens"], {k: v for k, v in body.items() if k not in owned})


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
    p["max_price"] = ({"prompt": 0, "completion": 0} if s.free
                      else {"prompt": s.price_prompt * s.price_margin, "completion": s.price_completion * s.price_margin})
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
    if spec.reasoning_max_tokens is not None:     # the output cap includes the reasoning, so the reasoning cap sits under it
        out.pop("reasoning", None)
        room = min(out[k] for k in ("max_tokens", "max_completion_tokens") if k in out) - 1
        if min(spec.reasoning_max_tokens, room) >= 1:
            out["reasoning"] = {"max_tokens": min(spec.reasoning_max_tokens, room)}
    out["temperature"] = spec.temperature
    if spec.seed is not None:
        out["seed"] = spec.seed
    out["session_id"] = spec.session_id
    out["usage"] = {"include": True}
    out["provider"] = _provider(spec)
    return out
