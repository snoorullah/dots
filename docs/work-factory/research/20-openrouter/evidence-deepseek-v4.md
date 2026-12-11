# Evidence: deepseek-v4 family (OpenRouter)

Date: 2026-12-08. Tags: [M] measured now, [V] vendor/benchmark-published, [S] docs/model card, [U] unverified/inferred.
LB = load_bearing for a ranking decision.

---

## 0. TL;DR

1. **Test `deepseek/deepseek-v4.1-flash-1017`, not `v4.1-flash`.** [M][S] Sep snapshot is flagged deprecated by Artificial Analysis. 1017 is the newer checkpoint, and the only one with independent agent-session data.
2. **`v4.1-flash` family has no independent SWE-bench Verified number.** Headline numbers (DeepSWE 74.2, TB 90.6) are DeepSeek's own. Two hands-on tests found it weaker than those numbers imply.
3. **Only independent coding datapoint:** Arena agent-code, 1017 Max = 1123, Sonnet 5 (High) = 1122. Ties within error (+-8). [V-indep]
4. **`v4-pro-0813`: expensive output, no clear win over Flash.** AA index 36 vs Flash 39, $0.67 vs $0.27 per index task. DeepSeek itself redirects Pro traffic to Flash.
5. **Provider choice matters.** First-party tool-calling beat hosts by 5 to 23 points on tau-bench (Flash 0731 snapshot). Pin providers.

> Rank `v4.1-flash-1017` first for the $5 test. `v4-pro-0813` only as a control.

---

## 1. Catalog facts [M]

Source: `/tmp/.../scratchpad/or-models.json` and `GET https://openrouter.ai/api/v1/models/{id}/endpoints`, both fetched 2026-12-08.

| Model | Listed in/out $/M | Context | Endpoints | Quant mix |
|---|---|---|---|---|
| `deepseek/deepseek-v4.1-flash` | 0.05 / 0.48 | 1,048,576 | 33 | fp8 16, unknown 14, mxfp4 2, fp4 1 |
| `deepseek/deepseek-v4.1-flash-1017` | 0.02 / 0.20 | 1,048,576 | not pulled | n/a |
| `deepseek/deepseek-v4-pro-0813` | 0.27 / 4.40 | 1,048,576 | 19 | fp8 10, unknown 5, fp4 2, mxfp4 2 |
| `anthropic/claude-sonnet-5.5` (baseline) | 2.00 / 10.00 | n/a | n/a | n/a |
| `anthropic/claude-sonnet-5` (baseline) | 2.00 / 10.00 | n/a | n/a | n/a |

Listed price is the cheapest endpoint, not a typical one. Tools, `reasoning_effort`, `include_reasoning`, `tool_choice` supported on all three. [M] LB

Endpoint spread (per M in/out, [M]):

| Model | Cheapest | Typical | Highest |
|---|---|---|---|
| v4.1-flash | Baidu fp8 0.050 / 0.199 | Fireworks, Together, Parasail 0.30 / 1.20 | Crusoe fast 0.58 / 2.40 |
| v4.1-flash | Wafer mxfp4 0.05 / 0.48 | DeepInfra fp8 0.14 / 0.42 | |
| v4-pro-0813 | Baidu fp8 0.269 / 0.808 | Parasail, Together, Nebius, DO 1.32 / 3.96 | Parasail fast 1.98 / 5.94 |
| v4-pro-0813 | DeepSeek first-party 0.66 / 1.98 | | |
| v4-pro-0813 | Relace fp4 0.242 / 4.40 | | |

Notes:
- Output price on Pro varies 5x by host, Relace/Wafer keep output at ~4.3 to 4.4. [M]
- Cache-read price varies 100x on Flash (0.000000000996 to 0.00000003 per token). Agent loops are cache-heavy, so this dominates real cost. [M] LB
- OR lists Baidu Flash at 100% uptime, status 0. [M]

---

## 2. Version map (confusing, verify before benching)

| Date | Event | Source |
|---|---|---|
| 2026-07-31 | V4-Flash-0731 | OR id `deepseek/deepseek-v4-flash-0731` [M] |
| 2026-08-13 | V4-Pro-0813 GA, MIT | https://www.fonearena.com/blog/489559/deepseek-v4-pro-features.html (2026-08-14) [S] |
| 2026-09-10 | V4.1-Flash (552B MoE, 8B/16B active, 1M ctx) | https://api-docs.deepseek.com/news/news260910 [S] |
| 2026-09-14 | DeepSeek routes all `deepseek-v4-pro` API calls to V4.1-Flash "until V4.1-Pro launches" | same [S] |
| 2026-10-17 | V4.1-Flash-1017 checkpoint | https://braindetox.kr/en/posts/deepseek_v4_1_flash_1017_update_2026.html [S] |

- AA page for V4.1-Flash states it "remains deprecated; DeepSeek recommends V4.1 Flash 1017". https://artificialanalysis.ai/models/deepseek-v4-1-flash [V-indep, 2026-12]
- Consequence: the first-party Pro endpoint on OR may be a Flash alias in effect. [U] Check `deepseek` provider output on a probe before trusting it as "Pro". LB

---

## 3. Coding quality evidence

### 3a. Vendor-published (treat as upper bound)

| Claim | Model | Value | Scaffold | Date | Tag | Source |
|---|---|---|---|---|---|---|
| DeepSWE v1.1 | V4.1-Flash | 74.2 (vs Opus 5 74.0, GPT-5.6 Sol 73.0) | not stated | 2026-09-10 | [V] | https://thenextweb.com/news/deepseek-v4-1-flash-launch-v4-pro-retired-price-cut |
| DeepSWE v1.1 | 1017 | 77.0 | not stated | 2026-10-17 | [V] | https://braindetox.kr/en/posts/deepseek_v4_1_flash_1017_update_2026.html |
| Terminal-Bench 4.0 | V4.1-Flash -> 1017 | 31.2 -> 42.3 | not stated | 2026-10-17 | [V] | same |
| Terminal-Bench 2.1 | V4.1-Flash | 90.6 | not stated | 2026-09 | [V] | https://www.mindstudio.ai/blog/deepseek-v4-1-flash-benchmarks/ (via search snippet) |
| Terminal-Bench 3.0 | V4.1-Flash | 30.0 | not stated | 2026-09 | [V] | same |
| ProgramBench | V4.1-Flash -> 1017 | 20.3 -> 29.1 (Opus 5: 37.0) | not stated | 2026-10 | [V] | TNW + braindetox |
| NL2Repo | V4.1-Flash -> 1017 | 65.4 -> 68.2 | not stated | 2026-10 | [V] | braindetox |
| DeepSWE | V4-Pro-0813 | 62.7 (preview 12.8) | not stated | 2026-08-14 | [V] | fonearena |
| Terminal-Bench 2.1 | V4-Pro-0813 | 87.9 | not stated | 2026-08-14 | [V] | fonearena |
| SWE-bench Verified | V4-Pro-0813 | 95.2 (Kimi K3 92.6, "Fable 5" 85.4), 500 tasks | DeepSeek Harness (dsh) per Fireworks | 2026-08-26 | [V] provider blog | https://fireworks.ai/blog/deepseek-v4-pro-vs-fable-5-benchmarks |
| Cost per solved SWE-bench task | V4-Pro-0813 on Fireworks | $0.309 vs Fable 5 $0.808 | same | 2026-08-26 | [V] | same |

Warnings:
- No scaffold named for DeepSWE or TB numbers. Not comparable to our Claude Code runs. [U]
- TB 2.1, 3.0, 4.0 are different benchmarks. Do not mix. A 90.6 on 2.1 and a 42.3 on 4.0 are not a contradiction. [S] https://codingfleet.com/blog/terminal-bench-leaderboard-2026/
- Fireworks 95.2 SWE-bench Verified is a host selling the model and uses DeepSeek's own harness. Verified is likely saturated. [U] Do not use for ranking.
- Source conflict on TB 4.0 leader: codingfleet says Fable 5.1 57.9, other search result says Sonnet 5.5 70.6 (2026-11-24). Unresolved. [U]

### 3b. Independent

| Evidence | Model | Result | Date | Tag | Source |
|---|---|---|---|---|---|
| Arena agent-code Coding Index (39,832 real Agent Mode sessions) | V4.1-Flash-1017 Max | 1123 +-8, rank 35/78. Sonnet 5 (High) 1122 rank 36. GPT-6 Luna Max 1123 rank 34. | 2026-12-04 | [V-indep] | https://arena.ai/leaderboard/agent/code/models/deepseek-v4.1-flash-20261017-max-wzul |
| Same board | Sonnet 5.5 (Max) | 1306 rank 5. Opus 5.5 Max 1381 rank 2. | 2026-12-04 | [V-indep] | https://arena.ai/leaderboard/agent/code |
| Same board, 1017 signal ranks | | Task completion #40, Bash reliability #42, Steerability #33 | 2026-12-04 | [V-indep] | model page above |
| Artificial Analysis Intelligence Index | V4.1-Flash (Max) 39 or 40. V4-Pro-0813 36. | 2026-10-02 | [V-indep] | https://www.deeplearning.ai/the-batch/deepseeks-flash-leapfrogs-pro-again |
| AA Terminal-Bench 4.1 | V4.1-Flash | 28.3% | 2026-12 | [V-indep] | https://artificialanalysis.ai/models/deepseek-v4-1-flash |
| AA SciCode | V4.1-Flash | 51.9% | 2026-12 | [V-indep] | same |
| AkitaOnRails Rails chat-app build (OpenCode) | Flash 0731: 90 pts, 88 min, $0.82, 44M tokens. Pro 0813: 91 pts, 82 min, $5.01. | 2026-08-22 | [V-indep, single task] | https://akitaonrails.com/en/2026/08/22/llm-benchmarks-the-latest-deepseek-v4-stop-asking/ |
| Same | Sonnet 5, Opus 5, Kimi K3: 95. Fable 5: 96. GLM 5.3: 94 (19.4M tokens, $2.59). | | | | |
| MindStudio hands-on, Pro-0813 | 61/80 (76.25%) on 8 prompts incl. long-horizon agent 10/10 | 2026-08-13 | [V-indep, tiny] | https://www.mindstudio.ai/blog/deepseek-v4-pro-0813-benchmark-review |
| MindStudio hands-on, V4.1-Flash | SVG visibly worse, Rubik's cube sim broke on scramble, despite Deep SWE 74 | 2026-09-12 | [V-indep, anecdote] | https://www.mindstudio.ai/blog/deepseek-v4-1-flash-benchmarks/ |

Reading:
- **Arena says 1017 is Sonnet 5 tier on aggregate, 183 Elo below Sonnet 5.5 (Max).** [M-derived: 1306 - 1123]. LB
- Arena Elo gap does not map to a 5% pass-rate gap. The 5% quality bar needs our own gates. [U]
- Akita: Flash 0731 scored 5 pts below Sonnet 5 on one task. Flash scores 90 vs Sonnet 95 = 5.3% lower. Borderline on the 5% bar. [M-derived] LB

### 3c. Not found

| Item | Status |
|---|---|
| SWE-bench Verified on swebench.com leaderboard for either model | not found [U] |
| Aider polyglot for either model | not found [U] |
| BFCL for either model | not found [U] |
| tau-bench for V4.1-Flash on first-party | only via provider-variance study (3e) |
| LiveCodeBench Pro / LiveBench: "V4.1 Flash first of 58 / tops Python 90 vs Opus 5 max 75" | secondary summary only, original page not fetched [U] https://buttondown.com/theaggregate/archive/deepseek-v41-flash-is-the-best-open-weights-model/ |

---

## 4. Verbosity and token cost

| Metric | Model | Value | Date | Tag | Source |
|---|---|---|---|---|---|
| Output tokens per AA Intelligence Index task | V4.1-Flash Max | ~89k ("one of the most verbose"), 250M total output | 2026-12 | [V-indep] | AA via search snippet, not fetched in full |
| Cost per AA index task | V4.1-Flash 0.27, V4-Pro-0813 0.67 | 2026-10-02 | [V-indep] | deeplearning.ai batch link above |
| Time per AA index task | Flash 4.9 min, Pro 8.7 min | same | [V-indep] | same |
| Output tokens per real agent task | 1017 Max | 174.6K median | 2026-12-04 | [V-indep] | arena model page |
| Cost per real agent task | 1017 Max | $0.28 median, 15.5 min | 2026-12-04 | [V-indep] | same |
| Cost per Arena agent task, top 15 | $2.03 to $26.30 | 2026-12-04 | [V-indep] | https://arena.ai/leaderboard/agent/code |
| Tokens, Rails build | Flash 0731 44M tokens vs GLM 5.3 19.4M | 2026-08-22 | [V-indep] | akitaonrails link |
| OpenCode Flash vs Pro | Flash better but used more tokens, bills nearly equal | 2026-09 | [V-indep, snippet only] | https://thenewstack.io/deepseek-flash-pro-benchmark/ (article body not retrievable) |
| 1017 "shorter outputs, faster" | no number published | 2026-10-17 | [V] | braindetox, technode |

Reading:
- Flash reasons a lot. Max effort is verbose. Use `reasoning_effort` low or medium in the bench and record tokens. [S] LB
- Cost per task of $0.28 vs Sonnet 5.5 Max cost not retrieved (Arena row not rendered). Compute from our own runs.jsonl. [U]
- Rough bound [M-derived]: Flash-1017 at 175k out tokens x $0.20/M = $0.035 output, input and cache dominate the rest. At Sonnet 5.5 $10/M the same 175k out = $1.75. Gap is order of 10x to 50x per task if token counts were equal. [U on equal tokens]

---

## 5. Provider quality on OpenRouter

Study: M. Moustafa, "So you want to use OpenRouter?", 2026-09-07. Simon Willison amplified 2026-09-11.
- https://mmoustafa.com/blog/so-you-want-to-use-openrouter/
- https://mindpattern.ai/s/2026-09-12-same-model-weights-swing-20-points-across-openrouter-providers-and-a-pinned-fallback
- Snapshot: **V4-Flash-0731**, not V4.1. [S] Assume same hosts behave similarly, unproven for V4.1. [U]

| Metric | Best | Worst | Spread |
|---|---|---|---|
| GPQA Diamond | 90.2% DeepSeek first-party | 75.3% DigitalOcean | 14.9 pts |
| TAU-Bench Airline (tool calling) | 81.3% DeepSeek first-party | 58.4% DigitalOcean | 22.9 pts |

- ~20 providers, 32-day rolling window. [V-indep] LB
- Most hosts sit 5 to 7 pts below first-party on tool calling. Four fall off on knowledge. [V-indep] LB
- DigitalOcean, GMI Cloud, Mancer, Venice showed no change across reasoning effort. Suggests tokens not spent while charged. [V-indep]
- Declared quantization did not predict quality. fp4 hosts mid-pack. Top hosts declared nothing. [V-indep]
- Failure mode: HTTP 200 with null content. Validate response body, not status. [V-indep]
- Fix: `provider.only` pinned from `/endpoints`. [V-indep]

Plan implications:
- Do not use `quantizations` filter as a quality proxy. [V-indep]
- Do not default-route. Pin one fast fp8 host per run and record `provider` from the response. [U]
- Venice, DigitalOcean appear in OR endpoint lists for these models. [M] Avoid in bench.
- First-party `deepseek` endpoint exists only for Pro-0813 in the OR listing pulled, not for Flash. [M] Cheapest credible Flash candidates by price: Baidu fp8, Wafer mxfp4, DeepInfra fp8. Quality untested. [U]

---

## 6. Ranking-decision numbers (LB summary)

| # | Number | Tag |
|---|---|---|
| 1 | Flash-1017 Arena agent-code 1123 vs Sonnet 5 High 1122 vs Sonnet 5.5 Max 1306 | [V-indep] |
| 2 | Flash-1017 listed $0.02 / $0.20 per M vs Sonnet 5.5 $2 / $10 | [M] |
| 3 | Flash median agent task: $0.28, 174.6K output tokens, 15.5 min | [V-indep] |
| 4 | Pro-0813 AA index 36 at $0.67/task vs Flash 39 at $0.27/task | [V-indep] |
| 5 | Provider tool-calling spread 22.9 pts (tau-bench airline), most hosts 5 to 7 below first-party | [V-indep] |
| 6 | Arena Task completion rank #40, Bash reliability #42 of 78 for Flash-1017 | [V-indep] |
| 7 | Akita single-task: Flash 0731 90 vs Sonnet 5 95 (-5.3%) | [V-indep] |
| 8 | Cache-read price spread 30x on Flash hosts | [M] |

---

## 7. Gaps and next steps

1. Pull `/endpoints` for `deepseek/deepseek-v4.1-flash-1017`. [not done]
2. Fetch full AA pages for 1017 and Pro-0813 (404 on slug guesses). Get Coding Index and token-per-task rows.
3. Confirm what `deepseek` first-party serves under the Pro-0813 id (may alias Flash).
4. Bench Flash-1017 on model-bench 14 tasks at low and medium effort, one pinned fp8 host. Record tokens in/out, cost, `provider`.
5. Replicate tool-call probe across 3 hosts before trusting a cheap one.
6. Compare against Sonnet 5.5 (what Claude Code runs today), not Sonnet 5.

## 8. Source quality

- Fetched in full: DeepSeek API docs, TNW, fonearena, Fireworks blog, braindetox, mmoustafa, AkitaOnRails, arena model page, arena leaderboard (top 15 only), deeplearning.ai, mindstudio x3, codingfleet, AA Flash page.
- Search-snippet only: LiveBench/LiveCodeBench claims, AA 89k tokens/task, OpenCode Flash vs Pro token comparison.
- 403: SCMP x2. 404: AA Pro-0813, AA comparison slug.
- Several outlets are SEO blogs repeating DeepSeek figures. Weight them as [V].

---

## Check (adversarial, 2026-12-08)

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Flash $0.05/$0.48, 33 endpoints (fp8 16, unknown 14, mxfp4 2, fp4 1), 1,048,576 ctx | holds [M] | Re-fetched /endpoints: 33, counts identical. $0.05/$0.48 is the cheapest endpoint (Wafer); median host is ~$0.30/$1.20 [M]. ctx 1048576 |
| 2 | Flash-1017 $0.02/$0.20, separate id | holds [M] | Snapshot: `deepseek/deepseek-v4.1-flash-1017` 0.00000002/0.0000002. Distinct from `deepseek-v4.1-flash` |
| 3 | Pro-0813 $0.27/$4.40, 19 endpoints, first-party $0.66/$1.98, most hosts $1.32/$3.96 | corrected [M] | 19 endpoints ok. DeepSeek first-party $0.66/$1.98 ok. `$0.27/$4.40` matches NO single endpoint (Relace $0.242/$4.40, Wafer $0.77/$4.30): headline is a blend, do not cost from it. `$1.32/$3.96` is 7 of 19 (8 with CoreWeave $1.31): plurality, not "most" |
| 4 | Sonnet 5.5 and Sonnet 5 at $2/$10 | holds [M] | Both 0.000002/0.00001. Cache-read differs: 5.5 $0.10, 5 $0.20 |
| 5 | Flash cache-read spans 30x to 100x, dominates agent cost | refuted / corrected | Cross-host cache-read: min $0.000996/M (Baidu) to max $0.03/M (Google, Modal, Featherless, Wafer-0.018) = ~30x, not 100x [M]. Input:cache-read ratio per host is 2.8x (Wafer) to 50x (Baidu, Fireworks) [M]. "Dominates cost" is unmeasured [U] |
| 6 | AA flags V4.1-Flash (Sep) deprecated, recommends 1017 | holds [V] | Page banner: "This model is deprecated... DeepSeek V4.1 Flash 1017. We suggest considering it instead." Banner does not say "(Sep)" |
| 7 | Arena: 39,832 sessions, 2026-12-04, Flash-1017 Max 1123 +-8 #35/78, Sonnet 5 High 1122 #36, Sonnet 5.5 Max 1306 #5, completion #40, bash #42 | holds [V] | Model page + leaderboard fetched. Caveat: Arena lists Flash-1017 token price $0.15/$0.60, vs OR $0.02/$0.20: do not mix. Sonnet 5.5 Max P50 $9.43/task, 34.3 min |
| 8 | Flash-1017 median $0.28, 174.6K out tokens, 15.5 min | corrected [V] | Page: 175K tokens, 15.6 min (leaderboard-wide medians $1.44, 87.2K, 15.2 min). $0.28 holds. Flash uses ~2x median output tokens |

Other flags:
1. Arena "Pareto" and cost are model-vs-model session medians, not model-bench tasks. Treat as prior, not proof.
2. Arena 1123 vs 1122 is within +-8: Flash-1017 ties Sonnet 5 High, sits 183 below Sonnet 5.5 Max.
3. Arena cost to compare: Flash $0.28 vs Sonnet 5.5 $9.43 per median task [V].

Result: refuted=true on #5 (spread overstated). #3 and #8 need number fixes. #1,2,4,6,7 hold.
