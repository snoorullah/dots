import datetime as dt, json, sys
d = json.load(open("inputs/nc-admin-06.json"))
EXPECTED = json.loads('["next,name,cadence,yearly_cost", "2027-01-12,passport photo club,yearly,29.75", "2027-03-20,backup service,monthly,173.28", "2027-04-22,antivirus,yearly,3.67", "2027-04-22,newspaper,yearly,31.21", "2027-06-12,domain name,yearly,101.52", "2027-06-17,cloud storage,monthly,861.00", "TOTAL,,,1200.43"]')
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
