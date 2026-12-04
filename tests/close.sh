#!/usr/bin/env bash
# The month-close registry: one list of everything blocking a month, one prepares-only
# command to answer each item (docs/contracts/close-json.md).
#
# The ways this goes wrong are all silent. A gap answered by row id lands on the wrong gap
# after the AW refresh renumbers rows. A read-only invariant offered an answer path invites
# a figure to be "fixed" by testimony. A state that is stored rather than derived says
# `ready` for a month that has since grown a gap. And freezing is the one irreversible
# write in the system, so nothing here may ever perform it.
#
# Dates: derived from today, never pinned. `prev` is the month just ended, so every day in
# it has elapsed whatever day this runs on.
set -uo pipefail
root="$(git rev-parse --show-toplevel)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
cd "$root/nix/pkgs/timetrack"
export TIMETRACK_STATE_DIR="$tmp/state" XDG_CONFIG_HOME="$tmp/config" ROOT="$root"
python3 - <<'PY'
import importlib
from datetime import date, datetime

from timetrack import dbs, interactive, migrate

fails = []
def check(name, got, want):
    if got != want: fails.append(f"{name}: got {got!r}, want {want!r}")

def attempt(name, fn, want):
    """Like check, but an exception is a failed assertion, not a crashed suite."""
    try:
        got = fn()
    except Exception as e:                      # noqa: BLE001 - the report is the point
        got = f"raised {type(e).__name__}: {e}"
    check(name, got, want)

migrate.migrate()
conn = dbs.open_work()
t = date.today()
y, m = (t.year, t.month - 1) if t.month > 1 else (t.year - 1, 12)
prev = f"{y:04d}-{m:02d}"
D = lambda n: f"{prev}-{n:02d}"
kind = lambda d: tuple(conn.execute("SELECT kind, target_minutes FROM day_class WHERE day=?",
                                    (d,)).fetchone())
def working(day):
    conn.execute("INSERT OR REPLACE INTO day_class(day,kind,pay_affecting,target_minutes)"
                 " VALUES(?,'working',1,480)", (day,))

# 1. One writer for a day's kind. resolve_days used to hold this write inline, around an
#    input() loop nothing can drive, so the close command would have grown a second copy.
#    leave_unpaid and holiday clear the target (an unpaid day is not owed); the rest leave
#    it. worked_unlogged is just a kind: derive.basis credits it max(target, recorded).
for n, k in ((3, "leave_unpaid"), (4, "holiday"), (5, "leave_paid"), (6, "absent"),
             (7, "worked_unlogged")):
    working(D(n))
conn.commit()
for n, k, want in ((3, "leave_unpaid", ("leave_unpaid", 0)), (4, "holiday", ("holiday", 0)),
                   (5, "leave_paid", ("leave_paid", 480)), (6, "absent", ("absent", 480)),
                   (7, "worked_unlogged", ("worked_unlogged", 480))):
    attempt(f"answer_day {k}",
            lambda n=n, k=k: (interactive.answer_day(conn, D(n), k), kind(D(n)))[1], want)
attempt("answer_day refuses an unknown kind",
        lambda: (interactive.answer_day(conn, D(5), "vacation"), "accepted")[1],
        "raised ValueError: unknown day kind: 'vacation'")
attempt("answer_day refuses an unclassified day",
        lambda: (interactive.answer_day(conn, D(28) + "x", "absent"), "accepted")[1],
        f"raised LookupError: {D(28)}x is not classified")

if fails:
    print("close FAILED:"); [print("  " + f) for f in fails]; raise SystemExit(1)
print("close ok (1 scenario)")
PY
