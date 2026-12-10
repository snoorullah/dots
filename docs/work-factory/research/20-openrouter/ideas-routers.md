# OpenRouter routers and meta-models: ideas for the factory

Date: 2026-12-08. Spend: $0, no key used. Public pages, public `/api/v1/models`, public GitHub only.

Tags: **[M]** measured now, **[V]** published number, **[S]** stated in docs/card, **[U]** inferred.

---

## 0. TL;DR

1. **Routers lose to the best fixed cheap model on $/pass.** [V] OpenRouter's own router benchmark.
   - Deep SWE: `openrouter/auto-code` 74.3% at $1.98/task.
   - `openai/gpt-6.1-terra` fixed: 72.8% at $0.31/task.
   - Sonnet 5.5 (high): 66.4% at $1.86/task.
2. **A router only pays when no cheap fixed model reaches Sonnet quality.** Our bench finds the fixed model first.
3. **Best fit is Switchyard (Apache-2.0, self-hostable, pi guide, local llama.cpp tier).** Not a hosted router slug.
4. **A "decider" is a classifier, not a router.** It returns probabilities. Free or ~$0.00004 per call.
5. **Decider as factory router: buy the classifier, build the policy.** Prove it offline first, $0.

> Do not adopt any router blind. Run the cheap offline decider test (idea 3) and the Switchyard arm (idea 1) first.

---

## 1. Catalog: what each one decides

All prices [M] from public `GET /api/v1/models` on 2026-12-08, unless noted. Router price shows `-1` (variable).

| Slug | What it decides | Fee + underlying | Says who served? | Determinism | Beats fixed cheap model for coding agents? |
|---|---|---|---|---|---|
| `openrouter/auto` | Model + reasoning effort per turn, via a decision model rating 11 aspects [S] | No fee, pay chosen model [S] | `model` field [S]; `X-OpenRouter-Metadata: enabled` adds pipeline, reason [S] | No. Live prices, cache, benchmarks, session fingerprint [S] | No on Deep SWE: 69.0% at $0.57 vs Terra 72.8% at $0.31 [V] |
| `openrouter/auto-code` | Same engine, coding policy, higher cost tier, punishes failures [S] | No fee [S] | `model` field + metadata [S] | No (same inputs) | Mixed. Deep SWE 74.3% at $1.98. Terminal Bench 4.0: 50.0% at $4.96 vs Terra 40.8% at $0.40 [V] |
| `openrouter/auto-beta` | Experimental channel of Auto [S] | No fee | Same | No, and changes without notice [S] | Not benchmarked. Skip |
| `openrouter/pareto-code` | Picks a tier (3) by `min_coding_score`, cheapest model in tier [S] | No fee [S] | `model` field [S] | **Yes per shortlist.** Cheapest in tier, but shortlist changes with AA scores [S] | Not in the router benchmark. Useful as a canary, idea 6 |
| `openrouter/fusion` | Panel (up to 8 models) answers, analyst compares, outer model writes [S] | N panel + 1 analyst + outer, about 4-5x one call [S]. Default panel is Opus, GPT-Sol, Gemini Pro [S] | Outer `model` only. Panel not in `model`. `router` field on generation lookup [S] | No. Analyst temp 0, panel default [S] | No. Built for research. Not coding loops |
| `openrouter/free` | Random pick among free models that fit the request [S] | $0 [M]. 20 req/min, 50/day (under $10 bought), 1000/day (at least $10) [S] | `model` field [S] | **No. Random by design [S]** | Not a bench arm. Cannot reproduce |
| `nvidia/switchyard` | Efficient vs capable among up to 3 models you name; tiers set by price [S] | No routing fee. Judge calls billed separately [S]. `auto` algorithm has no judge [S] | `model` field + metadata `switchyard-router` stage (strategy, `judge_ms`) [S] | Stage/auto: deterministic from tool results [S]. Judge: LLM, 2.5s timeout fails open to capable [S] | Yes in published NVIDIA runs when the cheap tier alone is weak (see section 2) |
| `typesafe/jev-router` | Model + effort via Jev; `cost_tier` low/medium/high; include/exclude lists [S] | No fee [S] | `model` field + metadata `candidates`, `resolved_models`, `reason` [S] | No | Not benchmarked alone. Auto Router now runs on it [V banner] |
| `sakana/fugu-max`, `fugu-ultra-v2` | Learned multi-agent orchestration [S] | $2/$6 and $5/$30 per M [M] | Not verified | No | **No. Fugu Max Deep SWE 33.9% at $3.00 [V]. Drop** |
| `openrouter/bodybuilder` | Writes API request JSON [S] | n/a | n/a | n/a | Not relevant |
| `perplexity/pplx-decider-v1.3` | **Nothing routes.** Returns typed probabilities for your questions [S] | Free variant $0. v1.2 $0.02/M in, Flash v1.2 $0.01/M [M] | `model` + dated revision in response [S] | Claimed deterministic [S]. No seed/temperature params [M] | N/A. It is a classifier |

Sources:
- Router docs: https://openrouter.ai/docs/guides/routing/routers/overview.md (2026-12-08)
- Auto: https://openrouter.ai/docs/guides/routing/routers/auto-router.md
- Auto Code: https://openrouter.ai/docs/guides/routing/routers/auto-code.md
- Pareto: https://openrouter.ai/docs/guides/routing/routers/pareto-router.md
- Fusion: https://openrouter.ai/docs/guides/routing/routers/fusion-router.md
- Free: https://openrouter.ai/docs/guides/routing/routers/free-router.md
- Switchyard: https://openrouter.ai/docs/guides/routing/routers/switchyard-router.md
- Jev: https://openrouter.ai/docs/guides/routing/routers/jev-router.md
- Metadata: https://openrouter.ai/docs/guides/routing/routers/router-metadata.md
- Free limits: https://openrouter.ai/docs/api-reference/limits (local copy `api-reference_limits.md`)
- Catalog: https://openrouter.ai/api/v1/models (2026-12-08)
- Pplx Decider page: https://openrouter.ai/perplexity/pplx-decider-v1.3 (redirects to `:free`, released 2026-11-12)

### Reproducibility for the bench

1. Every router puts the concrete model in `model`. Log it per call.
2. Send `X-OpenRouter-Metadata: enabled`. Store `openrouter_metadata` with the run record.
3. Cache replays strip metadata [S]. Disable response caching for bench runs.
4. Pin with `allowed_models` to cut variance. One model in the list is no routing.
5. Routers switch model mid-session and lose prompt cache [S]. Send a stable `session_id`.
6. Treat a router arm as non-reproducible. Judge it by the served-model log, not by the slug.

---

## 2. Evidence: does a router beat a fixed cheap model?

Source: https://openrouter.ai/benchmarks/routers, run 2026-12-03 11:30 UTC, fetched 2026-12-08. [V] Vendor-run. Scaffold unknown [U].

**Deep SWE (cost per task, cost per success):**

| Arm | Pass | $/task | $/success |
|---|---|---|---|
| Kimi K3.1 Pro (high) | 77.9% | $0.85 | $1.09 |
| Auto Code | 74.3% | $1.98 | $2.66 |
| GPT-6.1-Terra | 72.8% | $0.31 | $0.43 |
| GPT-6.1-Sol (medium, openai) | 72.6% | $0.30 | $0.41 |
| Auto (medium tier) | 69.0% | $0.57 | $0.83 |
| Claude Sonnet 5.5 (high) | 66.4% | $1.86 | $2.80 |
| Switchyard DeepSeek Flash + GPT-6-Sol | 65.5% | $0.48 | $0.74 |
| DeepSeek v4.1 Flash (high) | 62.8% | $0.37 | $0.60 |
| Muse Ember (high) | 60.7% | $0.12 | $0.20 |

**Terminal Bench 4.0:** Opus 5.5 53.1% at $22.60. Auto Code 50.0% at $4.96. Auto 45.7% at $1.33. Terra 40.8% at $0.40.

**Reading:**
- `[V]` On Deep SWE, a fixed Terra or Sol beats Auto Code on $/success by about 6x at similar pass.
- `[V]` Several fixed models beat Sonnet 5.5 (high) here at 16-46% of its cost.
- `[V]` Auto Code buys +9pp on Terminal Bench over Terra for about 12x cost.
- `[U]` Routers are for "I do not know which model". Our bench answers that question.

**NVIDIA Switchyard published runs.** Source: https://github.com/NVIDIA-NeMo/Switchyard/blob/main/docs/benchmarks.md (repo pushed 2026-12-08). [V] Vendor-run.

| Setup | Pass | Cost | Note |
|---|---|---|---|
| Astra only | 72.27% | baseline | DeepSWE v1.1, 113 tasks x3 |
| Stage (Luna first, Astra on errors) | 72.86% | 22.6% cheaper | Same pass as strong |
| Plan/Execute (Astra plans, Luna executes) | 69.32% | 82.1% cheaper | -2.95pp vs Astra |
| Luna only | 62.54% | 96.4% cheaper | |
| DeepSeek only | 67.26% | about $11 per run | Open models, same tasks |
| Composite (Luna Decisions picks start) | 74.34% | about $75 per run | |
| Kimi only | 76.40% | about $110 per run | |

- `[V]` Plan/Execute on SWE-Atlas QnA: 47.58% vs Astra 59.95%. Exploratory tasks break it.
- `[V]` NVIDIA's own note: "A cheaper model call does not guarantee a cheaper successfully completed task."
- `[U]` DeepSeek only ($11) beat Composite ($75) on $/pass. Routing helps only when cheap alone is under the bar.

---

## 3. Is a decider useful as the factory's task router?

**Short answer:** yes as the classifier, no as the whole router. Prove it offline first.

What a decider is `[S]`:
- `POST /api/alpha/decisions`. Alpha API, can change.
- You send `state` (text, JSON, image) + typed questions: `noul` (yes/no prob), `choice` (prob per option), `score` (ordered rubric).
- Returns probabilities, `confidence`, `usage.cost`. No prose.
- Source: https://openrouter.ai/docs/guides/features/decisions.md

Cost `[M]`, 2026-12-08, from `GET /api/v1/models?output_modalities=decisions`:

| Decider | Input $/M | Note |
|---|---|---|
| `perplexity/pplx-decider-v1.3:free` | 0 | 262K ctx. Free tier caps apply (50/day under $10 bought) |
| `perplexity/pplx-decider-flash-v1.3:free` | 0 | Smaller, same contract |
| `antdigital/lingdt-decision-fast-1.0:free` | 0 | 32K ctx |
| `perplexity/pplx-decider-v1.2` | 0.02 | |
| `liquid/d1.2` | 0.02 | 65K ctx |
| `typesafe/jev-1.14` | 0.042 | Most used decider by requests [V] |
| `parallel/decisions-fast` | $0.001 per request | |

- `[M]` A 4k-token task spec on Jev costs about $0.00017. On pplx v1.2 about $0.00008. Free on `:free`.
- `[V]` Pplx Decider V1.3 Artificial Analysis "Decision Index" 70.0. That grades classification, not coding-difficulty prediction. Source: model page, 2026-12-08.
- `[V]` Decider usage last week: Jev 1.13 899M requests, Jev 1.14 806M, Pplx v1.2 273M, Pplx v1.3 free 158M. Source: https://openrouter.ai/rankings/decisions (data through 2026-12-07).

Why not just build one:
- `[S]` OpenRouter Auto/Auto Code is exactly this: a decision model rates the request, a policy picks model + effort.
- `[S]` Switchyard's judge asks "can the efficient model solve this?" and returns `p_solve`.
- `[S]` Switchyard composite can use a decision model as the classifier, with a probability cutoff (README 2026-10-13 Jev, 2026-10-15 Mercury Decide).
- So the pattern is proven. The unknown is accuracy on our tasks.

What stays ours:
- The labels (bench run records: task, model, pass/fail, tokens).
- The 3-way policy: local / cheap API / Claude, and the thresholds.
- A rules baseline (task type, files touched, test count). A decider must beat it.

Risks:
- `[S]` Decider has no reasoning trace. Hard to debug a wrong route.
- `[S]` Refusal answer type exists. Must fail closed to the strong tier.
- `[U]` Alpha endpoint, free tier caps, task text leaves the machine (see risk table).

---

## 4. Ideas

Order is priority. Budget in the brief: $5 testing. Sum of all experiments is about $4. Run 3, 4, 6 first, they cost under $0.30.

### Idea 1. Switchyard Stage in pi: local Qwen first, escalate on tool errors

| Field | Value |
|---|---|
| What | NVIDIA NeMo Switchyard (Apache-2.0). Efficient tier = local Qwen on the 4090. Capable tier = cheap API or Claude. Stage reads tool results (errors, repeated failures), no judge call. |
| Step | route + implement |
| Plug in | pi provider entry in `~/.pi/agent/models.json` pointing to `switchyard-server` at `localhost:4000`. Documented, tested with pi 0.84.3 [S]. Claude target via `anthropic_messages` client [S]. llama.cpp efficient target supported (`context_discovery = "llama_cpp"`) [S]. |
| Saving | Published: Stage 72.86% vs strong-only 72.27%, 22.6% cheaper, cheap tier a paid API [V]. With a $0 local efficient tier, saving = share of turns that stay local [U]. |
| Risk | Pre-1.0. Server is "demo only, not production" [S]. Tool-call format drift on local model. Local context window is the minimum across targets [S]. Escalation mid-task loses prompt cache. |
| Experiment | 10 bench tasks, 3 arms: local-only, strong-only, Stage(local to strong). Same gates. Log `x-model-router-selected-model` per call. Kill if Stage pass is more than 5% below strong-only, or $ is not lower than the best fixed cheap model. |
| Projected $ | about $1.2 (strong-only arm is most of it) |

Sources: https://github.com/NVIDIA-NeMo/Switchyard, `docs/integrations/pi.md`, `docs/benchmarks.md` (fetched 2026-12-08).

### Idea 2. Strong plan, cheap execute (Switchyard Plan/Execute config)

| Field | Value |
|---|---|
| What | A strong model writes the plan, a cheap or local model executes it. Switchyard ships this as a Stage config. The factory already has a plan step. |
| Step | plan + implement |
| Plug in | Reuse the factory plan step. Hand the plan to the cheap executor as the first message. Or use the Switchyard config to compare. |
| Saving | Published: 69.32% vs 72.27% (-4.1% relative) at 82.1% lower cost [V]. |
| Risk | Collapses on exploratory tasks: SWE-Atlas QnA 47.6% vs 60.0% [V]. Our bench tasks must be well-specified edits to qualify. |
| Experiment | 10 bench tasks. Arm A: cheap alone. Arm B: Sonnet plan (about 5k out tokens) + cheap executor. Compare pass and total $. Kill if B is not at least 5pp better than A, or B pass is below 95% of Sonnet. |
| Projected $ | about $0.8 |

### Idea 3. Offline decider test as pre-attempt router

| Field | Value |
|---|---|
| What | Ask a decider "can a 27B local model solve this task in one attempt with test feedback?" (`noul`), plus a `choice` over local / cheap-api / claude. Score against labels we already have. |
| Step | route |
| Plug in | Bench run records give pass/fail per (task, model). No new agent runs. Call decider once per task with the task spec as `state`. |
| Saving | Upper bound = cost gap between tiers on tasks sent down correctly [U]. Needs the measured AUC to say more. |
| Risk | Small N (hand-written tasks). Alpha API. Task text sent to Perplexity. Decider may not beat a task-type rule. |
| Experiment | For each bench task: one call each to `pplx-decider-v1.3:free` and `typesafe/jev-1.14`. Compute AUC vs real local-model pass. Simulate policy cost at thresholds. Baseline: rule on prompt length + task type. **Kill if AUC under 0.70 or not better than the rule.** |
| Projected $ | $0 on free variant. Jev arm about $0.01 for 50 tasks. Needs an OpenRouter key (human step, outside this research). Free cap 50 req/day applies. |

### Idea 4. Decider as cheap review pre-filter

| Field | Value |
|---|---|
| What | `noul` over (spec + diff + test output): "does this diff satisfy the spec without unrelated changes?" Skip the Claude review when gate passes and p(ok) is high. |
| Step | review + summarize |
| Plug in | After the deterministic gate. Only for diffs the gate already passed. Fail closed to Claude on refusal or low confidence. |
| Saving | A Sonnet review of 10k-token diff about $0.06-0.08 [U, at $2/$10 per M]. Jev on same input about $0.0005 [M price]. If it skips 50% of reviews, saves about 50% of review spend [U]. |
| Risk | False accepts. No explanation. Free-tier or Perplexity sees the code. |
| Experiment | Build 40 diffs from passed runs, half with a seeded bug (the scratch mutation harness `mutate.py` shows the pattern). Measure true-positive rate at 5% false-accept. Kill if it misses more than 20% of seeded bugs at that cutoff. |
| Projected $ | about $0.05 (Jev) or $0 (free) |

### Idea 5. Auto Code locked to a cheap pool, as a discovery arm

| Field | Value |
|---|---|
| What | `openrouter/auto-code` with `allowed_models` limited to cheap families and `cost_tier: low`. Read which models it picks and at what effort. |
| Step | route (measurement, not production) |
| Plug in | One extra arm in the bench. Params: `plugins: [{id: "auto-code-router"...}]` is not documented in the pages read. Use the account default or `allowed_models` on the Auto plugin id per the Auto doc [S]. Verify the Auto Code plugin id before running [U]. |
| Saving | Not a saving. Gives candidate models + effort per turn for free. Published Auto Code costs 6x a fixed Terra, so only the low tier is worth testing [V]. |
| Risk | Pool restriction may silently not apply if the wrong plugin id is used [S warning: wrong id is ignored]. Cost per task can spike. Metadata off by default. |
| Experiment | 10 tasks. Send `X-OpenRouter-Metadata: enabled`, `provider.max_price` cap, `max_tokens` cap. Record served models, effort, $/pass vs best fixed arm. Kill if $/pass is above the best fixed cheap arm. |
| Projected $ | about $1.5 hard-capped |

### Idea 6. Pareto-code weekly canary

| Field | Value |
|---|---|
| What | A 3-task smoke run on `openrouter/pareto-code` (medium tier, `min_coding_score` 0.4) each week. If the served `model` changes, re-bench the new model. |
| Step | route (model scouting) |
| Plug in | Cron job outside the factory loop. Compare `response.model` to last week's. |
| Saving | Replaces manual model scouting. Pareto picks the cheapest model in the tier, by Artificial Analysis FrontierCode-AA 2.0 [S]. Budget $0.15 per week [U]. |
| Risk | Tier is relative to the current shortlist, not an absolute bar [S]. A model drop-in changes behaviour silently. Not a production router. |
| Experiment | One week: 3 tasks per day x 2 days, record served model + pass + $. Kill if the served model never changes (no signal) or pass is below the fixed baseline. |
| Projected $ | about $0.30 |

### Idea 7. Fusion with a cheap panel, for high-stakes plan review only

| Field | Value |
|---|---|
| What | `openrouter/fusion` with `analysis_models` set to three cheap models, `max_tool_calls: 1`. Use only to review a plan or spec before expensive work. |
| Step | plan review |
| Plug in | Optional gate on tasks tagged risky. |
| Saving | Quality, not tokens. Replaces an Opus review if the panel finds the same flaws. Default panel is Opus/GPT-Sol/Gemini Pro, about 4-5x one call [S], so a cheap panel is needed to make sense. |
| Risk | Web search/fetch is on in every panel call [S]. Server-tool fees not read [U]. Output is analysis, not a verdict. Cost scales with panel size [S]. |
| Experiment | 10 plans with seeded flaws. Compare detection: single cheap model vs cheap-panel Fusion vs single Sonnet. Kill if the panel does not beat the single cheap model by 15pp. |
| Projected $ | about $0.4 |

### Idea 8. Free models for overflow summarize (likely kill)

| Field | Value |
|---|---|
| What | Pin a named `:free` model (not `openrouter/free`) for log summaries and commit text when the GPU is busy. |
| Step | summarize |
| Plug in | Fallback after local `qwen3-coder:30b`. |
| Saving | Near zero. Local summarize is already free at about 190 tok/s (house routing rules). |
| Risk | Free tier 50 req/day under $10 bought [S]. A $10 top-up exceeds the $5 test budget. Free endpoints may train on prompts. The account has separate toggles for paid and free models [S]. Code and logs leave the machine. `openrouter/free` is random and cannot be benchmarked. |
| Experiment | Only if local is down for a day. 20 summaries on `google/gemma-4-31b-it:free`, score against local output with a rubric. |
| Projected $ | $0 |

---

## 5. Summary table

| # | Idea | Step | Evidence | Saving basis | Test $ |
|---|---|---|---|---|---|
| 1 | Switchyard Stage, local first | route + implement | [V] | 22.6% at equal pass (API tier) | 1.2 |
| 2 | Strong plan, cheap execute | plan + implement | [V] | 82% at -4% relative | 0.8 |
| 3 | Decider pre-attempt router, offline | route | [S], [M] | Unknown until AUC | 0 |
| 4 | Decider review pre-filter | review | [M] price | About 50% of review spend | 0.05 |
| 5 | Auto Code on cheap pool | route (discovery) | [V] | None direct | 1.5 |
| 6 | Pareto-code canary | route (scouting) | [S] | Saves manual scouting | 0.3 |
| 7 | Fusion cheap panel | plan review | [S] | Quality, not tokens | 0.4 |
| 8 | Free overflow | summarize | [S] | About 0 | 0 |

---

## 6. Dropped or flagged

| Item | Why |
|---|---|
| Multiple accounts to stack free caps | Breaks ToS. Dropped. |
| Rotating `:free` models to dodge the daily cap | The cap is per account, not per model [S]. Borderline. Dropped. |
| `openrouter/free` as a bench arm | Random pick. Not reproducible. |
| Sakana Fugu | Deep SWE 33.9% at $3.00 per task [V]. Worse and dearer. |
| `openrouter/auto-beta` | Changes without notice [S]. |
| Running any decider on private repo text | Task text goes to a third party. Check provider data policy first. See below. |

---

## 7. Risks across all ideas

1. **Vendor benchmarks.** [V] numbers are run by OpenRouter and NVIDIA. Models and scaffolds differ from ours. Treat as direction only.
2. **Data policy.** OpenRouter does not store prompts by default [S]. Providers may train unless the account blocks it, with separate settings for paid and free [S]. Set ZDR-only before any private code goes through.
3. **Judge fail-open.** Switchyard's judge times out at 2.5s and sends the request to the capable tier [S]. Bench cost can silently rise.
4. **Credits.** Judge-backed algorithms return `402` on an account with no credits [S].
5. **Alpha API.** Decisions API is `/api/alpha/`. Shape can change [S].
6. **Cache loss.** Mid-session model switches rebuild the prompt cache [S].

---

## 8. What I did not verify

- No live router call was made (no key, $0 rule). Every router behaviour is from docs [S] or the published benchmark [V].
- The plugin id for Auto Code settings. The Auto page says `auto-router` and `auto-beta-router`. Auto Code is documented to share the engine. Confirm before idea 5.
- Whether the local llama.cpp or Ollama target works with Qwen 27B tool calls in Switchyard. Stated in schema docs, not tested.
- Server-tool fees for Fusion web search.
- The scaffold behind the OpenRouter router benchmark.

---

## Check

Adversarial pass, 2026-12-08. Sources re-fetched. $0, no key.

| # | Idea | Verdict | Why |
|---|---|---|---|
| 1 | Switchyard Stage in pi, local Qwen | **Keep, caveat** | Numbers match [V]: Stage 72.86% vs 72.27%, 22.6% savings. pi guide exists. Local target untested (only base_url/format documented). |
| 2 | Strong plan, cheap execute | **Keep, caveat** | 69.32% vs 72.27% (-4.1%), 82.1% savings match [V]. Same page: SWE-Atlas-QnA Plan/Execute 47.58% vs 59.95% (-20%). Task-type dependent. |
| 3 | Offline decider as task router | **Keep** | `pplx-decider-v1.3` exists only as `:free` ($0); paid is v1.2 ($0.02/M). Jev 1.14 = $0.042/M [M]. Returns probabilities and `usage.cost` (observable). Endpoint is `/api/alpha/decisions` and needs a key. |
| 4 | Decider as review pre-filter | **REFUTED** | Tagged [M] but saving is [U]. Sonnet 5.5 = $2/$10 per M [M]. 10k in is $0.02, so $0.06-0.08 needs about 4-6k output tokens. Nothing shows a decider predicts review findings. |
| 5 | Auto Code low tier | **Keep** | `cost_tier: low` exists [S]. Tier reported in router metadata. Published 6x cost vs Terra confirmed ($1.98 vs $0.31). Low tier not benchmarked. |
| 6 | Pareto-code canary | **Keep** | Cheapest in tier, `model` field reports pick [S]. Tiers are relative, so a tier shift looks like drift. Cost is [U]. |
| 7 | Fusion cheap panel for plan review | **Keep, weak** | Default panel Opus/GPT-Sol/Gemini Pro confirmed [S]. "4-5x" is arithmetic, not stated. Docs target research, not plan review. |
| 8 | Free-model overflow for summarize | **Kill** | Claim "near zero" holds. Pinned `:free` only. Limits are per account, so no rotation. |

Notes:

1. **Idea 1 caveat.** OpenRouter's open-model Stage run was 1 run: 72.57% at about $88.
   - DeepSeek only: 67.26% at about $11.
   - Kimi only: 76.40% at about $110.
   - Stage saved little there. A local $0 tier is the untested part.
2. **Hosted Switchyard judge is billed.** `stage` calls a judge when tool signals are not decisive (402 without credits). `auto` never calls it.
3. **Hosted Switchyard sends prompt parts to the judge** (`gemini-3.5-flash-lite`). Prefer self-hosted for private code.

> Refuted: idea 4. Re-propose only with a measured review-miss rate.
