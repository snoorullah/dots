import datetime as dt, json, sys
d = json.load(open("inputs/nc-admin-04.json"))
EXPECTED = json.loads('["due,name,amount,flag", "2026-12-02,electricity,156.11,overdue", "2026-12-22,insurance,154.28,upcoming", "TOTAL,,310.39,"]')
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
