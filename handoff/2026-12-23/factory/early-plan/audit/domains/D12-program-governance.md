# D12 Program governance — how this gets planned, sized, approved, built

> Read this file, answer 5 questions, press one key. 4 more answers are queued behind them.

PLAN ONLY. Nothing below is built. Builds on `domains/00-conventions.md`.
Revision 2 — rewritten after three reviews. What changed and what I rejected: §17.

---

## 0. Do this before you read on — one line, no PR, no tokens

`~/.claude/settings.json:79` is `"model": "claude-opus-5-5"`.

That is the **session default model**. It is why `228,171,282` Opus 5.5 tokens ran today under a
rule that says never. No hook can intercept a session default — a `PreToolUse` hook sees only the
`model` argument of an `Agent` call. Line 3 of the same file already pins
`ANTHROPIC_DEFAULT_OPUS_MODEL: claude-opus-5`; line 79 overrides it.

```
edit ~/.claude/settings.json:79   "model": "claude-opus-5-5"  →  "claude-opus-5"
```

This is a finding, not a decision — `pstack-models.md` and `CLAUDE.md` already say never.
`G-2` exists to stop it coming back, and its done-definition is 48 h of `ccusage` at zero.

---

## TL;DR

1. **63 domain items + 6 governance PRs.** All sized. Budget of record ≈ `2,181,000k` tokens
   ≈ **1.8 days like today**. §4.5 says why that is not the `1,159,000k` revision 1 claimed.
2. **Your cost is ≈ 32 h of per-item attention** — plus reading 12 designs and ~45 decisions,
   which are **not counted**. The calendar follows the attention cap you set: §4.3.
3. **Phase 0 ships 5 things you can feel, no rule change, no dependency**: the `.gitignore` leak
   fix, wallpaper palette, notification dismiss/timeout/actions, Free-window detour fix, the
   id/name/registry core. `191,000k`.
4. **Decision load: 5 live now, 4 queued, ~40 deferred to domains.** §2. Recommended first.
   `[P-7]` caps it: silence for 7 days = the recommended option, logged, reversible.
5. **Three standing rules need your words**: never-send, ERP read-only, timetrack local-only.
   Each is now its own decision (`[P-3a]`, `[P-3b]`, `[P-3c]`), not one bundled yes. §2.3.
6. **Public-repo leak is worse than revision 1 said.** `.audit/`, `.claude/` and 3 more paths are
   untracked **and unignored** — and **23 tracked files in HEAD already name the company, your
   full name and your work email.** The first is `G-0`, two lines plus a test. The second needs
   your answer: `[P-6]`.
7. **Phase 0 and Phase 1 each end in a gate** where the answer may be *stop*. §9.2.
8. Next step after your yes: **`settings.json:79`, then `G-0`, then Phase 0's four parallel items.**

---

## 1. Outcome for you

| Promise | Mechanism |
|---|---|
| You never read a wall | the week's state renders into **`dots-overview` and the existing "Waiting on you" queue** — governance adds no surface you must visit |
| Every feature has a size before you discuss it | §4.4 priors for ordering; each domain's own table is the budget of record (§4.5) |
| You approve from a picker, never prose | every decision is an `AskUserQuestion` row, recommended option first, **≤ 5 live at a time** |
| An unanswered question never stalls the program | `[P-7]`: 7 days of silence = the recommended option, logged, one-key reversible |
| You are never the bottleneck twice | unattended runs stop at **draft PR**; bounded retries then halt and surface one item |
| Spend cannot surprise you | **one** hard stop on factory-tagged runs + one plain spend line. No ladder until there are actuals |
| Stopping is always allowed | a gate after Phase 0 and Phase 1; a parked phase leaves a working system |

---

## 2. The decision list

Nothing is applied without a yes. Recommended option is first in every row.
**True count: 5 live + 4 queued + ~40 deferred to the owning domain** (51 rows are listed in §2.4
before de-duplication; several are the same decision reached from two research files).

### 2.1 Live now — five, and no more than five

| # | Decision | Options | Recommend because |
|---|---|---|---|
| `[P-6]` | **Company data already published in HEAD** | **scrub history with `git filter-repo`, force-push, rotate nothing** · accept and document, move only new work behind `work.conf` · make the repo private | 23 tracked files name the org, its repo names, your full name and work email. No secrets, so nothing needs rotating — but standing constraint 1 is violated in HEAD today, not just in the worktree. Evidence: `R5` |
| `[P-7]` | **What happens to a question you do not answer** | **7 days of silence = the recommended option, applied, logged, one-key reversible** · the item parks until you answer · nothing moves without an answer | ~45 pickers over ~10 weeks is an attention budget you do not have. Excluded from this rule: `[P-3a]`/`[P-3b]`/`[P-3c]`, `[P-6]`, and anything irreversible — those wait for your words |
| `[P-1]` | Phase 0 scope | **`G-0` `G-2` `W1 W2` `N1 N2 N3` `P1` `C1 C2 C3` `M1` `T1` — 13 ids, `191,000k`** · drop `T1`+`M1` (`153,000k`) · conventions only | 5 visible wins, zero rule changes, zero dependencies, inside the ceiling. §9.1. Revision 1 advertised 8 ids and graphed 18 at `284,000k` — over its own ceiling. Fixed |
| `[P-2]` | Program token budget | **one hard stop: `300,000k`/wk of factory-tagged spend, plus one spend line. No ladder. The number is PROVISIONAL** · `250,000k` hard · no ceiling | A ladder needs actuals it does not have (n = 1 day), and §4.5 / `PLAN §8` admit the token columns are not yet one unit. So: the `300,000k` is a placeholder that only has to be *not absurd*; D06 PR2's first full week of ledger data re-derives it and the picker is re-asked **once**, with the measured number beside the guess. The ceiling counts **only** runs tagged with a factory item id; your ordinary interactive sessions are never throttled. §4.3 |
| `[P-8]` | `home/private_dot_config/dots-work/erp-tracking/` | **keep it untracked and `.gitignore`d, hand-copied like `work.conf`** · move it to a private repo · redact and track it | It is a company skill in a public tree. One line, and `G-0` already ignores the parent `dots-work/`. Not covered by `[P-7]` only because `G-0` needs the answer in Phase 0 |

### 2.2 Queued — asked when their phase is next, not now

| # | Decision | Needed before | Recommend |
|---|---|---|---|
| `[P-5]` | Unattended ceiling | Phase 1 | **draft PR only, never auto-merge** — you keep the last click; X02 §5 |
| `[P-3a]` | Rule change 1: never-send → user-initiated-send | Phase 2 | **approve as worded (§2.3)** — and read the enforcement mechanism in §2.3 first, it is the whole change |
| `[P-3b]` | Rule change 2: ERP read-only → write-allow-list | Phase 2 | **approve as worded, 3 verbs not 4** — the Task-description append is dropped, see §2.3 |
| `[P-3c]` | Rule change 3: token totals per ticket leave the machine | Phase 4 | **export a bucketed band (S/M/L), not a raw count** — lower egress for the same usefulness |

`[P-3a]`/`[P-3b]`/`[P-3c]` are separate rows on purpose. They have different blast radii: the first
can email a customer, the third puts a signal about your work intensity in a company system.
A single yes must not cover all three.

### 2.3 The three standing rule changes, worded exactly

Copy these words. They are deliberately narrow.

**Change 1 — never-send becomes user-initiated-send. `[P-3a]`**
> Outbound mail, Slack and chat replies are allowed **only** when the user presses send on a
> draft the user can see and edit. QML stays network-free (`cc-ui.sh:93` keeps its rule).
> **No agent, hook, daemon or workflow may send.**
>
> *Enforcement, because "refuses a non-interactive caller" is not a mechanism.* A Go binary
> invoked by argv cannot tell `CcState.qml` from a daemon — both are argv execs by the same uid.
> So: on a real input event the UI mints a **single-use capability token**, TTL ≤ 10 s, written
> 0600 to `~/.local/state/dots-send/` (outside the repo). The gate verifies the token, **burns
> it**, and refuses when it is absent, expired or already burned. A parent-process / session
> check is defence in depth, never the only check.
>
> *The log holds metadata only*: timestamp, channel, recipient **hash**, draft id, outcome.
> No subject, no body, no plaintext recipient. 0600, outside the repo. A `lint.sh` rule asserts
> no message-body field exists in the log schema.
>
> *When the Secret Service is locked or absent* (memory `locked-secret-service-blocks-electron`),
> the gate **refuses** and says so. It never falls back to an on-disk token.
>
> `act-stub` is replaced by an argv-exactness assert, not deleted.

**Change 2 — ERP read-only becomes ERP write-allow-list. `[P-3b]`**
> The Control Centre may write exactly **three** things to the ERP: a comment on an HD Ticket,
> an HD Ticket status transition, and a ToDo assignee fix (template T4). Everything else stays
> read-only. `delete_document`, `run_sql`, `run_python`, `cancel_document` stay forbidden.
> Writes go through a Python wrapper holding the allow-list, never the raw MCP, never from QML.
>
> **The Task `description` append is NOT in the allow-list.** Revision 1 granted it as verb 3 and
> contradicted memory `erp-notes-in-hd-comments` — which its own §6 restated two sections later.
> Notes go in HD Ticket Comments. If you ever want the description append, it needs its own
> decision row citing and overriding that memory in your words.
>
> Every write carries a deterministic idempotency key `<LONG-ID>:<trigger>:<date>`, checked
> before send, so a queued-then-replayed write cannot duplicate a comment or a transition.

**Change 3 — timetrack local-only gains one named exception, and it is not timetrack. `[P-3c]`**
> **Timetrack data does not change: no clock event, no human minute, no attendance row ever
> leaves the machine or enters the ERP.** The exception is a *different dataset*: on resolve, one
> line in an HD comment carrying **exactly three fields** — task id, agent token count (or its
> S/M/L band), agent minutes. Nothing else.
>
> *What a reader can infer, stated plainly*: anyone who can read HD comments — the company's
> Helpdesk users, not just you — can combine these with the ERP's own timestamps and infer
> **relative effort per ticket**. Agent minutes proxy for human effort more closely than the
> old wording admitted. The recommended option in `[P-3c]` exports the **band**, not the count,
> for that reason.
>
> `locality.sh` gains a rule asserting the factory package imports nothing from timetrack
> (conventions §11 #7).

If a change is a no, its dependent items (`A1`-`A3`, `E3`, `T2`'s egress half) move to the parked
list. The rest of the program is unaffected.

### 2.4 Deferred to the domain that owns them — ~40 after de-duplication

Already researched with a recommendation. They do not block Phase 0, and `[P-7]` resolves any of
them that goes unanswered for 7 days.

| Id | Decision | Owner | Recommended |
|---|---|---|---|
| `[D-1]`…`[D-12]` | registry location, ledger fields, leases, name space, daemon prompt, **ledger dir (now fixed in Phase 0 — see §4.6)**, tab-per-task, SQLite+mirror, sdk bypass, company lint, pre-commit, herdr-projects | conventions | as written in `00-conventions.md:574-587` |
| L15 D1-D7 | send gate, ERP daemon, token/time join, module vs tab, spec size, pre-commit, salary lint | D02 / D05 | `L15-tests-lint-gates.md:216-222` |
| X04 D1-D5 | ledger source, default limits, local fallback, spend-per-ticket egress, reserve share | D06 | own reader; **see `[P-2]`**; ask first; **see `[P-3c]`**; 15% |
| X05 D1-D6 | retire 25-min timer, free window, re-plan trigger, reserve size, XP, block locality | D03 | yes; yes; on tap + fixed hour; 15%; up-only; local |
| X07 D1-D6 | inline reply, tier names, salah+VIP, snooze presets, retention, Done semantics | D01 | see `[P-3a]`; `focus/salah/dnd`; no by default; `10m / after block / after Asr / tomorrow`; 72h; source-resolve |
| X08 D1-D5 | router engine, local STT, concierge write scope, inbox→ERP mirror, keybind replacement | D08 | local first, Haiku on miss; yes; inbox only; separate store; yes |
| X01 D1-D5, X02 D1-D5 | daemon language, ledger home, cost-ledger scope, breach action, first roles, max live agents, draft-PR, wake model, plan queue | D04 / D06 | Python; local SQLite (§4.6); allowed; **one hard stop, `[P-2]`**; concierge+projects+planner; 5 hard 3 default; yes; events only; user approves weekly |

### 2.5 Already pre-approved by memory — no question needed

| Rule | Source | Effect on this program |
|---|---|---|
| Design changes need approval | `design-changes-need-approval` | every domain's design lands as a decision row, never applied by an agent. **A lead that disagrees with a §4.4 row emits a `proposals/` delta, never edits the sizing data** — §4.4 |
| 1 builder + 1 verifier + fix-if-needed, no panels | `workflow-token-efficiency` | the workflow shape at §5 is fixed, not a choice |
| Questions via `AskUserQuestion`, recommended first | `questions-via-askuserquestion` | this list is already in that shape, now capped at 5 live |
| I execute, not hand over | `i-execute-not-hand-over` | no command lists handed back; merges and tests are mine. **This is also why §4.5's human minutes are not counted twice** |
| ERP: notes in HD comments, never a Task description | `erp-notes-in-hd-comments` | §6, and rule change 2 drops the description append |
| dots is public; private specifics hand-copied | `dots-public-repo-rule` | **`G-0` needs no decision — this memory already authorises it.** `R0`, `R5`, `[P-6]` |
| timetrack is local only | `timetrack-rebuild-plan` | rule change 3 is scoped to **agent tokens**, never timetrack rows |
| Tests run locally, no CI | `dots-tests-run-locally`, `lefthook.yml:4-8` | §7 |
| Python + Go for logic, QML for shell | `shell-languages` | no TypeScript anywhere in this program |

---

## 3. What exists today

| Fact | Cite |
|---|---|
| One gate: `bash tests/all.sh` on **pre-push only**. No pre-commit, no `.github/` dir at all | `lefthook.yml:4-8`; `.github/` absent (verified) |
| A new `tests/foo.sh` is auto-included; `*-ui.sh` auto-routes to the UI lane | `tests/all.sh:30-34`, `:78` |
| A suite that renders through chezmoi must join the serial list or it collides | `tests/all.sh:73` — serial list is `lint orgmanaged placement in-home theme fonts extra-tools-dryrun taskgate track` |
| `tests/expected-targets.txt` is read by **`tests/placement.sh` only**, which is in the serial lane | `grep -rln expected-targets tests/ nix/` → one hit |
| `tests/lint.sh` lints the **rendered output**, not the tracked tree | `lint.sh:3-4` renders into a tempdir first. A tracked-tree leak is invisible to it |
| Scene suites **exit 0 with no quickshell** — a box without it reports green | `cc-ui.sh:39-40` |
| ~45 buttons are inert through one `stub` flag; no backend exists for any | `stubs-inventory.md:3`, `modules/cc/parts/Btn.qml:7-21` |
| `act-stub` asserts the stubs exec nothing — making them real turns this red | `cc-ui.sh:300-301`, `modules/cc/tst/check.py:518-522` |
| Agent identity is a uuid + a 1-in-256 star word; **no lookup API** | `L07` s2, s8 |
| No `TASK-` id ever reaches `byTicket`: promote never follows token rows | `L11` s4, s3:109 |
| **Hook events that exist in this install**: `PreToolUse`, `PostToolUse`, `SessionStart`, `SessionEnd`, `Stop`, `SubagentStart`, `SubagentStop`, `UserPromptSubmit`, `Notification`. **`PreModelSwitch` does not exist** | `python3 -json ~/.claude/settings.json` keys; `grep -r PreModelSwitch home/ ~/.claude/` → only this run's own transcripts |
| `ccusage 20.0.40` installed, already reports claude + codex + pi together | `X04` s1, verified |
| **Today's spend, measured** (`2026-12-04`, snapshot — it grew during this run): `16,438` in, `7,163,089` out, `74,107,024` cache-write, `1,126,943,063` cache-read = `1,208,229,614` total | `ccusage daily --json` |
| **Total ÷ (in+out) = 168×.** This factor is what reconciles D12's numbers with the leads' | same |
| **Opus 5.5 ran today**: `228,171,282` tokens, index `$92.5`. Cause: `~/.claude/settings.json:79` | same, `modelBreakdowns`; §0 |
| **Fable ran today too**: `$53.2` index across `fable-5-2` + `fable-5-1`, under a sheet that says no Fable spend | same; `pstack-models.md` |
| No PR template in this repo; branch/PR grammar comes from conventions §2.2 | `.github/` absent |
| In flight: PR3 `feat-close-tab`, plus `feat-alert-to-pr`, `feat-close-registry`, `feat-untracked-promote`, `feat-work-journal`; `local:0ca662` is this plan's task | `ls .claude/worktrees/`, `dots-task list` |

---

## 4. Sizing

### 4.1 Method

```
class      bugfix | feature | refactor | infra | chore | research
size       S | M | L | XL                     (XL is a refusal: split it)
est        tokens_k (TOTAL, incl. cache reads) + agent minutes + human minutes
confidence high | med | low      (low = fewer than 5 samples in the class)
```

Rules, from `X04` §2.3 and §4:

1. **Never ask the agent for the estimate.** Models predict their own cost at correlation ≤ 0.39
   and underestimate. Estimates come from the class table.
2. **Cache reads dominate.** Today: `1,127M` cache-read vs `16.4k` input. One blended "tokens"
   number is the only comparable number, so `tokens_k` means **total**, and the cost index is
   reported beside it — never instead of it. **The domain leads used a different unit**: §4.5.
3. **Lock the estimate before work starts**, append-only, so the weekly review is honest.
4. **Human minutes are the real budget.** Agent time is cheap; your attention is not.
5. Cost is an **index**, not a bill: subscription spend is flat.

### 4.2 Unit costs — measured once, n = 1 day

| Unit | Measured | Index | Basis |
|---|---|---|---|
| Opus 5 | `502,750,562` tok → `$495.0` | `$0.98` / 1M | **measured, n = 1 day. Not a predictor** |
| Sonnet 5.5 | `370,259,636` tok → `$134.0` | `$0.36` / 1M | measured, n = 1 day |
| Haiku 5.5 | `70,788,205` tok → `$6.0` | `$0.09` / 1M | measured, n = 1 day |
| Opus 5.5 | `228,171,282` tok → `$92.5` | `$0.41` / 1M | measured, n = 1 day — **and banned**. See `R7`: by this index it is *cheaper* per token than Opus 5, so the ban's basis is the rule and the token count, not the dollars |
| One Sonnet research agent (reads a tree, writes one 14k file) | `370M / 25` | `15,000k` | **attribution estimate, not a measurement.** Divides a whole day's Sonnet spend by a session count. Every other Sonnet session that day is silently attributed to these |
| One Opus lead design doc (one domain) | `503M / 13` | `38,000k` | **attribution estimate**, same caveat — and the same day also ran Opus for this review round |
| One Haiku verifier (checklist against a doc) | `70.8M / ~25` | `2,800k` | attribution estimate |

Derived per-PR envelope. **It is a prior for ordering, not the basis of §4.4** — 37 of §4.4's rows
deviate from it, and §4.5 explains which number governs:

| PR size | lead | impl | verify | fix | total | index |
|---|---|---|---|---|---|---|
| S | — | 7,500k Sonnet | 2,500k Haiku | — | `10,000k` | `$3.3` |
| M | 5,000k Opus | 10,000k Sonnet | 2,500k Haiku | 2,500k Sonnet | `20,000k` | `$10.4` |
| L | 10,000k Opus | 18,000k Sonnet | 4,000k Sonnet | 3,000k Sonnet | `35,000k` | `$20.3` |

Blended program rate: 0.30 Opus + 0.60 Sonnet + 0.10 Haiku = **`$0.52` per 1M total tokens**.

### 4.3 Program totals, and why there is no week number

| | Tokens (total) | Index | Agent h | **Your minutes** |
|---|---|---|---|---|
| 10 lead domains — their own tables, ~100 PRs (§4.4's 55 non-conventions ids) | `1,973,000k` | ≈ `$1,026` | 303.0 | 1,785 |
| conventions `C1`-`C8` (no lead doc published; D12 prior) | `148,000k` | `$77` | 6.9 | 95 |
| D12's own 6 PRs (§11) | `60,000k` | `$31` | 3.8 | 55 |
| **Program** | **`2,181,000k`** | ≈ **`$1,134`** | **313.7** | **1,935 (≈ 32 h)** |

> ≈ **32 h of per-item attention** — **plus** reading 12 domain designs (this one is the shortest
> at ~600 lines), answering ~45 decisions, and the merges memory `i-execute-not-hand-over`
> assigns to you. Those are **not counted**.

**There is no "5 weeks".** Your attention is the governor, not tokens and not agent hours. Pick a
cap and the calendar follows:

| Your cap / week | Program length | Factory tokens / week | vs `300,000k` hard stop |
|---|---|---|---|
| 157 min (2.6 h) | ~12 weeks | `182,000k` | 61% |
| **195 min (3.3 h)** | **~10 weeks** | **`218,000k`** | **73% ← recommended** |
| 240 min (4 h) | ~8 weeks | `273,000k` | 91% — no headroom for variance |

The cap is **enforced by items falling out of the week**, not by hoping the total holds. When the
week's remaining human minutes cannot cover the next item, that item moves to next week and the
report says so in one line. `R9` measures the same task varying up to 30×; a total is not a
prediction.

### 4.4 The sizing table — priors for ordering and phase fit

63 domain items; D12's own 6 are at §11. `B-n` marks a beyond-brief item (§8).
`dep` is the blocking item, not every input.

> **These columns are D12 priors.** Where a domain lead published its own table, **the lead's
> numbers govern** (§4.5). These exist to order the work and check a phase against the ceiling.
> A lead that disagrees emits a row delta to `proposals/`, which renders as a decision row.
> **No agent edits sizing data or `program.yaml`** — memory `design-changes-need-approval`, `R10`.
>
> **Id namespace (rev 3, critic gap).** Every id in this table is read as **`D12-<id>`** — `W1`
> below is `D12-W1`, a sizing prior, never a PR label. The lead files own `W1` (D08's hand-off),
> `N5`-`N7` (D01), `A1`-`A5` (D05), `P2`-`P11` (D07/D03) under *their* meanings, and those are
> the labels `ROADMAP.md` uses. **Phase membership is `ROADMAP.md`'s, not this table's `Phase`
> column**, which is kept only as the prior that ordered the first draft. §9.1's phase table and
> dependency graph are deleted for the same reason.

**conventions — the long pole, starts in Phase 0**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `C1` | `ids.py` single grammar + `dots-id` argv seam | chore | M | 15,000 | 45 | 10 | — | 0 |
| `C2` | `factory_names.py` + `tests/names.sh` vectors | feature | M | 15,000 | 45 | 10 | C1 | 0 |
| `C3` | registry db + `dots-factoryd` read path + `dots-reg` read verbs | infra | L | 35,000 | 100 | 15 | C1 | 0 |
| `C4` | leases replace derived claims | infra | M | 20,000 | 55 | 10 | C3 | 1 |
| `C5` | `dots-reg migrate --dry-run` over 13 ws / 25 tabs / 15 agents | chore | M | 15,000 | 40 | 20 | C3 | 1 |
| `C6` | lifecycle + sweep + cleanup report | feature | M | 20,000 | 55 | 10 | C4 | 1 |
| `C7` | mailbox + messaging contract | feature | M | 20,000 | 55 | 10 | C3 | 1 |
| `C8` | lint / locality / pre-commit gates | chore | S | 8,000 | 20 | 10 | C2 | 1 |

> **`C6` and `H2` are destructive. Acceptance criteria, not prose — §4.7.**

**D11 wallpaper + palette — cheapest relief in the program**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `W1` | expose matugen `primary/secondary/tertiary` in `wp.py`, rebuild cache | bugfix | S | 8,000 | 20 | 5 | — | 0 |
| `W2` | picker swatches bound per wallpaper + contrast re-check | bugfix | S | 8,000 | 20 | 5 | W1 | 0 |

**D01 attention + notifications**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `N1` | dismiss + per-urgency timeout + pause on hover | bugfix | M | 15,000 | 45 | 10 | — | 0 |
| `N2` | render `n.actions` as buttons + app icons from `desktopEntry` | feature | M | 15,000 | 45 | 10 | N1 | 0 |
| `N3` | grouping, categories, clear-all | feature | M | 15,000 | 40 | 10 | N1 | 0 |
| `N4` | rule table + DND tiers (salah / blocked agent / VIP / critical) | feature | M | 20,000 | 55 | 15 | N3 | 1 |
| `N5` | **B-7** digest on tier exit | feature | S | 8,000 | 20 | 5 | N4 | 3 |
| `N6` | **B-8** condition snooze: "after Asr", "until agent X finishes" | feature | M | 15,000 | 40 | 10 | N4, C3 | 3 |
| `N7` | **B-9** reason string on every hold or pass | chore | S | 5,000 | 15 | 5 | N4 | 3 |
| `N8` | **B-10** suppress popups when sidebar open or fullscreen | chore | S | 5,000 | 15 | 5 | N1 | 1 |
| `N9` | "Waiting on you" queue: Snooze / Done / auto-resolve by source | feature | L | 30,000 | 90 | 15 | N4, A1 | 5 |

**D02 Control Centre live actions — gated on `[P-3a]` / `[P-3b]`**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `A1` | Go send-gate binary + capability token + `tests/send-gate.sh` negative suite | infra | L | 35,000 | 100 | 20 | `[P-3a]` | 2 |
| `A2` | mail / Slack draft-then-confirm reply | feature | M | 20,000 | 55 | 15 | A1 | 2 |
| `A3` | ERP write allow-list wrapper (**3** verbs + idempotency key) | feature | M | 20,000 | 55 | 15 | `[P-3b]` | 2 |
| `A4` | agent allow / deny / answer via the mailbox | feature | M | 20,000 | 55 | 10 | C7 | 2 |
| `A5` | replace `act-stub` with an argv-exactness assert | chore | S | 8,000 | 20 | 5 | A1 | 2 |

**D03 day + week plan**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `P1` | Free-window state: suppress the detour nag when all agents work and none blocks | bugfix | S | 10,000 | 25 | 5 | — | 0 |
| `P2` | timeblocks with goals, bounded by the next salah | feature | L | 30,000 | 90 | 20 | P1 | 3 |
| `P3` | retire the 25-min timer; merge the two disjoint focus systems | refactor | M | 20,000 | 55 | 10 | P2 | 3 |
| `P4` | week laid out 80-90% + a named reserve block | feature | M | 20,000 | 55 | 20 | P2 | 3 |
| `P5` | **B-1** resume card captured at leave, shown on return | feature | S | 10,000 | 25 | 5 | P2 | 3 |
| `P6` | **B-2** if-then trigger line per block | feature | S | 5,000 | 15 | 5 | P2 | 3 |
| `P7` | **B-3** pre/post buffers as first-class blocks | feature | S | 8,000 | 20 | 5 | P2 | 3 |
| `P8` | **B-4** ideal time + acceptable window for recurring blocks | feature | M | 15,000 | 40 | 10 | P4 | 3 |
| `P9` | **B-5** shutdown ritual + one-tap day rating | feature | S | 10,000 | 25 | 10 | P2 | 3 |
| `P10` | **B-6** XP up-only, no streak loss, master off switch | feature | S | 8,000 | 20 | 5 | P9 | 3 |
| `P11` | bar shows N concurrent tasks, not the latest-started one | bugfix | S | 8,000 | 20 | 5 | C3 | 3 |
| `P12` | salah typed API + geo → `salah.conf` + R-geo (`D03-1`) | feature | S | 25 (D03 unit) | 70 | 20 | — | 0 |
| `P1b` | detour v2 state machine, one blocked-agent source (`D03-2`) | bugfix | S | 12 (D03 unit) | 35 | 10 | P1 | 0 |
| `P2a` | now-surface + `day.json` schema + countdown + NEXT (`D03-5`) | feature | S | 18 (D03 unit) | 50 | 10 | P3 | 0 |
| `P13` | calendar writer, local ICS, `url` validated at the writer (`D03-7`) | feature | M | 25 (D03 unit) | 70 | 20 | P2 | 2 |
| `P14` | Plan tab 8a: brief + list + NEXT + objectives line + read-only week strip (`D03-8a`) | feature | M | 24 (D03 unit) | 65 | 25 | P2a | 2 |
| `P15` | QS block picker + `dots.plan` IPC, fzf deleted (`D03-10`) | refactor | S | 10 (D03 unit) | 25 | 5 | P3 | 2 |
| `P16` | Reminders tab edit verbs through `dots-act` (`D03-11`) | feature | S | 12 (D03 unit) | 30 | 10 | P2a | 2 |

> **Rev 3 edit, from D03 §13.2.** `P1` is now `D03-0` (= `P1` + `P11`, 18k / 45 min / 10 min).
> `P4` + `P8` are `D03-8b` (Phase 5). The seven new rows carry D03's own unit (in+out, D03 §13.2)
> because §4.5 made the lead tables the register of record; this table is ordering-only, so the
> phase sums in §9 are **not** re-totalled from it. The two files now agree on ids and order.

> **`P3` must not land before `P2`.** Retiring the 25-min timer without timeblocks leaves no focus
> system at all. Same rule as `M2`/`M3` — §4.7.

**D04 agent org + herdr**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `H1` | daemon write path: lifecycle, coordinates, `fx_*` token mirror | infra | L | 35,000 | 100 | 15 | C3 | 1 |
| `H2` | workspace / tab / pane governance + `migrate --apply` | feature | M | 20,000 | 55 | 15 | H1, C5 | 3 |
| `H3` | pipelines as deterministic statecharts | feature | L | 30,000 | 90 | 20 | H1, C7 | 5 |
| `H4` | **B-11** atomic task checkout / single-assignee execution lock | infra | S | 8,000 | 20 | 5 | C4 | 1 |

`H5` (draft-PR ceiling for unattended runs) is **folded into `G-6`** — it was the same work in two
places, which is exactly the duplication §4.8 bans. `-8,000k`.

**D05 Agents panel** — ids renamed `V1`-`V4`: revision 1's `G1`-`G4` collided with D12's own
`G-n`, and D05's own doc calls them `A1`-`A10`, which collides with D02's `A1`-`A5`. §4.8.

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `V1` | new module skeleton + its own `-ui.sh` + spec file | chore | M | 20,000 | 55 | 10 | C3 | 2 |
| `V2` | hierarchy view: 4 cards, live run cards, attributed feed | feature | L | 30,000 | 90 | 20 | V1, H1 | 2 |
| `V3` | migrate `Time > Agents` into the panel | refactor | M | 15,000 | 45 | 10 | V1 | 2 |
| `V4` | remove the ERP claude mod + the Artifact | chore | S | 8,000 | 20 | 10 | V2 | 2 |

**D06 token economy — the prediction engine is mostly parked**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `T1` | transcript ingest + `message.id:requestId` dedupe + SQLite ledger (§4.6) | infra | L | 30,000 | 90 | 15 | — | 0 |
| `T2` | per-ticket join via `ids.resolve` — the `byTicket` fix | bugfix | M | 15,000 | 45 | 10 | T1, C1 | 1 |
| `T3` | estimate table as data + **"this week vs the last 4-week median", one line** | feature | M | 12,000 | 40 | 10 | T1 | 2 |
| `T5` | **one hard stop** at the `Agent`-tool hook point, plus the spend line | infra | M | 20,000 | 55 | 15 | T1 | 1 |
| `T9` | statusline rate-limit chip (`five_hour`, `seven_day`) | chore | S | 5,000 | 15 | 5 | T1 | 1 |

**Parked until there are ≥ 8 weeks of factory-scoped actuals** (`R9`: 30× variance; §4.2: n = 1):
`T4` EWMA × weekday index with P20/P80 bands (20,000k) · `T6` monthly re-fit job (10,000k) ·
`T8` reserve-then-settle (10,000k).

**`T7` (budget fallback chain) is parked outright.** A hook that silently swaps the model mid-session
makes every future quality regression unexplainable. If it is ever unparked, its acceptance
criterion is: **it may only REFUSE and print one line naming the budget. It may never substitute
a model.** `CLAUDE.md` says escalate one tier after one real failure — deliberately, by you.

**D07 trackers + ERP + archive**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `E1` | `links` table + `dots-link` across ERP / Linear / GitHub | infra | M | 20,000 | 55 | 15 | C1 | 4 |
| `E2` | poll sync (never push) + conflict rules | infra | M | 20,000 | 55 | 10 | E1 | 4 |
| `E3` | zero-token archive from template + links | feature | M | 15,000 | 40 | 10 | E1 | 4 |
| `E4` | typed debt on the ticket when scope is relaxed | chore | S | 8,000 | 20 | 5 | E1 | 4 |

**D08 concierge**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `R1` | capture seam + keybind + `cap_` ids | feature | M | 20,000 | 55 | 10 | C1 | 4 |
| `R2` | rules-first router, local model, Haiku on miss | feature | M | 20,000 | 55 | 15 | R1, C7 | 4 |
| `R3` | memory + rules store, structured, compacted by code | feature | M | 15,000 | 45 | 10 | R2 | 4 |
| `R4` | local STT press-to-talk (whisper.cpp) | feature | M | 20,000 | 55 | 10 | R1 | 5 |

**D10 menus removal**

| Id | Item | Class | Sz | Tok k | Ag min | You min | Dep | Phase |
|---|---|---|---|---|---|---|---|---|
| `M1` | audit + keybind map + replacement matrix (22 otter + 14 ghostty + ~30 binds) | chore | S | 8,000 | 25 | 15 | — | 0 |
| `M2` | remove binds that already have a Quickshell replacement | chore | M | 15,000 | 40 | 15 | M1 | 5 |
| `M3` | build the missing replacements, then delete otter + the terminal menus | refactor | L | 30,000 | 90 | 20 | M2 | 5 |

**Row sums, checked by hand this revision** (until `G-1` unparks there is no automated check —
§11): the **59 rows in the tables above** = `978,000k` / 2,750 agent min / 650 you min. Plus the
4 parked D06 items described in prose (`T4` 20,000 · `T6` 10,000 · `T7` 15,000 · `T8` 10,000) =
**63 domain items, `1,033,000k`**. The parked four are excluded from every phase sum in §9.1.

### 4.5 Reconciliation — why the numbers moved

Revision 1 claimed `1,159,000k` / 54 agent h / 13 h of your attention. Every domain lead had
already published its own table, and they summed to `11,745k` tokens / 303 agent h / 1,785 min.
That is **89× apart on tokens and 6× on agent hours**. A ceiling cannot be approved off a number
no domain agrees with, so here is the row-by-row, and the cause.

**The token gap is a unit mismatch, not a disagreement.** `D08-concierge.md:673` states the leads'
unit explicitly: *"1 token-k = total input + output across every agent on that PR."* D12's unit is
**total, including cache reads** (§4.1 rule 2). Today's measured ratio is **total ÷ (in+out) = 168×**.
So the leads' `11,745k` is `≈ 1,973,000k` in D12's unit — the same order as D12's `1,049,000k`,
with D12 running **low by ~1.9×**, not high by 89×.

| Domain | D12 prior | Lead (in+out) | Lead × 168 | ratio | D12 ag h | Lead ag h | D12 you min | Lead you min |
|---|---|---|---|---|---|---|---|---|
| conventions | `148,000k` | none | — | — | 6.9 | — | 95 | — |
| D11 | `16,000k` | `210k` | `35,280k` | 0.5× | 0.7 | 5.0 | 10 | 30 |
| D01 | `128,000k` | `775k` | `130,200k` | 1.0× | 6.1 | 25.0 | 85 | 160 |
| D02 | `103,000k` | `1,390k` | `233,520k` | 2.3× | 4.8 | 35.5 | 65 | 275 |
| D03 | `144,000k` | `955k` | `160,440k` | 1.1× | 6.5 | 41.0 | 100 | 200 |
| D04 | `101,000k` | `1,230k` | `206,640k` | 2.0× | 4.8 | 53.0 | 60 | 320 |
| D05 | `73,000k` | `1,260k` | `211,680k` | 2.9× | 3.5 | 40.0 | 50 | 165 |
| D06 | `145,000k` | `3,240k` | `544,320k` | 3.8× | 6.8 | 26.5 | 95 | 205 |
| D07 | `63,000k` | `940k` | `157,920k` | 2.5× | 2.8 | 21.5 | 40 | 155 |
| D08 | `75,000k` | `995k` | `167,160k` | 2.2× | 3.5 | 22.0 | 45 | 120 |
| D10 | `53,000k` | `750k` | `126,000k` | 2.4× | 2.6 | 33.5 | 50 | 155 |
| **total** | **`1,049,000k`** | **`11,745k`** | **`1,973,160k`** | **1.9×** | **48.8** | **303.0** | **695** | **1,785** |

**What governs, and why:**

| Column | Number of record | Why |
|---|---|---|
| tokens | **the lead's, × 168** | the lead sized its own PRs with its own file list. D12 divided a day's spend by a doc count — an attribution estimate (§4.2). The `168×` factor is measured, and `program.yaml` will carry the unit name beside the number |
| agent hours | **the lead's** | same reason. D12's 48.8 h for 303 h of published work was never defensible |
| human minutes | **the lead's** | this is the one number you actually spend. 1,785 + 95 + 55 = **1,935 min ≈ 32 h**, not 13 h |

> 32 h instead of 13 h is a **scope decision**, not a number to average away. If 32 h is too much,
> the answer is to cut phases at the §9.2 gates — which is what those gates are for.

`D06` at 3.8× is the outlier in both directions: its own doc says *"revision 1 was under-costed by
~4.7×"* and re-estimated upward. It is the most carefully sized domain, and the one most likely to
be right. D11 at 0.5× is the only domain where D12 was high.

The per-row crosswalk (`program.yaml` id ↔ domain PR id ↔ owning file, all ~100 lead PRs) is a
**prerequisite for unparking `G-1`** — §11.

### 4.6 Where the ledger lives — fixed now, not deferred

Transcripts carry company, cluster and ticket content. `T1` ingests them, so its location is a
Phase 0 constraint, not a `[D-6]` to settle later.

| | Rule |
|---|---|
| Location | `~/.local/state/dots-factory/` mode `0700`. Ledger `spend.db`, registry `registry.db` |
| Never | **anywhere under `/home/snoorullah/.local/share/chezmoi`.** Not the tree, not a fixture dir, not a cache |
| Asserted by | `locality.sh` rule (factory package writes only under `$XDG_STATE_HOME`), and a `repo-hygiene.sh` rule failing if any `*.db` / `*.sqlite*` is unignored in the repo |
| Fixtures | **synthetic and generated** — `TASK-2000-*`, `proj-a`, fabricated transcripts. Never copied from a real transcript |
| Retention | ledger rows kept 90 days raw, then rolled to daily aggregates. Estimates are append-only and never rolled (`§4.1` rule 3 depends on them) |
| Backup | one daily copy to `~/.local/state/dots-factory/bak/`, 7 kept, by the same zero-token cron that writes the spend line. A corrupted db loses ≤ 1 day |

### 4.7 Destructive-action invariants — acceptance criteria on `C6`, `H2`, `C5`, `M2`/`M3`, `P3`

Killing or renaming a pane can destroy a running agent's in-flight work and an unmerged worktree —
the `R2` situation today, with 5 live worktrees plus the untouchable `feat-close-tab`.

1. **Never act on a pane with a live child process.** Checked, not assumed.
2. **Never remove a workspace whose worktree has uncommitted or unmerged work.**
3. **`--dry-run` is the default** for `migrate` and `sweep`. `--apply` requires a user press.
4. **Every destructive action writes an undo record** (prior names, ids, coordinates) before acting.
5. **The sweep report lists what it skipped and why**, not only what it did.
6. **No keybind is removed in the same PR that would need its replacement.** §9 said this in prose;
   it is now a `keybind-help.sh` assertion: for every bind `M2` removes, the replacement target
   must already be in `expected-targets.txt`. Same shape binds `P3` to `P2`.

Test fixtures: a busy pane and a dirty worktree are each **refused** — in `tests/factory-plan.sh`
if `G-1` lands, otherwise in the suite that ships `C6`.

### 4.8 One source of truth

The brief's goal was to take load off, not to add a fourth place an item can drift. Revision 1 had
items in `dots-task`, `program.yaml`, the GitHub PR, D07's `links` table, and 9 ERP triggers.

| | Rule |
|---|---|
| Source of truth | **`dots-task`**. One item, one id, one hand-edited place |
| Every other surface | **derived, written by code**: `links` rows, the PR footer, the report. `program.yaml`, if it is ever built, is **generated** from `dots-task` + the ledger — never hand-maintained |
| ERP | `ERP: n/a - dots repo, personal tooling` for every item in §4.4. §6 |
| Asserted by | a `factory-plan.sh` rule that **no item id appears in two hand-edited files** |
| Id namespace | one grammar from `ids.py` (conventions §2.2). D05's items are renamed `V1`-`V4` and D12's keep `G-n`, so no id means two things |

---

## 5. Workflow shape per work item

One shape. No panels. No exceptions without a decision.

```
Opus 5 lead  ──►  Sonnet implementer  ──►  verifier  ──►  fix-if-needed  ──►  draft PR
  design          one worktree           Haiku on S          only on
  + acceptance    + tests                Sonnet on M/L    high/med findings
  criteria
                        ▲
            local lane ─┘   llm / llm -r / pi for drafts, summaries, boilerplate
                            never reaches a commit without a deterministic check
```

| Stage | Model | Budget | Rule |
|---|---|---|---|
| lead design | `claude-opus-5` | 10-15,000k | only for M/L; S items skip it |
| implementer | `claude-sonnet-5-5` | 8-30,000k | one worktree, one item, fresh session |
| verifier | Haiku on S, Sonnet on M/L | 2,500-5,000k | sees **only** the diff + acceptance criteria |
| fix pass | Sonnet | ≤ 10,000k | high and med findings only; two cycles then halt and surface |
| local lane | `qwen3-coder:30b`, `qwen3.6:27b-coding` | free | **summaries, drafts, boilerplate, fixtures only** — §5.1 |

Hard rules in **every** `agent()` call:

1. `model` is set explicitly. Never `subagent_type: "fork"` — it inherits the parent's model.
2. **Never `claude-opus-5-5`.** §0 fixes the cause; `G-2` stops it returning.
3. Risky review (prod-adjacent, secrets, RBAC, migrations, cluster-wide) → `claude-opus-5`.
4. Prompt carries: *"Use `llm sum` on any output over ~200 lines; use `llm` for drafts; never let
   `llm` output reach a commit or the cluster without your own check."*
5. Acceptance criteria are written at **plan** time and judged verbatim at review. An objective
   check (`tests/all.sh <names>`, `qmllint`) runs **before** any LLM verdict — MAST measured +15.6%.
6. Max 5 live agents, 3 by default. Attention is the limit, not tokens.
7. **Every factory run is tagged** with its item id (worktree name + a `program` tag), so the
   ceiling in `[P-2]` can count factory spend and nothing else.

### 5.1 Budget enforcement — what a breach may and may not do

| Scope | Hard stop | On breach |
|---|---|---|
| one S item | 20,000k | halt, surface one line |
| one M item | 40,000k | halt; lead re-splits |
| one L item | 70,000k | halt; **L at 2× is a split, not a retry** |
| **week, factory-tagged only** | `300,000k` | **halt new factory dispatches. Queue, never substitute.** Plus one spend line in the existing report |
| incident reserve | 15% of the week, unallocatable | one-key override, always logged |

**Three things a budget breach may never do:**

1. **It may never throttle an untagged interactive session.** The ceiling counts factory runs with
   an item id. Your ordinary Opus sessions are outside it entirely.
2. **It may never route an implementer, verifier or reviewer stage to a local model.** `CLAUDE.md`:
   never give a local model anything it can act on unchecked. Throttling may degrade
   Opus → Sonnet → Haiku, and may send **summaries, drafts, boilerplate and fixtures** to the
   local lane. At the ceiling it **queues implementers**; it does not reroute them.
   Asserted in `tests/guard.sh`: at the ceiling in a fixture, a local implementer dispatch is denied.
3. **It may never substitute a model silently.** It refuses and prints one line naming the budget.
   This is why `T7` is parked.

---

## 6. ERP tracking plan — this program is `ERP: n/a`

Revision 1 had a 9-row trigger table that created one ERP Task per item, and a rule four
paragraphs later saying pure-dots items report `ERP: n/a`. **Every item in §4.4 is a dots-repo
item.** Rule 4 wins; it agrees with the `erp-tracking` memory, which scopes ERP tracking to
WorkOrg repos.

| What | Where it is tracked |
|---|---|
| every item in §4.4 and §11 | `dots-task` only. Turn ends `ERP: n/a - dots repo, personal tooling` |
| the §2 decisions, if you want an audit trail | **optional**: one `Decide:` Task (template T8), resolved with the chosen option. User-pressed |
| nothing else | no per-item Task, no status transition, no description append |

`G-5` (`dots-factory erp`, 20,000k, 1.2 agent h, **20 of your minutes**) is **cut from this
program**. It automated ERP Task creation for work that reports `ERP: n/a`. If you want it later
as tooling for *company* work, it gets its own sizing and sequences last.

**What survives, because you asked for it:** `D12-A3` = D07 `P4`/`P5` + D02 `D02-10`, the Control
Centre's ERP write allow-list. That is the "ERP fully integrated" feature from the brief — a
surface *you* press, not a pipeline.

**Rev 3, critic gap — the one place `ERP: n/a` is not the whole answer.** Building `P4`/`P5`/
`D02-10` is dots work. *Switching them on* against the real server changes company HD records,
which the `erp-tracking` rule scopes as company work. D07 `[E-9]` asks it as a decision:
recommended **one** `TASK-` + HD row for the go-live (`dots-task declare`, resolved with the three
PR links, note as an HD comment), the build PRs stay `ERP: n/a`, and every later write is its own
record because it *is* an HD comment with a `dots-*` marker.

Rules that still hold:

1. **Notes live in HD Ticket Comments.** Never set or edit a Task description (memory
   `erp-notes-in-hd-comments`). Rule change 2 no longer grants the append.
2. **Every ERP write is user-pressed.** The agent-allowed set is empty in this program. If it is
   ever non-empty, it is capped to **append-only comments**, and §2.3's idempotency key applies.
3. Project id comes from the **private map** in `~/.config/dots-work/work.conf`, never a file in
   this repo. `PROJ-00xx` ids and slugs are company data.

---

## 7. Execution rules

| Rule | Detail |
|---|---|
| **One worktree per item** | `<repo>/.claude/worktrees/<short-lower>-<slug>`, conventions §2.2 |
| **Branch** | `<type>/<LONG-ID>-<slug>` |
| **PR title** | `<LONG-ID>: <imperative summary>` |
| **PR body footer** | `Task: <id>` in the commit footer; `ERP: n/a - dots repo, personal tooling` |
| **PR body** | no `.github/PULL_REQUEST_TEMPLATE/` exists, so the grammar above is the template; over ~25 lines belongs in a committed doc |
| **Tests** | `bash tests/all.sh <names>` locally, always. Never wait on CI — there is none |
| **Gate** | `lefthook` pre-push runs the full suite; `[D-11]` adds a pre-commit running `lint.sh` + `names.sh` |
| **New suite that renders** | must be added to the serial list at `tests/all.sh:73` or it collides |
| **New rendered file** | one line in `tests/expected-targets.txt`, **and `placement` in the run line** — it is the only reader |
| **Unattended** | stops at **draft PR**; never auto-merge `[P-5]`; bounded retries then halt |
| **Merge** | mine to run, after green tests and your yes on the item |
| **Never** | touch `.claude/worktrees/feat-close-tab` while PR3 is in flight |

---

## 8. Beyond-brief features

### 8.1 The template (every proposal uses it, five lines, no prose)

```
B-n  <name>
  Ask            what the user gets, in their words
  ADHD outcome   the specific friction removed, one line
  Size           class · S/M/L · tokens_k · agent min · human min
  Dependency     the one blocking item
  Decision       the rule it changes, or "none"
```

### 8.2 Acceptance rule

Accepted when **all four** hold: (1) its ADHD outcome names a friction that exists today, with a
cite; (2) its size is S or M; (3) it changes no standing rule, or its change is already in §2.3;
(4) it has no dependency outside its own domain, or that dependency is in Phase ≤ n.

Fails any one → parked list with its size, re-offered at the next review. Nothing silently dropped.

### 8.3 The 15, and where they went

| # | Item | Lands as | Size |
|---|---|---|---|
| `B-1`…`B-6` | resume card · if-then line · pre/post buffers · ideal+window · shutdown ritual · XP up-only | D03 `P5`-`P10` | S/M |
| `B-7`…`B-10` | digest on tier exit · condition snooze · reason string · popup suppression | D01 `N5`-`N8` | S/M |
| `B-11` | atomic task checkout / execution lock | D04 `H4` | S |
| `B-12` | draft-PR ceiling for unattended runs | **folded into `G-6`** (was `H5`) | S |
| `B-13` | budget fallback chain | **parked outright** — §4.4 D06 | M |
| `B-14` | weekly + monthly calibration job | weekly in D06 PR9 (`T3`); **monthly is a picker** — D06 `[D-6]` / `DECISIONS [P1-14]`. Your words named "every month once", so it is asked, not parked. `calib` itself is filled by D06 PR11 (Phase 2), not by a review | S |
| `B-15` | reserve-then-settle for parallel agents | **parked** until 8 weeks of data | S |

Parked (L, or waiting on a rule, or waiting on actuals): `R4`, `H3`, `N9`, `T4`, `T6`, `T7`, `T8`,
`G-1`, and `E4` if `[P-3b]` is a no.

---

## 9. Phasing, ceiling fit, and the two gates

### 9.1 Phases — superseded by `ROADMAP.md` (rev 3)

Rev 2 carried a six-row phase table and a dependency graph in D12's own id namespace
(`D12-W1`, `D12-N5`…). The lead files reuse those letters for different PRs, and `ROADMAP.md`
phases the leads' PRs, so the two tables disagreed on what "Phase 3" contained. **The table and
the graph are deleted.** The phase of record for every PR is `ROADMAP.md`; the ceiling check per
phase is `ROADMAP.md`'s per-phase total against `[P0-13]`'s number once one exists. What
survives here: §9.2 (the two gates) and §9.3 (the ordering argument), relabelled to lead ids.

### 9.2 The two gates — where the answer may be *stop*

After Phase 0 and after Phase 1, one `AskUserQuestion`:

> **continue · park the rest · stop**

| Rule | Detail |
|---|---|
| A parked phase leaves a working system | no removed menu without its replacement; no disabled focus timer without timeblocks; §4.7 #6 |
| Nothing in flight at a gate | the gate runs when the phase's last item is merged, not mid-build |
| `stop` is not a failure | Phase 0 alone fixes the palette bug, the notification panel, the detour nag and the public-repo leak. That is a complete outcome |
| Phases 3-5 are the ones most likely to be parked | they are the biggest and the furthest from the frictions you named |

### 9.3 The first four — most ADHD relief per token

| Rank | Item | Tok k | Why first |
|---|---|---|---|
| **0** | `G-0` public-repo leak | 2,000 | Not a feature. One `git add -A && git push` publishes company data to a public repo today. Zero of your minutes |
| **1** | `D11-1` wallpaper palette (D12 prior `D12-W1`+`D12-W2`) | 16,000 | Not a cache bug — the picker was *designed* to show 3 constant `Theme` swatches and never exposes matugen `primary/secondary/tertiary`. Two small files, daily annoyance gone |
| **2** | `N1`+`N2`+`N3` dismiss, timeout, cards (D01's own ids) | 45,000 | "ugly as shit … literally unusable". Local-only QML + a policy table. No rule change, no registry, no send. Largest daily-friction drop in the program. The look itself is a picker, D01 `[D-15]` |
| **3** | `D03-0` Free window + task chips (D12 prior `D12-P1`+`D12-P11`) | 10,000 | The exact bug you named. Reads `agent-metrics.json` / `attention.json`, which already exist — it does **not** wait on the registry |
| **4** | `C1`+`C2`+`C3` ids, names, registry (conventions' own ids) | 65,000 | Gives nothing visible, unlocks D04, D05, D06, D07, D08. Starting it last costs a phase |

Run ranks 1-4 in parallel. Four worktrees, four items, one verifier each. `G-0` first, alone.

---

## 10. Artefacts, review cadence, and what you read on return

### 10.1 Layout

```
.audit/agentic-factory/        GITIGNORED by G-0 — never published
  00-brief.md                  your words, verbatim, frozen
  research/                    25 files, read-only from here on
  domains/00-conventions.md    the shared spec
  domains/D01..D12-*.md        one design per domain
  domains/proposals/           a lead's proposed row delta; renders as a decision row
  reviews/<id>-review.md       one Opus 5 review, risky docs only
~/.local/state/dots-factory/   spend.db, registry.db, bak/ — 0700, outside the repo (§4.6)
docs/shell/specs/<name>.md     one per new module, ≤ 60 lines (cc.md has 14 left)
```

`docs/factory/program.yaml` and `docs/factory/README.md` exist **only if `G-1` and `G-7` unpark**.
Until then the sizing table lives where it already is — in `.audit/`, read by you.

### 10.2 Review cadence

| What | Who | When |
|---|---|---|
| domain design | nobody — you read it | on return |
| **risky** domain design only (`A1` send gate, `A3` ERP writes, `T5` hard stop, `H1` daemon, `C4` leases) | one `claude-opus-5` reviewer | before its Phase starts |
| every other domain | no review | memory: no panels |
| implementation | one verifier per item, diff + acceptance criteria only | per item |
| weekly | one spend line + the decision queue, **rendered into `dots-overview` and the existing "Waiting on you" queue**. Deterministic, zero Claude tokens | automatic |
| monthly calibration | **a picker, `[P1-14]`** (D06 `[D-6]`): if yes, `dots-spend review --month` on the first Sunday; `calib` is filled by D06 PR11 from Phase 2 | monthly, if yes |

5 risky reviews × 15,000k = `75,000k`. That is the entire review budget.

### 10.3 What you see on return — in a surface you already visit

**Governance adds zero new surfaces.** There is no `dots-factory report` command to remember. The
same content renders into the "Waiting on you" popover and `dots-overview`:

```
FACTORY · phase 1 · 118,000k of 300,000k · 2 need you

  3 items merged · 1 draft PR waiting · 1 halted
  W1 W2 N1 done. N2 draft PR, needs your click.
  C3 halted: label length limit unverified (needs a lab herdr)

DECIDE (2)   — 2 more queued, 7-day default applies
  1  N4 tier defaults: salah blocks VIP?     [no (rec) / opt-in / yes]
  2  C3: run a lab herdr server?             [yes (rec) / skip the cap check]

NEXT  →  click merge on N2
```

Hard limits: TL;DR ≤ 12 lines. Decisions ≤ 5. Exactly one `NEXT`. Rendered by Python from
`dots-task` + the ledger. **No Claude tokens.**

---

## 11. D12's own PRs — Phase 0 is two of them

| # | PR | Scope | Phase | Ag h | Tok k | You min |
|---|---|---|---|---|---|---|
| `G-0` | **Public-repo leak, untracked half** | `.gitignore`: `.audit/`, `.claude/`, `home/private_dot_config/dots-work/`, `home/private_dot_local/private_bin/executable_erp-track-hook`, `executable_agent-claims` (`[P-8]` confirms the third). **Revert the company strings added to the tracked `home/private_dot_config/dots-work/task-discipline/SKILL.md`** — HEAD has 0 hits, the working copy has 1, so the next `git commit -a` publishes it. New `tests/repo-hygiene.sh` (parallel lane, renders nothing): asserts every one of those paths is ignored, **and** that `git status --porcelain` shows no unignored path matching `/work-org\|work-org\|product-a\|product-b\|product-c\|VPS-B/i`, **and** that no `*.db`/`*.sqlite*` is unignored (§4.6). Deterministic, so the gate fails on the *next* such file instead of a hand-kept list | **0** | 0.2 | 2,000 | 0 |
| `G-2` | **Model-routing guard, re-scoped to what a hook can do** | `dots-agent-guard` on **`PreToolUse` for the `Agent` tool**: denies a `model` argument matching `opus-5-5`. Plus a `SessionStart` assertion that the session model and `ANTHROPIC_DEFAULT_OPUS_MODEL` are not `opus-5-5` (this is the half that catches §0's cause). Plus a `lint.sh` grep of workflow scripts and skills. **`PreModelSwitch` is dropped — it does not exist in this install.** Scope line: *the hook covers delegated calls only; the session default is covered by the `SessionStart` assertion.* Denial/unknown counts go to `~/.local/state/dots-factory/guard.jsonl` and surface on the **existing statusline chip** — no dependency on `G-4` | **0** | 1.0 | 15,000 | 10 |
| `G-3` | Gates | pre-commit running `tests/lint.sh` + `tests/names.sh` (`[D-11]`); branch/PR grammar check; `expected-targets.txt` lines plus `placement` in every run line | 1 | 0.6 | 10,000 | 10 |
| `G-6` | Unattended policy (**was `G-6` + `H5`**) | Draft-PR ceiling (`[P-5]`), bounded retries then halt-and-surface, acceptance-criteria file per item, max-live-agents cap, per-run factory tagging for `[P-2]` | 1 | 0.8 | 10,000 | 10 |
| `G-4` | The return view | §10.3 rendered from `dots-task` + the D06 ledger **into `dots-overview` and the "Waiting on you" queue**. No new command. ≤ 12 TL;DR lines, ≤ 5 decisions, one NEXT. Zero Claude tokens. Golden-file test | 2 | 0.9 | 15,000 | 15 |
| `G-7` | Docs | `reviews/` convention, the beyond-brief template, the spec-split pattern, `docs/factory/README.md` (≤ 60 lines) | 4 | 0.5 | 8,000 | 10 |
| | **total** | | | **4.0** | **60,000** | **55** |

**Parked: `G-1`** (`program.yaml` + `dots-factory plan`, 15,000k, 15 min). Three reasons, all of
which must clear before it unparks:

1. It converts a markdown table into committed YAML that only matters while the program runs.
2. §4.8 names `dots-task` as the source of truth, so `program.yaml` must be **generated**, not
   hand-maintained — which is more work than revision 1 scoped.
3. The crosswalk does not exist. The ten domain files publish ~100 PRs; §4.4 has 63 ids in a
   different namespace. `program.yaml` would be seeded from ids no lead recognises. §4.5.

Until `G-1` lands there is no `tests/factory-plan.sh`, so **§4.4's arithmetic is checked by hand at
each revision of this file** (done for revision 2: 63 rows = `1,041,000k` / 2,910 / 690). When
`G-1` unparks, it carries these assertions: every item has a phase · the printed totals equal the
row sums · each phase's sum ≤ ceiling × 0.85 · no id appears in two hand-edited files · every id
parses through `ids.py`. Revision 2's hand-check: 59 table rows = `978,000k` / 2,750 / 650; + 4
parked D06 rows = 63 items / `1,033,000k`; phases sum to `1,038,000k` (includes D12's own 6 PRs);
row-sum total incl. parked = `1,108,000k`. All three agree with §4.4, §9.1 and §11.

**Cut: `G-5`** (`dots-factory erp`) — §6.

Order: `G-0` → `G-2` → `G-3` → `G-6` → `G-4` → `G-7`.

---

## 12. How this is tested locally

| # | Gate | Asserts |
|---|---|---|
| 1 | new `tests/repo-hygiene.sh` (parallel lane, renders nothing) | `.audit/`, `.claude/`, `dots-work/`, `erp-track-hook`, `agent-claims` are all ignored · `git status --porcelain` shows **no unignored path** matching the company pattern · no unignored `*.db`/`*.sqlite*` · **and over the tracked tree**: `git grep -liE` the company pattern returns only the allow-listed files (the lint suites' own patterns at `tests/{bar,cc,menus,moments,sidebar,launcher-*,layout,shell,track,lint,inbox-prep,session-ui,system-ui}.sh`, plus whatever `[P-6]` decides to keep) |
| 2 | new `tests/guard.sh` | `dots-agent-guard` **denies** `claude-opus-5-5` · **denies** an unparseable `model` field · **allows** `claude-opus-5` · fails open only on an error unrelated to the model field · `DOTS_GUARD=off` bypasses **and increments a counted bypass** · the `guard_unknown` counter increments on a malformed payload · at the weekly ceiling in a fixture, a **local implementer dispatch is denied** (§5.1 #2) |
| 3 | new `tests/send-gate.sh` — **negative cases are the primary assertions** | a send attempted from a **hook** is denied · from a **daemon** is denied · from a **subagent** is denied · with a **replayed (already-burned) token** is denied · with an **expired** token is denied · with **no token** is denied · with a **locked Secret Service** is denied with no on-disk fallback · the log schema has **no message-body field** · the transport is a **dry-run sink**, so no suite can ever emit real mail or Slack |
| 4 | `tests/lint.sh` new rules | no `opus-5-5` string in any rendered workflow script or skill · no message-body field in the send-gate log schema |
| 5 | `tests/locality.sh` new rule | the factory package writes only under `$XDG_STATE_HOME`, imports nothing from timetrack |
| 6 | `tests/keybind-help.sh` | no new binds from D12 · **for every bind `M2` removes, its replacement target is already in `expected-targets.txt`** (§4.7 #6) |
| 7 | `tests/expected-targets.txt` + `tests/placement.sh` | `x` lines for `dots-factory`, `dots-agent-guard`, `dots-send-gate`. **`placement` must be in the run line** — it is the only reader, and it is in the serial lane |
| 8 | pre-commit (`[D-11]`) | `lint.sh` + `names.sh` on every commit, so an agent that only commits locally is still linted |
| 9 | `tests/all.sh` | picks the new suites up automatically (`all.sh:30`). `repo-hygiene`, `guard` and `send-gate` render nothing → **parallel lane**, not the serial list at `:73` |

Run: `bash tests/all.sh repo-hygiene guard send-gate lint names placement`.
Never wait on CI; there is none.

---

## 13. Failure and degraded modes

| Failure | Behaviour |
|---|---|
| token ledger (D06) absent | the return view prints items and estimates with no actuals, headed `degraded: no spend data`. It never invents a number |
| ledger db corrupted or swept | restore the newest of 7 daily copies (§4.6); the append-only estimate rows are what the weekly review needs and they are never rolled |
| ERP unreachable | the write queues locally with its idempotency key and prints `ERP: deferred - <reason>`. Never a silent drop, never a retry storm, never a duplicate on replay |
| guard hook errors | **split by cause.** Model field names or resolves to `opus-5-5`, **or is unparseable** → **deny, exit non-zero**. Any other error → fail open, exit 0, log `guard_unknown`, **increment the counter that shows on the statusline chip**. A malformed payload is not a free pass on the one rule that says never |
| `DOTS_GUARD=off` | honoured, and **counted**. Every bypass is a line in the spend report |
| send gate: no token, expired, replayed, or Secret Service locked | **refuse**, one line. Never a fallback path |
| destructive herdr action meets a busy pane or dirty worktree | **refuse**, name it in the sweep report's skipped list (§4.7) |
| weekly factory ceiling hit | **halt new factory dispatches and queue them.** Never a silent model substitution; never a local implementer. One-key logged override |
| an item halts twice | it becomes a decision row, not a third retry |
| a decision goes 7 days unanswered | `[P-7]`: the recommended option applies, logged, one-key reversible — except the §2.3 rule changes, `[P-6]`, and anything irreversible, which wait |

---

## 14. Done definitions per phase — deterministic checks only

| Phase | Done when |
|---|---|
| **0** | `bash tests/all.sh repo-hygiene guard names lint placement` green · `ccusage` shows **0 Opus 5.5 tokens over 48 h** (the real test of §0 + `G-2`, not a fixture denial) · a new wallpaper's preview swatches differ from the previous one's in a scene PNG diff · `notify-send` → `×` dismisses, and a low-urgency card self-expires in a scene with a fake clock · `dots-overview focus` shows no detour chip in a fixture where every agent is `working` and none `blocked` · `dots-reg find --role impl --json` returns a row for a live pane · **then the §9.2 gate** |
| **1** | `dots-reg where <name>` prints a focus command that lands on the right pane · `fx_task` visible on every pane in `herdr api snapshot` · `byTicket` in the ledger contains at least one `TASK-` id · the hard stop **queues** an Opus subagent in a ceiling fixture and a local implementer dispatch is **denied** · a busy pane and a dirty worktree are each refused by `C6`'s sweep · **then the §9.2 gate** |
| **2** | the Agents panel renders the hierarchy from `factory.json` with `tests/agents-ui.sh` green · the ERP claude mod and the Artifact are absent from `tests/expected-targets.txt` · `act-stub` is replaced and `cc-ui.sh` green · **`tests/send-gate.sh` fully green (all 9 negative cases)** · **one loopback send**: a mail to an address **you own**, pressed by you, with one `send_gate.log` entry carrying the exact argv and the message arriving in the local `~/Mail` store. A real external reply is a **separate, user-performed step after the loopback passes** — never the gate itself |
| **3** | a week renders with a named reserve block and, under D03 `[P-21]`(a), days 1-3 blocked + days 4-7 budgeted (the ≥ 80% band is `D03-8b`'s, Phase 5 or `[P2-4]` option 2) · every block ends before the next salah in a fixture day · a resume card appears after a simulated detour · `D03-4` (one focus engine) lands only after `D03-3` (plan store) is merged (asserted) |
| **4** | the archive writes a summary with zero Claude tokens (ledger shows no spend for the archive run) · `dots-link` resolves one id across two trackers in a fixture |
| **5** | `keybind-help.sh` lists no otter bind and no `dots.*` ghostty menu class, **and every removed bind's replacement is in `expected-targets.txt`** · `otter-launcher` absent from the render · `tests/all.sh` fully green on a clean clone after `lefthook install` |

---

## 15. Risk register

| # | Risk | Evidence | Mitigation |
|---|---|---|---|
| `R0` | **Untracked leak** — `.audit/`, `.claude/`, `home/private_dot_config/dots-work/erp-tracking/`, `home/private_dot_local/private_bin/executable_erp-track-hook`, `executable_agent-claims` are all untracked **and unignored**. All five match the company pattern. One `git add -A && git push` publishes them. Worse: the **tracked** `dots-work/task-discipline/SKILL.md` has 0 company hits in HEAD and 1 in the working copy — the next `git commit -a` publishes it | `git check-ignore .audit/ .claude/` → rc 1, no match · `git status --porcelain` → the five `??` paths plus ` M .../task-discipline/SKILL.md` · `git grep -c` HEAD vs working copy on that file → 0 vs 1 | **`G-0`**: the explicit path list, the `SKILL.md` revert, and a **deterministic** `repo-hygiene.sh` rule on `git status --porcelain`, so the gate fails on the next such file instead of a hand-kept list. Needs no decision — memory `dots-public-repo-rule` authorises it. `[P-8]` only settles where `erp-tracking/` should live |
| `R5` | **Already published** — 23 tracked files in HEAD name the company, its repos, your full name or your work email. This is standing constraint 1, violated in HEAD, not in a worktree | `git grep -liE "work-org\|work-org" HEAD` → 23 files. By path:line: `nix/zen.nix:136-138,142,148-149` (`github.com/WorkOrg/work-infra`, `work-app`, `work-org-core`, `erp.work.example`) · `nix/pkgs/dots-inbox/dots_inbox/prep.py:45-47` (`mcp__work-org-erp__*`) · `home/private_dot_config/git/work:3` and `home/private_dot_config/otter-launcher/git-profiles.conf:4-5` (full name + both work emails) · `docs/superpowers/plans/2026-10-07-dots-consolidation.md:23,971,987`. 13 of the 23 are the lint suites' **own patterns** — allow-listed, not leaks | **`[P-6]`** is yours to answer. Until then: `G-0`'s tracked-tree rule (§12 gate 1) with the allow-list, so nothing new joins the 23. Note `tests/lint.sh:3-4` lints the **rendered** output, which is why a tracked-tree leak was invisible to every existing gate |
| `R1` | **PR3 collision** — `feat-close-tab` adds a `Close` sub-tab, `Actions.closeAnswer/closeRefresh`, a SUBS entry and `cc-ui.sh` scenes to the Time page | brief §"in flight" | No Phase 0 item touches `TimePage.qml` or `cc-ui.sh` SUBS (`D03-0`'s chips are bar-side; `D03-3`/`D03-4` touch timetrack, not the Time page). `D02-1a`, D05 `A1`/`A2` (migrate Time>Agents) and `TT-4` wait for PR3's merge |
| `R2` | **worktree collisions** — 5 other worktrees open | `ls .claude/worktrees/` | `feat-untracked-promote` overlaps `Actions.untracked`, which `A4` touches — `A4` is Phase 2. Before any item starts, `git worktree list` is checked and an overlapping item is parked, not merged over. §4.7 #2 makes this a refusal, not a convention |
| `R3` | **HD-nnnn held by another session** | brief | No ERP write from this program names `HD-nnnn`. §6 makes the program `ERP: n/a`, so there is no pipeline write at all |
| `R4` | **hook chain fails open and nobody notices** | `gate.py:10-13`, `:296` | Fail-open is kept **only for errors unrelated to the model field** (§13). Every `guard_unknown` and every `DOTS_GUARD=off` bypass is counted to `guard.jsonl` and shown on the **existing statusline chip** — no dependency on `G-4`, which is Phase 2 |
| `R6` | **program token overrun** | planning this cost ≈ `$1,100` index in one day | `[P-2]` hard stop on factory-tagged spend; L at 2× is a split not a retry; the local lane absorbs summaries and drafts only; 5 risky reviews total; the §9.2 gates let you stop |
| `R7` | **Opus 5.5 ran today under a rule that says never** — `228,171,282` tokens | `ccusage daily --json`, `modelBreakdowns`; cause at `~/.claude/settings.json:79` | **This is a compliance breach, not a measured overspend.** By D12's own §4.2 index, Opus 5.5 at `$0.41`/1M is *cheaper per total token* than Opus 5 at `$0.98`/1M. `D06-token-economy.md:533` already found why the dollar figure cannot be trusted: `agent_metrics.py:52` prices `opus-5-5` **below** `opus-5` (`4/20/5/0.20` vs `5/25/6.25/0.50`) and D06 §10.3 says *"verify against the live pricing page before trusting any 5.5 dollar figure"* — a check D06 PR1 already owns. So: **`$92.5` and `$89.0` are marked unverified** wherever they appear. The facts that stand are the **token count** and the rule. The basis of the ban is `CLAUDE.md`: 5.5 spends ~25% **more tokens** for the same work. Fix: §0, then `G-2` |
| `R11` | **Fable ran today too** — `$53.2` index across `fable-5-2` and `fable-5-1`, under a sheet that says no Fable spend | `ccusage daily --json`; `pstack-models.md` | Out of D12's scope to fix, but the same class as `R7` and the same cause shape: a default somewhere, not an agent's choice. §16 #7 |
| `R8` | **scene suites report green with no quickshell** | `cc-ui.sh:39-40` | Every §14 done-definition names a *scene assertion*, not a suite exit code |
| `R9` | **estimates are weak** — same task varies up to 30× in tokens; §4.2 is n = 1 day | `X04` §2.3 | Estimates are priors, locked append-only. `T4`/`T6`/`T8` are **parked** until 8 weeks of factory-scoped actuals; Phase 1 ships only the ledger, the `byTicket` fix and one line: *this week vs the last 4-week median* |
| `R10` | **design drift** — an agent "improves" a design or a size mid-build | memory `design-changes-need-approval` | Agents are read-only on `domains/`, `docs/shell`, and the canvas. A lead that disagrees with a §4.4 row writes `domains/proposals/<id>.md`; the return view renders it as a decision row. **No agent writes sizing data or `program.yaml`** |
| `R12` | **the program does not fit the week** | revision 1 planned `232,000k`/wk against a `250,000k` ceiling with 15% reserve — ~9% over before any variance | §4.3 drops the calendar and makes your attention cap the governor; §9.1 checks **every** phase against ceiling × 0.85 on the page where the ceiling is approved. The recommended cap (195 min/wk, ~10 weeks) runs at 73% |

---

## 16. Open and unverified

1. Workspace / tab / pane **label length limits** are undocumented — `C3` may halt. Needs a
   `herdr --session` lab server. Carried from conventions §14 #1.
2. The `cost-state` transcript line is undocumented and may move between Claude Code versions —
   `T1` must pin a fixture.
3. `rate_limits.spend_limit` plan-dependence is unverified — `T9` degrades to "no limit data".
4. `tests/expected-commands.txt` has no confirmed reader; treat as possibly dead. (`expected-targets.txt`
   **does** have one: `placement.sh`, verified.)
5. Installed herdr is `0.9.3`, docs are `0.9.5`.
6. **All `opus-5-5` and `fable-*` dollar figures in this file are unverified** pending the live
   pricing check D06 PR1 owns (`D06:533`). Token counts are measured.
7. Whatever set Fable as a default is unidentified (`R11`). One grep of `~/.claude/` and the pstack
   routing hook would settle it; it is not in this program's scope.
8. The per-row crosswalk between §4.4's 63 ids and the leads' ~100 PRs does not exist. It is a
   prerequisite for `G-1`, and the reason `G-1` is parked. §4.5.

---

## 17. Review notes — revision 2

Three reviewers filed 6 blockers, 10 majors and 5 minors across 2 passes. All blockers and majors
are fixed above. Two minors are modified rather than accepted as written:

- **`H5` in Phase 0 beside `M1`** (integration/minor): rejected as placed, accepted as substance.
  `H5` was the draft-PR ceiling for unattended runs — `[P-5]`-dependent, and no unattended run
  happens in Phase 0, so Phase 0 is the wrong place. It is **folded into `G-6`** (Phase 1), which
  was the same work in a second file. `-8,000k`.
- **"Downgrade every §4.2 confidence from `high` to `low`"** (adhd/minor): the four model-rate rows
  are one day's measured cost divided by one day's measured tokens — an arithmetic fact about
  today, not a sample of five. They are relabelled **"measured, n = 1 day. Not a predictor"**, and
  the three per-agent unit rows are relabelled **"attribution estimate"**, which is the reviewer's
  actual objection. A blanket `low` would have hidden which rows are measured and which are divided.

Everything else: accepted. The largest changes are §0 (the one-line cause of the Opus 5.5 leak,
which no hook could have caught), §4.5 (the 89× reconciliation, which turned out to be a unit
mismatch and moved the headline from 13 h to 32 h), §6 (the ERP plan collapsed to `ERP: n/a` and
`G-5` cut), and §9 (every phase now checked against the ceiling, with a stop gate after 0 and 1).

ERP: n/a - planning only, dots repo, nothing shipped.
