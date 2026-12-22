Type: research
Status: resolved
Blocked by: 02
Map: [TaskSpec map](../map.md)

## Question

Which notations can express a TaskSpec and be checked deterministically? Compare schema languages (JSON Schema, CUE, Pkl, Dhall, TypeSpec), structured-output tools (BAML), behaviour notations (Gherkin), and formal or algorithmic notations (TLA+, Alloy, pseudo-code conventions): checkability, readability for humans and models, tooling, how each handles subtypes.

## Resolution (2026-12-21)

Findings: [research/15-notation-options.md](../research/15-notation-options.md), 20 notations
compared on nine axes.

**No single notation carries both the machine-checked structure and the controlled-English
slots. A two-layer design is needed.** Layer 1 is a closed typed record (YAML or JSON) with
cross-field validators. Layer 2 is the controlled-English slots inside it, checked by an
EARS-shaped clause parser plus a register lookup. Schema languages can only constrain a
string by enum or regex, so an approved-word lookup with "use X" replacements cannot live in
the schema, and putting the register into the schema as enums would force a schema release
per approved word.

Ranked for layer 1: Pydantic models exported to JSON Schema (cheapest for Claude to write,
drives constrained decoding, needs class discipline for narrow and forbid); CUE (best
semantic fit for add, narrow, forbid, weakest LLM familiarity); Pkl or KCL. Rejected: Dhall
(LLMs write it poorly), Gherkin or EARS as the whole spec (no closed record), TLA+/Alloy/Z
(wrong problem size), Concordion (inlines the runner, which ticket 02 forbids).

Caveat from the note: several official pages returned partial content, so claims about Pkl,
TypeSpec, Pydantic's discriminated unions and Eiffel inheritance are marked unverified. No
head-to-head study exists of how well LLMs write these notations, so those ratings are
judgement. Feeds ticket 06.
