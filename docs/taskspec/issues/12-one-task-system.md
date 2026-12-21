Type: grilling
Status: open
Blocked by: 02, 08, 18
Map: [TaskSpec map](../map.md)

## Question

What is the one task system? dots-task, its ERP link, company work, local work and taskwarrior become one system inside the factory. Which record is the source of truth, which become mirrors or views, which way does sync run, and how does the ERP-tracking rule (one ERP Task per unit of company work) map onto TaskSpecs?

## Note from ticket 02 (2026-12-21)

Widened by the user: the one task system must account for Linear, GitHub, herdr projects and
work arriving by email and Slack, not only dots-task, the ERP and taskwarrior. It must also
distinguish planned, unplanned, routine and urgent work, and carry budgets. Research runs in
ticket 28 first.

## Narrowed (2026-12-21)

Ticket 28 left this map as its own effort. This ticket keeps only the narrow question the
destination names: how one **Task** record is held across `dots-task`, the ERP and taskwarrior.
Linear, GitHub, herdr projects, email, Slack, work classes and budgets belong to the
work-intelligence map.

## Decision from ticket 18 (2026-12-22, user)

A local `done` on a Task bound to a company ticket is **allowed**. The Task is then marked
`drift` until the owning tracker (the ERP) agrees, and the drift is surfaced, never silently
merged. The owner still decides lifecycle status; the local `done` is a claim awaiting
confirmation. Research: [18](../research/18-tracker-unification.md). Ticket stays open for the
remaining questions (source of truth per Task kind, mapping of ERP rules onto TaskSpecs).

