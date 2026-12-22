# L14: dots-inbox, Slack hook, mail, the never-send gate

Paths below are relative to `/home/snoorullah/.local/share/chezmoi` unless absolute.
`P` = `nix/pkgs/dots-inbox/dots_inbox`.

> TL;DR: there is **no code send gate today**. Mail cannot send (no SMTP, no scope). Slack can send, and nothing scopes it by person or thread. "Reply from CC" is a stub at 3 layers.

---

## 1. Verdict table

| Piece | State | Evidence |
|---|---|---|
| `touchpoints.db` ledger (mail + Slack) | WORKS | `P/db.py:6-68`, live `inbox.json` has counts |
| Mail ingest, triage, alerts, ledger, notify, prep | WORKS | `P/__main__.py:23-29` |
| Slack send recorder (PostToolUse hook) | WORKS | `executable_dots-inbox-slack-hook:8-13`, `P/slack.py:142-171` |
| Slack reply checker (Haiku, read-only, 15 min) | WORKS | `P/slack.py:287-312`, `P/slack.py:233-240` |
| Mail draft to Outlook Drafts (never sent) | WORKS | `P/ledger.py:327-357` |
| Mail send | IMPOSSIBLE by construction | `home/private_dot_local/private_bin/executable_dots-mail:18-19`, `:94` |
| Slack send from CC | MISSING | no code path; `Detail.qml:131` Send is `stub: true` |
| Slack send gate scoped to person + thread | MISSING | only planned: `docs/shell/plan.md:18,27` |
| "Waiting on you" mail rows | COUNTS ONLY, no actions | `nix/pkgs/dots-overview/dots_overview/attention.py:108-120` |
| "Waiting on you" Snooze / Done | STUB (disabled) | `home/private_dot_config/quickshell/dots/modules/barpop/WaitingPanel.qml:187-188` |

---

## 2. `touchpoints.db` schema

File: `~/Mail/.state/touchpoints.db`, gocryptfs-encrypted (`P/config.py:16-19`).
Only `P/db.py` opens it (`P/db.py:1`). WAL mode, `executescript(SCHEMA)` on every open (`P/db.py:77-78`).
Locked store: `open_db` raises `SystemExit` (`P/db.py:72-73`).

| Table | Key columns | Purpose | Line |
|---|---|---|---|
| `item` | `source` mail/slack, `direction` them/me, `key` UNIQUE, `thread`, `counterpart`, `purpose`, `task_ref`, `session`, `state` open/replied/done/dropped, `reply_*`, `draft` | one row per thing someone waits on | `P/db.py:10-29` |
| `alert_state` | PK `(name, scope)`, `state` firing/resolved, `repeats` | alert mail as state transitions | `P/db.py:34-44` |
| `prep` | `kind`, `ref` UNIQUE, `status`, `path`, `summary`, `seen_unix` | read-only analyses prepared while away | `P/db.py:47-58` |
| `event` | `ts_unix`, `kind`, `ref`, `detail` | audit trail for the brief | `P/db.py:61-67` |
| `llm_run` (created lazily) | `kind`, `model`, `est_usd`, `actual_usd` | Claude spend ledger | `P/llmrun.py:38-40` |
| `prep_cursor` (lazy) | `last_rowid` | event cursor for prep | `P/prep.py:100-113` |

Key facts for "reply":
- `item.thread` is the reply-matching key: notmuch thread id for mail, `channel:thread_ts` for Slack (`P/db.py:7-9`).
- `item.key` for Slack is `channel:ts`; `counterpart` is the **channel id**, not a person (`P/slack.py:99-105`).
- `item.session` + `item.task_ref` already link a sent message to a Claude session and a declared task (`P/slack.py:69-80,104`).
- `item.draft` holds a suggested reply, "never sent by anything here" (`P/db.py:28`).
- Slack items carry no person id. "Person scope" has no data to enforce against today.

---

## 3. `rules.toml` shape (private)

Live file: `/home/snoorullah/.config/dots-mail/rules.toml` (17 `[[rule]]`-ish tables, unmanaged, names senders).
Public template: `home/private_dot_config/dots-mail/rules.toml.example`.
Loaded by `config.rules()` via `tomllib` (`P/config.py:53-58`). `AGENT_OFF` file kills every LLM spawn (`P/config.py:26`).

Decision order (`rules.toml.example:9-10`):
`folder -> [alerts]/[backup] -> own mail -> vip -> [[rule]] first match -> [people] domains -> local model`

| Section | Keys | Line |
|---|---|---|
| top | `me` aliases, `vip` (exact address or `@domain`) | `:16,21` |
| `[people]` | `domains` | `:25-26` |
| `[alerts]` | `from` regex, `subject` named groups, `stale_hours`, `min_firing_minutes`, `authserv_id`, `enforce_auth` | `:32-42` |
| `[auth]` (shadow) | `tenant_domains`, `tenant_ids`, `gateway_ips`, `gateway_sealer`, `digest_ips`, `relay_ips` | `:55-61` |
| `[backup]` | `from`, `ok`, `fail` | `:69-72` |
| `[github]` | `notify_now` reasons | `:81-82` |
| `[[rule]]` | match: `from` (full), `subject`, `folder`, `body`, `header{}`; action: `add`/`remove`, `inbox`, `notify` none/batch/now/critical, `critical`, `policy` | `:89-100` |

Fixed tag vocabulary (`:12-13`): people vip pr github alert backup security hr erp ticket vendor fyi newsletter junk deleted sent critical.

Gap: rules cover **mail routing only**. There is no Slack rule table and no per-person or per-thread reply permission in this file.

---

## 4. Pipeline (what runs when)

| Trigger | Runs | Line |
|---|---|---|
| notmuch post-new hook | `auth_shadow, triage, alerts, ledger, notify, prep, counts`, each isolated, then untag `new` | `P/__main__.py:15-42` |
| `dots-inbox-slack.timer` (15 min) | `slack-check; ledger-sweep`, only while `~/Mail` is mounted | `home/private_dot_config/systemd/private_user/dots-inbox-slack.service:2-13` |
| Claude PostToolUse on `slack_send_message` | `dots-inbox slack-sent` (timeout 10 s) | `home/.chezmoiscripts/run_onchange_after_30-claude-hooks.sh.tmpl:66-68` |
| `dots-inbox-prep.timer` | Sonnet read-only analysis of critical mail/alerts | `P/prep.py:100-153` |

Ledger transitions:
1. Sent mail to a person who is expected to reply opens `direction='them'` (`P/ledger.py:166-193`).
2. Inbound mail in the same thread closes it as `replied` and toasts (`P/ledger.py:196-240`).
3. Person mail with tag `people` addressed to me opens `direction='me'` (`P/ledger.py:210-219`).
4. My own sent mail in the thread closes a `me` item as `done` (`P/ledger.py:166-171`).
5. `sweep`: nudge at 3 workdays, drop at 21 days (`P/ledger.py:371-383`).

---

## 5. `dots-inbox-slack-hook` and the Haiku checker

**Hook** (`home/private_dot_local/private_bin/executable_dots-inbox-slack-hook`)
- Contract: exit 0 always, print nothing to stdout, 8 s timeout (`:5-13`).
- Matcher is exactly `mcp__plugin_slack_slack__slack_send_message`, PostToolUse only (`claude-hooks.sh.tmpl:68`).
- It **records**, it does not **block**. No PreToolUse entry exists for Slack.
- `build_record` takes `channel_id`, `message`, `thread_ts`, parses ts from the response, calls local model for a 15-word purpose (`P/slack.py:83-105`).
- Locked or busy store: record is spooled to `~/.local/state/dots-inbox/slack-pending.jsonl` and imported later (`P/slack.py:43,112-160`).
- Only sends via the **plugin** tool are seen. A send through any other path (curl, another MCP, Slack web) leaves no record.

**Checker** (`P/slack.py:287-312`)
- No open items means no Claude call (`:292-293`). Items under 14 days only (`:44,176-178`).
- Cadence: 15 min while any item is under 1 day old, else hourly (`:181-188`).
- Model: Haiku via `llmrun.guarded` (`:300`). Budget `$0.10` and `4 + n` turns max (`:39-40,299`).
- Read-only by three locks: `--strict-mcp-config` with only the Slack server (`:222-230`), `dontAsk` plus `allowedTools=READ_TOOLS` (`:238`, `P/llmrun.py:71`), and 15 Slack write tools plus `Bash,Edit,Write` in `--disallowedTools` (`:33-36`).
- Output: JSON replies per item. Found reply sets `state='replied'`, toasts, spawns `reply-act` (`:315-330`).
- Tests assert the send tools are in the deny list: `tests/inbox-ledger.sh:282-284`, `tests/inbox-phase0.sh:463`.
- Spend caps in code: Haiku 200 runs/day, Sonnet 6, `$1.00`/day total, per-kind `slack $0.25`, `prep $0.75` (`P/llmrun.py:28-31`).

---

## 6. The send-denial mechanism (what really exists)

| Layer | Mechanism | Strength | Line |
|---|---|---|---|
| Mail transport | no SMTP config anywhere; aerc has no `[outgoing]` | hard: nothing to send with | `executable_dots-mail:18-19`, `aerc.conf:3` |
| Mail OAuth scope | `IMAP.AccessAsUser.All` only, no `SMTP.Send` | hard: stolen token cannot send | `executable_dots-mail:94-95` |
| Mail replies | draft file in `Drafts/cur`, pushed by sync, user sends in Outlook | by design | `P/ledger.py:327-357` |
| Ledger code | test asserts `ledger` has no `send/smtp/sendmail` attribute | weak, test-only | `tests/inbox-ledger.sh:173` |
| Background agents (checker, prep) | tool allowlist + `dontAsk` + named denies | strong, but only for **our** spawns | `P/slack.py:238`, `P/prep.py:37-45` |
| Interactive Claude sessions | **nothing**: Slack send tool is open; hook only logs afterwards | none | `claude-hooks.sh.tmpl:68` |
| CC UI | Send, Hand to agent are `stub: true`; copy says "Only you can press Send" | UI only | `Detail.qml:131,~200` |

The "Send gate outside the agent. Code, not a prompt" is a design row only (`/home/snoorullah/powerhouse/design/mail-feature-map.md:74`; `docs/shell/plan.md:18,27` plans a **Go** gate "refuses every outbound call"). No Go file exists in the repo (find found only `dots_overview/gate.py`, the task gate).

`dots_overview/gate.py` is NOT a send gate. It denies Edit/Write/Bash with no declared task and says itself "a policy, not a security boundary" (`nix/pkgs/dots-overview/dots_overview/gate.py:1-15`).

Mail-feature-map decisions that bind the design (`mail-feature-map.md`):
- `:38` auto send, auto reply, forward: **Refused**, "Your hard rule: never".
- `:39-40` webhooks, chat over Slack/Teams: **Refused**, "No egress".
- `:36` multi-step workflows: "Stop at your approval".
- `:37` mail MCP: "Later, read only".

---

## 7. Where "Waiting on you" reads from

Chain: sources, then `attention.json`, then QML.

| Source | Gives | Detail level | Line |
|---|---|---|---|
| `inbox.json` (written by `brief.counts`) | 9 integers | **numbers only**, outside encrypted store on purpose | `P/brief.py:37-58`, `attention.py:176-189` |
| notification log (Slack DM toasts) | `kind:"dm"` items, title is the toast summary | no Slack API call ever | `sources_notify.py:1-7,26-57` |
| herdr live panes | `blocker` items with `jump` pane | has actions: Jump | `attention.py:95-105` |
| tasks, gh, ops, untracked | other rows | n/a | `attention.py:141-142` |

- Mail rows are two generic lines: `mail:waiting_me`, `mail:replied`, each `ref/url/jump = None`, `actor = None` (`attention.py:112-119`). So the popover can never say who or which thread.
- Live `inbox.json` today: `waiting_them 6, replied 19, waiting_me 0, people_unread 61, critical 25` (`/home/snoorullah/.local/state/dots-overview/inbox.json`).
- Rendering: `barpop/js/Waiting.js:81` sets `canJump`/`canOpen` from `jump`/`url` (https only, `:48`). Snooze and Done hard-coded `stub: true` (`WaitingPanel.qml:187-188`). Header says so: "Draft, Snooze and Done would write somewhere, so they render disabled" (`WaitingPanel.qml:7-8`).
- CC Queue/Inbox: `Queue.js:13` "Mail items are read-only here (replying is a stub)". `canRun` returns false for `effect==="stub"` (`Queue.js:265`).
- CC action table: mail = Draft reply / Send to agent / Queue / Snooze; msg = Reply / Send to agent; agent = Allow once / Deny both `stub` (`Queue.js:241-253`).
- `docs/shell/specs/cc.md:62` spec says "Not built" for several items; sidebar spec groups `WAITING ON YOU` (`docs/shell/specs/sidebar.md:10`).

The privacy split is the core obstacle: the encrypted store has the detail (`item` rows), the dashboard feed has only counts. The CC cannot show or act on a specific item without a new read path.

---

## 8. What a working "reply from CC" needs

| # | Need | Today | Gap |
|---|---|---|---|
| 1 | Item-level feed to CC (id, who, thread, purpose, state, age) | counts only | new read path; decide how detail leaves `~/Mail` (see decision D1) |
| 2 | Action API: `dots-inbox done/drop/draft <id>` | exists as CLI (`P/ledger.py:440-454`) | no `snooze` state (`state` CHECK has no snoozed, `P/db.py:21`); CC must shell out |
| 3 | Mail: Draft reply | `ledger.draft` writes Drafts file | CC Send is stub; mail "send" must stay "open Outlook" |
| 4 | Slack: post a reply | none | needs a sender with its own credential, NOT the agent's tool |
| 5 | Person + thread scope | none | needs person id on item (only channel stored) and a one-shot grant record |
| 6 | One-shot grant ("May reply once... this thread only, then the permission ends") | UI toggle `CcState.grant`, local only | no persistence, no enforcement (`Detail.qml` grant row) |
| 7 | Gate outside the agent | none | Go gate planned, not built |
| 8 | Audit | `event` table exists | no `sent` event kind; no "Logged under Agents" writer |
| 9 | Close the loop after send | `slack-sent` hook records `them` item | works if send goes through the plugin tool; a gate-owned sender must write the item itself |
| 10 | Undo window | mail map says 20 s (`mail-feature-map.md:14`) | none |

### Which code gate enforces person + thread scope
**None.** Answer for the plan: it must be built. Recommended shape (for the user to approve, see D2):

1. A small Go (or Python) local daemon, the only holder of Slack write credentials. Agents never hold them.
2. It accepts `send(item_id, text, grant_id)`. It looks up `item` in `touchpoints.db` and requires `channel + thread_ts` to equal the grant, and the grant to be unused, unexpired, created by a human UI event.
3. It refuses anything else (new channel, new thread, second use) and writes an `event` row `sent` or `refused`.
4. Revoke: the Claude Slack send tool is denied by a **PreToolUse** hook (today only PostToolUse exists) for every interactive and background session, so the gate is the only path.
5. Prove with a test like the existing deny-list tests (`tests/inbox-ledger.sh:282`) plus a "gate refuses every outbound call" test as `plan.md:27` already demands.

---

## 9. Decisions for the user (rules that change)

| ID | Decision | Today | Proposed change | Risk |
|---|---|---|---|---|
| D1 | Let item-level mail/Slack detail reach the CC | counts only, by design (`attention.py:109-110`, `brief.py:3-9`) | CC reads `touchpoints.db` through a local helper that runs only while `~/Mail` is mounted; detail never written outside the store | privacy: shell process becomes a reader of the encrypted store |
| D2 | Allow Slack replies from CC | "never answer on my behalf" (`ledger.py:11-15`), `mail-feature-map.md:39-40` | Slack only, human-pressed Send, one grant per person+thread, gate-enforced | scope creep to mail send |
| D3 | Mail replies | draft only, user sends in Outlook | keep as is; CC "Reply" = write draft + open Outlook/aerc | none; recommended default |
| D4 | Block the plugin's Slack send for agents | open (`claude-hooks.sh.tmpl:68` PostToolUse only) | add PreToolUse deny, gate becomes sole sender | breaks any current agent that posts to Slack; list those first |
| D5 | Slack credential for the gate | OAuth login lives under `plugin:slack:slack` MCP (`P/slack.py:37`) | separate token with narrowest write scope | needs a Slack app/token decision (`slack:create-slack-app` skill exists) |
| D6 | Snooze state | not in schema | add `snoozed_until` column, migration is `executescript` of `CREATE IF NOT EXISTS` so ALTER is needed (`P/db.py:78`) | migration code path is new |

Constraints respected: public repo (all private names stay in `~/.config/dots-mail/`, `P/config.py:3-6`); data stays local; logic in Python or Go; no GitHub Actions; no ERP write.

---

## 10. Other gaps and landmines

1. `ledger.draft` and `reply_act` use the local model only; with `AGENT_OFF` or Ollama down, no draft (`P/ledger.py:314-319`). Fine for "reply" if CC lets the human type.
2. Slack counterpart is a channel id. CC cannot show a person name without a Slack lookup, which the checker is not allowed to do beyond reading threads (`P/slack.py:30`).
3. `slack-check` only inspects items from the plugin-tool hook. Replies to DMs the user wrote by hand are invisible except as toast-derived `dm` rows with no ref (`sources_notify.py:51-55`).
4. Two `item` writers can race: hook (2 s lock timeout, `P/slack.py:46`) vs post-new. Spool covers it.
5. `agent-claims` hook denies ERP writes on a held ticket; unrelated to Slack (`claude-hooks.sh.tmpl:81-84`).
6. Cost model assumes Haiku checker `~12k in / 1.5k out` tokens per run (`P/llmrun.py:36`); feeds any token-budget work in other plans.
7. Test coverage to extend: `tests/inbox-ledger.sh` (358 lines, all seams stubbed, no real Slack), `tests/inbox-phase0.sh`. A gate needs its own test with a fake Slack endpoint.
