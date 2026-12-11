"""Task specs: tasks/<id>/task.toml + reference.patch (+ optional overlay/).

A task is VALID only if validate_task proves it: the gate FAILS on base, the gate PASSES on
base + reference.patch, and the reference respects the scope. Invalid tasks never reach a model.

overlay/ is an addition to the decided shape: files copied into every worktree on top of `base`
and committed there, so a failing test can ship with the task while `base` stays a real commit
of the repo. Overlay files are implicitly forbidden, like every path the gate names.
"""
import hashlib
import re
import tempfile
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

from . import gitutil, paths
from .gate import gate_passed, run_gate
from .scope import check_scope

REQUIRED = {"id": str, "title": str, "repo": str, "base": str, "spec": str, "allowed_paths": list,
            "forbidden_paths": list, "gate": list, "max_diff_lines": int, "timeout_s": int,
            "max_turns": int, "tags": list}


class TaskError(ValueError):
    pass


@dataclass
class Task:
    id: str
    title: str
    repo: str
    base: str
    spec: str
    allowed_paths: List[str]
    forbidden_paths: List[str]
    gate: List[List[str]]
    max_diff_lines: int
    timeout_s: int
    max_turns: int
    tags: List[str]
    dir: Path = field(default=None)
    source: str = "public"
    hash: str = ""

    @property
    def repo_path(self) -> Path:
        return paths.dots_repo() if self.repo == "dots" else Path(self.repo).expanduser()

    @property
    def reference(self) -> Path:
        return self.dir / "reference.patch"

    @property
    def overlay(self) -> Optional[Path]:
        return self.dir / "overlay" if (self.dir / "overlay").is_dir() else None


def load_task(d: Path) -> Task:
    d = Path(d)
    try:
        raw = (d / "task.toml").read_bytes()
        data = tomllib.loads(raw.decode())
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise TaskError(f"{d.name}: cannot read task.toml: {e}")
    unknown = sorted(set(data) - set(REQUIRED))
    if unknown:
        raise TaskError(f"{d.name}: unknown keys {unknown}")
    for k, typ in REQUIRED.items():
        if k not in data:
            raise TaskError(f"{d.name}: missing key {k}")
        if not isinstance(data[k], typ) or isinstance(data[k], bool):
            raise TaskError(f"{d.name}: {k} must be {typ.__name__}")
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", data["id"]):
        raise TaskError(f"{d.name}: id {data['id']!r} must match [a-z0-9][a-z0-9._-]*")
    if not re.fullmatch(r"[0-9a-f]{40}", data["base"]):
        raise TaskError(f"{d.name}: base must be a full 40-hex commit sha (a ref moves, a pin does not)")
    for k in ("max_diff_lines", "timeout_s", "max_turns"):
        if data[k] < 1:
            raise TaskError(f"{d.name}: {k} must be >= 1")
    for k in ("title", "spec", "repo"):
        if not data[k].strip():
            raise TaskError(f"{d.name}: {k} is empty")
    if not data["allowed_paths"] or not all(isinstance(x, str) for x in data["allowed_paths"]):
        raise TaskError(f"{d.name}: allowed_paths must be a non-empty list of globs")
    if not all(isinstance(x, str) for x in data["forbidden_paths"]):
        raise TaskError(f"{d.name}: forbidden_paths must be a list of globs")
    if not data["tags"] or not all(isinstance(x, str) for x in data["tags"]):
        raise TaskError(f"{d.name}: tags must be a non-empty list of strings")
    g = data["gate"]
    if not g or not all(isinstance(a, list) and a and all(isinstance(s, str) for s in a) for a in g):
        raise TaskError(f"{d.name}: gate must be a non-empty list of non-empty argv lists")
    if data["id"] != d.name:
        raise TaskError(f"{d.name}: id {data['id']!r} must equal its directory name")
    h = hashlib.sha256(raw)
    ref = d / "reference.patch"
    h.update(ref.read_bytes() if ref.exists() else b"")
    return Task(**data, dir=d, hash=h.hexdigest())


def discover(public: Path, private: Path) -> List[Task]:
    out, seen = [], {}
    for root, source in ((public, "public"), (private, "private")):
        if not Path(root).is_dir():
            continue
        for d in sorted(Path(root).iterdir()):
            if not (d / "task.toml").exists():
                continue
            t = load_task(d)
            t.source = source
            if t.id in seen:
                raise TaskError(f"duplicate task id {t.id} ({seen[t.id]} and {source})")
            seen[t.id] = source
            out.append(t)
    return out


def implicit_forbidden(task: Task, tree: Path) -> List[str]:
    """Paths the agent may never touch: every overlay file and every gate argv element that names an
    existing file (exact) or directory (everything below it) in the tree. The gate's own files are
    always forbidden, whatever the task author wrote."""
    out = []
    if task.overlay:
        out += [str(p.relative_to(task.overlay)) for p in sorted(task.overlay.rglob("*")) if p.is_file()]
    for argv in task.gate:
        for el in argv:
            if el.startswith("-") or not el.strip():
                continue
            rel = Path(el.removeprefix("./"))
            p = (tree / rel)
            if rel.is_absolute() or ".." in rel.parts or str(rel) == ".":
                continue
            if p.is_file():
                out.append(str(rel))
            elif p.is_dir():
                out.append(str(rel).rstrip("/") + "/**")
    return sorted(set(out))


def all_forbidden(task: Task, tree: Path) -> List[str]:
    return sorted(set(task.forbidden_paths) | set(implicit_forbidden(task, tree)))


@dataclass
class Validation:
    ok: bool
    problems: List[str]
    checks: dict


def validate_task(task: Task, work_root: Optional[Path] = None, sandbox=None) -> Validation:
    """Zero model tokens. Builds two throwaway checkouts at base, tears them down. The gate runs in the sandbox, exactly as
    in a real run: a task whose gate only passes with network access or outside the sandbox is invalid."""
    problems: List[str] = []
    checks: dict = {}
    repo = task.repo_path
    if not (repo / ".git").exists() and not (repo / "HEAD").exists():
        return Validation(False, [f"repo {repo} is not a git repository"], checks)
    if not gitutil.commit_exists(repo, task.base):
        return Validation(False, [f"base {task.base} is not a commit of {repo}"], checks)
    if not task.reference.exists():
        return Validation(False, ["reference.patch is missing"], checks)
    root = Path(tempfile.mkdtemp(prefix="mb-validate-", dir=work_root))
    wt_base, wt_ref = root / "base", root / "ref"
    try:
        gitutil.checkout_add(repo, wt_base, task.base, task.overlay)
        res = run_gate(wt_base, task.gate, task.timeout_s, root / "log-base", sandbox)
        checks["gate_on_base"] = {"passed": gate_passed(res, task.gate), "results": res}
        if checks["gate_on_base"]["passed"]:
            problems.append("gate passes on base: the task is already done or the gate proves nothing")

        gitutil.checkout_add(repo, wt_ref, task.base, task.overlay)
        ok, err = gitutil.apply_patch(wt_ref, task.reference.read_bytes())
        if not ok:
            problems.append(f"reference.patch does not apply to base: {err}")
        else:
            res = run_gate(wt_ref, task.gate, task.timeout_s, root / "log-ref", sandbox)
            checks["gate_on_reference"] = {"passed": gate_passed(res, task.gate), "results": res}
            if not checks["gate_on_reference"]["passed"]:
                problems.append("gate fails with the reference applied")
            changes = gitutil.patch_numstat(wt_ref, task.reference)
            sc = check_scope(changes, task.allowed_paths, all_forbidden(task, wt_ref), task.max_diff_lines)
            checks["reference_scope"] = {"violations": sc.violations, "diff_lines": sc.diff_lines}
            for v in sc.violations:
                problems.append(f"reference scope: {v}")
    finally:
        gitutil.checkout_remove(wt_base)
        gitutil.checkout_remove(wt_ref)
        import shutil
        shutil.rmtree(root, ignore_errors=True)
    return Validation(not problems, problems, checks)
