Type: research
Status: resolved
Blocked by: —
Map: [DPSE map](../map.md)

## Question

Which parts of the source's Problem Representation Theory are reinventions of established
work, and what should we adopt instead?

Map each PRT construct to prior art and judge fit: justification and truth maintenance
(JTMS, ATMS), issue and design-rationale models (IBIS, QOC, DRL), goal-oriented requirements
and obstacle analysis (KAOS, i*), problem frames, argument structure (Toulmin), provenance
(W3C PROV-O), bitemporal data, evidence grading (GRADE), and anything better found on the way.
For each: what it gives, what it lacks, maturity, tooling, and whether it is domain-agnostic.

Deliver `docs/dpse/research/02-prior-art-mapping.md`: construct → prior art → adopt / adapt /
reject, and an estimate of how far the ontology shrinks if we adopt.

## Resolution

Written up in [research/02-prior-art-mapping.md](../research/02-prior-art-mapping.md).

- **Adopt:** PROV-O vocabulary (provenance, agent, revision), the SQL:2011 two-time model (valid and recorded time), Dung's single attack relation.
- **Adapt:** justification records from JTMS/ATMS (no engine), IBIS question/option/decision, KAOS goal tree with obstacles, Toulmin grounds/warrant, GRADE's vector shape (own domains).
- **Reject:** QOC, DRL, i*, problem frames (principle only), Cynefin.
- **Ontology shrink:** about 48 source entity types to about 13 core types plus about 8 relations, an estimate to be tested.
- **No prior art covers:** a deterministic readiness verdict, checkable decision-impact ranking of gaps, reproducible decomposition of natural language into typed units.
