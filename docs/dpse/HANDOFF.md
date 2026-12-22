# Formulation-to-solving handoff

What crosses from a formulated problem into the TaskSpec system, and what comes back.
Ticket: [07](issues/07-handoff-to-taskspec.md). Chapter: `V1.C19`.
TaskSpec side: [its map](../taskspec/map.md), base TaskSpec v1.1
([ticket 02](../taskspec/issues/02-what-a-taskspec-states.md)), one recursive WorkItem
([ticket 30](../taskspec/issues/30-level-set.md)), authoring and approval (its ticket 11, open).

---

## 1. The shape of the handoff

**A handoff record is a parent TaskSpec plus three fields.** It is not the dossier, and it is
not a parallel schema: where TaskSpec already states something, the record uses TaskSpec's own
field under TaskSpec's own name. Two lists that say the same thing drift, and nothing would
catch it.

| Field | Source | Holds |
|---|---|---|
| `outcome` | TaskSpec | One sentence, an observable condition, in the fixed vocabulary |
| `assets` | TaskSpec | Each named asset with its before-state and after-state |
| `base` | TaskSpec | Where the work starts; a described world-state where it is not code |
| `tests` | TaskSpec | The acceptance conditions, as scenarios. There is no second acceptance list |
| `boundary` | TaskSpec | Write scope and read scope, separately. This is the problem's extent |
| `dossier` | DPSE | An immutable pin to the dossier version this came from: `<id>@<sha256>` |
| `open_items` | DPSE | The blocking register (section 3) |
| `authority` | DPSE | `actor` and `at`: who authorised the crossing, and when |

**Closed schema.** Any other key fails validation, as TaskSpec rule 1 already requires.

Why only three additions: a study of seven real delegated failures found that a full
formulation layer does not earn its cost and a thin one does, and that the layer adds exactly
two things beyond TaskSpec v1.1 — an open-items register that blocks dispatch, and explicit
assumptions. `dossier` and `authority` are the third addition between them: provenance and a
return path, without which the record cannot be audited or answered.

---

## 2. What it becomes

The handoff produces **exactly one WorkItem, and it is never of type `task`**. Only `task` is
dispatched, so a formulated problem cannot reach an executor before someone splits it.
Decomposition, sizing and approval stay with TaskSpec (its ticket 11); DPSE neither splits nor
estimates.

---

## 3. Open items

The register that blocks. One list, three kinds, three states.

| Field | Values |
|---|---|
| `id` | unique within the record |
| `kind` | `gap`, `question`, `assumption` |
| `state` | `open`, `resolved`, `accepted` |
| `falsifier` | required when `kind` is `assumption`: the predicate or command that would show it false |

**While any item is `open`, no descendant WorkItem may start a Run.** Not the item's own
children: every descendant. This is the one mechanism the failure evidence shows earns its
cost, and the case it answers is a spec dispatched with its definitions still undecided.

`accepted` means a person with authority chose to proceed with it unresolved. It does not
block, and it stays on the record, so proceeding is a recorded act rather than an omission.

**Assumptions are not a separate field.** An assumption a before-state predicate can falsify
IS an asset before-state. Everything else is an open item of kind `assumption` with its
falsifier — including tool availability, the one the failure study found: falsifier "tool X
returns 0 on `--version` inside the executor's sandbox".

---

## 4. Constraints

TaskSpec has no constraint field, and inventing one would duplicate `tests` and `boundary`.
Each hard constraint therefore maps to an existing test scenario id or boundary entry id.

**A constraint that fits neither becomes an open item of kind `gap`, and so blocks.** It is
never dropped. A constraint like "do not contact the customer before Friday" is neither a test
nor a scope entry, and work stops until it is given one or explicitly accepted.

---

## 5. What returns upstream

A **return record**, raised when solving breaks the formulation. It cites the Run and the
dossier pin, and names the dossier items affected.

| `reason` | Means |
|---|---|
| `assumption_falsified` | A falsifier fired |
| `constraint_discovered` | A hard constraint appeared that the formulation did not hold |
| `outcome_unreachable` | The outcome cannot be reached as stated |
| `wrong_problem` | The formulation addresses the wrong problem |

Four reasons, closed. A return record marks the affected dossier items for reassessment; it
never deletes them, per the append-only rule. It is not a TaskSpec stop reason: `gate_failed`
cannot tell a false assumption from a bad implementation, which is why the channel exists.

---

## 6. Checks

Each is `<input> -> <verdict>`, computable from the input alone, per
[CHAPTER-DOD.md](CHAPTER-DOD.md).

| # | Check |
|---|---|
| 1 | record key set -> pass iff the keys are exactly the eight in section 1 |
| 2 | `dossier` value -> pass iff it matches `<id>@<64 hex chars>` |
| 3 | `authority` -> pass iff `actor` resolves in the actor registry and `at` parses as ISO-8601 |
| 4 | the WorkItem's `type` -> pass iff it is not `task` |
| 5 | every constraint's `maps_to` -> pass iff it equals an existing `tests[].id` or `boundary[].id` |
| 6 | constraints and `open_items` -> pass iff each constraint maps, or has an open item of kind `gap` carrying its id |
| 7 | every `open_items[i]` -> pass iff `state` and `kind` are in their enums and `id` is unique in the record |
| 8 | every item of kind `assumption` -> pass iff `falsifier` is a non-empty string naming a predicate or a command |
| 9 | record plus the pinned dossier -> pass iff every `open_items.id` exists in the dossier's register with the same state or a later one |
| 10 | count of items in state `open`, plus the descendant Run log -> pass iff no descendant has a Run while that count is above zero |
| 11 | `tests` and `base` -> pass iff the validator reports every test red at `base` (TaskSpec rule 2, reused unchanged) |
| 12 | return record -> pass iff `reason` is one of the four values and its `dossier` equals the original pin |

---

## 7. Known risk

Check 11 and the single-list decision both assume a parent WorkItem's `tests` may be
non-empty and red at its base. TaskSpec ticket 30 puts every level on the same schema, but
nothing yet says a parent-level test is meaningful. **If a parent's `tests` must be empty,
acceptance conditions need a home of their own and section 1 changes.** Raise it on TaskSpec
ticket 11, which owns authoring and approval.
