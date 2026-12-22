import json, re, sys
d = json.load(open("inputs/nc-sales-10.json"))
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
