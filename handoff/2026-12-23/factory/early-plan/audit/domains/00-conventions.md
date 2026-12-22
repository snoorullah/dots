# 00 Conventions — ids, names, registry, herdr, cleanup

> One id per piece of work. One name grammar. One registry. Everything else resolves.

PLAN ONLY. Nothing here is built. Every `[D-n]` is a decision for the user (table at the end).
Absorbs D09-naming-identity. Every other domain spec builds on this file.

Vocabulary: the user says **space / window / pane**; herdr says **workspace / tab / pane**.
From here on this file uses herdr's words only.

---

## 0. Why (the ADHD outcome)

| Promise | Mechanism |
|---|---|
| The user never holds the map | every label says project + ticket + role on sight |
| "Who is on `TASK-0000-00000`?" | `dots-reg find --task T00899` |
| "Where is the reviewer?" | `dots-reg find --role rev --json` |
| Dead things vanish | lifecycle states + sweep, no user action |
| Agents find agents | one registry, one name, one message envelope |

Today, none of that holds: three naming schemes coexist, 8 of 15 live agents have no herdr
`name` (L06 s8), identity is a uuid plus a 1-in-256 star word (L07 s2), and there is no lookup
API at all (L07 s8).

---

## 1. Id grammar and `ids.py`

### 1.1 The kinds

| Kind | Grammar | Regex (in `ids.py`) | Example (fixture) |
|---|---|---|---|
| ERP task (canonical) | `TASK-<yyyy>-<5 digits>` | `TASK-\d{4}-\d{5}` | `TASK-0000-00000` |
| ERP task, short | `T<5 digits>` | `T\d{5}` | `T00001` |
| Local work | `local:<6 lowercase hex>` | `local:[0-9a-f]{6}` | `local:a1b2c3` |
| Local, short | `l<6 hex>` | `l[0-9a-f]{6}` | `la1b2c3` |
| Helpdesk ticket | `HD <1-6 digits>` | `HD \d{1,6}` | `HD-nnnn` |
| GitHub issue/PR | `gh:<org>/<repo>#<n>` | `gh:[\w.-]+/[\w.-]+#\d+` | `gh:org-a/repo-a#7` |
| Linear issue | `<2-6 upper>-<n>` | `[A-Z]{2,6}-\d+` | `AA-12` |
| Project | `proj-<slug>` | `proj-[a-z0-9-]{1,20}` | `proj-a` |
| Run (one agent wake) | `run_<12 hex>` | `run_[0-9a-f]{12}` | `run_0123456789ab` |
| Capture (raw idea) | `cap_<6 hex>` | `cap_[0-9a-f]{6}` | `cap_a1b2c3` |
| Agent (registry row) | `agt_<8 hex>` | `agt_[0-9a-f]{8}` | `agt_0123abcd` |

Rules:

1. **One module.** `nix/pkgs/dots-overview/dots_overview/ids.py` owns every regex, every
   `short()`, `long()`, `name_token()`, `parse()`, `kind()`. No second copy anywhere.
   Today the grammar is scattered: `erp-track-hook:83` (`^(local:|gh:|TASK-)`),
   `dots-track-hook:49` (`ABC-123`), `task.py:229` (`local:` mint). All three import `ids.py`
   after this change, shell hooks via one argv seam `dots-id <verb> <value>`.
2. **Case.** Ids are uppercase in text artifacts (branch, PR, tab label, HD comment).
   herdr agent names are lowercase-only, so `ids.name_token()` returns the lowercased short
   form: `TASK-0000-00000` → `t00899`, `local:0ca662` → `l0ca662`.
3. **Work ids are minted in exactly one place each.**

| Id | Minter | Cite / path |
|---|---|---|
| `local:<hex>` | `dots-task new` | `task.py:229` (unchanged) |
| `cap_<hex>` | the capture seam (main assistant keybind) | new |
| `TASK-...`, `HD ...` | the ERP, never us | `erp-tracking` skill T1-T8 |
| `run_<hex>` | the registry daemon at run start | new |
| `agt_<hex>` | the registry daemon at `pane.agent_detected` | new |

4. **Fixtures are generic.** Public repo: only `TASK-0000-00000`, `proj-a`, `gh:org-a/repo-a#7`,
   `AA-12`. Real project slugs and the `PROJ-00xx` ↔ slug map live in
   `~/.config/dots-work/work.conf`, read at runtime. Constraint 1.

### 1.2 Promotion `local:` → `TASK-`, and the alias table

Today `dots-task promote` relabels the taskwarrior row only; token rows keyed `local:<hex>`
never follow, so no `TASK-` id ever appears in `byTicket` (L11 s4, L11 s3 line 109).

Fix: one table, append-only, and **no store is ever rewritten retroactively**.

```
aliases(src TEXT, dst TEXT, kind TEXT, ts TEXT, actor TEXT,
        PRIMARY KEY (src, dst))
kind in ('promote', 'mirror', 'external')
```

- `promote` — `local:a1b2c3` → `TASK-0000-00000`. Directed. Canonical = terminal node.
- `mirror` — `TASK-0000-00000` ↔ `HD-nnnn` (the ERP pair, today in `snapshot.json.also`).
- `external` — `TASK-0000-00000` ↔ `gh:org-a/repo-a#7`, `AA-12`.

`ids.resolve(id)` walks `promote` edges to the terminal node, depth ≤ 4, cycle-safe, and
returns the input unchanged when no edge exists. Every reader calls it.

| Store | Follows a promote by |
|---|---|
| ledger `~/.claude/ticket-desk/activity.jsonl` | never rewritten; readers resolve |
| token rows (`agent-metrics.json` `byTicket`) | **resolve at read** — this is the L11 s4 fix |
| `links(task_id, system, ref, url, ...)` | `dots-link` resolves before upsert (X06 s4) |
| registry `leases`, `runs`, `sessions.task` | daemon `UPDATE` in the same transaction as the alias insert |
| herdr token `fx_task` | re-stamped on the next reconcile (≤ 60 s) |
| `declared/<sess>.json`, taskwarrior `ref` UDA | rewritten by `promote`, as today |
| archive files already written | never; they carry both ids |

Why append-only: the ledger is 5153 lines and O_APPEND (`erp-track-hook:60`). Rewriting history
is how an audit trail stops being one.

---

## 2. Name grammar

### 2.1 Hard limits (herdr, X03 s6)

| Object | Limit | Verified |
|---|---|---|
| agent `name` | `[a-z][a-z0-9_-]{0,31}`, unique among LIVE agents, freed on exit | yes |
| metadata token key | `^[A-Za-z0-9_-]{1,32}$`, 16 per report, 32 retained per pane | yes |
| metadata text value | 80 chars | yes |
| workspace / tab / pane label | no documented cap | **UNVERIFIED** — design for 80, test on a `--session` lab server |

### 2.2 The grammar

| Object | Grammar | Example |
|---|---|---|
| herdr agent name | `<role>-<work>-<slug>` ≤ 32 | `impl-t00899-ruleset-eval` |
| workspace label | `<project-slug>` | `proj-a` |
| tab label | `<SHORT-ID> <slug>` | `T00899 ruleset eval` |
| pane label | `<role> · <agent-name>` ≤ 40 | `impl · impl-t00899-ruleset-eval` |
| branch | `<type>/<LONG-ID>-<slug>` | `feat/TASK-0000-00000-ruleset-eval` |
| PR title | `<LONG-ID>: <imperative summary>` | `TASK-0000-00000: evaluate UAT ruleset` |
| PR body footer | `Tracks: TASK-0000-00000, HD-nnnn` | — |
| commit footer | `Task: TASK-0000-00000` | — |
| worktree dir | `<repo>/.claude/worktrees/<short-lower>-<slug>` | `repo-a/.claude/worktrees/t00899-ruleset-eval` |

Local work uses `l<hex>` / `local:<hex>` in every slot above, so a name never waits on a ticket.

### 2.3 Role codes (closed set, ≤ 4 chars)

`lead pm impl rev qa doc ops sec arch swp rte main`

| Code | Role | Code | Role |
|---|---|---|---|
| `main` | a main agent the user talks to | `qa` | tests, verification |
| `lead` | plans, splits, judges (Opus tier) | `doc` | docs, archive, release notes |
| `pm` | project + ticket level routing | `ops` | cluster, deploy, infra |
| `impl` | writes code (Sonnet tier) | `sec` | security, RBAC, secrets |
| `rev` | review (Opus for risky) | `arch` | cross-repo design |
| `rte` | the router / concierge | `swp` | sweeper, cleanup, archiver |

Closed set because it is a lookup key (`dots-reg find --role rev`) and a `fx_role` token value.

### 2.4 Character budget

```
32 = role(≤4) + "-"(1) + work(≤7) + "-"(1) + slug(≤19)
     impl      -        t00899     -        ruleset-eval
```
- `work` is `t00899` (6) or `la1b2c3` (7).
- `slug`: lowercase the title, non-alnum → `-`, squeeze, strip, cut to the budget **at a `-`**,
  never mid-word if a `-` exists in the last 6 chars.
- Collision among live agents: append `-2`, `-3`, … and shrink the slug to keep ≤ 32.

### 2.5 Function spec

```python
# dots_overview/factory_names.py  (pure, no I/O, no network)

def slugify(text: str, budget: int) -> str: ...
def agent_name(role: str, work_id: str, title: str,
               taken: set[str]) -> str:        # raises on bad role
def validate_agent_name(s: str) -> bool:       # the herdr regex, nothing looser
def tab_label(work_id: str, title: str) -> str
def workspace_label(project_slug: str) -> str
def branch_name(kind: str, work_id: str, title: str) -> str
def pr_title(work_id: str, summary: str) -> str
def worktree_dir(repo: str, work_id: str, title: str) -> str
```

`agent_name` is the only generator; the daemon, `launch.py` and the CLI all call it.
Validation is `validate_agent_name` and nothing else — no second regex.

### 2.6 Test vectors (`tests/names.sh`, exact strings)

| role | work id | title | expected agent name |
|---|---|---|---|
| `impl` | `TASK-0000-00000` | "Evaluate UAT ruleset" | `impl-t00001-evaluate-uat-rul` |
| `impl` | `local:a1b2c3` | "Evaluate UAT ruleset" | `impl-la1b2c3-evaluate-uat-r` |
| `rev` | `TASK-0000-00000` | "x" | `rev-t00001-x` |
| `lead` | `TASK-0000-00000` | "A very long ticket title that will not fit" | `lead-t00001-a-very-long` |
| `qa` | `TASK-0000-00000` | "Évaluer: ça/va!" | `qa-t00001-evaluer-ca-va` |
| `impl` | `TASK-0000-00000` | "Evaluate UAT ruleset" (taken) | `impl-t00001-evaluate-uat-r2` |
| `bogus` | `TASK-0000-00000` | "x" | raises `BadRole` |
| `impl` | `T1` | "x" | raises `BadId` |

Plus: every output matches `^[a-z][a-z0-9_-]{0,31}$`; `tab_label` is `T00001 evaluate uat ruleset`;
`branch_name("feat", ...)` is `feat/TASK-0000-00000-evaluate-uat-ruleset`.

### 2.7 Which of today's three schemes survives

| Scheme | Today | Verdict |
|---|---|---|
| herdr agent `name` (`hpc-*`, `hp-*`) | set on 7 of 15 agents | **SURVIVES as the address.** Every agent gets one, under §2.2 |
| star display name (`names.py`, 256 words, sha256 of session) | on every session, 1/256 collision | **DEMOTED to cosmetic.** Stays as `display_agent` for a session with no role yet; never a key, never joined on. Keeps `dots-jump <star>` working |
| `hp_*` tokens (`hp_project`, `hp_rank`, `hp_sub`) | written by herdr-projects | **FOREIGN.** Owned by that plugin. We stop reading them (except `hp_sub` for `waiting()` until the Agents panel lands) and never write them. Our key set is `fx_*` |
| pane token `ticket=` (`task.py:156`) | on 3 of 15 panes | **RENAMED** to `fx_task`, same writer, same 4 h ttl |

Whether herdr-projects stays the hierarchy engine at all is **L06 D3** — another domain's call.
This spec only stops depending on its names. `[D-7]`

### 2.8 Migration of the live 13 workspaces / 25 tabs / 15 agents

`dots-reg migrate` — **`--dry-run` is the default**; `--apply` is explicit; nothing runs without it.

| Pass | Action | Safety |
|---|---|---|
| 1 | read `herdr api snapshot` + `sessions.jsonl` + `declared/` + the ledger; build a proposal table `(object, old label, new label, work id, role, confidence)` | read-only |
| 2 | print the table; `--apply` renames **only** rows with a resolved work id and confidence ≥ `high` | never guesses a ticket |
| 3 | rows with no work id get `role=?`, are left untouched and listed as "adopt or close" | user decides |
| 4 | strip the trailing U+2800 from workspace labels (`CI failures⠀`) — it breaks exact match (X03 s8 #1) | label-only edit |
| 5 | an agent with no herdr `name`: `agent rename` to the generated name; a live name clash defers to pass 6 | `agent rename` is reversible |
| 6 | stamp `fx_*` tokens on every pane (§4) | display-only |
| 7 | write the registry rows; print `N adopted, M unclaimed, K renamed` | idempotent, re-runnable |

Never in migrate: closing a workspace, killing a pane, removing a worktree. Cleanup is §9 and
is a separate command.

---

## 3. The registry

### 3.1 Where

`~/.local/state/dots-factory/registry.db` (SQLite, WAL). **New directory. `[D-1]`**

| Option | For | Against |
|---|---|---|
| **`~/.local/state/dots-factory/` (recommended)** | own lifecycle, own backup, own `locality.sh` allow-list entry, a corrupt factory db cannot hurt timetrack or overview | one more dir |
| `~/.local/state/dots-overview/` | one dir, existing writers | already 24 entries and 6 writers; its files are caches that get deleted on a bad day — the registry is not a cache |
| `~/.claude/ticket-desk/` | ledger lives there | under `~/.claude`, which Claude Code and herdr both rewrite |

The ledger itself moving is **L07 D1 / `[D-6]`**: recommend the ledger stays put (append-only,
proven, rotates at 2 MB) and new fields are additive. Two files, one key.

Concurrency: `PRAGMA journal_mode=WAL`, `busy_timeout=5000`, `BEGIN IMMEDIATE` for every write —
the exact pattern already chosen for timetrack `dbs.py` (`local:b2690e`).

### 3.2 Schema

```sql
-- identity
agents(agent_id PK, name, role, kind, project, work_id, owner,
       model, effort, parent_session, first_seen, last_seen, status)
sessions(session_uuid PK, agent_id, terminal_id, agent_session,
         kind, cwd, repo, started, ended, status,
         workspace_id, tab_id, pane_id,
         workspace_label, tab_label, pane_label,
         model, effort, budget_tokens, last_message, last_message_ts)
         UNIQUE(terminal_id, agent_session)
runs(run_id PK, session_uuid, agent_id, work_id, started, ended,
     status, source, tokens_in, tokens_out, tokens_cached, cost_cents)
leases(work_id PK, holder_agent_id, holder_session, acquired, ttl_s,
       renewed, released_at, takeover_by, takeover_ts)
mailbox(msg_id PK, from_agent, to_agent, work_id, intent, payload,
        reply_to, ttl_s, created, delivered_ts, read_ts, state)
approvals(approval_id PK, kind, work_id, requested_by, payload,
          state, decided_by, decided_ts, note)
aliases(src, dst, kind, ts, actor, PRIMARY KEY(src,dst))
names(name PK, agent_id, claimed, released)        -- name reuse audit
cursor(k PK, v)                                    -- herdr event cursor, boot generation
```

Indices: `sessions(agent_id)`, `sessions(pane_id)`, `sessions(status)`,
`agents(role)`, `agents(work_id)`, `leases(holder_agent_id)`, `mailbox(to_agent, state)`.

- **Identity key is `(terminal_id, agent_session)`**, never `w1:p1`. herdr ids reset to `w1` on
  server restart (X03 s3) — they are *current coordinates*, stored but never a key.
- `work_id` columns hold the **canonical** id (post-`ids.resolve`).
- **No timetrack row ever enters this db.** No human minutes, no clock events, no attendance.
  Constraint 2. `locality.sh` gets a rule asserting the factory db has no timetrack import.

### 3.3 Writers

| Writer | When | Writes |
|---|---|---|
| `dots-factoryd` (Python, one process, `[[startup]]` in our herdr plugin) | `events.subscribe` on the socket | `sessions` coordinates, `agents.status`, `runs`, lifecycle transitions |
| same daemon, reconcile loop | every 15 s idle / 60 s quiet, and always after `events_lost` | diff `herdr api snapshot` vs db; mark `dead`; re-stamp tokens |
| `dots-task declare/new/promote` | user or agent action | `agents.work_id`, `aliases`, `leases` |
| Claude hooks (`dots-track-hook`, `erp-track-hook`) | SessionStart/Stop, Subagent*, prompt | `sessions.model`, `last_message`, run boundaries |
| `dots-reg` CLI | explicit | `mailbox`, `approvals`, `leases` takeover |
| `launch.py --env` | headless / `pi` launches | `sessions` pre-row before the agent exists |

One daemon writes coordinates; everything else writes facts about itself. No two writers own a
column.

### 3.4 Surviving a herdr restart and `events_lost`

1. `cursor` keeps `herdr_boot` (server start time from `api snapshot`) and the last event seq.
2. A boot change invalidates every `workspace_id/tab_id/pane_id` in `sessions` — they are set
   to `NULL`, not deleted, and re-filled by matching `(terminal_id, agent_session)` from the
   fresh snapshot.
3. `events_lost` (the slow-subscriber disconnect, X03 s2) → reconnect, full snapshot, full diff.
   Events are an optimisation; the snapshot is the truth.
4. A session in the db but absent from two consecutive snapshots ≥ 90 s apart → `dead` (§9).

---

## 4. herdr token mirror

Written with `pane report-metadata <PANE> --source dots:factory`.

| Token | Value | Example | ttl |
|---|---|---|---|
| `fx_task` | canonical work id, short form | `T00899` | 6 h |
| `fx_hd` | HD ticket | `HD-nnnn` | 6 h |
| `fx_pj` | project slug | `proj-a` | 6 h |
| `fx_role` | role code | `impl` | 6 h |
| `fx_run` | current run id | `run_0123456789ab` | 1 h |
| `fx_model` | model alias, never a full id | `sonnet` | 6 h |
| `fx_owner` | the main agent this reports to | `main-rte` | 6 h |

7 keys of the 16-per-report budget, 9 spare. Every value ≤ 80 chars by construction.

- `seq` = unix milliseconds from the daemon, so a stale writer loses (X03 s3).
- **ttl always set.** A pane whose daemon died drops its tokens within 6 h and stops lying.
  Re-stamped on every reconcile (≤ 60 s), so a live pane never expires.
- Tokens are a **mirror, display-only**. Never read back as truth: capped at 80 chars and gone
  on restart.
- `agent.view.set` (socket-only) filters and sorts by `{"token": "fx_role"}` / `fx_task` — a
  native herdr sidebar per role or per ticket with no custom UI. The existing sidebar row
  config (`config.toml.tmpl:428`) changes `$ticket` → `$fx_task`.
- Public-repo rule: a token value is an id, a role or a slug. Never a company, host, person or
  ticket title. Constraint 1.

---

## 5. Session metadata record

What every agent publishes about itself, and who stamps it.

| Field | Stamped by | Notes |
|---|---|---|
| `session_uuid` | Claude hook stdin `session_id` | `gate.py:137` today |
| `agent_id` | daemon at `pane.agent_detected` | `agt_<8hex>` |
| `name` | daemon (generated, §2.5) → `agent rename` | the address |
| `role` | `launch.py --env DOTS_ROLE`, else `dots-task declare --role` | closed set |
| `kind` | launcher | `main` `worker` `pipeline` `headless` `local` |
| `parent_session` | `SubagentStart` hook / `--env DOTS_PARENT` | fixes L07 s8 "no parent link" |
| `owner` | launcher | which main agent it reports to |
| `work_id` | `dots-task declare` | canonical |
| `project` | `dots-task` (`--project`) | slug from `work.conf` |
| `model`, `effort` | SessionStart hook (env), `launch.py` | routing + budget |
| `started`, `ended` | hooks | — |
| `cwd`, `repo` | hook / snapshot | repo already on `session_start` (`erp-track-hook:101`) |
| `terminal_id`, `agent_session` | `herdr agent list` row | the identity key |
| `workspace_id/tab_id/pane_id` + their labels | daemon from snapshot | coordinates, nullable |
| `budget_tokens` | the budget domain | one line: estimate + spend |
| `status` | daemon (§9) | lifecycle state |
| `last_message` | the agent itself, one line (§7) | ≤ 200 chars |

### 5.1 Additive ledger fields (L07 D2 → `[D-2]`, recommend yes)

Add to each `activity.jsonl` row, dropped when empty as today (`erp-track-hook:106`):
`name`, `role`, `kind`, `model`, `parent`, `ws`, `tab`, `agent_id`.
Additive and ignored by old readers. This is what lets the zero-token archive and the cost
view join without the registry being alive.

### 5.2 Hook coverage gaps to close

| Gap | Today | Fix |
|---|---|---|
| `dots-track-hook` not on SubagentStart/Stop | subagents exist only in the ledger (L07 s3 note 2) | add both matchers; stamp `parent_session` + `agent_id` |
| `agent-claims` not on Stop/SessionEnd | release is inferred (L07 s3 note 3) | lease release on Stop (§8) |
| `agent-claims check` reads only `CLAUDE_SESSION_ID` | misses two env names (L07 s2 gap) | use `ids`/`task.py`'s 3-name order |
| headless skipped | `gate.py:65` `sdk` bypass | §10 |

---

## 6. Lookup API

One binary, Python, argv in / JSON out. `dots-reg`.

| Command | Answers |
|---|---|
| `dots-reg whoami [--json]` | my agent id, name, role, work id, lease, pane, budget line |
| `dots-reg find [--role R] [--task ID] [--name N] [--pane P] [--project P] [--status S] [--json]` | "who is on X", "where is Y" |
| `dots-reg where <name\|task>` | workspace/tab/pane + a ready `herdr` focus command |
| `dots-reg msg <to> --re <task> --intent <i> [--payload -]` | §7 |
| `dots-reg inbox [--mine] [--json]` | undelivered mailbox rows |
| `dots-reg lease <task> [--take] [--release]` | §8 |
| `dots-reg sweep [--dry-run] [--apply]` | §9 |
| `dots-reg migrate [--dry-run] [--apply]` | §2.8 |

Rules:

1. **Reads never write.** `find`, `where`, `whoami`, `inbox` open the db read-only.
2. `--json` is a stable contract: a list of records with the §5 field names. One schema, tested.
3. **gate.py Bash allowlist** gains `dots-reg` with read verbs only
   (`whoami find where inbox`), beside `dots-task` at `gate.py:93-108`. Write verbs stay gated,
   so an undeclared session cannot claim a lease or message anyone.
4. **QML never execs this for data.** The daemon writes
   `~/.local/state/dots-factory/state/agents.json` (atomic replace) and QML reads the file —
   same shape as `attention.json`/`now.json` today. The only argv exec is a user action
   (focus a pane, send a reply), and it goes through the one existing seam:
   `parts/CcState.qml` for cc, `Actions.qml` for overview (`cc-ui.sh:92`,
   `overview-ui.sh:110`). The "no `Process {` / no network in QML" rule (`cc-ui.sh:93`) stays
   intact — this spec needs no exception to it.

---

## 7. Messaging contract

### 7.1 Envelope

```json
{"msg_id":"msg_0123456789ab","from":"impl-t00001-x","to":"rev-t00001-x",
 "re":"TASK-0000-00000","intent":"review_request","payload":"<=2 KB text",
 "reply_to":"msg_...|null","ttl_s":7200,"created":"<iso>"}
```

`intent` is a closed set: `review_request` `question` `answer` `handoff` `status`
`blocked` `approval_request` `fyi`.

### 7.2 Transports, in order of preference

| # | Transport | When | Cost |
|---|---|---|---|
| a | `mailbox` row + a registry event | default, always | free, durable, survives both ends restarting |
| b | `herdr agent prompt <name> --wait` | only when the target is `idle` **and** not the focused pane | real tokens; wakes an agent |
| c | in-process Claude `SendMessage` | parent → its own subagent, same session | cheapest, but only inside one session |

Transport (b) guards, from the measured failure in herdr-projects (X03 s8 #6):
`agent prompt` merges with a half-typed draft. So: check `agent_status == idle`, check the pane
is not focused, hold a per-pane 30 s cooldown, and never prompt the user's `main` agents.
**May the daemon do (b) on its own, or only on a button press? `[D-5]`**

### 7.3 The rule that keeps this from becoming a chat room

> A handoff is a **state change on the shared ticket plus one HD comment** — not a conversation.

- Work moves by: lease release (§8) + ticket status + one `dots-link v1` HD comment.
- `mailbox` carries intent and a pointer, never the content of the work.
- A specialist replies **one line** into `sessions.last_message` (≤ 200 chars). That line is
  what the Agents panel and the router read. Long answers go in the ticket, the PR or the file.
- No broadcast. `to` is one agent or one role; a role fans out to at most 3, chosen by
  least-recently-messaged.

---

## 8. Leases, replacing derived claims

Today a "claim" is recomputed by replaying 5000 ledger lines on every call, with a 6 h live
window and a 3 h hold heuristic, and two near-simultaneous writes race (L07 s1b, s7).

### 8.1 Lease rows

| Column | Rule |
|---|---|
| `work_id` | PK — one holder per piece of work, enforced by the database, not a heuristic |
| `holder_agent_id`, `holder_session` | who |
| `acquired`, `renewed`, `ttl_s` | default `ttl_s = 3600`; renewed by any hook event from the holder |
| `released_at` | set on Stop, SessionEnd, task switch, or ticket Resolved/Closed |
| `takeover_by`, `takeover_ts` | explicit, audited — replaces `takeover.txt` (which stays readable for one release) |

Acquire = `BEGIN IMMEDIATE; INSERT ... ON CONFLICT DO UPDATE WHERE released_at IS NOT NULL OR
renewed < now - ttl_s;` — one statement, no race.

### 8.2 Compatibility

`agent-claims` stays as the front end: `list`, `check`, `hook`, `pretool` keep their argv and
their output shape, and read `leases` instead of replaying the ledger. The SubagentStart banner
the user already sees ("IN PROGRESS BY OTHER AGENTS") keeps working unchanged.

**PreToolUse budget:** one indexed `SELECT` on `leases` + one on `aliases`. Read-only, WAL,
no replay. Target < 10 ms; today's path reads 5000 ledger lines. Fail open on any error, as
today (`gate.py:296`). `[D-3]`

---

## 9. Lifecycle and cleanup

### 9.1 States

```
created ──► working ──► idle ──► archived ──► (row kept, 90 days)
   │           │          │
   │           ▼          ▼
   │        blocked     dead
   └────────► done ───► archived
```

| State | Entered when |
|---|---|
| `created` | `pane.agent_detected` |
| `working` / `idle` / `blocked` | `pane.agent_status_changed` |
| `done` | Claude `Stop` with the lease released |
| `idle → archived` | idle ≥ N min **and** no lease held (default N = 45, configurable) |
| `dead` | absent from two snapshots ≥ 90 s apart, or `pane.exited` with no later event |
| `archived` | after the summary row is written |

### 9.2 Cleanup rules

1. **Close only objects the ledger says we created.** A workspace, tab, pane or worktree with
   no creating row is listed, never touched. (herdr-projects' sweep model, X03 s7 #6.)
2. `worktree remove` **refuses a dirty tree** — herdr already does; we never pass `--force`.
3. A `dead` session is summarised into the ledger **with zero Claude tokens**: a Jinja template
   filled from registry facts, optionally two lines from `llm` (`qwen3-coder:30b`) behind a
   deterministic check (≤ 400 chars, no id or URL absent from the facts block, else fall back
   to the first PR title). X06 s6.
4. Sweep is `--dry-run` by default, caps at **10 objects per pass**, and honours a **grace
   window** (nothing younger than 30 min).
5. Never swept: the focused workspace, any pane with a live lease, any `main` agent, anything
   under a worktree another agent is building in.

### 9.3 The user-visible cleanup report

One card in the Agents panel plus one line in the daily report:

```
CLEANUP · 4 archived · 2 worktrees removed · 1 refused (dirty) · 3 left alone (not ours)
  T00899 impl-t00899-ruleset-eval   idle 51m   archived, summary in ledger
  l0ca662 rev-l0ca662-close-tab     dirty      refused: 3 uncommitted files
```

No notification unless something was **refused** or a `main` agent died.

---

## 10. Headless and `pi` runs

Today `CLAUDE_CODE_ENTRYPOINT` starting with `sdk` skips the gate entirely (`gate.py:65`) and
`dots-track-hook` drops them (`:35`), so headless work is invisible.

| Change | Detail |
|---|---|
| Register before launch | `launch.py --env DOTS_TASK_DECLARE=<id> DOTS_ROLE=<role> DOTS_PARENT=<sess> DOTS_KIND=headless` writes a `sessions` pre-row; the hook fills the uuid when it arrives |
| Scope the bypass, don't delete it | `sdk` entrypoint keeps skipping the **Stop LLM check** and the interactive deny text (a headless run has nobody to ask), but it **no longer skips registration or the lease**. A headless run with no `DOTS_TASK_DECLARE` is refused at launch, not at tool time. `[D-9]` |
| `pi` on Ollama | `herdr agent start <name> --kind pi --pane <id> -- --provider ollama --model qwen3-coder:30b`, name from §2.2 with `role=impl`, `fx_model=qwen3-coder`. Its own pane so the user can watch it (memory: local harness runs get a pane) |
| Local-model output | registered like any run, and still subject to "never reaches a commit or the cluster without a deterministic check" |

---

## 11. Enforcement (local only, no CI)

| # | Gate | What it asserts |
|---|---|---|
| 1 | **new `tests/names.sh`** | the §2.6 vectors exactly; every generated name matches the herdr regex; `ids.py` is the only file containing the id regexes (a grep for the task-id regex finds one source file plus tests); fixtures are generic (`TASK-2000-*`, `proj-a`) |
| 2 | `tests/all.sh` | picks `names.sh` up automatically (`all.sh:30`). It renders nothing, so it goes in the **parallel** lane, **not** the serial list at `all.sh:73` |
| 3 | `tests/lint.sh` | **new rule**: no company, cluster, host, person name and no dotted quad across `home/private_dot_config/quickshell/` and `docs/` — today the company rule covers 4 scripts (L15 s3). This is L15 D7. `[D-10]` |
| 4 | `tests/lint.sh` | **new rule**: a salary-shaped literal nowhere in the render (L15 notes there is no such rule today) |
| 5 | `tests/expected-targets.txt` | one line per new rendered file: `dots-reg`, `dots-id`, `dots-factoryd`, the plugin manifest. `x` for the executables |
| 6 | `keybind-help.sh` | rows for the new keybinds (capture, jump-to-agent, cleanup report); the removed otter/menu binds come out in the menus domain |
| 7 | `locality.sh` | allow-list entry: `dots-factoryd` may open the herdr unix socket and nothing else; assert no timetrack import in the factory package |
| 8 | pre-commit | L15 D6 / `[D-11]`: add a `pre-commit` running `tests/lint.sh` + `tests/names.sh` (both fast, render-free) so an agent that only commits locally is still linted. Push keeps the full `tests/all.sh` |
| 9 | `docs/shell/specs/` | the Agents panel spec is its own file; `cc.md` is capped at 60 lines and has 14 left (`cc-ui.sh:111`) |

---

## 12. Degradation — nothing blocks the user

| Failure | Behaviour |
|---|---|
| Registry db missing or corrupt | every consumer falls back to `herdr api snapshot` + the ledger, exactly as today. `dots-reg find` prints a `degraded: snapshot-only` header. The shell, the gate and Claude all keep working |
| Daemon not running | no token stamping, no lifecycle transitions. `dots-reg` reads the snapshot live. A banner in the Agents panel, no popup |
| herdr socket lost | daemon retries with backoff (1s → 30s cap); CLI uses the last state file and marks it stale with its age |
| herdr down entirely | ledger + `declared/` still answer "what am I on". Coordinates are unknown, and shown as unknown rather than guessed |
| Hook timeout | fail open, exit 0, no output — the existing rule (`gate.py:10-13`, `dots-task-hook:19` 4.6 s) |
| Lease db locked | `busy_timeout=5000`, then fail open: PreToolUse allows the call and logs `lease_unknown`. A gate that blocks on a lock is worse than a double-claim |
| Kill switches | `DOTS_FACTORY=off`, `~/.config/dots-work/factory-off`, matching the existing `DOTS_TASK_GATE` / `AGENT_CLAIMS=off` pattern |

> Fail open is not a nicety here. A registry that can wedge a shell is a registry the user turns off.

---

## 13. Decisions for the user

Recommended option first in each row. Nothing below is applied without approval.

| # | Decision | Options | Recommend |
|---|---|---|---|
| `[D-1]` | Registry location | **new `~/.local/state/dots-factory/`** · existing `~/.local/state/dots-overview/` | dots-factory: own lifecycle, own backup, cannot corrupt overview caches |
| `[D-2]` | Ledger fields `name role kind model parent ws tab agent_id` (L07 D2) | **add, additive** · leave as is | add: old readers ignore unknown keys; this is what makes the zero-token archive joinable |
| `[D-3]` | Leases vs derived claims (L07 D3) | **lease table, `agent-claims` stays as the front** · keep replaying the ledger | lease: the 3 h hold is a heuristic and races; a PK is not |
| `[D-4]` | Name space (L07 D4) | **role+id+slug grammar (§2.2), star name demoted to cosmetic** · widen the 256 words · add a pane suffix | grammar: the name must *say* what it is, not just be unique |
| `[D-5]` | May `dots-factoryd` `agent prompt` on its own? (X03 D2) | **yes, only into an `idle`, unfocused, non-`main` pane, 30 s cooldown** · only on a button press · never | guarded yes: without it, pipelines need the user |
| `[D-6]` | Move the ledger dir (L07 D1) | **keep `~/.claude/ticket-desk/`, add fields** · move under `~/.local/state/` | keep: proven, rotating, append-only; the move buys nothing the registry does not already give |
| `[D-7]` | herdr layout per task (X03 D3) | **one tab per task inside a project workspace** · one workspace per task | tab: 13 workspaces already; one per task gives ~40 and the user holds the map again. Worktree-backed threads stay workspaces |
| `[D-8]` | Registry SQLite + token mirror vs tokens only (X03 D1) | **SQLite + `fx_*` mirror** · tokens only | tokens are 80 chars, 32 per pane, and gone on restart — a mirror, never a store |
| `[D-9]` | The `sdk` headless bypass (L07 D5) | **scope it: keep the Stop-check skip, require registration + lease** · remove entirely · leave as is | scope: headless must be visible, but a headless run has nobody to ask |
| `[D-10]` | Company-name lint across the QML tree and `docs/` (L15 D7) | **add the rule** · leave per-suite greps | add: the gap is real; four scripts are covered today |
| `[D-11]` | Pre-commit gate (L15 D6) | **add `lint.sh` + `names.sh` on pre-commit** · push-only as today | add: both are render-free and fast; agents that only commit locally are ungated today |
| `[D-12]` | Keep `herdr-projects` as the hierarchy engine (L06 D3) | **not decided here** — this spec only stops depending on its names | defer to the herdr/orchestration domain |

---

## 14. Open and unverified

1. Workspace, tab and pane **label length and uniqueness limits** are undocumented. Verify on a
   `herdr --session lab` server before enforcing §2.2. (X03 s10 #1)
2. `[[events]]` hook timeout, ordering and concurrency are undocumented — hence one long-lived
   subscriber rather than per-event spawns. (X03 s4)
3. `pane.exited` carries no cwd and no exit code, so the `created` row must already hold the
   pane→session map. Whether `pane.closed` always follows is untested. (X03 s5)
4. Installed herdr is `0.9.3`, docs are `0.9.5`. Re-check before building on any newer field.
5. Linear branch/PR magic-word grammar did not render during research — do not enforce it. (X06)
6. `tests/expected-commands.txt` has no confirmed reader; treat it as possibly dead. (L15 s6)
