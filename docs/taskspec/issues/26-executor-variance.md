Type: prototype
Status: open
Blocked by: 02, 23
Map: [TaskSpec map](../map.md)

## Question

Does one TaskSpec serve every executor unchanged, or does it need an executor-specific part?
Three candidate shapes: one identical contract for the user, Claude and cheap delegates, with
executor and budget as fields on the Task; one shared core plus an appended executor profile
(tools, budget, escalation); or a narrower, more literal spec for cheap tiers. Deferred from
ticket 01 by the user's decision to settle it by evidence. Resolve it as an experiment arm on
the suite, not by argument.
