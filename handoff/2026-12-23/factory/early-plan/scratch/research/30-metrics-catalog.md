# 30. Metrics catalog: is the factory improving, and does offloading really save?

Date 2026-12-11. Design only. Nothing built, nothing run that writes.
Inputs: research 28, 29a, 29b, 29c; tickets 06, 08, 11, 12, 13, 16, 21;
shipped `obs.py`, `model_metrics.py`, `data/obs_rules.json`.

---

## TL;DR

1. **Today's "savings" is an upper bound, not savings.**
   It prices cheap-model tokens at Sonnet, skips failed runs,
   and never subtracts the Claude tokens spent on specs and reviews.
2. **Today's cheap share mixes units.** 42% "by tasks" this week
   counts Claude *sessions* against bench *task ids*. By tokens it is 0.7%.
3. **The reserve rule reads a proxy.** `delegate.py` unlocks reserve
   models at `weekly_fraction` >= 0.90; the proxy says 1.36 (fresh/120M).
   The real `seven_day` % is never read.
4. **The question "are we saving?" needs 3 records that do not exist:**
   the real limit %, the fate of each delegate diff, and the Claude
   tokens spent around each delegate. See the backlog (section 6).

> Seven headline numbers, each tied to a decision. No number is shown
> until its sources cover it; small samples show "too few", not a %.

---

## 1. The decisions the metrics must drive

Every metric below names one of these. A metric that serves none was dropped (section 5).

| Id | Decision | Who makes it | Cadence |
|---|---|---|---|
| `D1` | Route more or less work to the cheap tier at all | user, weekly review | weekly |
| `D2` | Which model (cell) for which task kind | ratchet (ticket 16), user can revert | nightly / weekly |
| `D3` | Is a model or harness change making things worse: revert it? | ratchet auto-revert | per change |
| `D4` | Are we on track for the weekly limit: throttle Claude, offload harder, unlock reserve models? | Claude sessions, delegate rule, user | live / daily |
| `D5` | Is the factory worth its overhead (ticket 06 failure signs) | user, monthly calibration | weekly / monthly |
| `D6` | Where is the user's attention going: tune asks, grant standing approvals | user (ticket 08, 21) | daily / weekly |
| `D7` | Which Claude task kind to convert into a cheap spec next | ratchet, user | weekly |
| `D8` | Can this number be trusted, or must it be hidden (ticket 12) | the dashboard itself | every refresh |
| `D9` | Local vs cloud routing: free the GPU, change model size, change provider | user, delegate router | weekly |

---

## 2. Units and words (fixes the unit mix)

| Term | Meaning |
|---|---|
| **Job** | One spec handed to the cheap tier. Has a stable `job_id`. May have several attempts. |
| **Attempt** | One `model-bench delegate` run inside a job (`run_id`). Retries and cloud fallbacks are attempts. |
| **Disposition** | The job's end: `as_is`, `after_retry`, `after_edit`, `escalated`, `discarded`, `abandoned`, `unknown`. |
| **Accepted** | `as_is` + `after_retry` + `after_edit`: the cheap diff (or draft) landed. |
| **C$** | Claude list-price dollars, from transcript usage per model (`am.cost_usd`). A weight, not money. |
| **Limit pt** | One percentage point of `rate_limits.seven_day.used_percentage`. The scarce resource. |
| **k** | Limit pt per C$, learned by regression (M11). Converts C$ to limit pt. |
| **Cash $** | Real OpenRouter dollars (`spend.jsonl` settle). Never added to C$. |
| **Work hour** | An hour inside a timetrack `work_session`, minus `away.json` gaps. |

Rule: **C$ and cash $ are never summed.** Today's `savedUsd` does exactly that.

Rule: **cheap share counts the same unit on both sides.**
Count unit = a landed commit (code) in the same repos and window.
Token unit = C$ (counterfactual C$ of accepted jobs vs actual Claude C$).

---

## 3. Headline metrics (7)

| # | Name | One-line question | Decision | Measurable today? |
|---|---|---|---|---|
| `H1` | Net limit saved | After all overhead, did offloading leave more of the weekly limit? | `D1` `D5` | no: needs `I2` `I4` `I5` (`I6` for pt) |
| `H2` | First-pass yield | How often does a cheap job land as-is on the first try? | `D1` `D2` `D3` | no: needs `I2` |
| `H3` | Cheap share | What fraction of landed work came from cheap agents? | `D1` `D7` | partly: wrong units now; needs `I2` `I3` |
| `H4` | Weekly-limit pace | Where will the real weekly % be at reset? | `D4` | no: needs `I1` (cheap, one tee) |
| `H5` | Overhead ratio | Per job, how much Claude did we spend vs would have spent? | `D1` `D2` `D5` | no: needs `I2` `I4` `I5` |
| `H6` | Your factory minutes | Minutes/day the user spends on asks, reviews and fixes | `D5` `D6` | proxy only: needs `I9` `I10` |
| `H7` | Data coverage | Which numbers can be trusted right now? | `D8` | yes (computed from the sources) |

How `H1` decomposes (the drill-down follows this tree):

```
H1 net limit saved (pt)  = k × Σ_jobs ( C_j − O_j )
 ├─ C_j  counterfactual C$ if Claude had done job j directly   (M02)
 │    └─ 0 for abandoned jobs (nobody needed the work)
 └─ O_j  actual Claude C$ in the offload path                    (M06)
      ├─ spec      turns that wrote and launched the delegate
      ├─ review    turns that read the diff and decided
      ├─ fix       turns that edited the cheap diff after apply
      └─ redo      turns that redid an escalated job
```

---

## 4. The catalog

Grouped by the decision they serve. `[today]` = computable from existing records.
`[needs Ix]` = needs that instrumentation item (section 6).

---

### A. Is offloading paying off? (`D1`, `D5`)

**M01 Net limit saved** — headline `H1`

| Field | Value |
|---|---|
| Question | After specs, reviews, fixes and redos, how much weekly limit did offloading save? |
| Formula | `Σ_j (C_j − O_j)` over jobs closed in the window, in C$; × `k` for limit pt |
| Window | ISO week (Mon-Sun) aligned to `seven_day.resets_at`; daily running total |
| Units | limit pt (headline), C$ (drill-down), cash $ shown beside, never netted |
| Sources | jobs: `runs.jsonl` + `delegate-outcomes.jsonl`; O: `turns.jsonl`; C: shadow ratios; k: `limit-calib.json` |
| Today | `[needs I2 I4 I5]` for C$; `[needs I6]` for pt |
| Range | low/mid/high from the C_j ratio range (M02) and k's interval |
| Gotchas | Failed jobs keep their O_j (today's code drops them). Spec templates reused across jobs: amortise the template's one-off C$. Warm Claude sessions are cheaper than cold shadows: C_j leans high. |
| Target | low bound > 0 for 2 weeks running; then calibrate monthly |
| Action | mid < 0: per-kind table (M06) names the kinds losing limit; stop routing those (`D2`). low < 0 < high: hold, gather jobs. |

**M02 Counterfactual Claude cost per job (`C_j`)**

| Field | Value |
|---|---|
| Question | What would Claude have spent doing this job directly? |
| Formula | `C_j = r_kind × E1_j`, where `E1_j` = job's cheap tokens priced at the kind's Claude tier, `r_kind` = median shadow C$ / median E1 on bench tasks of that kind |
| Tier map | gated fix, tests → Sonnet; mechanical edit, summary, prose, triage → Haiku (per CLAUDE.md routing) |
| Sources | `runs.jsonl` metrics tokens; shadow cells in bench (`I5`); `offload_prices.json` |
| Today | `[today]` E1 only (upper bound, wrong tier for text work); `[needs I5]` for r |
| Gotchas | Cheap agents loop more turns and re-read files: E1 inflates by an unknown factor (r fixes it). Pricing summaries at Sonnet overstates ~20x vs Haiku. Shadow runs start cold. |
| Target | `r_kind` known with ≥ 5 shadow pairs per kind |
| Action | kinds with < 5 pairs: show C_j as a range E1×[0.2, 1.0] and mark "uncalibrated" |

**M03 Gross offload (today's `savings`)** — kept, renamed

| Field | Value |
|---|---|
| Question | Upper bound: what would the cheap tokens cost at a Claude tier? |
| Formula | today's `savings_tally`: E1 over successful runs, Sonnet tier |
| Today | `[today]` |
| Gotchas | Survivorship (failed runs excluded), no overhead, wrong tier, mixes C$ with cash $ |
| Action | none on its own. Shown only in the `H1` drill-down, labelled "upper bound, not savings" |

**M06 Overhead ratio** — headline `H5`

| Field | Value |
|---|---|
| Question | For each job, how much Claude did we spend per unit Claude would have spent? |
| Formula | `Σ O_j / Σ C_j` over closed jobs (ratio of sums), split spec / review / fix / redo |
| Also | median `O_j` per accepted job in C$ |
| Sources | `turns.jsonl` (`I4`) tagged by `run_id`/`job_id`; C_j from M02 |
| Today | `[needs I2 I4 I5]` |
| Gotchas | Turn-level attribution over-counts when one turn does delegate work plus other work: treat as an upper bound unless the delegate ran from its own subagent (`agentId` gives exact tokens). |
| Target | ≤ 0.5 overall; any kind > 1.0 loses limit |
| Action | kind > 1.0 with n ≥ 10: stop routing it (`D2`). Spec share high: make a spec template. Review share high: move that kind to 1-in-5 review (ticket 13) if its FPY ≥ 80%. |

**M07 Cost per accepted job**

| Field | Value |
|---|---|
| Question | What does one landed cheap job cost, all attempts included? |
| Formula | two columns: cash $ = Σ cloud $ of all attempts / accepted jobs; C$ = Σ O_j / accepted jobs |
| Sources | `spend.jsonl` settle by run; `runs.jsonl`; outcomes; `turns.jsonl` |
| Today | cash $ per *run* `[today]`; per *accepted job* `[needs I2]` |
| Gotchas | Failed attempts must stay in the numerator. Local runs are 0 cash (GPU power not priced). Median and p90, not mean. |
| Target | cash ≤ $0.002 per accepted job (ticket 13's tier bar); not rising 2 weeks running (ticket 06) |
| Action | rising 2 weeks with n ≥ 20 each: per-model split; move the dearest kind to local or a cheaper cell |

---

### B. How often do we redo? (`D1`, `D2`, `D3`)

**M04 First-pass yield** — headline `H2`

| Field | Value |
|---|---|
| Question | Of the jobs we hand off, how many land unchanged on the first attempt and stay? |
| Formula | jobs with disposition `as_is`, attempt 1, not reverted within 14 days / jobs closed |
| Window | rolling 14 days; weekly in the review |
| Sources | outcomes (`I2`), rework job (`I7`) for the revert part |
| Today | `[needs I2]`. Gate pass rate (7/16 delegates passed) is NOT this |
| Gotchas | `unknown` dispositions are excluded from numerator AND counted in coverage (M20). Mix shift: report mix-adjusted by kind beside the raw figure. |
| Target | ≥ 60% overall; ≥ 80% for a kind to move to 1-in-5 review |
| Action | < 50% with n ≥ 20: open the redo breakdown (M05), fix the top cause |

**M05 Redo breakdown and acceptance**

| Sub-metric | Formula | Source | Today |
|---|---|---|---|
| Retry rate | jobs with attempts > 1 / jobs | `job_id`, `attempt` | `[needs I2]` (`retry_of` 0/16 written) |
| Escalation rate | jobs `escalated` / jobs | outcomes | `[needs I2]` (`escalations: null`) |
| Edit rate | `after_edit` / accepted; also edited lines / diff lines | outcomes + applied patch hash | `[needs I2 I3]` |
| Discard rate | `discarded` / jobs | outcomes | `[needs I2]` |
| Acceptance rate | accepted / jobs closed | outcomes | `[needs I2]` |
| 14-day churn | lines added by delegate commits changed again within 14 days / lines added | `rework.jsonl` | `[needs I3 I7]` |
| Churn ratio | delegate churn / Claude-direct churn, same repos | `rework.jsonl` | `[needs I3 I7]` |
| Revert count | commits later reverted, by origin | git | `[today]` (1 revert in 206 dots commits; origin unknown) |

| Field | Value |
|---|---|
| Question | When a cheap job does not land as-is, why, and how much does it cost us? |
| Gotchas | Churn needs 14 days of age: jobs younger show "pending". Squash merges hide intermediate fixes. Churn on a fast-moving file is not rework: compare against the Claude baseline, not zero. |
| Target | escalation ≤ 15%; churn ratio ≤ 1.5 |
| Action | top cause names the fix: retry → spec limits; edit → gate too weak; escalate → wrong kind for the tier; churn → gate passes but code wrong, add a behaviour test to the spec template |

---

### C. How much of the work is cheap? (`D1`, `D7`)

**M08 Cheap share by count** — headline `H3` (ticket 11: count leads)

| Field | Value |
|---|---|
| Question | Of the code that landed, what fraction came from cheap agents? |
| Formula | commits with a `Delegated-by` trailer / all agent-authored commits (Claude trailer or Delegated-by), same repos, same week |
| Text work | accepted text jobs (summaries, PR bodies) counted separately, as a count, no share (no Claude-side denominator) |
| Sources | git log trailers (`I3`), the ledger `pr` rows for cross-check |
| Today | `[needs I3]`. Today's 42% mixes sessions and bench ids: do not show it |
| Gotchas | Commit size varies: show line share beside it. A commit with both cheap and Claude lines counts as cheap only if ≥ 50% of its added lines came from the applied patch. |
| Target | ≥ 40% (ticket 06 floor) |
| Action | flat 2 weeks with n ≥ 30 commits each: pick the top kind from M22 and write its spec template |

**M09 Cheap share, token-equivalent**

| Field | Value |
|---|---|
| Question | Weighted by effort, how much of Claude's work moved to cheap agents? |
| Formula | `Σ C_j (accepted) / (Σ C_j (accepted) + actual Claude C$ in the window)` |
| Sources | M02, transcript usage |
| Today | `[needs I2 I5]`. Today's token share (0.7%) uses cheap tokens vs Claude fresh tokens: different tokenisers and loops |
| Gotchas | Research 03: ~11% is the ceiling with specs. Do not expect it to track the count share. |
| Target | trend only; no target until 4 weeks of data |
| Action | count share rising while token share flat: offloading only small jobs. Fine, but `H1` will stay small |

---

### D. Weekly limit (`D4`)

**M10 Weekly-limit pace** — headline `H4`

| Field | Value |
|---|---|
| Question | Where will the real weekly % be when it resets? |
| Formula | `now_pct + burn × work_hours_left`; `burn` = Δpct / work hours over trailing 2 work days; also week-to-date rate. Show both as a range |
| Sources | `limits.jsonl` (`I1`): `seven_day.used_percentage`, `resets_at`; timetrack `work_session` for work hours |
| Today | `[needs I1]`. Today's 120M fresh is a proxy; it says 163M so far, 228M projected (136% now) |
| Gotchas | The % is account-wide: claude.ai and other devices move it. Only updates after a response: an idle machine has no samples, so show age. Rounding granularity unknown. Wall-hour projection overstates on evenings and weekends: use work hours. |
| Target | projected ≤ 90% at reset; warnings at 70/85/95% of real (ticket 09 tiers) |
| Action | projected > 100%: offload-first mode (concierge routes every cheap-eligible kind to delegate). ≥ 90% real: reserve models unlock (CLAUDE.md rule) — from the real %, not the proxy |

**M11 Limit calibration (`k`) and other use**

| Field | Value |
|---|---|
| Question | How many limit pt does one C$ cost, and how much of the % is not from this machine? |
| Formula | daily regression `Δpct_day = k × C$_day (+ k_cr × cache-read C$)`; other use = `Δpct − k × local C$` |
| Sources | `limits.jsonl`, transcript usage per day |
| Today | `[needs I1]`, then `[needs I6]` after 10 days |
| Gotchas | Model weights inside the limit are unknown: fit per model if residuals demand it. Daily deltas only (hourly steps are too coarse). Weeks with claude.ai use bias k up. |
| Target | R² ≥ 0.7 over ≥ 10 work days before `H1` shows pt |
| Action | R² < 0.5: show `H1` in C$ only; check other-use share |

---

### E. Routing (`D9`)

**M12 Local route rate and GPU-busy fallback**

| Field | Value |
|---|---|
| Question | How often does local work fall back to cloud, and why? |
| Formula | auto-routed attempts with `routed=cloud` and `route_reason` starting "local preflight fails" / auto-routed attempts; split by reason (GPU held, other model loaded, load average) |
| Sources | `runs.jsonl` `routed`, `route_reason` |
| Today | `[today]`: 12 of 13 auto-routed delegates fell back to cloud; 10 because the GPU was held by another Ollama model, 2 by load average |
| Gotchas | Reasons are free text: parse into a fixed enum in the writer (`I2`). |
| Target | fallback ≤ 30% in work hours |
| Action | GPU held by `llm` models: unload before delegate, or a GPU lease (ticket 17's open bench issue). Load average: schedule heavy jobs off-peak |

**M13 Queue wait, 429s and budget halts**

| Sub-metric | Formula | Source | Today |
|---|---|---|---|
| Queue wait | attempt start − request time, p50/p90 | `I2` `queue_wait_s` | `[needs I2]` |
| 429 rate | requests with `err.code` 429 / requests | `runs/*/usage.jsonl` | `[today]` (970 of 1006 errors are 429) |
| Budget halts | attempts with `infra_error` from a cap / attempts | `runs.jsonl`, `spend.jsonl` `halt` | `[today]` |
| Timeouts | attempts `timeout` / attempts, by route | `runs.jsonl` | `[today]` |

| Field | Value |
|---|---|
| Question | Is routing itself costing us jobs or time? |
| Target | 429 ≤ 5% of requests; halts 0 in work hours |
| Action | 429 high on one cell: pin another provider or a paid endpoint. Halts: raise the cap (an ask) or route to local |

---

### F. Model quality (`D2`, `D3`)

**M14 Quality per model × task kind**

| Field | Value |
|---|---|
| Question | Which cell is best for which task kind, and is any getting worse? |
| Columns | n jobs, FPY with Wilson 95% CI, acceptance, gate pass, median cash $, median C$ overhead |
| Drift | last 14 days vs prior 28: flag only when CIs do not overlap and both n ≥ 20 |
| Sources | `runs.jsonl` `stack.model`, `cell`; outcomes; `task_kind` (`I2`) |
| Today | gate pass per model `[today]`; FPY per kind `[needs I2]` |
| Gotchas | Live jobs are not randomised: the router sends hard jobs to strong cells. Compare cells on the bench (same tasks), use live data to confirm. |
| Target | per kind, the cheapest cell with FPY CI low bound ≥ 50% |
| Action | routing table change goes through the bench (ticket 16); live drift opens a bench re-run, not an instant revert |

**M15 Job lead time**

| Field | Value |
|---|---|
| Question | Does offloading make work land later than Claude would? |
| Formula | job request → accepted outcome, p50/p90, minus `away.json` gaps; split by kind |
| Sources | `I2` timestamps; shadow wall time from `I5` for the Claude baseline |
| Today | `[needs I2]` (attempt `wall_s` exists) |
| Gotchas | Review wait (user away) dominates. Report active vs waiting. |
| Target | p50 ≤ 15 min for gated fixes |
| Action | waiting dominates: batch reviews into a block (ticket 10); active dominates: smaller specs |

---

### G. The user's attention (`D5`, `D6`)

**M16 Your factory minutes** — headline `H6`

| Field | Value |
|---|---|
| Question | How many minutes a day does the factory take from the user? |
| Formula | ask minutes (`answered_ts − shown_ts`, clipped to `focus_span` and not-AFK) + review minutes (focus on a delegate's review window) + fix minutes (focus on a pane fixing an `after_edit` job) |
| Sources | asks log (`I9`), outcomes windows (`I2`) joined to timetrack `focus_span`, ActivityWatch AFK |
| Today | proxies only: `agent-metrics.json` `waitingMin`, `Claude Code` notifications (962 rows), `focus_span` on agent panes |
| Gotchas | `focus_span` labels come from an LLM classifier: label error. A glance at a pane is not review: count spans ≥ 20 s. |
| Target | asks ≤ 30 min/day (ticket 08); review + fix trend falling |
| Action | over budget: rank asks, hold overflow; the most-approved ask kind becomes a standing-approval proposal (ticket 21) |

**M17 Fix-vs-do ratio** (ticket 06 failure sign)

| Field | Value |
|---|---|
| Question | Is the user spending more time fixing agent output than doing work? |
| Formula | review + fix minutes / direct-work minutes (`term_segment` verdict `work`, not agent panes), weekly |
| Sources | timetrack `private.db`, `I2` windows |
| Today | `[needs I2 I10]` |
| Target | < 0.5; ≥ 1.0 = ticket 06 failure, stop or redesign |
| Action | ≥ 1.0 two weeks running: raise it in the weekly review as a failure sign |

**M18 Asks**

| Sub-metric | Formula | Today |
|---|---|---|
| Asks shown / held / expired | counts per day | `[needs I9]` |
| Clean-approval streaks | consecutive approvals per ask kind, none reversed | `[needs I9]` |
| Promotion candidates | kinds with streak ≥ 5 | `[needs I9]` |
| Interruptions per focus hour | `metrics.json` `interruptions` / `focusMin` | `[today]` |

Decision: `D6`. Action: streak ≥ 5 → propose standing approval; interruptions rising → review the loudness tiers (ticket 12).

---

### H. Is the factory worth it, and improving? (`D5`, `D7`)

**M19 Factory payback**

| Field | Value |
|---|---|
| Question | Has offloading paid back the Claude limit spent building the factory? |
| Formula | cumulative `H1` (C$) / cumulative Claude C$ on factory-building sessions; build minutes vs 300/week (ticket 08) |
| Sources | `task-log.jsonl` / `declared/` refs for factory tasks; transcript usage; `term_segment` minutes |
| Today | build C$ `[today]` (sessions bound to factory refs); payback `[needs H1]` |
| Gotchas | Building is an investment: payback over months, not weeks. Tag factory refs consistently. |
| Target | payback trend rising monthly |
| Action | flat for a month: stop building new parts, convert more kinds instead |

**M21 Ratchet yield** (ticket 16)

| Field | Value |
|---|---|
| Question | Is the ratchet turning failures into a better harness? |
| Formula | escalated/failed jobs that became bench tasks / escalated+failed jobs; kept harness changes per week; bench pass rate on a fixed suite (paired, same tasks) |
| Sources | `candidates.jsonl`, bench `runs.jsonl` |
| Today | candidates `[today]` (9 waiting); conversion `[needs I2]` |
| Target | ≥ 80% of failures converted within a week |
| Action | backlog grows: the nightly loop's budget or scope is wrong |

**M22 Unconverted cheap-eligible Claude work**

| Field | Value |
|---|---|
| Question | Which Claude-done kinds should be specced for cheap agents next? |
| Formula | Claude C$ per week by task kind, for kinds marked cheap-eligible (ticket 13 list) |
| Sources | `turns.jsonl` with a local-model kind label per turn (`I4` + classifier) |
| Today | `[needs I4]` (research 03's one-off pass is the baseline) |
| Gotchas | Label error from the classifier; spot-check 10 a week |
| Action | top kind by C$ gets the next spec template (`D7`) |

---

### I. Can the numbers be trusted? (`D8`)

**M20 Data coverage** — headline `H7`

| Source check | Formula | Hide rule |
|---|---|---|
| Limit samples | work hours with a sample / work hours; age of last sample | age > 2 h: `H4` shows "stale" |
| Outcome coverage | jobs older than 24 h with a disposition / jobs older than 24 h | < 80%: `H1` `H2` `H5` show "partial"; < 50%: hidden |
| Trailer coverage | applied patches matched to a commit / applied patches | < 80%: `H3` hidden |
| Overhead tags | jobs with ≥ 1 tagged Claude turn / jobs | < 80%: `H5` partial |
| Shadow ratios | kinds with ≥ 5 pairs / kinds with jobs | uncalibrated kinds shown as ranges |
| Transcript parse | lines failing JSON / lines; dedupe ratio on `requestId` | > 1%: flag |
| Ledger health | malformed lines in `activity.jsonl` | any: flag |
| Rollup freshness | now − rollup `ts` | > 30 min: page header warns |
| Instrumentation version | `v` in each rollup | trend lines break at a version change |

| Field | Value |
|---|---|
| Question | Which numbers rest on enough data to show? |
| Target | every source ≥ 90% |
| Action | a hidden number names the missing record and the build slice that adds it (ticket 12: hidden until proven) |

---

## 5. Dropped (no decision served)

| Metric | Why dropped |
|---|---|
| Raw Claude token totals, tokens/day | `H4` and M09 carry the decision |
| Tokens/s, TTFT per model | bench diagnostics only, not a factory decision |
| Sessions, prompts, messages counts | activity, not outcome |
| Lines of code, commit counts alone | volume, not value; used only as M08 denominators |
| Cost by MCP server / skill | no routing decision reads it |
| "Saved $ at Sonnet prices" as a headline | replaced by `H1`; kept as M03 upper bound |
| Gate pass rate as a headline | gate pass is not acceptance; kept inside M14 |

---

## 6. Instrumentation backlog

Minimum new records, ordered by the headline they unlock.
Built from 29c's proposed links and 29b's gaps.

| # | Record | Written where | Written by | Unlocks | Closes |
|---|---|---|---|---|---|
| `I1` | Limit tee: `{ts, sess, five_hour.pct, five_hour.resets_at, seven_day.pct, seven_day.resets_at, model}`, no content | `~/.local/state/dots-overview/limits.jsonl` | `dots-statusline` (stdin already arrives there) | `H4`, `D4` reserve rule | 29b gap 6 |
| `I2` | Job fields on every delegate run: `job_id`, `attempt`, `retry_of`, `sess`, `task_ref`, `task_kind`, `queue_wait_s`, `route_reason_code` | `runs.jsonl` (new rows only) | `model-bench delegate` | `H2` `H5` M05 M12-15 | 29b gaps 2, 7, 9; 29c links 3, 4 |
| `I2b` | Outcome rows: `{run_id, job_id, disposition, applied_patch_sha, commit, edited_lines, escalated_to, ts, by}`; `unknown` after 24 h | `~/.local/state/model-bench/delegate-outcomes.jsonl` (append-only) | `model-bench delegate-result`, plus a PostToolUse hook that records `applied` when it sees `git apply <diff.patch>` | `H2` `H3` `H5` `H1` | 29b gap 1; 29c links 2, 4 |
| `I3` | `Delegated-by: model-bench <run_id> (<model>)` trailer when staged lines match an applied patch | commit message | `prepare-commit-msg` hook, from `I2b`'s patch sha | `H3`, churn | 29c links 1, 3 |
| `I4` | Claude turn extract: `{sess, promptId, agentId, model, tokens by type, C$, tags: [delegate_start run_id, delegate_result run_id, git_apply]}` | `~/.local/state/dots-overview/agent-metrics-cache/turns.jsonl` | `agent_metrics` refresh (it already parses transcripts); keeps data past the 30-day cleanup | `H5`, `H1`, M22 | 29b gaps 3, 4 |
| `I5` | Shadow cells: Claude Sonnet / Haiku via `claude -p` on bench tasks per kind, tokens and C$ | bench `runs.jsonl` (cell `claude-*/anthropic/claude-p`) | the nightly ratchet loop, capped at ≤ 2 limit pt/week | `H1` (C_j), M15 baseline | 29b gap 5 |
| `I6` | Limit calibration: `{k, k_ci, r2, n_days, other_use_share}` | `~/.local/state/dots-overview/obs/limit-calib.json` | weekly `obs calibrate` | `H1` in limit pt | 29a §6 item 1 |
| `I7` | Rework rows per commit: `{repo, sha, origin, added, churn14, reverted_by, ci_attempts}` | `~/.local/state/dots-overview/obs/rework.jsonl` | nightly read-only `obs rework` job | `H2` 14-day part, M05 | 29c link 9; 29b gap 10 |
| `I8` | `model` on ledger `session_start`/`subagent_start`; complete local tasks on PR merge | `~/.claude/ticket-desk/activity.jsonl`; Taskwarrior | `erp-track-hook`; `dots-task` | M15, M19 | 29c links 6, 7 |
| `I9` | Asks log: `{id, ts, kind, size, reversibility, urgency, shown_ts, answered_ts, answer, deadline, outcome}` | `~/.local/state/dots-overview/asks.jsonl` | the approval broker (ticket 20) | `H6`, M18 | 29c link 5 |
| `I10` | Review windows: join `I2b` timestamps with `focus_span` | derived view, no new writer | `obs` | `H6`, M17 | 29c link 8 |
| `I11` | `v` instrumentation version + coverage block in every rollup | `obs/YYYY-MM-DD.json` v2 | `obs rollup` | `H7` | ticket 12 |

> Cheapest high-value pair: `I1` (one tee, unlocks `H4` and fixes the
> reserve rule) and `I2`+`I2b` (unlock redo, FPY and acceptance).

---

## 7. Statistical honesty

**Minimum samples before a number shows**

| Metric type | Shows a value at | Before that |
|---|---|---|
| Rates (FPY, acceptance, escalation) | n ≥ 20 jobs in window | "7 of 20 jobs" progress, raw counts only |
| Per model × kind cell | n ≥ 10 | row greyed, "too few" |
| Cost per accepted job | n ≥ 10 accepted | raw sum only |
| Churn ratio | ≥ 20 commits aged ≥ 14 days, each side | "pending: x too young" |
| Shadow ratio per kind | ≥ 5 pairs | range E1×[0.2, 1.0], "uncalibrated" |
| Limit calibration `k` | ≥ 10 work days, R² ≥ 0.7 | `H1` in C$ only |
| Week-on-week change | both weeks n ≥ 20 and CIs apart | no arrow, no colour |

**Intervals**

1. Proportions: Wilson 95%. Example: 7 of 11 gated passes = 64%, CI 35–85%.
2. Ratios of sums (cost per job, overhead ratio): bootstrap over jobs, 1000 resamples.
3. Skewed costs and times: median and p90, never the mean alone.
4. `H1`: propagate the `r_kind` range and `k`'s CI; show low / mid / high.

**What our volume can detect**

| Jobs per week | Smallest real change in a ~70% rate we can see (80% power) |
|---|---|
| 20 | ~40 points |
| 50 | ~26 points |
| 200 | ~13 points |

So ticket 16's "revert on a > 5-point weekly drop" cannot run on live rates:
at our volume a 5-point move is noise. Proposal: revert decisions run on the
**bench** (fixed suite, paired before/after, same tasks, repeats); live
rates only open a bench re-run when their CIs separate.

**Before/after claims**

1. None until 2 full ISO weeks on each side, same instrumentation `v`.
2. At least 30 closed jobs each side, compared mix-adjusted by task kind.
3. Offload data starts 2026-12-07 (bench) and 2026-12-11 (first real jobs);
   the clock starts when `I2b` lands, not before.
4. Company deadline weeks skew the mix: note them in the weekly review.
5. Report "Δ with CI", or "not enough data: x/30 jobs, y/14 days".

**Known biases**

| Bias | Where | Guard |
|---|---|---|
| Survivorship | failed runs dropped from savings | O_j kept for every job |
| Selection | router sends hard jobs to strong cells | compare cells on the bench |
| Simpson / mix | kind mix shifts week to week | mix-adjusted FPY beside raw |
| Unit mix | sessions vs bench ids; C$ vs cash $ | section 2 rules |
| Cold shadow | shadow Claude runs start cold | note C_j leans high |
| Account-wide % | other devices move the limit | other-use share (M11) |
| Classifier labels | timetrack, kind labels | weekly spot-check of 10 |
