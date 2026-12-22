# Roadmap — 6 phases in dependency order

> Agent h and your minutes are the planning columns.
> `tok k` is the owning domain's figure in its own unit (column `u`):
> `F` fresh in+out · `O` output only (D07, measured 250k/agent-h) ·
> `T` total incl. cache (D04, D12; ≈168× F) · `W` weighted M (D06).
> Phase token totals are **fresh-equivalent** (`T`÷168, `W`→agent h × 40k, `O` as-is). ±2× until D06-2 lands.

Rules for every PR: Sonnet implements, one verifier (Haiku unless judgment is needed),
Opus 5 reviews only the rows marked **R**. Never Opus 5.5. Local models draft PR bodies,
fixtures, spec prose — each PR names the suite that gates the draft. A PR that reaches
1.5× its estimate halts and reports. One builder + one verifier, no panels.

In flight, do not collide: `feat-close-tab` (PR3, Time page) — D02-1a, D05 A1 and `TT-4` wait
for its merge. `local:b2690e` (timetrack `dbs.py`) — D03-3 waits for it. 9 other worktrees
exist; `git worktree list` is checked before any item starts.

Rev 4 (this pass, 16 critic gaps): `TT-4` (timetrack PR4 gap-ask) gets an owner and a row ·
`P9` archive summary moves Phase 5 → Phase 2 default-on, async (`[P2-11]`) · `N1` renders the
two look variants that `[P0-16]` picks from · `D02-1a` removes the 4 unbuilt Scratch tabs ·
`D02-9` wires `See what was sent` · `D08-1`/`D08-3` claim `Tab`/`Ctrl+R` · D12's own phase table
deleted (ids collided). Totals 109 → **110 PRs, 240 → 241 h, 28.3 → 28.7 h of you.**

**Feel it early.** The three loudest "need them working" asks land fully in Phases 3-4, but each
has an early PR you can feel: Slack → `D02-1a` `open`/`jump` lands on the thread from the CC
(Phase 0), `D02-3` shows who and which thread (Phase 2). ERP writes → `P1` ERP stops saying `off`
(Phase 0), `P2` links resolve one id across trackers (Phase 1). Answering an agent → `D02-1a`
`jump` lands on the agent's tab (Phase 0), `A1` blocked-first list + `n` deny (Phase 1 → 3).

---

## Phase 0 — Stop the lying (this week)

**Goal:** every complaint in the brief that needs no new store, no rule change and no
registry is fixed, plus the two hygiene items that cannot wait. 22 PRs + 1 one-line edit.

| # | PR | Dom | Ag h | tok k | u | You | Depends on |
|---|---|---|---|---|---|---|---|
| — | `settings.json:79` → `claude-opus-5` | D12 §0 | 0 | 0 | | 1 | nothing — do first |
| `G-0` | `.gitignore` `.audit/` `.claude/` `dots-work/` + `tests/repo-hygiene.sh` + revert `SKILL.md` strings | D12 | 0.2 | 2,000 | T | 0 | `[P0-8]` |
| `G-2` | model-routing guard: PreToolUse on `Agent` + SessionStart assert + lint grep | D12 | 1.0 | 15,000 | T | 10 | §0 edit |
| `D11-1` | each tile shows its own wallpaper's colours | D11 | 2.5 | 110 | F | 10 | `[P0-2]` |
| `N1` | `×` removes the card (20-min spike inside) + harness + **2 look-variant PNGs for `[P0-16]`** | D01 | 1.8 | 65 | F | 25 | — |
| `N2` | expiry + retention (ms, per-urgency ttl, cap 100) | D01 | 1.5 | 55 | F | 10 | N1 |
| `N3` | cards: icons, relative time, urgency, exec seam — **builds the `[P0-16]` pick** | D01 | 2.0 | 75 | F | 10 | N2, `[P0-16]` |
| `N11` | swaync frozen as waybar fallback (2 doc lines) | D01 | 0.2 | 10 | F | 5 | — |
| `D03-0` | Free window + 3 task chips + `DRIFT_SEC` 300 | D03 | 0.8 | 18 | F | 10 | — |
| `D03-1` | salah typed API + geo → `salah.conf` + R-geo lint | D03 | 1.2 | 25 | F | 20 | `[P0-9]` |
| `D03-2` | detour v2 state machine, one blocked-agent source | D03 | 0.6 | 12 | F | 10 | D03-0 |
| `D10-1` | unhook otter + scrub name/emails + free 5 keys + `dots-pick` (+ delete the `Super+Esc` fallback if `[P0-6]`(b)) | D10 | 3.0 | 65 | F | 15 | `[P0-6]` |
| `P1` | ERP stops saying `off`: `skipped`/`capped`/`off` + `next_due_ts` | D07 | 2.0 | 500 | O | 15 | — |
| `D06-1` | the meter: `rate-limits.json` + `dots-spend day` over `ccusage` | D06 | 0.5 | 6 | W | 5 | — |
| `D08-1` | visible tagged capture: chips + confirm line + `cap_<hex>` → `captures.jsonl`; dead `Tab` hint removed | D08 | 2.5 | 110 | F | 15 | — |
| `D02-1a` | verb registry + one `Btn` + 9 live controls + `check_verb_table`; **4 unbuilt Scratch tabs removed** | D02 | 5.5 | 210 | F | 25 | PR3 merged, `[P0-3]` `[P0-5]` |
| `D02-1b` | `Menus.js` 39 `off(` sites → verbs; hide-not-grey; `wifi-qr`/`wifi-join`; **gear per `[P0-15]`** | D02 | 3.5 | 130 | F | 20 | D02-1a, `[P0-4]` `[P0-15]` |
| `D03-3` | plan store v10 (4 tables) + layout + salah bound + `plan.enabled` + **freeze horizon per `[P0-14]`** **R** | D03 | 1.5 | 30 | F | 35 | D03-1, `local:b2690e`, `[P0-10]` `[P0-14]` |
| `D03-4` | one focus engine; 25-min default deleted | D03 | 0.9 | 20 | F | 10 | D03-3 |
| `D03-5` | now-surface: `day.json`, block countdown, NEXT | D03 | 0.8 | 18 | F | 10 | D03-4 |
| `C1` | `ids.py` single grammar + `dots-id` seam | conv | 0.8 | 15,000 | T | 10 | `[P0-11]` |
| `C2` | `factory_names.py` + `tests/names.sh` | conv | 0.8 | 15,000 | T | 10 | C1 |
| `C3` | `registry.db` + daemon read path + `dots-reg` read verbs **R** | conv | 1.7 | 35,000 | T | 15 | C1 |
| | **Phase 0 total** | | **35.3** | **≈1,960** | F-eq | **295** | |

*Conditional, not in totals:* `[P0-6]`(b)/(c) pulls `D03-10` (QS block picker, 0.4 h / 10 / 5)
into lane D after `D03-4` and deletes the `Super+Esc` fallback in `D10-1` (−0.3 h).
`[P0-15]`(b) adds `open-config` to `D02-1b` (+0.3 h).

**Parallel.** Five lanes, one worktree each, ≤ 4 agents live at once:
├─ A hygiene: `G-0` then `G-2` (serial, 1 h) — do first, alone
├─ B visible: `D11-1` · `N1→N2→N3` · `D03-0→D03-1→D03-2` · `D10-1` · `P1` · `D06-1` · `D08-1` — all independent
├─ C dummy actions: `D02-1a→1b` — starts when PR3 merges
├─ D timeblocks: `D03-3→4→5` — serial, after lane B's D03-2
└─ E foundation: `C1→C2, C3` — invisible, unlocks Phases 1-4

**Your attention:** 295 min ≈ 1.5 weeks at the 195 min/wk cap.
Lanes D and E can slide into week 2 without blocking A-C. `N3` waits only for the `[P0-16]` pick.

**Gate (deterministic):**
`bash tests/all.sh repo-hygiene guard names lint placement cc-ui menus-ui moments-ui` green ·
`ccusage` shows 0 Opus 5.5 tokens over 48 h · wallpaper swatches differ in a scene PNG diff ·
`notify-send` → `×` dismisses and a low-urgency card self-expires with a fake clock ·
`dots-overview focus` shows no detour chip when every agent is `working` ·
9 CC controls act (`copy-item` `copy-link` `open` `jump` `undo` `tray-pin` `tray-hide` `edit-iqamah` `pick-wallpaper`) ·
`Scratch.js` has one tab · a block ends before Asr in a fixture day · `dots-reg find --role impl --json` returns a live row.

---

## Phase 1 — Every agent has a name, every list acts

**Goal:** the registry is the address book; the bar and the Agents panel tell the truth;
notifications are tiered with a Waiting list that acts locally; the spend ledger exists. 23 PRs.

| # | PR | Dom | Ag h | tok k | u | You | Depends on |
|---|---|---|---|---|---|---|---|
| `C4` | leases replace derived claims; `agent-claims` stays the front **R** | conv | 0.9 | 20,000 | T | 10 | C3, `[P1-1]` |
| `C5` | `dots-reg migrate --dry-run` over 13 ws / 25 tabs / 16 agents | conv | 0.7 | 15,000 | T | 20 | C3 |
| `C6` | lifecycle states + sweep (`--dry-run` default) + cleanup report **R** | conv | 0.9 | 20,000 | T | 10 | C4 |
| `C7` | mailbox + messaging envelope + `approvals.kind` enum (`[X-2]`) | conv | 0.9 | 20,000 | T | 10 | C3 |
| `C8` | lint/locality scoped rules + pre-commit (`names.sh` + `factory.sh`; `lint.sh` → pre-push) | conv | 0.3 | 8,000 | T | 10 | C2, `[P1-1]` |
| `G-3` | gates: branch/PR grammar check, `placement` in every run line | D12 | 0.6 | 10,000 | T | 10 | C8 |
| `G-6` | unattended policy: draft-PR ceiling, bounded retries, per-run factory tag | D12 | 0.8 | 10,000 | T | 10 | `[P1-12]` |
| `F1` | names + honest status + the Free-window source; rename 10 unnamed panes; `tests/factory.sh` born | D04 | 1.7 | 35,000 | T | 20 | C2, C3, `[P1-2]` `[P1-3]` |
| `F2` | `dots-herdr` extraction + daemon + factory tables + `agents.json` v2 (absorbs D05 A7) | D04 | 1.8 | 35,000 | T | 20 | F1 |
| `A1` | `factory.py` producer → `agents.json` v2; `AgentsPage.qml` = blocked-first Live list | D05 | 7.0 | 210 | F | 25 | PR3 merged, C1 |
| `A2` | Cost migration: `Time > Agents` → `pages/agents/CostTab.qml`; §10.1 removal surface; **per-task human minutes from `work.db` (`—` until `TT-4`)** | D05 | 6.0 | 180 | F | 20 | A1 |
| `A5` | ERP mirror honesty: sync-status carry-forward, `mirror.json` prune + cap | D05 | 2.0 | 70 | F | 10 | — |
| `N4` | grouping + Clear semantics + 60 s undo — in the `[P0-16]` look | D01 | 2.5 | 85 | F | 10 | N3 |
| `N5` | policy table (7 rows, Python → `policy.json`) + `tests/notif-policy.sh` | D01 | 2.0 | 70 | F | 15 | N2 |
| `N6` | tiers `off/quiet/focus/salah`; blocked read live from `agents.json`; bell count | D01 | 2.5 | 90 | F | 15 | N5, `[P1-7]` |
| `N7` | `commitments.db` + `attention ack\|snooze\|done\|drop\|undo`; stable keys via `ids.resolve` | D01 | 3.0 | 105 | F | 20 | N1, C1 |
| `N8a` | Waiting rows live: `10 m` + `tomorrow`, Done + undo, scoped keys; **3 later presets hidden + footer line (§7 ruling)** | D01 | 1.5 | 55 | F | 10 | N7, D02-1a |
| `N9` | quick-settings "N logged" → real rows with actions | D01 | 1.0 | 35 | F | 5 | N3, N6 |
| `D06-2` | `spend.db` ledger + ingestion + `tests/lint-source.sh` + banned-model alert | D06 | 3.5 | 70 | W | 20 | D06-1 |
| `D06-3` | readers `day/week/leaks` + **one dumb daily ceiling on non-interactive spawns** | D06 | 2.5 | 50 | W | 15 | D06-2 |
| `D06-4` | the ring in the bar (3 states) | D06 | 1.5 | 25 | W | 10 | D06-3 |
| `P2` | `links` table + `dots-link scan/show` + auto-bind | D07 | 4.0 | 1,000 | O | 20 | C1 |
| `P3` | mirror prune (gated, reversible) + `erp-tracking` skill fix T5 → HD comment | D07 | 1.5 | 375 | O | 10 | P2 |
| | **Phase 1 total** | | **49.1** | **≈3,600** | F-eq | **325** | |

**Parallel.** `C4→C6`, `C5`, `C7`, `C8→G-3` in one conventions lane; `F1→F2` after C2/C3;
`A1→A2` and `A5` in a D05 lane (after PR3); `N4`, `N5→N6→N9`, `N7→N8a` in a D01 lane;
`D06-2→3→4`; `P2→P3`. Six lanes, ≤ 4 agents live.

**Your attention:** 325 min ≈ 1.7 weeks.

**Gate (deterministic), then `continue · park · stop`:**
`dots-reg where <name>` prints a focus command that lands on the right tab ·
`fx_task` visible on every pane in `herdr api snapshot` · Agents panel Live list renders
from `agents.json` with `cc-ui.sh` green · a `blocked` agent is a Waiting row in ≤ 2 s ·
`byTicket` contains at least one `TASK-` id · the ring is in the bar ·
`dots-link show --json` resolves one id across ERP and GitHub in a fixture ·
C6 sweep refuses a dirty worktree and a busy pane.

> After Phase 1 you have: named, addressable agents; honest status; tiered notifications;
> a Waiting list where Done/Snooze work; a spend ledger. **Stopping here leaves a working system.**

---

## Phase 2 — Act in place, locally (no rule change yet)

**Goal:** every CC dummy is answered without any outbound send or ERP write; capture routes
to a specialist's inbox; the day has a brief with your objectives and a return card; every task
can carry an S/M/L token estimate and your minutes; the archive writes and summarizes itself. 24 PRs.

| # | PR | Dom | Ag h | tok k | u | You | Depends on |
|---|---|---|---|---|---|---|---|
| `D02-2` | `dots-act` proper: `ack/snooze/undo/drop` → D01, `capture-task`, `gate: spend` + budget check | D02 | 3.0 | 110 | F | 15 | D02-1a, N7, worktrees merged |
| `D02-3` | inbox item detail to the CC (mount-guarded, 16-hex thread) + **the leave-the-CC counter** (feeds `[P3-1b]`) | D02 | 3.5 | 130 | F | 20 | D02-2, `[P2-1]` |
| `D02-4` | Decision rows as a chip in D01's one list; `dots-act decide` → mailbox | D02 | 3.0 | 110 | F | 20 | D02-2, N8a, C7 |
| `N10` | Claude Code wiring: hints, synthetic actions, `Review ask` opens D02 only | D01 | 1.5 | 55 | F | 10 | N6, D02-3 |
| `A4` | row verbs in `Verbs.js` via `dots-act`; `--text-file`; keymap check; spend verbs grey without limit data **R** | D05 | 6.0 | 200 | F | 25 | A1, D02-2 |
| `A6` | `Ui.ccSel` + select-only IPC; factory signal → D01 waits chip | D05 | 2.5 | 80 | F | 10 | A1, N6 |
| `D08-2` | rules engine + 30-fixture golden set (report only) + `deny.py` | D08 | 4.0 | 180 | F | 25 | D08-1, `[P1-11]` |
| `D08-3` | `inbox.db` + CLI; taskwarrior loop closed both ways; **`Ctrl+R remind` live** | D08 | 3.5 | 160 | F | 20 | D08-2 |
| `D08-4` | digest writer ≤ 2,400 B, on demand at summon | D08 | 1.0 | 45 | F | 5 | D08-3 |
| `D03-6` | return card reconstructed, `trigger_line` by `llm` behind a check; `HandedCard` mounted, `See what was sent` hidden until `D02-9` | D03 | 0.7 | 15 | F | 10 | D03-5 |
| `D03-7` | calendar writer: local ICS, `url` validated at the writer, Join/Open/Add live | D03 | 1.2 | 25 | F | 20 | D03-3, `[P2-3]` |
| `D03-8a` | Plan tab: brief + today's list + NEXT + **one objectives line + read-only 7-cell week strip (no `%`; days 4-7 as `~ 4h` budget cells under `[P0-14]`)** | D03 | 1.1 | 24 | F | 25 | D03-5, `[P2-4]` |
| `D03-10` | QS block picker + `dots.plan` IPC; fzf script deleted *(moves to Phase 0 under `[P0-6]`(b)/(c))* | D03 | 0.4 | 10 | F | 5 | D03-4, `[P2-4]` |
| `D03-11` | `Time > Reminders` edit verbs: `d` done / `s` tomorrow through `dots-act` → taskwarrior | D03 | 0.5 | 12 | F | 10 | D03-5, D02-1a |
| `TT-4` | **login gap-ask (timetrack PR4, adopted)**: one picker over `now.json.tasks[]` → `work.db clock_event actor='human'`; same keypress sets S/M/L. *Fable's estimate, unreviewed* | D03 | 1.5 | 30 | F | 15 | D03-5, PR3 merged, `[P2-10]` |
| `D06-5` | attribution folded into `dots-track-hook`; `reattribute`; `backfill` | D06 | 2.5 | 50 | W | 15 | D06-2 |
| `D06-11` | **task estimate S/M/L**: `dots-spend est` → `task_est`; `task_actual` at close; **`calib` 3-row recompute**; `est show`; `est-size` verb | D06 | 1.5 | 30 | W | 10 | D06-2 (D06-5 refines) |
| `P6` | archive, template only, zero tokens; `facts_hd()`; `dots-archive find` | D07 | 3.0 | 750 | O | 20 | P2, `[P2-7]` |
| `P9` | **archive summary by the local model, async on the sweep tick, default ON** *(moved from Phase 5)* | D07 | 1.5 | 375 | O | 10 | P6, `[P2-11]` |
| `P7` | evening recap on `work_session.closed_unix` + `dots-link show` + unclaimed bind | D07 | 2.5 | 625 | O | 15 | P6 |
| `D10-2` | cheatsheet → `keybinds.tsv` + QS card on `Super+/`; reverse check | D10 | 3.0 | 75 | F | 15 | D10-1, `[P2-5]` |
| `D10-3` | launcher harness data-driven + `p:` Projects | D10 | 4.0 | 110 | F | 15 | D10-1 |
| `D10-6` | QS cards `dots.salah` `dots.ask`; `Super+Esc` fallback → `dots-pick` | D10 | 4.0 | 100 | F | 15 | D10-1 |
| `G-4` | the return view, rendered into `dots-overview` + Waiting queue, zero tokens | D12 | 0.9 | 15,000 | T | 15 | D06-2 |
| | **Phase 2 total** | | **56.3** | **≈3,475** | F-eq | **365** | |

*Conditional, not in totals:* `[P2-4]` option 2 pulls `D03-8b` (week grid with the 80-90% band
+ objective bars, 1.6 h / 35 / 30 min) from Phase 5 into this phase after `D03-8a`.

**Parallel.** `D02-2→3→4` · `A4`, `A6` · `D08-2→3→4` · `D03-6`, `D03-7`, `D03-8a`, `D03-10`, `D03-11`, `TT-4` ·
`D06-5`, `D06-11` · `P6→P9`, `P6→P7` · `D10-2`, `D10-3`, `D10-6` (D10 cap: 2 concurrent) · `G-4`. ≤ 4 agents live.

**Your attention:** 365 min ≈ 1.9 weeks.
**Pickers asked during this phase:** `[P2-8]` Org sub-tab (once `A1` is on screen), `[P2-9]` 1 vs 3 questions.

**Gate:** `Super+Alt+N` → captured → routed to `main-pm`'s inbox with a `cap_` id, zero Claude
tokens · `Ctrl+R` in the capture card puts a row in `Time > Reminders` · the brief renders at
login in a scene with the objectives line and a 7-cell strip, and `cc-ui.sh` greps no `%` string
in any Plan scene · a resume card appears after a simulated detour · `dots-spend est T00899 M`
writes a row and `est show` prints `n<5 · not yet` · the login gap-ask writes one `actor='human'`
row and the Cost tab shows it per task · Reminders `d` closes a taskwarrior task in a fixture ·
a Resolved ticket writes `~/archive/tasks/YYYY/<id>.md` with `summary.src = template` at close and
`llm` after the next sweep, ledger shows no spend · D02-3's counter has 2 weeks of data.

---

## Phase 3 — The three rule changes + the brake

**Goal:** send from the CC, write to the ERP from the CC, enforce spend limits — each only
after your words in `DECISIONS.md` §3 — and the concierge reaches `main-pm` / `main-plan`.
21 PRs (+1 conditional). The biggest phase; most likely to be split.

| # | PR | Dom | Ag h | tok k | u | You | Depends on |
|---|---|---|---|---|---|---|---|
| `D06-6` | policy + shadow ladder + `F/state/throttle` `sh` hook + §7.7 brake authority | D06 | 3.0 | 60 | W | 20 | D06-3 |
| `D06-7` | forecast + digest; tiered `budget.json`; `dots-spend remaining --json` (`[X-6]`) | D06 | 2.5 | 50 | W | 20 | D06-5, D06-6 |
| `D06-8` | enforcement: deny points (unattended only, or `[P3-6b]`(b)'s one interactive confirm), override keybind, P95 limits **R** | D06 | 3.5 | 70 | W | 30 | D06-6 + **7 shadow days**, `[P3-6]` `[P3-6b]` |
| `A3` | 4 cards read-through from `budget.json` + `spend-gauge.json`; `no-limit-math` | D05 | 4.0 | 135 | F | 15 | A1, D06-7 |
| `A9` | *(only if `[P2-8]` = tab)* Org sub-tab: `workspace → tab → agent` tree, roll-up badges, 4 scenes | D05 | 4.0 | 120 | F | 20 | A1, `[P2-8]` — **not in totals** |
| `P4` | `dots-erp`: live REST read gate → allow-list + `DENY` + caller token → `erp-track-hook` deny **R**; first `--apply` = the `[P3-10]` go-live row | D07 | 6.0 | 1,500 | O | 35 | C1, P3, `[P3-2]` `[P3-10]` |
| `P5` | HD comment writer + `dots-link push`; trigger-row hook + detached worker | D07 | 3.5 | 875 | O | 20 | P2, P4 |
| `P8` | branch/PR grammar via `dots-id`; private-name grep in `locality.sh`; `vault-paths` | D07 | 2.0 | 500 | O | 10 | C1, P6 |
| `D02-5` | `dots-send` Go gate that refuses everything; press token; `tests/send-gate.sh`; deny list over Slack + Gmail **R** | D02 | 8.0 | 300 | F | 40 | D02-2, `[P3-1]`, **`[P3-1b]` = build** |
| `D02-6` | Slack reply from the CC; `send.conf` 0600; 3 s hold + persistent sent row **R** | D02 | 3.5 | 140 | F | 30 | D02-3, D02-5 |
| `D02-7` | answer an agent + the deny ladder (fresh read → hash → digit → read-back) **R** | D02 | 4.0 | 160 | F | 35 | D02-2, A1, `[P3-4]`, probes passed |
| `D02-8` | salah honesty pass: `salah-mode`, snooze label, `Tomorrow` from `day.json` | D02 | 1.5 | 50 | F | 10 | D02-1b, D03-5 |
| `N8b` | condition presets: `after this block`, `after <prayer>`, `until <agent> finishes` — the hidden three appear | D01 | 1.0 | 40 | F | 10 | N8a, D03-5, A1 |
| `D08-5` | local router seam-tested; `/api/ps` guard; cold-load report | D08 | 4.0 | 180 | F | 20 | D08-4 |
| `D08-6` | concierge panel + `Super+Alt+N` bind + ghostty popup fallback; `max_questions` per `[P2-9]` | D08 | 7.0 | 320 | F | 35 | D08-5, `[P2-6]` |
| `W1` | **concierge hand-off + reply surface**: `dots-reg msg` to `main-pm`/`main-plan`, reply ≤ 200 chars in the panel, 15/day, no wake yet; `Tab` = hand-off key restored | D08 | 4.0 | 180 | F | 20 | D08-6, C7, F1 |
| `D10-4` | `z:` Zen (WAL-safe `VACUUM INTO`) + `o:` Obsidian, synthetic fixtures | D10 | 4.5 | 120 | F | 15 | D10-3 |
| `D10-5` | `m:` Media + `>` ad-hoc row (no auto-submit) | D10 | 3.0 | 70 | F | 10 | D10-3 |
| `D10-7` | binds + cheatsheet in one commit; additive window rules; `R-ipc` lint | D10 | 2.5 | 70 | F | 20 | D10-2..6, D11-1 |
| `D11-2` | fill the visible screen (≤ 12 paths, one queue, 4 stop guards) | D11 | 1.5 | 60 | F | 5 | D11-1 |
| `D11-3` | two "Palette from" segments; `--palette` fails safe **R** | D11 | 1.5 | 60 | F | 10 | D11-1, `[P3-8]` |
| `D03-9` | interrupt lane (`--propose` only for agents) + shutdown ritual behind `budget.take` + XP | D03 | 1.1 | 26 | F | 20 | D03-8a |
| | **Phase 3 total** | | **71.6** | **≈5,150** | F-eq | **430** | |

**Parallel.** `D06-6→7→8` is the long pole (7 shadow days inside) — start it on day 1 of the
phase. `P4→P5`, `P8` · `D02-5→6`, `D02-7`, `D02-8` · `D08-5→6→W1` · `D10-4`, `D10-5` → `D10-7` ·
`D11-2`, `D11-3` · `A3` after D06-7 · `N8b` · `D03-9`. ≤ 4 agents live.

**Your attention:** 430 min ≈ 2.2 weeks.

> **Slack reply is its own call, `[P3-1b]`, not a side effect of a counter.** D02-3's counter
> (how often you leave the CC to answer) is shown to you at the start of this phase. Below
> ~3/week the recommendation is "drop `D02-5` `D02-6` (−11.5 h, −70 min), keep drafts";
> you may still say "build" — you asked for working replies in plain words.

**Gate:** `tests/send-gate.sh` — all 9 negative cases green (hook, daemon, subagent, replayed,
expired, no token, locked Secret Service, no body field in log, dry-run sink) · one loopback
send to an address you own, pressed by you, arriving in `~/Mail` · an `erp-track-hook` deny
fires on a `Task.description` write in a fixture · the go-live `TASK-` row exists before the first
real `--apply` · the ring turns amber on a real shadow trip · a runaway unattended session is
stopped · the override keybind works · `Super+Alt+N` → hand-off → a `main-pm` reply row rendered
in the panel from a fixture mailbox.

---

## Phase 4 — The factory runs

**Goal:** a ticket becomes a draft PR with no human; sweep, archive and sync run on the tick;
the ERP claude mod and the Artifact are gone; the CC Tasks row buttons work. 18 PRs.

| # | PR | Dom | Ag h | tok k | u | You | Depends on |
|---|---|---|---|---|---|---|---|
| `F3` | wake queue + dispatcher; caps `[P1-5]`; `budget.json` seam | D04 | 0.9 | 20,000 | T | 10 | F2, **D06-8 merged + limits approved** |
| `F4` | pipeline runner (`feature`, `bug-fix` as Python); `dots-push`; `stop.tokens_k` **R** | D04 | 1.7 | 35,000 | T | 25 | F3, `[P1-12]` |
| `F5` | messaging + injection safety; `[P4-1]` guarded prompt **OFF**; blocked path | D04 | 0.8 | 15,000 | T | 15 | F2, C7, D02-7 |
| `F6` | supervision: `needs_input` ≤ 2 s, `stuck` 3 min, 7 verbs, dirty-worktree refusal | D04 | 0.9 | 20,000 | T | 15 | F2, F4 |
| `F7` | sweep `--apply` provenance-conditional; `archive`/`sync`/`cleanup` scripts; `dots-run` **R** | D04 | 0.8 | 15,000 | T | 15 | F2, C6 |
| `F8` | approvals (5 types incl. `erp_write`) + ceiling + `tests/factory-live.sh` + GPU measurement | D04 | 0.9 | 20,000 | T | 20 | F4, F6 |
| `A8` | removal: archive tarball, parity counter, mod disable + `/desk refresh` stop, Artifact delete **R** | D05 | 3.0 | 80 | F | 30 | A1-A4, `[P4-4]` |
| `D02-9` | screenshot-to-agent (`grim`/`slurp`, mailbox payload) + **`show-sent`** for `HandedCard` | D02 | 1.5 | 60 | F | 10 | D02-2, D02-7 |
| `D02-10` | HD comment via D07's wrapper **+ the 4 `WorkPage` row verbs** (`work-status` Done/Blocked, `comment-hd`, `make-ticket`); never a Task description **R** | D02 | 2.0 | 80 | F | 20 | D02-2, P4 |
| `D02-11` | lint widening to all of `Q/`; final sweep | D02 | 1.0 | 35 | F | 10 | all D02 |
| `D06-9` | weekly review: 5 rows into the D03 ritual, **reads `calib` from D06-11**; `apply-proposal` behind §7.7; `--month` if `[P1-14]` | D06 | 2.0 | 40 | W | 20 | D06-7, D06-11 |
| `D06-10` | unify the caps: `llmrun` + ERP sync read policy rows; `dots-llm` metering → `source=local` | D06 | 2.0 | 40 | W | 15 | D06-6, `[P4-3]` |
| `W2` | concierge ledger metering: `meter.jsonl` → `source=local` rows | D08 | 1.0 | 45 | F | 5 | D06-10 |
| `W3` | concierge interrupt lane (`--propose` only) + `erp_mirror` via `dots-erp comment` | D08 | 2.0 | 90 | F | 15 | D03-9, P4, `[P3-2]` |
| `D10-8` | delete `OT/` entirely | D10 | 2.0 | 45 | F | 10 | D10-7 |
| `D10-9` | window-rule deletions only; fixture class rename | D10 | 1.5 | 35 | F | 10 | D10-8 |
| `D10-10` | drop the nix package; agent runs `home-manager switch` + `overlap.sh` | D10 | 1.5 | 35 | F | 10 | D10-9 |
| `D10-11` | retire `herdr-tsk` | D10 | 1.5 | 35 | F | 10 | D10-7, `[P4-5]` |
| | **Phase 4 total** | | **27** | **≈1,450** | F-eq | **265** | |

**Parallel.** `F3→F4→F6→F8`, `F5`, `F7` in one D04 lane (serial-heavy) · `A8` · `D02-9`,
`D02-10`, `D02-11` · `D06-9`, `D06-10→W2` · `W3` · `D10-8→9→10→11` strictly serial. ≤ 3 agents live.

**Your attention:** 265 min ≈ 1.4 weeks.

**Gate:** a fixture ticket → wake → plan → implement → verify → review → **draft PR**, no human
input, under the `prun_id` ceiling · `herdr agent list` shows every live agent named per the
grammar · sweep report lists refused + left-alone, nothing silently removed · the ERP claude
mod and the Artifact are absent from `expected-targets.txt` · `WorkPage` `Done` flips an HD
status in a fixture through `dots-erp` · `See what was sent` renders a fixture mailbox row ·
`keybind-help.sh` lists no otter bind and every removed bind's replacement is in
`expected-targets.txt` · `otter-launcher` absent from the render · `tests/all.sh` fully green
on a clean clone after `lefthook install`.

---

## Phase 5 — Tune (after weeks of real use)

| # | PR | Dom | Ag h | tok k | u | You | Depends on |
|---|---|---|---|---|---|---|---|
| `D03-8b` | week grid **with the 80-90% band** + objective bars + weekly review (v13 `goal`) *(Phase 2 if `[P2-4]` option 2)* | D03 | 1.6 | 35 | F | 30 | D03-8a + **2 weeks of daily use**, `[P5-1]` |
| `G-7` | docs: `reviews/` convention, beyond-brief template, `docs/factory/README.md` | D12 | 0.5 | 8,000 | T | 10 | — |
| `P10` | *(only if `[P1-15]` = yes)* Linear GraphQL read into `links` | D07 | 2.0 | 500 | O | 10 | P2, a Linear issue exists — **not in totals** |
| | **Phase 5 total** | | **2.1** | **≈85** | F-eq | **40** | |

Re-raised here, not planned: D06 `T4 T6 T8` fitted forecast engine (after 8 weeks of
`task_est`/`task_actual` rows from `D06-11`) · D08 `W4` voice (own opt-in proposal) ·
`G-1` `program.yaml` (needs one token unit and a PR crosswalk) · Scratch `Terminal`/`Snippet`/
`Math` mini-tools (removed in `D02-1a`; return only on a D12 §8.1 proposal).

---

## Program totals

| | PRs | Agent h | tok k (F-eq) | Your min | Weeks at 195 min |
|---|---|---|---|---|---|
| Phase 0 | 22 | 35.3 | 1,960 | 295 | 1.5 |
| Phase 1 | 23 | 49.1 | 3,600 | 325 | 1.7 |
| Phase 2 | 24 | 56.3 | 3,475 | 365 | 1.9 |
| Phase 3 | 21 (+1) | 71.6 | 5,150 | 430 | 2.2 |
| Phase 4 | 18 | 27.0 | 1,450 | 265 | 1.4 |
| Phase 5 | 2 (+1) | 2.1 | 85 | 40 | 0.2 |
| **Total** | **110 (+2 cond.)** | **≈241** | **≈15,700** | **1,720 (28.7 h)** | **≈8.8** |

Every phase row above is the column sum of its table. Rev 4 adds `TT-4` (+1.5 h / +15 min),
moves `P9` into Phase 2 (+1.5 h / +10 min there, −1.5 h / −10 min in Phase 5) and gives `N1`
+0.3 h / +5 min for the look PNGs. Conditional rows (`A9` 4 h / 20 min, `P10` 2 h / 10 min)
add ≤ 6 h / 30 min if both are yes; `[P2-4]` option 2 and `[P0-6]`(b) move hours between
phases without adding any. Opus 5 review budget: 17 **R** rows ≈ 17 × 15,000k total.

Minimum useful program = **Phase 0 alone**: every named bug in the brief except the factory
itself. Minimum useful factory = **Phases 0-1 + D06-8 + F1-F4** (checkpoint B in D04 §17.3).

ERP: n/a — dots is the personal public repo, not company work. The one exception is the
`[P3-10]` go-live row for `P4` the day it first writes to the real server.
