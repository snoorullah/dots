Type: grilling
Status: resolved
Blocked by: 01, 20
Map: [TaskSpec map](../map.md)

## Question

How does the fixed vocabulary work? Each word has exactly one meaning everywhere and no word can stand in for another. Where does the vocabulary live, how does it grow, how does the validator enforce it, and what happens to a TaskSpec that uses an unknown word?

Starting point: ASD-STE100 Simplified Technical English (see ticket 20 for its peers in other fields).

## Resolution (2026-12-21)

### What the vocabulary governs

The **controlled slots** only: the outcome sentence, each asset's before-state and
after-state, and the test scenarios. Identifiers (paths, symbol names, ids) live in typed
slots and are exempt by construction, so the register never has to hold a file name.

### The register

One machine-readable register is the source of truth. Every entry carries a stable id, the
term, its class, exactly one definition, its status, and the ticket or approval that settled
it. `GLOSSARY.md` is generated from the domain-term subset; it is no longer hand-written.

- **One register, two classes.** Domain terms (Task, Run, Asset, Base) and approved words
  (verbs, state words) are entries of different class in the same file. One uniqueness check
  covers both, so an approved word can never collide with a domain term.
- **One term, one meaning, everywhere.** No subtype-scoped senses, no aliases. A second sense
  needs a second term.
- **Append-only.** An entry is never edited in place: a changed meaning is a new entry and
  the old one is marked superseded. Every TaskSpec records the register version it validated
  against, so an old Run stays reproducible and a re-validation shows exactly what moved.

### Sentence form

| Slot | Form |
|---|---|
| outcome | one free sentence, approved words only |
| asset before/after state | fixed clause template |
| test scenario | fixed clause template, EARS-shaped (`WHEN <trigger>, <asset> MUST <observable>`) |

**Obligation verbs: `MUST` and `MUST NOT` only.** A TaskSpec is a contract whose every
clause is checked; a Run cannot fail for ignoring a `SHOULD`, so the word would only mislead.
Whether the rest of RFC 2119 can be made verifiable is a research question: ticket 29.

### Enforcement and growth

- **Fail, and name the replacement.** An unapproved word fails validation. A registered
  not-approved word returns `not approved, use X` (the ASD-STE100 pattern). An unknown word
  returns how to propose it.
- **Two surfaces, one implementation.** The validator is the verdict, callable on authoring,
  before dispatch and in CI. An editor-time check gives feedback while writing and MUST call
  the same validator rather than reimplementing it.
- **Growth is human-gated.** A rejected spec may carry a proposal: term, definition, and why
  no approved word fits. Claude proposes, the user approves or substitutes, the register
  records who approved it and when. Research 20 found human-gated coinage in every controlled
  language that stayed coherent.

### Seeding

Harvest every content word from the 20 bench task specs and the 7 failed specs of
2026-12-14, rank by frequency, and classify each as approved (one definition) or
not-approved (with its replacement). The seed then reflects the work actually done here, and
the vague words that cost the failed Runs are banned by name.

> Research 14 found a gap this ticket must answer for: the closed schema checks fields, not
> sentences, and all of "see below", a mid-spec redefinition and inline self-doubt pass it
> today. The clause templates plus the approved-word check are what close it.

## Amendment: change classes (DPSE harvest, user 2026-12-22)

Every register change carries one class, and the class decides what must be re-checked:

| Class | Example | Effect on existing TaskSpecs |
|---|---|---|
| additive | new word, new template | none |
| refinement | clearer definition, same meaning | none |
| deprecation | word retired, replacement named | validator warns, names the replacement |
| semantic | meaning changes | forbidden on an existing id: add a new id and deprecate the old |
| breaking | template slots change | every TaskSpec using it MUST be re-validated |

This keeps the register append-only in meaning, not only in rows: no edit may change what an
already-approved spec said.


## Amendment: approved words carry a scope (2026-12-23)

Approved by the user while resolving [ticket 10](10-subtypes.md). A subtype may introduce words
used only within it, and the Register keeps owning them: there is no second path into the
language.

Every word is still a Register entry and still passes propose-and-approve. The entry gains one
field:

| `scope` | The word is valid in |
|---|---|
| `global` | every controlled slot |
| a subtype family id | that family's leaves |
| a subtype leaf id | that leaf only |

Consequences:

1. The validator looks a word up with the item's subtype as context, and when it rejects one it
   names the scope that excluded it, alongside the replacement the entry gives.
2. The subtype registry only ever **cites** Register ids. It never defines a word.
3. Two subtypes cannot quietly claim the same term: a scoped entry is visible in the one
   append-only file, with its scope stated.
4. `GLOSSARY.md` is generated from domain-term entries as before; a scoped word is shown with
   the subtype it belongs to.
