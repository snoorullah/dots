# Build order: thin slices, then the first jobs

> 22 thin slices in 3 weeks by Claude, then six jobs in weeks 4-6 by the factory.
> Your build time: 182 / 235 / 235 / 175 / 145 / ~50 min a week. The cap is 300 [T08].
> The company gate is checked at the end of week 7 at the earliest [T07, T06].

---

## 1. Rules for every slice

1. **Builder** [T15]
   - Opus 5 writes a short plan per slice. Sonnet implements, Haiku verifies the check.
   - Opus 5 reviews the slices marked **R** (secrets, policy, money, stores).
   - Never Opus 5.5 [T13, CLAUDE.md].
2. **One slice = one reviewed PR.** It is done when its check passes locally.
   - `tests/all.sh` runs here; there is no CI for dots (memory: dots-tests-run-locally).
3. **Thin.** Each slice does one real path end to end. Breadth comes later as factory jobs [T15].
4. **Sizes are estimates.**
   - Slices (S): new estimates, unmeasured.
   - Jobs (J): the old plan's figures, marked [old], ±2× [old].
5. **From week 4, every new part is a job the factory runs on itself** [T15].
6. **ERP**: dots is the personal public repo → `ERP: n/a`.

Taken by other sessions right now, not scheduled here:
`an HD ticket` (session `82788f7c`) and the pg-tenant base-backup task (session `df66527c`).

---

## 2. Week 0: one sitting before S01

| step | what | you | agent |
|---|---|---|---|
| `Q` | answer `open-questions.md` (7 pickers, recommended first) | 25 min | 0 |

---

## 3. Week 1: guard rails, records, the broker core

| # | slice | parts (new work / old PRs) | check | you | agent h |
|---|---|---|---|---|---|
| `S01` | Opus pin: `~/.claude/settings.json:79` → `claude-opus-5` | old `—` edit | `jq .model ~/.claude/settings.json` = `claude-opus-5` | 2 | 0 |
| `S02` | bench on main + bench issues 1, 2. **Reminder:** local `main` is 121 commits behind `origin/main`; branch from `origin/main` and `git pull` first | NW-01/02/03 | bench tests + `tests/all.sh` green | 20 | 3 |
| `S03` **R** | public-repo strip forward + name lint, private denylist | NW-05; `G-0` `C8` `P8` `D10-1` part | lint red on a planted name, green on HEAD | 25 | 3 |
| `S04` | run record v1 + spec schema v1 | NW-06/07; `C1` `C2` `C3` | validator rejects 3 bad specs; all 14 bench tasks validate | 15 | 3 |
| `S05` | one ledger + caps ($3/day, $15/wk, 120M fresh/wk; 70/85/95/100). **Warns only**: see the gap note below | NW-08; `D06-1/2/3` | fixtures cross each tier; `ccusage` parity on a fixture day | 20 | 4 |
| `S06` | GPU lease | NW-04 | 2nd claimant waits; lease freed after `kill -9` | 10 | 2 |
| `S07` **R** | AGT 4.1.0 policy + Claude Code PreToolUse (+ no-Opus-5.5 row) | NW-10; `G-2` `N10` | ≥ 15-call fixture table matches; strict mode fails closed | 30 | 5 |
| `S08` **R** | ask store + ask card + banner (incl. the `interrupt` flag for big asks near their deadline) | NW-12/13; `C7` `D02-4` `D02-7` | approve → one call; replay refused; deadline rule per size; big ask near deadline → banner | 35 | 7 |
| | **week 1** | | | **182** (incl. `Q`) | **27** |

**Gap note, Claude hard stop** [T11]: ticket 11 sets the cap now, but `S05` can only warn. A deny needs the AGT policy hook (`S07`) and raising it needs the ask store (`S08`). So the hard stop is `S10` in week 2, and interactive Claude has **no stop until `S10`**. Mitigation: weeks 1-3 need only ~5M fresh tokens against the 120M cap, and the 70/85/95 warnings show in `S05`.

---

## 4. Week 2: secrets, the foreman, the watcher, the knowledge base

| # | slice | parts | check | you | agent h |
|---|---|---|---|---|---|
| `S09` **R** | injector | NW-14 | fixture secret: 0 hits in transcripts + records; unapproved reuse refused | 20 | 4 |
| `S10` **R** | Claude cap hard stop; raising = an ask; interactive-session attribution; `remaining --json` | NW-09; `D06-6` `D06-8` `D06-5` `D06-7` | at 100%: deny + ask; approve → one raise; attribution covers an interactive fixture session | 45 | 7 |
| `S11` | pi pre-tool gate | NW-11 | pi fixture `git push` → blocked + ask | 10 | 2 |
| `S12` **R** | foreman: spec → cheap run → gate + scope → ladder → draft PR → PR babysitting (gate re-run, rebase, flaky re-run, review-bot fix, bounded) [T08]; the daemon that hosts it | NW-18; `C4` `C6` `G-3` `G-6` `F3` `F4` `F7` `F2` | cheap pass; 2 cheap fails → Sonnet; gate-file edit → rejected; red CI → 2 retries then ask; conflict → rebased | 60 | 11.8 |
| `S13` | merge-gate random 1-in-5 sampler (seeded) + endpoint lanes | NW-19/34 | 50 seeded runs → about 10 flagged; company → non-ZDR refused | 10 | 2 |
| `S14` | ops watcher (caps, stuck runs, failed gates, own heartbeat) + honest status from run records, panes named by role | NW-20; `F6` `F1` | stuck fixture → incident banner; killed watcher → visible fault | 35 | 5.7 |
| `S15` | domain files repo + checked write path | NW-23/24 | planted fake key blocked; clean proposal merged; revert works | 20 | 4 |
| `S16` | `qmd` + `mempalace` (day 1, per ticket 23) + pack builder with a turn cap per role + `code-review-graph` (read tools only) | NW-25/26/27/28; `D08-4` | pack ≤ budget, drops logged, chunks cited; every role's session ends at its turn cap; recall@5 table, qmd vs mempalace | 35 | 9 |
| | **week 2** | | | **235** | **45.5** |

---

## 5. Week 3: the crew, autonomy, measures, the ratchet

| # | slice | parts | check | you | agent h |
|---|---|---|---|---|---|
| `S17` | concierge: BAML route, ranked next step, summon, 8k pack, return card ("resume after a day away") | NW-21/22; `D03-0` `D03-2` `D03-5` `D03-6` `D08-1` `G-4` | golden captures route (report); next step never empty over a fixture day; seed/temp pass through; day-away fixture shows a resume card; triage + summary fixtures schema-valid | 45 | 7.7 |
| `S18` | advisory board: briefs → one merge → plan ask card | NW-29 | medium fixture → plan + ask; small skips the board | 20 | 4 |
| `S19` **R** | planner: specs + typed blocks + bookends; parks a broken block with a resume note and replans; salah typed API (its input); one focus engine | NW-30; `D03-3` `P7` `D03-1` `D03-4` | blocks end before salah; reserve ≥ 30%; specs validate; broken-block fixture → resume note + replan | 65 | 11.1 |
| `S20` **R** | rule table + standing approvals + demotion + ladder state + emergency call (10 min, written reversible runbook step only; no runbooks yet, so it refuses until one exists) | NW-15/16/17/36 | 5 clean → proposal; incident → Junior; never-standing rows locked; no runbook → no act, report written | 40 | 9 |
| `S21` | daily view + weekly review (plan vs actual, cheap share, spend, ratchet changes, standing approvals, demotions) + local runs metered as tasks | NW-31; `A2` `A3` `D06-4` `D06-9` `D06-10` | numbers equal a hand count of fixture records; weekly review file lists a fixture standing approval | 50 | 7 |
| `S22` | ratchet skeleton + bench tune/held-out split | NW-32/33 | escalation → valid bench task; no-gain change reverted; > 5-pt drop auto-reverted | 15 | 7 |
| | **week 3** | | | **235** | **45.8** |

Thin slices total: **652 min of you, ~118 agent h** (new estimates; the placed old PRs carry their [old] figures).
`mempalace` moved from the last slice of week 3 into `S16`: ticket 23 says day 1, and its write path (`S15`) lands first.
Claude tokens: about 7M fresh at the old plan's ~56k fresh per agent-h [old]. The weekly cap is 120M [T11].
Your company work also counts against that cap. If a week hits it, the slice waits; raising it is an ask [T09].

---

## 6. Weeks 4-6: the jobs, in turn [T15]

The factory runs these. The planner writes the spec and the foreman runs it cheap first.
Each job ends as a draft you merge (rung 1).
Pickers come as ask cards when a job is planned.

| order | job | old PRs | pickers | you [old] | agent h [old] | week |
|---|---|---|---|---|---|---|
| `J1` | dead buttons | `D02-1a` `D02-1b` `D03-11` `D02-8` | `[P0-3]` `[P0-4]` `[P0-5]` `[P0-15]` | 65 + 15 | 11.0 | 4 |
| `J2` | wrong numbers | `P1` `A5` `N9` | — | 30 | 5.0 | 4 |
| `J5` | planner surfaces | `D03-7` `D03-8a` `D03-9` | `[P2-3]` `[P2-4]` | 65 | 3.4 | 4 |
| `J3` | notifications | `N1` `N2` `N11` `N3` `N4` `N5` `N6` `N7` `N8a` | `[P0-16]` (two PNGs from `N1`) | 120 | 17.0 | 5 |
| `J6` | Live list | `A1` | — | 25 | 7.0 | 5 |
| `J4` | wallpaper | `D11-1` `D11-2` `D11-3` | `[P0-2]` `[P3-8]` | 25 + 10 | 5.5 | 6 |

**The `+15` (`J1`) and `+10` (`J4`)** are not in the old roll-up. They are a new estimate: your time to answer the jobs' pickers (4 for `J1` at ~4 min, 2 for `J4` at ~5 min) as ask cards. The old figures (65 and 25) were re-derived from ROADMAP and match.
`J5` and `J6` are old PRs a slice or a surface needs, so they run as jobs, not slices (see the table below). Their figures are [old] from ROADMAP.

Each job's check is the old gate [old]:

- `J1`: the 9 CC controls act; `Scratch.js` has one tab; no greyed control left.
- `J2`: ERP status shows `skipped`/`capped`/`off` truthfully on fixtures.
- `J3`: `×` dismisses; a low-urgency card self-expires on a fake clock.
- `J4`: wallpaper swatches differ in a scene PNG diff.
- `J5`: the Plan tab shows the morning plan; a calendar fixture is written; only an incident breaks a fixture block (an `interrupt` ask counts as one), the block is parked with a resume note.
- `J6`: the Live list shows runs + asks, blocked first, on fixtures.

The spec rule adds one more check [T02]: the gate must fail on base first.
So a bug already fixed (e.g. `N11` after #80) is closed, not rebuilt.

Week 6 also runs, as factory jobs:

- `NW-35`, the company-gate check: ~15 min of you, ~4 h. It reports 06's 4 success marks and 4 failure signs. The failure signs mean stop or redesign [T06]:

  | failure sign | measured from |
  |---|---|
  | you stop opening it for a week | CC opens per day = 0 for 7 days |
  | cheap share < 40% after 4 weeks, or Claude spend not falling | run records, daily view |
  | a cap breached, or cost per task rising 2 weeks running | ledger |
  | more time fixing agent output than doing the work | review + fix minutes vs direct-work minutes |

- backlog jobs (menus, launcher) as capacity allows.

### Old PRs not yet placed

Kept or changed old PRs that a slice depends on, or that otherwise have no slot. Placed before the slice that needs them, or marked backlog with the reason. Figures are [old] (ROADMAP: you min / agent h).

| old PR | needed by | placed | you | agent h |
|---|---|---|---|---|
| `D03-1` salah typed API | `NW-30` planner | `S19` | 20 | 1.2 |
| `D03-4` focus engine | planner blocks | `S19` | 10 | 0.9 |
| `D03-6` return card | `NW-35` resume mark | `S17` | 10 | 0.7 |
| `D06-5` attribution | `NW-09`, cheap share by count | `S10` | 15 | 2.5 |
| `D06-7` `remaining --json` | `NW-09` hard stop | `S10` | 20 | 2.5 |
| `D06-9` weekly review | `NW-16`, `NW-30`, T10, T16, T21 | `S21` | 20 | 2.0 |
| `D06-10` local runs as tasks | `NW-31` cheap share | `S21` | 15 | 2.0 |
| `F1` honest status | `NW-20` | `S14` | 20 | 1.7 |
| `F2` daemon | `NW-18`, `NW-20` host | `S12` | 20 | 1.8 |
| `D03-7` `D03-8a` `D03-9` | planner surfaces, interrupt lane | `J5`, week 4 | 65 | 3.4 |
| `A1` Live list | runs + asks view | `J6`, week 5 | 25 | 7.0 |
| `D03-8b` week view with the 70% band | none; old PR needs 2 weeks of planner use | backlog, after week 6 | 30 | 1.6 |
| `D02-2` `dots-act` spend gate | none; depends on `D02-1a` (`J1`) | backlog, after `J1` | 15 | 3.0 |
| `D10-6` QS cards | none; `S17` summon runs on a fixture/CLI | backlog | 15 | 4.0 |
| `P6` `P9` archive + summary | none; need `P2`, after the company gate | backlog, after the gate | 30 | 4.5 |

Backlog rows are not in the totals. The other keep/change PRs (menus, launcher, cleanup) are already the backlog jobs above.

---

## 7. The trust ladder on this timeline [T15, T21]

| rung | ATF level | starts | condition |
|---|---|---|---|
| 1 | Junior | week 4 | every job ends as a draft you merge |
| 2 | Senior (per action kind) | end of week 5 at the earliest | 2 clean weeks; then 5 clean approvals of a kind → proposal you decide |
| 3 | Principal | after rung 2; the duration is open Q3 | nightly unattended runs, dots only |
| company | Intern | end of week 7 at the earliest | `NW-35` shows 06's 4 marks; read-only jobs first |

An incident demotes that action kind to Junior at once [T21].

---

## 8. Hard limits, and the slice that holds each

| limit | ticket | held by |
|---|---|---|
| secret values never in context or logs | T07 | `S07` denies secret use; `S09` injects; the bench bridge already injects its key |
| no customer/candidate PII | T07 | no company data before the gate; scans on writes (`S15`) and ingest (`S16`) |
| money caps, hard stop | T09, T11 | `S05` before any paid run (`S12`) warns and stops paid runs; `S10` stops Claude (none before it, see the gap note) |
| ERP writes allow-list only, each an ask | T09 | `S07` denies all ERP writes; allow-list rows only after the gate |
| public dots repo: no company/host/person names | T09 | `S03` first; denylist, domain files and company tasks stay private |
| company work only after 06's marks | T07 | `NW-35`; stewards for infra/ATS/ops are stubs until then |
| ZDR-only for company data | T07, T13 | `S13` lanes |
| never Opus 5.5 | T13 | `S01` + `S07` routing row |
| never standing: messages to people, spend past a cap, prod releases | T21 | `S20` locks those rows |
| no phone channel | T12 | banners and badges only, no `ntfy` push |

---

## 9. Totals

| block | weeks | you | agent h |
|---|---|---|---|
| thin slices `S01`-`S22` | 1-3 | 652 min | ~118 (new + placed [old]) |
| jobs `J1`-`J6` + `NW-35` | 4-6 | ~370 min (jobs [old]) | ~53 (jobs [old] + 4 new), cheap tier first |
| **to "factory built + Phase 0 fixed"** | **6** | **~1,020 min** | **~171** |

Per week (you): 182 / 235 / 235 / 175 / 145 / 50 = 1,022. Every week is ≤ 300.
