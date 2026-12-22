# Why the 7 delegate runs of 2026-12-14 failed

Ticket: [14](../issues/14-why-delegates-failed.md). Anonymised: runs are Run 1..7, work is
described generically. Sources: the 7 specs as dispatched, and the delegate runner's run
records (per-request token usage, transcripts, gate logs, route and budget records).

Measured against: base TaskSpec v1 ([ticket 02](../issues/02-what-a-taskspec-states.md)):
`id`+hash, `parent`, `outcome`, `assets` (before/after), `base` (tests must fail there),
`tests`, `boundary` (write scope, read scope), `size` ceilings, optional `human_needs`;
closed schema; estimates computed, never authored; budgets on the Run, not the spec.

---

## 1. Summary

| Run | Executor | Failure mode | Cost | Caught by | Verdict |
|---|---|---|---|---|---|
| 1 | local 27B | wall-clock timeout (481 s) | free | `size` ceilings, derived estimate vs Run budget | partly |
| 2a | cloud 27B | cost cap hit mid-run | $0.09 | `size` (max assets), `boundary` write scope, derived cost estimate | caught |
| 2b | cloud 35B-A3B | cost cap hit, nothing written | $0.02 | `size`, `boundary` read scope | partly |
| 2c | cloud 35B-A3B | changed nothing, two reasoning-only turns | $0.02 | `size`, `boundary` read scope | partly |
| 3 | local 27B | wall-clock timeout (484 s) | free | `assets` before-state, `size` | partly |
| 4 | cloud 35B-A3B | gate failed: the test file the gate imports was never written | $0.02 | `base` + `tests` (red at base), `size` | caught |
| 5 | cloud 35B-A3B | changed nothing, output budget burned on reasoning | $0.01 | `tests` with concrete expected values (indirectly) | partly |
| 6 | cloud 27B | changed nothing, output budget burned on reasoning | $0.03 | nothing for the cause; `size` only if it counts rules | **not caught** |
| 7 | cloud 27B | changed nothing, output budget burned on reasoning | $0.05 | `base`, `assets` before-state, dry-run of `tests` | caught |

Total cloud spend on the failures: about $0.24, plus two 8-minute local timeouts.
All 7 specs had `scope_violations: []`. No run failed by touching forbidden paths.

> The design catches 3 of the 7 cleanly and 4 partly. Its blind spot is the
> per-request reasoning budget: 4 of the 9 failed attempts died on a single
> 8192-token reasoning-only turn (a fifth on a `length` stop), and no v1 field speaks to that.

Run 2 is one spec lineage: a 7-file spec, then the same work narrowed to 3 files, so it
has three attempts (2a, 2b, 2c). Counting lineages gives 7 runs.

A contrast run, same day, same cheap model, same package: a spec with 2 functions, 1 CLI
option and tests across 3 files **passed first try** ($0.007, 173 diff lines). Run 4 had
10 functions, 1 CLI subcommand and tests across 3 files and failed. Size is the strongest
single predictor in this data.

---

## 2. Per-run findings

### Run 1: five behaviours in one report module (local, timeout)

- **Spec said.** Five numbered behaviours over a stdlib-only Python reporting module:
  raise sample floors, drop a mixed-unit metric, add a confidence interval, print words
  instead of numbers when data is thin, relabel a savings figure. Three named files. A
  known value for the interval to 3 decimals. A test list and a check command.
- **Ambiguous, missing, unbounded.**
  - Five independent outcomes, one title. Splits into at least three Tasks.
  - The interval's formula was not stated, only one known value.
  - "Scale fixture counts so each flag still fires" is open-ended test repair.
  - Ten-plus symbols touched across three files (rollup, window, build, render, flags).
- **Model did.** 27 tool calls in 481 s. Edited all three files, got to a green-ish suite,
  then looped on debugging its own interval function (its formula returned
  `(0.0, 1.0)` for every input). Hit the 480 s wall with 246 diff lines unfinished.
- **Failure mode.** Wall-clock timeout on the local lane.
- **Caught by.**
  - `outcome` one sentence + the Task atom rule (ticket 01): five outcomes fails
    "smallest complete unit".
  - `size` (max assets, max diff lines): about 250 lines and 10+ symbols.
  - Derived time estimate vs the Run's wall budget.
- **Would miss.** If the ceilings were set generously, nothing. The loop was a capability
  failure on a formula the spec never gave. See gap G10.

### Run 2: seven-file feature, then a three-file narrowing (cloud, cost cap / nothing written)

- **Spec said (2a).** One new module of six pure functions with exact algorithms, one CLI
  subcommand, a shell status-line hook, a flag rules file, rollup and report changes,
  two test files. Seven write paths. Input shape given as JSON.
- **Spec said (2b, 2c).** The same module, CLI subcommand and test file only (three paths).
- **Ambiguous, missing, unbounded.**
  - 2a: seven write paths, about 15 behaviours, three subsystems. Far past one verifiable
    outcome.
  - "Import config like the sibling module does" gives no pointer; the model must find the
    constant, the CLI parser block and the test helper by searching.
  - The hook script path is the source-tree name, not the deployed name; the model searched
    for the deployed name four times.
  - 2b and 2c still ask for new functions, CLI wiring and tests in one run.
- **Model did.**
  - 2a: 13 requests, 160k prompt tokens against 13k completion tokens. Re-read the same
    file three times, ran four failing `find` searches, wrote one of seven files (276
    lines), then the run cost cap fired. Cost $0.09 for one file.
  - 2b: 14 requests, 27k completion tokens of which 19.6k were reasoning. Wrote nothing.
    Cap fired.
  - 2c: 22 requests, 305k prompt tokens. Two turns ended on the 8192-token output limit
    with reasoning only. Explored for context across a dozen files, wrote nothing.
- **Failure mode.** Cost cap (2a, 2b). Changed nothing, output budget burned on
  reasoning (2c). In all three, most spend was context re-reading, not generation.
- **Caught by.**
  - 2a: `size` (max assets 7 over any sane ceiling), `boundary` write scope, and a derived
    cost estimate over the Run cap. Caught.
  - 2b, 2c: `size` would still pass a 3-file spec if the ceiling is 3 or more. A named
    **read scope** (the CLI parser block, the sibling module's import line, the test
    helper) would have cut the exploration. Partly.
- **Would miss.** The tool-name versus path mismatch (navigation, not spec content).
  The reasoning-only turns (G1).

### Run 3: five-file metadata change with an 11-way classifier (local, timeout)

- **Spec said.** Eight new record keys with types and rules, an 11-code classifier with an
  ordered match list, wiring in two modules, a CLI flag pair, record validation, and tests
  in two files.
- **Ambiguous, missing, unbounded.**
  - Five write files, about 15 behaviours.
  - A conditional on repo state the author had not checked: "if the file already has the
    retry-on-cloud test, assert there". The executor must discover the state, then branch.
  - Tests were prose ("add one test that...") to be written by the executor, so the gate
    was only as strong as the executor's own tests.
- **Model did.** 31 tool calls in 484 s, 140 diff lines across 5 files, ran the record
  tests green, then a delegate test errored and the wall hit mid-debug.
- **Failure mode.** Wall-clock timeout on the local lane. The same style of spec is within
  reach of the cloud executor; the failure is tier-dependent.
- **Caught by.**
  - `assets` before-state: "test X exists / does not exist at base" is a checkable
    predicate; it removes the branch.
  - `size` ceilings (5 files, 15 behaviours).
  - `tests` stated and red at `base`: the tests would be written by the author, not the
    executor.
- **Would miss.** That the local tier needs a smaller ceiling than the cloud tier. Rule 4
  makes size executor-independent; ticket 26 owns this (G2).

### Run 4: ten functions plus a subcommand plus tests (cloud, gate failed)

- **Spec said.** A new module with ten numbered functions (validation, append under a
  file lock, tolerant read, supersede, patch-id by subprocess, age-out), a path helper, a
  CLI subcommand with two modes, and a long list of test cases. The check command imports
  the test module the executor was told to create.
- **Ambiguous, missing, unbounded.**
  - Ten functions, one subcommand, 20+ test cases: past one outcome.
  - Gate is circular: it runs the tests the executor must write.
  - Helper reuse is given as "copy the pattern of" a function elsewhere, with no pointer.
- **Model did.** 25 requests, 400k prompt tokens, $0.023. Wrote the module, the path
  helper and the CLI code (222 diff lines). Never created the test file. The final request
  produced one token and stopped on `length` with the context at 31.5k tokens.
- **Failure mode.** Gate fail: the gate imports a test module that does not exist. Under
  the hood, run ended early on a length stop.
- **Caught by.**
  - `base` + `tests`: if the tests exist and are red at base, the gate does not depend on
    the executor creating a file. A missing test file becomes impossible, not a failure.
  - `size` (10 functions against a small-model ceiling).
- **Would miss.** The one-token `length` stop: an infrastructure or context-window effect
  outside the spec (G1).

### Run 5: counting and rate module with two definitions of one metric (cloud, changed nothing)

- **Spec said.** A new pure module with five functions and a long metrics dictionary:
  jobs grouped from run rows, dispositions, rates with an interval, per-kind tables,
  routing counts. Test list with fixture shapes but few expected numbers.
- **Ambiguous, missing, unbounded.**
  - Self-contradiction. The retry-rate line trails off ("among ... or ..., see below") and
    is redefined further down. The fallback metric is defined twice with different code
    sets, then re-derived mid-sentence ("because codes is per row, store per-row routing
    ... add to each job a list ...").
  - Stream-of-thought drafting is visible in the spec.
  - The "metrics numbers on a fixture of 12 jobs" test gives no expected numbers.
- **Model did.** 10 requests. Nine short exploration calls (find, ls, grep), then one
  8192-token turn that was 100% reasoning and ended on `length`. Wrote nothing.
- **Failure mode.** Output budget burned on reasoning, triggered by an under-determined
  spec.
- **Caught by.**
  - `tests` with concrete expected values at `base`: to write a fixture and compute
    expected numbers the author must pick one definition, which exposes the conflict.
    Indirect.
- **Would miss.** The closed schema does not lint prose. Nothing in v1 rejects "see
  below", "...", or two definitions of the same term (G3).

### Run 6: a 25-rule view-model in prose (cloud, changed nothing)

- **Spec said.** Two new files: a pure JS module and its test file. About 120 lines of
  prose: six tiles, each with its own state machine, thresholds, exact strings, number
  formats, a nine-row data table, header rules, and nine named tests.
- **Ambiguous, missing, unbounded.**
  - Two assets, but roughly 25 independent rules and 60 exact strings.
  - Inline arithmetic second-guessing: "27/46? check: n=46 so 27/46=58.7". Thresholds that
    disagree between the input example (88) and a test (92).
  - The gate command needs a UI test runner whose presence in the executor sandbox is not
    stated.
- **Model did.** Two requests. Read two reference files, then spent one full 8192-token
  response entirely on reasoning (8188 reasoning tokens) and stopped on `length`. No
  edit, no file. The per-request reasoning cap in the run config (2048) was not honoured
  by the provider.
- **Failure mode.** Output budget burned on reasoning, first real generation turn.
- **Caught by.** Nothing that addresses the cause.
  - `size` counts assets and diff lines: 2 files, perhaps 250 lines. Passes any
    reasonable ceiling.
  - `outcome` one sentence: the title is one sentence; the body is 25 rules.
  - A "max tests / max behaviours" size ceiling would catch it, but v1 does not define one.
- **Would miss.** All of it (G1, G3, G9).

### Run 7: one UI component whose preconditions were not at the base (cloud, changed nothing)

- **Spec said.** One new component file, with a layout spec, property list, colour and
  naming rules, "the registry line is already added", and a note that the usual UI check is
  not usable in the sandbox. The consumed data module is a sibling Task's output.
- **Ambiguous, missing, unbounded.**
  - Preconditions false at the dispatched base: the registry line and the sibling module
    existed only in an uncommitted working tree. The runner warned, "the agent works on a
    clone of the commit, so it does not see them".
  - Reference files named by short relative paths with no stated root.
  - The check was `grep` for the component name plus a hex-colour grep. It would pass a
    stub and cannot test layout.
- **Model did.** 25 tool calls over 10 requests. Tried three invented absolute paths
  before finding the clone, read six reference files, then one 8192-token reasoning-only
  turn, `length` stop. Wrote nothing.
- **Failure mode.** Output budget burned on reasoning, after a navigation detour.
- **Caught by.**
  - `base` plus `assets` before-state: "registry line present" and "sibling module exists"
    are predicates the validator can check at the named base. They fail, so the spec is
    unfit before dispatch.
  - Rule 2 dry-run: the tests (a grep) either cannot be red at base or cannot run in the
    executor sandbox. Spec rejected.
  - `parent`/dependency edge: the sibling Task must be landed before this one.
- **Would miss.** Nothing that matters for this run; this is the cleanest catch.

---

## 3. Gaps: what the current design would still miss

Ordered by how many runs each touches.

1. **G1. Per-request output and reasoning budget (Runs 2c, 4, 5, 6, 7).**
   - Four failing attempts ended on one 8192-token response that was 99% or more
     reasoning, and a fifth (Run 4) ended on a one-token `length` stop. The provider ignored the 2048-token reasoning cap in the run config.
   - v1 places token budgets on the Run (rule 4). Nothing connects spec difficulty to this
     failure, and nothing says what to do on a `length` stop.
   - Needed outside the spec: dispatcher policy (retry with a smaller prompt, a stricter
     reasoning cap, a different tier). Needed in the estimator: a derived "reasoning risk"
     from spec length and rule count, fed by Run data.
2. **G2. Executor-dependent limits (Runs 1, 3).**
   - Both timeouts were on the local lane at 480 s; the work is cloud-feasible.
   - Rule 4 makes `size` executor-independent. Without a per-tier ceiling or a derived
     time estimate compared to the Run budget, the validator cannot tell. Ticket 26.
3. **G3. Contradictory or unfinished prose (Runs 5, 6; mild in 1).**
   - A closed schema checks fields, not sentences. "See below", "...", mid-sentence
     redefinition and inline self-doubt all pass.
   - Needs a prose lint (placeholders, duplicate definitions of a term, open questions),
     or a rule that every rule in `outcome` carries a test with an expected value.
     Ticket 07 (fixed vocabulary) and research 20 are the home.
4. **G4. Unchecked `before-state` and dirty dispatch bases (Runs 3, 7).**
   - v1 says assets carry a before-state, but not that it is a machine-checkable predicate
     verified at `base`. A spec claiming "already added" can be false.
   - The dispatcher also ran from a worktree with uncommitted changes. `base` must name a
     commit that contains every precondition, and dispatch must refuse a dirty tree.
5. **G5. A gate that cannot run, or proves nothing (Runs 4, 7; unknown for 6).**
   - Rule 2 says tests must fail at base. It does not say they must run in the executor's
     own sandbox with the same toolchain, or that they test behaviour rather than
     presence. A `grep` gate is red at base and green on a stub.
   - Needed: the validator dry-runs the gate in the executor sandbox, and classifies it
     behavioural or structural.
6. **G6. Who writes the tests (Runs 1, 3, 4, 5, 6).**
   - Five specs made the executor author the tests that formed the gate. v1's red-at-base
     rule forces the author to write them first. That is right, but it shifts cost to the
     expensive authoring tier and shrinks what a "cheap executor" does.
   - v1 does not say how this is budgeted or whether the author may delegate test writing
     to a second cheap Run with its own check.
7. **G7. Discovery cost (Runs 2, 2c, 7).**
   - Prompt tokens ran 7x to 12x completion tokens. The models searched for files and
     conventions the author already knew.
   - v1's `boundary` names where the Task may read, not what to read. The reference slot
     (shape only) is the natural home for anchors (file plus symbol); ticket 27.
8. **G8. Size measures output, not specification weight (Runs 6, 5).**
   - `size` is max assets and max diff lines. Run 6 is two assets and about 25 rules;
     Run 5 is two assets and about 20 metric definitions. Both pass.
   - Needed: a ceiling on distinct behaviours or test scenarios, derived from the `tests`
     list, plus a spec-length estimate.
9. **G9. Missing slot for definitions (Run 1).**
   - The model could not derive a standard interval formula and looped. The spec had a
     known value but not the definition.
   - "What, never how" (ticket 01, property 7) conflicts: a formula is a definition, not a
     procedure. v1 has nowhere to put a definition except `outcome` (one sentence) or a
     reference. Needs a typed `definitions` or reference entry.
10. **G10. Run outcome vocabulary.**
    - The runner collapsed length stops, cost caps and a one-token stop into
      `agent_error: changed nothing` and `infra_error`. A validator acceptance test
      ("flags the 7 as unfit") needs failure modes as data, not text. Belongs to the Run
      record, not the spec, but the estimator will need it.

---

## 4. What the evidence supports

| Design element | Evidence |
|---|---|
| `size` ceilings | Strongest: the 2-function sibling passed; the 10-function one failed; both timeouts and the cost cap were over-large specs |
| Red-at-base `tests` | Run 4 (missing test file), Run 5 (forces concrete numbers), Run 7 (gate unrunnable) |
| `assets` before-state / `base` | Run 3 (conditional on unseen state), Run 7 (false precondition) |
| `boundary` read scope | Runs 2b, 2c, 7: exploration dominated spend |
| Estimates computed | Run 2a: spec size predicts the cost-cap breach before dispatch |
| `outcome` single-sentence + atom rule | Runs 1, 2, 3, 4, 6: every title hid several outcomes |
| `human_needs` | Not exercised. None of the 7 needed a human mid-run |
| `parent`, `id`+hash | Not exercised. Not the cause of any failure |

---

## 5. Method note and limits

- 8 distinct failing attempts across 7 spec lineages. The cloud attempts' token counts
  are from per-request provider usage; the two local attempts have no usage log, so their
  analysis rests on transcripts and wall time.
- Run 6's gate sandbox availability is unverified: no gate ran, since nothing was written.
- Causes of the `length` stops are inferred from per-request reasoning-token counts and
  stop reasons, not from provider logs.
- Counts such as "about 25 rules" are the analyst's reading of the spec, not a validator
  output; the validator (a later ticket) should compute them.
