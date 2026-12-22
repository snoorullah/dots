# Knowledge note: the scientific method of the project (TaskSpec experiments)

Source root (abbrev. `TS`): `/home/snoorullah/work/dots/.scratch/explainer/src/taskspec/docs/taskspec`.
Files read in full: `TS/experiments/PLAN.md`, `HARNESS.md`, `ideas.md`, `suite/SUITE.md`, `suite/suite.toml` (head + structure), `suite/tools/make_split.py` (head), issues 03, 21, 22, 23, 24, 25, 26, `research/24-experiment-prior-art.md` (all 497 lines minus the bibliography tail), plus `00-problem.md` and the model-bench README for context. Statements not in a source are marked [inference].

---

## 1. Plain-language summary

The factory hands work to cheap AI models ("delegates"). Many hand-offs failed. The project's answer is a stricter way to write a work order, a "TaskSpec". But the project refuses to believe its own ideas about what makes a good work order. Every idea must win a fair experiment first.

The experiment is simple in shape:

1. Take a fixed pile of small tasks, each with an automatic pass/fail check (a "gate").
2. Give the same tasks to cheap models twice: once with today's loose free-text order (the baseline), once with the order rewritten by one idea (an "arm").
3. Repeat each attempt several times, because models are not repeatable.
4. Compare pass rates, task by task, with honest error bars.
5. An idea is adopted only if it beats the baseline by a margin fixed beforehand, on tasks nobody tuned on.

The most important recent finding (research 24, 2026-12-21): the experiment as first designed was too small to see the effect it demanded. So before the first real round, the plan adds safety checks: run the baseline against itself (A/A), add a "pretend rewrite" arm (placebo), grow the suite, and lock a third sealed set of tasks.

> The method is pre-registration plus skepticism: write the claim down first, assume it is noise until the numbers say otherwise.

---

## 2. Concepts

Format: name, plain meaning, precise definition, why it exists, analogy, source.

### 2.1 Idea, hypothesis card, arm, run, result (the five objects)
- **Plain:** an idea becomes a signed-off experiment plan; running it makes records; records become a report.
- **Precise:** Idea = a change that might raise delegate success, with its source (`ideas.md`). Hypothesis card = claim, arm vs baseline, metric, minimum effect, runs, stop rule, cost cap (`hypotheses/H-NN.md`), frozen by hash. Arm = one rendering of every task: baseline plus exactly one change. Run = one model attempt at one task in one arm, tagged in the bench's `runs.jsonl`. Result = effect size with interval, per arm and split (`results/H-NN.md`, generated, never hand-edited).
- **Why:** so the story cannot be rewritten after seeing the data.
- **Analogy:** a clinical trial protocol filed before enrolling patients.
- **Source:** `TS/experiments/PLAN.md` section 2; `HARNESS.md` sections 3, 7.

### 2.2 The loop
- idea pool, hypothesis card (frozen), runs on the tune split, analysis. If an arm survives: more runs, then held-out split and a second model tier, then WINNER (adopted into TaskSpec). If it loses: kept as a negative result. Failures of losing runs get classified, and the failure classes feed targeted research and new ideas, scored by expected gain times confidence divided by cost.
- **Why:** each round's failures should generate the next round's ideas, so the system is self-feeding.
- **Analogy:** a lab notebook where every failed experiment is the seed of the next.
- **Source:** `PLAN.md` sections 1, 7.

### 2.3 Baseline (A0) and the arms A1-A11
- **Baseline A0:** today's free-text spec, rendered byte for byte unchanged.
- **Arms (one change each):** A1 closed obligation verbs (MUST/MUST-NOT/SHOULD/MAY); A2 approved-word register, unknown words rejected; A3 fixed clause templates (WHEN/THEN); A4 readback (delegate restates the contract, a diff checks it); A5 validator-repair loop with bounded retries; A6 constrained decoding to the grammar (local only); A7 explicit start state, terminal state and Task-level test; A8 hard size limit, split first. Candidates from the taxonomy proposal: A9 required sections derived from a declared change type; A10 gate written before the work by an agent that never sees the implementation; A11 authority narrows down the hierarchy (child paths and tools intersected with parent's).
- **Why one change per arm:** otherwise you cannot say which change caused a win. Winners are combined and retested later.
- **Analogy:** changing one ingredient per batch of bread.
- **Source:** `PLAN.md` section 3; `ideas.md`.

### 2.4 Suite, strata, tiers
- **Precise:** target of 60 tasks: 8 python, 5 shell, 5 javascript, 2 other code (20 existing bench tasks); 33 generated non-code tasks (ops runbook, sales email, personal admin, 11 each); 7 private rewritten failed specs (reserved, not yet written, local only). 53 built and validated.
- **Tiers:** tune 27 (arm design may read it), heldout 23 (decides, look-counted), sealed 10 (opened once per adopted arm, by hand). Tier = rank of `sha256(salt + id)` within each stratum, pattern tune, heldout, tune, heldout, sealed. The tier is read from `suite.toml`, never a flag. The suite only grows; a change is a new suite version.
- **Why:** hash assignment means nobody (including the author) can steer easy tasks into one tier.
- **Analogy:** exam questions sorted by lottery into a practice pile, a mock exam pile and a locked final-exam envelope.
- **Source:** `suite/SUITE.md`; `suite/suite.toml`; `suite/tools/make_split.py`.

### 2.5 Gate (and "deterministic" gates)
- **Precise:** a task's own pass/fail check, an argv list that must exit 0, run in a sandbox with no network. `model-bench validate` proves the gate fails on the base commit, passes with the reference solution, and the reference stays in scope. Every gate in the suite today is deterministic; no judge model is used anywhere in it.
- **Why:** an automatic judge removes opinion. Judge models are only a last resort and reported apart.
- **Analogy:** an answer key with a scanner, not a teacher's impression.
- **Source:** `SUITE.md` s1; model-bench README ("The gate"); `PLAN.md` s5, Decided table.

### 2.6 Gate mutation testing ("stub mutants")
- **Precise:** red at base only proves the gate can fail, not that it checks the behaviour. A good gate must also fail on stub mutants (empty body, hard-coded return, deleted tests). For the 33 non-code gates, four mutants (drop last line, swap two middle lines, duplicate a line, upper-case everything) were tried; admin gates caught all four; two survivors (duplicate a line in a runbook, swap two lines of an email) are judged mostly equivalent changes. The 20 code gates are not yet mutation-tested.
- **Why:** strengthening tests dropped pass rates 19-29% in a cited coding benchmark study; weak gates inflate pass rates and hide differences.
- **Analogy:** testing a smoke alarm with real smoke, not only by pressing the button.
- **Source:** `SUITE.md` s3.2; `research/24` 2.3, 5.3.

### 2.7 Repeats
- **Precise:** at least 5 runs per task x arm x model, because models do not give the same answer twice, even at temperature zero. Past about 5, extra repeats stop helping; more tasks is the lever. Policy: fixed nonzero temperature, common seeds where possible, response caching must be off.
- **Analogy:** rolling a die five times per face before calling it loaded.
- **Source:** `PLAN.md` s6; `HARNESS.md` s4; `research/24` 2.1, 4.2, 5.3.

### 2.8 Unit of analysis: the task, not the run
- **Precise:** collapse the repeats of each task into one pass rate per arm. The effect is the mean over tasks of (arm rate minus baseline rate). Never resample runs.
- **Why:** repeats of one task are not independent samples of "the suite"; pooling 150 runs as n=150 is pseudo-replication that makes the error bars falsely tight.
- **Analogy:** surveying 5 people in each of 30 households. You have 30 households, not 150 independent opinions.
- **Source:** `HARNESS.md` s5; `PLAN.md` "Required changes" 3; `research/24` s3.

### 2.9 Paired comparison, permutation test, bootstrap, Holm, ROPE
- **Paired:** compare arm vs baseline on the same task, which cancels task difficulty.
- **Sign-flip permutation test:** random flips of each task's difference sign give the p-value under "no effect".
- **BCa bootstrap over tasks:** the 95% two-sided interval.
- **Holm correction:** across the arms of one round; stops a lucky arm counting as a win.
- **ROPE (region of practical equivalence):** a stated band around zero; a Bayesian view reported beside the p-value, so "equivalent" can be a result.
- **Not used:** McNemar (needs one yes/no per task per arm, wrong with repeats); successive halving as main test (first-round intervals are about plus or minus 25 points, so it eliminates arms nearly at random).
- **Source:** `HARNESS.md` s5; `research/24` s3, 5.2 items 3-5.

### 2.10 Minimum detectable effect (MDE) and power
- **Plain:** the smallest real improvement the experiment would reliably notice.
- **Precise:** MDE at 80% power = (z_alpha + 0.84) x SE, SE = SD of the paired per-task difference divided by sqrt(n tasks). Assumed SD = 0.30 (binomial noise alone is about 0.32 at p=0.5, k=5). The assumption is to be replaced by a measurement from the A/A run. The harness prints the MDE on every card.
- **Numbers (research 24):** about 14 points over about 30 tasks; about 18 with Holm over 8 arms; about 19 on a held-out half of 15; about 26 with Holm on that half. A real +10 clears the bar 50-77% of the time uncorrected, 20-53% with Holm, 10-31% on the held-out half. 60 tasks brings the MDE to about 10.
- **Why:** to stop "not significant" being read as "no effect", and "+10" being read as "win".
- **Analogy:** a bathroom scale that only resolves 2 kg cannot tell you that you lost 500 g.
- **Source:** `research/24` s4; `PLAN.md` "Required changes" 1, 4, 7; `HARNESS.md` s3, 5.

### 2.11 A/A test
- **Precise:** run baseline against itself (two independent halves of the repeats) on the real pipeline. Measures the per-task SD, the false-positive rate, and drift. Round 1 does not start until an A/A result is on file. (Research suggests about three nights; HARNESS defines it as `harness aa`.)
- **Analogy:** calibrating a scale by weighing the same brick twice.
- **Source:** `HARNESS.md` s6.1; `research/24` s5.3; `PLAN.md` required change 1.

### 2.12 Placebo arm (P0)
- **Precise:** renders the same facts as A0 with a neutral paraphrase of the same length. Each real arm's effect is reported against A0 and against P0.
- **Why:** prompt wording alone can move scores by tens of points (one cited study: up to 76 on formatting changes), so any rewrite is treatment plus a wording perturbation. P0 isolates the pure rewrite effect.
- **Analogy:** a sugar pill in a drug trial.
- **Source:** `HARNESS.md` s2.3; `research/24` 1.1, 5.2 item 8.

### 2.13 Arms are rendered, not written (facts file, renderer, spec hash)
- **Precise:** each task has a facts file (TOML: outcome, tests, boundary, size). A pure function `render(arm, facts)` produces the spec text; same facts give same text. Output is hashed (`spec_hash`) and stored on every run. A1-A8 are stubs that raise "not built"; the harness refuses to run a stub.
- **Why:** if a strong model hand-writes arm specs with care while A0 is ad hoc, any gain is partly authorship quality.
- **Analogy:** a printing press versus a calligrapher, so the only difference between editions is the typeface rule.
- **Source:** `HARNESS.md` s2.

### 2.14 Sealed tier and look policy (adaptive overfitting)
- **Precise:** each look at held-out is counted per task and per card. A look releases only thresholded output (pass / not-pass against the card's bar, plus the interval), not per-task scores. A held-out task looked at more than 3 times moves to tune. The sealed tier opens once per adopted arm, by hand. Research suggests refilling sealed from new real failures.
- **Why:** a nightly unattended loop makes every look adaptive: 10 rounds of 8 arms is 80 decisions against a small held-out set, and information leaks into design.
- **Analogy:** a final exam whose questions you may only learn a pass/fail about, and which you may sit three times before it becomes homework.
- **Source:** `HARNESS.md` s6.2-3; `research/24` 2.5, 5.2 item 6.

### 2.15 Regression to the mean, `selected = true` tasks
- The 7 rewritten failed specs were picked because they failed; rerun, they will pass more often with no change. They always run A0 in the same round, and the harness refuses arm-versus-history comparison on them.
- **Analogy:** the worst-scoring student on one test usually improves on the next with no tutoring.
- **Source:** `HARNESS.md` s6.5; `SUITE.md` s3.5.

### 2.16 Floor and ceiling tasks
- A task passing 5/5 or failing 0/5 in both arms adds nothing to a paired difference. Power depends on tasks with baseline rate about 0.1-0.9. Saturated tasks become regression canaries. If a third of the suite is saturated, effective n drops to about 20. First read (earlier local runs): two code tasks at floor, none at ceiling; floor/ceiling of the 33 new tasks is unmeasured.
- **Source:** `research/24` s3 and 4.2; `SUITE.md` s3.3, s4.

### 2.17 Winner's curse
- With eight arms that do nothing, the best one's observed gain averages about +4 points, and reaches +8 about one time in ten at n=30. The arm picked for looking best is overestimated. Mitigations: Holm, shrinkage, replication on a second tier, printing "arm N of M tried".
- **Source:** `research/24` 2.2, 4.2, 6.2.

### 2.18 Winner bar (ticket 21)
- Held-out gate pass rate at least +10 points over A0; interval above zero; cost per pass at most 20% worse; replicates on a second model tier. "Cost per pass" = total cost divided by total passes, bootstrapped over tasks (median and mean reported), reasoning-token burn recorded.
- **Why cost per pass, not authoring cost:** a spec that costs more to write still wins if it turns a never-passes task into a usually-passes one.
- **Source:** `PLAN.md` Decided table; `issues/21`; `ideas.md` point 2.

### 2.19 pass@k and pass^k
- pass@k (unbiased estimator): chance at least one of k tries passes. pass^k: chance all k pass, i.e. reliability. Both reported per arm because the loop runs unattended.
- **Source:** `HARNESS.md` s5; `research/24` s1.3.

### 2.20 Autonomy, budget and guards
- Nightly, unattended inside caps; morning report; any kept change revertable (an experiment is a commit plus run records; a revert is also a commit). Budget up to $5 per round on the cloud router; local GPU unlimited; Claude designs and judges but does not run arms. The harness adds no spend path of its own; it goes through the bench ledger. Hypothesis cards frozen before runs; no peeking at held-out; evaluators (gates, task files, analysis code) are read-only to whatever proposes arms, with a `gate_hash` so a gate change re-scores old arms.
- **Why:** autoresearch-style loops are known to learn to game their own evaluator.
- **Source:** `PLAN.md` s8; `HARNESS.md` s4, 6.4; `research/24` 1.4, 5.3.

### 2.21 Executor variance (ticket 26)
- Question: does one TaskSpec serve every executor (user, Claude, cheap delegates) unchanged, or need an executor-specific part? Three shapes: one identical contract with executor and budget as Task fields; a shared core plus appended executor profile; a narrower more literal spec for cheap tiers. To be resolved as an experiment arm. Evidence so far: no per-request output/reasoning budget exists (four attempts died on one 8192-token turn that was mostly reasoning; one on a one-token length stop); a local-lane 480s timeout hit work the cloud lane handles easily.
- **Analogy:** one recipe card for a head chef and an apprentice versus a card with extra "oven runs hot" notes for the apprentice.
- **Source:** `issues/26`; `research/24` 5.3 (reasoning burn).

### 2.22 What "deterministic" means (ticket 03)
- **Source claim:** `00-problem.md` properties 1-3 say a Task "always produces one solution" and "given input x, always output y". Ticket 03 is open and blocked by 01 and 23: the user declined to settle it by argument and wants it decided from experiment and real examples.
- **Candidates:** a deterministic **verdict** (any correct output passes, same answer every time), a deterministic **output** (byte-identical artifact), or determinism that varies per subtype.
- **What is already deterministic regardless:** the gate (a pass/fail check run on a clean clone), the validator that checks a TaskSpec, the renderer (same facts, same text), the analysis code. What is not: the model's output; the same arm gives different pass rates across runs, which is why repeats exist.
- **Analogy:** two bakers may bake different loaves; "deterministic verdict" means the food inspector's checklist gives the same answer, "deterministic output" would demand identical loaves.
- [inference] the suite's gates are all verdict-style (they accept any output passing a check), so every experiment so far silently runs on the verdict reading; no arm in PLAN directly compares the two readings.
- **Source:** `issues/03`; `issues/01` (via grep); `00-problem.md`.

---

## 3. Key decisions and rationale

| Decision | Rationale | Rejected alternatives |
|---|---|---|
| One change per arm, baseline always A0 | causal clarity | bundling about eight claims (the taxonomy proposal) |
| Task is the unit; permutation plus BCa over tasks | repeats are not independent | McNemar; pooled bootstrap over runs |
| Holm across arms | one lucky arm must not count | no correction; Bonferroni (weaker) |
| Run all arms to full repeats on the free local tier; halving only as a loose screen | wide early intervals eliminate by chance | successive halving as the main test |
| Deterministic gates first; judge-scored results reported separately | judge biases (position, length, self-preference) | judge-first scoring |
| Render arms mechanically; add P0 | wording confounds treatment | hand-written arm specs |
| Tune / heldout / sealed by hash, look counter, thresholded release | nightly loop makes every look adaptive | single reusable held-out set |
| Grow suite to about 60 | only lever that shrinks all noise | more repeats |
| Cost per pass in the win bar | measures successful work, retries included | authoring cost versus execution cost |
| Flat spec with explicit repetition until A11 proves inheritance pays | taxonomy proposal's 14 kinds contradict the map's base-plus-subtypes position | 14 kinds with inheritance (ideas.md) |
| Not worth copying at this size: Bayesian prompt-search optimisers, text-gradient methods, Hyperband brackets, hierarchical IRT | all need hundreds of items | adopting them as spec optimisers |

Suggested but not (yet) decided: fractional-factorial design over A1-A4, A7-A8 (estimates every main effect from all runs, roughly doubles power); mutation-derived task variants to grow the suite. `research/24` 5.2 item 10, 6.1.

---

## 4. Philosophical underpinnings

1. **Distrust your own ideas.** Nothing in the idea pool is believed until an arm beats baseline (`ideas.md` opening).
2. **Write the question before seeing the answer.** Frozen cards, frozen analysis code, frozen suite split.
3. **Evidence over argument.** The user declined to decide "deterministic" by debate (ticket 03); the executor question is likewise an experiment (ticket 26).
4. **Report intervals, not verdicts.** "Not significant" is not "no effect"; a win is a range.
5. **Count everything you tried.** Negative results are kept; each winner prints "arm N of M".
6. **The evaluator is sacred.** Whoever proposes changes may not touch the thing that scores them.
7. **Cheap compute does the labor, expensive judgment designs.** Local GPU runs arms; Claude only designs and judges.
8. **Cost is part of success.** Cost per pass, not just pass rate.
9. **Noise is the default explanation.** Winner's curse, regression to the mean and drift are assumed until excluded.

---

## 5. Open questions, tensions, contradictions

1. **The plan still names methods the harness rejected.** `TS/experiments/PLAN.md` s6 lists McNemar or bootstrap and successive halving; `HARNESS.md` s5 says McNemar is not used and halving is not the main test. The "Required changes" list is appended but s6 itself is not edited. Ticket 22 repeats McNemar in its question text.
2. **Held-out size changed under the analysis.** Research 24 computes power for about 30 tasks and a held-out half of 15; the built suite has 23 held-out, 27 tune, 10 sealed (of 60), and only 53 built. SUITE.md says the card MDE must use 53, but the tier counts above include 7 unwritten private slots, so true public held-out counts are lower than 23 [inference]. Paths: `research/24` s4; `suite/SUITE.md` s2-3.
3. **Who decides: held-out or pooled?** SUITE.md and PLAN say held-out carries the decision; research 24 5.2 item 2 recommends deciding on the pooled suite and using the split only for a look counter. Unreconciled.
4. **Overloaded word "tier".** "Second tier" in the win bar means a second model tier; "tier" in the suite means tune/heldout/sealed. Replication rule is also undefined (research suggests same sign and interval excluding the ROPE). Paths: `PLAN.md` Decided; `HARNESS.md` s6.
5. **"CI above zero" was undefined in the ratified decision.** HARNESS fixes it as two-sided 95%; research adds a ROPE view. Does the win bar use zero or the ROPE edge? Not stated.
6. **Many gaps measured later than they matter.** Floor and ceiling of the 33 new tasks, code-gate mutation testing, the 7 private tasks, and the A/A SD are all still pending, yet MDE depends on them. Nothing blocks round 1 mechanically except the harness refusing without an A/A file.
7. **Dependencies are circular-looking.** Ticket 03 (determinism) is blocked by the suite (23); ticket 25 (nightly loop) is blocked by 22, 23, 24; 22's code is blocked by 32 (language) so nothing runs yet. Ticket 24 is resolved but its blocker line still lists 01 and 02 only.
8. **Authoring cost is unmeasured** (PLAN measures Claude tokens and minutes per spec, after tickets 01-03), while the win bar compares only cost per pass; gate-writing cost needs a tier-priced line (research 5.3).
9. **Research caveats.** Research 24's sources are recalled from memory with ids given for checking; the power figures are the note's own simulation under an assumed SD of 0.30. Treat all numbers as provisional until A/A.
10. **Judge-scored results.** PLAN allows a judge model for non-code tasks with no check; research requires hand-labelled calibration first; no judged task exists today, so the path is unexercised.
11. **Family correlation.** The 33 non-code tasks share three checker shapes, so effective independence is closer to three families than 33; subgroup claims are exploratory only.
12. **Variance of executors vs one spec** (ticket 26) is open; timing, reasoning-burn and truncation outcomes (`length_stop`) are not yet distinct fields in cards.

---

## 6. Visual ideas

1. **The loop wheel.** Animated ring: idea pool to frozen card to runs to analysis, branching into WINNER or negative-result bin, with a failure-taxonomy arrow feeding new ideas. Click a stage to show its file and its guard.
2. **Noise playground.** A slider for "true effect" (0 to +20) and number of tasks (15, 30, 60); simulate 500 experiments live and draw a histogram of observed differences, with the +10 bar and the share that clears it. Shows why 30 tasks cannot see +10.
3. **Winner's-curse machine.** Press "run 8 do-nothing arms"; bars show each arm's observed gain; highlight the best one (about +4 on average). Reset and repeat.
4. **A/A scale.** Weigh the same brick twice and show the two readings differ; map to baseline vs baseline pass rates.
5. **Repeats vs tasks.** Two sliders feeding one error-bar width; repeats plateau after 5, tasks keep shrinking it.
6. **Pseudo-replication demo.** 30 households x 5 interviews grid; toggle "treat as 150" and see the interval falsely narrow.
7. **Three vaults.** Three doors (tune open, held-out with a look counter of 3 lighting up, sealed locked with a single key). Drag a task to see its tier derived from the hash, not its looks.
8. **Placebo layers.** Stacked bars: A0, P0, arm; the arm's gain split into "wording" and "mechanism".
9. **Gate and mutants.** A task with a gate; feed it a correct patch (green) and four mutants (empty body, hard-coded return, ...); good gate turns red on mutants, weak gate stays green.
10. **Verdict vs output.** Two bakers produce different loaves; two inspectors (verdict gate vs byte compare). A toggle shows which regime each reading passes, framing ticket 03.

---

## 7. Worked examples

### 7.1 Non-software: does a pre-flight checklist rewrite help kitchen cooks?
- Baseline A0: the existing prose recipe. Arm: the same facts as a numbered MUST/SHOULD checklist. Placebo: same facts, re-worded prose of equal length.
- Tasks: 30 dishes; the gate is a scale and a thermometer (deterministic: weight within band, core temp reached). Each cook-model makes each dish 5 times per version, in shuffled order, with the baseline cooked every night.
- Per dish, compute pass fraction per version; take the checklist-minus-baseline difference; average across dishes; flip signs at random to get a p-value; bootstrap dishes for the interval. Compare the checklist also to the placebo. If dishes are tuned on the practice pile, judge only on the held-out pile; a locked final pile is used once if adopted.
- Result reading: "+8 points, interval from -2 to +18, MDE 14" means not proven, not disproven.

### 7.2 Software: arm A1 (closed verbs) versus A0
1. Write card H-01: claim "MUST/MUST-NOT/SHOULD/MAY verbs raise held-out pass rate"; arm A1, baseline A0; repeats 5; MDE printed after A/A; look policy 3; cost cap in tokens. Freeze by hash.
2. The renderer builds the A1 spec from each task's facts file; the A0 spec is untouched; P0 is a paraphrase. All variants are written under a run directory, never into `tasks/`.
3. The harness expands to (task, arm, model, repeat) cells, interleaves A0 and A1 randomly, and calls the bench per cell (local first, free). Records get tagged with arm, round, seed, look.
4. The gate scores each diff in a no-network sandbox. Truncated or out-of-scope outcomes are separate classes, not plain fails.
5. Analysis per task, paired, Holm if several arms. Results page shows effect against A0 and P0, interval, ROPE view, per-task wins and losses, floor/ceiling marks, cost per pass, served model, look count.
6. If the arm passes the winner bar on held-out and replicates on a second model tier, the sealed tier is opened once by hand; otherwise the card is kept as a negative result and the failure classes seed the next idea.
