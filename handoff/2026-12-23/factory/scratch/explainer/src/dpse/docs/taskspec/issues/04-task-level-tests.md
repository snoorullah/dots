Type: grilling
Status: open
Blocked by: 02, 03
Map: [TaskSpec map](../map.md)

## Question

How are Task-level test scenarios written and dry-run? They say whether the Task is complete and are not code tests. In what form are they written, who or what runs them, and how does a dry-run prove they fail on the starting state before any work starts? What does a scenario look like for a non-code Task?

## Notes from research 14 (2026-12-21)

Four findings this ticket must answer for.

1. **A gate that cannot run, or proves nothing.** "Tests fail at the base" is not enough: a
   `grep` gate is red at base and green on a stub. Require the gate to dry-run in the
   executor's own sandbox, and require it to test behaviour.
2. **Executor-authored tests.** Five of the seven failed specs made the executor write the
   tests that formed its own gate. Red-at-base forbids that, which moves the cost to the
   expensive tier. Say who writes the tests and budget it.
3. **Unverified before-state.** v1 does not require an asset's before-state to be a
   machine-checked predicate at the base. It should be, or the base claim is just prose.
4. **Dirty dispatch bases.** One Run was dispatched from an uncommitted worktree, so its
   preconditions existed nowhere reproducible. The base must contain every precondition.
