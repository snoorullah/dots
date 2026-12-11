"""Run cells x tasks x repeats and write one record per run.

Order inside a cell: preflight (refuse = record `refused`, run nothing) -> start the runtime with the
model (timed) -> per run: probe, fresh clone at base, agent INSIDE THE SANDBOX under harness limits, harness diff,
scope check, clean second clone + gate -> record. The agent never computes the diff, never runs the
gate that counts, and never sees the gate's files as writable.
"""
import json
import os
import shutil
import subprocess
import threading
import time
from pathlib import Path
from typing import Callable, List, Optional
from urllib.parse import urlparse

from . import agent as agentmod
from . import bridge
from . import gitutil, ledger as ledgermod, paths, preflight, record, remote, runtime as rtmod, usage as usagemod, vet as vetmod
from .sandbox import RunPaths, Sandbox, SandboxError
from .gate import gate_passed, run_gate
from .matrix import Cell, Lane, Matrix
from .proc import clean_env, run_group
from .scope import ScopeResult, check_scope
from .task import Task, all_forbidden


class VramSampler:
    """Peak VRAM over a window, from probe.vram_used_mib() once a second. No sample -> no value."""

    def __init__(self, read: Callable[[], Optional[int]], every_s: float = 1.0):
        self.read, self.every_s, self.peak, self._stop = read, every_s, None, threading.Event()
        self._t = threading.Thread(target=self._loop, daemon=True)

    def _loop(self):
        while True:
            v = self.read()
            if v is not None:
                self.peak = v if self.peak is None else max(self.peak, v)
            if self._stop.wait(self.every_s):
                return

    def __enter__(self):
        self._t.start()
        return self

    def __exit__(self, *a):
        self._stop.set()
        self._t.join(timeout=5)


class NoVram:
    """Stands in for VramSampler on a remote runtime: there is no VRAM of ours to sample."""
    peak = None

    def __enter__(self):
        return self

    def __exit__(self, *a):
        pass


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _version(argv: Optional[List[str]]) -> Optional[str]:
    if not argv:
        return None
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=30, env=clean_env())
        out = (p.stdout or p.stderr).strip().splitlines()
        return out[0] if p.returncode == 0 and out else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def vram_reason(cell_id: str, used: int, floor: int, tol: int, procs, own_pids=(), allow_names=()) -> str:
    """Why used VRAM is still above the floor after a cell ended. A process the bench did not start holds it (another session's
    `llm` call, a desktop app): name that process, because the cell is not at fault. Only when nothing foreign is on the GPU, or
    the process list cannot be read, is the cell the one that did not free its memory."""
    others = preflight.foreign(procs or [], own_pids, allow_names) if procs else []
    if others:
        worst = max(others, key=lambda p: p.get("mib") or 0)
        return (f"the GPU is held by a process the bench did not start: pid {worst['pid']} ({worst['name']}) "
                f"holds {worst.get('mib')} MiB, {used} MiB used in all, {floor} MiB before the bench's first cell "
                f"(+{tol} MiB tolerated); cell {cell_id} had already ended")
    return (f"cell {cell_id} did not free its VRAM: {used} MiB used, "
            f"{floor} MiB before the bench's first cell (+{tol} MiB tolerated)")

class Bench:
    def __init__(self, matrix: Matrix, probe, out=print, runs_file: Optional[Path] = None, sandbox: Optional[Sandbox] = None,
                 ledger: Optional[ledgermod.Ledger] = None, session: Optional[str] = None, ledger_explicit: bool = False):
        self.m, self.probe, self.out = matrix, probe, out
        self.ledger = ledger or ledgermod.Ledger(paths.state_dir() / "spend.jsonl")      # one file, one lock, every dispatcher
        self.ledger_explicit = ledger_explicit            # --ledger-path was passed: a ledger other than the default is a choice, not an accident
        self.session = session or os.environ.get("MODEL_BENCH_SESSION") or ledgermod.UNATTRIBUTED   # login to logout: an input, see README
        self.sandbox = sandbox or Sandbox()   # mandatory: there is no way to run an agent without it
        self.runs_file = runs_file or paths.runs_file()
        self.th = preflight.Thresholds.from_table(matrix.preflight)
        self._vram_floor: Optional[int] = None            # lowest used VRAM seen when a cell began: what "gone" means
        self._left: Optional[tuple] = None                # (cell id, runtime, reason) of a cell whose model did not leave
        self.halted: Optional[str] = None                 # set when a run must stop the whole matrix (a key was found in an artifact)
        self._remote: Optional[tuple] = None              # (key file path, runtime log dir) while a remote cell runs
        self.requested_model: Optional[str] = None       # `delegate`: the local model id the caller asked for
        self.delegate_meta: dict = {}                     # `delegate`: routed, route_reason, retry_of: copied into every delegate record
        self.run_cap_override: Optional[float] = None     # `delegate --max-usd`: replaces the derived per-run cap of a priced cell

    # ------------------------------------------------------------------ one cell
    def run_cell(self, cell: Cell, tasks: List[Task], repeat: int) -> List[dict]:
        recs: List[dict] = []
        cell_dir = paths.state_dir() / "cells" / (cell.id.replace("/", "__") + "-" + record.new_run_id())
        rt = rtmod.make_runtime(cell.runtime, cell.model_name, self.m.sampling, cell_dir)
        remote_cell = not rt.local
        remote_pf: Optional[tuple] = None                 # a remote cell's preflight, read once per cell
        drift_base: Optional[tuple] = None                # (key usage, settled, held) just before the cell's first run
        if remote_cell:
            rid = cell.runtime["id"]
            rt.facts.update(endpoint_tag=cell.model["endpoint_tag"][rid], quantization=cell.model["quant"])
            self.watch_key(cell, rt.log_dir)
        agent_version = _version([a for a in cell.agent.get("version_argv", [])])
        load_info: Optional[dict] = None
        start_error: Optional[str] = None
        left_behind = None if remote_cell else self._previous_cell_left_something()   # a remote cell leaves nothing, and reads no VRAM
        vet = self._vet(cell, rt)
        no_gpu: Optional[str] = None       # set once the started server turns out not to use the GPU
        try:
            try:
                rt.ensure_server()
            except rtmod.InfraError as e:
                start_error = str(e)
            for task in tasks:
                for n in range(repeat):
                    if self.halted:
                        break
                    run_id = record.new_run_id()
                    rdir = paths.run_dir(run_id)
                    rdir.mkdir(parents=True, exist_ok=True)
                    base_rec = self._base_record(run_id, cell, task, rt, agent_version, load_info is not None)
                    if vet:
                        base_rec["stack"]["vet"] = vet
                    if remote_cell and cell.lane is Lane.PUBLIC and task.source == "private":
                        # a private task's repo and spec must not reach an endpoint that may keep prompts: the lane is the promise
                        base_rec["preflight"] = {"ok": False, "reasons": [
                            f"lane: task {task.id} is private and cell {cell.id} is on the public lane; a private task runs only on a company-lane cell"]}
                        recs.append(self._finish(base_rec, "refused", rdir))
                        continue
                    if left_behind:  # the previous cell's model is still there: anything measured now would be wrong
                        base_rec["preflight"] = {"ok": False, "reasons": [left_behind]}
                        recs.append(self._finish(base_rec, "refused", rdir))
                        continue
                    if no_gpu:       # the server this cell started is on the CPU: nothing it measures is a GPU number
                        base_rec["preflight"] = {"ok": False, "reasons": [no_gpu]}
                        recs.append(self._finish(base_rec, "refused", rdir))
                        continue
                    if vet and not vet["ok"]:   # a GGUF that failed vet is never handed to llama-server
                        base_rec["stack"]["vet"] = vet
                        base_rec["preflight"] = {"ok": False, "reasons": [f"vet: {x}" for x in vet["findings"]]}
                        recs.append(self._finish(base_rec, "refused", rdir))
                        continue
                    if start_error:  # nothing to measure without a runtime: say why, once per run
                        recs.append(self._finish(base_rec, "infra_error", rdir, reason=start_error))
                        continue
                    # 1. preflight, before the model is (re)loaded: a saturated disk must refuse, not slow the run
                    if remote_cell:   # nothing here is on this machine: no disk, RAM, VRAM or GPU reading, no model file
                        if remote_pf is None:
                            facts = remote.gather(cell, self.sandbox, [paths.work_dir()], self.m.budget)
                            rt.seed_supported, rt.reasoning_supported = facts.seed_supported, facts.reasoning_supported
                            remote_pf = preflight.decide_remote(facts)
                            if preflight.lists_web_search(facts):      # allowed: the shaper blocks any search and the ledger halts on one
                                base_rec["stack"]["web_search_priced"] = True
                        ok, why = remote_pf
                        extra, info = self.budget_reasons(cell, task.id, rt)       # spend caps, per run: the ledger moves between runs
                        why = [*why, *extra]
                        ok = ok and not extra
                        if ok and drift_base is None and info is not None:
                            drift_base = self.ledger.anchor_at(info.get("usage"))
                    else:
                        store = rt.model_store() or (Path(cell.model_name) if cell.runtime["kind"] == "llama-server" else None)
                        size = self._safe(rt.model_size)
                        started = load_info is not None
                        r = self.probe.readings(store, self.th.window_s, self.th.probe_mib)
                        ok, why = preflight.decide(r, self.th, size, rt.own_pids() if started else (),
                                                   rt.gpu_names if started else (), resident=started)
                        why = [*why, *self.sandbox.verdict()]   # no working sandbox, no run
                        ok = not why
                        base_rec["env"] = preflight.env_record(r, own_pids=rt.own_pids() if started else (),
                                                               allow_names=rt.gpu_names if started else ())
                    base_rec["preflight"] = {"ok": ok, "reasons": list(why)}
                    if not ok:
                        recs.append(self._finish(base_rec, "refused", rdir))
                        continue
                    # 2. runtime up (first run of the cell only)
                    if load_info is None:
                        try:
                            load_info = rt.start()
                            if "load_s" in load_info:
                                base_rec["metrics"]["model_load_s"] = round(load_info["load_s"], 3)
                            if "load_s_runtime" in load_info:
                                base_rec["metrics"]["model_load_s_runtime"] = round(load_info["load_s_runtime"], 3)
                            self._fill_stack(base_rec, rt)
                        except rtmod.InfraError as e:
                            start_error = str(e)
                            recs.append(self._finish(base_rec, "infra_error", rdir, reason=start_error))
                            continue
                        gpu = rt.gpu_check(self.probe)
                        if "reason" in gpu:
                            no_gpu = gpu["reason"]
                            base_rec["preflight"] = {"ok": False, "reasons": [no_gpu]}
                            recs.append(self._finish(base_rec, "refused", rdir))
                            continue
                        self._fill_stack(base_rec, rt)
                    else:
                        self._fill_stack(base_rec, rt)
                    try:
                        recs.append(self._one_run(base_rec, cell, task, rt, rdir, n))
                    except rtmod.InfraError as e:
                        recs.append(self._finish(base_rec, "infra_error", rdir, reason=str(e)))
            if remote_cell and drift_base is not None and not self.halted:
                self.drift_check(cell, drift_base)
        finally:
            self._remote = None
            rt.stop()   # unloads only what this bench loaded, kills only what it launched
            if getattr(rt, "started", False) and not left_behind:
                # stop() only ASKS the runtime to let go; the next cell must not begin until it has
                why = self._settle(rt, cell.id, self.th.settle_timeout_s)
                self._left = (cell.id, rt, why) if why else None
                if why:
                    self.out(f"WARNING  {why}; the next cell will be refused")
        return recs

    # ------------------------------------------------------------------ before a llama-server load
    @staticmethod
    def _vet(cell: Cell, rt) -> Optional[dict]:
        """Every GGUF is vetted before llama-server may load it, once per cell. The runtime itself refuses to start
        a model that was not marked vetted here, so no code path loads an unchecked file."""
        if cell.runtime["kind"] != "llama-server":
            return None
        res = vetmod.vet_file(Path(cell.model_name), cell.model.get("sha256", {}).get(cell.runtime["id"]),
                              cell.model.get("chat_template_sha256", {}).get(cell.runtime["id"]))
        rt.vetted = res["ok"]
        return res

    # ------------------------------------------------------------------ between cells
    def _previous_cell_left_something(self) -> Optional[str]:
        """Called as a cell begins. Notes the VRAM level (the lowest seen is "clean"). If the last cell left its
        model behind, look once more: when it has gone since, carry on, otherwise this cell is refused."""
        used = self._safe(self.probe.vram_used_mib)
        if used is not None and (self._vram_floor is None or used < self._vram_floor):
            self._vram_floor = used
        if not self._left:
            return None
        cell_id, prev, why = self._left
        if not self._settle(prev, cell_id, 0.0):
            self._left = None
            return None
        return why

    def _settle(self, rt, cell_id: str, timeout_s: float) -> Optional[str]:
        """None when the runtime reports the model gone and used VRAM is back near the level seen before the bench's
        first cell; otherwise the reason, with the numbers. Waits at most timeout_s in all."""
        t0 = time.monotonic()
        why = rt.wait_gone(timeout_s)
        if why:
            return f"cell {cell_id} left its model loaded: {why}"
        floor, tol = self._vram_floor, self.th.vram_tolerance_mib
        if floor is None:
            return None            # no VRAM reading before the first cell, nothing to compare with
        while True:
            used = self._safe(self.probe.vram_used_mib)
            if used is None:
                return f"cell {cell_id}: used VRAM is unreadable after the cell, so the model leaving the GPU cannot be confirmed"
            if used <= floor + tol:
                return None
            if time.monotonic() - t0 >= timeout_s:
                return vram_reason(cell_id, used, floor, tol, self._safe(getattr(self.probe, "gpu_processes", lambda: None)),
                                   own_pids=self._safe(rt.own_pids) or (), allow_names=getattr(rt, "gpu_names", ()) or ())
            time.sleep(min(0.5, max(0.0, timeout_s - (time.monotonic() - t0))))

    @staticmethod
    def _safe(fn):
        try:
            return fn()
        except rtmod.InfraError:
            return None

    def _base_record(self, run_id, cell, task, rt, agent_version, loaded) -> dict:
        stack = {"model": cell.model["id"], "model_name": cell.model_name, "quant": cell.model.get("quant", "unknown"),
                 "runtime": {"id": cell.runtime["id"], "kind": cell.runtime["kind"]},
                 "agent": {"id": cell.agent["id"], "kind": cell.agent.get("kind", "generic")},
                 "config_hash": cell.config_hash, "cell": cell.id,
                 "sampling": {"requested": dict(self.m.sampling)}}
        if cell.lane is not None:         # a remote cell says where its prompts were allowed to go
            stack["lane"] = cell.lane.value
        for k in ("twin_of", "edit"):     # an edited model names its unedited control (and how it was edited)
            if cell.model.get(k):
                stack[k] = cell.model[k]
        if agent_version:
            stack["agent"]["version"] = agent_version
        stack.update(self._safe(rt.model_digest) or {})
        slot = Path("/run-slot")   # the profile hash is taken over the per-run paths' slots, so it is known before the run
        argv, env, _ = self._launch(cell, rt, "", slot / "agent-config", slot / "worktree", task.max_turns)
        sbx = self.sandbox.stack(argv, RunPaths(slot / "worktree", slot / "bridge", [(slot / "ro", "")], config=slot / "agent-config"), env)
        if sbx:
            stack["sandbox"] = sbx
        rec = {"v": 1, "run_id": run_id, "ts": _now(), "task_id": task.id, "task_hash": task.hash, "base": task.base,
               "stack": stack, "env": {}, "preflight": {"ok": True, "reasons": []},
               "outcome": {"status": "infra_error", "gates": [], "scope_violations": [], "diff_lines": 0},
               "metrics": {}, "artifacts": {}}
        if getattr(task, "delegate", False):      # an ad-hoc run: the prompt's hash stands in for the task, the prompt itself is never recorded
            rec.update(kind="delegate", prompt_sha256=task.hash, **self.delegate_meta)
        return rec

    def _launch(self, cell: Cell, rt, prompt: str, agent_dir: Path, workdir: Path, max_turns: int):
        """(argv, agent-specific env, kind) for one run. Only the agent's own variables: the sandbox clears the rest."""
        kind = cell.agent.get("kind", "generic")
        ctx = {"prompt": prompt, "endpoint": rt.endpoint, "model_name": cell.model_name, "model": cell.model_name,
               "port": str(getattr(rt, "port", "")), "host": "127.0.0.1", "agent_dir": str(agent_dir),
               "workdir": str(workdir), "max_turns": str(max_turns),
               "temperature": str(self.m.sampling["temperature"]), "seed": str(self.m.sampling["seed"])}
        argv = agentmod.render(cell.agent["launch"], ctx)
        env = {k: agentmod.render([v], ctx)[0] for k, v in cell.agent.get("env", {}).items()}
        if kind == "pi":
            env["PI_CODING_AGENT_DIR"] = str(agent_dir)
        return argv, env, kind

    @staticmethod
    def _extra_ro(cell: Cell, rt, agent_dir: Path, workdir: Path) -> List[Path]:
        """Paths the matrix lists as `ro_paths` for this agent, bound read-only (only if they exist)."""
        ctx = {"endpoint": rt.endpoint, "agent_dir": str(agent_dir), "workdir": str(workdir), "host": "127.0.0.1",
               "model": cell.model_name, "model_name": cell.model_name, "prompt": "", "port": str(getattr(rt, "port", "")),
               "max_turns": "", "temperature": "", "seed": ""}
        return [Path(p) for p in agentmod.render(cell.agent.get("ro_paths", []), ctx) if Path(p).exists()]

    def _fill_stack(self, rec, rt) -> None:
        v = rt.version()
        if v:
            rec["stack"]["runtime"]["version"] = v
        rec["stack"]["runtime"].update(rt.facts)
        eff = rt.sampling_in_effect()
        if eff:
            rec["stack"]["sampling"]["in_effect"] = eff

    def watch_key(self, cell: Cell, log_dir: Path) -> None:
        """From here on every finished remote run is searched for the key (see leak_check)."""
        self._remote = (os.environ.get(cell.runtime["key_env"]), log_dir)

    def run_cap(self, price_prompt: Optional[float], price_completion: Optional[float], reasoning: bool) -> float:
        """The per-run cap: the matrix's derived one, or `run_cap_override` for a priced cell (a free cell stays at 0)."""
        cap = self.m.budget.run_cap(price_prompt, price_completion, reasoning)
        return self.run_cap_override if self.run_cap_override is not None and cap > 0 else cap

    def budget_reasons(self, cell: Cell, task_id: str, rt, run_cap: Optional[float] = None) -> tuple:
        """(reasons, key data): why the next run of this task on this cell may not start, from the spend ledger and the key's own
        limits. No [budget] table, a halted ledger, any cap that the run's projected cost would pass, a key with less credit left than
        that, a free model without the day's requests: each a reason with its numbers. Nothing is reserved here."""
        b = self.m.budget
        if b is None:
            return ["no [budget] table in the matrix: a remote cell never runs without its spend caps"], None
        if not self.ledger_explicit and self.ledger.path != paths.default_ledger():
            return [f"ledger: {self.ledger.path} is not the shared default ({paths.default_ledger()}), so the total and week caps would count "
                    f"only what this file holds; pass --ledger-path {self.ledger.path} to say that is meant"], None
        rid = cell.runtime["id"]
        price = cell.model.get("price_per_m", {}).get(rid) or {}
        free = cell.model_name.endswith(":free")
        run_cap = self.run_cap(price.get("prompt"), price.get("completion"), rt.reasoning_supported) if run_cap is None else run_cap
        try:
            usd, reqs = self.ledger.projection(cell.id, task_id, run_cap, b.profile_requests)
            why = self.ledger.check_run(b, self.session, run_cap, usd)
        except ledgermod.LedgerError as e:
            return [f"budget: {e}"], None
        try:
            info = remote.key_data(cell)
        except remote.KeyRefused as e:
            return [*why, str(e)], None
        if not free:
            lim = info.get("limit")
            problem = preflight.key_limit_problem(float(lim) if isinstance(lim, (int, float)) and not isinstance(lim, bool) else None,
                                                  b.total_usd + preflight.KEY_LIMIT_SLACK)
            if problem:
                why.append(problem)
        left = info.get("limit_remaining")
        if isinstance(left, (int, float)) and not isinstance(left, bool) and left < usd - ledgermod.EPS:
            why.append(f"credit: the key has {left:g} USD left under its own limit, this run is projected at {usd:.6f}")
        if free:
            quota = (info.get("free_model_daily_requests") or {}).get("remaining")
            problem = preflight.free_quota_problem(quota if isinstance(quota, int) else None, reqs)
            if problem:
                why.append(problem)
        return why, info

    def drift_check(self, cell: Cell, base: tuple) -> None:
        """After a remote cell: the key's own usage against what the ledger holds for the same span. Spend the ledger did not see
        halts the bench (and says so in the ledger, for every dispatcher): a route whose usage we failed to parse would otherwise
        spend unseen."""
        try:
            now = remote.key_data(cell).get("usage")
        except remote.KeyRefused:
            return
        usage0, settled0, held0 = base
        if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in (usage0, now)):
            return
        settled1, held1 = self.ledger.totals()
        ds = settled1 - settled0
        why = ledgermod.drift(ds, max(0.0, (settled1 + held1) - (settled0 + held0) - ds), now - usage0,
                              self.m.budget.price_drift_pct if self.m.budget else 10.0)
        if why:
            self.halted = why
            self.ledger.halt(why)

    def leak_check(self, rec: dict, rdir: Path) -> Optional[str]:
        """After a remote run: is the key in the run dir, the runs file, the spend ledger, the runtime log or the record itself?
        Names the files, never the key. Anything found halts the matrix: the key must be rotated."""
        key_file, log_dir = self._remote
        if not key_file:
            return None
        try:
            hits = remote.scan_artifacts(key_file, [rdir, self.runs_file, self.ledger.path, log_dir / "runtime.log"])
            if remote.holds_key(key_file, json.dumps(rec).encode()):
                hits.append(Path("<this run's record>"))
        except bridge.UpstreamError as e:
            return f"key_leak_check: the key cannot be read to search for it ({e})"
        if hits:
            return "key_leak: the key was found in " + ", ".join(sorted({h.name for h in hits})[:5]) + "; rotate it"
        return None

    @staticmethod
    def _usage_lines(rdir: Path) -> Optional[List[dict]]:
        f = rdir / "usage.jsonl"
        return [json.loads(l) for l in f.read_text().splitlines() if l.strip()] if f.exists() else None

    @staticmethod
    def _apply_usage(rec: dict, lines: List[dict]) -> Optional[str]:
        """A remote run's usage lines summed into its record: tokens, cost, the providers that served it. Returns the reason when a
        provider other than the pin served a request (such a run is not comparable, whatever the gate said)."""
        s = usagemod.summarize(lines, rec["stack"]["runtime"]["endpoint_tag"])
        rec["metrics"].update(s.metrics)
        if s.providers:
            rec["stack"]["runtime"]["providers_served"] = s.providers
        if s.errors:
            rec["outcome"]["upstream_errors"] = s.errors
        if s.mismatch:
            rec["outcome"]["provider_mismatch"] = True
        return s.mismatch

    def _finish(self, rec: dict, status: str, rdir: Path, reason: Optional[str] = None, **outcome) -> dict:
        if self._remote is not None:
            lines = self._usage_lines(rdir)
            if lines is not None:
                self.ledger.settle_late(rec["run_id"], lines)
                mismatch = self._apply_usage(rec, lines)
                v = usagemod.verdict(lines, status, rec["stack"].get("lane", "public"))
                if mismatch:
                    status, reason = "infra_error", mismatch
                elif v and v.status != status:
                    status, reason = v.status, v.reason
                    if status == "refused":       # nothing was measured: the record says why, as a preflight refusal does
                        rec["preflight"] = {"ok": False, "reasons": [reason]}
                if v and v.halt:      # a cap the whole bench spends against: nothing more runs
                    self.halted = self.halted or v.halt
            leak = self.leak_check(rec, rdir)
            if leak:
                status, reason, self.halted = "infra_error", leak, leak
        rec["outcome"]["status"] = status
        rec["outcome"].update(outcome)
        if reason:
            rec["outcome"]["reason"] = reason
        rec["artifacts"]["dir"] = str(rdir)
        record.append_record(self.runs_file, rec)
        self.out(f"{rec['run_id']}  {rec['stack']['cell']}  {rec['task_id']}  {status}" + (f"  ({reason})" if reason else ""))
        return rec

    # ------------------------------------------------------------------ one run
    def _one_run(self, rec: dict, cell: Cell, task: Task, rt, rdir: Path, n: int) -> dict:
        repo = task.repo_path
        work = paths.work_dir() / rec["run_id"]
        wt_agent, wt_gate = work / "agent", work / "gate"
        t_total = time.monotonic()
        try:
            probe = rt.probe()
            m = rec["metrics"]
            if "ttft_s" in probe:
                m["ttft_s"] = round(probe["ttft_s"], 4)
            for k, name in (("tokens_per_s", "probe_tokens_per_s"), ("prompt_tokens_per_s", "probe_prompt_tokens_per_s")):
                if k in probe:
                    m[name] = round(probe[k], 3)
            if "source" in probe:
                m["probe_source"] = probe["source"]

            base_sha = gitutil.checkout_add(repo, wt_agent, task.base, task.overlay)
            try:   # BEFORE the agent runs: copy .git to a harness-owned dir, read the alternates once, record what .git is
                sealed = gitutil.seal(wt_agent, work / "sealed.git", repo)
            except gitutil.GitTamper as e:
                return self._finish(rec, "infra_error", rdir, reason=f"tampered: {e}")
            agent_dir = work / "agent-config"
            argv, env, kind = self._launch(cell, rt, task.spec, agent_dir, wt_agent, task.max_turns)
            agentmod.prepare(kind, agent_dir, rt.endpoint, cell.model_name, self.m.sampling)
            run = RunPaths(wt_agent, work / "bridge",
                           [*[(p, "object store the shared clone reads") for p in sealed.stores],
                            *[(p, "matrix ro_paths") for p in self._extra_ro(cell, rt, agent_dir, wt_agent)]],
                           config=agent_dir)
            port = urlparse(rt.endpoint).port
            counter = agentmod.TurnCounter(cell.agent.get("turns", "none"), task.max_turns)
            before = rt.counters()
            shape_args = {}
            if not rt.local:     # what this run is pinned to, written beside the run's other artifacts so the record can prove it
                shape = remote.shape_for(cell, self.m.sampling, f"mb-{rec['run_id']}", rt.seed_supported, self.m.budget, rt.reasoning_supported)
                shape_file = rdir / "shape.json"
                shape_file.write_text(shape.to_json())
                rec["artifacts"]["shape"] = str(shape_file)
                b = self.m.budget
                budget_file = rdir / "budget.json"
                budget_file.write_text(ledgermod.RunBudget(
                    run=rec["run_id"], cell=cell.id, task=task.id, session=self.session, total=b.total_usd, session_cap=b.session_usd,
                    week=b.week_usd, run_cap=self.run_cap(shape.price_prompt, shape.price_completion, rt.reasoning_supported),
                    max_requests=b.max_requests_per_run, retries=b.retries, free_rpm=b.free_rpm if shape.free else None).to_json())
                rec["artifacts"]["budget"] = str(budget_file)
                usage_file = rdir / "usage.jsonl"
                usage_file.touch(mode=0o600)       # a run that sent nothing still has its (empty) usage: requests = 0
                rec["artifacts"]["usage"] = str(usage_file)
                shape_args = {"shape": shape_file, "usage": usage_file, "ledger": self.ledger.path, "budget": budget_file}
            with (VramSampler(self.probe.vram_used_mib) if rt.local else NoVram()) as vram:
                try:
                    with self.sandbox.bridge(run.bridge_dir, port if rt.local else None, cell.runtime["kind"], rdir / "bridge.jsonl",
                                             **rt.bridge_args(), **shape_args):
                        w = self.sandbox.wrap(argv, env, run, port)
                        res = run_group(w.argv, wt_agent, w.env, task.timeout_s, rdir / "transcript.jsonl",
                                        rdir / "agent.stderr", counter)
                except SandboxError as e:
                    return self._finish(rec, "infra_error", rdir, reason=f"sandbox: {e}")
                except OSError as e:
                    return self._finish(rec, "agent_error", rdir, reason=f"cannot launch agent: {e}")
            after = rt.counters()
            blog = rdir / "bridge.jsonl"      # what the agent asked the runtime for, and what the bridge refused
            if blog.exists():
                rec["artifacts"]["bridge_log"] = str(blog)
                denied = sum('"verdict": "deny"' in l for l in blog.read_text().splitlines())
                if denied:
                    rec["outcome"]["bridge_denied"] = denied

            m["wall_s"] = round(res.wall_s, 3)
            if counter.kind != "none":
                m["turns"] = counter.turns
            retries = agentmod.api_retries(rdir / "transcript.jsonl")
            if retries:
                m["api_retries"] = retries
            if vram.peak is not None:
                m["peak_vram_mib"] = vram.peak
            delta = rtmod.counters_delta(before, after)
            for k in ("generated_tokens", "prompt_tokens", "tokens_per_s", "prompt_tokens_per_s"):
                if k in delta:
                    m[k] = round(delta[k], 3) if isinstance(delta[k], float) else delta[k]
            if delta:
                m["tokens_source"] = "llama-server /metrics counters, delta over the agent run"

            rec["artifacts"].update(transcript=str(rdir / "transcript.jsonl"), stderr=str(rdir / "agent.stderr"))
            # the agent's .git must still be the one the harness created, before ANY host-side step touches its checkout
            try:
                sealed.verify()
            except gitutil.GitTamper as e:
                return self._finish(rec, "infra_error", rdir, reason=f"tampered: {e}")
            # harness-side diff and scope, whatever the agent did or claimed (git runs on the SEALED git dir, hardened)
            try:
                d = gitutil.harness_diff(wt_agent, base_sha, sealed)
            except RuntimeError as e:   # the agent left a tree git cannot index; that is its failure to explain, not a crash of the bench
                return self._finish(rec, "agent_error", rdir, reason=f"the harness could not index the agent's tree: {str(e)[:200]}")
            patch, changes = d.patch, d.changes
            (rdir / "diff.patch").write_bytes(patch)
            rec["artifacts"].update(transcript=str(rdir / "transcript.jsonl"), stderr=str(rdir / "agent.stderr"),
                                    diff=str(rdir / "diff.patch"))
            if (rt.log_dir / "runtime.log").exists():
                rec["artifacts"]["runtime_log"] = str(rt.log_dir / "runtime.log")
            delegate = getattr(task, "delegate", False)
            if delegate:        # no allowed-paths list: every changed path is reported, the caller reviews them
                sc = ScopeResult(diff_lines=sum(a + dl for _, a, dl, _ in changes))
                rec["outcome"]["files"] = sorted(c[0] for c in changes)
            else:
                sc = check_scope(changes, task.allowed_paths, all_forbidden(task, wt_agent), task.max_diff_lines)
            sc.violations.extend(d.special)   # symlinks, gitlinks and nested .git: never copied, never applied
            out = {"scope_violations": sc.violations, "diff_lines": sc.diff_lines}
            if res.killed:
                rec["outcome"]["limit"] = "max_turns" if res.killed == "turns" else "timeout_s"
                return self._finish(rec, "timeout", rdir, **out)
            if res.returncode != 0:
                return self._finish(rec, "agent_error", rdir, reason=f"agent exited {res.returncode}", **out)
            err = agentmod.transcript_error(cell.agent.get("turns", "none"), rdir / "transcript.jsonl")
            if err:
                return self._finish(rec, "agent_error", rdir, reason=str(err)[:300], **out)
            if sc.violations:
                return self._finish(rec, "fail_scope", rdir, **out)

            if delegate and not patch:
                return self._finish(rec, "agent_error", rdir, reason="the agent finished but changed nothing", **out)
            # clean second worktree: base + the harness's diff, then the gate
            gitutil.checkout_add(repo, wt_gate, task.base, task.overlay)
            ok, why = gitutil.apply_patch(wt_gate, patch)
            if not ok:
                return self._finish(rec, "infra_error", rdir, reason=f"diff does not apply to a clean base: {why}", **out)
            results = []
            if task.gate:
                results = run_gate(wt_gate, task.gate, task.timeout_s, rdir / "gate", self.sandbox)
                rec["artifacts"]["gate_dir"] = str(rdir / "gate")
            out["gates"] = results
            m["total_s"] = round(time.monotonic() - t_total, 3)
            passed = gate_passed(results, task.gate)
            if delegate:
                out["gate_result"] = ("pass" if passed else "fail") if task.gate else "none"
            return self._finish(rec, "pass" if passed else "fail_gate", rdir, **out)
        finally:
            gitutil.checkout_remove(wt_agent)
            gitutil.checkout_remove(wt_gate)
            shutil.rmtree(work, ignore_errors=True)
