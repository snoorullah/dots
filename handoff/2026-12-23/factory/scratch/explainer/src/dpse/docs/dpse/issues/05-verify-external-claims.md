Type: research
Status: resolved
Blocked by: —
Map: [DPSE map](../map.md)

## Question

Are the source's factual claims about outside work true?

Check each against primary sources: what two named open-source projects (a pipeline/workflow
spec and a context store) actually are and do; the claimed planning-benchmark gain (reported
as a relative improvement to a 35.56% pass rate); the claimed judge position-flip rate; and
every other paper, product or benchmark claim the extracts list as needing verification.

Deliver `docs/dpse/research/05-verify-external-claims.md`: claim → verdict (true, partly,
false, unverifiable) → source.

## Resolution

Resolved 2026-12-22. See [research/05-verify-external-claims.md](../research/05-verify-external-claims.md).

- Both repos exist as described. Attractor is a spec set only; CXDB has grown past its v1 non-goals (it now ships a query language).
- TravelPlanner numbers (35.56% vs 18.00%, +97.6%, 275 to 11) match the paper (arXiv 2508.02721), as a self-reported test-set result.
- Judge flip rate: partly true. The study reports a 13.6% mean and 11 trials for 95% agreement with a 50-trial verdict (arXiv 2606.13685; small, single-provider).
- Partly true: CloudEvents required attributes, Temporal failure taxonomy, DMN 1.6 date, Tessl pricing, C-K operators.
- Unverifiable: "COREX", the "identity layer" framework.
