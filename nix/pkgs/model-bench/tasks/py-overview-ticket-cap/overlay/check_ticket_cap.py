"""Gate for py-overview-ticket-cap. Behaviour of metrics.split_by_day, then the repo's own test file: it must pass
with the change and must FAIL against the unchanged metrics.py (so the added test really pins the new rule)."""
import os
import shutil
import subprocess
import sys

PKG = "nix/pkgs/dots-overview"
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.path.insert(0, PKG)
from dots_overview import metrics  # noqa: E402

failed = 0


def eq(label, got, want):
    global failed
    if got != want:
        print(f"FAIL {label}: got {got!r}, want {want!r}")
        failed = 1


DAY = "2026-01-05"


def runs(sid, a, b, actor, ticket=None, base=1_000_000):
    """a, b in minutes from base"""
    return [dict(sid=sid, kind="run_start", actor=actor, ticket=ticket, ts=base + a * 60, day=DAY),
            dict(sid=sid, kind="run_stop", actor=actor, ticket=None, ts=base + b * 60, day=DAY)]


def day(evs, closed=None):
    return metrics.split_by_day(evs, closed or {1: None}, 1_000_000 + 10_000 * 60)[DAY]


def tk(d):
    return {t: tuple(v) for t, v in d["tickets"].items()}


# 1. under the cap nothing moves: each ticket keeps its own rounded minutes
d = day(runs(1, 0, 30, "agent", "A") + runs(1, 30, 50, "agent", "B"))
eq("uncapped tickets", tk(d), {"A": (0, 30), "B": (0, 20)})
eq("uncapped agentOnly", (d["agentOnly"], d["agentRaw"]), (50, 50))

# 2. exactly at the cap is not capped
d = day(runs(1, 0, 100, "agent", "A") + runs(1, 100, 120, "agent", "B"))
eq("at the cap", tk(d), {"A": (0, 100), "B": (0, 20)})

# 3. one minute over the cap: the shares are re-cut and add up to 120
d = day(runs(1, 0, 100, "agent", "A") + runs(1, 100, 121, "agent", "B"))
eq("one over: day", (d["agentOnly"], d["agentRaw"]), (120, 121))
eq("one over: tickets", tk(d), {"A": (0, 99), "B": (0, 21)})

# 4. clean proportions
d = day(runs(1, 0, 180, "agent", "A") + runs(1, 180, 240, "agent", "B"))
eq("3:1", tk(d), {"A": (0, 90), "B": (0, 30)})

# 5. largest remainder, ties broken by ticket name ascending
evs = []
for i, k in enumerate("GFEDCBA"):          # insertion order is not name order
    evs += runs(1, i * 100, i * 100 + 100, "agent", k)
d = day(evs)
eq("seven equal tickets", tk(d), {"A": (0, 18), **{k: (0, 17) for k in "BCDEFG"}})
eq("seven equal sum", sum(v[1] for v in tk(d).values()), 120)

d = day(runs(1, 0, 100, "agent", "A") + runs(1, 100, 140, "agent", "B") + runs(1, 140, 180, "agent", "C"))
eq("100/40/40", tk(d), {"A": (0, 67), "B": (0, 27), "C": (0, 26)})

evs = runs(1, 0, 130, "agent", "A") + runs(1, 130, 190, "agent", "B") + runs(1, 190, 197, "agent", "C")
d = day(evs)
eq("130/60/7 sum", sum(v[1] for v in tk(d).values()), 120)
eq("130/60/7", tk(d), {"A": (0, 79), "B": (0, 37), "C": (0, 4)})

# 6. human time still comes off first, and a human-only ticket keeps its human minutes
evs = (runs(1, 0, 60, "human", "H") + runs(1, 0, 150, "agent", "A") + runs(1, 150, 270, "agent", "B"))
d = day(evs)
eq("human share: day", (d["human"], d["agentRaw"], d["agentOnly"]), (60, 210, 120))
eq("human share: tickets", tk(d), {"H": (60, 0), "A": (0, 51), "B": (0, 69)})

# 7. agent time with no ticket takes no share: the tickets still add up to the capped figure
d = day(runs(1, 0, 100, "agent", "A") + runs(1, 100, 200, "agent", None))
eq("ticketless: day", (d["agentRaw"], d["agentOnly"]), (200, 120))
eq("ticketless: tickets", tk(d), {"A": (0, 120)})

# 8. a ticket whose scaled share is 0 and has no human time is dropped; one with human time stays
evs = runs(1, 0, 1000, "agent", "A") + runs(1, 1000, 1001, "agent", "B") + runs(1, 0, 5, "human", "B")
d = day(evs)
eq("tiny share keeps its human minutes", tk(d)["B"][0], 5)
eq("tiny share sum", sum(v[1] for v in tk(d).values()), d["agentOnly"])

# 9. apportion's contract is not part of the interface: only split_by_day is asserted

# 10. the repo's tests
r = subprocess.run([sys.executable, "tests/test_metrics_split.py"], cwd=PKG, capture_output=True, text=True)
if r.returncode != 0:
    print("FAIL tests/test_metrics_split.py does not pass:\n" + r.stderr[-1500:])
    failed = 1


def n_tests(text):
    return text.count("    def test_")


base_t = subprocess.run(["git", "show", f"HEAD:{PKG}/tests/test_metrics_split.py"], capture_output=True, text=True).stdout
now_t = open(f"{PKG}/tests/test_metrics_split.py").read()
if n_tests(now_t) <= n_tests(base_t):
    print("FAIL tests/test_metrics_split.py gained no test")
    failed = 1

# 11. mutation: the same test file against the ORIGINAL metrics.py must fail
base_m = subprocess.run(["git", "show", f"HEAD:{PKG}/dots_overview/metrics.py"], capture_output=True, text=True).stdout
mut = ".gate-mutant"
shutil.rmtree(mut, ignore_errors=True)
shutil.copytree(PKG, mut, ignore=shutil.ignore_patterns("__pycache__"))
with open(f"{mut}/dots_overview/metrics.py", "w") as fh:
    fh.write(base_m)
r = subprocess.run([sys.executable, "tests/test_metrics_split.py"], cwd=mut, capture_output=True, text=True)
shutil.rmtree(mut, ignore_errors=True)
if r.returncode == 0:
    print("FAIL tests/test_metrics_split.py still passes against the original metrics.py: the new test pins nothing")
    failed = 1
sys.exit(failed)
