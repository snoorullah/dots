# Map: DPSE, deterministic problem formulation and solving

Label: wayfinder:map · Task: local:66ef65 (project dots) · Tracker: local markdown in `docs/dpse/`, branch `wayfinder/dpse`, one PR when the map closes

## Destination

A complete, work-agnostic DPSE specification series. First, a register of every volume and
every chapter, each with its scope, exclusions and dependencies. Then each chapter specified.
The series ends at a handoff contract that turns a formulated problem into a parent-level
TaskSpec (see the TaskSpec map, `docs/taskspec/map.md`).

## Notes

- Source: a long design conversation held elsewhere. The raw export, per-turn split, eight
  structured extracts and a synthesis live in the git-excluded `.scratch/taskspec/evidence/dpse/`
  of the main checkout. They may carry company specifics: nothing from them is copied here
  verbatim; everything here is restated in our own words and anonymised.
- **Work-agnostic.** DPSE covers any kind of work: software, IT and security operations,
  research, marketing, sales, accounts, personal admin. Software is one instance, never the
  default. Every chapter's examples MUST span at least three unlike kinds of work.
- **Order (user's call):** all volumes and all planned chapters are registered first, before
  any further chapter is written.
- **Chapter definition of done:** [CHAPTER-DOD.md](CHAPTER-DOD.md). Every chapter is written
  to it, and `reviewed` against it is the series' exit bar.
- The register ([REGISTER.md](REGISTER.md)) is the index of every volume and chapter. Ids are
  permanent from its 2026-12-22 revision; that revision renumbered once and records every change.
- Vocabulary is shared with the TaskSpec map: its `GLOSSARY.md` and register (ticket 07 there)
  govern; DPSE terms that collide (Task, Gate, Boundary, Run, Register, Ref) are renamed here.
- Settled TaskSpec decisions bind DPSE too: no ordinal arithmetic (TaskSpec 17), MUST and
  MUST NOT only (TaskSpec 29), tokens not money for planning (TaskSpec 08).
- Grilling tickets load grilling and domain-modeling; research tickets load research.
  Questions go through AskUserQuestion. One ticket per sitting, research excepted.

## Decisions so far

- Where DPSE lives: harvest its strongest ideas into the TaskSpec map, and carry the rest as
  this separate, work-agnostic map (user, 2026-12-22).
- [DPSE master register](issues/01-master-register.md): 68 chapters over five volumes, ids
  renumbered into reading order once; the name stays DPSE.
- [Chapter definition of done](issues/06-chapter-definition-of-done.md): a MUST needs an id, a
  concrete-input binary check and a written fixture, or it is demoted to rationale.
- [Formulation-to-solving handoff](issues/07-handoff-to-taskspec.md): a parent TaskSpec plus a
  dossier pin, a blocking open-items register and an authorisation; four typed return reasons.

## Added so far

- `docs/dpse/REGISTER.md`: the master register, with per-chapter scope, exclusions,
  dependencies, status, absorbed source concepts and TaskSpec overlap.
- Volume I gains problem portfolios (`V1.C18`, representation only) and problem intake and
  enterprise discovery (`V1.C14`); 19 chapters.
- Volumes III and IV re-split: III is the thing executed and its evidence (11), IV is the
  actors, their evaluation and the improvement loop (10).
- Volume VI gains identity and authorisation (`V6.C05`) and business audit (`V6.C08`); 12.
- A `parked` chapter status, a `pointer chapter` marker, and an open-or-settled marker on every
  TaskSpec ticket cited in the Overlap column.
- `docs/dpse/CHAPTER-DOD.md`: the exit bar, the five-heading skeleton, the requirement-id
  grammar, the five fixed work kinds and the capped structural-chapter exemption.
- `docs/dpse/GLOSSARY.md`: chapter, normative statement, named check, fixture, work kind,
  structural chapter, pointer chapter, parked chapter.
- `docs/dpse/HANDOFF.md`: the handoff record's eight fields, the non-dispatchable parent rule,
  the open-item states, the constraint mapping rule, the four return reasons and twelve checks.
- One script to write, not yet written: extract requirement ids from chapter text and fail on
  a duplicate or reused id, a MUST with no id, no check or no fixture, or a check containing a
  banned word.

## Not yet specified

All three patches that stood here have graduated into tickets: the minimal ontology, the
methodology object and the method bar, and the deterministic readiness verdict. What is left
is coarser than a ticket:

- **Writing the chapters.** This map carries execution, by the standing order that every
  volume and chapter is registered before any further chapter is written. 68 chapters are
  registered and 9 exist only as private-source drafts. Chapter work graduates a volume at a
  time, as the cross-cutting decisions above settle, rather than as 68 tickets charted now.
  Volume I is first, and `V1.C04` cannot start before the ontology ticket closes.
- **Serialisation.** Ticket 02 adopted two external vocabularies for their concepts, not for
  any particular encoding. Which wire format the contracts use is a later call, probably with
  `V6.C03`.

## Out of scope

- **Enterprise factory architecture** (eleven chapters, the former Volume V: ownership,
  integration, events, metrics, process mining, economics, reliability, worked threads). They
  take and produce no problem-formulation object, so they sit past this map's destination.
  Parked with their ids in [REGISTER.md](REGISTER.md) section 6 as the seed backlog for a
  work-intelligence map, which does not exist yet (TaskSpec ticket 28 is closed as out of scope).
- **Cross-problem ranking and sequencing.** TaskSpec hierarchy and priority own it; `V1.C18`
  keeps only the representation of how several problems relate.
- **Capture instruments.** How an utterance is collected from a document, a meeting or a
  mailbox is tooling. DPSE says what an utterance and an intake signal are (`V1.C04`,
  `V1.C14`); the instruments go with the parked work-intelligence material (ticket 07).
