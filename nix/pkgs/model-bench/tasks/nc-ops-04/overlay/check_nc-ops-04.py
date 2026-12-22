import json, re, sys
d = json.load(open("inputs/nc-ops-04.json"))
try:
    text = open("out/runbook.md").read()
except OSError:
    sys.exit("out/runbook.md is missing")
lines = text.splitlines()
errs = []
if not lines or lines[0].strip() != "# Runbook: " + d["service"]:
    errs.append("first line must be '# Runbook: %s'" % d["service"])
heads = [l[3:].strip() for l in lines if l.startswith("## ")]
if heads != ["Symptoms", "Checks", "Fix", "Rollback", "Escalation"]:
    errs.append("headings must be exactly Symptoms, Checks, Fix, Rollback, Escalation, in order; got %r" % heads)
secs, cur = {}, None
for l in lines:
    if l.startswith("## "):
        cur = l[3:].strip(); secs[cur] = []
    elif cur:
        secs[cur].append(l)
def fenced(sec):
    blocks, cur, inb = [], [], False
    for l in secs.get(sec, []):
        if l.strip().startswith("```"):
            if inb: blocks.append(cur); cur = []
            inb = not inb
        elif inb: cur.append(l.strip())
    return blocks
body = lambda sec: "\n".join(secs.get(sec, []))
if d["symptom"].lower() not in body("Symptoms").lower():
    errs.append("Symptoms must state: %s" % d["symptom"])
cb = fenced("Checks")
if cb != [[c["command"]] for c in d["checks"]]:
    errs.append("Checks needs one fenced block per check command, in input order; got %r" % cb)
for c in d["checks"]:
    if c["name"].lower() not in body("Checks").lower():
        errs.append("Checks must name: %s" % c["name"])
if fenced("Fix") != [[d["fix"]["command"]]]:
    errs.append("Fix must hold exactly the fix command in one fenced block")
if fenced("Rollback") != [[d["rollback"]["command"]]]:
    errs.append("Rollback must hold exactly the rollback command in one fenced block")
esc = body("Escalation")
if "%d minutes" % d["escalate_after_min"] not in esc or d["owner_role"].lower() not in esc.lower():
    errs.append("Escalation must name the %s and %d minutes" % (d["owner_role"], d["escalate_after_min"]))
if re.search(r"\b(TODO|TBD|lorem)\b", text, re.I):
    errs.append("placeholder text found")
if len(lines) > d["max_lines"]:
    errs.append("%d lines, limit %d" % (len(lines), d["max_lines"]))
if errs:
    sys.exit("\n".join(errs))
