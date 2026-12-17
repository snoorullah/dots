Type: grilling
Status: open
Blocked by: 02, 06
Map: [TaskSpec map](../map.md)

## Question

How do TaskSpec subtypes work? The base TaskSpec, code subtypes (feature, fix and others) and three non-code subtypes (ops runbook, sales/marketing, personal admin). What may a subtype add, narrow or forbid? How are subtypes held in code, and how does a new subtype get added?

## Note from ticket 01 (2026-12-17)

The code atom is a function-sized outcome. The atom for each non-code subtype (ops runbook,
sales/marketing, personal admin) is **not** settled: decide it from research, discovery and
experimentation here, not by analogy to code. Watch for the base TaskSpec turning out to be
secretly code-shaped.
