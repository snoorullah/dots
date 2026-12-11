"""The spend ledger: every cent accounted for BEFORE it is spent.

`spend.jsonl` is append-only, one JSON object per line, written under ONE flock that every dispatcher shares (so concurrent
benches never interleave a line and never both see the same headroom). A request costs money from the moment it is sent, so
the order is write-ahead:

  reserve   written and fsynced BEFORE the request is sent: the worst case it can cost (see `reservation_usd`)
  settle    the cost OpenRouter reported; replaces the reservation as that request's charge
  void      the request was never sent (the connection failed before a byte left): the reservation is released
  gen       the generation id the answer carried: lets `reconcile` read the real charge from /generation later
  halt      the whole bench stops until a human writes `clear`
  anchor    the key's own usage and the ledger's totals at one moment: drift is measured from here (see `Ledger.anchor_at`)

A request that is cut off, dropped, crashed over or answered without a cost simply has no settle line: it stays charged at its
reservation until `reconcile` settles it. `spent` is always settled + still-open reservations, and `reserve` refuses (a `Refused`
that names the numbers) when that plus the new reservation would pass any cap: the per-run cap, the 30-requests-per-run cap, the
total test cap, the work-session cap or the week cap. Stdlib only: bridge.py loads this file from a script run too.
"""
import errno
import fcntl
import json
import math
import os
import time
from contextlib import contextmanager
from dataclasses import asdict, dataclass, fields
from pathlib import Path
from typing import Callable, Dict, Iterator, List, Optional, Tuple

from .usage import is_limit, limit_reason, search_reason

BYTES_PER_TOKEN = 3          # a request body of N bytes is at most N/3 input tokens: the estimate rounds up
CACHE_WRITE_FACTOR = 2.0     # the matrix prices no cache write; the dearest write (Anthropic's 1h cache) costs this much over a plain input token
EPS = 1e-9
WINDOW_S = 60.0              # the free tier's rate limit is per minute
UNATTRIBUTED = "unattributed"


class LedgerError(Exception):
    """The ledger cannot be read or written: nothing may be spent while this is so."""


class Refused(Exception):
    """A request or a run would pass a cap. `scope` is run, requests, total, session, week, halt or rate; `wait` is how long a
    `rate` refusal asks to wait."""

    def __init__(self, scope: str, message: str, wait: float = 0.0):
        super().__init__(message)
        self.scope, self.wait = scope, wait


# ------------------------------------------------------------------------------------------------------------ the caps
@dataclass(frozen=True)
class Budget:
    """The matrix's [budget] table. The three caps are required: no silent default for money."""
    total_usd: float                      # the whole experiment: the ledger stops here (the key's own limit is the backstop above it)
    session_usd: float                    # one work session (login to logout)
    week_usd: float                       # one ISO week (Monday 00:00 UTC)
    max_tokens: int = 4096                # per request: no single request may ask for more
    reasoning_max_tokens: int = 2048      # sent as reasoning.max_tokens where the pinned endpoint lists reasoning
    max_requests_per_run: int = 30        # every HTTP request counts, the agent's own retries included
    max_cost_per_run_usd: Optional[float] = None    # explicit per-run cap; else derived from the profile below
    run_cap_factor: float = 3.0           # the derived cap is this many times the unpadded profile cost ...
    run_cap_min_usd: float = 0.005        # ... and at least this
    profile_input_tokens: int = 40_000    # planning profile of one run (PLAN-v2 section 4): cumulative input, no cache hits
    profile_output_tokens: int = 4_000
    profile_reasoning_tokens: int = 8_000    # extra output on a model with reasoning on
    profile_requests: int = 8
    price_drift_pct: float = 10.0         # a live endpoint price this far from the matrix's refuses the cell
    retries: int = 2                      # how often the bridge re-sends a request the upstream answered 429 or 5xx
    free_rpm: int = 20                    # the free tier's requests per minute, shared by every dispatcher through this ledger

    @classmethod
    def from_table(cls, t) -> "Budget":
        """The [budget] table as a Budget; ValueError names what is wrong."""
        names = {f.name for f in fields(cls)}
        if not isinstance(t, dict):
            raise ValueError("[budget] must be a table")
        if set(t) - names:
            raise ValueError(f"[budget] has unknown keys {sorted(set(t) - names)}")
        for k in ("total_usd", "session_usd", "week_usd"):
            if k not in t:
                raise ValueError(f"[budget] needs {k}: a remote cell never runs without its caps")
        ints = {"max_tokens", "reasoning_max_tokens", "max_requests_per_run", "profile_input_tokens", "profile_output_tokens",
                "profile_reasoning_tokens", "profile_requests", "retries", "free_rpm"}
        for k, v in t.items():
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                raise ValueError(f"[budget] {k} must be a number")
            if k in ints and (not isinstance(v, int) or v < (0 if k == "retries" else 1)):
                raise ValueError(f"[budget] {k} must be a whole number" + ("" if k == "retries" else " of at least 1"))
            if k not in ints and v <= 0:
                raise ValueError(f"[budget] {k} must be above 0")
        b = cls(**t)
        if b.reasoning_max_tokens >= b.max_tokens:
            raise ValueError("[budget] reasoning_max_tokens must be below max_tokens (reasoning tokens are part of the output cap)")
        if b.run_cap_factor < 1 or b.price_drift_pct < 0:
            raise ValueError("[budget] run_cap_factor must be at least 1 and price_drift_pct not negative")
        if b.max_cost_per_run_usd is not None and b.max_cost_per_run_usd > b.session_usd:
            raise ValueError("[budget] max_cost_per_run_usd must not exceed session_usd")
        return b

    def run_cap(self, price_prompt: Optional[float], price_completion: Optional[float], reasoning: bool) -> float:
        """The most one run may cost, USD. A free model (no prices) may cost nothing at all. Otherwise: the explicit cap, or
        `run_cap_factor` x the unpadded profile cost (input + output, plus the reasoning allowance), at least `run_cap_min_usd`."""
        if price_prompt is None or price_completion is None or (price_prompt == 0 and price_completion == 0):
            return 0.0
        if self.max_cost_per_run_usd is not None:
            return self.max_cost_per_run_usd
        out = self.profile_output_tokens + (self.profile_reasoning_tokens if reasoning else 0)
        plain = (self.profile_input_tokens * price_prompt + out * price_completion) / 1e6
        return max(self.run_cap_min_usd, self.run_cap_factor * plain)


@dataclass(frozen=True)
class RunBudget:
    """What one bridge host needs to hold its run to the caps: who it is (run, cell, task, session) and the limits. The runner
    writes it next to shape.json; the prices come from the shape."""
    run: str
    cell: str
    task: str
    session: str
    total: float
    session_cap: float
    week: float
    run_cap: float
    max_requests: int
    retries: int
    free_rpm: Optional[int] = None      # set for a :free cell: the shared per-minute limit

    def to_json(self) -> str:
        return json.dumps(asdict(self), sort_keys=True)

    @classmethod
    def from_json(cls, text: str) -> "RunBudget":
        try:
            d = json.loads(text)
            return cls(**d)
        except (ValueError, TypeError) as e:
            raise ValueError(f"budget file is not usable: {e}")


def reservation_usd(body_bytes: int, max_tokens: int, price_prompt: Optional[float], price_completion: Optional[float], margin: float) -> float:
    """The worst case one request can cost, USD, before it is sent: its input at most `body_bytes / 3` tokens at the dearer of the
    input and cache-write price, plus `max_tokens` of output, both at the pinned price plus the margin `max_price` allows. Free: 0."""
    if price_prompt is None or price_completion is None:
        return 0.0
    tin = math.ceil(body_bytes / BYTES_PER_TOKEN)
    return round(margin * (tin * price_prompt * CACHE_WRITE_FACTOR + max_tokens * price_completion) / 1e6, 10)


def week_key(ts: float) -> str:
    return time.strftime("%G-W%V", time.gmtime(ts))


# ------------------------------------------------------------------------------------------------------------ the state
@dataclass
class Entry:
    req: str
    ts: float
    week: str
    session: str
    run: str
    cell: str
    task: str
    model: str
    reserved: float
    free: bool
    settled: Optional[float] = None
    void: bool = False
    gen: Optional[str] = None

    @property
    def charge(self) -> float:
        return 0.0 if self.void else self.reserved if self.settled is None else self.settled

    @property
    def is_open(self) -> bool:
        return self.settled is None and not self.void


class State:
    def __init__(self, entries: Dict[str, Entry], halt: Optional[str], anchor: Optional[Tuple[float, float, float]] = None):
        self.entries, self.halt, self.anchor = entries, halt, anchor     # anchor: (key usage, settled, held), the last one written

    def split(self, pred: Callable[[Entry], bool] = lambda e: True) -> Tuple[float, float]:
        """(settled, open): what the matching requests cost for certain, and what is still held at a reservation."""
        done = sum(e.charge for e in self.entries.values() if pred(e) and not e.is_open)
        held = sum(e.charge for e in self.entries.values() if pred(e) and e.is_open)
        return round(done, 10), round(held, 10)

    def spent(self, pred: Callable[[Entry], bool] = lambda e: True) -> float:
        return round(sum(self.split(pred)), 10)

    def runs(self, cell: str, task: str) -> Dict[str, List[Entry]]:
        out: Dict[str, List[Entry]] = {}
        for e in self.entries.values():
            if e.cell == cell and e.task == task and not e.void:
                out.setdefault(e.run, []).append(e)
        return out


def _parse(raw: bytes) -> State:
    entries: Dict[str, Entry] = {}
    halt: Optional[str] = None
    anchor: Optional[Tuple[float, float, float]] = None
    lines = raw.split(b"\n")
    for n, line in enumerate(lines):
        if not line.strip():
            continue
        try:
            d = json.loads(line)
            t = d["t"]
            if t == "reserve":
                entries[d["req"]] = Entry(d["req"], d["ts"], d["week"], d["session"], d["run"], d["cell"], d["task"], d["model"],
                                          float(d["usd"]), bool(d.get("free", False)))
            elif t in ("settle", "void", "gen"):
                e = entries[d["req"]]
                if t == "settle":
                    e.settled = float(d["usd"])
                elif t == "void":
                    e.void = True
                else:
                    e.gen = d["gen"]
            elif t == "halt":
                halt = str(d.get("reason", "halted"))
            elif t == "clear":
                halt = None
            elif t == "anchor":
                anchor = (float(d["key_usage"]), float(d["settled"]), float(d["held"]))
            else:
                raise KeyError(t)
        except (ValueError, KeyError, TypeError) as e:
            raise LedgerError(f"spend ledger line {n + 1} is not usable ({e.__class__.__name__}); refusing to spend until it is repaired")
    return State(entries, halt, anchor)


class Ledger:
    """`path` is spend.jsonl. `clock` is injectable so the windows are testable."""

    def __init__(self, path, clock: Callable[[], float] = time.time):
        self.path, self.clock = Path(path), clock

    @contextmanager
    def _locked(self) -> Iterator[int]:
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            fd = os.open(self.path, os.O_RDWR | os.O_APPEND | os.O_CREAT, 0o600)
        except OSError as e:
            raise LedgerError(f"cannot open the spend ledger: {e.strerror}")
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            yield fd
        finally:
            os.close(fd)            # also releases the lock

    @staticmethod
    def _read(fd: int) -> bytes:
        out, off = bytearray(), 0
        while True:
            chunk = os.pread(fd, 1 << 20, off)
            if not chunk:
                return bytes(out)
            out += chunk
            off += len(chunk)

    def _load(self, fd: int) -> State:
        raw = self._read(fd)
        if raw and not raw.endswith(b"\n"):
            # a crash in the middle of a write: that line was never complete, so its request was never sent (the reservation is
            # written, fsynced and only then is the request sent). Cut it off so the next line starts clean.
            keep = raw.rfind(b"\n") + 1
            os.ftruncate(fd, keep)
            raw = raw[:keep]
        return _parse(raw)

    def _append(self, fd: int, **line) -> None:
        """Write the whole line and fsync it, or cut back to where it began and raise LedgerError: a short write (a full disk part
        way through a line) must never look like a reservation that was made. Under the flock, so the cut cannot hit another line."""
        data = (json.dumps({"ts": round(self.clock(), 3), **line}, sort_keys=True, separators=(",", ":")) + "\n").encode()
        start = os.fstat(fd).st_size
        try:
            done = 0
            while done < len(data):
                n = os.write(fd, data[done:])
                if n <= 0:
                    raise OSError(errno.EIO, "the ledger write made no progress")
                done += n
            os.fsync(fd)
        except OSError as e:
            try:
                os.ftruncate(fd, start)
            except OSError:
                pass
            raise LedgerError(f"cannot write the spend ledger: {e.strerror or e.__class__.__name__}")

    def state(self) -> State:
        with self._locked() as fd:
            return self._load(fd)

    # ------------------------------------------------------------------------------------------------------ per request
    def reserve(self, req: str, rb: RunBudget, model: str, usd: float, body_bytes: int = 0, max_tokens: int = 0) -> None:
        """Write the reservation, or raise Refused. Under the lock, so two dispatchers never both take the same headroom."""
        with self._locked() as fd:
            st = self._load(fd)
            now = self.clock()
            if st.halt:
                raise Refused("halt", f"the bench is halted: {st.halt}")
            for scope, cap in (("run", rb.run_cap), ("total", rb.total), ("session", rb.session_cap), ("week", rb.week)):
                if not (isinstance(cap, (int, float)) and math.isfinite(cap) and cap >= 0):      # a nan cap compares false with everything: it would never stop
                    raise Refused(scope, f"budget: the {scope} cap {cap!r} is not a finite number of USD")
            mine = [e for e in st.entries.values() if e.run == rb.run and not e.void]
            if len(mine) >= rb.max_requests:
                raise Refused("requests", f"budget: run request cap reached ({len(mine)} requests sent, cap {rb.max_requests})")
            run_spent = round(sum(e.charge for e in mine), 10)
            if run_spent + usd > rb.run_cap + EPS:
                raise Refused("run", f"budget: run cap {rb.run_cap:.6f} USD: {run_spent:.6f} charged + {usd:.6f} reserved for the next request")
            free = rb.free_rpm is not None
            if free:
                recent = [e.ts for e in st.entries.values() if e.free and not e.void and e.ts > now - WINDOW_S]
                if len(recent) >= rb.free_rpm:
                    wait = min(recent) + WINDOW_S - now
                    raise Refused("rate", f"free tier: {len(recent)} requests in the last minute, limit {rb.free_rpm}", max(wait, 0.0))
            for scope, pred, cap in (("total", lambda e: True, rb.total), ("session", lambda e: e.session == rb.session, rb.session_cap),
                                     ("week", lambda e: e.week == week_key(now), rb.week)):
                done, held = st.split(pred)
                if done + held + usd > cap + EPS:
                    raise Refused(scope, f"budget: {scope} cap {cap:.4f} USD: {done:.6f} settled + {held:.6f} reserved + {usd:.6f} for this request")
            self._append(fd, t="reserve", req=req, week=week_key(now), session=rb.session, run=rb.run, cell=rb.cell, task=rb.task,
                         model=model, usd=usd, free=free, body_bytes=body_bytes, max_tokens=max_tokens,
                         ts_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now)))

    def _note(self, req: str, **line) -> None:
        with self._locked() as fd:
            if req not in self._load(fd).entries:
                raise LedgerError(f"no reservation {req} to update")
            self._append(fd, req=req, **line)

    def settle(self, req: str, usd: float, source: str) -> None:
        self._note(req, t="settle", usd=round(usd, 10), source=source)

    def void(self, req: str, reason: str) -> None:
        self._note(req, t="void", reason=reason)

    def note_gen(self, req: str, gen: str) -> None:
        self._note(req, t="gen", gen=gen)

    def halt(self, reason: str) -> None:
        with self._locked() as fd:
            self._append(fd, t="halt", reason=reason[:300])

    def clear_halt(self, why: str) -> None:
        with self._locked() as fd:
            self._append(fd, t="clear", reason=why[:300])

    # ------------------------------------------------------------------------------------------------------ before a run
    def check_run(self, b: Budget, session: str, run_cap: float, projected: float) -> List[str]:
        """Why a run of this projected cost must be refused now (empty: it may go). Every number is in the reason."""
        st, now, why = self.state(), self.clock(), []
        if st.halt:
            why.append(f"halted: {st.halt}")
        if projected > run_cap + EPS:
            why.append(f"budget: the projected cost {projected:.6f} USD is above the per-run cap {run_cap:.6f}")
        for scope, pred, cap in (("total", lambda e: True, b.total_usd), ("session", lambda e: e.session == session, b.session_usd),
                                 ("week", lambda e: e.week == week_key(now), b.week_usd)):
            done, held = st.split(pred)
            if done + held + projected > cap + EPS:
                why.append(f"budget: {scope} cap {cap:.4f} USD: {done:.6f} settled + {held:.6f} reserved + {projected:.6f} projected = {done + held + projected:.6f}")
        return why

    def projection(self, cell: str, task: str, default_usd: float, default_requests: int) -> Tuple[float, int]:
        """(USD, requests) the next run of this task on this cell is expected to take: the most any earlier run of it took (the max,
        never the mean: the guard must not be optimistic), else the declared ceiling and the planning profile's request count."""
        runs = self.state().runs(cell, task)
        if not runs:
            return default_usd, default_requests
        return max(round(sum(e.charge for e in es), 10) for es in runs.values()), max(len(es) for es in runs.values())

    def settle_late(self, run: str, lines: List[dict]) -> List[Tuple[str, float]]:
        """After a run's bridge host has stopped: settle each of its still-open reservations from the usage line the host wrote for
        that request, by the rules of `Spend.account`. The host writes the usage line first and settles second, so a host stopped
        between the two (the run's last answer, seen 2026-12-10) leaves a request charged at its reservation with its cost on disk."""
        out: List[Tuple[str, float]] = []
        with self._locked() as fd:
            st = self._load(fd)
            last = {l.get("req"): l for l in lines}         # a retried request has a line per attempt: the last one is its answer
            for line in last.values():
                e = st.entries.get(line.get("req"))
                if e is None or e.run != run or not e.is_open:
                    continue
                err = line.get("err") or {}
                status = line.get("status") if isinstance(line.get("status"), int) else err.get("status")
                if isinstance(status, int) and 400 <= status < 500:
                    usd, source = 0.0, f"http {status}, after the host stopped"
                elif line.get("complete") and isinstance(line.get("cost"), (int, float)) and not isinstance(line.get("cost"), bool):
                    usd, source = float(line["cost"]), "usage, after the host stopped"
                else:
                    continue
                self._append(fd, req=e.req, t="settle", usd=round(usd, 10), source=source)
                e.settled = usd
                out.append((e.req, usd))
        return out

    def anchor_at(self, key_usage) -> Optional[Tuple[float, float, float]]:
        """The (key usage, settled, held) that drift is measured from, or None when the key gave no usage number. Written once, at the first reading, and again only when the
        key reads below it (a new key, or its usage reset). Not per cell: OpenRouter's usage can show a cost minutes after the
        answer, so a span that starts while one is still on its way sees it land and calls it unseen spend (seen 2026-12-10, a
        0.00076 USD halt when key and ledger agreed to the cent). From one anchor a late cost is only ever late, never unseen."""
        if not isinstance(key_usage, (int, float)) or isinstance(key_usage, bool) or not math.isfinite(key_usage):
            return None
        with self._locked() as fd:
            st = self._load(fd)
            if st.anchor is not None and key_usage >= st.anchor[0]:
                return st.anchor
            settled, held = st.split()
            self._append(fd, t="anchor", key_usage=key_usage, settled=settled, held=held)
            return key_usage, settled, held

    def totals(self) -> Tuple[float, float]:
        """(settled, still reserved) over the whole ledger."""
        return self.state().split()

    # ------------------------------------------------------------------------------------------------------ reconcile
    def reconcile(self, fetch: Callable[[str], Optional[float]]) -> List[Tuple[str, float]]:
        """Settle every open reservation whose generation id is known, at the cost `fetch(gen)` reads from the upstream (host side,
        never the agent). A request whose cost cannot be read stays charged at its reservation. Returns (req, usd) settled."""
        out = []
        for e in [e for e in self.state().entries.values() if e.is_open and e.gen]:
            usd = fetch(e.gen)
            if usd is not None and usd >= 0:
                self.settle(e.req, usd, "generation")
                out.append((e.req, usd))
        return out


def drift(settled: float, held: float, key_delta: float, tolerance_pct: float = 10.0) -> Optional[str]:
    """The reason when the key's own usage grew by more than this ledger can account for over the same span: spend the ledger did
    not see. The most a span can have cost is its settled charges plus what is still held at a reservation. The key reading LESS
    than that is not a safety problem (its usage can lag), so only the over side counts. Tolerated: `tolerance_pct` of the span,
    and never a difference under 0.0001 USD (rounding)."""
    hi = settled + held
    over = key_delta - hi
    if over > 1e-4 and (over > hi * tolerance_pct / 100 or over > 0.05):
        return (f"ledger drift: the key's usage grew {key_delta:.6f} USD over this span, the ledger accounts for at most {hi:.6f} "
                f"({settled:.6f} settled + {held:.6f} reserved): {over:.6f} USD was spent that the ledger did not see")
    return None


# ------------------------------------------------------------------------------------------------------ one bridge host
class Spend:
    """What one bridge host does with the ledger, for one run: reserve before every billed request, settle after it. The prices
    are the shape's (the pinned endpoint's, USD per 1M tokens); `margin` is what `max_price` allows over them."""

    def __init__(self, ledger: Ledger, rb: RunBudget, model: str, price_prompt: Optional[float], price_completion: Optional[float],
                 margin: float, sleep: Callable[[float], None] = time.sleep):
        self.ledger, self.rb, self.model, self.sleep = ledger, rb, model, sleep
        self.pp, self.pc, self.margin = price_prompt, price_completion, margin

    def reserve(self, req: str, shaped: bytes) -> float:
        """Write the worst case of this request into the ledger, or raise Refused/LedgerError. The free tier's per-minute limit is
        waited out here (one ledger, so every dispatcher shares it); every other refusal is final."""
        try:
            body = json.loads(shaped)
            caps = [body[k] for k in ("max_tokens", "max_completion_tokens") if isinstance(body.get(k), int)]
        except (ValueError, AttributeError):
            caps = []
        max_tokens = max(caps) if caps else 4096          # unreadable cap: assume the biggest this bench ever allows
        usd = reservation_usd(len(shaped), max_tokens, self.pp, self.pc, self.margin)
        for _ in range(12):
            try:
                self.ledger.reserve(req, self.rb, self.model, usd, len(shaped), max_tokens)
                return usd
            except Refused as r:
                if r.scope != "rate":
                    raise
                self.sleep(min(r.wait + 0.05, WINDOW_S + 1))
        raise Refused("rate", "free tier: still over the per-minute limit after waiting")

    def account(self, req: str, line: dict, log) -> None:
        """After the answer: keep the generation id, and settle what is known. An upstream 4xx ran nothing and costs nothing; a
        complete answer costs what it says; anything else (cut off, dropped, mid-stream error, no cost given, a 5xx) stays charged at
        its reservation until `reconcile` reads the real figure."""
        err = line.get("err") or {}
        try:
            if is_limit(err):         # our money ran out: nothing more is sent, by this run or any other, until a human clears it
                self.ledger.halt(limit_reason(err))
            if line.get("web_searches"):     # a search the bench never asked for: settle it below at its real cost, then stop everything
                self.ledger.halt(search_reason({**line, "req": req}))
            if line.get("gen"):
                self.ledger.note_gen(req, line["gen"])
            if isinstance(err.get("status"), int) and 400 <= err["status"] < 500:
                self.ledger.settle(req, 0.0, f"http {err['status']}")
            elif line.get("complete") and "cost" in line:
                self.ledger.settle(req, line["cost"], "usage")
        except (LedgerError, OSError) as e:       # the reservation stays charged: the safe side
            log.write(verdict="error", reason=f"ledger: {e}")

    def void(self, req: str, reason: str, log) -> None:
        try:
            self.ledger.void(req, reason)
        except (LedgerError, OSError) as e:
            log.write(verdict="error", reason=f"ledger: {e}")
