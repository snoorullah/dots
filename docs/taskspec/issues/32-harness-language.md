Type: research
Status: resolved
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

## Resolution (2026-12-22)

Python end to end; the incumbent wins, and the note says so plainly. Detail: [research/32-harness-language.md](../research/32-harness-language.md).

1. **Stack:** the validator and harness stay Python, next to `model-bench` and `dots-task` (both stdlib Python, about 28k lines). Ticket 22 extends `model-bench`; ticket 13 must read its stop reasons and sandbox.
2. **Schema tool:** typed Python models as the source, JSON Schema exported, plus a pre-pass banning YAML anchors, merge keys and duplicate keys. Add-and-narrow subtypes get a plain test.
3. **CUE:** does not change the ranking. It is callable from Python as `cue vet`, so it stays the second option, not a reason to move to Go.
4. **Go:** wins only on distribution and strict YAML. A Go rewrite of `model-bench` is about 16k lines for no capability gain; a split needs a JSON handoff the dry-run makes impure.
5. **Flips it:** subtype checks prove hard in Python; the validator must ship where Python or nix is absent; a local Go bench shows both local models write Go as well as Python; CUE's JSON Schema export leaves experimental.
6. **Gap:** no published measurement exists for the local coding models on Go, Rust or TypeScript, and the repo's bench has no such task. Open for the user, who leaned Go: confirm Python, or ask for the Go bench first.
