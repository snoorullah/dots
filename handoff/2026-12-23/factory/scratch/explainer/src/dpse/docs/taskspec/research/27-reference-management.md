# Reference management: prior art for TaskSpec assets and reference slots

Research note for ticket 27. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-21. Anything not verified is marked "unverified".
Method: primary documentation fetched this session; claims a page did not state are marked, not filled from memory.

---

## TL;DR

1. **Every durable scheme has the same three parts**: a stable name, a locator, and an immutable pin. Name alone drifts. Pin alone is unreadable.
2. **Pinning to content or a commit gives immutability, not freshness.** Drift is found only by re-resolving and comparing.
3. **The best drift checks run the reference**, not just look it up (doctests [22]). Lookup checks catch only deletion and rename.
4. **Nothing found pins agent context references automatically.** The closest are provenance conventions and a preprint measuring the problem [36][39].
5. **Recommendation: one reference mechanism, two roles.** Assets and read references share identity, pin and drift check. They differ in write scope and in an after-state that cannot be pinned in advance.

---

## How to read this note

- Section 1 compares identity schemes. Section 2 compares binding and drift checks. Section 3 covers knowledge bases and the agent era.
- "Pin" means the part of a reference that fixes which version of the target is meant.
- "Drift check" means how the tool notices that the target moved or changed.
- Inferences (mine, not a source's claim) are labelled "inference".

---

## 1. Identity: how a reference names a thing

### 1.1 Code-index and symbol-identity schemes

| Item | Identity is | Pin | Stable across edits? | Drift behaviour | Borrow |
|---|---|---|---|---|---|
| SCIP [1][2] | Human-readable symbol string: scheme, package (manager, name, version), then typed descriptors (namespace `/`, type `#`, term `.`, method, macro) [1] | Package version is inside the string [1] | Descriptors form a fully qualified name, "unique across the package" [1]; the page does not state cross-version stability (unverified) | Local symbols cannot leave their document [1] | Typed, readable ids; a closed suffix set per kind |
| Kythe [3] | VName: language, corpus, root, path, signature [3] | Docs advise a full commit hash, not a branch name, for version-control nodes [3] | Signature "does not necessarily need to be stable across different versions of the input" [3] | Anchors tie byte offsets to semantic nodes [3] | Corpus+path+signature split; commit hash as pin |
| LSIF [4] | Numeric element ids, plus monikers (scheme, identifier, kind, uniqueness) [4] | Moniker must be "position independent and stable" [4] | Stability is a requirement the generator must meet [4] | Dump is a snapshot of one workspace [4] | Do not copy opaque numeric ids; Sourcegraph moved away for readability [2] |
| Sourcegraph precise navigation [5] | Symbol identity from the index, not name matching [5] | One upload covers one project at one revision [5] | Uses an index from a nearby commit and translates positions; changed lines may not translate [5] | Falls back to search-based results [5] | Explicit fallback tier when the pin cannot be resolved |
| tree-sitter [6] | A syntax tree; node positions only | None | After `tree.edit` cached node positions go stale; docs suggest re-fetching nodes [6] | Incremental reparse shares structure with the old tree [6] | Use it as a locator engine, not as identity: the docs give no identity guarantee |
| ctags [7] | Tag name, file, and address (line number or search pattern) [7] | None | The page does not say how a pattern address behaves after edits (unverified) [7] | Regenerate the file | A pattern fallback beside a line number (see CodeTour, 2.4) |

Notes:

- SCIP was created because LSIF's numeric ids made debugging hard; the vendor reports indexes about 4x smaller gzipped and a 10x CI speedup, but says the speedup is not due to the protocol alone [2]. These are vendor figures, not reproduced here.
- The SCIP and Kythe pages show the real split: **the name is stable within an index; the pin (version or commit) is what makes it stable across time** [1][3].
- Glean (Meta) stores immutable, de-duplicated facts as a DAG [8], but its introduction page does not define symbol identity or incremental behaviour (unverified).

### 1.2 Content-addressed identity

| Item | Identity is | Names are | What a change does | Limit |
|---|---|---|---|---|
| Unison [9] | Hash of the definition's syntax tree; named arguments become positions, dependencies become their hashes [9] | "Separately stored metadata" that does not affect the hash [9] | Editing creates a new hash; the old one "never changes" [9] | Caller must update the name-to-hash mapping to move to the new version |
| Nix store path [10] | 20-byte digest plus a symbolic name; "will always reference exactly one store object" [10] | Part of the path, but opaque identity is the digest [10] | New build, new path | Digest also depends on the store directory, so identity is store-specific [10] |
| Nix derivation [11] | Inputs listed explicitly as deriving paths; outputs are separate [11] | n/a | For content-addressed outputs the output path is "not known in advance" [11] | Inputs and outputs are different roles over the same identity scheme |
| Git blob and commit [12][13] | Commit SHA; permalink uses the SHA instead of a branch [12] | Branches, tags | A branch link can show different content later; a SHA link cannot [12] | Docs do not say what happens if history is rewritten (unverified) [12] |
| `git log -L` [13] | A line range or a function regex within one file, followed through history [13] | n/a | Follows the range as it moves [13] | Single file, one starting revision [13] |
| IPFS CID [14] | Hash of content plus codec info [14] | Mutable names live elsewhere (IPNS, DNSLink: not explained on the fetched page) [14] | Any difference gives a different CID [14] | "Two identical files can produce different CIDs" through chunking and layout choices [14] |

Reading across the table:

- **Names are the mutable layer, hashes the immutable one.** Unison makes this explicit and gets "instant non-breaking renames" [9]. This is the same split ticket 02 already uses: a spec `id` plus a content hash of the canonical form.
- **Content addressing needs a canonical form.** The CID caveat [14] is the same issue ticket 02 settled for the spec hash: hash the canonical serialisation, never the raw text.
- **Inputs and outputs use the same identity scheme in different roles** (Nix) [10][11]. This is the closest structural analogue to the ticket's question. See section 4.

---

## 2. Binding and drift: how a reference is kept honest

### 2.1 Docs-to-code binding

| Item | Binds by | If the target is gone or ambiguous | Checks meaning or only existence? |
|---|---|---|---|
| Sphinx autodoc [15] | Dotted import path; imports and executes the module [15] | Import fails; remedies are installing, `sys.path`, or mocking [15] | Existence, plus import-time side effects |
| Sphinx `nitpicky` [16] | Any cross-reference | Warns for every unresolved reference; `nitpick_ignore` lists accepted gaps [16] | Existence only |
| rustdoc intra-doc links [17] | Item path in scope, with disambiguators `struct@`, `fn@`, `!` [17] | Rustdoc warns on unresolved or ambiguous links; some forms degrade to literal text [17]; lint name `broken_intra_doc_links` from general knowledge, not the page | Existence and ambiguity |
| Doxygen autolink [18] | Matching names, `Class::name`, argument types for overloads [18] | The fetched page does not cover unresolved targets (unverified) | Existence |
| Figma Code Connect [19] | A file in the repo that points to a design component URL and maps props [19] | The fetched page does not cover drift handling [19] | Not stated |
| Literate programming [20] | The program is the document; "hypertext" [20] | Page does not describe tangle, weave or section references (unverified) | Same file, so drift is structurally limited |
| CodeTour [21] | File plus line, or a regex pattern; optional git ref (none, branch, commit, tag) [21] | Drift detected by a separate CI watcher [21] | Existence of the location |

Observations:

- **Disambiguators matter.** Rustdoc needs `struct@Foo` because one name can live in three namespaces [17]. A TaskSpec reference kind plays the same role.
- **Strictness is a dial.** Sphinx defaults to quiet and offers `nitpicky` [16]; rustdoc defaults to warn [17]. Neither blocks unless the project asks.
- **Autodoc executes code to resolve a name** [15]. A validator that resolves references must not do that.

### 2.2 Drift and link-rot detection

| Item | Detects | How | Limit |
|---|---|---|---|
| Rust doctests [22] | An example that no longer compiles or panics [22] | Extracts code from docs and runs `rustdoc --test`; passes if it compiles and runs [22] | Checks the example, not the prose; `ignore` and `no_run` weaken it [22] |
| Sphinx `linkcheck` [23] | Broken or redirected external links [23] | Opens each link; retries on rate limits [23] | Page does not say whether anchors are checked (unverified) |
| lychee [24] | Broken links in Markdown and HTML [24] | Fast link checker with JSON output [24] | Fragment and offline behaviour not stated on the fetched page (unverified) |
| Snapshot tests (insta) [25] | Output that differs from a stored snapshot | The overview page does not describe storage or review flow (unverified) [25] | Detects change, not whether the change is right; a human reviews |
| OpenRewrite [26] | Not drift detection: applies refactors on a lossless syntax tree and prints it back with formatting preserved [26] | Recipes over a tree rather than text [26] | Page does not mention type attribution (unverified) |
| GumTree [27][28] | Which element moved, renamed, updated, inserted or deleted between two versions [27] | AST mapping (top-down then bottom-up) [28] | Paper reports its own evaluation on 144 manual and 12,792 automated scenarios [28]; numbers not reproduced here |
| difftastic [29] | Syntax-aware diff of two files [29] | Compares syntax trees; falls back to line diff for unsupported formats or very large inputs [29] | A viewer, not an API for pinning |
| Obsidian [30] | Nothing: it rewrites links on rename; a missing target is created as a new note [30] | Tool-managed rename [30] | Only works for edits made through the tool |

Observations:

- **Tiers of check, weakest to strongest** (inference): the target exists; the target's hash matches the pin; an executable check on the target still passes. Doctests are the top tier [22].
- **"Moved" is different from "changed".** Only AST mapping tools can tell them apart [27][28]. A line-range pin cannot.
- **Preventing drift is a different mechanism from detecting it.** Obsidian prevents by rewriting on rename [30]; Unison prevents by never mutating [9]; the rest detect.

---

## 3. Knowledge bases and the agent era

### 3.1 Typed-link knowledge bases

| Item | Identity | Link semantics | Lesson |
|---|---|---|---|
| Obsidian [30] | File name; block id `^abc123` of letters, digits, dashes [30] | Untyped; block links only work in Obsidian [30] | Cheap, but identity is a user-visible name |
| Roam block refs | Not verified: the fetched page returned only a title | unverified | Not used as evidence |
| Zettelkasten [31] | Timestamp id such as `202006110955`, written in the filename and the file [31] | Untyped; meaning comes from written link context [31] | A meaning-free id means a retitle never breaks links [31] |
| SKOS (also in note 20) [32] | One preferred label per language per concept, plus alternates [32] | Typed broader/narrower/related links | Labels are a mutable layer over concept identity |
| RDF [33] | IRI with global scope; "should never change its intended referent" [33] | Triples; mutable sources captured as graph snapshots [33] | Identity is a promise by the minter. Blank nodes are local and non-portable, like SCIP local symbols [33][1] |
| OWL 2 [34] | IRI; no unique name assumption; open world [34] | `sameAs`, `DifferentIndividuals` [34] | Wrong default for a contract: a missing fact must be an error, as note 20 already concluded |

### 3.2 Agent-era and genuinely recent

| Item | What it does | Status of evidence |
|---|---|---|
| MCP resources [35] | Every resource has a URI; `resources/read` returns content; optional `subscribe` notifies on change; `lastModified` annotation is a hint [35] | Specification. It defines **no content hash and no version pin**; a client cannot ask "the resource as of X" (reading of the spec; unverified against later revisions) |
| Context rot study [36] | Applied an existing README/wiki consistency checker to a sample of 356 repositories; found stale code-element references in 23.0% [36] | Preprint (Treude and Baltes, June 2026), no peer review shown; the abstract gives no detail on the checker or sampling [36] |
| Graphiti/Zep [37] | Temporal knowledge graph for agent memory; invalidates old edges, keeps history [37][38] | Preprint with self-reported benchmarks (94.8% vs 93.4% on one benchmark; up to 18.5% on another) and no variance or significance testing in the abstract [37]. Bi-temporal field names not verified |
| Persistent-memory provenance advice [39] | Suggests memories keep repository, branch, commit, file and symbol, and are re-checked before use [39] | Vendor blog, secondary; seen only through a search summary (unverified) |
| Aider repo map [40] | Ranks files by a dependency graph within a token budget [40] | Docs; page does not describe symbol extraction (unverified) |

Plain summary: **a search for tools that pin an agent's code references to a commit and re-verify them found none** (negative result, not proof of absence). The pieces exist separately (commit pins [12], hash identity [9], consistency checkers [36]). Combining them is the gap.

---

## 4. The decision: one mechanism or two?

Terms from tickets 01 and 02: an **asset** is a thing the Task changes, with before-state and after-state, and it must sit inside the write scope. A **reference slot** is a thing the Task must read, with kind, id and as-of.

### 4.1 What the prior art says

1. **Identity and drift are the same problem for both.** Locating a function to edit and a function to read both need name, locator and pin. SCIP, Kythe and git do not distinguish reader from writer [1][3][12].
2. **The before-state of an asset is a pin.** It is exactly "as-of" on a read reference. Nix lists inputs with one scheme [11].
3. **The after-state is not a pin.** The target content does not exist yet. Nix says a content-addressed output's path "is not known in advance" [11]. Inference: the spec can hold only a predicate for the after-state (the Task-level tests, ticket 02); the after hash is a fact the Run records.
4. **Read and write have different drift meaning** (inference). A read reference that drifts means the spec's premise may be stale. A write target that drifts means the base moved and the edit may conflict. Different remedies, same detection (re-resolve, compare pin).
5. **Roles differ in what they gate.** Writes must fall inside `boundary` (ticket 02, rule 5). Reads need no such gate.

### 4.2 The case for ONE mechanism

- One resolver, one canonical form, one drift check. The reference-layer map only has to build one thing.
- Matches Nix: inputs and outputs are different roles over one identity scheme [10][11].
- Avoids the common bug where the same file appears in both lists with two different pins.
- A read reference can be promoted to an asset without changing its identity.
- Fewer closed-schema fields to validate (ticket 02, rule 1).

### 4.3 The case for TWO mechanisms

- The after-state exists only for assets. One slot type then carries a field that is meaningless for reads: "optional by role", which is what closed schemas are meant to avoid.
- Write scope is a safety property. If assets and reads share one list, "is this writable?" becomes a flag, and a flag is easy to get wrong silently. Two lists make the check structural: assets must be a subset of `boundary.write`.
- The validator rule "tests must fail at the base" applies to assets only.
- Different lifecycle: an asset has a history across Runs; a read reference is just a snapshot.
- Different consumers: the executor must edit assets and merely consult references; budgets and prompts treat them differently.

### 4.4 Recommendation

> **One reference mechanism, two roles.** Define one `ref` type: `kind`, `locator`, `pin`. Use it in two lists.

```
refs:    [ ref ]                       # read-only inputs
assets:  [ ref + before-pin + after ]  # after = predicate (tests), not a hash
```

1. **One mechanism for identity, pin, resolution and drift.** This is what the reference-layer map will build and what the validator checks for shape.
2. **Two lists, so write scope stays structural.** The role is the list a ref sits in, not a flag.
3. **An asset's after-state is a predicate, not a pin.** The Run records the after hash.
4. **A ref may not appear in both lists.** A read of a thing the Task also writes is the asset's before-state.

Strongest counter-argument: **"Two lists over one type is just two mechanisms with a shared struct, and the after-state makes assets a different thing."**
If the after-state needs its own semantics (predicate, post-Run hash, diff budget), assets carry most of the complexity and share only the locator with reads. Then the right split is: identity shared, everything else separate, and the "one mechanism" claim is only true of the resolver.
Response: that is the recommendation as stated. If the experiments show agents confuse the two lists, collapse them into one list with a `role` enum; the shared `ref` type makes that a mechanical change. Evidence to decide: a spec-hash instability or confusion rate between the two forms (not measured here).

---

## 5. What TaskSpec should borrow

Ranked by fit and by value for the cost. "Cost" is cost to the spec and validator; resolution cost lives in the reference-layer map.

| Rank | Mechanism | From | Cost | Notes |
|---|---|---|---|---|
| 1 | **Three-part ref: stable id, locator kind, immutable pin** | SCIP, Kythe, git permalink, Unison [1][3][12][9] | Low. Validator checks shape only | Pin for code is a commit SHA, never a branch [3][12]. For non-code, a stated as-of |
| 2 | **Closed `kind` vocabulary with disambiguation** | rustdoc namespaces [17], SCIP descriptors [1] | Low | Kinds are register entries (note 20); an unknown kind fails |
| 3 | **Content-hash pin over a canonical form** | Unison, IPFS caveat [9][14] | Medium. Needs a canonical form per kind | Same rule ticket 02 applies to the spec hash. Commit SHA first; region hash later |
| 4 | **Re-resolve and compare as the drift check, with graded severity** | rustdoc warn, Sphinx `nitpicky` [16][17] | Low in the spec, medium in the layer | Existence, hash, then run. Blocking vs advisory as in note 20 |
| 5 | **Executable binding: a ref that carries a check** | doctests [22] | Medium | Strongest tier; reuses the Task-level tests, so no new runner |
| 6 | **Position as fallback, never identity** | ctags address, CodeTour pattern, `git log -L` [7][21][13] | Low | Line range plus pattern plus commit; position alone is not accepted |
| 7 | **Opaque id plus separate label** | Unison names, Zettelkasten id [9][31] | Low | A rename never breaks a ref; labels may change |
| 8 | **Explicit fallback tier when the pin cannot be resolved** | Sourcegraph [5] | Low | `unresolved` is a state the Run reports, not a silent search |
| 9 | **AST-mapped drift classification: moved vs changed** | GumTree, difftastic [27][28][29] | High | Reference-layer work; keep the field for it, do not build it here |
| 10 | **Temporal validity on knowledge refs** | Graphiti/Zep [37] | High, evidence is preprint | Defer. Revisit only if non-code refs need "valid until" |

### Do not borrow

- **Autodoc-style resolution by executing the target** [15]: a validator must never run unreviewed code to resolve a name.
- **Opaque numeric ids** (LSIF) [2][4]: unreadable when debugging.
- **IPFS location independence** [14]: a TaskSpec lives in a repo; location is part of the meaning.
- **OWL open-world default** [34]: a missing target must fail, not be "possibly true".
- **Tool-only rename rewriting** (Obsidian) [30]: refs must survive edits made outside the tool.

---

## 6. Gaps and cautions

- **No tool found that pins agent context references and re-checks them.** Negative search result, one session, not proof.
- **The agent-era evidence is thin.** The staleness study and Zep are preprints [36][37]; the persistent-memory advice is a vendor blog seen only through a search summary [39].
- **Several fetched pages did not state what was asked** (SCIP cross-version stability, ctags edit behaviour, Doxygen unresolved links, Code Connect drift, Roam). Those cells say "unverified"; the claim was not filled from memory.
- **Vendor numbers not reproduced:** SCIP size and speed figures [2], Zep benchmarks [37], GumTree evaluation counts [28].
- **The one/two analysis uses inference** in 4.1 items 3 and 4. It is reasoning from Nix [11] and ticket 02, not a published result.

---

## Sources

1. https://github.com/scip-code/scip/blob/main/scip.proto
2. https://sourcegraph.com/blog/announcing-scip
3. https://kythe.io/docs/schema/
4. https://microsoft.github.io/language-server-protocol/specifications/lsif/0.6.0/specification/
5. https://sourcegraph.com/docs/code-search/code-navigation/precise-code-navigation
6. https://tree-sitter.github.io/tree-sitter/using-parsers/3-advanced-parsing.html
7. https://docs.ctags.io/en/latest/man/tags.5.html
8. https://glean.software/docs/introduction/
9. https://www.unison-lang.org/docs/the-big-idea/
10. https://nix.dev/manual/nix/stable/store/store-path
11. https://nix.dev/manual/nix/stable/store/derivation/
12. https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files
13. https://git-scm.com/docs/git-log
14. https://docs.ipfs.tech/concepts/content-addressing/
15. https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html
16. https://www.sphinx-doc.org/en/master/usage/configuration.html
17. https://doc.rust-lang.org/rustdoc/write-documentation/linking-to-items-by-name.html
18. https://www.doxygen.nl/manual/autolink.html
19. https://developers.figma.com/docs/code-connect/
20. https://www-cs-faculty.stanford.edu/~knuth/lp.html
21. https://github.com/microsoft/codetour
22. https://doc.rust-lang.org/rustdoc/write-documentation/documentation-tests.html
23. https://www.sphinx-doc.org/en/master/usage/builders/index.html#sphinx.builders.linkcheck.CheckExternalLinksBuilder
24. https://lychee.cli.rs/
25. https://insta.rs/docs/
26. https://docs.openrewrite.org/
27. https://github.com/GumTreeDiff/gumtree
28. https://www.labri.fr/perso/xblanc/data/papers/ASE14.pdf (paper details seen through search results only, not read in full)
29. https://difftastic.wilfred.me.uk/introduction.html
30. https://obsidian.md/help/links
31. https://zettelkasten.de/introduction/
32. https://www.w3.org/TR/skos-reference/
33. https://www.w3.org/TR/rdf11-concepts/
34. https://www.w3.org/TR/owl2-primer/
35. https://modelcontextprotocol.io/specification/2025-06-18/server/resources
36. https://arxiv.org/abs/2606.09090
37. https://arxiv.org/abs/2501.13956
38. https://github.com/getzep/graphiti (seen through search results only)
39. https://www.cognee.ai/persistent-context-for-coding-agents (seen through search results only; vendor, secondary)
40. https://aider.chat/docs/repomap.html
