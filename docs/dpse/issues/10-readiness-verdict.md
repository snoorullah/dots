Type: grilling
Status: open
Blocked by: 08
Map: [DPSE map](../map.md)

## Question

What can a deterministic readiness verdict actually test?

The source's "sufficient understanding?" gate has no checker, and prior-art mapping (ticket
02) found that no prior art gives one: every system it surveyed records structure, and none
says when a representation is sufficient for the next operation. It also found no prior art
that ranks gaps by decision impact as a checkable rule.

Readiness is settled as conditions per next operation, never one score (`V1.C15`). Decide what
those conditions are: which of them are computable from the typed record alone, which need a
person, and what the verdict is when a condition cannot be computed. The chapter definition of
done bans a check that needs judgement, so a readiness condition that cannot be written as
`<concrete input> -> <binary verdict>` is not a condition — it is an open item on the handoff,
which blocks.

Blocked by ticket 08: a condition is stated over typed objects, so the type set comes first.
