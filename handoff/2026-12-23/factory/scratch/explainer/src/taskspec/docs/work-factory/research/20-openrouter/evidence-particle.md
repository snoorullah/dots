# Evidence: Particle (particle-ai/particle-1, :free)
Date of research: 2026-12-08. $0 spend, public sources only.
Tags: [M] measured now, [V] vendor/benchmark-published, [S] docs/model card, [U] unverified/inferred.
LB = load_bearing for ranking.

## 0. Verdict (evidence only)
- No independent coding-agent benchmark exists for Particle-1. [U]
- No SWE-bench, Aider polyglot, LiveCodeBench, BFCL, tau-bench for Particle-1 itself.
- All coding numbers are Particle's own, vs its own base model. [V]
- Only independent datapoint: Plotly analytics exam, tokens went UP not down.
- Cheapest candidate in catalog class, but quality vs Sonnet is unproven. Must be benched in model-bench.
- Verdict: TEST CANDIDATE, not a ranked pick. Free tier first.

## 1. Catalog facts [M] (OR API, fetched 2026-12-08)
| Field | particle-1 | particle-1:free | LB |
|---|---|---|---|
| prompt $/tok | 0.00000007 ($0.07/M) | 0 | yes |
| completion $/tok | 0.0000005 ($0.50/M) | 0 | yes |
| cache read $/tok | 0.00000003 ($0.03/M) | none | yes |
| context | 1,048,576 | 1,048,576 | |
| max completion | 943,718 | 943,718 | |
| modality | text+image->text | same | |
| tools / tool_choice | yes (auto, required, function, none) | yes | yes |
| structured_outputs | yes | yes | |
| reasoning | optional, default ON, default effort high | same | yes |
| efforts | max,xhigh,high,medium,low,minimal,none | same | |
| open weights | false | false | |
| created | 1793207893 (2026-10-28) | same | |
Source: https://openrouter.ai/api/v1/models/particle-ai/particle-1-20261027/endpoints and local snapshot or-models.json.
- Both ids share canonical slug `particle-ai/particle-1-20261027`. [M]
- Endpoint list: ONE provider, `Particle AI` tag `particle-ai/us`. [M]
- quantization field = `unknown`. [M]
- uptime 1d/30m/5m = 100 at fetch. throughput/latency null (no traffic data). [M]
- implicit caching supported. [M]

## 2. Vendor claims [V] (Particle launch post, 2026-10-28)
Source: https://particle.ai/blog/introducing-particle-1 (via WebFetch summary, mapping partly ambiguous)
Base: DeepSeek V4.1 Flash, rank-64 LoRA, GSPO RL. 16 rollouts/task. [V]
| Claim | Value | LB |
|---|---|---|
| Output tokens vs base | 28.4%-52.2% fewer (4 suites) | yes |
| Avg tokens | ~45% fewer | yes |
| Cost/task vs base | 34.4%-51.6% lower | yes |
| Reasoning share of savings | ~90% (TB, ReactBench, ADE) | |
| Pass rate vs base | "within confidence intervals" | yes |
| Cost/task (95% cache hit) | P-1 $0.2211, DS V4.1 Flash $0.3368, GLM 5.3 Flash $0.6523 | yes |
| Pass numbers seen | 72.57 / 71.15 / 66.82 (DeepSWE 1.1, TB 2.1, ReactBench) | yes |
Sources: https://digg.com/ai/3gpt6jeo , https://www.nocode.mba/ai-release-tracker/releases/particle-1
- [U] Mapping of 72.57 vs 71.15 is inconsistent between two summaries.
  - Search summary: TB 2.1 = Particle 72.57, base 71.15.
  - Blog fetch: DeepSWE 72.57, TB 71.15.
  - Verify raw blog before citing either.
- Out-of-domain: GPQA-D 90.40 (base 90.91), tau Airlines 86.00 (base 88.00), MMLU 86.08 (base 85.98), BabyVision 89.18 (base 89.60). [V]
  - tau Airlines is the only tool-calling-like number: -2.0 pt vs base. LB for tool-use risk.
- Particle itself: scores are its own evals, no scaffold named in what I could read. [U]
- SWE-bench: none published for either model per search summary. [U]
  https://thenextweb.com/news/deepseek-v4-1-flash-launch-v4-pro-retired-price-cut

## 3. Independent evidence
| Source | Date | Finding | Tag | LB |
|---|---|---|---|---|
| Plotly DataAnalyticsBench (via myclaw.ai) | 2026-10-31 | P-1 40/43 (93%) vs base 36/43; run cost $0.35 | [V] 3rd party, single run | yes |
| same | same | "shorter-token story did not show": MORE output tokens and calls than base | [V] | yes |
| same | same | single-run scores can move ~3 pts | [V] | |
| aimadetools guide | 2026-10-29 | "have not independently reproduced its benchmarks" | [V] | |
Sources: https://myclaw.ai/blog/particle-1-reviews , https://www.aimadetools.com/blog/particle-1/ , https://digg.com/ai/jd2jz8qf
- Plotly exam is data analytics, NOT coding agent. Token result contradicts vendor claim in that domain. [U for coding]
- No Terminal-Bench leaderboard entry, Aider polyglot, LiveCodeBench, BFCL entry found for Particle-1. [U]
- llm-stats lists only 3 evals for P-1 (GPQA 90.4, BabyVision 89.2, MMLU 86.1), LLM Stats score 31.4 vs base 48.1. Self-reported status unclear. [V]
  https://llm-stats.com/models/compare/deepseek-v4.1-flash-vs-particle-1
  - Same page shows base TB 2.1 = 90.6%. Conflicts with 71.15 in Particle's post. [U] different harness/version likely.
- No independent reports of P-1 in Claude Code / pi / aider found. [U]

## 4. Base model proxy (DeepSeek V4.1 Flash, released 2026-09-10)
- SWE-bench Verified 73.70 standard w/ tools; 79.00 at extra-high thinking w/ tools. [V, base model, scaffold unnamed]
- LiveCodeBench 91.60. [V]
- None independently verified. Aider, BFCL not found.
Sources: https://benchmarklist.com/models/deepseek-deepseek-v4.1-flash/ , https://deepseek.com/en/news/deepseek-v4-1-flash/
- Inference [U]: P-1 SWE-bench likely near base (LoRA, "within CI") but unmeasured.

## 5. Verbosity / reasoning overhead
- Reasoning ON by default, effort high. [M] Token spend risk: set `reasoning.effort` low/none in bench.
- Vendor: savings are ~90% reasoning tokens. [V]
- Plotly: tokens higher than base. [V]
- Per-solved-task token counts from anyone independent: none found. [U]
- Needed: measure tokens/passing task in model-bench (runs.jsonl has tokens in/out).

## 6. Provider / quantization on OpenRouter
- Single provider (Particle AI, US). No provider quality spread possible. [M]
- quantization `unknown`. [M]
- Not in EU in-region routing. [S] https://openrouter.ai/particle-ai/particle-1
- Failed upstream generations (502) not billed. [S]

## 7. Pricing conflict (important for budget)
| Source | In | Cached | Out | Tag |
|---|---|---|---|---|
| OR catalog now | $0.07 | $0.03 | $0.50 | [M] |
| Particle direct, 2026-10-29 | $0.25 | $0.03 | $1.00 | [V] aimadetools |
| Particle launch bench pricing | $0.30 | $0.006 | $1.20 | [V] |
| OR listing 2026-11-02 | $0.05 | n/a | $0.50 | [V] myclaw |
- OR price rose from $0.05 to $0.07 input since 2 Nov. Price is unstable; re-fetch before budgeting. [M]+[V]
- OR route cheaper than Particle direct. Possibly promo. [U]

## 8. Free variant
- `:free` same model, same slug, price 0. [M]
- Rate limit / data-training policy for this id: not retrieved. [U]
  - Generic OR free tier claim: ~200 req/day. [V] unverified, not specific to this id.
- Free tiers often log prompts for training. Do NOT send private repo code until confirmed. [U]
  Check https://openrouter.ai/settings/privacy and the model page.

## 9. Recommended bench plan (cost-bounded)
1. Run model-bench 14 tasks on `:free` with reasoning effort medium and low. Cost $0.
2. Record tokens in/out per pass; compare to Sonnet baseline.
3. If pass within 5% of Sonnet: run paid `particle-1` same tasks. Est cost: tasks x ~$0.22 (vendor avg) = ~$3 for 14 tasks. [U] Cap at $1 first.
4. Also run base DeepSeek V4.1 Flash as control.
5. Gate: tokens/pass, $ per pass, tool-call error rate.

## 10. Gaps
- Raw Particle blog not read directly; numbers via summarizer. Re-read before decisions.
- Terminal-Bench leaderboard (tbench.ai), Aider leaderboard, BFCL, Artificial Analysis: no Particle-1 entry found / pages 404.

## Check (adversarial, 2026-12-08)
| # | Claim | Verdict | Note |
|---|---|---|---|
| 1 | OR price 0.07/0.50/0.03, :free $0 | holds [M] | endpoints API + snapshot: prompt 7e-8, completion 5e-7, cache 3e-8; :free 0/0 |
| 2 | Single US provider, quant unknown, uptime 100%, no throughput | holds [M] | tag particle-ai/us, quantization "unknown", uptime 100, throughput/latency null. Single-provider = one endpoint listed |
| 3 | Reasoning default on, effort high, tools+tool_choice | holds [M] | reasoning.default_enabled true, default_effort high; tools, tool_choice none/auto/required/function |
| 4 | 28.4-52.2% fewer out tokens, 34.4-51.6% lower cost, within CI | holds [V] | blog text exact. Caveat: four suites (Terminal-Bench 2.1, ReactBench, ADE, DeepSWE 1.1); "within CI" is not "equal" |
| 5 | Per-task $0.2211 / $0.3368 / $0.6523, 95% cache | corrected | numbers on blog; unlabeled which benchmark tab. Costs priced at vendor list $0.30/$0.006/$1.20 (GLM $0.15/$0.03/$0.50), NOT OR price; averages all attempts incl. failures at fixed 95% hit. Mean out tokens 59,580 vs 83,246 vs 98,155 |
| 6 | TB2.1/DeepSWE mapping inconsistent | holds [U] | blog card shows 72.57/71.15/66.82 (Particle/base/GLM) with no visible benchmark label in fetched HTML; do not cite as TB2.1 or DeepSWE |
| 7 | Tau Airlines 86.00 vs 88.00, only tool-use-like | holds, minor | numbers exact. BabyVision "with tools" 89.18 vs 89.60 is also tool-flavored, not coding. Neither is a coding tool-use test; -2 pts is outside the 5% budget? 2.3% rel, inside |
| 8 | Plotly 40/43 vs 36/43 at $0.35, more tokens/calls, single run | holds [V] | myclaw: Oct 31 2026, $0.35 at OR prices then; Plotly notes more output tokens and calls than base; "single-run" is generic Plotly caveat (~3 pt noise), secondhand via myclaw not Plotly |

Other: myclaw says OR card (Nov 2) max output 131,072; now 943,718 [M]. Raw Plotly post not opened.
