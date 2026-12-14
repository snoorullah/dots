"""The outcome log: what the user did with each delegate run's diff, appended to delegate-outcomes.jsonl.

A delegate run hands back a diff and never applies it; this log records the verdict afterwards: applied, edited,
discarded, or unknown once a job has been open for more than AGE_HOURS with no verdict. Same house rule as record.py:
a value that could not be measured is ABSENT from the row, never null. One JSON object per line, keys sorted,
compact separators, appended under an exclusive lock.
"""
import datetime
import fcntl
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import record

DISPOSITIONS = ("applied", "edited", "discarded", "unknown")
BYS = ("cli", "scan", "age")
AGE_HOURS = 24
SCAN_COMMITS = 500
DELEGATED_BY = re.compile(r"Delegated-by:\s*model-bench\s+([0-9]{8}T[0-9]{6}Z-[0-9a-f]{8})(?:\s+\(\S+\))?")
SHA = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
REQUIRED = ("v", "run_id", "job_id", "disposition", "ts", "by")
PATCH_SHA = re.compile(r"[0-9a-fA-F]{40}|[0-9a-fA-F]{64}")
COMMIT = re.compile(r"[0-9a-fA-F]{7,64}")
ESCALATED_TO = re.compile(r"[A-Za-z0-9._:/@+-]{1,80}")


class OutcomeError(ValueError):
    pass


def validate_row(row: dict) -> None:
    """Every problem at once, joined with "; ": an invalid row is never written."""
    problems: List[str] = []
    if not isinstance(row, dict):
        raise OutcomeError("row must be a dict")
    for k in REQUIRED:
        if k not in row:
            problems.append(f"missing {k}")
    extra = sorted(set(row) - set(REQUIRED) - {"applied_patch_sha", "commit", "edited_lines", "escalated_to"})
    if extra:
        problems.append(f"unknown key(s) {extra}")
    nulls = sorted(k for k, v in row.items() if v is None)
    if nulls:
        problems.append(f"null at {nulls} (an unmeasured value is absent, not null)")
    if "v" in row and (isinstance(row["v"], bool) or row["v"] != 1):
        problems.append("v must be 1")
    for k in ("run_id", "job_id"):
        if k in row and not (isinstance(row[k], str) and row[k]):
            problems.append(f"{k} must be a non-empty string")
    if "disposition" in row and row["disposition"] not in DISPOSITIONS:
        problems.append(f"disposition must be one of {DISPOSITIONS}")
    if "ts" in row and (isinstance(row["ts"], bool) or not isinstance(row["ts"], int) or row["ts"] < 0):
        problems.append("ts must be an int >= 0")
    if "by" in row and row["by"] not in BYS:
        problems.append(f"by must be one of {BYS}")
    if "applied_patch_sha" in row and not (isinstance(row["applied_patch_sha"], str) and PATCH_SHA.fullmatch(row["applied_patch_sha"])):
        problems.append("applied_patch_sha must be a 40 or 64 char hex digest")
    if "commit" in row and not (isinstance(row["commit"], str) and COMMIT.fullmatch(row["commit"])):
        problems.append("commit must be a 7-64 char hex digest")
    if "edited_lines" in row and (isinstance(row["edited_lines"], bool) or not isinstance(row["edited_lines"], int) or row["edited_lines"] < 0):
        problems.append("edited_lines must be an int >= 0")
    if "escalated_to" in row and not (isinstance(row["escalated_to"], str) and ESCALATED_TO.fullmatch(row["escalated_to"])):
        problems.append("escalated_to must match [A-Za-z0-9._:/@+-]{1,80}")
    if problems:
        raise OutcomeError("; ".join(problems))


def append_outcome(path: Path, row: dict) -> None:
    """Validate, then append exactly one line under an exclusive lock. An invalid row is never written."""
    validate_row(row)
    path.parent.mkdir(parents=True, exist_ok=True)
    line = (json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n").encode()
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        os.write(fd, line)
        os.fsync(fd)
    finally:
        os.close(fd)


def read_outcomes(path: Path) -> List[dict]:
    """Oldest first. A missing file is an empty log; a malformed line is skipped, never raised on."""
    if not path.exists():
        return []
    out = []
    for line in path.read_text().splitlines():
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(row, dict):
            out.append(row)
    return out


def latest_by_run(rows: List[dict]) -> Dict[str, dict]:
    """The last row per run_id, in the order the rows were given."""
    latest: Dict[str, dict] = {}
    for row in rows:
        rid = row.get("run_id")
        if rid:
            latest[rid] = row
    return latest


def delegate_runs(runs_path: Path) -> List[dict]:
    return [r for r in record.read_records(runs_path) if r.get("kind") == "delegate"]


def patch_id(diff_path: Path) -> Optional[str]:
    """`git patch-id --stable` over the diff's bytes: the stable identity of the change, or None when there is none."""
    p = Path(diff_path)
    try:
        data = p.read_bytes()
    except OSError:
        return None
    if not data:
        return None
    out = _git(["git", "patch-id", "--stable"], input=data)
    tokens = (out or b"").decode(errors="replace").split()
    return tokens[0] if tokens else None


def needs_outcome(run: dict) -> bool:
    """A delegate run whose gates passed and handed back files is waiting for a verdict."""
    o = run.get("outcome") or {}
    return o.get("status") == "pass" and bool(o.get("files"))


def run_ts(run: dict) -> Optional[int]:
    """Unix seconds from the run's `2026-12-14T12:00:00Z` timestamp; None when it cannot be parsed."""
    ts = run.get("ts")
    if not isinstance(ts, str):
        return None
    try:
        dt = datetime.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return None
    return int(dt.replace(tzinfo=datetime.timezone.utc).timestamp())


def record_result(run_id: str, disposition: str, *, runs_path: Path, out_path: Path, commit: Optional[str] = None,
                  edited_lines: Optional[int] = None, escalated_to: Optional[str] = None, by: str = "cli",
                  now: Optional[float] = None) -> dict:
    """Record what happened to one delegate run's diff and append the row; returns the row that was written."""
    if disposition not in DISPOSITIONS:
        raise OutcomeError(f"disposition {disposition!r} not in {DISPOSITIONS}")
    run = next((r for r in delegate_runs(runs_path) if r.get("run_id") == run_id), None)
    if run is None:
        raise OutcomeError(f"no delegate run {run_id}")
    row = {"v": 1, "run_id": run_id, "job_id": run.get("job_id", run_id), "disposition": disposition,
           "ts": int(now or time.time()), "by": by}
    if disposition in ("applied", "edited"):
        diff = (run.get("artifacts") or {}).get("diff")
        if diff and Path(diff).exists():
            pid = patch_id(Path(diff))
            if pid:
                row["applied_patch_sha"] = pid
    if disposition == "edited" and edited_lines is not None:
        row["edited_lines"] = edited_lines
    if commit is not None:
        row["commit"] = commit
    if escalated_to is not None:
        row["escalated_to"] = escalated_to
    append_outcome(out_path, row)
    return row


def _clean_env() -> Dict[str, str]:
    """A git environment that reads no repo-external config: no system or global file, an empty HOME."""
    home = tempfile.mkdtemp(prefix="mb-git-home.")
    env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": home, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null",
           "GIT_TERMINAL_PROMPT": "0", "LC_ALL": "C"}
    return env


def _git(argv: List[str], input: Optional[bytes] = None) -> Optional[bytes]:
    """Run git, never through a shell, in a clean environment; stdout bytes on success, None on any failure."""
    env = _clean_env()
    try:
        r = subprocess.run(argv, capture_output=True, timeout=30, input=input, env=env)
    except (OSError, subprocess.TimeoutExpired):
        return None
    finally:
        shutil.rmtree(env["HOME"], ignore_errors=True)
    return r.stdout if r.returncode == 0 else None


def commit_signals(repo: Path, since_ts: int) -> Tuple[Dict[str, str], Dict[str, str], Dict[str, str]]:
    """(by_trailer, by_patch, commit_pid): run_id -> commit sha from the final trailer block; patch-id -> commit sha; commit sha -> its own patch-id.

    Only the first-parent history of the current branch. One git call per commit, so no byte in a commit message can
    forge a record boundary; textconv and external diff drivers are off, and the git environment is clean."""
    by_trailer: Dict[str, str] = {}
    by_patch: Dict[str, str] = {}
    commit_pid: Dict[str, str] = {}
    log = _git(["git", "-C", str(repo), "log", "--first-parent", "-n", str(SCAN_COMMITS), f"--since=@{since_ts}", "--format=%H"])
    for sha in (log or b"").decode(errors="replace").split():
        if not SHA.fullmatch(sha):
            continue
        body = _git(["git", "-C", str(repo), "log", "-1", "--format=%B", sha])
        trailers = _git(["git", "interpret-trailers", "--parse"], input=body) if body is not None else None
        for line in (trailers or b"").decode(errors="replace").splitlines():
            m = DELEGATED_BY.fullmatch(line.strip())
            if m:
                by_trailer[m.group(1)] = sha
        patch = _git(["git", "-C", str(repo), "diff-tree", "-p", "--root", "--no-ext-diff", "--no-textconv", sha])
        ids = _git(["git", "patch-id", "--stable"], input=patch) if patch else None
        tok = (ids or b"").decode(errors="replace").split()
        if len(tok) >= 2 and PATCH_SHA.fullmatch(tok[0]):
            commit_pid[sha] = tok[0]
            by_patch.setdefault(tok[0], sha)
    return by_trailer, by_patch, commit_pid


def scan_repo(repo: Path, *, runs_path: Path, out_path: Path, now: Optional[float] = None) -> int:
    """Append an outcome row (by="scan") for every open job whose diff shows up in `repo`'s history; returns how many.

    A trailer is a hint, not proof: the trailer's commit counts as `applied` only when its own patch-id equals the run's diff,
    else the job was `edited`. A commit with no trailer but the same patch-id is `applied`."""
    recorded = latest_by_run(read_outcomes(out_path))
    open_jobs = [r for r in delegate_runs(runs_path) if needs_outcome(r) and r.get("run_id") not in recorded]
    if not open_jobs:
        return 0
    stamps = [t for t in (run_ts(r) for r in open_jobs) if t is not None]
    since_ts = min(stamps) - 3600 if stamps else 0
    by_trailer, by_patch, commit_pid = commit_signals(repo, since_ts)
    n = 0
    for run in open_jobs:
        rid = run["run_id"]
        pid = None
        diff = (run.get("artifacts") or {}).get("diff")
        if diff and Path(diff).exists():
            pid = patch_id(Path(diff))
        commit, disp = by_trailer.get(rid), "applied"
        if commit is not None:
            if not pid or commit_pid.get(commit) != pid:
                disp = "edited"
        elif pid:
            commit = by_patch.get(pid)
        if commit is None:
            continue
        row = {"v": 1, "run_id": rid, "job_id": run.get("job_id", rid), "disposition": disp,
               "ts": int(now or time.time()), "by": "scan", "commit": commit}
        if pid:
            row["applied_patch_sha"] = pid
        try:
            append_outcome(out_path, row)
        except OutcomeError:
            continue
        n += 1
    return n


def age_open_jobs(*, runs_path: Path, out_path: Path, now: Optional[float] = None) -> int:
    """Mark every delegate run still waiting for a verdict after AGE_HOURS as unknown; idempotent, returns how many were written."""
    now = now if now is not None else time.time()
    recorded = latest_by_run(read_outcomes(out_path))
    n = 0
    for run in delegate_runs(runs_path):
        if not needs_outcome(run) or run.get("run_id") in recorded:
            continue
        ts = run_ts(run)
        if ts is None or now - ts <= AGE_HOURS * 3600:
            continue
        append_outcome(out_path, {"v": 1, "run_id": run["run_id"], "job_id": run.get("job_id", run["run_id"]),
                                  "disposition": "unknown", "ts": int(now), "by": "age"})
        n += 1
    return n
