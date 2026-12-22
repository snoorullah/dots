#!/usr/bin/env python3
"""Collects findings.json from the newest passing run of each reviewer into findings-all.json."""
import json, os, re, sys, glob
B = os.path.dirname(os.path.abspath(__file__)); best = {}
for l in open(os.path.expanduser("~/.local/state/model-bench/runs.jsonl")):
    try: o = json.loads(l)
    except ValueError: continue
    if o.get("sess") != "2026-12-22-access-review" or (o.get("outcome") or {}).get("status") != "pass" or o["run_id"] < "20261222T173100Z": continue
    d = o["artifacts"]["dir"]
    role = next((re.match(r"ROLE: ([\w-]+)", json.loads(x)["message"]["content"][0]["text"])[1] for x in open(d + "/transcript.jsonl") if x.startswith('{"type":"message_end","message":{"role":"user"')), "?")
    s = open(d + "/diff.patch").read(); b = s[s.index("+++ b/findings.json"):]; b = b[b.index("\n@@"):].split("\ndiff --git")[0]
    best[role] = {"run": o["run_id"], "model": o["route_reason"].split()[-1].split("/")[0], **json.loads("\n".join(x[1:] for x in b.splitlines() if x.startswith("+")))}
json.dump(best, open(B + "/findings-all.json", "w"), indent=1)
for r in sorted(best):
    print(f"## {r} ({best[r]['model']}) {len(best[r]['findings'])}")
    if r in sys.argv[1:]:
        for f in best[r]["findings"]: print(" -", f["severity"], "|", f["where"][:34], "|", f["problem"][:240])
