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

## Notes from research 14 (2026-12-21)

- **Per-request output and reasoning budget is missing entirely.** Four attempts ended on a
  single 8192-token turn that was almost all reasoning, and one ended on a one-token length
  stop; the provider ignored the reasoning cap that was set. Run-level token budgets do not
  express this.
- **Limits that look executor-independent are not.** Both timeouts were the local lane at
  480s for work the cloud lane does comfortably. Rule 4 of ticket 02 puts size in the spec
  and budgets on the Run, and cannot express a per-lane time ceiling.
