# TaskSpec experiments: the method (draft)

Status: ratified by ticket 21 (2026-12-14). Starts after tickets 01-03.

## TL;DR

Every idea becomes a hypothesis, written down before any run. Each hypothesis is one spec change
("arm"), tested against today's free-text spec ("baseline") on a fixed task suite, on cheap models,
several times per task. An arm wins only if it beats the baseline on tasks nobody tuned on, by a
margin decided in advance. Every round's failures generate the next round's ideas.

## 1. The loop

```
idea pool ──► hypothesis card (frozen) ──► runs (tune split) ──► analysis
   ▲                                                              │
   │                                ┌──── arm survives? ──────────┤
   │                                │ yes: more runs, then        │ no: kept as a
   │                                │ held-out split + 2nd tier   │ negative result
   │                                ▼                             │
   │                           WINNER (adopted into TaskSpec)     │
   └──── failure taxonomy of losing runs + targeted research ◄────┘
```

## 2. Objects

| Object | What it is | Where |
|---|---|---|
| Idea | A change that might make delegates succeed more, with its source | `ideas.md` |
| Hypothesis card | Claim, arm vs baseline, metric, minimum effect, runs, stop rule, cost cap | `hypotheses/H-NN.md` |
| Arm | One spec rendering of every task: baseline plus exactly one change | bench task variants |
| Run | One model attempt at one task in one arm | model-bench `runs.jsonl`, tagged `H-NN/arm` |
| Result | Effect size with a confidence interval, per arm, per split | `results/H-NN.md` |

## 3. First arms (from research 20 and today's failures)

| Arm | Change to the spec | Source |
|---|---|---|
| A0 | Baseline: today's free-text spec | current bench |
| A1 | Closed obligation verbs (MUST / MUST-NOT / SHOULD / MAY) | RFC 2119, ISO Part 2 |
| A2 | Approved-word register; unknown words rejected | STE, SKOS, ubilang |
| A3 | Fixed clause templates (WHEN / THEN, EARS) | EARS, Gherkin, OpenSpec |
| A4 | Readback: the delegate restates the contract first; a diff checks it | ICAO, OPORD back-brief |
| A5 | Validator-repair loop: rule-named findings fed back, bounded retries | Visored, SG-LLM |
| A6 | Constrained decoding to the TaskSpec grammar (local tier only) | Outlines, XGrammar |
| A7 | Explicit start state, terminal state and Task-level test in the spec | problem statement 3, 4 |
| A8 | Hard size limit; over-limit specs split first | today's cost and timeout failures |

One change per arm. Arms that win are then combined and tested again.

Further candidate arms (A9-A11) and reviewed outside proposals: [ideas.md](ideas.md).

## 4. Suite

1. The 20 model-bench tasks (code, gated, scoped).
2. Today's 7 failed delegate specs, rewritten as gated tasks (kept private, run locally).
3. Non-code tasks: ops runbook, sales/marketing, personal admin. Deterministic checks first; a judge
   model only where no check exists, and then reported separately.
4. Split: a tune set and a held-out set. The held-out set is never read while designing arms.
   The suite only grows.

## 5. Measures

| Kind | Measure |
|---|---|
| Primary | Gate pass rate on the held-out split |
| Secondary | Scope violations, cost, tokens, wall time, turns, escalations |
| Spec side | Validator flags known-bad specs (recall) and passes good ones (precision) |
| Authoring | Claude tokens and minutes to write the spec |

## 6. Statistics

- **Repeats:** at least 5 runs per task × arm × model (models are not deterministic).
- **Comparison:** paired by task; McNemar or bootstrap CI on the pass-rate difference.
- **Many arms:** Holm correction, so one lucky arm doesn't count as a win.
- **Allocation:** successive halving. A short round for every arm; arms whose upper bound falls
  below the baseline stop; the rest get more runs.
- **Report:** effect plus interval, always; negative results kept.

## 7. Making the next ideas

1. Every losing or failed run gets a failure class (a cheap model summarises the transcript; Claude
   assigns the class from a fixed taxonomy).
2. A failure class with no idea against it triggers a targeted research sweep.
3. New ideas are scored by expected gain × confidence ÷ cost, and the top ones become the next
   round's hypothesis cards.

## 8. Guards

- Hypothesis cards are frozen before their runs; changes need a new card.
- No peeking at the held-out split.
- Spend stays inside the bench ledger caps; Claude is used to design and judge, not to run arms.
- Every experiment is a commit plus run records; reverts are commits too.

## Decided (ticket 21)

| Decision | Value |
|---|---|
| Winner | held-out pass rate +10 pts over A0, CI above zero, cost per pass ≤ 20% worse, replicates on a 2nd tier |
| Budget | ≤ $5 OpenRouter per round; local GPU unlimited; Claude designs and judges only |
| Start | after tickets 01-03 |
| Autonomy | nightly, unattended within caps; morning report; any kept change revertable |
| Judge models | deterministic checks first; judge-scored results reported apart (plan default) |

## Required changes before round 1 (from research 24, 2026-12-21)

The method was ratified before its power was analysed. Research 24 finds the suite
underpowered for this plan's own win bar: the minimum detectable effect is about 14 points
over roughly 30 tasks, about 18 with Holm over 8 arms, and about 26 on the held-out half, so
a real +10 clears the bar 20-53% of the time and 10-31% on the held-out half.

Before the first round:

1. Run an A/A test and measure the real per-task standard deviation; the 0.30 above is
   assumed, not observed.
2. Add a placebo arm: a rewrite that changes wording without changing the mechanism.
3. State the resampling unit: resample tasks, never pool repeats as independent samples.
4. Grow the suite. Sixty tasks brings the detectable effect to about 10 points; repeats stop
   helping past about five.
5. Fix a look policy on the held-out set and add a sealed third tier, because a nightly loop
   makes every look adaptive.
6. Rerun A0 on the 7 rewritten failed specs: they are a selected sample and will regress to
   the mean.
7. Print the minimum detectable effect on every hypothesis card, and report intervals rather
   than verdicts.

Detail and the full trap table: [research/24-experiment-prior-art.md](../research/24-experiment-prior-art.md).
