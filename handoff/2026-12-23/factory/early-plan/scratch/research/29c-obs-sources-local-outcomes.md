# 29c. Local data that could show work outcomes as coding is offloaded

Date 2026-12-11. Read-only survey. Only field names, counts and date ranges are recorded here; no message text or personal content was copied.
`nvidia-smi` showed a compute app (pid 3915090), so `llm sum` was not used.

---

## TL;DR

1. **Cost and routing are well measured. Outcome is not.** No source records "this offloaded task was accepted, redone, reverted or escalated".
2. **Delegate run to commit: no link.** `runs.jsonl` has 16 `kind: delegate` rows. None has `retry_of`, a commit sha, an apply/discard field or a task ref.
3. **`obs` rollups carry `escalations: null`** (`obs.py` line 145). The field is a placeholder.
4. **Best attention proxies today:** `agent-metrics.json` `waitingMin`, `prompts`; `metrics.json` `interruptions`, `contextSwitches`, `focusMin`; notifications app `Claude Code`.
5. **Best rework source is git.** Reverts and fixups are rare (1 revert in 206 commits of `dots` since Nov 1). Same-line churn must be computed.
6. **Trailers name only Claude models** (`Opus 5.5`, `Sonnet 5.5`, `Opus 5`, `Fable 5.1`, `Fable 5.2`, `Opus 4.8`). No qwen/deepseek/pi trailer exists, so offloaded commits cannot be told apart.
7. **No asks/approvals log exists yet.** Ticket 08 and research 23 are design only.
8. **Data is young.** Offload data starts 2026-12-07 (bench) and 2026-12-11 (first real offloaded tasks: 8 local, 15 openrouter). No before/after comparison is possible yet.

---

## 1. dots-overview state and outputs

Dir `~/.local/state/dots-overview/`. Producers: `~/.local/share/chezmoi/nix/pkgs/dots-overview/dots_overview/`.

| File | Fields (names) | Range / count | Measures | Reliability |
|---|---|---|---|---|
| `agent-metrics.json` | `days[30]` (`runs, prompts, activeMin, waitingMin, tokens, costUsd, subagentShare`), `periods.{today,week,month}` (+ `byAgent, byTicket, byModel, prev, delta`), `models`, `live` | 30 days, written every cycle | Claude spend per day, per session ("run"), per model; `waitingMin` = time waiting on the user | High for tokens. `costIsEstimate: true`. Source `agent_metrics.py` reads Claude transcript `usage` fields (4048 transcript files under `~/.claude/projects`, 67 dirs) |
| `agent-metrics.json` `.models` | `local.byModel[7]`, `openrouter.byModel[24]` (each `today/week/all`: requests, prompt, cached, out, wallSec), `openrouter.budget`, `savings` (`today/week/all`, `byLane`, `excluded.failedRuns`), `lanes`, `queue` | all-time | Offloaded runs, tokens, dollars, estimated savings vs a Claude tier | Tokens high. Savings is an estimate (`isEstimate: true`). Failed runs excluded from savings |
| `obs/YYYY-MM-DD.json` | `routes.{claude,local,openrouter}` (`tasks, turns/requests, usd, tokens, gated, passed, passRate, failures, medianWallSec, models`), `cheapShare.{tasks,tokens}`, `claude.{freshTokens, weekFreshToDate, weekly_fraction}`, `savings`, `bench.{runs,passed}`, `candidates.added`, `escalations` | 8 files: 11-30, 12-02, 12-03, 12-05, 12-07, 12-08, 12-10, 12-11 (11-30 to 12-05 have no offload rows). Closed days are final and never rewritten | Daily cheap share, gated pass rate, cost per task, wall time | See below |
| `obs/report-latest.json` (+ `.md`) | `kpis` (`tasks, cheapShareTasks, cheapShareTokens, passRate, costPerTask, claudeFresh, usd`, each `cur/prev/delta`), `models[]`, `savings`, `claude`, `candidates`, `flags` | 1 report; rules in `data/obs_rules.json` | Week-on-week KPIs and flags | `passRate.prev` and `costPerTask.prev` are null (no prior week) |
| `obs/candidates.jsonl` | `base, cell, gateArgv, promptSha256, reason, repo, routed, run, status, ts, v` | 9 rows: `fail_gate` 4, `infra_error` 3 (budget cap), `timeout` 1, `refused` 1 | Failed delegate runs waiting to become bench tasks | Ids and hashes only. Counts failures, not what happened next |
| `metrics.json` | `days[72]` (`workedMin, humanMin, agentOnlyMin, tasksDone, commits, screenSec, loginTs, logoutTs`), `periods.*` (`focusMin, deepWorkMin, contextSwitches, interruptions, tasksDone, prsMerged, prsReviewed, ticketsClosed, commits, topTickets`), `sources` (all `ok`) | 72 days | Worked time, focus, interruptions, tasks done, PRs merged per day/week | `tasksDone` counts completed Taskwarrior tasks (not offload-specific). `interruptions` = prompts + nudges (`metrics.py` line 338) |
| `attention.json` | `items[]` (`kind, urgency, waiting, ageSec, startedAt, section`), `counts` (`waiting, previous, failed, total, inbox.*`) | live snapshot, 13 items | What waits on the user right now | Snapshot only, no history |
| `activity.json`, `heatmap.json` | `buckets.{today,week,month,quarter}` (`workedSec, tasksDone, byProject, byApp, byAgent, byRef`); `days[119]` (`workedSec, done, score`) | 119 days | Time and done-count by project/ref | Aggregates only |
| `away.json` | `gaps[]` (`startTs, endTs, category, answered, minutes`) | 16 gaps | Away time (not agent work) | Good for subtracting away time from lead time |
| `sessions.jsonl` | `ts, action (prompt/stop/session/end), sess, agent, pane, tab, workspace, cwd, ticket, prompt_head, transcript` | 5001 rows, 2026-11-10 to 12-11. `ticket` set on 1929 rows. Actions: prompt 2445, stop 2046, session 394, end 116 | Session lifetime, prompts per session, ticket per session | Medium. `prompt_head` is message text, do not copy |
| `turn/<sess>.json`, `verdicts/<sess>.json` | `turn`: `ts, prompt...`; `verdicts`: key to `{verdict, blocked, ts}` | 75 turn files | Per-turn task relatedness verdict (`related`) | Unknown how complete. `turn` holds prompt text |
| `declared/<sess>.json`, `task-log.jsonl` | declared: `sess, ts, uuid, ref, title, project, pane`. log: `v, ts, kind, sess, ref, project` | 345 log rows 2026-10-28 to 12-11: new 184, switch 66, promote 44, declare 37, none 14 | Which session worked on which task, task switches | High for binding, one row per declare event. No completion event |
| `notifications.jsonl` | `ts, app, summary, body (only for allowed apps), urgency, id` | 5099 rows (3 corrupt lines), 2026-11-16 to 12-11. Apps: Thunderbird 1588, Slack 1505, `Claude Code` 962, mdr 433, dots-ops 125 | Interruptions by app | Good for count and timing. Body stored only for allowlisted apps |
| `gh-meta.json` | `refs{gh:Org/repo#N: updatedTs, individual, mention, feedback}` | cache of review-feedback flags | PR needs-attention flags | Cache, no history |

**Escalation in `obs`:** only the `escalations: null` placeholder. `report.py` and `obs.py` hold no escalation logic.
**What "task" means in `obs`:** Claude "task" = a session with at least one turn (`routes.claude.tasks`). Offload "task" = a `task` id in the bench event. So Claude tasks and offload tasks are different units, and `cheapShare.tasks` mixes them.
**Pass rate:** `passed / gated`, where gated means the caller supplied `--gate`. It measures the gate, not whether the diff was kept.

---

## 2. Task tracking, timetrack, ActivityWatch

### 2a. `dots-task` / Taskwarrior (local tasks)

Wrapper `~/.local/bin/dots-task` runs `dots-overview task` (`task.py`). Store: Taskwarrior (`~/.task/taskchampion.sqlite3`), via `tw.py`.

| Item | Fact |
|---|---|
| Task fields | `uuid, description, entry, modified, status, start, end, due, depends, project, tags, urgency` + UDAs `agent, estimate, pane, parentref, priority, ref, sess, src, srcstate, srcsync, url, wspace` |
| Counts (2026-12-11) | 1629 tasks: completed 1083, pending 399, deleted 147 |
| `src` | erp 946, gh 337, claude 191 (local tasks), lanes 144 |
| `claude` tasks | 191: pending 185, deleted 6, **0 completed**. Earliest entry 2026-10-28 |
| Binding | `sess` set on 73 tasks, `agent` on 204, `pane` on 73. Session to task also in `declared/` and `task-log.jsonl` |
| `srcstate` | `pr:merged` 219, `task:gone` 406, `hd:gone` 404, `todo:open` 132, `pr:open` 56, `pr:closed` 38, `review:open` 13 |
| Outcome use | Lead time = `end - entry` (1230 tasks have `end`). `pr:merged` / `pr:closed` give PR outcome for `gh` tasks. `start` (64 tasks) gives work start |
| Reliability | `end` is set for ERP/GH tasks when the source closes them. Local `claude` tasks are never completed, so no lead time for agent-created work. No field for "model that did it" or "redone" |

### 2b. Activity ledger

`~/.claude/ticket-desk/activity.jsonl` (+ `.1`, rotated at 2 MB), written by `~/.local/bin/erp-track-hook`, read by `~/.local/bin/agent-claims`.

| Field | Values |
|---|---|
| Fields | `ts` (ISO string), `ev`, `sid`, `aid`, `atype`, `cwd`, `repo`, `pane`, `task`, `tool`, `doctype`, `name`, `tasks`, `hds`, `status`, `reason`, `action`, `pr` |
| Range | 2026-11-20 to 2026-12-11 (9244 rows incl. current file) |
| Events | `subagent_stop` 3359, `subagent_start` 1889, `prompt` 1672, `stop` 1339, `erp_write` 493, `session_start` 214, `push` 116, `session_end` 84, `pr` 78 (`create` 44, `merge` 34) |
| `atype` (subagent) | `workflow-subagent` 1691, `general-purpose` 155, `pstack:poteto-agent` 38 |
| Outcome use | Session to PR create/merge to ERP status writes (`Resolved` 40, `Completed` 32 in the older file). Gives lead time from `session_start`/`prompt` to `pr merge`. Subagent counts show how much work ran as subagents |
| Gaps | `atype` is a role, not a model. Model is not logged. 2 of 3 lines of `.1` may be malformed (a few lines fail JSON parse). `pr` rows carry `pr` but no sha |

### 2c. timetrack

`~/.local/share/timetrack/work.db` and `private.db` (sqlite, read `mode=ro`). Read allowed for models since 2026-12-10.

| Table | Fields | Rows | Outcome use |
|---|---|---|---|
| `work.db work_session` | `opened_ts, closed_ts, attendance_day, open_trigger (aw/clockd/hotkey/sheet), close_trigger (aw/logout/quiet/quiet_recovered/sheet)` | 76 (2026-10-01 to 12-11) | A day = a session. Worked time |
| `work.db clock_event` | `ts, session_id, kind (run_start 332, run_stop 331, attest 151, session_open 76, session_close 70), ticket, actor, provenance, confidence` | 960; `ticket` set on 157 | Run intervals, ticket attribution (16% of events) |
| `work.db ticket_minutes` | `ticket, attendance_day, minutes, human_minutes, agent_minutes, status` | **0 rows** | Would give human vs agent minutes per ticket. Empty |
| `work.db deduction`, `day_edit(_log)`, `day_class` | away categories, hand edits, day type | 149, 18/53, 92 | Away time to remove from lead time |
| `private.db term_segment` | `day, start_unix, end_unix, seconds, pane_id, agent_session, agent_name, task_uuid, ref, project, activity, verdict (work/unproductive/delegated), labelled_by (llm/title/session/token/none), model` | 5458 (2026-10-27 to 12-11). `ref` on 2572, `task_uuid` on 4118. `verdict`: work 5319, unproductive 138, delegated 1. `model` = `qwen3-coder:30b` on 1219 rows (the classifier model, not the agent) | Human terminal time per task/ref. The `delegated` verdict exists but is used once |
| `private.db term_day` | `day, task_uuid, ref, project, agent_name, verdict, seconds` | 359 | Per-day human terminal seconds per task |
| `private.db focus_span` | `start_unix, end_unix, pane_id, agent_session, ticket_token, cwd, ...` | 5824 spans, 2026-10-28 to 12-11; `agent_session` on 4693 | Which pane/agent the user looked at, with start/end. Best direct attention-per-agent-session data |
| `private.db prompt_log` | `ts_unix, kind (leave_backfill, login_why), outcome (shown)` | 41 | Timetrack prompts to the user; not agent asks |
| `private.db web_visit` | `domain, ticket, task_uuid, activity, verdict, agent_share, model` | 2812 | Browser time per ticket |

Reliability: focus_span and term_segment are machine-recorded and dense. Task labels come from an LLM classifier (`labelled_by`), so they have label error. Do not copy `activity` or `url` text.

### 2d. ActivityWatch

`~/.local/share/activitywatch/aw-server-rust/sqlite.db`. `aw-server` is running.

| Bucket | Type | Events | Range |
|---|---|---|---|
| `aw-watcher-afk_desktop-snoorullah` | `afkstatus` (`data.status`: not-afk/afk) | 366 | 2026-10-14 to 12-11 |
| `aw-watcher-window_desktop-snoorullah` | `currentwindow` | 23237 | 2026-10-14 to 12-11 |
| `aw-watcher-web-firefox_desktop-snoorullah` | `web.tab.current` | 14847 | 2026-10-23 to 12-11 |

Use: active (not-afk) time and window focus for attention minutes. Already consumed by `metrics_aw.py` and timetrack. Not task-linked on its own.

---

## 3. herdr

| Item | Fact |
|---|---|
| Live state | `herdr api snapshot` (no state file of history). Fields per agent/pane: `agent, agent_session{...}, agent_status, cwd, display_agent, focused, pane_id, tab_id, workspace_id, tokens{...}, terminal_title`. Now: 11 agents, 18 panes, 10 workspaces, 16 tabs |
| History | `~/.config/herdr/herdr-server.log`, 3880 lines, 2026-12-02 to 12-11. Events: `tab.focus` 1115, `workspace.focus` 768, `pane.spawn.start` 147, `pane.spawned` 147, `pane.exit` 68, `workspace.close` 5, `tab.rename` 8 |
| Other | `~/.local/state/herdr/` has plugins and `agent-detection/status.toml`, no run history |
| Outcome use | Pane spawn/exit = coarse run lifetime and count. Focus events = coarse attention switches. `dots-overview` already mirrors live status into `sessions.jsonl` and `agent-metrics.json` `live` |
| Gaps | Log has no agent model, no task id, no result. `pane.exit` has no exit reason of interest. Log history starts only 2026-12-02 |

---

## 4. Git and GitHub as outcome source

Repos (paths only).

| Group | Paths |
|---|---|
| Dots | `~/.local/share/chezmoi` (576 commits since 2026-03-13; remote `snoorullah/dots`; 26 worktrees listed, 136 branches); 24 dirs in `~/.local/share/chezmoi/.claude/worktrees/` (e.g. `feat-delegate`, `feat-model-bench`, `fix-*`); `~/work/dots`, `~/work/dots-clone`, `~/work/dots-wt` |
| Other personal | `~/work/mdr` (178 commits since Nov 1), `~/work/mdr-wt`, `~/work/mdr-baseline`, `~/walls` |
| Company | `~/work/work-infra` (196 commits since Nov 1) and many `~/work/work-infra-*` / `~/work/wt-*` worktrees; `~/work/work-app` (661), `~/work/work-app-ci` (333), `~/work/work-app-wt-*`; `~/work/work-deploy` (5), `~/work/work-charts` (2), `~/work/work-books`, `~/work/work-org-core`, `~/work/work-platform`, `~/work/work-org-mcp`, `~/work/work-outreach`, `~/work/work-org-today` |

| Signal | Finding | Reliability |
|---|---|---|
| Reverts | Subject `^revert` since 2026-11-01: dots 1, mdr 1, work-app 1, work-infra 0 | Low volume, so only tells big failures. Squash-merge may hide intermediate reverts |
| Fixup / squash | `fixup!`/`squash!` since Nov 1: 0 in every repo checked | Not used, so useless as is |
| Same-line churn | Not precomputed. Needs `git log -L` / `git blame` on merged hunks within N days | Best rework signal. Must be computed. Costly on `work-app` |
| Trailers | `Co-Authored-By: Claude ...` only. Since Nov 1 in dots (grep lines): Opus 5.5 ~102, Sonnet 5.5 ~43, Opus 5 12. work-infra: Opus 5.5 ~105, Sonnet 5.5 ~57, Opus 5 ~48, Fable 5.1 ~9. work-app: Opus 5.5 ~655, Fable 5.1 ~244, Fable 5.2 133, Opus 4.8 43 | Reliable for Claude, but one trailer per commit regardless of who wrote the diff. No `Assisted-by`, no qwen/deepseek/pi value. (Counts are grep lines over `git log` and may include a commit more than once on branches) |
| PR data (`gh`) | Authed as `snoorullah`. `gh pr list --state all --author @me --json number,state,mergedAt,createdAt,reviewDecision` works (work-infra: 100 PRs, MERGED 85, OPEN 12, CLOSED 3, from 2026-11-10). Heavy fields (`commits`, `reviews`) in one list call hit the GraphQL node limit, so fetch per PR | High for merged/closed and time to merge. Review rounds need per-PR `gh pr view --json reviews,commits` |
| CI reruns | `gh run list --json attempt,conclusion` returns `attempt`. `attempt > 1` = rerun. Seen: most recent runs `cancelled` | High. Per-repo cost of API calls |
| Ledger overlap | Activity ledger `pr` rows (create 44, merge 34) | Cross-check for PR counts |

None of these tell which model wrote a commit.

---

## 5. Model bench records

`~/.local/state/model-bench/`: `runs.jsonl` (750 rows, 2026-12-07 to 12-11), `spend.jsonl`, `runs/<id>/` (757 dirs), `cells/`, `work/`. Writer `nix/pkgs/model-bench/model_bench/{record,delegate,runner}.py`.

| Item | Fact |
|---|---|
| Top-level fields (all rows) | `v, run_id, ts, task_id, task_hash, base, stack, env, preflight, outcome, metrics, artifacts` |
| Extra on delegate rows (16) | `kind: "delegate"`, `prompt_sha256`, `requested_model`, `route_reason`, `routed` (cloud 15, local 1), `reserve_override` (14) |
| `outcome.status` (all 750) | pass 377, refused 162, infra_error 96, fail_scope 47, fail_gate 34, agent_error 27, timeout 7 |
| `outcome.status` (16 delegate) | pass 7, fail_gate 4, infra_error 3, timeout 1, refused 1 |
| Delegate `outcome` | `diff_lines, files, gate_result, gates, scope_violations, upstream_errors, bridge_denied, limit, reason` |
| Delegate `metrics` | `cost_usd, prompt_tokens, generated_tokens, cached_tokens, requests, turns, wall_s, total_s` |
| Delegate `artifacts` | `diff` (diff.patch path), `transcript`, `bridge_log`, `usage`, `budget`, `gate_dir`, `dir` |
| `retry_of` | Written by `delegate.py` line 261 only when the cloud tier retries a local attempt. **0 of 16 rows have it** (the one local run timed out; the string `retry_of` is absent from the file) |
| `task_id` | `delegate-<12 hex>`, derived from the prompt. No ERP/HD/TASK ref, no session id |
| Link to a commit | **None.** `delegate.py` states it never applies, merges or pushes. It prints `git apply <diff>`. The `base` field is the base commit sha (16 of 16 set), so the diff's origin is known, but the applied result is not recorded anywhere |
| Link to task | None in the run. Dots-overview `sessions.jsonl` / `task-log.jsonl` record the Claude session that called, but the bench row has no `sess` |

What it measures: completed-by-gate (`pass`), failed gate, refused, infra failure, retry (when written), cost, wall time. What it cannot measure: accepted, edited by hand, discarded, reverted.

---

## 6. Notifications, asks, approvals

| Source | Fact | Use |
|---|---|---|
| `~/.local/state/dots-overview/notifications.jsonl` | 5099 lines (see section 1). `Claude Code` 962, `dots-ops` 125, Slack 1505, Thunderbird 1588 | Count of times an agent or other app asked for the user. `Claude Code` notifications come from `~/.config/dots-mux/claude-notify.sh` (Notification hook) and mean "needs you" |
| `~/.local/state/dots-ops/log.jsonl`, `queue/`, `pending/`, `relayed/` | dots-ops event log and queues (not surveyed in depth) | Possibly ops alerts, not agent asks. Unknown |
| `~/.local/state/dots-overview/attention.json` | Live items, no history | Snapshot only |
| Asks log (ticket 08) | **Does not exist.** `issues/08-role-and-attention.md` and `research/23-approval-broker.md` specify the ask fields (what happens on yes/no/ignore, urgency, size, reversibility, recommendation) and a 30 min/day cap, but nothing writes them yet | Needed for attention minutes |
| `~/.claude/ticket-desk/takeover.txt` | 367 bytes, a manual take-over list | Not an outcome log |
| Claude Code `Stop` hook with `erp-track-hook` | Blocks once when work shipped without an ERP write; ledger `stop` rows (1339) | Count of stops, not of asks |

---

## Gaps, ordered by value

1. **No accepted/rejected record for an offloaded diff.** Gate pass is not acceptance.
2. **No commit to run link.** Cannot say which commits came from delegate output, or which were later fixed.
3. **No model on commits or tasks.** Trailers name only Claude models, and the ledger and tasks carry no model.
4. **No escalation event.** `obs` has `escalations: null`; `retry_of` is written but unused so far; no record of "cheap model failed, Claude redid it".
5. **No asks log**, so attention minutes can only be proxied (`waitingMin`, `focus_span`, notifications).
6. **Local tasks never complete.** 185 of 191 `claude` tasks are pending, so lead time for agent tasks is unavailable.
7. **`ticket_minutes` is empty** (0 rows), so no human/agent minutes per ticket from timetrack.
8. **Unit mismatch.** Claude "task" = session; offload "task" = bench task id. `cheapShare.tasks` mixes them.
9. **Baseline too short.** Offload data starts 2026-12-07; real offloaded tasks only 2026-12-11 (local 8, openrouter 15). Claude history is 30 days of `days[]` plus `obs` from 2026-11-30.

---

## Proposed links (small, additive)

| # | Add | Where | Closes gap |
|---|---|---|---|
| 1 | `Delegated-by: model-bench <run_id> (<routed model>)` trailer on commits that apply a delegate diff; `model-bench delegate` prints the trailer with the `apply` line | `delegate.py` output + commit habit/hook | 2, 3 |
| 2 | `outcome_applied: applied/edited/discarded` + `applied_commit` written back by the caller (`model-bench delegate-result <run_id> --applied <sha>` or `--discard`), as an append-only `delegate-outcomes.jsonl` (never rewrite `runs.jsonl`) | model-bench | 1, 4 |
| 3 | `task_ref` (TASK-/HD-/local:) and `sess` on every delegate run, from `CLAUDE_CODE_SESSION_ID` and `dots-task current` | `delegate.py` run record | 2, 8 |
| 4 | Real escalation event: when Claude redoes a delegate task, append `{run_id, escalated_to, reason}` (same outcomes file); fill `obs` `escalations` from it | `obs.py` line 145 | 4 |
| 5 | Asks log: one line per ask `{id, ts, kind, size, reversibility, urgency, asked_ts, answered_ts, answer, deadline, outcome}`, written by whatever shows the ask; attention minutes = sum of `answered_ts - asked_ts` bounded by `focus_span`/AFK | ticket 08 broker | 5 |
| 6 | `model` field on activity ledger `subagent_start` and `session_start` rows | `erp-track-hook` | 3 |
| 7 | Complete local tasks when the bound PR merges (or when the agent stops with `ERP-tracked`), so `end - entry` exists | `dots-task` / `agent-claims` | 6 |
| 8 | Populate `ticket_minutes` or compute `human_minutes` vs `agent_minutes` from `term_segment` + ledger in `obs` | timetrack/obs | 7 |
| 9 | Rework job (weekly, read-only): per merged PR, count lines in the diff changed again within 14 days (`git log -L` or blame), plus reverts, CI `attempt > 1`, review rounds; join to the trailer from link 1 | new `obs` rule | rework |
| 10 | Rule: count units consistently (task = bound task ref, not session) before comparing cheap share over time | `obs.py` | 8 |

Minimum for a first honest before/after: links 1, 2, 3 (cheap, in model-bench) plus link 9 (rework from git). Attention needs link 5.
