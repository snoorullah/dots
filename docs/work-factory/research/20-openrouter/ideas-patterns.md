# Orchestration patterns that cut $/passing task (2026-12-08)

Tags: [M] measured now, [V] published number, [S] stated in docs, [U] inferred.
Prices are OpenRouter catalog snapshot 2026-12-08 (`or-models.json`) [M], per M tokens in/out/cache-read.

| Model | in | out | cache read |
|---|---|---|---|
| `anthropic/claude-sonnet-5.5` | $2.00 | $10.00 | $0.10 |
| `anthropic/claude-haiku-5.5` | $0.10 | $0.50 | $0.01 |
| `deepseek/deepseek-v4.1-flash` | $0.05 | $0.48 | $0.018 |
| `deepseek/deepseek-v4.1-flash-1017` | $0.02 | $0.20 | $0.001 |
| `qwen/qwen3-coder-next` | $0.12 | $0.80 | $0.07 |
| `z-ai/glm-5.3-flash` | $0.04 | $0.08 | $0.03 |
| local 4090 Qwen 27-35B | $0 | $0 | n/a |

Cheap tier is 10-100x below Sonnet on tokens. Patterns below decide how many cheap tokens you can spend per Sonnet token saved.

---

## Ideas (ranked by saving / evidence)

| # | Idea | Step | Saving | Evidence |
|---|---|---|---|---|
| 1 | Test-gated cascade | route+implement | 50-90% [U] | [V] FrugalGPT |
| 2 | Best-of-k cheap + test gate | implement | beats 1 Sonnet if k*c < c_S | [V] Large Language Monkeys |
| 3 | Architect/editor, cheap editor | plan+apply | 30-60% [U] | [V] Aider |
| 4 | Prompt-cache prefix discipline | all | up to 20x on input [S] | [S] OR docs, [M] prices |
| 5 | Diff-only output | apply | out tokens 3-10x less [U] | [S] Aider docs |
| 6 | Repo map + context pruning | plan/implement | 30-70% input [U] | [S] Aider repomap |
| 7 | `pplx-decider-v1.3` as free router/gate | route, review | $0 for classify/gate | [S] OR model page |
| 8 | Capped self-repair vs resample | implement | depends | [V] Agentless, [U] |
| 9 | Test-first (tests written by Sonnet once) | plan | enables 1,2,8 | [U] |

---

## 1. Test-gated cascade

**What:** cheapest model first, deterministic gate (task tests), escalate one tier on fail.
  Tiers: local Qwen, then `deepseek-v4.1-flash` or `qwen3-coder-next`, then Sonnet 5.5.

**Math (expected cost per task):**
  `E = c1 + (1-p1)*c2 + (1-p1)*(1-p2)*c3`
  Example [U]: c1=$0.01, c2=$0.05, c3=$0.60 (Sonnet), p1=0.45, p2=0.40.
  E = 0.01 + 0.55*0.05 + 0.55*0.60*0.60 = $0.236, vs $0.60 all-Sonnet. Saving 61%.
  Break-even: cascade wins if `c1 + (1-p1)*c2 < p1*c3` i.e. cheap tiers cost less than the Sonnet runs they avoid.
  Quality is preserved only because the gate is deterministic; final tier is Sonnet, so pass rate >= Sonnet's when tests are good.

**Evidence:** FrugalGPT cascade matches GPT-4 with up to 98% cost cut, or +4% accuracy at same cost [V]
  https://arxiv.org/abs/2305.05176 (checked 2026-12-08). Caveat: paper used a learned scorer, we use real tests, which is stronger.

**Risk:** wasted cheap tokens when p1 low; gate false-pass if tests weak (mutation-check your gate).
**Bench experiment:** run each bench task through tier1 only, tier2 only, Sonnet only (3 runs/task, you already record tokens). Compute p1,p2 and E offline from run records. Cost: 20 tasks x (~$0.02 + $0.06 + $0.60 Sonnet) ~ $14 if Sonnet is re-run; reuse existing Sonnet records, then **~$1.5**.

---

## 2. Best-of-k cheap attempts with test gate

**What:** k independent samples from a cheap model (temp>0), first passing the gate wins (stop early, so expected spend < k*c).
**Evidence:** DeepSeek-Coder-V2 on SWE-bench Lite: 15.9% at 1 sample to 56% at 250; coverage log-linear in samples; beat 43% single-sample SOTA [V]
  https://arxiv.org/abs/2407.21787 (2024; old models, treat shape not numbers as transferable).
**Math:** pass@k = 1-(1-p)^k if independent [U]. p=0.3, k=5 gives 83%. Cost 5*c_cheap. At c_cheap=$0.03 vs Sonnet $0.60: $0.15 vs $0.60. Samples correlate on hard tasks, so real pass@k is lower.
**Risk:** correlated failures; needs a verifier you trust (the paper's own caveat: verification is the bottleneck); tool-using agents cost 5x wall time.
**Bench experiment:** 10 tasks the cheap model fails once; run k=5 at temp 0.8 with early stop on gate. Report pass@1, pass@5, mean $ per solved. Cost 10 x 5 x $0.03 = **~$1.5**. Kill if pass@5 - pass@1 < 15 pts.

---

## 3. Architect/editor split with a cheap editor

**What:** strong model writes a short plan/spec (no code), cheap model turns it into edits.
**Evidence:** Aider: o1-preview + o1-mini/DeepSeek editor 85.0% (whole), o1-preview + Sonnet editor 82.7% (diff) vs o1-preview alone 79.7% (diff) [V]
  https://aider.chat/2024/09/26/architect.html (2024-09-26). Split raised quality; Aider did not publish $ savings.
**Factory plug-in:** Sonnet (or Haiku 5.5) as architect with output capped ~500 tokens; editor = local Qwen or `deepseek-v4.1-flash`. Sonnet out tokens drop from thousands to hundreds. Also the inverse worth testing: cheap model plans, Sonnet only on failed gate.
**Saving [U]:** if Sonnet implement is 80% output tokens, plan-only cuts Sonnet out cost ~70%, adds editor ~$0.02. Net 40-60%.
**Risk:** editor deviates from plan; plan quality ceiling; two-hop latency.
**Bench experiment:** 15 tasks, arm A Sonnet end-to-end (existing records), arm B Sonnet-plan (max 500 tok) + flash editor, arm C Haiku-plan + flash editor. Cost B ~ $0.10 x 15 = $1.5, C ~ $0.4. Total **~$2**. Pass if B within 5% of A pass-rate and <=50% $.

---

## 4. Prompt-cache prefix discipline (+ plan caching)

**What:** keep system prompt, repo map, task spec as a byte-stable prefix; vary only the tail. Reuse the same plan prefix across attempts in cascade/best-of-k.
**Basis:** Sonnet 5.5 cache read $0.10 vs $2.00 input = 20x [M catalog]. DeepSeek flash 1017 read $0.001 vs $0.02 = 20x [M]. OpenRouter uses provider sticky routing (60 min) so caches stay warm; some providers need explicit `cache_control` [S]
  https://openrouter.ai/docs/guides/best-practices/prompt-caching (local copy fetched 2026-12-08).
  Agent loops resend whole history each turn, so caching is the largest single lever for multi-turn agents [U].
**Risk:** a timestamp or tool-order change in the prefix busts the cache; best-of-k parallel launches before the first write completes miss cache (launch 1, wait, then fan out).
**Bench experiment:** replay one existing task run twice via pi with caching on vs off, compare `cache_read` tokens and $ in run records. Cost **~$0.30**.

---

## 5. Diff-only edit output

**What:** require search/replace blocks (Aider `diff`) not whole-file rewrites; for architect mode use `editor-diff`.
**Evidence:** Aider docs: whole format "inefficient", diff "economical in tokens and cost"; udiff curbed GPT-4 Turbo "lazy" elision [S]
  https://aider.chat/docs/more/edit-formats.html (checked 2026-12-08). No published ratio; ratio depends on file size.
**Saving [U]:** output tokens are 5x input price (Sonnet) so a 400-line file edited in 10 lines saves ~95% of output on that step.
**Risk:** small/local models botch SEARCH matching; fall back to whole-file for files < ~100 lines; structured retries cost tokens.
**Bench experiment:** same 10 tasks, local Qwen + flash, format=whole vs diff; metrics: output tokens, apply failures, pass. Cost **~$0.50**.

---

## 6. Repo map and context pruning

**What:** give a ranked symbol map (Aider default budget 1k tokens, PageRank-style file graph) instead of whole files; read files on demand.
**Evidence:** [S] https://aider.chat/2023/10/22/repomap.html (default `--map-tokens` 1k, no savings numbers published).
  Local tooling already present: `tzero` MCP (`build_project_context`, `prune_code_snippet`, `estimate_token_cost`) [S].
**Saving [U]:** input tokens dominate in agent loops; cutting initial context 50% saves proportionally unless cached (see 4; do both).
**Risk:** map omits the needed file, agent thrashes and spends more; pruning interacts with cache prefix.
**Bench experiment:** pick 8 tasks with big repos; arm A pi default, arm B map-first + `read` limited. Compare input tokens and pass. Cost **~$0.60** on flash.

---

## 7. `pplx-decider-v1.3` as free router and gate (user request)

**What:** Perplexity "Decider": not a chat model. Reads state (text/JSON/images) and returns typed probabilistic answers to named questions: `noul` (boolean), `choice`, `score`; v1.3 adds `locate` (spans with confidence) [S]
  https://openrouter.ai/perplexity/pplx-decider-v1.3:free (fetched 2026-12-08). Released 2026-11-12. Free variant: $0 in/out, 262k context. Endpoint `POST https://openrouter.ai/api/alpha/decisions` (alpha, not OpenAI-compatible). Not in the catalog snapshot [M] (non-free slug 404s).
**Uses:**
  1. route: `choice` difficulty/tier from task text + repo map, replaces a Sonnet/Haiku routing call.
  2. review/escalate gate when no tests: `score` on diff vs spec, `noul` "does diff touch files outside scope".
  3. summarize: `locate` to pull failing test names/spans from long logs, cutting tokens before handing logs to an editor.
**Saving:** router/gate calls cost $0; a Haiku 5.5 router call is ~$0.001, so absolute gain is small but it removes per-call latency/money for high-volume gating [U].
**Risks:**
  - Alpha API, free tier rate limits unpublished [U]; retry with backoff per docs.
  - Free endpoints may log prompts (check OR data policy before sending private repo content; zdr.json in scratch lists ZDR endpoints) [U].
  - Accuracy on code-diff judgement unproven; calibration unknown. Needs key (you said $0 spend: free model on a key costs $0 but needs the key, do this only in the funded bench phase).
**Bench experiment:** label 40 existing run records (pass/fail by gate). Ask Decider `noul` "does this diff satisfy the spec" + `score` 0-1; compute AUROC vs the test gate; also `choice` difficulty vs observed tier-1 pass. Cost **$0** (free model), ~1h. Kill if AUROC < 0.75 or rate-limited to < 10 req/min.

---

## 8. Capped self-repair vs fresh resample

**What:** on gate fail, feed failing test output (summarized locally) back for up to r=1-2 repair turns, then escalate.
**Evidence:** Agentless (localize, repair, validate; no agent loop) scored 32.00% at $0.70/issue on SWE-bench Lite, best open-source cost-performance at the time [V]
  https://arxiv.org/abs/2407.01489 (v2). Shows cheap fixed pipelines rival agents; repair-vs-resample ratio not given there. Literature is mixed on self-repair beating resampling [U], so measure.
**Risk:** repair loops snowball context (cost grows quadratically without caching); same-model blind spots.
**Bench experiment:** on tier-1 failures from #1: arm A repair x2, arm B 2 fresh samples, arm C escalate to tier 2. $/solved each. Cost **~$1**.

---

## 9. Test-first prompting (Sonnet writes gate once)

**What:** Sonnet (or a bench author) writes failing tests/spec from the ticket once; cheap models implement against them. Makes #1, #2, #8 trustworthy and improves routing signal.
**Evidence:** none solid in this research pass; enabler inference [U]. Agentless uses generated tests for validation [V], details unverified here.
**Risk:** bad tests = false confidence; tests cost Sonnet tokens up front (~1-3k out).
**Bench experiment:** 10 tasks without provided tests; arm A cheap model alone judged by hidden tests, arm B Sonnet-written tests then cheap implement, judged by hidden tests. Cost 10 x ($0.03 + $0.03) = **~$0.6**.

---

## Suggested order (total bench ~ $5)

1. Prompt-cache check (4) $0.3 and diff format (5) $0.5.
2. Cascade math from existing records (1) $1.5.
3. Best-of-k (2) $1.5, architect/editor (3) $2.
4. Decider gate (7) $0 once a key exists in funded phase.

> Biggest bets: 1 + 4 + 2. Architect/editor (3) only if Sonnet output share is high in your records.

Dropped: multi-account free-tier rotation (ToS), scraping around limits.

---

## Check (adversarial, 2026-12-08)

Sources opened via fetch today. Default = refuted when unsure.

| # | Idea | Verdict | Reason |
|---|---|---|---|
| 1 | Test-gated cascade | SURVIVES (retag) | FrugalGPT abstract: "up to 98% cost reduction" matching GPT-4, or +4% acc at same cost [V]. Example 61% uses assumed p1,p2,c [U], not [V]. Paper used learned scorer, GPT-4 era. Prices match catalog [M]. |
| 2 | Best-of-k + gate | SURVIVES (retag) | Abstract: 15.9% at 1 sample, 56% at 250, beats 43% SOTA [V], DeepSeek-Coder-V2, not agentic. pass@5=83% and $0.15 are [U] arithmetic. Needs per-attempt token logging (bench has it). |
| 3 | Architect/editor cheap editor | REFUTED | Aider table real (79.7 / 82.7 / 85.0). But page states no $ figures. "40-60%" is [U]. Cheap editors in source got 85.0 only with `whole` format, "not practical". Quality claim ok, saving unsupported. Keep as experiment only. |
| 4 | Cache prefix discipline | SURVIVES | OR docs: sticky 60 min, Anthropic read = 0.1x input [S]. Catalog: Sonnet 5.5 $0.10 vs $2.00, flash-1017 $0.001 vs $0.02 [M]. Caveat: writes cost 1.25x (5 min) or 2x (1 h). Note `claude-sonnet-5` read is $0.20, not $0.10. |
| 5 | Diff-only edits | REFUTED | Aider docs: diff "efficient", whole "slow and costly". No percentages. "~95%" is invented [U]. |
| 6 | Repo map pruning | REFUTED | Aider post: default 1k tokens, graph ranking, no savings numbers. "30-70%" has no source. |
| 7 | `pplx-decider-v1.3:free` | REFUTED | Model page says "no public standard endpoint right now, no current price listed". Claims "free", "262k ctx", "released 2026-11-12" not on the page; not in catalog snapshot. Alpha `/api/alpha/decisions` (`noul`/`choice`/`score`). Not a code-diff judge; token reporting and free-tier data terms unknown, so unobservable and unverified. Drop. |
| 8 | Capped self-repair | REFUTED | Agentless: 32.00%, $0.70, localize-repair-validate [V]. It is a fixed pipeline with sampled patches, not a 1-2 turn repair loop. No saving claimed; repair-vs-resample is [U]. |
| 9 | Test-first by Sonnet | REFUTED | Tag [U], no source. Agentless abstract does not mention generated tests. Bench tasks already have hand-written gates, so idea is moot here. |

Corrections to carry forward:
1. Retag cascade and best-of-k savings as [U] math on [V] shape.
2. Keep 3, 5, 6 as bench experiments, not claimed savings.
3. Replace #7 with nothing until a priced endpoint appears.
