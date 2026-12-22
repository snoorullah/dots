#!/usr/bin/env python3
"""Checks data-register-v2.md and requirements-v2.md by reading their tables. Names only, not meaning. Read-only."""
import re, sys, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reg = open(D + "/data-register-v2.md").read(); req = open(D + "/requirements-v2.md").read()
bad, done = [], []
def check(name, errs, n):
    errs = list(errs); done.append((name, n, len(errs))); bad.extend(f"{name}: {e}" for e in errs)
def section(title, text=reg):
    m = re.search(r"^#+ " + re.escape(title) + r".*?$(.*?)(?=^#{1,3} |\Z)", text, re.S | re.M)
    if not m: sys.exit(f"section {title!r} not found")
    return m[1]
def tables(text):
    out, cur = [], []
    for l in text.splitlines() + [""]:
        if l.startswith("|"): cur.append([c.strip() for c in l.strip().strip("|").split("|")])
        elif cur:
            assert all(len(r) == len(cur[0]) for r in cur), f"uneven table: {[r for r in cur if len(r) != len(cur[0])][:2]}"
            out.append([dict(zip(cur[0], r)) for r in cur[2:]]); cur = []
    return out
tick = lambda s: re.findall(r"`([^`]+)`", s)
KINDS = {f"E{i}" for i in range(10)} | {"R"}

# --- the model of the register
groups = {r["Group"]: set(tick(r["Fields"])) for r in tables(section("1.2 "))[0]}
types = {tick(r["Type"])[0]: r for r in tables(section("2.1 "))[0]}
f_rows, closed = tables(section("2.2 "))[:2]
own = {tick(r["Type"])[0]: r for r in f_rows}
gr = {t: [g.strip() for g in r["Groups"].split(",") if g.strip()] for t, r in own.items()}
fields = {t: groups["common"] | set(tick(r["Own fields"])) | set().union(*[groups[g] for g in gr[t]]) for t, r in own.items()}
rules = {tick(r["Type"])[0]: r for r in tables(section("3.6 "))[0]}
attrs = {tick(r["Attribute"])[0]: r for r in tables(section("4. "))[0]}
rows = tables(section("5. "))[0]
first = {t for t, r in types.items() if r["First version"] == "yes"}

# 1 completeness of each type
check("38 types, same set in 2.1, 2.2 and 3.6", [f"{set(types) ^ set(x)}" for x in (own, rules) if set(types) != set(x)] + ([] if len(types) == 38 else [len(types)]), 38)
check("exactly 21 first-version types", [] if len(first) == 21 else [len(first)], len(first))
D4 = set("raw_capture source_check alert change_event agent_action evidence entitlement account application ticket task open_item claim verdict derived_fact run agent_grant decision system_rule source_profile coverage".split())
check("the 21 are the ones in decision D4", first ^ D4, 21)
check("every type has authority, chain key, fields, 4 rule cells", [f"{t}: empty {c}" for t in types for c, v in list(types[t].items()) + list(rules[t].items()) + [("Own fields", own[t]["Own fields"])] if not v], 38)
check("chain-key fields exist on the type", [f"{t}.{x}" for t, r in types.items() for x in tick(r["Chain key built from"]) if x not in fields[t]], 38)
kindgroup = {"event": "event", "state": "state", "rule": "rule", "derived": "derived"}
check("kind matches field group", [t for t, r in types.items() if r["Kind"] in kindgroup and kindgroup[r["Kind"]] not in gr[t]], 38)

# 2 per-type rules read stored fields
e, n = [], 0
allf = lambda tok: (tok.split(".")[0] in fields and tok.split(".")[1] in fields[tok.split(".")[0]]) or (tok.split(".")[0] in groups and tok.split(".")[1] in groups[tok.split(".")[0]])
for t, r in rules.items():
    for col in ("Truth ends by", "Goes unchecked by", "Doubt by", "Retention and its start time"):
        for x in tick(r[col]):
            m = re.fullmatch(r"(E\d|R)(?:\((.*)\))?", x); n += 1
            if not m:
                if x not in fields[t]: e.append(f"{t}: unknown {x}")
                continue
            k, a = m.groups()
            if k == "E6" and a not in fields[t]: e.append(f"{t}: E6 field {a} not stored")
            if k == "E3" and not allf(a): e.append(f"{t}: E3 reads {a}")
            if k == "E5" and t not in ("derived_fact", "verdict", "agent_grant"): e.append(f"{t}: E5 without required depends_on")
            if k == "E1" and not {"read_started_at", "inputs_from"} & fields[t]: e.append(f"{t}: E1 without a read time")
            if k in ("E8", "E9") and "source_check_id" not in fields[t]: e.append(f"{t}: {k}")
            if k == "E8" and types[t]["Kind"] != "state": e.append(f"{t}: E8 on a non-state")
    ret = r["Retention and its start time"]
    if "R(" in ret and not re.search(r"from (event time|stopped time|`recorded_at`)", ret): e.append(f"{t}: retention has no start time")
    if "from event time" in ret and not "occurred_at" in fields[t]: e.append(f"{t}: event time without occurred_at")
    if "R(" not in ret and "never deleted" not in ret: e.append(f"{t}: no retention")
check("every rule in 3.6 is known and reads fields the type stores", e, n)
defined = {tick(r["Kind"])[0].split()[0] for r in tables(section("3.2 "))[0]}
check("rule kinds are defined once, set is closed", defined ^ KINDS, len(KINDS))

# 3 every dotted name anywhere
SKIP = {"decisions.md", "requirements-v2.md", "data-register.md"}
log = {"removal_log." + x for x in re.findall(r"`removal_log\.(\w+)`", section("1.7 "))}
toks = [x for x in tick(reg) if re.fullmatch(r"[a-z_]+\.[a-z_]+", x) and x not in SKIP]
check("every dotted field name in the whole file is stored", {x for x in toks if not allf(x) and x not in log}, len(toks))

# 4 invalidation rows
e = []
cats = set(re.split(r",\s*", next(r for r in closed if "alert.category" in r["Field"])["Values"])); used = set()
for r in rows:
    i = r["Row"]; tg = [x for x in tick(r["Target"]) if x in types]
    if not tg and "readings" not in r["Target"] and "mirror" not in r["Target"]: e.append(f"{i}: no target type")
    if r["First version"] == "yes":
        e += [f"{i}: first-version row uses later type {t}" for x in tick(" ".join(r.values())) for t in [x.split(".")[0]] if t in types and t not in first]
    for t in tg:
        if r["Time test"] == "T1" and "read_started_at" not in fields[t]: e.append(f"{i}: T1 on {t}, which has no read time")
        if r["Time test"] == "TW" and "window_from" not in fields[t]: e.append(f"{i}: TW on {t}")
        if r["Time test"] == "TD" and "inputs_from" not in fields[t]: e.append(f"{i}: TD on {t}")
        if "E7" not in rules[t]["Doubt by"]: e.append(f"{i}: target {t} does not list E7")
    if r["Time test"] not in ("T0", "T1", "TW", "TD"): e.append(f"{i}: time test {r['Time test']}")
    for c in re.findall(r"`alert\.category` = ([a-z_ ]+)", r["Incoming record"]): used |= {x.strip() for x in c.split(" or ")}
    for a in re.findall(r"`(?:evidence|derived_fact)\.attribute` = ([a-z_ ]+)", r["Target"]): e += [f"{i}: attribute {x}" for x in a.split(" or ") if x.strip() not in attrs]
check("invalidation rows: targets, time tests, phases, attributes", e, len(rows))
check("every alert category has a row, and every row category is in the list", cats ^ used, len(cats))

# 5 attributes
e = []
for a, r in attrs.items():
    s = tick(r["Stored in"])[0]
    if not allf(s): e.append(f"{a}: {s}")
    if r["First version"] == "yes" and s.split(".")[0] not in first: e.append(f"{a}: first-version attribute on a later type")
    if not r["Authority"] or not r["Age limit"]: e.append(f"{a}: empty cell")
check("attributes: stored, with authority and age limit", e, len(attrs))
e1 = {t for t, r in rules.items() if "E1" in r["Goes unchecked by"]}
check("every type that ages has an attribute with a limit", e1 - {tick(r["Stored in"])[0].split(".")[0] for r in attrs.values() if "assumption" in r["Age limit"]}, len(e1))

# 6 gate
gate = tables(section("9.2 "))[0]
check("gate checks numbered, each with an effect", [r for r in gate if not all(r.values())] + ([] if [r["#"] for r in gate] == [f"G{i}" for i in range(1, len(gate) + 1)] else ["numbering"]), len(gate))

# 7 numbers: durations and percentages outside examples and measured volumes
body = re.sub(r"## 10\. .*?(?=^## 12\. )", "", reg, flags=re.S | re.M)
num = r"\b\d+ (?:min|h|d|mo|s|percent|days?|hours?)\b"
e = [l[:90] for l in body.splitlines() + req.splitlines() if re.search(num, re.sub(r"`?R?\(?\d+ (?:mo|d)\)?` assumption", "", l)) and "assumption" not in l and "->" not in l]
check("durations marked assumption (rules and obligations, not examples)", e, len(re.findall(num, body)))

# 8 requirements
rq = [r for t in tables(req) for r in t]
idx = [r["Id"] for r in rq]
check("requirement ids unique", {i for i in idx if idx.count(i) > 1}, len(idx))
ck = "check: input -> result"
check("every requirement has one obligation, a check with a yes/no, a version", [r["Id"] for r in rq if "MUST" not in r["Obligation"] or "->" not in r[ck] or not re.search(r"\*\*(yes|no)\*\*", r[ck]) or r["Version"] not in ("first", "later")], len(rq))
known = set(re.findall(r"^\| (N?FR-\d+a?) ", open(D + "/problem-formulation.md").read(), re.M))
check("no old requirement was lost", known - set(idx), len(known))
dec = re.findall(r"^\| (D\d+) \|", open(D + "/decisions.md").read(), re.M)
check("every owner decision is used in the register or requirements", [d for d in dec if not re.search(rf"\b{d}\b", reg)], len(dec))
check("no ticket numbers in the new files", re.findall(r"\b(?:HD ?\d+|TASK-\d+|#\d{2,})", reg + req), 2)

for name, n, k in done: print(f"{'FAIL' if k else 'ok  '} {name} ({n} looked at{f', {k} wrong' if k else ''})")
for b in bad: print("  -", b)
print(f"\n{len(done) - sum(1 for d in done if d[2])}/{len(done)} checks pass")
sys.exit(bool(bad))
