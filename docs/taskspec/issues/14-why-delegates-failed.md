Type: research
Status: resolved
Blocked by: 01
Map: [TaskSpec map](../map.md)

## Question

Why did today's 7 delegate runs fail, measured against the spec each was given? Evidence: `.scratch/taskspec/evidence/failed-specs-2026-12-14/` (private) and the model-bench run records. For each run: what the spec said, what was missing or ambiguous, what the model did, and which TaskSpec field or check would have caught it. Only anonymised findings go in `research/`.

## Resolution (2026-12-21)

Findings: [research/14-why-delegates-failed.md](../research/14-why-delegates-failed.md).
Written from the private evidence; anonymised, no spec text quoted.

Seven lineages, not seven files: one spec and its two narrowings are one lineage. The base
TaskSpec v1 would have **caught 3, partly caught 3, and missed 1**. Size is the strongest
predictor in the data: a 2-function sibling spec passed on the same cheap model for about
$0.007 while a 10-function spec failed. No Run violated scope. Total cloud spend on the
failures was about $0.24.

Ten gaps the current design would still miss are listed at the end of the note. The ones that
change other tickets are recorded as notes on those tickets: per-request reasoning budget
(ticket 26), size measuring output rather than specification weight (ticket 05), gates that
cannot run or prove nothing and executor-authored tests (ticket 04), unverified before-state
and dirty dispatch bases (ticket 04), failure modes recorded as text rather than data
(ticket 13), and the missing slot for a definition such as a formula (ticket 02's field set,
to be retested).

Evidence limits stated in the note: the two local runs have no usage log, one gate's sandbox
availability is unverified, length-stop causes are inferred rather than read from provider
logs, and the rule counts are the author's reading of the specs.
