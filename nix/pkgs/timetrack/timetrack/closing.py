"""Which month still needs closing.

Every month-scoped command defaults to the current month. On the 1st that is the wrong
month: the one that just ended is still open. `month_to_close` names it, so the CLI can say
so instead of silently acting on the new month.
"""
from datetime import date

# Bounded so a long-abandoned install does not scan (and nag about) years of history.
LOOKBACK_MONTHS = 24


def _months_back(today, n):
    y, m = today.year, today.month
    for _ in range(n):
        yield f"{y:04d}-{m:02d}"
        m -= 1
        if m == 0:
            y, m = y - 1, 12


def month_to_close(conn, today=None, lookback=LOOKBACK_MONTHS):
    """The most recent month with an ELAPSED working day and no monthly_submission row.

    Elapsed means day_class.target_minutes > 0 and day < today, so the current month only
    qualifies once a working day of it has passed. A row in monthly_submission is the
    frozen-month predicate (submission.existing). None when nothing needs closing.
    """
    today = today or date.today()
    iso = today.isoformat()
    for month in _months_back(today, lookback):
        frozen = conn.execute(
            "SELECT 1 FROM monthly_submission WHERE month = ?", (month,)).fetchone()
        if frozen:
            continue
        elapsed = conn.execute(
            "SELECT 1 FROM day_class WHERE day LIKE ? AND target_minutes > 0 AND day < ?"
            " LIMIT 1", (month + "-%", iso)).fetchone()
        if elapsed:
            return month
    return None


def month_note(assumed, open_month):
    """The one-line note for an `assumed` month while `open_month` is still unclosed.

    None when there is nothing to say: either nothing is open, or the month assumed IS the
    open one. Returned rather than printed so the wording lives in one place and is testable
    without capturing a stream; `__main__._month` is what prints it, once per process.

    The note deliberately does not change the default. On the 1st, shifting every command to
    the previous month would be the larger surprise -- the point is only that the choice
    stops being invisible.
    """
    if not open_month or open_month == assumed:
        return None
    return (f"note: no --month given, using {assumed}; {open_month} is not closed yet"
            f" -- pass --month {open_month} to act on it")
