Type: research
Status: open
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
