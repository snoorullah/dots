Type: grilling
Status: open
Blocked by: 04, 05, 06, 07, 09, 10, 12, 14, 19, 25
Map: [TaskSpec map](../map.md)

## Question

What does the validator check, and what does it output? Three parts: schema and vocabulary (deterministic pass/fail), the estimate (size, cost, time, impact/risk/priority, with a fail when over limits), and the dry-run of Task-level tests. Exit codes and report format, and when it runs (on authoring, before delegation, in CI). Acceptance: it flags today's 7 failed delegate specs and passes a rewrite of each.

## Note from research 14 (2026-12-21)

**Failure modes must be data, not prose.** The runner collapsed length stops, cost caps and a
one-token stop into "changed nothing" and `infra_error`. The acceptance test for this
validator (it flags the 7 failed specs, passes a rewrite of each) needs each failure mode as a
typed value, or the acceptance cannot be checked mechanically.

## From the v1.1 amendment (2026-12-21)

The validator must now also: check both size ceilings (output and specification weight);
prove a gate fails at the base, passes with a reference AND fails against a stub; refuse a
spec whose assets include its own gate; include gate-authoring cost in the estimate; and
read Run stop reasons as typed values rather than text.

## From the DPSE harvest (2026-12-22)

**Outcome is a state, never an intervention.** The `outcome` slot MUST describe an observable end
condition. It MUST NOT name the tool, technology or action that is supposed to produce it
("migrate to X", "add a cache"). The validator checks that `outcome` fills a state template
(subject + state predicate) and fails an imperative or a named intervention with the
replacement form. A proposed intervention, when it matters, belongs in the spec as a stated
assumption the tests can falsify, not as the goal.

