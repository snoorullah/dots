"""Host-side helpers for a remote (OpenRouter) runtime: the key's own checks and the leak search.

Nothing here runs in the sandbox. The key is read from its file at the moment it is needed and never kept, logged or put
in an exception message: every error names what is wrong, never the value.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Iterable, List, Optional
from urllib.parse import quote

from .bridge import UpstreamError, key_forms, load_key_file, parse_upstream
from .ledger import Budget
from .matrix import Cell, Lane
from .preflight import KEY_LIMIT_SLACK, RemoteFacts
from .shaper import Shape

SCAN_CHUNK = 1 << 20


class KeyRefused(Exception):
    """The key must not be used."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """An authenticated request is never re-sent elsewhere: a redirect is an HTTPError, not a second request carrying the key."""

    def redirect_request(self, *a, **k):
        return None


_AUTHED = urllib.request.build_opener(_NoRedirect)


def check_key(upstream: str, key_file, insecure: bool = False, timeout: float = 15.0) -> dict:
    """GET <upstream>/v1/key with the key (host side only, never the agent) and return its `data`. A management key is refused:
    it can mint other keys, so it belongs in the user's dashboard and never on the bench path. An answer that cannot be read
    refuses too, rather than assuming the key is an ordinary one."""
    try:
        key = load_key_file(str(key_file))
        up = parse_upstream(upstream, key, insecure)
    except UpstreamError as e:
        raise KeyRefused(str(e))
    url = f"{'https' if up.tls else 'http'}://{up.host}:{up.port}{up.prefix}/v1/key"
    request = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}", "Accept": "application/json"})
    try:
        with _AUTHED.open(request, timeout=timeout) as r:
            data = json.loads(r.read(1 << 20))["data"]
        if not isinstance(data, dict):
            raise ValueError("data is not an object")
    except urllib.error.HTTPError as e:
        raise KeyRefused(f"the key's own limits cannot be read: HTTP {e.code}")
    except (OSError, ValueError, KeyError) as e:
        raise KeyRefused(f"the key's own limits cannot be read: {e.__class__.__name__}")
    if data.get("is_management_key") or data.get("is_provisioning_key"):
        raise KeyRefused("this is a management key: refused. It can mint other keys, so it stays in the dashboard; use an ordinary, capped key")
    return data


def scan_artifacts(key_file, roots: Iterable) -> List[Path]:
    """The files under `roots` (files or directories; a missing one is skipped) that hold the key, raw or as base64. Returns
    paths only. Symlinks are not followed: the agent could point one anywhere."""
    forms = key_forms(load_key_file(str(key_file)))
    keep = max(len(f) for f in forms) - 1
    hits: List[Path] = []
    for root in map(Path, roots):
        files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file() and not p.is_symlink()) if root.is_dir() else []
        for f in files:
            try:
                with open(f, "rb") as fh:
                    tail = b""
                    while chunk := fh.read(SCAN_CHUNK):
                        window = tail + chunk
                        if any(x in window for x in forms):
                            hits.append(f)
                            break
                        tail = window[-keep:] if keep else b""
            except OSError:
                continue
    return hits


def holds_key(key_file, data: bytes) -> bool:
    """True when `data` holds the key, raw or as base64."""
    return any(f in data for f in key_forms(load_key_file(str(key_file))))


def _origin(cfg: dict) -> str:
    u = urllib.parse.urlsplit(cfg["upstream"])
    return f"{u.scheme}://{u.netloc}{u.path.rstrip('/')}"


def _public_get(url: str, timeout: float = 15.0):
    """The parsed JSON of an unauthenticated GET, or None when it cannot be read (no key is sent)."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=timeout) as r:
            return json.loads(r.read(8 << 20))
    except (OSError, ValueError):
        return None


def fetch_endpoints(cfg: dict, model_id: str) -> Optional[List[dict]]:
    """The public per-endpoint listing for a model (tag, quantization, pricing, ...), or None when it cannot be read."""
    base, _, variant = model_id.partition(":")
    if variant != "free":       # the base model's listing is its paid endpoints; only `:free` has a listing of its own (any other suffix is denied)
        variant = ""
    d = _public_get(f"{_origin(cfg)}/v1/models/{quote(base, safe='/')}{':free' if variant else ''}/endpoints")
    eps = d.get("data", {}).get("endpoints") if isinstance(d, dict) and isinstance(d.get("data"), dict) else None
    return [e for e in eps if isinstance(e, dict)] if isinstance(eps, list) else None


def fetch_zdr_tags(cfg: dict) -> Optional[set]:
    """The endpoint tags on the zero-data-retention list, or None when it cannot be read."""
    d = _public_get(f"{_origin(cfg)}/v1/endpoints/zdr")
    rows = d.get("data") if isinstance(d, dict) else None
    return {r["tag"] for r in rows if isinstance(r, dict) and isinstance(r.get("tag"), str)} if isinstance(rows, list) else None


def key_data(cell: Cell) -> dict:
    """The key's own `data` (limit, remaining, usage, free-tier quota), read host side with the key. KeyRefused when it cannot be read or
    is a management key."""
    cfg = cell.runtime
    path = os.environ.get(cfg["key_env"])
    if not path:
        raise KeyRefused(f"{cfg['key_env']} is not set: it must hold the path of the key file")
    return check_key(cfg["upstream"], path, bool(cfg.get("insecure_upstream", False)))


def fetch_generation_cost(cfg: dict, key_file, gen: str, timeout: float = 15.0) -> Optional[float]:
    """What OpenRouter charged for one generation (`total_cost`, USD), read host side with the key: the way an aborted or cost-less
    request is settled. None when it cannot be read; the request then stays charged at its reservation."""
    try:
        key = load_key_file(str(key_file))
        up = parse_upstream(cfg["upstream"], key, bool(cfg.get("insecure_upstream", False)))
        url = f"{'https' if up.tls else 'http'}://{up.host}:{up.port}{up.prefix}/v1/generation?id={quote(gen, safe='')}"
        request = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}", "Accept": "application/json"})
        with _AUTHED.open(request, timeout=timeout) as r:
            cost = json.loads(r.read(1 << 20))["data"]["total_cost"]
    except (UpstreamError, OSError, ValueError, KeyError, TypeError):      # urllib.error.HTTPError (a refused redirect) is an OSError
        return None
    return float(cost) if isinstance(cost, (int, float)) and not isinstance(cost, bool) and cost >= 0 else None


def gather(cell: Cell, sandbox, binds=(), budget: Optional[Budget] = None) -> RemoteFacts:
    """Read what a remote cell's preflight decides on. Host side only; the key file is read here and nowhere else."""
    cfg, rid = cell.runtime, cell.runtime["id"]
    insecure = bool(cfg.get("insecure_upstream", False))
    key_env = cfg["key_env"]
    path = os.environ.get(key_env)
    problem, remaining, usage, limit = None, None, None, None
    if not path:
        problem = f"{key_env} is not set: it must hold the path of the key file"
    else:
        problem = sandbox.key_path_problem(Path(path), binds)
        if problem is None:
            try:
                info = check_key(cfg["upstream"], path, insecure)
                remaining = info.get("limit_remaining")
                usage = info.get("usage")
                limit = info.get("limit")
            except KeyRefused as e:
                problem = str(e)
    endpoints = fetch_endpoints(cfg, cell.model_name)
    pin = cell.model["endpoint_tag"][rid]
    hit = next((e for e in endpoints or [] if e.get("tag") == pin), {})
    price = cell.model.get("price_per_m", {}).get(rid)
    return RemoteFacts(pinned_price=(price["prompt"], price["completion"]) if price else None,
                       price_drift_pct=budget.price_drift_pct if budget else 10.0,
                       reasoning_supported="reasoning" in (hit.get("supported_parameters") or []),
                       key_usage=float(usage) if isinstance(usage, (int, float)) and not isinstance(usage, bool) else None,
                       lane=cell.lane, free=cell.model_name.endswith(":free"), pin_tag=pin,
                       quant=cell.model.get("quant"), key_problem=problem,
                       key_limit_remaining=float(remaining) if isinstance(remaining, (int, float)) else None,
                       key_limit=float(limit) if isinstance(limit, (int, float)) and not isinstance(limit, bool) else None,
                       key_limit_max=budget.total_usd + KEY_LIMIT_SLACK if budget else None,
                       endpoints=endpoints, zdr_tags=fetch_zdr_tags(cfg) if cell.lane is Lane.COMPANY else None,
                       sandbox=sandbox.verdict(), seed_supported="seed" in (hit.get("supported_parameters") or []))


def shape_for(cell: Cell, sampling: dict, session_id: str, seed_supported: bool, budget: Optional[Budget] = None,
              reasoning_supported: bool = False) -> Shape:
    """The per-run pin the bridge host applies: this cell's model, endpoint, lane and price, this run's session, the sampling
    the matrix asks for (the seed only where the endpoint honours one) and the token caps of the [budget] (the reasoning cap only
    where the endpoint lists reasoning)."""
    caps = {"max_tokens": budget.max_tokens, "reasoning_max_tokens": budget.reasoning_max_tokens if reasoning_supported else None} if budget else {}
    caps["reasoning_supported"] = reasoning_supported
    rid = cell.runtime["id"]
    price = cell.model.get("price_per_m", {}).get(rid, {})
    return Shape(model=cell.model_name, pin=cell.model["endpoint_tag"][rid], lane=cell.lane, quantization=cell.model.get("quant"),
                 price_prompt=price.get("prompt"), price_completion=price.get("completion"),
                 temperature=float(sampling["temperature"]), seed=int(sampling["seed"]) if seed_supported else None, session_id=session_id, **caps)
