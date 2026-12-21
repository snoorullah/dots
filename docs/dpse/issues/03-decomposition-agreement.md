Type: research
Status: open
Blocked by: —
Map: [DPSE map](../map.md)

## Question

Can a model decompose a natural-language request into typed units (goal, constraint,
observation, assumption, proposed solution, causal claim, unknown) reproducibly?

This is the unmechanised core of problem understanding: if the same request yields different
units on each run, nothing downstream is deterministic. Design the measurement (runs, requests,
agreement statistic such as Krippendorff's alpha, unit alignment) and run a zero-cost pilot on
local models across unlike kinds of work. Report agreement per unit type, and which types are
stable enough to rely on.

Deliver `docs/dpse/research/03-decomposition-agreement.md` with protocol, pilot data, verdict.
