# Old PRs, re-derived against the foundation

Source: `../../.audit/agentic-factory/ROADMAP.md` [old].
Its hours and minutes are estimates in four token units, ±2× [old].

> 112 old PR ids (110 + 2 conditional): 37 keep · 44 change · 28 merge · 3 drop.

Verdicts:

- **keep**: still wanted as written. It becomes a factory job, built through the ladder, not by hand [T15, T13].
- **change**: still wanted, edited by the named ticket.
- **merge**: folded into a new-work item `NW-nn` (`new-work.md`) or a slice `Snn` (`build-order.md`).
- **drop**: not wanted under the foundation.

Not counted: the one-line `settings.json:79` edit [old].
It is still `claude-opus-5-5` today (checked 2026-12-10) → slice `S01`.

Two old blockers are gone:

- PR3 `feat/cc-close-tab` merged (#87, Time > Close sub-tab).
- `local:b2690e` (timetrack `dbs.py` locking) is handled by `3b0f2e0` (untracked promote).

---

## 1. Phase 0 [old] (22)

| id | verdict | reason | ticket |
|---|---|---|---|
| `G-0` | change | strip names/emails from HEAD; repo-wide lint with a private denylist; add `.audit/` `.claude/` to `.gitignore` → `S03` | T09 |
| `G-2` | change | the model-routing guard becomes an AGT policy row + SessionStart assert → `S07` | T13, T24 |
| `D11-1` | keep | first job, wallpaper: each tile shows its own colours | T15 |
| `N1` | keep | first job, notifications: `×` dismisses; renders the two look PNGs for `[P0-16]` | T15, T12 |
| `N2` | keep | notifications job: expiry + retention | T15 |
| `N3` | change | "urgency" follows the loudness tiers: incident sound+banner, urgent banner, rest badge | T12 |
| `N11` | change | #80 (notif autostart) already starts the dots shell, not swaync; the job's gate-fails-on-base check decides what is left | T02, T15 |
| `D03-0` | merge | Free window + chips → the concierge next-step list `S17` | T06 |
| `D03-1` | keep | salah typed API + geo to private config; planner input → placed in `S19` | T10, T09 |
| `D03-2` | merge | detour = "no next step shown" → `S17` | T06 |
| `D10-1` | change | name/email scrub moves to `S03`; otter unhook stays a backlog job behind `[P0-6]` | T09 |
| `P1` | keep | wrong-numbers job: ERP status stops saying `off`; fixtures only, no live ERP | T12, T15 |
| `D06-1` | merge | meter → ledger `S05` | T11 |
| `D08-1` | merge | tagged capture → concierge `S17` | T14 |
| `D02-1a` | keep | first job, dead buttons: verb registry + 9 live controls | T15, T12 |
| `D02-1b` | keep | dead-buttons job: 39 `off(` sites → verbs, hide-not-grey | T15, T12 |
| `D03-3` | change | planner store with fixed typed blocks, 30% reserve, before salah → `S19` (Opus review) | T10, T14 |
| `D03-4` | keep | one focus engine, no 25-min pomodoro → placed in `S19` | T10 |
| `D03-5` | merge | now-surface + NEXT → `S17` and `S19` | T06, T10 |
| `C1` | change | ids for task, run, ask, approval; 7 role names → `S04` | T02, T08, T14 |
| `C2` | merge | name module folds into `C1`: far fewer names | T14 |
| `C3` | change | run-record store replaces the agent registry → `S04` | T23, T02 |

---

## 2. Phase 1 [old] (23)

| id | verdict | reason | ticket |
|---|---|---|---|
| `C4` | merge | worktree-per-run is the lease → foreman `S12` | T02 |
| `C5` | drop | one task = one session; nothing long-lived to migrate | T23 |
| `C6` | merge | lifecycle sweep → foreman `S12` | T08 |
| `C7` | merge | approvals → broker `S08`; agent mailbox dropped (no debate, one voice) | T14 |
| `C8` | merge | lint/pre-commit → `S03` | T09 |
| `G-3` | merge | branch/PR grammar → foreman gate `S12` | T13, T02 |
| `G-6` | merge | draft ceiling + bounded retries → foreman ladder `S12` + trust ladder `S20` | T13, T15 |
| `F1` | change | honest status = run records + ops watcher; panes named by role → placed in `S14` | T12, T14 |
| `F2` | change | the daemon hosts foreman + watcher; the feed carries runs and asks → placed in `S12` | T14 |
| `A1` | change | Live list = runs + asks, blocked first → job `J6`, week 5 | T11, T14 |
| `A2` | change | Cost tab = the daily view; per-task human minutes dropped | T11 |
| `A5` | keep | wrong-numbers job: ERP mirror honesty | T12, T15 |
| `N4` | keep | notifications job: grouping, Clear, undo | T15 |
| `N5` | change | policy table = the interrupt and loudness rules | T12 |
| `N6` | change | tiers per the loudness rules; salah = incidents + adhan only | T12 |
| `N7` | keep | notifications job: ack/snooze/done store; zero dead controls | T06, T12 |
| `N8a` | change | Waiting rows = ranked ask cards + notifications | T08 |
| `N9` | keep | dead control: "N logged" becomes real rows | T12 |
| `D06-2` | merge | ledger, unified with the bench ledger → `S05` | T09, T11 |
| `D06-3` | change | readers + hard caps ($3/day, $15/week, 120M fresh/week) | T09, T11 |
| `D06-4` | change | ring has 4 tiers: 70/85/95/100 | T09 |
| `P2` | keep | links table: bookkeeping is the factory's; fixtures until the company gate | T08, T07 |
| `P3` | change | skill fix stands; any ERP side waits for the gate | T07, T09 |

---

## 3. Phase 2 [old] (24)

| id | verdict | reason | ticket |
|---|---|---|---|
| `D02-2` | change | `dots-act` spend gate reads the hard caps; backlog after `J1` (depends on `D02-1a`) | T09 |
| `D02-3` | change | local mail readable; Slack after the gate; see open Q2 | T09, T07 |
| `D02-4` | merge | decision rows = ask cards → `S08` | T08 |
| `N10` | merge | Claude Code permission asks → AGT PreToolUse → ask card `S07`/`S08` | T14 |
| `A4` | keep | dead-buttons job: row verbs via `dots-act` (Opus review) | T12 |
| `A6` | keep | small IPC wiring | — |
| `D08-2` | change | router = BAML typed route; golden set → bench tasks; rules → rule table | T24, T16, T21 |
| `D08-3` | change | capture store = task records; `Ctrl+R` remind stays | T14 |
| `D08-4` | merge | 2,400 B digest → concierge 8k context pack `S16` | T23 |
| `D03-6` | change | return card = "resume after a day away" → placed in `S17` | T06 |
| `D03-7` | keep | calendar writer; planner input → job `J5`, week 4 | T10 |
| `D03-8a` | change | Plan tab = morning plan bookend, 70% → job `J5`, week 4 | T10 |
| `D03-10` | keep | QS block picker; depends `[P0-6]` | — |
| `D03-11` | keep | dead-buttons job: Reminders verbs | T12 |
| `TT-4` | change | timetrack gap-ask job only; no S/M/L keypress | T11 |
| `D06-5` | change | attribution kept for interactive Claude sessions (cheap share by count needs every task) → placed in `S10` | T11, T02 |
| `D06-11` | drop | task estimates + `calib`: estimate accuracy not picked | T11 |
| `P6` | keep | zero-token archive; backlog after the company gate | T08, T09 |
| `P9` | keep | archive summary by a cheap model, schema-checked (BAML, `NW-22`); backlog after the company gate | T13 |
| `P7` | merge | evening recap → planner bookends `S19` | T10 |
| `D10-2` | keep | cheatsheet; backlog | — |
| `D10-3` | keep | launcher harness; backlog | — |
| `D10-6` | change | `dots.ask` card = concierge summon; salah card stays; backlog (`S17` summon runs on a fixture/CLI) | T14 |
| `G-4` | merge | return view → next step / resume `S17` | T06 |

---

## 4. Phase 3 [old] (21 + `A9`)

| id | verdict | reason | ticket |
|---|---|---|---|
| `D06-6` | merge | no shadow phase; brake = AGT deny at the cap → `S10` | T11, T24 |
| `D06-7` | change | keep `remaining --json` + `budget.json`; drop the forecast → placed in `S10` | T11 |
| `D06-8` | merge | enforcement = cap hard stop `S10`; raising is an ask | T09, T08 |
| `A3` | change | the 4 cards = daily view cards | T11 |
| `A9` | change | (conditional) renders the fixed chart + live runs; still behind `[P2-8]` | T14 |
| `P4` | change | allow-list per T09, each write an ask; after the gate (Opus review) | T09, T07 |
| `P5` | change | HD comment writer after the gate; may go standing after 5 clean | T07, T21 |
| `P8` | merge | grammar → foreman gate; name grep → `S03` | T09 |
| `D02-5` | merge | the send gate is the broker: deny by default, ask, inject | T14, T07 |
| `D02-6` | change | Slack reply after the gate, via the broker, behind `[P3-1b]` | T07, T21 |
| `D02-7` | merge | answering an agent = ask card → `S08` | T14 |
| `D02-8` | keep | dead-buttons job: salah honesty pass (`[P0-4]`) | T12 |
| `N8b` | keep | notifications job: presets after this block / after a prayer | T10 |
| `D08-5` | change | router guard = GPU lease + BAML | T17, T24 |
| `D08-6` | change | concierge panel = ranked next steps + ask cards, one voice | T14 |
| `W1` | change | hand-off to board / planner / foreman, not `main-pm` | T14 |
| `D10-4` | keep | launcher `z:` `o:`; backlog | — |
| `D10-5` | keep | launcher `m:` `>`; backlog | — |
| `D10-7` | keep | binds + cheatsheet commit; backlog | — |
| `D11-2` | keep | wallpaper job: fill the visible screen | T15 |
| `D11-3` | keep | wallpaper job: two segments (`[P3-8]`) | T15 |
| `D03-9` | change | only incidents break a block; urgent CEO asks now, others queue; a big ask about to expire as "no" also interrupts (flag from `NW-12`, banner `NW-13`); a broken block is parked with a resume note and the day replanned (`NW-30`); shutdown = evening bookend → job `J5`, week 4 | T10, T12 |

---

## 5. Phase 4 [old] (18)

| id | verdict | reason | ticket |
|---|---|---|---|
| `F3` | merge | dispatcher → foreman `S12`; caps + GPU lease | T09, T17 |
| `F4` | merge | pipeline runner → foreman `S12`, reusing the bench | T14, T15 |
| `F5` | change | injection safety stays (memory re-entering packs); agent messaging dropped | T22, T14 |
| `F6` | merge | supervision → ops watcher `S14` + run budgets | T02, T14 |
| `F7` | merge | sweep/archive/cleanup → foreman `S12` | T08 |
| `F8` | drop | approvals → broker; GPU measurement already done by the bench | T14, T17 |
| `A8` | change | retire ERP mod + Artifact after the gate (`[P4-4]`, Opus review) | T07 |
| `D02-9` | keep | screenshot-to-agent; backlog | — |
| `D02-10` | change | allow-list per T09; `make-ticket` waits on open Q1; after the gate | T09 |
| `D02-11` | keep | lint widening; final sweep | — |
| `D06-9` | change | weekly review: plan vs actual, cheap share, spend, ratchet changes, standing approvals, demotions → placed in `S21` | T10, T11, T16, T21 |
| `D06-10` | change | local runs metered as tasks for cheap share by count; one ledger → placed in `S21` | T11 |
| `W2` | merge | concierge metering → run records + `D06-10` | T02 |
| `W3` | change | interrupts per the loudness rules; ERP comment after the gate | T12, T07 |
| `D10-8` | keep | delete `OT/`; backlog | — |
| `D10-9` | keep | window-rule deletions; backlog | — |
| `D10-10` | keep | drop the nix package; backlog | — |
| `D10-11` | keep | retire `herdr-tsk` (`[P4-5]`) | — |

---

## 6. Phase 5 [old] (2 + `P10`)

| id | verdict | reason | ticket |
|---|---|---|---|
| `D03-8b` | change | week view with the 70% band; backlog after week 6, because the old PR needs 2 weeks of planner use | T10 |
| `G-7` | keep | docs convention | — |
| `P10` | keep | (conditional) Linear read, parked behind `[P1-15]` | — |

---

## 7. What the counts mean

1. **Keep (37)**: the first jobs (dead buttons, wrong numbers, notifications, wallpaper) and a backlog of menus, launcher and cleanup jobs. All run through the factory [T15].
2. **Merge (28)**: mostly old plumbing (registry, leases, mailbox, dispatcher, brake). The thin slices replace it [T14, T15].
3. **Change (44)**: the biggest group, for three reasons:
   - the caps are hard now [T09, T11]
   - ERP and Slack wait for the company gate [T07]
   - the org is the charter's crew, not `main-*` agents [T14]
