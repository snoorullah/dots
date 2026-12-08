"""Gate part 2 for py-launcher-math-plural: plural() exists and clock()/calendar() use it instead of repeating the logic."""
import ast
import datetime as dt
import os
import sys

DIR = "home/private_dot_config/quickshell/dots/modules/launcher/js"
sys.path.insert(0, DIR)
os.environ["PATH"] = "/nonexistent"
import launcher_math as m  # noqa: E402

fail = []


def check(name, got, want):
    if got != want:
        fail.append("%s: got %r, want %r" % (name, got, want))


check("plural(1)", m.plural(1), "")
check("plural(-1)", m.plural(-1), "")
check("plural(0)", m.plural(0), "s")
check("plural(2)", m.plural(2), "s")
check("plural(-2)", m.plural(-2), "s")
check("plural(11)", m.plural(11), "s")

NOW = dt.datetime(2026, 11, 20, 9, 0)
check("next day", m.evaluate("23:30 + 1h", NOW), "00:30 (+1 day)")
check("previous day", m.evaluate("00:10 - 1h", NOW), "23:10 (-1 day)")
check("two days on", m.evaluate("12:00 + 36h", NOW), "00:00 (+2 days)")
check("three days on", m.evaluate("12:00 + 60h", NOW), "00:00 (+3 days)")
check("two days back", m.evaluate("12:00 - 60h", NOW), "00:00 (-2 days)")
check("same clock day", m.evaluate("12:00 + 1h", NOW), "13:00")
check("gap 1", m.evaluate("today - 2026-11-19", NOW), "1 day")
check("gap -1", m.evaluate("today - 2026-11-21", NOW), "-1 day")
check("gap 0", m.evaluate("today - today", NOW), "0 days")
check("gap 19", m.evaluate("today - 2026-11-01", NOW), "19 days")
check("gap -19", m.evaluate("2026-11-01 - today", NOW), "-19 days")

tree = ast.parse(open(os.path.join(DIR, "launcher_math.py")).read())
funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
for name in ("clock", "calendar"):
    calls = [c.func.id for c in ast.walk(funcs[name]) if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)]
    if "plural" not in calls:
        fail.append("%s() does not call plural()" % name)
    if "abs" in calls:
        fail.append("%s() still repeats the singular/plural logic (calls abs)" % name)

for f in fail:
    print("FAIL", f)
sys.exit(1 if fail else 0)
