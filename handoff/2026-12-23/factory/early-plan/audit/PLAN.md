# The agentic work factory — master plan

> PLAN ONLY. Nothing is built until you say yes.
> Read this file, then `DECISIONS.md`, then `ROADMAP.md`. ~15 minutes.

---

## TL;DR

1. **12 reviewed designs → 110 PRs in 6 phases, ~241 agent h, ~29 h of your attention.**
   At your 195 min/week cap that is **~9 weeks**. Stopping after any phase leaves a working system.
2. **Phase 0 (this week) stops the lying**: notifications dismiss, 9 CC buttons work, dead tabs and
   buttons vanish, wallpaper tiles differ, the detour nag stops, timeblocks bounded by salah, repo leak closed.
3. **16 decisions block Phase 0** — most are one-word yeses. `DECISIONS.md` §0.
   Three standing rules (never-send, ERP read-only, timetrack local) change only in Phase 3,
   each in your own words. Nine things you said plainly are pickers now, never defaults (§5b).

> First action, zero tokens: `~/.claude/settings.json:79` → `"claude-opus-5"`.
> It is still `claude-opus-5-5` right now (checked today). Then `.gitignore` gets `.audit/`.

---

## 1. North star

> One system that tells me, at any moment, the single next thing to do and why it is
> worth my tokens and my time, while a small, named crew of agents runs the rest of the
> work factory inside herdr, tracked in ERP, visibly, under budget, and without me
> holding the map in my head.

---

## 2. Why — your motivations, and which domain answers each

| You want | ADHD reason | Lands in |
|---|---|---|
| Hold the org map outside my head | working memory, routing tax | `00-conventions` ids+names, D04 org, D05 panel (+ Org tab `[P2-8]`) |
| Never idle without a sanctioned next step | unclear next step = detour | D03-0 Free window, D03-8a NEXT card |
| Time structure that fits reality (salah, incidents) | time blindness, guilt spiral | D03 timeblocks, reserve block, salah bound |
| Act in place: agents, Slack, alerts, ERP from one surface | every app switch loses the thread | D02 live actions, D01 Waiting list, D03-11 Reminders |
| Spend visibility, limits, throttling, a number per task | hyperfocus with no stop signal | D06 meter → ledger → brake; D06-11 S/M/L; `TT-4` your minutes |
| Visible, archived proof of work | guilt from invisible work | D07 links + zero-token archive + local-model summary + recap |
| Zero-friction capture, anywhere | ideas evaporate in seconds | D08 concierge `Super+Alt+N`, `Ctrl+R` remind, W1 hand-off |
| A predictable week, reviewed on a cadence | blank-page decision fatigue | D03-8a brief + objectives + week strip; 8b band (`[P2-4]`) |
| A shell that does not lie | dummy buttons kill trust | D01 cards (look = `[P0-16]`), D02 hide-not-grey, D11 palette |
| Unambiguous names everywhere | search cost | `00-conventions` grammar, D04 F1 rename |
| Remove otter + terminal menus, keybinds too | friction, duplicate stores | D10 Phase A delete; zero keybinds = `[P0-6]`(b) |

---

## 3. The system in one picture

```
 YOU ──Super+Alt+N──► main-rte (concierge, local 7b, never composes)
  │                      │ routes by id · quotes ≤200-char lines · asks 1 (or 3, [P2-9])
  │                      ├──► main-pm   (projects, tickets, who-is-on-what)   sonnet   ◄ W1 hand-off
  │                      └──► main-plan (week/day, reserve, estimates)        sonnet/opus
  │
  ├── Quickshell bar ── 3 task chips · block MM:SS · spend ring · bell(held)
  ├── Control Centre ── Waiting-on-you (one list, chips All/Mail/Chat/Agent/Problem/Decision)
  │                     Agents panel (blocked-first Live · Cost · [Org]) · Plan tab (brief, objectives, NEXT)
  │                     every button = a row in verbs.json → dots-act (gate: local|spend|send|erp)
  └── Notifications ─── policy table (7 rows) · tiers off/quiet/focus/salah · ×, group, undo
                        look picked from 2 PNGs ([P0-16]) · toasts never spend budget.py's 2/h · 8/day

 herdr ─ workspace = project · tab = ticket · pane = "role · agent-name"
   │     agent name = <role>-<t00899>-<slug>   fx_* tokens mirror the registry
   ▼
 dots-factoryd (python, one subscriber) ──► registry.db  ~/.local/state/dots-factory/
   │   agents · sessions · runs · leases · mailbox · approvals · aliases
   │   writes agents.json (0600) ── read by QML, never exec'd
   ├── wake queue ──► feature / bug-fix pipelines ──► draft PR (you click merge)
   ├── sweep: archive + local-model summary · sync · cleanup   (zero Claude tokens)
   └── spend.db (D06) ── task_est S/M/L · task_actual · calib(3 rows) · one hard stop on
                         factory-tagged runs · you are never denied unless [P3-6b] says so

 timetrack (private.db, work.db) ── blocks · plan · objectives · salah · your minutes per task (TT-4)  LOCAL ONLY
 dots-link / dots-erp ─► ERP HD comments + status (allow-list, one confirm)   ◄── Phase 3 rule change
 dots-send (go) ─► Slack reply, press token, 3 s hold                       ◄── Phase 3 rule change + [P3-1b]
 Ollama (llm · pi) ─► drafts, summaries, routing — always behind a deterministic check
```

---

## 4. What changes in your day

**Morning** (after Phase 0 + D03-8a in Phase 2)
├─ login → one gap-ask (which task were yesterday's untracked minutes?) → brief ≤ 90 s
├─ today's ordered blocks, `NEXT`, salah anchors, the reserve block; days 4-7 as `~ 4h` budget cells at first (`[P0-14]`)
├─ one line: `3 objectives · 2 on track · 1 behind (Thu)` + a 7-cell week strip, no percentage
└─ Waiting-on-you: problems first; `d` Done, snooze `10 m`/`tomorrow` actually work

**A block** (Phase 0)
├─ block length = what the task and the next iqamah allow; the chip says *why* it ends
├─ `MM:SS` countdown; `T-10` / `T-2` warning in the bar; `focus` tier holds everything but critical · incident · adhan
├─ claiming a task sets its minutes **and** its token size `S/M/L` with one key (Phase 2)
└─ agents all `working`, none `blocked` → **no detour nag**; a "pick one" list instead

**An interrupt**
├─ CEO ask → `Super+Alt+N`, type it, one chip question, `cap_a1b2c3` minted (Phase 0); `Ctrl+R` = remind me (Phase 2)
├─ it reaches `main-pm` / `main-plan` and a ≤ 200-char reply comes back in the panel (Phase 3, W1)
├─ it lands in the reserve block with a "what moves out" proposal — a keypress consumes (Phase 2)
├─ an agent blocks → one row in ≤ 2 s; `J` jump (Phase 0) · `n` deny · `a` answer (Phase 3)
└─ Slack reply from the CC: draft, press, 3 s hold, sent row (Phase 3, after `[P3-1]` + `[P3-1b]`)

**End of day**
├─ shutdown ritual < 3 min, one of `budget.py`'s 8 daily prompts; XP up-only (Phase 3)
├─ evening recap: links table, archive lines (title at close, local-model prose after the next sweep), unclaimed count (Phase 2)
├─ `est show`: estimated vs actual tokens per closed task; Cost tab shows your minutes per task (Phase 2)
└─ sweep lists idle panes; archives only what the ledger says we created (Phase 4)

---

## 5. The 6 phases, one line each

| Phase | Name | PRs | Agent h | Your min | Gate |
|---|---|---|---|---|---|
| 0 | Stop the lying | 22 | 35 | 295 | scenes green, 0 Opus 5.5 in 48 h, `×` dismisses, `Scratch.js` has one tab |
| 1 | Every agent has a name, every list acts | 23 | 49 | 325 | `dots-reg where` lands on a pane · **continue / park / stop** |
| 2 | Act in place, locally | 24 | 56 | 365 | capture → inbox → specialist; brief with objectives; `est show`; gap-ask writes a row; archive summarized |
| 3 | The three rule changes + the brake + W1 | 21 (+1) | 72 | 430 | 9 negative send cases green; one loopback send; a `main-pm` reply; go-live `TASK-` row |
| 4 | The factory runs | 18 | 27 | 265 | ticket → draft PR with no human; mod + Artifact gone; `WorkPage` acts |
| 5 | Tune | 2 (+1) | 2 | 40 | week grid with the 80-90% band after 2 weeks of use (or Phase 2 via `[P2-4]`(2)) |

> **Feel it early.** The loudest asks land fully in Phases 3-4, but each has a Phase 0 PR you can feel:
> Slack → `D02-1a` `open`/`jump` lands on the thread from the CC · ERP → `P1` stops saying `off` ·
> answering an agent → `D02-1a` `jump` lands on its tab, `A1` lists blocked agents first (Phase 1).

Full tables, dependencies, parallel lanes: `ROADMAP.md`.

### 5b. Your named asks — where each one lands, and what is a picker

| You said | Where | When |
|---|---|---|
| paperclip-like flow and hierarchy | `docs/factory-org.md` render; Org sub-tab `A9` if `[P2-8]` says tab | P1 doc · P2 picker · P3 tab |
| estimated tokens on each task/ticket | `D06-11` `dots-spend est S\|M\|L`, `task_actual` at close | Phase 2 |
| **time spent — agent AND human — per task** | agent minutes from `byTicket` (`A2`, `P6`); **your minutes need the login gap-ask `TT-4` — timetrack PR4, not started, now owned: `[P2-10]`** (else per-day only) | P1 agent · P2 human |
| weekly AND monthly prediction review | `D06-9` weekly; `--month` if `[P1-14]` (recommended yes) | Phase 4 · picker P1 |
| Local / ERP / Linear / GitHub tracking | D07 `links`; Linear is `[P1-15]` yes/no, `P10` if yes | P1 · picker P1 |
| **archived and summarized, no Claude tokens** | `P6` template at close; **`P9` local-model prose on the next sweep, default on — `[P2-11]`** (else the summary is a title) | Phase 2 |
| it can't do anything; knows who to ask | `main-rte` routes by id, `mode: propose_only`, `fx.deny`; W1 hand-off, no wake | P0 capture · P3 W1 |
| asks 1-3 questions then gets it done | `[P2-9]`: 1 (recommended) or up to 3 | picker P2 |
| **80-90% of every week laid out** | `D03-3` layout; **first weeks = 3 days blocked + 4 days budgeted, `[P0-14]`**; the band itself is `D03-8b` — Phase 5, **or Phase 2 via `[P2-4]` option (2) (+1.6 h / +30 min, moved not added)** | P0 · picker P0 + P2 |
| goals and targets tracked | `plan.objectives` (`D03-3`), one brief line (`D03-8a`), bars in 8b (same `[P2-4]` choice) | P0 · P2 · P5 or P2 |
| answer Slack from the CC | `D02-5/6` behind `[P3-1]` + the build call `[P3-1b]` | Phase 3 |
| CC Tasks row actions (Done, Blocked, Comment, Make ticket) | `D02-10` via `dots-erp` allow-list, behind `[P3-2]`; hidden until then | Phase 4 |
| **"read only for now" — close every stub** | `D02-1a/1b` (9 live, ~20 hidden with a named restorer each: `WorkPage` → `D02-10`, Scratch `Turn into task`/`Send to agent` → `D02-2`/`D02-9`, `See what was sent` → `D02-9`, Reminders → `D03-11`, Salah → `D02-8`, calendar → `D03-7`, `Tab`/`Ctrl+R` → `W1`/`D08-3`); **Scratch's 4 unbuilt tabs are deleted** (`[P0-3]`) | P0 hide · P2-P4 restore |
| **quick-settings gear** (screenshot 4) | **`[P0-15]`**: delete (settings are files) · `open-config` → `habits.toml` (+0.3 h) · a settings page | picker P0 |
| **notification panel is ugly** (screenshots 5-6) | **`[P0-16]`**: `N1` renders 2 PNG variants, you pick; `N3`/`N4` build the pick. Never a default | picker P0, blocks `N3` |
| **remove otter + terminal menus and their keybinds** | `D10-1` frees 5 keys; **`[P0-6]`**: (a) 3 terminal menus keep a key · (b) zero — `D03-10` to Phase 0, `Super+Esc` fallback deleted · (c) only the fallback | P0 · picker P0 |
| limits so I keep everything under control | `D06-8` denies unattended spawns; **whether it ever stops YOU is `[P3-6b]`** (recommended no) | Phase 3 · picker P3 |

---

## 6. Constraints this plan keeps (and the three it asks to change)

| # | Rule | Status |
|---|---|---|
| 1 | dots is public; no company/host/person/IP | kept; **HEAD already leaks** → `DECISIONS [P0-7]` |
| 2 | timetrack LOCAL ONLY | kept; `locality.sh` grows two scoped loops; no minutes ever to ERP; `TT-4` writes only `work.db` |
| 3a | never-send | **changes in Phase 3**, your words, `[P3-1]`; build call `[P3-1b]` |
| 3b | CC is ERP read-only | **changes in Phase 3**, your words, `[P3-2]`; unattended stays off `[P3-3]`; go-live tracked once `[P3-10]` |
| 4 | design changes need approval | every design row is a decision; the notification look is a PNG picker `[P0-16]` |
| 5 | Python/Go logic, QML shell | one Go binary (`dots-send`); zero TypeScript |
| 6 | never Opus 5.5; local models behind checks | `G-2` guard; every local draft names its suite; `P9` has 3 checks + template fallback |
| 7 | no GitHub Actions | pre-commit `names.sh`+`factory.sh`; pre-push full `all.sh` |

Also respected: `timetrack/budget.py` (2 blocking prompts/h, 8/day) — D03 adds two kinds through `take()`, D01 adds none.

---

## 7. Domain files

| Id | File | PRs | Agent h |
|---|---|---|---|
| conv | `domains/00-conventions.md` | C1-C8 | 7.3 |
| D01 | `domains/D01-attention-notifications.md` | 12 | 20.5 |
| D02 | `domains/D02-cc-live-actions.md` | 12 | 40.0 (28.5 if `[P3-1b]` drops send) |
| D03 | `domains/D03-day-week-plan.md` | 12 (+8b) + `TT-4` | 12.2 |
| D04 | `domains/D04-agent-org-herdr.md` | 8 | 9.4 |
| D05 | `domains/D05-agents-panel.md` | 8 (+A9) | 32.5 |
| D06 | `domains/D06-token-economy.md` | 11 | 25.0 |
| D07 | `domains/D07-trackers-erp-archive.md` | 9 (+P10) | 26.0 |
| D08 | `domains/D08-concierge.md` | 6 + W1-W3 | 29.0 |
| D10 | `domains/D10-menus-removal.md` | 11 | 30.5 |
| D11 | `domains/D11-wallpaper-palette.md` | 3 | 5.5 |
| D12 | `domains/D12-program-governance.md` | 6 | 4.0 |

Research: `research/L01`-`L15` (local), `X01`-`X08` (external), `stubs-inventory.md` (every stub now has a row), `00-brief.md` (your words).

---

## 8. Two honest caveats

1. **Token columns are not yet comparable across domains** (`F`/`O`/`T`/`W`, 89-168× apart).
   Agent-hours and your minutes are the planning columns until `D06-2` gives actuals — which is
   why `[P0-13]` now recommends **deferring the ceiling** and running Phase 0 on per-PR 1.5× aborts.
2. **D12's own sizing and phase tables are superseded** by the domain tables and `ROADMAP.md`
   (D12 §4.5, §9.1). `G-1` (`program.yaml`) stays parked until one unit exists.

ERP: n/a — dots is the personal public repo, not company work (one go-live row excepted, `[P3-10]`).
