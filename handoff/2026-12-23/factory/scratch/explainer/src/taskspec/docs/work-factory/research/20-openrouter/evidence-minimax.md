# Evidence: minimax/minimax-m3
Date 2026-12-08. $0 spent. Public endpoints + web only.
Tags: [M] measured now, [V] vendor/benchmark-published, [S] docs/card, [U] unverified.
LB = load-bearing for ranking.

> Verdict: independent bash-only SWE-bench is 75.0 vs Sonnet 5 79.6 (-4.6 pts, -5.8% rel). Cost/test is 3.5x lower. Borderline on the 5% rule. Needs own-task bench.

---

## 1. Catalog facts (OpenRouter)

| Fact | Value | Tag | LB | Source |
|---|---|---|---|---|
| Price in/out per 1M | $0.30 / $1.20 | M | yes | https://openrouter.ai/api/v1/models (snapshot 2026-12-08) |
| Cache read per 1M | $0.06 | M | yes | same |
| Batch variant `:batch` | $0.224 / $0.88, ctx 524k | M | no | same |
| Context / max out | 1,048,576 / 512,000 (top provider 524k ctx) | M | no | same |
| Open weights, released 2026-05-31 | HF `MiniMaxAI/Minimax-M3` | M | no | same |
| Reasoning | not mandatory | M | yes | same |
| Tools / tool_choice / structured_outputs | supported | M | yes | same |
| `expiration_date` | null | M | no | same |
| AA intelligence_index in catalog | 19 (M3.1-Flash 29, M4 47) | M | no | same |
| Above 512k input surcharge | $0.60 / $2.40 | S | no | https://techmymoney.com/2026/06/23/minimax-code-m3-review/ |

Newer siblings (same snapshot) [M]:

| Model | In/out per 1M | Note |
|---|---|---|
| `minimax/minimax-m3.1-flash` | $0.15 / $0.60 (off-peak half) | open, AA idx 29 |
| `minimax/minimax-m4` | $0.80 / $3.10 | closed, reasoning mandatory, AA idx 47 |

> AA marks M3 "deprecated", recommends M4. [V] https://artificialanalysis.ai/models/minimax-m3 (fetched 2026-12-08)
> M3.1-Flash and M4 need their own evidence rows. Not covered here.

---

## 2. Providers on OpenRouter [M]
Source: `GET /api/v1/models/minimax/minimax-m3/endpoints`, 2026-12-08 13:27 UTC.

| Provider | Quant | In/out per 1M | Ctx | Max out | Uptime 1d |
|---|---|---|---|---|---|
| DeepInfra flex | fp8 | 0.224 / 0.88 | 524k | 131k | 96.7% |
| CoreWeave | fp4 | 0.23 / 0.96 | 262k | 236k | 99.4% |
| DeepInfra | fp8 | 0.28 / 1.10 | 524k | 131k | 99.9% |
| Parasail | fp8 | 0.30 / 1.20 | 1048k | 524k | 99.8% |
| Minimax (first party) | unknown | 0.30 / 1.20 | 524k | 512k | 100% |
| Parasail fast | fp8 | 0.45 / 1.80 | 1048k | 524k | 98.6% |

Notes:
- **DeepInfra flex** lacks `structured_outputs`/`logprobs` in its param list. Others vary. [M]
- **CoreWeave** is fp4 with 262k ctx. Smallest context. [M]

---

## 3. Coding benchmarks

### 3a. Independent (prefer these)

| Benchmark | M3 | Sonnet comparator | Scaffold | Date | Tag | LB | Source |
|---|---|---|---|---|---|---|---|
| SWE-bench Verified, bash-only | **75.0%** (rank 46/88), $0.42/test, 12m06s | Sonnet 5 **79.6%** $1.49 16m02s; Sonnet 4.6 77.4% $1.30; Sonnet 4.5 Thinking 70.0% $0.81 | vals.ai minimal bash harness | upd. 2026-09-01 | V | **yes** | https://www.vals.ai/benchmarks/swebench |
| Terminal-Bench 2.0 | 46.07% (rank 23), $0.22/test, **818.7k tok/test**, 16m59s | Sonnet 4.6 59.55% $0.52 **559.5k tok**; Sonnet 4.5 Thinking 41.57% $0.75 | Terminus 2 | upd. 2026-06-04 | V | **yes** | https://www.vals.ai/benchmarks/terminal-bench-2 |
| LiveCodeBench | 82.15% (rank 56/143) | not fetched | vals.ai | 2026 | V | no | https://www.vals.ai/models/minimax_MiniMax-M3 |
| Terminal-Bench 4.0 (hard) | 1.01% (rank 67/72); AA shows 2% vs Sonnet 5 high 5% | Sonnet 5 high 5% (AA) | vals / AA | 2026 | V | no | vals page above; https://artificialanalysis.ai/ja/models/comparisons/claude-sonnet-5-high-vs-minimax-m3 (search snippet) |
| DeepSWE (113 original feature tasks, 5 langs) | **13.3% strict** (15/113); 16.8% extended | GPT-5.5 70%, GPT-5.4 56%, Opus 4.7 54%; Sonnet not obtained | mini-swe-agent, MiniMax direct API | 2026-06-02 | V | **yes** | https://entrpi.github.io/misc/deep-swe-minimax-m3/ |
| DeepSWE cost | median **325 steps, 80k output tok, $7.48/task** at list price | n/a | same | same | V | **yes** | same |
| SciCode | 47% vs Sonnet 5 high 54% | Sonnet 5 high | AA | 2026 | V | no | AA comparison (search snippet) |
| AA Intelligence Index | 30 vs Sonnet 5 high 32 (comparison page); catalog says 19 | Sonnet 5 | AA | 2026 | V/U | no | AA comparison; catalog |

Index versions differ between the AA comparison page (30) and the catalog value (19). [U] Do not rank on either.

### 3b. Vendor-claimed (MiniMax)

| Benchmark | M3 | Scaffold | Date | Tag | LB | Source |
|---|---|---|---|---|---|---|
| SWE-bench Verified | 80.5% | Claude Code, avg 4 runs (as stated by search summary) | 2026-06-01 | V | no | https://huggingface.co/MiniMaxAI/Minimax-M3 ; https://minimax.io/blog/minimax-m3 |
| SWE-bench Pro | 59.0% | Claude Code, 4 runs | 2026-06-01 | V | no | https://minimax.io/blog/minimax-m3 |
| Terminal-Bench 2.1 | 66.0% | Terminus 2 | 2026-06-01 | V | no | same |
| Long-Horizon Terminal-Bench | 38.5 (called independent by reviews) | n/a | 2026 | V | no | HF card |
| tau2-bench | 88.9% | n/a | 2026 | V | no | search snippet, not confirmed on blog page |
| MCP Atlas | 74.2% | n/a | 2026-06-01 | V | no | https://minimax.io/blog/minimax-m3 |

Gap vendor vs independent on SWE-bench Verified: 80.5 vs 75.0 = -5.5 pts. Scaffold differs (Claude Code vs bash-only). [M, computed]

### 3c. Not found
- **Aider polyglot**: no M3 result found. [U]
- **BFCL**: no M3 result found. [U]
- **tau-bench independent**: none found. NVIDIA reports tau2-Telecom 92.2 for its NVFP4 quant (see section 5).

---

## 4. Verbosity and token overhead

| Datum | Value | Tag | LB | Source |
|---|---|---|---|---|
| AA Intelligence Index run | 105M output tokens vs median 107M; $1.29/task; 121 tok/s | V | **yes** | https://artificialanalysis.ai/models/minimax-m3 |
| Terminal-Bench 2.0 tokens/test | 818.7k (M3) vs 559.5k (Sonnet 4.6): **+46% tokens** | V, computed | **yes** | vals.ai TB2 page |
| SWE-bench cost/test | $0.42 (M3) vs $1.49 (Sonnet 5): **3.5x cheaper** | V, computed | **yes** | vals.ai SWE-bench page |
| TB2 cost/test | $0.22 vs $0.52 (Sonnet 4.6): 2.4x cheaper | V, computed | **yes** | vals.ai TB2 page |
| DeepSWE | median 80k output tok/task, 325 steps | V | yes | entrpi.github.io |
| Anecdote: poker sim "talk itself into a corner", 30-40 min | single reviewer | U | no | https://thomas-wiegold.com/blog/minimax-m3-review/ |
| Anecdote: overthinking on long context | single reviewer | U | no | https://techmymoney.com/2026/06/23/minimax-code-m3-review/ |

Reading: M3 spends more tokens per task than Sonnet but at ~1/10 the unit price. Net cost is still lower.

---

## 5. Provider quality differences

| Datum | Value | Tag | LB | Source |
|---|---|---|---|---|
| NVFP4 vs FP8 (NVIDIA-published) | GPQA 92.53 vs 91.92; AA-LCR 76.62 vs 75.60; tau2-Telecom 92.22 vs 91.89; SciCode 49.90 vs 49.70 | V (NVIDIA's own quant, not CoreWeave's) | yes | https://huggingface.co/nvidia/MiniMax-M3-NVFP4 (via search snippet) |
| AA provider table: Nebius FP8 "5.4% error rate", others near 0% | one run | V | **yes** | https://artificialanalysis.ai/models/minimax-m3/providers |
| AA provider cost/task: GMI 0.91, DeepInfra 1.11, SiliconFlow 1.14, Novita 1.16, Fireworks 1.26, MiniMax 1.29, Nebius 1.31, CoreWeave 1.49, Parasail 1.70 | speed 5.1 to 41.4 min | V | no | same |
| No per-provider coding-accuracy comparison found | none | U | yes | n/a |

Implication: pin `provider.order` to Minimax first-party or Parasail fp8 or DeepInfra fp8. Avoid fp4 CoreWeave and Nebius until tested. [U]

---

## 6. Real-use reports (all weak, 2026-06)

| Report | Finding | Tag | Source |
|---|---|---|---|
| Wiegold hands-on | matches Opus/GPT-5.5 on code audit, no fabricated findings; token burn on hard task | U | https://thomas-wiegold.com/blog/minimax-m3-review/ |
| techmymoney | narrow edits + verify works; overthinking risk | U | https://techmymoney.com/2026/06/23/minimax-code-m3-review/ |
| minimax-ai.chat "7 of 10 tasks" | unofficial site, $0.0536 run | U, low trust | https://minimax-ai.chat/blog/minimax-m3-coding-benchmark/ |

No independent report of M3 inside Claude Code or pi via OpenRouter found. [U]

---

## 7. Caveats on this file
1. Most numbers came via WebFetch summaries from a small model. Pages are cited. Re-check LB numbers before spending.
2. Terminal-Bench version labels are inconsistent across sources (2.0, 2.1, 4.0, 4.1). Do not mix.
3. vc.ru "independent 13%" article was captcha-blocked. The 13.3% figure was taken from DeepSWE instead.
4. HF card Sonnet comparator is Sonnet 5 / 4.6. Our baseline is Sonnet 5.5, not benched here.
5. AA M3 page said deprecated. Check M3.1-Flash and M4 before committing a budget.

---

## 8. Test plan hint (for budget)
1. Run model-bench 14 tasks on M3 via Parasail fp8 and Minimax direct. Estimate: tokens ~800k/task x $1.2/M out ≈ under $0.30/task. 14 tasks x 2 providers ≈ $5 worst case. [U]
2. Gate: pass rate >= 0.95 x Sonnet baseline on the same tasks.
3. Record tokens in/out per run to `runs.jsonl`.

## Check (adversarial, 2026-12-08)

| # | Claim | Verdict | Note |
|---|---|---|---|
| 1 | M3 $0.30/$1.20, cache $0.06, tools | holds (price, tools) | [M] snapshot. "Reasoning not mandatory" NOT shown: params list `reasoning`/`include_reasoning`, no `reasoning_effort` (M3.1-flash has it). AA says M3 is a reasoning model [V]. Treat as [U]. |
| 2 | Providers DeepInfra fp8/flex, CoreWeave fp4 262k, Parasail fp8/fast, Minimax | holds | [M] endpoints API. Extra: DeepInfra 524k ctx, Parasail 1M. Flex $0.224/$0.88, CoreWeave $0.23/$0.96, Parasail fast $0.45/$1.80. |
| 3 | vals SWE-bench: M3 75.0% $0.42; Sonnet 5 79.6% $1.49; Sonnet 4.6 77.4% | holds | Mini-SWE-agent. Sonnet 4.6 is $1.30. Gap vs Sonnet 5 = 4.6 pts (5.8% rel). |
| 4 | vals TB2: M3 46.07% 818.7k $0.22; Sonnet 4.6 59.55% 559.5k $0.52 | holds | Gap 13.5 pts. Fails the 5% quality bar on terminal tasks. |
| 5 | DeepSWE 13.3% strict, 80k med out, 325 steps, $7.48 | holds (numbers) | $7.48 is "median cost/task"; page run is MiniMax-direct API 2026-06-02. "At list price" is [U]. |
| 6 | AA: 105M out vs median 107M, $1.29/task | holds | Median is for open-weights models of similar size, not all models. |
| 7 | AA providers: Nebius 5.4%, others ~0%; CoreWeave fastest | CORRECTED | Nebius 5.4% ok. Others not ~0: Parasail MXFP8 3.7%, DeepInfra 1.9%; CoreWeave/Novita/SiliconFlow 0.0%. CoreWeave fastest (5.1 min) holds. AA flags M3 deprecated, M4 exists. |
| 8 | NVIDIA NVFP4 vs FP8 small deltas | holds | FP8 vs NVFP4: tau2 92.22/91.89, SciCode 49.90/49.70; also GPQA 92.53/91.92, AA-LCR 76.62/75.60 (-1.0). NVIDIA own quant [V], not CoreWeave's. |

Staleness: AA page says M3 deprecated, newer MiniMax-M4 suggested. Check M4 before testing M3.

Correction to #5: $7.48 is synthesized at $0.60 in/$0.12 cache/$2.40 out per 1M (2x OR price); run used flat-rate subscription. At OR $0.30/$1.20 it is about $3.7/task [U, scaled]. Not an independent price datum.
