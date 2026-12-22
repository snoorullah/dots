# model-bench: an OpenRouter runtime (design, not implementation)

Date 2026-12-08. Read-only pass over
`/home/snoorullah/.local/share/chezmoi/.claude/worktrees/feat-model-bench/nix/pkgs/model-bench`
(`model_bench/*.py`, `matrix.toml`, `README.md`, `tests/`). Nothing was run against OpenRouter with a key; $0 spent.

Claim tags: `[M]` measured now, `[S]` stated in docs, `[V]` vendor number, `[U]` inferred.

---

## 1. What already exists and is reused unchanged

| Piece | File | Reused as-is |
|---|---|---|
| sandbox (bwrap, empty net ns) | `sandbox.py` | yes |
| unix-socket bridge, host half is the trust boundary | `bridge.py` | **extended**, see §3 |
| run record, absent-never-null, `validate_record` | `record.py` | extended keys only |
| gate (no network at all) | `gate.py`, `sandbox.wrap_gate` | yes |
| hostile-checkout sealing, harness diff, scope | `gitutil.py`, `scope.py` | yes |
| cell loop, outcomes, artifacts | `runner.py` | branch on remote runtime |
| matrix validation | `matrix.py` | new kind + `[budget]` |

Design rule kept: the agent never sees a credential, never computes the diff, never runs the counting gate.
New rule added: **the agent never sees a price and cannot spend past a cap.**

---

## 2. The key: where it is read, where it is not

| Question | Answer |
|---|---|
| Where from | a file whose **path** is in `$MODEL_BENCH_OPENROUTER_KEY_FILE`; `matrix.toml` holds only `key_env = "MODEL_BENCH_OPENROUTER_KEY_FILE"` |
| Why not in the matrix | `dots` is a public repo: no host, no path to a secret, no key |
| Who reads it | the **bridge host half only**, at `bridge.py host --openrouter` start, into memory |
| Refuse to start if | the env var is unset, the file is missing, empty, or its mode is not `0600` (group/other bits set → refuse) |
| Never | in argv (`/proc/<pid>/cmdline` is world-readable), in env of any child, in `bridge.jsonl`, in a run record, in `runtime.log`, in an exception message |
| Agent sees | `ANTHROPIC_AUTH_TOKEN=bench-local` / `apiKey: "bench"` — a dummy. The sandbox hides `/home` behind a tmpfs, so the key file is not even on the agent's filesystem |
| Test for it | a test greps every artifact of a fake run for the fake key string (§8, T5) |

`GET https://openrouter.ai/api/v1/key` unauthenticated returns `401` [M, fetched 2026-12-08], i.e. it is the key-scoped
read used for the budget preflight (§6); it is called by the host half, never by the agent.

---

## 3. The bridge, extended: `--openrouter`

Today: `bridge.py host --sock S --target PORT --kind KIND` forwards to `127.0.0.1:PORT`, allowlist per kind,
one request per connection, response streamed unbuffered.

New host mode, same socket contract, same inside half (unchanged, still a dumb byte pipe):

```
bridge.py host --sock S --kind openrouter --upstream https://openrouter.ai/api \
               --key-env MODEL_BENCH_OPENROUTER_KEY_FILE \
               --shape SHAPE.json --usage USAGE.jsonl --run-cap-usd 0.05 [--log F]
```

`--upstream` carries the scheme so tests point it at a plain-HTTP fake server; production is the one HTTPS origin.
Refuse any `--upstream` that is not `https://` unless `--insecure-upstream` is passed (tests only, never in the matrix).

### 3.1 Path map and allowlist

| Agent sends (inside) | Forwarded to | Why |
|---|---|---|
| `POST /v1/chat/completions` | `POST /api/v1/chat/completions` | pi, OpenAI-compatible provider |
| `POST /v1/messages` (+ any query) | `POST /api/v1/messages` | Claude Code; OR's Anthropic skin [S] |
| `GET /v1/models` | `GET /api/v1/models` | read-only listing |

Everything else → 403, logged, never sent: in particular `/api/v1/key`, `/api/v1/keys`, `/api/v1/credits`,
`/api/v1/generation`. The agent must not be able to read the balance or mint a key.

The `/api` prefix is required and the `/v1` is not doubled: Claude Code appends `/v1/messages`, so an upstream base of
`https://openrouter.ai/api/v1` yields `/api/v1/v1/messages` → 404 [S,
https://openrouter.ai/docs/cookbook/coding-agents/claude-code-integration.md, fetched 2026-12-08]. The bridge owns the
prefix, so the agent's configured URL stays `http://127.0.0.1:{port}` and nothing in the agent config changes.

### 3.2 Credential replacement

Strip from the client head: `authorization`, `x-api-key`, `anthropic-*` auth-ish, `cookie`, `openrouter-*`.
Then set `Authorization: Bearer <key>` and `Content-Type` from the client. Optionally `X-Title: model-bench` (no
`HTTP-Referer`: nothing about this machine goes upstream).
Keep every existing framing guard (`_body_plan`, no `Upgrade`, no double `Content-Length`, canonical path only).

### 3.3 Request shaping (the reproducibility pin)

The agents cannot express OpenRouter's `provider` block themselves (pi's `models.json` has `samplingParams` only;
Claude Code sends plain Anthropic bodies). So the host half **merges a fixed block into the JSON body**, outside the
sandbox, from `--shape SHAPE.json` written per cell by the runner:

```json
{"provider": {"only": ["siliconflow/fp8"], "allow_fallbacks": false,
              "quantizations": ["fp8"], "data_collection": "deny", "zdr": true},
 "temperature": 0, "seed": 42, "usage": {"include": true}}
```

* `provider.only` + `allow_fallbacks:false` + `quantizations` are documented request fields [S,
  https://openrouter.ai/docs/guides/routing/provider-selection.md, fetched 2026-12-08]. `only` takes **endpoint
  slugs**: `provider[/variant][/region][/tier]`, e.g. `deepinfra/turbo`, `baseten/fp4/us` [S, same page].
* The slug and its quantization come from `GET /api/v1/models/{author}/{slug}/endpoints`, field `tag` and
  `quantization` — [M] for `qwen/qwen3-coder-30b-a3b-instruct`: `siliconflow/fp8` (fp8, 262144 ctx,
  prompt `$0.07/M`, completion `$0.28/M`) and `amazon-bedrock/us-west-2` (quantization `unknown`).
* `seed`: send only when the model lists it in `supported_parameters` — 355 of 471 catalog entries do [M, snapshot
  `/tmp/claude-1001/.../scratchpad/or-models.json`, fetched 2026-12-08]. The endpoint-level list is narrower: the
  SiliconFlow endpoint above does **not** list `seed` [M]. So: pin per *endpoint*, and when the endpoint lacks `seed`,
  omit it and record `sampling.in_effect.seed_supported = false` rather than pretending.
* `usage: {include:true}` is a no-op now (full usage is always returned on Chat Completions and Responses) [S,
  https://openrouter.ai/docs/cookbook/administration/usage-accounting.md] — harmless, keeps older gateways honest.
* Merge rules: shape wins over the agent's value for `temperature`, `seed`, `provider`; the agent's `messages`,
  `tools`, `system`, `stream`, `max_tokens` are untouched. Unknown agent keys pass through.
* Mechanics: buffer the request body up to `--max-body-bytes` (8 MiB default), parse, merge, re-serialize, send with a
  new `Content-Length`. Over the cap, or not valid JSON → 413/400, denied, logged. **Responses still stream
  unbuffered** (SSE must not be buffered; that property is already tested).
* No-code alternative, if body rewriting is judged too invasive: an OpenRouter **Preset** (`model: "@preset/<name>"`)
  holds provider routing and sampling server-side [S, provider-selection page]. Rejected as the default: the pin then
  lives in account state, not in the repo, so a run record cannot prove what was pinned.

### 3.4 Usage extraction (how cost reaches the record)

The host half already sees every response byte. It tees them into `USAGE.jsonl`, one line per request:

| Route | Where usage is | Fields |
|---|---|---|
| `POST /api/v1/chat/completions`, streamed | final chunk | `usage.prompt_tokens`, `usage.completion_tokens`, `usage.total_tokens`, `usage.cost`, `usage.cost_details` [S] |
| `POST /api/v1/messages`, streamed | `message_delta` before `message_stop` [S, streaming.md] | `usage.input_tokens`, `usage.output_tokens`, `usage.cost` (nullable), `usage.cost_details` [S, Anthropic-messages OpenAPI] |
| both, non-streamed | response body | same |
| both | top-level `provider` (string) [S, same OpenAPI; also in the documented mid-stream error chunk] | the provider that actually served it |

Parsing is line-oriented over the SSE it is already forwarding; a tee, not a buffer. Cost arrives in **credits = USD**
(`cost: 0.000484` in the docs' own example [S]).

---

## 4. Record additions (absent-never-null obeyed)

`metrics` (every key a non-negative number, or absent — `validate_record` already enforces that):

| Key | Source | Absent when |
|---|---|---|
| `prompt_tokens`, `generated_tokens` | sum over the run's `usage.jsonl` lines | no line carried them |
| `cost_usd` | sum of `usage.cost` | any request lacked `cost` → sum is a lie, so omit and set `metrics.cost_source` to `"incomplete"` and `outcome.reason` explains |
| `cost_usd_upstream` | sum of `cost_details.upstream_inference_cost` | BYOK-only field, usually absent [S] |
| `requests` | lines in `usage.jsonl` | never (always measurable) |
| `cached_tokens` | `prompt_tokens_details.cached_tokens` | absent upstream |
| `ttft_s` | first response byte of the first request, bridge-side | no response |
| `tokens_per_s` | `generated_tokens / sum(streaming seconds)`, bridge-side | tokens absent |
| `tokens_source` | `"openrouter usage field, summed per request"` | — |
| `model_load_s` | — | **always absent**: nothing is loaded |
| `peak_vram_mib` | — | **always absent**: not this machine's GPU |

`stack.runtime` gains: `{"id","kind":"openrouter","endpoint_tag":"siliconflow/fp8","quantization":"fp8",
"providers_served":["SiliconFlow"],"upstream":"https://openrouter.ai/api"}`.
`stack.model_name` is the OpenRouter slug. `stack.vet` is absent (no file to vet).

`outcome` gains: `upstream_errors` (count of error events seen by the bridge), `provider_mismatch` (bool, only when
true). No `bridge_denied` change — the existing counter already works.

**Reproducibility is provable from the record alone**: slug + endpoint tag + quantization + `providers_served` +
`sampling.in_effect` + `config_hash`. A run whose `providers_served` is not a subset of the pinned tag's provider is
`infra_error`, reason `provider: pinned <tag>, served <name>` — not a quality number.

---

## 5. Runtime class: `OpenRouter(Runtime)`

| Method | Behaviour |
|---|---|
| `ensure_server()` | no process. Verify `$MODEL_BENCH_OPENROUTER_KEY_FILE` exists with mode 0600; do **not** read it |
| `start()` | returns `{}` — nothing to load, so no `load_s` (absent, not 0) |
| `probe()` | **no probe at all.** A warm-up generation would spend money for a number the agent run already gives; `metrics.probe_*` stay absent. (Today's `probe()` is a paid request against a remote model — this is the one place the existing design must not be copied.) |
| `counters()` | `None`; tokens come from the bridge's usage tee |
| `model_store()`, `model_size()`, `model_digest()` | `None` / `{}` |
| `gpu_check()`, `wait_gone()` | `{}` / `None` — nothing resident, so no settle wait, no VRAM floor |
| `stop()` | no-op |
| `local = False` | new class attribute the runner branches on |
| `endpoint` | `http://127.0.0.1:{free_port()}` — the agent's view is still local; `assert_local` stays true for everything the harness itself calls |

The one outbound TLS connection in the whole system is the bridge host half's. The agent's net namespace is still empty.

---

## 6. Preflight for a remote cell

Local gating (disk read speed, RAM headroom, VRAM, foreign GPU processes, GGUF vet, cell settle) is **meaningless and
must not refuse** a remote run: `preflight.decide` with `model_size=None` and `strict=true` refuses today
("unmeasured: model size or available RAM"). So the runner takes a different branch when `not rt.local`, and the
remote preflight is:

| Check | Refuse when | Data |
|---|---|---|
| sandbox | `sandbox.verdict()` non-empty | unchanged |
| key | env var unset / file missing / mode not 0600 | stat only |
| budget | `spent + projected > any cap` (§7) | ledger, host-side |
| credits | `data.limit_remaining` below projected, or balance ≤ 0 | `GET /api/v1/key` [S] |
| free-model quota | model id ends `:free` and `free_model_daily_requests.remaining` < projected requests | `GET /api/v1/key` reports `used/limit/remaining` per UTC day [S] |
| endpoint pin | the pinned `tag` is absent from `GET /api/v1/models/{a}/{s}/endpoints`, or its `quantization` differs | public, unauthenticated [M] |

`env` in the record still carries the machine readings (they are cheap and describe the host the agent ran on), but
none of them can refuse a remote run.

---

## 7. Budget guard and spend ledger

`~/.local/state/model-bench/spend.jsonl`, append-only, one JSON line per run, written with the same
`O_APPEND` + `flock` + `fsync` pattern as `record.append_record` (so concurrent benches cannot interleave a line).

```json
{"ts":"2026-12-08T19:40:00Z","run_id":"...","cell":"qwen3-coder-30b/openrouter/pi","task_id":"py-intervals-total",
 "model":"qwen/qwen3-coder-30b-a3b-instruct","endpoint_tag":"siliconflow/fp8",
 "cost_usd":0.0042,"prompt_tokens":18422,"completion_tokens":1130,"requests":7,"free":false,
 "source":"openrouter usage","status":"pass"}
```

Caps in `matrix.toml` (public: only numbers):

```toml
[budget]
total_usd = 5.00          # the whole experiment
day_usd = 3.00            # UTC day
week_usd = 15.00          # UTC week, Monday 00:00 (OpenRouter's own window convention)
max_cost_per_run_usd = 0.05
free_requests_per_day = 50        # OR's own free tier, see below
free_requests_per_minute = 20
```

**Decision rule, before every run:** `spent(window) + projected(cell, task) > cap(window)` → the run is `refused`
with the numbers in `preflight.reasons`; nothing is sent. Windows are UTC, matching OpenRouter's own budget windows
(daily 00:00 UTC, weekly Monday 00:00 UTC) [S, api-reference limits page].

**Projection** of the next run's cost, in order:
1. the **max** `cost_usd` of prior runs of the same `(cell, task_id)` in the ledger (max, not mean: the guard must not
   be optimistic);
2. no prior run of that task on that cell → prior runs of the same task on any cell, scaled by the price ratio
   `(prompt_price + completion_price)` from the catalog snapshot (`pricing.prompt`/`pricing.completion` are per-token
   decimal strings [M]: `"0.00000007"` = $0.07/M);
3. no prior run of the task at all → `max_cost_per_run_usd` (the declared ceiling). So the first run of anything
   charges the guard the full ceiling, which is the conservative direction.

**In-run hard stop** (the guard that does not depend on projection being right): the bridge host half keeps this run's
running `cost_usd` and, once it exceeds `--run-cap-usd`, denies every further request with 403 and a reason. The agent
then fails; the run is recorded `infra_error`, reason `budget: run cap 0.05 reached after N requests`. Note what this
does *not* do: a request already in flight completes and is billed. OpenRouter's own in-flight budget behaves the same
way ("a turn started while still under the threshold completes and is billed in full") [S, usage-accounting page], so
the accounting is honest about it: the cap is "no new request", not "no further cent".

**Drift check**: `GET /api/v1/key` before and after each cell; `data.usage` is credits used all time [S]. If
`key_usage_delta - sum(ledger cost for the cell)` exceeds 10% (and the user ran nothing else on that key), the next
cell is `refused` with both numbers. This catches a route whose usage field we failed to parse.

---

## 8. Free models: rate limits and error classification

Free-tier limits (requests, not dollars) [S, https://openrouter.ai/docs/api_reference/limits.md, fetched 2026-12-08]:

| Credits purchased, all time | req/min | req/day (UTC) |
|---|---|---|
| < 10 | 20 | 50 |
| ≥ 10 | 20 | 1000 |

With ~$34 of credits the account is in the 1000/day row [U — the ledger must still read
`free_model_daily_requests` from `GET /api/v1/key` rather than assume it]. 11 catalog entries end in `:free` and 15
entries price both prompt and completion at 0 [M, snapshot]. A `:free` id listed in a `models` fallback array can fall
back to a **paid** model and be billed [S], so the shaper never adds a `models` array and denies an agent body that
contains one when the cell's model is `:free`.

Pacing: the bridge sleeps to keep ≤ 20 requests/minute for a `:free` cell (a token bucket in the host half), and the
preflight refuses the run when the remaining daily count is below the projection.

**Classification — this is what keeps free models from faking quality numbers:**

| Observed | Recorded as | Why |
|---|---|---|
| HTTP 429 before any token | `infra_error`, reason `rate_limited: <Retry-After>` | capacity, not the model's ability |
| HTTP 402 / 403 with `error.metadata.limit_source` | `refused`, reason carries `limit_source` + figures [S] | our budget, not a run |
| HTTP 5xx, upstream disconnect | `infra_error` | transport |
| mid-stream `finish_reason: "error"` with `error.code` 429/5xx [S, streaming.md] | `infra_error` | a 200 was already sent; without this rule it would look like a short, wrong answer |
| the model emits text and stops, no diff or a wrong diff | `fail_gate` | a real failure, including a content refusal in prose |
| the model never calls a tool | `fail_gate` | capability, which is the thing being measured |
| provider served ≠ pinned tag | `infra_error`, `provider_mismatch: true` | not comparable |

Retries: the bridge does **not** retry. A retried request spends money and hides a rate limit from the record. The
harness's own `--repeat` is the only repetition, and `api_retries` (already parsed from the Claude Code transcript)
shows when the agent retried by itself.

---

## 9. Matrix shape

```toml
[[runtime]]
id = "openrouter"
kind = "openrouter"
endpoint = "http://127.0.0.1:{port}"     # the agent's view; the bridge owns the upstream
health = "/v1/models"                    # unused for a remote runtime, kept for the schema
upstream = "https://openrouter.ai/api"
key_env = "MODEL_BENCH_OPENROUTER_KEY_FILE"
request_timeout_s = 600

[[model]]
id = "qwen3-coder-30b-or"
quant = "fp8"                            # must equal the endpoint's `quantization`
names = { openrouter = "qwen/qwen3-coder-30b-a3b-instruct" }
endpoint_tag = { openrouter = "siliconflow/fp8" }
```

`matrix.py` additions: `"openrouter"` in `RUNTIME_KINDS`; a runtime of that kind must carry `upstream` (https) and
`key_env` (a name matching `[A-Z_][A-Z0-9_]*`, never a value) and must **not** carry `launch`; a model reachable on an
`openrouter` runtime must carry `endpoint_tag` for it (no pin, no cell — the same rule GGUFs have for `sha256`); the
`[budget]` table is validated (all caps > 0, `max_cost_per_run_usd` ≤ `day_usd`).
`gguf_pins()` already filters on `kind == "llama-server"`, so it needs no change.

Claude Code wiring, when that agent is used against this runtime:
`ANTHROPIC_BASE_URL={endpoint}`, `ANTHROPIC_AUTH_TOKEN=bench-local`, `ANTHROPIC_API_KEY=""` [S, OR's Claude Code
page]. `agent.py`'s note says `--bare` accepts only `ANTHROPIC_API_KEY`; since the bridge strips *both* headers and
injects its own, either variable works and the value is a dummy. The first implementation step must confirm which
header `claude --bare` actually sends, against the fake upstream, and record the evidence in
`tests/observed-requests.jsonl` the way the existing allowlist does.

---

## 10. TDD list — the failing tests to write first

All against `tests/fake_openrouter.py`, a new stdlib stub on `127.0.0.1` (modelled on `tests/fake_server.py`): modes
for chat-completions SSE with a final `usage` chunk, Anthropic SSE with `message_delta` usage, non-streaming, 429 with
`Retry-After`, 402 with `limit_source`, mid-stream error chunk, usage without `cost`, a different `provider` than
pinned, and a request log. **No network in any test.**

### Bridge, credentials, allowlist
1. `test_or_bridge_maps_v1_messages_to_api_v1_messages` — inside path `/v1/messages?beta=true` arrives upstream as `/api/v1/messages?beta=true`.
2. `test_or_bridge_maps_chat_completions_and_models` — the other two rows of §3.1.
3. `test_or_bridge_injects_bearer_from_key_file` — upstream sees `Authorization: Bearer <fake>`.
4. `test_or_bridge_strips_client_credentials` — client `x-api-key`/`Authorization`/`cookie` never reach upstream.
5. `test_or_bridge_never_writes_the_key_anywhere` — grep key string in `bridge.jsonl`, usage file, record, stderr.
6. `test_or_bridge_refuses_world_readable_key_file` — mode 0644 → exit before listening, reason names the mode.
7. `test_or_bridge_refuses_missing_key_env` — unset var → refuses, and no request is made.
8. `test_or_bridge_denies_key_and_credits_routes` — `GET /api/v1/key`, `/api/v1/credits`, `POST /api/v1/keys` → 403, logged, upstream request log empty.
9. `test_or_bridge_refuses_plain_http_upstream_without_flag` — `http://` upstream refused unless `--insecure-upstream`.

### Shaper
10. `test_or_shaper_merges_provider_pin_and_temperature` — upstream body has `provider.only==["siliconflow/fp8"]`, `allow_fallbacks==false`, `temperature==0`.
11. `test_or_shaper_omits_seed_when_endpoint_lacks_support` — shape without `seed` → no `seed` key upstream.
12. `test_or_shaper_preserves_messages_tools_and_stream` — agent's `messages`/`tools`/`stream` byte-identical after merge.
13. `test_or_shaper_denies_models_fallback_array_for_free_cell` — body with `models:[...]` on a `:free` cell → 403 (billed-fallback trap).
14. `test_or_shaper_rejects_oversized_or_invalid_body` — > `--max-body-bytes` → 413; non-JSON → 400; neither reaches upstream.
15. `test_or_bridge_streams_sse_unbuffered` — chunk arrival times inside stay spread (the response path must not be buffered by the shaper).

### Usage and record
16. `test_or_usage_from_chat_completions_final_chunk` — tokens + cost land in `usage.jsonl`.
17. `test_or_usage_from_anthropic_message_delta` — same from the Anthropic SSE shape.
18. `test_or_usage_records_serving_provider` — top-level `provider` captured per request.
19. `test_or_record_has_cost_and_tokens` — `metrics.cost_usd`, `prompt_tokens`, `generated_tokens`, `requests`, `tokens_source` present and summed.
20. `test_or_record_omits_cost_when_any_usage_lacks_it` — no `cost_usd` key at all (not 0), `cost_source == "incomplete"`, record still valid.
21. `test_or_record_omits_load_and_vram` — `model_load_s`, `peak_vram_mib`, `probe_*`, `stack.vet` all absent.
22. `test_or_provider_mismatch_is_infra_error` — stub serves another provider → `infra_error`, `provider_mismatch` true, not `fail_gate`.

### Ledger and guard
23. `test_ledger_appends_one_locked_line_per_run` — two concurrent writers, no interleaving, file append-only.
24. `test_projection_uses_max_prior_cost_of_same_cell_task`.
25. `test_projection_falls_back_to_declared_ceiling_on_first_run`.
26. `test_guard_refuses_when_total_cap_would_be_exceeded` — status `refused`, reason holds spent/projected/cap, nothing sent upstream.
27. `test_guard_day_and_week_windows_are_utc` — a ledger line from yesterday does not count against today's $3.
28. `test_run_cap_denies_further_requests_mid_run` — after the cap, next request 403; run `infra_error` with the run-cap reason.
29. `test_free_quota_guard_refuses_when_daily_remaining_too_low` — stubbed `/api/v1/key` payload.
30. `test_free_rate_limiter_keeps_under_20_rpm` — fake clock, 25 queued requests, upstream log timestamps.
31. `test_key_usage_drift_refuses_next_cell` — stubbed usage delta 2× the ledger sum.

### Error classification
32. `test_429_before_tokens_is_infra_error_with_retry_after`.
33. `test_mid_stream_error_chunk_is_infra_error_not_fail_gate`.
34. `test_402_budget_error_is_refused_with_limit_source`.
35. `test_text_refusal_with_no_diff_is_fail_gate` — fake agent writes nothing; outcome must be a real failure.

### Wiring
36. `test_matrix_openrouter_requires_upstream_key_env_and_endpoint_tag` — each missing field is a `MatrixError`; a `launch` key is a `MatrixError`.
37. `test_matrix_key_env_is_a_name_not_a_value` — a value that looks like a key (`sk-or-...`) is rejected.
38. `test_remote_preflight_skips_gpu_and_disk_checks` — no GGUF, no VRAM reading, no `settle` wait, and the run is **not** refused for `unmeasured: model size`.
39. `test_remote_cell_does_not_wait_for_vram_to_settle` — cell transition is immediate.

---

## 11. Scope for one Sonnet session

Ship in this order; stop at the line and the harness is already usable.

1. T1–T9, T36–T39: bridge mode, path map, credential replacement, matrix + preflight branch. *(no money can be spent until this passes)*
2. T10–T15: the shaper.
3. T16–T22: usage tee and record keys.
4. T23–T31: ledger and guard. **← the line: nothing runs against a real key before this passes**
5. T32–T35: classification.

Deliberately out of scope: OpenRouter Presets, BYOK, `/api/v1/generation` reconciliation (needs auth and adds a
request per run), prompt-cache accounting beyond recording `cached_tokens`, the Responses API (neither agent speaks
it), multi-key or workspace budgets.

---

## 12. Sources

| # | URL | Fetched | Used for |
|---|---|---|---|
| 1 | `https://openrouter.ai/api/v1/models` (snapshot `or-models.json`) | 2026-12-08 | pricing format, `supported_parameters`, free entries [M] |
| 2 | `https://openrouter.ai/api/v1/models/qwen/qwen3-coder-30b-a3b-instruct/endpoints` | 2026-12-08 | `tag`, `quantization`, endpoint pricing, endpoint-level params [M] |
| 3 | `https://openrouter.ai/api/v1/key` (unauthenticated → 401) | 2026-12-08 | it is the key-scoped read; agent must not reach it [M] |
| 4 | `https://openrouter.ai/docs/cookbook/administration/usage-accounting.md` | 2026-12-08 | `usage` shape, `cost`, `cost_details`, in-flight threshold behaviour [S] |
| 5 | `https://openrouter.ai/docs/api_reference/limits.md` | 2026-12-08 | free req/min + req/day table, `free_model_daily_requests`, 402/403/429 metadata, UTC budget windows [S] |
| 6 | `https://openrouter.ai/docs/guides/routing/provider-selection.md` | 2026-12-08 | `provider` fields, endpoint slug grammar, quantization values, `max_price` [S] |
| 7 | `https://openrouter.ai/docs/guides/routing/model-variants/free.md` | 2026-12-08 | `:free` variant, billed-fallback warning [S] |
| 8 | `https://openrouter.ai/docs/api_reference/streaming.md` | 2026-12-08 | mid-stream error chunk, where Messages reports usage [S] |
| 9 | `https://openrouter.ai/docs/api/api-reference/anthropic-messages/create-a-message.md` | 2026-12-08 | Messages response `provider` + `usage.cost` (nullable) [S] |
| 10 | `https://openrouter.ai/docs/cookbook/coding-agents/claude-code-integration.md` | 2026-12-08 | base URL must be `/api`, `ANTHROPIC_AUTH_TOKEN` is the bearer var [S] |
