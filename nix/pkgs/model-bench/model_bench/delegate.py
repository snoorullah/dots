"""`model-bench delegate`: one ad-hoc task for the pi agent, run by the bench's own machinery, a diff handed back.

Nothing here runs an agent. `Bench.run_cell` does, exactly as for a bench run: a fresh clone at the base, the agent in the
sandbox (hidden $HOME, only the clone writable, the bridge as the only network), the turn cap and the timeout; for a cloud
cell the remote preflight, the ledger reservation, the usage tee, the key-leak scan and the drift check; for a local cell the
GPU/RAM preflight. A delegate run differs in three ways: the task is the caller's prompt (a `DelegateTask`), there is no
allowed-paths list (every changed path is reported), and there is no reference, so no validity check: `--gate` is the
caller's own check, run in the gate sandbox on a clean clone with the diff applied.

The command never applies, merges or pushes anything. It writes diff.patch and prints the command that would apply it.
"""
import dataclasses
import fnmatch
import hashlib
import json
import os
import shlex
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

from . import gitutil, ledger as ledgermod, matrix as mx, paths, preflight, record, runtime as rtmod
from .matrix import Lane
from .runner import Bench

# the cells the bench measured (docs/work-factory/model-bench.md): 14/14 tasks each
TIERS = {"cloud": "deepseek-v4.1-flash/openrouter/pi", "local": "qwen3.6-27b-coding/ollama/pi"}
MAX_PROMPT_BYTES = 100_000        # the prompt rides on argv: one argument may not pass 128 KiB (MAX_ARG_STRLEN)
DEFAULT_MAX_TURNS = 25
DEFAULT_TIMEOUT_S = 900


class DelegateError(ValueError):
    """A usage error: exit 2, nothing was run."""


RESERVE_THRESHOLD = 0.90      # the share of Claude's weekly limit that must be spent before a reserve model may be used for work


def obs_dir() -> Path:
    return Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local" / "state") / "dots-overview" / "obs"


def claude_weekly_fraction() -> Optional[float]:
    """Claude's weekly usage as a fraction (0.92 = 92%), from `claude.weekly_fraction` in the newest YYYY-MM-DD.json of the
    dots-overview obs rollup; None when the file or the key is absent or unreadable (callers treat that as below the threshold)."""
    d = obs_dir()
    try:
        newest = max(d.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].json"), key=lambda p: p.name)
        doc = json.loads(newest.read_text())
        v = doc.get("claude.weekly_fraction", (doc.get("claude") or {}).get("weekly_fraction"))
    except (ValueError, OSError, AttributeError):
        return None
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v <= 10 else None


def reserve_override(cell: mx.Cell, flag: bool) -> str:
    """`flag`, `reading` or `none` for the rule that lets a reserve model do work; DelegateError (nothing is sent) when it is a reserve
    model and the rule does not hold. A model that is no reserve returns `none`. `run` and `replay` never call this."""
    if not cell.model.get("reserve"):
        return "none"
    if flag:
        return "flag"
    frac = claude_weekly_fraction()
    if frac is not None and frac >= RESERVE_THRESHOLD:
        return "reading"
    seen = f"the reading is {frac:.0%}" if frac is not None else f"no reading in {obs_dir()}/YYYY-MM-DD.json (claude.weekly_fraction)"
    raise DelegateError(f"{cell.model['id']} is a reserve model (rule {cell.model['reserve']}): it is used for work only when Claude's weekly "
                        f"limit is at least {RESERVE_THRESHOLD:.0%} spent, and {seen}. Override: pass --claude-limit-reached, or wait for the reading")


def paid_matrix() -> Path:
    base = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    return Path(base) / "model-bench" / "matrix-paid.toml"


def default_matrix() -> Path:
    """The private matrix with the paid cells when it exists, else the shipped one."""
    p = paid_matrix()
    return p if p.is_file() else paths.default_matrix()


@dataclass
class DelegateTask:
    """What `Bench.run_cell` needs of a task, for a prompt that has none of a task's files."""
    prompt: str
    repo: Path
    base: str                      # a full sha, resolved from --base
    max_turns: int
    timeout_s: int
    gate: List[List[str]] = field(default_factory=list)
    delegate = True
    source = "delegate"
    overlay = None

    @property
    def hash(self) -> str:
        return hashlib.sha256(self.prompt.encode()).hexdigest()

    @property
    def id(self) -> str:
        return "delegate-" + self.hash[:12]

    @property
    def spec(self) -> str:
        return self.prompt

    @property
    def repo_path(self) -> Path:
        return self.repo


def resolve_base(repo: Path, ref: str) -> str:
    if gitutil.git(["rev-parse", "--git-dir"], repo, check=False).returncode != 0:
        raise DelegateError(f"{repo} is not a git repository")
    p = gitutil.git(["rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"], repo, check=False)
    sha = p.stdout.decode().strip()
    if p.returncode != 0 or not sha:
        raise DelegateError(f"--base {ref!r} is not a commit in {repo}")
    return sha


DEFAULT_MODEL = "qwen3.6-27b-coding"


def find_cell(m: mx.Matrix, model_id: str, remote: bool, agent: str = "pi") -> Optional[mx.Cell]:
    return next((c for c in mx.expand(m) if c.model["id"] == model_id and c.agent["id"] == agent
                 and (c.runtime["kind"] in mx.REMOTE_KINDS) == remote), None)


def with_lane(cell: mx.Cell, lane: str) -> mx.Cell:
    return dataclasses.replace(cell, lane=Lane(lane)) if cell.lane is not None else cell


def local_cell(m: mx.Matrix, model_id: str) -> mx.Cell:
    cell = find_cell(m, model_id, False)
    if cell is None:
        raise DelegateError(f"no local pi cell for model {model_id!r} in the matrix")
    return cell


def cloud_cell(m: mx.Matrix, model_id: str, lane: str, use_twin: bool) -> tuple:
    """(cell, note): the cloud twin of `model_id` from the matrix's [twins] table, else deepseek-v4.1-flash; the note says why
    when the twin was wanted and not used."""
    note = ""
    if use_twin:
        twin = m.twins.get(model_id)
        if twin is None:
            note = f"{model_id} has no twin in [twins]"
        elif (cell := find_cell(m, twin, True)) is not None:
            return with_lane(cell, lane), f"cloud twin of {model_id}"
        else:
            note = f"twin {twin} of {model_id} is not in the matrix"
    cell = pick_cell(m, "cloud", None, lane)
    return cell, (note + f"; using {cell.model['id']}") if note else ""


def pick_cell(m: mx.Matrix, tier: str, glob: Optional[str], lane: str) -> mx.Cell:
    """The one cell to run. `--cell` wins over `--tier`. The lane of a remote cell is the caller's, not the matrix's:
    `--lane company` (the default) overrides a cell declared public."""
    want = [glob] if glob else [TIERS[tier]]
    cells = mx.expand(m)
    hits = [c for c in cells if any(fnmatch.fnmatchcase(c.id, p) for p in want)]
    if not hits:
        pool = sorted(c.id for c in cells)
        hint = "" if glob else f" (paid cells live in {paid_matrix()}, not in the shipped matrix)"
        raise DelegateError(f"no cell matches {want[0]!r}{hint}; the matrix holds {len(pool)}: {', '.join(pool[:8])}{', ...' if len(pool) > 8 else ''}")
    if len(hits) > 1:
        raise DelegateError(f"{glob!r} matches {len(hits)} cells, delegate runs one: {', '.join(c.id for c in hits[:8])}")
    cell = hits[0]
    return dataclasses.replace(cell, lane=Lane(lane)) if cell.lane is not None else cell


def local_reasons(m: mx.Matrix, cell: mx.Cell, probe, sandbox) -> List[str]:
    """Why the local cell would not run right now (empty: it would). The checks `run_cell` makes before it loads a model, plus one
    it cannot make from outside: Ollama already holding another model (another session's work, or a request in flight)."""
    rt = rtmod.make_runtime(cell.runtime, cell.model_name, m.sampling, paths.state_dir() / "cells" / "auto")
    if rt.local and cell.runtime["kind"] == "ollama":
        if not rt.healthy():
            return [f"ollama is not answering at {cell.runtime['endpoint']}"]
        try:
            listed = {x.get("name") or x.get("model") for x in rtmod.http("GET", rt.endpoint + "/api/ps", timeout=5).get("models", [])}
        except rtmod.InfraError as e:
            return [f"ollama /api/ps is unreadable ({e})"]
        others = sorted(n for n in listed if n not in (cell.model_name, cell.model_name + ":latest"))
        if others:
            return [f"ollama is already serving another model: {', '.join(others)}"]
    th = preflight.Thresholds.from_table(m.preflight)
    try:
        size = rt.model_size()
    except rtmod.InfraError:
        size = None
    store = rt.model_store() or (Path(cell.model_name) if cell.runtime["kind"] == "llama-server" else None)
    _, why = preflight.decide(probe.readings(store, th.window_s, th.probe_mib), th, size)
    return [*why, *sandbox.verdict()]


def read_prompt(a) -> str:
    if (a.prompt is None) == (a.prompt_file is None):
        raise DelegateError("give exactly one of --prompt TEXT or --prompt-file FILE")
    try:
        text = a.prompt if a.prompt is not None else Path(a.prompt_file).expanduser().read_text()
    except (OSError, UnicodeDecodeError) as e:
        raise DelegateError(f"cannot read the prompt file: {e}")
    if not text.strip():
        raise DelegateError("the prompt is empty")
    if len(text.encode()) > MAX_PROMPT_BYTES:
        raise DelegateError(f"the prompt is {len(text.encode())} bytes: the agent takes it as one argument, {MAX_PROMPT_BYTES} at most. "
                            "Put the long part in a file in the repo, commit it, and say where it is.")
    return text


def parse_gates(items: Optional[List[str]]) -> List[List[str]]:
    gates = []
    for g in items or []:
        try:
            argv = shlex.split(g)
        except ValueError as e:
            raise DelegateError(f"--gate {g!r}: {e}")
        if not argv:
            raise DelegateError("--gate is empty")
        gates.append(argv)
    return gates


def summary(rec: dict, repo: Path, cell: mx.Cell) -> List[str]:
    o, m = rec["outcome"], rec["metrics"]
    lane = rec["stack"].get("lane")
    out = [f"delegate  {rec['run_id']}  {cell.id}" + (f"  lane {lane}" if lane else ""),
           *([f"route     {rec['routed']}: {rec['route_reason']}"] if "routed" in rec else []),
           f"status    {o['status']}" + (f"  ({o['reason']})" if o.get("reason") else "")]
    for w in rec["preflight"]["reasons"] if not rec["preflight"]["ok"] else []:
        out.append(f"refused   {w}")
    files = o.get("files", [])
    if files:
        out.append(f"files     {len(files)}: " + ", ".join(files[:8]) + (f", ... (+{len(files) - 8})" if len(files) > 8 else ""))
        out.append(f"diff      {o['diff_lines']} lines")
    for v in o["scope_violations"]:
        out.append(f"REFUSED   {v['kind']} in the diff: {v.get('path', '')}")
    bits = [f"{label} {m[k]:g}" for label, k in (("in", "prompt_tokens"), ("out", "generated_tokens")) if k in m]
    if "cost_usd" in m:
        bits.append(f"cost ${m['cost_usd']:.6f}")
    elif lane:
        bits.append("cost unknown")
    if "wall_s" in m:
        bits.append(f"wall {m['wall_s']:.0f}s")
    if bits:
        out.append("usage     " + "  ".join(bits))
    if o.get("gate_result") and o["gate_result"] != "none":
        out.append(f"gate      {o['gate_result']}")
    diff = rec["artifacts"].get("diff")
    if diff and files:
        out.append(f"diff.patch {diff}")
        if o["status"] == "pass":
            out.append(f"apply     git -C {repo} apply {diff}")
    return out


def route_code(why: str) -> str:
    """The free-text `route_reason` as one code of record.ROUTE_CODES; first match wins."""
    for test, code in ((lambda s: s.startswith("chosen"), "chosen"),
                       (lambda s: s.startswith("the local preflight passes"), "local_ok"),
                       (lambda s: s.startswith("local attempt"), "local_failed"),
                       (lambda s: s.startswith("no local cell"), "no_local_cell"),
                       (lambda s: "foreign GPU process" in s or "already serving another model" in s, "gpu_held"),
                       (lambda s: "load average" in s, "load_avg"),
                       (lambda s: "not enough RAM" in s, "ram"),
                       (lambda s: "model disk" in s, "disk"),
                       (lambda s: "ollama is not answering" in s or "/api/ps is unreadable" in s, "ollama_down"),
                       (lambda s: "sandbox unusable" in s, "sandbox")):
        if test(why):
            return code
    return "other"


@dataclass
class Job:
    """What every attempt of one `delegate` call shares: written into each run record (record.py `_job_problems`)."""
    job_id: str
    t0: float
    task_ref: Optional[str] = None
    task_kind: Optional[str] = None
    attempt: int = 0

    def meta(self, why: str, sess: Optional[str]) -> dict:
        self.attempt += 1
        m = {"job_id": self.job_id, "attempt": self.attempt, "queue_wait_s": round(time.monotonic() - self.t0, 2), "route_reason_code": route_code(why)}
        for k, v in (("sess", sess if sess != ledgermod.UNATTRIBUTED else None), ("task_ref", self.task_ref), ("task_kind", self.task_kind)):
            if v:
                m[k] = v
        return m


def attempt(bench, cell: mx.Cell, task: DelegateTask, routed: str, why: str, repo: Path, out, retry_of: Optional[str] = None,
            override: str = "none", job: Optional[Job] = None) -> dict:
    bench.delegate_meta = {"routed": routed, "route_reason": why, "reserve_override": override, **({"retry_of": retry_of} if retry_of else {}),
                           **({"requested_model": bench.requested_model} if bench.requested_model else {}),
                           **(job.meta(why, bench.session) if job else {})}
    (rec,) = bench.run_cell(cell, [task], 1)
    for line in summary(rec, repo, cell):
        out(line)
    return rec


def run(a, out, probe, sandbox, ledger_for) -> int:
    t0 = time.monotonic()
    prompt = read_prompt(a)
    repo = Path(a.repo).expanduser().resolve()
    if not repo.is_dir():
        raise DelegateError(f"--repo {a.repo} is not a directory")
    base = resolve_base(repo, a.base)
    for flag, v in (("--max-turns", a.max_turns), ("--timeout", a.timeout)):
        if v < 1:
            raise DelegateError(f"{flag} must be at least 1")
    m = mx.load_matrix(Path(a.matrix or default_matrix()))
    mid = a.model or DEFAULT_MODEL
    if a.model and not any(x["id"] == a.model for x in m.models):
        raise DelegateError(f"--model {a.model!r} is not a model id in the matrix")
    auto = a.tier == "auto" and not a.cell
    cell, cnote = None, ""
    if a.cell:
        cell = pick_cell(m, a.tier, a.cell, a.lane)
    elif a.tier == "local":
        cell = local_cell(m, mid)
    elif a.tier == "cloud":
        cell, cnote = cloud_cell(m, mid, a.lane, a.model is not None)
    else:
        try:
            local = local_cell(m, mid)
        except DelegateError as e:
            local = str(e)
        try:
            cloud, cnote = cloud_cell(m, mid, a.lane, True)
        except DelegateError as e:
            cloud, cnote = str(e), ""
        if all(isinstance(c, str) for c in (local, cloud)):
            raise DelegateError(cloud)
    override = "none"
    for c in ([cell] if not auto else [c for c in (local, cloud) if not isinstance(c, str)]):     # before anything is sent
        o = reserve_override(c, a.claude_limit_reached)
        override = o if o != "none" else override
    task = DelegateTask(prompt, repo, base, a.max_turns, a.timeout, parse_gates(a.gate))
    task_ref, task_kind = getattr(a, "task_ref", None), getattr(a, "task_kind", None)
    if task_ref is not None and not record.TASK_REF.fullmatch(task_ref):
        raise DelegateError("--task-ref must be 1-64 characters of [A-Za-z0-9:_.#-]")
    job = Job("job-" + record.new_run_id(), t0, task_ref, task_kind)
    if gitutil.git(["status", "--porcelain", "--untracked-files=no"], repo, check=False).stdout.strip():
        out(f"WARNING  {repo} has uncommitted changes: the agent works on a clone of {base[:12]}, so it does not see them")
    led, explicit = ledger_for(a, out)
    bench = Bench(m, probe, out=out, sandbox=sandbox, session=a.session, ledger=led, ledger_explicit=explicit)
    bench.run_cap_override = a.max_usd
    bench.requested_model = None if a.cell else mid
    if not auto:
        rec = attempt(bench, cell, task, "local" if cell.lane is None else "cloud",
                      f"chosen: {'--cell ' + a.cell if a.cell else '--tier ' + a.tier}" + (f" ({cnote})" if not a.cell and a.tier == "cloud" and cnote else ""), repo, out,
                      override=override, job=job)
    else:
        why = [f"no local cell: {local}"] if isinstance(local, str) else local_reasons(m, local, probe, sandbox)
        if not why:
            rec = attempt(bench, local, task, "local", "the local preflight passes now", repo, out, override=override, job=job)
            st = rec["outcome"]["status"]
            if st in ("refused", "infra_error") and not bench.halted:      # nothing was measured: the cloud cell gets the one retry
                why = [f"local attempt {rec['run_id']} was {st}: " + "; ".join(rec["preflight"]["reasons"] or [rec["outcome"].get("reason", "no reason recorded")])
                       + (f" ({cnote})" if cnote else "")]
                if isinstance(cloud, str):
                    out(f"no cloud cell to retry on: {cloud}")
                else:
                    rec = attempt(bench, cloud, task, "cloud", why[0], repo, out, retry_of=rec["run_id"], override=override, job=job)
        elif isinstance(cloud, str):
            raise DelegateError(f"the local cell cannot run now ({'; '.join(why)}) and there is no cloud cell: {cloud}")
        else:
            rec = attempt(bench, cloud, task, "cloud", "local preflight fails now: " + "; ".join(why) + (f" ({cnote})" if cnote else ""), repo, out, override=override, job=job)
    if bench.halted:
        out(f"HALT: {bench.halted}")
        return 4
    st = rec["outcome"]["status"]
    return 0 if st == "pass" else 3 if st == "refused" else 1
