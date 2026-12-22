Type: research
Status: open
Blocked by: 10
Map: [TaskSpec map](../map.md)

## Question

What is the atom of a non-code Task, for each non-code subtype family (`ops`, `sales`,
`admin`), and what field set does each family therefore need?

Ticket 01 settled the code atom as a function-sized outcome, and stated that the non-code
atoms must **not** be derived by analogy to it. Ticket 10 settled the subtype mechanism (two
axes, four verbs, one family level, a gated registry) and reserved these three family ids with
no field sets. This ticket fills them from evidence.

## Method

Follow research 30, which settled the level set the same way: a mechanical count over the
user's real open work, plus a hand-classified sample, plus prior art, and a recommendation
carrying the cost of being wrong.

1. **Discovery over the real corpus.** The user's open non-code work across its current
   trackers. For each item ask what the smallest independently verifiable complete outcome
   actually was, not what a code analogy would suggest.
2. **Prior art per family.** Runbook and change-management practice for `ops`; campaign,
   sequence and pipeline-stage models for `sales`; personal task and GTD-style models for
   `admin`. Include what each one reports as breaking.
3. **Test the base.** Ticket 01 asked explicitly to watch for the base TaskSpec turning out to
   be secretly code-shaped. Name every base field that a non-code Task cannot fill honestly,
   and say whether the fix is a subtype `forbid`, a base change, or a new base field.

## Deliver

Per family: the atom in one sentence, the field set expressed in ticket 10's four verbs,
which base fields it forbids or narrows, what its gate looks like when there is no test
command, and what its `base` is when there is no commit. Plus the evidence and the cost of
changing the answer later.

## Related

- Atom rule and the warning: [What is a Task, and what is a TaskSpec?](01-what-is-a-task.md)
- The mechanism these fill: [How do TaskSpec subtypes work?](10-subtypes.md)
- The base field set they test: [What must every TaskSpec state?](02-what-a-taskspec-states.md)
