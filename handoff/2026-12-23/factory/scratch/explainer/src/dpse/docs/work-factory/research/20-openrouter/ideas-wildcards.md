# Wildcard ideas for the cost-driven factory

Date: 2026-12-08. Angle: unusual / recent (last 3 months). $0 spend, public sources only.
Tags: **[M]** measured now, **[V]** published number (vendor or paper), **[S]** stated in docs/card, **[U]** inferred.

---

## TL;DR

1. **Best new lever: "decision models"** (`pplx-decider-v1.3`, Mercury Decide). They return calibrated yes/no/score, not text. Output tokens are free.
2. **Best structural lever:** local Qwen on the 4090 first, same weights on OpenRouter as overflow, test-gated escalation.
3. **Hype to discount:** diffusion speed claims (Mercury 3), MTP speedups, free "stealth" models.
4. **Dropped:** distilling Sonnet traces into a local model. Anthropic terms forbid it.

> Free `:free` routes cap at 50 requests/day under $10 credits. An agent loop burns that in one task. Free models are not a $5-budget path.

---

## 0. Ranking

| # | Idea | Step | Saving (basis) | Evidence | Bench cost |
|---|---|---|---|---|---|
| 1 | Decision-model gate / router | route, review | replaces LLM-judge calls (`$0.006` per 1k judgments) | [V] [S] | `$0` to `$0.05` |
| 2 | Local-first + same-weights OR overflow | implement | local marginal `$0`; overflow `$0.06/$0.36` per M | [M] [V] | `~$0.50` |
| 3 | Local tool-output compressor | summarize | 45-79% fewer cloud tokens on edits (paper) | [V] | `~$0.60` |
| 4 | Mercury 3 diffusion for edits | implement, apply | `$0.10/$0.35` per M, ~1000 tok/s (vendor) | [V] hype risk | `~$0.60` |
| 5 | Rejection-sampling LoRA on own passes | implement | fewer tokens per pass (Particle-1 claims 45%) | [V] [U] | `~$0.60` probe |
| 6 | `openrouter/auto-code` as router baseline | route | none own price; routed model price | [S] | `<= $1` cap |
| 7 | `scaledown/toolcall:free` constrained tool picker | implement | `$0` per call | [S] weak | `$0` |

---

## 1. Decision-model gate (`pplx-decider-v1.3`, Mercury Decide)

**What it is**
- Models that read a state (text, JSON, diff) and answer typed questions.
- Answers: yes/no, choice, score, locate. Each carries a probability read from logits.
- Output tokens are free because nothing is generated.

| Model | Price | Notes | Tag |
|---|---|---|---|
| `perplexity/pplx-decider-v1.3:free` | `$0` / `$0` | 27B, Qwen3.8 backbone, Apache 2.0, 256K ctx, released 2026-11-12 | [S] llmreference |
| Mercury Decide (`inception/mercury-decide`) | `$0.02` in, `$0` out per M | `/v1/decisions` endpoint, not chat. 0.16 s per judgment | [S] [V] |

- Neither is in the local `or-models.json` snapshot **[M]**. The OR page for `perplexity/pplx-decider` returned 404 to a fetch **[M]**.
- Existence rests on search results and a third-party mirror. Verify with `GET /api/v1/models` before building.
- Vals AI eval of Mercury Decide: `$0.006` per 1k claims, 94% automation at 0.8% error, claim-verification tasks only **[V]**.

**Plug-in**
```
  route:  "is this task mechanical? P(yes)" → P>0.8 local, else API
  review: "does diff satisfy criterion N?"  → replaces Sonnet reviewer for easy criteria
  test:   "is this failure a flaky/infra error?" → retry vs escalate
```

**Saving**: a Sonnet reviewer call at `$1/$5` per M (batch rate in catalog) vs `$0`-`$0.02`. Basis [V] Vals cost number. Real saving on code diffs is **unproven** **[U]**.

**Risk**
- Validated on claim verification, not code diffs.
- Free route: 50 req/day under `$10` credits, 20/min **[S]** `https://openrouter.ai/docs/api-reference/limits` (snapshot in scratchpad, 2026-12-08).
- Free-route data logging policy unknown **[U]**. Use bench tasks only.

**Bench experiment** (`$0` to `$0.05`)
1. Take existing model-bench run records: diff + spec + deterministic gate result.
2. Ask decider "does this diff satisfy the spec?" per record.
3. Compare to the gate. Compute AUROC and error at 1% budget.
4. **Kill** if AUROC < 0.85 or it misses > 10% of failing runs.
5. Needs >= 50 records to fit the 50/day cap; split across two days.

---

## 2. Local-first + same-weights OpenRouter overflow

**What it is**
- Run `qwen4-35b-a3b` Q4_K_M on the 4090 (21.9 GB VRAM).
- Same model on OR as overflow when local queue is busy or a task fails the test gate once.
- Same weights both sides means one prompt format, one set of quirks.

| Fact | Value | Tag |
|---|---|---|
| Local speed, llama.cpp Q4_K_M | 158 tok/s; 178 with 1 MTP draft (+13%) | [V] computingforgeeks |
| OR price `qwen/qwen4-35b-a3b` | `$0.06` in, `$0.36` out, cache read `$0.003` per M | [M] snapshot |
| OR `:tee` variant | `$0.039` / `$0.29` | [M] snapshot |
| License | Apache 2.0 | [V] |
| Coding score | DeepSWE v1.1: 61.8 (vendor) | [V] |

**Why input matters**
- Input tokens are ~85% of agent-session cost **[V]** (COLM 2026 study via search summary).
- One enterprise case: 15.3B input vs 20.2M output tokens **[V]** `https://www.alphaxiv.org/abs/2607.13080`.
- So local prefix reuse (`--cache-reuse`, keep slots warm) is the real saving, not tok/s.

**Cascade**
```
  local qwen4 ──pass──▶ done
      │fail (test gate)
      ▼
  OR qwen4-35b-a3b (:tee) ──fail──▶ Sonnet
```

**Risk**
- Paper finding: hybrid is a monotonic frontier, "no best of both worlds". Pure local lost on defect rate and dev repair time **[V]** same alphaxiv link.
- That study used GLM-5.2 on Blackwell, not a 4090. Transfer is **[U]**.
- Earlier local note: RAM and disk were the bottleneck, not GPU **[M]** `01-local-models.md`.
- MTP gain is small on consumer cards; 16 GB cards saw context collapse **[V]**. Treat as marginal.

**Bench experiment** (`~$0.50` worst case)
1. Run the 14 tasks local-only. Record pass, tokens, wall time.
2. Re-run local failures on OR `qwen4-35b-a3b:tee`, then residual failures on Sonnet.
3. Basis for cost: ~400k in, 30k out per task = `$0.035` per task on OR; 14 tasks worst case `$0.50` [U].
4. Metric: `$ per passing task` vs all-Sonnet.
5. **Kill** if cascade pass rate is more than 5 points under Sonnet, or Sonnet share of passes > 50%.

---

## 3. Local tool-output compressor

**What it is**
- A local model (`qwen3-coder:30b`, already installed) shrinks long tool output before the paid model sees it.
- Also: minimal-diff edits, semantic cache, local draft + cloud review.

**Evidence**
- "Local-Splitter" study: 45-79% cloud-token savings on edit/explain tasks, 51% on RAG-heavy **[V]** `https://arxiv.org/abs/2604.12301`.
- Optimal tactic subset is workload-dependent (authors' own caveat).
- Matches the standing rule: summarize anything over ~200 lines locally.

**Plug-in**: `summarize` step. Wrap `bash`/`read` tool results in the pi harness.

**Saving**: input tokens dominate cost, so shrinking tool results compounds across turns. Number is the paper's, not ours **[U]**.

**Risk**: dropped lines the model needed. Local model hallucination in the summary.

**Bench experiment** (`~$0.60`)
1. Same 14 tasks, cheap implementer `deepseek/deepseek-v4.1-flash-1017` (`$0.02/$0.20`).
2. Arm A: raw tool output. Arm B: outputs > 200 lines compressed locally.
3. Cost basis: 400k in at `$0.02` = `$0.008` + out `$0.002` = `$0.01` per task; two arms = `$0.28`; margin for retries.
4. Metric: input tokens per pass, pass rate.
5. **Kill** if pass rate drops > 1 task of 14, or tokens fall < 15%.

---

## 4. Mercury 3 (diffusion LLM) for edits and apply

**What it is**
- Inception's diffusion LLM: refines many tokens in parallel.
- Mercury 3 launched 2026-10-19: `$0.10` in, `$0.35` out per M, ~1,068 tok/s, 1M ctx, OpenAI-compatible **[V]** `https://www.marktechpost.com/2026/10/19/inception-mercury-3-diffusion-llm/`.
- Vendor chart: SWE-Bench Atlas 51.08 vs Haiku 5.5 at 32.26 **[V]**.
- Pricing page confirms `$0.10/$0.35` **[S]** `https://inceptionlabs.ai/models` (2026-12-08).

**Hype flags**
- Not in the local OR snapshot **[M]**. Fetch of `openrouter.ai/inception/mercury-2.5` gave 404 **[M]**. Availability on OR rests on the launch article **[V]**.
- Speed claims are vendor-measured on their GPUs.
- Tool-calling reliability in a long agent loop is **unproven** **[U]**. Mercury 2 had 128K ctx **[V]**.
- Speed saves wall-clock, not dollars. Dollar saving only if tokens per pass stay flat.

**Plug-in**: `apply` (turn a plan into edits) and short implement steps where latency, not reasoning, dominates.

**Bench experiment** (`~$0.60`)
1. 14 tasks through pi using Inception API (free tier claims 100M tokens **[V]**, so possibly `$0`).
2. If paid: 400k in at `$0.10` + 10k out at `$0.35` = `$0.044` per task; 14 tasks = `$0.62`.
3. Metric: pass rate, tokens per pass, tool-call error rate, wall time.
4. **Kill** if tool-call error > 5% or pass rate more than 5 points under Haiku-class baseline.

---

## 5. Rejection-sampling LoRA on own passes (not Sonnet)

**Dropped variant: Sonnet trace distillation**
- Anthropic support doc lists "using Outputs as training targets for models" and open-ended generation models as prohibited **[S]** `https://support.claude.com/en/articles/12326764`.
- Specialized non-competing tools are allowed; a coding-agent model is arguably competing.
- **Borderline, so dropped.**

**Legit variant**
- Sample k attempts from an open-weight model, keep only runs that pass the deterministic gate, fine-tune a small LoRA on those.
- Particle-1 did something like this: rank-64 LoRA, RL environments, reports 28-52% fewer output tokens at pass rates within CI **[V]**. Vendor numbers, base was DeepSeek V4.1 Flash.
- Check the teacher model's license allows training on outputs **[U]** per model.

**Risk**
- 14 tasks is far too few; training on the bench tasks leaks the test.
- 4090 24 GB: QLoRA on 27B is tight, 9B is realistic **[U]**.
- Likely a weeks-long project, not a budget win this month.

**Bench experiment: premise probe only** (`~$0.60`)
1. `deepseek/deepseek-v4.1-flash-1017`, 4 samples per task, 14 tasks = 56 runs at ~`$0.01` = `$0.56`.
2. Compute per-task pass rate across samples.
3. **Kill** if most tasks are 4/4 or 0/4: no learnable signal, RFT would add nothing.

---

## 6. `openrouter/auto-code` as a router baseline

- Router built for coding agents; billed at the routed model's price, no own price **[S]** `https://openrouter.ai/openrouter/auto-code` (2026-12-08).
- Also `typesafe/jev-router` picks model and reasoning effort **[S]** catalog.
- **Use**: a free-to-try baseline to beat with our own route step (idea 1).

**Risk**
- Opaque: may route to an expensive model.
- Switching models mid-session breaks prompt cache **[U]**.
- Catalog shows price `-1` (variable) **[M]**.

**Bench experiment** (`<= $1` hard cap via key limit)
1. Run 14 tasks via `openrouter/auto-code` with a key spend limit of `$1`.
2. Log which model each call hit and the cost.
3. **Kill** if `$ per pass` is above all-Sonnet, or routes to models over `$3/M` input often.

---

## 7. `scaledown/toolcall:free` constrained tool picker

- A "constrained decoding model": it never writes text, only returns a call to one of the tools you supply **[S]** catalog description, 1M ctx, `$0`.
- **Use**: mechanical decisions in the loop (which file to open, which test to run).
- Weak evidence: no benchmark found **[U]**. Probably hype for coding.

**Bench experiment** (`$0`)
1. Replay ~50 recorded turns from run records: state + tool list.
2. Compare the tool name chosen vs what the working agent chose.
3. Counts against the 50/day free cap, so split over two days.
4. **Kill** if top-1 tool match < 85%.

---

## 8. Ideas considered and dropped

| Idea | Why dropped |
|---|---|
| Sonnet-trace distillation | Anthropic terms bar training on Outputs [S] |
| Rotating free-tier accounts for more requests | Multi-account farming; ToS violation |
| Free `:free` models as main implementer | 50 req/day cap under `$10` credits; unknown logging |
| Speculative decoding "as a service" | None found; local MTP gain only +13% [V] |
| Buying `$10` credits to unlock 1000/day | Over the `$5` test budget |

---

## 9. Sources (all fetched 2026-12-08)

- `https://www.llmreference.com/model/pplx-decider-v1.3/openrouter` (decider facts)
- `https://www.vals.ai/blogs/evaluation-of-mercury-decide`
- `https://inceptionlabs.ai/models`
- `https://www.marktechpost.com/2026/10/19/inception-mercury-3-diffusion-llm/`
- `https://computingforgeeks.com/run-qwen4-35b-a3b-locally/`
- `https://www.alphaxiv.org/abs/2607.13080.md` (cloud vs on-prem economics)
- `https://arxiv.org/abs/2604.12301` (Local-Splitter)
- `https://support.claude.com/en/articles/12326764-can-i-use-my-outputs-to-train-an-ai-model.md`
- `https://openrouter.ai/openrouter/auto-code`
- OR catalog snapshot `or-models.json` (471 models) and limits doc `api-reference_limits.md`, scratchpad
- Particle-1 search results (digg, fourweekmba) for the LoRA/token claims; vendor-reported

---

## Check

Checked 2026-12-08. Default refute when unsure.

| # | Idea | Verdict | Reason |
|---|---|---|---|
| 1 | Decider gate | **REFUTED** | `pplx-decider-v1.3` absent from live OR `/api/v1/models` and snapshot [M]; only llmreference lists it [S]. Vals `$0.006`/1k is Mercury Decide, not pplx [V]; claim-verification only, not code diffs. Price `$0 to $0.02` mixes two models. |
| 2 | Local Qwen4 + OR overflow | **REFUTED** (saving basis) | Prices `$0.06/$0.36`, `:tee` `$0.039/$0.29` confirmed [M]. 158 / 178 tok/s, +13% MTP confirmed [V]. But "input ~85% of cost" is not in alphaxiv 2607.13080; it reports caching cut cost 88.6% at 99.3% hit rate. Rewrite the basis, then re-admit. |
| 3 | Local tool-output compressor | **CONFIRMED** | arXiv 2604.12301: 45-79% on edit/explain, 51% RAG-heavy with T4 [V]. Savings are workload-dependent, tactic subset, not compression alone. Observable via token logs. |
| 4 | Mercury 3 | **REFUTED** | Marktechpost fetch gave 403; vendor page confirms only "from `$0.10`/M input". `$0.35` out, 1,068 tok/s, Atlas 51.08 vs 32.26 unverified. Not in OR catalog [M]. |
| 5 | Rejection-sampling LoRA | **REFUTED** | Digg says Particle used RL post-training with a token-efficiency reward, not a rank-64 LoRA. 28.4-52.2% fewer output tokens is vendor [V]. Mechanism in the idea is wrong. |
| 6 | `openrouter/auto-code` | **REFUTED** | Exists, price `-1`, billed at routed model [S][M]. Doc does not state responses name the routed model, so per-task cost and routing are unobservable until tested. Re-admit only if a response `model` field is shown. |
| 7 | `scaledown/toolcall:free` | **CONFIRMED (weak)** | Exists, `$0/$0`, 1M ctx, constrained to supplied tools [M]. No coding benchmark; saving is only `$0` per call. Tool choice is observable. Cheap kill test only. |

> Survivors: #3 (strong), #7 (weak). #2 survives if its basis is restated as prompt-cache hit rate.

Sources opened: llmreference decider page, vals Mercury Decide, inceptionlabs.ai/models, computingforgeeks Qwen4, alphaxiv 2607.13080, arXiv 2604.12301, digg Particle-1, openrouter.ai/openrouter/auto-code, live OR models API, `or-models.json`.
