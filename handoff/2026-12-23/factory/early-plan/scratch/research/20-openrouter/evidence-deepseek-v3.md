# Evidence: deepseek/deepseek-v3.2 (2026-12-08)

Tags: [M] measured now, [V] vendor/leaderboard-published, [S] docs/model card, [U] unverified.
`LB` = load_bearing for ranking.

> TL;DR: V3.2 matches Sonnet 4.5 on SWE-bench Verified in the same scaffold (70.0 vs 71.4) at ~0.68x the run cost.
> It trails on tool-use (tau2 80.3 vs 84.7) and on long multi-step builds.
> Provider choice matters more than quantization: avoid SiliconFlow/Featherless fp8 for tool calls.
> No data vs Sonnet 5.x (today's baseline). Gap must be closed by model-bench.

---

## 1. OpenRouter catalog [M]

Source: `GET https://openrouter.ai/api/v1/models` snapshot + `/models/deepseek/deepseek-v3.2/endpoints` (2026-12-08).

| Item | Value | LB |
|---|---|---|
| Price in/out per 1M | $0.28 / $0.42 | yes |
| Context | 163,840 | |
| Released on OR | 2025-12-01 (created 1764594642) | |
| Reasoning | `reasoning`, `include_reasoning` supported | |
| Tools | `tools`, `tool_choice`, `structured_outputs` | |
| `parallel_tool_calls` | NOT in model-level params | yes |

Newer DeepSeek on OR (other teams): v4-flash $0.09/$0.18, v4-pro, v4.1-flash $0.05/$0.48. V3.2 is no longer the cheapest DeepSeek.

## 1a. Endpoints [M]

| Provider | Quant | In / Out $/M | Cache read | Ctx | Max out | Uptime 1d |
|---|---|---|---|---|---|---|
| DeepInfra | fp4 | 0.26 / 0.38 | 0.13 | 164k | 147k | 99.4% |
| SiliconFlow | fp8 | 0.259 / 0.80 | 0.14 | 164k | 147k | 99.4% |
| Baidu | fp8 | 0.28 / 0.42 | 0.028 | 131k | 65k | 100% |
| Featherless | fp8 | 0.54 / 0.96 | 0.06 | 131k | 33k | 94.5% |

Baidu has the cheapest cached input (0.028). Baidu params omit `top_k`, `tools` listing, `frequency_penalty` (list shows no `tools`) [M]. Check before routing.
Only DeepInfra is fp4 (lowest precision). No fp16/bf16 endpoint listed [M].

---

## 2. Coding benchmarks

| Benchmark | V3.2 | Sonnet 4.5 | Scaffold | Date | Tag | Src | LB |
|---|---|---|---|---|---|---|---|
| SWE-bench Verified | 70.0 | 71.4 | mini-SWE-agent 2.0.0, bash-only, 1 attempt | 2026-02-17 | V | swebench.com leaderboards.json (fetched [M]) | yes |
| SWE-bench Verified | 60.0 | - | mini-SWE-agent 1.17.1 "Reasoner" | 2025-12-01 | V | same | |
| SWE-bench Verified | 73.1 | 77.2 | DeepSeek in-house (Claude Code/OpenHands mix) | 2025-12-01 | V | arXiv 2512.02556 | |
| SWE-bench Multilingual | 59.0 | 67.0 | mini-SWE-agent 2.0.0a0 | 2026-02-13 | V | swebench.com | yes |
| SWE-bench Multilingual | 70.2 | 68.0 | DeepSeek in-house | 2025-12-01 | V | arXiv | |
| Terminal-Bench 2.0 | 46.4 | 42.8 | Claude Code framework (per paper) | 2025-12-01 | V | arXiv | yes |
| Terminal-Bench Hard | 35.6 | - | AA harness | 2025-12 | V | artificialanalysis.ai | |
| Aider polyglot (V3.2-Exp Reasoner) | 74.2% ($1.30) | - | aider diff | 2025-10-03 | V | aider.chat leaderboards | yes |
| Aider polyglot (V3.2-Exp Chat) | 70.2% ($0.88) | Sonnet 4: 61.3 ($26.58) | aider diff | 2025-10-03 | V | same | |
| LiveCodeBench | 83.3 (AA: 86.2) | 64.0 | pass@1-COT | 2025-12 | V | arXiv / AA | |

Notes:
- Mini-SWE-agent same-scaffold gap is 1.4 pts (2% relative). Within 5% rule [V]. Single run, no CI.
- Cost field on that board, 500 tasks [V]: V3.2 high `223.9`, Sonnet 4.5 high `328.9`, Sonnet 4.5 (Sep) `279.2`. Units assumed USD [U].
- Multilingual gap is 8 pts on the independent board vs +2.2 in the paper. Vendor numbers are the optimistic ones.
- Aider entry is V3.2-**Exp**, not final V3.2. Weak proxy [U].
- Terminal-Bench 2.0 leaderboard page is JS-rendered; not independently confirmed [U].
- Sonnet baseline here is 4.5, not Sonnet 5.x. Gap vs Sonnet 5.5 is probably larger [U].

---

## 3. Tool calling

| Metric | V3.2 | Sonnet 4.5 | Tag | Src | LB |
|---|---|---|---|---|---|
| tau2-bench | 80.3 (Air 63.8 / Retail 81.1 / Telecom 96.2) | 84.7 | V | arXiv | yes |
| MCP-Universe | 45.9 | 46.5 | V | arXiv | |
| MCP-Mark | 38.0 | 33.3 | V | arXiv | |
| AA tau2 Telecom | 90.6 | - | V | artificialanalysis.ai | |
| BFCL v4 | not retrievable (JS table) | - | U | gorilla.cs.berkeley.edu | |

- OpenRouter Auto Exacto: V3.2 tool-call error rate down 16%; TauBench Airline 69% -> 74% [V], posted 2026-03-12, upd 2026-06-24. https://openrouter.ai/blog/announcements/auto-exacto/
- Implication: default (unrouted) provider selection loses ~5 pts on agentic tasks [V].
- Claude Code through OR to non-Anthropic backends (DeepSeek confirmed) gives HTTP 400 "insufficient tool messages following tool_calls" on three message shapes [V]. https://github.com/Alishahryar1/free-claude-code/issues/326 (date not captured) LB
- Roo-Code bug: "Deepseek 3.2 Error" https://github.com/RooCodeInc/Roo-Code/issues/9779 (not read in detail) [U]

---

## 4. Provider quality on OpenRouter

| Claim | Tag | Src | LB |
|---|---|---|---|
| V3.2 has 3 endpoints, tool-call error 0.05% best to 13.64% worst | V | dottxt index (via search summary; page itself not row-level) https://providers.dottxt.ai/ | yes |
| Typical model: worst provider 19-21x worse than best | V | dottxt | |
| Elevated errors: Featherless (fp8), SiliconFlow (fp8) | V | dottxt | yes |
| Best providers overall: Fireworks, KT, Friendli, Sail | V | dottxt | |
| Quantization alone has no measurable tool-call impact; parsers are the cause | V | OR Auto Exacto blog | yes |
| Data updates daily from 7d OR traffic | S | dottxt | |

- Fireworks and Amazon Bedrock appear on AA for V3.2 but not in the OR endpoint list today [M vs V]. Route via `provider.only` is limited to the 4 above.
- Action: pin `provider.order = [DeepInfra, Baidu]`, `allow_fallbacks=false`, and test both; verify DeepInfra fp4 on model-bench.

---

## 5. Verbosity and token overhead

| Claim | Tag | Src | LB |
|---|---|---|---|
| Paper: "token efficiency remains a challenge; typically longer trajectories" (applies to Speciale: Codeforces 42k vs GPT-5 29k tokens) | V | arXiv | |
| Fewer output tokens than K2-Thinking at similar score | V | arXiv | |
| AA Intelligence Index run: 63M output tokens (reasoning) | V | artificialanalysis.ai (page unclear) | |
| Composio test (Speciale, not V3.2): 8.4M tokens / ~$2 vs Sonnet 4.5 14M / $10; DeepSeek partial build, 1.45 h vs 50 min | V | https://dev.to/composiodev/deepseek-32-speciale-vs-claude-45-sonnet-for-agentic-coding-2m97 (single anecdote) | |
| mini-SWE-agent cost ratio 0.68x (223.9 / 328.9) | V | swebench.com | yes |
| Tokens per solved task: nobody has published | U | - | yes |

- Cost per solved task, same scaffold: V3.2 `223.9/350 = $0.64`; Sonnet 4.5 `328.9/357 = $0.92` [derived from V, units U]. Ratio 0.69.
- List price vs Sonnet ($3/$15 assumed) is ~11x lower input, ~36x lower output [S]. Run cost is only ~1.5x lower, so V3.2 uses many times more tokens/steps per task (magnitude unknown; cache effects) [U]. Cache discounts not known.
- Reasoning mode on OR: set `reasoning.enabled` explicitly; reasoning tokens are billed as output [U].

---

## 6. Gaps for model-bench

1. Same-harness pass rate on the 14 tasks vs Sonnet 5.x; record tokens in/out and steps.
2. Provider A/B: DeepInfra vs Baidu vs SiliconFlow, tool-call error and pass rate.
3. Reasoning on vs off.
4. Via pi agent (OpenAI-compatible), not Claude Code (400 errors above).
5. Compare against v4-flash at 0.09/0.18; V3.2 may be dominated.

Est. test cost: 14 tasks x 3 providers x ~1M tokens ~ $0.4-1.5 [U].

---

## Source index

| URL | Date | Read |
|---|---|---|
| https://arxiv.org/html/2512.02556 | 2025-12-01 | fetched summary |
| https://huggingface.co/deepseek-ai/DeepSeek-V3.2 | 2025-12-01 | partial |
| https://www.swebench.com/ (leaderboards.json) | 2026-02-17 | parsed raw |
| https://aider.chat/docs/leaderboards/ | 2025-10-03 | fetched |
| https://artificialanalysis.ai/models/deepseek-v3-2-reasoning | 2025-12 | partial/garbled |
| https://openrouter.ai/blog/announcements/auto-exacto/ | 2026-03-12 | fetched |
| https://providers.dottxt.ai/ | rolling | summary only |
| https://dev.to/composiodev/... | 2025-12 | fetched |
| https://openrouter.ai/api/v1/models/deepseek/deepseek-v3.2/endpoints | 2026-12-08 | measured |

---

## Check (adversarial, 2026-12-08)

| # | Claim | Verdict | Evidence / corrected value |
|---|---|---|---|
| 1 | OR $0.28/$0.42, ctx 163,840 | corrected | [M] Catalog `or-models.json` lists 0.28/0.42, ctx 163840 (model level). Endpoints API: Baidu 0.28/0.42 but ctx 131072; DeepInfra 0.26/0.38 ctx 163840; SiliconFlow 0.259/0.80 ctx 163840; Featherless 0.54/0.96 ctx 131072. Cheapest real route is DeepInfra fp4 0.26/0.38. Cached input 0.028 in catalog. |
| 2 | Endpoints DeepInfra fp4, SiliconFlow fp8, Baidu fp8, Featherless fp8 | holds | [M] endpoints API returned exactly these four; no fp16/bf16. |
| 3 | SWE Verified mini-SWE 2.0.0: V3.2 (high) 70.0 vs Sonnet 4.5 (high) 71.4, 2026-02-17 | holds | [V] leaderboards.json (raw, github swe-bench.github.io). Same-date, Mini 2.0.0. |
| 4 | Cost 223.9 vs 328.9 (~0.68x) | holds, units unverified | [V] 223.92 vs 328.95 = 0.68x. JSON has no unit label; USD/500 tasks still [U]. |
| 5 | Multilingual 59.0 vs 67.0 (2026-02-13) | holds | [V] leaderboards.json; Mini 2.0.0a0. Cost 115.1 vs 200.9 (0.57x). |
| 6 | Paper: SWE 73.1 vs 77.2; TB2 46.4 vs 42.8; tau2 80.3 vs 84.7; LCB 83.3 vs 64.0 | holds, caveats | [V] all numbers match arXiv 2512.02556 table (Sonnet column 77.2/42.8/84.7/64.0). Vendor self-report, not independent. SWE 73.1 is DeepSeek internal framework. TB2 46.4 used Claude Code framework only for thinking mode (Terminus non-thinking: 39.3), Sonnet 42.8 harness not stated here. LCB 64.0 Sonnet is non-comparable (thinking vs not). |
| 7 | Auto Exacto: V3.2 tool errors -16%, TauBench 69 to 74%; quantization no measurable impact, parsers cause | holds | [V] blog text matches ("dropped by 16%", "69% to 74%", "haven't seen a measurable impact ... from quantization alone"). OR is the vendor; page dated Mar 2026 (benchmark since 10 Mar). |
| 8 | dottxt: 0.05% best to 13.64% worst, 3 endpoints; Featherless and SiliconFlow elevated | REFUTED | [M] https://providers.dottxt.ai/m/deepseek/deepseek-v3.2.md (updated 2026-12-08, 7-day window 12-01..12-08): DeepInfra fp4 0.07%, SiliconFlow fp8 1.63%, Featherless fp8 23.20%. Index page: best 0.07% worst 23.20%. Valid until 2026-12-10, rolling. Baidu not in tool-call table (only structured outputs: 2.94% broken; Featherless 45.90%). |

Net: claim 8 refuted (use 0.07% to 23.20%, rolling 7-day); claim 1 needs endpoint-level split. Others hold.
