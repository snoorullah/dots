Type: research
Status: resolved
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

## Resolution

Status: resolved (pilot; the full experiment is specified, not run). See
[research/03-decomposition-agreement.md](../research/03-decomposition-agreement.md).

- Same model, rerun: span F1 0.98-1.00, type alpha 0.95-0.99 on 12 requests across 8 kinds of work.
- Different models: span F1 0.80-0.92, type alpha 0.81-0.92.
- Reliable types: `goal`, `constraint`, `observation`. Unstable: `causal_claim`, `unknown`;
  `assumption` and `causal_claim` overlap by definition. Rare types (1-4 units) cannot be ranked.
- Next: 60+ requests, human gold labels, three model families, prompt arms (research doc section 8).
