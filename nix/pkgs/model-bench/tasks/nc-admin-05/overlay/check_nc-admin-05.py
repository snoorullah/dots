import datetime as dt, json, sys
d = json.load(open("inputs/nc-admin-05.json"))
EXPECTED = json.loads('["next,name,cadence,yearly_cost", "2026-12-22,backup service,monthly,548.52", "2027-02-07,domain name,yearly,5.48", "2027-02-28,language app,yearly,116.83", "2027-03-20,cloud storage,monthly,490.80", "2027-04-06,passport photo club,yearly,63.06", "2027-05-31,toolbox rental,monthly,757.56", "TOTAL,,,1982.25"]')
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
