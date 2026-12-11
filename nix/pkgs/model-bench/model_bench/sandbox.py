"""The agent sandbox: every real run happens inside `/usr/bin/bwrap`, or it does not happen.

Why this exists: the agents (pi, Claude Code) run a cheap local model with an unrestricted shell, as the
user. A confused model could delete files in $HOME or `git push` with the user's credentials. So the agent
may write ONLY its run worktree, sees no secrets, and reaches ONLY the local model endpoint.

`/usr/bin/bwrap` is called by absolute path on purpose. Ubuntu restricts unprivileged user namespaces
(kernel.apparmor_restrict_unprivileged_userns=1) and only the system binary has an AppArmor profile; a
bubblewrap from nix on PATH cannot create the namespaces (and neither can `unshare -rn`).

The command that runs (profile = everything before the `--`, hashed into the record):

  /usr/bin/bwrap
    --unshare-all --die-with-parent --new-session   pid, ipc, uts, net, cgroup, user namespaces; dies with the harness
    --ro-bind / /                                   the whole filesystem, READ-ONLY
    --dev /dev --proc /proc                         a minimal /dev and a /proc of the new pid namespace
    --tmpfs /tmp                                    private scratch; nothing in it reaches the host
    --tmpfs <hidden root> ...                       $HOME's parent (/home), /run (sockets: docker, ssh-agent, dbus,
                                                    keyring) and every top-level dir that is not a system dir
    --dir /tmp/home                                 the fresh, writable, ephemeral $HOME
    --ro-bind <path> <path> ...                     only what the agent needs to RUN (see RO_REASONS)
    --bind <worktree> <worktree>                    the ONLY writable bind
    --remount-ro <hidden root> ...                  nothing can be created in the hidden roots afterwards
    --clearenv                                      no token or key from the harness environment reaches the agent
    -- python bridge.py inside --sock S --port P -- <agent argv>

Network: the sandbox has its own, empty network namespace (only `lo`). The model endpoint is bridged: the
harness serves a unix socket in the run dir and forwards the requests it allows to 127.0.0.1:P (an HTTP-aware
forwarder with a method + path allowlist per runtime kind, see bridge.py); inside, bridge.py listens on 127.0.0.1:P
(the same port, so the agent's configured URL is unchanged) and connects to that socket. No DNS, no internet, no
other host port. The gate gets no network at all (`wrap_gate`).
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Tuple

from .proc import is_secret_env, kill_group

BWRAP = "/usr/bin/bwrap"
BRIDGE_PY = Path(__file__).resolve().with_name("bridge.py")
# the smoke test: the same kind of namespaces a run needs, doing nothing
SMOKE = ["--ro-bind", "/", "/", "--unshare-net", "--dev", "/dev", "--proc", "/proc", "true"]
# top-level directories that are the operating system; every other top-level directory (data disks, other
# projects, mounts, backups, /root) is hidden behind an empty read-only tmpfs
SYSTEM_TOP = frozenset({"usr", "etc", "nix", "opt", "var", "sys", "proc", "dev", "run", "tmp", "boot", "home", "snap",
                        "lib", "lib32", "lib64", "libx32", "bin", "sbin", "lost+found"})
HOME_IN = "/tmp/home"
CONFIG_IN = "/tmp/agent-config"   # writable copy of the per-run agent config (pi writes its credential store there)
# why each kind of path is bound back read-only (the list for one agent is derived, not hand-written, so it
# follows the binaries; these are the reasons a path can appear for)
RO_REASONS = {
    "agent": "the agent's own executable, or for a node bundle the whole package dir (its dist/ and node_modules/)",
    "interpreter": "the interpreter a script's #! line names, when it lives under a hidden root",
    "bridge": "bridge.py: the in-sandbox end of the model-endpoint bridge",
    "python": "the python that runs bridge.py, when it lives under a hidden root",
    "script": "the script an interpreter runs, when argv[1] is a file under a hidden root",
    "run": "per-run: the bridge socket dir, the agent config dir (copied to CONFIG_IN), the object stores a shared clone reads from",
}


class SandboxError(RuntimeError):
    pass


@dataclass
class RunPaths:
    """Everything that differs between runs: kept out of the profile hash."""
    worktree: Path                                   # the only writable bind
    bridge_dir: Optional[Path]                       # holds the bridge socket (read-only inside); None: no network at all (the gate)
    ro: List[Tuple[Path, str]] = field(default_factory=list)   # (path, reason): per-run read-only extras
    config: Optional[Path] = None   # the per-run agent config dir: bound read-only, copied to CONFIG_IN for the agent to write to
    protect_git: bool = True        # worktree/.git is bound read-only over the writable worktree (see Sandbox._git_ro)

    def canonical(self) -> "RunPaths":
        return RunPaths(Path("/run-slot/worktree"), Path("/run-slot/bridge") if self.bridge_dir else None,
                        [(Path("/run-slot/ro"), "per-run read-only paths")] if self.ro else [],
                        Path("/run-slot/config") if self.config else None, self.protect_git)


@dataclass
class Wrapped:
    argv: List[str]
    env: Dict[str, str]


def _under(path: Path, roots) -> bool:
    return any(path == Path(r) or Path(r) in path.parents for r in roots)


def which(name: str, path: Optional[str] = None) -> Optional[str]:
    """shutil.which, skipping virtualenv bin/ dirs (their parent holds pyvenv.cfg). A venv first on the caller's PATH carries
    its own packages, so resolving `python3` through it makes a gate's result depend on whoever ran the bench (seen 2026-12-11:
    a tool's venv lacked jsonschema and a valid task read INVALID)."""
    dirs = (path if path is not None else os.environ.get("PATH", "")).split(os.pathsep)
    keep = [d for d in dirs if d and not os.path.isfile(os.path.join(os.path.dirname(d.rstrip(os.sep)), "pyvenv.cfg"))]
    return shutil.which(name, path=os.pathsep.join(keep))


def runtime_root(real: Path, never=()) -> Path:
    """What to bind for an executable: a node package is bound whole, a relocatable interpreter installation (`<prefix>/bin/python3.12`
    with `<prefix>/lib` beside it) is bound whole because it cannot start without its own lib/, and anything else is bound as one
    file. `never` names paths that must never be bound whole (the sandbox's $HOME, a hidden root): they fall back to the file."""
    parts = real.parts
    if "node_modules" in parts:
        i = parts.index("node_modules")
        n = 3 if i + 1 < len(parts) and parts[i + 1].startswith("@") else 2
        return Path(*parts[:i + n])
    if real.parent.name == "bin":
        prefix = real.parent.parent
        protected = [Path(n) for n in never]
        shallow = len(prefix.parts) <= 2      # "/" or "/one": never bind a filesystem-root-level prefix
        if (prefix / "lib").is_dir() and not shallow and not any(prefix == n or prefix in n.parents for n in protected):
            return prefix
    return real


def shebang(real: Path) -> Optional[List[str]]:
    try:
        with open(real, "rb") as f:
            first = f.readline(256)
    except OSError:
        return None
    if not first.startswith(b"#!"):
        return None
    return first[2:].decode("utf-8", "replace").split()


class Sandbox:
    def __init__(self, bwrap: str = BWRAP, home: Optional[Path] = None):
        self.bwrap = bwrap
        self.home = Path(home) if home else Path.home()

    # ------------------------------------------------------------------ is it usable?
    def check(self) -> Tuple[bool, str]:
        """The smoke test. (False, reason) when bwrap is missing or cannot make the namespaces."""
        if not (os.path.isfile(self.bwrap) and os.access(self.bwrap, os.X_OK)):
            return False, f"{self.bwrap} is missing or not executable"
        try:
            p = subprocess.run([self.bwrap, *SMOKE], capture_output=True, text=True, timeout=15,
                               env={"PATH": "/usr/bin:/bin"})
        except (OSError, subprocess.TimeoutExpired) as e:
            return False, f"bwrap smoke test could not run: {e}"
        if p.returncode != 0:
            err = (p.stderr.strip().splitlines() or ["no output"])[0]
            return False, f"bwrap smoke test failed (exit {p.returncode}): {err}"
        return True, ""

    def verdict(self) -> List[str]:
        """Preflight reasons to refuse (empty = go)."""
        ok, why = self.check()
        return [] if ok else [f"sandbox unusable: {why}"]

    def version(self) -> Optional[str]:
        try:
            p = subprocess.run([self.bwrap, "--version"], capture_output=True, text=True, timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            return None
        out = p.stdout.strip().splitlines()
        return out[0] if p.returncode == 0 and out else None

    # ------------------------------------------------------------------ what is hidden
    def hidden_roots(self) -> List[str]:
        roots = ["/run", "/home" if _under(self.home, ["/home"]) else str(self.home)]
        try:
            with os.scandir("/") as it:
                for e in sorted(it, key=lambda e: e.name):
                    if e.is_dir(follow_symlinks=False) and e.name not in SYSTEM_TOP and f"/{e.name}" not in roots:
                        roots.append(f"/{e.name}")
        except OSError:
            pass
        return roots

    def key_path_problem(self, path: Path, binds=()) -> Optional[str]:
        """Why a key file at `path` could be read by an agent, or None. The sandbox hides `hidden_roots()` (and /tmp) behind
        empty tmpfs mounts, so a key there is not on the agent's filesystem; anywhere else, or under a path bound back into the
        sandbox (`binds`: the worktree, the bridge dir, per-run read-only paths, the agent config), it is."""
        real = Path(os.path.realpath(path))
        if not _under(real, [*self.hidden_roots(), "/tmp"]):
            return f"key file {real} is visible inside the sandbox: it must live under a root the sandbox hides ({', '.join(self.hidden_roots())}, /tmp)"
        for b in binds:
            if _under(real, [os.path.realpath(b)]):
                return f"key file {real} lies inside a bind mount of the sandbox ({b}): the agent could read it"
        return None

    # ------------------------------------------------------------------ what the agent needs to run
    def resolve(self, cmd: List[str]) -> List[str]:
        """argv[0] as the real file: ~/.nix-profile and ~/.local/bin symlinks live under the hidden $HOME."""
        exe = cmd[0] if os.sep in cmd[0] else which(cmd[0])
        if not exe:
            raise SandboxError(f"agent executable {cmd[0]!r} not found on PATH")
        return [os.path.realpath(exe), *cmd[1:]]

    def _tool(self, name: str) -> Optional[Path]:
        exe = which(name)
        return Path(exe) if exe else None

    def runtime(self, cmd: List[str], env: Dict[str, str], run: RunPaths, agent: bool = True) -> Tuple[List[Tuple[Path, str]], List[str]]:
        """(static read-only binds with reasons, extra PATH dirs). Only paths under a hidden root need a bind."""
        hidden = self.hidden_roots()
        binds: List[Tuple[Path, str]] = []
        path_dirs: List[str] = []
        per_run = [run.worktree, *([run.bridge_dir] if run.bridge_dir else []), *[p for p, _ in run.ro], *([run.config] if run.config else [])]

        def want(p: Path, why: str):
            p = Path(os.path.realpath(p))
            if _under(p, hidden) and not _under(p, per_run) and (p, why) not in binds:
                binds.append((p, why))

        real0 = Path(cmd[0])
        want(runtime_root(real0, never=[*hidden, str(self.home)]), RO_REASONS["agent"])
        sb = shebang(real0)
        if sb:
            interp = Path(sb[0])
            if interp.name == "env" and len(sb) > 1:
                tool = self._tool(sb[1])
                if tool:
                    d = tool.parent if not _under(tool.parent, hidden) else Path(os.path.realpath(tool)).parent
                    path_dirs.append(str(d))
                    want(runtime_root(Path(os.path.realpath(tool)), never=[*hidden, str(self.home)]), RO_REASONS["interpreter"])
            else:
                want(interp, RO_REASONS["interpreter"])
        if agent:    # the in-sandbox end of the model-endpoint bridge; the gate has no network and no bridge
            want(BRIDGE_PY, RO_REASONS["bridge"])
            want(runtime_root(Path(os.path.realpath(sys.executable)), never=[*hidden, str(self.home)]), RO_REASONS["python"])
        if agent and len(cmd) > 1 and not cmd[1].startswith("-") and os.path.isfile(cmd[1]):
            want(Path(cmd[1]), RO_REASONS["script"])    # `interpreter script.py ...`; nothing else in argv or env is ever bound
        return binds, path_dirs

    # ------------------------------------------------------------------ the bwrap arguments
    def options(self, cmd: List[str], env: Dict[str, str], run: RunPaths, agent: bool = True) -> List[str]:
        """The filesystem + namespace part of the profile. Deterministic given the machine and the agent."""
        hidden = self.hidden_roots()
        binds, _ = self.runtime(cmd, env, run, agent)
        o = ["--unshare-all", "--die-with-parent", "--new-session", "--ro-bind", "/", "/", "--dev", "/dev", "--proc", "/proc",
             "--tmpfs", "/tmp"]
        for h in hidden:
            o += ["--tmpfs", h]
        o += ["--dir", HOME_IN]
        for p, _ in binds:
            o += ["--ro-bind", str(p), str(p)]
        for p, _ in [*([(run.bridge_dir, "")] if run.bridge_dir else []), *run.ro, *([(run.config, "")] if run.config else [])]:
            o += ["--ro-bind", str(p), str(p)]
        o += ["--bind", str(run.worktree), str(run.worktree)]
        o += self._git_ro(run)
        for h in hidden:
            o += ["--remount-ro", h]
        o += ["--clearenv"]
        return o

    def _git_ro(self, run: RunPaths) -> List[str]:
        """worktree/.git bound READ-ONLY over the writable worktree. After the agent exits the harness runs git on
        the clone; a `.git` the agent could write is a command-execution vector (core.fsmonitor, hooks, filter
        drivers, ...) and one it could rename or replace is a way to point git elsewhere. A bind mount point cannot
        be renamed or removed from inside, and nothing below it can be written. The agent loses `git add`/`commit`
        (it never needs them: the harness diffs the working tree); `git status`, `diff` and `log` still work."""
        if not run.protect_git:
            return []
        g = str(run.worktree / ".git")
        return ["--ro-bind", g, g]

    def profile_hash(self, cmd: List[str], run: RunPaths, env: Optional[Dict[str, str]] = None) -> str:
        """Hash of the generated arguments with every per-run path replaced by a slot."""
        o = self.options(self.resolve(cmd), env or {}, run.canonical())
        return hashlib.sha256("\0".join(o).encode()).hexdigest()

    def stack(self, cmd: List[str], run: RunPaths, env: Optional[Dict[str, str]] = None) -> dict:
        """The record's stack.sandbox: tool, version, profile_hash. A measurement that cannot be taken is absent."""
        out: dict = {}
        if os.path.isfile(self.bwrap):
            out["tool"] = self.bwrap
            v = self.version()
            if v:
                out["version"] = v
            try:
                out["profile_hash"] = self.profile_hash(cmd, run, env)
            except SandboxError:
                pass
        return out

    def _env(self, path_dirs: List[str], extra_env: Dict[str, str]) -> Dict[str, str]:
        """The environment inside the sandbox: the same fixed, secret-free set for an agent and for a gate."""
        host_path = [d for d in os.environ.get("PATH", "").split(os.pathsep) if d and not _under(Path(d), self.hidden_roots())]
        path = os.pathsep.join(dict.fromkeys([*path_dirs, *host_path, "/usr/bin", "/bin"]))
        return {"HOME": HOME_IN, "TMPDIR": "/tmp", "PATH": path, "LANG": os.environ.get("LANG", "C.UTF-8"), "TERM": "dumb",
                "GIT_AUTHOR_NAME": "model-bench", "GIT_AUTHOR_EMAIL": "bench@localhost",
                "GIT_COMMITTER_NAME": "model-bench", "GIT_COMMITTER_EMAIL": "bench@localhost", "GIT_TERMINAL_PROMPT": "0",
                **extra_env}

    def wrap_gate(self, cmd: List[str], run: RunPaths) -> Wrapped:
        """One gate argv inside the SAME profile as an agent (same hidden roots, same secret hiding, same fresh $HOME and
        cleared environment, `.git` read-only), with NO network at all (an empty net namespace and no bridge) and the
        gate's own clone as the only writable bind. The gate executes what the agent wrote, so it is confined like the agent."""
        if os.sep in cmd[0] and not os.path.isabs(cmd[0]):
            cmd = [str(run.worktree / cmd[0]), *cmd[1:]]       # `./check.sh` is relative to the clone, not to the harness
        cmd = self.resolve(cmd)
        _, path_dirs = self.runtime(cmd, {}, run, agent=False)
        argv = [self.bwrap, *self.options(cmd, {}, run, agent=False)]
        for k, v in self._env(path_dirs, {}).items():
            argv += ["--setenv", k, v]
        argv += ["--chdir", str(run.worktree), "--", *cmd]
        return Wrapped(argv, {"PATH": "/usr/bin:/bin"})

    def wrap(self, cmd: List[str], extra_env: Dict[str, str], run: RunPaths, port: int) -> Wrapped:
        if any(is_secret_env(k) for k in extra_env):
            raise SandboxError("an agent's environment may not carry a key-file variable: only the bridge host holds the key")
        cmd = self.resolve(cmd)
        if run.config:  # the agent sees the writable copy where it expects its config
            cmd = [t.replace(str(run.config), CONFIG_IN) for t in cmd]
            extra_env = {k: v.replace(str(run.config), CONFIG_IN) for k, v in extra_env.items()}
        binds, path_dirs = self.runtime(cmd, extra_env, run)
        env = self._env(path_dirs, extra_env)
        sock = run.bridge_dir / "s"
        argv = [self.bwrap, *self.options(cmd, extra_env, run)]
        for k, v in env.items():
            argv += ["--setenv", k, v]
        seed = ["--seed", str(run.config), CONFIG_IN] if run.config else []
        argv += ["--chdir", str(run.worktree), "--", os.path.realpath(sys.executable), str(BRIDGE_PY), "inside",
                 "--sock", str(sock), "--port", str(port), *seed, "--", *cmd]
        return Wrapped(argv, {"PATH": "/usr/bin:/bin"})

    # ------------------------------------------------------------------ the model-endpoint bridge (host half)
    @contextmanager
    def bridge(self, bridge_dir: Path, port: Optional[int], kind: str, log: Optional[Path] = None,
               capture_dir: Optional[Path] = None, upstream: Optional[str] = None, key_env: Optional[str] = None,
               insecure_upstream: bool = False, shape: Optional[Path] = None, max_body_bytes: Optional[int] = None,
               usage: Optional[Path] = None, ledger: Optional[Path] = None, budget: Optional[Path] = None,
               capture_source: Optional[str] = None) -> Iterator[Path]:
        """The host half of the bridge: an HTTP-aware forwarder that lets only `kind`'s allowlisted requests through.
        A local kind forwards to 127.0.0.1:`port`. A remote kind forwards to `upstream` over TLS with the key read from the
        file whose path is in the environment variable `key_env`; that variable reaches the bridge host and nothing else."""
        bridge_dir.mkdir(parents=True, exist_ok=True)
        os.chmod(bridge_dir, 0o700)
        sock = bridge_dir / "s"
        if len(str(sock)) > 100:
            raise SandboxError(f"bridge socket path too long for a unix socket: {sock}")
        argv = [sys.executable, str(BRIDGE_PY), "host", "--sock", str(sock), "--kind", kind,
                *(["--target", str(port)] if port else []),
                *(["--upstream", upstream, "--key-env", key_env] if upstream else []),
                *(["--insecure-upstream"] if insecure_upstream else []),
                *(["--shape", str(shape)] if shape else []),
                *(["--usage", str(usage)] if usage else []),
                *(["--ledger", str(ledger)] if ledger else []),
                *(["--budget", str(budget)] if budget else []),
                *(["--max-body-bytes", str(max_body_bytes)] if max_body_bytes else []),
                *(["--log", str(log)] if log else []),
                *(["--capture-bodies", str(capture_dir)] if capture_dir else []),
                *(["--capture-source", capture_source] if capture_dir and capture_source else [])]
        env = None       # a local kind inherits the harness environment, as before
        if upstream:     # a remote host gets only what it needs: no other variable of the harness reaches the process that holds the key
            env = {k: os.environ[k] for k in ("PATH", "LANG", "SSL_CERT_FILE", "SSL_CERT_DIR") if k in os.environ}
            if key_env and key_env in os.environ:
                env[key_env] = os.environ[key_env]
        err = tempfile.TemporaryFile()
        p = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=err, env=env, start_new_session=True)
        try:
            for _ in range(100):
                if sock.exists():
                    break
                if p.poll() is not None:
                    err.seek(0)
                    last = (err.read(2000).decode("utf-8", "replace").strip().splitlines() or [""])[-1]
                    raise SandboxError(f"bridge exited {p.returncode} before it listened" + (f": {last}" if last else ""))
                time.sleep(0.05)
            else:
                raise SandboxError("bridge did not listen within 5 s")
            yield sock
        finally:
            kill_group(p.pid)      # exact pgid, never a name pattern
            p.wait()
            err.close()
