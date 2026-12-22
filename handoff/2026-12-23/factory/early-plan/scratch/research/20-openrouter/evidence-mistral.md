# Evidence: mistral / codestral-2508
Date 2026-12-08. $0 spend, public endpoints only.
Tags: [M] measured, [V] vendor/benchmark, [S] stated in docs, [U] unverified.

## Verdict
> No public agentic-coding evidence exists for codestral-2508. It is a FIM/autocomplete-first model. Do not rank it as a worker without our own model-bench run.

---

## 1. Catalog facts (OpenRouter)
| Fact | Value | Tag | Source | LB |
|---|---|---|---|---|
| Price in/out per 1M | $0.30 / $0.90 | M | https://openrouter.ai/api/v1/models (snapshot 2026-12-08) | yes |
| Batch variant `:batch` | $0.15 / $0.45 | M | same | no |
| Context | 256000 | M | same | no |
| Max completion | 204800 | M | https://openrouter.ai/api/v1/models/mistralai/codestral-2508/endpoints | no |
| Endpoints | 1 (Mistral first-party) | M | same | yes |
| Quantization | `unknown` (single provider) | M | same | no |
| Uptime last 30m | 100 | M | same (point sample) | no |
| Params | tools, tool_choice, structured_outputs, response_format, prediction, seed | M | same | no |
| Reasoning params | none (non-reasoning model) | M | same | yes |
| Created | 2025-08-01 (age ~16 months) | M | same | no |

Provider quality diffs: not applicable. One endpoint, no third-party quantized hosts. [M]

---

## 2. Benchmarks asked for
| Benchmark | Codestral 2508 result | Tag | Source |
|---|---|---|---|
| SWE-bench Verified | none published | U | Mistral post lists only Devstral; https://mistral.ai/news/codestral-25-08 (2025-07-30) |
| Terminal-Bench | none found | U | searches 2026-12-08 |
| Aider polyglot | none for 2508. Codestral 25.01: 11.1%, $1.98, tested 2025-01-13 | V | https://aider.chat/docs/leaderboards/ (updated 2025-11-20) |
| LiveCodeBench | none found | U | searches 2026-12-08 |
| BFCL / tau-bench | none found | U | searches 2026-12-08 |

> Only proxy: Codestral 25.01 at 11.1% polyglot. Sonnet-class models score far higher. Treat 2508 as far below baseline. [U for 2508]

---

## 3. Other published numbers
| Metric | Value | Tag | Source |
|---|---|---|---|
| Accepted completions vs 2501 | +30% | V | https://mistral.ai/news/codestral-25-08 |
| Retained code after suggestion | +10% | V | same |
| Runaway generations | -50% | V | same |
| IF eval v8 | +5% | V | same |
| Avg MultiPL-E | +5% | V | same |
| Design Arena Elo | ~1065 (rank 322 of 37815) | V | https://benchmarklist.com/models/mistralai-codestral-2508/ |
| ALE-Bench | 137.78 | V | same |
| ObviousBench pass^3 | 41.0% | V | same |

Notes:
- Mistral's gains are FIM/completion UX metrics, not task-solve rates. [S]
- Design Arena is UI generation, not agentic repo work. [U]
- Third-party pages say it was "not designed" for autonomous bug fixing. Low-grade source. [U] https://devradar-dev.github.io/open-research/ai-tools/codestral

---

## 4. Mistral's own agentic line (the real candidates)
| Model | SWE-bench Verified | Price in/out | Tag | Source |
|---|---|---|---|---|
| Devstral Small 1.1 | 53.6% (OpenHands) | n/a | V | https://mistral.ai/news/codestral-25-08 (2025-07-30) |
| Devstral Medium | 61.6% | n/a | V | same |
| Devstral 2 (123B) | 72.2% | $0.40/$2.00 | V | https://mistral.ai/news/devstral-2-vibe-cli (2025-12-09) |
| Devstral Small 2 (24B) | 68.0% | $0.10/$0.30 | V | same |

- Cline quote: Devstral 2 tool-call success "on par with the best closed models". Vendor-relayed. [V]
- No `devstral*` id in the 2026-12-08 catalog snapshot. Not listed on OpenRouter now. [M]
- Newer mistral ids in catalog: `mistral-medium-3-5` ($1.50/$7.50, reasoning), `mistral-large-4-0` ($0.70/$2.10, 1M ctx, reasoning), `mistral-small-2603` ($0.15/$0.60, reasoning). No agentic evidence gathered here. [M]

---

## 5. Verbosity / tokens per solved task
No measurement found for codestral-2508. [U]
- Non-reasoning, so no hidden reasoning tokens. [M, no reasoning params]
- Output cost is 3x input. Verbosity unmeasured.

---

## 6. Recommendation for ranking
1. Do not spend test budget on codestral-2508 as a general worker.
2. Possible niche: FIM / `prediction` edits, cheap boilerplate. Test only if the factory has such a task class.
3. If a Mistral model is tested, prefer `mistral-small-2603` or `mistral-large-4-0` first. Both lack evidence here.
4. Cheapest valid test: 14 model-bench tasks, one pass. Est. cost under $0.50. [U]

## Gaps
- No independent leaderboard lists 2508 on SWE/Terminal/LCB/BFCL.
- GitLab eval issue has 2501 vs 2508 internal CSV, numbers not visible. https://gitlab.com/gitlab-org/code-creation/code-suggestions-model-evaluation-hub/-/issues/22

## Check
Adversarial pass 2026-12-08. Refetched sources [M].
| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | codestral-2508 $0.30/$0.90, ctx 256000, max 204800 | holds | endpoints API: 0.0000003 / 0.0000009, 256000, 204800 |
| 2 | One endpoint (Mistral), quant unknown | holds | endpoints list length 1; quantization "unknown". Note: a separate `:batch` model id exists in catalog |
| 3 | No public SWE/TB/LCB/BFCL for 2508 | holds (U) | codestral-25-08 page lists only FIM/academic benchmarks, no named ones; aider has 0 hits for 2508 |
| 4 | Aider Codestral 25.01 11.1% $1.98, 2025-01-13 | holds | aider leaderboard row, dir 2025-01-13-18-17-25--codestral-whole2; no 2508 row |
| 5 | Devstral 2 72.2%, Small 2 68.0%, $0.40/$2.00, $0.10/$0.30, 2025-12-09 | holds, with caveat | Mistral page confirms numbers+date. Scores are vendor-published [V]. Prices apply "after the free period" |
| 6 | No devstral* id in catalog snapshot | holds | grep devstral over or-models.json: 0 hits (471 models) |
