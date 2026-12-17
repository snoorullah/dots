Type: grilling
Status: resolved
Map: [TaskSpec map](../map.md)

## Question

What is a **Task**, and what is a **TaskSpec**? Is the TaskSpec the contract and the Task the work it describes, and how do they differ from a job, a run, a slice and a ticket? Test the problem statement's 12 properties: which hold, which are wrong, which are missing.

## Resolution (2026-12-17)

**Task and TaskSpec are two things.** A Task is the unit of work: it has an identity, a
state and a history. A TaskSpec is the contract document that defines it. One Task has
exactly one current TaskSpec; the spec may be revised, the Task endures. One attempt at a
Task is a **Run**. The 7 failures of 2026-12-14 were 7 Runs, not 7 Tasks.

**Size: the smallest complete unit.** A Task is the smallest unit of work that results in
an independently quantifiable, verifiable, testable, single complete outcome carrying its
own value. The code atom is a function-sized outcome. If an outcome can be split into two
independently verifiable complete outcomes, it is two Tasks. The validator enforces this,
so "too big" becomes a failing check rather than a judgement call.

**Value is structural, but a parent must claim it.** An outcome that nothing uses yet (a
helper function) is still a Task, provided a parent in the hierarchy declares it needs it.
Validity rule the validator enforces: exactly one named parent, of any level the hierarchy
allows, resolving to a real record. Which levels exist is ticket 08's question.

**dots-task records are Tasks.** A `dots-task` record is a Task with no TaskSpec attached
yet. TaskSpec is a field added to the record, not a second system. Existing records stay
valid un-spec'd.

**Property 10 downgraded to a slot.** The base TaskSpec carries a typed reference slot
(kind, id, as-of). Resolution, AST accuracy, expiry and drift belong to the reference-layer
map. The validator checks the slot's shape, not the target.

### Deferred to experiment, not decided here

The user declined to fix four points by argument; they are settled by evidence instead.

| Question | Goes to |
|---|---|
| Does "deterministic" mean one output or one verdict? | ticket 03, decided by experiment |
| Does the spec vary by executor tier? | ticket 26 (new) |
| What is the atom for non-code subtypes? | ticket 10, informed by research 19 |
| Are steps part of the contract? | ticket 02, as an arm |

### The 12 properties after this ticket

- **Hold:** 1 (with the parent rule), 3, 4, 5 (as "smallest complete"), 6, 7, 8, 11, 12.
- **Open to evidence:** 2 (determinism), 5's step clause, 9 (hierarchy shape, ticket 08).
- **Downgraded:** 10, to a reference slot.
- **Missing, added here:** a Task has exactly one named parent; a Run is distinct from a
  Task; a TaskSpec is revisable while its Task endures.
