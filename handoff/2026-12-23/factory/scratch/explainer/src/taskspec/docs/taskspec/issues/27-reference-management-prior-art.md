Type: research
Status: resolved
Blocked by: 02
Map: [TaskSpec map](../map.md)

## Question

How do existing tools guarantee a reference to a piece of code or knowledge, and keep it from
drifting? Survey what can be adapted or taken as inspiration: LSP and index servers (SCIP,
Kythe, tree-sitter, Sourcegraph), stable-identifier schemes (content hashing, Unison-style
hashed definitions, `git` blob and line-range pinning, Semantic Versioning for symbols),
literate and docs-as-code tooling that binds prose to code (Sphinx autodoc, rustdoc intra-doc
links, Doxygen, Code Connect), link-rot and drift checkers, and knowledge bases with typed
links (Roam/Obsidian block refs, SKOS, RDF).

Decide from the findings whether a TaskSpec's **assets** and its **reference slots** are one
mechanism or two. The candidates from ticket 02: one slot type carrying kind, id, as-of and
before/after state; or two lists, assets being what the Task changes and references being
what it must read.

Scope guard: this ticket surveys and recommends. Building the reference layer stays out of
scope for this map.

## Resolution (2026-12-21)

Findings: [research/27-reference-management.md](../research/27-reference-management.md), 40
numbered sources.

**Decision: one ref type, two roles.** A `ref` is `kind` + `locator` + `pin`, where the pin is
immutable (a commit SHA, never a branch). It appears in two lists: `refs`, read-only, and
`assets`, a ref plus a before-pin plus an after-state. The after-state is a predicate, the
Task-level tests, not a pin, because the content does not exist yet; the Run records the
resulting hash. A ref may not appear in both lists, and assets stay a subset of the write
scope.

Top mechanisms to borrow, cheapest first: the three-part reference (stable id, locator kind,
immutable pin); a closed `kind` vocabulary for disambiguation; a content hash over a
canonical form; drift as re-resolve-and-compare with graded severity; position used only as a
fallback and never as identity; an explicit unresolved state. AST-mapped drift
classification and temporal validity are expensive and belong to the reference-layer map.

Counter-argument on the record: two lists sharing one struct is arguably two mechanisms, since
after-state, write-scope gating and red-at-base attach to assets alone. Collapsing to one list
with a role field stays a mechanical change if experiments show authors confuse the two.

Caveats from the note: no tool was found that pins an agent's context references and
re-verifies them (one session, so a negative result rather than proof); the staleness study
and the temporal-knowledge work are unreviewed preprints; several vendor figures were not
reproduced, and six specific behaviours are marked unverified rather than filled from memory.
