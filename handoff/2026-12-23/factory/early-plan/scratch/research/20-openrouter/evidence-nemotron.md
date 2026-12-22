# Evidence: nemotron-3-ultra-550b-a55b(:free)
Date 2026-12-08. Tags: [M] measured now, [V] vendor/bench published, [S] docs/card, [U] unverified.
LB = load_bearing for ranking.

## 0. Verdict (evidence only)
- Mid-pack agentic coder. Below GLM-5.1 / Kimi K2.6 / MiniMax-2.7 on SWE-bench + Terminal-Bench. [V]
- Independent, current (Dec 2026) evidence is weak: AA index v5.0.2 = 12 (#32/37); Arena agent-code #76/78. [V]
- Concise (low tokens), but free tier is slow (29 tok/s), single provider, logged. [M]
- No Claude Sonnet baseline in any source here. Must be tested with model-bench before any claim of "within 5%".

## 1. Identity and price [M]
| Item | Value | Source |
|---|---|---|
| id | `nvidia/nemotron-3-ultra-550b-a55b:free` | catalog snapshot 2026-12-08 |
| params | 550B total / 55B active, hybrid Mamba-Transformer MoE | catalog desc; HF card |
| released | 2026-06-04 | https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 [S] |
| free price | $0 / $0 | catalog [M] |
| free ctx / max out | 1,000,000 / 65,536 | catalog [M] |
| free params | tools, tool_choice, reasoning, reasoning_effort, seed, temp, top_p. NO response_format, NO structured_outputs | catalog [M] |
| default sampling | temp 1, top_p 0.95 | catalog [M]; HF card [S] |

## 2. Paid providers (for fallback when free is limited) [M]
Source: GET https://openrouter.ai/api/v1/models/nvidia/nemotron-3-ultra-550b-a55b-20260604/endpoints
| Provider | Quant | In $/M | Out $/M | Max out | Uptime 1d |
|---|---|---|---|---|---|
| KT | unknown | 0.25 | 2.00 | 235,929 | 99.49% |
| DeepInfra flex | fp4 | 0.40 | 1.76 | 16,384 | 100% |
| DeepInfra std | fp4 | 0.50 | 2.20 | 16,384 | 100% |
| Fireworks | unknown | 0.60 | 2.40 | 235,929 | 99.55% |
| BaseTen | fp4 | 0.60 | 2.40 | 182,520 | 100% |
| DeepInfra priority | fp4 | 0.75 | 3.30 | 16,384 | 100% |
- Latency/throughput fields were null in the API response. [M]
- DeepInfra max out 16k: too small for long agent turns with reasoning. [M] LB
- KT = cheapest paid, quant unknown. [M]

## 3. Free variant specifics
| Claim | Tag | Source |
|---|---|---|
| Sole provider = NVIDIA | [V] | https://openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b:free/providers |
| ~29 tok/s p50, 1.69 s latency | [V] | same page (live, date of fetch 2026-12-08) LB |
| Availability 3d: 98.65% (another snapshot 92.74%) | [V] | same page / search snippet |
| Rate-limited (limits not stated on page) | [V] | same page |
| Session data logged for service improvement; no confidential data | [V] | same page. LB: no private repo code on free tier |
| Free-tier quantization not stated | [U] | same page |

## 4. Coding / agentic benchmarks
| Benchmark | Score | Scaffold | Tag | Source (date) |
|---|---|---|---|---|
| SWE-bench Verified | 70.7 (BF16 card) | not stated on card | [V] LB | HF card 2026-06-04 |
| SWE-bench Verified | 71.9 BF16 / 69.7 NVFP4 | not stated | [V] | search summary of NVIDIA pages (conflicts w/ 70.7) |
| SWE-bench Verified | 65 to 70.4 | Pi, OpenHands, Hermes, OpenCode, Mini SWE Agent | [V] LB | https://developer.nvidia.com/blog/nvidia-nemotron-3-ultra-powers-faster-more-efficient-reasoning-for-long-running-agents/ 2026-06-04 |
| SWE-bench Verified | 71.7 post-MOPD1, 72.5 SWE teacher | training-stage numbers | [V] | https://huggingface.co/papers/2606.15007.md |
| SWE-bench Multilingual | 67.7 | n/a | [V] | HF card |
| Terminal-Bench 2.1 | 56.4 BF16 / 53.9 NVFP4 | n/a | [V] LB | HF card |
| Terminal-Bench 2.0 | 54% | NVIDIA table | [V] | NVIDIA blog |
| LiveCodeBench v6 | 89.0 | n/a | [V] | HF card |
| TauBench V3 | Airline 81.5, Retail 86.4, Telecom 92.9, Banking 22.6; avg 70.9 BF16 / 70.3 NVFP4 | n/a | [V] LB | HF card; search summary |
| BFCL | not published | | [U] | not found in card |
| Aider polyglot | not published (Aider data only used in training set) | | [U] | HF card |
- NVFP4 vs BF16 costs ~2 pts SWE, ~2.5 pts TB. [V] Paid fp4 providers likely carry this. [U] LB
- All numbers above are vendor-run, self-selected comparisons. Single SWE value varies 65 to 72 by harness: treat +-5 as noise. LB

### Vendor comparison table (HF card, 2026-06-04) [V]
| Bench | Nemotron | MiniMax-2.7 | GLM-5.1 | Qwen-3.5 |
|---|---|---|---|---|
| TB 2.1 | 56.4 | 55.5 | 59.3 | 49.9 |
| SWE-V | 70.7 | 75.3 | 76.2 | 73.6 |
| LCB v6 | 89.0 | 77.2 | 85.7 | 79.3 |
NVIDIA blog TB 2.0: Nemotron 54, GLM-5.1 64, Kimi K2.6 67, Qwen-3.5 53. [V]
- Claude Sonnet is absent from every table. Gap to Sonnet baseline: [U].

## 5. Independent evidence
| Source | Finding | Tag | Date |
|---|---|---|---|
| Artificial Analysis, Intelligence Index v5.0.2 (new, harder; incl. Terminal-Bench 4.1, FrontierCode-AA 2.0) | score 12, rank #32 of 37 open-weight; median 24; Terminal-Bench 4.1 = 0.5% | [V] LB | https://artificialanalysis.ai/models/releases/nemotron-3-ultra-550b-a55b (fetched 2026-12-08) |
| AA launch article, older index version | 47.7 (NVFP4) / 48.2 (BF16); Kimi K2.6 53.9; Terminal-Bench v2.1 "Pareto frontier" at 10/20/50/100 turn budgets | [V] | https://artificialanalysis.ai/articles/nvidia-nemotron-3-ultra-released 2026-06-04 |
| Arena agent-code leaderboard | 865 +-53, rank #76/78, 1,403 votes; "Bash Reliability" #77, task completion #73 | [V] LB | https://arena.ai/leaderboard/agent/code/models/nemotron-3-ultra-9xyg 2026-12-04 |
| CodeRabbit review benchmark (105 problems, gpt-5.1 judge) | pass 58/105 (56%) vs baseline 60/105 (57%); precision 33.0 vs 34.0; latency 7:06 vs 8:31; avg retries 36.5 vs 0.3 | [V] LB | https://coderabbit.ai/blog/nemotron-3-ultra-release 2026-06-04 (partner post) |
| Blog "5 production agents in 48h" | positive: multi-agent coordination, deep test generation | [U] anecdote | https://ai.plainenglish.io/i-built-5-production-grade-agents-with-nemotron-3-ultra-results-after-48-hours-4d42cf0a7433 (not fetched in full) |
| Blog vs Claude Opus 4.8 | 403 on fetch; not read | [U] | https://ai.plainenglish.io/w550b-nemotron-3-ultra-vs-claude-opus-4-8-and-qwen3-7-the-surprise-winner-5dba3596a848 |
- Index versions disagree (47.7 vs 12) because AA re-based to v5.0.2. Both are on one model; rank among peers is what matters: low-end now. LB
- Arena #76/78 is a user-vote coding-agent ranking; it contradicts the vendor SWE numbers. LB
- CodeRabbit: quality on par, but 36.5 retries per review = structured-output flakiness (66% scratchpad-only). Matches no response_format on free. LB
- OR catalog `benchmarks.artificial_analysis.intelligence_index` = 12, coding_index null, agentic_index null. [M]
- OR catalog design_arena: codecategories elo 1182 rank 101; website rank 104. [M]

## 6. Verbosity / token overhead
| Claim | Tag | Source |
|---|---|---|
| 60.9M output tokens to run AA index vs open-weight median ~106-107M | [V] LB | AA model page |
| AA cost per index task $2.50 (at ~$0.55 in / $2.30 out) | [V] | AA model page |
| "Up to 30% lower cost to completion", fewer total + per-turn tokens on SWE-bench and TB 2.0 | [V] vendor | NVIDIA blog (no baseline named) |
| AA time per task 5.0 min; 170 tok/s | [V] | AA model page |
| Tokens per solved task: nobody has published | [U] | to be measured by model-bench |
- Reasoning on by default; `reasoning_effort` supported, low-effort mode exists. [S] Use it to cut tokens; untested.
- Verbose-token risk is low vs peers; speed risk is high on free (29 tok/s vs 170 tok/s on AA's best provider). LB

## 7. Per-provider quality on OR
- Public data on per-provider quality: none found. [U]
- fp4: DeepInfra, BaseTen. unknown: KT, Fireworks. [M]
- NVIDIA's own NVFP4 card shows ~2 pt loss vs BF16. [V]
- Free endpoint = NVIDIA itself; precision unstated. [U]

## 8. Recommendation for test design (not a decision)
1. Gate on model-bench 14 tasks: free first, $0 cost. Compare pass-rate vs Sonnet run from runs.jsonl.
2. Pass bar: >= 95% of Sonnet pass-rate. Public evidence says unlikely on hard tasks (Arena #76/78).
3. Measure: tokens out per passing task, retries on tool/JSON calls, wall time at 29 tok/s.
4. Do not send private code through the free endpoint (logged). Use only public/synthetic tasks.
5. If free passes, test KT ($0.25/$2.00) as the paid fallback.

## Check
Adversarial pass 2026-12-08. Sources fetched via WebFetch (summarised by small model) and API curl.

| # | Claim | Verdict | Detail |
|---|---|---|---|
| 1 | SWE-bench V 70.7; harness range 65-70.4; 71.9 elsewhere | corrected | HF 70.7 holds [V]. NVIDIA blog fetch shows NO per-harness numbers; 65-70.4 and 71.9 unverified [U]. Peers on HF: GLM-5.1 76.2, Kimi K2.6 75.7 (Nemotron lower) |
| 2 | TB 2.1 56.4 BF16 / 53.9 NVFP4; TB 2.0 54% vs GLM 64, Kimi 67 | corrected | 56.4 holds. HF comparators are TB 2.1: GLM-5.1 59.3, Kimi K2.6 67.2. TB 2.0 "54/64/67" not shown. 53.9 NVFP4 not shown in fetch [U] |
| 3 | AA v5.0.2 = 12, #32/37, median 24, TB 0.5%; 60.9M vs ~107M; $2.50/task | corrected | Index, rank, median, 60.9M vs 107M, $2.50 hold. "Terminal-Bench 4.1 0.5%" not shown [U]. Note AA lists 4 providers: CoreWeave, DeepInfra, Fireworks, Nebius; 170 tok/s |
| 4 | Arena agent-code #76/78, 865, 1403 votes, 2026-12-04; Bash #77 | corrected | #76/78, 865 (+-53), Bash #77 hold. 1403 are "sessions" not votes. Date 2026-12-04 not shown. Page calls it Coding Index. Also 27.2K out tokens/task, $0.43 median, 10.8 min |
| 5 | CodeRabbit 56% vs 57%, retries 36.5 vs 0.3 | holds | Vendor-run blog, not independent. Also: stops before required output marker |
| 6 | Free: sole provider NVIDIA, ~29 tok/s, no response_format, logged | corrected | NVIDIA only, 29 tok/s, logged hold. "No response_format" NOT shown; page lists tool calling. Max completion 65,536. Uptime 96.17% |
| 7 | Paid endpoints KT 0.25/2.00 unknown; DeepInfra fp4 max out 16k; Fireworks/BaseTen 0.60/2.40 | holds [M] | curl now. Also: DeepInfra 3 tiers (0.40/1.76, 0.50/2.20, 0.75/3.30, all fp4, 16384 out); BaseTen fp4 ctx 202.8k; KT/Fireworks ctx 262k. CoreWeave/Nebius not in OR endpoints |
| 8 | BFCL/Aider/tokens-per-task/Sonnet comparison unpublished | unverified | Absence claim; nothing found contradicting. Keep [U] |

Net: refuted=true. Core story survives (below-peer agentic scores, verbose-light tokens, retry-heavy). Strip or re-tag [U]: harness range 65-70.4, 71.9, TB 2.0 trio, NVFP4 53.9, AA TB 0.5%, Arena date, no-response_format.
