Type: research
Status: resolved
Blocked by: 01, 02 (determinism is what these experiments decide; see ticket 03)
Map: [TaskSpec map](../map.md)

## Question

How do others run experiments on prompts, specs and agent harnesses? E.g. DSPy optimisers, karpathy-style autoresearch loops, eval-driven development, HELM-style reporting, bandit allocation and successive halving, pre-registration in ML evaluation. What should the harness copy, and which traps (overfitting, judge bias, noise) do they report?

## Resolution (2026-12-21)

Findings: [research/24-experiment-prior-art.md](../research/24-experiment-prior-art.md),
including a power analysis and a critique of the ratified method.

**The suite is underpowered for its own win bar.** Paired by task with 5 repeats at 80%
power, the minimum detectable effect is about 14 points over roughly 30 tasks, about 18 with
Holm over 8 arms, and about 26 on the held-out half. PLAN.md's +10 bar therefore clears only
20-53% of the time once corrected, and 10-31% on the held-out half. Eight inert arms still
produce a best arm averaging about +4 points. Repeats stop helping past about 5: more tasks
is the only real lever.

**Copy first:** per-task paired analysis with a permutation or bootstrap over tasks, never
pooling repeats as independent; an A/A run and a placebo-rewrite arm before any real arm;
growing the task count (60 tasks would reach about 10 points); stub-mutant gate validation;
stating the minimum detectable effect on every card. **Not worth it at this size:**
MIPROv2-style search, TextGrad, OPRO, Hyperband brackets.

**Traps named with mitigations:** wording confounded with treatment, winner's curse, weak
gates, executor-written gates, adaptive overfitting of a reused held-out set, provider drift,
judge bias, peeking.

PLAN.md needs: an A/A test, a defined resampling unit, a fixed look policy and a sealed third
tier, A0 rerun on the selected failed specs, a placebo arm, and a stated detectable effect.
Recorded against the plan rather than silently applied.

Caveat stated by the note: its sources are recalled from memory with arXiv ids given for
checking, and the power figures are its own Monte Carlo under an assumed standard deviation
of 0.30. An A/A run must measure the real value.
