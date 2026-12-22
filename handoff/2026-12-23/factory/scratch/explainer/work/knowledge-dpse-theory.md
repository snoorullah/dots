# Knowledge note: DPSE theory (problem understanding before solving)

Area: the upstream theory of DPSE (a "deterministic problem-solving engine"), read from the private background.
Source root (private, read-only): `/home/snoorullah/work/dots/.scratch/taskspec/evidence/dpse/`
Abbreviations for paths below: `SYN` = `SYNTHESIS.md`; `EX-A`..`EX-H` = `extract-A-turns-01-03.md`, `extract-B-turns-04-07.md`, `extract-C-turns-08-09.md`, `extract-D-turns-10-12.md`, `extract-E-turns-13-15.md`, `extract-F-vol1-ch01-03.md`, `extract-G-vol1-ch04-06.md`, `extract-H-vol1-ch07-09.md` (all in that folder). Public-side restatements: `PUB` = `/home/snoorullah/work/dots/.scratch/explainer/src/dpse/docs/dpse/` (`map.md`, `GLOSSARY.md`, `research/02-prior-art-mapping.md`, `research/03-decomposition-agreement.md`, `research/04-failure-attribution.md`).
Coverage note: the extracts total about 880 KB. I read `SYN`, the defined-terms, models, methods, decisions, open-questions and weaknesses sections of EX-A..EX-H, and the short raw turns 26-27. EX-D (the factory and enterprise turns) I read only for its map and its link to this area; it belongs to another note.

---

## 1. Plain-language summary

Most failed work fails before anyone starts working. Someone asks for a thing, the asker assumed a cause, picked a fix, and left out a constraint. A team (or an AI) then builds the fix perfectly and the real problem stays.

DPSE theory starts from that. Its first half, called here the **formulation engine** (PUFE), refuses to solve a request until it has worked out what is actually being asked. It splits a request into kinds of statement: a goal, a measurement, a guess about cause, a proposed fix, a limit. It records where each came from, how well it is established, when it applies, and who has the right to say it. It keeps rival readings of the problem alive side by side. It lists what is not known and ranks those gaps by how much they could change the decision. Only when the picture is "ready for the next step" does it hand over.

Its second half (the **method atlas**) is a shelf of known tools for finding solutions: TRIZ, C-K, morphological analysis, quality-diversity search, Pareto analysis, value of information. The source names them and says what each is for. It specifies none of them in depth.

Its guiding line: **an AI may propose, but a plain deterministic layer must register, check and gate.** [SYN section 2, item 5]

The honest verdict from the project's own review: the ideas are strong, the mechanism is thin. Many requirements cannot be checked. The vocabulary ballooned to 42-50 entity types. Much of it restates older academic work. [SYN section 3; PUB research/02-prior-art-mapping.md]

---

## 2. Concepts (name, plain meaning, precise definition, why, analogy, source)

### 2.1 The formulation engine (PUFE)
- **Plain:** a front desk that interrogates the request before any work is assigned.
- **Precise:** a subsystem that turns "an unstructured human expression into a structured, evidence-aware, ambiguity-resolved and sufficiently validated problem representation", and that challenges the original framing when a better problem may exist. Central question: what should we actually be solving, and what must we know first? It is explicitly *not* a text parser and *not* one giant prompt returning JSON.
- **Why:** a wrong frame makes everything downstream pointless, however deterministic. "The frame is the ceiling." [EX-A section 4.51, section 7, T2-CL-N10]
- **Analogy:** a doctor who takes a history and orders tests before writing a prescription, rather than dispensing the pill the patient asked for.
- **Where:** EX-A (turn 3), EX-F (T16 section 5.1), `SYN` section 1.

### 2.2 The request is not the problem
- **Plain:** what you ask for, what you need, what you observe, what you think caused it, and what you propose are five different things.
- **Precise:** the theory separates request, need, desired outcome, current situation, symptom, diagnosis, proposed intervention and formulation as distinct objects. A proposed solution is never inherited as a requirement. It is a hypothesis unless an authorised mandate says otherwise.
- **Why:** people routinely state a fix as if it were the goal. The source lists seven ways a user can be wrong (misunderstands own problem, right want but wrong cause, committed to a solution unexamined, and so on). [EX-A section 4.45; EX-F section 4.1; EX-H Ch 9 "means-ends"]
- **Analogy:** "I need a bigger hammer" when the real aim is "hang this picture". A picture hook may do.
- **Source:** `SYN` section 2 item 1; EX-A turn 3; EX-F T16 section 4.1.

### 2.3 Problem Representation Theory (PRT)
- **Plain:** the rulebook for how the system writes down its understanding so it can later be questioned and corrected.
- **Precise:** "the theory of how DPSE constructs, questions, maintains and validates its understanding of a problem". A representation is a purpose-dependent, evidence-linked, bounded, revisable model. It is not the situation itself. Seven capabilities: construct, keep semantic integrity, manage evidence status, manage perspectives, compose models, evaluate adequacy, evolve over time. [EX-B turn 5; EX-F T18 sections 3.2, 3.10]
- **Why:** the system reasons over descriptions of reality, never reality. Descriptions drop qualifiers, promote guesses to facts, and go stale.
- **Analogy:** a map. Useful for a trip, never the territory, and it needs a date and a legend.
- **Five layers:** source, meaning, situation model, problem model, task-specific models. [EX-F section 4.11]

### 2.4 The five independent dimensions (meaning, truth, provenance, time, authority)
- **Plain:** every statement carries five separate labels that must never be merged into one score.
- **Precise:** (1) semantic type, what kind of thing it is; (2) epistemic status, what is known or believed about it; (3) provenance, where it came from; (4) temporal validity, when it applies; (5) authority, who has the right to assert or approve it. "Never collapsed into one classification or confidence score." [EX-G section 4.1, Ch 4 section 4.1.2]
- **Why:** each can change without touching the others. A legal rule keeps its type when its evidence is disputed; a source does not change because the claim is later refuted.
- **Analogy:** a library book card: genre, review rating, publisher, edition year, and the library's right to lend it. A bad review does not turn a novel into a cookbook.
- **Caveat:** the source's own tables mix status values with workflow states, so the axes are not fully independent in practice. [EX-F section 10 item 8]

### 2.5 Propositions and roles (immutable content, changing uses)
- **Plain:** a statement's content is fixed; "claim", "assumption", "hypothesis" and "conclusion" are jobs it is given, not different kinds of statement.
- **Precise:** a proposition is a structured truth-apt content item. An assertion is an act of someone expressing a stance on it. A hypothesis is an investigative role. An assumption is a contextual use (provisionally relied on for a stated purpose). A conclusion is a proposition produced by traceable reasoning. A fact is "adequately established within a declared scope". One proposition can hold several roles at once. [EX-B turn 7 preface; EX-C section 2.5; EX-G section 2a]
- **Why:** the first drafts used four mutually exclusive categories, which broke when the same sentence ("the database causes the lag") was a guess for one person, a premise in a proposal and a conclusion in a report.
- **Analogy:** a person is one person, yet is employee, parent and volunteer in different rooms.

### 2.6 Evidence, claims and "no truth by attachment"
- **Plain:** attaching a document to a claim does not make it true; the evidence itself must be assessed for this claim.
- **Precise:** evidence is claim-relative. Quality has several parts (relevance, reliability, validity, accuracy, completeness, independence, timeliness, applicability) and is kept as a vector. Evidence can support, undermine, contradict, narrow scope, set a condition, leave unresolved, or be irrelevant. "Missing evidence is not falsity": the default is the open world, so unrecorded means unknown, not false. [EX-G section 4.10; EX-F section 2 "open-world default"]
- **Analogy:** a witness statement versus a CCTV clip; both are evidence, neither is a verdict, and two witnesses who heard it from one person count once.

### 2.7 Assumptions, unknowns and gaps
- **Plain:** an assumption is something leaned on without proof; an unknown is a known hole; a gap is a hole that matters.
- **Precise:** an assumption must be explicit, scoped, owned, have a failure consequence and an expiry or review trigger. Unknowns come as known unknowns, suspected unknowns and unknown unknowns. A **gap register** classes each gap as *blocking* (prevents valid formulation), *material* (could change the choice) or *optional*. Gaps drive inquiry: ask the fewest, highest-value questions. A rough ranking aid multiplies impact, uncertainty and dependency, divided by cost to investigate; the source calls it a heuristic, not a measurement. [EX-A section 4.49; EX-G sections 4.7-4.8; `SYN` item 7]
- **Why:** hidden assumptions are where plans die. The worst case is **assumption laundering**: an engineer's "probably the bottleneck" becomes a plan's "is the bottleneck" and then a budget line. [EX-G section 4.13]
- **Analogy:** a pre-flight checklist that also lists the weather you are guessing at, who guessed it, and when to re-check.

### 2.8 Competing formulations
- **Plain:** keep several candidate versions of "what the problem is" alive, compare them, and never overwrite the original request.
- **Precise:** a formulation is a hypothesis about what to investigate or change, not a definition of reality. Alternatives stay recorded with their rationale and evidence. Comparison uses ten criteria (fit to intent, explanatory adequacy, evidence support, assumption burden, scope, stakeholder coverage, constraint fit, residual uncertainty, cost of being wrong, investigation cost), deliberately *not* collapsed to one score. Five reframing moves: root cause, objective, mechanism, boundary, opportunity. [EX-B section 4.15; EX-A section 4.50]
- **Why:** committing early to one reading is the commonest source of wrong problems.
- **Analogy:** a detective keeping several suspects on the board until the evidence separates them.

### 2.9 Readiness (a checklist, never a score)
- **Plain:** "ready" means ready for a *specific next step*, judged on several conditions at once.
- **Precise:** outcomes are Blocked, Conditional (proceed with named open risks travelling downstream) or Ready. Dimensions include intent, scope, constraints, evidence, assumptions, gaps, contradictions, causality, alternatives, success criteria, traceability. A single readiness number was rejected. [EX-A section 4.56; EX-B section 4.11; `SYN` item 8]
- **Why:** exploring ideas needs far less certainty than an irreversible change.
- **Analogy:** a ladder check differs for changing a bulb and for roofing a house.

### 2.10 Verification vs validation vs acceptance
- **Precise:** verification asks "did we do what was specified?"; validation asks "does the result meet the real need?"; acceptance asks "has an authorised party formally decided to take it?". They are three separate statuses and must not be merged. Acceptance is a *decision*; evidence informs it but does not make it. Done implementing is not outcome achieved. [EX-H section 2 Ch 9; `SYN` item 6]
- **Analogy:** a builder confirms the wall matches the drawing (verification); the family confirms the house suits them (validation); the owner signs the handover (acceptance).

### 2.11 Revisions, invalidation and time
- **Plain:** history is append-only. When a premise fails, everything built on it is flagged "reassess", not deleted.
- **Precise:** revisions are immutable. Dependencies are typed; justifications have AND-within, OR-across support sets. Impact states: unaffected, review required, stale, invalidated, revalidation required, revalidated, superseded. Time is *bitemporal*: when something was true in the world versus when the system learned it. A change-impact procedure walks only declared dependencies and bounds the walk. [EX-C sections 4.7-4.9; `SYN` item 4]
- **Why:** it lets you ask "what did we believe on Tuesday, and which conclusions rested on the wrong number?"
- **Analogy:** an accountant who corrects a ledger with a new entry, never an eraser, and can tell you which reports used the bad entry.

### 2.12 The deterministic shell around a probabilistic core
- **Precise:** "deterministic" is narrowed to control: the same recorded input, state and rules give the same gate decisions. Interpretation of natural language stays probabilistic; the engine registers, validates against schema, assigns identity, tracks versions and gates. A model's proposal (for example a suspected contradiction) is recorded as provisional until a human or an investigation confirms it. [EX-F section 4.20; EX-E section 7.1; `SYN` item 5]
- **Analogy:** a creative writer works at a desk; a notary stamps only what meets the form.

### 2.13 The method atlas (Volume II shelf)
Named, positioned, **not specified**. [EX-A section 6; `SYN` section 1 (Vol II "method names only")]
| Method | One-line meaning | Role claimed |
|---|---|---|
| TRIZ | resolve a contradiction with a library of inventive patterns | generator of ideas, "not an oracle" |
| C-K theory | grow the set of what counts as a possible solution by moving between what is known and what is only conceivable | concept expansion; described as a theory, with no procedure given |
| Morphological analysis | list design dimensions, options each, prune incompatible combinations | enumerate the design space; explosion risk |
| Quality-diversity (MAP-Elites style) | keep an archive of different good solutions, not one winner | avoid collapsing to one idea |
| Pareto analysis | drop options beaten on every measure; show the rest | present trade-offs instead of a single score |
| Value of information | is learning more worth its cost before deciding | choose the next question; formulas given, inputs rarely available |
Supporting: Cynefin-style regime check, theory of constraints, minimax regret, constraint slack, reversibility. Rule: weighted-sum scores are views over the frontier, never the decision. [EX-A section 4.23]

---

## 3. Key decisions and rationale

| # | Decision | Rationale | Rejected alternative |
|---|---|---|---|
| 1 | Understand before solving; formulation is its own upstream layer | wrong frame voids everything | start from the request and generate solutions |
| 2 | Proposition fixed, roles changeable | one sentence plays many roles | four exclusive types (claim/evidence/assumption/conclusion) |
| 3 | Five independent dimensions, no composite score | each moves independently | one confidence number; one truth flag |
| 4 | Readiness relative to next operation, as a profile | needs differ by risk | single score; single maturity ladder |
| 5 | Keep the original request and all rival formulations | no silent rewrite | overwrite with the "better" reading |
| 6 | Append-only history; invalidate, never delete | preserve what was once believed | edit in place |
| 7 | Dependency-driven reassessment, bounded | candidates may survive a changed premise | invalidate everything reachable |
| 8 | Open-world default | enterprise facts are incomplete | closed-world (absent means false) |
| 9 | Three separate statuses: verified, validated, accepted | different questions, different authorities | one "done" flag |
| 10 | Theory and vocabulary first; no framework yet | premature architecture | build an orchestration framework immediately |
| 11 | Methods stay later; PRT before method atlas | need a sound foundation | start with TRIZ and the rest |
Source: EX-A section 7, EX-B section 7, EX-C section 7, EX-F section 7, EX-H section 7.

---

## 4. Philosophical underpinnings

1. **Representation is not reality.** The system reasons over models and must say so. [EX-F T18 3.1]
2. **Meaning is not truth.** Saying something clearly does not make it correct: "We must not confuse specificity with truth." [EX-A T3]
3. **Humility is a feature.** "Insufficient", "sources disagree", "unknown" are valid outputs, never failures. [EX-G section 5.13]
4. **Authority is separate from correctness.** Approval is not proof; power is not authority. [EX-H Ch 8]
5. **Plurality without forced consensus.** Stakeholders keep their own views. No averaged values, no manufactured agreement.
6. **Process guarantees, not outcome guarantees.** Reproducible control over a creative, uncertain core. [EX-F T16 3.3]
7. **The model is a proposer, never an authority.** Generation and judgment are separated; a candidate cannot certify itself. [EX-A T1-N4, N13]
8. **Honest status.** Draft theory is labelled draft; unresolved questions are kept, not hardened.

---

## 5. Open questions, tensions and contradictions

1. **"Deterministic" has no mechanism.** Used in at least four senses; it retreats each time to "reproducible control record". The sufficiency and readiness gates have no checker. [`SYN` section 3 item 1; EX-A section 10.1; EX-F section 10 item 3]
2. **Step 1 reliability is unproven in the source.** Splitting free text into typed units is the unmechanised core. The later pilot found the same model rerun is very stable (type agreement alpha about 0.95-0.99) but different models agree less (about 0.81-0.92); causal-claim vs assumption is the weak boundary. [PUB research/03-decomposition-agreement.md] (pilot, 12 requests; the note calls it "not a verdict").
3. **Bloat and drift.** 42-50 entity types, six or more status vocabularies with no mapping, plan silently changed from 18 to 15 chapters, requirement ids reused with different text. [`SYN` item 2; EX-F section 0]
4. **No oracles.** Roughly 100 requirements and 58 tests with no inputs or expected outputs; the five-domain ontology test was proposed, never run; examples are software-heavy. [`SYN` item 3; EX-H section 10]
5. **Lifecycles are lists of states, not state machines.** Hypothesis lifecycle is defined twice (9 states, then a split 7+7 model) and never formally retracted. [EX-C section 2.7, section 10 item 3]
6. **Epistemic assessment is load-bearing and undefined.** No value scale or evaluation rule. [EX-C section 10 item 5]
7. **Hard checks are undefined:** "material", evidence independence, semantic loss, "same meaning" for identity. [EX-C section 10 items 10-12]
8. **Conflicts with settled TaskSpec choices:** a priority formula that multiplies ordinal quantities (TaskSpec forbids ordinal arithmetic); SHOULD/MAY wording (TaskSpec allows only MUST / MUST NOT); money values (TaskSpec uses tokens). [`SYN` item 5; PUB map.md "Notes"]
9. **Readiness vs open world.** If unmentioned things stay "unknown", positive completeness is never declared; how readiness is ever declared is unspecified. [inference] [EX-F section 10 item 13]
10. **Circularity.** Deciding how much problem-modelling is enough needs a model of the user's value, which is what modelling is meant to elicit. [inference] [EX-A section 10.4 item 22]
11. **Prior art overlap.** The later mapping found most of PRT restates 40-50 years of existing work; estimated shrink from about 48 types to about 13. Only three things lack prior art: a deterministic readiness verdict, a checkable gap-ranking rule, and reproducible decomposition. [PUB research/02-prior-art-mapping.md]
12. **Does formulation earn its cost?** Of seven failed delegate runs, two were mainly formulation failures, three more had 20-25 percent. Evidence supports "a thin check, not a heavy layer". [PUB research/04-failure-attribution.md]
13. **External claims unverified**, e.g. a quoted benchmark improvement, a judge-flip-rate study, and several citations carried as opaque handles. [EX-A section 9]

---

## 6. Visual ideas

1. **The frame ceiling:** a column of floors (request, need, outcome, cause, fix) with a ceiling bar labelled "the frame". Dragging the ceiling down shows the solution quality cap.
2. **Request unpacker:** click a sentence ("We need X because Y is slow and traffic will grow"); it splits into tiles coloured by role (goal, measurement, cause guess, proposed fix, limit). Each tile shows five dial labels.
3. **Five-dial card:** a statement card with five independent sliders (meaning, truth, source, time, authority). Changing truth leaves the others put. A toggle "collapse to one score" shows lost information.
4. **Role chips on a fixed proposition:** one sentence; tap "assumption", "hypothesis", "conclusion" chips to move it between rooms while the text is unchanged.
5. **Assumption laundering strip:** four panels (a hunch, a doc, a proposal, a budget) where the "probably" word fades; a reset button restores it.
6. **Rival formulations board:** three problem statements with evidence pins; adding a piece of evidence reweights nothing numerically but shows which formulations lose support.
7. **Gap ranking game:** drag gaps; a bar shows "could this change the decision?" Blocking gaps lock the Next button.
8. **Readiness lamps:** a panel of lamps that light per condition; a dropdown for "next step" (explore / experiment / irreversible) changes which lamps are required.
9. **Ripple on invalidation:** a dependency graph; knock out a premise and watch dependents turn amber ("reassess") not red ("deleted"); show the survivor with a second support path.
10. **Three-lock gate:** verification, validation and acceptance as three locks on one door; unlocking one does not open the others.
11. **Time slider (bitemporal):** two timelines, "happened" and "learned"; scrub the second to see past beliefs.
12. **Method shelf:** six drawers (TRIZ, C-K, morphological, quality-diversity, Pareto, VOI), each opening to a one-line job, a "when not to use", and a "specified yet? no" tag.

---

## 7. Worked-example material

### 7.1 Non-software: the rising household bill
- Request: "Our energy bill is huge; we should buy solar panels."
- Unpacked: goal (lower bill, unquantified), measurement claim (bill is "huge", baseline unknown), proposed fix (panels), hidden cause guess (usage is mostly daytime), limit (a budget stated vaguely), time (is the house to be sold in two years?).
- Rival formulations: reduce consumption; shift usage to cheaper hours; change tariff; generate power. Panels are one hypothesis, not the requirement.
- Gaps: where the energy goes (blocking: could change the whole fix); roof orientation (material); panel brand (optional).
- Readiness: ready to *explore* quotes; not ready to *sign a loan*.
- Verification vs validation vs acceptance: installer confirms the system matches the quote; the household checks the bill actually fell; the owner signs off the invoice.
- Laundering risk: "might be the old fridge" becoming "the fridge is the cause".
- Invalidation: the meter reading was misread; the fridge story and what depended on it go to "reassess", not deleted.

### 7.2 Software: a web page that feels slow
- Request: "Replace the database; the checkout page is slow."
- Unpacked: observation (page slow, since when? measured how?), cause guess (database), proposed fix (replace), missing success criterion.
- Rivals: database is the cause; end-to-end delay including network and third-party calls; cost-to-serve; wrong measurement.
- Most discriminating next step (not the one gathering most data): a trace that separates query time from network time.
- Gap classes: cause of delay (blocking), traffic forecast (material).
- After the trace: if the database is cleared, every plan resting on it is flagged "reassess"; plans for caching survive because they had a second support path.
(Both adapted from the source's own recurring "slow system and a proposed fix" pattern, restated generically. [EX-G section 4.4; EX-A section 4.53])

---
## 8. What to say in one breath
DPSE's theory is a disciplined way of refusing to answer too soon: split the ask, label each piece five ways, keep rival problem statements alive, rank what you do not know by its power to change the decision, hand over only when ready for the *next specific step*, and let a plain layer, not the model, register and gate. Its weakness, by its own review, is that most of this is still principle without a checker.
