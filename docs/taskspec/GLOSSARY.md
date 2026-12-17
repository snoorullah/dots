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
