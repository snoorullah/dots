# 27 - Cheaper OpenRouter stand-ins for the three Claude tiers

Date: 2026-12-11. Facts only. `[V]` = vendor claim. `[I]` = independent leaderboard.
`[M]` = measured by us. `unknown` = not found.

---

## TL;DR

1. **Opus 5.5:** best stand-in is `openai/gpt-6.2-sol`. Half the per-token price, ~0.1x per task.
2. **Sonnet 5.5:** `moonshotai/kimi-k3.1-pro` ties it on Terminal-Bench 4.1 at 0.5x. It lags on index and FrontierCode.
3. **Haiku 5.5:** no model clearly beats it cheaper. `deepseek/deepseek-v4.1-flash-1017` is cheapest and we measured 14/14.
4. All picks are on the ZDR list. Pin the endpoint tag (see tables).
5. Bench plan below costs about $2.8 of the $4.36 left. Stage it; stop at the first gate failure.
6. **Budget picks (section 7):** Opus `openai/gpt-6.1-terra` (0.82x quality, 0.125-0.25x price). Sonnet `meta/muse-ember` (0.65x, 0.05x). Haiku `qwen/qwen4-35b-a3b` (0.68x, 0.3x; we measured 14/14).
7. Nothing real fits a 0.1-0.25x band for Haiku: it already costs $0.10/$0.50. Our bench only tests the easy band.

---

## 0. Reference prices (live, 2026-12-11)

Source: `https://openrouter.ai/api/v1/models`, `https://openrouter.ai/api/v1/endpoints/zdr`

| Claude model | best ZDR tag | $/M in | $/M out | ctx | tools |
|---|---|---|---|---|---|
| `anthropic/claude-opus-5.5` | `amazon-bedrock` | 4.00 | 20.00 | 1M | yes |
| `anthropic/claude-opus-5` (older) | `google-vertex/global` | 5.00 | 25.00 | 1M | yes |
| `anthropic/claude-sonnet-5.5` | `google-vertex/global` | 2.00 | 10.00 | 1M | yes |
| `anthropic/claude-haiku-5.5` | `google-vertex/global` | 0.10 | 0.50 | 1M | yes |

- Every Claude endpoint lists `web_search` $0.01. Our bench refuses that (stage0-results.md, Stage 1c).
- So **no Claude baseline was ever measured by us**. Fix needed before the bench plan (section 5).
- Haiku 5.5 is already near the floor. "Cheaper" there means fractions of a cent.

## 0b. Benchmarks used

| tag | benchmark | source |
|---|---|---|
| TB4.1-V | Terminal-Bench 4.1, mini-swe-agent, Vals [I], 2026-12-10 | `https://www.vals.ai/benchmarks/terminal-bench-4-1` |
| TB4.0-V | Terminal-Bench 4.0, Vals [I], 2026-12-08 | `https://www.vals.ai/benchmarks/terminal-bench-4` |
| AA-idx | Artificial Analysis Intelligence Index (Max effort) [I] | `https://artificialanalysis.ai/leaderboards/models` |
| AA-TB | AA Terminal-Bench 4.1 [I] | `https://artificialanalysis.ai/models/<slug>` |
| AA-FC | AA FrontierCode-AA 2.0 [I] | same AA model pages |

- AA pages carry no date, only release dates. Read as "current at 2026-12-11".
- Not used: SWE-bench Verified. Vals page (2026-09-01, `https://www.vals.ai/benchmarks/swebench`) has no 5.5 models.
  It is also saturated: `deepseek/deepseek-v4-pro-0813` 96.4 vs Opus 5 97.0, yet it scores 14.1 on TB4.0-V.
- Not found for any model: Aider polyglot, tau-bench, LiveCodeBench for the 5.5 Claudes. `unknown`.
- Vals "Terminal-Bench 4.0" and "4.1" disagree by ~1-2 pts for the same model. Treat gaps under ~3 pts as noise.

Claude scores on the same benchmarks:

| model | TB4.1-V | cost/test | AA-idx | AA-cost/task | AA-TB | AA-FC |
|---|---|---|---|---|---|---|
| Opus 5.5 | 62.12 | $13.48 | 59 | $10.04 | 59.1 | 46.9 |
| Sonnet 5.5 | 63.64 | $10.75 | 55 | $10.02 | 65.2 | 41.9 |
| Haiku 5.5 | 35.86 | $3.12 | 37 | $1.87 | 33.3 | 34.9 |

Sources: Vals TB4.1 page; AA pages `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`.

---

## 1. OPUS tier (ref: Opus 5.5, $4 / $20)

Gap = candidate minus Opus 5.5. Ratio = candidate / Opus 5.5.

| candidate | ZDR tag | $/M in/out | token ratio | per-task ratio | TB4.1-V (gap) | AA-idx (gap) | AA-FC (gap) | tools | ctx | our bench |
|---|---|---|---|---|---|---|---|---|---|---|
| `openai/gpt-6.2-sol` | `openai` | 2.00 / 10.00 | 0.50 | 0.08 (TB $1.13), 0.10 (AA $1.01) | 58.08 (-4.0); AA-TB 60.1 (+1.0) | 57 (-2) | 44.4 (-2.5) | yes | 1.05M | no |
| `moonshotai/kimi-k3.1-pro` | `primalabs/mxfp4` | 1.00 / 5.00 | 0.25 | 0.34 (TB $4.57), 0.37 (AA $3.68) | 64.14 (+2.0); AA-TB 68.2 (+9.1) | 47 (-12) | 25.5 (-21.4) | yes | 1.05M | no |
| `openai/gpt-6.1-sol` | `openai/flex` | 1.00 / 5.00 (std 2/10) | 0.25 | 0.13 (TB $1.72) | 55.56 (-6.6) | unknown | unknown | yes | 1.05M | no |
| `google/gemini-4-hydrogen` | `google-vertex/global` | 1.50 / 7.50 | 0.38 | 0.56 (TB $7.56) | 53.53 (-8.6) | unknown | unknown | yes | 1.05M | no |
| `qwen/qwen4-max` **NOT ZDR** | none on ZDR list | 1.425 / 4.275 | 0.36 / 0.21 | 0.29 (TB $3.90) | 49.49 (-12.6) | unknown | unknown | yes | 1M | no |

Sources: ZDR list for tags and prices; Vals TB4.1 for TB; AA pages `gpt-6-2-sol`, `kimi-k3-1-pro`, leaderboard for AA numbers.

Notes:
- `kimi-k3.1-pro` cheaper tags exist (`wafer/us` 0.253/8.10, `relace/fp4` 0.24/8.15) but the output price is higher. At 1/5, `primalabs/mxfp4` is the stable one. `fireworks/spot` also 1/5 but is a spot tier. Uptime 1d: 97-98%.
- Kimi AA times: 37 min per index task, 32 tok/s [I]. Slow.
- `gpt-6.1-sol` on `openai/flex` is a discounted tier. Rate-limit behaviour `unknown`.
- Vals also lists Opus 5 (older) at TB4.0-V 53.53, $18.60. Opus 5.5 is the right reference.

**Pick: `openai/gpt-6.2-sol` @ `openai`.** Closest on every benchmark (index -2, FrontierCode -2.5, TB within 4).
Half the token price; roughly a tenth per task because it uses far fewer tokens.
**Runner-up: `moonshotai/kimi-k3.1-pro` @ `primalabs/mxfp4`.** Beats Opus on both terminal benches, but 12 behind on index, 21 on FrontierCode.
Repo-level engineering is the risk.
**Honest limit:** nothing matches Opus 5.5 on FrontierCode (46.9) at under 0.5x except GPT-6.2 Sol. Kimi is not close there.

---

## 2. SONNET tier (ref: Sonnet 5.5, $2 / $10)

Gap = candidate minus Sonnet 5.5. Ratio = candidate / Sonnet 5.5.

| candidate | ZDR tag | $/M in/out | token ratio | per-task ratio | TB4.1-V (gap) | AA-idx (gap) | AA-FC (gap) | tools | ctx | our bench |
|---|---|---|---|---|---|---|---|---|---|---|
| `moonshotai/kimi-k3.1-pro` | `primalabs/mxfp4` | 1.00 / 5.00 | 0.50 | 0.43 (TB $4.57), 0.37 (AA $3.68) | 64.14 (+0.5); AA-TB 68.2 (+3.0) | 47 (-8) | 25.5 (-16.4) | yes | 1.05M | no |
| `openai/gpt-6.2-sol` | `openai` | 2.00 / 10.00 | **1.00** | 0.11 (TB $1.13), 0.10 (AA $1.01) | 58.08 (-5.6); AA-TB 60.1 (-5.1) | 57 (+2) | 44.4 (+2.5) | yes | 1.05M | no |
| `openai/gpt-6.1-sol` | `openai/flex` | 1.00 / 5.00 | 0.50 | 0.16 (TB $1.72) | 55.56 (-8.1) | unknown | unknown | yes | 1.05M | no |
| `openai/gpt-6.1-terra` | `openai/flex` | 0.50 / 2.50 (std 1/5) | 0.25 | 0.20 (TB $2.16), 0.10 (AA $0.96) | 51.01 (-12.6) | 51 (-4) | unknown | yes | 1.05M | no |
| `google/gemini-4-hydrogen` | `google-vertex/global` | 1.50 / 7.50 | 0.75 | 0.70 (TB $7.56) | 53.53 (-10.1) | unknown | unknown | yes | 1.05M | no |

Notes:
- `gpt-6.2-sol` has the **same** per-token price as Sonnet. It is cheaper only per task, from lower token use [I].
- That per-task saving is from AA and Vals harnesses. Our pi harness may differ. `unknown` until benched.
- Meta `muse-ember` (0.10/0.50, TB4.1-V 41.41) and `muse-ember-1.1` (TB4.1-V 44.95, AA-idx 41) sit 18-22 pts below Sonnet. Not a Sonnet stand-in.

**Pick: `moonshotai/kimi-k3.1-pro` @ `primalabs/mxfp4`.** Only candidate at <=0.5x token price that ties Sonnet on terminal work.
**Runner-up: `openai/gpt-6.2-sol`.** Best all-round quality, no token discount, big per-task saving if the independent numbers hold on our suite.
**Honest limit:** nothing under 0.5x matches Sonnet on AA-idx or FrontierCode. Kimi is -8 and -16 there.

---

## 3. HAIKU tier (ref: Haiku 5.5, $0.10 / $0.50)

Gap = candidate minus Haiku 5.5. Ratio = candidate / Haiku 5.5.

| candidate | ZDR tag | $/M in/out | token ratio in / out | per-task ratio | TB4.1-V (gap) | AA-idx (gap) | AA-FC (gap) | tools | ctx | our bench |
|---|---|---|---|---|---|---|---|---|---|---|
| `deepseek/deepseek-v4.1-flash-1017` | `sail-research/fp4/us` | 0.026 / 0.26 | 0.26 / 0.52 | 0.17 (TB $0.54), 0.32 (AA $0.60) | 30.30 (-5.6); AA-TB 32.3 (-1.0) | 32 (-5) | 28.2 (-6.7) | yes | 1.05M | **14/14 [M]**, $0.0004/run |
| `z-ai/glm-5.3-flash` | `relace/fp4` | 0.036 / 0.078 | 0.36 / 0.16 | 0.39 (TB $1.22), 0.31 (AA $0.58) | 37.37 (+1.5) | 28 (-9) | unknown | yes | 1.05M | 13/14 [M] ($0.00087/run; waybar stopped by cost cap) |
| `qwen/qwen4-35b-a3b` | `primeintellect/flex` | 0.03 / 0.18 | 0.30 / 0.36 | AA $0.55 -> 0.29 | not on Vals TB4.1 list | 25 (-12) | unknown | yes | 1.05M | 14/14 [M] (1 flaky), $0.0013/run |
| `particle-ai/particle-1` | `particle-ai/us` | 0.07 / 0.50 | 0.70 / 1.00 | unknown | not on Vals/AA lists | unknown | unknown | yes | 1.05M | 14/14 [M], $0.0016/run |
| `meta/muse-ember` (equal price) | `google-vertex/global` | 0.10 / 0.50 | 1.00 / 1.00 | 0.07 (TB $0.22) | 41.41 (+5.6) | unknown | unknown | yes | 1.05M | no |

Notes:
- `meta/muse-ember-1.1` is on OR only as `:free` (ZDR-listed at `google-vertex/global`). Free tier is rate-limited. Paid 1.1 is not listed. AA-idx 41, AA-TB 54.0, AA-FC 29.7 for 1.1.
- `glm-5.3-flash` cheap tag is fp4. Earlier evidence reports fp4 hosts corrupting tool args (evidence-glm.md). Pin and watch.
- Skipped: `tencent/hy4-flash` TB4.1-V 14.14, `openai/gpt-6-luna` TB4.0-V 13.64. Far below Haiku.
- Our 14/14 results are on easy tasks; four cheap models all pass. The suite does not separate Haiku from these (see "still unknown").

**Pick: `deepseek/deepseek-v4.1-flash-1017` @ `sail-research/fp4/us`.** Cheapest, 14/14 on our bench, -5.6 on TB4.1-V, -1.0 on AA-TB.
**Runner-up: `z-ai/glm-5.3-flash` @ `relace/fp4`.** Edges Haiku on TB4.1-V (+1.5, noise level), but costs 2x DeepSeek per run and is slower [V: 1h04m/test on SWE-bench, evidence-glm.md].
**Honest limit:** on hard terminal and repo tasks nothing at 0.5x or less clearly matches Haiku 5.5. Only `muse-ember` beats it, at equal price.

---

## 4. Recommendations

| tier | pick | runner-up | token ratio (pick) | per-task ratio (pick) |
|---|---|---|---|---|
| Opus 5.5 | `openai/gpt-6.2-sol` @ `openai` | `moonshotai/kimi-k3.1-pro` @ `primalabs/mxfp4` | 0.50 | 0.08-0.10 |
| Sonnet 5.5 | `moonshotai/kimi-k3.1-pro` @ `primalabs/mxfp4` | `openai/gpt-6.2-sol` @ `openai` | 0.50 | 0.37-0.43 |
| Haiku 5.5 | `deepseek/deepseek-v4.1-flash-1017` @ `sail-research/fp4/us` | `z-ai/glm-5.3-flash` @ `relace/fp4` | 0.26 in / 0.52 out | 0.17-0.32 |

ZDR flags:
- All picks and runners-up are on `https://openrouter.ai/api/v1/endpoints/zdr` at the tags shown.
- **Not ZDR:** `qwen/qwen4-max`, `minimax/minimax-m4`, `z-ai/glm-5.3-prime`. No company code.
- `fireworks/spot` and `openai/flex` are ZDR-listed but discounted tiers. Check reliability before relying on them.
- ZDR list says nothing about training use beyond retention (OR API exposes no such field; catalog.md caveats).

---

## 5. Bench plan (our suite, pi agent, ledger ~$4.36 left of $4.75)

Per-run estimate: 17k prompt + 1k out (median of Stage 2), x2 for reasoning overhead. No caching assumed.

| stage | models | tasks | est $/run | est total |
|---|---|---|---|---|
| A. fix baseline | allow Claude pins despite `web_search` price (tools unused); then Haiku 5.5 + `muse-ember` | 14 | 0.004 | ~$0.12 |
| B. Sonnet tier | `kimi-k3.1-pro`, `gpt-6.1-sol` (flex), Sonnet 5.5 baseline | 14 each | 0.04 / 0.03 / 0.06 | ~$1.82 |
| C. Opus tier | `gpt-6.2-sol`, Opus 5.5 baseline | 5 hardest each | 0.06 / 0.12 | ~$0.90 |
| D. spare | re-runs of flaky tasks | - | - | ~$0.30 |
| **total** | | | | **~$3.1, leaves ~$1.3** |

Rules:
1. Run A first. If the bench cannot pin a Claude endpoint, skip Claude baselines and use the Vals/AA numbers above. That saves ~$1.4.
2. Gate per Stage 1c: 14/14 (or 5/5), 0 scope violations, cost under the Claude baseline.
3. Stop B and C early if the first 5 tasks show 2+ failures.
4. Add 3-4 tasks that Haiku 5.5 itself fails. Today's suite likely cannot tell tiers apart.

Cost-per-run figures are estimates from our Stage 2 token medians and live prices. Measured cost replaces them after Stage A.

---

## 6. Still unknown

1. Our own score for any Claude model. Never measured (web_search price refusal).
2. Aider polyglot, tau-bench, LiveCodeBench for 5.5-generation Claudes and for the picks.
3. SWE-bench Verified / Pro for Opus 5.5, Sonnet 5.5, Haiku 5.5 on Vals. None listed (page dated 2026-09-01).
4. AA-FC for `glm-5.3-flash`, `gpt-6.1-sol`, `gpt-6.1-terra`, `gemini-4-hydrogen`. Not fetched or not shown.
5. Whether per-task savings (GPT-6.2 Sol, Kimi) hold under our pi harness and tool schema.
6. Real behaviour of `mxfp4`/`fp4` endpoints on tool-call arguments for Kimi K3.1 Pro.
7. Rate limits for `openai/flex` and `fireworks/spot` under a multi-agent factory.
8. `particle-1`: no independent score found anywhere.
9. Vals TB4.0 vs 4.1 differ by up to ~2 pts for the same model; run-to-run noise on 66 tasks unquantified.
10. Retention/training terms beyond the ZDR flag.

Prior research used: `20-openrouter/stage0-results.md`, `catalog.md`, `evidence-glm.md`, `evidence-deepseek-v4.md`, `evidence-qwen3.md`.

---

## 7. Budget tier (added 2026-12-11)

Goal: about 50-70% of the Claude tier's ability at 0.1-0.25x its cost.

Definitions:
- **Quality ratio** = candidate score / Claude score, same benchmark, same source as sections 1-3.
- **Token ratio** = candidate $/M in / out, divided by Claude's.
- **Task ratio** = candidate cost per benchmark task / Claude's (Vals TB4.1 `$/test`, AA `$/task`).
- Prices: live `https://openrouter.ai/api/v1/endpoints/zdr`, 2026-12-11. Scores: sources in section 0b.
- Above 0.70 quality is a bonus, not a miss. Below 0.50 is outside the band.
- Prior measured results: `20-openrouter/stage0-results.md`, `issues/17-measure-local-models.md`.

Data gaps:
- Today's cloud-twin runs (`qwen3.6-27b`, `qwen3-coder-30b-a3b`, `qwen3.8-27b`, `qwen3.5-9b`) are **not on disk**. I found no results file. Marked `unknown`.
- Local results exist (issues/17): `qwen3.6-27b-coding` Q4 14/14, `qwen3-coder-30b` Q4 6/14 (pre-fix, not rerun), `qwen4-35b-a3b` IQ2_XS 13/14. The cloud twin is a different quant and host.

---

### 7a. Opus budget (ref Opus 5.5: TB4.1-V 62.12, AA-idx 59, AA-FC 46.9, AA-TB 59.1; $4/$20)

| candidate | ZDR tag (quant) | $/M in/out | token ratio | task ratio | quality ratio | tools / ctx | our bench |
|---|---|---|---|---|---|---|---|
| `openai/gpt-6.1-terra` | `openai/flex` (unknown) | 0.50 / 2.50 (std 1/5) | 0.125 (std 0.25) | 0.16 (TB $2.16), 0.10 (AA $0.96) | TB 0.82; idx 0.86 (51); FC unknown | yes / 1.05M | no |
| `meta/muse-ember` | `google-vertex/global` | 0.10 / 0.50 | 0.025 | 0.016 (TB $0.22) | TB 0.67 (41.41); idx unknown | yes / 1.05M | no |
| `meta/muse-ember-1.1:free` | `google-vertex/global` | 0 / 0 | 0 | 0.009 (TB $0.12), 0.008 (AA $0.077) | TB 0.72; idx 0.69 (41); FC 0.63 (29.7); AA-TB 0.91 (54.0) | yes / 1.05M | no |
| `z-ai/glm-5.3-flash` | `relace/fp4` (**fp4**) | 0.036 / 0.078 | 0.009 / 0.004 | 0.09 (TB $1.22), 0.06 (AA $0.58) | TB 0.60 (37.37); idx 0.47 (28) | yes / 1.05M | 13/14 [M] |

Notes:
- **Not ZDR, skipped:** `qwen/qwen4-max` (TB 0.80, idx unknown). Public dots code only.
- `muse-ember-1.1` is on OR only as `:free`. It is ZDR-listed, but free tiers are rate-limited and their terms beyond ZDR are `unknown`. The paid `meta/muse-ember` is the earlier model; AA numbers are for 1.1.
- Muse Ember 1.1 AA page: release 2026-12-08, closed weights (`https://artificialanalysis.ai/models/muse-ember-1-1`). Three days old; expect revisions.
- `gpt-6.1-terra` is `flex`: discounted, rate-limit behaviour `unknown`. Standard `openai` is 1/5 (0.25x).
- `glm-5.3-flash` idx 0.47 is under the band, and the cheap tag is fp4.

**Budget pick: `openai/gpt-6.1-terra` @ `openai/flex`.** 0.82-0.86 quality, 0.125x tokens, 0.10-0.16x per task. Best quality inside the cost band.
**Runner-up: `meta/muse-ember` @ `google-vertex/global`.** 0.67 TB at 0.025x. Under the band on cost, so far cheaper than needed; no AA index for this exact model.
**Honest limit:** no model reaches Opus FrontierCode (46.9) in this band. Only Muse Ember 1.1 has an FC figure (29.7, ratio 0.63) and it is `:free`.

---

### 7b. Sonnet budget (ref Sonnet 5.5: TB4.1-V 63.64, AA-idx 55, AA-FC 41.9, AA-TB 65.2; $2/$10)

| candidate | ZDR tag (quant) | $/M in/out | token ratio | task ratio | quality ratio | tools / ctx | our bench |
|---|---|---|---|---|---|---|---|
| `meta/muse-ember` | `google-vertex/global` | 0.10 / 0.50 | 0.05 | 0.02 (TB $0.22) | TB 0.65 (41.41) | yes / 1.05M | no |
| `openai/gpt-6.1-terra` | `openai/flex` | 0.50 / 2.50 (std 1/5) | 0.25 (std 0.50) | 0.20 (TB $2.16), 0.10 (AA $0.96) | TB 0.80; idx 0.93 (51) | yes / 1.05M | no |
| `meta/muse-ember-1.1:free` | `google-vertex/global` | 0 / 0 | 0 | 0.011 (TB $0.12), 0.008 (AA) | TB 0.71; idx 0.75; FC 0.71 (29.7); AA-TB 0.83 | yes / 1.05M | no |
| `z-ai/glm-5.3-flash` | `relace/fp4` (**fp4**) | 0.036 / 0.078 | 0.018 / 0.008 | 0.11 (TB $1.22), 0.06 (AA $0.58) | TB 0.59; idx 0.51 | yes / 1.05M | 13/14 [M], $0.00087/run |
| `qwen/qwen4-35b-a3b` | `primeintellect/flex` (fp8) | 0.03 / 0.18 | 0.015 / 0.018 | 0.05 (AA $0.55) | idx 0.45 (25); TB4.1-V not listed | yes / 1.05M | 14/14 [M] (1 flaky), $0.0013/run |

Notes:
- `qwen4-35b-a3b`: AA TB4.1 earlier read 5.6% on an older model page (evidence-qwen3.md). Its hard-terminal ability is `unknown`/low. Our 14/14 is on easy tasks.
- Today's twins, priced for reference: `qwen3.6-27b` `deepinfra/fp8/flex` 0.256/2.56 (0.13x in, 0.26x out of Sonnet); `qwen3.8-27b` `near-ai/fp8` 0.04/1.35 (0.02x / 0.14x); `qwen3-coder-30b-a3b` `amazon-bedrock/us-west-2` 0.15/0.60 (0.08x / 0.06x). No AA/Vals TB4.x scores. `qwen3.8-27b` Vals SWE-bench-V 86.0 vs Sonnet 5 (older) 79.6 (`https://www.vals.ai/benchmarks/swebench`, 2026-09-01): not comparable to 5.5, and SWE-V is saturated. Cloud-twin bench result `unknown`.
- `qwen3.5-9b` `primeintellect/flex` lists **no tool support**. `deepinfra/bf16/flex` does (0.08/0.12). No benchmark found.

**Budget pick: `meta/muse-ember` @ `google-vertex/global`.** 0.65 quality at 0.05x tokens and 0.02x per task. Single provider (Google Vertex), not fp4. Unmeasured on our bench.
**Runner-up: `z-ai/glm-5.3-flash` @ `relace/fp4`.** 0.59 TB, 0.11x per task, and we measured 13/14. fp4 tool-argument risk. Use `gpt-6.1-terra` @ `openai/flex` if you want 0.8-0.9 quality at the 0.25x ceiling.
**Honest limit:** no budget model has measured FrontierCode data except the `:free` Muse Ember 1.1 (0.71). On idx, only Terra clears 0.8.

---

### 7c. Haiku budget (ref Haiku 5.5: TB4.1-V 35.86, AA-idx 37, AA-FC 34.9, AA-TB 33.3; $0.10/$0.50)

Band cost is $0.01-0.025 in, $0.05-0.125 out. Almost no hosted model with tools fits it.

| candidate | ZDR tag (quant) | $/M in/out | token ratio | task ratio | quality ratio | tools / ctx | our bench |
|---|---|---|---|---|---|---|---|
| `qwen/qwen4-35b-a3b` | `primeintellect/flex` (fp8) | 0.03 / 0.18 | 0.30 / 0.36 | 0.29 (AA $0.55) | idx 0.68 (25); TB4.1-V not listed | yes / 1.05M | **14/14 [M]**, $0.0013/run |
| `openai/gpt-6-luna` | `openai/flex` | 0.05 / 0.25 (std 0.10/0.50) | 0.5 (std 1.0) | 0.11 (AA $0.20) | idx 0.76 (28); TB4.0-V 13.64 (Haiku 4.0 36.36: 0.38) | yes / 1.05M | no |
| `z-ai/glm-5.3-flash` | `relace/fp4` (**fp4**) | 0.036 / 0.078 | 0.36 / 0.16 | 0.31 (AA $0.58) | idx 0.76; TB 1.04 | yes / 1.05M | 13/14 [M] |
| `tencent/hy4-flash` | `fireworks/spot` | 0.035 / 0.14 | 0.35 / 0.28 | 0.03 (AA $0.056) | idx 0.65 (24); TB4.1-V 0.39 (14.14) | yes / 0.5M | no |
| `openai/gpt-oss-20b` | `deepinfra/bf16/flex` | 0.024 / 0.112 | 0.24 / 0.22 | unknown | unknown (not on AA/Vals) | yes / 131k | no (`gpt-oss-120b` failed 3/5 [M]) |

Notes:
- **Local $0 option:** `qwen3.6-27b-coding` Q4 14/14 and `qwen4-35b-a3b` IQ2_XS 13/14 (issues/17). Zero token cost, no ZDR question. Needs the 4090.
- `qwen3.6-27b` hosted is **dearer than Haiku** (0.256/2.56). `qwen3-coder-30b-a3b` hosted (0.15/0.60) is 1.2-1.5x Haiku. Neither is a Haiku budget.
- `nemotron-3.5-lightning` `fireworks/spot` 0.025/0.10 is in band, but the `:free` twin failed our bench at 8/14 (stage0-results.md). Paid result `unknown`.
- `hy4-flash` TB 0.39 is under the band for terminal work.

**Budget pick: `qwen/qwen4-35b-a3b` @ `primeintellect/flex` (fp8).** 0.68 quality (AA idx), 0.30-0.36x tokens, measured 14/14. Just above the 0.25x ceiling.
**Runner-up: `openai/gpt-6-luna` @ `openai/flex`.** 0.11x per task, 0.76 idx. Unmeasured, and hard-terminal is weak. Or the local `qwen3.6-27b-coding` for $0.
**Honest limit:** the near pick (`deepseek-v4.1-flash-1017`, 0.26x / 0.52x) and this budget pick are only 1.1-1.4x apart on cost. Haiku has no true 0.1-0.25x tier; the saving here is fractions of a cent.

---

### 7d. Routing table (proposal, not yet benched)

Task kinds from `13-cheap-agent-tier.md` (spec'd fix, tests to a spec, summaries/triage) plus review hints and design.
That file says cheap agents give no review verdicts; budget picks give hints only.

| Claude tier | near pick | budget pick | send to near | send to budget |
|---|---|---|---|---|
| Opus | `openai/gpt-6.2-sol` | `openai/gpt-6.1-terra` @ `openai/flex` | design/architecture; review verdicts; multi-file spec'd fix | review hints (first pass); spec'd fix with a gate |
| Sonnet | `moonshotai/kimi-k3.1-pro` | `meta/muse-ember` | spec'd fix; tests to a spec | summaries/triage; spec'd fix with a tight gate and diff cap |
| Haiku | `deepseek/deepseek-v4.1-flash-1017` | `qwen/qwen4-35b-a3b` | spec'd fix; tests to a spec; triage | summaries/triage; simple spec'd fix |

Evidence for the split:
- Spec'd fixes passed 14/14 on three cheap models after the task fixes (stage0-results.md Stage 2 rerun).
- Test-writing was the one failure shared by every model until the line budget was stated (stage0-results.md Stage 2). Keep tests-to-spec on the near pick.
- Review verdicts and design have no bench task. Routing them to near picks is a rule of caution, not a measurement.

Gate before any budget pick takes real work: Stage 1c rules (5/5, 0 scope violations, cost below the Claude baseline) plus the 3-4 harder tasks proposed in section 5.
