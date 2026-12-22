Type: research
Status: resolved
Blocked by: —
Map: [DPSE map](../map.md)

## Question

Did any of the seven failed delegate Runs (TaskSpec research 14) fail because the problem was
framed wrongly, rather than because the spec or executor was weak?

Classify each failure against problem-formulation causes: intervention mistaken for outcome,
missing constraint, wrong boundary, unstated assumption, unresolved unknown, wrong problem.
The answer tells whether a formulation layer would have prevented real failures, and so
whether it earns its cost.

Deliver `docs/dpse/research/04-failure-attribution.md`.

## Resolution (2026-12-22)

Findings: [research/04-failure-attribution.md](../research/04-failure-attribution.md).
Specs re-read from the runner's private transcripts, one rater, weights are judgment.

Two of seven failures were mainly formulation failures: Run 5 (definitions never decided,
"see below") and Run 7 (a precondition true only in the author's uncommitted tree). Three more
had a 20 to 25 percent formulation share. Totals over 700 points: mechanics 40%, formulation
26%, infra 18%, executor 16%. Within formulation: unstated assumptions 65, unresolved unknowns
45, missing constraints 40, wrong boundary 30, intervention-as-outcome 5, wrong problem 0.

A formulation layer plausibly prevents 5 of 7 and partly a sixth. TaskSpec v1.1 already
prevents 3 and partly 4. What the layer adds beyond v1.1: an open-items register that blocks
dispatch (Run 5) and an explicit tool-availability assumption (Run 6).

**Verdict: a full layer does not earn its cost on this evidence; a thin one does.** Keep an
open-items register and machine-checked preconditions (one mechanism shared with TaskSpec's
before-state). Typed decomposition duplicates v1.1's size rules here. No evidence either way on
outcome-versus-intervention or wrong-problem checks: all seven specs were post-formulation
hand-offs, so those causes could not show up. Limits: n=7, one author, one day, one executor
class, counterfactuals untested.
