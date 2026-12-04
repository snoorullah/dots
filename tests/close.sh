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
# live runs COUNT toward a day's span once the clock is promoted (shadow mode is shadow.sh's)
conn.execute("UPDATE schema_meta SET v='1' WHERE k='live_counts'"); conn.commit()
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

# The month under test. One of each blocker, on days that cannot collide: the gap day is
# attested and has a session (so it is neither a day_kind nor an attest item), the attest day
# has a session and no attestation, the day_kind day has no session at all.
from timetrack import derive, doctor

def session(day, h0, h1):
    a = int(datetime.fromisoformat(f"{day}T{h0:02d}:00:00").timestamp())
    b = int(datetime.fromisoformat(f"{day}T{h1:02d}:00:00").timestamp())
    cur = conn.execute(
        "INSERT INTO work_session(opened_ts,opened_unix,closed_ts,closed_unix,attendance_day,"
        "open_trigger,close_trigger,provenance) VALUES(?,?,?,?,?,'test','test','live')",
        (day, a, day, b, day))
    sid = cur.lastrowid
    for k, ts in (("session_open", a), ("run_start", a), ("run_stop", b), ("session_close", b)):
        conn.execute(
            "INSERT INTO clock_event(ts,ts_unix,attendance_day,session_id,kind,actor,provenance,"
            "ruleset,confidence) VALUES(?,?,?,?,?,'human','live','v1',1.0)", (day, ts, day, sid, k))
    return sid

GAPDAY, KINDDAY, ATTDAY = D(10), D(12), D(14)
working(GAPDAY); working(KINDDAY); working(ATTDAY)
conn.execute("UPDATE day_class SET attested_unix = 1 WHERE day = ?", (GAPDAY,))
sid = session(GAPDAY, 9, 17)
g0 = int(datetime.fromisoformat(f"{GAPDAY}T12:00:00").timestamp())
conn.execute("INSERT INTO deduction(session_id,attendance_day,start_unix,end_unix,category,"
             "minutes,confirmed,provenance) VALUES(?,?,?,?,'misc',37,0,'aw')",
             (sid, GAPDAY, g0, g0 + 37 * 60))
session(ATTDAY, 9, 17)
conn.commit()
GAPREF = f"{GAPDAY}T{g0}"

FAKE = [
    {"check": "aw:lower-bound", "status": "fail", "detail": f"{D(24)} AW-sourced net 437 > measured 322",
     "fix": "a gap escaped deduction; the figure is inflated"},
    {"check": "basis", "status": "warn", "detail": "1 day has no break", "fix": "record it"},
    {"check": "db:work", "status": "ok", "detail": "fine", "fix": ""},
]
doctor.run = lambda month=None: FAKE          # the real doctor probes the host (clockd, AW)

def close():
    return importlib.import_module("timetrack.close")

clock = lambda unix: datetime.fromtimestamp(unix).strftime("%H:%M")

# 2. Each of the four kinds is found, keyed by a STABLE NATURAL key, in a fixed order.
#    A warn row is not a blocker: submission.preflight refuses on fail only.
attempt("registry is exactly the four kinds, in order",
        lambda: list(close().KINDS), ["gap", "day_kind", "attest", "invariant"])
attempt("one item per blocker, keyed naturally",
        lambda: [(i.kind, i.day, i.ref, i.blocking) for i in close().collect(conn, prev)],
        [("gap", GAPDAY, GAPREF, True), ("day_kind", KINDDAY, KINDDAY, True),
         ("attest", ATTDAY, ATTDAY, True), ("invariant", None, "aw:lower-bound", True)])
by_kind = lambda: {i.kind: i for i in close().collect(conn, prev)}
attempt("gap summary names the window and the minutes",
        lambda: by_kind()["gap"].summary, f"{clock(g0)}-{clock(g0 + 37 * 60)}, 37 min")
attempt("day_kind summary",
        lambda: by_kind()["day_kind"].summary, "working day with no activity")
attempt("attest summary names the figure against the target",
        lambda: by_kind()["attest"].summary, "span 8h00m of target 8h00m")
attempt("invariant summary is doctor's detail",
        lambda: by_kind()["invariant"].summary, FAKE[0]["detail"])

# 3. Choices come from interactive's own tables, with STABLE keys. 'skip for now' is not an
#    answer. The meeting choice carries None as its value, which cannot be a JSON key, so it
#    is the string "meeting" and is mapped back on the answer path.
keys = lambda k: [c["key"] for c in by_kind()[k].choices]
attempt("gap keys: stable, no skip, meeting spelled out", lambda: keys("gap"),
        ["working", "meeting", "salah", "washroom", "walk", "lunch", "dinner",
         "call_personal", "other"])
attempt("gap labels come from GAP_CHOICES",
        lambda: [c["label"] for c in by_kind()["gap"].choices],
        [c[1] for c in interactive.GAP_CHOICES if c[2] != "SKIP"])
attempt("day_kind keys are the kinds",
        lambda: keys("day_kind"),
        ["worked_unlogged", "leave_paid", "leave_unpaid", "holiday", "absent"])
attempt("attest keys", lambda: keys("attest"), ["confirmed", "disputed"])
attempt("choice keys are unique within a kind",
        lambda: all(len(set(keys(k))) == len(keys(k)) for k in ("gap", "day_kind", "attest")), True)
attempt("every choice is exactly {key, label}",
        lambda: {tuple(sorted(c)) for i in close().collect(conn, prev) for c in i.choices},
        {("key", "label")})

# 4. An invariant is read-only: no choices, and doctor's fix text instead. They clear when
#    the gaps and day kinds beneath them are answered; offering an answer would invite a
#    figure to be repaired by testimony.
attempt("invariant offers no choices", lambda: by_kind()["invariant"].choices, [])
attempt("invariant carries doctor's fix", lambda: by_kind()["invariant"].fix, FAKE[0]["fix"])

if fails:
    print("close FAILED:"); [print("  " + f) for f in fails]; raise SystemExit(1)
print("close ok (1 scenario)")
PY
