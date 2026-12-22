Type: research
Status: resolved
Blocked by: 08
Map: [TaskSpec map](../map.md)

## Question

What sits above a Task: a fixed ladder of named levels (company, domain, project,
sub-project, goal, sprint, outcome, KPI), or one recursive WorkItem node with a type field,
one parent and its own spec, where only type `task` is executable?

Ticket 08 settled that every level carries a spec in the same schema. It did not settle the
level set, and the user asked for this to be decided by research and experiment rather than
argument.

Research: how work hierarchies are modelled in practice and what breaks. Cover OKR structures
and their failure reports, work-breakdown structures and WBS-dictionary practice, tracker data
models (issue/epic/initiative ladders and their escape hatches), recursive-task models
(taskwarrior dependencies, org-mode trees, Taskpaper, hierarchical planners), goal-graph
models in agent planning (HTN, PDDL task networks), and anything with evidence on how often
work refuses to fit a fixed rung.

Experiment: the real corpus is this user's own open work across its current trackers. Classify
a sample under each model and count how many items need an escape hatch, how deep the trees
run, and how often a level is skipped. Report which model costs less to maintain.

Deliver a recommendation with the evidence, plus the cost of changing the answer later.

## Resolution (2026-12-21)

Findings: [research/30-level-set.md](../research/30-level-set.md), including a mechanical
count over the user's 441 open work items and a hand-classified sample of 60.

**One recursive WorkItem wins, with guard rails.** Type, one parent, its own spec; only type
`task` is dispatched. The guard rails keep the ladder as data rather than as storage: a closed
type registry, an allowed-parent table per type enforced by the validator, a depth cap
starting at 6, and root items permitted with the count of unparented items reported.

Evidence: Jira, Azure Boards and GitHub all converged on a configurable top or plain
recursion; WBS practice is recursive; HTN planners use one node type where only primitive
tasks execute; and this repo's own docs already run three different ladders (8, 4 and 2
levels). Locally, hierarchy is currently expressed in five mechanisms at once, 21% of items
sit on no rung at all, and stored depth never exceeds 4.

**Honest reading of the sample:** 40 of 60 items (67%) need an escape hatch under a fixed
ladder, but only 4 of 60 (7%) need recursion or a new type that a ladder could not give. The
case for recursion rests on maintenance cost and on the cheapness of reversing it, not on the
67%.

**Cost of being wrong:** adding a ladder later is a lint over type and parent, which is
cheap. Going from stored level numbers to recursion means migrating storage, validator and
reports.

**One finding contradicts a settled decision.** 21 of the 60 sampled items sit in two
groupings at once (a project and a wave). A single-parent tree cannot hold that, under either
model, so a `member-of` edge is needed. Ticket 08 settled four edge types and this would make
five. Recorded there as an open amendment for the user.

Caveats: no published rate exists for how often work refuses a rung; the sample is one
person's infrastructure-heavy work classified by one reviewer; several sources could not be
reached.
