import datetime as dt, json, sys
d = json.load(open("inputs/nc-admin-01.json"))
EXPECTED = json.loads('["due,name,amount,flag", "2026-12-02,insurance,395.94,overdue", "2026-12-05,water,352.99,overdue", "2026-12-06,gym,19.77,overdue", "2026-12-27,electricity,102.92,upcoming", "2027-01-19,rent,72.17,upcoming", "TOTAL,,943.79,"]')
try:
    got = open("out/plan.csv").read()
except OSError:
    sys.exit("out/plan.csv is missing")
if not got.endswith("\n"):
    sys.exit("the file must end with a newline")
lines = got.split("\n")[:-1]
errs = []
if len(lines) != len(EXPECTED):
    errs.append("expected %d lines (header, rows, TOTAL), got %d" % (len(EXPECTED), len(lines)))
for k, (g, e) in enumerate(zip(lines, EXPECTED)):
    if g != e:
        errs.append("line %d: expected %r, got %r" % (k + 1, e, g))
if errs:
    sys.exit("\n".join(errs[:8]))
