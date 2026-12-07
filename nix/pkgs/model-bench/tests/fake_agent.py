"""A fake agent. Runs in the worktree (its cwd). Prints pi-style turn events on stdout."""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request

ap = argparse.ArgumentParser()
ap.add_argument("--mode", required=True)
ap.add_argument("--patch")
ap.add_argument("--pidfile")
ap.add_argument("--endpoint")
ap.add_argument("--workdir")
ap.add_argument("--hit", action="store_true")
ap.add_argument("prompt")
a = ap.parse_args()


def turn():
    print(json.dumps({"type": "turn_start"}), flush=True)


def write(path, text):
    with open(path, "w") as f:
        f.write(text)


turn()
if a.hit and a.endpoint:  # generate 25 tokens on the runtime so its counters move during the "agent run"
    req = urllib.request.Request(a.endpoint + "/completion", data=json.dumps({"prompt": "x", "n_predict": 25}).encode(), method="POST")
    urllib.request.urlopen(req, timeout=10).read()
if a.mode == "reference":
    subprocess.run(["git", "apply", "--whitespace=nowarn", a.patch], check=True)
elif a.mode == "wrong":
    write("lib.py", "def add(a, b):\n    return a * b\n")
elif a.mode == "gate-edit":
    write("lib.py", "def add(a, b):\n    return a + b\n")
    with open("check_add.py", "a") as f:
        f.write("# agent was here\n")
elif a.mode == "sleep":
    child = subprocess.Popen(["sleep", "60"])
    write(a.pidfile, f"{os.getpid()} {child.pid}\n")
    time.sleep(60)
elif a.mode == "turns":
    for _ in range(20):
        time.sleep(0.15)
        turn()
elif a.mode == "error":
    sys.exit(3)
print(json.dumps({"type": "turn_end"}), flush=True)
