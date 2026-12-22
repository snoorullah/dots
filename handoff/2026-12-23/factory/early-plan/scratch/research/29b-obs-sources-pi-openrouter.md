# 29b - Observability sources: pi, OpenRouter, local bench records

Date 2026-12-11. Facts only. Read-only. No API key read or used.
pi 0.85.1 (`~/.local/lib/node_modules/@earendil-works/pi-coding-agent`).
Counts below come from sampling, not full scans.

---

## TL;DR

1. **pi cost is computed locally** from the model catalog rate x tokens (`calculateCost`, pi-ai `dist/models.js`). It is NOT OpenRouter's billed `usage.cost`.
2. **pi records provider as `openrouter`**, not the upstream host (DeepInfra etc.). The bench bridge `usage.jsonl` fills that gap.
3. **pi has no latency/TTFT field** in session or events. Only timestamps. Bench `metrics.wall_s`/`ttft_s` fill it.
4. **pi has no stats export or OTel.** Only `/session`, RPC `get_session_stats`, extension hooks, and the JSONL.
5. **OpenRouter billed cost** = `usage.cost` (+ `cost_details.upstream_inference_cost`) per response; bench already sums it.
6. **`/api/v1/activity` and `/api/v1/credits` need a management key.** `/generation?id=` and `/key` take a normal key.
7. **Bench delegate records lack** `retry_of`, `scope` (only `scope_violations`), applied/modified/reverted state, Claude-side tokens.
8. **Biggest gap:** nothing records what happened to a delegate diff after it was produced.

---

## 1. pi session files

Path: `~/.pi/agent/sessions/--<cwd>--/<ts>_<uuid>.jsonl`. Sampled 8 files (this host has only 8; 97 message entries).
Doc: `docs/session-format.md`. Sessions here are ollama only (`qwen3.6:27b-coding`, `qwen3-coder:30b`).

| Entry `type` | Fields (seen) | Measures |
|---|---|---|
| `session` | `version`(3) `id` `timestamp` `cwd` (+`parentSession` on fork, per doc) | session start, cwd |
| `model_change` | `provider` `modelId` `id` `parentId` `timestamp` | model switches |
| `thinking_level_change` | `thinkingLevel` | reasoning level |
| `message` | `message` + `id` `parentId` `timestamp` (ISO) | tree node |
| `compaction` | `summary` `tokensBefore` `firstKeptEntryId` `details` `fromHook` `usage` (+`retainedTail` per doc) | compaction event, its LLM cost |
| `branch_summary` (doc only) | `fromId` `summary` `usage` `details` | branch summary cost |
| `custom` / `custom_message` / `label` / `session_info` (doc only) | `customType` `data`; `name` | extension state |

| Message role | Fields (seen) |
|---|---|
| `assistant` | `api` `provider` `model` `usage` `stopReason` `rawStopReason` `responseId` `timestamp` `content` (+`errorMessage` on failure, per doc) |
| `toolResult` | `toolCallId` `toolName` `isError` `details` `content` `timestamp` (+ optional `usage` for nested LLM work, per doc) |
| `user` | `content` `timestamp` |

`usage`: `input` `output` `cacheRead` `cacheWrite` `reasoning` `totalTokens` `cost{input,output,cacheRead,cacheWrite,total}`.
`stopReason` seen: `toolUse` 35, `stop` 7, `length` 2. Doc adds `error`, `aborted`.
`toolResult.details` seen: `diff`, `patch`, `firstChangedLine` (edit tool).
Tool calls: content blocks `{type:"toolCall",id,name,arguments}` inside assistant messages.

**Caveats**
- `usage.input` = prompt - cacheRead - cacheWrite (`openai-completions.js` `parseChunkUsage`). Not raw `prompt_tokens`.
- `cost.total` is catalog-rate math. Local models: rate is 0 so cost is 0.
- `provider` is the pi provider name (`openrouter`, `ollama`), not the upstream host.
- Per-turn duration: unknown field; derive from entry `timestamp` deltas only.
- Retries are not entries. They appear only in event stream (`auto_retry_*`).

**Collect:** read the JSONL; sum `message.usage` over `role=assistant`, plus `compaction.usage`.

---

## 2. pi `--mode json` / RPC event stream

Docs: `docs/json.md`, `docs/rpc.md`. First line is the `session` header. Sampled from bench transcripts (59 runs).

| Event | Fields | Counts seen |
|---|---|---|
| `agent_start` / `agent_settled` | none | 90 / 57 |
| `agent_end` | `messages` `willRetry` | 88 |
| `turn_start` | none | 449 |
| `turn_end` | `message` `toolResults` | 448 |
| `message_start` / `message_end` | `message` (assistant has `api provider model usage stopReason responseId rawStopReason errorMessage`) | 920 each |
| `message_update` | `usage` (cumulative, may be 0 until end), `assistantMessageEvent` (`text/thinking/toolcall` start/delta/end, `contentIndex`, `delta`) | 113,584 |
| `tool_execution_start` | `toolCallId toolName args` | 413 |
| `tool_execution_update` | + `partialResult` | 647 |
| `tool_execution_end` | `toolCallId toolName result isError` | 413 |
| `auto_retry_start` | `attempt maxAttempts delayMs errorMessage` | 30 |
| `auto_retry_end` | `success attempt finalError` | 10 |
| `compaction_start` | `reason` (manual/threshold/overflow) | 7 |
| `compaction_end` | `reason result{summary,firstKeptEntryId,tokensBefore,estimatedTokensAfter,usage,details} aborted willRetry errorMessage` | 6 |
| `queue_update`, `bash_execution_update`, `extension_error`, `summarization_retry_*` | per `rpc.md` | not seen |

RPC extras: `get_session_stats` returns `sessionFile sessionId userMessages assistantMessages toolCalls toolResults totalMessages tokens{input,output,cacheRead,cacheWrite,total} cost contextUsage{tokens,contextWindow,percent}`. Totals include tool-nested usage and compaction/branch summaries.

**Caveats:** `message_update` is 99% of stream size; filter to `message_end`/`turn_end`/`agent_end`. Stream has no wall time; stamp lines yourself.
Extension hooks (`docs/extensions.md`): `after_provider_response` exposes HTTP `status` and normalized `headers` (header availability varies). `before_provider_request`, `model_select`, `tool_result`, `session_compact_failed` also exist. Hooks are the only way to capture OpenRouter response headers.

---

## 3. pi built-in stats / telemetry

| Item | Fact | Source |
|---|---|---|
| Footer | tokens (up/down/R/W), cache hit rate `CH`, cost, context % | `docs/usage.md` |
| `/session` | file, id, message count, tokens, cost | `docs/sessions.md` |
| `get_session_stats` | see section 2 | `docs/rpc.md` |
| OTel / metrics export | none found in docs or settings | grep of docs, settings.md |
| `PI_TELEMETRY` / `enableInstallTelemetry` | anonymous install ping and OpenRouter attribution headers only, not usage | `docs/settings.md`, `environment-variables.md` |
| `showCacheMissNotices` | transcript notice on large cache misses | `docs/settings.md` |
| Per-request OpenRouter extras | `x-session-id` header sent when session affinity on | `pi-ai/dist/api/openai-completions.js` |

pi does NOT parse OpenRouter `usage.cost`, `cost_details`, `is_byok`, or the response `provider` field (not found in `parseChunkUsage`).

---

## 4. OpenRouter response `usage`

Docs: https://openrouter.ai/docs/guides/guides/usage-accounting

| Field | Meaning |
|---|---|
| `prompt_tokens` / `completion_tokens` / `total_tokens` | native-tokenizer counts (Chat). Responses API: `input_tokens`/`output_tokens` |
| `prompt_tokens_details.cached_tokens` | cache reads |
| `prompt_tokens_details.cache_write_tokens` | cache writes (only models with explicit caching) |
| `prompt_tokens_details.audio_tokens` | audio |
| `completion_tokens_details.reasoning_tokens` | reasoning |
| `cost` | credits charged to the account |
| `is_byok` | BYOK flag (shown in examples, not defined) |
| `cost_details.upstream_inference_cost` | what the provider charged (BYOK case) |
| `cost_details.upstream_inference_input_cost` / `_output_cost` | split (Responses API) |
| `cost_details.server_tool_cost` | router-run tool cost |
| `deferred_tools_details.{turns,prompt_tokens,completion_tokens,total_tokens}` | `universal` profile only |

- Usage is always included in the final stream chunk (the old `usage:{include:true}` is a no-op).
- Server tool use: no `server_tool_use` field documented; only `server_tool_cost`.
- Response headers: none documented besides `Retry-After` on 429/503 (and some 402). Generation id is body `id` (`gen-...`).
- Opt-in: request header `X-OpenRouter-Metadata`; `X-OpenRouter-Experimental-Metadata: enabled` adds `openrouter_metadata`.
- Chunk-level `provider` (upstream host name): not in the docs I fetched. Local evidence: bench `usage.jsonl` has `provider` (e.g. DeepInfra) on 2407 records, so it exists on the wire.

---

## 5. `GET /api/v1/generation?id=`

Docs: https://openrouter.ai/docs/api-reference/get-a-generation. Needs an API key (bearer). Returns `data{}`:

| Group | Fields |
|---|---|
| Identity | `id` `request_id` `upstream_id` `model` `router` `provider_name` `api_type` `data_region` `origin` `http_referer` `user_agent` `app_id` `workspace_id` `external_user` `session_id` `preset_id` `is_byok` `service_tier` `billed_duration_ms` `response_cache_source_id` |
| Routing | `provider_responses[]`: `endpoint_id id is_byok latency model_permaslug provider_name routed_service_tier status` (this is the fallback/attempt trail) |
| Timing (ms) | `created_at` `latency` `generation_time` `moderation_latency` `streamed` `cancelled` |
| Status | `finish_reason` `native_finish_reason` |
| Tokens | `tokens_prompt` `tokens_completion` `native_tokens_prompt` `native_tokens_completion` `native_tokens_completion_images` `native_tokens_reasoning` `native_tokens_cached` |
| Media/tools | `num_media_prompt` `num_input_audio_prompt` `num_media_completion` `num_search_results` `num_fetches` `web_search_engine` |
| Cost (USD) | `usage` `total_cost` `upstream_inference_cost` `cache_discount` (unit not stated) |

Caveat: generation record can lag the response; bench already retries it (`settle source=generation`, 1 case).

---

## 6. Account endpoints

| Endpoint | Returns | Key needed | Source |
|---|---|---|---|
| `GET /api/v1/key` | `label limit limit_reset limit_remaining include_byok_in_limit budgets effective_budget usage usage_daily usage_weekly usage_monthly byok_usage_* is_free_tier free_model_daily_requests{used,limit,remaining}`; example also `is_management_key is_provisioning_key expires_at workspace_id allowed_data_regions` | normal key | docs/api-reference/limits |
| `GET /api/v1/credits` | `data.total_credits`, `data.total_usage` | **management key** (others get 403) | docs/api/api-reference/credits/get-credits |
| `GET /api/v1/activity` | per day x model x endpoint: `date model model_permaslug endpoint_id provider_name usage byok_usage_inference requests prompt_tokens completion_tokens reasoning_tokens cached_tokens` (+`workspace_id`). Params `date api_key_hash user_id group_by workspace_id` | **management key** (or custom key with `activity:read`); last 30 completed UTC days | docs/api/api-reference/analytics/get-user-activity |

Rate limits: free `:free` models 20 req/min; 50/day under 10 credits purchased, 1000/day at or above. Paid models: no platform cap (upstream and per-IP burst limits still apply). Key create/update/delete: 10,000/day.
Unknown: exact per-IP burst numbers; `/key` usage windows timezone.

---

## 7. Routing and errors

Docs: https://openrouter.ai/docs/api-reference/errors, .../guides/routing/provider-selection

| Item | Fact |
|---|---|
| Who served | `provider_name` and `provider_responses[]` on `/generation`; `provider_name` in `/activity` |
| Request controls | `provider.order allow_fallbacks quantizations require_parameters data_collection only ignore` |
| HTTP codes | 400 bad params, 401 creds, 402 no credits, 403 permissions/guardrail/moderation, 408 timeout, 429 rate limit, 502 model down, 503 no provider meets routing |
| Error body | `error{code,message,metadata{error_type,provider_code,provider_name,raw}}`; moderation adds `reasons flagged_input model_slug` |
| Mid-stream error | HTTP stays 200; chunk has top-level `error` and `finish_reason:"error"` |
| `finish_reason` | `length` = reasoning model burned the whole `max_tokens` (empty content, 200); `content_filter` = refusal |
| Headers | `Retry-After` only |

Local evidence (bench `usage.jsonl`): `err.code`, `err.limit_source`, `err.retry_after`, `err.midstream` captured: 1006 errors, 970 are `http 429`.

---

## 8. Local bench records (`~/.local/state/model-bench`)

750 runs, 757 run dirs, 9,120 spend rows. 16 are `kind:"delegate"` (15 cloud, 1 local).

### 8a. `runs.jsonl` (one row per run, `v:1`)

| Group | Fields present |
|---|---|
| Top | `run_id ts v base task_id task_hash artifacts{dir,bridge_log,diff,stderr,transcript,gate_dir,runtime_log,budget,shape,usage} env metrics outcome preflight stack` |
| Delegate-only | `kind` `prompt_sha256` `requested_model` `routed` (cloud/local) `route_reason` `reserve_override` (14 of 16, value `none`) |
| `stack` | `agent{id,kind,version}` `cell` `config_hash` `model` `model_name` `quant` `runtime{id,kind,version,endpoint_tag,providers_served,quantization,upstream,gpu_mib}` `sampling{requested,in_effect}` `sandbox{profile_hash,tool,version}` `lane` `twin_of` `edit` `vet` `model_digest` `model_sha256` `web_search_priced` |
| `metrics` | `turns wall_s total_s requests ttft_s tokens_per_s prompt_tokens_per_s probe_* model_load_s peak_vram_mib prompt_tokens generated_tokens reasoning_tokens cached_tokens cache_write_tokens cost_usd cost_usd_upstream cost_source tokens_source` |
| `outcome` | `status` (pass/...) `gates[]{argv,exit,log,seconds}` `gate_result` `diff_lines` `files` `scope_violations` `bridge_denied` `upstream_errors` `limit` `reason` |
| `preflight` | `ok reasons` |
| `env` (local runs) | `cpus gpu gpu_driver load1/5/15 model_disk_* other_gpu_processes ram_available_mib swap_used_mib vram_*` |

Delegate field check against the ask:

| Asked | Present? |
|---|---|
| kind, routed, route_reason, requested_model, reserve_override | yes |
| retry_of | **absent** (no field in any of 16) |
| gate results | yes (`outcome.gates[]`, `gate_result`) |
| scope | partial: `outcome.scope_violations` only; no declared-scope field |
| turns, wall, cost | yes (`metrics.turns wall_s cost_usd`) |
| Claude tokens spent on the delegate | **absent** |

### 8b. `spend.jsonl` (ledger, keyed by `req`)

| `t` | Rows | Fields |
|---|---|---|
| `reserve` | 3378 | `req ts ts_utc usd body_bytes cell free max_tokens model run session task week` |
| `gen` | 2397 | `req gen` (OpenRouter generation id) |
| `settle` | 3342 | `req usd source` (`usage`, `http 429`, `usage, after the host stopped`, `generation`) |
| `anchor` | 1 | `held key_usage settled` (reconciliation vs `/key` usage) |
| `halt` / `clear` | 1 each | `reason` |

### 8c. `runs/<id>/` files

| File | Fields (sampled) |
|---|---|
| `usage.jsonl` (bridge, per upstream request) | `req gen path status stream attempt complete provider prompt_tokens completion_tokens reasoning_tokens cached_tokens cache_write_tokens cost cost_upstream ts` + on failure `err{code,message,status,limit_source,retry_after,midstream}` `retried` `denied` `scope` `cache_status` |
| `bridge.jsonl` | `method path ts verdict(allow/response) status attempt body reason` |
| `budget.json` | `cell run task session week total run_cap session_cap max_requests retries free_rpm` |
| `shape.json` | `lane model pin quantization price_prompt price_completion price_margin max_tokens reasoning_max_tokens reasoning_supported response_cache seed temperature send_session_id session_id` |
| `transcript.jsonl` | pi `--mode json` stream (events in section 2). Some runs hold Claude Code stream-json (`system assistant user result`); its `result` event carries `total_cost_usd modelUsage duration_api_ms ttft_ms num_turns` |
| `diff.patch` | unified diff of the run's worktree |
| `gate/gate-N.{log,err}` | gate output |

Caveat: bench `cost_usd` is OpenRouter billed cost summed per request; pi's own `usage.cost` for the same run will differ (catalog rates, no price margin).

---

## 9. Gaps: what we must record ourselves

| # | Missing | Why it matters | Suggested field |
|---|---|---|---|
| 1 | **Diff disposition**: applied unchanged / modified / discarded / reverted later | the "redo rate" | `disposition`, `applied_at`, `modified_lines`, `reverted_by` |
| 2 | **Redo link** | no `retry_of` in delegate rows | `retry_of`, `redo_reason`, `redo_cost_usd` |
| 3 | **Claude tokens writing the spec** | savings = Claude cost avoided minus overhead | `claude_spec_tokens_in/out` |
| 4 | **Claude tokens reviewing the diff / fixing it** | hidden cost of offload | `claude_review_tokens`, `claude_fix_tokens` |
| 5 | **Counterfactual**: what Claude would have spent | no baseline exists | `baseline_est_tokens`, estimator version |
| 6 | **Claude weekly-limit delta** | goal is the weekly limit, not dollars | snapshot of limit usage before/after; unknown: no local source found, needs a check of the Claude usage API/statusline |
| 7 | **Declared scope** | only violations recorded | `scope_declared` |
| 8 | **Human time** to review/fix | real cost | minutes |
| 9 | **Task class / size** | to compare like with like | `task_class`, `files_expected` |
| 10 | **Post-merge outcome** (CI, review comments, bug) | gate pass is not correctness | link to PR/commit, CI result |
| 11 | **pi-vs-OpenRouter cost reconciliation** | pi cost is catalog math | store both `pi_cost` and `or_cost` per run |
| 12 | **Latency from pi** | none in session | wall-stamp per turn, or use bridge `ts` |
| 13 | **OpenRouter response headers** | pi hides them | pi extension on `after_provider_response` |
| 14 | **Non-bench pi sessions** | `~/.pi/agent/sessions` has only 8 files, ollama only | route all delegates through the bench bridge or keep sessions |

Unknowns left: `/generation` field availability delay; `cache_discount` unit; whether `provider_responses` is populated for single-provider calls; Claude weekly-limit read source; per-IP burst limits.
