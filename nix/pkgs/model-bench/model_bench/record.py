"""The run record: one JSON object per run, appended to runs.jsonl, schema-versioned.

The house rule is enforced here, not hoped for: a value the bench could not measure is ABSENT.
validate_record rejects null anywhere, so no code path can write "unknown" as a number or a null.
"""
import fcntl
import json
import os
import re
import secrets
import time
from pathlib import Path
from typing import List

from . import SCHEMA_VERSION

STATUSES = ("pass", "fail_gate", "fail_scope", "timeout", "agent_error", "infra_error", "refused")
ROUTE_CODES = ("chosen", "local_ok", "gpu_held", "load_avg", "ram", "disk", "ollama_down", "no_local_cell", "local_failed", "sandbox", "other")
TASK_KINDS = ("fix", "test", "refactor", "boilerplate", "docs", "summary", "other")
TASK_REF = re.compile(r"[A-Za-z0-9:_.#-]{1,64}")
TOP = ("v", "run_id", "ts", "task_id", "task_hash", "base", "stack", "env", "preflight", "outcome", "metrics", "artifacts")


class RecordError(ValueError):
    pass


def new_run_id() -> str:
    return time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()) + "-" + secrets.token_hex(4)


def _nulls(o, path=""):
    if o is None:
        yield path or "<root>"
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from _nulls(v, f"{path}.{k}" if path else k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _nulls(v, f"{path}[{i}]")


def _num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0


def _job_problems(r: dict) -> List[str]:
    """The job fields of a delegate record are optional (old rows lack them) but typed when present."""
    bad = []
    if "job_id" in r and not (isinstance(r["job_id"], str) and r["job_id"]):
        bad.append("job_id must be a non-empty string")
    if "attempt" in r and not (isinstance(r["attempt"], int) and not isinstance(r["attempt"], bool) and r["attempt"] >= 1):
        bad.append("attempt must be an int >= 1")
    if "sess" in r and not isinstance(r["sess"], str):
        bad.append("sess must be a string")
    if "queue_wait_s" in r and not _num(r["queue_wait_s"]):
        bad.append("queue_wait_s must be a non-negative number")
    if "route_reason_code" in r and r["route_reason_code"] not in ROUTE_CODES:
        bad.append(f"route_reason_code must be one of {ROUTE_CODES}")
    if "task_kind" in r and r["task_kind"] not in TASK_KINDS:
        bad.append(f"task_kind must be one of {TASK_KINDS}")
    if "task_ref" in r and not (isinstance(r["task_ref"], str) and TASK_REF.fullmatch(r["task_ref"])):
        bad.append("task_ref must match [A-Za-z0-9:_.#-]{1,64}")
    return bad


def validate_record(r: dict) -> None:
    problems: List[str] = []
    for k in TOP:
        if k not in r:
            problems.append(f"missing {k}")
    if problems:
        raise RecordError("; ".join(problems))
    if r.get("kind", "delegate") != "delegate":
        problems.append("kind may only be delegate")
    if r.get("kind") == "delegate" and not (isinstance(r.get("prompt_sha256"), str) and len(r["prompt_sha256"]) == 64):
        problems.append("a delegate record needs prompt_sha256 (the prompt itself is never recorded)")
    if r["v"] != SCHEMA_VERSION:
        problems.append(f"v must be {SCHEMA_VERSION}")
    nulls = list(_nulls(r))
    if nulls:
        problems.append(f"null at {nulls} (an unmeasured value is absent, not null)")
    for k, val in r["metrics"].items():
        if k.endswith("_source"):
            if not isinstance(val, str):
                problems.append(f"metrics.{k} must be a string")
        elif isinstance(val, bool) or not isinstance(val, (int, float)) or val < 0:
            problems.append(f"metrics.{k} must be a non-negative number")
    sbx = r["stack"].get("sandbox")
    if sbx is not None:
        if not isinstance(sbx, dict) or not set(sbx) <= {"tool", "version", "profile_hash"} or not all(isinstance(v, str) for v in sbx.values()):
            problems.append("stack.sandbox may only hold string tool, version, profile_hash")
        elif "profile_hash" in sbx and len(sbx["profile_hash"]) != 64:
            problems.append("stack.sandbox.profile_hash must be a sha256 hex digest")
    vet = r["stack"].get("vet")
    if vet is not None:
        if (not isinstance(vet, dict) or not isinstance(vet.get("ok"), bool) or not isinstance(vet.get("findings"), list)
                or not all(isinstance(x, str) for x in vet["findings"]) or not isinstance(vet.get("sha256"), str)):
            problems.append("stack.vet needs ok (bool), findings (list of strings) and sha256")
        elif vet["ok"] == bool(vet["findings"]):
            problems.append("stack.vet.ok must be true exactly when findings is empty")
    if r.get("kind") == "delegate":
        problems.extend(_job_problems(r))
    o, pf = r["outcome"], r["preflight"]
    st = o.get("status")
    if st not in STATUSES:
        problems.append(f"outcome.status {st!r} not in {STATUSES}")
    if not isinstance(pf.get("ok"), bool) or not isinstance(pf.get("reasons"), list):
        problems.append("preflight needs ok (bool) and reasons (list)")
    for k in ("gates", "scope_violations"):
        if not isinstance(o.get(k), list):
            problems.append(f"outcome.{k} must be a list")
    if not isinstance(o.get("diff_lines"), int):
        problems.append("outcome.diff_lines must be an int")
    if not problems:
        delegate = r.get("kind") == "delegate"      # an ad-hoc run has no task gate: a pass without gates is a run that finished with a diff
        if st == "pass" and (any(g.get("exit") != 0 for g in o["gates"]) or (not o["gates"] and not delegate)):
            problems.append("status pass needs every gate to have exited 0")
        if st == "pass" and o["scope_violations"]:
            problems.append("status pass forbids scope violations")
        if st == "fail_scope" and not o["scope_violations"]:
            problems.append("status fail_scope needs a scope violation")
        if st == "refused" and (pf["ok"] or not pf["reasons"]):
            problems.append("status refused needs preflight.ok false and reasons")
    if problems:
        raise RecordError("; ".join(problems))


def append_record(path: Path, r: dict) -> None:
    """Validate, then append exactly one line under an exclusive lock. An invalid record is never written."""
    validate_record(r)
    path.parent.mkdir(parents=True, exist_ok=True)
    line = (json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n").encode()
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        os.write(fd, line)
        os.fsync(fd)
    finally:
        os.close(fd)


def read_records(path: Path) -> List[dict]:
    if not path.exists():
        return []
    out = []
    for n, line in enumerate(path.read_text().splitlines(), 1):
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError as e:
            raise RecordError(f"{path} line {n}: {e}")
    return out
