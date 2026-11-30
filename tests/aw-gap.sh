#!/usr/bin/env bash
# An answer that covers PART of an AW gap must not swallow the rest of it.
#
# Found live: a declared washroom break ended at 23:00:04, where ActivityWatch split one
# absence in two. The refresh skipped the whole 22:45-23:17 gap because an answer touched
# it, so the 17 minutes after 23:00 stayed inside the figure (doctor: aw:lower-bound FAIL).
set -uo pipefail
root="$(git rev-parse --show-toplevel)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
cd "$root/nix/pkgs/timetrack"
export TIMETRACK_STATE_DIR="$tmp/state" XDG_CONFIG_HOME="$tmp/config"
python3 - <<'PY'
from datetime import datetime
from timetrack import dbs, migrate
from timetrack.backfill import aw

fails = []
def check(name, got, want):
    if got != want: fails.append(f"{name}: got {got!r}, want {want!r}")

migrate.migrate()
conn = dbs.open_work()
day = "2026-11-04"
T = lambda h, m: datetime(2026, 11, 4, h, m)
conn.execute("INSERT INTO day_class(day,kind,pay_affecting,target_minutes) VALUES(?,?,?,?)",
             (day, "working", 1, 480))
conn.commit()
runs = [(T(21, 30), T(22, 45)), (T(23, 17), T(23, 57))]          # 75 + 40 present
aw.not_afk = lambda *a, **k: []
aw.workdays = lambda _ev, _lo=(): [{"day": day, "open": runs[0][0], "close": runs[-1][1],
                                    "present_seconds": 115 * 60, "runs": runs}]
net = lambda: conn.execute("SELECT net_minutes FROM v_day_worked WHERE attendance_day=?",
                           (day,)).fetchone()[0]
aw.write(conn, refresh_day=day)
check("first write deducts the whole gap", round(net()), 115)

# the user declares 22:45-23:00 a washroom break; the rest of the absence is unanswered
d = conn.execute("SELECT id FROM deduction").fetchone()[0]
conn.execute("UPDATE deduction SET end_unix=?, minutes=15, category='washroom', confirmed=1,"
             " provenance='away:declared' WHERE id=?", (int(T(23, 0).timestamp()), d))
conn.commit()
aw.write(conn, refresh_day=day)
check("REFRESH STILL DEDUCTS THE UNANSWERED REMAINDER", round(net()), 115)
rows = conn.execute("SELECT category, confirmed, round(minutes) m FROM deduction"
                    " ORDER BY start_unix").fetchall()
check("answer kept, remainder asked", [tuple(r) for r in rows],
      [("washroom", 1, 15), ("misc", 0, 17)])

# 3. the remainder was not a break: the user was at the desk. Worked time, kept on refresh.
from timetrack import interactive
rid = conn.execute("SELECT id FROM deduction WHERE confirmed=0").fetchone()[0]
interactive.answer_gap(conn, rid, interactive.WORKED); conn.commit()
check("'I was working' returns the minutes", round(net()), 132)
aw.write(conn, refresh_day=day)
check("refresh keeps 'I was working'", round(net()), 132)
check("recorded as worked, not meeting", conn.execute(
    "SELECT provenance FROM deduction WHERE id=(SELECT MAX(id) FROM deduction"
    " WHERE start_unix=?)", (int(T(23, 0).timestamp()),)).fetchone()[0], interactive.WORKED)
check("picker breaks offered", {c[1] for c in interactive.GAP_CHOICES} >= {
    "walk / short break", "lunch / long break", "not a break: I was working"}, True)

# 4. a day already answered as paid leave is not asked about again
conn.execute("INSERT INTO day_class(day,kind,leave_type,pay_affecting,target_minutes)"
             " VALUES('2026-11-02','leave_paid','sick',0,480)")
conn.execute("INSERT INTO day_class(day,kind,pay_affecting,target_minutes)"
             " VALUES('2026-11-03','working',1,480)")
from datetime import date
check("answered leave not re-asked", [d["attendance_day"] for d in
      interactive.pending_days(conn, "2026-11", today=date(2026, 11, 5))], ["2026-11-03"])

# 5. A day a human has settled is not the ingest's to write on. Found live closing 2026-11:
#    the 26th was unpaid leave (target 0); its session was moved to the 25th, the next ingest
#    saw an empty 26th and wrote the same 3h04m onto it again. Same for a signed-off day.
def aw_day(d, h0, h1):
    a, b = datetime(2026, 11, d, h0, 0), datetime(2026, 11, d, h1, 0)
    return {"day": f"2026-11-{d:02d}", "open": a, "close": b,
            "present_seconds": (h1 - h0) * 3600, "runs": [(a, b)]}
aw.workdays = lambda _ev, _lo=(): [aw_day(26, 20, 23), aw_day(27, 9, 17), aw_day(30, 9, 17)]
conn.execute("INSERT INTO day_class(day,kind,pay_affecting,target_minutes) VALUES('2026-11-26','leave_unpaid',0,0)")
conn.execute("INSERT INTO day_class(day,kind,pay_affecting,target_minutes,attested_unix)"
             " VALUES('2026-11-27','working',1,480,1790000000)")
conn.execute("INSERT INTO day_class(day,kind,pay_affecting,target_minutes) VALUES('2026-11-30','working',1,480)")
conn.commit()
rep = aw.write(conn)
sessions = lambda d: conn.execute("SELECT COUNT(*) FROM work_session WHERE attendance_day=?", (d,)).fetchone()[0]
check("zero-target day gets no AW session", sessions("2026-11-26"), 0)
check("attested day gets no AW session", sessions("2026-11-27"), 0)
check("an open working day is still written", sessions("2026-11-30"), 1)
check("both settled days reported skipped",
      sorted(d for d in rep["skipped_settled"] if d in ("2026-11-26", "2026-11-27")),
      ["2026-11-26", "2026-11-27"])

# 6. a refresh never re-derives an attested day that already has an AW session
conn.execute("UPDATE day_class SET attested_unix=1790000000 WHERE day='2026-11-30'"); conn.commit()
before = conn.execute("SELECT id, closed_unix FROM work_session WHERE attendance_day='2026-11-30'").fetchall()
aw.workdays = lambda _ev, _lo=(): [aw_day(30, 9, 19)]          # presence grew since sign-off
aw.write(conn, refresh_day="2026-11-30")
after = conn.execute("SELECT id, closed_unix FROM work_session WHERE attendance_day='2026-11-30'").fetchall()
check("refresh leaves an attested day's session untouched", [tuple(r) for r in after],
      [tuple(r) for r in before])

if fails:
    print("aw-gap FAILED:"); [print("  " + f) for f in fails]; raise SystemExit(1)
print("aw-gap ok (6 scenarios)")
PY
