"""Everything blocking a month from being closed, as one list.

The contract is docs/contracts/close-json.md and the schema docs/contracts/close.schema.json;
this module is the engine behind `timetrack close`. It PREPARES a close and never performs
one: `timetrack submit --month <m> --yes` stays the only thing that writes the immutable
monthly_submission row, and a human presses it. Nothing here calls submission.freeze.

Shape: one CloseItem record, and a TABLE of kinds. Each kind is a `find` (what is blocking)
and an `answer` (how a human clears it, or None when only fixing the cause can). A new kind
of blocker is one new entry in KINDS and nothing else. Rule 1 of the contract: an item's
`ref` is a stable natural key, never a row id -- `deduction.id` is renumbered by the AW
refresh, and an id held across one answers the wrong gap.

`state` is not stored anywhere. It is derived from the item list and the existence of a
monthly_submission row each time a document is built, which is why this is a registry and
not a state machine: a stored state would be one more thing to disagree with the data.
"""
import json
import os
import time
from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Callable, Optional

from . import attest, closing, config, derive, doctor, interactive, submission

VERSION = 1


@dataclass(frozen=True)
class CloseItem:
    kind: str
    day: Optional[str]          # YYYY-MM-DD, None for an invariant (it spans the month)
    ref: str                    # stable natural key, see rule 1
    summary: str
    choices: list = field(default_factory=list)     # [{"key", "label"}]; [] means read-only
    blocking: bool = True
    fix: str = ""               # an invariant's hint; empty for the rest


@dataclass(frozen=True)
class Kind:
    find: Callable              # (conn, month) -> [CloseItem]
    answer: Optional[Callable] = None   # (conn, item, key) -> None; None means read-only


# --- choices ----------------------------------------------------------------
# The picker tables in interactive.py are the one source of what a human may answer. Their
# numeric keys serve the terminal; the registry needs keys a UI can hold in an argv for
# years, so each gets a name. `None` (meeting) is not a usable key and WORKED is a
# provenance string, so those two are spelled out, and `misc` backs two different choices.
_GAP_NAMES = {"9": "working", "4": "meeting", "8": "walk", "5": "other"}


def _choices(table, names=None):
    """[(key, label, value)] for a picker table, minus 'skip for now' (not an answer)."""
    names = names or {}
    out = [(names.get(k) or v, label, v) for k, label, v in table if v != "SKIP"]
    names = [c[0] for c in out]
    assert len(names) == len(set(names)), f"choice keys collide: {names}"
    return out


GAP = _choices(interactive.GAP_CHOICES, _GAP_NAMES)
DAY = _choices(interactive.DAY_CHOICES)
ATTEST = [("confirmed", "Confirm the figure", "confirmed"),
          ("disputed", "Dispute it", "disputed")]


def _offer(choices):
    return [{"key": k, "label": label} for k, label, _ in choices]


# --- find -------------------------------------------------------------------
def _clock(unix):
    return datetime.fromtimestamp(unix).strftime("%H:%M")


def find_gaps(conn, month):
    return [CloseItem(
        "gap", g["attendance_day"], f"{g['attendance_day']}T{g['start_unix']}",
        f"{_clock(g['start_unix'])}-{_clock(g['end_unix'])}, {round(g['minutes'])} min",
        _offer(GAP))
        for g in interactive.pending_gaps(conn, month)]


def find_day_kinds(conn, month):
    return [CloseItem("day_kind", d["attendance_day"], d["attendance_day"],
                      "working day with no activity", _offer(DAY))
            for d in interactive.pending_days(conn, month)]


def find_attests(conn, month):
    out = []
    for r in attest.pending_days(conn, month):
        figure = "net" if r["net_minutes"] is not None else "span"
        minutes = r["net_minutes"] if r["net_minutes"] is not None else r["span_minutes"]
        out.append(CloseItem(
            "attest", r["day"], r["day"],
            f"{figure} {derive.hhmm(minutes)} of target {derive.hhmm(r['target_minutes'])}",
            _offer(ATTEST)))
    return out


def find_invariants(conn, month):
    return [CloseItem("invariant", None, r["check"], r["detail"], [], True, r["fix"])
            for r in doctor.run(month) if r["status"] == "fail"]


# --- answer -----------------------------------------------------------------
def _value(table, key):
    return next(v for k, _, v in table if k == key)


def answer_gap(conn, item, key):
    # By natural key, never by row id: the AW refresh renumbers ids (rule 1). The picker's
    # `None` (meeting) and WORKED values are what answer_gap understands; GAP maps the
    # stable key back to them.
    start = int(item.ref.rsplit("T", 1)[1])
    interactive.answer_gap_at(conn, item.day, start, _value(GAP, key))
    conn.commit()


def answer_day(conn, item, key):
    interactive.answer_day(conn, item.day, _value(DAY, key))
    conn.commit()


def answer_attest(conn, item, key):
    attest.confirm(conn, item.day, _value(ATTEST, key))      # commits


# The table. An invariant has no answer: it clears when what is beneath it is answered.
KINDS = {
    "gap": Kind(find_gaps, answer_gap),
    "day_kind": Kind(find_day_kinds, answer_day),
    "attest": Kind(find_attests, answer_attest),
    "invariant": Kind(find_invariants),
}


def collect(conn, month):
    """Every item blocking `month`, in KINDS order, oldest day first within a kind.

    A frozen month has none. The figure was handed over and can no longer change, so
    offering a question about it would invite an answer that cannot take effect.
    """
    if submission.existing(conn, month):
        return []
    return [i for kind in KINDS.values() for i in kind.find(conn, month)]


def state(conn, month, items):
    """frozen | ready | open, derived from the data every time and stored nowhere."""
    if submission.existing(conn, month):
        return "frozen"
    return "open" if any(i.blocking for i in items) else "ready"


class Refused(Exception):
    """Raised instead of writing. The message is shown to the user verbatim."""


def _a(word):
    return ("an " if word[0] in "aeiou" else "a ") + word


def answer(conn, month, ref, key):
    """Answer the one item `ref` names with `key`. Refuses rather than guesses.

    Returns the item answered. Never freezes: reaching `ready` is as far as this goes.
    """
    if submission.existing(conn, month):
        raise Refused(f"{month} is frozen; nothing to answer")
    hits = [i for i in collect(conn, month) if i.ref == ref]
    if not hits:
        raise Refused(f"no item {ref} in {month}; `timetrack close` lists them")
    if len(hits) > 1:
        raise Refused(f"{ref} names {len(hits)} items ({', '.join(i.kind for i in hits)});"
                      " refusing to guess")
    item = hits[0]
    kind = KINDS[item.kind]
    if kind.answer is None:
        raise Refused(f"{ref} is {_a(item.kind)}: read-only. Fix its cause; it clears when"
                      " the gaps and day kinds beneath it are answered")
    offered = [c["key"] for c in item.choices]
    if key not in offered:
        raise Refused(f"{ref}: {key!r} is not an answer for {_a(item.kind)} item"
                      f" ({', '.join(offered)})")
    try:
        kind.answer(conn, item, key)
    except LookupError as e:        # the gap moved between listing and answering
        raise Refused(str(e))
    return item


# --- the document -------------------------------------------------------------
def _figure(conn, month):
    """The month's headline, or None. Rule 4: with nothing classified there is no figure,
    and a zero would read as a measured one."""
    if not conn.execute("SELECT 1 FROM day_class WHERE day LIKE ? LIMIT 1",
                        (month + "-%",)).fetchone():
        return None
    s = derive.month_summary(conn, month)
    fig = {"workedMin": s["worked_minutes"], "targetMin": s["target_minutes"],
           "deltaMin": s["worked_minutes"] - s["target_minutes"]}
    if s["basis"] != "none":
        fig["basis"] = s["basis"]
    return fig


def _wire(item):
    out = {"kind": item.kind, "day": item.day, "ref": item.ref, "summary": item.summary,
           "blocking": item.blocking, "choices": item.choices}
    if item.fix:
        out["fix"] = item.fix
    return out


def document(conn, month=None, now=None, today=None):
    """The close.json document for `month` (default: the month to close, else null)."""
    if month is None:
        month = closing.month_to_close(conn)
    doc = {"v": VERSION, "ts": int(now or time.time()),
           "today": (today or date.today()).isoformat(), "month": month}
    items = collect(conn, month) if month else []
    if month:
        doc["state"] = state(conn, month, items)
        figure = _figure(conn, month)
        if figure:
            doc["figure"] = figure
    doc["items"] = [_wire(i) for i in items]
    doc["counts"] = {k: sum(1 for i in items if i.kind == k) for k in KINDS}
    return doc


def path():
    return config.STATE_DIR / "close.json"


def write(doc):
    """Atomic, mode 0600: a reader never sees half a file, and nobody else sees it at all."""
    dest = path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(f"{dest.name}.{os.getpid()}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(fd, "w") as f:
            json.dump(doc, f, indent=2)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, dest)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    return dest


def refresh(conn, month=None, now=None, today=None):
    """Rebuild the document and write it. Returns the document."""
    doc = document(conn, month, now, today)
    write(doc)
    return doc


def render(doc):
    """The human summary: what is blocking, and the one command that answers each item."""
    if not doc["month"]:
        return "nothing needs closing"
    lines = [f"{doc['month']}  {doc['state']}"]
    fig = doc.get("figure")
    if fig:
        lines[0] += (f"  worked {derive.hhmm(fig['workedMin'])} of"
                     f" {derive.hhmm(fig['targetMin'])} ({derive.hhmm(fig['deltaMin'])})")
    for i in doc["items"]:
        lines.append(f"  {i['kind']:<9} {i['ref']}  {i['summary']}")
        if i["choices"]:
            lines.append("            answer: " + ", ".join(c["key"] for c in i["choices"]))
        elif i.get("fix"):
            lines.append(f"            fix: {i['fix']}")
    if doc["items"]:
        lines.append("answer one: timetrack close answer <ref> <key>")
    if doc["state"] == "ready":
        lines.append(f"ready. freezing is yours: timetrack submit --month {doc['month']} --yes")
    return "\n".join(lines)
