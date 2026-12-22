Type: grilling
Status: resolved
Blocked by: 01
Map: [TaskSpec map](../map.md)

## Question

What must every TaskSpec state, whatever its subtype? The base field set: outcome, starting and terminal states, Task-level tests, scope and boundary (files, projects, functions touched or added), limits, what it needs from a human, estimates, the reference slot (shape only), tracker links. Which fields are required, which optional, and what each one means.

## Note from ticket 01 (2026-12-17)

Whether **steps** belong in the contract is deferred to experiment, not argument. Three
arms to test: no steps (executor plans its own), non-binding hints, binding steps. Property 7
(what, never how) argues for none; cheap-model failure modes may argue otherwise.

## Resolution (2026-12-21)

### The base TaskSpec, v1

Required fields. The set itself is a starting point, to be confirmed by experiment.

| Field | Holds | Notes |
|---|---|---|
| `id` | Task id plus spec hash | hash of the canonical serialisation is canonical; a human revision number rides alongside |
| `parent` | exactly one named, resolving parent | validity rule from ticket 01 |
| `outcome` | one sentence of intent, in the fixed vocabulary | for a human; never code |
| `assets` | each named asset with its before-state and after-state | the structured half of the outcome |
| `base` | where the work starts | commit for code; a described world-state otherwise |
| `tests` | the Task-level scenarios | stated in the spec; the runner is pointed at, not inlined |
| `boundary` | write scope and read scope, separately | assets must be a subset of the write scope |
| `size` | executor-independent ceilings | max assets, max diff lines |

Optional: `human_needs`, a typed list of blocking human acts, each with a kind (approve,
supply a secret, act in the physical world, decide) and when it blocks (before, during, at
the gate). A Task carrying a mid-run human act may not be dispatched unattended.

### Rules

1. **Closed schema.** An unknown field fails validation. Subtypes add fields by declaring
   them (ticket 10), never by improvising.
2. **Red before green.** The named base is part of validity: the Task-level tests must FAIL
   there. A spec whose tests already pass is rejected as a no-op. `model-bench validate`
   already does this for bench tasks.
3. **Estimates are derived, never authored.** Cost, time and human-effort estimates are the
   validator's output. The spec states only limits, which are decisions. This keeps
   unverifiable claims out of the contract and lets estimates improve as run data grows.
4. **Limits split by executor-dependence.** Size ceilings are spec content, because
   "smallest complete unit" is part of the contract. Token, wall-time and turn budgets are
   set per Run by whoever dispatches it.
5. **Write scope is not read scope.** A Task reads far more than it writes, and forbidden
   paths (the gate script, the tests) are not assets.

### Deferred

| Question | Goes to |
|---|---|
| Are assets and reference slots one mechanism? Which reference-management tools exist, and how is drift maintained? | ticket 27 (new, research) |
| Where tracker links live, across ERP, Linear, GitHub, taskwarrior, herdr, email and Slack | ticket 28 (new, research) |
| Whether steps belong in the contract | experiment arm, from ticket 01 |

## Note from research 14 (2026-12-21)

**A missing slot: definitions.** One failed Run looped because it needed a formula the spec
never gave. "What, never how" does not forbid this: a formula is a definition, not a
procedure. Candidate ninth field, to be tested rather than assumed.

**Reference slot settled by ticket 27:** one `ref` type (kind, locator, immutable pin) in two
lists. `refs` is read-only; `assets` is a ref plus a before-pin plus an after-state predicate.
A ref may not appear in both.

## Amendment: base TaskSpec v1.1 (2026-12-21)

Research 14's four load-bearing gaps, folded into the design. The user approved folding them
in; each one changes a field or a rule rather than sitting as a note.

### Field change: `size` gains a second ceiling

`size` now carries two kinds of ceiling, because output volume did not predict failure on its
own.

| Ceiling | Measures | Why |
|---|---|---|
| output | assets touched, diff lines | the original v1 ceiling |
| specification weight | test scenarios, MUST clauses, distinct behaviours | a 2-file, ~25-rule spec passes every output ceiling and still failed |

A TaskSpec over either ceiling fails validation. Which numbers the ceilings take is ticket
05's question; that both exist is settled here.

### Rule change: rule 2 strengthened, red at base is not enough

A gate must do three things, not one. `model-bench validate` does the first two today.

1. **Fail at the base.** No vacuous spec.
2. **Pass with the reference.** The gate is satisfiable.
3. **Fail against a stub.** An implementation that returns a constant, or does nothing but
   satisfy the signature, must NOT pass. A `grep` gate is red at base and green on a stub, so
   it proves nothing.

A gate must also dry-run inside the executor's own sandbox. A gate the executor cannot run is
an invalid gate, not a failed Run.

### New rule 6: the author writes the gate, never the executor

A TaskSpec may not name, as one of its own assets, the tests that form its gate. Five of the
seven failed specs did, which let the executor define its own success. The gate is written
before the work, by someone who does not write the implementation.

Consequence, stated because it is a real cost and not a free win: test authoring moves to the
expensive tier. Where that cost is large, the tests are their own Task with their own
TaskSpec, and the implementation Task declares the gate as a read-only ref. Estimating this
is ticket 05's job; the validator's estimate MUST include gate-authoring cost, not only
execution cost.

### New rule 7: a Run records typed budgets and a typed stop reason

Budgets stay on the Run (rule 4), but Run-level totals could not express what actually killed
four attempts: a single turn that was almost entirely reasoning. A Run therefore carries
per-request caps, not only totals:

- output cap and reasoning cap per request, as well as the total token budget;
- a wall-clock ceiling that may differ per lane, because both timeouts were the local lane
  doing work the cloud lane handles;
- a **typed** stop reason: `passed`, `gate_failed`, `cost_cap`, `time_cap`, `length_stop`,
  `no_change`, `refused`, `infra_error`. Never free text. The runner collapsed three distinct
  causes into one string, which is why the acceptance test for the validator could not be
  checked mechanically.

Per-lane ceilings are a real tension with rule 4's "size is executor-independent": the
ceiling lives on the Run, the size lives on the spec, and ticket 26 tests whether that split
survives contact with cheap tiers.

## Note from the DPSE harvest (2026-12-22)

`outcome` is a state, never an intervention: see ticket 13's DPSE note for the check.

