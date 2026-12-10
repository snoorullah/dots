# Evidence: Kimi family (moonshotai/kimi-k2.7-code, kimi-k2.6)

Date of research: 2026-12-08. $0 spend, public endpoints/pages only.
Tags: [M] measured now, [V] published benchmark/leaderboard, [S] docs/model card, [U] unverified.
LB = load_bearing for a ranking decision.
Caveat: web pages were read through a summarizing fetcher. Numbers marked [V] should be spot-checked on the source page before spend.

---

## 0. Verdict (TL;DR)

1. **K2.7-Code is the best Kimi candidate.** Cheap, near Sonnet on SWE-bench Verified (bash-only).
2. **It fails the 5% bar on terminal-style work.** Vals TB2.1: 67.0 vs Sonnet 5.5 83.2.
3. **K2.6 is dominated by K2.7-Code** on SWE-bench and TB2.1. Better only on LiveCodeBench.
4. **Provider choice matters.** Pin Moonshot or CoreWeave; avoid int4/fp4 resellers until tested.
5. Use as a gated worker for SWE-bench-like patch tasks, not a Sonnet replacement. Test in model-bench first.

---

## 1. Catalog facts (OpenRouter, public API)

| Model | Created (unix) | Ctx | $/M in | $/M out | $/M cache read | Source |
|---|---|---|---|---|---|---|
| `moonshotai/kimi-k2.7-code` | 1781266361 | 262144 | 0.63 | 3.50 | 0.15 | [M] `or-models.json` |
| `moonshotai/kimi-k2.6` | 1776699402 | 262144 | 0.95 | 4.00 | 0.16 | [M] `or-models.json` |

- Both list `tools`, `tool_choice`, `reasoning`, `structured_outputs`. [M]
- K2.7-Code: always thinking, no non-thinking mode. [S] https://www.kimi.ai/resources/kimi-k2-7-code
- Newer siblings exist in catalog, out of scope: `kimi-k3`, `kimi-k3.1-pro`, `kimi-k2.5`. [M]
- Vals TB lists Kimi K3.1 Pro at 59.7% (Claude Code agent, $1.1k run) on a different TB version. [V] https://www.tbench.ai/leaderboard (summarized; low confidence)

---

## 2. Independent leaderboards (LB)

### 2a. Vals.ai, same harness for all, with cost

| Benchmark | K2.7-Code | K2.6 | Sonnet 5.5 | Sonnet 5 | Sonnet 4.6 | Tag |
|---|---|---|---|---|---|---|
| SWE-bench Verified (Mini-SWE-agent, bash only), acc | **78.20** | 76.20 | not listed | 79.60 | 77.40 | [V] |
| ...cost/test | **$0.27** | $0.27 | n/a | $1.49 | $1.30 | [V] |
| ...tokens/test | **1.01M** | n/a | n/a | 2.94M | 2.22M | [V] |
| ...duration | 14m57s | 8m40s | n/a | 16m02s | 8m32s | [V] |
| Terminal-Bench 2.1 (Terminus 2), acc | **67.04** | 53.56 | **83.15** | 74.53 | 57.30 | [V] |
| ...cost/test | $0.26 | $0.14 | $0.63 | $0.53 | $0.57 | [V] |
| ...tokens/test | 763.7k | 264.0k | 570.9k | 860.0k | 606.6k | [V] |
| LiveCodeBench | 82.05 | **86.77** | not listed | n/a | n/a | [V] |
| Code Migration | 25.39 | 27.77 | 86.88 | n/a | n/a | [V] |
| Vibe Code Bench v1.1 | 47.21 | 37.89 | 80.88 (v1.1.1) | n/a | n/a | [V] |
| ProgramBench | 0.00 | 0.00 | 6.50 | n/a | n/a | [V] |

Sources:
- https://www.vals.ai/benchmarks/swebench (updated 2026-09-01)
- https://www.vals.ai/benchmarks/terminal-bench-2-1 (rows dated 2026-10-01)
- https://www.vals.ai/models/kimi_kimi-k2.7-code
- https://www.vals.ai/models/kimi_kimi-k2.6
- https://www.vals.ai/models/anthropic_claude-sonnet-5-5
- https://www.vals.ai/benchmarks/lcb

Read-across:

| Metric | K2.7-Code vs Sonnet | Meets 5% bar? |
|---|---|---|
| SWE-bench acc vs Sonnet 5 | -1.4 pt (-1.8% rel) | yes (Sonnet 5.5 unlisted) |
| SWE-bench cost vs Sonnet 5 | 5.5x cheaper | n/a |
| SWE-bench tokens vs Sonnet 5 | 2.9x fewer | n/a |
| TB2.1 acc vs Sonnet 5.5 | -16.1 pt (-19% rel) | **no** |
| TB2.1 acc vs Sonnet 5 | -7.5 pt (-10% rel) | **no** |
| TB2.1 cost vs Sonnet 5.5 | 2.4x cheaper | n/a |
| TB2.1 tokens vs Sonnet 5.5 | 1.34x MORE | n/a |

- Vals lists a per-run page price of "$0.95/$4" for both Kimi models; it is Moonshot direct pricing, not OpenRouter. [V]
- Vals SWE-bench table has no Sonnet 5.5 row as of its 2026-09-01 update. A Sonnet 5.5 comparison needs a fresh read. [U]
- Terminal-Bench 2.0 (older) on same board: K2.6 57.30%, $0.19/test, 421k tokens/test; Sonnet 4.6 59.55%, $0.52/test. [V] https://www.vals.ai/benchmarks/terminal-bench-2 (page archived, dated 2026-06-04)

### 2b. Artificial Analysis

| Item | Value | Tag | Source |
|---|---|---|---|
| K2.6 Intelligence Index | 54 (#4 at launch, 2026-04-20) | [V] | https://artificialanalysis.ai/articles/kimi-k2-6-the-new-leading-open-weights-model |
| K2.6 tau2-bench Telecom | 96% | [V] | same |
| K2.6 reasoning tokens to run index | ~160M (Sonnet 4.6 ~190M, GPT-5.4 ~110M) | [V] | same (via search snippet) |
| K2.6 output tokens to run index | 170M vs median 100M ("very verbose") | [V] | same (via search snippet) |
| K2.7-Code TerminalBench Hard | 44.7% | [V] | https://artificialanalysis.ai/models/kimi-k2-7-code |
| K2.7-Code speed / TTFT | 81 tok/s, 22.56 s to first answer token | [V] | same |
| Coding Agent Index (cited by Merge) | Sonnet 4.6 54.2, ~825 s/task; K2.6 47.0, ~2473 s/task | [V] | https://www.merge.dev/blog/claude-sonnet-4-6-vs-kimi-k2-6 (2026-07, secondary) |

- Search snippet also claims AA "Intelligence Index 25.8 / coding 60.8" for K2.7-Code. Not reproduced on the page fetch. Treat as [U].
- K2.6 is ~3x slower per task than Sonnet 4.6 on the AA agent index. Wall-clock cost matters for $/day caps. [V]

---

## 3. Vendor numbers (discount these)

| Claim | Value | Scaffold / note | Tag | Source |
|---|---|---|---|---|
| K2.6 SWE-bench Verified | 80.2 | in-house SWE-agent adaptation, avg of 10 runs, thinking on | [V] vendor | https://www.kimi.com/blog/kimi-k2-6 |
| K2.6 SWE-bench Pro | 58.6 | same | [V] vendor | same |
| K2.6 Terminal-Bench 2.0 | 66.7 | Terminus-2, preserve-thinking mode | [V] vendor | same |
| K2.6 LiveCodeBench v6 | 89.6 | scaffold not stated | [V] vendor | same (via search) |
| K2.7-Code SWE-bench Verified | not published by Moonshot | | [V] | https://handyai.substack.com/p/model-drop-kimi-k27-code |
| K2.7-Code Kimi Code Bench v2 | 62.0 vs 50.9 K2.6 (+21.8%) | Moonshot-owned bench | [V] vendor | https://www.kimi.ai/resources/kimi-k2-7-code |
| K2.7-Code MCP Mark Verified | 81.1 vs 72.8 K2.6 | vendor | [V] vendor | same |
| K2.7-Code thinking tokens | about 30% fewer than K2.6 | vendor claim | [V] vendor | same |

Vendor vs independent gap (K2.6):

| Bench | Vendor | Independent | Delta |
|---|---|---|---|
| SWE-bench Verified | 80.2 | 76.2 (Vals) | -4.0 |
| Terminal-Bench 2.0 | 66.7 | 57.3 (Vals) | -9.4 |
| LiveCodeBench | 89.6 | 86.8 (Vals) | -2.8 |

> Rule of thumb from this table: take vendor coding numbers minus 3 to 9 points.

---

## 4. Token and verbosity evidence (LB for $ per passing task)

| Finding | Value | Tag | Source |
|---|---|---|---|
| K2.7-Code vs K2.6 tokens on TB2.1 | 763.7k vs 264.0k per test, K2.7 uses **2.9x more** | [V] | Vals TB2.1 |
| Vendor claims K2.7 ~30% fewer thinking tokens | contradicts Vals TB2.1 total tokens | [V]/[U] | see above |
| K2.7-Code SWE-bench tokens vs Sonnet 5 | 1.01M vs 2.94M | [V] | Vals SWE-bench |
| One-shot HTML task, K2.6 vs Sonnet 4.6, high effort | 16,418 vs 18,675 output tokens, $0.066 vs $0.281 | [V] n=1 | https://www.merge.dev/blog/claude-sonnet-4-6-vs-kimi-k2-6 |
| K2.6 index verbosity | 170M output tokens vs median 100M | [V] | AA |

- Both claims can hold: fewer thinking tokens, more agent-loop tokens (longer trajectories, more tool turns). [U]
- Surge HQ: K2.7 base trajectory median 150 steps on DeepSWE, 102 on TB3, before RL post-training. [V] https://surgehq.ai/blog/hill-climbing-swe-agent-kimi-k-2-7 (2026-09-11, updated 2026-10-09)

---

## 5. Tool calling

| Item | Value | Tag | Source |
|---|---|---|---|
| K2.6 tau2-bench | 95.9% (Pydantic list), 96% Telecom (AA) | [V] | https://pydantic.dev/models/list/kimi-k2.6/ ; AA article |
| BFCL for K2.6/K2.7 | not found | [U] | searched, only Kimi-K2-Instruct 45.62% found (old model) |
| MCP Atlas K2.7 | 76.0 vs 69.4 K2.6 | [V] vendor | kimi.ai K2.7 page |
| Parameters supported | `tools`, `tool_choice`, `parallel_tool_calls` (K2.6) | [M] | `or-models.json` |
| `parallel_tool_calls` on K2.7-Code | present in K2.7 list too | [M] | `or-models.json` |
| Forum reports of stray special tokens when calling K2.6 | 1 NVIDIA forum thread | [U] | https://forums.developer.nvidia.com/t/kimi-k2-6-spamming-the-when-calling-the-model/368755 |

- A claimed per-provider tool error table (Moonshot 0.20%, Novita 0.44%, Cloudflare 1.86%) came from a search summary. Could not confirm on a source page. [U]

---

## 6. Independent real-use reports

| Report | Finding | Quality | Source |
|---|---|---|---|
| Moonshot post-training case study (Surge HQ) | K2.7 base fails on incomplete spec, narrow tests, regressions, unverified assumptions | detailed, vendor-adjacent | surgehq.ai link above |
| Elliot Arledge KernelBench-Hard (via VentureBeat, 2026-06-12) | K2.7-Code 0.157 vs K2.6 0.222 on MoE kernel; "more honest but not more capable" | single task family | https://venturebeat.com/technology/kimi-k2-7-code-cuts-thinking-tokens-30-practitioners-say-benchmarks-dont-check-out |
| DeepSWE (via VentureBeat) | K2.6 24%, tied with GPT-5.4-mini; K2.7 not yet measured | single dev | same |
| MCPMark Verified (via ai-beat, 2026-06-13) | K2.7-Code 81.1 vs Opus 4.8 76.4 | vendor-reported | https://ai-beat.github.io/news/2026/06/kimi-k2-7-code-reasoning-efficiency/ |
| Torchia 3-case test | Claude better on refactor; Kimi adds unrequested design | n=3, no agent | https://dev.to/jtorchia/kimi-k26-vs-claude-vs-gpt-55-i-ran-it-against-my-real-coding-cases-and-the-numbers-surprised-me-ln6 (May) |
| Blog claims "80-90% of Claude Code quality at ~12% cost" | marketing, no method | [U] | https://medium.com/@tentenco/kimi-k2-6-kimi-code-review-saving-88-coding-costs-b7e8c5eaf5f1 |

- No independent Aider polyglot score found for either model. [U]
- Arena (LMArena) coding pages exist for K2.6; no score extracted. [U] https://arena.ai/leaderboard/chat/text/coding/models/kimi-k2.6-l5qr

---

## 7. OpenRouter providers (measured now, `/endpoints`)

### K2.7-Code (LB)

| Provider | Quant | $/M in | $/M out | Max out | Uptime 1d |
|---|---|---|---|---|---|
| CoreWeave | int4 | 0.60 | 3.00 | 235,929 | 100% |
| Inceptron | int4 | 0.63 | 3.50 | 235,929 | 100% |
| SiliconFlow | fp8 | 0.859 | 3.80 | 235,929 | 100% |
| Alibaba | fp8 | 0.95 | 4.00 | **16,384** | 100% |
| Moonshot AI | unknown | 0.95 | 4.00 | 235,929 | 100% |
| Moonshot AI (Highspeed) | unknown | 1.90 | 8.00 | 235,929 | 100% |

[M] https://openrouter.ai/api/v1/models/moonshotai/kimi-k2.7-code/endpoints

### K2.6

| Provider | Quant | $/M in | $/M out | Max out | Uptime 1d |
|---|---|---|---|---|---|
| Chutes | int4 | 0.54 | 2.28 | 65,535 | 99.3% |
| DigitalOcean | unknown | 0.57 | 2.40 | 235,929 | 100% |
| DeepInfra (flex) | fp4 | 0.60 | 2.80 | 235,929 | n/a |
| CoreWeave | fp4 | 0.65 | 3.41 | 235,929 | 99.9% |
| Crusoe | bf16 | 0.70 | 3.50 | 235,929 | 99.4% |
| DeepInfra | fp4 | 0.75 | 3.50 | 16,384 | 98.6% |
| Parasail | int4 | 0.75 | 3.50 | 235,929 | 100% |
| SiliconFlow | fp8 | 0.77 | 3.40 | 235,929 | 98.8% |
| Moonshot AI | unknown | 0.95 | 4.00 | 235,929 | 99.7% |
| Inceptron | int4 | 1.026 | 4.56 | 235,929 | 100% |
| DeepInfra (priority) | fp4 | 1.125 | 5.25 | 235,929 | 99.2% |

[M] https://openrouter.ai/api/v1/models/moonshotai/kimi-k2.6/endpoints (uptime is 1-day, a snapshot)

Provider quality evidence:

| Point | Tag | Source |
|---|---|---|
| Native weights are int4 (K2-Thinking method); K2.6 uses same | [S] | https://www.kimi.com/blog/kimi-vendor-verifier (via search) |
| Int4 providers (CoreWeave, Inceptron on K2.7) match native precision; fp8/fp4 are re-quantized | [U] | inferred |
| Moonshot open-sourced a Kimi Vendor Verifier: OCRBench, MMMU-Pro, AIME2025 long-output, K2VV ToolCall (F1 + schema), SWE-bench | [S] | kimi-vendor-verifier link |
| Moonshot's own API scores: OCRBench 91.0, AIME2025 98.4, MMMU-Pro 78.8 | [S] | same |
| Public per-vendor VV leaderboard promised, not found | [U] | same |
| OpenRouter "Exacto" routing sorts by tool-calling accuracy | [S] | https://openrouter.ai/blog/announcements/provider-variance-introducing-exacto/ |
| AA K2.6 provider TTFT: Azure 18.5 s, CoreWeave 39.6 s, Parasail 66 s, Novita 79 s, SiliconFlow 140 s, DeepInfra FP4 148 s, Kimi 159 s | [V] | https://artificialanalysis.ai/models/kimi-k2-6/providers |

Gotchas:
1. Alibaba on K2.7-Code caps output at 16,384. Breaks long agent edits. [M]
2. DeepInfra standard K2.6 caps at 16,384. [M]
3. Chutes caps at 65,535. [M]
4. K2.7-Code has no non-thinking mode; every call pays reasoning tokens. [S]
5. Vals/AA numbers come from first-party or default routing, not necessarily the cheap int4 reseller you would pin.

---

## 8. Cost per passing task (estimates, not measured by us)

Basis: Vals SWE-bench Verified, Mini-SWE-agent, K2.7 at Moonshot list price.

| Worker | Acc | $/test | $/passing task | Tag |
|---|---|---|---|---|
| K2.7-Code | 78.2% | 0.27 | **0.345** | [V]-derived |
| Sonnet 5 | 79.6% | 1.49 | 1.87 | [V]-derived |
| Sonnet 4.6 | 77.4% | 1.30 | 1.68 | [V]-derived |

- K2.7 is ~5.4x cheaper per pass than Sonnet 5 on this harness. [V]-derived
- On OpenRouter CoreWeave pricing ($0.60/$3.00) the ratio improves ~35% on output. [U]
- Terminal-style TB2.1: K2.7 $0.26/0.6704 = $0.39 per pass vs Sonnet 5.5 $0.63/0.8315 = $0.76. 1.9x cheaper but 16 points worse. [V]-derived

---

## 9. Gaps and what to test ($0 now, plan only)

| Gap | Why it matters | Cheapest test |
|---|---|---|
| Sonnet 5.5 absent from Vals SWE-bench | baseline is Sonnet 5.5 in Claude Code | recheck Vals page before spend |
| No model-bench numbers yet | 14 tasks, deterministic gates | K2.7-Code only, 14 tasks x 2 providers, est. <$1 |
| Provider drift (int4 vs fp8 vs Moonshot) | quality may differ by reseller | same 14 tasks on CoreWeave vs Moonshot |
| Token overhead in agent loop | TB2.1 shows 2.9x tokens vs K2.6 | log in/out tokens from `runs.jsonl` |
| Aider polyglot, BFCL | none public | skip; rely on model-bench |

Recommended first test: `moonshotai/kimi-k2.7-code`, pinned to Moonshot AI then CoreWeave, in model-bench. Skip K2.6 unless K2.7 fails on tool-call format.

---

## 10. Load-bearing numbers

1. K2.7-Code SWE-bench Verified 78.20%, $0.27/test, 1.01M tokens (Vals, Mini-SWE-agent).
2. Sonnet 5 on same: 79.60%, $1.49/test, 2.94M tokens.
3. TB2.1 K2.7-Code 67.04% vs Sonnet 5.5 83.15% (Vals, Terminus 2).
4. TB2.1 tokens/test K2.7-Code 763.7k vs K2.6 264.0k vs Sonnet 5.5 570.9k.
5. OpenRouter K2.7-Code price $0.63 in / $3.50 out; CoreWeave $0.60 / $3.00 int4.
6. Alibaba K2.7-Code max output 16,384.

## Check (adversarial, 2026-12-08)

| # | Claim | Verdict | Note |
|---|---|---|---|
| 1 | K2.7-Code SWE-bench 78.20 / $0.27 / 1.01M | holds | Vals board, Mini-SWE-agent, 2026-09-01 [M] |
| 2 | Sonnet 5 79.60 / $1.49 / 2.94M; 5.5 absent | holds | same board. Note K2.6 76.2 / $0.27 also listed |
| 3 | TB2.1 numbers | holds | all four rows match; Sonnet 5 also $0.53, 860.0k tok |
| 4 | OR price K2.7 0.63/3.50, ctx 262144; K2.6 0.95/4.00 | holds | re-read from snapshot [M] |
| 5 | Endpoints | holds, minor | CoreWeave int4 0.60/3.00; Inceptron int4 0.63/3.50; SiliconFlow fp8 0.859/3.80; Alibaba fp8 max out 16384; Moonshot 0.95/4.00 unknown quant; second Moonshot row 1.9/8.0 (2x). "Highspeed" label not checked. Live API [M] |
| 6 | Moonshot K2.6 self-report | partly unconfirmed | SWE-Pro 58.6, TB2.0 66.7, SWE-agent adaptation, 10-run avg confirmed. SWE-bench Verified 80.2 NOT seen in fetched blog table. Vals TB2.0 57.3 and LCB 86.77 hold. Vals SWE-bench: board 76.2 but model page says 74.5 (inconsistent) |
| 7 | AA K2.6 tokens | corrected | 160M reasoning tokens, index 54, tau2 Telecom 96% confirmed. "170M output" and "median 100M" NOT in article as fetched |
| 8 | Vals K2.7 LCB 82.05, VCB 47.21, CodeMig 25.39; Sonnet 5.5 VCB 80.88, CodeMig 86.88 | holds | Sonnet 5.5 page lists TB as "4.0" 64.14, not 2.1; do not mix |
