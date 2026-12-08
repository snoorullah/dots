"""matrix.toml: [[model]] x [[runtime]] x [[agent]] minus [[exclude]]. A cell is one combination."""
import fnmatch
import hashlib
import json
import string
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

PLACEHOLDERS = {"prompt", "endpoint", "model_name", "model", "port", "host", "agent_dir", "workdir",
                "max_turns", "temperature", "seed"}
TURN_COUNTERS = ("pi-json", "claude-stream-json", "none")
RUNTIME_KINDS = ("ollama", "llama-server")
PREFLIGHT_DEFAULTS = {"max_disk_util": 0.30, "ram_factor": 1.15, "max_load_per_cpu": 0.5,
                      "max_foreign_gpu_mib": 512, "window_s": 3.0, "strict": True,
                      "max_load_s": 120.0, "probe_mib": 512,
                      "settle_timeout_s": 90.0, "vram_tolerance_mib": 512}


class MatrixError(ValueError):
    pass


@dataclass
class Cell:
    id: str
    model: dict
    runtime: dict
    agent: dict
    model_name: str
    config_hash: str


@dataclass
class Matrix:
    models: List[dict]
    runtimes: List[dict]
    agents: List[dict]
    excludes: List[dict]
    preflight: dict
    sampling: dict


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
    for m in models:
        if not isinstance(m.get("names"), dict) or not m["names"]:
            raise MatrixError(f"model {m['id']}: names must map runtime id -> name or GGUF path")
        for rid in m["names"]:
            if rid not in rt_ids:
                raise MatrixError(f"model {m['id']}: names refers to unknown runtime {rid}")
    for r in runtimes:
        if r.get("kind") not in RUNTIME_KINDS:
            raise MatrixError(f"runtime {r['id']}: kind must be one of {RUNTIME_KINDS}")
        for k in ("endpoint", "health"):
            if not isinstance(r.get(k), str):
                raise MatrixError(f"runtime {r['id']}: missing {k}")
        _check_templates(f"runtime {r['id']}", [r["endpoint"], *r.get("launch", [])])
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
    return Matrix(models, runtimes, agents, excludes, {**PREFLIGHT_DEFAULTS, **d.get("preflight", {})},
                  {"temperature": 0, "seed": 42, **d.get("sampling", {})})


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
                cells.append(Cell(cid, mod, rt, ag, mod["names"][rt["id"]], _hash(cfg)))
    if patterns:
        cells = [c for c in cells if any(fnmatch.fnmatchcase(c.id, p) for p in patterns)]
        if not cells:
            raise MatrixError(f"no cell matches {patterns}")
    return cells
