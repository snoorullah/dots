# D05 — Agents panel: the whole factory in one tab

> One tab. Blocked first. Nothing to refresh. PR1 changes the screen.

PLAN ONLY. Nothing built. Builds on `domains/00-conventions.md`.
Every `[D5-n]` is a decision for the user; table at §12. Revision 2 — see §14.

---

## 0. The outcome, in ADHD terms

| In five seconds the tab says | Where it comes from |
|---|---|
| **What is blocked** | blocked rows sort to the top, always. **This is PR1.** |
| **Who is doing what** | one list, grouped by ticket, one shape |
| **What it costs** | 1 card: today's spend vs today's limit, `?` when unknown |
| **What wants me** | 1 card: pending approvals; `a` answers the row under the cursor |
| **Is anything lying to me** | one age, one degraded line, `?` never `0` |

What goes away: the `/desk` mod, the `/desk refresh` model run, three Artifacts.
What never goes away: the ledger writer, the claim lock, the Task↔HD pair map.

**Not in v1:** the Org tree `[D5-6]`, bar heartbeat badges (§6.3), `reassign`.

---

## 1. Today (verified, file:line)

### 1.1 The three things being replaced

| Path | Fact |
|---|---|
| `~/.claude/dev-mods/8dbbb477-6f82-47c8-a831-e0c31a785342/ticket-desk` | mod v0.2.0, `hooks/register.tsx` 609 lines + `model.ts` 350, 6 tabs (`register.tsx:47`) |
| `/desk refresh` | `~/.claude/ticket-desk/REFRESH.md`, a full unmetered model run; writes `snapshot.json` (20 KB, 2026-12-04 00:32) then republishes |
| Artifact `9a61JVzAe2BshaxZdJ2VjU` | Ticket Desk, updated 2026-12-03. Family: `G8BniZYQGM43D9cK4PL4BX` (Ticket Map), `3cR1L6kNPuWYKkj62gCmf4` (Open Ticket Triage) |

### 1.2 What the panel inherits

| Input | Live size | Cite |
|---|---|---|
| ledger `~/.claude/ticket-desk/activity.jsonl` | 5,273 lines / 1.2 MB, rotates at 2 MB | `erp-track-hook:60-61` |
| `agent-metrics.json` | 35 KB, `ts` seconds old. Carries `byAgent` **human** seconds | `agent_metrics.py:1-24`, `activity.py:63` |
| `mirror.json` | 278 KB, 668 ERP refs — **637 in state `gone`** | L08 s4.5 #2 |
| `herdr agent list` | 16 agents, 2 working, 14 idle | `agent-metrics.json.live` |
| `agent-claims list --json` | derived, replays 5,000 ledger lines per call | `agent-claims:99-100` |
| `F/state/budget.json` | **D06 writes it.** level, remaining, `dayUsd`/`weekUsd` | D06 §2.6 |
| `F/state/spend-gauge.json` | **D06 writes it.** < 400 B, the bar's spend ring | D06 §2.6, §11 |

`F` = `~/.local/state/dots-factory`, `S` = `~/.local/state/dots-overview`.

### 1.3 The Control Centre seam

| Fact | Cite |
|---|---|
| Agents page: 168 lines, columns STATE/FOR/AGENT/WORKING ON/LAST, one verb (`Open`), live `/` filter | `pages/AgentsPage.qml:48-93`, `cc-ui.sh:246` |
| Agents page rows come from **`Q.agentRows(all, Feed.nowDoc.agent, …)`** — the attention/queue feed | `CcState.qml:116-118` |
| `CcState.qml:48-69` is the **`agent-metrics.json` reader**, used by Time > Agents and the page's *cards* only (`AgentsPage.qml:27,162`) | `CcState.qml:48-69` |
| Time > Agents: 372 lines, reads `agent-metrics.json`, can only jump | `pages/time/AgentsTab.qml:1-13` |
| `SUBS` has 10 entries, `agents` is last | `js/Metrics.js:11-12` |
| `PAGE_ACTIONS.agents` = `o` **and `t` → Time, Agents tab** | `js/Keys.js:46` |
| `PAGE_ACTIONS["time/agents"]` = `o` only | `js/Keys.js:50` |
| **Every exec must be an argv array in `CcState.qml`** | `tests/cc-ui.sh:92` |
| **No shell, `Process {`, `StdioCollector`, network in cc QML** | `tests/cc-ui.sh:93` |
| `cc-ui.sh:95` company-name grep covers `modules/cc`, `specs/cc.md`, `tests/cc-ui.sh` | `tests/cc-ui.sh:95` |
| `docs/shell/specs/cc.md` is 60 lines, capped at 60. `cc-agent-metrics.md` is **74 and uncapped** | `cc-ui.sh:111-112`, `wc -l` |
| `cc-ui.sh` has **162 scenes**, one-at-a-time `ui` lane, 60 s render timeout each | `grep -c '^scene'`, `all.sh:73-78` |
| `Ui.toggleCc(tab)` exists; there is no "select this row" | `services/Ui.qml:26-30`, `ipc/Ipc.qml:144-153` |

> **Correction (was wrong in rev 1).** The page and Time > Agents do **not** share one row reader.
> They share the *metrics* reader. A3-era "inherit the reader" was false: the Live list **replaces**
> `Q.agentRows` wholesale. §7.1 row 13 names the consumers that follow.

> The spec cap is **file-specific**: only `cc.md` is capped today. The `cc-agents.md` budget below
> is a cap **D05 chooses to add**, not one it inherits. Conventions §11 #9 says `cc.md` "has 14
> left" — that is stale; it is at 60. One-line correction to conventions, owned by A1.

---

## 2. Feed contract — `agents.json`

### 2.1 Where, who writes it, and how it is protected

`~/.local/state/dots-factory/state/agents.json` — **the name D01, D02, D04 and D12 already use.**
Rev 1 renamed it to `factory.json`; that forked the contract. Reverted.

| Rule | Value |
|---|---|
| Permissions | dir `0700`, file `0600`, atomic replace **preserving mode**. Same as D06 §2.6 |
| Producer | **exactly one**: `dots_overview/factory.py`. No second implementation, ever |
| Cadence | **on change, debounced 250 ms; reconcile 15 s / 60 s** — D04 §8.1's numbers, adopted |
| Callers | `dots-overview factory` (fast cycle) today; `dots-factoryd` later calls the *same module* |
| Redaction | a producer-side pass over `last.line`, `feed[].text`, `asks[].text` before write |

**One producer, always.** `dots-factoryd` (A7) changes **when** the file is written, never **what**
writes it. There is no `gen` field, no stand-down rule, no `registry-missing` dual path. If the
daemon is not ready, A7 is simply a timer. Two producers for one file is a permanent dual-write
trap and the exact "is anything lying to me" failure the panel exists to prevent.

**Redaction pass**, before write, over every free-text field:

| Dropped | Pattern |
|---|---|
| bearer tokens | `Bearer\s+\S+` |
| provider keys | `ghp_`, `github_pat_`, `sk-`, `AKIA`, `ASIA` |
| long opaque runs | base64/hex ≥ 32 chars with no space |
| anything `work.conf` lists | the private host/company/person list, hand-copied, never in the repo |

A dropped span becomes `[redacted]`. The envelope carries `redacted: n`. `check.py` gains
`factory-perms` (mode + dir mode) and `tst_factory.qml` gains a redaction case. Both are **A1**
deliverables, not later ones.

> Why it matters: `last.line` is copied from `sessions.last_message`. An agent's last line can
> carry a key, a password or a customer name, and it renders in the panel.

### 2.2 Envelope — v1 is thin and grows field by field

```json
{"v": 2, "ts": 1764800000,
 "staleSec": 31, "degraded": null, "truncated": 0, "redacted": 0,
 "nodes": [],
 "running": [], "paused": [], "done": [], "budget": {},
 "limits": {"dayUsd": 40.0, "weekUsd": 200.0, "src": "d06"},
 "cards": {"agents": {"working": 2, "idle": 13, "blocked": 1},
           "inProgress": 4, "spendToday": {"usd": 18.4, "pct": 46}, "approvals": 2},
 "runs": [], "feed": [], "cleanup": {}}
```

**PR1 writes `v`, `ts`, `staleSec`, `degraded`, `nodes[]` and the three derived views. Nothing
else.** `cards`, `runs`, `feed`, `cleanup` arrive in A3, and A3 also changes the screen. Nothing
merges that only a later PR can display.

| Field | Rule |
|---|---|
| `staleSec` | **one** number: the age of the **worst** input. One clock, one banner line |
| `degraded` | **one short string or `null`**, rendered as one banner line. Not a closed 7-code set |
| `running` / `paused` / `done` / `budget` | **derived views over `nodes[]`**, emitted for D02 §7 compatibility. D02's reader needs no change |
| `limits` | **read through from D06's `budget.json`.** Never recomputed here. `src` is `d06` or `none` |
| `spendToday.pct`, `spend.pctOfLimit` | **computed by D06's module**, copied in. The panel contains no limit arithmetic |
| `v` | `2` (rev 1's `v:1` + the shape D02 already specifies). The panel refuses a higher `v` with one line |

Per-input clocks (`herdr`/`ledger`/`metrics`/`erp`/`spend`) are **split out only when a specific
number is observed lying.** That removes ~half the rev-1 scene matrix without weakening the one
rule that prevents a wrong decision: `null`, never `0`, for unknown money.

### 2.3 Field map — every key a sibling domain reads

One owner per key. This is the table rev 1 was missing.

| Key | Read by | Lives at | Owner |
|---|---|---|---|
| `running[].{name,role,work_id,status,pane,last_message}` | D02 §7 popovers | derived view over `nodes[]` | D05 producer |
| `running[].asks[].{ask_id,text,options[]}` | D02 Allow/Deny (`D02:437`) | `node.asks[]`, verbatim | D04 registry → D05 copies |
| `paused[]`, `done[]`, `budget{}` | D02 §7 | derived views | D05 producer |
| `status` for `x-dots-agent` | D01 `agent_blocked` (`D01:246`) | `node.status` | D05 producer |
| `status` leaves `working` | D01 "until \<agent\> finishes" (`D01:302`) | `node.status` | D05 producer |
| blocked agents list | `dots-notif compile` (`D01:172`) | `nodes[]` where `status == blocked` | D05 producer |
| lifecycle, coordinates, `fx_*` | D04 §8.2 writer | `node.jump`, `node.status` | **D04 registry** |
| `limits`, `spendToday`, `spend.*`, `pctOfLimit` | D05 cards | copied from D06 `budget.json` / `spend-gauge.json` | **D06** |
| file existence gate | D12 milestone 2 (`D12:606`) | the file | D05 producer |

**Reader/writer direction, resolved.** D04 §8.3 says `dots-overview`'s `api snapshot` poll
*becomes a read of* `agents.json`. D05 A1 makes `dots-overview` the *writer*. Both hold, in order:

```
A1 (no daemon):  dots-overview factory.py ── writes ──► agents.json ──► QML
A7 (daemon up):  dots-factoryd ── calls factory.py ── writes ──► agents.json ──► QML
                 dots-overview herdr.py ── stops polling, reads ──► agents.json   (D04 §8.3)
```

The poll in `dots_overview/herdr.py:23-45` is retired by **A7**, not A1 — one module writes, every
other reader reads the file. This is an **amendment note to D04 §8.3**, not a decision: the
direction D04 states is the A7 end state, and A1 is the interim.

### 2.4 Node (flat array, `parent` pointer, depth ≤ 5)

```json
{"id": "agt_0123abcd", "kind": "agent", "parent": "proj-a", "kids": 2,
 "name": "impl-t00001-evaluate-uat-r", "label": "impl · evaluate uat ruleset",
 "role": "impl", "status": "blocked", "why": "waiting on approval apr_01",
 "blockers": [{"kind": "approval", "id": "apr_01", "since": 1764796400}],
 "asks": [{"ask_id": "ask_01", "text": "may I push to the branch?", "options": ["allow", "deny"]}],
 "work": "TASK-0000-00000", "hd": "HD-nnnn", "project": "proj-a",
 "spend": {"todayUsd": 4.2, "weekUsd": 11.8, "tokens": 82000000,
           "estUsd": 6.0, "pctOfEst": 70, "pctOfLimit": 11},
 "mins": {"agent": 74},
 "worktree": {"path": "…", "dirty": 0, "lease": "held"},
 "last": {"ts": 1764796400, "ev": "prompt", "line": "waiting on the schema answer"},
 "jump": {"arg": "impl-t00001-evaluate-uat-r", "pane": "w4:p1"},
 "links": [{"system": "gh", "ref": "gh:org-a/repo-a#7"}],
 "verbs": ["jump", "answer", "pause"],
 "stale": false}
```

| Field | Rule |
|---|---|
| `kind` | closed set: `org` `project` `pipeline` `agent` `session`. A ticket is an **attribute** (`work`), never a node |
| `status` | closed set: `working` `blocked` `waiting` `review` `idle` `dead` `paused` |
| `why` | ≤ 80 chars, present whenever `status` is not `working` or `idle` |
| `asks[]` | verbatim from the registry (D02:437). Empty → D02 renders no Allow/Deny. **Added in rev 2** |
| `spend.*Usd` | **`null`, never `0`, when unknown.** The panel renders `?`. Values come from D06 |
| `mins.agent` | agent minutes only |
| **`mins.human`** | **absent from this file.** See §2.5 |
| `worktree.dirty` | uncommitted file count. The verb gate in §4.3 reads it |
| `last.line` | from `sessions.last_message`, ≤ 200 chars, **redacted** (§2.1) |
| `jump.arg` | what `dots-jump` takes. `pane` is display only |
| `verbs` | the producer says what is *possible*; the panel says what is *offered* (§4) |

### 2.5 Human minutes — read at display time, never written here

The user asked to see "how many tokens and how much time (agent and human both)". Rev 1 joined
timetrack into the state file. That put a timetrack-derived number one careless export field away
from leaving the machine, against memory `timetrack-rebuild-plan`.

| Rev 1 | Rev 2 |
|---|---|
| producer joins timetrack → `mins.human` in `factory.json` | the **Cost sub-tab** reads human seconds from `agent-metrics.json` `byAgent` (`activity.py:63`), at display time, in the existing reader (`CcState.qml:48-69`) |

That path already exists and already stays local. `agents.json` carries **no timetrack-derived
field, by contract**, stated in `docs/contracts/agents-json.md`, and `check.py` asserts the key
`mins.human` is absent. Any future export (`[D5-1]`) is an allow-list, and `mins.*` is barred by
name with a test.

Open item §13 #4 is **closed**: the read path is `local_tt.py:1-25` (`file:…?mode=ro`, in-process,
same package) and `activity.py:63`. Minutes only, in memory, never into `registry.db` or `spend.db`.

### 2.6 Honest status — derived in **one** place

> `working` **only** while an open `runs[]` row names that agent. A pane that exists is not work.

```
paused  ← agents.status = paused
dead    ← absent from two snapshots ≥ 90 s apart
blocked ← blockers[] non-empty
waiting ← an approval or a question is pending on the USER
review  ← lease held, work in review
working ← an open run row
idle    ← everything else
```

**The producer is the only place `status`, `why` and rollups are computed.** `cc/js/Factory.js`
does flatten, sort by the §3.3 order, and rendering of `?` / stale marks — **nothing derived.**
Rev 1 had the ladder in Python *and* in JS; two implementations of the honest-status rule drift,
and the whole point is that the panel never invents a status. The derivation tests live in the
producer's pytest, not in `tst_factory.qml`. (Constraint 5: logic in Python.)

**What this fixes, exactly** — rev 1 overclaimed:

> This removes agents that **look** busy but are not. Offering the user something to do when
> everything is **genuinely** running is **D01 + D03's** job (free-window state, D12 `P1`), not
> this panel's. See `D01` attention surface and `D03` day plan. The panel does not offer work.

### 2.7 Size and versioning

| Rule | Value |
|---|---|
| Size cap | warn 256 KB, hard 512 KB. Over it: drop `feed` to 10, then collapse `session` nodes, then set `truncated: n`. Never truncate a `blocked` node |
| Node cap | 400. Nodes beyond it roll into `truncated` on their parent |
| Stale mark | one: `staleSec > 90` → the banner line and every row greys |
| Versioning | `v` integer; a higher `v` gets one line, no partial render |
| Contract files | `docs/contracts/agents.schema.json` + `docs/contracts/agents-json.md` (~45 lines) |

---

## 3. Panel IA

### 3.1 Two sub-tabs, keys `1 2`

| # | Sub-tab | Answers | Default? |
|---|---|---|---|
| 1 | **Live** | what is blocked, who is doing what, what it costs | **yes** |
| 2 | **Cost** | what it cost (the migrated Time > Agents page, unchanged) | no |

**Org is not in v1.** It cost collapse/expand keys, roll-up badges, depth-5 trees, a truncation
display rule and 4 of 22 scenes, to answer a question asked rarely, while Live answers the one
asked every five seconds. §0 promised "one tab"; three tabs and thirteen keys was the
dashboard-to-tend failure mode.

The hierarchy the user asked for still ships, at near-zero maintenance: a **zero-token Jinja
render of `agents.json`** into `docs/factory-org.md`, regenerated on demand by
`dots-overview factory --org`. `[D5-6]` asks whether that is enough or the tab gets built later.

### 3.2 Live, top to bottom

```
┌ agents live ──┬ in progress ──┬ spend vs limit ─┬ pending approvals ┐
│ 2 working     │ 4             │ $18.40 · 46%    │ 2                 │
│ 13 idle 1 blk │ 3 with a PR   │ limit $40/day   │ oldest 3 h        │
└───────────────┴───────────────┴─────────────────┴───────────────────┘
TASK-0000-00000 · evaluate uat ruleset                        (grouped by ticket)
 ! impl-t00001-evaluate-uat-r   approval apr_01     3 h   [a answer] [Enter detail]
   lead-t00001-plan             working            14 m   [o] [p]
l0ca662 · close tab
 ? rev-l0ca662-close-tab        asked you a thing  22 m   [a] [o]
LIVE RUNS  (up to 4)
 run_0123…  impl-t00001  sonnet  8.2 M tok  $4.20  "waiting on the schema answer"
CLEANUP  4 archived · 2 worktrees removed · 1 refused (dirty) · 3 left alone
ACTIVITY  (40, attributed)
 10:04  impl-t00001  pushed   gh:org-a/repo-a#7   "ruleset eval"           [j]
```

PR1 ships the **list only** — blocked-first, grouped by ticket, no cards, no runs, no cleanup, no
feed. It replaces the 168-line `AgentsPage.qml` columns on day one.

### 3.3 Sort and grouping, always

```
blocked (oldest blocker first)
  → waiting on you (oldest first)
  → review
  → working (oldest run first)
  → idle
  → paused
  → dead
```

No user-selectable sort. **Grouped by ticket (`node.work`), always.** One list shape, learned once.

`g` is **deleted.** Rev 1 said "no user-selectable sort, one order" and then handed back a 4-state
grouping toggle that changed the whole list shape, persisted nowhere, and multiplied every list
scene by four. "Who's working on what" is the user's own framing, and that is `work`.

### 3.4 Cost — the migrated Time > Agents

`pages/time/AgentsTab.qml` moves to `pages/agents/CostTab.qml`, **component unchanged**. It
already takes `parsed`, `titles`, `liveRows` as properties (`AgentsTab.qml:16-20`), so this is a
re-parenting, not a rewrite. `[D5-5]` Human minutes per agent render here (§2.5).

**Sequencing:** PR3 adds a Close sub-tab, taking `SUBS` to 11. Removing `agents` lands it at 10.
A2 rebases on PR3; it must not race it. The full removal surface is §10.1 — it is not one line.

### 3.5 Keys (`cc/js/Keys.js`, rows added to `docs/shell/specs/cc-keys.md`)

**Safety rule, enforced by a test:** no destructive verb key is the shift-variant of a
non-destructive one, and no irreversible verb is a list-level key.

| Key | Live | Cost | Class |
|---|---|---|---|
| `1 2` | sub-tab | sub-tab | none |
| `j k` | row | row (today) | none |
| `/` | filter (**kept — it is live today**, `cc-ui.sh:246`) | — | none |
| `o` | jump to pane | jump (today) | none |
| `a` | answer | — | agent |
| `p` | pause (reversible) | — | agent |
| `Enter` | **open row detail** | jump | none |
| `X` | kill (two-press, dirty-refused, no `x` neighbour) | — | agent |
| `[ ]` | — | period | none |

Removed from rev 1: `A` approve, `x` kill, `R` reassign, `g` group, `h l H L` collapse.

| Was | Now | Why |
|---|---|---|
| `a` answer / `A` approve | **approve/reject only from an approval detail view, on `Enter`** | a mis-shifted `a` approved whatever row the cursor was on. The approve path's first press was the same finger |
| `x` kill | `X`, with **no `x` binding at all** | `x` on a fast-skimmed list, one slip from nothing |
| `R` reassign | **out of v1** | least reversible verb in the design, and it can hand a worktree to a second holder |

`check.py` gains **`verb-keymap`**: for every destructive verb key `K`, assert `K.lower()` is
unbound or also destructive, and assert no `gate: human|agent` verb appears in a list-zone key map
other than `a`, `p`, `X`.

New: `AGENT_SUBTABS = [["live","Live"],["cost","Cost"]]`, plus `PAGE_ACTIONS["agents/live"]` and
`["agents/cost"]`.

---

## 4. Row verbs → the D02 verb registry, for real

Rev 1 was titled "→ the D02 verb registry" and then defined seven `dots-reg` argv rows that were
absent from it. Rev 2 puts them **in** it.

### 4.1 Where they live

Every verb is an entry in **`Q/modules/common/Verbs.js`** (D02 §2.1) with `id, label, key, icon,
argv, store, gate, rule, off, needs`, and routes through **`dots-act`** (D02 §4.1), which
validates the verb server-side. QML never calls a `dots-reg` *write* verb.

| Verb | argv | `gate` | Confirm | Reachable from IPC? |
|---|---|---|---|---|
| `jump` | `dots-jump $arg` | `none` | no | yes |
| `answer` | `dots-act answer --agent $name --re $work --text-file $f` | `agent` | no — this is the user talking | **no** |
| `approve-once` / `deny` | `dots-act grant --agent $name --ask $askid --once` / `dots-act deny …` | `agent` | detail view + `Enter` | **no** |
| `pause` | `dots-act pause --agent $name` | `agent` | no (reversible) | **no** |
| `wake` | `dots-act wake --agent $name --reason on_demand` | `agent` | two-press, **budget-gated** (§4.4) | **no** |
| `kill` | `dots-act kill --agent $name` | `agent` | two-press, **dirty-gated** (§4.3); a `main` agent needs a third | **no** |
| `reassign` | — | — | **not in v1** | — |
| `raise limit` | not here — the spend card links to the D06 page | — | — | — |

D02 §2.1's standing rule applies unchanged: **`gate` in (`human`,`agent`) runs only from a real
mouse or key press inside a focused CC/popover.** Not from `dots.cc`, not from a timer, not from an
agent. These rows take `dots-act`'s closed set from 20+2 to 20+8.

Adding these to conventions §6's command table is a **proposed amendment** (A4): `parity` (read),
`approve`, `pause`, `wake`, `kill` (write, gated). Reads stay in the `gate.py` allow-list; writes
stay out (conventions §6 r3).

### 4.2 Text never travels in argv

`--payload -` (rev 1) was unimplementable: `cc-ui.sh:92` forces a bare argv array via
`execDetached([...])` and `:93` bans `Process {` / `StdioCollector`, so cc QML cannot write a
child's stdin. The only fallback — inlining the typed text as an argv word — puts the user's
message in `/proc/<pid>/cmdline` and in any `ps` output.

D02 already solved this (D02 §2.3). Reuse it verbatim:

```
$XDG_RUNTIME_DIR/dots-act/<uuid>.txt     mode 0600, dir 0700, written by the QML FileView
dots-act answer --text-file <path>       dots-act reads, acts, unlink()s
```

`cc-ui.sh` gains a check: **no verb argv contains free text** — every argv word matches
`^[A-Za-z0-9_:./=-]+$` or is a known `$`-placeholder.

### 4.3 Destructive verbs ask the worktree first

Conventions §9.3's cleanup path already refuses a dirty worktree and reports
`refused: 3 uncommitted files`. The panel's own verbs apply the same check:

| Verb | Gate | Wording |
|---|---|---|
| `kill` | `node.worktree.dirty > 0` → **refused** | `refused: 3 uncommitted files` (§9.3's exact wording) |
| `kill` forced | a **third** press that names the count | `kill and lose 3 files` |
| `reassign` | out of v1; when it returns: previous lease released **or** worktree clean, never two live holders | — |

Scenes: `act-verb-kill-dirty-refused`.

### 4.4 Spending verbs fail **closed**

Rev 1 refused `reassign` over budget but let `wake` start a model run with only an estimate shown,
and in the `no-limits` / `no-spend` state there was no ceiling at all. Constraint 6 and the brief's
throttling requirement were both unmet.

| State | Behaviour |
|---|---|
| projected spend crosses `limits.dayUsd` / `weekUsd` | `wake` is **refused**, with the number: `$41.20 of $40.00 today` |
| `degraded` names `no-limits` or `no-spend` | **every spending verb greys**, reason `no limit data — spend verbs disabled` |
| override | exists **only** as an explicit user decision — none today. It is not a hidden third press |

Scenes: `agents-verb-overbudget`, `agents-verbs-nolimit-disabled`.

### 4.5 Approvals: never from a list row

`A`-twice on a row whose only context was `why` (≤ 80 chars) and a blocker id was informed-consent
theatre. The user could approve a diff, a push or a cluster write with no idea which.

```
Enter on an approval row  →  row detail: what will run, which repo/ticket, blast radius
                             (payload sourced from the D04 approvals queue)
                             Enter = approve · d = reject · Esc = back
payload cannot be rendered →  "payload unavailable — approve in the queue"
                             NOT approvable from the panel
```

Scenes: `agents-approve-detail`, `agents-approve-nopayload`.

Two-press, where it survives (`X` kill, `wake`) = the button relabels to `Confirm kill` for 4 s,
then reverts. No modal (`lint.sh:63-109` guards modals; this avoids the class).

---

## 5. Module vs tab — extend `cc` `[D5-3]`

| Option | For | Against |
|---|---|---|
| **extend `modules/cc` (default)** | one window, one keyboard model, one `CcState`; the page and the metrics reader exist; the user's model is "the Control Centre" | `cc-ui.sh` grows ~27 scenes; needs a new spec file |
| new `modules/agents` + `agents-ui.sh` | own static-rule block, own spec budget | duplicates Theme/Keys/CcState, a second keyboard model, a second window — the opposite of one tab |

D12 `G1` ("new module skeleton + its own `-ui.sh`") and D12:606 (`tests/agents-ui.sh` green) both
assume the rejected option. §11.2 supplies the replacement text.

| File | Lines | Content |
|---|---|---|
| `docs/shell/specs/cc-agents.md` | ≤ 55 (**a cap D05 adds**) | sub-tabs, cards, sort, honest status, verbs, degraded text |
| `docs/contracts/agents-json.md` | ~45 | the envelope, the field map, the export bar |
| `docs/shell/specs/cc-keys.md` | +10 (155 → 165, no cap) | the §3.5 rows |
| `docs/shell/specs/cc.md` | **+0 — at the 60-line cap** | one word: the Agents tab points at `cc-agents.md` |

`cc-ui.sh:95`'s company-name grep is **extended to `docs/contracts/agents-json.md` in A1 and to
`docs/shell/specs/cc-agents.md` in A4** — explicitly in those PRs' scope, so neither new public
file can land outside the check. A `cc-agents.md` line-cap check lands beside `:111-112`.

---

## 6. Pointing the user at a row

### 6.1 `Ui.ccSel` + select-only IPC

```
Ui.ccSel = "<node id>"  →  CcState reads it on open, selects that row, clears it
IPC:  dots.cc jump(tab, sub, id)   beside toggle (ipc/Ipc.qml:144-153)
```

`Ui.ccSel` is a new string property on `services/Ui.qml` beside `ccTab` (`Ui.qml:26-30`). This is
the genuinely useful part — the main assistant and any agent can point the user at a row.

### 6.2 The IPC surface is select-only, permanently

| Rule | Enforcement |
|---|---|
| **No verb, no confirm, no exec is reachable over IPC** — ever | `cc-ui.sh` grep over `ipc/Ipc.qml` for every `Verbs.js` verb id and for `execDetached` |
| Debounce: **one focus change per 5 s** | `tst_factory.qml` case |
| `jump` is **ignored while a two-press confirm is armed** | `tst_factory.qml` case |

Without this, any local process reaching the socket could yank Control Centre focus repeatedly, and
nothing stopped a later patch adding `dots.cc verb(...)`.

### 6.3 Bar heartbeat badges — **deferred**

Rev 1 added a second always-visible surface showing the same truth: 6 states, stale greying,
overflow, a narrow mode, `heartbeat.json`, 10 bar scenes — beside the bar's **existing** waits chip
(`BarModel.js:32` `waitSymbols`, cap 3 + `+n`), which already answers "what wants me". Two chips
with overlapping meanings is more state to reconcile, not less, and **D01 owns the attention
surface**. It also duplicated D06's `spend-gauge.json` ring for `overBudget`.

| Rev 1 | Rev 2 |
|---|---|
| `heartbeat.json` + a new bar badge group | **no new file, no new group.** The factory's user-facing signal (blocked / waiting-on-you / over-budget) is fed into **D01's existing waits chip** as additional items |
| `overBudget` in `heartbeat.json` | read from D06's `spend-gauge.json` — the file that already exists for exactly this |

A new bar badge group opens only if the user says the waits chip is not enough.

---

## 7. Removal plan — a result gate, not a calendar

### 7.1 Parity checklist (nothing is removed until every row is green)

| # | The mod does | The panel must | Source |
|---|---|---|---|
| 1 | live agent list: session, subagent, pane, task, repo | Live list | ledger |
| 2 | agent → ticket binding | `node.work` | ledger `task` |
| 3 | who holds which ticket | `node.status = review` + lease | `leases` |
| 4 | pane names | `node.jump` | herdr snapshot |
| 5 | Task ↔ HD pairing | `node.hd` | `aliases` kind `mirror` (**needs C3**) |
| 6 | Today's 6-8 items in order | blocked-first sort | `agents.json` |
| 7 | Doing: in-progress pairs + agents on each | Live rows grouped by ticket | `agents.json` |
| 8 | Waiting / Done / All | blocked + `feed` + the `docs/` org render | `agents.json` |
| 9 | `/desk ticket <id>` card incl. PRs | row detail + `node.links` | D07 links |
| 10 | Agents tab glyphs working/idle/ended | honest status §2.6 | `agents.json` |
| 11 | reminders list | **dropped** — `reminders.json` last written 10 Nov | — |
| 12 | phone access | `[D5-1]` | — |
| 13 | **`Q.agentRows` + `Feed.nowDoc.agent`** | see below | — |

**Row 13 — what rev 1 never named.** The Live list replaces `Q.agentRows` (`CcState.qml:116-118`).
Its other consumers must be decided, not discovered:

| Consumer | Fate |
|---|---|
| `Queue.js:agentRows` + the queue's `agent` item kind | **kept.** The queue is D02's surface and keeps its own rows |
| `Feed.nowDoc.agent` → bar waits chip | **kept, and becomes the one authority for "an agent wants me"** (§6.3) |
| `check_agents()` asserts (`check.py:243-251`) | **rewritten** — see §10.1 |

> **One source for "an agent wants me":** `agents.json` `status`/`asks[]` → D01's attention store →
> `nowDoc.agent` → the waits chip. D01's `agent_blocked` and the bar read **one** path, not two.

### 7.2 The order

| Step | Action | Reversible? |
|---|---|---|
| 1 | Panel ships. Mod stays | yes |
| **2a** | **Archive first.** `tar -czf ~/.local/state/dots-factory/archive/ticket-desk-mod-<date>.tar.gz` the mod dir; **verify the tarball lists `hooks/register.tsx` and `model.ts`**; record the path in the ledger | — |
| 2b | Run `dots-reg parity` **by hand** against the §7.1 checklist on **day 1 and day 3** — a throwaway Jinja diff, **zero Claude tokens**. Not a scheduled job | yes |
| 3 | **Gate:** 7 clean parity runs of the last 7, shown as a row in the Cleanup card. Any non-empty diff **resets the counter** and raises one notification. Steps 4-6 refuse while the counter is short | — |
| 4 | **Disable the mod** (drop the `modules` entry from `MOD/hooks/hooks.json:1`) **and stop `/desk refresh` the same day** — that is the only step that stops token spend | yes, one line |
| 5 | Delete the mod dir (the 2a tarball exists). A documented one-liner the user runs, not a PR | yes, from the tarball |
| 6 | Retire `/desk refresh`'s unique data: `inProgress[].also` (Task↔HD pairs) moves to `aliases` via a **zero-token** ERP read (D07 token mode). The classifier dies — blocked-first replaces it. `snapshot.json` stays readable **7 days**, archived the same way, then nothing writes it | yes for 7 days |
| 7 | Delete the Artifacts, one at a time, **each user-confirmed**: `9a61JVzAe2BshaxZdJ2VjU`, then `G8BniZYQGM43D9cK4PL4BX`, then `3cR1L6kNPuWYKkj62gCmf4` | no |

What changed from rev 1: the 7-day + 7-day calendar became **a counter of clean results**; the
nightly `dots-reg parity` job (rev-1 `A9`: 3 h, 100k, 25 min) is **not a shipped artifact** — the
checklist is a doc and the diff is a throwaway script; the 30-day snapshot window is 7 days; and
nothing is deleted before it is archived and the tarball verified.

**Never removed:** `erp-track-hook` (the ledger writer — L08 s5 #5), `agent-claims` (same argv and
output, reads `leases` — conventions §8.2), the Task↔HD pair map.

**Not in scope:** `FjbM11cCgtTNRuh9wzQi9d`, `D7YAXBoknnZz5UiZGgDm84`, `BrMs37mLb6uxuQxvxKUUT6` —
design write-ups, not dashboards.

### 7.3 Phone access `[D5-1]` — the export, specified or not offered

| Option | Cost | Risk |
|---|---|---|
| **none (recommended default)** | zero | the desk is on the machine only |
| static export | ~3 agent h | **work data leaves the machine.** Only if every rule below is built first |
| loopback + Tailscale | — | **Tailscale is not installed** (screenshot 4). Dropped |

Rev 1 said "ids and counts only" and named no allow-list, no auth, and excluded no timetrack field.
If the export is ever chosen, **all** of this is in its scope:

1. An explicit **field allow-list** written into `docs/contracts/agents-json.md`. Anything not
   listed is not exported.
2. `mins.*` and every timetrack-derived field **barred by name**. Test asserts absence.
3. `work`, `hd` and project names **hashed or dropped**; a test asserts no string from
   `mirror.json` titles appears in the output.
4. The page **requires auth**. An unauthenticated page of ticket ids and spend is a standing leak.
5. One line in `tests/expected-targets.txt`: `x all .local/bin/dots-factory-export`.

Until all five are specified, the recommended option stays **none**.

Ask first: is the Artifact actually opened on a phone, or open because it exists?

---

## 8. ERP mirror — what I fix, what D07 takes

| Fix | Owner | Why |
|---|---|---|
| `sync-status.json` shows `erp: off` 3 h in 4 (`sync.py:102-104`, `overview-sync.sh:17-21`) | **here** | the honest-status rule cannot ship on a lying freshness field. ~6 lines: write the ERP leg's status only when the leg ran; otherwise carry the previous value forward **with its age** |
| `mirror.json`: 637 `gone` of 668, never pruned | **here** | it is the panel's ticket-title source (`CcState.qml:71-76`). Prune `gone` older than 30 days, cap 500 refs, keep anything referenced by a live node |
| token-mode ERP fetch replacing haiku (L08 D5) | **D07** | needs an ERP key and a live test. `[D5-4]` |
| ERP sync spend into the ledger (`erp-mcp-spend.json`, $0.06 today) | **D06** | one adapter line; the spend domain owns the ledger |
| ERP **writes** from the Control Centre (L08 D3) | **D07** | changing "CC is ERP read-only" is D07's decision |
| **limits, projections, throttling, `pctOfLimit`** | **D06** | §2.2. The panel **displays** values D06 wrote and contains **no limit arithmetic** — `check.py` `no-limit-math` greps `Factory.js` and the pages for `dayUsd`/`weekUsd` division |

This panel stays **ERP read-only**. It reads the mirror and the pair map; it writes nothing.

---

## 9. Degraded modes — nothing blocks the user

One `degraded` string, one banner line.

| Failure | Banner | Behaviour |
|---|---|---|
| registry db missing | `registry off · showing ledger + herdr` | the one producer keeps writing from ledger + herdr + metrics. Every `dots-act` verb greys with a reason |
| `aliases` missing (pre-C3) | `ids unresolved` | raw ids shown, never a guessed title. `degraded: "no-aliases"` |
| herdr down | `herdr down · <age>` | last file renders, every node stale with its age. Coordinates say `unknown` |
| ledger missing | `no activity source` | tree still builds; `feed` is empty **and says so** |
| no spend data | `no spend data` | `?` in the card and in every row. **Never `$0`.** Spending verbs disabled (§4.4) |
| no limits (D06 absent) | `no limit set` | amount shown, no percentage, no bar. Spending verbs disabled |
| `agents.json` absent | the page names the producer command | not empty-but-healthy |
| `v` newer than the panel | one line: the producer is newer | no partial render |

---

## 10. Tests, all local (`tests/all.sh`, no CI)

### 10.1 What A2 must remove and rewrite — the surface rev 1 missed

Rev 1 priced A4 (the migration) at 3 agent hours against **one** test line. The real surface:

| Target | Count | Cite |
|---|---|---|
| `cc-ui.sh` scenes `time-agents{,-wide,-short,-partial,-partial-wide,-nofile}` | 6 | `cc-ui.sh:190-195` |
| `cc-ui.sh` scenes `keys-time-agents-{period,today,rows,jump,nojump,o,help,sub}` | 8 | `cc-ui.sh:284-291` |
| `cc-ui.sh` scene `keys-agents-time` | 1 | `cc-ui.sh:292` |
| `check agents-time` in the check list | 1 | `cc-ui.sh:293` |
| `check_agents_time()` — ~25 assertions, incl. `:337` "Agents is the last sub-tab and active" | 1 fn | `check.py:332-362` |
| `Metrics.js` edits: per-sub rows `:771`, period cycling `:808`, primary effect `:814`, hints `:850` | 4 sites | `js/Metrics.js` |
| `Keys.js`: `SUBTABS` `:10`, and **the `t` row in `PAGE_ACTIONS.agents` `:46`** | 2 sites | `js/Keys.js` |
| `check_agents()` asserts broken by the rebuild: `navTabs[2] == "Agents:5*"`, `agentRows == 5` | 2 | `check.py:243-251` |
| scenes broken by the rebuild: `agents-metrics{,-wide,-none,-partial}`, `keys-agents-{page,open,filter}` | 7 | `cc-ui.sh:196-199, 244-246` |

| Decision | Answer |
|---|---|
| the `t` key (`Keys.js:46`, jumps to a tab A2 deletes) | **repointed at `agents/cost`**, not dropped — the user's muscle memory keeps working |
| the `/` filter key (live today, absent from rev 1's key table) | **kept** on the Live list |
| new check | **`page-actions-resolve`**: every `PAGE_ACTIONS` target resolves to a live page/sub-tab |

**Net scene delta: +27 new − 13 removed = +14.** `cc-ui.sh` goes 162 → **176**, each in the
one-at-a-time `ui` lane with a 60 s render timeout (`all.sh:73-78`). That is ~14 minutes of added
serial render time — the reason the scene count is a budget, not a free parameter.

### 10.2 What is added

| # | Add | Where |
|---|---|---|
| 1 | `cc/js/Factory.js` — pure: **flatten, sort, group by ticket, `?`/stale rendering. No derivation.** MIT header, added to the `for f in Queue` loop at `cc-ui.sh:108` | new |
| 2 | `factory.py` **pytest**: every §2.6 derivation row, every §2.7 cap, the redaction pass, the `mins.human`-absent assert | `nix/pkgs/dots-overview/tests/` |
| 3 | `tst_factory.qml` — sort order, `?` for null spend, redaction render, IPC debounce, confirm-armed ignore | `modules/cc/tst/` |
| 4 | `tst_agents.qml` — extended: sub-tab switching, blocked-first order, ticket grouping | exists |
| 5 | `mkfactory.py` beside `mkagents.py` → fixtures `factory`, `factory-degraded`, `factory-big`, `factory-missing`, `factory-secretish`. **Generic ids only**: `TASK-0000-00000`, `proj-a`, `agt_0123abcd`, `gh:org-a/repo-a#7` | `modules/cc/tst/` |
| 6 | `check.py`: `factory-sort`, `factory-cards`, `factory-degraded`, `factory-perms`, `argv-verbs`, `verb-confirm`, **`verb-keymap`**, **`page-actions-resolve`**, **`no-limit-math`**, **`no-timetrack-field`** | `modules/cc/tst/check.py` |
| 7 | `dots-act` added to the exec-stub loop at `cc-ui.sh:116` — else it runs for real in the scene | `tests/cc-ui.sh` |
| 8 | `cc-ui.sh` line-cap check for `docs/shell/specs/cc-agents.md` (≤ 55) | `tests/cc-ui.sh` |
| 9 | `cc-ui.sh:95` grep extended to the contract file (**A1**) and the spec file (**A4**) | `tests/cc-ui.sh` |
| 10 | `expected-targets.txt`: no line needed today (individual cc QML files are not listed — only 11 representative paths, `:146-156`). One line **only if** the export ships (§7.3 #5) | — |

New scenes (27): `agents-live` `agents-live-blocked` `agents-live-grouped` `agents-live-empty`
`agents-nofile` `agents-newver` · `agents-cost` `agents-cost-partial` `agents-cost-nofile` ·
`agents-cards` `agents-cards-nolimit` `agents-cards-nospend` `agents-runs4` `agents-feed`
`agents-cleanup` · `act-verb-jump` `act-verb-answer` `act-verb-kill-confirm`
`act-verb-kill-dirty-refused` `agents-approve-detail` `agents-approve-nopayload`
`agents-verb-overbudget` `agents-verbs-nolimit-disabled` · `keys-agents-subtabs`
`keys-agents-nodestructive` · `agents-degraded-registry` `agents-stale`.

**The existing `act-stub` test stays green.** `cc-ui.sh:300-301` / `check.py:518-522` assert the
*queue* stubs exec nothing; the Agents verbs are new argv rows under `argv-verbs`. Rewriting
`act-stub` is L15 D1 and belongs to D02.

Also: `tests/lint.sh` has no company-name rule over the QML tree (conventions `[D-10]`). Until that
lands, `cc-ui.sh:95` is the only gate — hence #9.

---

## 11. PRs — small, ordered, each one visible

Sequenced **after PR3 Close** (same Time page). `A5` is the only one that can start now.

### 11.1 The slate

| PR | Scope | Depends | Agent h | Tok k | Human min |
|---|---|---|---|---|---|
| `A1` | **End-to-end and thin.** `factory.py` (one producer) writing `agents.json` v2: `v`/`ts`/`staleSec`/`degraded`/`nodes[]` + the three derived views + `asks[]`, perms 0600/0700, redaction pass, `Factory.js` (flatten/sort/group), **`AgentsPage.qml` becomes the blocked-first Live list**, `mkfactory.py`, 6 scenes, `factory-perms`/`factory-sort`/`no-timetrack-field`, `docs/contracts/agents-json.md` + schema, `cc-ui.sh:95` grep ext | PR3, **C1** | 7 | 210 | 25 |
| `A2` | Cost migration: re-parent `AgentsTab.qml` → `pages/agents/CostTab.qml`; the **§10.1** removal surface (15 scenes, `check_agents_time`, 4 `Metrics.js` sites, `Keys.js:10` + `:46`→`agents/cost`); rewrite `check_agents()`; keep `/`; `page-actions-resolve`; human minutes from `agent-metrics.json` | A1 | 6 | 180 | 20 |
| `A3` | 4 cards (`limits`/`spendToday`/`pctOfLimit` **read-through from D06's `budget.json` + `spend-gauge.json`**), live run cards, attributed feed, cleanup card, `no-limit-math` | A1, D06 `budget.json` | 4 | 135 | 15 |
| `A4` | Verbs **in `Verbs.js`, through `dots-act`**: `--text-file`, the §3.5 key map, `verb-keymap`, dirty-worktree refusal, budget refusal, approval detail view, `dots-act` stub, 8 scenes, `specs/cc-agents.md` + its cap check + grep ext | A1, A3, D02 §4.1 | 6 | 200 | 25 |
| `A5` | ERP mirror honesty: sync-status leg carry-forward, `mirror.json` prune + cap, tests | — | 2 | 70 | 10 |
| `A6` | `Ui.ccSel` + `dots.cc jump(tab,sub,id)` **select-only** IPC + debounce + confirm-armed ignore + the IPC grep; factory signal fed into **D01's existing waits chip** | A1, D01 | 2.5 | 80 | 10 |
| `A7` | `dots-factoryd` **timer only** — calls `factory.py`; retires `dots_overview/herdr.py:23-45`'s poll (D04 §8.3); stale banner | A1, conventions registry | 2 | 70 | 10 |
| `A8` | Removal: archive tarball + verify, parity checklist **doc**, by-hand day-1/day-3 runs, clean-run counter row, mod disable **and `/desk refresh` stop same day**, Artifact deletes (user-confirmed), 7-day snapshot window | A1-A4 + user | 3 | 80 | 30 |
| `A9` | *(conditional on `[D5-6]` = tab)* Org sub-tab: tree `workspace → tab → agent` from `agents.json` `nodes[]` + registry `parent`/`work_id` edges — the same data the `docs/factory-org.md` renderer reads; roll-up badges (blocked/working/idle counts), collapse keys, one truncation rule, 4 scenes | A1, `[D5-6]` | 4 | 120 | 20 |

**Total: 32.5 agent hours · 1,025k tokens · 145 human minutes** (+ `A9` 4 h / 120k / 20 min only if `[D5-6]` picks the tab).
(Rev 1: 40 h · 1,260k · 165 min, with nothing on screen until PR3 of 10.)

Model routing: `A1 A2 A3 A5 A6 A7` Sonnet; `A4 A8` Sonnet with an **Opus 5** review (the verb seam
and the removal order are hard to reverse). Never Opus 5.5. Fixture text, spec prose and PR bodies
drafted with `llm` locally, then checked deterministically.

### 11.2 Reconciliation with D12 — the row change, not a silent one

D12:189: *"a lead that disagrees changes the row with a reason, not silently."* D05 disagrees.

| D12 row | D12 prior | Maps to | Why it changes |
|---|---|---|---|
| `G1` new module skeleton + own `-ui.sh` + spec file | 20k / 55 min | **deleted** | `[D5-3]` extends `modules/cc`. There is no new module and no `agents-ui.sh` |
| `G2` hierarchy view: 4 cards, run cards, feed | 30k / 90 min | `A1` + `A3` | `G2` priced a *view*. `A1` is a producer **plus** a page rebuild **plus** the contract, perms and redaction; `A3` is the cards. The hierarchy itself is cut from v1 (`[D5-6]`) |
| `G3` migrate Time > Agents | 15k / 45 min | `A2` | priced against one test line; the real surface is §10.1 (15 scenes, ~25 asserts, 6 JS sites) |
| `G4` remove the mod + the Artifact | 8k / 20 min | `A8` | adds the archive step, the clean-run counter and the Artifact confirmations |
| — | — | `A4` `A5` `A6` `A7` | **D12 priced no verb seam, no ERP-mirror fix, no IPC and no daemon handover for D05.** They are real work and were missing from the program table |
| **D12:606** milestone-2 gate: `tests/agents-ui.sh` green | — | **replace with** `tests/cc-ui.sh` green **and** `agents.json` renders the Live list | there is no `agents-ui.sh`; `[D5-3]` extends `cc` |
| **D12:490** D05 behind C1+C2+C3 | — | **confirmed, and sharpened** | `A1` needs **C1** (`ids.resolve`, for canonical `node.work`). `node.hd` needs **C3** (`aliases` kind `mirror`) and is `degraded: "no-aliases"` until then. Nothing in D05 blocks on C2 |

**Token rates.** Rev 1's numbers were uncalibrated: D06 item 7 prices 8 bar scenes + a gauge
producer at 260k, while rev-1 `A6` priced 10 bar scenes + a producer + IPC + `Ui.ccSel` at 130k.
Re-derived from D06's observed rate:

| Unit | Tok k |
|---|---|
| Python producer module + pytest | 40 |
| pure-JS module + qmltestrunner unit tests | 20 |
| QML page or sub-tab rebuild | 35 |
| `cc-ui.sh` scene incl. its `check.py` asserts | 12 |
| scene / assert **removal** | 6 |
| doc or spec file | 10 |
| JSON schema | 15 |

D12's own total for this domain rises from 73k to 1,025k. That is the row change, with the reason:
D12 priced four views; this is a contract, a producer, a page replacement, a verb seam, a test
surface of 40 scene-and-assert deltas, and a reversible removal.

---

## 12. Decisions

### 12.1 Defaults applied unless you object — one line each

| # | Default | Why there is no real alternative |
|---|---|---|
| `[D5-3]` | **Extend `modules/cc`** | a second window contradicts "one tab, one keyboard"; it also forces D12:606's `agents-ui.sh` |
| `[D5-5]` | **Cost gets its own sub-tab, component unchanged** | you already asked for the migration; merging it makes the default view heavy |
| `[D5-1]` | **No phone export** | Tailscale is not installed, and nothing shows the Artifact is opened on a phone. §7.3 lists the five rules any export must satisfy first |

### 12.2 Needs your answer

| # | Decision | Options | Recommend |
|---|---|---|---|
| `[D5-2]` | What gates retiring the mod | **7 clean parity runs of the last 7, counted** · a fixed 7-day shadow · delete at cutover | the counter: a calendar ran out regardless of a red diff. `/desk refresh` stops the day the mod is disabled — that is what stops token spend |
| `[D5-4]` | Token-mode ERP fetch replacing haiku (L08 D5) | **create the ERP key, D07 tests token mode** · keep haiku-over-MCP · drop the mirror | token mode: exact data, zero model tokens — but untested against the real server, so D07 tests before it is relied on |
| `[D5-6]` | The Org hierarchy you asked for (**new in rev 2**; **asked in Phase 2** per rev 3, once `A1` is on screen) | **v1 = a zero-token Jinja render into `docs/factory-org.md`, on demand** · build the Org sub-tab as `A9` in Phase 3 (+4 h, +120k, +20 min, 4 scenes, 4 keys) · drop it | the doc render: you asked for the hierarchy, so it is not cut — but a tree in the tab costs collapse keys, roll-up badges and a truncation rule to answer a question Live does not. Rev 2 said "when you have asked twice"; the brief says "full paperclip like flow and heirarchy" verbatim, so it is a picker you see in Phase 2, not a wait for you to ask again |

Also noted, not a decision: **the Cleanup card renders whatever conventions `[D-5]` permits.** If
`[D-5]` resolves to button-press-only, the card becomes a *pending-cleanup* list with an explicit
verb, not a report of completed deletions. Approving D05 does **not** imply approving unprompted
automated worktree removal.

---

## 13. Open and unverified

1. `docs/shell/specs/cc.md` is **at** its 60-line cap; `cc-agent-metrics.md` is 74 and uncapped.
   Conventions §11 #9's "has 14 left" is stale — A1 corrects that line.
2. The mod directory is a hash path outside the repo, not chezmoi-managed; which tool created it is
   unconfirmed. **Hence the §7.2 step 2a tarball** — it cannot be regenerated.
3. ~~`heartbeat.json` size~~ — **closed.** No `heartbeat.json`; §6.3 defers the bar group.
4. ~~`mins.human` read path~~ — **closed.** `local_tt.py:1-25` (`file:…?mode=ro`, in-process) and
   `activity.py:63`. Minutes render on the Cost tab from `agent-metrics.json`; `agents.json`
   carries no timetrack field (§2.5).
5. The `linear: 0` leg of the snapshot was never proven connected (L08 s7). Linear nodes are D07's
   adapter, not this contract.
6. Whether `pane.closed` always follows `pane.exited` is untested (conventions §14 #3) — the `dead`
   derivation leans on the two-snapshot rule for that reason.
7. `node.worktree.dirty` (§4.3) needs a cheap source. Candidate: the registry's own sweeper data
   (conventions §9.3 already computes it). If it is not there, A4 shells it from `dots-act`
   server-side, **never from QML**.

---

## 14. Review notes — rev 2

Three reviewers; 12 blockers and 13 majors fixed above. Every minor accepted. Two prescriptions
applied differently, both to avoid silently cutting something the user asked for:

| Reviewer said | I did instead | Why |
|---|---|---|
| "Cut Org from v1 entirely" | cut it from v1, **and made it `[D5-6]`** with the zero-token `docs/` render as the v1 answer | the brief asks verbatim for "a full paperclip like flow and heirarchy". Cutting a named request without asking breaks memory `design-changes-need-approval` |
| "Drop `mins.human` from v1" | dropped it **from `agents.json`**; human minutes render on the Cost tab from `agent-metrics.json` | the brief asks for "time (agent and human both)". Keeping it out of the exportable file satisfies constraint 2 without dropping the feature; `check.py` `no-timetrack-field` enforces it |

Minor rejections: none.
