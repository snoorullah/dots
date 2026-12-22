# Failure attribution: did a formulation layer matter for the seven failed delegate Runs?

Ticket: [04](../issues/04-failure-attribution.md). Primary input: TaskSpec
[research 14](../../taskspec/research/14-why-delegates-failed.md). Anonymised: Runs are Run 1..7,
work is described generically, no names, paths or hosts.

---

## 0. Answer

> Two of seven failures were mainly formulation failures (Runs 5 and 7). Three more had a
> formulation share of 20 to 25 percent. TaskSpec v1.1 already catches the two main ones.
> The evidence supports a thin check, not a heavy layer.

| Layer element | Evidence in the seven Runs |
|---|---|
| Open-items register that blocks dispatch ("see below", two definitions of one term) | Run 5 primary; Run 6 minor |
| Precondition register, machine-checked at the base | Run 7 primary; Run 3 minor; Run 6 minor |
| Typed decomposition | Runs 1, 2, 3, 4, 6 were oversized; v1.1 size rules already cover it |
| Outcome-versus-intervention check | None. 5 of 700 weight points, and that one is incidental |
| "Wrong problem entirely" check | None. 0 points |

---

## 1. Method

1. **Specs read, not summaries.** The seven spec texts were recovered from the first user
   message of each Run's transcript in the delegate runner's private state, and matched to Runs
   by task hash and outcome. Run 2 is three attempts of one lineage. Specs are not reproduced
   here; lines are quoted only where they carry no name, and paraphrased otherwise.
2. **Run numbering** follows research 14: Run 1 timeout on the report module; Run 2 cost cap on
   the seven-file feature and its narrowing; Run 3 timeout on record fields; Run 4 failed gate
   on the outcome log; Run 5 changed nothing on the aggregation module; Run 6 changed nothing
   on the view-model; Run 7 changed nothing on the UI component.
3. **Taxonomy.** Formulation causes: (a) intervention stated as outcome, (b) missing or wrong
   constraint, (c) wrong boundary or scope, (d) unstated assumption that proved false,
   (e) unresolved unknown the author could have surfaced, (f) wrong problem. Non-formulation:
   mechanics (tests, size, gate), executor capability, environment or infrastructure.
4. **Weights** are 100 points per Run, assigned by one analyst. They are judgment, not
   measurement. The point of the weights is to separate "main cause" from "contributing".
5. **The size line.** An oversized but otherwise well-formed Task is counted as mechanics (the
   ticket lists size under spec mechanics). Section 5 shows what changes if it is counted as (c).

---

## 2. Per-Run evidence

### Run 1: five behaviours in one module (local lane, 481 s timeout)

- **Formulation (5):** (c) minor. The title is one sentence of outcome ("stop showing wrong
  numbers"); the body is five separate behaviours across three files.
- **Mechanics (50):** roughly 250 diff lines and ten-plus symbols. The test-repair line is
  open-ended: "scale their fixture counts up ... so each flag still fires and still does not fire
  in the same cases as before".
- **Executor (25):** the model looped on its own interval function, which returned the same
  pair for every input. The spec named the interval and gave one known value, so the formula
  was not an unknown the author left open; the failure is the executor not recalling it.
- **Infra (20):** 480 s wall on the local lane, work that the cloud lane handles.
- **Layer would have prevented it?** Plausibly, by splitting into three or more Tasks.
  **v1.1 already?** Partly: the atom rule and size ceilings apply, but the local-lane time
  ceiling is ticket 26's open question.

### Run 2: seven files, then three (cloud lane; cost cap, then nothing written)

- **Formulation (25):** (c) 15, (d) 10.
  - (c) One spec spans a new module, a CLI subcommand, a shell hook, a rules file, rollup and
    report changes, and two test files. Three subsystems, each separately valuable.
  - (d) The hook file is named by its source-tree path, but the executor searched for the
    deployed name. The spec assumes the executor knows the mapping. Likewise "import config
    like the sibling module does" assumes the executor finds the sibling's import line.
- **Mechanics (40):** about 15 behaviours; no anchors (file plus symbol) for the conventions
  to copy. Prompt tokens ran 7 to 12 times completion tokens.
- **Executor (20):** attempts 2b and 2c spent output on reasoning and wrote nothing.
- **Infra (15):** cost cap fired mid-exploration; the provider ignored the reasoning cap.
- **Layer?** Yes for 2a (decomposition). 2b and 2c are the narrowed spec and still failed,
  which says the boundary fix was necessary but not sufficient. **v1.1?** Yes for 2a; partly for
  2b and 2c, depending on the specification-weight ceiling numbers (ticket 05).

### Run 3: record fields and an 11-way classifier (local lane, 484 s timeout)

- **Formulation (20):** (e) 15, (d) 5.
  - (e) A conditional on repository state the author never checked: "if the file already has
    the retry-on-cloud test, assert there". The author could have looked in seconds.
  - (d) The tests were prose to be written by the executor, assuming the executor would write
    a gate as strong as the author's intent.
- **Mechanics (45):** five write files, about 15 behaviours, executor-authored tests.
- **Executor (15), Infra (20):** local lane at 480 s; a delegate test errored mid-debug.
- **Layer?** Yes: an open-items register would list "does that test exist?" as an unknown to
  resolve before dispatch. **v1.1?** Yes: before-state predicates remove the branch, rule 6
  moves the tests to the author, size ceilings apply.

### Run 4: ten functions, a subcommand, 20-plus test cases (cloud lane; gate failed)

- **Formulation (5):** (c) minor, ten functions past one outcome.
- **Mechanics (60):** the gate imports a test module the executor was told to create. Circular.
  The executor wrote the code, never the tests; the run ended on a one-token `length` stop.
  Helper reuse was "copy the pattern of" a function elsewhere, with no pointer.
- **Executor (15), Infra (20):** the `length` stop at a 31k-token context.
- **Layer?** No. The problem was clear and the formulation sound; the gate design was wrong.
  **v1.1?** Yes: rule 6 (author writes the gate) and rule 2 (red at base, passes with reference)
  make a missing test file impossible.

### Run 5: counting and rate module (cloud lane; changed nothing)

The clearest formulation failure of the seven.

- **Formulation (55):** (e) 30, (b) 25.
  - The spec asks for a metric dictionary where several definitions were not decided when
    the spec was sent. The retry rate line trails off ("see below") and is defined again further
    down. The fallback rate is defined twice with different code sets. The "automatic" count is
    first "code is not chosen", then "code is not chosen and not no-local-cell". Mid-sentence the
    author re-derives how to store per-row routing: "because codes is per row, store per-row
    routing ... add to each job a list ...".
  - These are unresolved unknowns (e) that surfaced as contradictory constraints (b).
  - The fixture test asks for "metrics numbers on a fixture of 12 jobs" with no expected
    numbers, so the contradiction was never forced into the open.
- **Mechanics (20):** five functions plus a 10-entry metrics dictionary plus an 11-code map.
- **Executor (10), Infra (15):** nine short exploration calls, then one 8192-token turn that was
  entirely reasoning. The model was spending its budget trying to reconcile the spec.
- **Layer?** Yes. An open-items register that fails dispatch while any item is open would
  have stopped this at zero cost. **v1.1?** Partly. Rule 2's "passes with the reference" forces
  the author to write a reference implementation, which forces the definitions to be chosen,
  but at the expensive authoring tier and after the spec has been drafted. Nothing in v1.1
  lints "see below" or duplicate definitions (research 14 gap G3, deferred to tickets 07 and 20).

### Run 6: a 25-rule view-model in prose (cloud lane; changed nothing)

- **Formulation (20):** (b) 10, (d) 5, (a) 5.
  - (b) Inline self-doubt left in the text: "27/46? check: n=46 so 27/46=58.7". A verdict rule
    for one tile reads "WATCH below 60, else OK (ACT when the interval's upper bound is under
    60)", where the third branch is unreachable-looking next to the first. The value line for
    one tile is rewritten mid-sentence.
  - (d) The gate needs a UI test runner whose presence in the executor sandbox is never
    stated. Never verified, because nothing was written.
  - (a) The spec is a view-model design (output shape, state names, exact strings), not a
    statement of what the page must let a reader decide. The design is probably right; it is
    still the intervention, written where the outcome should be.
- **Mechanics (40):** two files but about 25 rules and 60 exact strings; passes every output
  ceiling.
- **Executor (15), Infra (25):** a full 8192-token reasoning-only turn, `length` stop.
- **Layer?** Partly. Decomposition by tile would have made six small Tasks; an assumption
  register would have flagged the test runner. **v1.1?** Partly: the specification-weight
  ceiling would catch it if the number is set; the reasoning-burn itself is not prevented by any
  rule (rule 7 records it).

### Run 7: one UI component, preconditions not at the base (cloud lane; changed nothing)

The second clear formulation failure.

- **Formulation (55):** (d) 45, (b) 5, (c) 5.
  - (d) "the registration line is already added": true only in the author's uncommitted
    working tree, not in the commit the executor cloned. The spec also consumes a sibling
    Task's module as if landed; it was not. The runner warned about this at dispatch.
  - (b) Reference files named by short relative paths with no stated root. The executor tried
    three invented absolute paths before finding the clone.
  - (c) The dependency edge on the sibling Task is not part of the boundary.
- **Mechanics (25):** the stated gate is a `grep` for a component name plus a colour grep.
  It passes a stub; the real UI check was declared unusable in the sandbox.
- **Executor (10), Infra (10):** reasoning-only `length` stop after the navigation detour.
- **Layer?** Yes: a precondition register ("registration line present", "sibling module exists")
  checked at the base fails before dispatch. **v1.1?** Yes: `base` plus asset before-state
  predicates, the gate dry-run and the parent edge cover it. The layer adds nothing here that
  v1.1 lacks, as long as before-states are machine-checkable (research 14 gap G4).

---

## 3. Per-Run table

Weights are points out of 100. "Formulation" is the sum of (a) to (f).

| Run | Formulation | Of which | Mechanics | Executor | Infra | Main cause | Layer prevents? | v1.1 already? |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | c5 | 50 | 25 | 20 | size, local lane | yes (split) | partly |
| 2 | 25 | c15 d10 | 40 | 20 | 15 | oversize, no anchors | yes (2a); 2b, 2c partly | yes 2a; partly 2b, 2c |
| 3 | 20 | e15 d5 | 45 | 15 | 20 | size, local lane | yes | yes |
| 4 | 5 | c5 | 60 | 15 | 20 | circular gate | no | yes |
| 5 | 55 | e30 b25 | 20 | 10 | 15 | undecided definitions | yes | partly |
| 6 | 20 | b10 d5 a5 | 40 | 15 | 25 | 25 rules in one spec | partly | partly |
| 7 | 55 | d45 b5 c5 | 25 | 10 | 10 | false precondition | yes | yes |

---

## 4. Totals

### 4.1 Cause weights, all seven Runs (700 points)

| Cause | Points | Share |
|---|---|---|
| Mechanics (size, gate, tests) | 280 | 40% |
| Formulation (a to f) | 185 | 26% |
| Infra / environment | 125 | 18% |
| Executor capability | 110 | 16% |

### 4.2 Within formulation (185 points)

| Code | Cause | Points | Runs with at least 5 points |
|---|---|---|---|
| (d) | unstated assumption, proved false | 65 | 2, 3, 6, 7 |
| (e) | unresolved unknown | 45 | 3, 5 |
| (b) | missing or wrong constraint | 40 | 5, 6, 7 |
| (c) | wrong boundary or scope | 30 | 1, 2, 4, 7 |
| (a) | intervention stated as outcome | 5 | 6 |
| (f) | wrong problem | 0 | none |

### 4.3 Runs by formulation share

| Share | Runs |
|---|---|
| main cause (50 or more) | 5, 7 (2 of 7) |
| contributing (15 to 49) | 2, 3, 6 (3 of 7) |
| marginal (under 15) | 1, 4 (2 of 7) |

### 4.4 Prevention

| | Yes | Partly | No |
|---|---|---|---|
| A formulation layer plausibly prevents the failure | 5 (Runs 1, 2, 3, 5, 7) | 1 (Run 6) | 1 (Run 4) |
| TaskSpec v1.1 rules already do | 3 (Runs 3, 4, 7) | 4 (Runs 1, 2, 5, 6) | 0 |

What the layer catches that v1.1 does not: Run 5 outright, and the sandbox-assumption half of
Run 6. In Runs 1, 2 and 3 the layer's decomposition duplicates v1.1's atom and size rules.

---

## 5. Sensitivity

1. **Count oversize as (c).** If a Task that is too big to be one verifiable unit counts as a
   wrong-boundary error (a decomposition failure), then Runs 1, 2, 3, 4 and 6 each gain about
   20 to 30 points of (c), and formulation rises to roughly 45 to 50 percent of all weight.
   The verdict on "decomposition matters" strengthens. The verdict on "needs a new layer"
   does not: size and atom rules in v1.1 already police it, and the contrast run in research
   14 (two functions passed; ten failed) measures size, not formulation.
2. **Weights are one analyst's.** Moving 10 points either way within a Run does not change
   which Runs are main-cause. Re-rating Run 6 as main-cause formulation (if the contradictions
   counted for more) would make it three of seven.
3. **Infra share is soft.** Four Runs ended on one reasoning-only `length` turn. The provider
   ignored the per-request reasoning cap. If that is counted as executor capability instead,
   the executor share rises and the formulation share falls by nothing.

---

## 6. Verdict

> On this evidence a full formulation layer does not earn its cost. A thin one does.

1. **Earns its cost: an open-items register that blocks dispatch.** Run 5 is the case, Runs 3
   and 6 smaller ones. It is cheap: a typed list of "unknown", "assumed", "see below" items,
   each resolved or explicitly accepted. This is research 14's gap G3, and v1.1 does not cover it.
2. **Earns its cost, and v1.1 already carries it: machine-checked preconditions.** Run 7 (and
   Run 3) failed on assumptions that a base-pinned predicate would have falsified for free.
   The layer's "assumption register" is the same mechanism as v1.1's asset before-state plus
   `base`. Keep one mechanism, not two.
3. **Does not need a new mechanism: decomposition.** The oversized Runs are policed by the
   atom rule and the two size ceilings. The typed decomposition tree may still be wanted for
   other reasons (parents, traceability) but these seven failures do not argue for it.
4. **No evidence either way: outcome-versus-intervention and wrong-problem checks.** Zero
   points on (f), five on (a). That is not evidence they are useless; see limits.

### What this means for the DPSE map

- Specify the open-items and precondition registers as part of the formulation-to-TaskSpec
  handoff (ticket 07), with one shared mechanism with TaskSpec's before-state.
- Do not justify the rest of the layer by failure prevention. Justify it, if at all, by the
  prior-art and decomposition-agreement tickets (02, 03).

---

## 7. Limits

1. **n = 7**, one day, one author, one repository family, one executor class (cheap models).
   Seven is too few to rank causes; it can only show which causes occur at all.
2. **Selection bias against (a) and (f).** All seven are implementation hand-offs written after
   the problem was already understood. A layer that checks "is this the right problem" acts
   upstream of these specs, so they cannot test it. Zero (f) is expected, not informative.
3. **Single rater.** No second analyst; weights were not cross-checked. The sensitivity table
   shows the verdict survives the plausible re-weightings, but the exact shares do not.
4. **Runner records, not provider logs.** Two local attempts have no usage log. Whether
   reasoning-only turns were caused by contradictory prose (Run 5) or by prompt size is inferred
   from token counts and stop reasons, not observed. The link in Run 5 rests on the spec text
   and the pattern of exploration then one long reasoning turn.
5. **Counterfactuals are plausible, not tested.** "Would have prevented" means a competent
   author using the check would probably have fixed the spec before dispatch. Nobody ran the
   fixed specs.
6. **Cost not measured.** The verdict compares failure share with a qualitative sense of what a
   layer costs. The total cloud spend on the failures was about $0.24, so the saving per
   prevented failure is small in money; the cost it avoids is the author's and the reader's time.
7. **Same-day passes exist.** The same day, other specs from the same author passed on the
   same executors. A selection of failures cannot show a failure rate; a layer's value depends
   on how often unresolved items occur in specs that pass anyway.
