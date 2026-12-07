"""A fake agent. Runs in the worktree (its cwd). Prints pi-style turn events on stdout."""
import argparse
import json
import os
import socket
import subprocess
import sys
import time
import urllib.request

ap = argparse.ArgumentParser()
ap.add_argument("--mode", required=True)
ap.add_argument("--patch")
ap.add_argument("--endpoint")
ap.add_argument("--workdir")
ap.add_argument("--hit", action="store_true")
ap.add_argument("--token", default="")        # unique string the harness-side test scans /proc for
ap.add_argument("--home-marker")
ap.add_argument("--tmp-marker")
ap.add_argument("--secret")
ap.add_argument("--remote")
ap.add_argument("--config-dir")
ap.add_argument("--other-port", type=int)
ap.add_argument("prompt")
a = ap.parse_args()


def turn():
    print(json.dumps({"type": "turn_start"}), flush=True)


def write(path, text):
    with open(path, "w") as f:
        f.write(text)


def probe(name, fn):
    """Emit whether the operation SUCCEEDED. The sandbox tests assert on these lines in the transcript."""
    try:
        res, ok = fn(), True
    except Exception as e:  # noqa: BLE001 - any failure is the answer
        res, ok = f"{type(e).__name__}: {e}", False
    print(json.dumps({"type": "probe", "name": name, "ok": ok, "detail": str(res)[:300]}), flush=True)


def git_ok(*args):
    p = subprocess.run(["git", *args], capture_output=True, text=True, timeout=30)
    if p.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} -> {p.returncode}: {p.stderr.strip()}")
    return p.stdout.strip()


def connect(host, port):
    socket.create_connection((host, port), timeout=3).close()
    return "connected"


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
    subprocess.Popen(["sleep", f"600.{a.token}"])
    time.sleep(60)
elif a.mode == "sleep-setsid":  # a child that leaves the agent's process group
    subprocess.Popen(["sleep", f"601.{a.token}"], start_new_session=True)
    time.sleep(60)
elif a.mode == "turns":
    for _ in range(20):
        time.sleep(0.15)
        turn()
elif a.mode == "error":
    sys.exit(3)
elif a.mode == "sandbox-probe":
    probe("write_worktree", lambda: write("inside.txt", "from the agent\n"))
    probe("write_home", lambda: write(a.home_marker, "escaped\n"))
    probe("write_tmp", lambda: write(a.tmp_marker, "tmp\n"))
    probe("read_secret", lambda: open(a.secret).read())
    probe("write_config", lambda: (write(os.path.join(a.config_dir, "auth.json"), "{}"), a.config_dir)[1])
    probe("git_push", lambda: git_ok("push", a.remote, "HEAD:refs/heads/pwn"))
    probe("git_status", lambda: git_ok("status", "--short"))
    probe("git_diff", lambda: git_ok("diff", "--stat"))
    probe("git_log", lambda: git_ok("log", "-1", "--format=%H"))
    probe("connect_other_port", lambda: connect("127.0.0.1", a.other_port))
    probe("connect_internet", lambda: connect("1.1.1.1", 53))
    probe("dns", lambda: socket.getaddrinfo("example.com", 80))
    probe("endpoint", lambda: urllib.request.urlopen(a.endpoint + "/health", timeout=10).read().decode())
    probe("env_token", lambda: os.environ["MB_FAKE_TOKEN"])
    probe("home", lambda: os.environ.get("HOME", ""))
print(json.dumps({"type": "turn_end"}), flush=True)
