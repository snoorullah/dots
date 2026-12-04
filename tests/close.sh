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

# 5. A gap answered BY REF survives an AW refresh that renumbers rows. Found live: a
#    4-minute gap was answered, the hourly refresh ran, and the answer landed on a 37-minute
#    gap. The ref is (day, start_unix), which the refresh preserves; the row id is not.
#    Its own month, so the item lists asserted elsewhere stay exact.
from timetrack.backfill import aw
y2, m2 = (y, m - 1) if m > 1 else (y - 1, 12)
pm = f"{y2:04d}-{m2:02d}"
d5 = f"{pm}-10"
T5 = lambda h, mi: datetime.fromisoformat(f"{d5}T{h:02d}:{mi:02d}:00")
runs5 = [(T5(9, 0), T5(10, 0)), (T5(10, 4), T5(11, 0)), (T5(11, 37), T5(12, 30))]
conn.execute("INSERT INTO day_class(day,kind,pay_affecting,target_minutes) VALUES(?,?,?,?)",
             (d5, "working", 1, 480)); conn.commit()
aw.not_afk = lambda *a, **k: []
aw.workdays = lambda _ev, _lo=(): [{"day": d5, "open": runs5[0][0], "close": runs5[-1][1],
                                    "present_seconds": 3600, "runs": runs5}]
aw.write(conn, refresh_day=d5)
gap5 = lambda t: conn.execute("SELECT id, category, confirmed FROM deduction WHERE"
                              " attendance_day=? AND start_unix=?", (d5, int(t.timestamp()))).fetchone()
short5, long5 = T5(10, 0), T5(11, 0)                    # the 4-minute and the 37-minute gap
ref_short = f"{d5}T{int(short5.timestamp())}"
attempt("the 4-minute gap is an item, keyed by its start",
        lambda: [(i.ref, i.summary.rsplit(", ", 1)[1]) for i in close().collect(conn, pm)
                 if i.kind == "gap"],
        [(ref_short, "4 min"), (f"{d5}T{int(long5.timestamp())}", "37 min")])
held_id = gap5(short5)["id"]
interactive.answer_gap(conn, gap5(long5)["id"], "washroom"); conn.commit()
aw.write(conn, refresh_day=d5)                          # the hourly refresh
check("refresh renumbered the rows (else this test proves nothing)",
      gap5(short5)["id"] != held_id, True)
attempt("answer by ref lands on the 4-minute gap",
        lambda: (close().answer(conn, pm, ref_short, "lunch"),
                 (gap5(short5)["category"], gap5(short5)["confirmed"]))[1], ("lunch", 1))
check("and leaves the 37-minute gap as it was",
      (gap5(long5)["category"], gap5(long5)["confirmed"]), ("washroom", 1))

# 6. Answering is refused, loudly, and changes nothing, when the ref or the key is wrong. A
#    guess at which item the human meant is how the mislabel above happened.
before = [tuple(r) for r in conn.execute("SELECT * FROM deduction ORDER BY id")]
def refused(ref, key, month=prev):
    try:
        close().answer(conn, month, ref, key)
    except close().Refused as e:
        return str(e)
    except Exception as e:                              # noqa: BLE001
        return f"raised {type(e).__name__}: {e}"
    return "accepted"
attempt("unknown ref refused", lambda: refused(f"{D(3)}T1", "lunch"),
        f"no item {D(3)}T1 in {prev}; `timetrack close` lists them")
attempt("a key the kind does not offer is refused", lambda: refused(ATTDAY, "dinner"),
        f"{ATTDAY}: 'dinner' is not an answer for an attest item (confirmed, disputed)")
attempt("an invariant has no answer path", lambda: refused("aw:lower-bound", "confirmed"),
        "aw:lower-bound is an invariant: read-only. Fix its cause; it clears when the"
        " gaps and day kinds beneath it are answered")
attempt("a skipped choice is not an answer", lambda: refused(GAPREF, "SKIP"),
        f"{GAPREF}: 'SKIP' is not an answer for a gap item ("
        + ", ".join(c[0] for c in close().GAP) + ")")
check("refusals changed nothing", [tuple(r) for r in conn.execute("SELECT * FROM deduction ORDER BY id")], before)
check("refusals signed nothing off", conn.execute(
    "SELECT attested_unix FROM day_class WHERE day=?", (ATTDAY,)).fetchone()[0], None)

# 7. Two items sharing a ref are ambiguous and refused, not resolved by taking the first. It
#    is also the proof a new kind of blocker is one table entry: this one has no other code.
close().KINDS["probe"] = close().Kind(lambda c, mo: [close().CloseItem("probe", None, ATTDAY, "x")])
try:
    attempt("ambiguous ref refused", lambda: refused(ATTDAY, "confirmed"),
            f"{ATTDAY} names 2 items (attest, probe); refusing to guess")
finally:
    del close().KINDS["probe"]

# 8. state is DERIVED, and the whole close can be walked without ever freezing. open while
#    anything blocks; ready when nothing does; frozen when a monthly_submission row exists.
#    A frozen month's items are not re-offered: the figure was handed over, and asking again
#    would invite a change to a number that can no longer change.
state = lambda: close().state(conn, prev, close().collect(conn, prev))
attempt("open while anything blocks", state, "open")
attempt("meeting key maps back to None: minutes returned, durable record kept",
        lambda: (close().answer(conn, prev, GAPREF, "meeting"), tuple(conn.execute(
            "SELECT minutes, confirmed, provenance FROM deduction WHERE attendance_day=? AND"
            " start_unix=?", (GAPDAY, g0)).fetchone()))[1], (0, 1, "manual:meeting"))
attempt("day_kind unpaid leave clears the target",
        lambda: (close().answer(conn, prev, KINDDAY, "leave_unpaid"), kind(KINDDAY))[1],
        ("leave_unpaid", 0))
attempt("attest confirmed stamps the day",
        lambda: (close().answer(conn, prev, ATTDAY, "confirmed"), conn.execute(
            "SELECT attested_unix IS NOT NULL FROM day_class WHERE day=?", (ATTDAY,)).fetchone()[0])[1], 1)
attempt("answered items are gone; the invariant remains",
        lambda: [i.kind for i in close().collect(conn, prev)], ["invariant"])
attempt("an invariant still blocks: open, not ready", state, "open")
FAKE.clear()                                            # doctor passes once the cause is fixed
attempt("nothing blocking: ready", state, "ready")
# the last blocker is cleared by an answer, which is the moment an auto-freeze would fire
conn.execute("INSERT INTO deduction(attendance_day,start_unix,end_unix,category,minutes,confirmed,"
             "provenance) VALUES(?,?,?,'misc',9,0,'aw')", (GAPDAY, g0 + 7200, g0 + 7740))
conn.commit()
attempt("a new gap re-opens the month", state, "open")
attempt("answering the last blocker leaves it ready, not frozen",
        lambda: (close().answer(conn, prev, f"{GAPDAY}T{g0 + 7200}", "lunch"), state())[1], "ready")
attempt("walking the whole close froze nothing", lambda: conn.execute(
    "SELECT COUNT(*) FROM monthly_submission").fetchone()[0], 0)
conn.execute("INSERT INTO monthly_submission(month,submitted_unix,target_minutes,worked_minutes,"
             "delta_minutes,basis,ruleset,input_digest,export_path)"
             " VALUES(?,0,0,0,0,'net+wfh','v1','x','/dev/null')", (prev,))
conn.execute("INSERT INTO deduction(attendance_day,start_unix,end_unix,category,minutes,confirmed,"
             "provenance) VALUES(?,?,?,'misc',9,0,'aw')", (GAPDAY, g0 + 10800, g0 + 11340))
conn.commit()
attempt("frozen once a submission row exists", lambda: state(), "frozen")
attempt("a frozen month is not re-offered, even with a new gap", lambda: close().collect(conn, prev), [])
attempt("and cannot be answered", lambda: refused(f"{GAPDAY}T{g0 + 10800}", "lunch"),
        f"{prev} is frozen; nothing to answer")

# 9. The document. Shape and key names are the contract's; a missing source omits its key
#    (rule 4) rather than writing 0. Checked against the schema with the same stdlib checker
#    the other contracts use, so the schema cannot drift from what is written.
import contextlib
import io
import json
import os
import stat
import sys
from pathlib import Path

sys.path.insert(0, os.environ["ROOT"] + "/nix/pkgs/dots-overview/tests")
import schema as jsonschema_subset

from timetrack import closing, config
from timetrack.__main__ import main as cli

SCHEMA = lambda: jsonschema_subset.load("close")     # lazy: a missing schema is a failed assertion
valid = lambda doc: jsonschema_subset.errors(doc, SCHEMA())
def month_back(n):
    idx = y * 12 + (m - 1) - n
    return f"{idx // 12:04d}-{idx % 12 + 1:02d}"

attempt("document keys, in the contract's order",
        lambda: list(close().document(conn, pm)),
        ["v", "ts", "today", "month", "state", "figure", "items", "counts"])
attempt("document validates against close.schema.json", lambda: valid(close().document(conn, pm)), [])
attempt("schema kinds are the registry's kinds", lambda: (
    SCHEMA()["properties"]["items"]["items"]["properties"]["kind"]["enum"],
    list(SCHEMA()["properties"]["counts"]["properties"])), (list(close().KINDS),) * 2)
attempt("counts name every kind, zero included",
        lambda: close().document(conn, pm)["counts"],
        {"gap": 0, "day_kind": 0, "attest": 1, "invariant": 0})
attempt("a month with nothing classified has no figure",
        lambda: "figure" in close().document(conn, "2099-01"), False)
real_mtc = closing.month_to_close
closing.month_to_close = lambda *a, **k: None
attempt("nothing to close: month null, no state, no figure, valid",
        lambda: (lambda d: (d["month"], "state" in d, "figure" in d, d["items"], valid(d)))(
            close().document(conn)), (None, False, False, [], []))
closing.month_to_close = real_mtc

# 10. close.json is written atomically with mode 0600: the month's hours are private, and a
#     reader must never see half a file.
dest = Path(os.environ["TIMETRACK_STATE_DIR"]) / "close.json"
dest.parent.mkdir(parents=True, exist_ok=True); dest.write_text("stale"); os.chmod(dest, 0o644)
attempt("path is under the state dir", lambda: close().path(), dest)
attempt("write replaces a stale file", lambda: (close().write(close().document(conn, pm)),
        json.loads(dest.read_text())["month"])[1], pm)
attempt("mode 0600", lambda: stat.S_IMODE(dest.stat().st_mode), 0o600)
attempt("no temp file left behind", lambda: sorted(p.name for p in dest.parent.glob("close.json*")),
        ["close.json"])
attempt("what is on disk validates", lambda: valid(json.loads(dest.read_text())), [])

# 11. The CLI. Its own month with its own doctor: a gap, a day with no session, and one
#     failing invariant. Argv-only verbs, each of which prepares and none of which freezes.
pc = month_back(2)
G, K0, X = f"{pc}-10", f"{pc}-12", f"{pc}-14"
working(G); working(K0); working(X)
conn.execute("UPDATE day_class SET attested_unix = 1 WHERE day IN (?, ?)", (G, X))
sid = session(G, 9, 17); session(X, 9, 17)
c0 = int(datetime.fromisoformat(f"{G}T12:00:00").timestamp())
conn.execute("INSERT INTO deduction(session_id,attendance_day,start_unix,end_unix,category,"
             "minutes,confirmed,provenance) VALUES(?,?,?,?,'misc',37,0,'aw')",
             (sid, G, c0, c0 + 37 * 60))
conn.commit()
CREF = f"{G}T{c0}"
doctor.run = lambda month=None: [{"check": "aw:lower-bound", "status": "fail",
                                  "detail": "a day over its measured presence", "fix": "answer the gaps"}]

def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            rc = cli(list(argv))
        except SystemExit as e:
            rc = e.code
    return rc, out.getvalue(), err.getvalue()
ondisk = lambda: json.loads(dest.read_text())
kinds_left = lambda: [i["kind"] for i in ondisk()["items"]] if dest.exists() else "no close.json"

if dest.exists(): dest.unlink()                         # so "writes nothing" below means nothing
attempt("close --json prints the document",
        lambda: [i["ref"] for i in json.loads(run("close", "--month", pc, "--json")[1])["items"]],
        [CREF, K0, "aw:lower-bound"])
attempt("close prints a summary naming the item and the verb",
        lambda: (lambda o: (CREF in o, "timetrack close answer <ref> <key>" in o))(
            run("close", "--month", pc)[1]), (True, True))
attempt("plain close and --json write nothing", lambda: dest.exists(), False)
attempt("close --refresh writes close.json",
        lambda: (run("close", "--month", pc, "--refresh")[0], kinds_left()),
        (0, ["gap", "day_kind", "invariant"]))
attempt("answer by ref (args after the verb), then close.json is rewritten",
        lambda: (run("close", "answer", CREF, "dinner", "--month", pc)[0], kinds_left()),
        (0, ["day_kind", "invariant"]))
attempt("and the answer reached the gap", lambda: conn.execute(
    "SELECT category, confirmed FROM deduction WHERE attendance_day=? AND start_unix=?",
    (G, c0)).fetchone()[:], ("dinner", 1))
snapshot = dest.read_text() if dest.exists() else None
attempt("unknown ref: non-zero, says why, writes nothing",
        lambda: (lambda r: (r[0], f"no item {G}T1 in {pc}" in r[2], (dest.read_text() if dest.exists() else None) == snapshot))(
            run("close", "answer", f"{G}T1", "lunch", "--month", pc)), (1, True, True))
attempt("invariant: non-zero, read-only",
        lambda: (lambda r: (r[0], "read-only" in r[2]))(
            run("close", "answer", "aw:lower-bound", "working", "--month", pc)), (1, True))
attempt("answer by ref (--month before the verb)",
        lambda: (run("close", "--month", pc, "answer", K0, "leave_paid")[0], kinds_left()),
        (0, ["invariant"]))
attempt("the CLI froze nothing", lambda: conn.execute(
    "SELECT COUNT(*) FROM monthly_submission WHERE month=?", (pc,)).fetchone()[0], 0)
closing.month_to_close = lambda *a, **k: pc
attempt("no --month: the month still to close, not the calendar month",
        lambda: json.loads(run("close", "--json")[1])["month"], pc)
closing.month_to_close = lambda *a, **k: None
attempt("no --month and nothing to close: says so",
        lambda: run("close")[1].strip(), "nothing needs closing")
attempt("answering with nothing to close refuses",
        lambda: run("close", "answer", "x", "y")[0], 1)
closing.month_to_close = real_mtc

if fails:
    print("close FAILED:"); [print("  " + f) for f in fails]; raise SystemExit(1)
print("close ok (11 scenarios)")
PY
