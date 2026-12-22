# Notation options for a TaskSpec: what can be checked deterministically

Research note for ticket 15. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-21. Anything not verified is marked "unverified".
Method: official documentation pages fetched on 2026-12-21 for most notations; the rest
are marked "(not fetched)" in Sources and rest on general knowledge.
Several fetches returned only part of a page; those claims are marked "partial".

---

## TL;DR

1. **No notation does both jobs.** Schema and config languages check structure well and
   sentences badly. Behaviour and controlled-English notations check sentences and cannot
   express a closed, typed, subtyped record.
2. **Use two layers.** A structured file (YAML or JSON) checked against a closed schema, with
   three slots holding controlled English that a small clause parser and the register check.
3. **Top pick: typed models (Pydantic) as source of truth, JSON Schema exported from them**,
   plus the clause parser. Cheapest for Claude to write, cheapest for cheap models to read,
   and the same schema drives constrained decoding.
4. **Runner-up: CUE.** Best semantic fit for subtypes (unification narrows, closed
   definitions forbid), weakest on LLM familiarity.
5. **Formal methods (TLA+, Alloy, Z, SPARK, Eiffel) are the wrong tool** for the contract
   itself. Their one transferable idea is pre/postcondition shape, which the EARS-shaped test
   clause already carries.

---

## How to read the tables

- "Deterministic" means the same input gives the same verdict with no model in the loop.
- "LLM" splits into writability (Claude authors) and readability (cheap models read).
- Ratings are judgements from the cited material, not benchmarks. No head-to-head study of
  LLM authoring accuracy across these notations was found (unverified that none exists).
- The TaskSpec requirements used: 8-9 required fields, structured assets with before/after
  state, a boundary with separate write and read scope, two size ceilings, tests in fixed
  clause templates, closed schema, subtypes that add, narrow or forbid fields, a pinned
  append-only register version.

---

## 1. What the TaskSpec asks of a notation

| # | Requirement | Why |
|---|---|---|
| R1 | Closed record: unknown field fails | ticket 02 rule 1 |
| R2 | Typed fields, enums, ranges | size ceilings, `human_needs` kinds |
| R3 | Cross-field rules | assets must be a subset of the write scope; a ref not in both lists |
| R4 | Subtypes add, narrow, forbid | ticket 10 |
| R5 | Controlled-English slots | outcome, asset states, test clauses (ticket 07) |
| R6 | Register version pin | append-only register; spec records its version |
| R7 | Claude writes it, cheap models read it | primary author and primary readers |
| R8 | Deterministic validator, runnable in CI and editor | ticket 07 enforcement |

R3 and R5 decide the outcome. R1, R2 and R4 are met by several notations.

---

## 2. Schema languages

| Item | Facts that matter | Source |
|---|---|---|
| JSON Schema | `additionalProperties: false` only sees properties declared in its own subschema, so it blocks `allOf` extension. `unevaluatedProperties: false` (2019-09 and later) sees properties from subschemas, so a base plus a subtype closes correctly. `if`/`then` makes a field legal only for one `type` value. | [1] |
| CUE | `|` builds disjunctions; an enum is `1 | 2 | 3` with no separate construct. `&` unifies and is order-independent. Structs are open by default; a definition (`#Name`) recursively closes them, so a misspelled field is an error. A subtype must be an instance of its parent: it may tighten a constraint or make an optional field required, never loosen it. Regex via `=~` (RE2). | [2][3] |
| Pkl | Typed objects behave as closed: a misspelled property is an error and an amend cannot add one. Single inheritance, `abstract` and `open` classes. Constraints in types (`Int(isBetween(0, 1023))`). String-literal types narrow a subclass (`fixed species: "x"`). Documentation page partial (first 100k of 194k characters read). | [4] |
| Dhall | Total language: type-checking and evaluation always terminate, so every expression has a canonical normal form. Unions via `merge`. Imports can be frozen to a SHA-256 hash of the normal form. | [5] |
| TypeSpec | Models, unions, enums, discriminators; JSON Schema emitter; constraint decorators (`@minLength`, `@pattern`, `@minValue`). Semantics of `extends`, `is` and spread were not read: the fetched page was navigation only (unverified). | [6] |
| Protobuf with Buf | `buf lint` enforces style sets (MINIMAL to STANDARD, plus COMMENTS); Protovalidate rules are part of STANDARD; breaking-change checks exist at registry push. Protobuf has no inheritance (general knowledge, unverified in this pass). | [7] |

---

## 3. Config languages with validation

| Item | Facts that matter | Source |
|---|---|---|
| Starlark | Python-like, no recursion, no `while`, no `class`, global values immutable after their module finishes, deterministic dictionary order. It has no schema or type declarations of its own (unverified; spec page not read). | [8] |
| Jsonnet | Objects extend objects with `+`; `super` and late-bound `self`. Validation is by `assert` (including object-level) and runtime predicates. No static type system or schema described. | [9] |
| KCL | `schema` with typed attributes; single inheritance, an optional base attribute may become required in a subschema; `check` blocks (range, length, regex, uniqueness, membership); literal union types (`"TCP" | "UDP"`); setting an undefined attribute is a compile error. | [10] |

---

## 4. Structured-output and prompt-schema tools

These do not define a contract; they constrain or validate model output against one.

| Item | Facts that matter | Source |
|---|---|---|
| Pydantic v2 | `ConfigDict(extra='forbid')` rejects extra data in validation; `model_json_schema()` exports JSON Schema with `$defs`. Literal, Enum and discriminated-union pages were not read (general knowledge: supported, unverified here). | [11] |
| Instructor | Takes a Pydantic model as `response_model`; on a validation failure it can send the error back to the model and retry; 15+ providers. | [12] |
| Outlines | Constrains generation by regex, JSON Schema or Pydantic model, `Literal` choices, or context-free grammar. The page states the guarantee is structure, not accuracy. | [13] |
| XGrammar | Context-free grammars including JSON and regex; default structured-generation backend in several inference engines; "near-zero overhead" is the project's own claim with no benchmark on the page. | [14] |
| BAML | A TypeScript-like language for agents with a built-in test and eval framework; callable from Python, TypeScript, Go and others. Schema-aligned parsing, enums and asserts were not confirmed from the fetched page. | [15] |

Constrained decoding was already scored in research 20 as guaranteeing form and not meaning.
That holds here: an enum mask lets a cheap model emit a valid but wrong state word.

---

## 5. Behaviour notations

| Item | Facts that matter | Source |
|---|---|---|
| Gherkin / Cucumber | Fixed keywords (`Feature`, `Rule`, `Example`, `Given`, `When`, `Then`, `And`, `But`, `Background`, `Scenario Outline`, `Examples`). Step text binds to a code step definition; keywords are ignored when matching, so one wording cannot sit under two keywords. Scenario Outline gives data tables. Every non-blank line outside descriptions must start with a keyword. Step text is free: nothing checks its vocabulary. | [16] |
| EARS | Six templates: ubiquitous, While (state), When (event), Where (optional feature), If-Then (unwanted behaviour), and complex combinations. Fixed clause order. | [17] |
| Concordion | Specs are HTML or Markdown with `concordion:` commands (`assert-equals`, `set`, `execute`, `example`, `verify-rows`) that bind prose to fixture code, so the prose itself is the test. Expression language is deliberately restricted. | [18] |

---

## 6. Formal and algorithmic notations

| Item | Facts that matter | Source |
|---|---|---|
| TLA+ | Models programs and systems, especially concurrent and distributed ones; checked with the TLC model checker and TLAPS prover. For finding design errors in system behaviour over time. | [19] |
| Alloy | Relational logic; the Analyzer finds structures that satisfy constraints or counterexamples to a property; "rich subtype facilities". Bounded search is general knowledge (the fetched page did not state it). | [20] |
| Z | State-and-schema notation with set theory (ISO/IEC 13568). Not fetched; general knowledge only (unverified). | [21] |
| Design by Contract: Eiffel | `require` (precondition), `ensure` (postcondition), `invariant`; a violated precondition raises in the caller and the body does not run. Inheritance rules for contracts were in the unread part of the page (general knowledge: a subclass may weaken preconditions and strengthen postconditions; unverified here). | [22] |
| Ada SPARK | A restricted Ada subset for formal verification; `Pre` and `Post` aspects; GNATprove reports each check as proved or unproved. Features that block proof (aliasing, side-effecting functions) are errors. | [23] |
| Pseudo-code conventions (CLRS) | A human-facing convention for algorithms, no checker. Not fetched (unverified). | [24] |

---

## 7. Comparison table

Ratings: **Y** meets, **P** partly, **N** does not. "Slots" is R5, "Pin" is R6.

| Notation | Deterministic check | Human read | LLM write | LLM read (cheap) | Maturity | Subtypes (add / narrow / forbid) | Vocabulary slots | Register pin |
|---|---|---|---|---|---|---|---|---|
| JSON Schema | Y | P (verbose) | Y | Y | High | `allOf` adds; `const`/`enum` narrows; `false` subschema forbids; closing needs `unevaluatedProperties` | P: enum and `pattern` per slot; no clause grammar | P: versioned `$id` and generated enum file |
| CUE | Y | P | P | P | Medium | Y: unification narrows, definitions close, optional to required | P: disjunction enums, `=~` regex; no grammar | P: package version; module pin |
| Pkl | Y | Y | P | P | Medium | P: single inheritance, narrow by literal type; cannot remove a field | P: literal unions, constraints | P: module import pin |
| Dhall | Y (total) | P | N (rare in training data, unverified) | N | Medium | P: unions and records; no inheritance | P: union enums | **Y**: import hash of the normal form |
| TypeSpec | Y (via emitter) | Y | P | P | Medium | P (unverified): `extends`, `is`, spread | P: enums, `@pattern` | P: emitted schema version |
| Protobuf + Buf | Y | P | P | P | High | N: no inheritance; `oneof` composition | P: enums | P: Buf module version |
| Starlark | Y (deterministic) | Y | Y | Y | High | P: code, not schema | N | N |
| Jsonnet | Y (asserts) | P | P | P | Medium | P: object `+` extends; no forbid | P: asserts | N |
| KCL | Y | Y | P | P | Low to medium (unverified) | Y: single inheritance, optional to required, `check` | P: literal unions, regex checks | P: package version |
| BAML | Y (structure) | Y | P | P | Medium | P (unverified) | P: enums | N |
| Outlines / XGrammar | Y (form only) | n/a | n/a | n/a | Medium to high | N | P: mask from enum or grammar; decode-time only | N |
| Pydantic / Instructor | Y | Y | **Y** | **Y** | High | **Y**: subclass adds, `Literal` narrows, discriminated union; forbid by `extra='forbid'` per class | P: `Literal`, regex, validators; no clause grammar | P: version field plus loaded register |
| Gherkin / Cucumber | P (parse yes; step meaning is in code) | **Y** | Y | Y | High | N | N: step text is free | N |
| EARS | N alone (convention) | **Y** | **Y** | **Y** | High as a convention | N | P: fixed clause order, no word list | N |
| Concordion | P (prose bound to fixtures) | Y | P | P | Low to medium | N | N | N |
| TLA+ | Y (model checking) | N | P | N | High in its niche | N | N | N |
| Alloy | Y (bounded) | P | P | N | Medium | Y within the model | N | N |
| Z | Y (type check, unverified) | N | P | N | Low | P | N | N |
| Eiffel DbC / SPARK | Y (runtime or proof) | P | P | P | High in niche | Y: contract inheritance rules | N | N |
| CLRS pseudo-code | N | Y | Y | Y | n/a | N | N | N |

---

## 8. Findings by requirement

### R1, R2, R4: closed typed records with subtypes

1. Every schema and config language meets R1 and R2. The difference is how they close and
   extend.
2. JSON Schema's closing is fragile: plain `additionalProperties: false` breaks `allOf`
   extension, and only `unevaluatedProperties` works across subschemas [1].
3. CUE gets closing and narrowing from one mechanism. Unification means a subtype can only
   tighten, and a definition closes recursively [2][3]. This matches "add, narrow, forbid"
   with the least glue.
4. Pkl and KCL give single inheritance. Narrowing works by literal types or optional to
   required [4][10]. Removing a base field is not shown in either source, so "forbid" needs
   an extra rule (unverified).
5. Pydantic expresses the same by class: subclass to add, `Literal` to narrow, `extra='forbid'`
   per class [11]. It leaves the closing choice to code and is not as automatic as CUE.

### R3: cross-field rules

1. "Assets must be a subset of the write scope" is a cross-field rule. Pure JSON Schema
   cannot state it. Pydantic validators, CUE comprehensions, KCL `check` and Jsonnet
   `assert` can [9][10][11].
2. Any pick needs code or an expression language for R3. None of the formal notations is
   needed for it.

### R5: the controlled-English slots

1. No schema language has a clause-grammar type. The best any gives is `pattern`, enum, or a
   literal union per slot [1][10].
2. The three slots differ. The outcome is "one free sentence, approved words only" (ticket
   07). It cannot be an enum. Approved-word checking is a lookup against a register that
   grows, so the schema should not embed it.
3. Asset states and test scenarios are fixed templates, so a regex or small grammar can
   parse them. EARS supplies the shape [17]. Gherkin supplies a stricter keyword shape but
   leaves step text unchecked [16].
4. Concordion shows the other direction: prose is the test, bound by commands [18]. It ties
   the spec to a Java or similar fixture, which conflicts with "the runner is pointed at,
   not inlined" (ticket 02).
5. Constrained decoding can push a cheap model to emit a valid template or enum member
   [13][14]. It cannot make the word choice correct [13].

### R6: register version pin

1. In every notation the pin is a `register` field naming a version; the validator loads that
   version. The notation matters only for how enum lists are tied to the version.
2. Dhall is the only one with a native content pin: frozen imports are hashed on the
   normal form and fail on change [5]. That fits an append-only register, but Dhall fails on
   LLM familiarity (unverified, no source).
3. Elsewhere the register generates a per-version artefact (an enum file, a schema `$id`),
   and the spec's field selects it. This is cheap in any notation.

### R7: authors and readers

1. YAML and JSON, and the typed-model libraries that wrap them, are the notations Claude and
   cheap models see most. This is judgement; no head-to-head study was found.
2. The cheap models read a spec as input text. A flat YAML file with short typed keys is
   shorter to read than CUE definitions or a formal model.
3. Instructor's validate-and-retry loop shows the repair pattern: feed the error back [12].
   It matches research 20's recommendation of validator-in-the-loop with rule-named findings.

### Formal notations

1. TLA+ and Alloy model system behaviour and search for counterexamples [19][20]. A TaskSpec
   states one outcome and a few tests; there is no state space to explore.
2. Contracts (Eiffel `require`/`ensure`, SPARK `Pre`/`Post`) are the same idea as a TaskSpec
   test clause: precondition, trigger, observable postcondition [22][23]. Borrow the shape,
   not the language.
3. SPARK shows a useful discipline: features that defeat verification are errors, not
   warnings [23]. That parallels "unknown word fails".

---

## 9. Can one notation serve both?

**No. Use a two-layer design.**

| Layer | Holds | Checked by |
|---|---|---|
| 1. Structure | the 8-9 fields, assets, boundary, size, register pin, subtype tag | closed schema (typed models, exported as JSON Schema), plus cross-field validators |
| 2. Controlled English | outcome sentence, asset before/after state, test clauses | clause parser (EARS-shaped regex or small grammar) plus register lookup |

Why one layer fails:

1. A schema language can type a slot as `string` with a `pattern`. It cannot tell that
   "works properly" uses an unapproved word and name the replacement. That needs the register,
   which grows by human approval and is append-only (ticket 07).
2. A behaviour notation can parse sentences. It has no closed record, no subtype mechanism
   and no ceilings.
3. Putting the register into the schema as enums would force a schema release on every approved
   word, and still not cover the free outcome sentence.

Rules that keep two layers from drifting:

1. Layer 2 lives inside layer 1 as string-typed fields, never as a second file.
2. The schema marks which fields are controlled slots (a typed alias such as `Clause`), so
   the validator finds them without a naming convention.
3. One validator calls both layers and returns one list of findings, each naming its rule.
4. The editor check calls that validator and nothing else (ticket 07).

---

## 10. Ranked recommendation

### 1. Typed models (Pydantic) as source of truth, JSON Schema exported, plus clause parser

- Closed by `extra='forbid'` per class; subtypes are subclasses with `Literal` tags [11].
- Exported JSON Schema serves editors, other languages and constrained decoding for cheap
  models [11][13][14].
- Validate-and-retry loops are a stock pattern [12].

**Cost:**
1. Subtype "forbid" and "narrow" rely on discipline in class design, not on a language
   guarantee as in CUE.
2. A Python dependency in the validator. Acceptable only if the validator is Python;
   settled by the validator-build ticket.
3. Pydantic's Literal, Enum and discriminated-union behaviour was not read in this pass
   (unverified); check before committing.
4. You write and maintain the clause parser and register loader. This is needed under any
   pick.

### 2. CUE, with YAML or JSON as the spec file

- Unification is the best fit for add, narrow, forbid, and one engine closes, types, and
  constrains [2][3].
- The spec file stays plain YAML or JSON; CUE only validates it.

**Cost:**
1. Weakest LLM familiarity of the top three (judgement). Claude authors the data file, not
   CUE, which limits exposure; the schema authors are the maintainers.
2. A second toolchain and its error messages to learn.
3. No clause grammar and no register lookup: a custom pass is still needed.
4. Export to JSON Schema for decoding was not verified here.

### 3. A typed config language: Pkl or KCL

- Typed closed objects, single inheritance, literal unions, constraints, check blocks
  [4][10].
- The spec is itself a program, so cross-field rules sit beside the data.

**Cost:**
1. The spec file becomes code. Cheap models read a program, not a flat record.
2. Evidence of adoption and tooling maturity for KCL is thin in this pass (unverified).
3. Forbidding an inherited field is not shown in either source.
4. Same clause-grammar and register gap as the others.

### Not recommended

| Notation | Why not |
|---|---|
| Dhall | Native hash pin is attractive [5]; LLM writability and readability are poor |
| Gherkin as the whole spec | No closed record, no ceilings; step text is unchecked [16] |
| EARS as the whole spec | A sentence convention with no checker [17]; use it inside layer 2 |
| TLA+, Alloy, Z | Wrong problem size [19][20] |
| Protobuf | No inheritance (unverified); weak for prose slots |
| BAML | Solves prompt-to-structure, not the contract; evidence not confirmed [15] |
| Concordion | Binds prose to code fixtures; conflicts with "runner pointed at" [18] |

---

## Gaps and cautions

- **No LLM authoring benchmark** across these notations was found. Ratings in the table are
  judgements.
- **Z and CLRS were not fetched**, and several general-knowledge claims rest on memory. Each is
  marked.
- **Partial pages:** Pkl and TypeSpec docs were only partly read; Eiffel's inheritance rules
  were in the unread part.
- **Constrained decoding does not check meaning** [13]. The register check stays necessary.
- **A decision to make later:** whether the clause parser is regex, a small grammar, or a
  parser-generator grammar. That is a validator-build question, not a notation question.

---

## Sources

Fetched 2026-12-21 unless marked.

1. https://json-schema.org/understanding-json-schema/reference/object
2. https://cuelang.org/docs/concept/the-logic-of-cue/
3. https://cuelang.org/docs/reference/spec/
4. https://pkl-lang.org/main/current/language-reference/index.html (partial)
5. https://docs.dhall-lang.org/discussions/Safety-guarantees.html
6. https://typespec.io/docs/language-basics/models/ (navigation only; not read in detail)
7. https://buf.build/docs/lint/
8. https://bazel.build/rules/language
9. https://jsonnet.org/learning/tutorial.html
10. https://www.kcl-lang.io/docs/reference/lang/tour
11. https://pydantic.dev/docs/validation/latest/concepts/models/ (partial coverage of the topic)
12. https://python.useinstructor.com/
13. https://github.com/dottxt-ai/outlines
14. https://github.com/mlc-ai/xgrammar
15. https://github.com/BoundaryML/baml
16. https://cucumber.io/docs/gherkin/reference/
17. https://alistairmavin.com/ears/
18. https://concordion.org/instrumenting/java/html/
19. https://lamport.azurewebsites.net/tla/tla.html
20. https://alloytools.org/about.html
21. ISO/IEC 13568:2002, Z formal specification notation (not fetched)
22. https://www.eiffel.org/doc/solutions/Design_by_Contract_and_Assertions (partial)
23. https://docs.adacore.com/spark2014-docs/html/ug/en/source/language_restrictions.html
24. Cormen, Leiserson, Rivest, Stein, Introduction to Algorithms, pseudo-code conventions chapter (not fetched)
