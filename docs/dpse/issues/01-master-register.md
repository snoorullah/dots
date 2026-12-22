Type: prototype
Status: resolved
Blocked by: —
Map: [DPSE map](../map.md)

## Question

What are all the volumes and all the chapters of the DPSE series?

The source planned six volumes but fixed chapter counts only for Volume I (15, later drifted).
Produce the master register: every volume and every chapter with a stable id, a one-line
scope, explicit exclusions, dependencies on other chapters, its status (planned, drafted,
reviewed, final), and which source concepts it absorbs, so no concept silently disappears.
Reconcile Volume I's drifted numbering. Mark chapters that the TaskSpec map already covers
(execution, validation, conformance) and chapters that belong with the work-intelligence map.

Deliver as a draft for the user to react to: `docs/dpse/REGISTER.md`.

## Resolution (2026-12-22)

Register: [REGISTER.md](../REGISTER.md). Walked with the user; all six open questions answered.

**68 active chapters over five volumes**, plus 11 parked. Volume I 19, II 16, III 11, IV 10,
VI 12. Section 10 of the register maps every old id to its new one, and section 11 records the
six answers.

1. **Numbering.** Renumber into reading order, once, now; ids permanent from this revision.
2. **Volume I size.** 19 chapters. The source's 15 was an estimate that had already drifted twice.
3. **Volumes III and IV.** Researched before deciding. They are different subjects (III is the
   thing executed and the evidence it leaves; IV is the actors and how they earn trust) but
   leaked at two seams. Re-split: blueprints merged with process, decision and case models
   (`V3.C04`); evaluation harnesses and experiments moved beside their only consumers
   (`V4.C06`, `V4.C07`); framing chapters moved into III. Ten Overlap-column claims were wrong
   and are corrected, and each cited TaskSpec ticket now says whether it is open. Most of
   Volume III's TaskSpec links point at open tickets, so "TaskSpec already builds it" was
   overstated. Research 04's thin-layer verdict is about formulation and does not license
   thinness here; the register no longer leans on it for III and IV.
4. **Volume V.** Researched before deciding. Test applied: a chapter belongs in DPSE only if
   its contract takes or produces a problem-formulation object, or is needed to formulate or
   solve a problem. One of fourteen passes (`V5.C14`, now `V1.C14`). Two are governance and
   moved to Volume VI (`V6.C05` identity and authorisation, `V6.C08` business audit), where
   Volume VI already depended on them. Eleven are parked with their ids and coverage entries,
   as the seed backlog for a work-intelligence map. That map does not exist, and its stated
   scope in TaskSpec ticket 28 is narrower than five of the parked chapters, so transferring
   them needs that destination widened or a third effort.
5. **Name.** Keep DPSE; `V1.C01` states the expansion. Question closed.
6. **Portfolio of problems.** New Volume I chapter `V1.C18`, representation only: shared
   assumptions across dossiers, duplicates, dependencies between problems, and what
   invalidating one assumption does to the others. Ranking and sequencing stay with TaskSpec
   hierarchy and priority.

Also resolved by this pass: the series name and the per-chapter example rule leave the
no-clean-home list. Still open, not blocking: whether `V4.C10` (intake, routing and work
classes) transfers to work-intelligence, and whether capture instruments (documents, meetings,
messages) are in scope at all. Ticket 07 is the natural place for the second.
