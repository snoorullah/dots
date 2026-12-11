"""Preflight: refuse to run on a busy machine. A refusal is recorded; nothing is run.

decide() is pure: readings in, verdict out, so every refusal is testable from injected numbers.
SysProbe reads the real machine (/proc, /sys, nvidia-smi); a reading it cannot take is ABSENT from
the readings dict, and decide() refuses on an absent reading when strict (the default).
"""
import os
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

from .matrix import Lane

MIB = 1 << 20
GIB = 1 << 30


@dataclass
class Thresholds:
    max_disk_util: float = 0.30       # fraction of wall time the model disk spent doing IO
    ram_factor: float = 1.15          # memory a model needs = its size x this (weights + cache), wherever it sits
    ram_headroom_gib: float = 2.0     # RAM kept free on top of whatever part of the model spills out of VRAM
    max_load_per_cpu: float = 0.5     # 1-minute load average per logical CPU
    max_foreign_gpu_mib: int = 512    # VRAM held by processes that are not ours
    window_s: float = 3.0             # how long the disk is sampled
    max_load_s: float = 120.0         # a model must load from its disk within this, at the measured read speed
    probe_mib: int = 512              # how much of the largest model file the read probe reads (O_DIRECT)
    strict: bool = True               # an unmeasurable reading refuses
    settle_timeout_s: float = 90.0    # after a cell: how long to wait for its model to leave the runtime and the VRAM
    vram_tolerance_mib: int = 512     # VRAM may sit this far above the level seen before the bench's first cell

    @classmethod
    def from_table(cls, t: dict) -> "Thresholds":
        return cls(**{k: t[k] for k in cls.__dataclass_fields__ if k in t})


def foreign(procs: Iterable[dict], own_pids: Iterable[int] = (), allow_names: Iterable[str] = ()) -> List[dict]:
    own, allow = set(own_pids), list(allow_names)
    # matched against the full path: Ollama's runner is /usr/local/lib/ollama/llama-server, whose basename
    # alone says nothing about Ollama, while a standalone llama-server elsewhere stays foreign
    return [p for p in procs if p["pid"] not in own and not any(n in p["name"] for n in allow)]


def decide(r: dict, th: Thresholds, model_size_bytes: Optional[int],
           own_pids: Iterable[int] = (), allow_names: Iterable[str] = (),
           resident: bool = False) -> Tuple[bool, List[str]]:
    """`resident`: the bench's own runtime already holds this model (a later task of the same cell).
    Its memory is then accounted for, so only headroom is asked of RAM and the load is not re-checked."""
    why: List[str] = []

    def unmeasured(what):
        if th.strict:
            why.append(f"unmeasured: {what} (strict preflight refuses without it)")

    # The load either fits its budget at the measured read speed or it does not. %util is kept only as
    # the fallback when no read could be measured: on an NVMe it reads high while the disk has room.
    if resident:
        pass                     # already loaded: the disk no longer stands between the model and the GPU
    elif "read_mbps" in r and model_size_bytes is not None:
        load_s = model_size_bytes / (r["read_mbps"] * 1e6)
        if load_s > th.max_load_s:
            why.append(f"model disk too slow: reads {r['read_mbps']:.0f} MB/s, so {model_size_bytes / GIB:.1f} GiB "
                       f"would take {load_s:.0f} s to load, budget {th.max_load_s:.0f} s")
    elif "disk_util" not in r:
        unmeasured("model disk read speed or utilisation")
    elif r["disk_util"] > th.max_disk_util:
        why.append(f"model disk busy: {r['disk_util']:.0%} utilised over the window, limit {th.max_disk_util:.0%}")
    if model_size_bytes is None or "mem_available_bytes" not in r:
        unmeasured("model size or available RAM")
    else:
        # RAM must hold only what will sit in RAM: the part of the model that free VRAM cannot take, plus
        # headroom. With no GPU reading the whole model is assumed to land in RAM (the conservative case).
        need = 0.0 if resident else model_size_bytes * th.ram_factor
        gpu = r.get("gpu")
        free_vram = (gpu["vram_total_mib"] - gpu["vram_used_mib"]) * MIB if gpu else 0
        spill = max(0.0, need - free_vram)
        ram_needed = spill + th.ram_headroom_gib * GIB
        if r["mem_available_bytes"] < ram_needed:
            where = (f"{spill / MIB:.0f} MiB of the model spills out of {free_vram / MIB:.0f} MiB free VRAM"
                     if gpu else "no GPU reading, so the whole model is counted against RAM")
            why.append(f"not enough RAM: {r['mem_available_bytes'] / MIB:.0f} MiB available, "
                       f"{ram_needed / MIB:.0f} MiB needed ({where}, plus {th.ram_headroom_gib} GiB headroom)")
    if "load1" not in r or "cpus" not in r:
        unmeasured("load average")
    elif r["load1"] > th.max_load_per_cpu * r["cpus"]:
        why.append(f"load average {r['load1']:.2f} above {th.max_load_per_cpu * r['cpus']:.2f} "
                   f"({th.max_load_per_cpu} per CPU x {r['cpus']})")
    if "gpu_processes" not in r:
        unmeasured("GPU processes")
    else:
        for p in foreign(r["gpu_processes"], own_pids, allow_names):
            if p["mib"] > th.max_foreign_gpu_mib:
                why.append(f"foreign GPU process pid {p['pid']} ({p['name']}) holds {p['mib']} MiB, limit {th.max_foreign_gpu_mib}")
    return (not why), why


@dataclass
class RemoteFacts:
    """Everything a remote cell's preflight decides on, already read: no disk, RAM, VRAM, GPU or model file is involved. A
    reading that could not be taken is None (strict: a missing reading refuses, as it does for a local cell)."""
    lane: Lane
    free: bool                                 # the model id ends in :free
    pin_tag: str                               # the endpoint slug the matrix pins
    quant: Optional[str]                       # the quantization the matrix expects the pinned endpoint to serve
    key_problem: Optional[str]                 # the key is unusable or reachable by the agent (None: fine)
    key_limit_remaining: Optional[float]       # credit the key's own limit has left (None: no limit reported)
    endpoints: Optional[List[dict]]            # the public endpoint listing for the model: [{tag, quantization, ...}]
    zdr_tags: Optional[Set[str]]               # the endpoint tags on the zero-data-retention list (read for the company lane only)
    sandbox: List[str]                         # sandbox.verdict()
    seed_supported: bool = False               # the pinned endpoint lists `seed` among its supported parameters
    reasoning_supported: bool = False          # the pinned endpoint lists `reasoning`: the shaper may cap it
    pinned_price: Optional[Tuple[float, float]] = None    # the matrix's price_per_m, (prompt, completion) USD per 1M tokens; None for :free
    price_drift_pct: float = 10.0              # how far the live price may be from the pinned one before the cell is refused
    key_usage: Optional[float] = None          # the key's all-time `usage`, USD, read when the facts were gathered
    free_remaining: Optional[int] = None       # free-tier requests the key may still make today (None: not reported)
    key_limit: Optional[float] = None          # the key's own spending limit, USD (None: the key has NO limit)
    key_limit_max: Optional[float] = None      # the most a paid cell's key may be limited to: [budget] total_usd + KEY_LIMIT_SLACK (None: unknown)


def _per_m(v) -> Optional[float]:
    """An endpoint's price per token, as the API gives it (a decimal string), in USD per 1M tokens; None when it cannot be read."""
    try:
        x = float(v) * 1e6
    except (TypeError, ValueError):
        return None
    return x if x >= 0 and x == x and x != float("inf") else None


def lists_web_search(f: "RemoteFacts") -> bool:
    """True when the pinned endpoint lists a nonzero per-search price. It is allowed (see price_problem); the run's stack records it."""
    hit = next((e for e in f.endpoints or [] if e.get("tag") == f.pin_tag), {})
    live = hit.get("pricing") if isinstance(hit.get("pricing"), dict) else {}
    try:
        return float(live.get("web_search")) != 0
    except (TypeError, ValueError):
        return live.get("web_search") is not None


def price_problem(f: RemoteFacts, hit: dict) -> Optional[str]:
    """Why the live price of the pinned endpoint refuses the cell: unreadable, a free model that is priced, or a price further from the
    matrix's than the allowance in either direction (a cut means the pin is stale as surely as a rise means it is dear)."""
    live = hit.get("pricing") if isinstance(hit.get("pricing"), dict) else {}
    lp, lc = _per_m(live.get("prompt")), _per_m(live.get("completion"))
    if lp is None or lc is None:
        return (f"unmeasured: the price of endpoint {f.pin_tag} (a price that cannot be read cannot be checked against the matrix's; "
                f"strict preflight refuses without it)")
    # per-request and per-image charges are outside max_price's token prices. A per-search price (`web_search`) is allowed: the shaper
    # denies every field that could enable a search and the ledger halts on a usage that reports one, so it can never be billed.
    for k in ("request", "image"):
        v = live.get(k)
        if v is None:
            continue
        try:
            x = float(v)
        except (TypeError, ValueError):
            x = float("nan")
        if not x == 0:
            return (f"price: endpoint {f.pin_tag} lists a {k} price of {v!r} (USD): the bench pays tokens only, "
                    f"so an endpoint that bills per {k} is refused")
    if f.pinned_price is None:
        if lp > 0 or lc > 0:
            return (f"price drift: endpoint {f.pin_tag} lists {lp:.4g} / {lc:.4g} USD per 1M tokens (prompt / completion) "
                    f"for a model the matrix runs free: a free cell may not be billed")
        return None
    pp, pc = f.pinned_price
    worst = max((abs(l - p) / p * 100 if p > 0 else (float("inf") if l > 0 else 0.0)) for l, p in ((lp, pp), (lc, pc)))
    if round(worst, 6) > f.price_drift_pct:
        return (f"price drift: endpoint {f.pin_tag} lists {lp:.4g} / {lc:.4g} USD per 1M tokens (prompt / completion), "
                f"the matrix pins {pp:.4g} / {pc:.4g}: {worst:.0f}% apart, over the {f.price_drift_pct:g}% allowed")
    return None


KEY_LIMIT_SLACK = 0.25      # a key may be limited this far above the bench's total cap, no further


def key_limit_problem(limit: Optional[float], ceiling: Optional[float]) -> Optional[str]:
    """Why a PAID cell's key is refused for its own spending limit: none at all, or above the bench's total cap plus the slack. The
    key's limit is the one cap the bench does not write itself, so it is what stops spend a bug in the ledger would miss."""
    if ceiling is None:
        return "key limit: the bench's total cap is unknown, so the key's spending limit cannot be checked (strict preflight refuses)"
    if limit is None:
        return (f"key limit: the key has no spending limit; a paid cell needs a key limited to at most {ceiling:g} USD "
                f"(the total cap plus {KEY_LIMIT_SLACK:g})")
    if limit > ceiling + 1e-9:
        return f"key limit: the key's spending limit is {limit:g} USD, over the {ceiling:g} USD allowed (the total cap plus {KEY_LIMIT_SLACK:g})"
    return None


def free_quota_problem(remaining: Optional[int], projected_requests: int) -> Optional[str]:
    """Why a free-model run is refused for want of daily quota (None: fine, or the key reports no free quota to guard)."""
    if remaining is None or remaining >= projected_requests:
        return None
    return f"free tier: {remaining} requests left today, this run is projected at {projected_requests}"


def decide_remote(f: RemoteFacts) -> Tuple[bool, List[str]]:
    """(ok, reasons). Pure. The company lane refuses what it cannot show to be zero-data-retention and never falls back."""
    why: List[str] = list(f.sandbox)
    if f.key_problem:
        why.append(f.key_problem)
    else:
        if f.key_limit_remaining is not None and f.key_limit_remaining <= 0:
            why.append(f"the key has no credit left (limit_remaining {f.key_limit_remaining:g})")
        if not f.free:
            problem = key_limit_problem(f.key_limit, f.key_limit_max)
            if problem:
                why.append(problem)
    if f.endpoints is None:
        why.append("unmeasured: the endpoint listing for the pin (strict preflight refuses without it)")
    else:
        hit = next((e for e in f.endpoints if e.get("tag") == f.pin_tag), None)
        if hit is None:
            why.append(f"pinned endpoint {f.pin_tag} is not offered for this model (offered: {sorted(str(e.get('tag')) for e in f.endpoints)})")
        else:
            if f.quant and hit.get("quantization") not in (None, f.quant):
                why.append(f"quantization: the matrix pins {f.quant}, endpoint {f.pin_tag} serves {hit.get('quantization')}")
            problem = price_problem(f, hit)
            if problem:
                why.append(problem)
    if f.lane is Lane.COMPANY:
        if f.free:
            why.append("privacy: a free model is not allowed on the company lane (free endpoints may keep and train on prompts)")
        if f.zdr_tags is None:
            why.append("privacy: the zero-data-retention endpoint list cannot be read, so the pin cannot be shown to be ZDR")
        elif f.pin_tag not in f.zdr_tags:
            why.append(f"privacy: pinned endpoint {f.pin_tag} is not on the zero-data-retention list; the company lane never falls back to another")
    return not why, why


def env_record(r: dict, swap_used_bytes: Optional[int] = None, own_pids=(), allow_names=()) -> dict:
    """The record's `env` object: only what was measured."""
    e: dict = {}
    g = r.get("gpu", {})
    for src, dst in (("name", "gpu"), ("driver", "gpu_driver"), ("vram_total_mib", "vram_total_mib"),
                     ("vram_used_mib", "vram_used_mib_before")):
        if src in g:
            e[dst] = g[src]
    if "mem_available_bytes" in r:
        e["ram_available_mib"] = r["mem_available_bytes"] // MIB
    swap = swap_used_bytes if swap_used_bytes is not None else r.get("swap_used_bytes")
    if swap is not None:
        e["swap_used_mib"] = swap // MIB
    if "read_mbps" in r:
        e["model_disk_read_mbps"] = round(r["read_mbps"], 1)
        e["model_disk_read_probe_mib"] = r["read_probe_mib"]
    if "disk_util" in r:
        e["model_disk_util"] = round(r["disk_util"], 4)
        e["model_disk_window_s"] = r.get("window_s", 0)
    for k in ("load1", "load5", "load15", "cpus"):
        if k in r:
            e[k] = r[k]
    if "gpu_processes" in r:
        e["other_gpu_processes"] = foreign(r["gpu_processes"], own_pids, allow_names)
    return e


# ---- parsers (pure) -------------------------------------------------------------------------

def parse_meminfo(txt: str) -> Dict[str, int]:
    kb = {}
    for line in txt.splitlines():
        k, _, v = line.partition(":")
        if v.split():
            kb[k] = int(v.split()[0])
    out = {}
    if "MemAvailable" in kb:
        out["mem_available_bytes"] = kb["MemAvailable"] * 1024
    if "SwapTotal" in kb and "SwapFree" in kb:
        out["swap_used_bytes"] = (kb["SwapTotal"] - kb["SwapFree"]) * 1024
    return out


def parse_diskstats(txt: str, name: str) -> Optional[int]:
    """io_ticks (ms the device spent doing IO) of device `name`, or None."""
    for line in txt.splitlines():
        f = line.split()
        if len(f) > 12 and f[2] == name:
            return int(f[12])
    return None


def util_from_ticks(t0: int, t1: int, wall_s: float) -> float:
    return max(0.0, min(1.0, (t1 - t0) / (wall_s * 1000.0)))


def parse_compute_apps(txt: str) -> List[dict]:
    out = []
    for line in txt.splitlines():
        f = [x.strip() for x in line.split(",")]
        if len(f) == 3 and f[0].isdigit() and f[2].isdigit():
            out.append({"pid": int(f[0]), "name": f[1], "mib": int(f[2])})
    return out


def parse_gpu(txt: str) -> dict:
    f = [x.strip() for x in txt.strip().splitlines()[0].split(",")] if txt.strip() else []
    if len(f) != 4 or not (f[2].isdigit() and f[3].isdigit()):
        return {}
    return {"name": f[0], "driver": f[1], "vram_total_mib": int(f[2]), "vram_used_mib": int(f[3])}


# ---- the real machine -----------------------------------------------------------------------

def _run(argv) -> Optional[str]:
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=15)
        return p.stdout if p.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def descendants(pid: int) -> set:
    kids: Dict[int, List[int]] = {}
    for d in Path("/proc").iterdir():
        if d.name.isdigit():
            try:
                stat = (d / "stat").read_text()
                ppid = int(stat[stat.rindex(")") + 2:].split()[1])
                kids.setdefault(ppid, []).append(int(d.name))
            except (OSError, ValueError):
                continue
    out, todo = {pid}, [pid]
    while todo:
        for k in kids.get(todo.pop(), []):
            if k not in out:
                out.add(k)
                todo.append(k)
    return out


def disk_of(major: int, minor: int, sysfs: str = "/sys") -> Optional[str]:
    """The WHOLE disk behind a block device. A partition shares its disk's queue with every other
    partition on it, so its own counters miss a neighbour saturating the disk (Timeshift on sda1
    starved models on sda2 while sda2 read 0%)."""
    link = os.path.realpath(os.path.join(sysfs, "dev", "block", f"{major}:{minor}"))
    if os.path.exists(os.path.join(link, "partition")):
        link = os.path.dirname(link)
    name = os.path.basename(link)
    return name if os.path.isdir(os.path.join(sysfs, "block")) and name else None


def block_device(path: Path) -> Optional[str]:
    try:
        st = os.stat(path)
        return disk_of(os.major(st.st_dev), os.minor(st.st_dev))
    except OSError:
        return None


def read_speed(store, probe_mib: int = 512):
    """(MB/s, MiB read) reading the largest file under `store` (or `store` itself) with O_DIRECT,
    so the page cache cannot flatter the number. None when nothing readable is there."""
    import mmap
    store = Path(store)
    files = [store] if store.is_file() else [p for p in store.rglob("*") if p.is_file() and not p.is_symlink()]
    files = [f for f in files if os.access(f, os.R_OK)]
    if not files:
        return None
    target = max(files, key=lambda f: f.stat().st_size)
    want = min(probe_mib << 20, target.stat().st_size) // (1 << 20) * (1 << 20)
    if want <= 0:
        return None
    buf = mmap.mmap(-1, 16 << 20)          # page-aligned, as O_DIRECT requires
    try:
        fd = os.open(target, os.O_RDONLY | getattr(os, "O_DIRECT", 0))
    except OSError:
        fd = os.open(target, os.O_RDONLY)   # a filesystem without O_DIRECT (e.g. tmpfs): still a real read
    got, t0 = 0, time.monotonic()
    try:
        view = memoryview(buf)
        while got < want:
            n = os.readv(fd, [view[:min(len(buf), want - got)]])   # MiB-aligned slices keep O_DIRECT happy
            if n <= 0:
                break
            got += n
    finally:
        os.close(fd); view.release(); buf.close()
    dt = time.monotonic() - t0
    if got == 0 or dt <= 0:
        return None
    return got / 1e6 / dt, got >> 20


class SysProbe:
    def vram_used_mib(self) -> Optional[int]:
        g = _run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"])
        try:
            return int(g.strip().splitlines()[0]) if g else None
        except (ValueError, IndexError):
            return None

    """Takes real readings. Anything it cannot read is left out of the dict."""

    def gpu_processes(self) -> Optional[List[dict]]:
        """nvidia-smi's compute processes now, or None when it cannot be read."""
        apps = _run(["nvidia-smi", "--query-compute-apps=pid,process_name,used_memory", "--format=csv,noheader,nounits"])
        return None if apps is None else parse_compute_apps(apps)

    def readings(self, model_store: Optional[Path], window_s: float, probe_mib: int = 512) -> dict:
        r: dict = {"cpus": os.cpu_count() or 1, "window_s": window_s}
        if model_store:
            try:
                rs = read_speed(model_store, probe_mib)
                if rs:
                    r["read_mbps"], r["read_probe_mib"] = rs
            except OSError:
                pass
        try:
            r.update(parse_meminfo(Path("/proc/meminfo").read_text()))
            la = Path("/proc/loadavg").read_text().split()
            r.update(load1=float(la[0]), load5=float(la[1]), load15=float(la[2]))
        except OSError:
            pass
        gpu = _run(["nvidia-smi", "--query-gpu=name,driver_version,memory.total,memory.used", "--format=csv,noheader,nounits"])
        if gpu and parse_gpu(gpu):
            r["gpu"] = parse_gpu(gpu)
        apps = _run(["nvidia-smi", "--query-compute-apps=pid,process_name,used_memory", "--format=csv,noheader,nounits"])
        if apps is not None:
            r["gpu_processes"] = parse_compute_apps(apps)
        dev = block_device(model_store) if model_store else None
        if dev:
            try:
                t0 = parse_diskstats(Path("/proc/diskstats").read_text(), dev)
                w0 = time.monotonic()
                time.sleep(window_s)
                t1 = parse_diskstats(Path("/proc/diskstats").read_text(), dev)
                if t0 is not None and t1 is not None:
                    r["disk_util"] = util_from_ticks(t0, t1, time.monotonic() - w0)
            except OSError:
                pass
        return r
