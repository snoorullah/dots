Type: grilling
Status: resolved
Blocked by: 01, 04
Map: [DPSE map](../map.md)

## Question

What exactly crosses from a formulated problem into the TaskSpec system?

The source's planned final chapter of Volume I (formulation-to-solving handoff) is unwritten,
and TaskSpec ticket 11 (authoring and approval) needs an upstream. Decide what a formulated
problem hands over: outcome as an observable condition, constraints, assumptions still open,
unknowns, evidence, authority to proceed, and which TaskSpec level it becomes.

## Resolution (2026-12-22)

Answer: [HANDOFF.md](../HANDOFF.md). Terms: [GLOSSARY.md](../GLOSSARY.md). Chapter `V1.C19`.

**The handoff record is a parent TaskSpec plus three fields.** Where TaskSpec already states
something, the record uses TaskSpec's own field under its own name: `outcome`, `assets`,
`base`, `tests`, `boundary`. DPSE adds `dossier` (an immutable pin), `open_items` and
`authority` (actor and timestamp). Closed schema. The drafted answer had nine fields with
separate `acceptance`, `before`, `extent` and `constraints` slots; a subagent showed each was
a TaskSpec field written twice, and two lists that say the same thing drift with nothing to
catch it.

1. **Level.** Exactly one WorkItem, never of type `task`, so it cannot reach an executor
   before it is split. Decomposition, sizing and approval stay with TaskSpec ticket 11.
2. **Open items block the whole subtree.** Kinds `gap`, `question`, `assumption`; states
   `open`, `resolved`, `accepted`. While any item is `open`, no descendant may start a Run.
   `accepted` records that someone with authority chose to proceed unresolved, so proceeding
   is an act rather than an omission. This is the one mechanism research 04 shows earns its
   cost; Run 5 is the case it answers.
3. **Assumptions are not a field.** One a before-state predicate can falsify IS an asset
   before-state. The rest are open items of kind `assumption` with a falsifier, including
   tool availability.
4. **Constraints map or block.** Each hard constraint maps to an existing test id or boundary
   id. One that fits neither becomes an open item of kind `gap` and blocks, so it is never
   dropped silently.
5. **Return channel.** A typed return record, four closed reasons: `assumption_falsified`,
   `constraint_discovered`, `outcome_unreachable`, `wrong_problem`. It cites the Run and the
   dossier pin, marks the affected items for reassessment and never deletes them. It is not a
   TaskSpec stop reason, because `gate_failed` cannot separate a false assumption from a bad
   implementation.

Twelve checks, each `<input> -> <verdict>`, are in section 6 of the contract.

**Also settled here:** capture instruments (how an utterance is collected from a document, a
meeting or a mailbox) are out of scope. `V1.C14` keeps signal intake; the instruments go with
the parked work-intelligence material. The register's no-clean-home list is now empty.

**Known risk, raised for TaskSpec ticket 11.** Treating the handoff's acceptance conditions as
TaskSpec `tests` assumes a parent WorkItem may carry tests that are red at its base. Ticket 30
puts every level on one schema but does not say a parent-level test is meaningful. If a
parent's `tests` must be empty, acceptance needs a home of its own and section 1 of the
contract changes.
