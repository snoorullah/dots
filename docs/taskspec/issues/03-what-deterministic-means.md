Type: grilling
Status: open
Blocked by: 01, 23 (evidence-gated: decided from experiment, see the note below)
Map: [TaskSpec map](../map.md)

## Question

What does "deterministic" mean for a Task? The problem statement says a Task always produces one solution, and that input x always gives output y. Is the requirement one exact output, or one acceptable terminal state checked by tests? Where must the TaskSpec be deterministic, and where may the work vary?

## Note from ticket 01 (2026-12-17)

The user declined to fix this by argument: decide it from experiment and real examples. The
candidates on the table are a deterministic **verdict** (any correct output passes, same
answer every time) versus a deterministic **output** (byte-identical artifact), with a
third option of determinism varying per subtype.
