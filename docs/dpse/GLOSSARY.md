# Glossary: DPSE

Terms settled by the [DPSE map](map.md). One meaning each, everywhere. A term enters this
file only when a ticket resolves it; the resolving ticket is named.

The [TaskSpec glossary](../taskspec/GLOSSARY.md) governs the words the two series share. Where
a DPSE word would collide with one of its terms, DPSE uses the renamed form given in
[REGISTER.md](REGISTER.md) section 1: unit of work, check, extent, attempt, ledger, pointer.

## Chapter

One numbered part of the series, with a permanent id of the form `V<volume>.C<nn>`, its own
scope, exclusions, dependencies and status. A chapter is the unit that is specified, reviewed
and cited; the register lists every one of them.

Settled by [DPSE master register](issues/01-master-register.md).

## Normative statement

A sentence in a chapter that binds, written with `MUST` or `MUST NOT`, carrying a permanent
requirement id, a named check and a fixture. Any other sentence in a chapter is rationale and
binds nothing.

Settled by [Chapter definition of done](issues/06-chapter-definition-of-done.md).

## Named check

The test a normative statement is held to, written as `check: <input> -> <verdict>`, where the
input is a concrete artifact (a named file, field, record or value) and the verdict is binary
and computable from that input alone. A check that needs a person to weigh something is not a
named check, and a statement without one is not normative.

Settled by [Chapter definition of done](issues/06-chapter-definition-of-done.md).

## Fixture

The one-to-three-line case written out beside a normative statement: the smallest input that
passes its check, or the smallest that fails it. Described cases do not count; the fixture is
the text itself.

Settled by [Chapter definition of done](issues/06-chapter-definition-of-done.md).

## Work kind

One of the five fixed categories a worked example may belong to: software and product change;
IT and security operations; research and analysis; commercial work; personal admin. The list
is closed, so "unlike kinds of work" is a countable property rather than a judgment.

Settled by [Chapter definition of done](issues/06-chapter-definition-of-done.md).

## Structural chapter

A chapter whose subject is the series' own machinery rather than any kind of work, such as
requirement language or wire formats. It may carry one worked example instead of two, and it
claims that exemption only by appearing in the capped list in
[CHAPTER-DOD.md](CHAPTER-DOD.md) section 6.

Settled by [Chapter definition of done](issues/06-chapter-definition-of-done.md).

## Pointer chapter

A chapter whose body is mostly a statement of what it delegates to TaskSpec, plus the
DPSE-specific remainder. Marked in the register's Overlap column.

Settled by [DPSE master register](issues/01-master-register.md).

## Parked chapter

A chapter kept on the books with its id and coverage entries intact, but outside this series'
scope and waiting for a home elsewhere. The eleven former Volume V chapters are the only ones.

Settled by [DPSE master register](issues/01-master-register.md).

## Handoff record

What crosses from a formulated problem into the TaskSpec system: a parent TaskSpec, under
TaskSpec's own field names, plus an immutable dossier pin, an open-items register and an
authorisation. Its schema is closed. It produces exactly one WorkItem, never of type `task`.

Settled by [Formulation-to-solving handoff](issues/07-handoff-to-taskspec.md).

## Open item

An entry on a handoff record's blocking register: a gap, a question or an assumption, in
state `open`, `resolved` or `accepted`. While any one is `open`, no descendant WorkItem may
start a Run. `accepted` records that someone with authority chose to proceed regardless.

Settled by [Formulation-to-solving handoff](issues/07-handoff-to-taskspec.md).

## Return record

What goes back upstream when solving breaks a formulation, carrying one of four reasons:
`assumption_falsified`, `constraint_discovered`, `outcome_unreachable`, `wrong_problem`. It
marks the affected dossier items for reassessment and never deletes them.

Settled by [Formulation-to-solving handoff](issues/07-handoff-to-taskspec.md).
