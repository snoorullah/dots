# Today's stack: 6 parts, one owner each

> Replaced on 2026-12-23 by `tools-recommendation.md`. Kept as history.

> Ship rule: nothing hosted, nothing that needs a tenant admin, nothing that needs a public port.

---

## 1. The stack for today

| Job | Tool | Install | Covers | Glue to next |
|---|---|---|---|---|
| **Gate + no logins** | `nono` (Apache-2.0, v0.84.0 2026-12-16, 5,540★, pushed today) | `nix profile add github:nolabs-ai/nono` (or the `.deb` from releases) | Landlock sandbox, credentials injected by a proxy the agent never reads, egress allowlist, method/path allow-approve-deny, hash-chained audit. Profiles exist for **both** harnesses: `nono pull nolabs-ai/pi` / `nolabs-ai/claude`, then `nono run --profile nolabs-ai/pi -- pi` | its **approval-webhook-v1** (unix socket) is the seam your broker plugs into |
| **Approval + grants** | *you write it* (see §2) | — | batch, expiry, task scope | reads task id, writes nono profile |
| **Intake inbox** | `hookinlet` (AGPL-3.0, v0.11.2) | `docker run -d -p 127.0.0.1:8080:8080 -v hookinlet-data:/data ghcr.io/hookinlet/hookinlet` | verified webhook inboxes, per-inbox sequence, SSE with resume, read-only MCP, all payloads under an `untrusted` key | SSE → techichi event source |
| **Dispatch to agents** | `techichi` (MIT, pushed 2026-12-16) | `git clone` + `python3 install.py` | herdr 0.9+ panes, Claude Code **and** pi, worktree per ticket, routes follow-ups to the session that owns the work, pane "needs" flags | command sources = any script printing one JSON event per line |
| **Facts with time** | `loreweave` (MIT, v0.39.0) | `npx --allow-scripts=better-sqlite3 -y loreweave --vault &lt;git repo> serve --mcp` | bitemporal: `valid_from`/`valid_until` + `recorded_at`, supersede not overwrite, as-of and as-known-at queries, journalled as markdown in your private git | `valid_until` *is* your expiry field |
| **ERP read + poll** | `frappectl` (MIT, v0.29.1, official) | `uv tool install frappectl` | profiles **read-only by default**, keyring, `doc list/get`, `doctype show`, `report run`, `frappectl guide` for agents. Needs Frappe v16+ | poll `modified > cursor` → print events → techichi |
| **Reach you** | `ntfy` (Apache-2.0, v2.38.4) self-hosted | container | one batched digest, ids only in the body | broker posts here |

Push is **poll-then-push**: you poll the ERP with your own key, the daemon pushes into a live pane. No webhook, no Slack app, no Entra app, nothing visible to anyone else in the tenant. That is the only intake design that keeps this private today.

---

## 2. What you write yourself (≈400 lines total)

1. **Grant compiler** — `task-grant TASK-… --minutes 90`: reads the local task record, emits a `nono profile init` file (paths, hosts, credential routes), launches the pane, kills the session at expiry. *Nothing found has task- or sprint-scoped grants as a first-class object.* Airlock has expiring grants but scoped by tool/tier/provider; nono has no expiry at all.
2. **Approval broker** — a unix-socket service answering nono's approval-webhook-v1: queues pending calls, bundles them into one ntfy digest, binds each approval to a **SHA-256 of tool+args, single use**. Nothing found batches. Watch the caller's 60 s webhook timeout — queue async, auto-deny on stale.
3. **ERP event source** — ~60 lines around `frappectl doc list --filters 'modified>cursor'`, printing one JSON line per change. No ERPNext source exists for any dispatcher.
4. **Chain anchor** — nightly `git push` of the audit chain head to a private repo. A hash chain on a disk your agent can write is not tamper evidence.

---

## 3. Build order

```
A. nono install + pull claude/pi profiles   ─┐
B. hookinlet up + one test POST              ├─ parallel, 10 min each
C. loreweave serve --mcp on the vault repo  ─┘
D. frappectl auth login + read-only profile   (needs A done for keyring isolation)
E. techichi install + ERP source (needs D)
F. grant compiler + broker (needs A)
```

Tests that prove each:
- **A**: `nono run --profile nolabs-ai/claude -- claude` then ask it to `cat ~/.azure/*`; must fail. Then `curl` a non-allowlisted host; must fail.
- **B**: POST with a bad HMAC → rejected; good one → appears in `query_messages`.
- **C**: assert a fact, supersede it, query `--as-of` yesterday; old value returns.
- **D**: `frappectl doc update` on any doc → refused by the read-only profile.
- **E**: bump a test ERP doc's `modified`; a herdr pane opens within 60 s.
- **F**: ask for two gated actions; one ntfy digest arrives; replaying an approved hash a second time is denied.

---

## 4. What this cannot protect against

- **Shell is the hole.** Every hook-based guard parses shell on a best-effort basis. `eval`, `sh -c`, a script written then run, base64 — all evade. nono is better *because* it is kernel-level (Landlock) and credential-level, not name-level: the agent can run any command it likes and still not reach a token. Treat tool-name policy as ergonomics, the sandbox as the boundary.
- **Claude Code hooks fail open** on crash, timeout, bad JSON, or any exit code but 2. Set `"onFailure": "block"` (needs ≥2.1.295) and make every hook exit 2 on error. pi blocks on a thrown error but runs on a malformed return.
- **Agents outside the gate are ungoverned.** A `claude` you start by hand, not via `nono run`, has all your access. Alias it. An agent running as you can edit its own hook config unless it lives in root-owned managed settings.
- **The nono claude profile grants `~/.claude`**, so your subscription OAuth token stays readable inside the sandbox.
- **claude.ai-hosted connectors** (M365, Slack) call services from Anthropic's side. Your local proxy never sees them. They cannot be gated, only disabled.
- **Prompt injection via intake.** Ticket, mail and alert text is attacker-controlled. Rule of two: the agent that reads raw text gets no write and no outbound tools, and hands over a structured summary. Grants come from your task record, never from message content.
- **Your own approval channel** must be unreachable from agent processes, or an agent approves itself.

---

## 5. Second choice per job

| Job | Second | Switch when |
|---|---|---|
| Gate | **Omnigent** (Apache-2.0, v0.26.0, 11.9k★) — `uv tool install omnigent`, then `omnigent claude` / `omnigent pi`, ALLOW/ASK/DENY, approval cards, needs tmux + bubblewrap | nono's profiles fight your toolchain, or you want approval UI without writing one. It does **not** stop shell reaching your logins. |
| Gate (light) | Microsoft AGT plugin — `/plugin install agt-governance@agent-governance-toolkit`; the plugin README *does* describe a hash-chained audit (the earlier "no tamper log" note is wrong) | you want the planned Cedar/AGT path and only Claude Code matters |
| Intake | Claude Code Channels (research preview, `--channels`) | you accept Claude-only and no delivery ack |
| Facts | `memharness` (`npx -y @memharness/mcp`) — same semantics, smaller | loreweave fails a smoke test |
| Dispatch | `drovr` (`npm i -g drovr`) | techichi's `APP-42` ticket regex, which **will not match** `TASK-0000-00000`, is not worth mapping |
| ERP | Frappe built-in `/api/v2/mcp` (13 tools, honours your permissions, enabled by default on new sites) | your site is v16 and you want MCP not CLI |

**Rejected:** Lobu — its documented path is the *hosted* `lobu.ai/mcp` with OAuth; self-hosting is unverified. LiteLLM proxy — five advisories on 2026-12-18, two critical. Docker MCP Gateway — archived. Crewship — by its own README a risky mid-run call is not paused.

---

## 6. Ten ideas you have not mentioned

1. **A "Check" tier between allow and ask** — the agent states in one sentence which written rule covers the action, it is logged, nobody is prompted. Kills most useless approvals. — lobu.ai/guides/policies
2. **Observe mode first** — log what *would* have been blocked on real traffic for a day, then enforce. Tells you the prompt cost before you pay it. — archestra.ai/docs/agents/guardrails
3. **Taint tracking** — a session that has read an inbound ticket or mail gets a tighter audience label and loses outbound tools. Directly aimed at push intake. — same
4. **Approval bound to a hash of the exact action, single-use** — so one batched approval cannot be replayed with different arguments. — github.com/alphauslabs/jennah
5. **Plan approval at sprint start** — the agent lists every gated call it will need, you approve once, each runs once with exactly those arguments inside 30 min. — airlock-dev/airlock, approvals-and-audit.md
6. **Read-then-ask-to-share** — the agent may fetch a ticket, but the body enters model context only after you release it. For HR/security data. — same
7. **Fact firewall** — record what each action depended on; when a fact is superseded or its source goes untrusted, block the actions built on it. — github.com/namanomar/Stale
8. **Markdown freshness gate in git** — front matter `owner / source / verified_on / review_every`, and a CI script that fails on a stale page still marked current. Expiry today, no new service. — github.com/with-native/company-brain
9. **Memory writes as proposals** approved in the same batch as actions, with a hash-chained receipt. Stops poisoned intake becoming a fact. — github.com/panellatech/panella
10. **Earned autonomy** — the agent locks a probability when it names a cause; you record the outcome; a Brier score decides which agents may act alone. — github.com/grammy-jiang/intelligence-analysis-agent

Bonus, cheapest of all: **`herdr notification show`** is already your webhook target for "you are needed", and `herdr agent prompt` / `agent wait` is the harness-neutral delivery path for both Claude Code and pi.

---

## 7. Not confirmed

- Nothing was installed or run. Every behaviour above is from READMEs, docs and GitHub metadata read 2026-12-22.
- **Your Frappe version is unknown** — decides frappectl and built-in MCP (both v16+) vs. nothing. Check this first; it gates two of six parts.
- Whether `nono run` works inside a herdr pane and whether herdr still detects agent state there. Untested, and it is the single assumption the whole design rests on.
- Local Node version (loreweave) and whether pi has an MCP client to reach loreweave at all; a CLI fallback may be needed.
- nono's approval-webhook timeout, whether it has any grant expiry, and what its `claude` profile actually binds.
- Zero-retention routing for whatever model these tools call on their own behalf was not checked for any candidate.
- GitHub repo search was rate-limited across several lanes, so discovery of hash-chained event logs and newer gateways is incomplete.
- `continuo` and `hopper` (cited as drovr siblings) **do not exist** at the given owner — both 404.

ERP: n/a - read-only research, no company work shipped.
