# Evidence: GLM family (z-ai/glm-5.3, glm-5.3-flash, glm-5.2)

Date: 2026-12-08. Tags: [M] measured now, [V] vendor/benchmark published, [S] docs/model card, [U] unverified.
LB = load_bearing for a ranking decision.

## 0. TL;DR

1. **glm-5.3-flash** is the cost candidate: ~$0.02/test on SWE-bench-V, 92.0%. [V]
2. **Real gap vs Sonnet 5.5**: Terminal-Bench 4.0 (hard) 37-39% vs 64%. Fails the 5% rule on hard agentic work.
3. **Provider choice dominates quality.** fp4 hosts corrupted tool args in 2 independent reports. Pin providers.
4. **No Sonnet 5.5 row** on Vals SWE-bench-V (page dated 2026-09-01). Baseline there is Sonnet 5 (older). Do not compare to it.
5. **No public BFCL / tau-bench / Aider polyglot** found for any of the three. Gap. Our own model-bench must fill it.
6. Verdict: test glm-5.3-flash and glm-5.3 pinned to first-party/fp8 in model-bench, small tasks first. glm-5.2 skip.

## 1. Catalog and endpoints [M]

Source: `GET https://openrouter.ai/api/v1/models/z-ai/{slug}/endpoints`, fetched 2026-12-08.

| Model | In $/M | Out $/M | Ctx | Endpoints | Quants seen |
|---|---|---|---|---|---|
| z-ai/glm-5.3 | 1.40 (first-party) | 4.40 | 1,048,576 | 46 | fp4, nvfp4, fp8, unknown |
| z-ai/glm-5.3-flash | 0.15 (first-party) | 0.50 | 1,048,576 | 39 | fp4, nvfp4, fp8, unknown |
| z-ai/glm-5.2 | 1.40 (first-party) | 4.40 | 1,048,576 | 23 | fp4, fp8, unknown |

LB. Cheapest listed endpoints [M]:
- glm-5.3: Wafer fp4 $0.0697 in / $1.40 out; Relace fp4 $0.0698 / $1.32.
- glm-5.3-flash: Relace fp4 $0.0399 / $0.0784; Wafer nvfp4 $0.042 / $0.184.
- glm-5.2: Relace fp4 $0.0069 / $2.61; Wafer fp4 $0.007 / $5.80 (input near-free, output dear).
- Cheapest endpoints are fp4. See section 5: fp4 is where failures cluster.

fp8 / first-party endpoints [M]:
- glm-5.3: `z-ai/fp8` $1.40/$4.40; SiliconFlow fp8 $0.70/$1.90; Tenstorrent fp8 $0.60/$2.50; Sail fp8 $0.75/$3.00.
- glm-5.3-flash: `z-ai/fp8` $0.15/$0.50; Baseten fp8 $0.15/$0.50; Parasail fp8 $0.15/$0.50; Inceptron fp8 $0.15/$0.50; Near AI fp8 $0.08/$0.50.
- glm-5.2: `z-ai/fp8`, Baseten fp8, Baidu fp8 all $1.40/$4.40; SiliconFlow fp8 $0.651/$2.046.

Other facts [M]: tool support true on every endpoint. Flash is multimodal (text+image+video). Latency/throughput fields empty in API.
Related ids exist (not in scope): glm-5.3-flashx $0.37/$1.25, glm-5.3-prime $1.68/$5.28, glm-5.4 $1.40/$4.40.

## 2. SWE-bench Verified (independent)

Source: Vals AI https://www.vals.ai/benchmarks/swebench, page "Updated 9/1/2026", fetched 2026-12-08. Scaffold: mini-SWE-agent, bash-only. [V, independent]

| Model | Acc | $/test | Time/test | Rank |
|---|---|---|---|---|
| **GLM 5.3** | 95.40% | 0.34 | 14m01s | 6 |
| **GLM 5.3 Flash** | 92.00% | 0.02 | 1h04m | 10 |
| GLM 5.2 | 82.80% | 0.71 | 11m10s | 18 |
| Claude Sonnet 5 | 79.60% | 1.49 | 16m02s | 27 |
| Claude Sonnet 4.6 | 77.40% | 1.30 | 8m32s | 35 |
| Claude Opus 5 | 97.00% | 1.29 | n/a | 1 |

- LB. Sonnet 5.5 is NOT on this page. Baseline is not comparable. [M, checked]
- LB. Flash wall time 1h04m per test is 4.6x GLM 5.3. Throughput cost, not $ cost.
- GLM 5.2 costs more per test than 5.3 ($0.71 vs $0.34) while scoring 12.6 pts lower. Reasoning-token overhead. [V]
- Saturation caveat: Sonnet 5 ranks 27 here; Opus 5 at 97. Benchmark is near ceiling and may be contaminated. [U]
- Second source: FriendliAI, 2026-08-24, GLM-5.3 94.2% (471/500) vs Kimi K3 93.8% (469/500). Scaffold not stated. [V, vendor host] https://friendli.ai/blog/kimi-k3-glm-5.3-coding-agent-benchmark
- Same post: $0.198/task SWE-bench, $0.424/task Terminal-Bench 2.1 (combined with Kimi K3, not GLM alone). [V]

## 3. Terminal-Bench

| Bench | Model | Score | Cost/test | Source, date, scaffold |
|---|---|---|---|---|
| **TB 4.0 (66 tasks, avg@3)** | GLM 5.3 | 38.89% | $9.37 | Vals, 2026-12-03, mini-swe-agent bash only [V] |
| | GLM 5.3 Flash | 37.37% | $1.22 | same [V] |
| | **Sonnet 5.5** | **64.14%** | $10.75 | same [V] |
| | Opus 5.5 | 65.15% | $12.04 | same [V] |
| | Sonnet 5 | 10.61% | $26.05 | same (odd; treat with care) [V] |
| TB 4.1 Hard | GLM 5.3 | 40.9% | n/a | Artificial Analysis [V] |
| | GLM 5.3 Flash | 32.8% | n/a | AA [V] |
| | GLM 5.2 | 1.0% | n/a | AA [V] |
| | Sonnet 5 (Max) | 14.6 | n/a | AA [V] |
| TB 2.1 (89 tasks) | GLM 5.3 | 86.5% (77/89) | n/a | FriendliAI 2026-08-24 [V] |
| | GLM 5.3 | 83.9 | n/a | AA 2026-08-19 [V] |
| | GLM 5.3 Flash | 84.3 | n/a | Z.ai table via SiliconFlow [V, vendor] |
| | GLM 5.2 | 77.9 (AA), 81.0 (Z.ai) | n/a | [V] |

Sources: https://www.vals.ai/benchmarks/terminal-bench-4 ; https://artificialanalysis.ai/models/glm-5-3 ; .../glm-5-3-flash ; .../glm-5-2 ; https://www.siliconflow.com/blog/glm-5-3-flash-coding-benchmark

- LB. On TB 4.0 vs Sonnet 5.5: GLM 5.3 is 25 pts lower, Flash 27 pts lower. Cost per test is similar for GLM 5.3 ($9.37 vs $10.75). Only Flash is cheaper ($1.22), at 58% of Sonnet's score.
- TB 2.1 looks saturated (84-88) and hides this gap. Use 4.x.
- Inconsistency: TB 4.1 shows Sonnet 5 at 14.6 and TB 4.0 shows 10.61. Both older Sonnet; low confidence in those two rows. [U]

## 4. Other coding / agent benchmarks

| Bench | Model | Score | Source, date |
|---|---|---|---|
| LiveCodeBench | GLM 5.3 | 80.53% | Vals, 2026-09-01 [V] |
| | GLM 5.3 Flash | 80.51% | Vals [V] |
| | GLM 5.2 | 69.50% | Vals [V] |
| | Sonnet 5 | 82.43% | Vals [V] |
| DeepSWE v1.1 | GLM 5.3 / 5.3 Flash / 5.2 | 66.9 (HF card; 69.0 on deepswe.datacurve.ai) / 63.4 / 46.2 | Z.ai card, SiliconFlow [S/V] |
| Toolathlon Verified | Flash / 5.2 | 78.4 / 59.9 | Z.ai via SiliconFlow [V, vendor] |
| AutomationBench | Flash / 5.3 / 5.2 | 48.8 / 48.2 / 26.2 | vendor [V] |
| Artificial Analysis Intelligence Index | GLM 5.3 / Flash | 32 / 28 | AA (different index version than other reports; AA also cited 57 for Flash elsewhere) [V, inconsistent] |
| LiveBench | GLM 5.3 | 76.1 | livebench.ai 2026-08-25 [V] |

- **Aider polyglot: none found** for these models. [U, searched]
- **BFCL: none found.** **tau-bench: none found.** [U, searched]
- Nearest tool-calling signals: Toolathlon (vendor) and dottxt tool-call error index (section 5).
- LB. Flash matches GLM 5.3 on LiveCodeBench (80.51 vs 80.53) and is 4-pt behind on SWE-bench-V (92.0 vs 95.4). Gap opens on long-horizon terminal work.

## 5. Provider quality on OpenRouter (quantization)

LB. Tool-call invalid rate, last 7 days, production traffic. https://providers.dottxt.ai/ , data date 2026-12-08. [V, independent]

| Model | Endpoints | Best | Worst |
|---|---|---|---|
| GLM 5.3 | 29 | Fireworks 0.02% | Alibaba Cloud Int. 3.58% |
| GLM 5.3 Flash | 27 | KT 0.00% | Baidu Qianfan fp8 11.90% |
| GLM 5.2 | 16 | Wafer fp4 0.04% | Alibaba Cloud Int. fp8 2.61% |

Metric: share of tool-call responses with invalid JSON, unknown function, or schema mismatch.
Note: worst Flash host is fp8, and best GLM 5.2 host is fp4. Quant label alone does not predict failure; host does. [V]

Field reports (independent, practitioner):

| Date | Model | Finding | Source |
|---|---|---|---|
| 2026-11-03 | glm-5.3 | Decart fp4: 0/4 canary passes, corrupted `apply_patch` args, 4096-token runaway [V-anecdotal] | https://github.com/timogilvie/wavemill/pull/1787 |
| 2026-11-03 | glm-5.3-flash | Wafer nvfp4: 3/3 pass but marginal (5 of 6 turn budget) | same |
| 2026-11-03 | fix | Pin first-party, `allow_fallbacks:false` | same |
| 2026-09-30 | glm-5.3-flash | Word-salad output ~6 turns; 7 of 33 hosts fp4; fixed with `provider.quantizations` excluding fp4 | https://github.com/Devansh-awat/kyto/issues/14 |
| 2026-09-02 to 10-26 | glm-5.3 | Params dropped late in long sessions (hundreds of tool calls); runaway loop copying text, truncated tool call; open | https://github.com/NousResearch/hermes-agent/issues/101695 |

- LB. Never run default routing. Pin `provider.order` to fp8/first-party hosts (e.g. `z-ai/fp8`, Baseten fp8, Parasail fp8) with `allow_fallbacks:false`, or use `provider.quantizations:["fp8"]`. Test both pinned and cheapest to quantify the discount vs failure rate.
- Long-session failure (runaway string) is a model/agent-loop issue, not only provider. Keep tasks short; cap `max_tokens`. [U]
- Other claim seen in search snippets (0.03% to 7.17% across 39 endpoints) is older and superseded by dottxt 2026-12-08 numbers. [U]

## 6. Verbosity and reasoning overhead

| Model | Metric | Value | Source |
|---|---|---|---|
| GLM 5.3 | Output tokens to run AA Index | 135M | AA [V] |
| GLM 5.3 | AA cost per index task | $5.01; 24.8 min/task; 80 tok/s; TTFT 54.7s | AA [V] |
| GLM 5.3 Flash | Output tokens to run AA Index | 124M ("somewhat verbose vs median 107M") | AA [V] |
| GLM 5.3 Flash | AA cost per index task | $0.58; 38.6 min/task; 58 tok/s; TTFT 64.8s | AA [V] |
| GLM 5.3 | vs 5.2 | "+11.1pt on ~20% fewer tokens" | search snippet, source unverified [U] |

- Sonnet 5.5 AA verbosity: AA Sonnet pages fetched were Sonnet 5 (deprecated), no token counts. [U] Not available.
- LB. Cost per passing task, not per token: Vals SWE-bench-V $/test: Flash 0.02, GLM 5.3 0.34, Sonnet 5 1.49. At 92% pass, Flash is ~75x cheaper per test than Sonnet 5 (not 5.5). [V, derived]
- Pricing note: Sonnet 5.5 per-token price not retrieved here; do not use 75x vs 5.5.
- Reasoning default is `max` per model card; benchmark numbers assume max effort. Set `reasoning_effort` in tests and record tokens. [S] https://huggingface.co/zai-org/glm-5.3
- Flash is slow: 1h04m/test on SWE-bench-V. Wall-clock cost at $3/day cap is not an issue; queue latency is. [V]

## 7. Real-use reports

- Hands-on, GLM-5.4 (newer, not in scope) vs Sonnet 5.5: "similar results on small jobs, paid for in time and tokens", about 20x as long, not really cheaper. Headline only; article body not retrievable. [U] https://thenewstack.io/glm54-vs-sonnet55-coding/
- Generic reviews (mindstudio, emergent, eesel, morphllm) are SEO-style, no methodology. Excluded. [U]
- Z.ai coding plan works inside Claude Code: $18/$80/$168 per month. Not OpenRouter. [U, snippet]
- Paper "Identical Runs, Different Results" (arXiv 2609.33812, 2026-09-29): run-to-run variance on open-weight coding agents. PDF text not extractable; GLM coverage unconfirmed. Read before trusting any single-run pass rate. [U]

## 8. Implications for model-bench (the $5 budget)

1. Run each task 3x; variance is real. Record tokens in/out and pass per run.
2. Matrix: {glm-5.3-flash, glm-5.3} x {first-party/fp8 pinned, cheapest fp4}. Skip glm-5.2 (dominated by 5.3 on cost and score, deprecated on AA).
3. Gate: pass rate within 5% of Sonnet 5.5 on our 14 tasks. Public data says only easy/short tasks may clear it.
4. Primary decision numbers: TB 4.0 gap (section 3), SWE-bench-V $/test (section 2), dottxt error rates (section 5).
5. Cost per run not measured here. Vals gives $0.02 (Flash) and $0.34 (GLM 5.3) per SWE-bench task; our tasks differ. Measure on 2 tasks first. [U]

## 9. Gaps

- Sonnet 5.5 on SWE-bench-V, LiveCodeBench, AA index: not found.
- Aider polyglot, BFCL, tau-bench for any GLM-5.x: not found.
- Per-provider pass-rate (not just tool-call validity) for coding: only anecdotes.
- GLM-5.2: little evidence beyond Vals/AA; treat as superseded.

## Check
Checked 2026-12-08. Sources fetched via WebFetch; endpoints via curl [M].
| # | Claim | Verdict | Note |
|---|---|---|---|
| 1 | Vals SWE-bench numbers | holds | All four rows match, mini-SWE-agent, page updated 2026-09-01. Note: Opus 5 97.0%, Fable 5 95.0% also listed |
| 2 | No Sonnet 5.5/Opus 5.5 row | holds | Page lists none |
| 3 | Terminal-Bench 4.0 | holds | 38.89/$9.37, 37.37/$1.22, 64.14/$10.75, 2026-12-03 |
| 4 | dottxt invalid-rate | holds, caveat | Best/worst numbers match. Page shows no date or window in fetch; "7 days" is from methodology text only. Numbers are OpenRouter-published rates |
| 5 | fp4 corruption reports | holds | PR 1787: Decart fp4 0/4, pinned Z.AI, allow_fallbacks false. Issue 14: fp4 Flash word salad, fix excludes fp4 via provider.quantizations. Dates not shown in fetch. "Fix: fp8 hosts" is approx: PR pinned first-party, issue excluded fp4 |
| 6 | OR endpoints | corrected | Counts now 5.3=47, flash=38, 5.2=25 (claimed 46/39/23). Prices $1.40/$4.40 and $0.15/$0.50 hold. Cheapest fp4 Relace/Wafer holds. fp8 for 5.3: BaseTen, Sail Research, SiliconFlow, Tenstorrent, Z.AI. Parasail and Inceptron are fp4 for 5.3 (fp8 only for Flash) |
| 7 | AA verbosity | corrected | 5.3: 135M tokens (median 107M), $5.01/task, 24.8 min hold. AA page marks GLM-5.3 DEPRECATED, GLM-5.4 recommended: stale for model choice. Flash figures (124M, $0.58, 38.6 min) NOT verified, page not opened |
| 8 | No Aider/BFCL/tau scores | not checked | Negative claim [U]; not re-searched |
