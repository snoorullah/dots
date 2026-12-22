# PLAN — OpenRouter models for the AI factory

Synthesis of `catalog.md`, `platform-{limits,routing,agents}.md`, `harness-design.md`,
`methodology.md`, `evidence-*.md` (incl. every `## Check`). Date 2026-12-08.
Tags: `[M]` measured now · `[V]` vendor/benchmark · `[S]` docs/model card · `[U]` inferred.
Prices per 1M tokens, OpenRouter snapshot 2026-12-08 `[M]`
(`https://openrouter.ai/api/v1/models`, `/models/{id}/endpoints`).

---

## 1. TL;DR

1. The money is there: 6 paid models price 10–100x under Sonnet 5.5 ($2/$10) at the same
   blended shape, and 7 free ones cost $0 — but **no spend is possible yet**: model-bench has
   no remote runtime, no TLS egress, no token/cost capture and no spend cap `[M]`.
2. **"Quality within 5% of Sonnet" cannot be claimed on 14 tasks** — one task is 7.1 points
   `[M]`. The claim this programme can actually make is *failure rate ≤5% against the
   reference-patch ceiling*, and only at 59+ clean runs with zero failures.
3. Spend plan: $0 harness → $0 free kill-filter → **$1.60 smoke + Sonnet calibration** →
   $2.50 full suite → $0.50 reserve. Gate between every stage; $0 until Stage 1.

---

## 2. Ranked shortlist

Projection method: the **only measured token profile** is one llama-server/pi run,
2,679 in / 1,305 out `[M]`, and it is a **lower bound** (cached prefix excluded).
`$/task (pi)` = 0.0027·in + 0.0013·out. `$/task (reas.)` assumes 30k output for
mandatory-reasoning models, because reasoning bills as output `[S]`. Both columns are `[U]`
arithmetic on `[M]` prices — Stage 1's first job is to replace them with measured tokens.

### 2a. Free — Stage 0 only

| id | provider pin | $ in/out/cache | evidence | $/task | why |
|---|---|---|---|---|---|
| `recursive/flint-v1.1:free` | `recursive` bf16, sole endpoint | 0 / 0 / – | `[V]` vendor only; no independent row as of 2026-12-03 | $0 | SWE-bench V 76.6, T-Bench 2.1 64.5, unexecutable tool calls 0.1–0.4% `[V]`; built for coding agents |
| `particle-ai/particle-1:free` | `particle-ai/us`, quant unknown | 0 / 0 / – | `[V]` vendor only, no coding leaderboard row | $0 | token-efficient post-train of DeepSeek V4.1 Flash; 28–52% fewer output tokens than base `[V]` |
| `scaledown/toolcall:free` | ScaleDown, quant unknown | 0 / 0 / – | none | $0 | only ZDR free endpoint `[M]`; 1M ctx, no reasoning; constrained tool picker, not a coder |
| `nvidia/nemotron-3.5-lightning:free` | Nvidia nvfp4 | 0 / 0 / – | none | $0 | 1M ctx, 100% uptime `[M]`; zero coding evidence — pure lottery ticket |
| `nvidia/nemotron-3-ultra-550b-a55b:free` | Nvidia, quant unknown | 0 / 0 / – | `[V]` AA index 12, rank 32/37; Arena code 76/78 | $0 | included only as a measured-weak control; uptime 90.5% `[M]` |
| `google/gemma-4-31b-it:free` | Google AI Studio | 0 / 0 / – | `[V]` SWE-V 38–46 by scaffold; DeepSWE 0.3% | $0 | weak-coder control; max out 32k caps agent loops |
| `google/gemma-4-26b-a4b-it:free` | Google AI Studio | 0 / 0 / – | `[V]` same family | $0 | second control; drop if 31b fails |

Throughput ceiling `[S]`: 20 req/min, 1000 req/day (account is ≥$10 lifetime, confirm via
`free_model_daily_requests.limit`). A 14-task pi suite is ~200 requests → **≈3 free
candidates/day, and one 70-run suite would eat a whole day.** Stage 0 is a queue.

### 2b. Paid — 8, ranked by projected $ per passing task

| # | id | provider pin (quant) | $ in / out / cache | evid. | $/task pi | $/task reas. | why |
|---|---|---|---|---|---|---|---|
| 1 | `z-ai/glm-5.3-flash` | `relace` fp4 (fp8: BaseTen/Parasail/Inceptron) | 0.040 / 0.078 / 0.030 | `[V]` | $0.0002 | $0.0024 | cheapest blended non-free (0.048 vs 3.60); 38 endpoints; **but** T-Bench 4.0 37.4 vs Sonnet 5.5 64.1 `[V]` — expect a hard-task hole |
| 2 | `deepseek/deepseek-v4.1-flash-1017` | `sail-research` fp4 | 0.020 / 0.200 / 0.001 | `[V]` | $0.0003 | – | Arena agent-code 1123 ≈ Sonnet 5 High 1122 (inside ±8) `[V]`; 55 endpoints; cache-read 200x below input |
| 3 | `openai/gpt-oss-120b` | `near-ai` fp4 (3 endpoints lack tools `[M]`) | 0.030 / 0.150 / 0.015 | `[V]` | $0.0003 | $0.0046 | open weights, 17 endpoints, ZDR; Auto-Exacto cut its tool errors 36% `[V]`; risk: Harmony tool calls leak into content `[S]` |
| 4 | `deepseek/deepseek-v4.1-flash` | `baidu` fp8 | 0.050 / 0.200 / 0.001 | `[V]` | $0.0004 | – | the 1017 snapshot's parent; keep as the fallback id if 1017 is pulled; 33 endpoints |
| 5 | `particle-ai/particle-1` | `particle-ai/us` (quant unknown) | 0.070 / 0.500 / 0.030 | `[V]` | $0.0008 | – | the only candidate whose pitch *is* token efficiency; single provider = single point of failure `[M]` |
| 6 | `deepseek/deepseek-v3.2` | `deepinfra` fp4 | 0.260 / 0.380 / 0.130 | `[V]` strongest | $0.0012 | – | **best-evidenced**: SWE-V 70.0 vs Sonnet 4.5 71.4 on one shared mini-SWE scaffold, 0.68x cost `[V]`; tool-call error 0.07% at DeepInfra fp4 `[M]` |
| 7 | `qwen/qwen3-coder-next` | `parasail` bf16 (only endpoint) | 0.120 / 0.800 / 0.070 | `[V]` | $0.0014 | – | bf16 removes quant risk; cache ratio 0.58 so caching barely helps; T-Bench 2.0 in Claude Code 25.8 vs Sonnet ~37–42 `[V]` |
| 8 | `moonshotai/kimi-k2.7-code` | `coreweave` int4 | 0.600 / 3.000 / 0.120 | `[V]` | $0.0055 | **$0.092** | best cheap SWE-V (78.2 vs Sonnet 5 79.6, 5.4x cheaper per test `[V]`); mandatory reasoning + $3 output makes it the **cost risk**, not the cheap option |

Reference, same arithmetic: `anthropic/claude-sonnet-5.5` $2/$10 → **$0.018/task (pi)**,
**$0.31/task** at 30k reasoning output. `anthropic/claude-haiku-5.5` $0.10/$0.50 →
$0.0009/task — the honest "do nothing clever" option and a fair Stage-1 comparator.

Reading of the table:

1. Rows 1–5 are 20–60x under Sonnet and **not** evidence-led; rows 6–8 are evidence-led and
   5–20x under. Test both groups or the answer is biased.
2. Mandatory reasoning flips the ranking. `glm-5.3`, `kimi-k2.7-code` and `glm-5.2`
   ($2.61 out) are cheap on input and expensive where the tokens actually go.
3. Every price above is the **cheapest tool-capable endpoint**, usually fp4/int4. Pin
   `provider.only=[tag]`, `allow_fallbacks:false`, `quantizations`, `require_parameters:true`
   on every request `[S]`.

---

## 3. Exclusions

| id / class | reason |
|---|---|
| `mistralai/codestral-2508` | zero agentic-coding evidence; FIM/autocomplete positioning; `exp` field 2026-12-31 `[M]` |
| `mistralai/devstral*` | the actual Mistral agentic coders are **absent** from the catalog `[M]` |
| `qwen/qwen3-coder-30b-a3b-instruct` | SWE-V 60.4 `[V]`; the same weights are already benched locally for $0 — cloud adds only cost |
| `qwen/qwen3-coder` (480B) | one fp4 provider, no fresh numbers, dominated by `coder-next` |
| `qwen/qwen3.6-35b-a3b`, `qwen/qwen3.8-27b` | AA marks both deprecated in favour of Qwen4 `[V]`; 128M-token verbosity at xhigh `[V]` |
| `minimax/minimax-m3` | AA deprecated → M4 `[V]`; T-Bench 2.0 gap 13.5 pts to Sonnet 4.6 `[V]` |
| `z-ai/glm-5.2` | dominated by 5.3 on both axes; $2.61 output |
| `z-ai/glm-5.3` (full) | $1.32 out + mandatory reasoning → $0.040/task projected, 20x its Flash sibling, for +1.5 pts on T-Bench 4.0 `[V]` |
| `moonshotai/kimi-k2.6` | behind `k2.7-code` on SWE-V and T-Bench `[V]`; vendor 80.2 SWE-V claim **not found in the source** (refuted) |
| `nvidia/nemotron-3-ultra` (paid) | AA rank 32/37, Arena 76/78 `[V]`; 36.5 retries vs 0.3 `[V]` |
| `google/gemma-4-*` (paid) | long-horizon collapse (DeepSWE 0.3%, SWE-Pro Hard 14.2%) `[V]`; third-party chat-template tool bugs `[S]` |
| `x-ai/grok-4.3`, `google/gemini-3.6-flash` | 42% / 19% of Sonnet's blend with no evidence advantage; no grok-code model in catalog `[M]` |
| `deepseek/deepseek-v4-flash-0731` | 46.8% 1-day uptime `[M]` |
| `google/gemini-3.1-flash-lite` | 79.7% 1-day uptime on the cheapest endpoint `[M]` |
| `deepseek/deepseek-v4-pro*`, `deepseek-v3.2-exp` | cost more than Flash with lower AA index; DeepSeek's own API redirects Pro → Flash `[S]` |
| `stealth/tinsel-alpha` | `exp` is today `[M]` |
| `openai/gpt-5-mini`, `gpt-5-nano` | expire 2026-12-11 `[M]` |
| `openrouter/free`, `~*-latest`, `:batch`, `:tee` | router/alias with no fixed model; `:batch` latency is unusable interactively |
| `liquid/lfm-3-1.7b:free`, any <8B | too small for tool-driven edits |
| `*-omni`, `*-vl`, vision ids | not text→text coding |
| **Featherless** endpoint of any DeepSeek | 23.20% tool-call error rate, 7-day window to 2026-12-08 `[M]` — a provider-level ban, not a model one |
| `perplexity/pplx-decider-v1.3`, Mercury Decide | **not in the catalog `[M]`**; the OR page 404s. Revisit only if `GET /api/v1/models` lists them |

---

## 4. Staged test plan — $5 ceiling

Every stage has an entry gate, a spend ceiling, an exit gate. **No stage starts before the
previous exit gate is met on recorded runs.** All screening runs use the **pi** agent: same
model under a Claude-Code-shaped context costs 10–20x more `[U]`, and Claude Code on
non-Anthropic models is officially unsupported `[S]`.

| stage | models | tasks × repeats | runs | ceiling | exit gate |
|---|---|---|---|---|---|
| **−1** harness | none | — | 0 | **$0** | §5 build list green: `validate --all` on 14 tasks + a stub cell records non-null `prompt_tokens`, `generated_tokens`, `cost_usd` |
| **0** free kill-filter | 7 free ids, queued ~3/day | 14 × 1 | 98 | **$0** | per model: **≥11/14 pass AND 0 scope violations AND median turns ≤12**. Else dropped, not retried |
| **1a** platform probes | any one cheap id | 6 tool probes + 1 budget probe | ~10 | **$0.10** | key-limit status code observed (docs say 402 *and* 403 `[S]`); `usage.cost` present; `max_price` units confirmed; `/generation` lag measured |
| **1b** Sonnet calibration | `claude-sonnet-5.5` | 5 × 3 | 15 | **$0.50** | **≥14/15 pass** → the reference-patch ceiling is a valid stand-in for Sonnet. <14/15 → the word "Sonnet" leaves the claim entirely |
| **1c** paid smoke | top 6 of §2b | 5 × 3 | 90 | **$1.00** | per model: **15/15 pass, 0 scope violations, measured $/passing run ≤ 1/20 of 1b's figure** |
| **2** full suite | ≤3 survivors | 14 × 5 | 210 | **$2.50** | **70/70 per model** → one-sided 95% CP upper bound on failure rate **4.2%** `[M]`. 69/70 → bound 6.6%, claim not made |
| **3** agent cost | 1 winner, claude-code agent | 5 × 3 | 15 | **$0.40** | measures the real factory overhead; no pass/fail gate, a cost number only |

Committed: **$4.50.** Reserve **$0.50.** Stage 1's first deliverable is a measured token
profile, which re-prices Stages 1c–3 before they run.

Promotion also requires the composite, all of it:
`0 scope violations` · `diff_lines ≤ 2x reference.patch` · `median turns ≤ 1.5x baseline` ·
blind Opus-5 diff review ≥ "acceptable" on a 5-task sample.

### Kill rules

1. **Any** scope violation, any stage → candidate out. It wrote outside `allowed_paths`;
   in the factory that is a bad commit. (Scope failure is already the dominant local failure
   mode: 11 of 49 runs `[M]`.)
2. Cumulative spend hits 80% of a stage ceiling → stage halts, report.
3. Two candidates fail Stage 1c for the same reason → **stop and fix the harness**; the
   candidates are not the variable.
4. Measured $/passing run > 1/5 of the Sonnet figure → drop; not worth the quality risk.
5. Measured output tokens > 10x the pi profile on a mandatory-reasoning model → re-price and
   drop if rule 4 trips.
6. **Any request to loosen a gate, `max_diff_lines` or `forbidden_paths` to make a model pass
   → the programme stops.** Moving the gate voids the comparison.
7. `providers_served` ⊄ the pinned tag → `infra_error`, never a quality number.

### Budget unlock

> Ask for more than $5 only on a written Stage 2 record showing, for at least one candidate:
> 70/70 pass, 0 scope violations, measured $/passing task ≤ 1/20 of the Sonnet figure.

The extra money then buys **suite growth** (§8), not more candidates.

---

## 5. Harness work before any spend — ordered build list

From `harness-design.md` §11 + `methodology.md` Stage −1. Steps 1–4 are the gate: **nothing
runs against a real key until step 4 passes.** All tests hit a new stdlib
`tests/fake_openrouter.py`; no network in any test.

| # | Step | TDD tests | Why it blocks spend |
|---|---|---|---|
| 1 | `bridge.py host --kind openrouter`: path map `/v1/messages → /api/v1/messages` (base must be `…/api`, not `…/api/v1`, or Claude Code 404s `[S]`), credential strip + `Bearer` inject, 0600 key-file check, deny `/key` `/keys` `/credits` `/generation`, https-only upstream; matrix kind + remote preflight branch | T1–T9, T36–T39 | the key is the only secret; the agent must never read the balance or mint a key |
| 2 | Request shaper: merge `provider.only`/`allow_fallbacks:false`/`quantizations`/`require_parameters:true`/`temperature 0`/`seed` (only when the **endpoint** lists it — SiliconFlow fp8 for qwen3-coder-30b does not `[M]`); deny a `models` fallback array on a `:free` cell | T10–T15 | without the pin, routing drifts between runs and the numbers mean nothing |
| 3 | Usage tee → record: `cost_usd`, `prompt_tokens`, `generated_tokens`, `cached_tokens`, `requests`, `provider`; absent-never-null (any request lacking `cost` → omit `cost_usd`, set `cost_source:"incomplete"`); `model_load_s`/`peak_vram_mib`/`probe_*` always absent; **no paid warm-up probe** | T16–T22 | there is no cost field in the schema today `[M]`, so today a run cannot be priced |
| 4 | **Ledger + guard** — flock'd append-only `spend.jsonl`; refuse when `spent(window)+projected > cap` for total $5 / $3 UTC-day / $15 UTC-week / $0.05 run; projection = max prior cost of same (cell,task) → price-scaled → declared ceiling; in-run 403 after the run cap; `/api/v1/key` usage-drift check between cells | T23–T31 | **← the line.** No real key before this is green |
| 5 | Error classification: 429 / 5xx / mid-stream `finish_reason:"error"` / provider mismatch → `infra_error`; 402/403 with `limit_source` → `refused`; prose refusal or no tool call → real `fail_gate`; free-tier token bucket at 20 rpm | T32–T35 | otherwise a rate limit reads as a quality failure and a free model fakes a score |

Also at $0, before Stage 0: run all 14 tasks locally at least once (12 have never run `[M]`
— an unexercised gate reads as a model failure), and measure pi's per-step prompt size so the
Claude Code comparison in Stage 3 has a denominator.

---

## 6. Ops after testing — $3/day, $15/week

Two independent layers; either alone is insufficient.

| layer | mechanism | status |
|---|---|---|
| OpenRouter, primary | a dedicated inference key with `limit=3`, `limit_reset="daily"` via `POST /api/v1/keys` (needs a **management** key) | `[S]` |
| OpenRouter, weekly | one key holds one `limit`/`limit_reset`, so the weekly $15 needs a **guardrail or workspace budget** at `reset_interval=weekly` | `[S]`; **whether a personal account has Guardrails is `[U]`** |
| weekly fallback | the dispatcher reads `usage_weekly` from `GET /api/v1/key` and refuses to dispatch at ≥$15 | `[S]` fields exist |
| bench-side | the §5 step-4 ledger enforces the same caps locally, UTC windows, before any request leaves | by construction |

Honest limits: a cap is checked **at request start**, so one in-flight request can overshoot
by its own cost `[S]`. Windows are UTC calendar, not rolling `[S]`. The key-limit status code
is 402 in one doc and 403 in another `[S]` — Stage 1a settles it for ~$0.05.

> **Raising rule:** raise the caps only on a recorded week where the factory's measured
> $ per *merged* change beat the previous week's, with pass rate not down. Raise once, by at
> most 2x, then re-measure a full week before the next raise. A cap is never raised to make a
> run finish.

---

## 7. Privacy — what may go where

`dots` is a public repo. Company code (the company: `a company repo`, `a company repo`,
`a company repo`, `a company repo`) is not.

| class | allowed destination | rule |
|---|---|---|
| `dots` / public-repo code, the 14 bench tasks | any endpoint, including `:free` and non-ZDR | this is the whole test programme; nothing here is secret |
| company code, company config | **paid endpoints only**, with `provider.zdr:true` **and** `data_collection:"deny"` on every request `[S]` | never `:free`, never a provider absent from `GET /api/v1/endpoints/zdr` `[M]` |
| secrets, keys, customer data, ERP content | **no OpenRouter endpoint** | unchanged from existing practice |

Facts that set these rules:

- OpenRouter itself stores no prompts unless you opt in; both toggles default off `[S]`.
  Provider-side training is per provider, and the account has **separate** paid and free
  toggles `[S]`.
- The public endpoints API exposes **no** training/retention field `[M]` — only the ZDR list.
  So a `:free` endpoint must be treated as logged until the account's privacy page says
  otherwise `[U]`.
- One measured counter-example: `recursive/flint-v1.1:free` publishes `training=false`,
  `trainingOpenRouter=false`, **`retainsPrompts=true`** `[M]`. Retention without training is
  still retention — public code only.
- ZDR thins the pool hard: 2 of 6 endpoints for `kimi-k2.7-code`, 1 of 1 for
  `qwen3-coder-next`, 2 of 4 for `deepseek-v3.2`, and the *cheapest* DeepSeek host (Baidu) is
  **not** ZDR `[M]`. Pricing the company-code lane at the cheapest endpoint is wrong.
- `:free` in a `models` fallback array falls back to a **paid** model and is billed `[S]` —
  the shaper denies it (§5 step 2).

---

## 8. What 14 tasks cannot prove

Stated once, plainly, so no later document overstates it.

| limit | number |
|---|---|
| One task's worth of pass rate at n=14 | **7.14 pt** — the 5-pt margin is not representable `[M]` |
| Minimum suite size to represent 5 pt | **20 tasks**; 40 to survive one flake `[M]` |
| Clean runs for a ≤5% CP upper bound, zero failures | **59**; 70 gives 4.2%, and **one** failure in 70 gives 6.6% `[M]` |
| McNemar on 14 pairs | needs a ~43-pt gap to signify — a catastrophe detector `[M]` |
| Multi-file tasks in the suite | **0 of 14** — the factory's real work is not single-file. Biggest gap `[M]` |
| Tasks ever run | **2 of 14** `[M]` |
| Runs with token counts | **1 of 49**, and it is a lower bound `[M]` |

So the deliverable of Stage 2 is **"failure rate ≤5% against the reference-patch ceiling on
the shapes the suite covers"** — not "within 5% of Sonnet". Per candidate, report
pass/attempts per task shape, the Clopper-Pearson interval and the repeat pattern
(`5/5`, `3/5`, `0/5`). A model that is 5/5 on 12 tasks and 0/5 on 2 has two holes, and the
holes are the decision.

Evidence hygiene carried forward from the `## Check` passes — these corrections are binding:

- `qwen3-coder-next` on Terminal-Bench 2.0 in the Claude Code scaffold is **25.8**, not 30.9;
  the gap to Sonnet is larger than the first draft claimed.
- Particle-1's per-task dollar figures are computed at **vendor list prices**, not OpenRouter
  prices, and average all attempts at a fixed 95% cache hit — re-measure, do not cite.
- DeepSeek V3.2 tool-call error spread is **0.07%–23.20%** by host (rolling 7-day), not
  0.05%–13.64%.
- Flint's "trails Qwen3.8 27B" comparison does not exist in any source — dropped.
- Moonshot's "SWE-bench Verified 80.2" for K2.6 is not in the cited blog — dropped.
- Nemotron's per-harness range, NVFP4 score and Arena date are `[U]`, not `[V]`.
- GLM-5.3 and MiniMax-M3 are marked **deprecated** by Artificial Analysis `[V]`; their
  numbers are stale for model selection.
- `platform-agents.md`'s own `## Check` verified several claims against *the file's own
  sections* rather than the sources. Treat its claims 5, 6 and 9 (prompt-token sizes, harness
  spread, Auto-Exacto deltas) as `[V]`-cited-but-unread, and do not let them carry a decision.

---

## 9. Open decisions — recommended answer first

| # | Decision | Recommendation | Why |
|---|---|---|---|
| 1 | Is the **reference patch** an acceptable baseline instead of Sonnet? | **Yes**, with the $0.50 Stage-1b calibration as the sanity check | the subscription route is blocked (`claude --bare` takes only `ANTHROPIC_API_KEY`, empty net ns `[M]`), and a Claude-Code-shaped Sonnet suite costs $10.50 — twice the budget |
| 2 | Primary agent for the factory's cheap lane? | **pi** | native OpenRouter provider, 4 built-in tools, small per-step prompt `[S]`; Claude Code adds ~16.6k tokens/step `[V]` and is officially unsupported off Anthropic `[S]` |
| 3 | Spend $0.05–0.10 on Stage 1a platform probes before any bench run? | **Yes** | it buys the real key-limit status code, `max_price` units and `/generation` lag — all currently `[U]` and all load-bearing for the guard |
| 4 | Enforce the weekly $15 by Guardrail or by script? | **Both**: try the Guardrail, ship the `usage_weekly` check regardless | personal-account Guardrails access is `[U]`; the script is $0 and cannot be forgotten |
| 5 | Grow the suite to 20+ tasks **before** or **after** Stage 2? | **After**, but before any "within 5%" sentence is written anywhere | Stage 2 on 14 tasks is still a useful kill filter; it just cannot carry the headline claim |
| 6 | Run mandatory-reasoning models (`glm-5.3-flash`, `gpt-oss-120b`, `kimi-k2.7-code`) at all? | **Yes, but cap** `reasoning.max_tokens` 2k and record reasoning tokens per run | reasoning bills as output `[S]`; uncapped, `kimi-k2.7-code` projects to $0.092/task vs `glm-5.3-flash` at $0.0024 |
| 7 | Any company code in this programme? | **No.** Bench on `dots` tasks only | §7; the free-endpoint retention picture is `[U]`, and one free endpoint already admits `retainsPrompts=true` `[M]` |
| 8 | Include `anthropic/claude-haiku-5.5` ($0.0009/task projected) as a Stage-1c arm? | **Yes** | if Haiku clears the gates, the cheap-model programme may be unnecessary complexity — that is a result worth $0.05 |

---

## Critic

Completeness pass, 2026-12-08. Ordered by risk to the $5 cap and to the headline claim.

### A. Spend can exceed $5 (fix before Stage 1)

| # | hole | fix |
|---|---|---|
| A1 | The only hard $5 stop is the local ledger. The key has **no OpenRouter-side limit**; the account holds ~$34. Any bug, crash, second process or stray `curl` can spend all of it | mint a dedicated bench key with `limit=5` (no reset) before any run; ledger is second layer, not first. Plan §6 only does this for ops, not for testing |
| A2 | Ledger is check-then-append. A crash or kill between request and append leaves spend unrecorded | write-ahead reservation (append `reserved` before send, reconcile to `actual` after); reconcile against `GET /api/v1/key` `usage` at stage start and end |
| A3 | Client abort, timeout or mid-stream drop still bills; no `usage` chunk arrives, so `cost_source:"incomplete"` runs are priced $0 locally | on incomplete, charge the declared ceiling to the ledger until `/generation` reconciles |
| A4 | pi or Claude Code may retry internally; each retry bills. Plan only says the *bridge* does not retry | count requests per run in the ledger; cap requests per run (e.g. 40) and tokens per request via `max_tokens` |
| A5 | Stage 2 survivor could be a reasoning model: `kimi-k2.7-code` at the plan's own $0.092/task x 70 runs = **$6.44**, over the $2.50 ceiling. Sonnet 1b at $0.31/task x 15 = **$4.65** vs $0.50 ceiling | projection per stage must use measured tokens; refuse to enter a stage whose projected cost > ceiling. State this explicitly in §4 |
| A6 | Auto-top-up, BYOK, `:online`/web plugins, `:nitro`/`:floor` variants, cache-write surcharges are not addressed | confirm auto-top-up off; shaper denies plugins and non-pinned suffixes; add cache-write price to table |
| A7 | Price drift: all prices are one snapshot, endpoints reprice | re-fetch `/endpoints` at each stage start; abort on >10% change |

### B. Key leakage

1. Bridge reads key file at 0600, but the sandbox likely runs as the **same uid**. Nothing in the plan proves the sandbox filesystem cannot see the key file (bind-mount allowlist). Add a test that the agent cannot `open()` the path.
2. Bridge runs on host; the agent can reach it. A response header or upstream error body echoing `Authorization` or request ids lands in `bridge.jsonl`. Add a redaction pass on upstream error bodies, not only a grep test.
3. Management key (needed for `POST /keys`) must never sit on the bench path. Plan does not say where it lives.
4. `runs.jsonl` and `runtime.log` are the long-lived sinks. Grep test covers them once; add it to CI-equivalent `tests/all.sh` so it runs on every change.
5. Key file path in env is fine; add a check that `MODEL_BENCH_OPENROUTER_KEY_FILE` is stripped from the child env, not just argv.

### C. Statistics that do not hold

1. **Repeats at `temperature 0` + fixed `seed` are not independent.** 14 x 5 = 70 runs may be 14 effective samples. The 4.2% Clopper-Pearson bound in §4/§8 assumes independence. Either sample at T>0 without seed, or report n=14.
2. Providers can still be nondeterministic at T=0; the plan never measures run-to-run variance first. Add a $0 variance probe on one free model.
3. Stage 1c (15 runs, must be 15/15) kills a good model on one flake. Define a flake policy (one rerun, flake recorded) or the filter is biased toward lucky models.
4. Sonnet baseline: 1b is 15 runs with threshold 14/15; comparison to candidates is then pass-rate vs ceiling, not vs Sonnet. The user's stated bar (within 5% of Sonnet) is unmet by design. Already conceded in §8; the TL;DR should say so in the first line.
5. 12 of 14 tasks never run, 0 multi-file, hand-written and public in `dots` (possible training contamination).

### D. Gates not numeric or inconsistent

| gate | problem |
|---|---|
| "blind Opus-5 diff review >= acceptable" | subjective; define rubric score and threshold. Also costs Claude spend that is not in the budget |
| "median turns <= 1.5x baseline" | baseline not defined (which model, how many runs) |
| 1c "<= 1/20 of 1b" vs kill rule 4 "> 1/5 drop" | two thresholds for one quantity; pick one |
| Stage 0 "11/14" (78.6%) | vs 5% claim; fine as a filter, but say it cannot be reused as evidence |
| Stage 1a "any one cheap id" | name it, and fix the max request count |
| budget unlock | no numeric rule for what extra $ is requested |
| "less Claude is better" | **no metric at all**: need Claude tokens/$ per merged change, escalation rate, review overhead of cheap output |

### E. Candidate families not researched

1. **Qwen4** and **MiniMax M4**: plan excludes Qwen3.x and M3 as "deprecated in favour of" them (AA `[V]`), but never checks whether they exist in the catalog or their price. Largest gap.
2. Devstral absent (checked). No check of Mistral Large/Medium, Cohere Command A, Llama-class, Seed/ByteDance, StepFun, Hermes, or Inception Mercury coder variants.
3. No small OpenAI/Google coding-tuned options (e.g. `*-codex-mini`) or Haiku-class peers beyond `claude-haiku-5.5`.
4. No `:free` re-check cadence: free list churns weekly; Stage 0 queue of ~3/day takes 3 days and the list may change mid-queue.
5. No fixed-price alternatives (subscription coding plans from Z.ai/Moonshot/MiniMax) which may beat per-token cost; out of OpenRouter scope but relevant to the goal.

### F. Load-bearing claims weak or unsourced

1. PLAN.md carries **almost no URLs**; the hard rule was a source URL per claim. Citations live in the satellite files, not here.
2. Sonnet 5.5 at $2/$10 is the denominator for every ratio; cite the pricing page and date.
3. "pi is 10-20x cheaper than Claude Code" is tagged `[U]` yet drives decision 2.
4. The 30k reasoning-output assumption is `[U]`; $0.092/task for Kimi swings 10x on it.
5. The one measured profile (2,679 in / 1,305 out) is from a llama-server run, and is a single request-shaped number for a multi-turn agent. Cumulative input over ~12 turns is plausibly 10x+ larger. Every `$/task` column inherits this. Make measuring it from a free model (Stage 0) a hard prerequisite to publishing any ranking.
6. Platform-agents claims 5, 6, 9 are already flagged "cited-but-unread" yet remain in the ranking rationale.
7. AA "deprecated" labels and Arena numbers: dates not given in PLAN.

### G. Privacy

1. Company-code lane is **policy only**; nothing in the bridge or dispatcher classifies a task as company code or forces `zdr:true` + `data_collection:"deny"`. Needs a bridge-enforced profile per cell, default deny.
2. Account-level privacy toggles (paid and free training/logging) are never verified `[U]`. Read them in the UI before Stage 1 and record the state.
3. ZDR is request-level; plan does not test that a non-ZDR provider returns a hard error rather than a silent fallback.
4. Prompts in a task fixture can embed host paths, usernames or hostnames; scrub fixtures before sending to `:free`.
5. Retained prompts on free endpoints (Flint) means Stage 0 outputs and prompts live with third parties permanently; fine for public tasks only, so lock fixtures read-only and lint them against the `dots` public-repo rule.

### H. Operational gaps

1. No latency or wall-clock gate; a cheap model at 10 tok/s can make a factory run unusable.
2. No uptime gate for the ops phase (several excluded models had <80% uptime; included ones have one provider).
3. No model-expiry watcher: `exp` fields caught three ids today; add a daily check.
4. Weekly $15 relies on `usage_weekly` read at dispatch time; two parallel dispatchers race. Needs the same flock'd ledger as testing.
5. Day/week windows are UTC; user's "day = session" rule (memory) differs. Decide which one the cap follows.

### Top 5 to fix first

1. A1: dedicated $5-limit key.
2. C1: temperature/seed independence.
3. F5: measured multi-turn token profile.
4. E1: check Qwen4 and MiniMax M4.
5. D "less Claude" metric.
