# 29a. Claude Code usage observability sources

Date 2026-12-11. Claude Code `2.1.345`. Read-only research.
Evidence tags: `[doc]` = code.claude.com/docs page, `[local]` = measured on this machine, `[test]` = ran a tiny haiku `-p` call (about $0.018) against a localhost receiver.

---

## TL;DR

1. **Real weekly-limit fraction IS readable.** Statusline stdin has `rate_limits.seven_day.used_percentage` (0-100) and `resets_at` (epoch s). `[doc]` statusline page.
2. Caveats: Pro/Max/Ultra only, only after the first API response, each window may be absent. **Not verified live here** (statusline stdin is not logged on this box).
3. It is a **percentage of an opaque denominator**. Tokens/dollars behind the limit are NOT exposed.
4. Per-request tokens, 5m/1h cache split, model, request id: in transcripts `[local]` and OTel `api_request` events `[test]`.
5. `costUSD` per message is **absent** from transcripts. Per-session `totalCostUSD` exists in `cost-state` lines (list-price estimate).
6. Subagent tokens are in separate files `<session>/subagents/agent-<id>.jsonl` plus `.meta.json` (model, agentType). `[local]`
7. OTel to a localhost OTLP/HTTP receiver **works** `[test]`. Metrics carry `query_source` (`main`/`subagent`/...) and `model`.
8. Best design: statusline tee (weekly %), OTLP receiver (per-request truth), transcripts (backfill).
9. Key gap: no mapping percent-of-limit to tokens. Must be learned by regression, per model, as an estimate.

---

## 1. Session transcripts `~/.claude/projects/**/*.jsonl`

Measured: 4046 files, 5.7 GB. 3981 of them live under `<session>/subagents/`. Sampled 30 files, 29835 lines.

| Aspect | Fact |
|---|---|
| Granularity | One JSON line per event. One `assistant` line per API response. |
| Latency | Written as the session runs (seconds). |
| Collect | `tail`/inotify and parse. Local only. |
| Retention | Deleted after `cleanupPeriodDays` (default 30) `[doc]` costs page. Stats cache is not. |

**Line types seen** (count in sample): `attachment` 11275, `data-flow-records` 3935, `assistant` 3580, `user` 2089, `api-request-blob` 1386, `queue-operation` 1130, `api-request` 981, `mode`, `atis-latch`, `last-prompt`, `ai-title`, `permission-mode`, `api-request-route`, `pr-link` 465, `system` 458, `session-owner`, `file-history-snapshot`, `tools-used`, `cost-state` 2.

**Assistant line, per-message usage** (`message.usage.*`, present on 3580/3580):

| Field | Note |
|---|---|
| `input_tokens` | uncached input |
| `output_tokens` | includes thinking |
| `cache_read_input_tokens` | |
| `cache_creation_input_tokens` | total write |
| `cache_creation.ephemeral_5m_input_tokens` | 5m split, always present |
| `cache_creation.ephemeral_1h_input_tokens` | 1h split, always present |
| `output_tokens_details.thinking_tokens` | 3433/3580 |
| `server_tool_use.web_search_requests`, `.web_fetch_requests` | 3436/3580 |
| `service_tier`, `inference_geo`, `speed`, `iterations`, `fallback_credit` | |

Example (no content): `{"input_tokens":2,"cache_creation_input_tokens":73054,"cache_read_input_tokens":0,"cache_creation":{"ephemeral_5m_input_tokens":73054,"ephemeral_1h_input_tokens":0},"output_tokens":1,"service_tier":"standard"}`

**Other per-line fields**

| Field | Where | Note |
|---|---|---|
| `message.model` | assistant | `claude-opus-5-5` 2161, `claude-opus-5` 861, `claude-sonnet-5-5` 522, `claude-fable-5-2` 33, `<synthetic>` 3 (skip these) |
| `message.id` | assistant | Anthropic message id |
| `requestId` | 3577 assistant lines | API request id |
| `sessionId`, `timestamp`, `uuid`, `parentUuid`, `version`, `cwd`, `gitBranch`, `entrypoint`, `userType`, `slug` | most lines | |
| `isSidechain` | true on subagent lines | |
| `agentId` | subagent lines and `api-request*` lines | |
| `promptId` | user and some others | joins to OTel `prompt.id` |
| `effort`, `perTurnEffort`, `advisorModel`, `thinkingDurationMs`, `permissionMode`, `permissionDecision`, `attributionAgent` | assistant/other | |
| `message.content[].type=tool_use` `.name` | assistant | top tools: Bash 1455, AskUserQuestion 61, SendMessage 56, Agent 43 |
| `api-request.querySource` | e.g. `agent:builtin:workflow-subagent` | tells main vs subagent vs workflow |
| `system` subtypes | | `turn_duration` (`durationMs`, `messageCount`), `stop_hook_summary`, `away_summary`, `compact_boundary`, `informational`, `local_command`, `agents_killed` |
| `pr-link` | | `prNumber`, `prUrl`, `prRepository` |
| `session-owner` | | account and org UUIDs, `via`. Identity, treat as private. |
| `cost-state` | session level | `totalCostUSD`, `totalAPIDuration`, `totalToolDuration`, `totalDuration`, `startTime`, `totalLinesAdded/Removed`, `modelUsage` (keys by model), `hasUnknownModelCost` |

**Subagents** `[local]`
- File: `<project>/<sessionId>/subagents/agent-<agentId>.jsonl` (+ `.meta.json`).
- Lines there: `isSidechain:true`, `agentId` set, full `assistant.message.usage`.
- `.meta.json` keys: `agentType`, `isBuiltIn`, `launchedOnNamedModel`, `description`, `toolUseId`, `spawnDepth`, `model`, `pickedEffortModel`, `finished`.
- Parent link: `toolUseId` (the Agent tool_use in the parent file).
- Workflow agents appear here too (`querySource` `agent:builtin:workflow-subagent`); `~/.claude/projects/<proj>/<session>/workflows/` also exists (contents not inspected).

**Caveats**
- `costUSD` per message: **absent** `[local]`. Compute from list prices yourself.
- Streaming can write several lines with the same `message.id`/`requestId`; dedupe on `requestId` or `message.id` (not verified how often; check before summing).
- Local only: other devices and claude.ai are not here.
- Schema is undocumented and changes often (line types here are not in the docs).

---

## 2. OpenTelemetry `[doc]` monitoring-usage + `[test]`

Enable: `CLAUDE_CODE_ENABLE_TELEMETRY=1`, `OTEL_METRICS_EXPORTER`, `OTEL_LOGS_EXPORTER` (otlp|prometheus|console|none), `OTEL_TRACES_EXPORTER` (beta, also needs `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`).

| Aspect | Fact |
|---|---|
| Local endpoint | **Works.** Test: OTLP `http/json` to `http://127.0.0.1:4318` got `/v1/logs` and `/v1/metrics` POSTs. |
| Protocol default | `http/protobuf` (v2.1.323+); `grpc` must be set for `:4317`. |
| Prometheus | pull at `http://localhost:9464/metrics` (not tested). |
| `console` exporter | produced no output in my `-p` test (stdout/stderr). Use OTLP. |
| Latency | metrics every 60 s (`OTEL_METRIC_EXPORT_INTERVAL`), logs 5 s (`OTEL_LOGS_EXPORT_INTERVAL`). Delta temporality default. |
| Needs | no network beyond localhost. |
| Scope | per process. Set in `settings.json` `env` to cover every session. |

**Metrics** `[doc]`

| Metric | Unit | Extra attributes |
|---|---|---|
| `claude_code.token.usage` | tokens | `type` = input/output/cacheRead/cacheCreation; `model`, `query_source`, `speed`, `effort`, `agent.name`, `skill.name`, `plugin.name`, `mcp_server.name`, `mcp_tool.name` |
| `claude_code.cost.usage` | USD | same attribution set |
| `claude_code.session.count` | n | `start_type` fresh/resume/continue/agents_view |
| `claude_code.lines_of_code.count` | n | `type` added/removed, `model` |
| `claude_code.commit.count`, `claude_code.pull_request.count` | n | |
| `claude_code.code_edit_tool.decision` | n | `tool_name`, `decision`, `source`, `language` |
| `claude_code.active_time.total` | s | `type` user/cli |

Seen in my test: session.count, cost.usage, token.usage, active_time.total. Extra attrs observed: `canonical_model`, `anthropic.plan`, `anthropic.provider`, `anthropic.custom_base_url`.
Standard attrs: `session.id`, `organization.id`, `user.account_uuid`, `user.email`, `terminal.type`, `app.version` (opt-in), `vcs.*` (opt-in).
`query_source` values: `main`, `subagent`, `auxiliary`, `plugin_model_complete`, `plugin_model_classify`. Metrics have **no** `agent_id` (cardinality).

**Events (logs)** `[doc]`, names `claude_code.<x>`: `user_prompt`, `assistant_response`, `tool_result`, `tool_decision`, `api_request`, `api_error`, `api_refusal`, `api_request_body`, `api_response_body`, `api_retries_exhausted`, `compaction`, `skill_activated`, `subagent_completed`, `mcp_server_connection`, `plugin_loaded`, `hook_registered`, `hook_execution_start/complete`, `permission_mode_changed`, `auth`, `internal_error`, `safety_event`, `system_prompt`, `retention_sweep`, `at_mention`, `managed_settings_resolved`, `feedback_survey`.

`api_request` attributes `[test]`: `model`, `canonical_model`, `cost_usd`, `cost_usd_micros`, `duration_ms`, `ttft_ms`, `input_tokens`, `output_tokens`, `cache_read_tokens`, `cache_creation_tokens`, `cache_creation_5m_tokens`, `cache_creation_1h_tokens`, `cache_outcome`, `cache_ttl`, `context_window_size`, `speed`, `effort`, `query_source`, `request_id`, `client_request_id`, `prompt.id`, `session.id`.
Events (not metrics) carry `agent_id`, `parent_agent_id` (v2.1.310+), and `workflow.run_id` (`wf_`), `workflow.name`. `[doc]`
`subagent_completed` attributes: listed by name only; **unknown** (page truncated in my read).

**Content gates** (all default off): `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_ASSISTANT_RESPONSES`, `OTEL_LOG_TOOL_DETAILS`, `OTEL_LOG_TOOL_CONTENT`, `OTEL_LOG_RAW_API_BODIES`.

**Privacy note** `[test]`: even with gates off, `user_prompt` carried `prompt`/`prompt_text` keys in my run, and every record carries `user.email`. Inspect the payload before storing; drop those keys in the receiver.

**Caveats**
- `cost_usd` is a client-side list-price estimate, not the subscription bill. `[doc]`
- Telemetry starts at process launch; sessions already running are not covered.
- No rate-limit or weekly-limit data in any metric or event (none documented, none seen).

---

## 3. Statusline JSON on stdin `[doc]` statusline page

Config here: `settings.json` `statusLine.command = ~/.local/bin/dots-statusline`, which already pipes stdin to claude-powerline and `dots-overview`. A tee there is the collection point.
Latency: event-driven (after each assistant message, mode change, etc.) plus optional `refreshInterval` (min 1 s). Also re-runs when a limit window passes its `resets_at`.

| Field | Meaning / condition |
|---|---|
| **`rate_limits.five_hour.used_percentage`** | 0-100. Pro/Max/Ultra only, after first API response, window may be absent. |
| **`rate_limits.five_hour.resets_at`** | epoch seconds |
| **`rate_limits.seven_day.used_percentage`** | 0-100. **The weekly limit.** |
| **`rate_limits.seven_day.resets_at`** | epoch seconds |
| `rate_limits.spend_limit.used_percentage`, `.resets_at`, `.used_usd`, `.limit_usd`, `.period` | only behind a Claude apps gateway |
| `cost.total_cost_usd` | client list-price estimate, resets on `/clear` |
| `cost.total_duration_ms`, `cost.total_api_duration_ms`, `cost.total_lines_added`, `cost.total_lines_removed` | |
| `context_window.total_input_tokens`, `.total_output_tokens`, `.context_window_size`, `.used_percentage`, `.remaining_percentage` | last response only, not cumulative |
| `context_window.current_usage.{input_tokens,output_tokens,cache_creation_input_tokens,cache_read_input_tokens}` | last call; null early |
| `exceeds_200k_tokens`, `fast_mode`, `effort.level`, `thinking.enabled` | |
| `model.id`, `model.display_name` | (shown in doc example; not in the rows I read) |
| `session_id`, `session_name`, `prompt_id`, `transcript_path`, `version`, `output_style.name` | |
| `cwd`, `workspace.{current_dir,project_dir,added_dirs,git_worktree,repo.{host,owner,name}}` | |
| `prompt_cache.*` (hit_ratio, warm, misses...) | main conversation only, v2.1.251+. Exact fields in doc "prompt cache fields". |
| `pr.{number,url,review_state,kind}`, `worktree.*`, `agent.name`, `vim.mode` | conditional |

**Reliability**
- Percent is server-reported and global to the account, so it includes claude.ai and other devices. Good for "real weekly burn", bad for attributing to one session.
- Value moves in steps (when the response headers update), precision of decimals unknown. **Unknown:** rounding granularity.
- Any one session sees it only after its first response; idle machine = no new samples. Sample from every session and keep the max `resets_at` window.
- `/usage` shows the same bars; if its endpoint is rate limited it shows "last-known usage" up to 60 min old. `[doc]` costs

---

## 4. `/usage`, `/cost`, `claude -p`, hooks

**`/usage`** `[doc]` costs. Interactive only (no machine output found). Shows Session block (estimated cost, API/wall duration, lines, `Usage by model` with input/output/cache read/cache write), `Prompt cache (main)` line, plan usage bars (5h and weekly), usage-credits row, and **attribution of recent usage to skills, subagents, plugins, MCP servers as % of total** (24h `d` / 7d `w`), computed from local history. `/cost` is not documented separately in what I read (**unknown** if alias).

**`claude -p --output-format json`** `[test]` (fields present in my run):

| Field | Note |
|---|---|
| `type`,`subtype`,`is_error`,`stop_reason`,`terminal_reason`,`api_error_status` | |
| `duration_ms`,`duration_api_ms`,`ttft_ms`,`num_turns` | |
| `total_cost_usd` | list-price estimate; `--resume` reports whole conversation |
| `usage.{input_tokens,output_tokens,cache_creation_input_tokens,cache_read_input_tokens,cache_creation.{ephemeral_5m,ephemeral_1h}_input_tokens,output_tokens_details.thinking_tokens,server_tool_use,service_tier,speed,iterations}` | |
| `modelUsage.<model>.{inputTokens,outputTokens,cacheReadInputTokens,cacheCreationInputTokens,cacheCreationEphemeral5m/1hInputTokens,webSearchRequests,costUSD,contextWindow,maxOutputTokens,thinkingTokens,canonicalModel,provider,costBasis}` | per-model, includes subagent models |
| `subagent_stats.{spawned,completed,failed,killed.*,refused.*,by_type,max_depth,...}` | Agent-tool counts |
| `permission_denials`, `session_id`, `uuid`, `fast_mode_state`, `safety_stops`, `credential_expires_at` | |
| rate limits | **none in this output** `[test]` |

`stream-json` adds `system/api_retry` (`attempt`, `error`, `retry_delay_ms`), `system/init` (model, tools, mcp_servers, plugins), and `parent_tool_use_id` to tie subagent messages to their Agent call. `[doc]` headless. A `rate_limit_event` message type: **unknown** (SDK page not read in full).

**Hooks** `[doc]` hooks page (first 100k chars of 305k read)
- Common: `session_id`, `prompt_id`, `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`, `effort.level`, `agent_id`, `agent_type` (in subagent), `scratchpad_dir`.
- `SessionStart`: `source`, `model`. `Stop`/`SubagentStop`: `last_assistant_message`. `PreToolUse`: `tool_name`, `tool_input`, `tool_use_id`. `Pre/PostModelSwitch`: `from_model`, `to_model`. `StopFailure` matchers include `rate_limit`, `billing_error`.
- **No token, cost or rate-limit fields documented in any hook payload.** Hooks give timing and identity; read `transcript_path` (and the subagent file) from the hook to get tokens.
- `SubagentStop` extra fields (e.g. `agent_transcript_path`): **unknown**, not confirmed.
- Hooks in `settings.json` here: Notification, SessionStart, UserPromptSubmit, Stop, SessionEnd, PreToolUse, PostToolUse, SubagentStart, SubagentStop.

---

## 5. Other local sources

| Source | What | Reliability |
|---|---|---|
| `~/.claude/stats-cache.json` (13 KB) | `dailyActivity[{date,messageCount,sessionCount,toolCallCount}]`, `dailyModelTokens[{date,tokensByModel}]`, `modelUsage{model:...}`, `totalSessions` 355, `totalMessages`, `longestSession`, `hourCounts`, `firstSessionDate`. | **Stale**: `lastComputedDate` is 2026-12-01 (file mtime 3 Dec). Token detail per type unknown, not inspected. Do not rely on it. |
| `~/.claude/usage-data/report.html` | `/insights` output, HTML | Only if `/insights` run; not present here. |
| `~/.claude/telemetry/` | Exists; contents not inspected (may be Anthropic-bound internal events, may hold failed-event files). | **unknown** |
| `~/.claude/policy-limits.json` (+`.signature.json`, `.stamp.json`) | org policy | not a usage source; contents not read |
| Workflow runs | `<session>/workflows/` dir exists; workflow subagents are normal `subagents/agent-*.jsonl` with `querySource` `agent:builtin:workflow-subagent`. OTel events carry `workflow.run_id`/`workflow.name`. | Workflow dir contents not inspected. |
| Subagent attribution (OTel metrics) | by `query_source=subagent` and `agent.name` (built-in names verbatim, others become `custom`) | Per-agent id only on events/spans. |
| Anthropic-side | Console/Admin APIs (Claude Code Analytics API, Enterprise Analytics API) | **Network, and not for Max-plan individuals**; out of scope. |

---

## 6. What we CANNOT get

1. **Weekly limit numerator and denominator in tokens or dollars.** Only a percent and a reset time. Anthropic does not document the formula; plan size, model weights and cache weighting are **unknown**.
2. Per-model weekly limit (the "Opus limit" / "Sonnet limit" messages exist per `[doc]` costs, but statusline exposes only `five_hour` and `seven_day`). Whether `seven_day` is the shared one: **unknown**, inferred from the docs saying the window is shared across models.
3. Which request consumed which slice of the percent (no per-request limit delta). Must be inferred by differencing percent samples against token deltas (noisy; other devices and claude.ai also move it).
4. Real bill: all `cost*` fields are client list-price estimates (`costBasis: list`).
5. Usage from other devices/claude.ai/Desktop in local files (percent covers them, tokens do not).
6. Per-message `costUSD` in transcripts (absent).
7. Subagent cost in statusline `cost.total_cost_usd` and `prompt_cache` (prompt_cache excludes subagents; cost-total subagent inclusion **unknown**). Use OTel `query_source` or `cost-state.modelUsage` instead.
8. Pre-30-day history once transcripts are cleaned.

---

## 7. Suggested collection (for the offloading question)

| Need | Source | How |
|---|---|---|
| Real weekly % over time | statusline | tee stdin in `dots-statusline` to append `{ts, session_id, five_hour, seven_day, resets_at}` (no content) to a local JSONL |
| Tokens and cost by model and `query_source` (main vs subagent vs workflow) | OTel metrics | localhost OTLP receiver, `env` in `settings.json`; strip `user.email`, `prompt*` |
| Per-request truth with `request_id`, cache 5m/1h | OTel `api_request` events | same receiver |
| Backfill / cross-check | transcripts + `subagents/*.meta.json` | dedupe by `requestId`; compute cost from list prices |
| Offload savings | join: Claude tokens avoided vs local-model calls | local models are not in Claude telemetry; log them separately |

Then regress weekly-% deltas on weighted token deltas per model to estimate "percent per Mtok" for opus / sonnet / haiku; treat as an estimate with an error bar.
