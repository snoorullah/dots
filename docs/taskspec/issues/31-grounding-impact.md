Type: research
Status: open
Blocked by: 01
Map: [TaskSpec map](../map.md)

## Question

Impact must be grounded in observable, stable metrics rather than an author's opinion,
because rule 3 of the base TaskSpec forbids unverifiable authored numbers everywhere else.
Which metrics can carry that weight?

Find what is actually measurable and stable enough to score impact against, for both company
work and personal work. Candidates to test, not a list to accept: money (revenue, cost
avoided, spend), people affected (users, colleagues, customers), time saved per occurrence
multiplied by frequency, failure consequence (what breaks and how visibly), reversibility,
deadline pressure from an outside party, compliance or contractual exposure, and
unblocking-value as a measured rather than estimated quantity.

Survey how other disciplines score value without lying: cost-of-delay and WSJF practice and
its critiques, RICE and ICE and their failure reports, CVSS and its known defects, clinical
and safety severity scales, insurance and actuarial loss models, SRE error budgets as a
quantified risk appetite, and any evidence on inter-rater agreement for value scores.

Deliver: a shortlist of metrics that are observable and stable here, each with where the
number comes from and how often it must be refreshed; the ones to reject and why; and an
explicit statement of what cannot be grounded and must stay a judgement, with the smallest
possible surface for that judgement.

Risk is scored separately and does not inherit; impact inherits as a ceiling multiplied by
criticality. Both constraints are settled (ticket 09) and this research works inside them.
