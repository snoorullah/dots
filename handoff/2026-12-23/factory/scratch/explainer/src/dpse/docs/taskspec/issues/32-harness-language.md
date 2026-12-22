Type: research
Status: open
Blocked by: 06
Map: [TaskSpec map](../map.md)

## Question

Which language should the validator and the wider factory harness be written in, and which
schema technology follows from that choice?

The user is inclined towards Go and unsure whether Go suits the whole harness. Research 15
ranked Pydantic-exported JSON Schema first and CUE second, but that ranking assumed a Python
validator; the language choice comes first.

Compare at least Go, Python, Rust and TypeScript against what this harness actually has to
do: parse and validate YAML against a closed schema with add-and-narrow subtypes; run a
clause grammar over controlled-English slots; look terms up in an append-only register; call
model APIs and stream; run sandboxed executors and gates; hash and pin references; read and
write a run ledger; and ship as something installable through nix alongside the existing
tooling.

For each language answer: schema and validation story (what plays the part Pydantic plays),
JSON Schema generation for constrained decoding, YAML handling, parser-generator options for
the clause grammar, LLM client maturity, sandboxing and subprocess control, single-binary
distribution, and how well an LLM writes and maintains it.

Note what already exists here, read-only: model-bench and dots-task are the incumbent tools,
so say what language they are in and what a rewrite or a split would cost. CUE is itself
written in Go and embeddable, which may change the ranking.

Deliver a recommendation with the trade-offs, including the option of a mixed stack (one
language for the validator, another for the harness) and what that costs. State plainly if
the honest answer is that the incumbent language should win by inertia.
