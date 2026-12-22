#!/usr/bin/env python3
"""Builds one small git branch per reviewer: only the sections its job needs, so the whole pack fits a 32k context."""
import os, re, subprocess, sys
B = os.path.dirname(os.path.abspath(__file__)); R = B + "/repo"
git = lambda *a: subprocess.run(["git", "-C", R, *a], check=True, capture_output=True, text=True).stdout
src = {f: git("show", f"main:{f}") for f in git("ls-tree", "-r", "--name-only", "main").split()}
def sections(text):
    out, cur = {}, None
    for l in text.splitlines():
        m = re.match(r"#{2,3} (\d+(?:\.\d+)?)[. ]", l)
        if m: cur = m[1]; out[cur] = []
        if cur: out[cur].append(l)
    return {k: "\n".join(v) for k, v in out.items()}
S = sections(src["REGISTER.md"])
def pick(ids):
    return "\n\n".join(S[k] for k in S if any(k == i or (i.endswith(".") and k.startswith(i)) or (k == i.rstrip(".")) for i in ids))
def research(t, n=7000):
    s = src[f"research/{t}.md"]; s = s[s.index("## Rules that were broken"):]
    return s[:n].rsplit("\n", 1)[0] if len(s) > n else s
PACKS = {  # reviewer: register sections, requirements?, research topics
 "expiry-breaker": (["1.1", "1.3", "3.1", "3.2", "3.3", "6.1"], 0, ["time-and-expiry"]),
 "invalidation-breaker": (["1.3", "1.4", "3.2", "5", "6.1"], 0, ["invalidation"]),
 "simulator-one": (["1.3", "3.2", "3.3", "5", "9.1", "9.2"], 0, []),
 "simulator-two": (["1.3", "3.2", "3.3", "5", "9.1", "9.2"], 0, []),
 "consistency-auditor": (["1.2", "1.5", "3.2", "3.3", "6.3", "8.3"], 1, []),
 "field-auditor-expiry": (["1.2", "1.3", "2.2", "3.2", "3.4"], 0, []),
 "field-auditor-gate": (["1.2", "2.2", "5", "6.3", "8.3"], 0, []),
 "type-critic": (["1.1", "2.1", "2.3"], 0, []),
 "attacker": (["1.5", "1.6", "6.3", "8.1", "8.2", "8.3"], 0, ["restricted-and-models"]),
 "identity-critic": (["1.2", "1.4", "2.1"], 0, ["entity-identity"]),
 "retention-critic": (["1.5", "3.1", "3.2", "3.4"], 0, ["retention-deletion"]),
 "events-reconciler": (["1.3", "2.2", "3.2", "7"], 0, ["event-records", "drift-sources"]),
 "claims-reconciler": (["2.2", "4", "6.2", "8.3"], 0, ["claims-evidence", "work-records"]),
 "operator-advocate": (["3.3", "3.4", "5", "7"], 0, []),
}
if __name__ == "__main__":
    for role, (ids, req, topics) in PACKS.items():
        miss = [i for i in ids if i not in S]
        assert not miss, (role, miss, list(S))
        files = {"REGISTER.md": "# Extract of the register\n\n" + pick(ids), "check.py": src["check.py"]}
        files["REQUIREMENTS.md"] = src["REQUIREMENTS.md"] if req else "Not needed for this job.\n"
        for t in topics: files[f"BACKGROUND-{t}.md"] = f"# Rules on {t} that public research already broke\n\n" + research(t, 9000 // len(topics))
        size = sum(len(v) for k, v in files.items() if k != "check.py")
        git("checkout", "-q", "-B", role, "main"); git("rm", "-rqf", "--ignore-unmatch", ".")
        for k, v in files.items(): open(f"{R}/{k}", "w").write(v)
        git("add", "-A"); git("commit", "-qm", f"Pack for {role}")
        print(f"{role:22} {size:6} characters, about {size // 3.6 / 1000:.1f}k tokens")
    git("checkout", "-q", "main")
