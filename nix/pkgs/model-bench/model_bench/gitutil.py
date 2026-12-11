"""git plumbing: self-contained checkouts at a pinned base, and the harness-side diff.

Trust model. A checkout the agent has run in is HOSTILE: git config, hooks, attribute drivers, `.git/objects/info/
alternates`, a swapped `.git`, nested repositories and symlinks are all agent-controlled, and every one of them can make
a later `git` run as the user, outside the sandbox. So the harness never runs git on the agent's `.git`:

  1. `seal()` copies `.git` BEFORE the agent starts into a harness-owned directory (rewritten config, no hooks,
     alternates checked against the source repo). Inside the sandbox the real `.git` is bound read-only on top.
  2. After the run `Sealed.verify()` refuses the run if `.git` is not the very directory the harness created.
  3. `harness_diff()` runs git with `GIT_DIR` = the sealed copy and the agent's tree only as `GIT_WORK_TREE`, in a
     hardened environment (no system/global config, no fsmonitor, no hooks, no pager, no external diff, no textconv,
     no attributes file). The only things it reads from the agent's tree are file contents and `.gitattributes`
     (which can only name drivers; the sealed config defines none).
  4. A symlink, a gitlink or a `.git` below the top level in the agent's tree is a scope violation, so the diff that
     carries it is never applied to the gate checkout.
"""
import hashlib
import os
import re
import shutil
import stat
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple

from .proc import clean_env

# `-c` options of every harness-side git run on (or on behalf of) an agent's tree
HARDEN = ["--no-pager", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null", "-c", "core.pager=cat",
          "-c", "diff.external=", "-c", "core.attributesFile=/dev/null", "-c", "core.untrackedCache=false",
          "-c", "core.autocrlf=false", "-c", "core.safecrlf=false", "-c", "core.symlinks=true", "-c", "gc.auto=0"]
SEALED_CONFIG = "[core]\n\trepositoryformatversion = 0\n\tfilemode = true\n\tbare = false\n"


class GitTamper(RuntimeError):
    """The agent's `.git` is not what the harness created, or an alternates entry points somewhere it should not."""


def hardened_env(extra: Optional[dict] = None) -> dict:
    """A from-scratch environment for git on an agent's tree: nothing of the caller's GIT_* or git config survives."""
    env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": "/nonexistent", "LANG": "C.UTF-8",
           "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_ATTR_NOSYSTEM": "1",
           "GIT_TERMINAL_PROMPT": "0", "GIT_NO_REPLACE_OBJECTS": "1", "GIT_OPTIONAL_LOCKS": "0"}
    env.update(extra or {})
    return env


def hgit(args, cwd, env_extra=None, check=True, input=None):
    """git with the hardening above, for anything that touches a checkout an agent has written to."""
    p = subprocess.run(["git", *HARDEN, *args], cwd=cwd, env=hardened_env(env_extra), input=input, capture_output=True)
    if check and p.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {p.stderr.decode('utf-8', 'replace').strip()}")
    return p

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
    bind these read-only or the clone is unusable inside. Only ever call this on a checkout the agent has not run in."""
    return object_stores_of(checkout / ".git" / "objects")


def trusted_object_dirs(repo: Path) -> List[Path]:
    """The object directories a clone of `repo` may borrow from: repo's own, and the ones it borrows from. Asked of the
    user's repository (trusted), never of an agent's checkout."""
    common = Path(git(["rev-parse", "--path-format=absolute", "--git-common-dir"], repo).stdout.decode().strip())
    objs = Path(os.path.realpath(common / "objects"))
    return [objs, *[Path(os.path.realpath(p)) for p in object_stores_of(objs)]]


def object_stores_of(objects_dir: Path) -> List[Path]:
    out: List[Path] = []
    todo = [objects_dir]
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


def _fingerprint(gitdir: Path) -> str:
    """Everything in a git dir that can make git run a command or read somewhere else, in one digest."""
    h = hashlib.sha256()
    for rel in ("config", "HEAD", "commondir", "gitdir", "info/attributes", "info/exclude", "objects/info/alternates",
                "objects/info/http-alternates", "shallow", "worktrees"):
        p = gitdir / rel
        h.update(rel.encode() + b"\0")
        try:
            st = os.lstat(p)
            h.update(oct(st.st_mode).encode())
            if stat.S_ISREG(st.st_mode):
                h.update(p.read_bytes())
            elif stat.S_ISLNK(st.st_mode):
                h.update(os.readlink(p).encode())
        except OSError:
            h.update(b"absent")
    hooks = gitdir / "hooks"
    try:
        for e in sorted(os.scandir(hooks), key=lambda e: e.name):
            h.update(b"hook\0" + e.name.encode() + b"\0")
            if e.is_file(follow_symlinks=False):
                h.update(Path(e.path).read_bytes())
    except OSError:
        h.update(b"no-hooks")
    return h.hexdigest()


@dataclass
class Sealed:
    """What the harness knows about an agent's checkout from BEFORE the agent ran."""
    checkout: Path
    gitdir: Path                         # the harness-owned copy every harness git run uses
    dev: int                             # st_dev / st_ino of the agent's .git as the harness created it
    ino: int
    fingerprint: str
    stores: List[Path]                   # alternates, read now and never again

    def verify(self) -> None:
        """Refuse the run unless `.git` is still the very directory (same inode, same security-relevant content)."""
        g = self.checkout / ".git"
        try:
            st = os.lstat(g)
        except OSError as e:
            raise GitTamper(f".git is gone from the agent's checkout ({e.strerror})")
        if stat.S_ISLNK(st.st_mode):
            raise GitTamper(".git was replaced by a symlink")
        if not stat.S_ISDIR(st.st_mode):
            raise GitTamper(".git was replaced by a file (a gitfile?)")
        if (st.st_dev, st.st_ino) != (self.dev, self.ino):
            raise GitTamper(".git is not the directory the harness created (different inode)")
        if _fingerprint(g) != self.fingerprint:
            raise GitTamper(".git config, hooks, attributes or alternates changed during the run")


def seal(checkout: Path, sealed_dir: Path, repo: Path) -> Sealed:
    """Call right after `checkout_add` and BEFORE the agent runs. Copies `.git` to a harness-owned directory, checks
    that every alternates entry resolves to the source repository's object directories, replaces the copy's config
    with a minimal one and drops its hooks. Raises GitTamper if the fresh checkout is not what it should be."""
    g = checkout / ".git"
    st = os.lstat(g)
    if not stat.S_ISDIR(st.st_mode):
        raise GitTamper(f"{g} is not a plain directory right after cloning")
    allowed = trusted_object_dirs(repo)
    stores = object_stores_of(g / "objects")
    for p in stores:
        if Path(os.path.realpath(p)) not in allowed:
            raise GitTamper(f"alternates entry {p} is not an object directory of {repo}")
    fp = _fingerprint(g)
    shutil.rmtree(sealed_dir, ignore_errors=True)
    shutil.copytree(g, sealed_dir, symlinks=True, ignore=shutil.ignore_patterns("hooks", "index", "index.lock", "*.lock"))
    (sealed_dir / "config").write_text(SEALED_CONFIG)
    for rel in ("info/attributes", "shallow", "commondir", "gitdir", "worktrees"):
        p = sealed_dir / rel
        if p.is_dir() and not p.is_symlink():
            shutil.rmtree(p, ignore_errors=True)
        elif p.exists() or p.is_symlink():
            p.unlink()
    return Sealed(checkout, sealed_dir, st.st_dev, st.st_ino, fp, [Path(os.path.realpath(p)) for p in stores])


def nested_git(tree: Path) -> List[str]:
    """Paths below the top level named `.git` (a dir, a gitfile or a symlink). lstat only, no link is ever followed."""
    out: List[str] = []
    stack = [(tree, "")]
    while stack:
        d, rel = stack.pop()
        try:
            entries = sorted(os.scandir(d), key=lambda e: e.name)
        except OSError:
            continue
        for e in entries:
            r = f"{rel}{e.name}"
            if e.name == ".git":
                if rel:
                    out.append(r)
                continue
            if e.is_dir(follow_symlinks=False):
                stack.append((Path(e.path), r + "/"))
    return sorted(out)


@dataclass
class Diff:
    patch: bytes
    changes: List[Tuple[str, int, int, bool]]      # (path, added, deleted, binary)
    special: List[dict]                            # symlinks, gitlinks and nested `.git`s: scope violations by construction


def harness_diff(worktree: Path, base_sha: str, sealed: Sealed, index_file: Optional[Path] = None) -> Diff:
    """The agent's work as the HARNESS sees it: everything in the tree against base_sha (committed, staged or
    untracked; ignored files do not count), as a binary patch plus per-file numstat. git runs against the sealed git
    dir with a private index; the agent's `.git` is never opened."""
    index = index_file or (sealed.gitdir.parent / (sealed.gitdir.name + ".index"))
    env = {"GIT_DIR": str(sealed.gitdir), "GIT_WORK_TREE": str(worktree), "GIT_INDEX_FILE": str(index)}
    if index.exists():
        index.unlink()
    nested = nested_git(worktree)
    # a directory with its own `.git` is never indexed (git would try to read the repo as a submodule); it is a violation
    skip = [f":(exclude,literal){n[:-len('/.git')] if n.endswith('/.git') else n}" for n in nested]
    hgit(["read-tree", base_sha], worktree, env)
    hgit(["add", "-A", "--", ".", *skip], worktree, env)
    diff_args = ["--cached", "--no-renames", "--no-ext-diff", "--no-textconv", base_sha]
    patch = hgit(["diff", "--binary", *diff_args], worktree, env).stdout
    stat_out = hgit(["diff", "--numstat", "-z", *diff_args], worktree, env).stdout
    raw = hgit(["diff", "--raw", "-z", *diff_args], worktree, env).stdout
    special: List[dict] = []
    toks = raw.split(b"\0")
    for i in range(0, len(toks) - 1, 2):
        meta, path = toks[i].decode("utf-8", "replace"), toks[i + 1].decode("utf-8", "replace")
        dst_mode = meta.split()[1] if meta.startswith(":") and len(meta.split()) > 1 else ""
        if dst_mode == "120000":
            special.append({"kind": "symlink", "path": path})
        elif dst_mode == "160000":
            special.append({"kind": "gitlink", "path": path})
    special += [{"kind": "nested_git", "path": p} for p in nested]
    try:
        index.unlink()
    except OSError:
        pass
    return Diff(patch, parse_numstat(stat_out), special)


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
    if not patch.strip():      # an agent that changed nothing: the gate runs on the base (and fails), `git apply` would refuse an empty patch
        return True, ""
    p = hgit(["apply", "--binary", "--whitespace=nowarn", "-"], worktree, check=False, input=patch)
    return p.returncode == 0, p.stderr.decode("utf-8", "replace").strip()
