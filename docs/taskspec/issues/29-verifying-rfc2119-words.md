Type: research
Status: open
Blocked by: 07
Map: [TaskSpec map](../map.md)

## Question

Ticket 07 allows only `MUST` and `MUST NOT` in a TaskSpec, because a Run cannot fail for
ignoring a `SHOULD`. Can the rest of RFC 2119 be made verifiable instead of dropped?

For each of `SHOULD`, `SHOULD NOT`, `MAY`, `OPTIONAL`, `RECOMMENDED`: find how other
disciplines check them, and whether any of it is mechanical. Look at conformance-testing
practice for IETF and W3C specs (test suites that mark SHOULD-level assertions, the W3C
"at risk" and conformance-class machinery), the ISO Directives Part 2 verb table and its
auditing practice, EARS and requirement-quality tooling (INCOSE rules, Reqtify, Doors
attributes), medical and aviation procedure standards where "should" steps are audited, and
anything agent-era that scores soft constraints (LLM-judge rubrics, graded evals, partial
credit).

Deliver: for each word, either a mechanical check with its false-positive cost, or a reasoned
"cannot be checked, drop it". Also answer whether a permission word (`MAY`) is needed at all
when anything unstated is forbidden by default.
