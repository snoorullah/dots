"""Runtime drivers. The bench owns the lifecycle: start (or reach) the runtime with the model, time
the load until it is healthy, run the cell's tasks, stop it.

tokens/s is read from the runtime's OWN reporting, and is absent when the runtime does not report it:
  ollama        /api/generate final chunk: eval_count, eval_duration, prompt_eval_count, load_duration
                (no counters endpoint exists, so only the probe request has a runtime-reported rate)
  llama-server  /completion `timings` (prompt_n, predicted_n, *_per_second) for the probe, and the
                Prometheus counters on /metrics (needs --metrics) for the whole agent run:
                llamacpp:tokens_predicted_total / llamacpp:tokens_predicted_seconds_total, and the prompt pair.
                Names checked against the llama.cpp server README, tools/server/README.md.
"""
import hashlib
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional
from urllib.parse import urlparse

from . import paths
from .preflight import descendants
from .proc import clean_env, kill_group

PROBE_PROMPT = "Write a Python function that returns the n-th Fibonacci number, with a docstring."
PROBE_TOKENS = 128


class InfraError(RuntimeError):
    """The runtime could not be started, reached or loaded. Recorded as infra_error."""


def assert_local(url: str) -> None:
    host = urlparse(url).hostname
    if host not in ("127.0.0.1", "localhost", "::1"):
        raise InfraError(f"{url}: model-bench talks to localhost only")


def http(method: str, url: str, body: Optional[dict] = None, timeout: float = 30.0, raw: bool = False):
    assert_local(url)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            payload = r.read()
    except (urllib.error.URLError, OSError, TimeoutError) as e:
        if isinstance(e, urllib.error.HTTPError):
            e.close()
        raise InfraError(f"{method} {url}: {e}")
    return payload.decode("utf-8", "replace") if raw else json.loads(payload or b"{}")


def stream_lines(url: str, body: dict, timeout: float):
    """Yields (monotonic_time, line) for each line of a streamed POST."""
    assert_local(url)
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            for raw in r:
                yield time.monotonic(), raw.decode("utf-8", "replace").strip()
    except (urllib.error.URLError, OSError, TimeoutError) as e:
        raise InfraError(f"POST {url}: {e}")


def resolve_wrapper(name: str, hints=(), explicit: Optional[str] = None) -> str:
    """Absolute path of a GPU wrapper such as nixglhost, found now rather than written into the matrix (a nix store
    path changes with every rebuild). In order: `explicit` (the runtime's gpu_wrapper_path), $MODEL_BENCH_GPU_WRAPPER,
    $PATH, then the wrapper scripts named in `hints` (the profile's own wrappers exec it by its store path)."""
    def usable(p: Optional[str]) -> bool:
        return bool(p) and os.path.isfile(p) and os.access(p, os.X_OK)

    for cand in (explicit, os.environ.get("MODEL_BENCH_GPU_WRAPPER"), shutil.which(name)):
        if usable(os.path.expanduser(cand) if cand else None):
            return os.path.expanduser(cand)
    named = re.compile(r"""["']?((?:/|~)[^\s"']*/""" + re.escape(name) + r""")["']?(?=\s|$)""")
    for hint in hints:
        try:
            with open(os.path.expanduser(hint), "rb") as f:
                head = f.read(65536).decode("utf-8", "ignore")
        except OSError:
            continue
        for m in named.finditer(head):
            if usable(os.path.expanduser(m.group(1))):
                return os.path.expanduser(m.group(1))
    raise InfraError(f"{name} not found (this machine's llama-server only sees the GPU through it): not on PATH, "
                     f"$MODEL_BENCH_GPU_WRAPPER unset, not named in {list(hints) or 'any gpu_wrapper_hints'}; "
                     f"set gpu_wrapper_path in the runtime")


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


_HASH_CACHE = "filehash.json"


def file_sha256(path: Path) -> Optional[str]:
    """sha256 of a model file, cached by (path, inode, size, ctime). Reads the whole file once.

    ctime, not mtime: mtime can be put back with `touch -r` after a same-size swap, which would serve
    the vet the old hash. Any content write moves ctime, and user space cannot set it."""
    try:
        st = path.stat()
    except OSError:
        return None
    cache_path = paths.state_dir() / _HASH_CACHE
    key = f"{path}|{st.st_ino}|{st.st_size}|{st.st_ctime_ns}"
    try:
        cache = json.loads(cache_path.read_text())
    except (OSError, ValueError):
        cache = {}
    if key in cache:
        return cache[key]
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8 << 20), b""):
            h.update(chunk)
    cache[key] = h.hexdigest()
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(cache))
    return cache[key]


def parse_prometheus(txt: str, names: List[str]) -> Dict[str, float]:
    out = {}
    for line in txt.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        name, _, val = line.partition(" ")
        name = name.split("{")[0]
        if name in names:
            try:
                out[name] = float(val.split()[0])
            except (ValueError, IndexError):
                pass
    return out


class Runtime:
    gpu_names: List[str] = []
    local = True        # False: the model runs off this machine, so nothing about this machine's disk, RAM or GPU applies

    def __init__(self, cfg: dict, model_name: str, sampling: dict, log_dir: Path):
        self.cfg, self.model_name, self.sampling, self.log_dir = cfg, model_name, sampling, log_dir
        self.proc: Optional[subprocess.Popen] = None
        self.endpoint = cfg["endpoint"]
        self.facts: Dict[str, object] = {}     # measured facts about this runtime the record keeps (stack.runtime.*)

    # --- lifecycle
    def ensure_server(self) -> None:
        """Make the API reachable (no model load yet). Only ollama has anything to do here."""

    def start(self) -> dict:
        raise NotImplementedError

    def stop(self) -> None:
        if self.proc and self.proc.poll() is None:
            try:
                os.killpg(self.proc.pid, signal.SIGTERM)
                self.proc.wait(timeout=15)
            except (ProcessLookupError, subprocess.TimeoutExpired):
                pass
        if self.proc:
            kill_group(self.proc.pid)
            self.proc.wait()
            self.proc = None

    def own_pids(self) -> set:
        return {self.proc.pid} if self.proc else set()

    def gpu_check(self, probe) -> dict:
        """After start(): {"reason": ...} when the runtime is not using the GPU; {} when that is not asked or known."""
        return {}

    def wait_gone(self, timeout_s: float) -> Optional[str]:
        """After stop(): wait up to timeout_s until the runtime itself says what this bench loaded is gone.
        None when it is; otherwise what it still reports. The default has nothing resident to wait for."""
        return None

    def healthy(self) -> bool:
        try:
            http("GET", self.endpoint + self.cfg["health"], timeout=3, raw=True)
            return True
        except InfraError:
            return False

    def _spawn(self, argv: List[str]) -> None:
        self.log_dir.mkdir(parents=True, exist_ok=True)
        log = open(self.log_dir / "runtime.log", "wb")
        try:
            self.proc = subprocess.Popen(argv, env=clean_env(), stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                         start_new_session=True)
        except OSError as e:
            raise InfraError(f"cannot launch {argv[0]}: {e}")
        finally:
            log.close()

    def _wait_healthy(self, timeout_s: float) -> None:
        deadline = time.monotonic() + timeout_s
        while time.monotonic() < deadline:
            if self.proc and self.proc.poll() is not None:
                tail = (self.log_dir / "runtime.log").read_text(errors="replace")[-400:]
                raise InfraError(f"runtime exited with {self.proc.returncode} before it was healthy: {tail.strip()}")
            if self.healthy():
                return
            time.sleep(0.25)
        raise InfraError(f"runtime not healthy after {timeout_s}s")

    # --- facts (absent when unknown)
    def version(self) -> Optional[str]: return None
    def model_size(self) -> Optional[int]: return None
    def model_digest(self) -> Dict[str, str]: return {}
    def model_store(self) -> Optional[Path]: return Path(self.cfg["model_store"]) if self.cfg.get("model_store") else None
    def sampling_in_effect(self) -> dict: return {}
    def counters(self) -> Optional[Dict[str, float]]: return None
    def probe(self) -> dict: raise NotImplementedError
    def bridge_args(self) -> dict: return {}     # extra keyword arguments for Sandbox.bridge (a remote runtime's upstream and key)


class Ollama(Runtime):
    gpu_names = ["ollama"]

    def _opts(self, **extra) -> dict:
        return {"temperature": self.sampling["temperature"], "seed": self.sampling["seed"], **self.cfg.get("options", {}), **extra}

    loaded = False
    started = False       # a load was asked for (it may have half-happened even if start() raised)
    launched = False      # this bench spawned the server, so stopping it ends whatever it held

    def ensure_server(self) -> None:
        if not self.healthy():
            if not self.cfg.get("launch"):
                raise InfraError(f"ollama at {self.endpoint} is not running and the matrix gives no launch argv")
            self._spawn([a.format(host="127.0.0.1") for a in self.cfg["launch"]])
            self.launched = True
            self._wait_healthy(float(self.cfg.get("load_timeout_s", 60)))

    def start(self) -> dict:
        self.ensure_server()
        self.started = True
        t0 = time.monotonic()
        r = http("POST", self.endpoint + "/api/generate",
                 {"model": self.model_name, "prompt": "", "stream": False, "keep_alive": self.cfg.get("keep_alive", "30m"),
                  "options": self.cfg.get("options", {})}, timeout=float(self.cfg.get("load_timeout_s", 900)))
        self.loaded = True
        out = {"load_s": time.monotonic() - t0}
        if "load_duration" in r:
            out["load_s_runtime"] = r["load_duration"] / 1e9
        return out

    def stop(self) -> None:
        if self.loaded:  # unload only what this bench loaded
            try:
                http("POST", self.endpoint + "/api/generate", {"model": self.model_name, "keep_alive": 0, "prompt": ""}, timeout=30)
            except InfraError:
                pass
            self.loaded = False
        super().stop()

    def wait_gone(self, timeout_s: float) -> Optional[str]:
        """Ollama unloads asynchronously after keep_alive 0: poll /api/ps until the model is not listed."""
        if not self.started:
            return None
        deadline, why = time.monotonic() + timeout_s, ""
        while True:
            try:
                names = {m.get("name") or m.get("model") for m in http("GET", self.endpoint + "/api/ps", timeout=5).get("models", [])}
                if not names & {self.model_name, self.model_name + ":latest"}:
                    return None
                why = (f"the runtime did not free the model: ollama /api/ps still lists {self.model_name} "
                       f"after {timeout_s:g} s")
            except InfraError as e:
                if self.launched:       # the server this bench spawned is dead, and its model with it
                    return None
                why = f"cannot confirm the model is gone, ollama /api/ps is unreadable ({e})"
            if time.monotonic() >= deadline:
                return why
            time.sleep(min(0.25, max(0.0, deadline - time.monotonic())))

    def version(self):
        try:
            return http("GET", self.endpoint + "/api/version", timeout=5).get("version")
        except InfraError:
            return None

    def _tag(self) -> Optional[dict]:
        try:
            for m in http("GET", self.endpoint + "/api/tags", timeout=10).get("models", []):
                if m.get("name") in (self.model_name, self.model_name + ":latest"):
                    return m
        except InfraError:
            pass
        return None

    def model_size(self):
        t = self._tag()
        return t.get("size") if t else None

    def model_digest(self):
        t = self._tag()
        return {"model_digest": t["digest"]} if t and t.get("digest") else {}

    def sampling_in_effect(self):
        try:
            show = http("POST", self.endpoint + "/api/show", {"model": self.model_name}, timeout=10)
        except InfraError:
            return {}
        out = {"options_sent_by_bench": self._opts()}
        if show.get("parameters"):
            out["modelfile_parameters"] = show["parameters"]
        return out

    def probe(self) -> dict:
        body = {"model": self.model_name, "prompt": PROBE_PROMPT, "stream": True,
                "options": self._opts(num_predict=PROBE_TOKENS)}
        t0, first, final = time.monotonic(), None, {}
        for t, line in stream_lines(self.endpoint + "/api/generate", body, 300):
            if not line:
                continue
            j = json.loads(line)
            if first is None and (j.get("response") or j.get("thinking")):
                first = t - t0
            if j.get("done"):
                final = j
        out: dict = {}
        if first is not None:
            out["ttft_s"] = first
        if final.get("eval_count") and final.get("eval_duration"):
            out["generated_tokens"] = final["eval_count"]
            out["tokens_per_s"] = final["eval_count"] / (final["eval_duration"] / 1e9)
        if final.get("prompt_eval_count") and final.get("prompt_eval_duration"):
            out["prompt_tokens"] = final["prompt_eval_count"]
            out["prompt_tokens_per_s"] = final["prompt_eval_count"] / (final["prompt_eval_duration"] / 1e9)
        out["source"] = "ollama /api/generate final chunk"
        return out


class LlamaServer(Runtime):
    gpu_names = ["llama-server"]
    COUNTERS = ["llamacpp:prompt_tokens_total", "llamacpp:prompt_seconds_total",
                "llamacpp:tokens_predicted_total", "llamacpp:tokens_predicted_seconds_total"]

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.port = free_port()
        self.endpoint = self.cfg["endpoint"].format(port=self.port, host="127.0.0.1")
        self._props: dict = {}

    started = False
    vetted = False        # set by the runner once `vet` passed for this model file; start() refuses without it

    def wait_gone(self, timeout_s: float) -> Optional[str]:
        """llama-server holds its model for the life of its process: gone means the process has exited."""
        deadline = time.monotonic() + timeout_s
        while self.proc is not None and self.proc.poll() is None:
            if time.monotonic() >= deadline:
                return f"llama-server pid {self.proc.pid} is still running after {timeout_s:g} s, so its model is still loaded"
            time.sleep(0.05)
        return None

    def start(self) -> dict:
        if not self.vetted:
            raise InfraError(f"refusing to load {self.model_name}: it has not passed `model-bench vet`")
        self.started = True
        argv = [a.format(model=self.model_name, port=self.port, host="127.0.0.1") for a in self.cfg["launch"]]
        argv = [os.path.expanduser(a) if a.startswith("~/") else a for a in argv]
        if self.cfg.get("gpu_wrapper"):
            path = resolve_wrapper(self.cfg["gpu_wrapper"], self.cfg.get("gpu_wrapper_hints", []), self.cfg.get("gpu_wrapper_path"))
            argv = [path, *argv]
            self.facts["gpu_wrapper"] = self.cfg["gpu_wrapper"]
        t0 = time.monotonic()
        self._spawn(argv)
        self._wait_healthy(float(self.cfg.get("load_timeout_s", 900)))
        try:
            self._props = http("GET", self.endpoint + "/props", timeout=10)
        except InfraError:
            self._props = {}
        return {"load_s": time.monotonic() - t0}

    def gpu_check(self, probe) -> dict:
        """llama-server falls back to the CPU without a word when it cannot see the GPU, and every number after that
        would be a CPU number. Ask nvidia-smi whether this server's process tree holds VRAM."""
        if not self.cfg.get("require_gpu", True) or not self.proc:
            return {}
        apps = getattr(probe, "gpu_processes", lambda: None)()
        if apps is None:
            return {"reason": "cannot confirm llama-server is using the GPU: nvidia-smi's compute process list is unreadable"}
        ours = descendants(self.proc.pid)
        mib, floor = sum(p["mib"] for p in apps if p["pid"] in ours), int(self.cfg.get("min_gpu_mib", 256))
        if mib < floor:
            need = "" if self.cfg.get("gpu_wrapper") else " (this machine may need a gpu_wrapper in the runtime)"
            return {"reason": f"llama-server is not using the GPU: nvidia-smi shows {mib} MiB held by its process "
                              f"(pid {self.proc.pid}), at least {floor} MiB expected; it fell back to the CPU{need}"}
        self.facts["gpu_mib"] = mib
        return {"mib": mib}

    def version(self):
        return self._props.get("build_info")

    def model_size(self):
        try:
            return Path(self.model_name).stat().st_size
        except OSError:
            return None

    def model_digest(self):
        h = file_sha256(Path(self.model_name))
        return {"model_sha256": h} if h else {}

    def sampling_in_effect(self):
        p = self._props.get("default_generation_settings", {}).get("params", {})
        return {k: p[k] for k in ("temperature", "seed", "top_k", "top_p", "min_p") if k in p}

    def counters(self):
        try:
            txt = http("GET", self.endpoint + self.cfg.get("metrics", "/metrics"), timeout=5, raw=True)
        except InfraError:
            return None
        got = parse_prometheus(txt, self.COUNTERS)
        return got if len(got) == len(self.COUNTERS) else None

    def probe(self) -> dict:
        body = {"prompt": PROBE_PROMPT, "n_predict": PROBE_TOKENS, "stream": True, "cache_prompt": False,
                "temperature": self.sampling["temperature"], "seed": self.sampling["seed"]}
        t0, first, final = time.monotonic(), None, {}
        for t, line in stream_lines(self.endpoint + "/completion", body, 300):
            if not line.startswith("data:"):
                continue
            j = json.loads(line[5:])
            if first is None and j.get("content"):
                first = t - t0
            if j.get("stop") or j.get("timings"):
                final = j
        out: dict = {}
        if first is not None:
            out["ttft_s"] = first
        tm = final.get("timings", {})
        if tm.get("predicted_n") and tm.get("predicted_per_second"):
            out["generated_tokens"] = tm["predicted_n"]
            out["tokens_per_s"] = tm["predicted_per_second"]
        if tm.get("prompt_n") and tm.get("prompt_per_second"):
            out["prompt_tokens"] = tm["prompt_n"]
            out["prompt_tokens_per_s"] = tm["prompt_per_second"]
        out["source"] = "llama-server /completion timings"
        return out


def counters_delta(before: Optional[dict], after: Optional[dict]) -> dict:
    """Agent-run tokens and tokens/s from two /metrics snapshots. Empty when the runtime exposes none
    or nothing was generated in between."""
    if not before or not after:
        return {}
    d = {k: after[k] - before[k] for k in after if k in before}
    out: dict = {}
    pt, ps = d.get("llamacpp:prompt_tokens_total", 0), d.get("llamacpp:prompt_seconds_total", 0)
    gt, gs = d.get("llamacpp:tokens_predicted_total", 0), d.get("llamacpp:tokens_predicted_seconds_total", 0)
    if gt > 0 and gs > 0:
        out["generated_tokens"], out["tokens_per_s"] = int(gt), gt / gs
    if pt > 0 and ps > 0:
        out["prompt_tokens"], out["prompt_tokens_per_s"] = int(pt), pt / ps
    return out


class OpenRouter(Runtime):
    """A remote runtime: nothing to start, load or stop, and no warm-up request (it would cost money for a number the agent run
    already gives). The agent still talks to a local port; the bridge host owns the one TLS connection and the key."""
    local = False

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.port = free_port()
        self.endpoint = self.cfg["endpoint"].replace("{port}", str(self.port))
        self.facts = {"upstream": self.cfg["upstream"]}
        self.seed_supported = False       # set by the runner from the pinned endpoint's supported_parameters
        self.reasoning_supported = False  # likewise: the shaper caps reasoning only where the endpoint lists it

    def sampling_in_effect(self) -> dict:
        eff = {"temperature": self.sampling["temperature"], "seed_supported": self.seed_supported}
        if self.seed_supported:
            eff["seed"] = self.sampling["seed"]
        return eff

    def start(self) -> dict:
        return {}               # nothing is loaded, so there is no load_s (absent, not 0)

    def stop(self) -> None:
        pass

    def probe(self) -> dict:
        return {}

    def bridge_args(self) -> dict:
        return {"upstream": self.cfg["upstream"], "key_env": self.cfg["key_env"],
                "insecure_upstream": bool(self.cfg.get("insecure_upstream", False))}


KINDS = {"ollama": Ollama, "llama-server": LlamaServer, "openrouter": OpenRouter}


def make_runtime(cfg: dict, model_name: str, sampling: dict, log_dir: Path) -> Runtime:
    return KINDS[cfg["kind"]](cfg, model_name, sampling, log_dir)
