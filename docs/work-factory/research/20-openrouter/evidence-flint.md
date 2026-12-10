# Evidence: Flint (recursive/flint-v1.1:free)
Written 2026-12-08. Tags: [M] measured now, [V] vendor-published, [S] doc/model card, [U] unverified.
LB = load_bearing for ranking.

## 0. Verdict
- Free, open-weight, Apache 2.0, tiny (2.5B active). Cost = $0 per token.
- ALL quality numbers are vendor-reported. No independent leaderboard row exists (as of 2026-12-03).
- Cannot yet claim "within 5% of Sonnet". Needs model-bench run. Free-tier = only candidate worth a $0 test.
- Reasoning is mandatory and long. Token cost is $0 but wall-clock cost is real.

## 1. Catalog facts (OpenRouter, public API)
| Fact | Value | Tag | LB | Source |
|---|---|---|---|---|
| id | recursive/flint-v1.1:free (slug flint-v1.1-20261202) | M | no | openrouter.ai/api/v1/models |
| price in/out | 0 / 0 | M | yes | same |
| context / max out | 262144 / 235929 | M | no | same |
| tools supported | yes (tool_choice none/auto/required/function) | M | yes | .../models/recursive/flint-v1.1:free/endpoints |
| reasoning | mandatory, cannot disable | M | yes | catalog `reasoning.mandatory=true` |
| providers | 1 only: Recursive, bf16 | M | yes | endpoints API |
| uptime 30m/5m/1d | 100 / 100 / 99.79% | M | no | endpoints API |
| throughput/latency | null (not reported) | M | no | endpoints API |
| open weight, HF id | RecursiveSI/flint-v1.1, Apache 2.0 | M/S | no | huggingface.co/RecursiveSI/flint-v1.1 |
| params | 39.8B total, ~2.5B active (MoE) | S | no | HF card |
| knowledge cutoff | 2026-06-01 | M | no | catalog |
| no public standard (paid) endpoint | "free" route served by Recursive itself | S | yes | openrouter.ai/recursive/flint-v1.1:free |
| EU in-region routing | not available | S | no | same |
| free-tier rate limits, data logging policy | not found | U | yes | none |

Note: free route logs/training policy unknown. Do not send private repo code until checked [U].

## 2. Benchmarks (all vendor-reported, Recursive model card, Dec 2 2026)
| Benchmark | v1.0 (Oct 21) | v1.1 (Dec 2) | Scaffold / note | Tag | LB |
|---|---|---|---|---|---|
| SWE-bench Verified | 74.2 | 76.6 | pass@1 avg of >=5 runs; temp 1.0, top-p 0.95, top-k 20 | V | yes |
| SWE-bench Pro v2 | 89.7 | 91.5 | mini-swe-agent, no internet. Vendor-defined; NOT Scale's SWE-Bench Pro. Scores look inflated | V | no |
| Terminal-Bench 2.1 | 54.9 | 64.5 | Terminus 2; web-retrieved solutions count as fail | V | yes |
| MCP-Atlas (filtered) | 44.2 | 66.8 | 407/500 subset, broken tasks removed | V | no |
| WideSearch (item F1) | 58.0 | 66.6 | - | V | no |
| IFEval | 95.1 (IFBench 89.2) | 96.2 | benchmark changed between cards | V | no |
| LiveCodeBench v6 | 80.3 | not published | dropped from 1.1 card, no reason given | V | yes |
| Aider polyglot | - | none found | - | U | yes |
| BFCL / tau-bench | - | none found | - | U | yes |

Sources:
- https://huggingface.co/RecursiveSI/flint-v1.1 (card, fetched 2026-12-08)
- https://www.orcarouter.ai/blog/flint-1-1-vs-flint-v1-0 (2026-12-03)
- https://tech-insider.org/flint-ai-coding-model-swe-bench-2026/ (2026-10-21, v1.0 scaffold)
- https://www.eesel.ai/blog/recursive-flint-review (updated 2026-11-24, v1.0 numbers)

### Comparison point (v1.0 BF16 vs Qwen3.8 27B dense, vendor-chosen) [V]
| Bench | Flint v1.0 | Qwen3.8 27B | Gap |
|---|---|---|---|
| Terminal-Bench 2.1 | 54.9 | 73.0 | -18.1 |
| SWE-bench Pro v2 | 89.7 | 94.9 | -5.2 |
| SWE-bench Verified | 74.2 | 75.6 | -1.4 |
| LiveCodeBench v6 | 80.3 | 90.3 | -10.0 |
Source: eesel.ai review above. Shows Flint is not frontier-level on terminal/algorithmic tasks.

### Claude Sonnet baseline
- No Sonnet number on same scaffold found in these sources [U].
- Do not compare 76.6 Verified to Sonnet from memory. Run model-bench.

## 3. Independence check
| Check | Result | Tag | LB | Source |
|---|---|---|---|---|
| Independent eval exists | None as of 2026-12-03 | S | yes | orcarouter.ai/blog/flint-1-1-vs-flint-v1-0 |
| Artificial Analysis row | none (as of 2026-12-03) | S | yes | same; tech-insider (Oct) |
| Wired hands-on (v1.0) | "nailed coding requests every time" on small programs; needs "more guidance" than paid assistants | S | no | techcrunch.com/2026/10/21/recursive-launches-flint-a-laptop-coding-model-it-says-was-largely-built-by-AI/ |
| MindStudio hands-on (v1.1) | bug fix correct after ~30 min of reasoning; SQL migration good; made a factual Databricks error; creative-coding task failed | S | yes | mindstudio.ai/blog/flint-1-1-coding-model-hands-on/ (2026-12-03) |

## 4. Tool calling in real coding agents
Vendor metric: share of replies with unexecutable tool call.
| Harness | v1.0 | v1.1 | Tag | LB |
|---|---|---|---|---|
| Claude Code | 78.0% | 0.1% | V | yes |
| Cline | 32.2% | 0.1% | V | yes |
| Codex | 21.2% | 0.4% | V | yes |
| Mini-SWE-Agent (default) | 0.1% | 0.0% | V | no |
| Mini-SWE-Agent (renamed args) | 75.7% | 0.1% | V | no |
| Pi | 0.2% | 0.1% | V | yes (model-bench uses pi) |
- 6-harness avg solve rate (200 tasks each): v1.0 81.6% -> v1.1 92.0% [V] (orcarouter blog). Task set is vendor's own; unknown difficulty. LB.
- Claude Code solved tasks 67.0% -> 93.5% [V] (pasqualepillitteri.it/en/news/38714/..., 2026-12)
- One report: orcarouter page lists Pi solve rate 92.0 -> 91.0 (slight regression) [V]; inconsistent with the other table, treat as [U].
- "17.74% tool call error rate" on OpenRouter free endpoint [U]: from eesel.ai review dated Nov 24, i.e. v1.0 era. Stale for v1.1.
- Tool-call fix is the claim to verify first: run model-bench with pi on v1.1. Cheap, free.

## 5. Verbosity and reasoning overhead
| Fact | Tag | LB | Source |
|---|---|---|---|
| Reasoning always on; cannot disable | M/S | yes | catalog + eesel |
| Vendor wants >=32,768 output tokens incl. reasoning on hard problems; OpenCode guide says 65,536 | S | yes | HF card; eesel |
| Low max_tokens truncates mid-thought | S | yes | eesel.ai |
| Observed ~30 min reasoning on one bug fix | S | yes | mindstudio hands-on |
| Tokens per solved task, any independent measure | none found | U | yes | - |
| OR P50 throughput 111 tok/s (v1.0 era) | S | no | eesel.ai |
- Implication: at $0 the token count matters only for time and rate limits.
- Measure tokens/task from model-bench runs.jsonl. Compare with Sonnet's tokens/task.

## 6. Provider and quantization differences on OpenRouter
- Only one provider endpoint: Recursive, bf16 [M]. No quantized-provider variance risk on the :free route.
- Quality drop under simulated NVFP4 (relevant only if self-hosted or a paid provider appears):
  | | BF16 | NVFP4 | Loss |
  |---|---|---|---|
  | v1.1 | 92.0 | 90.8 | -1.2 |
  | v1.0 | 81.6 | 78.2 | -3.4 |
  [V] simulated in BF16, not real hardware. HF card via goremy.ai/blog/articles/recursive-flint-1-1-coding-model-local-benchmarks
- If a paid endpoint appears, re-check `quantization` field per provider before routing [U].
- No standard paid endpoint now, so no price to compare.

## 7. Risks
1. All numbers vendor-run; "Pro v2" is vendor-defined and not comparable to public SWE-bench Pro.
2. Model is 12 days old at v1.1. Free route may be rate limited, withdrawn, or turned paid without notice.
3. Data policy of free route unknown.
4. Needs "more guidance" than larger models (Wired, vendor-neutral-ish).
5. 2.5B active params: expect weaker on multi-file reasoning and terminal tasks (T-Bench gap vs 27B dense).

## 8. Recommended test (free)
1. Run model-bench 14 tasks via pi on recursive/flint-v1.1:free, 3 repeats. Cost $0.
2. Record pass rate, tokens in/out, wall time, tool-call error count.
3. Compare to Sonnet and local 4090 runs. Gate: pass rate >= 95% of Sonnet's.
4. Pre-check: confirm free-route data policy before using any non-public code.
5. Use max_tokens >= 32768, temp 1.0, top-p 0.95, top-k 20.

## 9. Source list
| URL | Date |
|---|---|
| https://openrouter.ai/api/v1/models (snapshot) and .../endpoints | 2026-12-08 [M] |
| https://huggingface.co/RecursiveSI/flint-v1.1 | fetched 2026-12-08 |
| https://openrouter.ai/recursive/flint-v1.1:free | fetched 2026-12-08 |
| https://techcrunch.com/2026/10/21/recursive-launches-flint-a-laptop-coding-model-it-says-was-largely-built-by-AI/ | 2026-10-21 |
| https://tech-insider.org/flint-ai-coding-model-swe-bench-2026/ | 2026-10-21 |
| https://www.eesel.ai/blog/recursive-flint-review | upd. 2026-11-24 |
| https://www.mindstudio.ai/blog/flint-1-1-coding-model-hands-on/ | 2026-12-03 |
| https://www.orcarouter.ai/blog/flint-1-1-vs-flint-v1-0 | 2026-12-03 |
| https://www.orcarouter.ai/blog/recursive-flint-1-1-release | 2026-12 |
| https://pasqualepillitteri.it/en/news/38714/flint-1-1-local-coding-model-ollama-claude-code | 2026-12 |
| https://news.sulat.com/2026/12/03/recursive-flint-openrouter/ | 2026-12-03 |
| https://goremy.ai/blog/articles/recursive-flint-1-1-coding-model-local-benchmarks | 2026-12 |

## Check
Adversarial pass 2026-12-08. Sources re-fetched.
| # | Claim | Verdict | Note |
|---|---|---|---|
| 1 | 0/0, tools, Recursive bf16, uptime 1d 99.79% | holds [M] | endpoints JSON matches. reasoning mandatory confirmed on OR page (`mandatory_reasoning` true) |
| 2 | SWE-bench Verified 76.6 (v1.0 74.2), mean pass@1 over 5 attempts | holds [V] | HF card notes: mini-swe-agent, mean pass@1 over 5 attempts. 74.2 from orcarouter vs-v1.0 post |
| 3 | T-Bench 2.1 64.5 (v1.0 54.9) Terminus 2 | holds [V] | orcarouter + HF card |
| 3b | "trails Qwen3.8 27B (73.0) on v1.0" | REFUTED | No Qwen3.8 in either source. 73.0 = v1.0 Mini-SWE-Agent renamed-args solve rate. Drop it |
| 4 | Unexecutable rate v1.1: CC 0.1, Cline 0.1, Codex 0.4, Pi 0.1; six-harness 81.6 to 92.0 | holds [V] | 81.6 = v1.0 avg, 92.0 = v1.1 avg. Pi solve rate regressed 92.0 to 91.0. 200 tasks/harness, 1 attempt, lab-run |
| 5 | No independent eval / AA row as of 2026-12-03 | holds [S] | orcarouter: "Artificial Analysis still had no Flint row on 3 December 2026" |
| 6 | No Aider/BFCL/tau; LCB v6 (v1.0 80.3) dropped | holds [U] | orcarouter vs-v1.0: LCB v6 80.3 on v1.0, absent from 1.1 card. No Aider/BFCL/tau on HF card |
| 7 | >=32768 output tokens incl. reasoning; ~30 min bug fix | holds [S] | HF card: "At least 32768 tokens, including reasoning". MindStudio: ~30 min reasoning |
| 8 | Free-route data policy and rate limits not found | REFUTED (policy) | OR page JSON `dataPolicy`: training=false, trainingOpenRouter=false, retainsPrompts=true, canPublish=false, safetyRetention=false. Rate limit: page says "rate limited", no numbers; generic OR free-tier docs apply |
