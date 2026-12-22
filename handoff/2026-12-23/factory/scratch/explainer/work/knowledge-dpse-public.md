# Knowledge note: DPSE (as published)

Source root: `/home/snoorullah/work/dots/.scratch/explainer/src/dpse/docs/dpse/` (call it `$D`). Files read in full: `map.md`, `REGISTER.md`, `CHAPTER-DOD.md`, `GLOSSARY.md`, `issues/01-07`, `research/02` to `05`, plus the pilot prompt and analysis output. The stale `docs/taskspec` copy under the DPSE tree was ignored. Items marked [inference] are mine.

---

## 1. Plain-language summary

DPSE stands for "deterministic problem formulation and solving" (`$D/map.md`, title line). It is a plan for a long specification series about one idea: **before you try to solve something, write down precisely what the problem is, what you know, what you are only assuming, and what you do not know.** Then check, by mechanical rules, whether you are ready to start.

Think of a doctor who orders tests and writes a clear diagnosis before prescribing, instead of grabbing the first remedy a patient asks for.

Key facts about the project as published:

1. It is **work-agnostic**. Software, IT and security operations, research, marketing, sales, accounts and personal admin are all equal instances; software is never the default (`map.md`, Notes).
2. It is **a map, not a finished book.** The published material is mostly a register (an index of 68 planned chapters), a quality bar for chapters, and four research studies. No chapter body is written yet; only a handful of statuses are "drafted-in-source" (private design conversation, 9 chapters), none is "reviewed" (`REGISTER.md` sections 1, 8).
3. It ends at a **handoff**: a formulated problem becomes a parent-level TaskSpec (the sibling series about contracts for units of work) (`map.md`, Destination).
4. Its own research cut its ambition: a failure study said a full formulation layer "does not earn its cost on this evidence; a thin one does" (`issues/04-failure-attribution.md`).

---

## 2. Concepts

### 2.1 The series, volumes and chapters

**Chapter.** Plain: one numbered part of the series. Precise: has a permanent id `V<volume>.C<nn>`, its own scope, exclusions, dependencies and status; the unit that is specified, reviewed and cited (`GLOSSARY.md`). Why: so no concept silently disappears and citations never drift. Analogy: a numbered statute section that keeps its number even if moved. Files: `GLOSSARY.md`, `REGISTER.md` section 1.

**The register.** Plain: the master table of everything planned. Precise: per chapter, scope, exclusions, dependencies, status, source concepts absorbed, and overlap with TaskSpec tickets (`REGISTER.md`). Why: the source design conversation planned 18 chapters, then 15, then a different order; the register freezes it. Analogy: a building's floor plan before any room is furnished. Also contains a coverage check mapping each source concept to a home chapter (section 9) and a full old-to-new id table (section 10).

**The six volumes** (68 active chapters; counts from `REGISTER.md` section 8):

| Vol | Theme | Chapters | One-line idea |
|---|---|---|---|
| I | Foundations of problem understanding and formulation | 19 | What a problem is, how to represent it, know what is known, assess readiness, hand off |
| II | Reasoning and solution discovery | 16 | Methods for finding solutions (contradiction resolution, concept expansion, enumeration, evolutionary search, solvers, trade-offs, robustness, value of information) |
| III | Executable process and its evidence | 11 | The thing executed and the record it leaves: state machines, checkers, execution records, failure, budgets, humans in the loop |
| IV | Executors, evaluation and improvement | 10 | Who does the work (human, script, service, model), how they are tested, how trust is earned, the improvement loop |
| V | Parked enterprise architecture | 0 active, 11 parked | Ownership, integration, events, metrics, process mining, economics; waiting for a "work-intelligence" map that does not exist |
| VI | Conformance, security and governance | 12 | Requirement language, schemas, identity, security, audit, adoption, limitations |

Why Volume V was parked: a chapter stays only if it takes or produces a problem-formulation object (claim, assumption, gap, dossier). One chapter passed and moved to Volume I (`V1.C14`); two became governance (`V6.C05`, `V6.C08`) (`REGISTER.md` section 6).

**Volume I chapter spine** (the part the series is mostly about): foundations (C01), nature of problems (C02), representation theory (C03), semantic ontology (C04), epistemology/evidence/uncertainty (C05), assumptions/hypotheses/unknowns (C06), identity-time-revision-justification (C07), extent and context (C08), stakeholders/values/authority (C09), objectives-requirements-constraints (C10), causality and contradictions (C11), feasibility and trade-offs (C12), discovery and reframing (C13), problem intake (C14), maturity and readiness (C15), formulation engine (C16), the problem dossier (C17), portfolios (C18), handoff (C19).

**Pointer chapter / parked chapter / structural chapter.** Pointer: a chapter that mostly says what it delegates to TaskSpec plus a remainder (e.g. the determinism contract `V3.C03`). Parked: kept on the books with ids intact but outside scope (the eleven Volume V ones). Structural: a chapter about the series' own machinery, allowed one worked example, only if listed in a list capped at ten (currently empty) (`GLOSSARY.md`, `CHAPTER-DOD.md` section 6).

**Renamed terms.** To avoid clashing with TaskSpec vocabulary DPSE says: unit of work (Task), check (Gate), extent (Boundary), attempt (Run), ledger (Register), pointer (Ref) (`REGISTER.md` section 1). Why: one meaning per word across two series.

### 2.2 The ideas the series intends to specify (from the register; chapters are mostly unwritten)

For each: plain explanation, why, analogy. All from `REGISTER.md` rows unless noted; the detailed theory lives only in the private source and is not published, so treat these as intentions.

1. **Understand before solving (`V1.C01`).** Determinism means a guarantee about the process, not about truth; a formulation is a hypothesis; evidence differs from assertion; uncertainty stays visible; the system may challenge the frame. Analogy: an engineer who surveys the site before ordering steel.
2. **Request is not the problem (`V1.C04`, `V1.C13`).** A stated request, a need, a symptom, a diagnosis and an intervention are different things. Why: people often hand over a solution disguised as a problem. Analogy: "give me a stronger painkiller" versus "why does my knee hurt".
3. **Proposition with roles (`V1.C04`).** One statement can be asserted, assumed, hypothesised or concluded; the statement is immutable, the role changes. Five independent dimensions per item: type, epistemic status, provenance, time, authority.
4. **Assumptions, unknowns, laundering (`V1.C06`).** Typed records with a lifecycle; "assumption laundering" is an assumption quietly treated as fact. A failed assumption means dependents are reassessed, never deleted.
5. **Identity, time, revision, justification (`V1.C07`).** Two time axes (when true in the world versus when we recorded it), append-only revision, justification as sets of supporting premises, invalidation that walks dependents, branches that reconcile.
6. **Extent (`V1.C08`).** Situation versus system versus problem versus scope; control versus influence versus observability. Analogy: drawing the property line before arguing about the fence.
7. **Stakeholders, values, authority (`V1.C09`).** Authority, power and legitimacy differ; nine kinds of disagreement; the user is the authority on values.
8. **Objectives to acceptance criteria (`V1.C10`).** Goal, requirement, hard and soft constraint, waiver; verification versus validation versus acceptance. Plain: "built it right", "built the right thing", "the owner signed off".
9. **Gap ledger and readiness (`V1.C15`).** Missing knowledge is ranked by decision impact, fewest high-value questions asked; readiness is a list of conditions per next operation, never one score (`REGISTER.md` coverage check).
10. **Model proposes, deterministic layer registers (`V1.C16`, `V3.C06`).** A language model may suggest units; only deterministic code records or authorises. Analogy: a clerk may draft, only the notary stamps.
11. **Problem dossier (`V1.C17`).** A versioned view that never overwrites; original statement preserved; alternative framings kept.
12. **Portfolios (`V1.C18`).** Representation only: shared assumptions across problems, duplicates, dependencies. Ranking belongs to TaskSpec.
13. **Handoff (`V1.C19`).** The contract between formulation and TaskSpec; ticket 07 (still open) will decide what crosses (`issues/07-handoff-to-taskspec.md`).
14. **Volume II methods.** TRIZ-style contradiction resolution, concept-knowledge theory, morphological grids with consistency pruning, quality-diversity search with an evaluator outside the generator, Pareto trade-offs, regret, value of information. Source names them; "nothing specifies them yet" (`map.md`, Not yet specified).
15. **Three separate states.** Lifecycle, epistemic and authorization state are kept apart (`V1.C07`, `V3.C05`).

### 2.3 Chapter definition of done (`CHAPTER-DOD.md`, `issues/06-...`)

**Normative statement.** Plain: a rule that binds. Precise: written with MUST or MUST NOT only, carries an id like `[DPSE-V1.C04-R007]`, a named check, and a fixture. Anything else is rationale.
**Named check.** Written `check: <input> -> <verdict>`; input is a concrete artifact, verdict is binary and computable from it alone. The words judgement, reviewer confirms, appropriate, reasonable, reads well are banned inside checks.
**Fixture.** One to three lines: the smallest passing or smallest failing case, written out.
**Why:** the private source "delivered requirements with no checker and tests with no inputs" (`CHAPTER-DOD.md` preamble). Analogy: a speed limit sign is only a rule if a radar can say yes or no for a given car.
**Requirement ids.** Chapter-scoped, zero-padded, append-only, never reused, frozen on allocation; a script (not yet written) extracts them and fails on duplicates or a MUST lacking id, check or fixture.
**Status ladder.** planned, drafted, reviewed, final (plus parked). **The series is done when every chapter is `reviewed`**, not `final`, because `final` (running checker for every check) is around 700 checkers.
**Skeleton.** Five headings: purpose and scope; objects and relations owned; normative statements; failure and edge cases; worked examples. "None, and why" required only for headings 2 and 4.
**Worked examples.** Five fixed work kinds: software and product change; IT and security operations; research and analysis; commercial work; personal admin. Each chapter needs at least two examples spanning at least two kinds, and **the first must not be software** (no exemption).

---

## 3. Research results

### 3.1 Prior-art mapping (`research/02-prior-art-mapping.md`)

Question: which parts of the private theory reinvent established work? Answer: most of it. Verdicts:

| Prior art | What it offers (plain) | Verdict |
|---|---|---|
| Provenance vocabulary (W3C PROV-O) | Standard words for who made or changed what | **Adopt** |
| Two-time database model (SQL:2011 valid vs recorded time) | Answer "what did we believe on date X about date Y" | **Adopt** |
| Dung's single attack relation | Conflicts between claims as one edge type | **Adopt** (idea) |
| Truth-maintenance systems (JTMS/ATMS) | Remember why each belief is held, retract dependents | **Adapt**: keep the justification record and a plain graph walk; drop the engine |
| IBIS (issue, position, argument) | Question, candidate answers, decision | **Adapt** |
| KAOS goal trees with obstacles | Goals refined down to requirements; "obstacle" = what could stop a goal | **Adapt** |
| Toulmin argument shape | Grounds plus the warrant linking them to the claim | **Adapt** |
| GRADE evidence rating | Named domains, up or downgrades, separate overall level | **Adapt** the shape only; own domains |
| QOC, DRL, i*, problem frames (catalogue), Cynefin | Various | **Reject** (borrow single ideas: criteria list; actor dependency; "requirements describe the world, not the machine") |

Ontology shrink estimate: about 48 source entity types to about 13 core types plus about 8 relations (supports, attacks, derives-from, depends-on, refines, attributed-to, answers, revises), a roughly 70 percent drop; explicitly an estimate, untested (section 3 of the file). Analogy: reorganising a hoard of labelled jars into a few shelves with tags.

**No prior art covers:** a deterministic readiness verdict; checkable decision-impact ranking of gaps; reproducible decomposition of natural language into typed units. These are the series' genuinely new problems. Caveat: several primaries were cited from memory (Doyle, Jackson, Toulmin etc.) and must be opened before being quoted.

### 3.2 Decomposition agreement pilot (`research/03-decomposition-agreement.md`, `issues/03-...`, `03-data/`)

Question: can a model split a plain request into typed units (goal, constraint, observation, assumption, proposed solution, causal claim, unknown, non-goal) the same way every time? If not, nothing downstream is deterministic.

Setup: 12 hand-written synthetic requests across 8 kinds (software, IT ops, security, research, marketing, sales, accounts, personal admin); one fixed prompt; local open-weight models run via a command-line tool; 336 calls, 0 parse failures, about 1 percent of spans unlocatable; stats by stdlib Python; intervals bootstrapped over requests not runs.

Numbers:

| Comparison | Span F1 | Type alpha |
|---|---|---|
| Same model, rerun (several temperatures including 1.0) | 0.98 to 1.00 | 0.95 to 0.99 |
| Different models | 0.80 to 0.92 | 0.81 to 0.92 |

Per type: `goal`, `constraint`, `observation` reliable. `assumption` borderline and overlaps `causal_claim` by definition ("I think X is the cause" is both). `unknown` unstable (confused with `observation`). `causal_claim`, `proposed_solution`, `non_goal` have only 1 to 4 distinct units each, so cannot be ranked.

Verdict (provisional): fixed prompt on a local model decomposes short requests reproducibly (supported on 12); swapping decomposer changes output (no); **agreement is not correctness** (a 7B model never emitted `causal_claim` in 60 runs, perfectly consistently). Ontology implications: stable core of goal/constraint/observation; make causal claim a relation or a flag on assumption; define `unknown` as a stated gap. Full experiment spec'd, not run: 60+ requests, human gold labels, three model families, prompt arms, gamma/alpha-U, a type counts as reliable when the lower interval bound of cross-model agreement is at least 0.85 on at least 30 units (section 8).

Analogy: two proofreaders marking the same page. Same proofreader twice agrees almost perfectly; two different proofreaders disagree on the ambiguous marks, and both can be wrong together.

### 3.3 Failure attribution (`research/04-failure-attribution.md`, `issues/04-...`)

Question: of seven failed delegated runs (documented in the TaskSpec series), did they fail because the problem was framed wrongly?

Method: one rater re-read the spec text for each run, gave each 100 points across causes. Judgment, not measurement.

Result over 700 points: mechanics (size, gate, tests) 40 percent; formulation 26 percent; infrastructure 18 percent; executor capability 16 percent. Within formulation (185 points): unstated assumption that proved false 65; unresolved unknown 45; missing constraint 40; wrong boundary 30; intervention-as-outcome 5; wrong problem 0.

Two runs were mainly formulation failures: Run 5 (definitions never decided, "see below", one term defined twice) and Run 7 (a precondition true only in the author's uncommitted working tree). A formulation layer plausibly prevents 5 of 7 and partly a sixth; TaskSpec v1.1 already prevents 3 and partly 4.

**Verdict: "a full layer does not earn its cost on this evidence; a thin one does."** Keep (a) an open-items register that blocks dispatch while anything is unresolved, and (b) machine-checked preconditions, sharing one mechanism with TaskSpec's before-state. Typed decomposition duplicates TaskSpec's size rules. No evidence either way for outcome-vs-intervention or wrong-problem checks.
Limits: n=7, one author, one day, one executor class, counterfactuals untested; selection bias (all seven were post-formulation handoffs, so "wrong problem" could not show up).
Analogy: a recipe that says "add spice, see below" and lists two different oven temperatures; a rule "cannot start cooking while any line is unresolved" would have stopped it.

### 3.4 External-claim verification (`research/05-verify-external-claims.md`)

Roughly 69 claims from the private source checked against primary sources: 47 true, 12 partly, 1 false (a process claim: the source said it had verified references when it had not), 9 unverifiable. Notable:
1. A pipeline-spec repo and a context-store repo both exist as described; the first is specs only, no code; the second has outgrown its "v1 non-goals".
2. A planning-benchmark result (35.56% vs 18.00%, +97.6%, violations 275 to 11) matches the paper but is self-reported and narrow (procedurally well-defined workflows only); do not use it as a general argument.
3. Judge flip rate: the extract said "11 to 14 percent, 11 trials"; reality is 13.6 percent mean, 11 trials for 95 percent agreement with a 50-trial verdict, from a small single-provider study. Rule: make trial count configurable and measure your own judges.
4. Event-envelope required fields are four, not six; the three-way failure split is the series' own convention, not a standard; two named frameworks ("COREX", an "identity layer") had no source and must not be cited; standards dates are in flux.
Analogy: a fact-checker's pass over a draft speech.

---

## 4. Key decisions and rejected alternatives

| Decision | Why | Rejected |
|---|---|---|
| Keep DPSE separate from TaskSpec, harvest its best ideas into TaskSpec (`map.md`) | One map per destination | Folding everything into TaskSpec |
| Register everything before writing any chapter (`map.md`) | Stop concepts vanishing | Write chapters as ideas arise |
| Renumber once into reading order, ids permanent after (`REGISTER.md` 11) | Source numbering drifted twice | Leave drift |
| Volume I grows to 19 chapters | Source's 15 was a drifting estimate | Force 15 |
| III and IV re-split (executed thing vs actors) | Seam leaks; evaluation sits beside its only consumers | Original cut |
| Volume V parked, not deleted | Not about problem objects; keep ids and coverage | Drop it; absorb it |
| Portfolio chapter is representation only | Ranking belongs to TaskSpec hierarchy and priority | Include ranking |
| Keep the name DPSE | Question closed | Rename |
| `reviewed` is the exit bar, not `final` | About 700 checkers is a different project | Require running checkers |
| Five headings, five work kinds, no hand-kept ledger | A subagent argued the smallest version that still reaches the destination; the user took the smaller option on all four counts (ten headings, three kinds, JSON ledger, `final`). The one thing kept in full: no MUST without concrete input and binary verdict (`issues/06`) | Ten headings, three kinds, ledger, `final` |
| Adopt vocabulary, not engines (PROV, two-time) | Interchange for free, no engine to maintain | Build a truth-maintenance engine |

---

## 5. Philosophical underpinnings

1. **Determinism is about process, not truth.** The system guarantees repeatable control, not correct beliefs (`REGISTER.md`, `V1.C01`, `V3.C03`).
2. **A formulation is a hypothesis.** It can be wrong and must be revisable without erasing history.
3. **Evidence is not assertion; uncertainty stays visible.** Unknowns are first-class objects.
4. **Never overwrite.** Append-only revision; originals and alternatives preserved; failed assumptions trigger reassessment, not deletion.
5. **Models propose, deterministic code registers.** Judgement lives with humans; the user is the authority on values.
6. **A rule without a checker is rhetoric.** The DoD's whole spine.
7. **Work-agnostic by construction.** First example must never be software.
8. **Reuse before inventing; admit evidence against yourself.** Prior-art ticket shrinks the ontology; failure ticket shrinks the layer.
9. **Honest limits.** Every research file carries a limits section; agreement is not correctness; "drafted does not mean complete".

---

## 6. Open questions and tensions

1. **Ambition vs evidence.** The register plans 68 chapters; the failure study says only a thin layer pays off (`REGISTER.md` vs `research/04-failure-attribution.md`). The study's own selection-bias note says the unmeasured parts (outcome-vs-intervention, wrong problem) are untested, not useless. [inference] The register has not been revised to reflect the verdict.
2. **Ontology size disagreement.** Source 42 to 50 types; prior art says about 13; the pilot used 8 and found two of them overlapping (`map.md` "minimal ontology"; `research/02` section 3; `research/03` section 2). All three are estimates or pilots; none final.
3. **Readiness has no checker.** "Sufficient understanding?" is unmechanised, and prior art offers nothing (`map.md`; `research/02` section 4).
4. **Pilot weakness.** Twelve synthetic, cue-rich requests, one writer who also wrote the type definitions, one model family, no human gold labels (`research/03` section 7).
5. **Handoff ticket still open** (`issues/07-...`, status open, blocked by 01 and 04). The destination of the whole series is not yet specified.
6. **Counts are soft.** Issue 05 says "about 69 claim rows" yet notes many standard-book references were triaged and not counted individually (`research/05` section 5).
7. **Economics conflict.** Parked `V5.C11` wants business value and cost attribution; TaskSpec settled "tokens, never money" (`REGISTER.md` section 6).
8. **Work-intelligence map does not exist**, and its stated scope is narrower than the parked list; `V4.C10` flagged as possible transfer; capture instruments undecided (`REGISTER.md` sections 6, 9, 11).
9. **Many cited TaskSpec tickets are still open**, so "TaskSpec already builds it" is a plan, not a fact (`REGISTER.md` section 4).
10. **Checker script unwritten**; structural-chapter list empty.
11. **Unread primaries** in the prior-art note (cited from memory) and an inferred DOI.
12. **Reliance on one local model family** for the agreement pilot; cross-family disagreement likely underestimated.

---

## 7. Visual ideas

1. **Atlas of volumes.** Six stacked bands, chapter tiles in reading order; click a tile to see scope, exclusions, dependencies as arrows; parked Volume V greyed with a "no home yet" tag; filter by status.
2. **Jars to shelves.** Animated: 48 labelled entity-type jars drift into 13 shelf slots; each collapse shows which prior-art construct absorbed it. Slider for "adopt / adapt / reject" colouring.
3. **Proofreader agreement widget.** Pick a request; see spans highlighted by run 1, run 2 and a different model; toggle same-model vs cross-model; per-type bars with "too few units" greyed out; a toggle "stable but wrong" showing the model that never emits `causal_claim`.
4. **700-point failure waterfall.** Seven columns (Runs 1 to 7) stacked by cause; hover for the quoted symptom paraphrase; slider re-counts "oversize" as wrong boundary to show the sensitivity result.
5. **MUST checker game.** Show candidate rules; user must write `check: input -> verdict`; red/green as banned words appear or the verdict is not binary; demote to rationale.
6. **Claim-verification board.** Cards flip true/partly/false/unverifiable, with the 11-14% vs 13.6% card showing the correction.
7. **Readiness as a checklist, not a score.** Per next operation, a set of conditions lighting up; moving "next operation" changes which light matters.

---

## 8. Worked examples

**8.1 Non-software: moving house abroad (personal admin).**
Request: "I'm moving abroad in August; I need a checklist and no early-termination fees." Decomposition (illustrative, following the pilot's types): goal = relocate by August; constraint = no early-termination fees; unknown = whether the passport is valid long enough; assumption = utilities can be cancelled with notice. Apply the failure-study lessons: the passport expiry is an open item that blocks "book flights" (open-items register); "lease can be ended without fee" is a precondition to check before acting (machine-checked precondition analogue). Reframing: the real problem may be "arrive with documents and contracts settled", not a checklist. Readiness is per next operation: ready to cancel utilities, not ready to book flights. The pilot's own request set contains this scenario (`research/03-data/requests.json`, Q11).

**8.2 Non-software: stalled sales contracts (commercial).**
Three large prospects stall at contract; "no discount below the floor" is a hard, non-compensable constraint; "stalled because of price" is an assumption that is also a causal claim, the exact overlap the pilot flagged. Formulation keeps both framings alive (price versus legal friction) as competing positions until evidence arrives.

**8.3 Software: a delegated task that failed (Run 5 style).**
A spec asks for a metrics dictionary but a rate is defined twice with different code sets and one line says "see below". The executor burns its token budget reconciling it and writes nothing. With an open-items register that blocks dispatch while any "unknown" or "see below" remains, the author is forced to decide the definitions first. Contrast Run 7: "the registration line already exists" was true only in the author's uncommitted tree; a precondition checked against the commit the executor receives would have failed before dispatch (`research/04` sections 2 and 6).

**8.4 Software: crash after a release.**
"App crashes on launch for some users since last release; suspect a new library" (pilot Q01). Observation: crashes on launch, some users, since release. Assumption/causal claim: the library is the cause. Unknown: which devices. Proposed solution may follow ("roll back"). A formulation view keeps the causal guess visibly unproven and asks the cheapest discriminating question first (which devices), rather than trusting the stated cause.
