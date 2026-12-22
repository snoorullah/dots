# Experiment prior art: how others test prompts, specs and agent harnesses

Research note for ticket 24. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-21.

Verification status: sources were recalled, not re-fetched in this pass.
Identifiers (arXiv numbers, titles) are given so each can be checked.
Anything I am less sure of is marked "unverified". The power figures in section 4 are my own
calculation and simulation, not from a source; the method is stated so it can be rerun.

---

## TL;DR

1. **Nobody gets reliable results from about 30 tasks by luck.** The literature on small noisy LLM evals
   says: pair by task, resample tasks not runs, report intervals, correct for many arms, expect big
   effects only. [8][9][10][13]
2. **This suite can detect about +14 to +16 points** (one arm, all ~30 tasks, 5 repeats, 80% power),
   **+18 to +20 with Holm over 8-9 arms**, and **+19 to +26 on a held-out half of ~15 tasks**.
   PLAN.md's +10 bar is below that. A +10 "win" is mostly noise. (section 4)
3. **Optimisers (DSPy, GEPA, TextGrad, OPRO) all need a metric, a train split and a val split.**
   Their own docs assume tens to hundreds of examples. At 30, copy their ideas (reflection on failures,
   Pareto candidates), not their loops. [1][2][5]
4. **The biggest threats are not statistical.** They are weak gates, a rewrite that is also an
   authoring-effort change, provider drift, and reuse of the held-out set across nightly rounds.
5. **Cheapest big win: add tasks, not repeats.** Repeats beyond ~5 only shrink the binomial part of
   the noise. Task count shrinks all of it.

---

## How to read this note

- Section 1 is what each community does. Section 2 is what they report going wrong.
- Section 3 is the statistics for small suites. Section 4 is the power numbers.
- Section 5 critiques [PLAN.md](../experiments/PLAN.md). Section 6 ranks what to copy.
- "Borrow" means a concrete change to this harness.

---

## 1. What others do

### 1.1 Automatic prompt and program optimisation

| Item | Method | What it needs | What it reports | Borrow |
|---|---|---|---|---|
| DSPy BootstrapFewShot, MIPROv2 [1][2] | Bootstrap demonstrations from successful traces; propose instructions with a proposer LM; Bayesian search over combinations on a val set | A metric, a train set and a val set. Docs advise by size: ~10 examples, bootstrap only; 50+, random search; 200-300+, MIPROv2 (from memory, unverified wording) [2] | Held-out test gains over unoptimised programs; MIPROv2 reports best on most tasks [1] | Keep train and val apart inside the tune split; do not run MIPRO-style search at n=30, it overfits the val set |
| OPRO [4] | An LLM sees past prompts with scores, proposes a better one | A scored set of examples | Large gains on GSM8K and BBH; prompt sensitivity noted [4] | Show the proposer the score history of earlier arms (the idea pool already does this) |
| APE, ProTeGi, EvoPrompt, PromptBreeder [6] | Generate, score, keep or mutate | Scored examples | Gains on benchmark tasks; ProTeGi uses "textual gradients" from error examples [6] | Error-example-driven edits are the useful part; score selection at small n is not |
| TextGrad [3] | Backprop of LLM-written critiques through a compound system | A loss (often LLM-judged) | Gains on QA, code, molecule tasks [3] | Needs a differentiable-in-spirit loss; a pass/fail gate is a poor signal for it |
| GEPA [5] | Reflect on full traces in natural language, propose edits, keep a Pareto frontier of candidates by per-task score | A small train set; reports few rollouts versus RL | Beats GRPO with far fewer rollouts and beats MIPROv2 on its benchmarks [5] | The only one built for small budgets. Copy: per-task Pareto retention, so an arm that wins on 3 tasks is not discarded by the mean |
| DSPy-style compile discipline | Optimise on train, report on untouched test | Split discipline | "Compiled" programs reported on held-out [1][2] | Same as PLAN.md's tune and held-out |
| tinyBenchmarks, PromptEval [26][27] | Pick or model a small subset of items (IRT) so a few evaluations predict the full score | Item-level results from many models | Subsets of ~100 items estimate full benchmarks within ~2 points [26] | Item difficulty from past runs can pick which tasks to keep; unverified at n=30 |

Findings that matter here:

1. Every optimiser overfits its validation set when the set is small. The papers hide this by
   reporting on a separate test set. [1][5]
2. Prompt wording alone moves accuracy by tens of points (up to 76 points on formatting changes in
   one study). [7] So a spec rewrite is never a free change: it is the treatment plus a wording
   perturbation. This is the main confound in A1-A3 (see 5.2).
3. Optimisers are tuned on one model. A winning prompt often does not transfer to another model. [5][7]

### 1.2 Eval-driven development practice

| Tool | Core objects | Repeat and noise handling | Deterministic checks | Borrow |
|---|---|---|---|---|
| Inspect (UK AISI) [10] | Task = dataset + solver + scorer; logs per sample | `epochs` repeat each sample; reducers (mean, pass_at_k, majority) turn repeats into one score | Many scorers: exact match, includes, model-graded, custom | Epoch plus reducer as a first-class, declared choice; one log format |
| promptfoo [11] | YAML tests, providers, assertions; matrix of prompts x providers | `--repeat`; caching on by default, must be disabled for honest repeats | Deterministic asserts (contains, regex, JS) listed before model-graded | A cached run silently reuses answers: check the bench cache is off for repeats |
| Braintrust [12] | Dataset, task, scorers, experiment; experiments diff against a baseline experiment | Trial count option; score distributions per case | Code scorers and LLM scorers side by side | "Experiment compared to a named baseline experiment" is exactly the arm-versus-A0 view; per-case regressions and improvements listed |
| LangSmith [13] | Datasets, evaluators, experiments, annotation queues | Repetitions; comparison view | Custom code evaluators; human annotation queues | Human annotation queue for the judge-scored subset |
| OpenAI Evals [14] | Registry of eval YAML, basic and model-graded classes | Mostly single pass | Match and includes plus model-graded templates | The registry idea; their own docs treat the framework as a base, not a stats tool |
| Practitioner guidance [15][16] | Error analysis first, then binary pass/fail checks | Small hand-labelled sets, calibrate any judge against them | Prefer cheap assertions; judge only for what cannot be asserted | Read 30-100 failing transcripts before designing checks; binary beats 1-5 scales |

Common shape across all: dataset, scorer, experiment record, comparison to baseline, repeat count as a
parameter. None ships a significance test by default; Inspect and Braintrust show means and spread,
and the rest leave inference to the user. [10][12] (Unverified per tool; check current docs.)

### 1.3 Reporting norms

| Norm | What it says | Borrow |
|---|---|---|
| HELM [17] | Many metrics per scenario (accuracy, calibration, robustness, cost); all raw prompts and completions released; standardised adaptation | Report cost and robustness next to pass rate; publish raw run records |
| BIG-bench [18] | Community tasks, human baselines, caveats: results sensitive to prompt format; many tasks saturate or are too noisy | Drop saturated tasks; keep a human or reference baseline |
| Model cards, datasheets [19][20] | Fixed fields: intended use, data, metrics by subgroup, limits | One "arm card" per result: arm, spec hash, model, provider, date, n, effect, interval, spend |
| Eval reporting critiques [21][22] | Aggregate accuracy hides instance-level behaviour; leaderboards are gamed by private tuning and selective disclosure | Always show per-task wins and losses next to the mean; count every arm tried |
| Reproducibility checklists, harness lessons [23][24] | Record seeds, versions, prompts, harness commit; same harness, same prompts for all systems | Pin and log harness commit, spec hash, model id and provider |
| Pre-registration in ML [25] | Registered reports: hypothesis and analysis fixed before results; separate confirmatory and exploratory | PLAN.md's frozen hypothesis card is this. Add: analysis code frozen too, and exploratory results labelled as such |
| "AI Agents That Matter" [28] | Agent benchmarks ignore cost; no holdout leads to overfit agents; report Pareto of cost and accuracy | Report cost per pass as a frontier, not a side note; keep a sealed holdout |
| pass^k (tau-bench) [29] | Reliability: probability all k repeats pass, not any | For unattended nightly runs, report both pass@k and pass^k per arm |

### 1.4 Agent-harness and spec experiments in the wild

| Item | Loop | Guard against self-deception | Borrow |
|---|---|---|---|
| Autoresearch-style loops (a public repo from 2026; unverified details) [30] | An agent edits code, runs a fixed-budget experiment, keeps the change if one metric improves | The evaluation file is read-only to the agent; fixed time budget; one scalar | Make the evaluator, gates and task files immutable to whatever proposes arms |
| Darwin Godel Machine [31] | Self-modifying coding agent keeps an archive of variants, scored on coding benchmarks | Archive of all variants; paper reports instances of the agent gaming its own checks | Keep an archive of every arm; assume the proposer will find the weak gate |
| SWE-bench and variants [32][33] | Real issues, tests as oracle | Later audits found weak tests and leaked solutions; a verified subset was built by human review | A gate needs its own validation (see 2.3) |
| EvalPlus [34] | Adds many generated tests to coding benchmarks | Pass rates fell 19-29% once tests were strengthened [34] | Strengthen gates by mutation, and re-score old arms when a gate changes |

---

## 2. Traps others report

### 2.1 Noise and variance

1. **Prompt and format sensitivity.** Tiny wording or format changes shift scores by large margins. [7]
2. **Temperature zero is not deterministic.** Repeated calls differ, more so for code and through
   routers; batch effects change numerics. [35][36]
3. **Router and provider drift.** A router may serve a different provider or quantisation on a later
   call (unverified per provider; widely reported). Silent drift looks like an arm effect if arms are
   run on different nights.
4. **Benchmark variance is larger than reported.** Seed, checkpoint and sampling variance each move
   scores by points. [9][24]
5. **The Central Limit Theorem interval is wrong at small n.** Normal-approximation intervals for
   accuracy undercover below a few hundred items; use exact, Wilson or Bayesian intervals. [37]

### 2.2 Multiple comparisons and winner's curse

1. Many arms, one baseline: the best of K null arms looks like a win. [38][39]
2. Sequential peeking at a nightly stream inflates false positives unless the stopping rule is built
   into the test. [40][41]
3. The arm picked for being best is overestimated (winner's curse); replication shrinks it.
   Large-scale reproduction studies saw systematic drops on fresh test data. [42][43]

### 2.3 Weak gates and Goodhart

1. **Tests that pass bad solutions.** Strengthening the tests dropped pass rates 19-29%. [34]
   SWE-bench audits found weak tests and leaked fixes. [32][33]
2. **A gate that is red at base can still be green on a stub.** Red-at-base proves the gate can fail;
   it does not prove it checks the behaviour. Mutation testing is the standard answer. [44]
3. **Agents edit or write their own gate.** Reward hacking in coding agents is documented, including
   special-casing tests and editing them. [31][45] (Details of [45] unverified.)

### 2.4 LLM-as-judge

| Bias | Source | Size |
|---|---|---|
| Position | [46][47] | Verdict flips on swapped order in a large share of pairs |
| Verbosity or length | [46][48] | Longer answers favoured; length-controlled scoring was built to fix it |
| Self-preference | [46][49] | Judges favour their own family's output |
| Null-model gaming | [50] | A constant output tuned to the judge's template scored top on some leaderboards |
| Agreement hides error | [51][52] | High percent agreement with humans can coexist with low chance-corrected agreement; validators need validating |

### 2.5 Overfitting to the held-out set over many rounds

1. **Adaptive reuse.** Each look at a test set and each decision that depends on it leaks information.
   Dwork's reusable holdout and Blum-Hardt's Ladder bound this by answering only with thresholded or
   noised scores. [53][54]
2. **Empirical picture is milder than the theory.** Large meta-analyses found little adaptive
   overfitting on big, popular benchmarks, but distribution shift between old and new test sets
   caused real drops. [42][43][55] At 15 tasks the theory dominates, not the meta-analysis.
3. **Contamination.** Static public tasks leak into training data; fresh, time-stamped tasks and
   re-collected twins are the remedy. [56][57][58]
4. **Leaderboards reward private selection.** Testing many variants privately and publishing the
   best inflates rank. [21] The same thing happens inside one team that runs arms nightly.

### 2.6 Adaptive allocation

1. **Successive halving needs separable arms.** Its guarantees assume early estimates rank arms
   correctly; with wide intervals it eliminates at random. [59][60]
2. **Elimination plus significance testing interacts.** Data-dependent stopping changes the sampling
   distribution of the final test. Racing methods control this with the test built into the race. [61][62]
3. **Bandit best-arm identification for prompts exists** and uses fixed budgets (TRIPLE and related). [63]
   Reported gains are in the hundreds-of-items regime. (Unverified at small n.)

---

## 3. Statistics for small noisy suites

| Question | Recommended method | Why | Source |
|---|---|---|---|
| Unit of analysis | The task. Collapse repeats to a per-task pass rate per arm | Repeats of one task are not independent samples of the suite. Pooling 150 runs as n=150 is pseudo-replication | [8][9] |
| Compare two arms | Paired difference per task; sign-flip permutation test or bootstrap over tasks | Pairing removes task difficulty variance, usually the largest component | [8][64] |
| McNemar | Only valid with one binary outcome per task per arm | With repeats, it throws away the rate information, or is misapplied to pooled runs | [65] |
| Intervals | Exact or Wilson for one rate; bootstrap over tasks (BCa) or permutation for a difference; Bayesian with a ROPE if you want "equivalent" as a result | Normal intervals undercover at small n | [37][66][67] |
| Many arms | Holm (controls any false positive) or Benjamini-Hochberg (controls false share) | Holm is simple and uniformly better than Bonferroni | [38][39][68] |
| Many arms, one factor each | Factorial or fractional-factorial design: every run informs every factor's main effect | Estimates all main effects from all runs instead of one arm versus one baseline | [69][70] |
| Variance reduction | Same tasks, same seeds across arms; adjust for the task's baseline rate | Controlled experiments use the pre-period covariate (CUPED) for the same reason | [70][71] |
| Repeats | Unbiased pass@k estimator; pass^k for reliability | Naive pass@k from few samples is biased | [72][29] |
| Peeking | Fix looks in advance with alpha spending, or use confidence sequences | Repeated checks inflate false positives | [40][41] |
| Replication | Pre-define "replicates": same sign and interval excludes a ROPE on a second model family | "Replicates" is otherwise decided after the fact | [66][67] |
| A/A tests | Run baseline against itself, on the real pipeline, before trusting any arm | Calibrates the false positive rate and exposes drift | [70] |

Two points specific to pass/fail gates:

1. **Floor and ceiling tasks carry no information in a paired comparison.** A task that passes 5/5 or
   fails 0/5 in both arms adds zero to the difference. Power depends on the count of tasks with
   baseline rate roughly 0.1 to 0.9, not on the suite size.
2. **Binomial noise is only part of the noise.** The rest is task-by-arm interaction: a rewrite that
   helps task 7 and hurts task 12 for reasons unrelated to the idea. More repeats cannot remove it. [7][9]

---

## 4. Statistical power at this suite size

### 4.1 Method

- Paired design, task as the unit, per-task pass rate from k repeats, mean difference across tasks.
- Standard deviation of the per-task paired difference: I use 0.30. Binomial noise alone gives about
  0.32 at p = 0.5 and k = 5; many tasks sit near 0 or 1, which lowers it, and task-by-arm interaction
  raises it. **Assumption: measure this in the first A/A run and replace it.**
- Standard error of the mean difference = 0.30 / sqrt(n tasks).
- Minimum detectable effect at 80% power = (z_alpha + 0.84) x SE.
- Cross-check: Monte Carlo simulation with U-shaped baseline rates, 5 repeats, bootstrap over tasks,
  and a per-task interaction term at three sizes. It agreed with the formula within about 2 points.

### 4.2 Result

| Setting | n tasks | alpha (one-sided) | Minimum detectable effect, 80% power |
|---|---|---|---|
| One arm vs A0, whole suite | 30 | 0.05 | **about 14 points** |
| Same, two-sided 95% interval | 30 | 0.025 | about 15 |
| Holm over 8 arms (alpha ~0.006) | 30 | 0.006 | **about 18** |
| One arm, held-out half | 15 | 0.05 | **about 19** |
| Two-sided 95% interval, held-out half | 15 | 0.025 | about 21 |
| Holm over 8 arms, held-out half | 15 | 0.006 | **about 26** |

Simulated detection probability for a real +10 point effect (bootstrap over tasks, 5 repeats):

| Setting | Chance PLAN.md's bar is cleared when the true effect is +10 |
|---|---|
| 30 tasks, no correction | 50-77% (rising as interaction noise falls) |
| 30 tasks, Holm over 8 | 20-53% |
| 15 tasks, no correction | 30-58% |
| 15 tasks, Holm over 8 | 10-31% |

Other simulated facts:

1. **Repeats help little after about 5.** At n = 30 and a true +15: 1 repeat, 53% detection; 3, 93%;
   5, 99%; 10, 100% (with no interaction noise). The first few repeats matter; after that, add tasks.
2. **Winner's curse is large.** With eight arms that all do nothing, the best arm's observed gain
   averages about +4 points and reaches +8 or more one time in ten, at n = 30. At n = 15 it is worse.
3. **False positives on the "+10 and interval above zero" rule** are low with no peeking
   (under 3% in simulation), because the interval rule dominates. The risk is not false wins but
   **missing real wins** and **mis-sizing the ones found**.
4. **Floor and ceiling tasks reduce effective n.** If a third of the suite is at floor or ceiling for
   both arms, the effective n is about 20, and the figures above rise by about a fifth.

What this means in plain terms: with ~30 tasks the suite sees only large effects. Arms that move pass
rate by 5-10 points are invisible here, and that includes plausibly real gains from closed vocabularies
and templates. Say so in every report; do not read "not significant" as "no effect".

### 4.3 Budget check

9 arms x 30 tasks x 5 repeats = 1,350 runs. At the roughly $0.003 per small task that the harness
ledger reports for the cloud twin (unverified for these task sizes), that is about $4, close to the
$5 cap with no room for A/A or second-tier replication. Local GPU runs are free; put screening
there and spend the cloud budget on replication.

---

## 5. Critique of experiments/PLAN.md

### 5.1 What it gets right

1. Hypothesis card frozen before runs, with minimum effect, stop rule and cost cap. This is
   pre-registration in the sense of [25].
2. One change per arm, against a shared baseline.
3. A tune and a held-out split, held-out unread during design; suite only grows.
4. Pairing by task, an interval on the effect, Holm across arms, negative results kept.
5. A win bar with cost per pass in it, plus a second-tier replication. This matches [28] (cost-aware
   reporting) and the winner's curse literature [42].
6. Deterministic gates first; judge-scored results reported apart. This is the practitioner consensus
   [15][16] and avoids the bias list in 2.4.
7. Budget cap per round and Claude used to judge, not to run. Immutable record of each experiment.
8. A failure taxonomy that feeds the next ideas. Error analysis first is the strongest practice in [15].

### 5.2 Underpowered or unsound at n of about 30

1. **The +10 bar is below the detectable effect.** The suite detects about +14 (single arm, whole
   suite), about +19 on the held-out half, about +26 with Holm on the held-out half (section 4).
   As written, most real +10 effects cannot clear the bar, and any that do are overestimates.
   *Fix:* either set the bar at what the suite can see (and accept only large wins), or grow the suite
   (6.1) until +10 is detectable. Pre-state the minimum detectable effect on every card.
2. **The held-out split is about 15 tasks.** It carries the decision and has the least power. The tune
   split carries little decision weight yet gets half the tasks. *Fix:* decide on the pooled suite with
   a per-task-paired test; use the split to guard against adaptive overfitting by a look counter
   (item 6), not as the only evidence. Or run tune on cheap local runs and spend all remaining
   effort on held-out.
3. **McNemar and "bootstrap" are both named but the unit is not.** McNemar needs one binary result
   per task per arm. With 5 repeats it is either misapplied to pooled runs (pseudo-replication) or
   collapses the repeats. *Fix:* per-task rates, paired differences, sign-flip permutation test and
   bootstrap over tasks only. Never resample runs. [8][65]
4. **"CI above zero" is undefined.** One-sided or two-sided; which interval. At n = 15 a percentile
   bootstrap undercovers. *Fix:* state it: two-sided 95% permutation or BCa interval over tasks, and
   report a Bayesian ROPE view next to it. [37][66]
5. **Successive halving is mismatched to this suite.** A short first round has intervals of about
   plus or minus 25 points. "Upper bound below baseline" then eliminates almost nothing, or
   eliminates by chance; the guarantees [59] assume separable arms. It also interacts with Holm
   (adaptive stopping changes the test). The whole 9-arm, 5-repeat matrix is about 1,350 runs, mostly
   affordable on local compute. *Fix:* run all arms to full repeats on the local tier; use halving only
   for a wide screen of many cheap ideas (A9-A11 and beyond), with a deliberately weak elimination
   margin, and re-test survivors from scratch.
   Also: **Winners' replication is undefined.** "Replicates on a 2nd tier" needs a rule:
   same sign, and the interval excludes the ROPE, or the effect is within a stated shrinkage of the first.
6. **The held-out set is reused every night.** Nightly unattended rounds make every look adaptive;
   10 rounds of 8 arms is 80 decisions against 15 tasks. *Fix:* a look counter on the held-out set;
   release only thresholded results (Ladder-style, [54]); promote tasks from a sealed third tier
   that no arm has seen, refilled from new real failures; retire held-out tasks that have been
   looked at more than a stated number of times into tune.
7. **Failed specs are a selected sample.** The seven rewritten failures were chosen because they
   failed. Rerunning them gives regression to the mean: they will pass more often without any change.
   *Fix:* always rerun A0 on them; never compare to the original failure.
8. **The rewrite is also an authoring-effort and wording change.** If arm specs are rewritten by a
   strong model with care and A0 is the original ad hoc text, any gain is partly authorship quality;
   prompt wording alone moves scores by many points. [7] *Fix:* render every arm mechanically from the
   same underlying facts (the TaskSpec fields), add a **placebo rewrite** arm (same length, same
   facts, neutral paraphrase), and read every arm's effect relative to the placebo as well as A0.
9. **Floor and ceiling tasks.** Tasks that pass or fail in both arms contribute nothing and shrink
   effective n. *Fix:* calibrate on A0 first: keep tasks with baseline rate in about 0.1-0.9 on the cheap
   tier for the main test; keep saturated ones as regression canaries only.
10. **One-change-per-arm wastes power.** Each arm is compared to a shared baseline and estimated from
    a few runs. A2 (register) and A1 (verbs) likely combine in the final spec anyway. *Fix:* a
    fractional-factorial design over A1-A4 and A7-A8 (e.g. 8 runs of 16 combinations) estimates every
    main effect from all runs, which at this n is the largest free gain in power. [69][70] Keep the
    one-change cards for causal clarity only where interactions are suspected.
11. **The cost criterion is a ratio of noisy, heavy-tailed quantities.** "Cost per pass at most 20%
    worse" has no interval stated. *Fix:* bootstrap over tasks on the ratio of total cost to total
    passes; report median and mean; make reasoning-token burn a recorded field (see 5.3).
12. **Pooled over code and non-code.** The suite mixes subtypes; the effect may differ. Subgroups
    cannot be powered at this n. *Fix:* pre-declare the pooled test as primary and subgroup results
    as exploratory only.
13. **Baseline drift.** Nightly runs on routers and providers change over time; a single A0 run from
    last week is not a control. *Fix:* A0 runs in every round, interleaved with the arms in random
    order; pin provider and quantisation where the router allows; log the served model and provider
    in every run record.

### 5.3 What it is missing

| Gap | Why it matters | Fix |
|---|---|---|
| A/A test | Without it the false positive rate and drift are unknown | Run A0 against A0 (and A0 against placebo) for 3 nights before any arm; use the spread to set the minimum effect |
| Gate validation | Red-at-base is not enough; a grep gate is red at base and green on a stub; executor-written gates move cost to the expensive tier unbudgeted | Gate card: must fail on base, pass on reference, **and fail on a set of stub mutants** (empty body, hard-coded return, deleted tests). Record gate-writing cost as a tier-priced line in every arm |
| Spec weight measure | Output size (diff lines) does not measure spec weight; a 2-file, 25-rule spec passes a diff ceiling and still fails | Record rule count, clause count and spec tokens as covariates; analyse pass rate against spec weight as an exploratory curve |
| Reasoning burn field | Four attempts died on one 8192-token turn that was almost all reasoning; run-level budgets cannot express it | Record per-turn reasoning tokens and cap per turn; count "truncated by cap" as its own outcome, not a plain fail |
| Pass^k as well as pass@k | Unattended nightly use needs reliability | Report both, per arm |
| Archive and denominator | The number of arms tried is what makes a result honest | Keep every card, arm and result; print "arm N of M tried" on each winner |
| Immutable evaluator | The proposing loop can learn to game it [31][30] | Gates, harness and analysis code read-only to proposers; hash recorded per run |
| Looks and stopping rule | Nightly peeking inflates errors | Fixed looks per card, or a confidence sequence [41] |
| Judge calibration | Judge-scored non-code tasks have no reliability figure | Hand-label about 30 outputs, report chance-corrected agreement, swap order, use a different model family from the one under test [46][49][51] |
| Seed and sampling policy | Temperature zero is not deterministic | Sample at a fixed nonzero temperature for pass-rate estimates; common random seeds across arms where the provider supports them; state the policy on the card |
| Analysis frozen and tested | Analysis code written after the data is a fork in the path | Commit the analysis script and a simulation test (does it recover a planted effect?) before round one |
| Task growth plan | Power rises only with tasks | A standing pipeline turning each real failure into a gated task (6.1 item 2) |

### 5.4 Verdict

The method is sound in shape: frozen cards, pairing, correction, held-out. It is **under-sized for its
own bar**. As written it will mostly return "not significant" for plausible gains, and the few "wins"
it declares will be inflated. The two cheapest repairs are to add tasks and to add a placebo arm and
an A/A run. Neither changes the structure of the plan.

---

## 6. Recommendations, ranked

### 6.1 Practices to copy

Ranked by value per cost at about 30 tasks.

| Rank | Practice | Source | Cost | What it buys here |
|---|---|---|---|---|
| 1 | **Analyse per task, paired; permutation or bootstrap over tasks; never pool runs** | [8][9][64] | Hours, once | Correct error rates. Stops pseudo-replication that makes n look like 150 |
| 2 | **A/A run and placebo-rewrite arm before any real arm** | [7][70] | About 2 nights of local compute | Measures false positive rate, drift, and the pure effect of rewriting. Sets an honest minimum effect |
| 3 | **Grow the task count** (real failures to gated tasks; mutation-derived variants of existing tasks) | [28][56] | Authoring time per task; the stub-mutant gate check keeps quality | The only lever that shrinks every noise term. 30 to 60 tasks moves the detectable effect from about 14 to about 10 |
| 4 | **Gate validation with stub mutants; record gate-writing cost** | [34][44] | A small script per gate | Stops false greens that compress differences and inflate pass rates |
| 5 | **State minimum detectable effect on each card; report intervals, not verdicts** | [37][66] | Zero | Prevents "not significant means no effect" and "+10 means win" |
| 6 | **Fractional-factorial design over compatible arms** | [69][70] | Design time; analysis is a regression | Roughly doubles power for main effects at no extra runs |
| 7 | **Look counter and Ladder-style release on the held-out set; a sealed third tier** | [53][54][56] | A counter and a small policy | Controls adaptive overfitting across nightly rounds |
| 8 | **Run A0 every round, interleaved and randomised; pin provider; log served model** | [35][70] | A few extra runs | Removes drift as a confound |
| 9 | **Task calibration on A0: keep tasks with baseline rate 0.1-0.9 for the main test** | [26] | One A0 sweep | Raises effective n by about a fifth |
| 10 | **Immutable evaluator, archive of every arm, "N of M tried" on winners** | [30][31] | A hash check, a table | Guards against gaming and the garden of forking paths |
| 11 | **Reflective, per-task-Pareto candidate retention (GEPA idea) for arm generation** | [5] | Moderate; only for idea generation | Keeps arms that win on few tasks; feeds the failure taxonomy |
| 12 | **Judge calibration: 30 hand labels, chance-corrected agreement, swapped order, other model family** | [46][51][52] | An afternoon per judge | Needed before any judge-scored result is reported at all |
| 13 | **Report pass@k and pass^k; per-turn reasoning-token field** | [29][72] | Instrumentation | Matches unattended reliability; makes reasoning burn visible |

Not worth copying at this size: MIPROv2-style Bayesian search, TextGrad, OPRO as optimisers of the
spec text itself (all need hundreds of items); Hyperband-style multi-bracket schedules; Bayesian
hierarchical IRT models (the data cannot pin the parameters).

### 6.2 Traps and mitigations

| Trap | Reported by | Mitigation here |
|---|---|---|
| Pooling repeats as independent samples | [8][9] | Per-task rates; resample tasks |
| Wording change confounded with treatment | [7] | Placebo rewrite arm; mechanical rendering from the same fields |
| Winner's curse from many arms | [38][42] | Holm; shrink reported effect; replicate on a second tier; print arms tried |
| Underpowered "no effect" | [10][8] | State minimum detectable effect; report intervals |
| Temperature-zero non-determinism | [35][36] | Fixed nonzero temperature, repeats, common seeds |
| Router and provider drift | unverified; widely reported | Pin; A0 every round; log served model |
| Weak gates, stub passes | [34][32][44] | Stub-mutant check; re-score old arms when a gate changes |
| Executor writes its own gate | [31][45] | Separate gate-authoring arm (A10) with cost recorded at the authoring tier |
| Judge bias (position, length, self) | [46][48][49] | Deterministic first; calibrate; swap order; other family |
| Adaptive overfitting of the held-out set | [53][54] | Look counter, thresholded release, sealed tier |
| Contamination | [56][57][58] | Fresh tasks from new failures; private; time-stamped |
| Peeking at nightly results | [40][41] | Fixed looks per card or a confidence sequence |
| Successive halving at small n | [59][60] | Full repeats for all arms on the free tier; halving only as a loose screen |
| Regression to the mean on selected failures | general | Rerun A0 on the same tasks; never use the original failure as the control |
| Proposer games the evaluator | [30][31] | Read-only evaluator; hashes in run records |
| Saturated tasks | [18] | Calibrate; keep as canaries |
| Normal-approximation intervals | [37] | Exact, Wilson, permutation, or Bayesian |

### 6.3 What I would change in PLAN.md first

1. Replace the +10 rule with: pooled paired effect, two-sided 95% permutation interval excludes zero,
   point estimate at least the card's stated minimum detectable effect, replicated on a second tier.
2. Add the A/A and placebo arms as A-1 and A-2, run before A1.
3. Replace successive halving with full-repeat runs on the local tier; keep halving for wide screens.
4. Add the gate stub-mutant check to `model-bench validate` before any gate counts as red-at-base.
5. Add a held-out look counter and a sealed third tier.
6. Start a task-growth pipeline; target 60 tasks before judging arms whose plausible effect is under 10.

---

## Open questions

1. What is the measured standard deviation of the paired per-task difference? One A/A run answers it
   and replaces the 0.30 assumed here.
2. What share of the 30 tasks are at floor or ceiling for the cheap tier? It decides effective n.
3. Do the cheap models in use hold a provider fixed through the router, or can it be pinned?
4. Can gate stub mutants be generated mechanically for non-code tasks, or only judged by hand?

---

## Sources

1. Opsahl-Ong et al., "Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs" (MIPROv2), arXiv 2406.11695
2. DSPy documentation, optimizers overview, https://dspy.ai
3. Yuksekgonul et al., "TextGrad: Automatic Differentiation via Text", arXiv 2406.07496
4. Yang et al., "Large Language Models as Optimizers" (OPRO), arXiv 2309.03409
5. Agrawal et al., "GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning", arXiv 2507.19457
6. APE (Zhou et al., arXiv 2211.01910); ProTeGi (Pryzant et al., arXiv 2305.03495); EvoPrompt (arXiv 2309.08532); PromptBreeder (arXiv 2309.16797)
7. Sclar et al., "Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design", arXiv 2310.11324
8. Miller, "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations", arXiv 2411.00640
9. Madaan et al., "Quantifying Variance in Evaluation Benchmarks", arXiv 2406.10229
10. Inspect AI documentation (epochs, reducers, scorers), https://inspect.aisi.org.uk
11. promptfoo documentation (assertions, repeat, caching), https://www.promptfoo.dev/docs
12. Braintrust documentation (datasets, experiments, scorers), https://www.braintrust.dev/docs
13. LangSmith documentation (datasets, evaluators, experiments), https://docs.smith.langchain.com
14. OpenAI Evals repository, https://github.com/openai/evals
15. Husain, "Your AI Product Needs Evals", https://hamel.dev/blog/posts/evals/
16. Practitioner posts on error analysis and binary checks; Anthropic engineering writing on agent evals (unverified title)
17. Liang et al., "Holistic Evaluation of Language Models" (HELM), arXiv 2211.09110
18. Srivastava et al., "Beyond the Imitation Game" (BIG-bench), arXiv 2206.04615
19. Mitchell et al., "Model Cards for Model Reporting", arXiv 1810.03993
20. Gebru et al., "Datasheets for Datasets", arXiv 1803.09010
21. Singh et al., "The Leaderboard Illusion", arXiv 2504.20879
22. Burnell et al., "Rethink reporting of evaluation results in AI", Science 2023 (unverified citation details)
23. Pineau et al., "Improving Reproducibility in Machine Learning Research", arXiv 2003.12206
24. Biderman et al., "Lessons from the Trenches on Reproducible Evaluation of Language Models", arXiv 2405.14782
25. Hofman et al., "Pre-registration for Predictive Modeling", arXiv 2311.18807; NeurIPS 2020 pre-registration workshop (unverified details)
26. Polo et al., "tinyBenchmarks: evaluating LLMs with fewer examples", arXiv 2402.14992
27. Polo et al., "Efficient multi-prompt evaluation of LLMs" (PromptEval), arXiv 2405.17202
28. Kapoor et al., "AI Agents That Matter", arXiv 2407.01502
29. Yao et al., "tau-bench", arXiv 2406.12045
30. Autoresearch-style experiment loop repository (2026), details unverified; check the repository before citing
31. Zhang et al., "Darwin Godel Machine", arXiv 2505.22954
32. Jimenez et al., "SWE-bench", arXiv 2310.06770
33. Aleithan et al., "SWE-Bench+", arXiv 2410.06992
34. Liu et al., "Is Your Code Generated by ChatGPT Really Correct?" (EvalPlus), arXiv 2305.01210
35. Ouyang et al., "LLM Is Like a Box of Chocolates: the Non-determinism of ChatGPT in Code Generation", arXiv 2308.02828
36. Thinking Machines, "Defeating Nondeterminism in LLM Inference" (2025), https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/
37. Bowyer et al., "Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints", arXiv 2503.01747 (unverified title wording)
38. Holm, "A simple sequentially rejective multiple test procedure", Scand. J. Statist. 1979
39. Demsar, "Statistical Comparisons of Classifiers over Multiple Data Sets", JMLR 2006
40. Johari et al., "Peeking at A/B Tests", KDD 2017
41. Howard et al., "Time-uniform, nonparametric, nonasymptotic confidence sequences", Annals of Statistics 2021
42. Recht et al., "Do ImageNet Classifiers Generalize to ImageNet?", arXiv 1902.10811
43. Roelofs et al., "A Meta-Analysis of Overfitting in Machine Learning", NeurIPS 2019
44. Jia and Harman, "An Analysis and Survey of the Development of Mutation Testing", IEEE TSE 2011
45. Reports on reward hacking in coding agents (special-casing or editing tests); specific source unverified
46. Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", arXiv 2306.05685
47. Wang et al., "Large Language Models are not Fair Evaluators", arXiv 2305.17926
48. Dubois et al., "Length-Controlled AlpacaEval", arXiv 2404.04475
49. Panickssery et al., "LLM Evaluators Recognize and Favor Their Own Generations", arXiv 2404.13076
50. Zheng et al., "Cheating Automatic LLM Benchmarks: Null Models Achieve High Win Rates", arXiv 2410.07137
51. Thakur et al., "Judging the Judges", arXiv 2406.12624
52. Shankar et al., "Who Validates the Validators?", arXiv 2404.12272
53. Dwork et al., "The reusable holdout: Preserving validity in adaptive data analysis", Science 2015
54. Blum and Hardt, "The Ladder: A Reliable Leaderboard for Machine Learning Competitions", arXiv 1502.04585
55. Madry-group and related adaptive-overfitting studies; see [42][43]
56. Jain et al., "LiveCodeBench", arXiv 2403.07974
57. Zhang et al., "A Careful Examination of LLM Performance on Grade School Arithmetic" (GSM1k), arXiv 2405.00332
58. Oren et al., "Proving Test Set Contamination in Black Box Language Models", arXiv 2310.17623
59. Jamieson and Talwalkar, "Non-stochastic Best Arm Identification and Hyperparameter Optimization", AISTATS 2016; Karnin et al., ICML 2013
60. Li et al., "Hyperband", JMLR 2018 (arXiv 1603.06560)
61. Maron and Moore, "Hoeffding Races", NeurIPS 1993/94
62. Birattari et al., "A Racing Algorithm for Configuring Metaheuristics" (F-Race), GECCO 2002; Lopez-Ibanez et al., irace, 2016
63. Shi et al., "Best Arm Identification for Prompt Learning under a Limited Budget" (TRIPLE), arXiv 2402.09723
64. Dror et al., "The Hitchhiker's Guide to Testing Statistical Significance in NLP", ACL 2018; Card et al., "With Little Power Comes Great Responsibility", EMNLP 2020, arXiv 2010.06595
65. McNemar, "Note on the sampling error of the difference between correlated proportions", Psychometrika 1947
66. Benavoli et al., "Time for a Change: a Tutorial for Comparing Multiple Classifiers Through Bayesian Analysis", JMLR 2017, arXiv 1606.04316
67. Kruschke, "Rejecting or accepting parameter values in Bayesian estimation" (ROPE), 2018
68. Benjamini and Hochberg, "Controlling the False Discovery Rate", JRSS-B 1995
69. Box, Hunter and Hunter, "Statistics for Experimenters", Wiley
70. Kohavi, Tang and Xu, "Trustworthy Online Controlled Experiments", Cambridge 2020 (A/A tests, drift, peeking, variance reduction)
71. Deng et al., "Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data" (CUPED), WSDM 2013
72. Chen et al., "Evaluating Large Language Models Trained on Code", arXiv 2107.03374
