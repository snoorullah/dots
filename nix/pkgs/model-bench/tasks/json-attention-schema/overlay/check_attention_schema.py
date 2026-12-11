"""Gate for json-attention-schema: exit 0 only if docs/contracts/attention.schema.json accepts and rejects the documents below."""
import copy
import json
import sys

from jsonschema import Draft202012Validator

PATH = "docs/contracts/attention.schema.json"
schema = json.load(open(PATH))
Draft202012Validator.check_schema(schema)
v = Draft202012Validator(schema)

ITEM = {"id": "a1", "kind": "alert", "title": "Disk almost full", "ref": None, "src": "ops", "url": None,
        "urgency": "active", "waiting": False, "ageSec": 120, "actor": None, "jump": None,
        "canBreakdown": False, "startedAt": None}
DOC = {"v": 1, "ts": 1764547200, "items": [ITEM],
       "counts": {"waiting": 0, "failed": 0, "total": 1},
       "sources": {"ops": {"state": "ok", "ts": 1764547100, "detail": None}}}

fail = []


def doc(item=None, counts=None, state=None):
    d = copy.deepcopy(DOC)
    if item:
        d["items"][0].update(item)
    if counts:
        d["counts"].update(counts)
    if state:
        d["sources"]["ops"]["state"] = state
    return d


def accepts(label, d):
    errs = [e.message for e in v.iter_errors(d)]
    if errs:
        fail.append("should validate but does not (%s): %s" % (label, errs[0]))


def rejects(label, d):
    if v.is_valid(d):
        fail.append("should be rejected but validates (%s)" % label)


# the documents that validated before still validate
accepts("old document", doc())
accepts("every old kind", doc({"kind": "mail"}))
accepts("old source state", doc(state="unavailable"))
accepts("unknown extra field", doc({"extra": 1}))
# 1. a new item kind
accepts("kind pr", doc({"kind": "pr"}))
rejects("kind bogus", doc({"kind": "bogus"}))
# 2. snoozedUntil: optional, integer or null
accepts("snoozedUntil int", doc({"snoozedUntil": 1764550000}))
accepts("snoozedUntil null", doc({"snoozedUntil": None}))
rejects("snoozedUntil string", doc({"snoozedUntil": "tomorrow"}))
rejects("snoozedUntil float", doc({"snoozedUntil": 1.5}))
if "snoozedUntil" in schema["properties"]["items"]["items"].get("required", []):
    fail.append("snoozedUntil must stay optional (not in required)")
# 3. counts.snoozed: optional integer >= 0
accepts("snoozed 3", doc(counts={"snoozed": 3}))
accepts("snoozed 0", doc(counts={"snoozed": 0}))
rejects("snoozed -1", doc(counts={"snoozed": -1}))
rejects("snoozed 1.5", doc(counts={"snoozed": 1.5}))
rejects("snoozed string", doc(counts={"snoozed": "3"}))
if "snoozed" in schema["properties"]["counts"].get("required", []):
    fail.append("counts.snoozed must stay optional (not in required)")
# 4. a new source state
accepts("state paused", doc(state="paused"))
rejects("state weird", doc(state="weird"))
# nothing else loosened
d = doc(); del d["items"][0]["title"]
rejects("missing item title", d)
d = doc(); del d["counts"]
rejects("missing counts", d)
rejects("wrong version", dict(doc(), v=2))
rejects("urgency bogus", doc({"urgency": "meh"}))
rejects("ageSec string", doc({"ageSec": "5"}))

for f in fail:
    print("FAIL", f)
sys.exit(1 if fail else 0)
