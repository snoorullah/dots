#!/usr/bin/env python3
"""Authoring tool: assigns every suite task to a tier before any arm exists, and writes suite.toml.

Tiers: tune (arm design may read it), heldout (decides, look-counted), sealed (opened once per adopted arm).
Assignment is by sha256(SALT + id) rank inside each stratum, pattern T,H,T,H,S repeating, so the tier
never depends on how a task looks. Usage: make_split.py <tasks-dir> <out suite.toml>
"""
import hashlib
import sys
from pathlib import Path

SALT = "taskspec-suite-v1"
PATTERN = ["tune", "heldout", "tune", "heldout", "sealed"]
PRIVATE = [f"priv-{i:02d}" for i in range(1, 8)]  # the 7 rewritten failed specs: reserved, private, local only


def stratum(tid):
    if tid.startswith("nc-"):
        return tid.rsplit("-", 1)[0]
    if tid.startswith("priv-"):
        return "priv"
    return {"py": "code-py", "sh": "code-sh", "js": "code-js"}.get(tid.split("-")[0], "code-other")


def main(tasks_dir, out):
    ids = sorted(p.name for p in Path(tasks_dir).iterdir() if p.is_dir()) + PRIVATE
    strata = {}
    for t in ids:
        strata.setdefault(stratum(t), []).append(t)
    rows = []
    for s, members in sorted(strata.items()):
        members.sort(key=lambda t: hashlib.sha256((SALT + t).encode()).hexdigest())
        for k, t in enumerate(members):
            rows.append((t, s, PATTERN[k % len(PATTERN)]))
    lines = [f'# Suite split. Written once, before any arm. Do not edit; a change is a new suite version.',
             f'version = "v1"', f'salt = "{SALT}"', f'looks_before_demotion = 3', '']
    for t, s, tier in sorted(rows):
        sel = "true" if t.startswith("priv-") else "false"
        vis = "private" if t.startswith("priv-") else "public"
        lines += ["[[task]]", f'id = "{t}"', f'stratum = "{s}"', f'tier = "{tier}"', f'visibility = "{vis}"', f'selected = {sel}', '']
    Path(out).write_text("\n".join(lines))
    for tier in ("tune", "heldout", "sealed"):
        print(tier, sum(1 for r in rows if r[2] == tier))


main(*sys.argv[1:3])
