# Evidence: google/gemma-4-31b-it:free (2026-12-08)

Tags: [M] measured now, [V] vendor/benchmark-published, [S] docs/model card, [U] unverified.
LB = load-bearing for ranking.

## 0. Verdict (TL;DR)

- **No independent Aider polyglot, BFCL, or Terminal-Bench-2 number found.** [U]
- Best agentic-coding datapoint: SWE-bench Verified 38-46%, scaffold-dependent. Sonnet baseline not measured here.
- Free tier = single provider (Google AI Studio), 50 req/day w/o $10 purchase. Unfit as a worker without a paid-tier fallback.
- Known tool-call template bugs in third-party stacks. Gate with model-bench before any use.
- Recommendation: do NOT rank above paid Sonnet-class models on evidence; test only the paid `google/gemma-4-31b-it` endpoints (~$0.10/$0.34 per M) in model-bench.

## 1. Catalog facts [M]

Source: OR public API /api/v1/models + /endpoints, fetched 2026-12-08.

| Item | Value | LB |
|---|---|---|
| Free id | `google/gemma-4-31b-it:free` | |
| Created | 1775148486 (2026-04-02) | |
| Context | 262144 | |
| Free max completion | 32768 | y |
| Free price | $0 / $0 | y |
| Free providers | 1: Google AI Studio, quant unknown | y |
| Free supported params | tools, tool_choice, reasoning, response_format, seed, temperature, top_p, max_tokens | |
| Free lacks | stop, top_k, penalties, logprobs, structured_outputs | |
| OR catalog AA index | intelligence_index 4, coding_index null, agentic_index null, engineering_index 12 | y |

Note: AA "4" looks like a different scale than headline AA index; treat as [U] for ranking.

## 2. Paid endpoints, per-provider [M]

`google/gemma-4-31b-it`, $/M in / out, 18 rows. Sorted by input price.

| Provider | Quant | In | Out | Max out | tools |
|---|---|---|---|---|---|
| Chutes | fp4 | 0.096 | 0.296 | 65536 | yes |
| OpenInference | bf16 | 0.10 | 0.34 | 65024 | NO |
| KT | unknown | 0.10 | 0.34 | 235929 | yes |
| CoreWeave | fp4 | 0.10 | 0.34 | 235929 | yes |
| Makora | fp8 | 0.12 | 0.34 | 128000 | yes |
| NextBit | fp4 | 0.125 | 0.34 | 235929 | yes |
| ModelRun | fp4 | 0.125 | 0.34 | 235929 | yes |
| DeepInfra | fp4 | 0.135 | 0.51 | 16384 | yes |
| Crusoe | unknown | 0.14 | 0.40 | 234071 | yes |
| Friendli | unknown | 0.14 | 0.40 | 8192 | yes |
| Parasail | fp8 | 0.15 | 0.40 | 235929 | yes |
| DeepInfra | fp8 | 0.16 | 0.32 | 235929 | NO |
| PrimeIntellect | fp8 | 0.20 | 0.335 | 16384 | yes |
| DeepInfra | fp8 | 0.20 | 0.40 | 16384 | yes |
| DeepInfra | fp8 | 0.30 | 0.60 | 235929 | NO |
| Modal | unknown | 0.34 | 0.10 | 117964 | yes |
| SambaNova | unknown | 0.38 | 1.15 | 117964 | yes |
| SiliconFlow | fp8 | 0.75 | 1.00 | 235929 | yes |

Quant spread: fp4 (Chutes, CoreWeave, NextBit, ModelRun, DeepInfra), fp8, bf16, unknown. [M]
- Friendli max out 8192 and DeepInfra/PrimeIntellect 16384: too small for agent edits. [M]
- Pin `provider.order` + `require_parameters:true` to tool-capable rows. [U] (recommendation)
- **No published per-provider quality comparison found.** Quant impact on this model is [U]. LB

## 3. Benchmarks

### 3a. Vendor (Google model card) [V]

Source: https://huggingface.co/google/gemma-4-31B (fetched 2026-12-08; thinking mode assumed, not stated per row).

| Bench | Score | LB |
|---|---|---|
| LiveCodeBench v6 | 80.0% | y |
| Codeforces ELO | 2150 | |
| tau2-bench avg of 3 | 76.9% | y |
| MMLU Pro | 85.2% | |
| AIME 2026 no tools | 89.2% | |
| GPQA Diamond | 84.3% | |

CONFLICT: third-party blogs cite tau2 Retail 86.4%; the card gives avg 76.9%. Retail-only vs average is plausible, not confirmed. [U]
- Blog source: https://verdent.ai/guides/gemma-4-coding-agent-review (cites official numbers, no own measurement, per fetch).

### 3b. Independent / third-party

| Bench | Score | Scaffold | Source | Tag | LB |
|---|---|---|---|---|---|
| SWE-bench Verified | 46.1% | bash only | https://huggingface.co/thinkingmachines/Inkling-2-Mini (card dated 2026-11-20; competitor's comparison table) | [V] | y |
| SWE-bench Verified, 50-task subset | 38.0% (19/50) | minimal text/backticks, vLLM 0.22.1, H100, 16K ctx, 40 steps | https://github.com/serbulent-av/agentic-coding/blob/main/benchmarks/local-llm-coding-benchmark.md (undated) | [V] | y |
| SWE-rebench Lite50 v2 | 36% strict (18/50), 38% functional | gemma-4-31b-it-qat-w4a16 (4-bit) | https://github.com/KeriaGuma/gemma4-swe-agent | [V] | |
| SWE-bench Pro Hard | 14.2% | mini-swe-agent v2.4.6 | Inkling-2-Mini card | [V] | |
| SWE-bench Multilingual | 43.0% | n/a | Inkling-2-Mini card | [V] | |
| DeepSWE v1.1 | 0.3% | mini-swe-agent v2.4.6 | Inkling-2-Mini card | [V] | y |
| ComplexConstraints v1.1 | 31.6% | OpenHands | Inkling-2-Mini card | [V] | |
| Terminal-Bench Hard (AA) | 36.4% | AA harness | https://artificialanalysis.ai/models/gemma-4-31b (page dated 2026-04-02) | [V] | y |
| HumanEval+ / MBPP+ | 89.6 / 74.9 | n/a | serbulent-av repo | [V] | |
| tau2 Telecom (AA) | 59.9% | AA harness | AA page | [V] | |

Readings:
- Scaffold swing: 46.1% (bash only) vs 38.0% (50 subset) vs 36% (4-bit). Same model, 10-point spread. LB
- Long-horizon cliff: DeepSWE 0.3%, SWE-bench Pro 14.2%. Fine for small tasks, fails long ones. LB
- Same repo: "the harness dominates" (GLM-4.7-Flash 18% there vs 59.2% self-reported). [V]
- Hardware matters: same config 24/50 on A800 fell to 14/50 on RTX 4090 (latency/timeouts). [V] (KeriaGuma repo)
- Opus plan-once on top of Gemma LOWERED score (38% -> 24%); Opus review loop 66.7% on a 12-task pilot (n too small). [V]
- Not found: Aider polyglot, BFCL, Terminal-Bench 2.0, Sonnet-vs-Gemma on same scaffold. [U]
- WebSearch tool summaries were used for several numbers above; each re-verified by fetch except where marked.

## 4. Verbosity / token overhead

| Claim | Value | Source | Tag | LB |
|---|---|---|---|---|
| Output tokens to run AA Intelligence Index, reasoning | 38M | AA release page, search snippet only (https://artificialanalysis.ai/models/releases/gemma-4-31b); not re-found on fetch | [U] | y |
| Same, non-reasoning | 6.8M | same | [U] | y |
| Reasoning/non-reasoning ratio | ~5.6x | derived from the above | [U] | y |
| AA speed reasoning / non-reasoning | 30 / 52 tok/s, TTFT 24.87s | AA page 2026-04-02 | [V] | |
| AA blended price | $0.17/M (non-reasoning) | AA page | [V] | |
| Local speed | 80-110 tok/s on RTX 3090 (26B MoE likely) | https://dev.to/developerbishwas/gemma4-vs-claude-code-i-tried-the-switch-heres-what-broke-first-3p07 (article date shown as 2025, inconsistent with 2026 release) | [U] | |

- **No one found measuring tokens per solved task.** Must be measured in model-bench (tokens in/out from `runs.jsonl`). LB
- Thinking is configurable; most OpenAI-compatible adapters drop the unknown field, leaving thinking off. [V] (gist below)
- Implication: reasoning on = ~5x tokens at $0.34/M still cheap; the cost lever is retries, not price. [U]

## 5. Real use in coding agents

| Report | Finding | Source | Tag | LB |
|---|---|---|---|---|
| Claude Code swap trial | hallucinated file path; called a function it had just deleted; refused to use configured web search | dev.to link above (date unreliable) | [U] | |
| Chat template bugs | `call:fn{{...}}` nested JSON corruption; args collapse to `{}` after 2-3 turns; null -> "None"; thinking off by default | https://gist.github.com/jscott3201/ad69c4ffbd79f18b11a0f6a94c94fadf (fork 2026-05-22; no failure rates) | [V] | y |
| HF discussions | tool-call malformed then loops; reasoning re-injection loops in multi-step calls; reasoning degrades at ~30K context | https://discuss.huggingface.co/t/gemma-4-bug-fixes-and-research-request/176979, https://huggingface.co/google/gemma-4-31B-it/discussions/115 (seen in search results only, not opened) | [U] | y |
| Provider differences | reports of tool-call execution-state failures across OpenRouter, Cerebras, AWS | search snippet, unverified | [U] | |

- Stack-dependent: bugs sit in templates/adapters, so OR provider choice may change tool-call success. Untested. LB

## 6. Free-tier limits

| Item | Value | Source | Tag | LB |
|---|---|---|---|---|
| Free daily requests | 50 (no $10 purchase) / 1000 (with) | https://openrouter.ai/docs/api-reference/limits | [S] | y |
| 429 handling | retry with backoff | same | [S] | |
| Data/logging policy for free | not stated on page | https://openrouter.ai/google/gemma-4-31b-it:free | [U] | |
| EU in-region | not available | OR model page | [S] | |

- Account has credits, so 1000/day free cap probably applies if a $10 purchase counts. [U]
- 1000 req/day is ~1 agent task/hour at 40 steps. Free = triage/probe only. [U]

## 7. Test plan hooks for model-bench

1. Run all 14 tasks on `:free` (cost $0), 3 seeds each, `reasoning` off then on. Record tokens in/out.
2. Run the same on paid CoreWeave (fp4), Parasail (fp8), Crusoe (unknown), `require_parameters:true`. Est. cost <$0.30/provider, from 40 steps x ~20K tokens x 14 tasks. [U]
3. Compare against the Sonnet baseline on the same scaffold. Pass bar: >= 95% of Sonnet pass rate.
4. Kill criterion: tool-call malformation >5% of calls, or pass rate <70% of Sonnet.

## 8. Gaps

- Aider polyglot, BFCL, Terminal-Bench 2.0: nothing found.
- Sonnet number on same scaffold: not in sources.
- Per-provider quality: no data.
- Dates of most third-party repos: missing.

## Check
Checked 2026-12-08. Tags: [M] measured now.

| # | Claim | Verdict | Note |
|---|---|---|---|
| 1 | Free: 1 provider, $0/$0, 32768, tools/tool_choice/reasoning | holds [M] | Google AI Studio, quant unknown |
| 2 | Paid: 18 rows, in 0.096-0.75, out 0.10-1.15, quants, no-tools rows, Friendli 8192 | holds [M] | out min 0.10 is Modal (in 0.34); no-tools: OpenInference + DeepInfra fp8 x2 |
| 3 | Free limits 50/day, 1000/day | corrected | Docs table: <10 credits purchased = 50/day, >=10 = 1000/day; 20 req/min both. Say "credits", not "purchase" [S] |
| 4 | LCB v6 80.0, Codeforces 2150, tau2 76.9 | holds [V] | HF README; vendor self-report, not independent |
| 5 | SWE-V bash-only 46.1, Pro Hard 14.2, DeepSWE 0.3 | holds [V] | Inkling-2-Mini card, release 2026-11-20. Competitor's own table (Inkling 79.2/77.9/48.2): not independent. Row is "SWEBench Pro v2 (Hard)" |
| 6 | SWE-V 50-subset 38.0% (19/50), minimal scaffold, H100 | holds [V] | Third-party repo, undated. 18/50 empty patches. Planning by Opus cut it to 24% |
| 7 | AA Terminal-Bench Hard 36.4, 30 tok/s, TTFT 24.87s, page 2026-04-02 | corrected | Numbers hold [V]. 2026-04-02 is the model release date, not page date. AA Intelligence Index = 4 (bottom quartile). Variant is "Reasoning" |
| 8 | AA tokens 38M vs 6.8M (~5.6x) | not confirmed | Absent on model page and release page. Page shows verbosity "N/A / Unknown". Keep [U]; do not use |

Result: refuted=true (claims 3, 7 need correction; claim 8 unsupported).
