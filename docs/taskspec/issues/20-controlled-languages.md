Type: research
Status: resolved
Map: [TaskSpec map](../map.md)
Note: run ahead of its grilling at the user's request (2026-12-14).

## Question

Which controlled languages and fixed vocabularies exist across disciplines, and which novel ones
go further? Starting point: ASD-STE100 Simplified Technical English (aircraft maintenance: one word
one meaning, ~900 approved words, writing rules). Find its equivalents in other fields (e.g.
medicine, law, aviation radio, maritime, military, standards bodies, software, logic and
ontology languages) and novel, innovative or unique approaches, including ones built for
machines or LLM agents. For each: how meaning is fixed, how the vocabulary grows, how
conformance is checked (by tool or by person), and what TaskSpec can borrow.

## Answer

41 systems surveyed (24 established, 17 novel). No single one does it all; three layers recur:
a closed word list, fixed sentence templates, and a deterministic checker. Growth is always
gated by a named approver and versioned releases. Constrained decoding guarantees form, not
meaning. Top mechanisms for TaskSpec: RFC 2119-style obligation verbs; an STE-style approved-word
dictionary with "not approved, use X"; EARS/Gherkin clause templates; a vocabulary register with
stable IDs and rule-named findings; LLM-proposed words confirmed only by a human decision.
Weak spots: no outcome studies for STE comprehension or the 2025-26 agent tools.

Detail: [research/20-controlled-languages.md](../research/20-controlled-languages.md)
