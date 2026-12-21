Type: research
Status: open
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
