#!/usr/bin/env bash
# Which month a month-scoped command acts on, and whether it says so.
#
# R3, found live on 1 Dec: every month-scoped command defaults to the current month, so
# `submit --yes`, `attest --all`, `export` and `doctor` all targeted December while November
# was still open, and `attest --all` printed "2026-12: every past working day is signed off"
# -- a success message for the wrong month. The default is deliberately NOT changed here;
# shifting it mid-month would be the bigger surprise. What changes is that an omitted
# --month stops being silent.
#
# So two things are asserted: `closing.month_to_close` names the right month, and the CLI
# note reaches stderr exactly when --month was omitted and that month differs.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
cd "$root/nix/pkgs/timetrack"
export TIMETRACK_STATE_DIR="$tmp/state" XDG_CONFIG_HOME="$tmp/config"
python3 - <<'PY'
from datetime import date

from timetrack import closing, dbs, migrate

fails = []
def check(name, got, want):
    if got != want: fails.append(f"{name}: got {got!r}, want {want!r}")

migrate.migrate()
conn = dbs.open_work()

def working(day):
    conn.execute("INSERT OR REPLACE INTO day_class(day,kind,pay_affecting,target_minutes)"
                 " VALUES(?,?,?,?)", (day, "working", 1, 480))

def freeze(month):
    conn.execute("INSERT OR REPLACE INTO monthly_submission(month,submitted_unix,target_minutes,"
                 "worked_minutes,delta_minutes,basis,ruleset,input_digest,export_path)"
                 " VALUES(?,0,0,0,0,'net+wfh','v1','x','/dev/null')", (month,))

TODAY = date(2026, 12, 1)                 # the day the defect was found: November is still open

# 1. the month that just ended, not the one the clock says. Nothing of December has elapsed.
working("2026-11-28"); working("2026-12-01"); conn.commit()
check("names the unfrozen prior month", closing.month_to_close(conn, today=TODAY), "2026-11")

# 2. frozen means closed. With November frozen there is nothing left to name: 1 Dec itself
#    has not elapsed (day < today), so the current month does not qualify yet.
freeze("2026-11"); conn.commit()
check("None once every month is frozen", closing.month_to_close(conn, today=TODAY), None)

# 3. the current month DOES qualify once one of its working days is behind us -- otherwise a
#    month would go unnameable until it ended.
check("current month counts after a working day elapses",
      closing.month_to_close(conn, today=date(2026, 12, 2)), "2026-12")

# 4. a non-working day is not a reason to close a month. A month of nothing but weekends and
#    leave has no figure to submit.
conn.execute("INSERT INTO day_class(day,kind,pay_affecting,target_minutes)"
             " VALUES('2026-10-11','weekend',0,0)"); conn.commit()
check("a zero-target month is skipped", closing.month_to_close(conn, today=TODAY), None)

# 5. the scan is bounded, so a long-abandoned install does not nag about years of history.
working("2023-05-10"); conn.commit()
check("beyond the lookback is not named", closing.month_to_close(conn, today=TODAY, lookback=6), None)
check("inside the lookback is", closing.month_to_close(conn, today=date(2023, 6, 1)), "2023-05")

# 6. the note itself. It fires only on a real mismatch -- an assumed month that IS the open
#    one is not worth a line, and neither is nothing being open.
check("note when the months differ", closing.month_note("2026-12", "2026-11") is not None, True)
check("mentions the open month", "2026-11" in (closing.month_note("2026-12", "2026-11") or ""), True)
check("no note when they agree", closing.month_note("2026-11", "2026-11"), None)
check("no note when nothing is open", closing.month_note("2026-12", None), None)

if fails:
    print("closing FAILED:"); [print("  " + f) for f in fails]; raise SystemExit(1)
print("closing: helper ok (6 scenarios)")
PY

# 7. the note reaches stderr from the CLI, in one shared place: the same line for every
#    month-scoped command, and never when the user said which month they meant.
#    Its own state dir: the helper scenarios above leave THIS month closable, which is the
#    one case that correctly prints nothing.
export TIMETRACK_STATE_DIR="$tmp/cli"
# Relative to today, not pinned to the month this was written in: the CLI has no date
# injection point, so a hardcoded month would turn this suite red on the 1st.
prev="$(python3 -c '
from datetime import date
t = date.today()
y, m = (t.year, t.month - 1) if t.month > 1 else (t.year - 1, 12)
print(f"{y:04d}-{m:02d}")')"
python3 - <<PY
from timetrack import dbs, migrate
migrate.migrate()
conn = dbs.open_work()
conn.execute("INSERT OR REPLACE INTO day_class(day,kind,pay_affecting,target_minutes)"
             " VALUES(?,'working',1,480)", ("$prev-15",))
conn.commit()
PY
fails=0
for cmd in days status export attest submit doctor; do
  err="$tmp/$cmd.err"
  python3 -m timetrack "$cmd" >/dev/null 2>"$err" || true
  grep -q "$prev" "$err" || { echo "  $cmd: no note for an omitted --month"; fails=1; }
done
err="$tmp/explicit.err"
python3 -m timetrack days --month "$prev" >/dev/null 2>"$err" || true
grep -q 'no --month given' "$err" && { echo "  days --month: noted anyway"; fails=1; }
[ "$fails" = 0 ] || { echo "closing FAILED (cli notes)"; exit 1; }
echo "closing ok (6 scenarios + 6 commands noted)"
