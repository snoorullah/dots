# IDEAS — consolidated, ranked, ready to bench

Date: 2026-12-08. Lead pass over `ideas-{routers,specialists,patterns,pricing,wildcards}.md`, including every `## Check`.
Tags: **[M]** measured now · **[V]** published number · **[S]** stated in docs/card · **[U]** inferred.
$0 spent. Public pages, public `/api/v1/models`, local snapshots only.

---

## 1. TL;DR

1. The cheapest wins are mechanical, not architectural: **prompt-cache discipline** (-57% to -67% per warm turn [M]) and **local tool-output compression** (-45% to -79% cloud tokens [V]).
2. The structural bet is one **test-gated cascade** — local Qwen → cheap API → Sonnet — and nothing else; hosted routers lose to a fixed cheap model on $/pass [V].
3. **`pplx-decider-v1.3` is real and free** — two angles refuted it on bad evidence. See §2.1. Keep it as a *router*, not a review gate.

---

## 2. Ranked table

Rank = (saving × evidence) / effort. Effort: **S** < 1 day, **M** 1-3 days, **L** > 3 days.

| # | Idea | Step | Expected saving (basis) | Ev. | Eff. | Experiment | $ |
|---|---|---|---|---|---|---|---|
| 1 | **Cache-prefix discipline + `session_id`** | all loop steps | **-57% to -67%** per warm turn, 0%→90% hit [M] | [M] | S | 10-turn replay on `z-ai/glm-5.3-flash`, 30k prefix; arms: `session_id` / none / timestamp in sysprompt | 0.04 |
| 2 | **Credit purchase batching** | budget | **-17%** of fees; `$15` once = `$15.83` vs 5×`$3` = `$19.00` [S] | [S] | S | read the `$15` checkout fee line (expect `$0.83`) | 0 |
| 3 | **Local tool-output compressor** (`qwen3-coder:30b` shrinks >200-line tool results) | summarize | **-45% to -79%** cloud tokens on edit/explain [V] | [V] | M | 14 tasks on `deepseek-v4.1-flash-1017`; arm A raw, arm B compressed | 0.30 |
| 4 | **Test-gated cascade** local → `v4.1-flash`/`coder-next` → Sonnet 5.5 | route + implement | **-50% to -90%** [U] math on [V] shape (FrugalGPT ≤98%) | [V]/[U] | M | measure p₁,p₂ per tier on 14 tasks; reuse existing Sonnet records | 0.50 |
| 5 | **Decision-model task router, proven offline first** | route | router call `$0`-`$0.0001`; saving = tasks correctly sent to the `$0` local tier [U] | [M] price, [U] gain | S | AUROC of `pplx-decider-v1.3:free` + `jev-1.14` vs recorded local pass; **baseline = a task-type rule** | 0–0.02 |
| 6 | **Response cache** (`X-OpenRouter-Cache: true`) | test, apply | identical replay bills `$0`; crash-resume free [S] | [S] | S | send one 30k request twice, expect `X-OpenRouter-Cache-Status: HIT` | 0.001 |
| 7 | **Batch lane** for single-shot steps | review, summarize, test-gen, judge | **-38%** on `glm-5.3-flash`, **-50%** on Sonnet 5.5 [M] | [M] | S | 20 review calls, batch vs cheapest sync | 0.04 |
| 8 | **Strong plan, cheap execute** (Switchyard Plan/Execute) | plan + implement | **-82%** cost at **-4%** relative pass [V] | [V] | M | 10 well-specified tasks: cheap alone vs Sonnet-plan + cheap executor | 0.80 |
| 9 | **Switchyard Stage in pi**, local first, escalate on tool errors | route + implement | **-22.6%** at equal pass with a *paid* cheap tier [V]; more with a `$0` local tier [U] | [V] | M | 10 tasks × 3 arms (local / strong / Stage), log served model per call | 1.20 |
| 10 | **Best-of-k cheap attempts**, early stop on gate | implement | wins when `k·c_cheap < c_Sonnet` [U] on [V] shape | [V]/[U] | M | 10 tasks the cheap model failed once; k=5 @ temp 0.8 | 1.50 |
| 11 | **Loop / stuck / done supervisor** (`scaledown/classify-1`) | implement | kills runaway runs; failed runs are the dearest [U] | [S] | M | replay tails of 50 failed + 50 passed runs | 0.16 |
| 12 | **Flex-tier endpoints** for latency-tolerant steps | summarize, review | **-20%** same-provider, **only under a ZDR rule** [M] | [M] | S | 10 summarize calls, flex vs standard DeepInfra | 0.03 |
| 13 | **Local open-weight judge** (`cloudflare/clef-flash`, 9B) | review, route | `$0` marginal; real value is privacy + no 50/day cap | [S] | M | check HF weights runnable, then rerun #5 locally | 0 |
| 14 | **Decision-model diff gate** | review | ~80x cheaper per verdict than a Sonnet review [U] | [U] | M | 200 stored diffs, half seeded-buggy; AUROC + miss rate | 0.08 |
| 15 | **Pareto-code probe + weekly canary** | route (scouting) | replaces manual model scouting | [S] | S | 3 calls at score 0.2/0.4/0.7, then weekly 3-task smoke | 0.30 |
| 16 | **Code embeddings + reranker context pack** | plan, implement | unquantified [U]; **free pre-check gates it** | [U] | L | pre-check: % tokens before first edit. <15% → kill now | 0→1.20 |
| 17 | **Vision gate for QML screenshots** | test | new capability, not a saving [U] | [U] | M | 20 clean + 20 scripted-mutant scenes, 4 models | 0.05 |
| 18 | **Auto Code locked to a cheap pool** | route (discovery) | none direct; yields candidate models + effort | [V] | S | 10 tasks, metadata on, `max_price` cap | 1.50 |
| 19 | **`scaledown/toolcall:free`** constrained tool picker | implement | `$0` per call, no benchmark exists | [M]/[U] | S | replay 50 recorded turns, top-1 tool match | 0 |
| 20 | **Fusion with a cheap panel**, plan review only | plan review | quality, not tokens | [S] | M | 10 plans with seeded flaws, panel vs single cheap | 0.40 |

### 2.1 The `pplx-decider` conflict, resolved

The user named this model. Two angles called it non-existent; both were wrong, and the reason matters.

```
ideas-patterns.md  §Check 7  → "not in catalog snapshot, drop"
ideas-wildcards.md §Check 1  → "absent from live /api/v1/models"
                                  │
                                  └─ both queried the DEFAULT catalog
                                     which excludes the decisions modality
```

[M] 2026-12-08, `GET /api/v1/models?output_modalities=decisions` → **200, 48 models**:

| Model | $/M in | out | ctx |
|---|---|---|---|
| `perplexity/pplx-decider-v1.3:free` | **0** | 0 | 262,144 |
| `perplexity/pplx-decider-flash-v1.3:free` | 0 | 0 | 262,144 |
| `perplexity/pplx-decider-v1.2` | 0.02 | 0 | 262,144 |
| `typesafe/jev-1.14` | 0.042 | 0 | 262,144 |
| `microsoft/microsoft-decision-1.1` | 0.042 | 0 | 32,768 |
| `cloudflare/clef-flash` | 0.038 | 0 | 24,576 |
| `scaledown/classify-1` | 0.04 | 0 | 1,000,000 |

> The class is real, output tokens are free, and the free tier is `$0`.
> What stays unproven is accuracy **on our diffs** — which is exactly what idea #5 tests for `$0`.

The refutations survive on a narrower point, and that point holds: **nothing shows a decider predicts code-review findings.** So decider-as-router is in (#5), decider-as-review-gate stays behind a measured miss rate (#14).

---

## 3. Try inside the `$5` test budget

Five experiments, **`$0.94`** total, each with a numeric gate. All five are replays or short probes — none competes with the main model shortlist for budget.

| Order | Experiment | $ | Pass / kill gate |
|---|---|---|---|
| 1 | Credit fee check (#2) | 0 | **Pass** if the `$15` fee line reads `$0.83`. Kill if fees are not the 5.5%/`$0.80`-floor model. |
| 2 | Decider offline router AUROC (#5) | 0 | **Pass** if AUROC ≥ 0.70 **and** it beats a prompt-length + task-type rule. **Kill** below either. |
| 3 | Cache discipline replay (#1) | 0.04 | **Pass** if `cached_tokens/prompt_tokens` ≥ 0.85 with `session_id` and ≤ 0.40 without. **Kill** if no-`session_id` already hits ≥ 0.85 — the harness owns it. |
| 4 | Response cache + batch lane (#6 + #7) | 0.05 | **Pass** if replay cost is `$0` on a HIT, and batch is ≥ 15% below the cheapest sync endpoint at median latency < 30 min. |
| 5 | Local compressor A/B (#3) | 0.30 | **Pass** if input tokens per passing task drop ≥ 15% **and** pass rate loses ≤ 1 task of 14. |
| 6 | Cascade tier math (#4) | 0.50 | **Pass** if `E = c₁ + (1-p₁)c₂ + (1-p₁)(1-p₂)c₃` is ≥ 40% below all-Sonnet at equal pass. **Kill** if p₁ < 0.25 — the local tier is dead weight. |

Two free pre-checks to run before anything else, both pure record analysis:

1. **% of tokens spent before the first Edit/Write call.** Under 15% → kill #16 outright.
2. **% of output tokens inside Edit/Write arguments.** Under 25% → confirms fast-apply stays dead.

---

## 4. Later

| Idea | Why it waits |
|---|---|
| Switchyard Stage in pi (#9) | Local llama.cpp/Ollama target is documented but untested with Qwen 27B tool calls. Pre-1.0, server is "demo only" [S]. |
| Strong plan / cheap execute (#8) | Collapses on exploratory work: SWE-Atlas QnA 47.6% vs 60.0% [V]. Needs our tasks classified as well-specified first. |
| Best-of-k (#10) | Only after #4 gives a real p₁. Needs per-attempt token logging and an untrusted-verifier check. |
| Supervisor (#11) | Needs a harness hook point; cookbook is TypeScript. |
| Local judge `clef-flash` (#13) | `clef` is 27B, "tested on H200", custom `joint_schema_model.py` head — will not fit the 4090 in bf16. Flash variant unverified. |
| Diff gate (#14) | Re-propose only with a measured review-miss rate. 200 free calls also breach the 50/day cap. |
| Context pack (#16) | Behind the free pre-check above. |
| Vision gate (#17) | Nice capability, no current Sonnet vision spend to displace [U]. |
| Pareto canary (#15) | Cheap, but tiers are relative to a shifting shortlist, so drift and tier-shift look identical. |
| Fusion cheap panel (#20) | Docs target research, not plan review. Web search is on in every panel call [S]. |
| `toolcall:free` (#19) | `$0` test, but no coding benchmark exists and the win is `$0`-per-call on a step that is not the bill. |

## 5. Rejected

| Idea | Why |
|---|---|
| `ep-pin` by warm-turn cost (pricing I1) | Wrong baseline: default routing already ranks by *effective* price including real cache hit rate [S]. Pinned-vs-`:floor` was never pinned-vs-today. Prices also drifted within hours. |
| Free-model screening lane (pricing I3) | 480 requests needs the `$10` purchase or 10 days; no `:free` model is one of the paid candidates, so the `$1.44` is a counterfactual on different models. |
| Advisor server tool (pricing I8) | Billing not stated anywhere; the consult cap is OpenRouter's, not ours, and `max_uses` is ignored [S]. The -87% rests on assumed quality. |
| Decider as review pre-filter (routers-4) | Saving tagged [M] but is [U]; nothing shows a decider predicts review findings. |
| Relace-Search subagent (specialists-5) | Card claims speed only. Adds ~`$0.023` to a ~`$0.05` worker run and requires a custom harness. |
| Fast-apply (Morph v3 / Relace Apply 3) | The apply call re-sends and rewrites the whole file — costs more than it saves when the worker already emits search/replace. |
| Architect/editor with cheap editor (patterns-3) | Aider's 85.0% came only with `whole` format, which Aider itself calls impractical. The 40-60% has no source. |
| Diff-only edit output (patterns-5) | Aider says "efficient" / "costly", publishes no ratio. The ~95% was invented. |
| Repo map / 1k-token pruning (patterns-6) | No savings number published anywhere. |
| Capped self-repair vs resample (patterns-8) | Agentless is a fixed sampled pipeline, not a 1-2 turn repair loop. No saving claimed. |
| Test-first by Sonnet (patterns-9) | Moot: bench tasks already ship hand-written gates. |
| Local Qwen4-35B + same-weights OR overflow (wildcards-2) | Prices check out, but "input ≈85% of cost" is not in the cited paper. Re-admit once restated as a cache-hit-rate claim — it then collapses into #1 + #4. |
| Mercury 3 diffusion for edits (wildcards-4) | Not in the catalog [M]; vendor page confirms only "from `$0.10`/M in". Speed saves wall-clock, not dollars. |
| Rejection-sampling LoRA (wildcards-5) | Particle-1 used RL post-training with a token-efficiency reward, not a rank-64 LoRA — the mechanism is wrong. 14 tasks also leaks the test set. |
| `openrouter/auto-code` as router baseline (wildcards-6) | Superseded by #18, which fixes it: metadata on, `max_price` capped, pool restricted. |
| Sakana Fugu | Deep SWE 33.9% at `$3.00`/task [V]. Worse and dearer. |
| `openrouter/auto-beta`, `openrouter/free` | Change without notice / random pick. Not reproducible as bench arms. |
| `:nitro`, `:exacto` | Priority and quality sorts. `:nitro` hit 12x the best warm turn on V4.1-flash [M]. |
| BYOK | OpenRouter passes provider prices through with no markup; fee is `$0` under the free monthly allowance. Saves `$0`/token. |
| 1% data-use discount | `$0.15`/week at `$15`/week. Not worth the exposure. |
| Sonnet-trace distillation | Anthropic terms bar training on Outputs [S]. |
| Multi-account free-tier farming, `:free` rotation, key sharing | ToS. Caps are per account, so rotation does nothing anyway. Dropped. |
| Free-model overflow for summarize (routers-8) | Local summarize is already `$0` at ~190 tok/s. Saving is zero by construction. |
| Next-edit models, OCR models | None in the catalog [M]. |

---

## 6. One pipeline

Everything that survives composes into a single loop. Numbers in brackets are the idea ids above.

```
                       ┌─────────────────────────────────────────┐
  ticket ─────────────▶│ ROUTE                                   │
                       │  decider: choice{local|cheap|sonnet} [5]│
                       │  + task-type rule as the baseline       │
                       │  fail closed → sonnet on low confidence │
                       └────────────────┬────────────────────────┘
                                        ▼
                       ┌─────────────────────────────────────────┐
                       │ PLAN                                    │
                       │  well-specified task → strong plan, [8] │
                       │    capped ~500 out tokens               │
                       │  exploratory task  → skip (it breaks)   │
                       └────────────────┬────────────────────────┘
                                        ▼
  ╔═════════════════════════════════════╪═══════════════════════════════════╗
  ║ IMPLEMENT — byte-stable prefix, session_id on every call [1]            ║
  ║   tier 1  local qwen3-coder:30b / qwen4-35b          $0                 ║
  ║   tier 2  deepseek-v4.1-flash | qwen3-coder-next     ~$0.001/turn       ║
  ║   tier 3  claude-sonnet-5.5                          ~$0.039/warm turn  ║
  ║                                                                         ║
  ║   every tool result > 200 lines ──▶ local compressor [3] ──▶ model      ║
  ║   every N steps ──▶ supervisor: stuck? done? [11] ──▶ abort | escalate  ║
  ╚═════════════════════════════════════╪═══════════════════════════════════╝
                                        ▼
                       ┌─────────────────────────────────────────┐
                       │ APPLY — search/replace edits only       │
                       │  no fast-apply model (rejected)         │
                       └────────────────┬────────────────────────┘
                                        ▼
                       ┌─────────────────────────────────────────┐
                       │ GATE — deterministic tests. The only    │
                       │ thing that decides pass/fail.      [4]  │
                       └───┬─────────────────────────┬───────────┘
                      pass │                    fail │
                           │                         ▼
                           │              escalate one tier ──▶ IMPLEMENT
                           │              (or best-of-k at same tier [10])
                           ▼
                       ┌─────────────────────────────────────────┐
                       │ REVIEW — batch lane [7], cheap model    │
                       │  decider diff gate [14] only once its   │
                       │  miss rate is measured                  │
                       └────────────────┬────────────────────────┘
                                        ▼
                       ┌─────────────────────────────────────────┐
                       │ SUMMARIZE — local, $0. Flex tier [12]   │
                       │ if it ever leaves the box.              │
                       └─────────────────────────────────────────┘

  cross-cutting
  ├─ [6]  X-OpenRouter-Cache on bench replays and crash-resume
  ├─ [2]  one $15 credit buy, then a $5 per-key hard cap
  ├─ [15] weekly pareto-code canary → re-bench when the served model changes
  └─ ZDR-only endpoints before any private repo text leaves the machine
```

Three invariants the diagram encodes:

1. **The deterministic gate is the only judge.** Every cheap tier is safe only because of it.
2. **Escalation is one tier at a time**, and the last tier is Sonnet — so pass rate floors at Sonnet's.
3. **Nothing paid sees a tool result the local model could have shrunk first.**

---

## 7. What is still unverified

- No paid call was made. Every router and decider behaviour is [S] from docs or [V] from a vendor benchmark.
- The Auto Code plugin id for `cost_tier` / `allowed_models` — a wrong id is silently ignored [S].
- Whether Switchyard's local llama.cpp target handles Qwen 27B tool calls.
- Whether pi or Claude Code expose batch submission, server tools, or cache headers at all. **If the harness owns the context, ideas #1, #6 and #7 are out of our hands** — check this before spending anything.
- Advisor and Fusion server-tool fees.
- `clef-flash` weights, licence and serving format.
