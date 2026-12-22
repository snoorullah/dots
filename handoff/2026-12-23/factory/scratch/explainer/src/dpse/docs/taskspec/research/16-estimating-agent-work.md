# Estimating agent work before it runs: prior art for the TaskSpec validator

Research note for ticket 16. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-21. Anything not re-verified this session is marked "unverified".
Web claims come from abstracts and search snippets unless a section says otherwise; no paper
body was read in full. Local figures come from a read-only pass over the bench ledger. No
benchmark was run and no money was spent.

---

## TL;DR

1. **Nobody predicts agent cost well.** Run-to-run noise on one task is about as large as the spread between tasks [13].
2. **Success is more predictable than cost.** Static features give AUC 0.79 to 0.86 on held-out tasks [14][15]. Token cost gets intervals, not points.
3. **The executor is the biggest input and is not a spec feature.** Every estimate must be conditioned on tier, model and harness.
4. **Human difficulty labels, self-estimates and story points are the weakest predictors.** Do not build the estimator on them.
5. **The local ledger is enough for a reference-class estimator on small tasks and nothing else.** It holds 20 tasks, all at most 90 diff lines. Above that, the validator must say "no data".

---

## How to read the tables

- "Evidence" means evidence the predictor works, not that it exists.
- "Local" means measured on the bench ledger (section 6).
- "Borrow" is one line for TaskSpec.

---

## 1. Classical effort estimation

| Item | What it predicts from | Evidence | Negative result or caveat | Borrow |
|---|---|---|---|---|
| COCOMO / COCOMO II (Boehm) [1] | Size (lines or points) times cost drivers | Long calibration literature (unverified here) | Calibration by regression often predicts poorly [2]; one recent preprint reports PRED(25) near 0.01 on heterogeneous data [3]; no agreed accuracy criterion [2] | Size is the first input; calibrate per population, never reuse constants |
| Systematic review of estimation studies (Jorgensen, Shepperd) [4] | 304 papers, 76 journals | Strong as a map of the field | Recommends fewer studies on arbitrary datasets, more in real settings [4] | Evaluate the estimator on the user's own runs, not a public set |
| Story points [5][6] | Team-relative effort units | Most-cited measure in a mapping study [5] | Estimates drift within a project and are biased, so poor ground truth [6] | Do not let the author state points |
| Planning fallacy (Kahneman, Tversky; Buehler et al.) [7] | Why authors under-estimate | Classic result (unverified here) | Applies to the author, which is why ticket 02 made estimates derived | Keep estimates out of the authored spec |
| Reference-class forecasting (Flyvbjerg) [8] | Outcomes of comparable past cases | Endorsed by a planning body in 2005; case studies on large UK projects [8] | Needs a defensible reference class; abstract-level evidence only here | Core of the proposal: look up comparable past Runs |
| #NoEstimates critique (Duarte and others) [9] | Replaces estimates with flow and slicing | Practitioner argument; no controlled study found (unverified) | Not a forecast method | Supports the size ceiling: if every Task is capped small, estimate error is capped too |
| Cone of uncertainty (Boehm) [1] | Error narrows as a project matures | Textbook (unverified here) | I found no direct empirical test | A TaskSpec is a late-stage artifact: the cone argues its estimate can be tight only after tests exist |

> Lesson: estimates built from the estimator's own judgment fail; estimates built from logged outcomes of similar work hold up best.

---

## 2. Agent time horizons (METR) and their critics

| Item | Claim | Caveat |
|---|---|---|
| Kwa et al. [10] | 50% time horizon: the human task length an agent completes half the time; doubling about every 7 months since 2019; 50 minutes for a 2025 frontier model | Authors flag external validity; performance is lower on messier tasks [10][11] |
| Ord [12] | Success falls exponentially with human task length: a constant failure rate per human-minute, so a half-life per agent | Fit on one suite; generality left open [12] |
| METR's own limitations note [11] | 50% horizon is imprecise (wide bootstrap intervals); 20% and 80% horizons are not independent estimates; a 50% horizon does not mean tasks below it can be delegated | 98%+ reliability needs a far shorter horizon [11] |
| Outside critique [11b] | The logistic fit adds little over accuracy; the long-task sample is small; public tasks are easy to game | Blog-level, not formal analysis |

What transfers to TaskSpec:

1. **Task length predicts success, but the unit is human time.** The validator has no human time. It must use a proxy (behaviours, diff lines, steps).
2. **A constant-hazard shape is a testable hypothesis, not a fact.** If it holds, `log odds of pass` is roughly linear in a size proxy. The ledger can test this per model (section 6).
3. **80% and 98% reliability needs much smaller Tasks than 50%.** A dispatch gate must use the reliability the work needs, not the headline horizon.
4. **Human forecasts of time are unreliable.** In a randomised trial, developers expected a 24% speedup, measured a 19% slowdown, and still believed in a 20% speedup afterwards [13b]. Never ask the author for an estimate.

---

## 3. Benchmark-derived difficulty

| Item | What it gives | Evidence | Negative result |
|---|---|---|---|
| SWE-bench Verified difficulty labels [16] | Annotator time buckets (under 15 min, 15 min to 1 h, over 1 h) | Labels correlate with gold-patch size [17] | Baseliners took 8 to 84 minutes on four "under 15 min" tasks [10]; the buckets are weakest at the low end |
| Agent Psychometrics (item response theory plus task features) [14] | Per-task difficulty from problem statement, tests, gold patch, repo state; agent ability split into model plus scaffold | Held-out tasks AUC 0.79 to 0.84 vs baseline 0.66 to 0.73; held-out agents 0.92 to 0.93; benchmark transfer weak (0.70 vs 0.57 on one) [14] | Unseen models or scaffolds cannot be predicted; binary outcome only; predictive, not causal [14] |
| What Makes Issue Resolution Hard [15] | Static features of patch, repo, prompt | AUC 0.863; patch fragmentation and repo scale dominate; prompt wording matters mainly for mid-difficulty tasks [15] | One dataset |
| pass@k as difficulty [18] | Per-task pass@1; for one task pass@k = 1 - (1 - p)^k | Simple and ledger-native | Single-rollout proxy only moderately tracks multi-rollout reliability; test-based pass@5 can inflate [18] |
| Human-labelled difficulty vs resource use [13] | Test of the labels above against tokens | Abstract: labels align only weakly with resource use [13] | Difficulty and cost are different quantities |

> Lesson: difficulty is partly predictable from the patch and the tests, but the strongest predictor of an outcome is who runs it.

---

## 4. Token, cost and wall-time prediction

| Item | Finding | Caveat |
|---|---|---|
| How Do AI Agents Spend Your Money [13] | Up to 12 models, 2 harnesses, repeated runs. Costliest run on a task is typically about 2x the cheapest (median 2.03x in one summary); similarly accurate models differ up to 3x; the harness shifts use several-fold and can reorder models; input tokens dominate because history is resent each step; dearer runs are not more accurate | Figures other than the abstract come from search snippets and are unverified |
| Same paper, prediction part [13] | Pre-execution prediction flags over-budget runs and avoids about 31% of cost; agents that explore the repo before predicting do best; models predict their own use poorly (correlation up to 0.39) and under-estimate | Snippet-level for the correlation |
| Spec content changes spend [19] | Cutting a full spec to a bare story raised spend 29.7%; effect ranged 13% to 115% by task; variance unchanged; a predictor fit on one cheap probe was within 36% on unseen tasks (one model, 2,700 runs) | Single model; abstract only |
| Output-length prediction for serving [20] | Length can be predicted from the prompt and refined from hidden states; point estimates fit stochastic decoding poorly, so distributions beat points | Built for schedulers with model internals, not for a validator with a text spec |

Implications:

1. **Cost is driven by turns times context, not by output.** The local ledger agrees in direction: prompt tokens correlate with turns at rho 0.45 (section 6).
2. **Report a range.** With 2x typical spread on identical work, a point estimate is false precision.
3. **A cheap probe run beats a static formula for cost** [19]. The validator cannot run a probe, but a dispatcher could. Record this as a later option.
4. **Reasoning burn is a separate hazard.** Four local failures ended on one 8192-token reasoning-only turn (research 14, G1). No source here predicts it from spec features; the only lead is spec length and rule count (section 5).

---

## 5. Success, failure and spec features

| Item | Finding | Caveat |
|---|---|---|
| Per-step reliability decays with step count; larger models do far more turns; self-conditioning on earlier mistakes [21] | Supports a step-count feature | Synthetic execution task, not repo work |
| Constraint Decay [22] | Pass rate falls about 27 points as structural requirements accumulate (80 greenfield and 20 feature tasks, 8 frameworks) | Backend code only |
| Specification Gap [23] | Removing spec detail dropped single-agent accuracy 89% to 56% on 51 class tasks | Small suite; class generation |
| Ambig-SWE [24] | Natural under-specified issues differ in concrete detail; asking clarifying questions drives the gains | Interactive setting |
| Agent self-assessment [25][26] | Every model tested was overconfident; some agents that pass 22% of the time predicted 77%; discrimination is often better than chance; reasoning models no better; overconfidence worsens during a run | Ranking is usable, level is not |
| Local: research 14 | A 2-function spec passed; a 10-function spec failed on the same cheap model; a 2-file, 25-rule spec failed with no output-size warning | Seven lineages, anecdotal |

I found no paper that fits a model of agent success on a count of spec clauses or words alone.
Constraint Decay [22] is the closest. That is the gap the TaskSpec specification-weight
ceiling fills, and it must be measured here, not assumed.

---

## 6. The local baseline: what the bench already records

Read-only pass over the run ledger: 779 records (734 bench, 45 delegate) across 61 task
ids; the 20 public bench tasks have 480 records with a gate outcome (`pass`, `fail_gate`,
`fail_scope`, `timeout`, `agent_error`). 263 more are `refused` or `infra_error` and carry no
outcome signal.

### 6.1 Already recorded per run

| Group | Fields | Coverage on the 480 |
|---|---|---|
| Outcome | `status` (7 values), `diff_lines`, gate results, scope violations | all |
| Effort | `turns`, `wall_s` | all |
| Tokens | `prompt_tokens`, `generated_tokens` | 377 |
| Reasoning | `reasoning_tokens` | 280 |
| Money | `cost_usd` | 271 |
| Cache | `cached_tokens`, `cache_write_tokens` | present on cloud runs |
| Who | cell (model, runtime, agent), lane, sampling, quant, config hash | all |
| Which task | `task_id`, `task_hash`, `base` | all |

Per task (`task.toml`, joined by `task_hash`): `spec` text, `allowed_paths`,
`forbidden_paths`, `gate` list, `max_diff_lines`, `timeout_s`, `max_turns`, `tags`, and a
`reference.patch`. Each task has 9 to 56 recorded attempts, spread over several cells.

### 6.2 What the pass found

| Check | Result |
|---|---|
| Per-task pass rate, pooled over cells | 0.33 to 1.00; lowest are the two largest-ceiling tasks (90 diff lines) |
| Spearman, spec words vs pass rate (20 tasks) | -0.15 |
| Spearman, `max_diff_lines` vs pass rate | -0.23 |
| Spearman, prompt tokens vs turns (312 passes) | 0.45 |
| Spearman, turns vs diff lines (370 passes) | 0.21 |
| Spearman, spec words vs turns | 0.21 |

Read these as weak, direction-consistent signals, not as fitted effects.

### 6.3 Why the local data cannot yet carry an estimator

1. **Narrow range.** Ceilings run from 10 to 90 diff lines, 1 to 4 write files, 90 to 376 words. Research 14's failed specs sat far outside that (7 files, 10 functions, about 25 rules). Nothing here supports extrapolation upward.
2. **Pooled over executors.** Task pass rate mixes strong and weak models. Without a model term, task difficulty is confounded with who was dispatched. Agent Psychometrics [14] separates the two; a plain average cannot.
3. **Spec features are not stored per run.** They must be rebuilt by joining `task_hash` to `task.toml`. Nothing counts behaviours, MUST clauses, literals, definitions, read-scope size or expected test count.
4. **No typed stop reason of the research 14 kind.** `status` has 7 values, but a length stop, a reasoning-only turn and a cost cap are not separate. Run rule 7 asks for them.
5. **No per-request series.** Only run totals survive, so reasoning burn per request cannot be modelled.
6. **No gate cost.** Authoring cost of the test or gate is not recorded anywhere; bench tasks ship with a finished gate and reference patch.
7. **Task authors are one person and one style.** Reproducibility across authors is untested.
8. **The 20 tasks are public and small.** Delegate-lane records are few (45) and mixed in kind.

### 6.4 What would have to be added to fit an estimator

| Addition | Where | Why |
|---|---|---|
| Spec feature vector, computed once per `task_hash` | validator writes it beside the record | Features and outcomes join without re-parsing text |
| Typed `stop_reason` per rule 7 | runner | Separates length stop, reasoning burn, cost cap, time cap |
| Per-request series: input, output, reasoning tokens, finish reason | usage tee already sees it; persist it | Models reasoning risk and context growth |
| `files_read` and `read_bytes` | transcript | Context size is the cost driver [13] |
| Gate authoring record: author tier, tokens, wall, rework count | new, written by the gate task | Prices rule 6 |
| Stub and mutant results per gate | `model-bench validate` extension | Rule 2 check 3; also a gate-strength feature |
| Repeats per (task, cell), at least 3 | harness policy | Separates task noise from run noise [13] |
| Tasks above the current range, with failures kept | suite growth (tickets 22, 23) | Supplies the range the estimator must cover |

---

## 7. Findings

### 7.1 Features that plausibly predict cost and success, ranked by evidence strength

| Rank | Feature | Predicts | Evidence | Strength |
|---|---|---|---|---|
| 1 | **Executor identity** (model, harness, lane) | success, cost, wall | Held-out-agent AUC 0.92 to 0.93 [14]; harness shifts cost several-fold [13]; local ledger spans many cells | Strong, but an input, not a spec feature |
| 2 | **Output size**: files written, diff lines, patch fragmentation | success, tokens, turns | AUC 0.863 with fragmentation as top driver [15]; correlates with annotator time [17]; research 14 contrast (2 vs 10 functions) | Strong externally; weak locally (rho -0.23, narrow range) |
| 3 | **Step count or task length** (turns, behaviours as proxy) | success | Time-horizon curves [10][11]; exponential decay [12]; per-step decay [21] | Strong in shape; the proxy is unproven |
| 4 | **Context the executor must read** (read scope size, repo scale) | input tokens, cost | Input tokens dominate cost [13]; repo scale is a top driver [15]; local rho 0.45 prompt vs turns | Moderate to strong |
| 5 | **Test and gate features** (scenario count, expected-value concreteness, gate strength) | success | Tests add predictive power over text alone [14]; research 14 runs 4, 5 | Moderate |
| 6 | **Specification weight** (rules, literals, definitions) | success, reasoning burn | Constraint Decay -27 pts [22]; Specification Gap [23]; research 14 run 6 | Moderate externally; local n of 1 |
| 7 | **Under-specification and contradiction** (placeholders, duplicate definitions, "see below") | success | Ambig-SWE [24]; research 14 run 5 | Moderate; checkable by lint |
| 8 | **Spec completeness** | tokens | Bare story costs 29.7% more tokens [19] | Moderate, one model |
| 9 | Spec word count | success | Local rho -0.15 | Weak; a poor stand-in for rank 6 |

Weak or negative, do not use as inputs:

1. Author or annotator time labels. Low-end buckets are wrong by large factors [10], and labels align weakly with resource use [13].
2. Story points. Biased and drift over time [6].
3. LLM self-estimates of tokens or success. Under-estimate use (correlation up to 0.39) [13] and are overconfident [25][26]. The ranking is mildly useful; the level is not.
4. Run-to-run cost as if it were a task property. About a quarter of log-token variance is noise on a repeated task [13] (snippet-level figure).

### 7.2 Proposal: how the validator estimates from a TaskSpec alone

Principle: **the estimate is a lookup into logged outcomes of comparable Runs, with an explicit statement of how comparable they are.** No authored numbers. No model-judged numbers.

**Step 1. Extract a feature vector (deterministic, no model).**

| Group | Features |
|---|---|
| Output | assets, write-scope files, size ceilings (diff lines) |
| Weight | test scenarios, MUST and MUST NOT clauses, distinct behaviours, exact literals, definitions |
| Context | read-scope files and bytes, refs |
| Gate | gate kind (executable test, grep, none), expected-value count, stub and mutant result |
| Lint | placeholder tokens, duplicate definitions of one term, open questions |
| Human | `human_needs` count and timing |

The controlled vocabulary of ticket 07 is what makes counting clauses and behaviours
deterministic; free prose would need a model to count.

**Step 2. Take the executor as an explicit parameter.** The estimate is per lane and tier. A spec has no estimate "in general". Where the dispatcher has not chosen, the validator emits one row per candidate tier.

**Step 3. Apply hard rules first (no data needed).** These come from failures already seen.

| Rule | Output |
|---|---|
| Any lint finding | `unfit`, with the finding |
| Gate dry-run fails, or passes at base, or passes on a stub | `unfit` |
| Output or weight over a ceiling | `unfit` |
| Mid-run `human_needs` and unattended dispatch | `not dispatchable` |
| Weight at or above the largest value ever seen to pass on this tier | `reasoning risk: high`, advise split |

**Step 4. Reference-class lookup.** For each candidate tier:

1. Select past Runs of that tier whose feature vector is near the spec's (nearest neighbours on log-scaled output, weight and context, plus exact match on gate kind).
2. Report quantiles, never a mean: p10, p50, p90 of turns, wall, input tokens, output plus reasoning tokens, cost.
3. Report success as a count and an interval: `k passes of n comparable Runs, 80% interval`. Never a bare percentage.
4. Apply the pooled-model correction: pass odds are modelled as ability of the tier minus difficulty of the spec (item response form [14]), so a spec run only on strong tiers still gets a weak-tier estimate with a wider interval.
5. Hold-out check: before an estimator version is used, its intervals must cover at least 80% of outcomes on a held-out slice of the ledger. If not, it ships as "uncalibrated" and says so.

**Step 5. Say how much data supports the number.**

| Support (comparable Runs, n) | The validator prints |
|---|---|
| n of at least 15 and spec inside the observed feature range | Quantiles and success interval, labelled `calibrated` |
| 5 to 14, or one feature at the edge of the range | Same, labelled `thin`, interval widened, no cost point |
| 1 to 4, or any feature outside the observed range | `insufficient data`: print only ceiling-derived upper bounds (max turns x tier context growth, timeout, run caps) and name the missing coverage |
| 0 | `no estimate`; advise running a probe Task or splitting down to the observed range |

The numbers 15 and 5 are starting values, to be set by the hold-out check, not argued.

**Step 6. Never invent.** "Insufficient data" is a first-class output with a reason code, the
same way the bench ledger holds an absent value rather than a null. A validator that always
answers will be wrong with confidence, which is what the author-estimate rule was written to
prevent.

**Step 7. Feed the loop.** Each Run appends its realised vector, tier and typed stop reason. The estimator version is pinned in the validator output, so an old estimate stays reproducible and a new version can be scored against the old on the same Runs (ticket 21's method).

Later option, not part of v1: a dispatcher-side cheap probe run to estimate cost per task, which a study found predicts unseen-task spend within 36% [19].

### 7.3 How the estimate expresses the two size ceilings and gate-authoring cost

**Output volume ceiling** (assets, diff lines)

1. The ceiling is a spec decision. The estimate does not set it.
2. For each tier, print the predicted p50 and p90 of realised diff lines and the share of comparable Runs that exceeded the ceiling. A ceiling that comparable Runs often exceeded is flagged `too tight`; one never approached is flagged `loose`.
3. Print files written against the write-scope size. Excess is already `fail_scope` and needs no model.

**Specification-weight ceiling** (scenarios, MUST clauses, behaviours)

1. Define weight as a sum of counted units, one unit per distinct behaviour, MUST or MUST NOT clause, exact literal group and definition. The unit definition is itself a hypothesis; ticket 05 fixes it and ticket 21's experiment tests it.
2. Print weight in bands, each band carrying its observed pass interval and its reasoning-burn rate per tier. Example shape: `weight 24: band 20 to 30, 0 of 3 comparable Runs passed on tier B, no Runs on tier A`.
3. Where the band has no data (today: everything above about 25 units), print `unmeasured`, not an extrapolation.
4. Rank weight and output volume separately. A spec may be small in output and over its weight ceiling; the failed 2-file, 25-rule spec is the test case. Both must be printed even when only one fires.

**Gate-authoring cost** (rule 6)

1. Print it as its own line, on the tier that authors gates, not folded into execution.
2. Decompose into four items: gate authoring, reference or stub authoring (needed for the rule 2 checks), gate dry-run, and review.
3. Estimate authoring tokens from scenario count and expected-value count, using gate-authoring records once they exist.
4. Until those records exist, print `gate authoring: no data` plus the count of scenarios the gate must cover. Never fill it with a guess, because a missing figure here is the cost rule 6 warned about.
5. If the gate is its own Task, its estimate is computed from its own TaskSpec by the same procedure, and the implementation Task's estimate lists it as a prerequisite cost.

### 7.4 Ranked recommendation

1. **Adopt the reference-class estimator with explicit support labels (7.2).** It is the only method here that needs no authored or model-judged numbers and degrades honestly.
2. **Condition every estimate on executor tier.** Executor identity is the strongest predictor [14][13]; ignoring it would be the largest single error.
3. **Print ranges and counts, never points.** Cost has about 2x same-task spread [13] and a handful of local failures per task.
4. **Add the recording fields in 6.4 before fitting anything.** Typed stop reasons, per-request series and spec feature vectors are the cheapest changes with the largest payoff.
5. **Test the two open hypotheses locally:** that log pass odds fall linearly with a size proxy (constant hazard [12]), and that counted spec weight predicts reasoning burn. Both belong in ticket 21's arms.
6. **Treat the dispatch gate as the first user of `insufficient data`.** Refuse unattended dispatch above the observed range rather than guess.

---

## 8. Reproducibility notes

1. Web figures are from abstracts and snippets; secondary figures (median 2.03x, 25% variance share, 30x maximum spread) are unverified and should be checked against the paper before being quoted.
2. Venue and version labels (2026 preprints, workshop and conference tags) were taken from search results and not independently confirmed.
3. Classical items [1][7][9] are cited from memory of well-known work and were not re-fetched.
4. The local correlations use pooled, unequal-n data from several cells with no model term. They are descriptive. No interval or significance is claimed.
5. Time-horizon estimates carry wide intervals even for their authors [11]. Do not copy a doubling time into any TaskSpec rule.

---

## Sources

1. B. Boehm, Software Engineering Economics (1981); COCOMO II (2000). Book-level reference, unverified.
2. IBM Research, Bayesian analysis of empirical software engineering cost models. https://researcher.ibm.com/publications/bayesian-analysis-of-empirical-software-engineering-cost-models
3. Research Square preprint on COCOMO II on heterogeneous data (not peer reviewed). https://www.researchsquare.com/article/rs-8623983/latest.pdf
4. Jorgensen and Shepperd, A Systematic Review of Software Development Cost Estimation Studies, IEEE TSE 33(1), 2007. https://www.simula.no/research/systematic-review-software-development-cost-estimation-studies
5. Mapping study on agile estimation, IWSM Mensura 2018. https://ceur-ws.org/Vol-2207/IWSM_Mensura_2018_paper_9.pdf
6. Tawosi, Moussa, Sarro, story-point estimation and bias, ESEM 2022. https://solar.cs.ucl.ac.uk/pdf/tawosi2022esem.pdf
7. Kahneman and Tversky (1979); Buehler, Griffin, Ross (1994), on the planning fallacy. Unverified.
8. Flyvbjerg, Curbing Optimism Bias and Strategic Misrepresentation in Planning: Reference Class Forecasting in Practice, European Planning Studies 16(1), 2008. https://ora.ox.ac.uk/objects/uuid:82761425-46df-4200-9ef1-b611d73433af
9. #NoEstimates, practitioner movement (Duarte and others). Unverified.
10. Kwa et al., Measuring AI Ability to Complete Long Tasks, arXiv:2503.14499. https://arxiv.org/abs/2503.14499
11. METR, notes on time-horizon limitations, 2026-01-22. https://metr.org/notes/2026-01-22-time-horizon-limitations/
    11b. LessWrong critiques: https://www.lesswrong.com/posts/2RwDgMXo6nh42egoC/how-to-game-the-metr-plot and https://www.lesswrong.com/posts/3SywPAjGQWCtQFafb/you-re-gonna-need-a-bigger-boat-benchmark-metr
12. Ord, Is there a half-life for the success rates of AI agents?, arXiv:2505.05115. https://arxiv.org/abs/2505.05115
13. How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks, arXiv:2604.22750. https://arxiv.org/abs/2604.22750
    13b. METR, early-2025 experienced open-source developer study, arXiv:2507.09089. https://arxiv.org/pdf/2507.09089
14. Agent Psychometrics: Task-Level Performance Prediction in Agentic Coding Benchmarks, arXiv:2604.00594. https://arxiv.org/html/2604.00594
15. Al-Haque and Johnson, What Makes Software Issue Resolution Tasks Difficult for Agents?, arXiv:2608.18280. https://arxiv.org/abs/2608.18280
16. OpenAI, Introducing SWE-bench Verified. https://openai.com/index/introducing-swe-bench-verified/
17. Epoch AI, What skills does SWE-bench Verified evaluate? https://epoch.ai/blog/what-skills-does-swe-bench-verified-evaluate
18. Beyond Pass@k: Measuring Reliability and Security of Agentic Code Generation, arXiv:2608.14711. https://arxiv.org/pdf/2608.14711 ; pass@k scaling note: https://kurtosis.github.io/scaling/2025/06/01/pass_at_k_scaling.html
19. Can your AI agent be cheaper? Task specifications and token spend, arXiv:2608.25399. https://arxiv.org/abs/2608.25399
20. Predicting LLM Output Length via Entropy-Guided Representations, arXiv:2602.11812 https://arxiv.org/abs/2602.11812 ; Scheduling with uncertainty-aware length predictions, arXiv:2604.00499 https://arxiv.org/abs/2604.00499
21. Sinha et al., The Illusion of Diminishing Returns: Measuring Long Horizon Execution in LLMs, arXiv:2509.09677. https://arxiv.org/abs/2509.09677
22. Constraint Decay: The Fragility of LLM Agents in Backend Code Generation, arXiv:2605.06445. https://arxiv.org/abs/2605.06445
23. The Specification Gap: Coordination Failure Under Partial Knowledge in Code Agents, arXiv:2603.24284. https://arxiv.org/abs/2603.24284
24. Ambig-SWE, arXiv:2502.13069. https://arxiv.org/pdf/2502.13069v3
25. Do Large Language Models Know What They Are Capable Of?, arXiv:2512.24661. https://arxiv.org/abs/2512.24661
26. Agentic Uncertainty Reveals Agentic Overconfidence, arXiv:2602.06948. https://arxiv.org/abs/2602.06948
