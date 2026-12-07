"""git plumbing: self-contained checkouts at a pinned base, and the harness-side diff."""
import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import List, Tuple

from .proc import clean_env

_IDENT = ["-c", "commit.gpgsign=false", "-c", "user.name=model-bench", "-c", "user.email=bench@localhost"]


def git(args, cwd, check=True, input=None):
    p = subprocess.run(["git", *args], cwd=cwd, env=clean_env(), input=input, capture_output=True)
    if check and p.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {p.stderr.decode('utf-8', 'replace').strip()}")
    return p


def commit_exists(repo: Path, sha: str) -> bool:
    return git(["cat-file", "-e", f"{sha}^{{commit}}"], repo, check=False).returncode == 0


def checkout_add(repo: Path, dest: Path, rev: str, overlay: Path = None) -> str:
    """A detached, SELF-CONTAINED clone at rev (`git clone --shared`: the repo's objects are borrowed read-only
    through objects/info/alternates, new objects land in the clone). Not a `git worktree`: a linked worktree keeps
    its index and HEAD inside the main repo's .git, so the agent's sandbox would need the main .git writable.
    The clone has no remote, so there is nothing to push to. With an overlay dir, its files are copied in and
    committed, so the agent's diff (taken against the returned sha) never contains them."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    git(["clone", "-q", "--shared", "--no-checkout", str(repo), str(dest)], dest.parent)
    git(["remote", "remove", "origin"], dest)
    git(["checkout", "-q", "--detach", rev], dest)
    if overlay and overlay.is_dir():
        shutil.copytree(overlay, dest, dirs_exist_ok=True)
        git(["add", "-A", "-f"], dest)
        git([*_IDENT, "commit", "-q", "-m", "model-bench task overlay"], dest)
    return git(["rev-parse", "HEAD"], dest).stdout.decode().strip()


def checkout_remove(dest: Path) -> None:
    shutil.rmtree(dest, ignore_errors=True)


def object_stores(checkout: Path) -> List[Path]:
    """The directories a shared clone reads objects from (its alternates, followed recursively). A sandbox must
    bind these read-only or the clone is unusable inside."""
    out: List[Path] = []
    todo = [checkout / ".git" / "objects"]
    while todo:
        alt = todo.pop() / "info" / "alternates"
        try:
            lines = alt.read_text().splitlines()
        except OSError:
            continue
        for line in lines:
            line = line.strip()
            if line and not line.startswith("#"):
                p = Path(line) if os.path.isabs(line) else (alt.parent.parent / line).resolve()
                if p not in out:
                    out.append(p)
                    todo.append(p)
    return out


def harness_diff(worktree: Path, base_sha: str) -> Tuple[bytes, List[Tuple[str, int, int, bool]]]:
    """The agent's work as the HARNESS sees it: everything in the tree against base_sha (committed,
    staged or untracked; ignored files do not count), as a binary patch plus per-file numstat.
    Returns (patch, [(path, added, deleted, binary)])."""
    git(["add", "-A"], worktree)
    patch = git(["diff", "--cached", "--binary", "--no-renames", base_sha], worktree).stdout
    stat = git(["diff", "--cached", "--numstat", "-z", "--no-renames", base_sha], worktree).stdout
    return patch, parse_numstat(stat)


def parse_numstat(raw: bytes) -> List[Tuple[str, int, int, bool]]:
    out = []
    for rec in raw.split(b"\0"):
        if not rec:
            continue
        m = re.match(rb"(-|\d+)\t(-|\d+)\t(.*)", rec, re.S)
        if not m:
            continue
        a, d, path = m.groups()
        binary = a == b"-"
        out.append((path.decode("utf-8", "replace"), 0 if binary else int(a), 0 if binary else int(d), binary))
    return out


def patch_numstat(repo_cwd: Path, patch_path: Path) -> List[Tuple[str, int, int, bool]]:
    """numstat of a patch file without applying it."""
    p = git(["apply", "--numstat", "-z", str(patch_path)], repo_cwd)
    return parse_numstat(p.stdout)


def apply_patch(worktree: Path, patch: bytes) -> Tuple[bool, str]:
    p = git(["apply", "--binary", "--whitespace=nowarn", "-"], worktree, check=False, input=patch)
    return p.returncode == 0, p.stderr.decode("utf-8", "replace").strip()
