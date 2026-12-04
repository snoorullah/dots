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
from dataclasses import dataclass, field
from datetime import datetime
from typing import Callable, Optional

from . import attest, derive, doctor, interactive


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


KINDS = {
    "gap": Kind(find_gaps),
    "day_kind": Kind(find_day_kinds),
    "attest": Kind(find_attests),
    "invariant": Kind(find_invariants),
}


def collect(conn, month):
    """Every item blocking `month`, in KINDS order, oldest day first within a kind."""
    return [i for kind in KINDS.values() for i in kind.find(conn, month)]
