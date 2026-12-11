# Old decisions, re-derived against the foundation

Source: `../../.audit/agentic-factory/DECISIONS.md` [old].
Authority: `../map.md` + `../issues/*.md` Resolutions [Tnn].

> 63 old decisions: 23 keep · 20 change · 3 drop · 17 superseded.

Verdicts:

- **keep**: stands as written. A picker stays your pick, asked as an ask card when its job is planned [T08].
- **change**: stands, edited to fit the named ticket.
- **drop**: no longer wanted; the ticket did not pick it.
- **superseded**: a ticket already decided it.

`[P1-9]` is not counted: it was renamed `[P2-8]` [old].

---

## 1. Phase 0 rows (16)

| id | verdict | what now | ticket |
|---|---|---|---|
| `[P0-1]` | superseded | no Phase 0 scope pick: thin slices first, then the Phase 0 fixes as the factory's first jobs; lanes D/E fold into planner and records | T15 |
| `[P0-2]` | keep | wallpaper: honest preview (B) recommended; asked when the wallpaper job is planned | T15, T08 |
| `[P0-3]` | keep | hide-not-grey + removal table + keymap; a control returns only with a visible fix and a check | T12 |
| `[P0-4]` | keep | Salah buttons + 8 quick-settings rows: real, relabelled or hidden, never greyed | T12 |
| `[P0-5]` | keep | `cc.md` spec cap 60 → 120 lines; job-level, foundation silent | — |
| `[P0-6]` | keep | menus/keybind count stays your pick; menus are backlog, not a first job | T15 |
| `[P0-7]` | superseded | accept history, strip names/emails from HEAD, lint blocks new ones (option a) | T09 |
| `[P0-8]` | keep | `dots-work/erp-tracking/` stays untracked | T09 |
| `[P0-9]` | keep | salah geo → private `salah.conf` + R-geo lint | T09, T10 |
| `[P0-10]` | change | blocks are fixed 45/90/180 min, end before salah, typed, 1 main goal + alternates; reserve 30% not 15%; 25-min default still deleted | T10 |
| `[P0-11]` | change | names = the 7 roles; ids for task, run, ask; the run record replaces the agent registry; one ledger with the bench | T14, T23, T02 |
| `[P0-12]` | superseded | unanswered asks: small proceeds on the recommendation, the rest expire as no | T08 |
| `[P0-13]` | superseded | Claude cap set now: 120M fresh tokens/week, hard stop | T11 |
| `[P0-14]` | superseded | ~70% of a week laid out, redrawn each morning | T10 |
| `[P0-15]` | keep | quick-settings gear: your pick; hidden until then | T12 |
| `[P0-16]` | keep | notification look: two PNGs, you pick; the look must carry the loudness tiers | T08, T12 |

---

## 2. Phase 1 rows (14)

| id | verdict | what now | ticket |
|---|---|---|---|
| `[P1-1]` | change | name lint is repo-wide after the HEAD strip, not per owner; worktree-per-run replaces leases; agent mailbox dropped | T09, T02, T14 |
| `[P1-2]` | superseded | the crew: concierge, 4 stewards, planner, foreman, ops watcher | T14 |
| `[P1-3]` | change | D04's 21 rows re-checked in the foreman slice's Opus plan: foreman reuses the bench; "stuck" = run budgets | T14, T15, T02 |
| `[P1-4]` | keep | retire the herdr-projects plugin; backlog job | — |
| `[P1-5]` | keep | live-agent cap 6/8 becomes a foreman config row; GPU lease bounds local runs | T17 |
| `[P1-6]` | superseded | trust ladder: drafts → standing after 2 clean weeks → nightly unattended, dots only | T15 |
| `[P1-7]` | change | incident = sound + banner, urgent = banner, rest = badge; salah: incidents + adhan only; no phone | T12 |
| `[P1-8]` | keep | feed file is `agents.json` | — |
| `[P1-10]` | change | ERP read by API is a live source at pack time; the key is an injected secret; after the company gate | T23, T07 |
| `[P1-11]` | change | concierge = cheap router (local or cloud < $0.002/task), Sonnet on judgment, BAML v0 typed route, GPU lease | T14, T13, T24, T17 |
| `[P1-12]` | drop | per-task human-minute estimate was offered and not picked | T11 |
| `[P1-13]` | change | ERP writes: comment, status, link on factory-owned tasks only, each an ask; HR off | T09 |
| `[P1-14]` | change | monthly = calibration of caps and targets, not a token forecast | T11 |
| `[P1-15]` | keep | Linear read stays parked (yes/no) | — |

---

## 3. Phase 2 rows (11)

| id | verdict | what now | ticket |
|---|---|---|---|
| `[P2-1]` | change | inbox detail: local mail is readable by models; triage is the factory's job; see open Q2 | T09, T08, T07 |
| `[P2-2]` | superseded | action kinds live in the rule table (kind × repo × reversibility), compiled to AGT policy | T21, T14, T24 |
| `[P2-3]` | keep | local ICS + validated Join | — |
| `[P2-4]` | change | 70% target, not 80-90%; morning plan, evening recap, weekly plan-vs-actual ship with the planner | T10 |
| `[P2-5]` | keep | launcher batch; backlog | — |
| `[P2-6]` | keep | concierge bind `Super+Alt+N` | — |
| `[P2-7]` | keep | archive/HD carries links + decisions only; no minutes, tokens or cost | T09 |
| `[P2-8]` | change | the org chart is fixed by the charter: zero-token render of it plus live runs | T14 |
| `[P2-9]` | keep | concierge questions per capture (1 vs up to 3): your pick | T08 |
| `[P2-10]` | drop | per-task human minutes not picked; `TT-4` survives only as a timetrack job | T11 |
| `[P2-11]` | keep | archive summary by a cheap model, async, schema-checked | T13 |

---

## 4. Phase 3 rows (12)

| id | verdict | what now | ticket |
|---|---|---|---|
| `[P3-1]` | superseded | sending is ask-first, one approval per action, through the broker; messages to people never standing | T07, T14, T21 |
| `[P3-1b]` | change | still your call whether to build Slack reply; Slack is company work, so after the company gate, via the broker | T07 |
| `[P3-2]` | change | allow-list narrowed to comment/status/link on factory-owned tasks, each an ask; Task create is open Q1 | T09 |
| `[P3-3]` | superseded | every ERP write is an ask; a kind may go standing after 5 clean approvals | T09, T21 |
| `[P3-4]` | change | an agent's permission prompt becomes an ask card; AGT binds the answer to that one action; text into an idle pane stays | T14, T24 |
| `[P3-5]` | superseded | one approval = one action is the default grant; standing approvals come from the rule table | T07, T21 |
| `[P3-6]` | superseded | fixed caps now, 70/85/95 warnings, hard stop; shadow-measure only to lower them | T09, T11 |
| `[P3-6b]` | superseded | yes, the cap stops you; raising it is an ask | T09, T08 |
| `[P3-7]` | change | risky reviews use the ladder's Opus 5 step; no reserve exemption: past a cap it is an ask | T13, T09 |
| `[P3-8]` | keep | "Palette from": two segments recommended; your pick in the wallpaper job | T15 |
| `[P3-9]` | keep | retire Hangar; the foreman owns the poll | — |
| `[P3-10]` | change | one go-live Task for ERP writes, raised only after the company gate | T07, T09 |

---

## 5. Phase 4 rows (6)

| id | verdict | what now | ticket |
|---|---|---|---|
| `[P4-1]` | change | agent-to-agent prompting is an AGT policy row at Junior; may earn Senior after 5 clean | T21, T24 |
| `[P4-2]` | change | GPU lease + bench-measured picks (qwen3.6-27b 14/14, qwen4-35b-a3b IQ2_XS 13/14) | T17 |
| `[P4-3]` | superseded | caps are the $ and fresh-token caps | T09, T11 |
| `[P4-4]` | change | parity-run gate stands; retiring the ERP mod + Artifact waits for the company gate | T07 |
| `[P4-5]` | keep | retire `herdr-tsk` | — |
| `[P4-6]` | superseded | token totals never leave the machine: a "no", not "revisit in 4 weeks" | T09 |

---

## 6. Phase 5 rows (4)

| id | verdict | what now | ticket |
|---|---|---|---|
| `[P5-1]` | superseded | the week view ships with the planner, at 70% | T10 (via `[P2-4]`) |
| `[P5-2]` | superseded | already folded into `[P2-8]` [old] | T14 |
| `[P5-3]` | keep | voice capture stays parked | — |
| `[P5-4]` | drop | fitted forecast engine: estimate accuracy was not picked | T11 |

---

## 7. Pickers still waiting on you

These are job-level design calls, not foundation questions.
Each comes as an ask card when its job is planned [T08]:
`[P0-2]` `[P0-3]` `[P0-4]` `[P0-5]` `[P0-6]` `[P0-15]` `[P0-16]` `[P2-9]` `[P3-1b]` `[P3-8]`.
