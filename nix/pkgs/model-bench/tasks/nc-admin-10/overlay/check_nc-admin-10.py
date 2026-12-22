import datetime as dt, json, sys
d = json.load(open("inputs/nc-admin-10.json"))
EXPECTED = json.loads('["date,time,name,flag", "2026-12-22,14:30,dentist,ok", "2026-12-23,13:30,eye test,ok", "2026-12-28,13:00,car service,ok", "2026-12-31,15:00,boiler check,ok", "2026-12-31,16:00,haircut,ok", "2027-01-05,08:30,vaccination,ok", "2027-01-05,13:00,tax adviser,ok", "TOTAL,,7,"]')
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
