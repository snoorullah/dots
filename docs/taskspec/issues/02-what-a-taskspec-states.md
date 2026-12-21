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
