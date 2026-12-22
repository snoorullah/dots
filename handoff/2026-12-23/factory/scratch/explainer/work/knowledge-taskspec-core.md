# Knowledge note: TaskSpec core model

Area: what a Task, TaskSpec, Run, Gate, Ref, Asset, Base, Boundary and Register are; base fields; red-before-green; closed schema; controlled vocabulary; hierarchy and edges; notation.
Source root (read-only snapshot): `.scratch/explainer/src/taskspec/docs/taskspec/` (abbreviated `TS/` below).
Marks: [inference] = my own reading, not stated in a source. All text restated in my own words.

---

## 1. Plain-language summary

Delegating work to AI models kept failing in confusing ways. One model ignored the instructions. Another spent its whole output budget "thinking" and wrote nothing. Others hit a cost or time cap. The diagnosis (`TS/00-problem.md`): nobody had defined what a "task" is. There was no shared contract between a human, a lead agent and a cheap delegated agent.

TaskSpec is the answer: a strict, machine-checkable contract for one unit of work. It states:
- the end state wanted,
- where the work starts,
- what may be touched and what may only be read,
- how "done" is checked,
- a ceiling on how big the job is.

Before any model is paid to attempt the work, a validator checks the contract itself. It rejects contracts that are vague, too big, self-contradictory or unprovable.

Everyday picture: a building permit plus a work order plus an inspection checklist, rolled into one page. A contractor cannot start until an inspector confirms three things. The page is complete. The checklist currently FAILS (the work is not yet done). The checklist could pass if the work were done properly.

Four big ideas run through the whole area:
1. **Smallest complete outcome**: a Task is the smallest thing that is independently checkable and worth something.
2. **Red before green**: the check must fail before the work and pass after it.
3. **Closed and controlled**: unknown fields are errors, and every word has exactly one approved meaning.
4. **Estimates are computed, never claimed**: authors state limits (decisions), the system derives costs.

---

## 2. Concepts

### 2.1 Task
- **Plain**: one finished, useful, checkable piece of work.
- **Definition**: the smallest unit of work yielding an independently quantifiable, verifiable, testable, single complete outcome that carries its own value. It has identity, state, history and exactly one named parent. If its outcome splits into two independently verifiable complete outcomes, it is two Tasks. (`TS/GLOSSARY.md`, `TS/issues/01-what-is-a-task.md`)
- **Why**: "one task" meant different things to different people, so delegates got work of unpredictable size. Making "too big" a failing check turns a judgement call into a rule.
- **Value rule**: an outcome nothing uses yet (a helper function) is still a Task, if a parent declares it needs it. Valid only with exactly one named parent that resolves to a real record.
- **Analogy**: one line item on a work order that an inspector can sign off alone. "Renovate kitchen" is not one; "install the sink and prove it holds water" is.
- **Note**: an existing local task record is a Task with no spec yet; the spec is a field added to it, not a second system (issue 01).

### 2.2 TaskSpec
- **Plain**: the written contract for a Task.
- **Definition**: the document defining one Task, shared unchanged by the user, the lead agent and any delegate. A Task has exactly one current TaskSpec; the spec can be revised while the Task endures. (`GLOSSARY.md`, issue 01)
- **Why**: "the meaning must be the same for everyone involved" (`00-problem.md`).
- **Analogy**: the work order, as distinct from the job itself.

### 2.3 Run
- **Plain**: one attempt at a Task.
- **Definition**: one attempt by one executor under one budget, ending in a typed stop reason. A Task can have many Runs. (`GLOSSARY.md`, issue 02 amendment, rule 7)
- **Stop reasons (closed set of eight)**: `passed`, `gate_failed`, `cost_cap`, `time_cap`, `length_stop`, `no_change`, `refused`, `infra_error`. Never free text.
- **Budget**: carries per-request output and reasoning caps, total token budget, and a wall-clock ceiling that may differ per lane (e.g. local vs cloud).
- **Why**: the 7 failures of the problem day were 7 Runs, not 7 Tasks. The old runner collapsed three distinct causes into one string, so the validator's own acceptance test could not be checked by machine.
- **Analogy**: a contractor's visit to the site; the job may need several visits, each with its own hours and money limit, and each ends in a coded outcome.

### 2.4 Gate
- **Plain**: the automatic check that says "done".
- **Definition**: the check deciding whether a Task is done. It must (1) fail at the Base, (2) pass with a reference solution, (3) fail against a stub, and (4) run inside the executor's own sandbox. Written by the author, never by the executor it judges. (`GLOSSARY.md`, issue 02 v1.1)
- **Why**: research on the failures found a gate that imported a test file the executor was told to write (it never did), a gate that was only a `grep` (red at base, green on a stub, proves nothing), and a gate that needed a tool absent from the sandbox. Five of seven failed specs let the executor define its own success.
- **Cost admitted**: test authoring moves to the expensive tier. Where large, the tests become their own Task, and the implementation Task lists them as a read-only reference. The estimate MUST include gate-authoring cost.
- **Analogy**: the building inspector's checklist: written before construction, by someone other than the builder, tested to confirm a sham facade would fail it.

### 2.5 Task-level test
- **Plain**: a plain statement of what must be observably true when the Task is complete.
- **Definition**: a scenario in the fixed vocabulary, shape `WHEN <trigger>, <asset> MUST <observable>`. The executable runner is pointed at, not inlined. Not a unit test: a unit test can pass while the Task-level test fails. (`GLOSSARY.md`, issues 02, 07)

### 2.6 Base
- **Plain**: the exact starting point.
- **Definition**: a commit for code, a described world-state otherwise. A TaskSpec is valid only if its Task-level tests FAIL at its Base. (`GLOSSARY.md`, issue 02)
- **Why**: one failed run depended on a registry line and a sibling module that existed only in an uncommitted working tree, so the delegate's clean clone never saw them. Base must name a commit containing every precondition, and dispatch must refuse a dirty tree (research 14, gap G4).
- **Analogy**: the photo of the empty room taken before work begins.

### 2.7 Ref
- **Plain**: a pointer to one thing outside the spec.
- **Definition**: `kind` + `locator` + immutable `pin` (a commit, never a branch). Used in two roles: read-only references and Assets. Position (a line number) is only a fallback locator, never identity. (`GLOSSARY.md`, issue 27, research 27)
- **Why**: every durable referencing scheme studied (symbol indexes, content-addressed code, permalinks) has the same three parts: stable name, locator, immutable pin. Name alone drifts; a pin alone is unreadable. A pin gives immutability, not freshness: drift is found only by re-resolving and comparing.
- **Analogy**: a library citation giving title, shelf location and the exact edition.
- **Boundary of this map**: it defines only the slot's shape. Resolving refs, expiry and drift checks belong to a separate reference-layer effort (issue 01, map).

### 2.8 Asset
- **Plain**: a thing the Task changes.
- **Definition**: a Ref plus the pin it is at before, plus a predicate for the state it must be in after. Every Asset lies inside the write scope; no Ref may be both an Asset and a read-only reference. (`GLOSSARY.md`, issues 02, 27)
- **Why after-state is a predicate, not a pin**: the content does not exist yet. The Run records the resulting hash afterwards.
- **Before-state** must be a machine-checkable predicate verified at Base (research 14: a spec claiming "already added" can be false).

### 2.9 Boundary
- **Plain**: the fence.
- **Definition**: two scopes, stated separately. The write scope is what the Task may change; the read scope is what it may consult. Assets must be a subset of the write scope. (issue 02, rule 5)
- **Why separate**: a Task reads far more than it writes, and forbidden paths (the gate script, the tests) are not assets. A named read scope also cuts costly exploration: failed runs burned tokens re-reading and searching for things the spec never pointed at.
- **Default-deny**: anything not a named Asset or allowance is forbidden (research 29).
- **Evidence**: no failed Run broke scope; the failures were size and clarity, not trespass.

### 2.10 Limits / size
- **Definition**: executor-independent ceilings in the spec, of two kinds. **Output**: Assets touched, diff lines. **Specification weight**: test scenarios, MUST clauses, distinct behaviours. Over either fails validation. Token, wall-time and turn budgets are NOT Limits: they belong to the Run. (`GLOSSARY.md`, issue 02 v1.1)
- **Why two**: a spec touching two files with roughly 25 rules passed every output ceiling and still failed. Size was the strongest single predictor: a 2-function spec passed on a cheap model for under a cent, a 10-function spec failed.
- **Size formula** (issue 08): `weight = behaviours + MUST clauses + literal groups + definitions`; `cost = weight x tokens_per_unit(tier)`. Weight is exact because the vocabulary is closed; the per-tier rate is learned from past Runs, and defaults to 1 with no data.

### 2.11 Base fields (TaskSpec v1.1)
Required (issue 02):

| Field | Holds |
|---|---|
| `id` | Task id plus a hash of the canonical form; a human revision number rides alongside |
| `parent` | exactly one named, resolving parent |
| `outcome` | one sentence, fixed vocabulary, never code |
| `assets` | each with before-state and after-state |
| `base` | where work starts |
| `tests` | the Task-level scenarios |
| `boundary` | write scope and read scope |
| `size` | the two ceilings |

Optional: `human_needs` (typed list: approve, supply a secret, act physically, decide; each with when it blocks: before, during, at the gate). A Task needing a human mid-run may not be dispatched unattended. The set is "a starting point, to be confirmed by experiment". A candidate ninth slot, `definitions`, is flagged (one failed run looped because it needed a formula the spec never gave).

### 2.12 Closed schema
An unknown field fails validation. Subtypes add fields only by declaring them, never by improvising (issue 02 rule 1). **Why**: prevents free-form drift. Weakness: it checks fields, not sentences, so "see below", a mid-spec redefinition or visible self-doubt all pass. The controlled vocabulary closes that gap (issue 07 note).

### 2.13 Red before green
Rule 2 (issue 02): the tests must fail at the Base. A spec whose tests already pass is rejected as a no-op. Strengthened in v1.1 into the three-part gate (fail at Base, pass with reference, fail against a stub). **Analogy**: a smoke alarm you test by lighting a match; one you never saw ring proves nothing.

### 2.14 Author writes the gate, executor never (rule 6)
A TaskSpec may not name, as one of its own Assets, the tests forming its gate.

### 2.15 Estimates are derived, never authored (rule 3)
Cost, time and human-effort estimates are the validator's output. The spec states only limits, which are decisions. **Why**: keeps unverifiable claims out of the contract and lets estimates improve with run data. Research 16 (referenced in map): estimation is a reference-class lookup over past Runs with support labels, not a model.

### 2.16 Register and controlled vocabulary
- **Register**: single machine-readable source of approved language. One entry per term with stable id, class (domain term or approved word), exactly one definition, status, and who settled it. Append-only. The glossary file is generated from the domain-term entries. Every TaskSpec records the register version it validated against. (`GLOSSARY.md`, issue 07)
- **Controlled slots**: the parts the register governs: outcome sentence, an Asset's before/after states, and test scenarios. Identifiers (paths, symbol names) live in typed slots and are exempt, so the register never holds a file name.
- **Rules**: one term, one meaning, everywhere (no aliases, no subtype-scoped senses). Only `MUST` and `MUST NOT` as obligation verbs. An unapproved word fails and names its replacement ("not approved, use X"); an unknown word returns how to propose it.
- **Sentence forms**: outcome = one free sentence of approved words; asset states and tests = fixed clause templates, test form shaped like EARS.
- **Growth**: human-gated. A rejected spec may carry a proposal (term, definition, why no approved word fits). Claude proposes, the user approves; the register records who and when. Prior art (research 20, 41 systems) found human-gated coinage in every controlled language that stayed coherent.
- **Change classes** (added 2026-12-22): additive and refinement (no effect), deprecation (warn, name replacement), semantic (forbidden on an existing id; add a new id), breaking (every spec using it must be re-validated).
- **Seeding**: harvest every content word from the 20 existing bench specs and the 7 failed specs, rank by frequency, classify approved or not-approved. Vague words that cost failed Runs are banned by name.
- **Analogy**: a legal dictionary bound into the contract, edited only by amendment, with a clerk who stamps rejections "use this word instead".
- **Outcome is a state, never an intervention** (issue 13 DPSE note): the outcome must describe an observable end condition, not name the tool or action ("migrate to X"). The validator checks it fills a subject-plus-state template.

### 2.17 Why RFC 2119 is cut to MUST/MUST NOT (issue 29)
SHOULD, RECOMMENDED, SHOULD NOT, MAY and OPTIONAL are all dropped, each with a named replacement. Every mechanical check for SHOULD collapses into a MUST or a self-waiver the executor writes for itself. LLM judges on soft criteria reached kappa 0.1 to 0.45 and drifted. Disciplines that keep "should" (ISO, W3C, aviation, clinical) keep it out of pass/fail; where audited it is a default plus a deviation record with a named human approver, and a Run has no approver mid-flight. MAY is unnecessary: permission is data under default-deny, and a MAY "cannot fail, so cannot be gated" and invites scope creep from a cheap executor. Replacements: SHOULD becomes a MUST with an observable unless-clause or is deleted; SHOULD NOT becomes a MUST NOT with a stated limit; MAY becomes naming the Asset/allowance or a `WHERE <feature>, X MUST <observable>` clause. Stop reasons stay at eight.

### 2.18 Hierarchy above a Task (issues 08, 30)
- **Everything above a Task carries a spec** in the same schema as a different subtype (Goal, Sprint, Project). Non-Tasks have children and are never dispatched. One validator, one register; "is this Goal done?" stops being opinion.
- **Level set**: one recursive WorkItem with a closed type registry, an allowed-parent table per type enforced by the validator, a depth cap (starting at 6), and permitted roots with unparented count reported. Only type `task` is dispatched. The "ladder" survives as validator data, not storage.
- **Evidence for recursion** (research 30): Jira, Azure Boards and GitHub converged on configurable top levels or plain recursion; work-breakdown practice is recursive; HTN planners use one node type where only primitive tasks execute. Locally, 40 of 60 sampled items (67%) needed an escape hatch under a fixed ladder, but only 4 of 60 (7%) needed true recursion. The case rests on maintenance cost and cheap reversibility (adding a ladder later is a lint; going recursive later means migrating storage).
- **Edges** (six after approvals of 2026-12-22):

| Edge | Many per item | Orders work | Meaning |
|---|---|---|---|
| `blocks` (acyclic) | yes | yes | A must finish before B |
| `supersedes` | no | no | B replaces A; A closes without being done |
| `duplicates` | no | no | same work; duplicate closes against its twin |
| `relates-to` | yes | no | association only |
| `member-of` | yes | no | second grouping (project and wave); no inherited impact |
| `derived-from` | yes | no | pins source item and revision; semantic/breaking change marks dependants `stale` |

  Only `blocks` feeds the frontier, critical path and unblocked share. A cycle fails validation; the map itself grew a cycle in one day (determinism waited on experiments, experiments waited on determinism).
- **Effort share vs unblocked share**: derived, never authored. Effort share = Task size / ancestor subtree size. Unblocked share = size of everything transitively blocked by it. Example: Goal total 16, S1 (T1=3, T2=5), S2 (T3=8, blocked by T2): T1 is 19%, T2 is 31% and gates a further 50%, T3 is 50%. **Effort share is explicitly not progress** (a 3-point Task can be the whole point). Three honesty rules: print the basis (calibrated vs weight-only), print denominator coverage ("G is 60% decomposed"), never blend cost with elapsed time.
- **Cost in tokens, never money**: price belongs to the tier, allowance to impact/risk/deadline, money is recorded after a Run. (Impact, risk, priority are another area.)

### 2.19 Notation (issues 06, 15)
Two layers: a typed closed record (YAML on disk) with controlled-English slots inside, checked by a clause parser plus register lookup. Reason: schema languages check structure but only constrain a string by enum or regex; approved-word lookup with "use X" replacement cannot live in a schema; behaviour notations (Gherkin, EARS) check sentences but cannot express a closed, typed, subtyped record. Formal methods (TLA+, Alloy, Z) are the wrong tool: a TaskSpec has one outcome and few tests, no state space; only the pre/postcondition shape transfers. Subtypes add and narrow, never widen, so anything valid under a subtype is valid under the base. One deterministic renderer turns spec to prompt (same input, same output, no model), so every tier sees the same contract. Schema technology was left to a separate harness-language decision; research ranked a Python typed-model library exporting a JSON schema first and CUE second [assumption in research: Python validator].

---

## 3. Key decisions and rejected alternatives

| Decision | Rationale | Rejected |
|---|---|---|
| Task = smallest independently verifiable outcome | makes "too big" mechanical | task as arbitrary ticket; size by judgement |
| Task and TaskSpec separate; Run separate | failures were Runs of one Task | one "job" concept |
| Exactly one named parent | value is claimed from above, so helpers are valid | free-floating tasks |
| Property 10 (100% accurate AST references) downgraded to a slot | resolution belongs to another effort | solving references here |
| Closed schema | no improvised fields | open maps |
| Tests must fail at Base; gate also fails on stub | proves non-vacuity | grep-style gates |
| Author writes gate | executor cannot define own success | executor writes tests |
| Estimates derived | no unverifiable claims | author-stated cost/time |
| Size ceiling in spec, budgets on Run | "smallest unit" is contract content | all limits per Run |
| One `ref` type, two roles | shared identity, pin, drift check | two separate mechanisms (counter-argument recorded) |
| Only MUST / MUST NOT | every clause checkable | full RFC 2119 |
| One register, append-only, human-gated growth | stable meaning, reproducible old Runs | free coinage, in-place edits |
| One recursive WorkItem | cheap to change, matches evidence | fixed ladder as storage |
| Cost in tokens not money | price would silently redefine importance | dollar budgets per Task |
| Two-layer notation | no single notation does both | pure schema, pure DSL, formal methods |
| Determinism, executor variance, non-code atom, steps | user declined to fix by argument | deferred to experiment |

---

## 4. Philosophical underpinnings

1. **Meaning must be shared**: one word, one meaning, for human, lead agent and cheap delegate alike.
2. **Settle by evidence, not argument**: the user explicitly deferred four questions to experiment and ran research before fixing others.
3. **Verifiability over intention**: if a clause cannot fail, it is not in the contract. SHOULD and MAY are removed for that reason.
4. **What, never how**: outcomes are end states, not interventions or steps (steps are an experiment arm).
5. **Separate the judge from the judged**: gate author is not executor; the author does not state its own estimates.
6. **Honesty about uncertainty**: estimates print their basis and denominator coverage; effort share must not be called progress.
7. **Failures as data**: typed stop reasons, not prose.
8. **Append-only history**: changed meanings are new entries; old Runs stay reproducible.
9. **Humans gate growth and authority**: Claude proposes vocabulary and drafts specs; the user approves.
10. [inference] Cost of delegation is made explicit and measurable so cheap models can be used with confidence.

---

## 5. Open questions and tensions

- **Subtypes unresolved**: `TS/issues/10-subtypes.md` is open (non-code atom not settled; risk the base is "secretly code-shaped"). `11-authoring-and-approval.md` and `13-validator.md` also open, yet the glossary and map treat much as settled.
- **Per-tier size vs executor-independent size**: rule 4 says size is executor-independent, but two timeouts happened on the local lane for work the cloud handles. Ceiling lives on the Run, size on the spec; whether the split survives is deferred (ticket 26, named in `issue 14`, `02`).
- **Hierarchy contradiction, resolved late**: issue 08 settled four edge types; research 30 found 21 of 60 items in two groupings; amended to six edges (`TS/issues/08`, `research/30`). `map.md` summary line for 08 still says four edge types [inference: stale summary].
- **Parent rule vs roots**: a Task needs exactly one resolving parent, while the level set permits root items with unparented counts reported (`issues/01` vs `issues/30`) [inference: roots apply to non-Task levels; not stated].
- **Task state and history unspecified**; the three statuses (verified, validated, accepted) are only in the map's fog section.
- **Ninth field** (`definitions`) proposed but untested.
- **Evidence caveats**: failure counts come from one day and one author's reading; kappa figures in research 29 are from unopened preprints; research 30's sample is one person, one reviewer; no tool found that pins agent-context refs (research 27).
- **Gate cost**: moving tests to the expensive tier is accepted as a "real cost"; the net saving is unproven.
- **Whether determinism means one output or one verdict** is explicitly undecided (ticket 03).

---

## 6. Visual ideas

1. **Anatomy of a TaskSpec**: a one-page document where each field (id, parent, outcome, assets, base, tests, boundary, size) lights up with its job; click a field to see the failure it prevents.
2. **Task / TaskSpec / Run**: one Task card, one contract page, a stack of Run tickets each stamped with one of eight colour-coded stop reasons.
3. **Red-before-green timeline**: a slider from Base to Done. The gate bar is red at Base, green at reference, and a stub toggle shows it must stay red. A "grep gate" toggle shows how a fake check turns green on a stub.
4. **The fence**: a map of files with a draggable write scope inside a larger read scope; Assets snap inside, the gate file refuses to be dropped in.
5. **Seven failures replay** (anonymised): seven runs as bars; click one to see which field would have caught it (caught 3, partly 3, missed 1).
6. **Vocabulary checker**: type a sentence in a controlled slot; unapproved words flag red with "use X"; a SHOULD gets turned into a MUST with an unless-clause.
7. **Hierarchy builder**: drag nodes into a recursive tree; the validator highlights wrong parent types and depth cap; add a `blocks` edge and watch cycles get refused. Show effort share and unblocked share with the 16-point example, and a banner "effort is not progress".
8. **Size dial**: add behaviours and MUST clauses and watch the weight meter pass the ceiling (output vs specification weight).
9. **Ref triad**: kind + locator + pin, with a "branch vs commit" toggle showing why a branch pin drifts.
10. **Register change classes**: five change types dropped onto a set of existing specs, showing which are re-validated.

---

## 7. Worked-example material

### 7.1 Non-software: "Make the guest bathroom tap stop dripping"
- **Parent**: Goal "Home ready for guests on Friday".
- **Bad outcome**: "Fix the tap" (names an action; vague). **Good outcome**: "The guest basin tap releases no water when closed."
- **Base**: tap observed dripping, a stated count over ten minutes (a described world-state).
- **Test**: WHEN the tap is closed for ten minutes, the basin MUST collect no water. It fails at Base (red); passes when fixed; a stub (taping a towel round the tap) would be caught by also requiring no leak under the basin.
- **Assets**: the tap cartridge (before: worn, after: leak-free). **Boundary**: write scope = the basin tap; read scope = the plumbing manual; the isolation valve is forbidden.
- **Size**: two assets, one behaviour. **Gate author**: not the plumber (the inspector).
- **Runs**: visit 1 stops `no_change` (wrong part); visit 2 `passed`.
- **Edges**: blocks the "guest room ready" Task; `derived-from` the Goal revision.

### 7.2 Software: "Report shows a confidence interval"
- **Parent**: a Project "Trustworthy reports". **Base**: a named commit where the interval is absent.
- **Outcome** (state, not intervention): "The weekly report states a 95% interval for each rate." Not "add a library".
- **Assets**: one report function (before: no interval; after: returns lower and upper bounds), one test file stated in the spec as a read-only ref.
- **Tests**: WHEN the input has 40 trials and 10 successes, the report MUST show a stated interval to three decimals. Red at Base, green with reference, red on a stub returning constants.
- **Definition slot**: the spec states the formula; the real failed run looped for want of one.
- **Boundary**: write scope = two files; read scope = the module's neighbours.
- **Size**: weight within ceiling; a five-behaviour version would fail validation and split into three Tasks.
- **Runs**: cheap-model Run 1 `length_stop` (reasoning burned the output); Run 2 on a stronger tier `passed`.
- **Validator output**: weight basis printed; gate-authoring cost included in estimate.
