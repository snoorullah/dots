Type: task
Status: open
Blocked by: 32 (language, for the code). 01 and 02 are resolved; determinism (ticket 03) is decided by these experiments.
Map: [TaskSpec map](../map.md)

## Question

Build the experiment harness on model-bench: spec arms per task, runs tagged with hypothesis and arm, frozen hypothesis cards, paired statistics (McNemar or bootstrap, Holm), successive halving, and a results page per hypothesis. Done when one dry round runs end to end on two tasks.

## Progress (2026-12-22)

Design done, code not started. The user chose to wait for ticket 32 before picking a language.
[experiments/HARNESS.md](../experiments/HARNESS.md) holds the language-neutral contract: the file
boundary, arm rendering from facts (A0 byte for byte, a placebo arm P0), the frozen card with the
MDE printed, the statistics contract (task is the unit, sign-flip permutation, BCa over tasks,
Holm), A/A first, tiers with a look counter, A0 interleaved in every round.
Open until one dry round runs end to end on two tasks.
