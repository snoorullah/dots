# D03 — Timeblocks, detour states, the now-surface and the pre-laid week

> One NEXT card, always. Never a blank day. Waiting on agents is a state, not guilt.
> And a visible off switch, because that is what makes trying it safe.

PLAN ONLY. Nothing here is built. Every `[P-n]` is a decision for the user (table §14).
Builds on `domains/00-conventions.md` (ids, registry, honest agent status, `fx_*` tokens).

Vocabulary: **block** = a planned stretch of time. **anchor** = a fixed thing time must bend
around (salah, meeting, logout). **plan** = a week or a day of blocks. **window** = the span a
block may move inside, never a fixed slot.

**Revision 2** (after three reviews). What changed, in one table:

| Was | Now |
|---|---|
| 9 PRs, first useful one 5th | 12 PRs, `D03-0` fixes both named complaints first, ~18k tokens |
| 955k tokens / 41 agent-h | 245k tokens / 10.7 agent-h shipped, 35k deferred — reconciled to D12 |
| frozen week with no decay rule | §8.3 roll-forward, 3-day freeze horizon, `week overflow` |
| 13 tables at v10 | 4 tables at v10, the rest deferred per PR `[P-13]` |
| 6 projection files | 3 (`day.json`, `calendar.json`, `now.json`) + `focus.json` |
| geo "moved out", history unaddressed | `[P-3a]`: it is already public and cannot be rotated |
| agents could consume the reserve | `[P-14]`: agents propose, a keypress consumes |
| coverage on the day surface | weekly planning screen only |
| one big CC Plan tab | `8a` brief + list + NEXT; `8b` deferred until 8a has two weeks of use |

---

## 0. Preconditions — do these before any further work in this directory

| # | Action | Why |
|---|---|---|
| 1 | add `.audit/` to `/home/snoorullah/.local/share/chezmoi/.gitignore` | verified: `git status --porcelain .audit` → `?? .audit/`, `git check-ignore .audit` → no match. The remote is `https://github.com/snoorullah/dots.git`, public. One `git add -A` publishes this whole directory |
| 2 | create `.chezmoiignore` with `.audit/` | the file does not exist today |
| 3 | `tests/lint.sh` rule **R-audit**: fail if any path under `.audit/` is tracked | so #1 cannot silently regress |
| 4 | land `local:b2690e` (timetrack `dbs.py` `busy_timeout` / `BEGIN IMMEDIATE`) | §3.1's migration plus a new dots-overview reader **is** the concurrent-access case that change fixes |

Items 1-3 are not in any PR below because they must happen before the next audit write, not
after. They are two lines and a grep. §2.5 of this document has already had live iqamah clock
times removed for the same reason.

---

## 1. The outcome, in the user's terms

| Today it feels like | After | Lands in |
|---|---|---|
| "All agents are running, nothing is blocking, I have to go do something else" and the bar calls it a **Detour** | no nag; a short "pick one" list; time still counted | **PR0** |
| The bar shows **one** task title while four are running | up to 3 chips, focused first, then `+N` | **PR0** |
| Focus timer is 25 minutes, which never works | the block is as long as the task and the next anchor allow; no Pomodoro default | PR4 |
| "If Asr is in 1 hour my focus zone should not be more than 1 hour" | `block.end <= iqamah - lead`; the block says *why* it ends | PR3 |
| Timeline says "Nothing scheduled" | prayers + meetings + blocks; a fallback day exists even with no plan | PR7 |
| Every week starts empty | next 3 days laid out, the rest as objectives with minute budgets; reserve protected | PR3 |
| Coming back from an interruption means re-deriving everything | return card, reconstructed — never a prompt on the way out | PR6 |
| A CEO task wrecks the day | it lands in the reserve block with a "what moves out" proposal | PR9 |
| Trying a planner feels risky | `plan.enabled = false` returns the machine to today, exactly | PR3 |
| Goals exist nowhere I can see them | one objectives line in the morning brief; a read-only week strip | PR8a |
| CC `Time > Reminders` says "read only from here" | `d` done / `s` tomorrow write through taskwarrior | PR11 |

ADHD rules this design obeys, from `research/X05-adhd-timeblocking.md`:
no continuous re-plan, no hard kill, no streak loss, no silent drop, no 100% fill, rituals
under 3 minutes. Added in revision 2: **no number to satisfy** (§8.2), **no prompt on exit**
(§9.3), **one visible off switch** (§9.7).

---

## 2. What exists today (file:line)

### 2.1 Two unrelated focus timers

| Fact | Cite |
|---|---|
| `DEFAULT_MIN = 25`, `BREAK_MIN = 5` | `nix/pkgs/dots-overview/dots_overview/nowstate.py:14-16` |
| `start` = `int(minutes or DEFAULT_MIN) * 60` | `nowstate.py:27` |
| QML never passes minutes | `modules/overview/Actions.qml:48` |
| `--minutes` / `--zone` exist, unused by QML | `dots_overview/cli.py:162,235` |
| Roll-over happens only when something reads | `nowstate.py:38-50` |
| `adhd-focus.sh` is a separate Flowtime count-up, state `~/.cache/focus` | `home/private_dot_local/private_bin/executable_adhd-focus.sh:4-5,16,39` |
| It names the next prayer as **text only**, never a bound | `adhd-focus.sh:28,40,49` |
| Bar countdown reads `focus.json` only | `modules/bar/js/BarModel.js:127-136`, `bar/items/FocusChip.qml:8-30` |

Starting one does not touch the other. `focus.json` is `idle` while a `Super+A` block runs.

### 2.2 Detour has no agent input

| Fact | Cite |
|---|---|
| `DETOUR_SEC = 120`, the only tunable | `modules/moments/js/Moments.js:85` |
| `STALE_SEC = 180` | `Moments.js:12,133` |
| `detour()` reads task + clock + one Hyprland focus sample. No agents, no plan, no salah | `Moments.js:129-143` |
| Return = workspace focus then `dots-jump`, `Super+Alt+B` | `Moments.js:175-180`, `ipc/Ipc.qml:172-176` |
| `ReturnChip`, `ReturnPanel`, `HandedCard`, `NudgeCard` exist but are **not instantiated**; `shell.qml` instances only `QuickCapture` | `modules/moments/*`, `shell.qml:70` |

Full path: `home/private_dot_config/quickshell/dots/modules/moments/js/Moments.js`.

### 2.3 Blocked-agent detection, three times, no shared code

| Detector | Rule | Cite |
|---|---|---|
| overview | `blocked`/`waiting`, or `done`/`idle` with "needs you" in the status line | `dots_overview/herdr.py:66-71` |
| attention feed | `waiting: True` | `dots_overview/attention.py:102` |
| clock | `blocked` → `GRACE` for 90 s | `timetrack/clock_state.py:11-14,32`, `clockd.py:320-324` |
| CC | `it.waiting` → tone `wait` | `modules/cc/js/Queue.js:132,329` |

None feeds the detour. There is no "free time while agents run" state. **`herdr.waiting()` and
`attention.py` already carry everything PR0 needs** — that is why PR0 needs no registry.

### 2.4 The bar shows the latest-started task only

`build()` sorts started tasks by `start_ts` and takes `started[-1]`
(`nowstate.py:127-130`); `now.json` has one singular `task` key (`docs/contracts/now.schema.json`).
Text is clipped to 170 px, hidden under 48 (`bar/items/TaskText.qml:23-26`).
The sorted list PR0 needs is already in that function.

### 2.5 Salah data is good; the planner API is missing

| Fact | Cite |
|---|---|
| `~/.config/adhd/prayer-times.conf` is the one contract: prayer name, iqamah `HH:MM`, then a `# adhan … · ends HH:MM` comment | `executable_adhd-prayer-times.sh:73-82` |
| Computed offline daily 00:05 with `adhanpy` | `nix/pkgs/adhanpy.nix:3-7`, `adhd-prayer-times.timer:4-6` |
| `adhanpy` is in the **overlay** python env only, not in timetrack | `nix/pkgs/overlay.nix:40`; `nix/pkgs/timetrack/default.nix:10` is `jeepney` alone |
| timetrack is **pure stdlib on purpose** (its own header says so) | `nix/pkgs/timetrack/default.nix:1-7` |
| Buffers that already exist: 10 min before, 30 min after | `timetrack/away.py:35` (`SALAH_BEFORE`, `SALAH_AFTER`) |
| Two consecutive prayers can fall ~30 min apart; lock spacing is 40 min | `salah.py:51` |
| `_schedule()` applies the conf's clock times to **any** date and never reads the `# auto-generated` header | `salah.py:154-183` |
| Jumuah is cosmetic: Friday relabels Dhuhr, iqamah unchanged | `barpop/js/Salah.js:74,87`, `create_iqamah.conf:9` |
| Tomorrow is not calculated; it reuses today's clock times | `Salah.js:104-109`, `salah.py:155-157` |
| Some `iqamah.conf` entries are absolute `HH:MM`, not offsets | `adhd-prayer-times.sh:65-68` |
| **lat/lon, `TZ`, `METHOD`, `MADHAB`, city and masjid name sit in the PUBLIC repo** | `adhd-prayer-times.sh:12-16`, `create_iqamah.conf:1` |
| `Salah mode` / `Snooze 10 m` / `Tomorrow` are `stub: true` | `barpop/SalahPanel.qml:202-205` |

No live prayer time is quoted in this document. Cite the parser and the format, never today's
values — this directory sits inside a public repo (§0).

### 2.6 Calendar: a reader with no writer

| Fact | Cite |
|---|---|
| `calendar.json` v1 read from the overview state dir; **nothing writes it**; live file absent | `modules/calendar/CalendarDoc.qml:11`, `calendar/js/Cal.js:6` |
| `Open calendar`, `Add event` are `stub: true` | `calendar/CalendarPanel.qml:432-433` |
| Strip `Join` is `stub: true` **even when a link exists** | `CalendarPanel.qml:95-101` |
| `dayEvents()` drops the URL: `link: !!e.link` is a boolean | `calendar/js/Cal.js:30` |
| D02:438 names the event link key `link`; this design used `url` | cross-file conflict, pinned in §5.3 |

### 2.7 Gates this domain must stay inside

| Gate | Rule | Cite |
|---|---|---|
| `tests/bar-ui.sh:98-108` | **no exec/shell/Process in the bar** — "it only toggles Ui and focuses a workspace" | L15 s4.2 |
| `tests/cc-ui.sh:92-93` | `execDetached` only in `parts/CcState.qml`, argv array; no `Process {`, no network in cc QML | L15 s4.1 |
| `tests/cc-ui.sh:111` | `docs/shell/specs/cc.md` max 60 lines — **live is exactly 60 (`wc -l` verified). Zero budget** | measured |
| `tests/locality.sh:9-11` | scans **only** `nix/pkgs/timetrack/timetrack` + `executable_timetrack-*`. `dots-overview` has **no locality gate at all** | measured |
| `tests/lint.sh:91-95` | **R-grab** reserves `stay_focused` for `dots.block` — a new IPC/window name must not reuse `dots.block` | measured |
| `tests/all.sh:73` | a suite that renders through chezmoi must join the serial list | L15 s2 |
| `moments-ui.sh:94`, `bar-ui.sh:106` | no company, host or private address in module, spec or suite | L15 s4 |
| `.gitignore` | has **no** `.audit/` entry; `.chezmoiignore` does not exist | measured, §0 |

---

## 3. Data shapes first

### 3.1 The store: `private.db`, incremental, owned by timetrack

Blocks are *time data about the user*. They belong where `focus_span`, `salah_log` and
`away_label` already are: `private.db`, local only, never `work.db` (payroll), never egress.
Constraint 2 holds unchanged.

**`[P-13]` store shape — recommended: the narrow cut.** v10 adds **four** tables, not nine.
Each later table arrives with the PR that first reads it, so a roll-back is always one
`user_version` wide.

| Version | PR | Tables added |
|---|---|---|
| **10** | PR3 | `plan`, `block`, `block_event`, `anchor` |
| 11 | PR7 | `cal_event` |
| 12 | PR9 | `reserve_use`, `day_review`, `xp_event` |
| 13 | PR8b (deferred) | `goal`, `goal_link` |

```sql
-- v10
plan(plan_id PK, kind, period_start, period_end, state,
     created, frozen_at, source, objectives, note)
  kind       in ('week','day')
  state      in ('draft','proposed','frozen','closed')
  objectives JSON text: [{"id","title","target_min","done_min"}]  -- 3-5 rows, week plans only

block(block_id PK, plan_id, day, start_unix, end_unix,
      kind, state, task_ref, objective_id, anchor_id, anchor_bound,
      trigger_line, resume_note, est_min, actual_min,
      moved_reason, split_of, created, updated)
  kind  in ('focus','reserve','gap','anchor','free')
  state in ('planned','active','done','moved','skipped','consumed','proposed')
  anchor_bound = the anchor_id that set end_unix, or NULL

anchor(anchor_id PK, day, start_unix, end_unix, kind, label,
       hard, confidence, source, url, pair_of)
  kind       in ('salah','jumuah','meeting','logout','travel')
  source     in ('salah','ics','local','session')
  confidence in ('computed','projected')     -- §4.4
  pair_of = the anchor this one was merged with

block_event(block_id, ts, event, detail)
  event in ('start','leave','resume','shrink','move','extend','end','skip','propose')
```

Week objectives live in `plan.objectives`, not in a `goal` table. The brief (§9.1) reads that
column; goal **bars with history** are 8b's need, and that is where the table belongs.
`[P-12]` (minor, accepted): when `goal` does arrive it ships `level in ('week')` only, with
`parent_id` nullable so month/quarter can be added later without a migration. The monthly
review is cut with it — prediction tuning is D06's job, not a goal-tree need.

Rules:

1. `task_ref` holds the **canonical** id (`ids.resolve`, conventions §1.2).
2. `block_event` is append-only; it is how "what actually happened" is reconstructed, the same
   stance as `clock_event` (`clockd.py:1-5`).
3. Nothing in these tables ever enters `work.db`. `tests/locality.sh` gains an assertion (§12).
4. A block never **creates** worked time. Payroll still comes from `clock_event` only.

### 3.1a Migration safety (was unaddressed)

PR3's migration is the riskiest irreversible step in this domain. It must:

| Requirement | Detail |
|---|---|
| Backup | copy `private.db` to `private.db.v9.<unix>` **before** opening a write transaction; refuse to migrate if the copy fails or the disk is full |
| Atomic | all four `CREATE TABLE`s plus the `user_version` bump in **one** transaction |
| Idempotent | `CREATE TABLE IF NOT EXISTS` + a `user_version` guard; a re-run on a v10 DB is a no-op that exits 0 |
| Down-path | documented and scripted: `DROP TABLE block_event, block, anchor, plan; PRAGMA user_version=9`. Safe because none of the four holds payroll data |
| Ordering | **after `local:b2690e`** (§0 item 4) and after PR3 of the month-end close merges out of `.claude/worktrees/feat-close-tab`, which is on the same package |
| Test | `tests/plan.sh` vectors: fresh v9 → v10; v10 → v10 no-op; down-path → v9; migration aborts with no backup |

### 3.2 Who writes what — the single-writer rule, stated so it cannot be broken

The whole reason this domain exists is that `focus.json` and `~/.cache/focus` drifted apart.
So the rule is stated as an assertion, not a sentence:

| File | Sole writer | Everyone else |
|---|---|---|
| `private.db` (`plan`/`block`/`block_event`/`anchor`) | the `timetrack` binary | read-only |
| `~/.local/state/dots-overview/day.json` | the `dots-overview` binary | read-only |
| `now.json`, `focus.json`, `calendar.json` | the `dots-overview` binary | read-only |

`timetrack plan block start|stop|extend` writes **only** `private.db`, then **invokes**
`dots-overview project --once` as a child process (argv array, no shell). That is still
dots-overview doing the write. timetrack never opens a path under
`~/.local/state/dots-overview/`.

`tests/locality.sh` gains the grep assertion: **no string naming the dots-overview state dir,
and no `open(...,"w")` against it, anywhere in `nix/pkgs/timetrack/timetrack`.**

**Why the countdown is still instant** despite a 60 s projection cycle: the bar computes `MM:SS`
locally from `now.json.block.endsAt` against the wall clock — it never counts ticks. So a block
*appears* within ~1 s via the child call, or within 60 s if that call fails, and in both cases
the number it shows is exact from the first frame.

| Concern | Answer |
|---|---|
| `DEFAULT_MIN = 25` | **deleted** in PR4. A start with no end is refused, not defaulted. `tests/nowstate.sh` greps for it |
| `focus_cmd(action, minutes)` | becomes `focus_from_block()`. The `start/stop/break` argv is **deleted in PR4**, not shimmed — `adhd-focus.sh` and `adhd-block-pick.sh` are its only callers and both are repointed in that same PR (minor accepted: "one release" has no meaning in a single-user repo) |
| `adhd-focus.sh` | becomes a thin caller: `exec timetrack plan block start\|stop\|extend`. Its `~/.cache/focus` file and its own count-up are deleted |
| `~/.cache/focus` in flight at upgrade | PR4 **drains** it: if the file shows a running count-up, write it as a closed `block` + `block_event` pair, log one line, then delete. `tests/nowstate.sh` vector. No silent drop (§1) |
| `Super+A` picker | §9.8 — `[P-17]`, D10 assigns D03 a QS picker, not the fzf one |

`focus.json` keeps its current keys (bar compatibility) and gains:

```json
{"state":"running","zone":"proj-a","startedAt":0,"targetSec":0,
 "blockId":"blk_0123abcd","endsBecause":"Asr iqamah 17:15","kind":"focus"}
```

### 3.3 The projections the shell reads (files only, never exec)

**One new contract, not three.** `week.json` and `idle.json` are folded into `day.json`, so
there is one schema, one writer, one atomic write, one stale flag, one degraded list and one
suite. `calendar.json` stays separate because `CalendarDoc.qml:11` already reads it.

New contract `docs/contracts/day.schema.json`, written to
`~/.local/state/dots-overview/day.json`, `v:1`, atomic, 0600 — same discipline as
`attention.json`.

```json
{"v":1,"ts":0,"day":"2026-12-04","state":"ON_TASK","enabled":true,
 "session":{"openedAt":0,"expectedEnd":0},
 "now":{"blockId":"blk_0123abcd","kind":"focus","startedAt":0,"endsAt":0,
        "endsBecause":"Asr iqamah 17:15","anchorBound":true,
        "task":{"ref":"local:a1b2c3","short":"la1b2c3","title":"…"},
        "objective":{"id":"o_1","title":"…"},
        "trigger":"open the failing test"},
 "next":{"blockId":"blk_…","startsAt":0,"kind":"focus","title":"…","why":"after Asr"},
 "blocks":[{"id":"blk_…","kind":"focus","start":0,"end":0,"state":"planned",
            "title":"…","ref":"local:a1b2c3","movedReason":null}],
 "anchors":[{"kind":"salah","label":"Asr","start":0,"end":0,"hard":true,
             "confidence":"computed","pair":"Maghrib"}],
 "salah":{"days":[{"date":"2026-12-05","confidence":"projected",
                   "rows":[{"name":"Asr","adhan":0,"iqamah":0,"ends":0}]}]},
 "reserve":{"blockId":"blk_…","minutes":60,"usedMin":0,"releaseAt":0},
 "warn":{"tier":"none","text":"","anchor":""},
 "agents":{"advancing":3,"blocked":0,"idle":1,"known":true},
 "idle":[{"ref":"local:a1b2c3","title":"…","tag":"review","estMin":10}],
 "week":{"state":"frozen","freezeThrough":"2026-12-06",
         "objectives":[{"id":"o_1","title":"…","targetMin":300,"doneMin":120}],
         "days":[{"day":"2026-12-05","plannedMin":0,"plannableMin":0,"pct":0,
                  "budgetMin":0,"frozen":false}],
         "moved":[{"ref":"…","title":"…","reason":"week overflow"}],
         "pad":{"focus":1.3,"samples":27}},
 "stale":false,"degraded":[]}
```

Three deliberate placements:

1. **`coverage` is gone from the day surface.** Percentages live only in `week.days[].pct`,
   which only the weekly planning screen reads (§8.2). The bar, the day pane and every
   notification never see a number to satisfy.
2. **`idle[]` is inline**, max 5 rows (§6.4).
3. **`salah.days[]` replaces `salah-next.json`.** D02:439 names a separate file; folding it
   here keeps one contract. `[P-19]` — D02 needs the one-line edit.

### 3.4 `now.json`: additive, `v` stays 1

| Key | Change | PR |
|---|---|---|
| `task` | **unchanged**, now explicitly "the focused one" — old readers keep working | — |
| `tasks[]` | NEW: every started task, each with the existing fields plus `focused`, `agent`, `agentStatus`, `pane` | **PR0** |
| `agents` | NEW: `{advancing, blocked, idle, known}` | **PR0** |
| `block` | NEW: `{id, kind, endsAt, endsBecause, remainSec}` | PR5 |
| `salahWindow` | NEW: `{name, start, end, mode}` — `mode in ('none','approaching','inside')`. **D01 §16 #5 and §9.2 both depend on this field; it is D03's to emit** | PR5 |
| `focus` | unchanged shape, new keys per §3.2 | PR4 |

Additive only, so `now.schema.json` gains optional properties and the `const: 1` on `v` stays.
This is the L09 D4 fix. `[P-7]` covers the chip count.

---

## 4. Salah bounds

### 4.1 The rule

```
lead   = 15 min   (wudu + walk)        [default, P-4]
after  = 25 min   (prayer + return)    [default, P-4]
pair   = 45 min   (merge threshold)

reserved_span(prayer) = [iqamah - lead, iqamah + after]
block.end   <= iqamah - lead
block.start >= iqamah + after
if iqamah(b) - iqamah(a) <= pair:
    one span [iqamah(a) - lead, iqamah(b) + after]
```

**Scope of the guarantee: today only.** `block.end <= iqamah - lead` is a hard guarantee for
anchors with `confidence='computed'`. For `projected` days (§4.4) it is a best effort, the
anchor is `hard=false`, and §10's daily re-fit is the named correction path. The old text stated
it unqualified for the whole week; that was wrong.

`lead` and `after` extend `away.py`'s existing 10/30 rather than inventing new numbers; the
defaults differ, so `away.py` keeps its own constants for gap labelling and the planner reads
`[salah]` from `~/.config/timetrack/habits.toml` (the file does not exist yet — L12 s6; PR3
creates it).

Minimum useful block = 25 min. Below that the span is labelled `gap` and only short work is
offered. A block longer than 90 min is split, each part carrying a `resume_note`.

Jumuah: `iqamah.conf` gains a weekday line `Jumuah 13:15` plus `travel 20`. The planner emits
one `jumuah` anchor of `travel + 90 min` (default), replacing Friday's Dhuhr anchor. `[P-3]`

### 4.2 The typed API (L12 D1) — and where it lives

```
timetrack salah next --json
  {"name":"Asr","adhan":0,"iqamah":0,"ends":0,
   "lead":900,"after":1500,"span":[0,0],
   "jumuah":false,"prayed":false,"source":"conf",
   "confDay":"2026-12-04","stale":false,"confidence":"computed"}

timetrack salah week --json [--days 7]
  {"days":[{"day":"2026-12-05","confidence":"projected","rows":[…same shape…]}]}
```

**`[P-18]` where the multi-day computation happens — recommended: (b), one generator.**

| Option | Verdict |
|---|---|
| (a) `salah week` calls `adhanpy` from timetrack | **Rejected.** `nix/pkgs/timetrack/default.nix:1-7` says pure stdlib on purpose; `adhanpy` lives only in the overlay env (`overlay.nix:40`). Adding it widens the one package `locality.sh` statically scans |
| (b) **extend `adhd-prayer-times.sh` with `--days N`** so the existing generator writes a 7-day conf; `timetrack salah week` only parses it | **Recommended.** One generator, no new timetrack dependency, no locality change, offline as today |
| (c) `salah week` lives in `dots-overview` (it already opens `private.db` read-only, `local_tt.py:353-355`) | Workable fallback, but splits the salah parser across two packages |

`next` uses the **same** parser as `salah.py:152-185`, lifted to a public function — one parser,
no second regex.

### 4.3 The conf header parse is a behaviour change, not a read

`salah.py:_schedule()` (`:154-183`) deliberately applies the conf's clock times to **any** date
and never reads the `# auto-generated YYYY-MM-DD` header. So `confDay` and `stale` are **new
parsing**, in a function that also feeds live salah enforcement (`sweep`'s auto-qaza against
`ends HH:MM`). PR1 must therefore declare it:

| Change | Behaviour |
|---|---|
| `_schedule()` returns the header date alongside the rows | new return shape, internal |
| `salah next --json` reports `confDay` + `stale` | new field |
| **enforcement when the conf is stale** | **no auto-qaza** on a conf whose generated date is not today. A missed prayer on a stale conf is left unmarked, not marked qaza. Recommended because the user values this enforcement and a wrong auto-qaza is worse than a late manual one |
| anchors when stale | cached rows still bound blocks, `degraded:["salah-stale"]`, dim dot |

`tests/salah.sh` gains a stale-conf vector asserting all four.

### 4.4 Days 2-7 are a projection, labelled as one

`iqamah.conf` entries may be **absolute** `HH:MM` (`adhd-prayer-times.sh:65-68`), and masjid
iqamah timetables shift through the month. Re-applying today's absolute iqamah to day+6
produces a **wrong** time, not a missing one. D02 `[D-5]` rejects exactly this class of answer.

| Field | Rule |
|---|---|
| `confidence: 'computed'` | adhan from `adhanpy` for that date **and** the iqamah rule for that date resolves to an offset |
| `confidence: 'projected'` | any absolute iqamah re-applied to a different date |
| `anchor.hard` | `false` for every `projected` row |
| Week grid (8b) | projected days render with a dim marker and the tooltip "projected from today's iqamah" |

### 4.5 Public-repo fix (L12 D5) — and the part that cannot be fixed forward

`[P-3a]` **The geo data is already published and cannot be rotated.** Verified: `LAT=`, `LON=`,
`TZ="Asia/Kolkata"`, `METHOD=KARACHI`, `MADHAB=HANAFI` and the city name in a comment, in
`home/private_dot_local/private_bin/executable_adhd-prayer-times.sh:12-16`, across **4 commits**
of history (`1ec812f`, `3006a3b`, `d19602d`, `59df43d`) on a public remote. Deleting it from
HEAD publishes nothing new but **un-publishes nothing either**.

| Option | Cost |
|---|---|
| **(a) accept it, document it, strip forward only** | **Recommended.** The coordinates are a city-level location that the user's public GitHub profile and timezone already imply. Zero disruption |
| (b) `git filter-repo` the 4 commits and force-push | Breaks every existing clone and every SHA reference, including any pinned in docs or CI elsewhere. Buys removal of data that is already mirrored by forks, caches and the GitHub events API |

Forward fix either way:

| Move | From | To |
|---|---|---|
| lat, lon, `TZ`, `METHOD`, `MADHAB`, city | `executable_adhd-prayer-times.sh:12-16` | `~/.config/dots-work/salah.conf` (hand-copied) |
| masjid + locality name | `create_iqamah.conf:1` | same file; the seeded conf keeps offsets only |

New `tests/lint.sh` rule **R-geo**, scoped correctly:

| Dimension | Old plan | Fixed |
|---|---|---|
| Where it scans | the render only | the render **and** the chezmoi **source** tree (`home/`), where the live file actually sits |
| What it matches | a decimal coordinate pair | that, plus `METHOD=`, `MADHAB=`, a `TZ=` naming a city, `masjid`, and the city/locality strings |
| What it proves | — | **re-introduction only.** It is not a redaction, and `[P-3a]` says so out loud |

If `salah.conf` is absent the generator refuses and `salah next` reports `degraded:["no-geo"]` —
it never falls back to a guessed city. `[P-3]`

---

## 5. Calendar

### 5.1 Source decision

| Option | Verdict |
|---|---|
| **Local ICS, hand-copied** to `~/.local/share/dots-cal/*.ics`, parsed read-only | **Recommended.** No egress, no OAuth, matches `work.conf` discipline |
| Local `cal_event` table in `private.db` for events the user adds here | **Recommended, together with the above.** This is what `Add event` writes |
| CalDAV read-only | Deferred. It would live in `dots-overview`, which §12 now puts **under** `locality.sh`. Adding an allow-list entry there is a **new `[P-n]` decision**, never an implementation detail |
| None | Rejected: the timeline stays empty and meetings cannot be anchors |

`[P-2]`

### 5.2 The writer, and the parser's limits

`dots-overview calendar` (new subcommand, in the 60 s fast cycle) merges `*.ics` files and
`private.db cal_event` rows into `calendar.json`. Python has no stdlib ICS reader, so the parse
is hand-rolled over files the user copies in — untrusted input. Stated limits:

| Rule | Value |
|---|---|
| SQL | **parameterized only**, every `cal_event` read and write. No f-string SQL anywhere in the subcommand |
| Per-file byte cap | 1 MiB; a larger file is skipped |
| Per-merge event cap | 500 `VEVENT`s; the rest are dropped with one log line |
| Malformed `VEVENT` | skipped, `degraded:["ics-parse"]` added, **never aborts the pass** that also writes `now.json` and `focus.json` |
| Fields read | `DTSTART`, `DTEND`, `SUMMARY`, `URL`, `LOCATION` only |
| `RRULE` | out of scope for PR7 — a recurring meeting is copied as separate `VEVENT`s or added locally |

`tests/calendar.sh` (new) fixtures: a truncated `.ics`, an oversized one, one with 600 events,
one with a `VEVENT` missing `DTEND`.

### 5.3 `Join` is the one outbound call this domain adds — and the URL is untrusted

`URL`/`LOCATION` are free text. A `file://`, `smb://` or handler-registered scheme passed to
`xdg-open` reaches a local handler. **Validate at the writer, not the clicker:**

```
dots-overview calendar emits  url  only when it parses as https://
                              (or http:// with a loopback host)
otherwise                     url: null
```

`Join` with `url: null` stays disabled with **"no joinable link"** — the same shape
`CalendarPanel.qml:95-101` already has. The argv-array seam in `parts/CcState.qml` is kept;
`tests/cc-ui.sh:92-93` already forbids `Qt.openUrlExternally` and string launches.

`[P-2a]` **`Join` opens a browser. That is the only outbound network call this domain adds.**
Recorded as a user decision because the never-send posture otherwise implies none.

**Key name, pinned:** the field is **`url`**. `link` is kept as a deprecated alias that
`Cal.js` reads for one release so D02:438's text does not break, and PR7 updates D02. One name
across both files. `[P-19]`

| Button | After |
|---|---|
| `Join` | `xdg-open <validated https url>` through the existing seam, same as Waiting `Open` (`WaitingPanel.qml:185`) |
| `Open calendar` | opens the CC Plan tab (`Ui.toggleCc` + tab arg), not an external app |
| `Add event` | writes a `cal_event` row via one argv call to the `timetrack` binary; never touches an ICS file or a remote |
| Events → anchors | `hard = true` when the event has a validated URL or `worked`; otherwise soft |

With neither ICS nor local rows the timeline says **"Prayers only — no calendar source yet"**,
never "Nothing scheduled".

---

## 6. Detour states

### 6.1 PR0 — the version that needs nothing

The user's two loudest complaints are fixed here, with **no new table, no plan, no registry**.

| Change | File:line today | PR0 |
|---|---|---|
| `DETOUR_SEC = 120` fires on a two-minute trip to a browser | `Moments.js:85` | **300** |
| Detour nags while every agent advances | `Moments.js:129-143` reads no agent data | suppressed when `advancing >= 1 && blocked == 0` |
| Agent facts have no path into `Moments.js` | — | `now.json.agents{advancing,blocked,idle,known}`, computed in `nowstate.build()` from the herdr snapshot it already receives, using **`herdr.waiting()` as-is** (`herdr.py:66-71`) — §6.3 keeps that regex as the documented fallback anyway, so it suffices here |
| Bar shows `started[-1]` only | `nowstate.py:127-130` | `now.json.tasks[]` from the list that function **already sorts**; 3 chips + `+N` in the bar |

**Degraded rule, inverted from the first draft:** `known:false` (registry absent, herdr down)
**keeps the suppression**, with a dim "agents unknown" marker. It must never re-enable the nag.
Re-enabling it on missing data is how the complaint was born, and on a box without the factory
daemon the first draft fixed nothing at all.

PR0 ships `detour2()` as a pure function beside today's `detour()`, keeping the 180 s stale
guard; today's fixtures (`tst_moments.qml:61-75,166-181`) must still pass unchanged.

### 6.2 The full state machine (PR2 upgrades PR0's source)

| State | Entry condition | Bar | Nags? |
|---|---|---|---|
| `ON_TASK` | a block is `active` and focus is on home | `T00899 ruleset eval` · `23:14 → Asr` | no |
| `FREE_WINDOW` | `advancing >= 1` **and** `blocked == 0` **and** no block due **and** no hard anchor within `lead` | `Free 12m · 3 agents working` + `pick one` | **no** |
| `FORCED` | a salah span or an interrupt block is active | `Salah · Asr in 12m` | no (countdown only) |
| `DRIFT` | a task is declared, not `FREE_WINDOW`, and either no block is active or focus is off-home ≥ `DRIFT_SEC` | `Detour 7m · back to T00899` | yes, and **only** here |

**`OFF` is deleted.** It contradicted §11's "never a blank day": if the fallback day always
fires, `OFF` is unreachable; if `OFF` fires, the bar carries a standing "plan the day" nag —
the exact guilt §1 rejects. The fallback wins. The one case that reaches no state at all is
`plan.enabled = false` (§9.7), where the bar text is **empty**, not an instruction.

```
ON_TASK ──block ends──► FREE_WINDOW (agents advancing) │ fallback day (none)
ON_TASK ──off-home ≥ DRIFT_SEC──► DRIFT
FREE_WINDOW ──any agent blocked──► DRIFT + toast + return card
FREE_WINDOW ──block due / anchor within lead──► ON_TASK | FORCED
any ──salah span starts──► FORCED ──span ends──► previous state
DRIFT ──back on home or block start──► ON_TASK
```

`detour2(doc, day, nowSec, fs)` stays a **pure function in `Moments.js`**; QML decides nothing.

### 6.3 Collapsing the three blocked-agent detectors (PR2)

| Consumer | Today | After |
|---|---|---|
| `herdr.py:66-71` `waiting()` | own rule | reads the registry's `status`; **the regex rule stays as the documented fallback** when the registry is down |
| `attention.py:102` | own `waiting: True` | same source |
| `clockd.py:320-324` | own `blocked` → 90 s grace | keeps its **GRACE machine** (payroll-relevant, must stay in timetrack) but takes the `blocked` fact from the registry's event stream instead of a second regex |
| `Queue.js:132` | `it.waiting` | unchanged — it reads the feed, which now has one source |

One source, three consumers, no copied regex. `clock_state.py` is untouched: payroll logic with
its own `tests/clock-state.sh`. **Honest agent status** (X01 s8): an agent counts as `working`
only while a run row is open (`runs.ended IS NULL`); otherwise it is `blocked`, `review` or
`idle`, never "working". Without that, `FREE_WINDOW` would latch forever. `[P-5]`, `[P-6]`

### 6.4 What `FREE_WINDOW` offers — sourced from data that exists

The first draft invented all four filters. Verified: the Taskwarrior UDA is
`uda.estimate.type=duration` (`home/create_dot_taskrc:6-7`) — named `estimate`, not `est`, and
a duration UDA does not compare as an integer. The tags that exist are `+today` and `+next`
(urgency coefficients, `create_dot_taskrc:43-44`) and `+capture`. `mirror.json` has no
`+review` tag; it has `state` + `reviewedAt` (`docs/contracts/mirror.schema.json:33,57`).

`day.json.idle[]`, rebuilt on the 60 s cycle, max 5 rows:

| Source | Filter that exists today | Tag |
|---|---|---|
| `mirror.json` | rows with an open `state` and `reviewedAt: null` | `review` |
| `block` | `state='moved'` today | `moved` |
| Taskwarrior | `report.today.filter` = `+today status:pending` (`create_dot_taskrc:50`), shortest `estimate` first | `today` |
| Taskwarrior | `+capture` | `capture` |

Ordered: `review` first (someone is blocked on it), then `moved`, then `today`, then `capture`.
One keypress starts a `gap` block on the chosen row. "Rest" is always the last row and starts
nothing.

**Never an empty "pick one".** With zero rows the surface shows **"nothing queued · Rest"** —
never a header above an empty list. If `+quick` / `+learn` tags are wanted later, **seeding them
is a step of the PR that first filters on them**, never an assumed precondition.

**Does FREE_WINDOW time count as worked?** Today it does: agents advancing keeps the clock
`RUNNING` (`clock_state.py:20-24`). This design does not change that. It records a `free` block
so the Time tab can show the split "agent-covered" vs "human-attended" — the attribution
`clock_state.py` already records and never merges. `[P-5]`

---

## 7. The bar and the now-surface

### 7.1 Chips (PR0)

| Rule | Value |
|---|---|
| Chip count | 3, then `+N` (`+2 more`) |
| Order | focused first, then `blocked` agents, then most recently started |
| Per-chip text | `<SHORT-ID> <first 3 words>` |
| Width budget | the existing 170 px total (`TaskText.qml:23-26`) split across visible chips, min 56 px each; a chip that cannot reach 56 px joins `+N` |
| Under 48 px total | all chips hidden, as today (`BarView.qml:74-78`) |
| Click | `Ui` only — focus that pane. **No exec in the bar** (`bar-ui.sh:102`) |

### 7.2 Block countdown and NEXT (PR5)

| Surface | Content |
|---|---|
| Countdown chip | `MM:SS` computed locally from `endsAt` (§3.2); tooltip `ends 17:00 · Asr iqamah 17:15`; amber inside T-10, stronger inside T-2 |
| NEXT card | in the clock popover and the CC Plan tab: next block or anchor, `startsAt`, and `why` |
| Per-state bar text | §6.2 table |
| Coverage | **never in the bar**, in any form (§8.2) |
| `bar-ui.sh` scenes | `tasks-1`, `tasks-3`, `tasks-5-overflow`, `free-window`, `free-window-unknown`, `forced-salah`, `drift`, `no-plan`, `plan-disabled`, `narrow-170`, `countdown-t10`, `countdown-t2` |

`FocusChip.qml` reads `now.json.block` **only** in PR5; the `focus` fallback is deleted in the
same PR, with a grep assertion in `tests/nowstate.sh`. One state to reason about, not two.

---

## 8. Week layout

### 8.1 The algorithm (ordered, deterministic, pure)

```
1. windows    per day: expected session span
              (day_class + login habit + typical logout from work_session history)
2. anchors    salah spans (pair-merged) → jumuah on Friday
              meetings from calendar.json → logout
3. reserve    one block per day, reserve_pct of plannable (default 15%, min 45 min),
              placed in the day's second-largest gap, release_hour default 16:00
4. objectives 3-5 for the week, each with target minutes  → plan.objectives
5. expand     objective → tasks (D07 ids) → blocks;  est = max(task_est, 30) * pad(kind)
6. fit        longest first; block.end = min(est_end, window_end, anchor_start - lead);
              > 90 min splits with a resume_note; what does not fit → state 'moved' + reason
7. propose    plan.state = 'proposed'; the user sees judgement calls
8. freeze     blocks inside the freeze horizon (§8.2a) become 'frozen';
              every later day keeps only its objectives + a day minute budget
```

Windows, not slots: a block carries `start_unix`/`end_unix` plus the window it may slide inside.
A slip moves a block inside its window without re-running steps 1-6.

**Re-plan runs only**: on tap, at `replan_hour` (default 08:00), and at session start. Never
continuously. That is the Motion failure mode X05 s8 names explicitly. `[P-8]`

### 8.2 Coverage is a planning aid, not a metric to satisfy

```
plannable = session_minutes - anchor_minutes
planned   = focus_minutes + reserve_minutes
pct       = planned / plannable
```

| Where | Rule |
|---|---|
| Weekly planning screen (8b) | the **only** place a percentage is rendered. Fill-only bar, 80-90% band marked |
| Plan tab 8a **week strip** | **7 day cells, read-only**: `n blocks` · `objectives only` · anchors · reserve set/spent. **Never a percentage, never a fill bar.** The 80-90% number is invisible until 8b, **by design** — `[P-15]`'s second option brings it forward |
| `day.json` day surface | **no `coverage` key at all** (§3.3) |
| Bar | never |
| Notifications | never |
| Over 90% | header reads "over-packed — 2 blocks have no slack", not a red error |
| Under 80% | "3 h unplanned on Thursday" with **"add one block"** — singular. Never "fill it" |

For an ADHD user a number on the day surface converts a planning aid into a compliance metric,
and every under-filled day becomes a prompt to fill it — which is how 100% fill happens, the
thing §1 forbids.

Overflow is never silent: `week.moved[]` renders as `T00899 moved because Thursday has Jumuah`.

### 8.2a The estimate feedback loop, and the freeze horizon

`est = max(task_est, 30) * pad` with `pad` fixed at 1.5 made nearly every block 45 minutes,
because most tasks carry no estimate. `block.actual_min` was stored and never read. A plan wrong
every day stops being an anchor and becomes a dashboard.

| Mechanism | Rule |
|---|---|
| `pad(kind)` | **median** of `actual_min / est_min` over closed blocks of that `kind`, from `block_event` history. Floor **1.0** (never predict faster than estimated). Median, not mean, so one 6-hour block does not move it |
| Surfaced | one line in the weekly review (8b): `focus blocks run 1.3x their estimate (27 samples)` |
| Cold start | until **≥ 20 samples** exist for a kind, `pad = 1.5` as today |
| **Freeze horizon** | while total samples < 20: freeze **only the next 3 days**. Days 4-7 carry objectives and a **day-level minute budget**, no blocks |
| After 20 samples | the horizon widens to the week, configurable in `habits.toml` |

`tests/plan.sh` vectors: pad maths from a fixture history (including the floor, and a kind with
3 samples); the 3-day horizon; the widening at exactly 20 samples; `plan.objectives` carrying
days 4-7 with a budget and zero blocks.

> **Plain consequence, stated as its own decision `[P-21]` (rev 3, critic gap).** The brief asks
> for "80-90% of every week already laid out". Under this rule, for the first ~2-4 weeks (until 20
> closed blocks exist) only **days 1-3 carry blocks**; days 4-7 carry objectives and a minute
> budget. "Laid out" therefore means *budgeted*, not *blocked*, for days 4-7 at first. The week
> strip (8a) shows those days with a `~` glyph and the budget, never an empty cell. The
> alternative — freeze all 7 days from day one at `pad = 1.5` — gives the literal ask and a plan
> that is wrong every afternoon until `pad` is measured, which §8.2a's first paragraph is about.

### 8.3 Decay — what happens to Wed-Fri when Tuesday overruns

The headline ask of the brief is a pre-laid week. A pre-laid week with no decay rule is quietly
wrong from day two, which is worse than an empty one. The rule, in full:

| Situation | Behaviour |
|---|---|
| A block is unfinished at day end | at the **08:00 re-plan** it rolls forward into the **next day only** |
| Where it may land | the next day's `gap` capacity plus its **unused** `reserve` minutes. Nothing else |
| If that does not fit | it tries the following day's gap+reserve, once |
| If the week's remaining plannable minutes cannot absorb it | it goes to `week.moved[]` with `reason: "week overflow"`, visible in the brief and the week grid |
| **Thu/Fri blocks** | **never moved by an overrun.** A frozen future block is an anchor; silently reshuffling it is what makes a plan untrustworthy |
| What does carry forward | **objectives**, and only objectives: their `target_min` shortfall shows against a shrinking week |
| Reserve | an overrun may consume *unused* reserve capacity of the next day; it may never consume a reserve already spent, and never two days' reserves |
| Silence | never. Every roll writes a `move` `block_event` with its reason, and every overflow renders |

`tests/plan.sh` vector `week-overflow`: a Tuesday with 3 h of unfinished blocks, a Wednesday
with 1 h of gap and 45 min of unused reserve, a frozen Thursday. Asserts: 1 h 45 lands on
Wednesday, the remaining 1 h 15 is in `week.moved[]` with `reason: "week overflow"`, **no
Thursday block moved**, and the Thursday objective's shortfall is visible.

---

## 9. Rituals, return and safeguards

### 9.1 Start-of-day brief (target 90 s, ceiling 3 min) — PR8a

Fires on `work_session` open (day = login→logout, memory `day-is-a-session`), as a CC Plan tab
pane, not a modal.

| Line | Source |
|---|---|
| Top 3 outcomes today | `plan.objectives`, highest remaining `target_min - done_min` |
| Today's blocks, in order, with their anchors | `day.json.blocks` |
| Salah anchors, with `ends` | `day.json.anchors` (confidence shown when `projected`) |
| Reserve block, and its release hour | `day.json.reserve` |
| What moved from yesterday | `block.state='moved'` + `week.moved[]` |
| **Week objectives, one line** | `plan.objectives`: `3 objectives · 2 on track · 1 behind (Thu)` — target vs done minutes, **no bar** (bars are 8b) |
| **Week strip, read-only** | 7 cells from `day.json.week`: blocks / objectives-only / anchors / reserve; **no percentage** (§8.2) |

Keys: `Enter` accept as-is · `e` edit · `r` re-plan · `Esc` later (re-offered once, at
`replan_hour`). XP for accepting, XP for editing, never for skipping — never negative.

### 9.2 Shutdown ritual at logout — PR9

One screen: rate the day 1-5 (one key), roll unfinished blocks per §8.3 (`Enter` rolls all,
`space` per block), one optional line into `day_note`. Writes `day_review`. A logout never
waits on it.

### 9.3 Return card — reconstructed, never prompted

The first draft prompted for a resume note **on every `leave`** with an 8 s timeout. `leave`
fires on workspace switches and unlocks. A timed prompt on every exit is an interruption tax
that trains a dismiss reflex — the same reason today's notification panel is unusable.

**Never prompt on exit.** The note is written **on return**, reconstructed from data that
already exists:

| Item | Source |
|---|---|
| "You were on X" | `block.task_ref` + `block.trigger_line` |
| "step N" | last `block_event` before the `leave` |
| "Agents did Y" | registry `runs` closed since `leave`, one line each from `sessions.last_message` (≤ 200 chars, conventions §7.3) — §9.3 already did this for this line |
| Elapsed | `now - leave.ts` |
| Optional edit | a one-line field **on the return card itself**, where the user already chose to look. Empty allowed, never required |
| Actions | `Back` (today's `dots-jump` path), `New note`, `Dismiss` |

Triggers: unlock, workspace switch away-and-back, `Super+Alt+B`.
Renders in `ReturnPanel.qml` — the file exists and is simply **not instantiated** today
(`shell.qml:70` has only `QuickCapture`).

### 9.3a `trigger_line` has an author

It appeared in the `block` table, in `day.json` and on the return card, with no section saying
who writes it. Either the user types one per block (a typing tax that kills the plan ritual) or
the column is dead forever. Specified:

| Rule | Detail |
|---|---|
| Written | at **propose** time (§8.1 step 7), by the planner |
| How | a local model (`llm`, constraint 6) over the task's next step: one imperative clause, ≤ 60 chars |
| Deterministic check | length cap enforced in code; newlines stripped; **rejected** if it contains a URL, a path separator or a backtick — rejection means empty, not retry |
| Never | prompted from the user. Not at plan time, not at block start |
| Empty | allowed and common. The `day.json.now.trigger` key is omitted and the return-card line is **not rendered** when empty |
| If `llm` is unavailable | empty, silently. No degraded flag — this is decoration, not data |

### 9.4 Time-blind safeguards, and where they render before D01 exists

| Safeguard | Behaviour |
|---|---|
| T-10 | `day.json.warn.tier = "t10"`, text `10 min left · Asr iqamah 17:15` |
| T-2 | `tier = "t2"`, same text pattern, stronger tone |
| Anchor moved earlier | `block.end := anchor.start - lead`; one `shrink` `block_event`; one toast `block ends 12 min earlier — Asr moved` |
| Block end | countdown to zero, then the block goes `done` and the NEXT card appears. **No hard kill, no lock** |
| **Fallback renderer** | **until D01 lands, both tiers render in the bar countdown chip** (§7.2 already has amber/stronger tones and the `countdown-t10` / `countdown-t2` scenes) **and nowhere else** |
| Once D01 lands | D01 renders them as a focus-pass tier; D03 keeps setting `warn` and the bar keeps its tones |

The fallback is named so the safeguard is never only a JSON key that nothing draws. A time-blind
user getting no warning at all is the failure this guards against.

### 9.5 Interrupt lane — agents propose, a keypress consumes

| Entry | Call | Writes |
|---|---|---|
| Concierge `intent=interrupt` (D08) — **an agent** | `timetrack plan interrupt --propose --ref <id> --why <text>` | **one `block` row with `state='proposed'` and one `propose` `block_event`. Nothing else** |
| Waiting problem row (`CcState.qml`) — **a human keypress** | `timetrack plan interrupt --consume --block <id>` | `block.state='consumed'`, a `reserve_use` row, the what-moves-out proposal |
| Manual (CC Plan tab, keybind) — **a human keypress** | same | same |

`[P-14]` **An agent may never consume the reserve.** The old design let D08 reach
`plan interrupt` directly, which consumed the day's reserve block and wrote a `reserve_use`
row unattended; "nothing moves without a keypress" covered the *what-moves-out* proposal, not
the consumption itself. This crosses memory rule `design-changes-need-approval`. Split into two
verbs, and `--consume` refuses when stdin is not a tty and no CC seam token is present.

`tests/plan.sh` vector: `--propose` run twice mutates **no** `reserve_use` row and **no**
`block.state` other than creating `proposed` rows.

Behaviour on consume: it takes the day's `reserve`; if the reserve is already spent it proposes
**what moves out** — the lowest-priority planned block whose duration covers the need — showing
`moved because CEO task T00912`. XP **bonus** for handling it, never a penalty (X05 s5 rule 6).

§10's `session open → plan day if none frozen` also runs unattended; it may write `proposed`
plans only. A `frozen` plan requires a keypress.

### 9.6 Objectives, XP, review

Tree: `week objective → block → task`. Two levels, not four — nothing in the system sources a
quarterly or monthly goal, so those levels would sit empty while every query, UI and test
carried them. `parent_id` stays nullable for later. The **monthly review is cut**; prediction
tuning is D06's.

Progress bars **fill only**; a missed week leaves the bar where it was.

| XP | When |
|---|---|
| +start | a block goes `active` (rewards initiation) |
| +accept | the morning brief is accepted or edited |
| +shutdown | the ritual is completed |
| +reserve | an interrupt handled inside the reserve |
| decay / reset / streak loss | **never**; `xp_event` is append-only |
| master off | one switch in CC Settings hides all of it |

Weekly review (8b, deferred): last week's coverage, objective bars, the `pad` line (§8.2a),
D06's variance report, moved list → pick next week's 3-5 objectives → propose → freeze.

Objectives are **visible from 8a**: one line in the brief (§9.1) and the `objectives only` cells
of the week strip. Bars, the review and the v13 `goal` table wait for 8b. So "those goals and
targets should also be tracked" is tracked (written by `D03-3`, read by `D03-8a`) before it is
*reviewed* (8b).

### 9.7 One off switch for the whole planner

`§9.6` gave XP a master switch; nothing turned the **plan layer** off. §11's degraded paths each
reduce to today's behaviour, so the capability existed but was reachable only by breaking
something. For ADHD tooling a visible exit is what makes trying it safe.

`~/.config/timetrack/habits.toml` (PR3 creates the file anyway):

```toml
[plan]
enabled = false
```

When false:

| Surface | Behaviour |
|---|---|
| Projection | no blocks projected; `day.json` is written with `enabled:false` and **omits** `now`, `next`, `blocks`, `week`, `reserve`, `idle` |
| Bar | falls back to `now.json.task` + `focus` — §11's "day.json missing" path, i.e. **exactly today** |
| Brief / shutdown ritual / warn tiers | none fire |
| Detour | PR0's suppression and the 300 s `DRIFT_SEC` **still apply** — they are not part of the plan layer |
| Data | `plan`/`block` rows are kept, never deleted. Flipping back to `true` resumes |

`tests/plan.sh` vector `plan-disabled`: asserts the omitted keys, the bar fallback scene, and
that no `block` row is written while disabled.

### 9.8 The `Super+A` block picker — `[P-17]`

`D10 §1.2` (`:61`) and `D10 §5.2` (`:327`) assign D03 the replacement for `adhd-block-pick.sh`:
"QS block picker, `qs -c dots ipc call dots.plan pick`". The brief's own words are *"remove all
otter menus and custom terminal menus… don't want to have their keybinds even"*. The first draft
silently kept the fzf UI, which contradicts both.

| Option | Verdict |
|---|---|
| **(a) PR10 ships the QS picker + a `dots.plan` IPC target** | **Recommended.** It is what D10 and the brief both say. `lint.sh:91-95` R-grab reserves `stay_focused` for `dots.block`, so the IPC and window name must be **`dots.plan`**, never `dots.block` |
| (b) the fzf picker survives | Then **D10 must drop its row** and the brief's "no custom terminal menus" gets an explicit exception. Record it, do not assume it |

---

### 9.9 Blocking prompts stay inside `budget.py` — reconciled against `research/L10 §2`

`timetrack/budget.py:17-18` allows **2 blocking panels an hour, 8 a day**; `salah` and `away`
are exempt; over budget a prompt degrades to a toast and stays queued in `prompt_log`
(L10 §2, "WORKS"). Rev 2 added surfaces without saying which of them are prompts. Classified:

| D03 surface | Blocking panel? | Budget |
|---|---|---|
| Login brief (§9.1) | no — a CC Plan tab pane | not a prompt; never calls `take()` |
| T-10 / T-2 (§9.4) | no — bar chip tones, then a D01 toast | not a prompt |
| Detour nag (PR0 removes it) · detour v2 (§6.2) | toasts only | not a prompt |
| Return card (§9.3) | no — a card, reconstructed | not a prompt |
| Interrupt `--consume` what-moves-out (§9.5) | opened by a human keypress | not a prompt |
| **Shutdown ritual (§9.2)** | **yes** — one panel at logout | `budget.take("shutdown")`; over budget ⇒ toast, §8.3 roll-forward runs unprompted, the rating is skipped |
| **Brief re-offer at `replan_hour`** (§9.1 `Esc` later) | **yes** | `budget.take("brief")`; over budget ⇒ silent, the brief stays in the tab |

Rule: D03 adds **at most two blocking kinds**, both through `take()`, both reaped by the
existing `timetrack-deadman.timer` (L10 §2). `tests/plan.sh` grep: no D03 module opens a panel
class without a `budget.take` call in the same function. D01's toasts and cards are not blocking
panels and never touch `prompt_log` (D01 §15).

## 10. What runs when

| Trigger | Runs | Writes |
|---|---|---|
| session open | morning brief; `plan day` **proposal** if none frozen (never auto-freeze, §9.5) | `plan`, `block(proposed)` |
| `replan_hour` (08:00) | re-plan proposal if the day is not frozen; **§8.3 roll-forward and overflow** | `plan.state='proposed'`, `block_event(move)`, `week.moved[]` |
| `dots-overview-fast.timer` 60 s | project `day.json`, `now.json`, `focus.json`; refresh `calendar.json` | state files only |
| block start/stop/extend | `timetrack plan block …` writes `private.db`, then **invokes** `dots-overview project --once` | `block`, `block_event`; the state files are written by dots-overview (§3.2) |
| anchor change (conf reload, ICS change) | re-fit **today only**; shrink, never re-plan the week | `block.end`, `block_event` |
| salah span start/end | `FORCED` enter/exit | `day.json.state` |
| registry agent event | `FREE_WINDOW`/`DRIFT` re-evaluation | `now.json`, `day.json` |
| session close | shutdown ritual | `day_review`, roll-forward queue |
| Sunday or on tap | weekly review (8b) | `plan` (week), `plan.objectives` |

Nothing here is a new daemon. The 60 s fast cycle and the existing timers carry all of it.

---

## 11. Failure and degraded modes

| Failure | Behaviour |
|---|---|
| `prayer-times.conf` stale (header date ≠ today) | cached rows still bound blocks, `degraded:["salah-stale"]`, dim dot, **and no auto-qaza** (§4.3) |
| `salah.conf` (geo) absent | generator refuses, `degraded:["no-geo"]`, no guessed city; anchors fall back to the last good conf |
| days 2-7 projected | `confidence:"projected"`, `anchor.hard=false`, labelled (§4.4) |
| registry / herdr down | `agents.known=false` → **FREE_WINDOW suppression is KEPT**, with a dim "agents unknown" marker. It never re-enables the nag (§6.1) |
| no calendar source | prayers-only anchors; timeline says so; `Add event` still works (local rows) |
| malformed / oversized `.ics` | skipped, `degraded:["ics-parse"]`, the pass completes (§5.2) |
| event URL not `https` | `url: null`, `Join` disabled with "no joinable link" (§5.3) |
| `private.db` locked | `busy_timeout=5000` (`local:b2690e`), then keep the last projection and mark `stale:true` with its age; a plan read never blocks a shell |
| no plan for today | **fallback day**: anchors + reserve + top 3 refs by age, labelled `auto · not frozen`. Never a blank day |
| `day.json` missing | bar falls back to `now.json.task` + `focus`, i.e. today's behaviour |
| `plan.enabled = false` | the same collapse, deliberately (§9.7) |
| a block's task is gone | block goes `skipped` with `moved_reason='task gone'`, the NEXT card advances |
| conflicting anchors | the harder one wins (`salah` > `meeting` > `logout`); the loser becomes soft and is logged |
| `llm` unavailable | `trigger_line` empty, no flag (§9.3a) |

> The planner is allowed to be wrong. It is not allowed to be in the way.

---

## 12. Tests, all local

| Suite | New? | Covers |
|---|---|---|
| `tests/plan.sh` | NEW | migration up/no-op/down (§3.1a); layout vectors (anchors-first, pair merge, split > 90, moved reasons); `block_end <= iqamah - lead` for `computed` anchors; reserve placement and release; **`week-overflow` (§8.3)**; **pad maths + the 3-day freeze horizon (§8.2a)**; **`--propose` mutates no reserve (§9.5)**; **`plan-disabled` collapse (§9.7)**; idempotent re-plan; **validates every emitted `day.json` against `day.schema.json`** with a stdlib checker. Render-free → **parallel lane**, not `all.sh:73` |
| `tests/salah.sh` | extend | `salah next --json` and `salah week --json` against the `_now/_conf/_adhan` seams (`salah.py:33-35`); Jumuah line; `prayed` suppressing a span; **stale conf → `confDay`/`stale` + no auto-qaza (§4.3)**; **`confidence` computed vs projected (§4.4)** |
| `tests/nowstate.sh` | NEW | `build()` with 0/1/3/5 started tasks; `tasks[]` and `agents` additive with `task` unchanged; `focus_from_block()`; **grep: no `DEFAULT_MIN`, no `start\|stop\|break` argv, no `focus` fallback in `FocusChip.qml`**; the `~/.cache/focus` drain (§3.2); `salahWindow` emission. Shaped like `tests/report.sh` (real CLI, scratch dirs, dead proxy) |
| `tests/calendar.sh` | NEW | ICS caps and malformed-file degradation (§5.2); URL scheme allow-list (§5.3); `cal_event` parameterized SQL (grep for f-string SQL); `url`/`link` alias |
| `tests/moments-ui.sh` | extend | `detour2` fixtures per state; **today's fixtures at `:61-75,166-181` still pass**; `known:false` keeps suppression; `ReturnPanel`/`ReturnChip` instantiated; **grep: no resume prompt on `leave`** |
| `tests/bar-ui.sh` | extend | the 12 scenes in §7.2; the no-exec rule (`:102`) still green; 170 px clipping with 1/3/5 chips; **grep: no percentage string in any bar scene** |
| `tests/cc-ui.sh` | extend | 8a scenes: brief, today's ordered list, NEXT card, interrupt proposal; new icons in `parts/CcIcons.qml`; any new binary added to the exec-stub loop at `:116` |
| `tests/locality.sh` | **extend, two scoped packages** | see §12.1 |
| `tests/lint.sh` | extend | **R-geo** (§4.5): the render **and** `home/`; coordinate pair, `METHOD=`, `MADHAB=`, city-bearing `TZ=`, `masjid`, locality strings. **R-audit** (§0): fail if anything under `.audit/` is tracked |
| `tests/expected-targets.txt` | extend | one line per new rendered file |
| `docs/shell/specs/cc-plan.md` | NEW file | `cc.md` is at its cap — `wc -l` is **60**, `cc-ui.sh:111` asserts `-le 60`. **Zero budget, not 14 lines.** `00-conventions.md:550` claims "14 left" and plans the Agents-panel spec against that phantom budget; that file must be corrected (§15) |

### 12.1 How `locality.sh` grows — stated, because the rules differ

The suite scans only `nix/pkgs/timetrack/timetrack` and `executable_timetrack-*` today
(`:9-11`). This design moves plan data into `private.db` and projects it through
**`dots-overview`**, which has **no locality gate at all** and is the package §5.1 nominates to
host a future CalDAV client. So:

| Scope | Rules |
|---|---|
| `nix/pkgs/timetrack/timetrack` (existing) | **unchanged**, exactly as `:14-30` has them — plus the new grep: no write to the dots-overview state dir (§3.2), and no `plan`/`block`/`anchor` row reaching `work.db` |
| `nix/pkgs/dots-overview` (**new second scope, own rule set**) | loopback-only URL literals (aw-server on loopback is legitimate and expected here, unlike in timetrack); no network-client imports; `socket.socket` only with `AF_UNIX`; and **no `block`/`plan`/`objective`/`reserve_use` field name written to any path outside `~/.local/state/dots-overview/`** |

Widening `pkg` in place would change what the existing timetrack rules assert, so it is a second
scope with its own loop, not a bigger glob. **Extending this suite is a precondition of PR5**,
the first PR that makes dots-overview read plan data.

Fixtures stay generic (`TASK-0000-00000`, `proj-a`, a fake `prayer-times.conf` with invented
times) — public repo, constraint 1.

---

## 13. PR breakdown

### 13.1 Order and scope

`D03-0` is first because the user's two loudest complaints land there, with no new table and no
registry. The state machine (`D03-2`) comes **before** the plan store, so the detour is correct
whether or not a plan ever exists.

| # | PR | D12 id | Scope | Depends |
|---|---|---|---|---|
| **0** | `D03-0 free window + task chips` | `P1`, `P11` | `DRIFT_SEC` 300; suppress the nag from `herdr.waiting()` + `attention.py` as they are; `now.json.tasks[]` + `agents`; 3 chips + `+N`; `known:false` keeps suppression | **—** |
| 1 | `D03-1 salah typed API + geo` | `P12` NEW | `salah next/week --json`, one parser, header/`stale` parse (§4.3), `confidence` (§4.4), `--days N` on the generator `[P-18]`, geo → `salah.conf`, R-geo + R-audit lint | — |
| 2 | `D03-2 detour v2` | `P1b` NEW | `detour2` per §6.2, registry status consumer, one blocked-agent source, `day.json.idle[]` from existing filters (§6.4), moments fixtures | 0 |
| 3 | `D03-3 plan store + layout engine` | `P2` | v10 **4 tables** `[P-13]`, migration safety §3.1a, `habits.toml` + `plan.enabled` (§9.7), `timetrack plan` CLI, pure layout module, §8.2a pad + horizon, §8.3 decay, `tests/plan.sh` | 1, `local:b2690e` |
| 4 | `D03-4 one focus engine` | `P3` | delete `DEFAULT_MIN` and the `start/stop/break` argv, `focus.json` as projection, `~/.cache/focus` drain, `adhd-focus.sh` + `adhd-block-pick.sh` repointed, `tests/nowstate.sh` | 3 |
| 5 | `D03-5 now-surface + day.json` | `P2a` NEW | `day.schema.json` (one contract, §3.3), the projection writer, `now.json.block` + `salahWindow`, countdown, NEXT, `FocusChip` fallback deleted, **`locality.sh` second scope (§12.1)** | 4 |
| 6 | `D03-6 return + resume` | `P5`, `P6` | instantiate `ReturnChip`/`ReturnPanel`/`HandedCard`, reconstructed note on return (§9.3), `trigger_line` author (§9.3a), `Super+Alt+B`. **`HandedCard`'s `See what was sent` (`:87`, `usable:false`) is HIDDEN on instantiation** per hide-not-grey; D02 PR-9 restores it as `show-sent` once a `mailbox` row exists (D02 §16.1) | 5 |
| `TT-4` | `TT-4 login gap-ask` (timetrack PR4 of the month-end series, adopted here — see `[TT-4]` in §14) | — | one picker at login over `now.json.tasks[]` for untracked human minutes → `work.db clock_event actor='human'`; shares the keypress with `dots-spend est` (`D06-11`); `tests/track.sh` vector; never touches `private.db` schema | 5, PR3 (`feat-close-tab`) merged |
| 7 | `D03-7 calendar writer` | `P13` NEW | ICS reader + caps (§5.2), `cal_event` at v11, `calendar.json` writer, URL allow-list (§5.3), `url`/`link` pin, Join/Open/Add live, meetings as anchors, `tests/calendar.sh` | 3 |
| 8a | `D03-8a Plan tab: brief + list + NEXT` | `P14` NEW | brief pane (§9.1) **incl. the objectives line + the read-only 7-cell week strip (§8.2, no percentage)**, today's ordered block list, NEXT card, `specs/cc-plan.md` | 5 |
| 9 | `D03-9 interrupt + shutdown + XP` | `P7`, `P9`, `P10` | v12 tables, `--propose`/`--consume` split `[P-14]`, what-moves-out, shutdown ritual **behind `budget.take` (§9.9)**, XP | 8a |
| 10 | `D03-10 QS block picker` | `P15` NEW | QS picker + `dots.plan` IPC target (not `dots.block`), `adhd-block-pick.sh` deleted, keybind migrated `[P-17]` | 4 |
| 11 | `D03-11 Reminders edit verbs` | `P16` NEW | `RemindersTab.qml:10` says "read-only from here" (L02 §5): `d` = `task <uuid> done`, `s` = `task <uuid> modify scheduled:tomorrow`, as `verbs.json` rows through `dots-act` (D02 `[X-3]`); the prayer row stays read-only (it is D03's own anchor); 2 scenes | 5, D02-1a |
| **8b** | `D03-8b week grid + reviews` | `P4`, `P8` | **DEFERRED** — week grid, objective bars, coverage bars, weekly review, v13 `goal` tables | 8a **+ two weeks of daily use** |

### 13.2 Sizing, reconciled to D12

`[P-16]` **D12 is the source of truth for sizing.** The first draft's 955k / 41 agent-h was ~6x
`D12 §7`'s D03 table (144k / 390 agent-min / 100 human-min, verified by summing `P1`-`P11`), and
D12's phase budget and D06's limits are computed from the D12 numbers. Reconciled below on D12's
scale, with the four items D12 was missing added as new `P` ids.

| # | D12 id | tok k | agent min | human min: approve | human min: read diff |
|---|---|---|---|---|---|
| 0 | `P1`+`P11` | 18 | 45 | 5 | 5 |
| 1 | `P12` NEW | 25 | 70 | **10** (`[P-3a]` geo, `[P-18]`) | 10 |
| 2 | `P1b` NEW | 12 | 35 | 5 | 5 |
| 3 | `P2` | 30 | 90 | **20** (`[P-13]` schema review, on its own line) | 15 |
| 4 | `P3` | 20 | 55 | 5 | 5 |
| 5 | `P2a` NEW | 18 | 50 | 5 | 5 |
| 6 | `P5`+`P6` | 15 | 40 | 5 | 5 |
| 7 | `P13` NEW | 25 | 70 | **10** (`[P-2a]` browser call) | 10 |
| 8a | `P14` NEW | 24 | 65 | **15** (a new CC page) | 10 |
| 9 | `P7`+`P9`+`P10` | 26 | 65 | 10 (`[P-14]`) | 10 |
| 10 | `P15` NEW | 10 | 25 | 5 | — |
| 11 | `P16` NEW | 12 | 30 | 5 | 5 |
| **shipped** | | **245** | **640 (10.7 h)** | **100** | **85** |
| 8b | `P4`+`P8` | 35 | 95 | 15 | 15 |
| **total if 8b lands** | | **280** | **735 (12.3 h)** | **115** | **100** |

Human minutes are split because "approve the decision" and "read the diff" are different work:
PR3 asks the user to approve the store of record for their own time, and PR8a a whole new CC
page comparable to `TimePage.qml` (460 lines) plus `Metrics.js` (854).

**D12 edit — landed** (D12 §4.4 rev 3, by the master-plan pass): `P12`, `P1b`, `P2a`, `P13`,
`P14`, `P15`, `P16` are rows in D12's D03 table with these numbers and `P1` is re-sequenced as
`D03-0`. D12 §4.5 already made the lead tables the register of record, so D12's table is
ordering-only and no phase re-total is needed; the two files agree.

### 13.3 Token ceiling, deterministic check and stop rule — per PR

Shared-rules risk "runaway token spend" was unmitigated: D06 (throttling, daily/weekly limits)
appeared only as an interface and gates nothing here.

| PR | Ceiling (tok k) | Deterministic check on every local-model draft | Stop rule |
|---|---|---|---|
| 0 | 25 | `tests/moments-ui.sh` + `tests/bar-ui.sh` | halt and report at the ceiling; never continue |
| 1 | 35 | `tests/salah.sh` + `tests/lint.sh` | same |
| 2 | 20 | `tests/moments-ui.sh` | same |
| 3 | 45 | `tests/plan.sh` (migration + layout + decay vectors) | same |
| 4 | 30 | `tests/nowstate.sh` (incl. the greps) | same |
| 5 | 28 | `tests/plan.sh` schema validation + `tests/locality.sh` | same |
| 6 | 22 | `tests/moments-ui.sh` | same |
| 7 | 35 | `tests/calendar.sh` + `tests/locality.sh` | same |
| 8a | 30 | `tests/cc-ui.sh` | same |
| 9 | 38 | `tests/plan.sh` (`--propose` vector) | same |
| 10 | 15 | `tests/cc-ui.sh` + `tests/lint.sh` R-grab | same |
| 11 | 18 | `tests/cc-ui.sh` + `tests/act-verbs.sh` | same |

Rule in words: **no local-model output reaches a commit until the suite named on its row passes
on it.** `llm sum` on any command output over ~200 lines; `llm` for PR bodies and spec prose.

`[P-16]` also covers ordering: **either** `D03-3` lands after D06's limit enforcement, **or**
the user accepts that D03 runs un-throttled with these per-PR ceilings and their stop rule as
the only control. Recommended: the second, because D03-0 through D03-2 are 50k total and should
not wait on D06.

---

## 14. Decisions table

Recommended option first. Nothing is applied without approval.

| # | Decision | Options | Recommend |
|---|---|---|---|
| `[P-1]` | One focus engine | **`block` is the store, `focus.json` a projection, `adhd-focus.sh` a thin caller, 25-min default and the old argv deleted (not shimmed)** · keep two timers | one store, one writer per file — the drift is the bug |
| `[P-2]` | Calendar source | **local ICS hand-copied + local `cal_event`** · CalDAV later (a new `[P-n]`, in dots-overview, under the new locality scope) · none | no egress, no OAuth, `Add event` becomes real |
| `[P-2a]` | **NEW — `Join` opens a browser** | **accept: this is the one outbound call D03 adds; URL validated at the writer to `https` (or loopback `http`), else disabled** · no Join button at all | the never-send posture implies zero outbound calls, so this needs saying |
| `[P-3]` | Salah geo and Jumuah | **move lat/lon/city/masjid/`METHOD`/`MADHAB`/`TZ` to `~/.config/dots-work/salah.conf`, add R-geo over render **and** source, add a `Jumuah` weekday line** · leave as is | the public repo names a masjid and holds exact coordinates today |
| `[P-3a]` | **NEW — the geo already in 4 commits of public history** | **(a) accept and document; strip forward only; R-geo prevents re-introduction, it is not a redaction** · (b) `git filter-repo` + force-push | (b) breaks every clone and every SHA to un-publish data that forks and the events API already mirror |
| `[P-4]` | The default numbers | **lead 15 · after 25 · pair 45 · reserve 15% (min 45) · release 16:00 · replan 08:00 · min block 25 · split over 90 · chips 3 · `DRIFT_SEC` 300 · `pad` floor 1.0 · freeze horizon 3 days until 20 samples** · other values | every one is config; these are starting values, tuned from actuals |
| `[P-5]` | `FREE_WINDOW` and worked time | **state exists, suppresses the nag, offers ≤ 5 rows, still counts as worked, shown split as agent-covered** · suppress but stop the clock · no such state | the clock already runs while agents advance; honesty is in the split |
| `[P-6]` | Blocked-agent detection | **registry is the one source; `herdr.py`'s regex stays the documented fallback and is what PR0 uses; `clockd` keeps its grace machine** · leave three detectors | three rules disagreeing is why the bar lies |
| `[P-7]` | Bar task chips | **3 chips + `+N`, `now.json.tasks[]` additive, `v` stays 1** · one chip as today · all chips | 170 px is the real constraint; 3 fits |
| `[P-8]` | Re-plan cadence | **on tap, at 08:00, and at session start** · continuous · tap only | a plan that moves under you is not an anchor |
| `[P-9]` | XP | **up-only, XP for start and shutdown, master off switch** · as memory `control-centre-decisions` already decided | already decided; recorded so the build matches |
| `[P-10]` | Block data leaves the machine | **never: ERP gets task ids and status only, no minutes, no blocks, no objectives. Enforced by the new `locality.sh` dots-overview scope, not by a comment** · ERP also gets minutes | constraint 2; the user may lift it later, explicitly |
| `[P-11]` | Salah popover buttons | **`Salah mode` → `away declare salah`; `Snooze` → align the label to the real 5 min; `Tomorrow` → `day.json.salah.days[1]`, labelled `projected` when it is** · leave stubbed | none of the three sends anything; D02 wires them |
| `[P-12]` | Objective hierarchy | **`week` only, `parent_id` nullable, monthly review cut** · the four-level `quarter → month → week` tree | nothing sources quarterly or monthly goals; those levels would sit empty in every query, UI and test |
| `[P-13]` | **NEW — store shape** | **narrow cut: v10 = `plan`, `block`, `block_event`, `anchor`; `cal_event` at v11, `reserve_use`/`day_review`/`xp_event` at v12, `goal` at v13** · all 9-13 tables at v10 | this is the store of record for the user's own time. A smaller v10 is cheaper to roll back, and nothing in PRs 0-7 reads the deferred tables |
| `[P-14]` | **NEW — can an agent spend the reserve?** | **no: agents call `interrupt --propose` only, which writes a `proposed` row and nothing else; `--consume` needs a human keypress and refuses a non-tty** · agents may consume it | memory rule `design-changes-need-approval`; an agent silently spending the day's protected hour is the worst version of this system |
| `[P-15]` | **NEW — split the Plan tab** | **8a = brief + today's ordered list + NEXT + one objectives line + a read-only 7-cell week strip with no percentage (ship it). 8b = week grid with the 80-90% band, objective bars, weekly review — deferred until 8a has two weeks of daily use and you name what is missing. Plain consequence: the 80-90% number is invisible until 8b (~Phase 5)** · ship the whole tab now, 80-90% band visible from day one (+1.6 h / +35k / +30 min) | the brief asks for sequential daily clarity and a protected reserve, not a review cadence. Four recurring rituals and a tab to tend is how good tools get abandoned |
| `[P-16]` | **NEW — sizing and throttling** | **D12 is the source of truth; D03's numbers are reconciled to it; D03 runs un-throttled with the §13.3 per-PR ceilings and stop rule rather than waiting on D06** · order `D03-3` after D06's limit enforcement | D03-0 through D03-2 are 50k total and fix the named bugs; making them wait on D06 is the wrong trade |
| `[P-17]` | **NEW — the `Super+A` picker** | **PR10 ships the QS block picker + a `dots.plan` IPC target (never `dots.block`, R-grab), fzf script deleted** · the fzf picker survives, and D10 drops its row | D10 §1.2/§5.2 assigns this to D03 and the brief says no custom terminal menus; silently keeping fzf contradicts both |
| `[P-18]` | **NEW — where `salah week` computes** | **(b) extend `adhd-prayer-times.sh --days N`; timetrack only parses** · (c) `salah week` in dots-overview · (a) `adhanpy` into timetrack | timetrack is pure stdlib on purpose and is the one package `locality.sh` statically scans |
| `[P-19]` | **NEW — cross-file key names** | **fold `salah-next.json` into `day.json.salah`; the event link key is `url` with `link` as a one-release alias; D02 §(file table) edited to match** · keep a separate `salah-next.json` and the `link` name | one contract, one writer, one suite — the whole point of §3.3 |
| `[P-20]` | `calendar_.py` rename | **rename to `dayclass.py`** · leave | it is not a calendar and now a real one exists |
| `[P-21]` | **NEW rev 3 — the freeze horizon vs "80-90% laid out"** (§8.2a) | **(a) 3-day block horizon until 20 samples; days 4-7 are objectives + a minute budget, drawn in the strip as `~ 4h` cells; widens to 7 days automatically** · (b) freeze all 7 days from day one at `pad = 1.5` — the literal ask; blocks on days 4-7 are re-laid every 08:00 and will move daily until `pad` settles · (c) 5-day horizon | (a). A full-week plan that is wrong by Wednesday trains you to ignore it; a budget per day is honest and still removes the blank page. **Blocks `D03-3`** (the layout engine implements one of these) |
| `TT-4` | **NEW rev 3 — owner for timetrack PR4 (login gap-ask)** — the brief says PR4 is not started and no plan row owned it; `[P1-12]`/D06 `[D-5]` ride on it | **D03 adopts it as `TT-4` in Phase 2: the login gap-ask (which `work_id` did the untracked human minutes belong to), one picker over today's `now.json.tasks[]`, writes `clock_event actor='human'` rows into `work.db`; same keypress sets the `S/M/L` token size (`D06-11`). Est. 1.5 h / 30k / 15 min — Fable's estimate, unreviewed** · downgrade the promise to per-day human minutes (what `attendance_day` already gives) and drop the gap-ask | the "time spent — agent and human both" ask is per task. Per-task human minutes exist today in `work.db clock_event` but only 8 ticket rows carry a human actor; the gap-ask is what fills them. Per-task agent minutes already come from `byTicket` (D07 `P6`, D05 `A2`) |

---

## 15. Interfaces

| Domain | D03 gives | D03 needs |
|---|---|---|
| D01 attention | `day.json.warn` (tiers `t10`/`t2`, anchor named), `anchors[]`, **`now.json.salahWindow` with the `mode` hint** (D01 §15, §16 #5, §8 `after this block`) | rendering of warnings and the anchor rail. **Until D01 lands, §9.4's bar-chip fallback renders both tiers** |
| D02 CC live actions | the argv surface `timetrack plan …`, `dots-overview calendar`, `day.json.salah.days[]` for `Tomorrow`, `calendar.json.url` | the `CcState.qml` seam; **two one-line edits: `salah-next.json` → `day.json.salah`, and `link` → `url`** `[P-19]` |
| conventions | consumer of `agents.json` (**conventions §6 rule 4** — there is no §6.4; the old citation was wrong) + honest status | registry `runs`/`sessions.status`, `ids.resolve`. **Correction owed:** `00-conventions.md:550` says `cc.md` "has 14 left"; `wc -l` is 60 and `cc-ui.sh:111` asserts `-le 60` — **zero**. The Agents-panel spec plan in that file is built on a phantom budget |
| D06 token economy | reserve use, block actuals, `pad` samples, coverage | "does this fit the week?", the weekly variance report. **Not a dependency of any D03 PR** — see `[P-16]` |
| D07 trackers | `task_ref` on every block | canonical task ids, estimates (`uda.estimate`, a **duration**, not an int) |
| D08 concierge | `plan interrupt --propose` **only** `[P-14]` | captured ideas (`cap_*`) and `intent=interrupt` routing |
| D10 menus removal | PR10's QS picker + `dots.plan` IPC `[P-17]` | D10 keeps its `Super+A` row; the keybind migrates in PR10 |
| D12 governance | the §13.2 reconciliation | the D12 §4.4 table edit — **landed** (`P12 P1b P2a P13 P14 P15 P16`, `P1` → `D03-0`) |
| timetrack `budget.py` (L10 §2) | two blocking kinds through `take()` (§9.9) | nothing new; `PER_HOUR`/`PER_DAY` unchanged |

---

## 16. Open and unverified

1. Typical-logout inference for step 1 of §8.1 is guesswork until `work_session` history is
   measured; until then the window ends at the weekly-target hour. **Estimate quality is no
   longer in this list** — §8.2a makes `pad` measured and the freeze horizon short until it is.
2. `habits.toml` does not exist yet (L12 s6). `[salah]` and `[plan]` land there; PR3 creates it.
3. Whether the current notification daemon honours `--wait --action` is unverified
   (`adhd-salah-nudge.sh:4-7` records that the old one hung). §9.4 therefore names the bar
   countdown chip as the renderer until D01 lands, so the safeguard is never only a JSON key.
4. Workspace/tab/pane label limits are undocumented (conventions §14.1) — the Plan tab shows
   labels but never keys on them.
5. ICS `RRULE` is out of scope for PR7 (§5.2). Flag if that proves wrong in practice.
6. `pad` needs ~20 closed blocks per kind before it means anything; that is roughly two weeks
   of use. The 3-day freeze horizon is the mitigation, not a guess.

---

## Review notes

Every blocker and major from the three reviews is fixed above. **No minor was rejected.** Two
were accepted with a stated deviation, recorded here so the deviation is visible:

1. **"Keep coverage out of `day.json`"** — accepted for the *day surface*: there is no
   `coverage` key and no percentage reaches the bar, the day pane or any notification. The
   numbers still exist in `day.json.week.days[].pct`, because the weekly planning screen (8b)
   has to read them from somewhere and a second file would undo the fold that the
   six-projection-files blocker asked for.
2. **"Extend `locality.sh` to `dots-overview`" vs "that extension cannot live where proposed"** —
   both are right, and §12.1 resolves them as **two scoped loops in one suite**: the timetrack
   rules stay byte-for-byte as they are, and `dots-overview` gets its own rule set where
   loopback aw-server traffic is legitimate. Widening the existing `pkg` glob would have changed
   what the timetrack assertions mean, which is what the second reviewer was protecting.

Two fixes could not be applied here because they are edits to files this task may not touch,
and both are carried as risks in the summary:

| Owed edit | File | Why it matters |
|---|---|---|
| `.audit/` → `.gitignore` + a new `.chezmoiignore` + lint `R-audit` | repo root | verified `?? .audit/` with no ignore match, on a public remote |
| 6 new `P` ids and a re-sequenced `P1` in the D03 table | `domains/D12-program-governance.md` | until then the two files' budgets disagree |
