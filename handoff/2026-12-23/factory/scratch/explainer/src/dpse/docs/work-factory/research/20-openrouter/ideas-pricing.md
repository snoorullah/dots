# OpenRouter pricing mechanics — ideas for the factory

Date: 2026-12-08. Angle: pricing and workarounds, legitimate only. $0 research spend.
Tags: [M] measured now, [V] published number, [S] stated in docs/card, [U] inferred.

TL;DR
1. Biggest lever is not a suffix. It is picking the endpoint by cost per warm agent turn, and pinning it.
2. `:floor` / `sort:price` can cost 6x more than the best endpoint (V4-Pro). `:nitro` can cost 12x.
3. Cache hit rate matters (0% to 90% hit = -63%), but on cheap models output tokens are 78% of the bill.
4. Buy credits once at >= $15, never $5 or daily (card fee floor $0.80).
5. Total of all 9 bench experiments below: about $1.1 projected.

---

## 0. Worked-example baseline: one 30k-in / 3k-out agent turn

Warm = 90% of input served from cache, 10% fresh. Cold = no cache.
Price from live endpoint lists `https://openrouter.ai/api/v1/models/{id}/endpoints` [M 2026-12-08].

| Model / endpoint | in / out / cache-read ($/M) | Cold | Warm 90% | vs Sonnet warm |
|---|---|---|---|---|
| `anthropic/claude-sonnet-5.5` (baseline) | 2 / 10 / 0.10 | $0.0900 | $0.0387 | 1.00x |
| `anthropic/claude-haiku-5.5` | 0.1 / 0.5 / 0.01 | $0.0045 | $0.0021 | 0.05x |
| `deepseek/deepseek-v4-pro-0813` Baidu fp8 (not ZDR) | 0.269 / 0.808 / 0.0086 | $0.0105 | $0.0035 | 0.09x |
| same, cheapest-input endpoint Relace fp4 | 0.242 / 4.4 / 0.24 | $0.0205 | $0.0204 | 0.53x |
| same, cheapest ZDR (DeepInfra flex) | 1.04 / 2.08 / 0.08 | $0.0374 | $0.0115 | 0.30x |
| `deepseek/deepseek-v4.1-flash` Baidu fp8 (not ZDR) | 0.0498 / 0.199 / 0.001 | $0.0021 | $0.00077 | 0.02x |
| same, cheapest ZDR (DeepInfra flex) | 0.112 / 0.336 / 0.0034 | $0.0044 | $0.0014 | 0.04x |
| `z-ai/glm-5.3-flash` Pareto Inference nvfp4 (ZDR) | 0.045 / 0.18 / 0.012 | $0.0019 | $0.0010 | 0.03x |
| `z-ai/glm-5.3` Relace fp4 (ZDR) | 0.07 / 1.32 / 0.07 | $0.0061 | $0.0061 | 0.16x |
| `qwen/qwen3.8-27b` Near AI fp8 (ZDR) | 0.04 / 1.35 / 0.018 | $0.0053 | $0.0047 | 0.12x |
| `moonshotai/kimi-k2.7-code` CoreWeave int4 (ZDR) | 0.6 / 3.0 / 0.12 | $0.0270 | $0.0140 | 0.36x |

Sources: endpoint JSON per model (above URL), ZDR flag from the public ZDR endpoint list snapshot, both 2026-12-08.
Sonnet price: catalog `https://openrouter.ai/api/v1/models` 2026-12-08 [M].

Three facts that fall out:
1. Cheapest-input endpoint is often not the cheapest turn (V4-Pro: 5.9x worse).
2. Some cheap endpoints charge more for cache reads than for fresh input (GLM-5.2 Relace: read 0.13 vs in 0.0069).
3. ZDR-only costs 3.3x on V4-Pro ($0.0115 vs $0.0035). Privacy is a price decision.

---

## 1. Ideas

### I1. `ep-pin`: pick endpoints by warm-turn cost, pin them, cap with `max_price`

| Field | Value |
|---|---|
| What | Daily script reads public `/models/{id}/endpoints` (no key). Ranks by effective turn cost at an assumed hit rate. Emits `provider.only` + `max_price` per model. |
| Step | route (all steps that call OpenRouter) |
| Plug-in | Bake into an OpenRouter preset, so the harness config is one slug. Or into the pi provider config. |
| Saving | V4-Pro: pinned $0.0035 vs `:floor` $0.0204 = -83% [M]. Avoids a 12x blowup on `:nitro` (V4.1-flash worst warm $0.0093 vs $0.00077) [M]. |
| Why `:floor` fails | It sorts by price and admits flex endpoints [S]. Docs do not say price sort accounts for cache or output price [U]. |
| Time windows | Some endpoints change price by UTC hour (DeepSeek direct and Pareto Inference: 2x on weekdays 01-04 and 06-10 UTC; Alibaba: half price from 14:00 UTC) [M, `overrides` in endpoint JSON]. Script should read `overrides`. |
| Sources | https://openrouter.ai/docs/guides/routing/provider-selection.md ; .../model-variants/floor.md ; .../model-variants/nitro.md ; .../features/service-tiers.md ; https://openrouter.ai/docs/guides/features/presets.md (all fetched 2026-12-08) |
| Risk | Pin = single provider = no fallback; Baidu uptime 99.93% 1d [M]. `order`/`only` disables sticky routing unless one provider [S]. Baidu is not on the ZDR list [M]. Code leaves the machine to that provider. |
| Experiment | Replay 8 requests, 27k fixed prefix + varied 3k tail, `max_tokens` 300, on V4-Pro. Arms: `:floor`, default, pinned Baidu. Read `usage.cost` and `cached_tokens`. Projected $0.13. Kill if default routing already lands on the pinned endpoint, or pinned/floor ratio < 1.5x. |

### I2. Cache-hit discipline in the agent loop

| Field | Value |
|---|---|
| What | Send `session_id` / `x-session-id` on every call. Keep prefix byte-stable. Append-only history. No timestamps or random ids in system prompt. Stable tool-definition order. |
| Step | implement, apply, test (any loop step) |
| Saving | Hit rate vs cost per turn, V4.1-flash Baidu: 0% $0.00209, 50% $0.00136, 75% $0.00099, 90% $0.00077, 97% $0.00067 [M]. 0 to 90% = -63%. V4-Pro -67%. Sonnet -57%. |
| Cache buster cost | One timestamp in the system prompt resets to cold = 2.7x cost on flash [M]. |
| Output share | At 90% hit, output is 78% of flash turn cost [M]. Next lever is reasoning effort and output length, not input. |
| Mechanics | Sticky routing keeps the cache provider for 60 min; with `session_id` it starts on the first request, without it only after a cache hit is seen [S]. Sticky only if cache read < input price [S]. |
| Claude refs | Anthropic cache write 1.25x (5 min) or 2x (1 h), read 0.1x [S]. Automatic caching via one top-level `cache_control` [S]. |
| Context tiers | Some families double price past a prompt-token threshold (GPT-6.2 family at 272k) [M]. Keep contexts under it. |
| Sources | https://openrouter.ai/docs/guides/best-practices/prompt-caching.md (2026-12-08); catalog `overrides` 2026-12-08 |
| Risk | Harness (pi / Claude Code) may already rewrite or compact context; lever may be out of our hands. |
| Experiment | 10-turn replay on `z-ai/glm-5.3-flash`, 30k prefix. Arms: with `session_id`, without, with timestamp in system prompt. Compare `cached_tokens / prompt_tokens` and cost. Projected $0.04. Kill if no-`session_id` already hits >= 85%. |

### I3. Free-model screening lane (bench pre-screen, $0)

| Field | Value |
|---|---|
| What | Run candidate models on 2-3 easy bench tasks on `:free` endpoints before spending paid credits. Free tool-capable models: `recursive/flint-v1.1:free`, `particle-ai/particle-1:free`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `nvidia/nemotron-3.5-lightning:free`, `scaledown/toolcall:free`, `openrouter/free`. |
| Step | route (model selection), test |
| Saving | 8 candidates x 3 tasks x 20 turns = 480 requests. At about $0.003 paid per turn that is $1.44, 29% of the $5 test budget [U on per-turn price]. |
| Limits | 50 free requests/day; 1000/day if >= $10 credits ever purchased [S]. |
| Gotchas | A `:free` model inside a `models` fallback array falls back to paid and bills [S]. Use `openrouter/free` alone, or list only `:free`. `stealth/tinsel-alpha` expires today [M]. nemotron-3-ultra uptime 90%, max output 64k [M]. |
| Sources | https://openrouter.ai/docs/guides/routing/model-variants/free.md ; https://openrouter.ai/docs/faq.md ; https://openrouter.ai/docs/guides/routing/routers/free-router.md ; catalog 2026-12-08 |
| Risk | Free endpoints can log or train on prompts per provider policy; account has separate paid/free toggles [S]. Hand-written bench tasks only, never company code. Free-tier pass rate may not predict paid-endpoint pass rate (quantization, throttling) [U]. Do not use extra accounts to get more quota (ToS, dropped). |
| Experiment | 3 easy tasks x `recursive/flint-v1.1:free`, record pass, tokens, retries. $0. Kill if pass < 60% of Sonnet on the same tasks. |

### I4. Batch lane for single-shot steps (review, summarize, test-gen, judge)

| Field | Value |
|---|---|
| What | Submit non-interactive, independent calls through `/api/v1/batches` (24h window, most finish in minutes) [S]. |
| Step | review, summarize, test, bench LLM-judge |
| Saving | Sonnet 5.5 `:batch` cold $0.090 to $0.045 (-50%) [M]. Haiku 5.5 $0.0045 to $0.00225 [M]. `z-ai/glm-5.3-flash:batch` $0.00089 vs cheapest sync cold $0.00143 (-37%) [M]. V4.1-flash `:batch` only -7% vs Baidu sync [M]. |
| Trap | Batch is not always cheaper. `qwen/qwen3.8-27b:batch` is $0.16/$2.00 vs sync $0.034/$1.25. `moonshotai/kimi-k3:batch` prompt $2.28/M vs sync $0.19/M [M]. Always compare against the cheapest sync endpoint. |
| Not for loops | Each agent turn depends on the previous one. Cache writes inside a batch are not guaranteed visible across lines [S]. |
| Sources | https://openrouter.ai/docs/batch-quickstart.md ; https://openrouter.ai/docs/guides/routing/model-variants/overview.md ; catalog 2026-12-08 |
| Risk | Needs a custom script (pi / Claude Code do not submit batches) [U]. Latency. Batch credit pre-check against estimated output (1,024 tokens if unset) [S]. |
| Experiment | 20 review calls (30k/3k) on `glm-5.3-flash`: batch vs sync. Record `usage.cost`, completion time. Projected $0.04. Kill if median batch latency > 30 min or cost delta < 15%. |

### I5. `:floor` / flex tier for latency-tolerant loop steps

| Field | Value |
|---|---|
| What | `:floor` admits flex endpoints to the price sort [S]. Flex = lower price, lower processing priority [S]. |
| Step | summarize, review (sync), overnight bench runs |
| Saving | Among ZDR endpoints: DeepInfra flex vs same model on-demand, V4.1-flash $0.00143 vs $0.00179, V4-Pro $0.0115 vs $0.0144, MiniMax-M3 $0.0045 vs $0.0057 = about -20% each [M]. |
| Limit | No gain when the cheapest endpoint is not flex (Baidu). Overlaps with I1: pin a flex tag explicitly instead of trusting `:floor`. |
| Sources | https://openrouter.ai/docs/guides/features/service-tiers.md ; .../model-variants/floor.md |
| Risk | Slower, may time out inside the harness; bench wall-clock grows. |
| Experiment | 10 summarize calls on V4.1-flash, flex vs standard DeepInfra tags. Record p50/p95 latency and cost. Projected $0.03. Kill if p95 > 3x or cost delta < 10%. |

### I6. Credit purchase batching (fee floor)

| Field | Value |
|---|---|
| What | Card fee is 5.5% with $0.80 minimum; crypto 5%, no minimum; fee is added on top of credits [S]. Break-even for the minimum is $14.55. |
| Step | budget (outside the pipeline) |
| Worked example | Buy $5: pay $5.80 (+16%). Buy $10: $10.80 (+8%). Buy $15: $15.83 (+5.5%). Crypto $5: $5.25 [S, computed]. |
| Saving | $15/week as 5 daily $3 buys = $19.00; as one $15 buy = $15.83. Saves $3.17/week (-17%) [computed from FAQ]. |
| Cap trick | Buy $15 once, then set a per-key spend limit of $5 for testing so the $5 budget is a hard cap [S: key `limit_usd` in limits doc]. |
| Terms | Credits expire after 1 year; refund within 24h, fees non-refundable, crypto never refundable [S]. |
| Sources | https://openrouter.ai/docs/faq.md ; https://openrouter.ai/docs/api-reference/limits.md (2026-12-08) |
| Risk | $15 up front exceeds the $5 test budget on paper (prepaid, not spent). Needs owner OK. |
| Experiment | Read the checkout fee line for $15 (expect $0.83). Incremental $0 if the purchase happens anyway. Kill if fee differs. |

### I7. Response cache for deterministic replays and crash-resume

| Field | Value |
|---|---|
| What | Header `X-OpenRouter-Cache: true`. Identical request (same key, model, body) returns from cache, zero billing. TTL 1-86400 s, default 300. Scoped to the API key. Also enabled via preset `cache_enabled` [S]. |
| Step | test (bench replays), apply (retry after crash) |
| Saving | Sonnet baseline pass: 30 tasks x 20 turns x $0.0387 = $23 per full pass [U on turn count]; an identical re-run costs $0 if request bodies are byte-identical. Crash at turn 15 of 20 replays 15 turns free. |
| Sources | https://openrouter.ai/docs/guides/features/response-caching.md (2026-12-08) |
| Risk | Cached output is returned verbatim regardless of temperature [S]. Kills pass@k sampling; use `X-OpenRouter-Cache-Clear: true`. Hits only if the harness body is deterministic (no timestamps, tmp paths) [U]. |
| Experiment | Send one 30k request twice to `glm-5.3-flash` with the header. Expect `X-OpenRouter-Cache-Status: HIT` and cost 0 on the second. Projected $0.0012. Kill if the headers or cost do not show a hit. |

### I8. Advisor server tool: cheap executor, capped strong consults

| Field | Value |
|---|---|
| What | `openrouter:advisor` lets the executor call a stronger model at decision points. Advisor can be any OpenRouter model; consults capped per request [S, beta]. |
| Step | plan, review |
| Saving | Sonnet loop, 20 warm turns = $0.77/task. Flash executor 20 x $0.0010 = $0.02 + 3 consults of Sonnet 5.5 (8k in, 1k out, $0.026 each) = $0.078. Total $0.098/task (-87%) [U: quality and advisor billing rate assumed]. |
| Sources | https://openrouter.ai/docs/guides/features/server-tools/advisor.md (2026-12-08) |
| Risk | Beta API. Needs direct API access; unclear if pi exposes server tools [U]. Advisor billing at advisor-model price is assumed, not stated. Quality gain unproven. |
| Experiment | 6 tasks: `glm-5.3-flash` alone vs with Sonnet advisor (`max_completion_tokens` 1024). Projected $0.72. Kill if pass gain < 10 points or advisor spend > 50% of run cost. |

### I9. Pareto router as a price/quality probe

| Field | Value |
|---|---|
| What | `openrouter/pareto-code` + `min_coding_score`: router picks the cheapest model in the chosen score tier (Artificial Analysis FrontierCode scores). No router fee [S]. |
| Step | route (discovery, not production) |
| Saving | Unknown. Use it to learn which model it resolves to per tier, then pin that model through I1. |
| Sources | https://openrouter.ai/docs/guides/routing/routers/pareto-router.md (2026-12-08) |
| Risk | You cannot cap per-request cost; model changes over time [S]. High tier could resolve to an expensive model. Use low and medium tiers, `max_tokens` small. |
| Experiment | 3 calls (score 0.2, 0.4, 0.7), 1k in, `max_tokens` 200. Read `response.model` and cost. Projected $0.06. Kill if resolved models are all > $1/M input. |

---

## 2. Experiment budget

| Idea | Projected $ |
|---|---|
| I1 ep-pin replay | 0.13 |
| I2 cache discipline | 0.04 |
| I3 free screen | 0.00 |
| I4 batch lane | 0.04 |
| I5 flex | 0.03 |
| I6 credit fee | 0.00 (fee only) |
| I7 response cache | 0.002 |
| I8 advisor | 0.72 |
| I9 pareto probe | 0.06 |
| Total | about 1.03 |

Suggested order: I6, I1, I2, I7, I3, I4, I5, I9, I8.

---

## 3. Checked and dropped (worked examples)

| Item | Result |
|---|---|
| BYOK | Fee is 5% of list cost, but pay-as-you-go includes $25,000/month free [S]. For us fee = $0, and OpenRouter passes provider prices through without markup [S]. So BYOK saves $0 per token. Only worth it for provider-side discounts or rate limits. Check direct-provider price pages first ($0). |
| `:nitro` | Priority-tier endpoints. V4.1-flash worst warm turn $0.0093 (12x). Do not use for cost goals. |
| `:exacto` | Quality sort for tool-call reliability, not price [S]. Use only if bench shows tool-call failures on a pinned cheap provider. No saving. |
| 1% data-use discount | Opt in to OpenRouter using prompts/outputs for a 1% discount [S]. At $15/week = $0.15. Not worth the data exposure. |
| Free-tier farming (multiple accounts, shared keys) | ToS violation. Dropped. |
| Zero completion insurance | Automatic: empty or error responses are not billed [S]. Nothing to do. |
| `perplexity/pplx-decider-v1.3` | Not in the live catalog (only `sonar`, `sonar-pro`, `sonar-reasoning-pro`, `sonar-deep-research`, `sonar-pro-search`) [M 2026-12-08, `https://openrouter.ai/api/v1/models`]. Sonar models charge $0.005-0.018 per search on top of tokens, so they are poor coding workers. |

---

## 4. Caveats

1. Endpoint prices move by the minute. Re-run `ep-pin` before any experiment.
2. Per-turn math assumes 30k in / 3k out and a flat 90% hit rate. Real agent turns vary.
3. "Price sort uses list price only" is inferred [U]; the experiment in I1 tests it.
4. Quality is not part of any number here. Every saving needs the bench pass-rate gate (within 5% of Sonnet).


---

## Check

Adversarial check, 2026-12-08. Sources re-fetched; endpoint prices re-read live.

| Idea | Verdict | Reason |
|---|---|---|
| I1 ep-pin | **REFUTED as stated** | See 1 |
| I2 cache + session_id | Holds | Math reproduces; mechanism in doc |
| I3 free screen | **REFUTED** | See 3 |
| I4 batch lane | Holds | Prices and `usage.cost` confirmed |
| I5 flex | Holds (narrow) | Same-provider flex -20% confirmed |
| I6 credit batching | Holds | Fee math confirmed; strawman baseline |
| I7 response cache | Holds, downgrade magnitude | Mechanism stated; $23 is [U] |
| I8 advisor | **REFUTED** | See 8 |
| I9 pareto probe | Holds | Exists, no fee, reports model |

### 1. I1 refuted

1. **Wrong baseline.** Provider-selection doc: default routing ranks by "effective price", incl. real cache hit rate and typical in/out mix [S, `provider-selection.md`].
   ├─ Idea compares pinned vs `:floor` only.
   └─ Default routing was never priced. Saving vs what we run today is unknown.
2. **`:floor` pick is inferred, not measured.** Doc only says "sorts by price". That it lands on Relace is [U], not [M].
3. **Numbers drifted within hours** (live endpoints, [M]):
   ├─ Baidu V4-Pro-0813 warm now `$0.0031` (claimed `$0.0035`)
   └─ Relace warm now `$0.0198` (claimed `$0.0204`); ratio still ~6x
4. **12x `:nitro`** is the worst endpoint in the list (`crusoe/fp8/fast`, `$0.00932`), not what `:nitro` picks. Bound, not expectation.
5. **Baidu is not ZDR** (not in `zdr.json`). Code leaves the box.

> Repair: tag [U], baseline = default routing, then rerun the 8-request replay. Keep as an experiment, not a claimed saving.

### 2. I2 holds

├─ V4.1-flash Baidu cold `$0.00209`, warm `$0.00077` = -63% [M, live]
├─ V4-Pro Baidu `$0.00942` to `$0.00311` = -67% [M]
├─ Sonnet 5.5 `$0.0900` to `$0.0387` = -57% (cache read `$0.10/M`, catalog) [M]
├─ Output share 77.6% at 90% hit [M]
├─ `session_id`, sticky 60 min, `cached_tokens` readable [S, `prompt-caching.md`]
└─ Caveat: 0% baseline may be a strawman if the harness already caches. Measure real hit rate first.

### 3. I3 refuted

1. **Rate limit conflicts with budget.** FAQ: under `$10` of credits ever purchased = 50 free req/day; at least `$10` = 1000/day [S, `docs/faq.md`].
   └─ 480 requests needs the `$10` purchase, or 10 days.
2. **Saving is not a saving.** Only 11 `:free` models in the catalog [M]. None are the paid candidates (V4.1, GLM, Qwen, Kimi).
   └─ Free-lane runs do not replace any paid-candidate run. `$1.44` is a counterfactual on different models.
3. **Prices unmeasured.** `$0.003/turn` is [U] and conflicts with the doc's own table (flash turns `$0.0008` to `$0.002`).
4. **Weak predictor.** Doc says free variants may differ in limits and availability [S, `free.md`]. Pass rate will not transfer.

> Repair: keep as a $0 smoke test of the harness wiring only. Drop the $1.44 / 29% claim.

### 4. I4 holds

├─ `anthropic/claude-sonnet-5.5:batch` in `$1`, out `$5` per M vs `$2`/`$10`: cold `$0.0450` vs `$0.0900` [M]
├─ `z-ai/glm-5.3-flash:batch` Together `$0.00089` cold vs cheapest sync (Relace) `$0.00143` = -38% [M]
├─ V4.1-flash `:batch` `$0.00195` vs Baidu `$0.00209` = -7% [M]
├─ Batch result carries `usage.cost`: observable [S, `batch-quickstart.md`]
├─ 24h window only; no `stream`; credit pre-check uses 1,024 out if unset [S]
└─ Caveats: Relace uptime 95.4%, Together batch endpoint has no uptime data. Saving is only on cold single-shot steps.

### 5. I5 holds (narrow)

├─ DeepInfra flex vs DeepInfra standard, warm [M]:
│   ├─ V4.1-flash `$0.00143` vs `$0.00179` (-20%)
│   ├─ V4-Pro-0813 `$0.01152` vs `$0.01440` (-20%)
│   └─ MiniMax-M3 `$0.00452` vs `$0.00565` (-20%)
├─ Both tags in `zdr.json`
├─ Response reports serving tier [S, `service-tiers.md`]
└─ Caveat: unconstrained, `:floor` lands on cheaper non-flex (Baidu `$0.00077`). Gain exists only under a ZDR rule.

### 6. I6 holds

├─ Card fee 5.5%, `$0.80` min, added on top [S, `docs/faq.md`]
├─ `$5` costs `$5.80`; `$15` costs `$15.83` (0.825 rounded); 5 x `$3` = `$19.00` [computed, correct]
├─ Per-key `limit` / `limit_remaining` exist [S, `limits.md`]
└─ Caveats: baseline (5 daily buys) is a strawman. Fee terms are "PayGo Standard" only. `$15` prepay exceeds the `$5` test budget on paper.

### 7. I7 holds, downgrade magnitude

├─ Hit = zero billing, `X-OpenRouter-Cache-Status` header, TTL 1-86400 s [S, `response-caching.md`]
├─ Key = API key + model + body hash; **JSON property order matters** [S]
├─ Cached output ignores `temperature` [S]
├─ `$23` pass = 30 x 20 x `$0.0387` is arithmetic on a [U] turn count. Tag [U].
└─ Re-run after 24h misses (max TTL). A Sonnet pass alone exceeds the `$5` test budget; reuse existing Claude run records instead.

### 8. I8 refuted

1. **Advisor billing not stated.** No billing or usage text on `advisor.md` [S]. "$0.026 per consult" is assumed. Tag was already [U].
2. **Cap is not ours.** "Consultations are capped per request by OpenRouter's fixed limit"; `max_uses` is not honored [S]. The "3 consults" figure is unsupported.
3. **No consult-count control.** Params: `model`, `instructions`, `forward_transcript`, `max_completion_tokens`, `reasoning`, `temperature`. Nothing limits count.
4. **Beta**, may change.
5. **-87% rests on quality being equal.** Unproven; the idea says so.

> Repair: cannot be claimed. A `$0.72` experiment would also have to read advisor cost from the generation record first (probe with 1 call, ~`$0.03`).

### 9. I9 holds

├─ `openrouter/pareto-code` exists in catalog, price `-1` (variable) [M]
├─ No router fee; cost cannot be capped per request [S, `pareto-router.md`]
├─ Tiers: `<0.33` low, `0.33-0.66` medium, `>=0.66` high; omit = high [S]
├─ Within tier: cheapest available [S]; response `model` names the resolved model [S]
└─ No saving is claimed. Probe only. Use `max_tokens` small.

### 10. Fixes to apply

1. I1: retag [U], baseline = default routing.
2. I3: drop the saving claim; keep as $0 wiring smoke test.
3. I7: retag $23 as [U].
4. I8: remove from the savings list until advisor billing is read from a real generation record.
5. Corrected experiment budget: drop I8 `$0.72`; total about `$0.31`.
