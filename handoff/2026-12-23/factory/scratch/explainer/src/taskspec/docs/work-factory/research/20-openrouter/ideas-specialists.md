# Specialist model classes for the factory (OpenRouter + local)

Date: 2026-12-08. Angle: non-chat specialists. $0 spent, no keys used, nothing run.
Tags: [M] measured today, [V] published number, [S] stated on card/docs, [U] inferred.

---

## 0. TL;DR

1. **Biggest find:** OpenRouter now sells a whole class of "decision models". [M]
   They return calibrated probabilities, not text. 48 models listed.
   Cost is ~$0.02-0.19 per M input tokens, $0 output.
2. A Sonnet-class review of a 3k-token diff is ~80x dearer than a decision-model verdict. [U]
3. The user's `pplx-decider-v1.3` is real. It is **free**, 262K ctx, 0.54 s P50. [M]
4. Fast-apply (Morph, Relace) is likely **marginal** here. Kill test is free (read old run records).
5. Next-edit and OCR models: **none on OpenRouter**. Dropped. [M]

> Do first: idea 1 (diff gate) and idea 2 (router). Both cost under $0.10 to test.

Sources for all catalog facts:
- `https://openrouter.ai/api/v1/models` (471 models, fetched 2026-12-08)
- `https://openrouter.ai/api/v1/models?output_modalities=decisions|embeddings|rerank` (2026-12-08)
- `https://openrouter.ai/docs/guides/features/decisions.md` (2026-12-08)

---

## 1. Idea table

| # | Idea | Step | Saving (basis) | Test cost |
|---|---|---|---|---|
| 1 | Decision-model diff gate | review | skip ~most Sonnet reviews [U] | ~$0.03 |
| 2 | Decision-model task router | route | right-size model per task [U] | ~$0.02 |
| 3 | Loop / stuck / done supervisor | implement | kill runaway runs early [U] | ~$0.02 |
| 4 | Code embeddings + rerank context pack | plan, implement | fewer explore tokens [U] | ~$1.20 |
| 5 | Relace-Search style search subagent | plan | same as 4, agentic variant [S] | ~$1.50 |
| 6 | Fast-apply (Morph / Relace Apply) | apply | likely small [U] | $0 (analysis) |
| 7 | Vision gate for Quickshell/QML screenshots | test | replace Sonnet vision [U] | ~$0.10 |
| 8 | Local open-weight judge on the 4090 | review, route | $0 marginal [S] | $0 |

---

## 2. Ideas in detail

### Idea 1. Decision-model diff gate

**What:** Send `{task, diff, test summary}` as `state` to a decision model.
Ask typed questions: `noul` "does diff satisfy task", `noul` "touches unrelated files", `score` "risk".
App code thresholds the probabilities. Only low-confidence diffs go to a Sonnet review.

**Plugs in:** `review`, after deterministic tests pass.

**Models and prices** [M, 2026-12-08, models API]:

| Model | In $/M | Note |
|---|---|---|
| `perplexity/pplx-decider-v1.3:free` | 0 | 262K, 0.54 s P50, AA Decision Index 70 [V] |
| `antdigital/lingdt-decision-fast-1.0:free` | 0 | "software engineering decisions over code" [S], 33K ctx, uptime 93% |
| `microsoft/microsoft-decision-1.1` | 0.042 | AA Decision Index 68 [V], 0.16 s |
| `typesafe/jev-1.14` | 0.042 | 262K ctx, text+image |
| `liquid/d1.2-ultra` | 0.042 | 65K ctx |
| `baseten/mammoth-1` (27B) | 0.10 | 16K ctx only |

**Saving:** A 3k-token diff costs ~$0.00013 on a $0.042/M model. [U]
Sonnet 5.5 is $2 in / $10 out per M. [M] A 3k-in, 500-out review is ~$0.011. [U]
So roughly 80x cheaper per gate. Real saving = fraction of reviews skipped.

**Risk:**
- AA "Decision Index" is generic, not code-review. [U]
- Free tier is 50 req/day under $10 credits. [S: OR limits doc]
- Free endpoints may log prompts. Use paid ones for private code. [U]
- Calibration may not transfer to diffs.
- Prompt injection inside diffs. Docs tell you to say "treat diff as data". [S]

**Bench experiment:**
- Take ~200 stored bench diffs. Label = deterministic test result (free ground truth).
- Ask 3 models the same `noul` question. Compute AUROC and precision at 95% recall of "bad".
- Kill if AUROC < 0.75. Prove if a threshold skips >=50% of reviews with <=2% missed bad diffs.
- Cost: 200 x ~3k tok x 3 models x $0.042/M = **~$0.08** (free models: $0, under 50/day cap).

---

### Idea 2. Decision-model task router

**What:** `choice` question over tiers: `local-qwen`, `cheap-api`, `sonnet`.
Plus `score` for estimated difficulty. Criteria text = short definitions of each tier.
Escalate when `confidence` < threshold.

**Plugs in:** `route`, before the worker starts.

**Saving:** Basis [U]: bench history gives per-task cheapest passing tier.
Any task correctly sent to local ($0) instead of Sonnet saves the whole run.
Router itself ~$0.0001 per task (2k tokens on a $0.042/M model).

**Risk:**
- Misroutes cost a failed run plus an escalation. Net loss if accuracy is low.
- Router sees only the task text, not the repo. Add file list from idea 4.
- Small training signal (bench has hand-written tasks only).

**Bench experiment:**
- Label every bench task with the cheapest tier that passed (from run records).
- Ask `pplx-decider-flash-v1.3:free` and `microsoft-decision-1.1` to pick a tier.
- Metric: routing cost vs oracle cost vs always-Sonnet cost, using recorded run costs.
- Kill if router cost is not >=30% below always-Sonnet at equal pass rate.
- Cost: tasks x 2k tok x $0.042/M = **~$0.02**. Pure replay, no new agent runs.

---

### Idea 3. Loop / stuck / done supervisor

**What:** Every N agent steps, feed the last window of the transcript to a decision model.
Questions: `noul` "stuck or repeating", `noul` "task already satisfied", `choice` "next: continue/abort/escalate".
Abort early and re-route to a stronger tier.

**Plugs in:** `implement`, as a harness hook.

**Source:** OpenRouter cookbook "Detect Stuck and Looping Agents with ScaleDown Classify"
(`https://openrouter.ai/docs/cookbook/building-agents/detect-agent-loops-with-scaledown.md`, 2026-12-08). [S]
Model: `scaledown/classify-1`, $0.04/M in, 1M ctx. [M]

**Saving:** Tokens burned after the point of no return. [U]
Basis to measure: share of failed-run tokens spent after the last useful edit.
Cheap models loop more than Sonnet. Failed runs are often the most expensive. [U]

**Risk:** False aborts kill runs that would have passed. Supervisor tokens add cost
(a 4k window every 5 steps is ~$0.00017 per check on a $0.042/M model).

**Bench experiment:**
- Replay the tails of ~50 stored failed and ~50 passed runs.
- Check for each: at what step does the supervisor first say "stuck"? Compare with the step of the last file change.
- Prove if it flags >=60% of failed runs with <=5% of passed runs, saving >=25% of failed-run tokens.
- Cost: 100 runs x ~10 checks x 4k tok x $0.04/M = **~$0.16**.

---

### Idea 4. Code embeddings + reranker "context pack"

**What:** Index the repo once with a code embedding model. At task start, embed the task,
take top-50 chunks, rerank, and put the top 5-10 file paths/snippets in the prompt.
The worker skips grep/read cycles.

**Plugs in:** `plan` / start of `implement`. Can be exposed as a tool too.

**Catalog** [M, 2026-12-08, `/api/v1/embeddings/models`, `/api/v1/rerank/models`]:

| Kind | Model | $/M in |
|---|---|---|
| embed (code) | `mongodb/voyage-code-4` | 0.12 |
| embed (code) | `mistralai/codestral-embed-2505` | 0.15 |
| embed | `qwen/qwen3-embedding-8b` | 0.01 |
| embed | `nvidia/nemotron-3.5-embed-8b:free` | 0 (logged by NVIDIA) |
| rerank | `cohere/rerank-5-fast` | 0.02 |
| rerank | `mongodb/rerank-2.5-lite` | 0.02 |
| rerank | `qwen/qwen3-reranker-8b` | 0.20 |
| rerank | `nvidia/nemotron-3.5-rerank-8b:free` | 0 (logged by NVIDIA) |

Free NVIDIA endpoints say "do not upload confidential information". [S: card] Skip for private repos.
**$0 option:** run Qwen3-Embedding locally on the 4090 (open weights, card says "Model weights"). [S]

**Saving:** Basis [U]: agents spend a large share of tokens on search/read before the first edit.
Measure it from run records: tokens before first Edit/Write call, per task.
Indexing a 2M-token repo on `qwen3-embedding-8b` is ~$0.02. [U]

**Risk:** Wrong files in the pack mislead the worker (negative effect).
Small bench repos may already fit in context, so no gain. Index staleness.

**Bench experiment:**
1. Free pre-check: from records, compute tokens before first edit as % of total.
   If <15%, kill now.
2. Else: recall@5 and @10 of gold-patch files, embed-only vs embed+rerank. Cost ~$0.05.
3. A/B 10 tasks x 2 arms on one cheap worker (`qwen3-coder-30b-a3b`, $0.07/$0.28 per M [M]),
   ~$0.05/run: **~$1.20 total**. Metric: tokens per passing task, pass rate.

---

### Idea 5. Search subagent (Relace Search)

**What:** `relace/relace-search`: runs 4-12 parallel `view_file`/`grep` calls and returns relevant files.
Card: "4x faster than any frontier model", built to feed an "oracle" coding agent. [S]
Price $1 in / $3 out per M, 256K ctx, 1.58 s P50, 102 tok/s. [M]
Source: `https://openrouter.ai/relace/relace-search` (2026-12-08).

**Plugs in:** `plan`, as a subagent before the main worker.

**Saving:** Same as idea 4 but without an index. [U]
Compare cost: 20k tokens in + 1k out = ~$0.023 per task. [U]
Needs a custom harness (card says you must build one). That is real work.

**Risk:** Harness effort. Dearer than embeddings. No published accuracy number found. [U]

**Bench experiment:** Reuse idea 4 step 2 and 3 as a third arm.
Gate: only build the harness if idea 4 shows search matters (step 1 passes).
Cost: ~$0.023 x 10 tasks + 10 worker runs = **~$0.80** on top of idea 4.

---

### Idea 6. Fast-apply models (Morph, Relace Apply)

**What:** A strong model writes a lazy edit snippet; a small model merges it into the file.
Saves the strong model's output tokens (output is 5x dearer than input on Sonnet 5.5). [M]

| Model | In/Out $/M | Speed | Source |
|---|---|---|---|
| `morph/morph-v3-fast` | 0.80 / 1.20 | ~10,500 tok/s, 96% accuracy [V by Morph] | card, 2026-12-08 |
| `morph/morph-v3-large` | 0.90 / 1.90 | n/a | catalog |
| `relace/relace-apply-3` | 0.85 / 1.25 | ~10,000 tok/s avg [V by Relace] | card, 2026-12-08 |

**Plugs in:** `apply`.

**Why likely marginal here:**
- Claude Code and pi already use exact search/replace edit tools. The strong model emits only the changed lines. [U]
- The apply call re-sends the whole file as input and the model rewrites the whole file as output.
  For a 2k-token file that is ~$0.003 per edit, more than the saving. [U]
- Only wins when the worker emits full-file rewrites or the edit tool fails often.

**Cheaper twist:** use the local Qwen 30B as the apply model ($0). [U]

**Bench experiment ($0, analysis only):**
- From run records, measure tokens spent in Edit/Write tool arguments, as % of output tokens, per worker model.
- If edit-args < 25% of output tokens, **kill**. Else test local-Qwen apply on 30 recorded snippets;
  prove if merge accuracy >=98% against deterministic test gate.
- Cost: **$0**. Morph test, if wanted: 30 edits x 2.5k tok x ~$0.8/M = ~$0.06.

---

### Idea 7. Vision gate for Quickshell / QML screenshots

**What:** Render QML headless, screenshot, ask a vision model typed questions:
`noul` "text clipped", `noul` "elements overlap", `noul` "matches spec", `score` "visual polish".
Decision models accept images. Gate before asking Sonnet or a human.

**Plugs in:** `test` (visual layer), after the deterministic QML load test.

**Candidates** [M, models API, 2026-12-08]:

| Model | In/Out $/M | Note |
|---|---|---|
| `liquid/d1.2` (decision) | 0.02 / 0 | text+image |
| `typesafe/jev-1.14` (decision) | 0.042 / 0 | text+image |
| `google/gemma-4-26b-a4b-it` (chat) | 0.045 / 0.16 | `:free` variant also listed |
| `qwen/qwen3-vl-30b-a3b-instruct` (chat) | 0.15 / 0.60 | |
| `bytedance/ui-tars-1.5-7b` (chat) | 0.10 / 0.20 | GUI-trained [S] |
| `anthropic/claude-haiku-5.5` (chat) | 0.10 / 0.50 | reference |

**Saving:** Replaces Sonnet vision checks. Basis [U]: ~1.5k image tokens per screenshot on a $0.04-0.15/M model is <$0.0003.

**Risk:** Visual judgments are subjective. Small VLMs miss 1-2 px issues.
Need ground truth. Qt screenshot rendering may differ from the real Wayland compositor.

**Bench experiment:**
- Make 20 QML scenes. Make 20 mutants: clipped text, overlap, wrong colour, missing icon (scripted).
- Ask 4 models the same yes/no questions. Metric: detection rate on mutants, false-positive rate on clean scenes.
- Prove if >=90% detection at <=10% false positives; compare with Haiku 5.5 as the ceiling.
- Cost: 40 shots x 2k tok x 4 models x ~$0.05/M = **~$0.02**; Haiku arm ~$0.03.

---

### Idea 8. Local open-weight judge on the 4090

**What:** Run an open decision model locally for ideas 1-3 at $0 marginal.
- `cloudflare/clef` is described as "open-source 27B ... fine-tune of Qwen3.8-27B". [S]
- `cloudflare/clef-flash` is a fine-tune of Qwen3.5-9B. [S]
- `antdigital/lingdt-decision-fast-1.0` shows a "Model weights" link. [S]
- `jaredpalmer/kev-4b` is a LoRA adapter on Qwen3.5-4B-Base. [S]

**Plugs in:** `review`, `route`, supervisor. Removes the 50/day cap and any logging concern.

**Saving:** API judge spend goes to $0. It is already tiny, so the value is privacy
and no rate limits, not dollars. [U]

**Risk:** Weights availability, licence and serving format are **not verified** [U].
The decision head (probabilities) may need a custom server, not plain Ollama.
Fallback: ask `qwen3.6:27b-coding` for a yes/no and read token logprobs.

**Bench experiment:**
- Check HF for weights and a runnable recipe (30 min, $0).
- If runnable, rerun idea 1 on the same 200 diffs locally. Compare AUROC with the API version.
- Cost: **$0**.

---

## 3. Considered and dropped

| Item | Why dropped |
|---|---|
| Next-edit models (Inception Mercury Edit etc.) | None in OpenRouter catalog. [M] IDE autocomplete, not batch agents. |
| OCR models | No OCR model in catalog (only 37 speech-transcription models). [M] |
| `gpt-oss-safeguard-20b`, `llama-guard-4-12b` as guards | $0.17-0.18/M; decision models do the same typed job cheaper. Secret scanning is better done by deterministic tools. |
| Free-tier account juggling to lift 50/day cap | Borderline ToS. Dropped. Paid $0.042/M models make it moot. |
| `perplexity/sonar*` | Web search chat models, not factory-step specialists. |
| OpenRouter Advisor server tool (`openrouter:advisor`) | Cheap executor plus strong advisor. Belongs to another research angle; noted for cross-ref: `https://openrouter.ai/docs/guides/features/server-tools/advisor.md`. |

---

## 4. Order and total budget

| Order | Idea | Spend | Gate to continue |
|---|---|---|---|
| 1 | 1 diff gate | ~$0.08 | AUROC >= 0.75 |
| 2 | 2 router | ~$0.02 | >=30% below always-Sonnet |
| 3 | 6 apply (analysis) | $0 | edit-args >= 25% of output |
| 4 | 3 supervisor | ~$0.16 | flags >=60% of failures |
| 5 | 7 vision | ~$0.05 | >=90% detection |
| 6 | 4 context pack | ~$1.20 | pre-check >= 15% pre-edit tokens |
| 7 | 5 search subagent | ~$0.80 | only if 4 works |
| 8 | 8 local judge | $0 | weights runnable |

**Total if all run:** ~$2.3 of the $5 test budget.

> Common caveat: all decision-model numbers are [V]/[S] and generic. Only the bench diff replay (idea 1) says whether they work on this factory's code.

---

## Check

Checked 2026-12-08 against the live models API, embeddings/rerank APIs, docs, cards and Hugging Face. No keys used.

| # | Idea | Verdict | Reason |
|---|---|---|---|
| 1 | Decision-model diff gate | **Survives, fix needed** | Prices, AA index 70/68, Sonnet 5.5 $2/$10 all match [M]. `pplx-decider-v1.3` exists only as `:free`. Experiment error: 200 free calls exceed the 50/day cap (1000/day needs >=$10 credits bought, per `docs/api-reference/limits`). Use paid `microsoft-decision-1.1` ($0.08) or spread over days. |
| 2 | Decision-model task router | **Survives** | `pplx-decider-flash-v1.3:free` and `microsoft-decision-1.1` exist; `choice` type documented. Router cost matches. 30% is a target, not a measured saving. Free cap 50/day limits the free arm to <=50 tasks/day. |
| 3 | Loop / stuck / done supervisor | **Survives** | Cookbook page exists [S]. `scaledown/classify-1` $0.04/M, 1M ctx [M]. Per-check $0.00017 matches. Cost is reported in `usage.cost`, so observable. Cookbook is TypeScript, needs a hook point in the harness. |
| 4 | Embeddings + reranker context pack | **Survives (weak)** | All 3 prices match [M]. Saving is honestly "unquantified"; free pre-check is the gate. |
| 5 | Relace-Search subagent | **REFUTED** | Card claims only speed ("4x faster than any frontier model"), no token or accuracy saving. Price matches ($1/$3) but it adds ~$0.023 per task on a worker run of ~$0.05. Card says a custom harness is required. No source supports a saving. |
| 6 | Fast-apply (Morph / Relace Apply 3) | **REFUTED** | Prices and card speeds match, but the idea's own text says the apply call likely costs more than it saves. The premise (pi and Claude Code already emit search/replace edits) is [U], untested. No saving is supported. Keep only the $0 record analysis. |
| 7 | Vision gate for QML | **Survives (weak)** | All 5 prices match [M]. Decision models accept images. "Replaces Sonnet vision checks": no evidence the factory runs any today [U]; treat as new capability, not saving. |
| 8 | Local open-weight judge | **Survives, with caveats** | `cloudflare/clef` is Apache-2.0 on HF, 27B, "tested on H200", custom `joint_schema_model.py` head; will not fit a 4090 in bf16, so use `clef-flash` (9B). `lingdt-decision-fast-1.0` weights on HF (`antdigital-ai/...`), `custom_code`, no license in metadata (check before use). `kev-4b` not verified. Saving is ~$0, value is privacy. |

Refuted: **5, 6**.

Corrections to apply:
1. Idea 1 experiment: replace "free models $0, under 50/day cap" with a day-spread plan or paid models.
2. Idea 8: name `clef-flash` as the 4090 candidate.
3. All decision calls need an OpenRouter key and use `/api/alpha/decisions` (alpha, may change). Fine for later testing, not for this $0 phase.

> Only ideas 1, 2, 3 have a measured price basis and a $0.2-or-less kill test. Ship those first.
