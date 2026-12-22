# Evidence: qwen3-coder family (2026-12-08)

Tags: [M] measured now, [V] vendor/benchmark-published, [S] docs/model card, [U] unverified/inferred.
LB = load-bearing for a ranking decision.
Caveat: pages read via a summarising fetcher; numbers quoted from its extraction. Re-check LB rows against primary before spending.

---

## 0. TL;DR

1. **Best candidate: `qwen/qwen3-coder-next`** (80B/3B active, $0.12/$0.80 per M).
2. Vendor SWE-bench Verified 70.6-71.3, **below Claude Sonnet 4.5 on most scaffolds** (68.4-76.0).
3. Terminal-Bench 2.0: 34-36 vs Sonnet 4.5 52 (Terminus2). Gap is large.
4. Independent signal is weak/mixed: devs say "Haiku level", tool-call loops in Codex CLI.
5. `30b-a3b` is cheap but weaker (60.4 Verified, tiny AA coding numbers). Likely fails the 5% bar.
6. `qwen3-coder` 480B: no fresh agentic numbers found; fp4 single provider.
7. **No per-token or per-task token measurements found** for any of the three. Must be measured in model-bench.

> None of the three is shown to be within 5% of Sonnet. Worth a small test of coder-next only.

---

## 1. Catalog snapshot [M]

Source: `/tmp/claude-1001/-home-snoorullah/7a31ea56-1e86-4a9d-93bc-01ce041844bc/scratchpad/or-models.json` (2026-12-08), `https://openrouter.ai/api/v1/models/qwen/{slug}/endpoints` fetched 2026-12-08 13:27 UTC.

| Model | Ctx | $/M in | $/M out | $/M cache read | Providers (quant) | Tools param |
|---|---|---|---|---|---|---|
| `qwen/qwen3-coder-next` | 262144 | 0.12 | 0.80 | 0.07 | Parasail (bf16) only | yes |
| `qwen/qwen3-coder-30b-a3b-instruct` | 262144 | 0.07 | 0.28 | none | SiliconFlow (fp8), Amazon Bedrock (unknown) | yes |
| `qwen/qwen3-coder` (480B A35B) | 262144 | 0.30 | 1.00 | 0.10 | DeepInfra (fp4) only | yes |
| `qwen/qwen3-coder-flash` (out of scope, ref) | 1M | 0.195 | 0.975 | 0.039 | n/a | yes |

All endpoints uptime_last_30m 100, status 0 at fetch time. [M]

Quantization facts (LB):
- coder-next: **bf16, single provider**. No quantization risk, but single point of failure. [M]
- 480B: **fp4 only**. Quality risk, no alternative. [M]
- 30B: fp8 at SiliconFlow, Bedrock unspecified. [M]
- Cache read exists only for coder-next and 480B. Matters for agent loops (long repeated context). [M]
- Artificial Analysis lists coder-next at $0.31/$1.00 (its own provider median). Use the OR price, not this. [V] https://artificialanalysis.ai/models/qwen3-coder-next

---

## 2. SWE-bench (agentic issue resolution)

### 2.1 qwen3-coder-next, vendor tech report, 2026-02-28 [V] LB
Source: https://arxiv.org/html/2603.00729 (arXiv 2603.00729, Qwen team, own eval, max 300 turns)

| Model | SWE-Agent | MiniSWE-Agent | OpenHands |
|---|---|---|---|
| **Qwen3-Coder-Next** | 70.6 | 71.1 | 71.3 |
| Claude Sonnet 4.5 | 76.0 | 68.4 | 74.6 |
| Claude Opus 4.5 | 78.2 | 77.8 | 79.0 |
| DeepSeek-V3.2 | 70.2 | 67.2 | 72.6 |
| GLM-4.7 | 74.2 | 70.4 | 70.6 |
| MiniMax-M2.1 | 74.8 | 70.4 | 71.0 |

Read: parity with Sonnet 4.5 only on MiniSWE-Agent (bash-only). 5.4 pts behind on SWE-Agent, 3.3 behind on OpenHands.
Our baseline is Sonnet in Claude Code, not these scaffolds. [U]

| Model | Multilingual | Pro (SWE-Agent) | Pro (MiniSWE) |
|---|---|---|---|
| Qwen3-Coder-Next | 62.8 | 42.7 | 38.7 |
| Claude Sonnet 4.5 | 67.2 | 50.5 | 43.0 |
| Claude Opus 4.5 | 71.7 | 51.6 | 50.2 |

Pro (harder, less contaminated): 7.8 pts behind Sonnet on SWE-Agent. [V] LB
Same numbers on HF card: Verified 70.6, Multilingual 64.3 (card) vs 62.8 (report), Pro 44.3, TB2.0 36.2. Card and report disagree slightly. [S] https://huggingface.co/Qwen/Qwen3-Coder-Next

### 2.2 Independent
| Source | Result | Date | Tag |
|---|---|---|---|
| SWE-rebench (decontaminated rolling), via aggregator | 54.4%, rank 20/29 | 2026-05-06 | [V] LB, aggregator only |

Source: https://benchmarklist.com/models/qwen-qwen3-coder-next/ (not the primary SWE-rebench page; verify before relying).
No bash-only rows for any qwen3-coder model found on swebench.com (page truncated). [U] https://www.swebench.com/

### 2.3 qwen3-coder-30b-a3b-instruct
| Result | Source | Date | Tag |
|---|---|---|---|
| Verified 60.4 (rank #12/20 open, #75/162 all) | https://llmrun.dev/model/qwen-qwen3-coder-30b-a3b-instruct/benchmarks (cites swebench.com) | 2025-09 | [V] LB |
| Lite 49.7 | same | 2025-09 | [V] |
| Base 30B Verified 51.6, Multilingual 33.5, Pro 28.4 (their scaffold) | https://arxiv.org/html/2606.16038 (Open-SWE-Traces) | 2026 | [V] |

Scaffold for the 60.4 not stated by the source. [U]
The 51.6 vs 60.4 gap shows scaffold sensitivity of about 9 pts. Treat 30B as 50-60 range. [U]
Fine-tunes (61.7 etc.) are not the OR model. Ignore.

### 2.4 qwen3-coder 480B
- Release 2025-07-22; vendor says "comparable to Claude Sonnet 4", SOTA open on Verified. No number extracted from the blog page. [V] https://qwenlm.github.io/blog/qwen3-coder/
- Nebius: 480B on OpenHands v0.54.0, 100-turn cap, **avg 64.3 turns per trajectory**; 67,074 trajectories, 32,161 successful (**47.9% success** on their SWE-gym-style task set, not Verified). 2025-12-23. [V] https://nebius.com/blog/posts/openhands-trajectories-with-qwen3-coder-480b
- Prior knowledge: Verified ~67 (500 turns ~69.6) at launch. [U] not re-verified this session.

---

## 3. Terminal-Bench

### 3.1 Vendor, TB 2.0, qwen3-coder-next [V] LB
Source: https://arxiv.org/html/2603.00729 (2026-02-28)

| Model | Terminus2-xml | Terminus2-json | Claude Code | Qwen Code |
|---|---|---|---|---|
| Qwen3-Coder-Next | 34.2 | 36.2 | 30.9 | 25.8 |
| Claude Sonnet 4.5 | 51.7 | 51.7 | 41.6 | 37.1 |
| Claude Opus 4.5 | 58.4 | 57.3 | 53.9 | 51.7 |
| GLM-4.7 | 44.9 | 37.1 | n/a | 31.5 |

**Gap vs Sonnet 4.5 in Claude Code scaffold: 10.7 pts (about 26% relative).** Fails the 5% bar by far. [V] LB

### 3.2 Independent (Artificial Analysis, via aggregator)
| Model | Terminal-Bench Hard | Date | Tag |
|---|---|---|---|
| qwen3-coder-next | 18.2% (rank 116/326) | 2026-06-10 | [V] LB |
| qwen3-coder 480B | 18.9% | AA page, undated | [V] |
| qwen3-coder-30b | 15.2% | AA page, undated | [V] |

Terminal-Bench 2.1: coder-next 38.2% (rank 105/198), 2026-07-21. [V] via https://benchmarklist.com/models/qwen-qwen3-coder-next/
Sources: https://artificialanalysis.ai/models/qwen3-coder-next, .../qwen3-coder-30b-a3b-instruct, .../qwen3-coder-480b-a35b-instruct

---

## 4. Aider polyglot, LiveCodeBench, SciCode

| Benchmark | Model | Result | Source | Tag |
|---|---|---|---|---|
| Aider polyglot | all three | **no row found** on official board | https://aider.chat/docs/leaderboards/ (only Qwen3 235B/32B) | [M] absence |
| LiveCodeBench | 480B | 58.5% | https://artificialanalysis.ai/models/qwen3-coder-480b-a35b-instruct | [V] |
| LiveCodeBench | 30B | 40.3% | https://artificialanalysis.ai/models/qwen3-coder-30b-a3b-instruct | [V] |
| LiveCodeBench | coder-next | not listed | AA | [V] |
| SciCode | coder-next | 36.2% | AA / benchmarklist, 2026-10-29 | [V] |

AA Intelligence Index coder-next: 21.11 (rank 150/325) 2026-07-21. [V] benchmarklist.
AA notes the 30B is deprecated and points to coder-next. [V]
LiveCodeBench is competitive-programming, weak proxy for our repo tasks. [U]

---

## 5. Tool calling

| Metric | Model | Result | Source | Date | Tag |
|---|---|---|---|---|---|
| tau2-Bench Telecom | coder-next | 79.5% (rank 96/337) | https://benchmarklist.com/models/qwen-qwen3-coder-next/ | 2026-06-10 | [V] LB |
| tau2-Bench Telecom | 480B | 43.6% | AA page | undated | [V] |
| tau2-Bench Telecom | 30B | 34.5% | AA page | undated | [V] |
| Tau3-Banking | coder-next | 5.4% (rank 151/185) | benchmarklist | 2026-10-18 | [V] |
| BFCL | any qwen3-coder | **no number found** | search; d-central page has none | n/a | [M] absence |

Read: strong on a simple telecom tool-use task, near-floor on harder banking. Mixed. [U]
Tool format: Qwen3-Coder uses its own XML-style call format and needs the dedicated parser (vLLM/SGLang `qwen3_coder`). OpenRouter handles it server-side, but harness compatibility is the risk. [S] https://github.com/QwenLM/Qwen3-Coder

---

## 6. Independent reports of real use

Source: HN thread https://news.ycombinator.com/item?id=46872706 (Feb 2026, anecdotes, local quants mostly). All [U].

| User | Claim |
|---|---|
| simonw | Codex CLI against it: "very unimpressed", stuck in `ls` loop on a create-file task |
| Aurornis | Falls short of Sonnet 4.5 claims; simple things wrong, needs poking, some thinking loops |
| cmrdporcupine | "more like Haiku level than Sonnet 4.5" |
| Computer0 | small models rarely call functions consistently |
| Kostic | "would not go below q8 if comparing to sonnet" |
| codazoda | XML (Claude Code/Codex) vs JSON tool-format mismatch in small models |

Caveat: mostly self-hosted quants, not OR bf16. Does not prove OR behaviour. [U]
Blog "cheapest credible coding agent API" (2026-06-02): re-states vendor numbers, "handles ~80% of targeted-change tasks", cost math only, no measurement. [U] https://dev.to/jovan_chan_9500711396d4e6/qwen3-coder-next-review-2026-80b-params-3b-active-and-the-cheapest-credible-coding-agent-api-5h3j

---

## 7. Verbosity and token overhead

1. coder-next is **non-thinking only, emits no `<think>` blocks**. No reasoning-token surcharge. [S] https://huggingface.co/Qwen/Qwen3-Coder-Next LB
2. 30B-A3B Instruct is also non-thinking. [S] model card https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
3. Turns per task: Nebius 480B avg **64.3 turns** (OpenHands). Qwen eval cap 300 turns for coder-next. [V]
4. Usage estimate 50-150K input tokens per autonomous session (blog, derived). [U]
5. AA "cost to run index" / output-token counts: **not obtainable** from fetched pages. [M] absence
6. **No published tokens-per-solved-task for any of the three.** Gap to fill with model-bench `runs.jsonl` tokens in/out. [M] absence LB

Cost sketch, coder-next, 1M in (80% cached) + 100K out: 0.2*0.12 + 0.8*0.07 + 0.1*0.80 = $0.16. [U] arithmetic from section 1 prices.
Looping behaviour (section 6) inflates turns; a passing task at 3x turns erases the price edge. [U]

---

## 8. Per-provider quality on OpenRouter

| Model | Providers | Risk |
|---|---|---|
| coder-next | Parasail bf16 | none on quant; no failover |
| 30B | SiliconFlow fp8, Bedrock unknown | fp8 usually near-lossless; Bedrock unknown |
| 480B | DeepInfra fp4 | fp4 quality loss plausible; single provider |

No public per-provider quality comparison for these models found. [M] absence
Test plan hint: pin `provider.order` and `allow_fallbacks=false`; record provider in each run. [U]

---

## 9. Ranking inputs (load-bearing summary)

| Model | Verified | Pro | TB2.0 (CC scaffold) | $/M in/out | Verdict |
|---|---|---|---|---|---|
| coder-next | 70.6-71.3 [V] | 38.7-42.7 [V] | 30.9 [V] | 0.12/0.80 | test first; expect >5% gap on terminal/long tasks |
| 480B | ~67 [U] | n/a | AA TBH 18.9 [V] | 0.30/1.00 | skip unless coder-next passes and more headroom needed; fp4 |
| 30B-A3B | 60.4 [V] | 28.4 (base) [V] | AA TBH 15.2 [V] | 0.07/0.28 | cheapest; probably fails quality bar; local 4090 already runs it free |
| Sonnet 4.5 (ref) | 68.4-76.0 [V] | 43.0-50.5 [V] | 41.6 [V] | n/a | baseline |

Note: the local `qwen3-coder:30b` is already benched on the 4090 at $0; the OR 30B adds only hosted speed. [U] Its OR price edge is irrelevant if local passes the same tasks.

---

## 10. Gaps and next evidence

1. Run coder-next on the 14 model-bench tasks via OR (est. well under $1; sketch above), 3 runs each, pinned provider. Record tokens in/out and turns.
2. Compare pass rate with Sonnet baseline from `~/.local/state/model-bench/runs.jsonl`.
3. Verify SWE-rebench 54.4 on the primary site.
4. Check BFCL v4 board directly for Qwen3-Coder rows.
5. Stop rule: if coder-next passes fewer than baseline minus 5% on first 14, drop family.

## Check (adversarial, 2026-12-08)

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | coder-next $0.12/$0.80, cache $0.07, Parasail bf16, 262144 | holds [M] | endpoints API refetched |
| 2 | 480B DeepInfra fp4 only; 30B SiliconFlow fp8 + Bedrock unknown | holds [M] | endpoints API refetched (480B $0.30/$1.00; 30B $0.07/$0.28 and $0.15/$0.60) |
| 3 | SWE-bench Verified 70.6/71.1/71.3 vs Sonnet 4.5 76.0/68.4/74.6 | holds [V] | arxiv 2603.00729 Table 3; paper is Qwen team's own (vendor, not independent) |
| 4 | Terminal-Bench 2.0 Claude Code 30.9 vs 41.6; Terminus2 34-36 vs 51.7 | REFUTED | Qwen Claude Code = 25.8 (30.9 is Terminus2-json col); Terminus2-xml 36.2 vs 51.7. Sonnet CC cell read as 41.6 once, 37.1 once (fetch tool inconsistent): recheck PDF |
| 5 | SWE-bench Pro SWE-Agent 42.7 vs 50.5 | holds [V] | Table 4 |
| 6 | 30B SWE-bench Verified 60.4, Lite 49.7, 2025-09 | holds [V], weak | llmrun.dev aggregator, scaffold unstated, not primary |
| 7 | AA Terminal-Bench Hard 18.2 / 18.9 / 15.2 | holds [V] | AA pages for all three |
| 8 | SWE-rebench 54.4, rank 20/29, 2026-05-06 | holds [V], aggregator | benchmarklist.com (also shows $1.67/problem); primary swe-rebench.com not checked |
