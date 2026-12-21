# Experiment harness: design (ticket 22)

Status: design only. Code waits for ticket 32 (harness language). This file is the contract
the code must meet, so the build is a port of a written spec, not a guess.
Method: [PLAN.md](PLAN.md), including its "Required changes before round 1".
Prior art: [research/24](../research/24-experiment-prior-art.md).

## TL;DR

The harness is a layer on `model-bench`. It adds arms, hypothesis cards, tagged runs, paired
statistics over tasks and a results page. It never changes how `model-bench` runs one task.
Every part below talks to the next through files and one CLI, so the language is replaceable.

## 1. The boundary (what stays language-neutral)

```
facts file ──► arm renderer ──► task variant (task.toml) ──► model-bench run ──► runs.jsonl
                                                                                   │
card (frozen) ──────────────────────────────────────────────► analysis ◄───────────┘
                                                                  │
                                                          results/H-NN.md + results/H-NN.json
```

| Piece | Interface | Format |
|---|---|---|
| Facts file | one per task, beside `task.toml` | TOML: outcome, tests, boundary, size (the TaskSpec fields) |
| Arm renderer | `render(arm, facts) -> spec text` | pure function; same facts always give the same text |
| Variant | `task.toml` with `spec` replaced | written under a run directory, never into `tasks/` |
| Run tag | extra record field `exp = {hypothesis, arm, round, seq, look}` | in `runs.jsonl`, written by the harness |
| Card | `hypotheses/H-NN.md` | frozen by its hash; changes need a new card |
| Analysis | `analyse(runs.jsonl, card) -> result.json` | pure function over records |
| Results page | `results/H-NN.md` | generated from `result.json`, never hand-edited |

Rule: nothing in the core imports `model-bench` internals. The core reads `runs.jsonl` and calls
the `model-bench` CLI. Porting means rewriting the core against the same files.

## 2. Arms are rendered, not written

1. Every task carries a facts file. The baseline arm A0 renders the task's existing free text
   unchanged, so A0 is today's spec byte for byte.
2. Every other arm renders from the same facts. One arm changes one mechanism.
3. A **placebo arm** (P0) renders the same facts as A0 with a neutral paraphrase of the same
   length. An arm's effect is reported against A0 and against P0.
4. The renderer's output is hashed (`spec_hash`). The hash is stored on every run.
5. Arms A1-A8 start as stubs that raise `not built`. The harness refuses to run a stub.

## 3. Hypothesis card

Fields, all frozen before the first run:

| Field | Content |
|---|---|
| `claim` | one sentence |
| `arm`, `baseline` | arm ids; the baseline is A0 unless stated |
| `metric` | primary: pass rate; secondary: cost per pass, scope violations, tokens, turns, wall time |
| `tier`, `models` | which cells run it |
| `tasks` | suite tier and task filter (default: tune plus the main tier) |
| `repeats` | 5 (the plan's floor; see section 5) |
| `mde` | minimum detectable effect, computed by the harness at freeze time and printed on the card |
| `analysis` | the analysis code version (hash); frozen with the card |
| `stop rule` | the look policy of section 6 |
| `cost cap` | tokens; dollars only for OpenRouter cells, inside the bench ledger |
| `exploratory` | list of analyses that are exploratory only (subgroups) |

`harness freeze H-NN` writes the card hash. `harness run` refuses a card whose hash changed.

## 4. Running

1. **Plan**: expand cards into `(task, arm, model, repeat)` cells. Include A0 in every round
   (and P0 when a card names it), **interleaved in random order** with the arms, seed recorded.
2. **Run** through `model-bench run`, one variant at a time. Cloud cells go through the ledger;
   the harness adds no spend path of its own. It checks response caching is off for repeats.
3. **Tag** each record with `exp`. The served model and provider are copied from the record's
   `stack`, so drift shows on the results page.
4. **Resume**: a planned cell with a finished record is skipped, so a crash loses one run.
5. **Budget**: the plan prints the token estimate and the dollar cap before the first run and
   stops at the cap. Local cells are free; screening goes there first.

## 5. Statistics (the contract the code must meet)

| Item | Rule |
|---|---|
| Unit | the task. Repeats collapse to a per-task pass rate per arm. Never resample runs. |
| Effect | mean over tasks of the paired difference of per-task pass rates (arm minus baseline) |
| Interval | two-sided 95%: sign-flip permutation test for the p-value; BCa bootstrap over tasks for the interval; a Bayesian view with a stated ROPE beside it |
| Many arms | Holm across the arms of one round |
| Cost | bootstrap over tasks of total cost divided by total passes; report median and mean |
| Reliability | pass@k (unbiased estimator) and pass^k, per arm |
| Floor/ceiling | a task at floor or ceiling in both arms is kept in the table but marked; it adds nothing to the effect |
| Power | `mde` from the measured per-task SD of the paired difference (see the A/A step); printed on every card and every result |
| Report | effect, interval, MDE, per-task wins and losses, spec hash, models and providers, spend. Intervals, not verdicts. |

Binary McNemar is not used: with repeats it either pools runs (wrong) or discards the rates.
Successive halving is not used for the main test: with about 30 to 60 tasks the first-round
intervals are too wide to eliminate arms safely. It stays available only as a wide screen of
many cheap ideas, with a weak margin, and survivors are re-tested from scratch.

## 6. Guards the harness enforces

1. **A/A first.** `harness aa` runs A0 against A0 (two independent halves of the repeats) on the
   real pipeline. It measures the per-task SD and the false-positive rate. Round 1 does not
   start until an A/A result is on file; its SD replaces the assumed 0.30 in every MDE.
2. **Tiers** (see [suite/SUITE.md](suite/SUITE.md)): tune, held-out, sealed. Arm design reads
   tune only. The harness reads the tier from `suite.toml`, never from a flag.
3. **Look policy.** Each look at held-out is counted per task and per card. A look releases
   thresholded results only (pass / not-pass against the card's bar, plus the interval), not
   per-task scores. A held-out task looked at more than the stated number of times (3) moves
   to tune. The sealed tier is opened once per adopted arm, by hand.
4. **Immutable evaluators.** Gates, task files and the analysis code are read-only to whatever
   proposes arms. A change to a gate re-scores old arms (a new `gate_hash` is a new column).
5. **Regression-to-the-mean tasks.** Tasks marked `selected = true` (the rewritten failures)
   always run A0 in the same round; the harness refuses an arm-versus-history comparison on them.
6. **Exploratory labels.** Subgroups (code versus non-code, by tag) are tagged exploratory in
   the output. The pooled test is the only primary test.

## 7. Results page

One page per hypothesis, generated:

1. Card (hash, MDE, frozen date).
2. Effect against A0 and against P0, interval, Holm-adjusted p, ROPE view.
3. Per-task table: baseline rate, arm rate, difference, marked floor/ceiling.
4. Cost per pass, tokens, scope violations, wall time.
5. Models, providers and quantisation served; spend; look count.
6. Failure classes of the losing runs (filled by the taxonomy step in the nightly loop, ticket 25).

## 8. Done, for ticket 22

One dry round runs end to end on two tasks: plan, run on a local cell, tag, analyse, results
page, with A0 and P0 and a fake arm. That needs code, so it needs ticket 32.

What this sitting settles: the boundary, the card, the statistics contract, the guards.
