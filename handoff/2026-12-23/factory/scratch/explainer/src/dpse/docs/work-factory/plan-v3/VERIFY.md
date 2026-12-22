# VERIFY: plan-v3 against the old plan, the tickets and the filesystem

> **Verdict: PASS WITH FIXES.** Ids, counts and arithmetic are exact. Nine gaps, none a contradiction of a ticket.

---

## 0. What passed (mechanical)

1. **Decisions**: 63 old ids = 63 new ids, 0 missing, 0 duplicate. Verdicts 23/20/3/17 match the stated counts. Per-phase rows 16/14/11/12/6/4 match.
2. **PRs**: 112 old ids (ROADMAP row heads) = 112 new ids, 0 missing, 0 duplicate. 37 keep / 44 change / 28 merge / 3 drop match. Phase rows 22/23/24/22/18/3 match the headings.
3. **New work**: 42 `NW-` rows, all unique. 36 thin-slice + 6 jobs matches README.
4. **Weekly minutes** (re-added): week 1 = 157 + 25 `Q` = 182. Week 2 = 140. Week 3 = 165. Slices = 487. Agent h 26/31/38 = 95.
   Jobs: J1 80, J2 30, J3 120, J4 35, `NW-35` 15 = 280. Weeks 4/5/6 = 110/120/50. Grand total 767 (plan says ~770). Agent h 95 + 42.5 = 137.5 (plan ~138).
   Every week is under 300. J1-J4 old-plan sums re-derived from ROADMAP: J1 65, J2 30, J3 100 + N7's 20 = 120, J4 25; agent h 11.0 / 5.0 / 17.0 / 5.5. All match.
5. **Spot checks (10)**: all true.
   ├─ `~/.claude/settings.json:79` = `"model": "claude-opus-5-5"`; line 3 pins `ANTHROPIC_DEFAULT_OPUS_MODEL` to `claude-opus-5`
   ├─ PR #87 = `ca46539` merge of `feat/cc-close-tab`
   ├─ PR #80 = `1800b21`, adds a D-Bus service file (starts the dots shell)
   ├─ `3b0f2e0` = timetrack untracked-promote fix
   ├─ `feat/openrouter-runtime` is 54 ahead of `origin/main` (31 `feat/model-bench` + 23 more)
   ├─ `tests/all.sh` exists; `ccusage` is installed
   ├─ research 02/22/23/24/26 say what the plan cites (pi `tool_call`, Kaggle, OpenBao 2.7, qmd, LoRA A/B)
   ├─ `baml-py` 0.226.3 and AGT 4.1.0 appear in research 25 (not re-checked on PyPI: no `pip` here)
   └─ `.scratch/` is in `.git/info/exclude`, so the HD / session ids in `build-order.md:25` stay local; `.audit/` is untracked, as `G-0` assumes

---

## 1. Findings (fix before the user sees it)

1. **`NW-17` (emergency call, T21) is in no slice or job.**
   - `new-work.md:55`; `build-order.md:76` (`S20`) lists only `NW-15/16/36`.
   - README and `new-work.md:3` imply all 36 PR candidates are built in weeks 1-3.
   - Fix: add `NW-17` to `S20`, or list it as deferred until the watcher (`S14`) and a first runbook exist. Say so.
2. **T06's failure signs are not in the plan.** None of: user stops opening it for a week; cheap share still under 40% after 4 weeks or Claude spend not falling; cost per task rising two weeks running; more time fixing agent output than doing the work.
   - `NW-35` (`new-work.md:102`) reports only the 4 success marks.
   - Fix: add the 4 failure checks to `NW-35`, or a "stop or redesign" line to `build-order.md` §6.
3. **T08 "never touched again: PR babysitting" has no owner.** CI fixes, rebases, review bots, flaky re-runs appear nowhere (`grep babysit|rebase|flaky` = 0 hits).
   - `NW-18` (`new-work.md:64`) stops at "draft PR".
   - Fix: add a post-PR step to the foreman (re-run gate, rebase, bounded retries) or a named job.
4. **T12 third interrupt missing:** "big asks about to expire as no" may interrupt a block.
   - `prs.md:140` (`D03-9`) and `NW-13` list only incidents and urgent CEO asks.
   - Fix: add "big ask near its deadline → banner" to `NW-13` / `D03-9`.
5. **T10 parked block with a resume note, then replan** is absent from `NW-30` and `D03-9`. Fix: add to `NW-30` check.
6. **Old PRs that slices depend on are unscheduled.**
   - `NW-30` / `S19` depends on `D03-1` (salah typed API, `prs.md:37`). No slice or job holds it.
   - `D03-4` (focus engine), `D03-7`, `D03-8a/8b` ("ships with the planner") are not in `S19`, which lists `D03-3` `P7` only.
   - `D06-9` (weekly review) is cited by T10, T16, T21 and `NW-16`, but no slice builds it.
   - `F1` `F2` `A1` (honest status, daemon, Live list) and `D06-5/7/10`, `D02-2`, `D03-6/9`, `D10-6`, `P6` `P9` have no slot. `build-order.md:114` only says "backlog jobs as capacity allows".
   - Fix: add to §6 a table "kept/changed old PRs not yet placed" with week or "backlog". Put `D03-1` in `S19`'s parts; assign `D06-9` to `S21` or a week-4 job.
7. **T23 gaps:** turn cap per role (every session ends with its task) and "agents may query for more within the same cap" are not in `NW-21` / `NW-26` / the spec limits (`grep "turn cap"` = 0). Fix: add to `NW-26` check.
8. **T23 says qmd and mempalace both "day 1".** `S16` (qmd, week 2) is fine; `S23` (mempalace) is the last slice of week 3 (`build-order.md:79`, `new-work.md:80`). Fix: say why it is later (T24 called it optional) or move it into `S16`.
9. **Smaller wording issues.**
   ├─ `NW-19` check "50 fixture runs → 10 flagged" is a stratified count; T13 says "at random". Fix: "≈ 10 of 50 (seeded)".
   ├─ `build-order.md:96,99`: J1 "65 + 15" and J4 "25 + 10"; the +15 / +10 are not in the old roll-up. Label them (pickers?).
   ├─ T11 says the Claude cap is set now. `S05` (week 1) warns only; the hard stop is `S10` (week 2). Say interactive Claude has no stop until `S10`.
   ├─ T13 directive: BAML for structured output from cheap agents. `NW-22` verifies it only for the concierge route; add triage/summary calls (`P9`, `D08-2`).
   └─ "bench on main": local `main` is `c56e11a`, 121 behind `origin/main`; use `origin/main` in `NW-01`.

---

## 2. Ticket contradictions checked (none found)

| ticket | result |
|---|---|
| 07 | secrets/PII never in (`S07` `S09` `S15` `S23`); ask-first list in `NW-10`; company only after `NW-35`. Reading mail is Q2, flagged as open, not silently decided |
| 09 | hard caps, 70/85/95/100, ERP allow-list (denied until the gate), `S03` lint, local-only data never synced: all present |
| 11 | 120M fresh/week in `S05`, cache reads excluded, hard stop `S10`; see 9.3 |
| 13 | ladder 2 cheap (different models) → Sonnet → Opus 5 → user; 1-in-5 + all company diffs; never Opus 5.5 (`S01` + `S07`) |
| 14 | concierge = cheap router + Sonnet; board on demand (`NW-29`); broker on AGT (`NW-10`/`13`) |
| 15 | all parts as slices; J1-J4 in the ticket's order; ladder rungs and "dots only" for rung 3 |
| 21 | rule table, 5 clean, ATF demotion, 10-min emergency, 3 never-standing rows locked (`S20`) |
| 23 | layers, pack budgets 16k/40k/80k/8k, one task = one session, checked write path; see 7, 8 |

---

## 3. Fixes applied (2026-12-10)

Numbering note: the fix list used 5-10; this file's §1 numbers are 1-9. Map: 5 = §1.1 · 6 = §1.2 · 7 = §1.3, 1.4, 1.5 · 8 = §1.6 · 9 = §1.7, 1.8 · 10 = §1.9.
Files: `new-work.md` (nw), `build-order.md` (bo), `prs.md` (prs), `README.md` (rd).

| fix | what changed | where |
|---|---|---|
| 5 `NW-17` | placed in `S20` (ships with zero runbooks: refuses until one is written). `S20` 30→40 min, 5→9 h. README count now true: 35 slice PRs + `NW-35` week-6 job + 6 jobs/parked | nw:6, nw:8, nw:55; bo:78 |
| 6 T06 failure signs | 4 signs added next to the 4 success marks, with what each is measured from | nw:102; bo:122 |
| 7 owners | PR babysitting → foreman `NW-18` / `S12` (gate re-run, rebase, flaky re-run, review-bot fix; 2 retries then ask). Big ask near deadline → flag in `NW-12`, banner in `NW-13` / `S08`. Parked block + resume note + replan → `NW-30` / `S19`, interrupt lane `D03-9` in `J5` | nw:43, 44, 64, 91; bo:48, 62, 77; prs:140 |
| 8 not-yet-placed | table added with 15 rows (placed or backlog + reason). Placed in slices: `D03-1` `D03-4` → `S19`; `D03-6` → `S17`; `D06-5` `D06-7` → `S10`; `D06-9` `D06-10` → `S21`; `F1` → `S14`; `F2` → `S12`. New jobs: `J5` (`D03-7` `D03-8a` `D03-9`, wk 4), `J6` (`A1`, wk 5). Backlog: `D03-8b` `D02-2` `D10-6` `P6` `P9` | bo:133-150, bo:97-100; prs verdict rows |
| 9 T23 | turn cap per role + "query for more only inside the cap" added to `NW-26` and `NW-21` (check in `S16`). `mempalace` moved from `S23` into `S16` (day 1, per ticket 23; its write path `S15` lands first); slice `S23` deleted | nw:78, 80, 88; bo:66 |
| 10 wording | (a) 1-in-5 = seeded random sample, "about 10 of 50": nw:65, bo:61. (b) `+15`/`+10` = picker answer time, a new estimate, not [old]: bo:105. (c) Claude hard stop stays `S10`: a deny needs `S07` and a raise needs `S08`; gap note says no stop for interactive Claude until `S10`: bo:51. (d) BAML check extended to triage + summary calls (`D08-2`, `P9`): nw:89, bo:75. (e) local `main` 121 behind `origin/main`: reminder in `S02`: bo:42 | as listed |

Also: `NW-35` is in no slice (it is the week-6 job), so the README's "36 thin-slice PRs" was off by one; now 35 + 1.

### New totals

| | before | after |
|---|---|---|
| slices | 23 | **22** (`S23` merged into `S16`) |
| jobs | `J1`-`J4` + `NW-35` | `J1`-`J6` + `NW-35` |
| you, per week (1-6) | 182 / 140 / 165 / 110 / 120 / 50 | **182 / 235 / 235 / 175 / 145 / 50** (max 235 ≤ 300) |
| slices total | 487 min, ~95 h | **652 min, ~118 h** (27 + 45.5 + 45.8) |
| jobs total | ~280 min, ~42.5 h | **~370 min, ~53 h** (19.4 + 24 + 9.5 = 52.9) |
| all | ~770 min, ~138 h | **~1,020 min (1,022), ~171 h** |

The rise is the old PRs the slices depend on, now counted at their [old] figures.
