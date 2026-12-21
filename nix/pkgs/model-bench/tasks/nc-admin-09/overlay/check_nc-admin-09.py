import datetime as dt, json, sys
d = json.load(open("inputs/nc-admin-09.json"))
EXPECTED = json.loads('["date,time,name,flag", "2026-12-23,09:30,tax adviser,ok", "2026-12-23,10:00,eye test,ok", "2026-12-25,11:30,dentist,ok", "2026-12-28,15:30,car service,ok", "2026-12-29,08:30,boiler check,ok", "2026-12-29,11:00,haircut,ok", "2026-12-31,11:30,vet,ok", "TOTAL,,7,"]')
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
