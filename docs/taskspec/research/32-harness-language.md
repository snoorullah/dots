# Language for the validator and the factory harness: Go, Python, Rust, TypeScript, CUE

Research note for ticket 32. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-22. Anything not verified is marked "unverified".
Method: official docs, package pages and benchmark pages fetched on 2026-12-22. Local facts
come from the repo ("local code"). Several fetches returned only part of a page or did not
cover the point asked; those claims are marked "unverified" or "partial". No model was run
and nothing was installed.

---

## TL;DR

1. **Incumbent inertia wins for the harness.** `model-bench` and `dots-task` are pure-stdlib
   Python, about 28k lines between them, packaged through nix with no pip deps (local code).
   The experiment harness (ticket 22) extends `model-bench`, so it is Python or a rewrite.
2. **The validator can stay in Python too**, with typed models exporting JSON Schema. Go is a
   real contender only for a standalone validator, and only if CUE is chosen as the schema.
3. **Go beats Python on distribution**, not on anything the harness is short of. A single
   static-ish binary matters little when every consumer already has Python through nix.
4. **CUE does not change the ranking of the harness language.** It is usable from any
   language through its CLI. Embedding it in Go is the only case where it favours Go.
5. **No measurement exists for the two local models on Go, Rust or TypeScript** (section 9).
   LLM-writability is therefore a tie-breaker, not evidence.

---

## 1. What the harness has to do

| # | Job | Source ticket |
|---|---|---|
| J1 | Parse YAML into a closed typed record, reject unknown fields | 06, 13 |
| J2 | Subtypes that add and narrow only | 06, 10 |
| J3 | Clause grammar over controlled-English slots | 07, 20 |
| J4 | Look terms up in an append-only register | 13 |
| J5 | Export a JSON Schema for constrained decoding | 15 |
| J6 | Call model APIs, stream | 22 |
| J7 | Run sandboxed executors and gates, control subprocesses | 22 |
| J8 | Hash and pin references, read and write a run ledger | 27 |
| J9 | Paired statistics (McNemar, bootstrap, Holm) | 22 |
| J10 | Install through nix beside existing tools | 32 |

---

## 2. What already exists here (local code)

| Item | Language | Size | Packaging |
|---|---|---|---|
| `model-bench` (`nix/pkgs/model-bench`) | Python, stdlib only | ~16k lines, ~27 modules (agent, delegate, gate, ledger, sandbox, scope, runner, remote, usage ...) | nix `writeShellApplication` + `python3`, no pip |
| `dots-overview`, `dots-task` (`nix/pkgs/dots-overview`) | Python, stdlib only | ~12.5k lines | same; shells out to taskwarrior `task` |
| Hooks | shell and Python scripts | small | chezmoi |
| Bench tasks (`nix/pkgs/model-bench/tasks`) | 20 tasks: 5 `js-`, 9 `py-`, 5 `sh-`, 1 `json-`, 1 `nix-` | | no Go, Rust or TypeScript task |

Go or Rust in the repo, grep of `go.mod`, `Cargo.toml`, `buildGoModule`, `buildRustPackage`,
`*.go`, `*.rs`:

- **Go: none.** No `go.mod`, no `buildGoModule`, no `.go` file.
- **Rust: one package.** `nix/pkgs/otter-launcher.nix` uses `rustPlatform.buildRustPackage`
  to build a third-party launcher from a pinned git revision. No first-party Rust source.
- `Cargo.toml` appears nowhere in the repo tree.

So a Go validator would be the first first-party Go in the repo, and would add a
`buildGoModule` and a `vendorHash` to maintain [9].

---

## 3. Schema and validation story (what plays Pydantic's part)

| Language | Closed typed record | Subtype add-and-narrow | JSON Schema export | Cross-field rules |
|---|---|---|---|---|
| Python | Pydantic models; `extra` config forbids unknown keys (not confirmed on the fetched page [1]) | class inheritance plus validators; narrowing is by convention, nothing proves it | built in, `model_json_schema` [1] | validators in code |
| Go | struct plus decoder option (below) | embedding; no narrowing check | third-party reflection; `invopop/jsonschema` emits `additionalProperties: false` by default [2] | hand-written functions |
| Rust | serde with `deny_unknown_fields` [3] | enums and traits; narrowing is by shape | `schemars` (not fetched, unverified) | hand-written functions |
| TypeScript | Zod; `strictObject` always sets `additionalProperties: false` [4] | `.extend` and `.pick` | `z.toJSONSchema`, Draft 2020-12 default [4] | `.refine` |
| CUE | closed definitions (`#`); unification narrows [5] | native: a subtype is a unification, and the spec states a new version may not forbid what the old allowed [5] | `Generate` exists, marked experimental [6] | native constraints |

Notes:

1. Only CUE makes "subtypes add and narrow only" a property of the language instead of a
   convention. The other four need a hand-written subtype check (ticket 10 territory) in the
   validator.
2. Closedness claims for CUE `#` definitions rest on the lattice description [5]; the page
   did not state the unknown-field rule directly (partial).
3. None of the four host languages checks that a subtype record is valid under its base. A
   test that loads each subtype's schema and checks the base accepts a sample is needed in
   all four.

---

## 4. JSON Schema generation for constrained decoding

| Language | Route | Cost |
|---|---|---|
| Python | Pydantic `model_json_schema` [1] | zero extra tooling |
| Go | reflect over structs [2] | one dependency; comment descriptions need a `CommentMap` [2] |
| Rust | `schemars` (unverified) | one crate |
| TypeScript | `z.toJSONSchema` [4] | zero extra tooling |
| CUE | `jsonschema.Generate` in Go; the page marks it experimental [6] | experimental, so not the foundation of decoding |

Decoding engines consume JSON Schema [research 15, 13, 14 there]. The schema is a one-way
export in every route: the register and clause checks stay in the validator.

---

## 5. YAML handling

Needs: closed-record parsing, unknown-field rejection, defined behaviour on anchors and
duplicate keys.

| Language | Library | Unknown fields | Anchors | Duplicate keys |
|---|---|---|---|---|
| Python | PyYAML or ruamel (docs page not fetched, unverified) | by the model layer | supported | unverified for each; PyYAML silently keeps the last key (unverified) |
| Go | `yaml.v3` [7] | `Decoder.KnownFields` rejects unknown keys [7] | anchors, tags, merge keys supported [7] | not stated on the page [7] (unverified) |
| Go alt. | `goccy/go-yaml` [8] | options not confirmed | not confirmed | not confirmed; project claims 60 more YAML test-suite cases than `yaml.v3` [8] (its own claim) |
| Rust | `serde_yaml` is archived and "no longer maintained" [10] | `deny_unknown_fields` [3] | | |
| TypeScript | `yaml` or `js-yaml` (not fetched, unverified) | by Zod | | |

Findings:

1. **Go has the strictest decoder switch that was confirmed** (`KnownFields` [7]).
2. **Rust's default YAML crate is dead** [10]. Maintained forks exist (unverified). That is a
   supply-chain mark against Rust for a YAML-on-disk design.
3. **Duplicate keys and anchors are not confirmed safe in any language.** The cheap
   language-neutral fix is a pre-pass that bans anchors, aliases, merge keys and duplicate
   keys for TaskSpec files (the spec is a flat closed record, it has no use for them). That
   pass is about 50 lines in any language and removes the difference between the four.
4. **CUE reads YAML natively** (`cue import` accepts `yaml` and `jsonschema` modes [11]);
   the Go API has `encoding/yaml` [12].

---

## 6. Parser-generator options for the clause grammar

The grammar is small: fixed clause templates with controlled-English slots, no left
recursion needed (research 20).

| Language | Option | Notes |
|---|---|---|
| Python | Lark: EBNF, Earley or LALR(1) [13]; regex for the simplest templates | best error reporting for authors is unverified |
| Go | `participle` v2: grammar in struct tags, the structs are the AST; no left recursion; lexer codegen experimental [14] | ~3.9k stars, MIT [14] |
| Rust | `pest`: PEG in `.pest` files, auto error reports [15] | fast, more ceremony |
| TypeScript | Chevrotain: LL(k), grammar as JS, no codegen step [16] | |
| CUE | none; CUE does not parse prose | the clause check is custom in any case |

All four are adequate. Lark (Earley) tolerates ambiguity, which helps while the register
still changes; `participle` and `pest` are PEG-like and need an unambiguous grammar
(unverified for the exact classes). The choice of parser is a late detail (research 15).

---

## 7. LLM clients, sandboxing, distribution

| Axis | Python | Go | Rust | TypeScript |
|---|---|---|---|---|
| Official Anthropic SDK | yes [17] | yes, context cancellation [17] | **beta** [17] | yes [17] |
| Streaming | built in for all official SDKs [17] | same | same, beta | same |
| Local OpenAI-compatible endpoints (Ollama) | `openai` SDK or plain `urllib` (what `model-bench` does, local code) | stdlib `net/http` | `reqwest` (unverified) | `fetch` |
| Subprocess and sandbox control | `subprocess`; sandbox is an external tool, not a language feature | `os/exec`, process groups and context kill are first-class (unverified detail) | `std::process` (unverified detail) | `child_process` |
| Distribution | nix wraps `python3` today (local code); no build step | one binary; `buildGoModule` needs `vendorHash` [9] | one binary; `buildRustPackage` exists locally for one package | Node runtime plus dependency tree; heaviest |
| Concurrency for N parallel runs | threads or `asyncio`; GIL not an issue for IO-bound calls | goroutines | tokio | event loop |

Notes:

1. Sandboxing in `model-bench` is done by `bwrap`-style tooling (local code `sandbox`
   module), not by the language. No language changes that.
2. Single-binary distribution is real for Go and Rust and is the only axis where Python
   loses outright. Here it does not bind, because nix already ships the Python tools.
3. Rust's SDK is beta [17]. That alone rules it out for the harness core.

---

## 8. CUE in detail

| Question | Finding |
|---|---|
| Language of CUE | Go. `cuelang.org/go/cue` holds the value type with `Unify`, `Validate`, `LookupPath` [12] |
| Embeddable | yes: `cuecontext` compiles strings, `encoding/yaml` extracts YAML, `load` loads packages [12] |
| Go types to CUE | `cue get go` generates CUE definitions from Go types [12] |
| YAML in | `cue import` yaml mode; JSON Schema read as `jsonschema` mode [11] |
| JSON Schema in | `jsonschema.Extract`, Draft 4 to 2020-12, OpenAPI 3.0 [6] |
| JSON Schema out | `jsonschema.Generate`, marked experimental, Draft 2020-12 default [6] |
| Subtypes | unification narrows, "a new version may not forbid what was allowed in the older version" [5] |
| Clause grammar, register | not provided |
| Use from Python or other | through the `cue` CLI (`cue vet`, `cue export`) as a nix-packaged subprocess; a Python binding was not found in this pass (unverified) |

Does CUE change the ranking?

1. **It does not move the harness off Python.** The harness jobs J6 to J9 are plain
   programming; CUE contributes nothing to them.
2. **It makes Go the best home for a standalone validator** if CUE is the schema, because
   embedding avoids a subprocess and the `Generate` export lives there.
3. **It is not required to run in Go.** `cue vet schema.cue spec.yaml` from a Python
   validator costs one subprocess and one nix dependency, and keeps subtype narrowing as a
   language property.
4. **Risks:** CUE is the weakest language here for small local models (research 15), and
   `Generate` is experimental [6]. A schema authored in CUE must be re-exported to JSON Schema
   for decoding; if that export is lossy, the decoder sees a looser schema than the validator
   (unverified how lossy).

---

## 9. How well an LLM writes and maintains each language

Primary evidence only. Dates are page dates or run dates stated on the page.

| Source | What it measures | What it says about our four |
|---|---|---|
| Aider polyglot leaderboard [18], page updated 2025-11-20 | 225 Exercism exercises across C++, Go, Java, JavaScript, Python, Rust | Reports one score per model across languages, **no per-language split on the fetched page**. TypeScript is not in the set. Qwen results: Qwen3 32B 40.0% (2025-05-08); Qwen2.5-Coder-32B 16.4% (whole) and 8.0% (diff) (Dec 2024) [18] |
| SWE-bench Multilingual [19] | 300 real issues, 42 repos, 9 languages; one agent and model (SWE-agent, Claude 3.7 Sonnet, $2.50 cap) | Resolved: Go 30.95%, JS/TS 34.88%, Rust 58.14% (the page lists no Python row). The author says task difficulty, by patch size, does not explain the gaps [19]. A **different model** from ours, so it is a statement about that model |
| MultiPL-E [20] | HumanEval and MBPP translated to 18 other languages | Covers Rust and TypeScript; Go not confirmed on the fetched page. No Qwen3 numbers fetched |
| Qwen3-Coder-30B-A3B model card [21] | | **Reports no benchmark numbers**, by language or overall; points to a blog |
| Local model-bench tasks | 20 tasks | Python, JS, shell, JSON, nix only. **No Go, Rust or TypeScript task** (local code) |

What can be said:

1. **No published measurement exists for `qwen3.6:27b-coding` or `qwen3-coder:30b` on Go,
   Rust or TypeScript** that this pass found. Not claimed either way.
2. **The local bench has only Python-side evidence**, and the local bench record (14/14 for
   `qwen3.6:27b-coding`, from the user's model-routing note, not re-verified here) is on
   those tasks.
3. The Aider and SWE-bench pages [18][19] show language differences within one model. They do
   not rank our four languages for our models.
4. A fair local test would be: add one Go, one Rust and one TypeScript task to
   `nix/pkgs/model-bench/tasks` and run both models. Cost: a few small tasks and local GPU
   time, no paid spend. Not done here.

Maintainability, judgement only (unverified, no study cited): Python and TypeScript have the
most training text; Go's small surface and uniform style make diffs easy to review; Rust's
borrow checker costs small models retries. Treat as a prior, not a finding.

---

## 10. Ranking per axis

Scale: strong, ok, weak. Judgements from sections 3 to 9.

| Axis | Python | Go | Rust | TypeScript | Go + CUE |
|---|---|---|---|---|---|
| Schema and validation | strong | ok | ok | strong | strong (subtypes native) |
| JSON Schema export | strong | ok | ok | strong | ok (`Generate` experimental) |
| YAML strictness | ok (pre-pass) | strong | weak (dead crate) | ok | strong |
| Clause parser | strong | ok | ok | ok | n/a |
| LLM client | strong | strong | weak (beta) | strong | strong |
| Subprocess control | ok | strong | ok | ok | strong |
| Single binary, nix | ok | strong | strong | weak | strong |
| Fits existing code | **strong** | weak (first-party Go) | weak | weak | weak |
| LLM writes it | strong (measured locally) | unmeasured | unmeasured | unmeasured | unmeasured |

---

## 11. Options and what each costs

| Option | Shape | Added cost |
|---|---|---|
| A. All Python | validator and harness in Python; Pydantic models export JSON Schema | none beyond writing it |
| B. Go validator, Python harness | Go binary with embedded CUE; harness stays | a second language, a `vendorHash`, two test suites; the Python harness calls the binary and parses its typed report |
| C. All Go | rewrite `model-bench` and extend | ~16k lines rewritten; `dots-task` stays Python or is rewritten too |
| D. Python validator, CUE for subtypes | Python calls `cue vet` | one nix dependency, one subprocess; schema lives in CUE, Pydantic only in the harness |
| E. Rust, TypeScript | | no gain over A on any job; Rust SDK is beta [17], TypeScript adds a Node runtime |

The ticket 13 validator also needs to read `model-bench` run records and stop reasons as
typed values and to dry-run a test through the same sandbox (tickets 13, 14). Those live in
Python modules. Option B means the Go binary either re-implements that reading or accepts the
records as JSON from a Python helper. That is the hidden cost of any split.

---

## 12. Verdict

**Recommended stack: Option A, Python end to end, inertia included.** The user's lean to Go
is reasonable for a standalone tool, but nothing the harness does is blocked in Python, and
the incumbent code carries the parts that matter (ledger, sandbox, gates, usage).

1. **Validator:** Python, typed models, a closed record, exported JSON Schema for decoding,
   plus a pre-pass banning YAML anchors, aliases, merge keys and duplicate keys.
2. **Harness (ticket 22):** Python, as new modules in `model-bench`.
3. **Subtype narrowing:** a plain Python check that each subtype's sample validates under its
   base, until CUE is justified.

Ranked alternatives:

| Rank | Option | Why it ranks here |
|---|---|---|
| 2 | D: Python plus `cue vet` for the schema | gets language-level narrowing without a second language |
| 3 | B: Go validator with embedded CUE | best distribution and strictness; pays the split cost |
| 4 | C: all Go | a 16k-line rewrite for no capability gain |
| 5 | TypeScript, Rust | no axis where they win here |

What would flip it:

1. **Ticket 10's subtype rules prove hard to check by hand** in Python: move to D, then B.
2. **The validator must ship to a machine without Python or nix:** move to B.
3. **A local Go test set shows both local models write Go as well as Python** (section 9,
   point 4) and the user wants one language for new tools: C becomes a choice, not a cost.
4. **`jsonschema.Generate` leaves experimental** and CUE is chosen as the single schema
   source: B improves.

---

## 13. What it costs to switch

Lines are from local code; rewrite effort is in modules, not money or hours.

| Tool | Rewrite in Go | Split (Go validator beside it) | Keep Python |
|---|---|---|---|
| `model-bench`, ~16k lines, ~27 modules | rewrite all; sandbox, ledger, remote, usage, scope each need parity tests; the bench's own run records must stay readable | untouched; adds a JSON handoff of run records and stop reasons to the validator | none; extend with the ticket 22 modules |
| `dots-overview`, `dots-task`, ~12.5k lines | rewrite; shells out to the `task` CLI, so Go gains nothing | untouched; no TaskSpec role | none |
| New validator | n/a | new Go module, `vendorHash`, second test runner | new Python module |
| Nix | `buildGoModule` plus pinned hash [9] | both packages, two toolchains | no change |

The split is cheap only if the validator is pure (spec in, typed report out). Dry-running
tests and reading Run stop reasons make it impure (tickets 13, 14).

---

## 14. Consequences for tickets 13, 22 and 06's schema tool

| Ticket | Consequence |
|---|---|
| 13 validator | Python module beside `model-bench`. Output is a typed report (failure modes as enum values). Reads run stop reasons straight from the ledger. Pre-pass for anchors and duplicate keys. Acceptance (flags 7 failed specs, passes the rewrites) is a Python test over fixtures |
| 22 experiment harness | New Python modules in `model-bench`; paired statistics in stdlib (McNemar exact test and bootstrap are small; Holm is a few lines). No language question remains |
| 06 schema tool | Typed models are the source; JSON Schema is exported for constrained decoding. A subtype check (add and narrow only) is a test. CUE stays an option (D) and is re-opened by flip 1 or 4 above |

---

## Gaps and cautions

- **No per-language benchmark for the two local models.** Stated in section 9, not guessed.
- **Pydantic's `extra` setting and `ruamel`/PyYAML duplicate-key behaviour were not
  confirmed** from fetched pages; the docs fetch for each did not cover them.
- **Duplicate-key and anchor safety of `yaml.v3` is not confirmed** [7].
- **`schemars`, `yaml`/`js-yaml`, `reqwest` and `cue` Python bindings were not fetched.**
- **The nix page says nothing on static linking for `buildGoModule`** [9]; binary
  self-containment for Go under nix is therefore unverified.
- **Aider and SWE-bench pages give no per-language results for Qwen models** [18][19].
- **Sandbox claims** (`bwrap`-style module) come from the module name, not a re-read.

---

## Sources

Fetched 2026-12-22 unless marked.

1. https://pydantic.dev/docs/validation/latest/concepts/json_schema/ (partial: no `extra` mention)
2. https://pkg.go.dev/github.com/invopop/jsonschema
3. https://serde.rs/container-attrs.html
4. https://zod.dev/json-schema
5. https://cuelang.org/docs/concept/the-logic-of-cue/ (partial: `#` closedness not stated)
6. https://pkg.go.dev/cuelang.org/go/encoding/jsonschema
7. https://pkg.go.dev/gopkg.in/yaml.v3 (partial: duplicate keys not stated)
8. https://github.com/goccy/go-yaml (partial; the project's own claims)
9. https://nixos.org/manual/nixpkgs/stable/#sec-language-go (partial: first 100k characters of a 675k page)
10. https://github.com/dtolnay/serde-yaml
11. https://cuelang.org/docs/reference/command/cue-help-import/
12. https://cuelang.org/docs/concept/how-cue-works-with-go/
13. https://github.com/lark-parser/lark
14. https://github.com/alecthomas/participle
15. https://pest.rs/
16. https://github.com/Chevrotain/chevrotain
17. https://platform.claude.com/docs/en/api/client-sdks (redirects to the SDK overview page)
18. https://aider.chat/docs/leaderboards/ (page dated 2025-11-20)
19. https://www.swebench.com/multilingual.html
20. https://github.com/nuprl/MultiPL-E (README only; paper not fetched)
21. https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
22. Local code: `nix/pkgs/model-bench`, `nix/pkgs/dots-overview`, `nix/pkgs/otter-launcher.nix`, `docs/work-factory/model-bench.md`
