Type: research
Status: resolved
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

## Resolution (2026-12-21)

Findings: [research/29-verifying-rfc2119-words.md](../research/29-verifying-rfc2119-words.md).

**Drop all five. MUST and MUST NOT stand as the only obligation verbs, as ticket 07 decided.**

| Word | Replacement |
|---|---|
| SHOULD, RECOMMENDED | a MUST with an unless-clause whose condition is observable, or delete the clause |
| SHOULD NOT | a MUST NOT with a stated limit |
| MAY, OPTIONAL | name the Asset or the allowance, or write a `WHERE <feature>, X MUST <observable>` clause |

Every mechanical check for SHOULD collapses into either a MUST or a self-waiver the executor
writes for itself. LLM judges on soft criteria reach kappa 0.1 to 0.45 and drift between runs.
ISO, W3C test suites, aviation, clinical and GMP practice all keep "should" out of the
pass/fail verdict; where it is audited, it is a default path plus a deviation record with a
named human approver, and a Run has no approver mid-flight.

**MAY is not needed.** Under default-deny, permission is data, not a verb: forbidden means any
changed path that is not a named Asset and matches no allowance. A MAY cannot fail, so it
cannot be gated, and it reads to a cheap executor as an invitation to widen scope.

**Stop reasons stay at eight.** A spec containing a banned word is rejected before any Run, so
no stop reason is involved. A non-gating observation channel was considered and not
recommended now; if built, a crashed probe would be `probe_error`, never `infra_error`.

Caveat: most claims are graded as search-summary only. RFC 2119 itself and one judge abstract
were opened; the kappa figures come from 2026 preprints and should be opened before being
quoted elsewhere.
