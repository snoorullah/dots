# Glossary: TaskSpec

Terms settled by the [TaskSpec map](map.md). One meaning each, everywhere. A term enters
this file only when a ticket resolves it; the resolving ticket is named.

## Task

The smallest unit of work that produces an independently quantifiable, verifiable, testable,
single complete outcome carrying its own value. It has an identity, a state and a history,
and exactly one named parent. If its outcome can be split into two independently verifiable
complete outcomes, it is two Tasks.

Settled by [What is a Task, and what is a TaskSpec?](issues/01-what-is-a-task.md).

## TaskSpec

The contract document that defines one Task, shared unchanged by the user, Claude and any
delegated model. A Task has exactly one current TaskSpec; the spec may be revised while the
Task endures.

Settled by [What is a Task, and what is a TaskSpec?](issues/01-what-is-a-task.md).

## Run

One attempt at a Task by one executor under one budget, ending in pass, fail or abort. A
Task may have many Runs. The failures of 2026-12-14 were Runs.

Settled by [What is a Task, and what is a TaskSpec?](issues/01-what-is-a-task.md).

## Parent

The single record above a Task that claims it: it declares the Task's outcome is needed. A
TaskSpec is invalid without exactly one named, resolving parent. Which levels may be a
parent is open ([hierarchy](issues/08-hierarchy-and-dependencies.md)).

Settled by [What is a Task, and what is a TaskSpec?](issues/01-what-is-a-task.md).

## Reference slot

The typed field in a TaskSpec that points at a thing outside it: its kind, its id, and the
time it was true. The base TaskSpec defines the slot's shape only; resolving it, and
detecting drift or expiry, belong to the reference-layer effort.

Settled by [What is a Task, and what is a TaskSpec?](issues/01-what-is-a-task.md).

## Asset

A thing a Task changes, named in its TaskSpec with the state it is in before and the state it
must be in after. A file, a function, a record, a document. Whether an Asset is the same
mechanism as a reference slot is open ([reference prior art](issues/27-reference-management-prior-art.md)).

Settled by [What must every TaskSpec state?](issues/02-what-a-taskspec-states.md).

## Base

The point the work starts from: a commit for code, a described world-state otherwise. A
TaskSpec is valid only if its Task-level tests fail at its Base.

Settled by [What must every TaskSpec state?](issues/02-what-a-taskspec-states.md).

## Boundary

The two scopes a TaskSpec states: the **write scope**, what the Task may change, and the
**read scope**, what it may consult. Every Asset lies inside the write scope; the read scope
is normally much wider.

Settled by [What must every TaskSpec state?](issues/02-what-a-taskspec-states.md).

## Task-level test

A scenario stating what must be observably true for the Task to be complete. Written in the
TaskSpec in the fixed vocabulary; the thing that executes it is pointed at, not inlined. Not a
code test: a unit test can pass while the Task-level test fails.

Form settled by [How are Task-level test scenarios written and dry-run?](issues/04-task-level-tests.md);
placement settled by [What must every TaskSpec state?](issues/02-what-a-taskspec-states.md).

## Limits

The executor-independent size ceilings a TaskSpec states: how many Assets, how large a change.
Token, wall-time and turn budgets are not Limits; they are set per Run at dispatch.

Settled by [What must every TaskSpec state?](issues/02-what-a-taskspec-states.md).
