Type: grilling
Status: resolved
Blocked by: 01
Map: [TaskSpec map](../map.md)

## Question

What is the hierarchy above a Task? Company, Domain, Project, SubProject, Goal, Sprint, Outcome, KPI: which are levels that contain others, which are links, and which are specs themselves? How do Tasks depend on one another (directed relationships, unblocking), and how does a Task state its share of its Sprint, Project and Goal?

## Resolution (2026-12-21)

### Everything above a Task carries a spec

A Goal, a Sprint, a Project states its outcome, its tests (how you know it is met), its
boundary and its parent, in the same schema and the same vocabulary as a Task, as a different
subtype. What differs: a non-Task has children and is never dispatched to an executor. One
validator, one register, and "is this Goal done?" stops being a matter of opinion.

**The level set itself is NOT decided here.** Fixed named levels (company, domain, project,
sub-project, goal, sprint) versus one recursive node with a type field is deferred to research
and experiment: ticket 30.

### Dependency edges

Four types, over the whole graph, independent of parenthood.

| Edge | Means | Enforced |
|---|---|---|
| `blocks` | A must finish before B starts | acyclic; a cycle fails validation |
| `supersedes` | B replaces A; A closes without being done | A may not also be `done` |
| `duplicates` | A and B are the same work | the duplicate closes against its twin |
| `relates-to` | association, no semantics | none |

Only `blocks` feeds the frontier, the critical path and the unblocked share. The cycle rule is
not theoretical: this map grew one the same day, where determinism waited on the experiments
and the experiments waited on determinism.

### Effort share: computed, never authored, and NOT progress

A Task states no percentage. The validator derives two numbers per ancestor:

- **effort share** = size(Task) / size(ancestor subtree)
- **unblocked share** = the size of everything that `blocks`-depends on it, transitively,
  over the same denominator

Worked example. Goal G, total 16: Sprint S1 (T1 = 3, T2 = 5), Sprint S2 (T3 = 8, blocked by
T2). T1 is 19% effort. T2 is 31% effort and gates a further 50%. T3 is 50% effort.

**Known defect, stated by the user and accepted (2026-12-21):** effort share is not progress.
A 3-point Task can be the whole point of a Goal. Effort share may be displayed as effort and
must never be called progress or used as priority. What the work is worth comes from impact
and risk, ticket 09, which is now upstream of this number rather than a late detail.

`unblocked share` does not share the defect: it reads the `blocks` edges, not an estimate.

### Size: one unit, two components

Weight is measured; cost is the price of a unit.

```
size_weight(Task) = behaviours + MUST clauses + literal groups + definitions
size_cost(Task)   = size_weight x tokens_per_unit(tier)
```

`size_weight` is exact today, because the vocabulary is closed (ticket 07). `tokens_per_unit`
is learned per executor tier from the bench ledger; with no data it is 1, so sizes degrade to
pure weight and nothing breaks.

**Cost is counted in tokens, never money.** Settled with the user 2026-12-21:

| Quantity | What it is |
|---|---|
| price | a property of the tier (a cheap model to Opus is roughly 100x; cached to uncached roughly 10x). Pure accounting. |
| allowance | how many tokens this work is worth spending, a function of impact, risk and deadline. A decision. |
| money | recorded after a Run, never planned per Task. |

Folding price into importance would make "high impact" silently mean "expensive", and lose
the common case research 14 found: work that matters and a cheap model can still do.

Three honesty rules the validator MUST follow:

1. **Print the basis.** `31% (cost basis, calibrated)` or `(weight basis, no data)`. Research
   16's support labels apply: calibrated, thin, insufficient data, no estimate.
2. **Print the denominator's coverage.** Shares are over known siblings only: "19% of G as
   specified; G is 60% decomposed."
3. **Never blend cost with elapsed time.** A small Task on the critical path delays more than
   a large one off it. Two numbers, always separate.

## Open amendment from research 30 (2026-12-21)

Four edge types were settled here. The local evidence says a fifth is needed: 21 of 60 sampled
work items belong to two groupings at once (a project and a wave), and a single-parent tree
cannot express that under either hierarchy model. The candidate is a `member-of` edge, many
per item, carrying no ordering and no inheritance of impact.

**Approved by the user (2026-12-22), together with revision propagation from the DPSE harvest.**

Edge set is now six:

| Edge | Many per item | Orders work | Carries impact |
|---|---|---|---|
| `blocks` (acyclic) | yes | yes | no |
| `supersedes` | no | no | no |
| `duplicates` | no | no | no |
| `relates-to` | yes | no | no |
| `member-of` | yes | no | no |
| `derived-from` | yes | no | no |

`derived-from` pins the source item **and its revision** that this item was decomposed from or
relies on. Invalidation is a rule over that edge, not a seventh edge type: when the source gets a
new revision whose change class is semantic or breaking (ticket 07), every item derived from the
old revision is marked `stale` and MUST be re-validated before its next Run. Nothing is deleted;
the old revision stays readable.
