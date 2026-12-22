# OpenRouter platform: routing, caching, reasoning, privacy
Date 2026-12-08. $0 spent, no key used. Tags: [M] measured now, [S] docs, [U] inferred.
Docs base: https://openrouter.ai/docs/guides (pages fetched 2026-12-08, no page dates shown).

## TL;DR
1. Pin `provider.order=[X]`, `allow_fallbacks=false`, `quantizations=[q]` per run. [S]
2. Same model, different provider = different price, quant, cache-read price. Pin it. [M]
3. Reasoning tokens bill as output. Cap with `reasoning.max_tokens` or `effort`. [S]
4. Caching: automatic on most cheap coders; read 0.1-0.25x. Agent loops win big. [S]
5. ZDR leaves 1-2 endpoints per candidate model. Decide privacy before shortlisting. [M]

## 1. Reproducible routing
Source: /docs/guides/routing/provider-selection [S]

| Param | Effect | Use for bench |
|---|---|---|
| `order` | try providers in list order (slug, or `deepinfra/turbo` exact endpoint) | yes: single entry |
| `only` | allowlist | alt to order |
| `ignore` | denylist | no |
| `allow_fallbacks` (default true) | backup provider on failure | set false |
| `quantizations` | filter int4/fp8/bf16... | yes: lock |
| `require_parameters` (default false) | only providers supporting all params | set true (tools, reasoning) |
| `max_price` {prompt,completion} | hard ceiling, request fails if violated | yes: budget guard |
| `sort` price/throughput/latency | ordering | no: non-deterministic |
| `preferred_min_throughput` / `preferred_max_latency` | only deprioritise, never exclude | no |
| `data_collection` allow/deny | filter by retention policy | prod |
| `zdr` bool | only ZDR endpoints | prod, see section 5 |
| `seed` (model param, 26-param list in catalog) | best-effort determinism | [M] listed in supported_parameters |

Default routing weighs "effective price" (cache hit rate, token mix), throughput, latency, 429 rate, reliability. [S] So default routing drifts between runs. Never use it for benchmarks.

Repro recipe [S+U]:
```json
{"model":"moonshotai/kimi-k2.7-code",
 "provider":{"order":["CoreWeave"],"allow_fallbacks":false,
  "quantizations":["int4"],"require_parameters":true,
  "max_price":{"prompt":1,"completion":4}},
 "reasoning":{"max_tokens":2048},"seed":1,"temperature":0}
```
Notes
- `max_price` units are USD per 1M tokens [U, not stated in fetched summary; verify with one tiny call].
- Log `usage` plus response `provider` field per run [U].
- Provider slug case: endpoint `tag` e.g. `coreweave/int4` [M].

Same model, different endpoints [M] (https://openrouter.ai/api/v1/models/{id}/endpoints):

| Model | Provider | Quant | in $/M | out $/M | cache-read $/M |
|---|---|---|---|---|---|
| `deepseek/deepseek-v3.2` | Baidu | fp8 | 0.28 | 0.42 | 0.028 |
| | DeepInfra | fp4 | 0.26 | 0.38 | 0.13 |
| | SiliconFlow | fp8 | 0.259 | 0.80 | 0.14 |
| | Featherless | fp8 | 0.54 | 0.96 | 0.06 |
| `moonshotai/kimi-k2.7-code` | CoreWeave | int4 | 0.60 | 3.00 | 0.12 |
| | Inceptron | int4 | 0.63 | 3.50 | 0.15 |
| | SiliconFlow | fp8 | 0.859 | 3.80 | 0.18 |
| | Alibaba / Moonshot AI | fp8 / unknown | 0.95 | 4.00 | 0.19 |
| | Moonshot highspeed | unknown | 1.90 | 8.00 | 0.38 |
| `qwen/qwen3-coder-next` | Parasail only | bf16 | 0.12 | 0.80 | 0.07 |
| `z-ai/glm-4.6` | DeepInfra flex / std | fp4 | 0.40 / 0.50 | 1.60 / 2.00 | 0.08 / 0.10 |
| | Z.AI | fp4 | 0.60 | 2.20 | 0.11 |

Findings
- Quant differs per provider (int4 vs fp8 on one model). Quality may differ. Bench the exact endpoint. [M]
- Cheapest list price is not cheapest agent price: DeepSeek v3.2 Baidu cache-read is 5x lower than DeepInfra. [M]
- Single-provider models (qwen3-coder-next) cannot be pinned for fallback; an outage means failure. [M]

## 2. Prompt caching
Source: /docs/guides/best-practices/prompt-caching [S]

| Family | Automatic | Explicit | Write | Read | TTL |
|---|---|---|---|---|---|
| OpenAI | yes | GPT-5.6+ | 1.25x (5.6+), free earlier | 0.25-0.5x | 30m/12h |
| Anthropic | yes | yes `cache_control` | 1.25x (5m) / 2x (1h) | 0.1x | 5m/1h |
| Gemini 2.5+ | yes | yes | input + storage | 0.25x | 5m |
| DeepSeek | yes | no | 1x | 0.1x | auto |
| Grok | yes | no | free | 0.25x | auto |
| Groq | yes | no | free | 0.5x | auto |
| Alibaba Qwen | no | yes | 1.25x | 0.1x | 5m |
| Z.AI | yes | no | free | ~0.2x | auto |
| Moonshot | yes | no | free | 0.25x | auto |

- Min cacheable prompt: 512-4096 tokens (Anthropic), 1024+ others. [S]
- Sticky routing: after a cache hit, later requests in same conversation go to same endpoint. Expires after 60 min idle. [S]
- `session_id` (max 256 chars) or `x-session-id` header pins routing explicitly. [S]
- Verify via `usage.prompt_tokens_details.cached_tokens` and `cache_write_tokens`. [S]
- Alibaba Qwen needs explicit `cache_control`; harness must send it or pay full input. [S]
- Fallbacks lose the cache; `allow_fallbacks=false` keeps it. [U]

Catalog snapshot (471 models) [M]: 348 list `input_cache_read`; 124 list `input_cache_write`. Ratios:

| Model | in $/M | cache-read $/M | ratio |
|---|---|---|---|
| `deepseek/deepseek-v3.2` | 0.28 | 0.028 | 0.10 |
| `moonshotai/kimi-k2.7-code` | 0.63 | 0.15 | 0.24 |
| `qwen/qwen3-coder` | 0.30 | 0.10 | 0.33 |
| `qwen/qwen3-coder-next` | 0.12 | 0.07 | 0.58 |
| `z-ai/glm-4.6` | 0.50 | 0.10 | 0.20 |
| `anthropic/claude-sonnet-4.5` | 3.00 | 0.30 | 0.10 |

Agent-loop effect [U, arithmetic]: each turn resends the whole transcript. With a stable prefix, turns 2..N bill the prefix at read price. Cost per task is dominated by cached reads, not list input. So bench must record `cached_tokens` and compute true $ = uncached*in + cached*read + out*out_price. A model with ratio 0.58 (qwen3-coder-next) gains little from caching.

## 3. Reasoning tokens
Source: /docs/guides/best-practices/reasoning-tokens [S]
- Billed as output tokens. Count against max output. If they eat the budget: `status: incomplete`, no visible message, still billed.
- Visible output = `output_tokens - output_tokens_details.reasoning_tokens`.
- `reasoning` object: `effort` (max/xhigh/high/medium/low/minimal/none), `max_tokens`, `enabled` (default medium), `exclude` (hide, still billed, Chat Completions only).
- `max_tokens` supported for Anthropic, Gemini, Qwen. Anthropic min 1024, max 128000; `budget = max(min(max_out*ratio,128000),1024)`; max_out must exceed budget.
- OpenAI effort ratios approx max 95%, high 80%, medium 50%. [S]
- Gemini 3: effort maps to native thinkingLevel; actual tokens decided by Google (cannot hard-cap). [S]
- `:thinking` suffix deprecated; use `reasoning` param. [S] /docs/guides/routing/model-variants

Catalog [M] (471 models): 367 have a `reasoning` object; 158 are `mandatory` reasoning (cannot disable). 37 list a separate `internal_reasoning` price (mostly Google, same as completion price).
- Cap plan: effort=low or max_tokens 1-2k for edits; verify each model's `supported_efforts` / `supports_max_tokens` from `/api/v1/models` before spending.
- Mandatory-reasoning models cannot be cheap on simple tasks. Record reasoning tokens per run. [U]
- Always set `max_tokens` on requests: also bounds the in-flight credit hold (402 if estimate exceeds budget). [S] /docs/api-reference/limits

## 4. Exacto / tool-call quality
Source: /docs/guides/features/exacto-variant [S]; variants: /docs/guides/routing/model-variants [S]
- `:exacto` suffix = sort providers by tool-calling quality (live traffic success rates, throughput/latency, OpenRouter internal benchmark). Example `moonshotai/kimi-k2-0905:exacto`.
- "Auto Exacto" runs automatically on tool-calling requests without opt-in. [S]
- No pricing or launch date in docs. [S] Not in catalog list (routing variants are not listed). [S]
- 0 `:exacto` ids in `/api/v1/models` snapshot, consistent with docs. [M]
- Caveat: exacto is a sort, not a pin. Provider/quant can change between runs, so it breaks reproducibility. Use for prod routing after bench identifies the good provider; use `order` for bench. [U]
- Other variants: `:nitro` (throughput sort, priority tier rates), `:floor` (price sort, flex tier rates), `:free`, `:batch`. Last sort suffix wins. [S]
- Free models with tools in catalog: 11 `:free` ids, all listing `tools` [M]. 3 `:free` endpoints in ZDR list [M].

## 5. Privacy and ZDR
Sources: /docs/guides/features/zdr, /docs/guides/privacy/logging [S]
- Three tiers: ZDR (no routine storage), Safety Retention (abuse only, e.g. some Google up to 90 days), Standard (variable, may train). [S]
- ZDR enable: account setting (global or per vendor group) or per request `provider.zdr:true`. Per-request can only add, not relax. Per-key guardrails `enforce_zdr_*`. [S]
- CSAM detection exception from 2026-10-27. [S]
- Cost of ZDR: docs state nothing. [S] Pricing shown per endpoint is the same field; no ZDR surcharge visible in endpoint data. [U]
- Opting out of training in account: OpenRouter will not route to training providers. Reduces the pool. [S]
- `data_collection:"deny"` filters providers that store/train. [S]
- Free-tier data treatment not specified in docs; separate account toggles exist for free vs paid training. [S] Assume free endpoints may train. [U]
- Web search plugin/tools not covered by ZDR. [S]
- ZDR list: `GET https://openrouter.ai/api/v1/endpoints/zdr` (public, no key). [M] 1037 endpoints.

ZDR coverage for shortlist candidates [M]:

| Model | ZDR endpoints | of total |
|---|---|---|
| `moonshotai/kimi-k2.7-code` | CoreWeave, Inceptron | 2 of 6 |
| `qwen/qwen3-coder-next` | Parasail | 1 of 1 |
| `deepseek/deepseek-v3.2` | Featherless, DeepInfra | 2 of 4 |
| `z-ai/glm-4.6` | DeepInfra (x2) | 2 of 3 |

Note: Baidu (cheapest DeepSeek cache-read) and Moonshot/Alibaba first-party are NOT ZDR. [M]
Decision: company repos (the company) need ZDR or `data_collection:deny`; personal/public-repo bench may use cheapest. [U]

## 6. Limits and budget guards
Source: /docs/api-reference/limits [S]
- Free models: 50 req/day, or 1000/day if >= $10 credits ever purchased. Per-minute limit not stated in docs fetched. [S]
- 402 = credits / in-flight hold; 403 = guardrail budget; 429 = rate.
- Guardrail/workspace budgets reset UTC: daily 00:00, weekly Monday 00:00, monthly 1st. [S] Matches planned $3/day, $15/week.
- Per-key spend limit exists; `GET /api/v1/key` shows remaining. [S]
- A $34 balance (>= $10 purchased) means free tier 1000/day. [U: depends on purchase history]
- 1000 free req/day is about 25-70 agent runs (an agent run is 15-40 requests). [U]

## Design decisions for bench harness
1. One OpenRouter key per purpose, per-key limit $5 (bench), later $3/day via guardrail. [S+U]
2. Every bench request: `order`, `allow_fallbacks:false`, `quantizations`, `require_parameters:true`, `max_tokens`, `reasoning` cap, `seed`. 
3. Record per run: provider, quant, prompt/cached/write/reasoning/output tokens, true $ from `usage.cost` [U: field not verified], pass/fail.
4. Candidate ranking metric: true $/passing task, using cached read price of the pinned endpoint.
5. Re-test chosen model on 2nd provider to measure quant variance before trusting.
6. Prod routing: `:exacto` or `order` list with ZDR; bench once per provider.

## Unverified / gaps
- `max_price` units, `usage.cost` field name, per-minute free limit, free-endpoint training. Verify with 1 tiny paid call (< $0.01) once approved.
- Docs pages carry no publish dates; fetched 2026-12-08.
