import datetime as dt, json, sys
d = json.load(open("inputs/nc-admin-07.json"))
EXPECTED = json.loads('["next,name,cadence,yearly_cost", "2027-01-09,passport photo club,yearly,46.61", "2027-03-10,vpn,yearly,23.82", "2027-04-05,cloud storage,yearly,11.07", "2027-05-25,newspaper,monthly,1187.88", "2027-06-25,magazine,monthly,1127.04", "2027-06-29,antivirus,yearly,69.57", "TOTAL,,,2465.99"]')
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
