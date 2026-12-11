"""matrix.toml: [[model]] x [[runtime]] x [[agent]] minus [[exclude]]. A cell is one combination."""
import fnmatch
import hashlib
import json
import os
import re
import string
import tomllib
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional
from urllib.parse import urlsplit

from .ledger import Budget

PLACEHOLDERS = {"prompt", "endpoint", "model_name", "model", "port", "host", "agent_dir", "workdir",
                "max_turns", "temperature", "seed"}
TURN_COUNTERS = ("pi-json", "claude-stream-json", "none")
RUNTIME_KINDS = ("ollama", "llama-server", "openrouter")
REMOTE_KINDS = ("openrouter",)     # the runtime lives off this machine: no GGUF, no VRAM, no disk reading, the bridge holds a key
_SLUG = re.compile(r"[a-z0-9][a-z0-9._-]*(/[a-z0-9][a-z0-9._-]*)*")
PREFLIGHT_DEFAULTS = {"max_disk_util": 0.30, "ram_factor": 1.15, "max_load_per_cpu": 0.5,
                      "max_foreign_gpu_mib": 512, "window_s": 3.0, "strict": True,
                      "max_load_s": 120.0, "probe_mib": 512,
                      "settle_timeout_s": 90.0, "vram_tolerance_mib": 512}


class MatrixError(ValueError):
    pass


# Model-id suffixes that change routing or billing (web search, throughput/price sorting, tool-call tuning). The shaper refuses
# them in a request and a cell may not name them: a pinned, priced run must not be re-routed by a suffix.
# a model entry may carry `reserve = "<rule>"`: `delegate` uses it for work only when the rule holds (benching it is never gated)
RESERVE_RULES = ("claude-weekly-90",)
DENIED_SUFFIXES = ("online", "nitro", "floor", "exacto")


class Lane(str, Enum):
    """Where a remote cell's prompts may go. `public` is for public repos only. `company` forces zero data retention and
    refuses to fall back to anything else (see shaper.py and preflight.decide_remote). Every remote cell declares one."""
    PUBLIC = "public"
    COMPANY = "company"


@dataclass
class Cell:
    id: str
    model: dict
    runtime: dict
    agent: dict
    model_name: str
    config_hash: str
    lane: Optional[Lane] = None     # remote cells only


@dataclass
class Matrix:
    models: List[dict]
    runtimes: List[dict]
    agents: List[dict]
    excludes: List[dict]
    preflight: dict
    sampling: dict
    budget: Optional[Budget] = None      # the spend caps: a remote cell is refused without them
    twins: Dict[str, str] = field(default_factory=dict)    # local model id -> the cloud model id that hosts the same model (`delegate` routes by it)


def _check_pins(m: dict, kinds: dict) -> None:
    """A GGUF is loaded only after `vet`, and vet needs the sha256 pinned here: no pin, no cell."""
    for field, rx, what in (("sha256", r"[0-9a-f]{64}", "64 hex digits (lowercase sha256)"),
                            ("chat_template_sha256", r"[0-9a-f]{16,64}", "16 to 64 lowercase hex digits (a prefix of the template's sha256)")):
        pins = m.get(field, {})
        if not isinstance(pins, dict):
            raise MatrixError(f"model {m['id']}: {field} must map runtime id -> hex")
        for rid, v in pins.items():
            if rid not in m["names"]:
                raise MatrixError(f"model {m['id']}: {field} names runtime {rid}, which has no name for this model")
            if not isinstance(v, str) or not re.fullmatch(rx, v):
                raise MatrixError(f"model {m['id']}: {field}.{rid} must be {what}")
    for rid in m["names"]:
        if kinds.get(rid) == "llama-server" and rid not in m.get("sha256", {}):
            raise MatrixError(f"model {m['id']}: a GGUF for runtime {rid} needs sha256 = {{ {rid} = \"...\" }} (vet refuses an unpinned file)")


def _check_remote_model(m: dict, kinds: dict) -> None:
    """A model reachable on an openrouter runtime carries its pin (endpoint_tag), its price (unless it is a :free id) and its
    lane. No pin, no price or no lane: no cell. The same tables on a local runtime would mean nothing, so they are refused."""
    for field in ("endpoint_tag", "lane", "price_per_m"):
        t = m.get(field, {})
        if not isinstance(t, dict):
            raise MatrixError(f"model {m['id']}: {field} must map runtime id -> value")
        for rid in t:
            if kinds.get(rid) not in REMOTE_KINDS:
                raise MatrixError(f"model {m['id']}: {field} names runtime {rid}, which is not a remote runtime")
    for rid, name in m["names"].items():
        if kinds.get(rid) not in REMOTE_KINDS:
            continue
        tag = m.get("endpoint_tag", {}).get(rid)
        if not isinstance(tag, str) or not _SLUG.fullmatch(tag):
            raise MatrixError(f"model {m['id']}: endpoint_tag.{rid} must be the pinned endpoint slug, like provider/variant (lowercase)")
        lane = m.get("lane", {}).get(rid)
        if lane not in {l.value for l in Lane}:
            raise MatrixError(f"model {m['id']}: lane.{rid} must be one of {[l.value for l in Lane]} (no default: declare where the prompts may go)")
        if name.rpartition(":")[2].lower() in DENIED_SUFFIXES:
            raise MatrixError(f"model {m['id']}: {name} carries a routing suffix the bench never uses ({', '.join(':' + x for x in DENIED_SUFFIXES)})")
        free = name.endswith(":free")
        if free and lane == Lane.COMPANY.value:
            raise MatrixError(f"model {m['id']}: a company-lane cell cannot use a free model ({name}): free endpoints may keep and train on prompts")
        price = m.get("price_per_m", {}).get(rid)
        if price is None and not free:
            raise MatrixError(f"model {m['id']}: price_per_m.{rid} = {{ prompt = .., completion = .. }} (USD per 1M tokens) is required for a paid model")
        if price is not None and (not isinstance(price, dict) or set(price) != {"prompt", "completion"}
                                  or any(isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0 for v in price.values())):
            raise MatrixError(f"model {m['id']}: price_per_m.{rid} must be {{ prompt = N, completion = N }} with non-negative numbers")


def _check_remote_runtime(r: dict) -> None:
    if "launch" in r:
        raise MatrixError(f"runtime {r['id']}: an openrouter runtime has no launch (nothing runs on this machine)")
    up = r.get("upstream")
    if not isinstance(up, str):
        raise MatrixError(f"runtime {r['id']}: openrouter needs upstream (https://HOST[/PREFIX])")
    u = urlsplit(up)
    insecure = r.get("insecure_upstream", False)
    if u.scheme not in ("http", "https") or not u.hostname or u.query or u.fragment or u.username:
        raise MatrixError(f"runtime {r['id']}: upstream must be https://HOST[/PREFIX] with no query or credentials")
    if u.scheme == "http" and not (insecure is True and u.hostname in ("127.0.0.1", "localhost", "::1")):
        raise MatrixError(f"runtime {r['id']}: upstream must be https (insecure_upstream = true allows plain http to a loopback host only, for tests)")
    if insecure and u.scheme == "https":
        raise MatrixError(f"runtime {r['id']}: insecure_upstream only applies to a plain-http loopback upstream")
    env = r.get("key_env")
    if not isinstance(env, str):
        raise MatrixError(f"runtime {r['id']}: openrouter needs key_env, the NAME of the variable that holds the key file's path")
    if not re.fullmatch(r"[A-Z_][A-Z0-9_]*_KEY_FILE", env):
        raise MatrixError(f"runtime {r['id']}: key_env must be a variable NAME ending in _KEY_FILE (never a key or a path)")
    t = r.get("request_timeout_s", 600)
    if isinstance(t, bool) or not isinstance(t, (int, float)) or t <= 0:
        raise MatrixError(f"runtime {r['id']}: request_timeout_s must be a positive number")


def gguf_pins(m: Matrix) -> Dict[Path, dict]:
    """GGUF path -> {"sha256", "template"?} for every llama-server model in the matrix."""
    kinds = {r["id"]: r["kind"] for r in m.runtimes}
    out: Dict[Path, dict] = {}
    for mod in m.models:
        for rid, name in mod["names"].items():
            if kinds[rid] == "llama-server":
                pin = {"sha256": mod["sha256"][rid]}
                if rid in mod.get("chat_template_sha256", {}):
                    pin["template"] = mod["chat_template_sha256"][rid]
                out[Path(os.path.expanduser(name))] = pin
    return out


def _fields(tpl: str):
    return {f for _, f, _, _ in string.Formatter().parse(tpl) if f}


def _check_templates(where: str, items) -> None:
    for t in items:
        bad = _fields(t) - PLACEHOLDERS
        if bad:
            raise MatrixError(f"{where}: unknown placeholder {sorted(bad)} in {t!r}")


def load_matrix(path: Path) -> Matrix:
    try:
        d = tomllib.loads(Path(path).read_text())
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise MatrixError(f"cannot read {path}: {e}")
    models, runtimes, agents = d.get("model", []), d.get("runtime", []), d.get("agent", [])
    for kind, items in (("model", models), ("runtime", runtimes), ("agent", agents)):
        if not items:
            raise MatrixError(f"no [[{kind}]] entries")
        ids = [i.get("id") for i in items]
        if any(not isinstance(i, str) or not i for i in ids):
            raise MatrixError(f"every [[{kind}]] needs an id")
        if len(set(ids)) != len(ids):
            raise MatrixError(f"duplicate {kind} id in {ids}")
    rt_ids = {r["id"] for r in runtimes}
    kinds = {r["id"]: r.get("kind") for r in runtimes}
    for m in models:
        if not isinstance(m.get("names"), dict) or not m["names"]:
            raise MatrixError(f"model {m['id']}: names must map runtime id -> name or GGUF path")
        for rid in m["names"]:
            if rid not in rt_ids:
                raise MatrixError(f"model {m['id']}: names refers to unknown runtime {rid}")
        _check_pins(m, kinds)
        _check_remote_model(m, kinds)
    by_id = {m["id"]: m for m in models}
    for m in models:
        if m.get("reserve") not in (None, *RESERVE_RULES):
            raise MatrixError(f"model {m['id']}: reserve must be one of {RESERVE_RULES}")
        t = m.get("twin_of")
        if t is not None and (t not in by_id or t == m["id"]):
            raise MatrixError(f"model {m['id']}: twin_of {t!r} must be the id of another model")
        if t is not None and by_id[t].get("twin_of"):
            raise MatrixError(f"model {m['id']}: twin_of {t!r} is itself an edited model; the control must be unedited")
    for r in runtimes:
        if r.get("kind") not in RUNTIME_KINDS:
            raise MatrixError(f"runtime {r['id']}: kind must be one of {RUNTIME_KINDS}")
        for k in ("endpoint", "health"):
            if not isinstance(r.get(k), str):
                raise MatrixError(f"runtime {r['id']}: missing {k}")
        _check_templates(f"runtime {r['id']}", [r["endpoint"], *r.get("launch", [])])
        if r["kind"] in REMOTE_KINDS:
            _check_remote_runtime(r)
        if r["kind"] == "llama-server":
            launch = r.get("launch")
            if not launch or "{model}" not in " ".join(launch):
                raise MatrixError(f"runtime {r['id']}: launch must contain {{model}} (the runtime loads one model)")
    for a in agents:
        if not a.get("launch") or not all(isinstance(x, str) for x in a["launch"]):
            raise MatrixError(f"agent {a['id']}: launch must be a non-empty argv template")
        if a.get("turns", "none") not in TURN_COUNTERS:
            raise MatrixError(f"agent {a['id']}: turns must be one of {TURN_COUNTERS}")
        if not all(isinstance(x, str) for x in a.get("ro_paths", [])):
            raise MatrixError(f"agent {a['id']}: ro_paths must be a list of paths")
        _check_templates(f"agent {a['id']}", [*a["launch"], *a.get("env", {}).values(), *a.get("version_argv", []), *a.get("ro_paths", [])])
    ids = {"model": {m["id"] for m in models}, "runtime": rt_ids, "agent": {a["id"] for a in agents}}
    excludes = d.get("exclude", [])
    for e in excludes:
        for k, v in e.items():
            if k in ids and v not in ids[k]:
                raise MatrixError(f"exclude names unknown {k} {v}")
        if not any(k in ids for k in e):
            raise MatrixError(f"exclude {e} names no model, runtime or agent")
    budget = None
    if "budget" in d:
        try:
            budget = Budget.from_table(d["budget"])
        except ValueError as e:
            raise MatrixError(str(e))
    twins = d.get("twins", {})
    if not isinstance(twins, dict) or not all(isinstance(k, str) and isinstance(v, str) and k and v for k, v in twins.items()):
        raise MatrixError("[twins] must map a local model id to a cloud model id (both strings)")
    return Matrix(models, runtimes, agents, excludes, {**PREFLIGHT_DEFAULTS, **d.get("preflight", {})},
                  {"temperature": 0, "seed": 42, **d.get("sampling", {})}, budget, dict(twins))


def _hash(cell: dict) -> str:
    return hashlib.sha256(json.dumps(cell, sort_keys=True).encode()).hexdigest()


def expand(m: Matrix, patterns: Optional[List[str]] = None) -> List[Cell]:
    cells = []
    for mod in m.models:
        for rt in m.runtimes:
            if rt["id"] not in mod["names"]:
                continue
            for ag in m.agents:
                if any(all(e.get(k) == v for k, v in (("model", mod["id"]), ("runtime", rt["id"]), ("agent", ag["id"])) if k in e)
                       for e in m.excludes):
                    continue
                cid = f"{mod['id']}/{rt['id']}/{ag['id']}"
                cfg = {"model": mod, "runtime": rt, "agent": ag, "sampling": m.sampling}
                name = mod["names"][rt["id"]]
                if rt["kind"] == "llama-server":
                    name = os.path.expanduser(name)       # a GGUF path may start with ~ (no home directory in a public file)
                lane = Lane(mod["lane"][rt["id"]]) if rt["kind"] in REMOTE_KINDS else None
                cells.append(Cell(cid, mod, rt, ag, name, _hash(cfg), lane))
    if patterns:
        cells = [c for c in cells if any(fnmatch.fnmatchcase(c.id, p) for p in patterns)]
        if not cells:
            raise MatrixError(f"no cell matches {patterns}")
    return cells
