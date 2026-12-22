# D08 — Concierge: the always-ready main assistant

> Press one key. Say the thought. It is never lost, and the answer is one line.

PLAN ONLY. Nothing here is built. Builds on `domains/00-conventions.md`.
Lead: `claude-opus-5`. Every `[C-n]` is a decision for the user (table §12).

The concierge **executes nothing**. It writes an inbox row and asks a specialist.

Revision 2 (2026-12-04): three reviewers found 8 blockers and 16 majors. All are fixed
below; §14 records the two minors rejected and why. The three structural changes:

1. **Wave 1 is user-visible from PR1.** No headless run. PR1 extends the capture card
   that already works; `inbox.db` waits for a second writer.
2. **No remote model tier.** Haiku is deleted. Resolution is rules → local JSON →
   `ask-chips`. That removes the egress decision, the credential question and the cap
   arithmetic in one cut.
3. **A spine with no cross-domain dependency, and a wave 2 sized once the master plan placed
   its dependencies** (W1 hand-off 4.0 h / 180k / 20 min; W1-W3 7.0 h / 315k / 40 min). §11.3.

---

## 0. The outcome (ADHD terms)

| Promise | Mechanism |
|---|---|
| An idea is captured in ten seconds | keybind → focused box, 0 clicks, text only |
| I say it once | `cap_<hex>` is minted at capture and never re-typed |
| It is never lost | the row is written on Enter **and** on `Esc` **and** on crash |
| I choose, I do not compose | **one** question by default (`[C-7]`: up to 3), chips, merged into the confirm row |
| No wall of text comes back | the reply is truncated to 200 chars **in code** |
| It costs nothing to ask | local model only; zero Claude tokens in the whole spine |
| I am told if it fits | the confirm line carries the budget answer, or says it has none |

What it is **not**: not a chat, not a session, not a context window. A thin script that
loads rules and a digest fresh per summon, routes by id, and exits.

---

## 1. What exists today

| Piece | State | Cite |
|---|---|---|
| Quick capture card (text → taskwarrior) | works | `QS/modules/moments/CaptureCard.qml:30-37`, `js/Moments.js:16-21` |
| Capture is `task add +capture -- <text>` | works, **no id**, no routing | `js/Moments.js:20` |
| `Tab` agent hand-off, `Ctrl+R` remind | **dimmed stubs, no action** — rev 3: **`Tab` hint removed in PR1 (hide-not-grey), restored by `W1` as the hand-off key; `Ctrl+R` wired in PR3** (`task modify scheduled:<when>` through the inbox CLI, one chip for `1h / tomorrow / next week`, lands in `Time > Reminders`, D03-11) | `CaptureCard.qml:75-78,99-100`, `docs/shell/specs/moments.md:21-22` |
| Capture enrichment | property exists, nothing writes it | `CaptureCard.qml:14` |
| `dots.capture toggle` IPC | works, bound `Super+Alt+N` | `QS/ipc/Ipc.qml:165-169`, `H:419` |
| `dots.cc` IPC | **`toggle` only** — no `ask`, no `query` | `Ipc.qml:144-153`, `L01 s8` |
| taskwarrior UDAs | `estimate ref src srcstate srcsync` — **no `capture`** | `home/create_dot_taskrc:6-20` |
| Local models | 4 installed; `qwen2.5:7b-instruct-q6_K` (6.3 GB) **unused** | `ollama list` |
| GPU | **24,564 MiB total, 564 used.** `qwen3-coder:30b` is 18 GB | `nvidia-smi`, `ollama list` |
| `llm` transport | `POST /api/generate`, no JSON mode, **drops `eval_count`**, `num_ctx` 32768 | `~/.local/bin/llm:31-38` |
| Closed-set routing pattern to copy | model proposes, code validates against a closed set | `TT/webclass.py:176-206` |
| STT | `whisper-cli`, `whisper-cpp`, `voxtype` **not installed** | `which` |
| Hyprland | **0.57.2**, Lua config | `hyprctl version` |
| Hyprland release binds | **work today**, in use | `H:429` — `hl.bind("ALT + Alt_L", …, { release = true })` |
| `locality.sh` fails closed on a blind hook | exits 1 when `seen` is empty | `tests/locality.sh:68-69` |
| `all.sh` serial lane | `lint orgmanaged placement in-home theme fonts extra-tools-dryrun taskgate track` | `all.sh:73` — locality is **parallel** |

Nothing today routes, remembers, or asks a question. Capture is a one-way write to a task
list, and the row it writes carries no id, so nothing can ever find it again.

---

## 2. Data shapes first

### 2.1 `rules.toml` — the whole engine

Ships at `nix/pkgs/dots-concierge/dots_concierge/rules.toml`. **Generic only.** Private
route ids, project slugs and match words are overlaid from `~/.config/dots-work/work.conf`
at load (constraint 1).

**A route has two names.** `id` is local and stable — fixtures and the scorer key on it.
`agent` is the registry name, and `role` is how it is actually resolved. This is the fix for
the contradiction that made every rules hit fail the validator (`projects`/`planner`/`triage`
vs `pm-projects`/`lead-planner`).

```toml
version = 1

[engine]
local_model   = "qwen2.5:7b-instruct-q6_K"
num_ctx       = 4096          # small, so a summon does not need the card to itself
keep_alive    = 0             # unload after the call; never evict a resident 30b
max_questions = 1             # SHIPPED default. 3 is the schema ceiling, not the default
budget_tokens = 1400          # input + output. tests assert sum(components) <= this
# no fallback_tier. There is no remote model in this domain.  [C-1]

[[route]]
id      = "ideas"
role    = "pm"                         # resolved: dots-reg find --role pm --kind main
agent   = "main-pm"                    # D04 §2.1 reserved standing name
match   = ["idea", "later", "someday", "we should", "remind me to"]
intent  = ["idea", "note"]
needs   = ["project", "size"]          # only the lowest-confidence one is asked
[[route]]
id      = "plan"
role    = "lead"
agent   = "main-plan"
match   = ["next week", "this week", "schedule", "does it fit"]
intent  = ["question"]
needs   = ["when"]
[[route]]
id      = "triage"
role    = "pm"
agent   = "main-pm"                    # no `triage` agent exists; it is an intent, not an org
match   = ["bug", "broken", "failing", "regression"]
intent  = ["note"]
needs   = []
[[route]]
id      = "interrupt"
role    = "lead"
agent   = "main-plan"
match   = ["urgent", "incident", "right now", "drop everything"]
intent  = ["interrupt"]
needs   = ["size"]
lane    = "reserve"                    # D03 reserve slot

[fallback]
id = "ask-chips"                       # show the routes, user picks one

[never]                                # may only EXTEND the code deny list, never shrink it
ids     = []
actions = []
models  = []

[chips.project] source = "work.conf:projects"
[chips.size]    values = ["xs", "s", "m", "l"]
[chips.when]    values = ["today", "this-week", "next-week", "someday"]
```

Order of resolution, **rules first, always**:

```
utterance
 ├─ 1. deny scan (code)        hit → refuse, say which rule, write the row anyway
 ├─ 2. [[route]].match          hit → route, 0 tokens, done
 ├─ 3. local JSON call          only on a miss, and only if §2.3 allows the summon
 │      invalid, or no match-token overlap → 4
 └─ 4. [fallback] ask-chips     the user picks. Never a guess
```

There is no step between 3 and 4. `ask-chips` is free and §8 already declares asking always
acceptable, so a remote tier bought a cap, a ledger pre-read, a confirm-line state and an
egress decision for a handful of cases a week. Deleted.

### 2.2 `[never]` is code, not data

`dots_concierge/deny.py`, frozen at import, no file can change it:

```python
DENY_IDS      = frozenset({"mail", "slack"})
DENY_ACTIONS  = frozenset({"send", "spend", "erp_write", "git_push", "kubectl"})
DENY_MODELS   = frozenset({"claude-opus-5-5"})
DENY_TRANSPORTS = frozenset({"mail", "slack", "smtp", "webhook"})
```

| Load-time rule | On violation |
|---|---|
| `rules.toml` / `work.conf` `[never]` entries are **unioned in** | — |
| an overlay that removes an id, action or model | **refuse to load**, name the entry, exit 2 |
| any `[[route]]` whose resolved transport is in `DENY_TRANSPORTS` | **refuse to load**, whatever the route is called |
| a route named innocuously but resolving to a mail/Slack agent | refused at resolution, logged |

Tests: an overlay deleting `[never]` fails load; an overlay route pointing at mail is
refused; a hand-edited `rules.toml` with `[never]` absent entirely still denies all five
actions. The never-send rule is now unkillable by data (constraint 3).

### 2.3 The local call, and when it is skipped

**The 24 GB card does not hold both models.** Measured: 24,564 MiB total; `qwen3-coder:30b`
is 18 GB of weights, the 7b is 6.3 GB. 18 + 6.3 = 24.3 GB before any KV cache. They do not
co-reside, so a naive summon **evicts the 30b** — and while an 18 GB reload runs, the
task-gate Stop hook (`gate.py`, 3 s timeout, fail-open "no opinion") silently stops giving
an opinion. A capture must never degrade an unrelated safety gate.

```
rules miss
 ├─ GET /api/ps
 │    a 27-30b is resident      → skip the model entirely, go to ask-chips
 │    nothing large resident     → call with keep_alive: 0, num_ctx: 4096
 └─ ask-chips on any failure
```

`POST /api/generate`, `format: "json"`, `stream: false`, `think: false`, `num_predict: 120`,
`keep_alive: 0`. Prompt = `rules.digest.txt` + `digest.json` + the utterance.

```json
{"route": "plan", "intent": "idea",
 "tags": {"project": "proj-a", "size": "s", "when": "next-week"},
 "questions": ["Which project?"], "confidence": 0.81}
```

Validation in code, the `webclass.py:200-206` shape, **plus one check that does not trust
the model**:

| Field | Accepted | Else |
|---|---|---|
| `route` | ∈ `rules.toml` `id`s, **and** `agent`/`role` resolves in the registry | → `ask-chips` |
| **match-token overlap** | the chosen route shares ≥ 1 `match` token (or a ≥ 0.8 trigram score) with the utterance | → `ask-chips`, counted as `unsupported-route` |
| `intent` | `idea answer question note interrupt` | → `note` |
| `tags.*` | ∈ that chip's closed value set | dropped |
| `questions` | ≤ `max_questions` strings, ≤ 80 chars each | truncated |
| `confidence` | float 0–1, **advisory only** | → 0.0 |
| anything else in the object | — | dropped, not an error |

`confidence` gates nothing. A 7b's self-reported confidence is uncalibrated, and a model
that always writes `0.9` would have passed the old "0 confident wrong" class by luck. The
overlap check is the real guard; `confidence` is printed in the scorer's calibration table so
PR2 can decide whether it is worth anything at all.

### 2.4 Measured budget per summon

| Part | Budget | Enforced by |
|---|---|---|
| `rules.digest.txt` | ≤ 1,200 B (≈ 300 tok) | asserted in `tests/concierge.sh` |
| `digest.json` | ≤ 2,400 B (≈ 600 tok) | writer truncates, test asserts |
| utterance | ≤ 500 chars (≈ 125 tok) | `CAPTURE_MAX`, as today |
| output | ≤ 120 tok | `num_predict` |
| **total** | **≈ 1,145 tok ≤ `budget_tokens` 1400** | `assert sum(components) <= budget_tokens` |

That assertion is the point: the old file called 1,000 a hard cap while its own components
summed to ~1,145. The test makes the two unable to drift again.

Metering is free and currently thrown away: Ollama returns `prompt_eval_count` and
`eval_count`; `llm:38` discards them. `dots-concierge` reads them from its own client and
appends to `~/.local/state/dots-factory/concierge/meter.jsonl` — **a local file, not the D06
ledger**, until D06's `spend.db` exists (wave 2, §11). Free is not the same as invisible.

### 2.5 Memory — index first, compacted by code

`~/.local/state/dots-factory/concierge/`, directory **0700**, every file **0600**.

| File | Written by | Holds |
|---|---|---|
| `digest.json` | `dots-concierge digest`, **built on demand at summon** | `projects[]` (id, slug, title ≤ 40, owner agent), `agents[]` (name, role, status), `inbox_recent[]` (`ORDER BY created DESC LIMIT 12`, titles ≤ 60), `budget` (one line, or `no budget source`) |
| `rules.digest.txt` | compiled from `rules.toml` | one line per route |
| `draft.json` | the panel, every 2 s idle | the half-typed thought. **Deleted on submit, `Esc` and close** |
| `meter.jsonl` | the router | local token counts, append-only |

No 60-second timer. The old file promised "idle cost is zero" in the same section as a
1-minute user unit; a SQLite read plus a JSON write is milliseconds, so the digest is built
at summon. Once D04's `dots-factoryd` exists it may write it on registry change instead.

Rules that keep it honest:

1. **The router reads only the digests.** Bodies are read by the specialist that owns them.
2. **No LLM touches memory.** Compaction, truncation and pruning are pure Python.
3. **No transcript, no resume, ever.** A new summon is a new process.
4. Public repo: all of this is runtime state under `~/.local/state`, never committed.
5. **Dictated or typed text can contain secrets.** Hence 0700/0600, the draft deletion rule,
   and a 26-week retention on anything archived. Tested.

### 2.6 The inbox store

`captures.jsonl` first (PR1), `inbox.db` once a second writer exists (PR3) —
`~/.local/state/dots-factory/concierge/inbox.db`, SQLite, WAL, `busy_timeout=5000`,
`BEGIN IMMEDIATE` on every write (the `local:b2690e` pattern).

```sql
captures(capture_id PK,        -- cap_<6hex>, ids.py (conventions §1.1)
         text, intent, route_to, lane,
         tags_json, source,    -- panel | cli | agent
         status,               -- raw|routed|proposed|parked|scheduled|done|dropped
         work_id,              -- canonical, set when the planner makes it a task
         reply, reply_ts,      -- the ONE line back, truncated to 200 chars IN CODE
         erp_mirror,           -- 0|1, set ONLY by a user confirm (§2.8)
         confirm_id,           -- which confirm set erp_mirror. NULL => erp_mirror must be 0
         created, updated)
```

**The db is the single truth, and the taskwarrior loop closes.** The old design kept five
stores for one thought with a one-way reconcile, so a capture marked `done` in the db stayed
`pending` in taskwarrior forever — two lists that disagree, which is exactly the
dashboard-to-tend outcome this domain exists to prevent.

| Boundary | Rule |
|---|---|
| **taskwarrior mirror** | the id is **stamped at mint**: `task add +capture capture:cap_<hex> -- <text>`, with `uda.capture.type=string` added to `create_dot_taskrc` (the `ref` UDA at `:13-14` is the precedent). `reconcile` **skips any task carrying a `capture`**, so the shell's own row is never adopted as a duplicate |
| **closing the loop** | when a row reaches `done` or `dropped`, `dots-concierge` also `task <uuid> done` / `task <uuid> delete` on the mirrored task. One truth, two views |
| vs timetrack (`~/.local/state/timetrack/`) | **separate store, no shared row.** `locality.sh` asserts no timetrack import in `dots_concierge/` (constraint 2) |
| vs mail (`~/Mail`, encrypted) | separate; the never-send rule is untouched, and §2.2 makes it unkillable |
| vs `herdr-tsk` | **not installed** (`which`): no integration, no dependency taken |
| Lock contention | after `busy_timeout`, append to `inbox.fallback.jsonl`, adopted on the next run. **A thought is never lost to a locked db.** |

Fixture test: panel capture → `reconcile` → **exactly one** `captures` row, run twice.

### 2.7 The reply is truncated in code

The old file stated "the answer is one line (≤ 200 chars)" as a contract and enforced it
nowhere — the writer is a Claude specialist and no component truncated, so four paragraphs
would have gone straight into an 8 s toast.

```
specialist reply
 └─ dots-concierge write path
      reply = text[:199] + "…"  if len(text) > 200   # before INSERT, always
      toast renders captures.reply ONLY, never the mailbox payload
```

Asserted in `tests/concierge.sh` with a 2 KB fixture reply: the stored value is ≤ 200 chars
and the rendered toast string equals it.

### 2.8 `erp_mirror` — one rule, said once

> `erp_mirror` is settable **only** by an explicit user action in the concierge panel or the
> Control Centre. Never by `main-pm`, never by `main-plan`, never by any specialist or
> pipeline, on any code path.

The old file said both this and "mirrors when the planner promotes the capture to a `TASK-`"
— two different trust boundaries, and the second let an agent write to the ERP from a store
the user had never reviewed. The planner **proposes**; the HD comment is written after the
user confirms.

| Step | Who | Writes |
|---|---|---|
| 1 | `main-plan` | a proposal row. `erp_mirror` stays 0 |
| 2 | the user | presses confirm in the panel, or decides a D02 Decision row |
| 3 | the confirm handler | sets `erp_mirror=1` **and** `confirm_id`, then calls `dots-erp comment` |

`dots-erp comment` is the **only** write path (D07 §5 — one audited, allow-listed,
dry-run-first binary). D08 does not use the `erp-tracking` skill path, and does not write a
`Task.description` (memory: `erp-notes-in-hd-comments`). Tests: no code path sets
`erp_mirror` without a `confirm_id`; a specialist-sourced write to `erp_mirror` **must fail**;
an `erp_mirror=1` row with `confirm_id IS NULL` is a schema violation. `[C-3]`

### 2.9 The hand-off envelope

Conventions §7.1 defines the envelope but has **no `fx` field** and its `intent` closed set is
`review_request question answer handoff status blocked approval_request fyi`. D08 therefore
raises `fx` as an **additive interface request** on conventions (§9), and carries the capture
intent inside it rather than widening a shared closed set. `[C-5]`

```json
{"msg_id":"msg_0123456789ab","from":"main-rte","to":"main-pm",
 "re":"cap_a1b2c3","intent":"question","payload":"<= 2 KB raw utterance",
 "reply_to":"msg_...|null","ttl_s":7200,"created":"<iso>",
 "fx":{"capture_id":"cap_a1b2c3","capture_intent":"idea","lane":null,
       "tags":{"project":"proj-a","size":"s","when":"next-week"},
       "deny":["send","spend","erp_write","git_push","kubectl"],
       "mode":"propose_only"}}
```

**`fx.deny` and `fx.mode` are the whole point.** "The concierge executes nothing" held only
for the concierge: a specialist woken by a ten-second thought otherwise acted with full
powers — execution by proxy with no approval step. So:

- every concierge-originated envelope carries `fx.deny` (the §2.2 set) and
  `mode: "propose_only"`;
- a specialist woken from a `cap_` returns **one line plus a proposal**, and performs none of
  the denied actions;
- asserted: no concierge envelope leaves without the deny set; a `propose_only` reply that
  reports an action taken is a test failure.

`payload` is the **raw utterance, untouched**. The concierge never rewrites what the user said.

### 2.10 Delivery and the reply path

| # | Transport | When | Cost |
|---|---|---|---|
| a | `mailbox` row via `dots-reg msg` | always — the durable record | free |
| b | `herdr agent prompt <name>` | target `idle`, unfocused, non-`main`, 30 s cooldown (conventions §7.2) | real tokens |
| c | wake request: `approvals` row | no live specialist; D04 `on_demand` wakes it | free |

**Hand-off spend is capped, because (b) and (c) start real Claude sessions.** The old design
capped the router and left the thing that actually costs money uncapped — a keybind pressed
all day woke specialists all day, the runaway the user asked to throttle.

```
before any wake or prompt
 ├─ read the D06 budget (budget.json / dots-spend check)
 ├─ handoffs today >= 15?        → write the row, say "asked tomorrow, budget spent"
 ├─ budget level >= 3?           → write the row, say "asked tomorrow, budget spent"
 ├─ 30 s per-pane cooldown held? → queue, do not prompt
 └─ wake, and show the spend on the confirm line
```

Models pinned here: `main-pm` and `main-plan` are **Sonnet** (D04 §2.1), Haiku where a check
suffices. Never Opus. Never `claude-opus-5-5` — §2.2 denies it in code.

Reply is **one line** (§2.7), written to `sessions.last_message` and `captures.reply`:

```
specialist answers
 ├─ rules/local path, no wake   → inline, one line under the confirm row
 ├─ a wake was needed           → toast, 8 s, one action "Open"   (D03 / X07 stack)
 └─ needs the user to decide    → D02 Decision inbox via `dots.cc ask`
```

Inline is **only** for the path that needs no wake. Both specialists are `on_demand`, and a
cold Claude session does not answer in 20 seconds, so the old "panel still open (< 20 s)"
rule would have taught the user that the inline line never appears. The confirm line says
where the answer will land: `answers in a toast`. Wake-to-reply latency is a wave-2
measurement, not a promise.

---

## 3. Capture UX

### 3.1 Surface

| Option | For | Against | Verdict |
|---|---|---|---|
| **PR1: the existing `CaptureCard.qml`** | already works, already bound, already has a scene suite | no mic, no routing | **wave 1 starts here** |
| **Quickshell `modules/concierge/`** | chips need real hit targets; renders over any app; reuses `MomentPanel`, theme, scene tests | one more QML module | **recommended for PR6** |
| ghostty `dots.concierge` popup | works when `qs` is dead | no chips, steals focus | **degraded path only** |

Same shape as the away picker, which already has a terminal fallback (`H:363`).

### 3.2 The flow — one line, one key

```
Super+Alt+N  (press)
 ├─ panel opens · text box focused                      0 clicks
 ├─ type the thought            (Enter submits, Esc inboxes)
 ├─ rules (+ local call on a miss) → ONE row:
 │     [project: proj-a] [size: s] · plan · fits (62% used)   Enter ok   Esc inbox
 └─ at most ONE question, and only the lowest-confidence entry in `needs`
```

The old flow showed a proposed-chips card, then 0-3 question rows, then a confirm line —
three screens, against a promise of "ten seconds, 0 clicks", for a thought the user wanted to
put down and walk away from. `max_questions` is **`[C-7]`**, a picker: recommended `1`, with
`3` as the alternative because the brief says "asks 1-3 questions" verbatim; 3 is the schema
ceiling either way. Every chip the user is not asked about takes its proposed or default value
and the row lands tagged `unclarified`.

| Rule | Why |
|---|---|
| The row is written on Enter **and** `Esc` **and** panel close | `Esc` always means "just inbox it" |
| `draft.json` every 2 s idle, deleted on submit/`Esc`/close | a crash loses nothing; nothing lingers |
| One question, a chip, skippable | choosing beats composing |
| Never block on an answer | skipped chips leave tag `unclarified` |
| The confirm line carries the budget, or says it has none | `fits (62% used)` / `no budget source` |
| No scheduling at capture | the planner places it later |

### 3.3 Keybind

**`Super+Alt+N`** — the bind capture already uses (`Ipc.qml:165-169`, `H:419`). No
re-teaching, no dependency on D10, no otter removal in the critical path. The old plan spent
1.5 agent hours moving it to `Super+D` for one fewer modifier; re-teaching a bind is a real
ADHD cost and the gain was nil.

`Super+D` is added as a **second alias** in a one-line follow-up after otter is actually gone
(D10). `keybind-help.sh` gains the row in whichever PR adds a bind —
`tests/keybinds.sh:50-80` fails otherwise.

Legacy `dispatch` is a syntax error in Lua mode (memory: `hyprland-lua-dispatch`) — the bind
is `hl.dsp.exec_cmd(...)`, nothing else.

### 3.4 Voice — cut from this plan

**PR8 (STT) is deleted.** It was 4 agent hours and 35k tokens for a Vulkan whisper.cpp build,
a nix package line, a 142 MB checksum-pinned blob behind a new `stt-pull` subcommand, and a
new audit-hook locality proof — to avoid typing one sentence that the panel then echoed back
for correction by eye. Three independent problems came with it:

| Problem | Why it is unfixable at this size |
|---|---|
| `stt-pull` contradicts the locality proof | `locality.sh` asserts no network client in the package; a 142 MB fetch is one |
| the locality proof is blind by design | whisper runs as a child (`whisper-cli`); `sys.addaudithook` sees only its own interpreter, and `locality.sh:68-69` **fails closed** on an empty `seen` |
| latency unmeasured | against a ten-second promise |

The text box is the only capture input. There is no mic path, so there is **no "no mic"
degradation line in the UI** either. Voice is re-raised as its own standalone opt-in proposal
after the spine is in daily use and the user can say whether typing was actually the friction.

Push-to-talk is available today when that happens: `H:429` already binds
`{ release = true, non_consuming = true }` on 0.57.2. That removes the old open item 1; it
does not justify building voice now.

---

## 4. Specialists the concierge talks to

D04 owns them. This is only the interface. **The names are D04 §2.1's reserved standing
names**, not invented ones — `pm-projects`, `lead-planner` and `rte-concierge` cannot be
minted at all, because conventions §2.2 defines an agent name as `<role>-<work>-<slug>` and
§2.5 makes `agent_name(role, work_id, …)` the only generator, raising `BadId` on anything
that is not `t00000`/`l<hex>`.

| Specialist | Registry name | May answer without the user | Never |
|---|---|---|---|
| Projects | `main-pm` | who is on what; which project owns a thing; open ticket ids; "already tracked as `T00123`" | change a ticket, spend tokens on code, write the ERP |
| Planner | `main-plan` | "fits next week if budget" — reads the D06 budget and the D03 week plan, **proposes** a slot | book the slot, move existing work |
| The concierge itself | `main-rte` | — | it is the Python binary's registry identity, not a Claude session. No `main-rte` session is required for the spine |

Both specialists are `on_demand`, woken by transport (c) under the §2.10 cap. Each receives
the digest + the envelope and **nothing else** — no transcript, no `resume`. Each replies one
line, `propose_only`.

Resolution is by **`role` + `kind=main`** (`dots-reg find --role pm --kind main`), never by a
literal string match, so a rename in D04 does not break routing.

### 4.1 Interrupt intent (the capture side of the D03 triage lane)

```
intent = interrupt
 → fx.lane = "reserve",  to = main-plan
 → confirm line shows the reserve slot, never books it:
      "Reserve today 15:00-16:00 · 1 of 1 left   Enter asks   Esc inbox"
   reserve already spent:
      "Reserve spent today. Next free tomorrow 09:30.   Enter asks   Esc inbox"
   D03 absent (spine):
      "inboxed · no plan source   Enter ok"
```

---

## 5. IPC

| Target · fn | Owner | Caller | Effect |
|---|---|---|---|
| `dots.concierge toggle` | D08 | the keybind | open/close the panel |
| `dots.concierge query(text)` | D08 | `dots-concierge` CLI, or an agent | pre-fill the box. **Never submits** |
| `dots.cc ask(json)` | **D02 (§12)** | consumed here | Decision inbox row; returns `{approval_id}` |

`dots.cc ask` is D02's surface, consumed by D08. The shape D08 needs: `{subject, question,
options[2-4], requested_by}`, payload ≤ 2 KB, `options` 2-4 entries (D02 §12). **Whether a
`cap_` id is an acceptable `subject`, or D02 needs its own id, is open item 3.**

CLI: one binary, `dots-concierge` — `capture`, `route`, `inbox`, `digest`, `reconcile`.
argv in, JSON out. Reads never write. (`compact` and `stt-pull` are gone, §11.)

**QML never execs for data** (conventions §6 r4). The panel reads `digest.json` and
`inbox.json` with `FileView`s. Its one argv exec lives in
`modules/concierge/ConciergeState.qml`, the single seam, asserted by the scene suite — the
"no `Process {`, no network in QML" rule (`cc-ui.sh:91`) stays intact.

How an agent summons the user back: it does **not** reach into the panel. It writes a
`mailbox` row and calls `dots.cc ask`. The user's attention is D02's surface.

---

## 6. What runs when

| Trigger | Runs | Tokens |
|---|---|---|
| keybind | the panel; `dots-concierge route` on submit | 0, or ≈ 1.1k local |
| submit / `Esc` / close | one inbox write, digest built on demand | 0 |
| rules hit | nothing else | 0 |
| rules miss, no large model resident | one local JSON call | ≈ 1.1k local, free |
| rules miss, a 27-30b resident | `ask-chips` | 0 |
| hand-off (wave 2) | `dots-reg msg`, then (b) or (c), under the 15/day cap | specialist's own, capped |

**No daemon, no timer, no heartbeat, no warm session. Idle cost is actually zero** — the old
60-second digest unit contradicted that line in the same section, and the weekly `compact`
timer is gone with `compact` itself.

---

## 7. Degraded modes — capture never dies

| Failure | Behaviour |
|---|---|
| Ollama down, model cold, or a 30b resident | rules only; a miss goes straight to `ask-chips`. **No remote call exists** |
| A summon evicted the 30b anyway | `keep_alive: 0` + the `/api/ps` check prevent it; if it happens, the cold-reload window is named in the PR5 report and `gate.py` fails open as today |
| **D06 absent** (no budget source) | confirm line reads `no budget source`; metering writes `meter.jsonl` |
| **D04 absent** (no specialist) | the reply surface is the inbox row; confirm line `inboxed · no specialist` |
| **D03 absent** (no plan) | `interrupt` still writes the row; confirm line `inboxed · no plan source` |
| **D02 absent** (no Decision inbox) | questions land as an inbox row the user reads in the panel |
| Registry db missing | routes resolve against `rules.toml` ids only; the panel shows the digest's age |
| Quickshell down | ghostty `dots.concierge` popup, text-only, same store |
| `inbox.db` locked | append to `inbox.fallback.jsonl`, adopted next run |
| `DOTS_CONCIERGE=off` or `~/.config/dots-work/concierge-off` | the keybind writes the raw row via `task add +capture capture:cap_<hex>` and closes |

> A capture surface that can fail to capture is a capture surface the user stops trusting.
> Every row above still writes the row.

**Every spine PR degrades in-domain.** No spine PR waits on another domain to be useful.

---

## 8. How it is tested locally

No GitHub Actions. `tests/all.sh` picks new suites up automatically (`all.sh:30`).

| Suite | Lane | Asserts |
|---|---|---|
| `tests/concierge.sh` | parallel | rules unit tests; `rules.toml` schema; **overlay cannot shrink `[never]`**; closed-set rejection of a bogus route; `id`/`agent`/`role` resolution against a **fixture registry**; match-token overlap check; `sum(components) <= budget_tokens`; **200-char truncation with a 2 KB fixture reply**; `erp_mirror` needs a `confirm_id`; **a specialist-sourced `erp_mirror` write fails**; every envelope carries `fx.deny`; `reconcile` yields exactly one row, twice; `inbox.fallback.jsonl` adoption; file modes 0700/0600; no `draft.json` survives a completed capture; the 30-utterance scorer **reporting**, offline |
| `tests/concierge-ui.sh` | `*-ui` lane | panel scenes: empty, one-row confirm, one question, `Esc` writes the row, each degraded banner. Plus the `cc-ui.sh:85-95` static rules: no hex colours, no font names, no `Process {`, no network, one argv seam |
| `tests/locality.sh` | **parallel** (`all.sh:73` serialises only `lint orgmanaged placement in-home theme fonts extra-tools-dryrun taskgate track`) | `dots_concierge` added: no non-loopback URL, no network client import, AF_UNIX or loopback only. **Positive control: one audited loopback connect from the router client**, so the hook is never silently dead (`locality.sh:68-69` fails closed) |
| `tests/lint.sh` | serial | no company, host, person name, no dotted quad, no project slug in `rules.toml`, fixtures or `docs/shell/specs/concierge.md`; **no key-shaped string anywhere in the package** |
| `tests/keybinds.sh` | parallel | the bind has a `keybind-help.sh` row |
| `tests/expected-targets.txt` | — | `dots-concierge` (x), the module files, `rules.toml`, the ghostty popup config |

### 8.1 The suite does not load a model

`tests/concierge.sh` defaults to a **recorded-transcript seam**: fixtures of Ollama
responses, including malformed JSON, a low-confidence case, a route with no match-token
overlap, and an `/api/ps` response showing a resident 30b. Deterministic and offline. This is
the repo's own convention for model callers — `ledger.py` tests replace the seam and
`webclass.py` has `--no-llm`.

The live model is gated behind `CONCIERGE_LIVE=1` and **stays out of `all.sh`**. Loading a
6.3 GB model inside a six-way parallel pool is nondeterministic and slow. Measured token
figures are a **PR5 one-off report** the plan cites, never a suite assertion.

### 8.2 The golden set reports; it does not gate

`tests/fixtures/concierge/utterances.jsonl`, 30 rows,
`{text, expect_route, expect_intent, expect_chips, allow_ask}`.

**Provenance, stated:** every fixture is **hand-written and generic** ("`proj-a` is broken",
"the invoice thing, next week"). None is derived from `inbox.db`, `captures.jsonl` or an
archive. Asserted both ways: no fixture text appears in runtime state, and no runtime text
appears in a fixture.

| Measure | PR2 | Shipped |
|---|---|---|
| route correct | **reported, no gate** | the user sets the number after the first run |
| **confident wrong route** (accepted a route, wrong id) | **0 — the only fatal class** | fatal |
| fell back to `ask-chips` | counted and printed | allowed |
| questions > `max_questions` | fail | fail |
| output outside the closed sets | fail | fail |
| confidence-vs-correctness calibration | **printed as a table** | printed |

The old `min_conf = 0.62` and `≥ 27/30` were invented numbers for an unmeasured model, and a
gate authored before the measurement gets tuned until it passes. PR2 **reports**; the user
picks.

**The real fallback if the 7b scores poorly:** rules + `ask-chips` with no model at all. That
is still a working product — tagged capture, ids, one confirm row — and it needs no GPU. The
old escape ("PR3 swaps the model behind one config line") had no destination: the only other
resident option is `qwen3-coder:30b`, which §2.3 shows cannot be used.

Private rules get coverage too: `tests/concierge.sh` also picks up an optional
`~/.config/dots-work/concierge-utterances.jsonl` and runs the same scorer against it, skipping
with a printed note when absent. `lint.sh` stays unchanged — nothing private enters the repo.

---

## 9. Interfaces

| Domain | What D08 needs | What D08 gives |
|---|---|---|
| **conventions** | `ids.py` `cap_` minting (§1.1 — already defined), `registry.db`, `dots-reg msg/find`, §7.1 envelope. **Three requests:** (a) an additive `fx` object on the envelope; (b) the `main-<role>` reserved standing-name form with its own validator branch and two `names.sh` vectors (§2.2's grammar rejects it today); (c) an **estimating convention** — what one agent-hour and one token-k mean, whether review and retries count | the first `fx.capture_*` and `fx.deny` consumer |
| **D04 agent org** | `main-pm`, `main-plan` (§2.1 reserved names), `on_demand` wake, `dots-factoryd` for the digest | one-line `propose_only` reply contract; `fx.deny` as the proxy-execution guard |
| **D06 token economy** | `budget.json` / `dots-spend check` for the confirm row and the hand-off pre-check; `spend.db` `source=local` rows (D06 PR10) | metered local-model rows, parked in `meter.jsonl` until then |
| **D07 trackers/ERP** | `dots-erp comment` (D07 §5.1) as the **only** mirror path; `links` for "which tracker owns this project"; **D07 P1 and P4 must land first** | the `cap_` → `TASK-` alias edge on promotion |
| **D03 day/week** | reserve slot state; planner placement | `intent=interrupt` lane envelope |
| **D02 cc live actions** | `dots.cc ask` (**D02 owns it**, §12), Decision inbox | the return path for its questions |
| **D10 menus removal** | nothing. `Super+D` is a later one-line alias | removes nothing itself |

---

## 10. Public-repo and constraint compliance

| Constraint | How this plan respects it |
|---|---|
| 1 · dots is public | `rules.toml` carries generic route ids only; project slugs, private routes and match words come from `~/.config/dots-work/work.conf`; fixtures are hand-written generic; no 142 MB blob exists any more; `lint.sh` enforces, including key-shaped strings |
| 2 · timetrack local-only | separate store, no shared row, `locality.sh` asserts no timetrack import |
| 3 · never-send, ERP read-only | `[never]` is a **code** deny list that data may only extend (§2.2); no mail or Slack transport resolves whatever a route is called; `erp_mirror` needs a user `confirm_id` and goes through `dots-erp comment` alone. **Turning ERP read-only into write is the user's decision, folded into `[C-3]`** |
| 4 · design needs approval | the panel, chips and bind are `[C-4]`; nothing renders until approved |
| 5 · Python / Go, QML for the shell | Python router, QML panel, zero TypeScript |
| 6 · model routing | local `qwen2.5:7b` only, behind an `/api/ps` guard; **no remote tier at all**, so no egress and no credential; `claude-opus-5-5` denied in code; every local output validated against a closed set **and** a match-token check |
| 7 · no Actions | `tests/all.sh` + lefthook only; the live-model lane is opt-in and outside `all.sh` |

**No utterance, digest, project slug or `inbox_recent` row leaves this machine on any path in
this plan.** That is a consequence of deleting the remote tier, not a policy bolted on.

---

## 11. PR breakdown

### 11.1 The estimating basis (stated, because none exists yet)

The sibling domains are 4.6x apart on the same unit — D07 is 21.5 h / 940k (≈ 44k/h), D06 is
26.5 h / 3.24 M (≈ 122k/h), and revision 1 of D08 was ≈ 9.5k/h. `00-conventions.md` defines
no convention, so D08 states its own and asks conventions to adopt one (§9):

> **1 agent-hour** = one Sonnet implementer's wall-clock on that PR, including its own test
> runs and retries. **1 token-k** = total input + output across every agent on that PR,
> including the review pass. On that basis this repo runs ≈ **45k tokens per agent-hour**,
> matching D07 (the closest sibling: Python package + CLI + local test suite).

Revision 1 was under-costed by ~4.7x on tokens. Re-estimated below. **PR1 and PR2 are the
calibration points** — their actuals re-tune the rest.

### 11.2 Spine — zero cross-domain dependencies

Every row below depends only on earlier D08 rows plus conventions deliverables that are
already specified (`ids.py` `cap_` minting, `registry.db`, `dots-reg find/msg`). Each
degrades in-domain per §7.

| # | PR | Scope | Depends | Agent h | Tokens k | Human min |
|---|---|---|---|---|---|---|
| 1 | **visible tagged capture** | extend `CaptureCard.qml` with the chip rows and one merged confirm line; mint `cap_<hex>`; append `{capture_id, text, tags}` to `captures.jsonl`; `Esc` writes too; `captureArgv` gains `capture:cap_<hex>` and `create_dot_taskrc` gains `uda.capture.*`; **the dimmed `Tab agent` hint and its swallowed key (`:75,99`) are removed** — hide-not-grey; `W1` restores `Tab` as the hand-off key; scenes. **No registry, no envelope, no routing, no SQLite** | — | 2.5 | 110 | 15 |
| 2 | **rules engine + golden set (report only)** | `dots-concierge` package; `rules.toml` + schema + extend-only `work.conf` overlay; `deny.py`; match engine; `id`/`agent`/`role` split resolved against a fixture registry; 30 hand-written fixtures; deterministic scorer that **reports** + calibration table; optional private utterance file. **Rules only, no model** | 1 | 4.0 | 180 | 25 |
| 3 | **`inbox.db` + CLI** | SQLite WAL store (now there is a second writer); `capture`/`route`/`inbox`/`reconcile`; fallback jsonl adoption; **taskwarrior loop closed both ways**; **`Ctrl+R remind` goes live** (`CaptureCard.qml:76-78,100`): one chip `1h · tomorrow · next week` → `task <uuid> modify scheduled:<when>` via the CLI, so the row appears in `Time > Reminders` (D03-11 edits it from there); 200-char truncation; 0700/0600; draft deletion | 2 | 3.5 | 160 | 20 |
| 4 | **digest writer** | `digest.json` ≤ 2,400 B with `inbox_recent` as `LIMIT 12`; `rules.digest.txt`; built **on demand at summon**; `sum(components) <= budget_tokens` assertion; `no budget source` degradation | 3 | 1.0 | 45 | 5 |
| 5 | **local router, seam-tested** | `/api/ps` resident check; `keep_alive: 0`, `num_ctx: 4096`, `format: json`; closed-set validation + match-token overlap; recorded-transcript seam as the default; `CONCIERGE_LIVE=1` live lane outside `all.sh`; `meter.jsonl`; **a one-off report of cold-load latency and `gate.py`'s hit rate during a summon** | 4 | 4.0 | 180 | 20 |
| 6 | **panel + bind** | `modules/concierge/`; `dots.concierge toggle/query`; one-row confirm; `max_questions` per `[C-7]`; `draft.json`; `Esc` path; bind on the existing **`Super+Alt+N`**; `keybind-help.sh` row; ghostty `dots.concierge` popup **plus** the `dots.*` window-rule family entry (`H:133-153`) and a `ghostty/popup-concierge.tmpl`; `expected-targets.txt` rows; scene suite | 5 | 7.0 | 320 | 35 |

**Spine total: 22.0 agent hours · ≈ 995k tokens · 120 human minutes.**

PR1 alone delivers tagged capture with ids and a confirm line — something the user can feel
in ~2.5 agent hours. Abandoning after any row leaves a working surface, which is the point:
the old plan's escape hatch ("an abandoned run leaves no half-built surface") was also its
failure mode, because abandoning at PR3 of 9 bought nothing at all.

### 11.3 Wave 2 — sized on the §11.1 basis, scheduled by the master plan

The master plan (`ROADMAP.md`) has since placed every cross-domain dependency in a phase, so
these are sized now at ≈ 45k/h. **W1 is the core of the assistant ask** — without it the
concierge only inboxes and never reaches `main-pm` / `main-plan`.

| W | PR | Scope | Needs | Agent h | Tokens k | Human min |
|---|---|---|---|---|---|---|
| **W1** | **hand-off + reply surface** | `dots-reg find --role pm\|plan --kind main` → `dots-reg msg` with the §2 envelope (`fx.capture_intent`, `mode: propose_only`, `fx.deny`); the reply row read back from `mailbox`, rendered in the panel ≤ 200 chars with the `cap_` id; budget pre-check via `dots-spend remaining --json` when it exists, else `no budget source` on the confirm line (hand-off still allowed, ≤ 15/day, 30 s cooldown); specialist not live ⇒ `inboxed · no specialist` — **no wake in W1**, the wake arrives with D04 `F3`; Sonnet-pinned; seam-tested against a fixture mailbox | conventions `C7` (mailbox), D04 `F1` (the `main-*` names live), D06-3 optional | 4.0 | 180 | 20 |
| W2 | ledger metering | `meter.jsonl` → `source=local` rows; the confirm line reads spend from `spend.db` instead of the jsonl | D06 PR10 | 1.0 | 45 | 5 |
| W3 | interrupt lane + ERP mirror | `intent=interrupt` → `timetrack plan interrupt --propose` only (D03 `[P-14]`); `erp_mirror` via `dots-erp comment` behind a `confirm_id` (`[C-3]`) | D03-9, D02 `dots.cc ask`, **D07 P1 + P4** | 2.0 | 90 | 15 |
| W4 | voice capture | — | a **standalone opt-in proposal**, re-raised only after the spine is in daily use | **deferred, not planned** |

**Wave 2 total (W1-W3): 7.0 agent hours · ≈ 315k tokens · 40 human minutes.**

---

## 12. Decisions for the user

Recommended option first. Nothing is applied without approval.

| # | Decision | Options | Recommend |
|---|---|---|---|
| `[C-1]` | Router engine | **local `qwen2.5:7b-instruct-q6_K` only, skipped when a 27-30b is resident, `ask-chips` otherwise** · add a remote Haiku tier behind a cap · no model at all, rules + `ask-chips` | the 7b alone. The old "fits beside a 30b on 24 GB" claim is **false**: 24,564 MiB total, 18 GB + 6.3 GB of weights before any KV cache. So `keep_alive: 0`, `num_ctx: 4096`, and an `/api/ps` guard so a capture never evicts a resident model and never degrades `gate.py`. Dropping the remote tier also deletes the egress question, the credential question and the cap arithmetic — and `ask-chips` was always free |
| `[C-2]` | Voice capture | **not now: text only, re-propose as its own opt-in after the spine is in daily use** · build whisper.cpp Vulkan now · never | not now. 4 h + 35 h-min for a 142 MB pinned blob, a nix line and a locality proof that **cannot work** (whisper is a child process; the audit hook sees only its own interpreter, and `locality.sh:68-69` fails closed) — to avoid typing one sentence the panel echoes back anyway. Push-to-talk is already available (`H:429`) when voice is actually wanted |
| `[C-3]` | What the concierge may write, **and whether ERP read-only becomes write** | **inbox only; `erp_mirror` settable only by an explicit user confirm, written via `dots-erp comment` alone** · let `main-plan` mirror on promotion · never mirror | user-confirm. This is the decision that turns today's ERP read-only state into a write path, so it is yours, not an agent's. One rule, said once (§2.8): `erp_mirror` needs a `confirm_id`, no specialist can set it, and the write goes through D07's audited allow-listed binary — never the skill path, never a `Task.description` |
| `[C-4]` | Capture surface and bind | **Quickshell panel on the existing `Super+Alt+N`, ghostty popup as the degraded path, text only** · move to `Super+D` · terminal popup only | keep `Super+Alt+N`: re-teaching a bind is a real ADHD cost and the old gain was one fewer modifier, gated on otter removal. `Super+D` becomes a second alias in a one-line follow-up after D10 |
| `[C-5]` | Capture intent in the envelope | **carry it as `fx.capture_intent`, and ask conventions to add `fx`** | `fx.*`: `interrupt` and `idea` are capture concepts, not messaging intents. Conventions §7.1 has no `fx` field today, so this is an additive interface request, not an assumption |
| `[C-7]` | **How many questions the concierge may ask per capture** | **`max_questions = 1`** — one row, lowest-confidence chip only · **up to 3**, one row each, stacked (the brief's "asks 1-3 questions") · 0, chips only | 1: the brief also says "ten seconds, 0 clicks" and rev 1's three-screen flow was the thing reviewers cut. But rev 2 applied 1 as a default against your plain words, so it is asked. Flipping to 3 is a config line plus 2 scenes, no schema change |
| `[C-6]` | The routing gate's numbers | **PR2 reports the score; you pick `min_conf` and any gate after the first run. One fatal class: confident-wrong-route = 0** · ship `min_conf = 0.62` and `≥ 27/30` now | report first. A gate authored before the measurement gets tuned until it passes, and a 7b's self-reported confidence is uncalibrated anyway — which is why §2.3 adds a match-token check that does not trust the model |

---

## 13. Open and unverified

1. `qwen2.5:7b` routing accuracy is **unmeasured**. PR2's golden set reports it; the user
   decides. The named fallback is rules + `ask-chips` with no model at all.
2. Cold-load latency for the 7b at `num_ctx: 4096`, `keep_alive: 0` — PR5 measures it against
   the ten-second promise, together with `gate.py`'s hit rate during a summon.
3. Whether D02's Decision inbox accepts a `cap_` id as a `subject`, or needs its own id.
4. `digest.json` ≤ 600 tokens is asserted as ≤ 2,400 bytes — a proxy, not a tokenizer.
5. Wake-to-reply latency for an `on_demand` specialist. A wave-2 measurement; until then the
   confirm line says `answers in a toast` and promises no number.
6. Whether conventions will adopt the `main-<role>` standing-name form, the `fx` envelope
   field and an estimating convention (§9). All three are requests, not assumptions; D08
   routes by `role` + `kind=main` so that (b) failing costs nothing.

*Resolved since revision 1:* the Hyprland release flag (`H:429` proves it works on 0.57.2),
and the `locality.sh` lane (parallel, not serial — `all.sh:73`).

---

## 14. Review notes — minors rejected

| Rejected | Why, in one line |
|---|---|
| "Offer press-and-hold as the recommended `[C-4]` mic mode" | the citation is correct and recorded (`H:429`), but voice is cut entirely — there is no mic mode to recommend |
| "Ask the conventions domain for a numbered PR list, then replace `conv`" | D08 cannot manufacture another domain's PR list; instead every `Depends` now names the specific conventions deliverables (`ids.py` `cap_` minting, `registry.db`, `dots-reg find/msg`), and the request is logged in §9 |

One review claim was **factually stale** and is recorded rather than acted on: `domains/` now
holds `00-conventions` and D01-D07, D08, D10-D12, so the five "nonexistent" domains do exist
as documents. The underlying objection stood anyway — those documents are not PR-sized against
a shared convention — so §11 splits the spine from an unestimated wave 2 regardless.
