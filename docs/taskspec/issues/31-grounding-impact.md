Type: research
Status: resolved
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

## Resolution (2026-12-21)

Findings: [research/31-grounding-impact.md](../research/31-grounding-impact.md).

**Six grounds, each with a source, a refresh rule and a verification.**

| Ground | What it is | Where the number comes from |
|---|---|---|
| M1 | recurring spend at stake | invoices, billing exports, contract lines |
| M2 | time recovered | occurrences x minutes saved, from scheduler, CI and git logs plus a timed run |
| M3 | exposure count | what stops if this fails, from inventory and the dependency graph |
| M4 | incident evidence | the incident log; known-exploited feeds for security work |
| M5 | external obligation | expiry, end-of-support, renewal or clause, linked to the document |
| M6 | derived unblocking | computed from the graph over the dependents' M1-M5; never typed by a human |

Impact is the **highest tier the Task can cite**, taken as a max and never a sum. A Task with
no citation gets no tier. Reversibility is observable but measures the cost of being wrong, so
it belongs to risk, not impact.

**Rejected:** revenue attributed to a task (the counterfactual is never observed); free-scale
value scores and confidence multipliers; raw "people affected" (always 1 for personal work);
estimated cost of delay in currency; graph centrality alone; separate severity and urgency
fields; satisfaction surveys; effort or token spend as a proxy for value; money planned per
task; multiplying ordinal levels; and **agent-authored impact tiers**, which launder an
opinion into something that looks measured. An agent may fetch evidence; it may not author the
tier.

**The irreducible judgement** is why a root Goal matters at all. It is held in three small
items, authored by the principal only: one 3-level anchored weight per root Goal with a
one-line reason; a few named constants (the value of an hour, tolerable downtime), versioned;
and one threshold table mapping metric values to tiers. All are dated and reviewed; the
surface does not grow with the number of Tasks. Seven drift checks are proposed, chiefly a
monthly blind rank of ten random Tasks against the computed order, and predicted-versus-
realised ratios per author.

**The hardest case, answered.** Tidy-up, learning and nicer-setup work cannot be grounded.
It is marked `grounding: none`, takes only the parent ceiling times criticality, and gets a
fixed **appetite** in tokens or hours: it ships inside that budget or is dropped. The share of
effort sitting in `grounding: none` is itself reported. Most infrastructure work does ground
after all, as exposure, incidents or expiry rather than as value.

Open for ticket 09: the threshold values, and the field list (`impact_tier`, `impact_basis`,
`grounding`, `appetite`).

Caveats: four figures were checked against sources; the rest are from recall and marked in
the note. No inter-rater figures exist for RICE, ICE or WSJF.
