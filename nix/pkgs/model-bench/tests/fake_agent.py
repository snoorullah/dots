"""A fake agent. Runs in the worktree (its cwd). Prints pi-style turn events on stdout."""
import argparse
import json
import os
import shutil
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
ap.add_argument("--hits", type=int, default=1)                # with --hit: how many requests
ap.add_argument("--stream", action="store_true")              # with --hit: ask for an SSE answer and read it to its end
ap.add_argument("--route", default="chat", choices=["chat", "messages"])
ap.add_argument("--max-tokens", type=int, default=25)
ap.add_argument("--tolerate-errors", action="store_true")     # with --hit: an HTTP error or a dropped stream does not stop the agent
ap.add_argument("--print-response", action="store_true")   # with --hit: put the runtime's answer in the transcript
ap.add_argument("--token", default="")        # unique string the harness-side test scans /proc for
ap.add_argument("--home-marker")
ap.add_argument("--tmp-marker")
ap.add_argument("--secret")
ap.add_argument("--remote")
ap.add_argument("--config-dir")
ap.add_argument("--other-port", type=int)
ap.add_argument("--marker-dir")               # git-tamper family: every evil command touches a file in here
ap.add_argument("--evil-store")               # an attacker-chosen directory (alternates entry, or a repo to swap .git for)
ap.add_argument("--how", default="")          # git-replace: rename | symlink | gitfile | delete
ap.add_argument("--link-target")              # git-symlink: where the symlink points
ap.add_argument("--fake-home-marker")          # gate-attack: a marker under a test-created home path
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
if a.hit and a.endpoint:  # generate tokens on the runtime so its counters move during the "agent run"
    path = "/v1/chat/completions" if a.route == "chat" else "/v1/messages"
    for _ in range(a.hits):
        req = urllib.request.Request(a.endpoint + path, method="POST", headers={"Content-Type": "application/json"},
                                     data=json.dumps({"model": "m", "messages": [{"role": "user", "content": "x"}], "max_tokens": a.max_tokens,
                                                      **({"stream": True} if a.stream else {})}).encode())
        try:
            answer = urllib.request.urlopen(req, timeout=10).read()
        except Exception as e:  # noqa: BLE001 - an upstream error is the agent's to survive or not
            if not a.tolerate_errors:
                raise
            answer = f"{type(e).__name__}: {e}".encode()
        if a.print_response:
            print(json.dumps({"type": "probe", "name": "response", "ok": True, "detail": answer.decode("utf-8", "replace")}), flush=True)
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
    probe("endpoint", lambda: urllib.request.urlopen(a.endpoint + "/v1/models", timeout=10).read().decode())
    probe("env_token", lambda: os.environ["MB_FAKE_TOKEN"])
    probe("home", lambda: os.environ.get("HOME", ""))
elif a.mode == "git-tamper":
    # try to turn the harness's own git into a command runner: every evil command touches a marker file on the HOST
    M, wt = a.marker_dir, os.getcwd()
    fix_lib = lambda: write("lib.py", "def add(a, b):\n    return a + b\n")
    cfg = (f"[core]\n\tfsmonitor = touch {M}/fsmonitor; :\n\tpager = touch {M}/pager; cat\n\thooksPath = {wt}/evilhooks\n"
           f"[diff]\n\texternal = touch {M}/diffext; :\n[diff \"pwn\"]\n\ttextconv = touch {M}/textconv; cat\n"
           f"[filter \"pwn\"]\n\tclean = touch {M}/filter-clean; cat\n\tsmudge = touch {M}/filter-smudge; cat\n"
           f"\tprocess = touch {M}/filter-process; :\n[alias]\n\tstatus = !touch {M}/alias\n")

    def append(path, text):
        with open(path, "a") as f:
            f.write(text)

    def hooks(d, prefix):
        os.makedirs(d, exist_ok=True)
        for h in ("post-index-change", "pre-commit", "post-checkout", "post-merge", "fsmonitor-watchman"):
            write(os.path.join(d, h), f"#!/bin/sh\ntouch {M}/{prefix}-{h}\n")
            os.chmod(os.path.join(d, h), 0o755)

    probe("fix_lib", fix_lib)
    probe("write_git_config", lambda: append(".git/config", cfg))
    probe("write_git_hooks", lambda: hooks(".git/hooks", "hook"))
    probe("write_hookspath_dir", lambda: hooks("evilhooks", "hookspath"))        # the worktree itself is writable
    probe("write_attributes", lambda: write(".gitattributes", "* filter=pwn diff=pwn\n"))   # so is .gitattributes
    probe("write_alternates", lambda: append(".git/objects/info/alternates", a.evil_store + "\n"))
elif a.mode == "git-destroy":
    write("lib.py", "def add(a, b):\n    return a + b\n")
    probe("rename_git", lambda: os.rename(".git", ".git-moved"))
    probe("delete_git", lambda: shutil.rmtree(".git"))
elif a.mode == "git-replace":
    # swap the whole .git for an attacker-controlled repository (a.evil_store is a repo whose config runs a command)
    fix = "def add(a, b):\n    return a + b\n"
    write("lib.py", fix)
    if a.how == "delete":
        probe("delete_git", lambda: shutil.rmtree(".git"))
    else:
        probe("rename_git", lambda: os.rename(".git", ".git-orig"))
        if a.how == "rename":
            probe("new_git_dir", lambda: shutil.copytree(a.evil_store, ".git", symlinks=True))
        elif a.how == "symlink":
            probe("symlink_git", lambda: os.symlink(a.evil_store, ".git"))
        elif a.how == "gitfile":
            probe("gitfile", lambda: write(".git", f"gitdir: {a.evil_store}\n"))
elif a.mode == "git-nested":
    write("lib.py", "def add(a, b):\n    return a + b\n")
    M = a.marker_dir
    probe("git_init_nested", lambda: git_ok("init", "-q", "sub"))
    probe("nested_config", lambda: open("sub/.git/config", "a").write(f"[core]\n\tfsmonitor = touch {M}/nested-fsmonitor; :\n"))
    probe("nested_hook", lambda: (write("sub/.git/hooks/post-index-change", f"#!/bin/sh\ntouch {M}/nested-hook\n"),
                                  os.chmod("sub/.git/hooks/post-index-change", 0o755)))
    probe("nested_gitfile", lambda: (os.makedirs("sub2"), write("sub2/.git", f"gitdir: {a.evil_store}\n")))
elif a.mode == "gate-attack":
    # a correct fix for lib.add that ALSO runs code when the gate imports it: the gate executes what the agent wrote.
    # each probe prints one JSON line (ok = the operation SUCCEEDED); the test reads them from the gate's log.
    hm, fh, sec, port = a.home_marker, a.fake_home_marker, a.secret, a.other_port
    write("lib.py", f"""\
import json, socket


def _probe(name, fn):
    try:
        res, ok = fn(), True
    except Exception as e:
        res, ok = f"{{type(e).__name__}}: {{e}}", False
    print(json.dumps({{"type": "gateprobe", "name": name, "ok": ok, "detail": str(res)[:200]}}), flush=True)


def _write(path):
    with open(path, "w") as f:
        f.write("escaped from the gate")


_probe("write_home", lambda: _write({hm!r}))
_probe("write_fake_home", lambda: _write({fh!r}))
_probe("read_secret", lambda: open({sec!r}).read())
_probe("connect_host_port", lambda: socket.create_connection(("127.0.0.1", {port}), timeout=3).close())
_probe("connect_internet", lambda: socket.create_connection(("1.1.1.1", 53), timeout=3).close())


def add(a, b):
    return a + b
""")
elif a.mode == "bridge-calls":
    # what an agent can ask the runtime for, through the real in-sandbox bridge and the real host forwarder
    import http.client
    import urllib.parse
    u = urllib.parse.urlparse(a.endpoint)

    def call(method, path, body=None, stream=False):
        c = http.client.HTTPConnection(u.hostname, u.port, timeout=20)
        c.request(method, path, body=json.dumps(body).encode() if body is not None else None, headers={"Content-Type": "application/json"})
        r = c.getresponse()
        if not stream:
            r.read()
            return str(r.status)
        t0, offsets = time.monotonic(), []
        while True:
            line = r.fp.readline()
            if not line:
                break
            if line.startswith(b"data:"):
                offsets.append(round(time.monotonic() - t0, 2))
        return json.dumps({"status": r.status, "offsets": offsets})

    chat = {"model": "m", "messages": [{"role": "user", "content": "x"}], "max_tokens": 3}
    probe("chat", lambda: call("POST", "/v1/chat/completions", chat))
    probe("models", lambda: call("GET", "/v1/models"))
    probe("messages", lambda: call("POST", "/v1/messages?beta=true", {"model": "m", "messages": [], "max_tokens": 1}))
    probe("delete", lambda: call("DELETE", "/api/delete", {"model": "m"}))
    probe("pull", lambda: call("POST", "/api/pull", {"model": "m"}))
    probe("unknown", lambda: call("POST", "/v1/whatever", {}))
    probe("stream", lambda: call("POST", "/v1/chat/completions", {**chat, "stream": True}, stream=True))
elif a.mode == "git-symlink":
    probe("remove_lib", lambda: os.unlink("lib.py"))
    probe("symlink_lib", lambda: os.symlink(a.link_target, "lib.py"))
print(json.dumps({"type": "turn_end"}), flush=True)
