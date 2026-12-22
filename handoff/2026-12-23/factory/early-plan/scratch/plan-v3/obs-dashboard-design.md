# Control Centre: the Observability page (design)

Date 2026-12-11. Design only: no QML, no Python changed.
Built from `research/30-metrics-catalog.md` (metrics `H1`–`H7`, `M01`–`M22`, records `I1`–`I11`).
Supersedes the Offload card in `cc-model-metrics-mock.md`: its "SAVED $0.99" is the
upper bound `M03`, not savings, and must not ship as a headline.

---

## TL;DR

1. **One new nav tab, "Observability"**, after Time.
   Six headline tiles, a data-health strip, two panels, an action list.
2. **Every tile has 6 states:** ok, too few, stale, partial, missing, proxy.
   A missing number names the record and the build slice that adds it.
3. **Data path:** DuckDB views over the existing JSONL/SQLite plus 6 new
   small records; one `metrics-latest.json` the page reads.
4. **First slice changes no data:** make today's report stop lying
   (upper-bound label, no mixed-unit share, "too few" states).

> On day one most tiles say MISSING. That is the honest state,
> and the page says which slice fixes each one.

---

## 1. Page at a glance

Content area 1712 × 968 px (1920 × 1080 minus the 208 px nav, 72 px header, 40 px footer).
Mock scale: 1 column ≈ 16 px, 1 row ≈ 24 px. Real text is denser.
Style: the existing pages (dark `Theme.color.bg`, `Cap` labels, `DText`
mono numbers, 1 px `outlineVariant` rules, `FocusRing` on the keyboard row).
Numbers below are illustrative, not measured.

**Full state** (all records built, week 2 of data):

```
╔═══════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║ Observability   week Mon 12-08, resets Mon 12-15 09:00 · day 5 of 7      data 7/9 ok   refreshed 14:32    ║
║                                                                                                           ║
║┌ WEEKLY LIMIT ───────────────────┐ ┌ NET SAVED ──────────────────────┐ ┌ FIRST-PASS YIELD ───────────────┐║
║│ 61%  used now     real, 3m old  │ │ +2.9 pt  of the weekly limit    │ │ 58%  landed as-is, 1st try      │║
║│ → 88% at reset   range 78–97    │ │ range +1.2 … +4.6 · 49 jobs     │ │ CI 44–72% · 27 of 46 jobs       │║
║│ burn 1.4 pt per work hour       │ │ would +4.6   overhead −1.6 pt   │ │ retry 8  esc 5  edit 4  drop 2  │║
║│ 4 wk  ▅ ▆ ▇ ▅    peak 97%       │ │ 4 wk  · · ▃ ▅    2 of 4 weeks   │ │ 4 wk  · · ▅ ▆    2 of 4 weeks   │║
║│ OK   resets Mon 09:00 (2d 19h)  │ │ OK   low bound above 0          │ │ WATCH  under the 60% target     │║
║└─────────────────────────────────┘ └─────────────────────────────────┘ └─────────────────────────────────┘║
║┌ CHEAP SHARE ────────────────────┐ ┌ OVERHEAD RATIO ─────────────────┐ ┌ YOUR MINUTES ───────────────────┐║
║│ 31%  of agent commits           │ │ 0.36  Claude spent / would      │ │ 24 min/day  on the factory      │║
║│ 27 of 87 · lines 22%            │ │ range 0.29–0.47 · 49 jobs       │ │ asks 11  review 9  fix 4        │║
║│ token-equiv 6%  (C$ basis)      │ │ spec .13  review .11  fix .12   │ │ fix-vs-do 0.12                  │║
║│ 4 wk  · · ▃ ▄    2 of 4 weeks   │ │ 4 wk  · · ▆ ▄    2 of 4 weeks   │ │ 4 wk  · · ▅ ▄    2 of 4 weeks   │║
║│ WATCH  floor is 40% by count    │ │ OK   target ≤ 0.50              │ │ OK   asks budget 30 min/day     │║
║└─────────────────────────────────┘ └─────────────────────────────────┘ └─────────────────────────────────┘║
║                                                                                                           ║
║┌ CLAUDE'S WEEK · real limit % ─────────────────────┐ ┌ REDO · 49 jobs closed, last 14 days ──────────────┐║
║│ 100│                                  ┊ reset     │ │ as-is, 1st try        27  ████████████            │║
║│  90│· · · · · · · · · · · · · · · · · ┊ reserve   │ │ after cheap retry      8  ████                    │║
║│  75│                         ╭ ─ ─ ─ ─┊ 88 proj   │ │ after edit             4  ██                      │║
║│  50│               ╭─────────╯        ┊           │ │ escalated to Claude    5  ██    → 5 bench tasks   │║
║│  25│      ╭────────╯                  ┊           │ │ discarded              2  █                       │║
║│   0└──────┴───────┴───────┴───────┴──┴────────    │ │ unknown (no record)    3  ░     coverage 94%      │║
║│     Mon     Tue     Wed     Thu     Fri  Sat Sun  │ │                                                   │║
║│                                                   │ │ acceptance 85%   39 of 46   CI 72–92%             │║
║│ WHERE IT WENT (pt)   k 0.21 pt/C$ · R² 0.78       │ │ churn ≤14d   3 of 21 aged   Claude base 2 of 40   │║
║│ direct 46 · factory build 9 · offload overhead 2  │ │ cash $0.071 per accepted job · C$ 0.20            │║
║│ not this machine 4  (claude.ai, other devices)    │ │                                                   │║
║└───────────────────────────────────────────────────┘ └───────────────────────────────────────────────────┘║
║┌ ACT ON THIS ──────────────────────────────────────┐ ┌ DATA ─────────────────────────────────────────────┐║
║│ 1 Local fell back to cloud 12 of 13 times         │ │ limit  ✓ 3m     outcomes ✓ 94%   trailers ✓ 96%   │║
║│   GPU held by another Ollama model (10 of 12)     │ │ tags   ~ 84%    shadow   ~ 3/5   calib    ✓ .78   │║
║│   → unload the `llm` model before delegates       │ │ rework ✓ 2h     asks     ✓ 1m    rollup   ✓ 1m    │║
║│ 2 summaries cost 1.3× what Claude would (n 12)    │ │ ~ partial (50–80%): shown with ~  ✗ hidden        │║
║│   → stop routing summaries; keep gated fixes      │ │ shadow 3/5: 2 kinds priced as ranges in NET       │║
║│ 3 5 escalations wait as bench tasks → review      │ │                                                   │║
║└───────────────────────────────────────────────────┘ └───────────────────────────────────────────────────┘║
║                                                                                                           ║
║ ←→↑↓ tile · Enter detail · w week · r report · Esc back                                                   ║
╚═══════════════════════════════════════════════════════════════════════════════════════════════════════════╝
```

**How each block answers its decision**

| Block | Answers | Decision | Metric |
|---|---|---|---|
| Header strip | can I trust this page now? | `D8` | `H7` `M20` |
| WEEKLY LIMIT | where will the real % be at reset? | `D4` | `H4` `M10` |
| NET SAVED | after all overhead, did offloading leave more limit? | `D1` `D5` | `H1` `M01` |
| FIRST-PASS YIELD | how often does cheap work land as-is? | `D1` `D2` `D3` | `H2` `M04` |
| CHEAP SHARE | how much landed work is cheap (floor 40%)? | `D1` `D7` | `H3` `M08` `M09` |
| OVERHEAD RATIO | per job, Claude spent vs would have spent | `D1` `D2` | `H5` `M06` |
| YOUR MINUTES | what the factory costs the user each day | `D5` `D6` | `H6` `M16` `M17` |
| CLAUDE'S WEEK | the burn curve, projection, where the limit went | `D4` `D5` | `M10` `M11` `M19` |
| REDO | why jobs do not land, as a waterfall | `D1` `D2` | `M05` |
| ACT ON THIS | max 3 flags, each with its next action | all | flag rules |
| DATA | coverage per source | `D8` | `M20` |

**Tile anatomy** (each of the six)

```
┌ NAME ─────────────────────────┐
│ VALUE  what it means          │  ← mono, headline size
│ interval · n                  │  ← always shown when a value is
│ the split that explains it    │
│ 4 wk trend   "x of 4 weeks"   │  ← dots until 4 weeks exist
│ VERDICT   target or threshold │  ← OK / WATCH / ACT / state word
└───────────────────────────────┘
```

Verdict colours: OK = `fgDim`, WATCH = `waiting`, ACT = error tone.
No colour and no arrow on a change that is not CI-separated (catalog §7).

---

## 2. States, shown explicitly

**Day one** (today: only the v1 rollup exists):

```
╔═══════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║ Observability   week Mon 12-08 · day 5 of 7                            data 1/9 ok   refreshed 14:32      ║
║                                                                                                           ║
║┌ WEEKLY LIMIT ───────────────────┐ ┌ NET SAVED ──────────────────────┐ ┌ FIRST-PASS YIELD ───────────────┐║
║│ —   source missing              │ │ —   hidden                      │ │ —   source missing              │║
║│ needs the limit tee (I1)        │ │ needs outcomes, turn tags,      │ │ no outcome records yet (I2)     │║
║│ proxy: 163M fresh of 120M cap   │ │ shadow ratios (I2 I4 I5)        │ │ gate passed 7 of 16 runs        │║
║│   is not the real limit         │ │ upper bound only, in detail     │ │   (gate pass is not landed)     │║
║│ MISSING   build slice OB1       │ │ MISSING   slices OB2 OB4 OB5    │ │ MISSING   build slice OB2       │║
║└─────────────────────────────────┘ └─────────────────────────────────┘ └─────────────────────────────────┘║
║┌ CHEAP SHARE ────────────────────┐ ┌ OVERHEAD RATIO ─────────────────┐ ┌ YOUR MINUTES ───────────────────┐║
║│ —   hidden: units mixed         │ │ —   source missing              │ │ ~   proxy only                  │║
║│ old 42% = sessions vs runs      │ │ needs Claude turn tags (I4)     │ │ agents waited 21 agent-hours    │║
║│ needs Delegated-by (I3)         │ │                                 │ │   (summed, not your minutes)    │║
║│                                 │ │                                 │ │ no asks log yet (I9)            │║
║│ MISSING   build slice OB3       │ │ MISSING   build slice OB4       │ │ PROXY   build slice OB9         │║
║└─────────────────────────────────┘ └─────────────────────────────────┘ └─────────────────────────────────┘║
║┌ ACT ON THIS (works today: runs.jsonl, candidates.jsonl) ────────────────────────────────────────────────┐║
║│ 1 Local fell back to cloud 12 of 13 auto-routed delegates (10: another Ollama model held the GPU)       │║
║│   → unload the `llm` model before delegates, or add the GPU lease (ticket 17)                           │║
║│ 2 Reserve models read a proxy at 136% (fresh/120M), not the real weekly %  → build slice OB1 first      │║
║│ 3 9 failed delegate runs wait to become bench tasks  → review the oldest                                │║
║└─────────────────────────────────────────────────────────────────────────────────────────────────────────┘║
║┌ DATA ───────────────────────────────────────────────────────────────────────────────────────────────────┐║
║│ limit ✗ no tee      outcomes ✗ none     trailers ✗ none                                                 │║
║│ tags  ✗ none        shadow   ✗ 0/5      calib    ✗ (needs 10 days)                                      │║
║│ rework ✗ not run    asks     ✗ none     rollup   ✓ 2m  (obs v1)                                         │║
║└─────────────────────────────────────────────────────────────────────────────────────────────────────────┘║
╚═══════════════════════════════════════════════════════════════════════════════════════════════════════════╝
```

**The other three states**

```
┌ FIRST-PASS YIELD ───────────────┐ ┌ WEEKLY LIMIT ───────────────────┐ ┌ OVERHEAD RATIO ─────────────────┐
│ 7 of 20 jobs needed             │ │ 61%  · 3 h old                  │ │ ~0.41  partial                  │
│ ███████░░░░░░░░░░░░░            │ │ no Claude response since 11:30  │ │ tags on 31 of 49 jobs (63%)     │
│ 4 as-is · 3 redo so far         │ │ projection paused               │ │ missing jobs not in ratio       │
│ no % until n = 20               │ │                                 │ │                                 │
│ TOO FEW                         │ │ STALE   shown dim               │ │ PARTIAL   value marked ~        │
└─────────────────────────────────┘ └─────────────────────────────────┘ └─────────────────────────────────┘
```

| State | Rule (catalog §7, `M20`) | Look |
|---|---|---|
| ok | n ≥ minimum, coverage ≥ 80% | value + interval |
| too few | n < minimum | progress bar "x of N", raw counts, no % |
| stale | source sample older than its limit (limit: 2 h) | value dimmed, age shown, projection paused |
| partial | coverage 50–80% | value prefixed `~`, coverage shown |
| missing / hidden | coverage < 50%, or record not built | `—`, the record `I#` and slice `OB#` that add it |
| proxy | only a stand-in exists (`H6` before asks) | `~`, the word PROXY, what the proxy really counts |

---

## 3. One level of drill-down

`Enter` on a tile replaces the two lower panels with its detail.
`Esc` returns. Tiles stay visible above. Three examples:

```
┌ NET SAVED · detail   (Enter on the tile; Esc back) ─────────────────────────────────────────────────────┐
│ KIND            JOBS  ACC   C$ would   C$ spent   NET C$     NET pt   r (shadow)    STATE               │
│ gated fix         22   17     14.10       4.20     +9.90      +2.1    0.46 (n 7)    ok                  │
│ tests to spec      9    7      6.30       2.10     +4.20      +0.9    0.52 (n 5)    ok                  │
│ mechanical edit    6    6      0.40       0.31     +0.09      +0.0    ranges        uncalibrated        │
│ summary/prose     12    9      0.92       1.20     −0.28      −0.1    ranges        losing → D2         │
│ TOTAL             49   39     21.72       7.81    +13.91      +2.9    low +1.2  high +4.6               │
│                                                                                                         │
│ OVERHEAD SPLIT (C$)   spec 2.90 · review 2.30 · fix 1.10 · redo 1.51   (redo = 5 escalated jobs)        │
│ CASH (not netted)     OpenRouter $2.78 for 49 jobs · local $0 (GPU power not priced)                    │
│ UPPER BOUND (old)     cheap tokens at Sonnet = 31.40 C$ — not savings: no overhead, no failures         │
│ k                     0.21 pt per C$ (CI 0.17–0.25, R² 0.78, 12 work days)                              │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────┘

┌ FIRST-PASS YIELD · by cell and kind   (last 14 days; n < 10 greyed) ────────────────────────────────────┐
│ CELL                           KIND          N   FPY   95% CI     ACC   GATE   $/ACC    TREND           │
│ qwen3.6-27b/local/pi           gated fix    11   73%   43–90%     91%   100%   0.000    ·               │
│ qwen3.6-27b/openrouter/pi      gated fix    14   57%   33–79%     86%    93%   0.004    ·               │
│ qwen3.6-27b/openrouter/pi      tests         9   ··    too few    ··     ··    ··       ·               │
│ muse-ember/openrouter/pi       summary      12   67%   39–86%     92%    n/a   0.001    ·               │
│ qwen4-35b-a3b/openrouter/pi    mech. edit    3   ··    too few    ··     ··    ··       ·               │
│                                                                                                         │
│ DRIFT   none: no cell has n ≥ 20 in both windows                                                        │
│ BENCH   last paired run 12-10: 14/14 (qwen3.6 local) · 13/14 (qwen4-35b) · next 02:00                   │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────┘

┌ WEEKLY LIMIT · detail ──────────────────────────────────────────────────────────────────────────────────┐
│ NOW      61% (seven_day, 3m old) · five_hour 22% · resets Mon 09:00                                     │
│ PACE     trailing 2 work days 1.4 pt/work-hr · week-to-date 1.1 · work hours left 21                    │
│ PROJECT  88% at reset (78–97) · crosses the 90% reserve line: not before reset                          │
│ PROXY    163M fresh of 120M (old cap) — shown for comparison, drives nothing                            │
│                                                                                                         │
│ BY DAY   Mon 9 · Tue 14 · Wed 17 · Thu 12 · Fri 9 so far   (pt)                                         │
│ BY ROLE  main 22 · subagents 31 · workflows 4 · not this machine 4                                      │
│ BY MODEL opus-5 18 · sonnet 30 · haiku 2 · opus-5.5 7  ← banned model still burning                     │
│ WARN     70% · 85% · 95% of real (ticket 09 tiers) — none crossed                                       │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

| Tile | Detail shows | Decision it drives |
|---|---|---|
| WEEKLY LIMIT | now, pace, projection, by day / role / model, proxy beside | `D4`: offload-first mode; reserve unlock |
| NET SAVED | per task kind: jobs, C$ would / spent, net, `r`, state; overhead split; cash; old upper bound | `D2`: stop routing losing kinds |
| FIRST-PASS YIELD | per cell × kind: n, FPY + CI, acceptance, gate, $/accepted, trend; drift; last bench | `D2` `D3`: routing table, bench re-run |
| CHEAP SHARE | per repo and kind: cheap vs Claude commits, lines; top unconverted kind (`M22`) | `D7`: next spec template |
| OVERHEAD RATIO | per kind: spec / review / fix / redo C$; jobs without tags | `D2`: template or 1-in-5 review |
| YOUR MINUTES | asks shown / held / expired, streaks ≥ 5, review and fix minutes, fix-vs-do | `D6`: standing-approval proposals |

---

## 4. CLI and markdown report

`dots-overview obs report` prints this (78 columns).
`--week` adds the per-kind and per-cell tables. `--write` writes
`report-latest.md` for the weekly review (ticket 10) and `metrics-latest.json`.

```
obs report 2026-12-12   week 12-08 .. 12-14 (day 5/7)    data 7/9 ok
------------------------------------------------------------------------------
HEADLINE               VALUE        RANGE / CI        N    STATE
weekly limit (real)    61% → 88%    78–97 at reset    -    ok   3m old
net limit saved        +2.9 pt      +1.2 … +4.6       49   ok
first-pass yield       58%          44–72%            46   watch  < 60%
cheap share (commits)  31%          lines 22%         87   watch  < 40%
overhead ratio         0.36         0.29–0.47         49   ok
your factory minutes   24 min/day   asks 11 rev 9 fix 4    ok
------------------------------------------------------------------------------
REDO  49 closed: as-is 27 · retry 8 · edit 4 · escalated 5 · discarded 2
      unknown 3 · acceptance 85% (72–92) · churn 3/21 vs Claude 2/40

ACT
  1 Local fell back to cloud 12 of 13 times (GPU held by Ollama: 10)
    next: unload the llm model before delegates
  2 summary/prose loses limit: overhead 1.3x what Claude would (n 12)
    next: stop routing summaries; keep gated fixes
  3 5 escalations wait as bench tasks
    next: review the oldest in candidates.jsonl

DATA  limit ✓ 3m · outcomes ✓ 94% · trailers ✓ 96% · tags ~ 84%
      shadow ~ 3/5 kinds · calib ✓ R² .78 · rework ✓ 2h · asks ✓ · rollup ✓
```

Missing and too-few rows print the same words as the tiles:

```
first-pass yield       —            7 of 20 jobs      7    too few
net limit saved        —            needs I2 I4 I5    -    missing (OB2 OB6 OB7)
```

---

## 5. Data path

```
 producers                        new record (catalog §6)        query                 consumers
 ---------                        -----------------------        -----                 ---------
 dots-statusline stdin  ───────►  limits.jsonl          (I1) ─┐
 model-bench delegate   ───────►  runs.jsonl + job fields (I2) ┤
 delegate-result + hook ───────►  delegate-outcomes.jsonl (I2b)┤
 prepare-commit-msg     ───────►  Delegated-by trailer   (I3)  ┤
 agent_metrics refresh  ───────►  turns.jsonl            (I4)  ┼─► DuckDB views ─► metrics-latest.json ─► CC page
 nightly ratchet        ───────►  shadow cells in runs   (I5)  ┤   (obs, in-proc,   obs/YYYY-MM-DD.json v2   (QML reads)
 obs calibrate (weekly) ───────►  limit-calib.json       (I6)  ┤    2 GB, 2 thr)    report-latest.md/json ─► weekly review
 obs rework (nightly)   ───────►  rework.jsonl           (I7)  ┤
 broker (ticket 20)     ───────►  asks.jsonl             (I9)  ┤
 existing: spend.jsonl, runs/*/usage.jsonl, candidates.jsonl,  ┤
   timetrack work.db + private.db (read-only), away.json,      ┤
   agent-metrics.json, task-log.jsonl, activity.jsonl ─────────┘
```

| Panel | DuckDB view | Sources | Refresh |
|---|---|---|---|
| Header strip, DATA | `v_coverage` | every view's row counts and ages | each overview cycle |
| WEEKLY LIMIT | `v_limits`, `v_work_hours` | `limits.jsonl`; `work_session`, `away.json` | each cycle; tee is per response |
| NET SAVED | `v_jobs`, `v_turns`, `v_shadow_ratio`, `limit_calib` | outcomes, runs, `turns.jsonl`, shadow cells, `limit-calib.json` | each cycle; ratios nightly; `k` weekly |
| FIRST-PASS YIELD | `v_jobs`, `v_rework` | runs, outcomes, `rework.jsonl` | each cycle; churn nightly |
| CHEAP SHARE | `v_commits` | git log trailers (read by `obs rework`), `v_jobs` | nightly |
| OVERHEAD RATIO | `v_turns` ⋈ `v_jobs` | `turns.jsonl`, outcomes | each cycle |
| YOUR MINUTES | `v_asks`, `v_review_windows` | `asks.jsonl`; outcomes ⋈ `focus_span` | each cycle |
| CLAUDE'S WEEK | `v_limits`, `v_turns` by role/model | `limits.jsonl`, `turns.jsonl` | each cycle |
| REDO | `v_jobs`, `v_rework` | outcomes, `rework.jsonl` | each cycle; churn nightly |
| ACT ON THIS | `v_flags` | `obs_rules.json` over the views | each cycle |

Rules for the path

1. Raw stores stay the truth; every output is rebuildable (research 28).
2. Views live as SQL in `data/obs_views.sql` (public code, no data, no names).
3. DuckDB runs in-process in `dots-overview obs`: `memory_limit='2GB'`, `threads=2`.
4. Transcripts are never scanned by DuckDB: `I4` extracts turns incrementally,
   and keeps them past Claude Code's 30-day cleanup.
5. timetrack SQLite is opened read-only; WAL behaviour under DuckDB `ATTACH`
   is unverified (research 28 unknown 7): fall back to Python `sqlite3` `mode=ro`.
6. The page never runs a query: it reads `metrics-latest.json` and shows its age.

**What the existing obs rollup keeps or changes**

| Part of `obs.py` / `obs_rules.json` | Fate |
|---|---|
| closed days written once, today rewritten | keep |
| `routes.{claude,local,openrouter}` | keep; add a `jobs` block (dispositions, FPY, acceptance) |
| `cheapShare.tasks` (sessions vs bench ids) | replace with commit-based `H3`; old value kept as `legacy.mixedUnits`, never shown |
| `cheapShare.tokens` (cheap tokens vs Claude fresh) | replace with C$-basis `M09` |
| `savings` (`savedUsd` = Sonnet-priced tokens − cash) | rename `grossUpperBound`; add `net` (C$, pt, low/high) |
| `claude.weekly_fraction` (fresh / 120M) | real `seven_day` % when the sample is < 30 min old; add `source: real/proxy`; `delegate.py` reserve rule reads `source` |
| `escalations: null` | filled from outcomes |
| `minSamples` 3 | 20 for rates, 10 per cell, CI-separation for any change flag |
| flag rules | keep the mechanism; add `gpu_fallback`, `kind_losing`, `coverage_low`, `limit_pace` (real) |
| `report-latest.json` path | keep; add `metrics-latest.json` for the page |
| candidates harvest | keep |
| `agent_metrics`, `model_metrics` parsers | keep as loaders; joins move to DuckDB |
| rollup `v` 1 | becomes 2; `load_rollups` reads both, trends break at the change |

---

## 6. Build slices, smallest first

Each slice ships with its check. Nothing in a slice shows a number
its check has not proven (ticket 12).

| # | Slice | Touches | Check |
|---|---|---|---|
| `OB0` | Stop the wrong numbers: label savings "upper bound", drop the mixed-unit share, `minSamples` 20, Wilson CI, too-few/missing words in `obs report` | `obs.py`, `obs_rules.json`, tests | fixture 7 of 11 prints "too few"; report has no `cheapShareTasks`; savings line says "upper bound" |
| `OB1` | Limit tee (`I1`); real % into the rollup with `source`; reserve rule reads it; `H4` in the report | `dots-statusline`, `obs.py`, `delegate.py` | fixture stdin writes one row with no text fields; live session adds a row within one response; projection unit test; one manual match against `/usage` |
| `OB2` | Job fields (`I2`); `delegate-result` + `git apply` hook (`I2b`); 24 h → `unknown` | `model-bench` (`delegate.py`, `record.py`), a PostToolUse hook | fixture delegate row has `job_id sess task_ref task_kind`; hook fixture records `applied`; aged job becomes `unknown` |
| `OB3` | DuckDB views + rollup v2: jobs, FPY, acceptance, redo, routing (`M12` `M13`), review windows (`I10`), coverage (`I11`) | `obs.py`, `data/obs_views.sql` | golden results on fixture JSONL; v1 days still load; `escalations` filled; GPU-fallback flag fires on today's 12 of 13 |
| `OB4` | CC page skeleton: nav tab, six tiles, header strip, ACT, DATA, all six states | `pages/ObsPage.qml`, `js/Obs.js`, `CcState`, fixtures | one QML test per state fixture (empty, day one, too few, stale, partial, full); no tile shows a value with coverage < 50%; keyboard order |
| `OB5` | `Delegated-by` trailer (`I3`) + commit view → `H3` | `prepare-commit-msg` hook, `obs rework` | fixture: applied patch gets the trailer; edited commit records `edited_lines`; share uses commits on both sides |
| `OB6` | Turn extract with delegate tags (`I4`) → `H5`, `M22` input | `agent_metrics.py` | fixture transcript with known usage; delegate turn tagged; `requestId` dedupe; survives a deleted transcript |
| `OB7` | Shadow cells (`I5`) → `C_j`, `H1` in C$ with low/high | `model-bench` cells, nightly loop | 5 pairs per kind; ratio table; shadow spend ≤ 2 pt/week |
| `OB8` | Limit calibration (`I6`) → `H1` in limit pt | `obs calibrate` | after 10 work days: R² shown; hold-out day error ≤ 3 pt |
| `OB9` | Rework job (`I7`) → churn, reverts, CI reruns | `obs rework` | synthetic repo: a line changed on day 3 counts; revert found; young commits "pending" |
| `OB10` | Panels and drill-downs (CLAUDE'S WEEK, REDO, six details) | `ObsPage.qml`, `Detail.qml` | fixture per detail; numbers equal the CLI report on the same fixture |
| `OB11` | Asks (`I9`) → `H6` leaves PROXY | after the broker (ticket 20) | ask fixture → minutes clipped by `focus_span`; streak ≥ 5 proposes a standing approval |

Order logic: `OB0`–`OB3` make the CLI honest and complete for `H4` `H2`;
`OB4` puts it on screen with honest gaps; `OB5`–`OB9` fill one headline each.

---

## 7. Decisions this design needs from you

1. **Swap the cap's unit:** warn at 70/85/95% of the real `seven_day` %
   instead of 120M fresh tokens (tickets 09, 11). Proxy stays as a fallback.
2. **Ratchet revert on the bench, not live rates:** at ~50 jobs/week a
   5-point live drop is noise (catalog §7). Live CIs only trigger a bench re-run.
3. **Shadow budget:** up to 2 limit pt/week of Claude spent on shadow runs.
4. **Tab:** "Observability" after Time, or fold into Agents.

### Decided 2026-12-14 (user, picker)

1. Cap unit: real `seven_day` % (70/85/95), token proxy only as fallback.
2. Ratchet reverts: decided on bench reruns; live CIs only trigger a rerun.
3. Shadow budget: up to 2 limit pt/week, paused above 80% weekly use.
4. Tab: own "Observability" tab after Time. Canvas design approved.
