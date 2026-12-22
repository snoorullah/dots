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

One attempt at a Task by one executor under one budget, ending in a typed stop reason
(`passed`, `gate_failed`, `cost_cap`, `time_cap`, `length_stop`, `no_change`, `refused`,
`infra_error`). Its budget carries per-request output and reasoning caps as well as totals,
and a wall-clock ceiling that may differ per lane. A Task may have many Runs. The failures of
2026-12-14 were Runs.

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

A thing a Task changes: a Ref plus the pin it is at before and a predicate for the state it
must be in after. A file, a function, a record, a document. Every Asset lies inside the write
scope, and no Ref may be both an Asset and a read-only reference.

Settled by [What must every TaskSpec state?](issues/02-what-a-taskspec-states.md) and
[Reference management prior art](issues/27-reference-management-prior-art.md).

## Ref

A pointer to one thing outside the TaskSpec: its kind, its locator, and an immutable pin (a
commit, never a branch). Used in two roles: read-only references, and Assets. Position is a
fallback for locating a Ref, never its identity.

Settled by [Reference management prior art](issues/27-reference-management-prior-art.md).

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

The executor-independent size ceilings a TaskSpec states, of two kinds: **output** (Assets
touched, diff lines) and **specification weight** (test scenarios, MUST clauses, distinct
behaviours). Exceeding either fails validation. Token, wall-time and turn budgets are not
Limits; they are set per Run at dispatch.

Settled by [What must every TaskSpec state?](issues/02-what-a-taskspec-states.md).

## Register

The single machine-readable source of approved language: one entry per term, with a stable
id, a class (domain term or approved word), exactly one definition, a status, and who settled
it. Append-only; a changed meaning is a new entry. `GLOSSARY.md` is generated from the
domain-term entries. A TaskSpec records the Register version it validated against.

Settled by [How does the fixed vocabulary work?](issues/07-fixed-vocabulary.md).

## Controlled slot

A part of a TaskSpec the Register governs: the outcome sentence, an Asset's before-state and
after-state, and the test scenarios. Identifiers live in typed slots and are exempt.

Settled by [How does the fixed vocabulary work?](issues/07-fixed-vocabulary.md).

## Gate

The check that decides whether a Task is done. It must fail at the Base, pass with a
reference solution, fail against a stub, and run inside the executor's own sandbox. It is
written by the author, never by the executor whose work it judges.

Settled by [What must every TaskSpec state?](issues/02-what-a-taskspec-states.md), amended
from [Why did the delegate runs fail?](issues/14-why-delegates-failed.md).
