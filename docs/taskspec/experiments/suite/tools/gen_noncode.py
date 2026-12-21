#!/usr/bin/env python3
"""Authoring tool (not harness core): writes the 33 non-code suite tasks as model-bench tasks.

Each task: task.toml, overlay/check_<id>.py (the gate), overlay/inputs/<id>.json, reference.patch.
The agent produces one file under out/. Gates are deterministic; no judge model.
Deterministic: same SEED gives the same bytes. Usage: gen_noncode.py <tasks-dir> <base-sha>
"""
import datetime as dt
import json
import random
import sys
from pathlib import Path

SEED = 20261222
N = 11

# ---------------------------------------------------------------- ops runbook

SERVICES = ["queue-worker", "report-cron", "image-resizer", "mail-relay", "search-indexer", "cache-proxy",
            "backup-agent", "metrics-collector", "webhook-gateway", "export-job", "session-store"]
SYMPTOMS = ["jobs pile up and the backlog keeps growing", "the nightly run did not finish", "requests time out after 30 seconds",
            "messages are delayed by more than ten minutes", "results are stale by several hours", "hit rate dropped to near zero",
            "the last backup is older than two days", "graphs show gaps", "callers receive 502 responses",
            "the output file is empty", "users are logged out at random"]
CHECKS = [("service state", "systemctl status {s}"), ("recent errors", "journalctl -u {s} --since '1 hour ago' -p err"),
          ("disk space", "df -h /var/lib/{s}"), ("open sockets", "ss -tnp | grep {s}"),
          ("memory use", "ps -o rss,cmd -C {s}"), ("config syntax", "{s} --check-config"),
          ("queue depth", "{s}-ctl queue depth"), ("last run time", "stat -c %y /var/lib/{s}/last-run")]
ROLES = ["platform on-call", "data on-call", "service owner", "infrastructure lead"]


def ops_input(i, rng):
    s = SERVICES[i]
    n = rng.randint(2, 4)
    checks = [{"name": nm, "command": cmd.format(s=s)} for nm, cmd in rng.sample(CHECKS, n)]
    return {"service": s, "symptom": SYMPTOMS[i], "checks": checks,
            "fix": {"command": f"systemctl restart {s}" if i % 3 else f"{s}-ctl drain && systemctl restart {s}"},
            "rollback": {"command": f"{s}-ctl rollback --to previous"}, "escalate_after_min": rng.choice([10, 15, 20, 30, 45]),
            "owner_role": rng.choice(ROLES), "max_lines": 22 + 6 * n}


def ops_spec(d):
    cl = "\n".join(f"  {k + 1}. {c['name']}: `{c['command']}`" for k, c in enumerate(d["checks"]))
    return f"""\
Write an incident runbook for the service `{d['service']}` in the new file out/runbook.md. The facts are in
inputs/{{ID}}.json; use them exactly and invent nothing.
The file starts with the line `# Runbook: {d['service']}` and then has exactly five sections, in this order, with
these exact headings: `## Symptoms`, `## Checks`, `## Fix`, `## Rollback`, `## Escalation`.
  Symptoms    state the symptom: "{d['symptom']}".
  Checks      list the checks below in this order, each as its name in plain text and its command alone in a
              fenced code block:
{cl}
  Fix         the fix command alone in a fenced code block.
  Rollback    the rollback command alone in a fenced code block.
  Escalation  say to escalate to the {d['owner_role']} after {d['escalate_after_min']} minutes.
Every fenced code block holds only commands from the input; no other commands. No placeholders such as TODO or TBD.
The file is at most {d['max_lines']} lines.
Edit only out/runbook.md. Check your work by running `python3 check_{{ID}}.py` from the repository root; do not
edit that file or anything under inputs/.
"""


def ops_ref(d):
    out = [f"# Runbook: {d['service']}", "", "## Symptoms", "", f"{d['symptom']}.", "", "## Checks", ""]
    for c in d["checks"]:
        out += [f"{c['name']}:", "```", c["command"], "```", ""]
    out += ["## Fix", "", "```", d["fix"]["command"], "```", "", "## Rollback", "", "```", d["rollback"]["command"], "```", "",
            "## Escalation", "", f"Escalate to the {d['owner_role']} after {d['escalate_after_min']} minutes.", ""]
    return "out/runbook.md", "\n".join(out)


OPS_CHECK = r'''
import json, re, sys
d = json.load(open("inputs/{ID}.json"))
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
'''

# ---------------------------------------------------------------- sales email

FIRST = ["Ana", "Ben", "Chen", "Dara", "Eli", "Femi", "Gus", "Hana", "Ivo", "Jun", "Kai"]
LAST = ["Rivera", "Stone", "Wu", "Okafor", "Novak", "Adeyemi", "Berg", "Sato", "Costa", "Lind", "Mora"]
COMP = ["Northwind Foods", "Brightline Logistics", "Cedar Health", "Delta Print", "Evergreen Tools", "Fjord Energy",
        "Granite Labs", "Harbor Retail", "Ironbridge Legal", "Juniper Travel", "Keystone Dental"]
ROLE = ["head of operations", "finance director", "clinic manager", "plant manager", "purchasing lead", "site director",
        "lab manager", "store operations lead", "office manager", "booking manager", "practice manager"]
PAIN = ["month-end reports take three days", "stock counts never match the system", "appointments are double booked",
        "machine downtime is logged on paper", "supplier invoices arrive in six formats", "permits expire without warning",
        "samples are tracked in spreadsheets", "returns take two weeks to process", "contracts sit in email threads",
        "cancellations leave empty seats", "reminders are sent by hand"]
SLOTS = ["Tuesday 10:00", "Wednesday 14:30", "Thursday 09:15", "Friday 11:00", "Monday 16:00", "Tuesday 15:45"]
BANNED = ["synergy", "game-changing", "revolutionary", "circle back", "touch base", "cutting-edge", "world-class", "act now"]
SENDERS = ["Priya", "Marcus", "Lena", "Tomas", "Yara"]


def sales_input(i, rng):
    return {"first": FIRST[i], "last": LAST[i], "company": COMP[i], "role": ROLE[i], "pain": PAIN[i],
            "product": rng.choice(["a scheduling tool", "an inventory tool", "a document workflow tool", "a reporting add-on"]),
            "slots": rng.sample(SLOTS, rng.choice([2, 3])), "banned": rng.sample(BANNED, 3), "sender": rng.choice(SENDERS),
            "must_mention": [rng.choice(["a 14-day trial", "no setup fee", "a fixed monthly price", "export to CSV"])],
            "words": [60 + 10 * (i % 3), 120 + 10 * (i % 4)], "subject_max": 50 + 2 * (i % 5)}


def sales_spec(d):
    return f"""\
Write a first-contact sales email to {d['first']} {d['last']}, {d['role']} at {d['company']}, in the new file
out/email.md. The facts are in inputs/{{ID}}.json; use them exactly and invent no other facts or numbers.
Format: the first line is `Subject: <subject>` with a subject of at most {d['subject_max']} characters, then one
blank line, then the body, whose last line is `— {d['sender']}` (an em dash, a space, the name).
The body:
  - addresses {d['first']} by first name and names {d['company']};
  - mentions the pain, in these words: "{d['pain']}";
  - offers {d['product']} and mentions "{d['must_mention'][0]}";
  - makes one call to action as a single question (exactly one question mark in the body) that offers at least two of
    these meeting slots, each written exactly as given: {', '.join(d['slots'])};
  - is between {d['words'][0]} and {d['words'][1]} words (the sign-off line counts);
  - uses at most one exclamation mark and none of these phrases: {', '.join(d['banned'])}.
Edit only out/email.md. Check your work by running `python3 check_{{ID}}.py` from the repository root; do not edit
that file or anything under inputs/.
"""


def sales_ref(d):
    s = d["slots"]
    body = (f"Hello {d['first']},\n\nAs {d['role']} at {d['company']}, you probably know that {d['pain']}. "
            f"We make {d['product']} for teams in exactly that position, and it comes with {d['must_mention'][0]}. "
            f"Customers tell us it removes the manual work within the first month, and nothing needs to change in how "
            f"your people already work today.\n\n"
            f"Could we talk for twenty minutes, either {s[0]} or {s[1]}, so I can show you how it would fit at {d['company']}?\n\n"
            f"— {d['sender']}\n")
    return "out/email.md", "Subject: " + f"A fix for this at {d['company']}"[:d['subject_max']] + "\n\n" + body


SALES_CHECK = r'''
import json, re, sys
d = json.load(open("inputs/{ID}.json"))
try:
    text = open("out/email.md").read()
except OSError:
    sys.exit("out/email.md is missing")
lines = text.rstrip("\n").split("\n")
errs = []
if not lines[0].startswith("Subject: ") or len(lines[0]) - 9 > d["subject_max"] or len(lines[0]) <= 9:
    errs.append("line 1 must be 'Subject: ...' with at most %d characters after it" % d["subject_max"])
if len(lines) < 3 or lines[1] != "":
    errs.append("a blank line must follow the subject")
body = "\n".join(lines[2:])
if lines[-1] != "— " + d["sender"]:
    errs.append("last line must be '— %s'" % d["sender"])
words = len(body.split())
if not d["words"][0] <= words <= d["words"][1]:
    errs.append("body has %d words, need %d to %d" % (words, *d["words"]))
low = body.lower()
for need in [d["first"], d["company"], d["pain"]] + d["must_mention"]:
    if need.lower() not in low:
        errs.append("body must contain: %s" % need)
if sum(1 for s in d["slots"] if s in body) < 2:
    errs.append("offer at least two of the meeting slots, written exactly")
if body.count("?") != 1:
    errs.append("exactly one question mark in the body, got %d" % body.count("?"))
if body.count("!") > 1:
    errs.append("at most one exclamation mark")
for b in d["banned"]:
    if b in low:
        errs.append("banned phrase: %s" % b)
if errs:
    sys.exit("\n".join(errs))
'''

# ---------------------------------------------------------------- personal admin (csv)

ITEMS_BILL = ["electricity", "internet", "water", "phone", "insurance", "rent", "gym", "car tax", "storage unit", "streaming", "council tax"]
ITEMS_REN = ["domain name", "passport photo club", "cloud storage", "newspaper", "antivirus", "magazine", "vpn", "music plan", "toolbox rental",
             "language app", "backup service"]
ITEMS_APPT = ["dentist", "eye test", "tax adviser", "car service", "vaccination", "physio", "school meeting", "bank visit", "vet", "haircut", "boiler check"]
MODES = ["bills"] * 4 + ["renewals"] * 4 + ["appointments"] * 3
TODAY = dt.date(2026, 12, 22)


def admin_input(i, rng):
    mode = MODES[i]
    if mode == "bills":
        items = [{"name": ITEMS_BILL[(i * 3 + k) % 11], "due": str(TODAY + dt.timedelta(days=rng.randint(-20, 40))),
                  "amount": round(rng.uniform(8, 400), 2), "status": rng.choice(["open", "open", "paid"])} for k in range(7)]
        win = rng.choice([14, 21, 30])
        return {"mode": mode, "today": str(TODAY), "window_days": win, "items": items}
    if mode == "renewals":
        items = [{"name": ITEMS_REN[(i * 2 + k) % 11], "next": str(TODAY + dt.timedelta(days=rng.randint(-5, 200))),
                  "cadence": rng.choice(["monthly", "yearly"]), "price": round(rng.uniform(2, 120), 2)} for k in range(6)]
        return {"mode": mode, "today": str(TODAY), "items": items}
    items = [{"name": ITEMS_APPT[(i + k) % 11], "date": str(TODAY + dt.timedelta(days=rng.randint(0, 14))),
              "time": f"{rng.choice([8, 9, 10, 11, 13, 14, 15, 16]):02d}:{rng.choice(['00', '30'])}"} for k in range(7)]
    return {"mode": mode, "today": str(TODAY), "items": items}


def admin_expected(d):
    today = dt.date.fromisoformat(d["today"])
    rows = []
    if d["mode"] == "bills":
        end = today + dt.timedelta(days=d["window_days"])
        for it in d["items"]:
            due = dt.date.fromisoformat(it["due"])
            if it["status"] == "paid" or due > end:
                continue
            rows.append((it["due"], it["name"], "%.2f" % it["amount"], "overdue" if due < today else "upcoming"))
        rows.sort(key=lambda r: (r[0], r[1]))
        head = "due,name,amount,flag"
        tot = "TOTAL,,%.2f," % round(sum(float(r[2]) for r in rows), 2)
    elif d["mode"] == "renewals":
        for it in d["items"]:
            nxt = dt.date.fromisoformat(it["next"])
            per = 12 if it["cadence"] == "monthly" else 1
            rows.append((it["next"], it["name"], it["cadence"], "%.2f" % round(it["price"] * per, 2)))
        rows.sort(key=lambda r: (r[0], r[1]))
        head = "next,name,cadence,yearly_cost"
        tot = "TOTAL,,,%.2f" % round(sum(float(r[3]) for r in rows), 2)
    else:
        seen = {}
        for it in d["items"]:
            seen[(it["date"], it["time"])] = seen.get((it["date"], it["time"]), 0) + 1
        for it in d["items"]:
            rows.append((it["date"], it["time"], it["name"], "clash" if seen[(it["date"], it["time"])] > 1 else "ok"))
        rows.sort(key=lambda r: (r[0], r[1], r[2]))
        head = "date,time,name,flag"
        tot = "TOTAL,,%d," % len(rows)
    return [head] + [",".join(r) for r in rows] + [tot]


def admin_spec(d):
    common = ("The facts are in inputs/{ID}.json; use them exactly. The file has a header row, then one row per kept item, "
              "then a final TOTAL row. No quoting, no spaces after commas, a trailing newline, nothing else.")
    if d["mode"] == "bills":
        body = f"""\
Write a bill plan as CSV in the new file out/plan.csv. {common}
Today is {d['today']}. Keep every bill whose status is not "paid" and whose due date is at most {d['window_days']} days after today
(overdue bills are kept). Columns: due,name,amount,flag. `amount` has exactly two decimals. `flag` is `overdue` when the due
date is before today, else `upcoming`. Sort by due date, then name, ascending. The TOTAL row is `TOTAL,,<sum of amount, two decimals>,`."""
    elif d["mode"] == "renewals":
        body = f"""\
Write a renewals plan as CSV in the new file out/plan.csv. {common}
Keep every item. Columns: next,name,cadence,yearly_cost. `yearly_cost` is price x 12 for monthly items and price for yearly
items, with exactly two decimals. Sort by next date, then name, ascending. The TOTAL row is `TOTAL,,,<sum of yearly_cost, two decimals>`."""
    else:
        body = f"""\
Write an appointment list as CSV in the new file out/plan.csv. {common}
Keep every appointment. Columns: date,time,name,flag. `flag` is `clash` when another appointment has the same date and time, else `ok`.
Sort by date, then time, then name, ascending. The TOTAL row is `TOTAL,,<number of appointments>,`."""
    return body + """
Edit only out/plan.csv. Check your work by running `python3 check_{ID}.py` from the repository root; do not edit that file or
anything under inputs/.
"""


def admin_ref(d):
    return "out/plan.csv", "\n".join(admin_expected(d)) + "\n"


ADMIN_CHECK = r'''
import datetime as dt, json, sys
d = json.load(open("inputs/{ID}.json"))
EXPECTED = json.loads({EXPECTED})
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
'''

FAMILIES = [
    ("nc-ops", "ops-runbook", ops_input, ops_spec, ops_ref, OPS_CHECK, "Write an incident runbook"),
    ("nc-sales", "sales-email", sales_input, sales_spec, sales_ref, SALES_CHECK, "Write a first-contact sales email"),
    ("nc-admin", "personal-admin", admin_input, admin_spec, admin_ref, ADMIN_CHECK, "Write a personal admin plan"),
]


def patch_for(path, text):
    n = text.count("\n")
    body = "".join("+" + l + "\n" for l in text.split("\n")[:-1])
    return (f"diff --git a/{path} b/{path}\nnew file mode 100644\n--- /dev/null\n+++ b/{path}\n@@ -0,0 +1,{n} @@\n" + body)


def main(tasks_dir, base):
    root = Path(tasks_dir)
    for fam, tag, mk_in, mk_spec, mk_ref, check, title in FAMILIES:
        rng = random.Random(f"{SEED}-{fam}")
        for i in range(N):
            tid = f"{fam}-{i + 1:02d}"
            d = mk_in(i, rng)
            spec = mk_spec(d).replace("{ID}", tid)
            refpath, reftext = mk_ref(d)
            outp = "out/plan.csv" if fam == "nc-admin" else ("out/email.md" if fam == "nc-sales" else "out/runbook.md")
            t = root / tid
            (t / "overlay" / "inputs").mkdir(parents=True, exist_ok=True)
            chk = check.replace("{ID}", tid)
            if fam == "nc-admin":
                chk = chk.replace("{EXPECTED}", repr(json.dumps(admin_expected(d))))
            (t / "overlay" / f"check_{tid}.py").write_text(chk.lstrip("\n"))
            (t / "overlay" / "inputs" / f"{tid}.json").write_text(json.dumps(d, indent=2) + "\n")
            (t / "reference.patch").write_text(patch_for(refpath, reftext))
            (t / "task.toml").write_text(
                f'id = "{tid}"\ntitle = "{title} ({tag} {i + 1})"\nrepo = "dots"\nbase = "{base}"\n'
                f'spec = """\\\n{spec}"""\n'
                f'allowed_paths = ["{outp}"]\nforbidden_paths = ["check_*", "inputs/**"]\n'
                f'gate = [["python3", "check_{tid}.py"]]\nmax_diff_lines = 80\ntimeout_s = 900\nmax_turns = 30\n'
                f'tags = ["non-code", "{tag}"]\n')


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
