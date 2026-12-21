Type: prototype
Status: open
Blocked by: —
Map: [DPSE map](../map.md)

## Question

What is the smallest set of types and relations the series uses?

Both prerequisites are now answered. Prior-art mapping (ticket 02) estimates the source's ~48
entity types collapse to about 13, with roughly 70 percent becoming roles, attributes,
relations or imported vocabularies, and names the four bodies of work to adopt wholesale.
Decomposition agreement (ticket 03) measured which types two models actually agree on:
`goal`, `constraint` and `observation` are reliable; `causal_claim` and `unknown` are not, and
`assumption` and `causal_claim` overlap by definition.

Produce the type table as a draft to react to: every type with its fields, every relation with
its ends, and for each one the source types it absorbs. Say explicitly which types are kept
despite poor inter-model agreement and why, and which of ticket 02's four adopted vocabularies
each type draws on. The table governs `V1.C04`, and `V1.C07`, `V1.C17` and `HANDOFF.md`
depend on it.

Deliver as `docs/dpse/ONTOLOGY.md`.
