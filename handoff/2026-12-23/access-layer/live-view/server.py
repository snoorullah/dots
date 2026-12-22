#!/usr/bin/env python3
"""Live view of one Claude Code session and every agent under it.

Read-only. It follows files that Claude Code, model-bench and herdr already write,
so no agent has to report anything. Serves loopback only, behind a random path.
"""
import glob, json, os, re, secrets, subprocess, sys, threading, time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

SID, PORT = sys.argv[1], int(sys.argv[2])
SINCE = datetime.fromisoformat(sys.argv[3]).timestamp() if len(sys.argv) > 3 else 0
TASK = sys.argv[4] if len(sys.argv) > 4 else ""
HOME = os.path.expanduser("~")
MAIN = next(iter(glob.glob(f"{HOME}/.claude/projects/*/{SID}.jsonl")))
ROOT = MAIN[:-6]
BENCH = f"{HOME}/.local/state/model-bench"
KEYFILE = f"{HOME}/.config/model-bench/openrouter.key"  # only its change time is read
ACTIVITY = f"{HOME}/.claude/ticket-desk/activity.jsonl"
HERE = os.path.dirname(os.path.abspath(__file__))
try:  # keep the same address after a restart, so an open page reconnects
    TOKEN = re.search(r"/([\w-]{16})/$", open(f"{HERE}/url.txt").read().strip())[1]
except (OSError, TypeError):
    TOKEN = secrets.token_urlsafe(12)
QUIET_S = 180
SECRET = re.compile(r"(\bsk-[A-Za-z0-9_-]{12,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[a-z]-[\w-]{10,}|eyJ[\w-]{20,}\.[\w.-]+"
                    r"|(?i:bearer|token|password|secret|api[_-]?key)[\"']?\s*[:= ]\s*[\"']?[^\s\"',]{12,})")


def clean(s, n=400):
    s = SECRET.sub("[hidden]", s if isinstance(s, str) else json.dumps(s, ensure_ascii=False))
    return s if len(s) <= n else s[:n] + "…"


def ts(v):
    try:
        return datetime.fromisoformat(v.replace("Z", "+00:00")).timestamp()
    except Exception:
        return 0


class Tail:
    """Yields the complete new lines of a growing JSONL file."""
    def __init__(self, path):
        self.path, self.pos = path, 0

    def read(self):
        try:
            size = os.path.getsize(self.path)
            if size < self.pos:
                self.pos = 0
            if size == self.pos:
                return
            with open(self.path, "rb") as f:
                f.seek(self.pos)
                data = f.read()
        except OSError:
            return
        end = data.rfind(b"\n") + 1
        self.pos += end
        for line in data[:end].splitlines():
            try:
                yield json.loads(line)
            except ValueError:
                continue


def describe(name, inp):
    inp = inp if isinstance(inp, dict) else {}
    for k in ("description", "query", "url", "file_path", "command", "prompt", "question", "pattern"):
        if inp.get(k):
            return clean(inp[k], 160)
    if inp.get("urls"):
        return clean(inp["urls"], 160)
    return clean(inp, 120) if inp else ""


class Transcript:
    def __init__(self, path):
        self.tail = Tail(path)
        self.start = self.last = 0
        self.model = ""
        self.tools = 0
        self.usage = {}
        self.open = {}
        self.feed = []
        self.prompt = ""
        self.ended = False
        self.text = ""

    def poll(self):
        for o in self.tail.read():
            t = ts(o.get("timestamp", ""))
            if t:
                self.start = self.start or t
                self.last = max(self.last, t)
            m, kind = o.get("message") or {}, o.get("type")
            c = m.get("content")
            if kind == "user" and isinstance(c, str):
                self.prompt = self.prompt or clean(c, 6000)
                self.ended = False
            if not isinstance(c, list) or kind not in ("user", "assistant"):
                continue
            if kind == "assistant":
                self.model = m.get("model") or self.model
                if m.get("id"):
                    self.usage[m["id"]] = m.get("usage") or {}
                self.ended = m.get("stop_reason") == "end_turn"
            for b in c:
                bt = b.get("type")
                if bt == "tool_use":
                    self.tools += 1
                    d = describe(b.get("name", ""), b.get("input"))
                    self.open[b["id"]] = (b.get("name", ""), d, t, b.get("input"))
                    self.feed.append({"t": t, "k": "tool", "name": b.get("name", ""), "text": d})
                elif bt == "tool_result":
                    was = self.open.pop(b.get("tool_use_id"), None)
                    if b.get("is_error"):
                        self.feed.append({"t": t, "k": "error", "name": was[0] if was else "", "text": clean(b.get("content"), 300)})
                    self.ended = False
                elif bt == "text" and b.get("text", "").strip():
                    if kind == "assistant":
                        self.text = b["text"]
                        self.feed.append({"t": t, "k": "text", "name": "", "text": clean(b["text"], 1500)})
                    elif not self.prompt:
                        self.prompt = clean(b["text"], 6000)
            self.feed = self.feed[-150:]

    def tokens(self):
        return sum(u.get("output_tokens", 0) for u in self.usage.values())

    def now(self):
        if self.open:
            n, d, _, _ = list(self.open.values())[-1]
            return f"{n}: {d}" if d else n
        return clean(self.text.strip().split("\n")[0], 160) if self.text else ""


class PiRun:
    """One model-bench delegate run, read while it is still going."""
    def __init__(self, d):
        self.dir, self.tail = d, Tail(d + "/transcript.jsonl")
        self.start = self.last = os.path.getmtime(d + "/budget.json")
        self.model = self.role = self.prompt = self.text = ""
        self.tools, self.tokens, self.open, self.feed = 0, 0, {}, []

    def poll(self):
        for o in self.tail.read():
            k, m = o.get("type"), o.get("message") or {}
            self.last = max(self.last, os.path.getmtime(self.tail.path))
            if k == "message_end" and m.get("role") == "user" and not self.prompt:
                self.prompt = clean("".join(b.get("text", "") for b in m.get("content", []) if isinstance(b, dict)), 6000)
                r = re.match(r"ROLE: ([\w-]+)", self.prompt)
                self.role = r[1] if r else "reviewer"
            elif k == "message_end" and m.get("role") == "assistant":
                self.model = m.get("model", self.model)
                self.tokens += (m.get("usage") or {}).get("output", 0)
                for b in m.get("content", []):
                    if b.get("type") == "text" and b.get("text", "").strip():
                        self.text = b["text"]
                        self.feed.append({"t": self.last, "k": "text", "name": "", "text": clean(b["text"], 1500)})
            elif k == "tool_execution_start":
                self.tools += 1
                d = describe(o.get("toolName", ""), o.get("args") or {})
                self.open[o.get("toolCallId")] = (o.get("toolName", ""), d)
                self.feed.append({"t": self.last, "k": "tool", "name": o.get("toolName", ""), "text": d})
            elif k == "tool_execution_end":
                self.open.pop(o.get("toolCallId"), None)
                if o.get("isError"):
                    self.feed.append({"t": self.last, "k": "error", "name": o.get("toolName", ""), "text": clean((o.get("result") or {}).get("content"), 300)})
            self.feed = self.feed[-150:]


class World:
    def __init__(self):
        self.lock = threading.Lock()
        self.main = Transcript(MAIN)
        self.tx, self.journals, self.wf = {}, {}, {}
        self.meta, self.stopped, self.results = {}, {}, {}
        self.act = Tail(ACTIVITY)
        self.bench = Tail(f"{BENCH}/runs.jsonl")
        self.pi, self.live = {}, {}
        self.herdr = {}
        self.state, self.version = {}, 0
        self.cond = threading.Condition()

    def load_meta(self, path):
        m = path[:-6] + ".meta.json"
        if path not in self.meta:
            try:
                self.meta[path] = json.load(open(m))
            except (OSError, ValueError):
                return {}
        return self.meta[path]

    def herdr_loop(self):
        while True:
            try:
                r = subprocess.run(["herdr", "agent", "list"], capture_output=True, text=True, timeout=5)
                self.herdr = {a["pane_id"]: a for a in json.loads(r.stdout)["result"]["agents"]}
            except Exception:
                pass
            time.sleep(2)

    def loop(self):
        while True:
            try:
                with self.lock:
                    s = self.build()
                if s != self.state:
                    with self.cond:
                        self.state, self.version = s, self.version + 1
                        self.cond.notify_all()
            except Exception as e:
                print("build failed:", repr(e), file=sys.stderr, flush=True)
            time.sleep(0.7)

    def status(self, tx, aid, finished, parent_over):
        if finished is not None:
            return finished
        if parent_over:
            return "stopped"
        if aid in self.stopped and self.stopped[aid] >= tx.last - 2:
            return "done"
        if tx.ended and not tx.open:
            return "done"
        return "quiet" if tx.last and time.time() - tx.last > QUIET_S else "working"

    def agent(self, path, parent, label, phase, finished=None, parent_over=False):
        aid = os.path.basename(path)[6:-6]
        if path not in self.tx:
            self.tx[path] = Transcript(path)
        x, meta = self.tx[path], self.load_meta(path)
        x.poll()
        role, _, topic = label.partition(":")
        st = self.status(x, aid, finished, parent_over)
        return {"id": aid, "parent": parent, "kind": "agent", "role": role.replace("-", " ").strip(), "topic": topic.strip().replace("-", " "),
                "label": label, "phase": phase, "model": (x.model or meta.get("model", "")).replace("claude-", ""), "status": st,
                "start": x.start, "last": x.last, "tools": x.tools, "tokens": x.tokens(), "now": "" if st in ("done", "stopped") else x.now()}

    def build(self):
        self.main.poll()
        for o in self.act.read():
            if o.get("sid") == SID and o.get("ev") == "subagent_stop" and o.get("aid"):
                self.stopped[o["aid"]] = ts(o.get("ts", ""))
        nodes, teams, needs = [], [], []
        for d in sorted(glob.glob(f"{ROOT}/subagents/workflows/wf_*"), key=os.path.getmtime):
            run = os.path.basename(d)
            if os.path.getmtime(d) < SINCE and run not in self.journals:
                continue
            j = self.journals.setdefault(run, {"tail": Tail(d + "/journal.jsonl"), "agents": {}, "meta": None})
            for o in j["tail"].read():
                if o.get("type") == "started":
                    j["agents"].setdefault(o["agentId"], {"label": o.get("label", ""), "phase": o.get("phase", ""), "end": None})
                elif o.get("type") in ("result", "error", "failed") and o.get("agentId") in j["agents"]:
                    ok = o["type"] == "result" and o.get("result") is not None
                    j["agents"][o["agentId"]]["end"] = "done" if ok else "failed"
                    self.results[o["agentId"]] = o.get("result") if ok else o
            if j["meta"] is None:
                j["meta"] = {"name": run, "phases": [], "about": ""}
                for s in glob.glob(f"{ROOT}/workflows/scripts/*{run}.js"):
                    src = open(s).read()
                    head = src[:src.find("\n}\n") + 2]
                    n = re.search(r"name: '([^']+)'", head)
                    a = re.search(r"description: '([^']+)'", head)
                    j["meta"] = {"name": n[1].replace("-", " ") if n else run, "about": a[1] if a else "",
                                 "phases": re.findall(r"title: '([^']+)'", head)}
            end = None
            f = f"{ROOT}/workflows/{run}.json"
            if os.path.exists(f):
                if j.get("fin_m") != os.path.getmtime(f):
                    try:
                        j["fin"], j["fin_m"] = json.load(open(f)).get("status"), os.path.getmtime(f)
                    except ValueError:
                        pass
                # a resumed run writes the journal again after its old finish record
                if os.path.getmtime(d + "/journal.jsonl") <= j.get("fin_m", 0) + 5:
                    end = {"completed": "done", "killed": "stopped"}.get(j.get("fin"), j.get("fin"))
            kids = [self.agent(f"{d}/agent-{a}.jsonl", run, v["label"], v["phase"], v["end"], end is not None)
                    for a, v in j["agents"].items()]
            nodes += kids
            teams.append({"id": run, "parent": "lead", "kind": "team", "role": "workflow", "label": j["meta"]["name"], "about": j["meta"]["about"],
                          "phases": j["meta"]["phases"], "status": end or "working", "start": min([k["start"] for k in kids if k["start"]] or [0]),
                          "last": max([k["last"] for k in kids] or [0])})
        solo = []
        for p in glob.glob(f"{ROOT}/subagents/agent-*.jsonl"):
            if os.path.getmtime(p) < SINCE:
                continue
            meta = self.load_meta(p)
            solo.append(self.agent(p, "lead", "specialist:" + meta.get("description", "agent"), ""))
        pi = self.pi_runs(needs)
        mine = [n for n in pi if n["parent"] == "pi-team"]
        if mine:
            going = any(n["status"] in ("working", "quiet") for n in mine)
            teams.append({"id": "pi-team", "parent": "lead", "kind": "team", "role": "pi review team", "label": "pi review team on OpenRouter",
                          "about": "Other model families try to break the draft data register", "phases": ["Review"], "status": "working" if going else "done",
                          "start": min(n["start"] for n in mine), "last": max(n["last"] for n in mine)})
        self.lead_needs(needs)
        self.herdr_needs(needs)
        newest = {}
        for n in pi:
            if n["parent"] == "pi-team" and n["start"] >= newest.get(n["topic"], {"start": 0})["start"]:
                newest[n["topic"]] = n
        # a retry replaces the earlier try of the same reviewer; split jobs replace the original by name prefix
        pi = [n for n in pi if n["parent"] != "pi-team" or (newest[n["topic"]] is n and not any(
            k != n["topic"] and k.startswith(n["topic"] + " ") and v["start"] > n["start"] for k, v in newest.items()))]
        for n in nodes + solo + pi:
            if n["status"] == "failed":
                needs.append({"kind": "problem", "who": n["label"], "id": n["id"], "text": "This agent failed. Open it to see why.", "t": n["last"]})
        me = next((a for a in self.herdr.values() if (a.get("agent_session") or {}).get("value") == SID), {})
        lead = {"id": "lead", "parent": "you", "kind": "lead", "role": "lead", "label": "Lead agent", "model": self.main.model.replace("claude-", ""),
                "status": {"working": "working", "blocked": "waiting"}.get(me.get("agent_status"), "idle"), "start": self.main.start,
                "last": self.main.last, "tools": self.main.tools, "tokens": self.main.tokens(), "now": self.main.now()}
        return {"lead": lead, "teams": teams, "agents": nodes + solo + pi, "needs": needs}

    def pi_runs(self, needs):
        for o in self.bench.read():
            if o.get("kind") == "delegate" and TASK and o.get("task_ref") == TASK and ts(o.get("ts", "")) >= SINCE:
                self.pi[o["run_id"]] = o
        out, bad = [], None
        for b in glob.glob(f"{BENCH}/runs/*/budget.json"):
            rid = os.path.basename(os.path.dirname(b))
            if rid not in self.live and os.path.getmtime(b) >= SINCE:
                try:
                    self.live[rid] = PiRun(os.path.dirname(b)) if "access" in json.load(open(b)).get("session", "") else None
                except (OSError, ValueError):
                    pass
        for rid, x in self.live.items():
            if x is None or rid in self.pi:
                continue
            x.poll()
            quiet = time.time() - x.last > QUIET_S
            out.append(self.pi_node(rid, x, "quiet" if quiet else "working"))
        for rid, o in self.pi.items():
            pre, t = o.get("preflight") or {}, ts(o["ts"])
            model = str(o.get("route_reason", "")).replace("chosen: --cell ", "")
            gates = o.get("outcome") or {}
            st = "refused" if not pre.get("ok") else ("done" if str(gates.get("stat", gates.get("status", ""))).lower() not in ("fail", "error") else "failed")
            why = "; ".join(dict.fromkeys(pre.get("reasons") or []))
            self.results[rid] = {"refused because": why} if st == "refused" else gates
            if "HTTP 401" in why and o.get("routed") == "cloud":
                bad = max(bad or 0, t)
            elif pre.get("ok") and o.get("routed") == "cloud":
                bad = None
            x = self.live.get(rid)
            if x:
                x.poll()
                g = gates.get("gates") or []
                ok = gates.get("status") == "ok" or (g and all(q.get("ok", q.get("exit", q.get("rc", 1)) == 0) for q in g if isinstance(q, dict)))
                out.append(self.pi_node(rid, x, "done" if ok else "failed"))
                continue
            if any(v and v.start > t for v in self.live.values()):
                continue  # an early refusal, replaced by runs that did start
            out.append({"id": rid, "parent": "lead", "kind": "agent", "role": "pi agent", "topic": model.split("/")[0], "label": "pi:" + model, "phase": "",
                        "model": model.split("/")[0], "status": st, "start": t, "last": t, "tools": 0, "tokens": 0, "now": why if st == "refused" else ""})
        if bad:
            try:
                newer = os.path.getmtime(KEYFILE) > bad
            except OSError:
                newer = False
            if not newer:
                needs.append({"kind": "permission", "who": "pi agents", "id": "", "t": bad,
                              "text": "OpenRouter refuses the saved key (HTTP 401). Put a working key in ~/.config/model-bench/openrouter.key, then tell the lead agent."})
        return out

    def pi_node(self, rid, x, st):
        now = "" if st in ("done", "failed") else (": ".join(list(x.open.values())[-1]) if x.open else clean(x.text.split("\n")[0], 160))
        return {"id": rid, "parent": "pi-team", "kind": "agent", "role": "pi reviewer", "topic": x.role.replace("-", " "), "label": "pi:" + x.role, "phase": "Review",
                "model": x.model.split("/")[-1], "status": st, "start": x.start, "last": x.last, "tools": x.tools, "tokens": x.tokens, "now": now}

    def lead_needs(self, needs):
        for name, _, t, inp in self.main.open.values():
            if name == "AskUserQuestion":
                for q in (inp or {}).get("questions", []):
                    needs.append({"kind": "decision", "who": "Lead agent", "id": "lead", "text": clean(q.get("question", ""), 600), "t": t,
                                  "options": [x.get("label", "") for x in q.get("options", [])]})
        last = self.main.text.strip().split("\n\n")[-1].strip()
        if self.main.ended and last.endswith("?"):
            needs.append({"kind": "question", "who": "Lead agent", "id": "lead", "text": clean(last, 600), "t": self.main.last})

    def herdr_needs(self, needs):
        for a in self.herdr.values():
            if a.get("agent_status") != "blocked":
                continue
            mine = (a.get("agent_session") or {}).get("value") == SID
            if mine and any(n["kind"] == "decision" for n in needs):
                continue
            needs.append({"kind": "permission", "who": "Lead agent" if mine else a.get("terminal_title_stripped") or a["pane_id"], "id": "lead" if mine else "", "t": 0,
                          "text": f"Waiting for your answer in herdr pane {a['pane_id']}." + ("" if mine else " This is another session, not this research.")})

    def detail(self, aid):
        with self.lock:
            if aid == "lead":
                x, res = self.main, None
            else:
                x = next((v for p, v in self.tx.items() if p.endswith(f"agent-{aid}.jsonl")), None) or self.live.get(aid)
                res = self.results.get(aid)
            out = {"id": aid, "prompt": "", "feed": [], "result": clean(json.dumps(res, indent=1, ensure_ascii=False), 20000) if res is not None else ""}
            if x:
                out.update(prompt=x.prompt if aid != "lead" else "", feed=list(reversed(x.feed[-80:])))
            return out


W = World()


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def send(self, body, kind):
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        if self.headers.get("Host") not in (f"127.0.0.1:{PORT}", f"localhost:{PORT}") or not u.path.startswith(f"/{TOKEN}/"):
            self.send_error(404)
            return
        p = u.path[len(TOKEN) + 2:]
        if p == "":
            self.send(open(f"{HERE}/index.html", "rb").read(), "text/html; charset=utf-8")
        elif p == "state":
            self.send(json.dumps(W.state).encode(), "application/json")
        elif p == "agent":
            self.send(json.dumps(W.detail(parse_qs(u.query).get("id", [""])[0])).encode(), "application/json")
        elif p == "events":
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Connection", "close")
            self.end_headers()
            seen = -1
            try:
                while True:
                    with W.cond:
                        if W.version == seen:
                            W.cond.wait(10)
                        v, s = W.version, W.state
                    self.wfile.write(b": alive\n\n" if v == seen else f"data: {json.dumps(s)}\n\n".encode())
                    self.wfile.flush()
                    seen = v
            except OSError:
                pass
        else:
            self.send_error(404)


if __name__ == "__main__":
    threading.Thread(target=W.herdr_loop, daemon=True).start()
    threading.Thread(target=W.loop, daemon=True).start()
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), H)
    srv.daemon_threads = True
    fd = os.open(f"{HERE}/url.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    os.write(fd, f"http://127.0.0.1:{PORT}/{TOKEN}/\n".encode())
    os.close(fd)
    srv.serve_forever()
