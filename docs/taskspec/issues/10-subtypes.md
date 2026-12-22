Type: grilling
Status: resolved
Blocked by: 02, 06
Map: [TaskSpec map](../map.md)

## Question

How do TaskSpec subtypes work? The base TaskSpec, code subtypes (feature, fix and others) and three non-code subtypes (ops runbook, sales/marketing, personal admin). What may a subtype add, narrow or forbid? How are subtypes held in code, and how does a new subtype get added?

## Note from ticket 01 (2026-12-17)

The code atom is a function-sized outcome. The atom for each non-code subtype (ops runbook,
sales/marketing, personal admin) is **not** settled: decide it from research, discovery and
experimentation here, not by analogy to code. Watch for the base TaskSpec turning out to be
secretly code-shaped.

## Resolution (2026-12-23)

This ticket settles the **mechanism**. The field sets of the three non-code subtypes are not
settled here, on purpose: ticket 01 forbids deriving them by analogy to code, so they go to
research (ticket 34).

### 1. Two axes, not one

| Axis | Says | Registry | Settled by |
|---|---|---|---|
| `type` | which rung the item occupies (goal, sprint, task) | the type registry, with its allowed-parent table and depth cap; only `task` is dispatched | ticket 30 |
| `subtype` | what kind of work it is (code-feature, ops-runbook, ...) | the subtype registry, below | here |

The axes are orthogonal. A sales Goal decomposes into sales Tasks, and the two registries grow
independently. Ticket 08's phrase "the same schema as a different subtype" is superseded: a
Goal differs from a Task by `type`, not by `subtype`.

### 2. What a subtype may do: four verbs

| Verb | Means |
|---|---|
| **add** | declare a new field, required or optional |
| **require** | make a base optional field required |
| **forbid** | make a base optional field unusable |
| **narrow** | restrict a base field's domain: an enum subset, a tighter size ceiling, a subtype-specific clause template |

Never: remove a base required field, relax a ceiling, or widen a vocabulary. The invariant
from ticket 06 holds, so anything valid under a subtype stays valid under the base.

### 3. Local, required, exactly one

- **Local.** `subtype` is a property of the item alone and is never inherited. A parent of any
  kind may have children of any kind; the validator reports the mix of kinds under each
  parent. Real decomposition crosses kinds, and a kind that arrives by silence is the same
  defect the impact ceiling exists to prevent (ticket 09).
- **Required.** Every WorkItem declares one, so the schema stays closed. The registry carries
  `generic`, which adds and narrows nothing, for work that fits no kind yet. It is named,
  counted, and its share of open work is reported, exactly as `grounding: none` is.
- **Exactly one.** One subtype, like one parent and one outcome. Work that genuinely spans two
  kinds is the signal that it is two Tasks; the validator names the split as the remedy rather
  than merging two field sets.

### 4. One family level

A registry entry is either a **family** or a **leaf**.

- A leaf names exactly one family and composes with it by the same four verbs.
- Only leaves may appear on an item.
- Depth is capped at two: base, family, leaf.

Shared constraints ("base is a commit") live in one place, and there is no class hierarchy to
reason about.

### 5. The subtype registry

Its own machine-readable file, under the Register's discipline (ticket 07) because a subtype
is a schema and not a word:

- append-only; one entry per subtype with a stable id, family or leaf, status and who settled it;
- a changed meaning is a new entry, never an edit;
- Claude proposes, the user approves;
- every TaskSpec records the subtype-registry version it validated against.

### 6. Rendering does not vary by subtype

One deterministic renderer (ticket 06), one output shape. Subtype decides which fields exist
and how narrow they are, never the wording or the order, and registry entries carry no
template text. Research 24 requires that an experiment arm change one mechanism and not the
wording; a per-subtype template would make wording a variable.

### 7. Unknown subtype or unknown registry version: refuse

The validator refuses, matching ticket 09's refuse-over-defaulting. Ticket 06's fallback
guarantee serves readers and tools, not the gate: they may read an item against the base
schema, and MUST label that view as base-only.

### 8. Vocabulary: scoped words, one gate

A subtype may introduce words used only within it, **and the Register still owns them**. Every
word remains a Register entry and still passes propose-and-approve; the entry gains a `scope`:

| `scope` | Valid in |
|---|---|
| `global` | every controlled slot |
| a family id | that family's leaves |
| a leaf id | that leaf only |

The validator looks a word up with the item's subtype as context and names the scope when it
rejects one. One path into the language, one gate, one append-only file. This amends ticket
07, recorded there.

### 9. What ships now

| Entry | Kind | Content |
|---|---|---|
| `code` | family | base is a commit; assets are files; the gate is a runnable command |
| `code-feature` | leaf | under `code` |
| `code-fix` | leaf | under `code` |
| `generic` | leaf | adds and narrows nothing |
| `ops`, `sales`, `admin` | reserved family ids | no field sets; filled by ticket 34 |

The code atom is settled (a function-sized outcome, ticket 01), so its family and leaves can
be defined without guessing. Nothing is invented for the three non-code families: their atoms,
and therefore their field sets, come from evidence in [ticket 34](34-non-code-atoms.md).
