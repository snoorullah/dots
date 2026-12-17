Type: grilling
Status: open
Blocked by: 01
Map: [TaskSpec map](../map.md)

## Question

What must every TaskSpec state, whatever its subtype? The base field set: outcome, starting and terminal states, Task-level tests, scope and boundary (files, projects, functions touched or added), limits, what it needs from a human, estimates, the reference slot (shape only), tracker links. Which fields are required, which optional, and what each one means.

## Note from ticket 01 (2026-12-17)

Whether **steps** belong in the contract is deferred to experiment, not argument. Three
arms to test: no steps (executor plans its own), non-binding hints, binding steps. Property 7
(what, never how) argues for none; cheap-model failure modes may argue otherwise.
