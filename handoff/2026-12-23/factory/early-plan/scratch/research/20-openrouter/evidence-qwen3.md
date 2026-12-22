# Evidence: qwen3 family (qwen/qwen3.6-35b-a3b, qwen/qwen3.8-27b)
Date 2026-12-08. $0 spent, public endpoints + web only.
Tags: [M] measured now, [V] vendor/benchmark-published, [S] docs/model card, [U] unverified.
LB = load_bearing for a ranking decision.

## 0. TL;DR
- No independent SWE-bench Verified number found for either model. All coding numbers are Alibaba self-reported.
- 3.8-27B: strongest claims (SWE-bench Pro 61.7, TB 2.1 73.0) but vendor-only, scaffold differs per row.
- 3.6-35B-A3B: SWE-V 73.4 vendor. Cheapest ($0.117/$0.878 default).
- 3.8-27B reasoning is token-heavy (~3.3x peer median at xhigh [V]). Output price is the cost driver, not input.
- Per-provider quality: no direct data for these two. Proxy data (3.6-27B) shows big spread.
- Verdict: both worth a paid bench; do NOT rank on vendor numbers alone.

## 1. Catalog and endpoints [M]
Source: /tmp/.../scratchpad/or-models.json and GET https://openrouter.ai/api/v1/models/qwen/{slug}/endpoints (2026-12-08)

| Model | Default $/M in | $/M out | Ctx | Max out | Providers | Quant seen |
|---|---|---|---|---|---|---|
| qwen3.6-35b-a3b | 0.117 | 0.878 | 262144 | 65536 | 11 endpoints | fp4 x1, fp8 x10 |
| qwen3.8-27b | 0.06 | 1.96 | 1024000 (top provider 262144) | 235929 | 23 endpoints | fp8 x15, fp4 x3, fp16 x1, unknown x4 |

- LB: 3.6-35B-A3B endpoint range in 0.05-0.24 / out 0.45-1.80. Cheapest Darkbloom fp4 0.05/0.70; PrimeIntellect fp8 0.06/0.45.
- LB: 3.8-27B endpoint range in 0.034-0.99 / out 1.05-3.2. Cheapest-out StreamLake (unk) 0.175/1.05; Chutes fp8 0.034/1.25; Cerebras fp16 0.99/1.49 (ctx 65536 only).
- Both support tools, tool_choice, reasoning, structured_outputs in catalog [M]. 3.8-27B also reasoning_effort, strict_tool_schemas [M].
- 3.8-27B has `:batch` variant 0.16/2.00 [M].
- Uptime field 100 on nearly all; latency/throughput fields returned null unauthenticated [M].
- 3.8-27B: Modal, River, StreamLake, Alibaba, Cloudflare quantization = unknown [M]. Avoid for quality-sensitive runs.
- Pin providers with `provider.order` + `quantizations:["fp8"]` + `allow_fallbacks:false` [S] https://openrouter.ai/docs (provider routing; not re-fetched, [U] exact field names)

## 2. Vendor benchmarks
### 2.1 qwen3.6-35b-a3b (released 2026-04-16 [V])
Source: https://huggingface.co/Qwen/Qwen3.6-35B-A3B and https://www.alibabacloud.com/blog/qwen3-6-35b-a3b-thinking-open-weights-uncompromised-agentic-coding_603043 (fetched 2026-12-08)

| Bench | Score | Scaffold/notes | Tag | LB |
|---|---|---|---|---|
| SWE-bench Verified | 73.4 | Internal agent scaffold (bash + file-edit), temp 1.0, top_p 0.95, 200K ctx | [V] | yes |
| SWE-bench Multilingual | 67.2 | same | [V] | no |
| SWE-bench Pro | 49.5 | same | [V] | yes |
| Terminal-Bench 2.0 | 51.5 | Harbor/Terminus-2, 3h timeout, 32 CPU, 48GB | [V] | yes |
| LiveCodeBench v6 | 80.4 | HF card | [V] | no |
| Claw-Eval avg / pass^3 | 68.7 / 50.0 | internal-ish | [V] | no |
| MCPMark | 37.0 | via search summary, not checked on card | [U] | no |

- Same table: Qwen3.5-35B-A3B 70.0 SWE-V, TB2 40.5. Qwen3.5-27B 75.0 SWE-V, TB2 41.6.
- CAUTION: a search summary attributed 75.0 / 69.3 / 51.2 to 3.6-35B-A3B. That is the Qwen3.5-27B column. Use 73.4 / 67.2 / 49.5. [M] (table read)
- Sampling for coding [S]: temp 0.6, top_p 0.95, top_k 20, presence_penalty 0. Thinking on by default, `enable_thinking=False` to disable, "preserve thinking" supported.
- Independent: Artificial Analysis page https://artificialanalysis.ai/models/qwen3-6-35b-a3b shows Terminal-Bench Hard 34.8% and tau2 Telecom 95.3% [V]; page marks Intelligence Index N/A, so [U] on freshness (fetched via summariser).

### 2.2 qwen3.8-27b (released 2026-08-14 [V])
Source: https://huggingface.co/Qwen/Qwen3.8-27B; https://www.orcarouter.ai/blog/qwen-3-8-27b-benchmarks (secondary)

| Bench | Score | Prev (3.6-27B) | Scaffold/notes | Tag | LB |
|---|---|---|---|---|---|
| SWE-bench Pro | 61.7 | 53.5 | card; orcarouter says Claude Code harness for SWE comparisons | [V] | yes |
| Terminal-Bench 2.1 | 73.0 | 63.4 | Terminus | [V] | yes |
| LiveCodeBench v6 | 90.3 | 83.9 | | [V] | no |
| NL2Repo-Bench | 42.3 | | | [V] | no |
| DeepSWE 1.1 | 42.2 | | | [V] | no |
| QwenSWEBench | 79.0 | | internal | [V] | no |
| SWE-MM | 38.6 | | | [V] | no |
| IFBench | 79.5 | | | [V] | no |

- Card has no SWE-bench Verified, no BFCL, no tau, no Aider row [S].
- Card compares to Opus 4.6 Max: SWE-Pro 61.7 vs 53.4; TB 2.1 73.0 vs 78.2 [V] via https://rits.shanghai.nyu.edu search snippet (page itself timed out) [U].
- A search snippet claimed "SWE-bench Verified rank 15, 86.00%, Mini-SWE-agent". Could not confirm on swebench.com (leaderboard table not rendered to fetcher). Treat as [U], do not use.
- Orcarouter blog: "Alibaba-reported, unreproduced" (its own caveat) [S].

## 3. Independent evidence
| Source | Finding | Date | Tag | LB |
|---|---|---|---|---|
| Artificial Analysis, 3.8-27B | Intelligence Index 52 xhigh / 44 medium / 35 non-reasoning (v4.1.1) | 2026-08 | [V] indep | yes |
| Artificial Analysis, same model page | Page fetched today shows index 20 at xhigh, FrontierCode-AA 2.0 14.9%, TB 4.1 5.6%, model "deprecated", suggests Qwen4 35B A3B | 2026-12-08 | [V] | yes |
| Artificial Analysis Agentic Index, 3.8-27B | 50.9, slightly above Claude Opus 4.8 max per Qubrid | 2026-08 | [V] via secondary | no |
| Pydantic AI benches, 3.8-27B | tool-calling pass 56.9% (6 benches), $0.18/task; code mode 32.3%; SQL analysis 0% | undated | [V] | yes |
| LlamaIndex ExtractBench, 3.8-27B | mean 89.75 (FP8, vLLM) | 2026-08 | [V] via secondary | no |
| Code Arena WebDev | 3.8-27B rank #9, top 27B | 2026-08 | [V] via secondary | no |
| easel fizeau TB 2.1 provider study | Qwen3.6-27B only (not our models) | 2026-05-13 | [V] | no |

- AA index 52/44 vs 20 conflict: index version changed (v4.1.1 vs newer set incl. Terminal-Bench 4.1). Absolute numbers are not comparable across versions. Re-read page directly before using. [U]
- Pydantic page: no Claude baseline, no date. Cannot rank vs Sonnet from it.
- No BFCL, tau-bench, Aider polyglot found for either model. [U] absent, not zero.
- LiveCodeBench: vendor only.
- Nothing found for independent SWE-bench Verified on either model.

## 4. Real-use reports (coding agents)
| Claim | Source | Date | Tag |
|---|---|---|---|
| Long agentic sessions hit tool-call failures regardless of template/parser (3.6-35B-A3B, vLLM local) | https://allanchan339.github.io/bug-fixes/2026/04/19/Qwen36-35B-A3B-tool-calling.html (page 404 on fetch; text from search summary) | 2026-04-19 | [U] |
| 400 "Can only get item pairs from a mapping" under Claude Code on vLLM; fixed by newer vLLM + official chat template + `--tool-call-parser qwen3_coder --reasoning-parser qwen3` | https://huggingface.co/Qwen/Qwen3.6-35B-A3B/discussions/30 | 2026-04-18 | [M] read |
| OpenRouter routes tool requests only to providers supporting tools (9 of 11 for 3.6-35B-A3B at that time) | OR model page via search | 2026-04 | [U] |

- Local-serving bugs; do not necessarily transfer to hosted OR providers. Needs a tool-call smoke test per provider.
- Pi/Claude Code both listed as usable harnesses in model pages. No quantitative real-use report found.

## 5. Verbosity / token overhead
| Fact | Source | Tag | LB |
|---|---|---|---|
| 3.8-27B xhigh: 160M output tokens for AA index vs peer median 48M (~3.3x) | Qubrid summary of AA | [V] | yes |
| AA page today: xhigh 128M, medium 75M, non-reasoning 26M output tokens for index | https://artificialanalysis.ai/models/qwen3-8-27b-medium | [V] | yes |
| Cost to run AA index xhigh $3.53/task-unit (AA pricing 0.50/3.00) | same | [V] | no |
| SVG request: 22,276 reasoning tokens for 3,223 output | Simon Willison via Qubrid | [V] | no |
| One 9-task comparison: reasoning on = ~30x slower, 4.5x pricier | Tunguz via Qubrid | [V] | no |
| 3.6-27B on OpenRouter, TB 2.1: median output 5,948 tok, $0.143/run, 61.8% (55/89) | https://easel.github.io/fizeau/benchmarks/terminal-bench-2-1/providers/ | [V] proxy | no |
| Tokens per solved SWE task for either target model | not found | [U] | |

- Implication [U/inferred]: reasoning tokens bill at output price. 3.8-27B out $1.96/M, so 3x tokens at that price is about 6x the 3.6-35B-A3B nominal out price per token ($0.878). Cheap per token does not mean cheap per solved task. Must measure with model-bench tokens in/out.
- Medium effort cuts index tokens ~41% vs xhigh (75M vs 128M) [V]. Test effort levels as a cost lever.

## 6. Provider quality differences
- No published per-provider quality data for 3.6-35B-A3B or 3.8-27B. [U]
- Proxy (Qwen3.6-27B, same weights, different stacks), easel fizeau 2026-05-13: OpenRouter 61.8% TB 2.1 vs llama.cpp 32.0%, oMLX 38.3%, local-rapidmlx ~6%. Shows serving stack matters a lot. [V]
- Hivenet publishes benchmark deltas from quantization for 3.6-27B (not read). [U]
- OR catalog quant tags [M]: 3.6-35B-A3B Darkbloom fp4 is the one non-fp8. 3.8-27B fp4: Darkbloom, ModelRun, Nebius. unknown: Modal, River, StreamLake, Alibaba, Cloudflare.
- Max completion tokens differ by provider (3.6-35B: 65536 vs 235929; 3.8-27B: 32768 Cerebras up to 262143). Long agent turns can truncate on low-limit providers. [M]
- Recommend: bench fp8 providers only first; compare cheapest fp8 vs one fp4 on the same tasks.

## 7. Ranking inputs (LB summary)
| Item | 3.6-35B-A3B | 3.8-27B |
|---|---|---|
| Coding agent score (vendor) | SWE-V 73.4, TB2.0 51.5 | SWE-Pro 61.7, TB2.1 73.0 |
| Independent coding score | TB-Hard 34.8% (AA) [U] | AA index 44-52 (v4.1.1); newer set 20 [U] |
| Cheapest fp8 $/M in/out | 0.06/0.45 (PrimeIntellect) | 0.034/1.25 (Chutes), 0.04/1.35 (Near AI) |
| Token overhead | unknown | high at xhigh, 26M-128M AA tokens by effort |
| Known risk | tool-call failures in long sessions (local) | unknown quant on 5 providers, deprecated flag on AA |

## 8. Gaps for paid test
1. Run both on model-bench 14 tasks, fp8 provider pinned, with tokens in/out and $ per passing task.
2. 3.8-27B at medium vs high effort; 3.6-35B-A3B thinking on vs off.
3. Tool-call smoke test per provider before any long run.
4. Sonnet baseline from existing ~/.local/state/model-bench/runs.jsonl.
5. Re-read AA 3.8-27B page directly to resolve index 52/44 vs 20.

## Check
Adversarial pass 2026-12-08. Sources re-fetched. [M] = measured now.

| # | Claim | Verdict | Note |
|---|---|---|---|
| 1 | 3.6-35B-A3B SWE-V 73.4, Pro 49.5, TB2.0 51.5, LCB 80.4; internal bash+file-edit scaffold | holds | HF card, last column. Scaffold footnote confirmed. TB2.0 uses Harbor/Terminus-2, not the internal scaffold |
| 2 | 3.8-27B Pro 61.7, TB2.1 73.0 (Terminus), LCB 90.3; no SWE-V row | holds | HF card. Pro 61.7 was run with the Claude Code harness, not an internal scaffold |
| 3 | 75.0 is the Qwen3.5-27B column | holds | 75.0 is col 1 (3.5-27B); 3.6-35B-A3B is the last column at 73.4 |
| 4 | OR: 3.6 11 endpoints, $0.117/$0.878, fp8 floor $0.06/$0.45; 3.8 23 endpoints, $0.06/$1.96, fp8 out floor 1.25/1.35 | corrected | Live API now: 3.6 default $0.12/$0.90 (snapshot had 0.117/0.878). 3.8 has 24 endpoints now (was 23). Other numbers hold [M] |
| 5 | Quant tags on 3.8 and 3.6 | holds | Live API matches exactly |
| 6 | AA index 52/44/35 (v4.1.1); direct page 20, FrontierCode-AA 14.9%, TB4.1 5.6%, deprecated | holds, add detail | 52/44/35 come from Qubrid, not AA. AA page (v5.0.2) shows 20, 14.9%, 5.6%. Deprecated, AA suggests Qwen4 35B A3B instead. Page is the "-medium" URL but labels itself Xhigh. AA TB 2.1 shows 79.8% |
| 7 | Tokens 128M/75M/26M AA; Qubrid 160M vs 48M peer, 3.3x | corrected | 128M xhigh is on the AA page (v5.0.2, peer median 95.9M there). 75M and 26M are Qubrid-only (v4.1.1). 160M vs 128M for the same setting: index versions differ. 3.3x holds (160/48) but only for v4.1.1. Do not mix them |
| 8 | Pydantic: tool-calling 56.9% over six, $0.18/task, code mode 32.3%, SQL 0%, no Claude baseline, no date | corrected | Code mode 32.3% is over four benchmarks, not six. Tool-calling on those four is 47.9%. Rank 38 of 48. SQL 0 of 20 holds. No date found. No Claude row on the page |

Verdict: no number refuted. Corrections: #4 (price drift, endpoint count), #7 (source attribution), #8 (code-mode denominator).
Vendor scores [V] are self-reported. Qubrid is a host selling the model, not independent.
