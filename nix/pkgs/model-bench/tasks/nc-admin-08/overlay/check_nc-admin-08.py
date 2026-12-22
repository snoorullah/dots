import datetime as dt, json, sys
d = json.load(open("inputs/nc-admin-08.json"))
EXPECTED = json.loads('["next,name,cadence,yearly_cost", "2027-03-03,magazine,monthly,912.24", "2027-04-07,antivirus,monthly,500.52", "2027-04-26,vpn,yearly,88.85", "2027-05-27,toolbox rental,yearly,107.81", "2027-06-15,music plan,yearly,91.70", "2027-06-24,newspaper,yearly,76.38", "TOTAL,,,1777.50"]')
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
