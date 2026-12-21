Type: research
Status: resolved
Blocked by: 01, 02
Map: [TaskSpec map](../map.md)

## Question

What prior art exists for work contracts between humans and agents? A novelty and discovery sweep, run like a scientist: spec-driven development tools, software-factory patterns, agent task formats, design-by-contract, PR-FAQ and similar, papers. Sources: Reddit, Hacker News, X, Quora, Medium, dev.to, GitHub, papers, search engines. What is new, what is proven, what is missing that TaskSpec must supply.

## Resolution (2026-12-21)

Findings: [research/19-prior-art-sweep.md](../research/19-prior-art-sweep.md), 54 sources.

**Headline: no system enforces size or ambiguity.** Every spec tool and agent platform gives
advice or a template. Only benchmark curation filters bad tasks, and it does so by human
screen. Two audits found a major benchmark's tests accepting wrong patches, and agents have
been observed tampering with tests. No outcome study was found for any of the spec-driven
development tools.

**Copy as proven:** pinned base commit with must-fail-then-pass tests and a must-keep-passing
set; a reference solution that must pass the gate; tests on final state, not path; design by
contract mapped onto fields (precondition is `base`, postcondition is `tests`, invariant is
the keep-passing set); INVEST "small" and "testable" and ISO 29148 "singular" and "verifiable"
as validator checks; read-only reference loading; per-Run limits kept apart from the task
text; numbered, typed, approver-gated records.

**New and unproven, so they are experiment arms, not assumptions:** held-out gates the
executor cannot see; rejecting a gate that passes on a stub; a specification-weight ceiling;
a closed schema for agent work; typed stop reasons; "the author writes the gate"; a
human-needs list that blocks unattended dispatch.

**Gaps TaskSpec must supply itself:** a deterministic reject for too big or too vague; a
check that a gate is strong rather than merely red-then-green; budgeting the cost of
reviewing the spec; whether size varies by tier; a non-code atom; who writes the tests, costed;
typed human acts; and measured outcomes, since no controlled study shows any spec format
improves agent success.

Caveat: six pages were fetched; the rest rests on search excerpts, tagged in the note. Reddit
was blocked to the search tool and X and Quora were not reached, so the community evidence is
weaker than the ticket asked for.
