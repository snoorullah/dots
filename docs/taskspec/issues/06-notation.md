Type: grilling
Status: resolved
Blocked by: 02, 15
Map: [TaskSpec map](../map.md)

## Question

Which notation does a TaskSpec use: a schema language (JSON Schema, CUE, Pkl), a DSL, typed code, pseudo-code or algorithmic notation, or something more native to agents? It must be checkable deterministically (pass or fail) and must never contain code or code examples.

## Resolution (2026-12-21)

Two layers, per research 15: a typed closed record, with controlled-English slots inside it.
No single notation does both jobs, because a schema can only constrain a string by enum or
regex, and approved-word lookup with "use X" replacements cannot live in a schema.

| Decision | Settled |
|---|---|
| On disk | YAML. Assets nest (ref, before-pin, after-state) and prose slots are multi-line; cheap models read it well. |
| Subtypes | Add and narrow only, never widen. Anything valid under a subtype is valid under the base, so tooling can always fall back. |
| Executor input | One deterministic renderer: spec to prompt, same input same output, no model in the loop. Every tier sees the same contract, rendered once. Research 24 requires this so an arm changes one mechanism and not the wording. |
| Layer-1 schema technology | **Not decided.** See below. |

**Deferred: which language and schema tool owns layer 1.** Research 15 ranked Pydantic
exported to JSON Schema first and CUE second, but that assumed a Python validator. The user
is inclined towards Go and unsure whether Go suits the whole factory harness. That is a
bigger question than notation and it is now ticket 32; this ticket's other three decisions do
not depend on its answer.
