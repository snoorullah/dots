# Extract F: DPSE Volume I, baseline + Chapters 2-3 (turns 16-19)

Source slice: `turn-16.md` (Volume I baseline, contains the Chapter 1 material), `turn-17.md` (Chapter 2),
`turn-18.md` (Chapter 3), `turn-19.md` (chapter plan / "what is next"). PRIVATE. Do not commit.

Marking: [inference] = my own reading, not in the text.

---

## 0. Numbering drift (read this first)

The text calls the same chapters different things in different turns. This is the most important
bookkeeping fact of the slice.

### 0.1 Plan in turn 16 (section 7, "Planned chapter structure"): 18 chapters

| # | Title as given in turn 16 |
|---|---|
| 1 | Purpose, scope and foundational principles |
| 2 | A theory of problems |
| 3 | Problem Representation Theory |
| 4 | Semantic ontology |
| 5 | Epistemology and evidence |
| 6 | Context and boundary discovery |
| 7 | Intent, objectives and value models |
| 8 | Constraints and requirements |
| 9 | Assumptions, unknowns and contradictions |
| 10 | Causal and dependency models |
| 11 | Stakeholders and competing perspectives |
| 12 | Problem reframing |
| 13 | Problem maturity and readiness |
| 14 | The Problem Dossier |
| 15 | PUFE operational lifecycle |
| 16 | Integration with the wider DPSE |
| 17 | Verification and conformance |
| 18 | Open research questions |

### 0.2 Plan in turn 19: 15 chapters (3 "completed", 12 "remaining")

| # | Title/subject as given in turn 19 | Status per turn 19 |
|---|---|---|
| 1 | "The Nature of Problems" | claimed done |
| 2 | "Problem Representation Theory (PRT)" | claimed done |
| 3 | "Problem Representation Theory: Foundations and Principles" | claimed done |
| 4 | Semantic Ontology (claims, observations, facts, requirements, objectives, constraints, decisions, relationships) | next |
| 5 | Epistemology, Evidence and Uncertainty | |
| 6 | Assumptions, Hypotheses and Unknowns | |
| 7 | Causality, Dependencies and Contradictions | |
| 8 | Objectives, Values and Success Criteria | |
| 9 | Constraints, Feasibility and Trade-offs | |
| 10 | Problem Boundaries, Context and Stakeholders | |
| 11 | Problem Discovery, Diagnosis and Reframing | |
| 12 | Problem Maturity, Readiness and Clarification | |
| 13 | PUFE, Problem Understanding & Formulation Engine | |
| 14 | Problem Dossier: Structure, Lifecycle and Versioning | |
| 15 | PUFE-DPSE Interface and Problem Handoff | |

### 0.3 What the chapters actually call themselves

| Chapter header in the text | Turn |
|---|---|
| "Volume I - Chapter 2 / A Theory of Problems" | 17 |
| "Volume I - Chapter 3 / Problem Representation Theory (PRT)" | 18 |
| No standalone "Chapter 1" document exists. Its content is Part I "Foundations" sections 1-3 of the baseline document, plus sections 4-6 (conceptual model, PUFE/PRT, requirements) | 16 |
| Turn 16 closes by saying "develop Chapter 2 - A Theory of Problems"; turn 17 closes "The next chapter is Chapter 3 - PRT"; turn 18 closes "Chapter 4 - Semantic Ontology" | 16, 17, 18 |

### 0.4 Drift findings

1. **Turn 19 misreports the completed chapters.** It lists three completed chapters
   ("The Nature of Problems", "PRT", "PRT: Foundations and Principles") and then says "PRT is the
   subject of Chapter 3, not two separate chapters." So its own list double counts PRT and
   renames Ch1 and Ch2. The real record is Ch1 = baseline/foundations (turn 16), Ch2 = "A Theory
   of Problems" (turn 17), Ch3 = PRT (turn 18). Turn 19 never gives Ch1 or Ch2 their real titles.
2. **The plan was silently rewritten from 18 to 15 chapters** between turn 16 and turn 19, with
   no decision recorded. Chapters 4 and 5 survive with minor retitling; from 6 onward the lists
   diverge:

   | Turn 16 plan | Turn 19 plan |
   |---|---|
   | 6 Context and boundary discovery | 6 Assumptions, Hypotheses and Unknowns |
   | 7 Intent, objectives and value models | 7 Causality, Dependencies and Contradictions |
   | 8 Constraints and requirements | 8 Objectives, Values and Success Criteria |
   | 9 Assumptions, unknowns and contradictions | 9 Constraints, Feasibility and Trade-offs |
   | 10 Causal and dependency models | 10 Problem Boundaries, Context and Stakeholders |
   | 11 Stakeholders and competing perspectives | 11 Problem Discovery, Diagnosis and Reframing |
   | 12 Problem reframing | 12 Problem Maturity, Readiness and Clarification |
   | 13 Problem maturity and readiness | 13 PUFE engine |
   | 14 The Problem Dossier | 14 Problem Dossier |
   | 15 PUFE operational lifecycle | 15 PUFE-DPSE Interface and Handoff |
   | 16 Integration with the wider DPSE | (merged into 15) |
   | 17 Verification and conformance | (dropped from Vol I) |
   | 18 Open research questions | (dropped from Vol I) |

   Dropped or merged in turn 19: a standalone Verification and conformance chapter; a standalone
   Open research questions chapter; Problem reframing as its own chapter (folded into 11 with
   discovery and diagnosis). Added in turn 19 that turn 16 lacked: "Feasibility and Trade-offs"
   and "Clarification" as chapter subjects; "Problem Discovery, Diagnosis" as a chapter.
3. **Forward references inside Ch2/Ch3 point at the turn-16 numbering and are now stale** under
   the turn-19 plan:
   - Ch2 2.3.4: "stakeholder and authority model will be developed in Chapter 11". Turn 16: ch11 = stakeholders (match). Turn 19: stakeholders are in ch10 (mismatch).
   - Ch2 2.8.2: boundary types "proposed for further formalization in Chapter 6". Turn 16: ch6 = context/boundary (match). Turn 19: ch6 = assumptions/hypotheses/unknowns (mismatch).
   - Ch2 2.4.2: "Methodology selection will be addressed in Volume II" (consistent with turn 19 Vol II).
   - Ch3 3.3.1: "semantic taxonomy ... Chapter 4, epistemic model in Chapter 5" (consistent in both plans).
4. **Requirement-id collisions.**
   - `PRT-REQ-001` is defined three times: turn 16 sec 2 example ("problem representation MUST distinguish asserted information from verified evidence, inference, hypothesis and unknown"), turn 16 sec 6.2 ("MUST distinguish assertions, observations, evidence, assumptions, hypotheses, inferences and unknowns"), and turn 18 ("MUST preserve the distinction between source information and derived representations"). Three different obligations, one id. Turn 18's 3.12 says "Their final wording, dependencies and conformance tests will be reconciled when the volume is consolidated", so the collision is acknowledged only implicitly.
   - `PUFE-REQ-001` appears twice in turn 16 with different text (sec 2 example: preserve the original statement; sec 6.1: identify requests, needs, outcomes ... as distinct semantic objects).
   - `PD-REQ-001` in sec 2 example is "every authoritative Problem Dossier version MUST be identifiable and traceable"; in sec 6.5 `PD-REQ-001` is "The Problem Dossier MUST be versioned".
   - Ch3's PRT-REQ-001..023 overwrite the turn-16 PRT-REQ-001..004 numbering (turn 16 sec 6.2 PRT-REQ-001..004 are about evidence/uncertainty; ch3 PRT-REQ-006 etc. cover other topics).
5. **Document-title drift.** Turn 16 title: "Foundations of Deterministic Problem Solving and Problem Representation". Turn 19: "Foundations of Deterministic Problem Solving". Expansion of DPSE: turn 16 says "Deterministic Problem-Solving Engine", "retained provisionally", and open decision 1 asks whether the name should even stay.
6. **Count drift.** Turn 19: "15 chapters planned; 3 completed; 12 remaining", and no total for Vol II-VI ("I don't want to invent a total").
7. **Part/Chapter conflation.** Turn 16 uses "Part I-IV" and "sections 1-9"; turn 17/18 use "Chapter N" with sections N.x. Chapter 1 never gets a "1.x" numbering; its sections are 1-3 of the baseline.

---

## 1. Section map

### Turn 16: Volume I baseline (DPSE-VOL-I v0.1 "Foundational Specification Baseline")

- Header block (id DPSE-VOL-I, Version 0.1, Status proposed, normative language RFC-style, Scope, Supersedes none)
- Document status and interpretation
- Part I - Foundations
  - 1 Purpose and scope: 1.1 Purpose; 1.2 The central architectural proposition; 1.3 The problem-solving boundary; 1.4 Scope of Volume I
  - 2 Normative conventions
  - 3 Foundational principles: 3.1 Understanding precedes solving; 3.2 Formulation is a hypothesis; 3.3 Determinism applies to process guarantees, not universal truth; 3.4 Evidence is distinct from assertion; 3.5 Uncertainty must remain visible; 3.6 The system must be capable of challenging the framing; 3.7 Solution discovery is not equivalent to optimization
- Part II - Conceptual model
  - 4 What constitutes a problem: 4.1 A request is not necessarily a problem; 4.2 A provisional formal model; 4.3 Problems may be discovered, not just supplied; 4.4 Nested and interconnected
  - 5 Problem understanding and formulation architecture: 5.1 PUFE; 5.2 PRT; 5.3 Relationship between PUFE and PRT; 5.4 PUFE is iterative
- Part III - Initial requirements baseline
  - 6 Foundational requirements: 6.1 Input and interpretation; 6.2 Evidence and uncertainty; 6.3 Formulation and reframing; 6.4 Readiness and hand-off; 6.5 Evolution and traceability
- Part IV - Volume I structure and research agenda
  - 7 Planned chapter structure (18 chapters)
  - 8 Initial open design decisions (10)
  - 9 Completion criteria for Volume I
- Closing chat text: "How we should develop it" (chapter-by-chapter, consolidate to downloadable doc only after chapters have substance)

### Turn 17: Chapter 2 - A Theory of Problems (Draft 0.1)

- Central proposition (problem definition blockquote)
- 2.1 The problem is not always a pre-existing, well-defined object; 2.1.1 Condition versus problem; 2.1.2 A problem is relational
- 2.2 A proposed general definition of a problem; 2.2.1 Recognition is not validation
- 2.3 The anatomy of a problem (six dimensions): 2.3.1 Context and environment; 2.3.2 Observed or asserted situation; 2.3.3 Purpose, values, standards; 2.3.4 Actors and stakeholders; 2.3.5 Knowledge state; 2.3.6 Interpretation and formulation
- 2.4 A taxonomy of problem situations (8 types); 2.4.1 Why not exclusive; 2.4.2 Classification must not determine methodology
- 2.5 Well-structured, ill-structured and wicked problems; 2.5.1-2.5.5
- 2.6 Problems, messes and systems of problems; 2.6.1 Example; 2.6.2 The problem system; 2.6.3 Local optimization; 2.6.4 Problem hierarchy
- 2.7 Discovery, definition and solving; 2.7.1-2.7.4
- 2.8 Boundaries and premature closure; 2.8.1-2.8.4
- 2.9 Ownership, authority, legitimacy; 2.9.1-2.9.3
- 2.10 A formal conceptual model for DPSE; 2.10.1-2.10.6
- 2.11 Implications for DPSE architecture; 2.11.1-2.11.3
- 2.12 Normative requirements consolidated
- 2.13 Verification and acceptance criteria
- 2.14 Research foundations and further reading
- 2.15 Chapter conclusion; Architectural decisions carried forward

### Turn 18: Chapter 3 - Problem Representation Theory (Draft 0.1)

- Central proposition (representation definition blockquote)
- 3.1 The representation problem; 3.1.1 DPSE does not operate on reality; 3.1.2 Selective; 3.1.3 Introduces risk
- 3.2 The nature of a problem representation; 3.2.1 Definition; 3.2.2 Representation is not description; 3.2.3 Layered (5 layers); 3.2.4 Source layer recoverable
- 3.3 Meaning versus truth; 3.3.1 Two independent axes; 3.3.2 Epistemic status is not confidence; 3.3.3 Open-world knowledge
- 3.4 Multiple perspectives; 3.4.1-3.4.4
- 3.5 Fidelity and transformation; 3.5.1 Transformation classes; 3.5.2 Fidelity multidimensional; 3.5.3 Lossless/lossy; 3.5.4 Derived must not overwrite source
- 3.6 Adequacy: fit for purpose; 3.6.1-3.6.4
- 3.7 Multiple models, not one; 3.7.1-3.7.5
- 3.8 Representation change and evolution; 3.8.1-3.8.4
- 3.9 Quality and failure modes (10 failure modes); 3.9.1-3.9.10
- 3.10 A proposed PRT architecture (7 capabilities); 3.10.1-3.10.8
- 3.11 Deterministic and probabilistic responsibilities; 3.11.1; 3.11.2
- 3.12 Normative requirements consolidated
- 3.13 Verification and conformance tests; 3.13.1 Additional adversarial tests
- 3.14 Research foundations and further reading
- 3.15 Open research questions; 3.15.1 Representation Integrity hypothesis
- 3.16 Chapter conclusion; What comes next (Ch4 teaser)

### Turn 19: Chapter plan response (see section 0)

---

## 2. Defined terms

| Term | Definition (quoted or closely paraphrased) | Source |
|---|---|---|
| DPSE | "Deterministic Problem-Solving Engine", retained provisionally; expansion open. "Deterministic" MUST NOT mean every output or real-world outcome is predictable. Defined as a "general-purpose problem-solving system capable of investigating, understanding, formulating, exploring, validating and comparing solutions" | T16 status, 1.1 |
| PUFE | Problem Understanding and Formulation Engine: "the proposed subsystem responsible for establishing and maintaining a structured understanding of a problem before and during downstream solution work." Central question: "What should we actually be solving, and what must we know before we can responsibly solve it?" Not a natural-language parser. | T16 5.1 |
| PRT | Problem Representation Theory: "the proposed theoretical foundation governing how DPSE constructs, evaluates, questions and evolves its representation of a problem." "PRT provides the conceptual rules. PUFE operationalizes those rules." | T16 5.2 |
| Problem Dossier | The authoritative, versioned representation produced by PUFE; its logical model and lifecycle are not yet defined in this slice | T16 (used throughout) |
| DPSE Problem Intelligence Engine | Downstream engine that receives hand-off from PUFE. Named in the mermaid in 5.3, never defined in the slice | T16 5.3 |
| Problem (Ch1 working notion) | "A condition, gap, risk, conflict or opportunity requiring investigation or intervention." | T16 4.1 table |
| Problem (Ch2 definition 1, central proposition) | "A situation, perceived or established, in which some condition, relationship, possibility or uncertainty warrants investigation or intervention relative to an identified purpose, value or standard." | T17 intro |
| Problem (Ch2 definition 2, section 2.2) | "A context-dependent situation, condition, relationship, risk, conflict, opportunity or uncertainty that an identified actor or decision process has reason to investigate or influence relative to one or more purposes, values, expectations or standards." Eight stated properties (does not require full understanding, single cause, agreed outcome, known solution space, single correct answer; permits discovery from observations; accommodates conflicting interpretations; permits concluding the original problem was mis-framed or needs no intervention) | T17 2.2 |
| Request | What the user explicitly asks the system to do | T16 4.1 |
| Need | Underlying reason, desire or deficiency motivating the request | T16 4.1 |
| Desired outcome | Condition the requester wants to achieve | T16 4.1 |
| Current situation | Observed or asserted state of the relevant environment | T16 4.1 |
| Symptom | Observable condition that may indicate an underlying problem | T16 4.1 |
| Diagnosis | Explanation of why the situation exists | T16 4.1 |
| Proposed intervention | Suggested action or mechanism for changing the situation | T16 4.1 |
| Problem formulation (T16) | "A structured representation of the problem to be investigated or solved." | T16 4.1 |
| Problem Formulation (T17) | "A structured, purpose-dependent interpretation of a situation that identifies" condition/opportunity, affected entities, purposes/standards, boundaries, evidence and assumptions, unknowns and competing interpretations, desired direction of change or investigation | T17 2.10.3 |
| Problem tuple P (T16) | P = (C, S, G, R, K, E, U, B, T): context; situation; goals; requirements and constraints; knowledge and established claims; evidence; uncertainty and unknowns; boundaries; temporal conditions. "Proposed conceptual model, not yet a final implementation schema." | T16 4.2 |
| Problem recognition function | f(C,A,V,X,K): C observed/asserted condition, A actor/affected entity, V value/purpose/standard, X context and consequences, K knowledge/evidence. "Not a numerical scoring function." | T17 2.1.2 |
| Problem Instance tuple PI (T17) | PI = (S, P, F, O, C, E, A, U, R, V): situation model; problem perceptions; candidate and accepted formulations; objectives/values/standards; context and boundaries; evidence and observations; assumptions and hypotheses; unknowns and uncertainty; relationships, dependencies, contradictions; version and provenance | T17 2.10.6 |
| Request-driven entry / Discovery-driven entry | Two entry modes. Request-driven: a person or system supplies statement, question, requirement or intervention. Discovery-driven: the system identifies a potential problem/opportunity from observations, evidence, process behaviour, operational data or prior knowledge. "An observation is a signal, not yet a complete problem diagnosis." | T16 4.3 |
| World-condition layer | Conditions, events, relationships, behaviours, possibilities that may exist independent of recognition | T17 2.1.1 |
| Problem-construction layer | The interpretation through which an actor identifies aspects of conditions as problematic relative to a purpose/standard/interest/value | T17 2.1.1 |
| Reported / Recognized / Substantiated / Diagnosed / Formulated / Accepted / Decision-ready | Seven problem states. Reported: someone described it. Recognized: system identified a potentially problematic situation. Substantiated: evidence supports existence of the condition. Diagnosed: explanatory hypotheses investigated. Formulated: structured definition constructed. Accepted: an authorized actor accepts the formulation for a stated purpose. Decision-ready: representation adequate for a specified decision or activity. "Not necessarily sequential maturity levels." | T17 2.2.1 |
| Deficiency / Design / Diagnostic / Conflict / Risk / Opportunity / Structural-systemic / Knowledge-and-uncertainty problems | Eight problem-situation types (see 4.5). Multi-label. | T17 2.4 |
| Well-structured / ill-structured / wicked | See 4.6. Structure is multidimensional, evolving. | T17 2.5 |
| Mess | Ackoff: interconnected conditions producing dissatisfaction, as opposed to isolated difficulties | T17 2.6 |
| Problem System | "A set of problem instances connected through relationships such as shared causes, common objectives, resource competition, causal influence, dependency, conflict, containment, feedback, common stakeholders, shared interventions." Not a strict tree; one problem may have several parents. | T17 2.6.2 |
| Situation | "A representation of relevant conditions, events, entities, relationships and context." Does not imply anything is problematic | T17 2.10.1 |
| Problem Perception | "An actor's interpretation that some aspect of a situation warrants attention." An attributed interpretation, not an objective conclusion | T17 2.10.2 |
| Problem Instance | "The identifiable, versioned object maintained by DPSE across discovery, formulation, investigation and downstream work." Contains situations, perceptions, formulations, evidence, assumptions, constraints/objectives, causal hypotheses, decision/acceptance records, links to related instances | T17 2.10.4 |
| Situation model vs Problem model | Situation model: what is happening, entities, observed relationships, evidence. Problem model: why some aspects warrant attention, whose purposes, under which assumptions and boundaries. MUST NOT be collapsed. | T17 2.11.1 |
| Formulation relations | derived-from, refines, reframes, supersedes, contradicts, partially overlaps, shares objectives with | T17 2.11.2 |
| Closure outcomes | Resolved against specified acceptance criteria; mitigated; accepted as residual risk; deferred; superseded by revised formulation; abandoned because intervention unjustified; inconclusive; reopened | T17 2.11.3 |
| Boundary types (8) | physical, technical, organizational, functional, temporal, economic, stakeholder, knowledge | T17 2.8.2 |
| Problem Representation | "A structured, purpose-dependent model of a problem situation that records the relevant entities, conditions, relationships, interpretations, objectives, boundaries, evidence, assumptions and uncertainties required for a specified class of inquiry or decision." Eight properties: structured, purpose-dependent, traceable, epistemically differentiated, bounded, revisable, interpretable, evaluable | T18 3.2.1 |
| Representation (T18 central proposition) | "A purpose-dependent, evidence-linked, explicitly bounded and revisable model of a situation and its interpretation. It is not the situation itself, and it must never be mistaken for complete knowledge of that situation." | T18 intro |
| Semantic classification | "What kind of thing is this statement expressing?" | T18 3.3 |
| Epistemic assessment | "What is its knowledge status, and what supports it?" | T18 3.3 |
| Open-world default | "If the system does not have sufficient information to establish a proposition or its negation, the proposition remains unknown." Closed-world MAY be used only within explicit, scoped, traceable bounded computations | T18 3.3.3 |
| Lossless / lossy transformation | Lossless: relevant source info recoverable without material semantic loss. Lossy: removes information intentionally or not; not inherently wrong; must record scope and discarded information | T18 3.5.3 |
| Canonical identity, not canonical interpretation | Stable identity for entities/claims/requirements/evidence/formulations, without forcing a single interpretation; two stakeholders share a process identity but keep separate interpretations | T18 3.7.3 |
| Shared semantic foundation | Common semantic object layer from which task-specific representations are projected | T18 3.7.2 |
| Representation Integrity | PROPOSED core PRT invariant: for every material element, system can show meaning, origin, how interpreted/derived, supporting evidence, assumptions depended on, which perspectives accept/dispute, where and when it applies, which downstream artifacts depend on it, what changes would invalidate it. "Stronger than ordinary data provenance." "Not an established external standard." | T18 3.15.1 |
| Deterministic representation contract | For same declared input artifacts, schema version, transformation spec and execution environment, deterministic representation ops MUST produce reproducible results; probabilistic interpretation MUST record execution metadata; MUST distinguish reproducibility of the execution record from reproducibility of stochastic output | T18 3.11.2 |
| Three document categories | Established foundations; Proposed DPSE requirements; Open research questions | T16 status |
| Keyword PROPOSED / OPEN | Extra normative markers: PROPOSED = design under consideration; OPEN = unresolved question | T16 sec 2 |

### 2.1 Terms defined twice, or inconsistently

1. **"Problem"** has three formulations (T16 4.1 table, T17 intro, T17 2.2). They differ: T16 "requiring investigation or intervention"; T17 intro "warrants investigation or intervention relative to an identified purpose..."; T17 2.2 adds "identified actor or decision process has reason to". T17 2.2 is labelled "provisionally". No statement says which supersedes.
2. **"Problem formulation"**: T16 "structured representation of the problem"; T17 "structured, purpose-dependent interpretation of a situation". Representation vs interpretation. T18 then defines "Problem Representation" separately, and the relation between Formulation, Representation, and Problem Model (T17 2.11.1, T18 layer 4) is never fixed. T18 itself lists this as PRT-OPEN-002.
3. **Problem tuple** `P=(C,S,G,R,K,E,U,B,T)` (T16) vs `PI=(S,P,F,O,C,E,A,U,R,V)` (T17). Two different tuples, overlapping letters with different meanings: `C` = context (T16) vs context and boundaries (T17); `S` situation in both; `R` = requirements and constraints (T16) vs relationships/dependencies/contradictions (T17); `E`,`U` agree; `K` and `B`,`T` exist only in T16; `A`,`P`,`F`,`O`,`V` only in T17. Letter `P` is the problem in T16, perceptions in T17. T17 does not say it replaces T16's.
4. **Problem states**: T17 2.2.1 lists seven states (Reported...Decision-ready) and says they are not sequential; T16 Open decision 5 and Ch13 plan talk about maturity as dimensions; T17 2.5.4 separately defines a structure dimension table. Three overlapping multi-axis notions (state, structure, maturity), none reconciled.
5. **"Readiness"**: T16 PUFE-REQ-008..011 (adequate for intended downstream activity); T17 "Decision-ready" state; T18 PRT-REQ-014..016 "adequacy". Used interchangeably, never equated. T18 3.6.4 "Adequacy is not certainty"; T18 says PRT-OPEN-006 "Connects PRT to the readiness model" without defining readiness.
6. **"Deterministic"**: T16 3.3 says determinism = process guarantees (reproducible, auditable methodology execution), "SHOULD produce same result under same declared environment". T18 3.11.2 turns the SHOULD into a MUST for "deterministic representation operations". T16 title word "Deterministic" remains a promise the text repeatedly retracts.

---

## 3. Normative statements

Id format: T<turn>-N<seq>. Verbatim. Existing spec ids shown in brackets. Where the same spec id appears with different text, each is listed separately.

### 3.1 Turn 16 (baseline)

| Id | Statement | Spec id / location |
|---|---|---|
| T16-N1 | "the term *deterministic* MUST NOT be interpreted as a guarantee that every generated solution, conclusion or real-world outcome is predictable." | Status |
| T16-N2 | "Requirements in this document are normative only within the proposed DPSE architecture. They do not claim universal validity outside it." | Status |
| T16-N3 | "It MUST support problems whose domains, objectives, constraints and available evidence differ substantially." | 1.1 |
| T16-N4 | "DPSE MUST NOT be designed around the assumption that all problems are software problems, optimization problems, or questions with a single objectively correct answer." | 1.1 |
| T16-N5 | "Its architecture must accommodate formal, empirical, exploratory, creative, strategic and human-centered problem-solving activities." (lowercase "must" in source) | 1.1 |
| T16-N6 | "A problem-solving system SHOULD NOT begin by immediately generating solutions to a stated request." | 1.2 |
| T16-N7 | "It MUST first establish, to the extent reasonably possible:" ten questions: what has been stated; underlying need; situation described; evidence a problem exists; problem vs symptoms; embedded assumptions; real constraints vs preferences/inherited decisions; missing information; alternative formulations; what must be established before solution exploration proceeds. | 1.2 |
| T16-N8 | "DPSE MUST distinguish the request presented to it from the problem that ought to be solved." (principle) | 1.2 |
| T16-N9 | "The system MUST be able to recognize these possibilities." (request may contain valid problem, incorrect diagnosis, premature solution, incomplete objective, false assumption, several combined problems) | 1.2 |
| T16-N10 | "A requirement SHOULD be accompanied by an identifier so that it can be traced into implementation, verification and conformance testing." | sec 2 |
| T16-N11 | "Normative requirements MUST be testable wherever practical. Where a requirement depends on human judgment or empirical assessment, its evaluation procedure and limitations MUST be documented." | sec 2 |
| T16-N12 | "PUFE-REQ-001: PUFE MUST preserve the original user-provided problem statement without silently replacing it with a normalized or inferred formulation." | sec 2 example |
| T16-N13 | "PRT-REQ-001: The problem representation MUST distinguish asserted information from verified evidence, inference, hypothesis and unknown information." | sec 2 example |
| T16-N14 | "PD-REQ-001: Every authoritative Problem Dossier version MUST be identifiable and traceable to the inputs and evidence from which it was constructed." | sec 2 example |
| T16-N15 | "Volume I does not fully specify solution-generation algorithms, methodology selection, validation algorithms or enterprise orchestration." (scope boundary) | 1.4 |
| T16-N16 | "DPSE MUST treat problem understanding as a first-class capability rather than an informal preliminary step." | 3.1 |
| T16-N17 | "DPSE MUST preserve materially different formulations until there is sufficient justification to eliminate or deprioritize them." Multiple formulations MAY be valid simultaneously. | 3.2 |
| T16-N18 | "The same inputs and deterministic algorithm SHOULD produce the same result under the same declared execution environment." | 3.3 |
| T16-N19 | "The system MUST NOT claim that a stochastic model will necessarily produce identical outputs merely because its prompt and model version are recorded." Must also distinguish: deterministic computation, stochastic generation, probabilistic inference, empirical observation, human judgment, unpredictable external events. | 3.3 |
| T16-N20 | "DPSE MUST preserve the distinction between: a claim being made; evidence supporting that claim; the quality and applicability of that evidence; an inference drawn from that evidence; a conclusion accepted for a particular decision." | 3.4 |
| T16-N21 | "DPSE MUST NOT silently convert missing information into assumed facts. It MUST represent relevant unknowns, disputed claims, unresolved contradictions and limitations of evidence." | 3.5 |
| T16-N22 | "Where a decision must proceed despite uncertainty, the system SHOULD record the uncertainty and its potential consequences." | 3.5 |
| T16-N23 | "DPSE MUST be capable of identifying when:" stated objective is not underlying; intervention does not address cause; a constraint is a preference; requirements conflict; boundary excludes important dependency; request presupposes unverified diagnosis; alternative formulation could change solutions. | 3.6 |
| T16-N24 | "The system SHOULD challenge a formulation constructively, with explicit reasoning and traceable evidence. It MUST NOT silently impose its own interpretation as the user's intended problem." | 3.6 |
| T16-N25 | "DPSE MUST support exploratory solution discovery and concept expansion in addition to formal optimization." Also SHOULD investigate structurally different solutions. | 3.7 |
| T16-N26 | "DPSE MUST therefore distinguish at least the following conceptual objects" (request, need, desired outcome, current situation, symptom, diagnosis, problem, proposed intervention, problem formulation). "These objects MUST NOT be collapsed into one undifferentiated text description." | 4.1 |
| T16-N27 | "DPSE SHOULD support two entry modes" (request-driven, discovery-driven) | 4.3 |
| T16-N28 | "DPSE SHOULD support: decomposition into subproblems; relationships between problems; shared causes; conflicting objectives; common constraints; dependencies between interventions; parent and child formulations; cross-domain effects. Decomposition MUST NOT automatically imply independence." | 4.4 |
| T16-N29 | "PUFE MUST NOT be implemented as a one-time preprocessing stage that permanently freezes the initial problem statement." | 5.4 |
| T16-N30 | "Each revision MUST preserve the history of previous interpretations and the evidence that motivated the change." | 5.4 |
| T16-N31 | DPSE-REQ-001: "DPSE MUST accept problem inputs that are not already expressed as formal problem definitions." | 6.1 |
| T16-N32 | DPSE-REQ-002: "DPSE MUST distinguish the original request from interpretations and normalized representations derived from it." | 6.1 |
| T16-N33 | DPSE-REQ-003: "DPSE MUST preserve the original input and its provenance." | 6.1 |
| T16-N34 | PUFE-REQ-001 (second version): "PUFE MUST identify, where applicable, requests, needs, outcomes, symptoms, diagnoses, proposed interventions and constraints as distinct semantic objects." | 6.1 |
| T16-N35 | PUFE-REQ-002: "PUFE MUST preserve ambiguity where the available information does not justify a unique interpretation." | 6.1 |
| T16-N36 | PUFE-REQ-003: "PUFE MUST be capable of maintaining multiple competing interpretations." | 6.1 |
| T16-N37 | PRT-REQ-001 (second version): "The problem representation MUST distinguish assertions, observations, evidence, assumptions, hypotheses, inferences and unknowns." | 6.2 |
| T16-N38 | PRT-REQ-002: "Evidence MUST retain its source and relevant context." | 6.2 |
| T16-N39 | PRT-REQ-003: "The system MUST NOT represent an unsupported assertion as verified fact." | 6.2 |
| T16-N40 | PRT-REQ-004: "Material uncertainty MUST remain visible in the authoritative problem representation." | 6.2 |
| T16-N41 | PUFE-REQ-004: "PUFE MUST identify material differences between the stated request and candidate underlying problem formulations." | 6.3 |
| T16-N42 | PUFE-REQ-005: "PUFE MUST preserve the original formulation when generating alternatives." | 6.3 |
| T16-N43 | PUFE-REQ-006: "PUFE SHOULD explain the rationale, assumptions and evidence associated with each proposed alternative formulation." | 6.3 |
| T16-N44 | PUFE-REQ-007: "PUFE MUST NOT silently replace a user-approved formulation with an unapproved alternative." | 6.3 |
| T16-N45 | PUFE-REQ-008: "PUFE MUST assess whether the problem representation is adequate for the intended downstream activity." | 6.4 |
| T16-N46 | PUFE-REQ-009: "Readiness MUST be represented through explicit conditions and unresolved issues, not solely through an opaque aggregate score." | 6.4 |
| T16-N47 | PUFE-REQ-010: "A readiness decision MUST identify material blocking gaps and unresolved contradictions." | 6.4 |
| T16-N48 | PUFE-REQ-011: "A conditional hand-off MAY be permitted when the remaining uncertainty is explicitly recorded and the downstream activity can safely proceed." | 6.4 |
| T16-N49 | PD-REQ-001 (second version): "The Problem Dossier MUST be versioned." | 6.5 |
| T16-N50 | PD-REQ-002: "A new version MUST NOT silently overwrite the historical record of an earlier formulation." | 6.5 |
| T16-N51 | PD-REQ-003: "Changes to material claims, evidence, constraints, objectives or assumptions MUST be traceable." | 6.5 |
| T16-N52 | PD-REQ-004: "When new evidence invalidates an earlier assumption, affected downstream artifacts SHOULD be identified for reassessment." | 6.5 |
| T16-N53 | "Volume I MUST NOT be considered complete until:" eleven criteria (terminology consistent; ontology precise enough for implementation and testing; PRT principles and boundaries described; PUFE lifecycle and responsibilities specified; Dossier has logical model and lifecycle; evidence/uncertainty/assumptions/contradictions have explicit semantics; competing formulations preserved and comparable; readiness criteria for distinct downstream classes; PUFE-downstream relationship specified; requirements have traceable verification criteria; open research questions documented not hidden behind arbitrary decisions) | sec 9 |

Normative conventions table (T16 sec 2, verbatim meanings): MUST/REQUIRED absolute requirement; MUST NOT/SHALL NOT absolute prohibition; SHOULD recommended unless documented reason; SHOULD NOT discouraged unless documented reason; MAY optional; PROPOSED design under consideration; OPEN not yet resolved.

### 3.2 Turn 17 (Chapter 2)

| Id | Statement | Spec id |
|---|---|---|
| T17-N1 | "DPSE MUST NOT assume that a condition is problematic without identifying, explicitly or provisionally, the purpose or standard against which it is being evaluated." | 2.1.2 |
| T17-N2 | "DPSE MUST distinguish: Reported, Recognized, Substantiated, Diagnosed, Formulated, Accepted, Decision-ready" (table) | 2.2.1 |
| T17-N3 | "PROB-REQ-001: DPSE MUST distinguish problem reporting, problem recognition, problem substantiation, diagnosis, formulation and acceptance. These states MUST NOT be treated as equivalent." (note: reduced to six states, "Decision-ready" omitted from the requirement though listed in the table) | PROB-REQ-001 |
| T17-N4 | "DPSE MUST preserve relevant context rather than treating a measurement or statement as universally meaningful." | 2.3.1 |
| T17-N5 | "DPSE MUST distinguish direct observations from interpretations of observations." | 2.3.2 |
| T17-N6 | "DPSE MUST distinguish mandatory requirements from discretionary preferences and normative judgments. It MUST also allow multiple purposes to coexist, even when they conflict." | 2.3.3 |
| T17-N7 | "DPSE MUST NOT assume that the person who reports a problem has authority to define every objective or approve every intervention." | 2.3.4 |
| T17-N8 | "PROB-REQ-002: DPSE MUST support multi-label problem classification." | |
| T17-N9 | "PROB-REQ-003: Problem classification MUST be revisable when new evidence changes the understanding of the situation." | |
| T17-N10 | "DPSE MUST support investigation in which the problem representation is progressively constructed." | 2.5.2 |
| T17-N11 | "PROB-REQ-004: DPSE MUST support multidimensional assessments of problem structure. A single well-structured/ill-structured label MAY be provided as a summary, but MUST NOT replace the underlying dimensional assessment." | |
| T17-N12 | "DPSE MUST treat problem structure as an evolving property of the current representation, not an immutable property of the original request." | 2.5.5 |
| T17-N13 | "Every relationship MUST carry an epistemic status. An inferred relationship cannot be presented as an established causal fact." | 2.6.2 |
| T17-N14 | "DPSE SHOULD represent a collection of related problems as a Problem System." | 2.6.2 |
| T17-N15 | "DPSE SHOULD identify when a proposed formulation optimizes a local subsystem at the expense of a larger system." | 2.6.3 |
| T17-N16 | "DPSE SHOULD support relationships such as: [enterprise > department > process > activity/resource; capability; cross-department]" (not a strict tree) | 2.6.4 |
| T17-N17 | "PROB-REQ-005: DPSE MUST support problem decomposition and relationships between problem instances without assuming that decomposed problems are independent." | |
| T17-N18 | "PROB-REQ-006: DPSE SHOULD identify potential local-versus-global objective conflicts before recommending isolated interventions." | |
| T17-N19 | "They may overlap and iterate, but DPSE MUST preserve their conceptual separation." (discovery, definition, solving) | 2.7 |
| T17-N20 | "In such cases, the system MUST permit a return to problem understanding." | 2.7.4 |
| T17-N21 | "PROB-REQ-007: DPSE MUST support feedback from downstream solution exploration, validation and real-world evaluation into problem formulation." | |
| T17-N22 | "DPSE SHOULD distinguish at least:" 8 boundary types | 2.8.2 |
| T17-N23 | "Every significant boundary exclusion SHOULD be documented when it could materially affect the formulation or decision." | 2.8.3 |
| T17-N24 | "DPSE SHOULD be able to explore alternative boundaries." Objective is not to include everything, but elements whose omission could materially alter definition, evaluation or consequences. | 2.8.4 |
| T17-N25 | "PROB-REQ-008: Material boundary assumptions MUST be recorded in the Problem Dossier." | |
| T17-N26 | "PROB-REQ-009: DPSE SHOULD identify potentially material external dependencies and excluded consequences." | |
| T17-N27 | "DPSE MUST NOT infer decision authority solely from who submitted the request." | 2.9.1 |
| T17-N28 | "DPSE SHOULD preserve materially different stakeholder interpretations and their supporting rationales. It MUST NOT manufacture consensus by averaging incompatible values into an arbitrary score." | 2.9.3 |
| T17-N29 | "DPSE SHOULD maintain a distinction between: Situation model ... Problem model ... These models are related, but they MUST NOT be collapsed." | 2.11.1 |
| T17-N30 | "DPSE SHOULD maintain relationships between formulations, including: derived from, refines, reframes, supersedes, contradicts, partially overlaps, shares objectives with. The system MUST preserve enough history to explain why a formulation changed." | 2.11.2 |
| T17-N31 | "DPSE SHOULD support distinct closure outcomes" (8 listed) | 2.11.3 |
| T17-N32 | "A successful implementation MUST demonstrate these behaviors without relying solely on an LLM's unverified narrative response." | 2.13 |
| T17-N33 | "Where cognitive interpretation is involved, tests SHOULD include ambiguous inputs, paraphrases, conflicting statements, negation, missing context and adversarially misleading descriptions." | 2.13 |

Chapter 2 principles stated as rules (2.12): A condition is not automatically a problem. A reported problem is not automatically substantiated. A diagnosis is not automatically a cause. A proposed intervention is not automatically an appropriate solution. A problem may have multiple valid formulations. A problem may be part of a larger Problem System. Problem structure can change as knowledge improves. Problem ownership and intervention authority are distinct. Problem closure is relative to defined acceptance criteria and context.

### 3.3 Turn 18 (Chapter 3)

| Id | Statement | Spec id |
|---|---|---|
| T18-N1 | "DPSE MUST therefore evaluate representation adequacy relative to a declared purpose." | 3.1.2 |
| T18-N2 | "PRT-REQ-001: DPSE MUST preserve the distinction between source information and derived representations." | |
| T18-N3 | "PRT-REQ-002: Every material representation transformation MUST be traceable to its input information and transformation activity." | |
| T18-N4 | "PRT-REQ-003: DPSE MUST identify information loss introduced by transformations when that loss could affect downstream reasoning." | |
| T18-N5 | "DPSE MUST preserve material qualifiers, including: negation, conditions, exceptions, quantifiers, time references, comparisons, uncertainty expressions, scope limitations, causal language, stakeholder attribution." | 3.2.4 |
| T18-N6 | "PRT-REQ-004: A derived semantic representation MUST retain a traceable relationship to the original source span or source artifact from which it was interpreted." | |
| T18-N7 | "PRT-REQ-005: A transformation MUST NOT silently discard a material qualifier that changes the meaning, scope or applicability of a statement." | |
| T18-N8 | "PRT SHOULD model these as independent dimensions." (semantic type x epistemic status) | 3.3.1 |
| T18-N9 | "PRT MUST therefore represent the basis of an epistemic assessment, not just its numerical value." Where confidence estimates are used they SHOULD identify producer, evidence considered, method, uncertainty, scope, time. "A single confidence percentage MUST NOT substitute for the underlying evidence and reasoning." | 3.3.2 |
| T18-N10 | "For general problem understanding, DPSE SHOULD adopt an open-world default" ; "DPSE MAY use closed-world assumptions within explicitly bounded computational tasks." | 3.3.3 |
| T18-N11 | "PRT-REQ-006: Absence of a claim or record MUST NOT automatically be interpreted as evidence of its negation." | |
| T18-N12 | "PRT-REQ-007: Where a downstream model relies on a closed-world assumption, that assumption MUST be explicit, scoped and traceable." | |
| T18-N13 | "DPSE MUST support multiple perspectives without automatically choosing one as the definitive representation." A perspective SHOULD identify: actor/stakeholder, role, purpose, objectives/values, claims, evidence relied on, assumptions, authority, knowledge limitations. | 3.4.1-2 |
| T18-N14 | "PRT-REQ-008: Materially different stakeholder perspectives MUST be representable independently." | |
| T18-N15 | "PRT-REQ-009: The system MUST distinguish stakeholder agreement, disagreement, silence and unresolved positions." | |
| T18-N16 | "PRT-REQ-010: A synthesized formulation MUST NOT be represented as stakeholder consensus unless that consensus has actually been established." | |
| T18-N17 | "PRT MUST NOT treat all transformations as equivalent data-cleaning operations." | 3.5.1 |
| T18-N18 | "DPSE SHOULD assess fidelity across several dimensions" (8, see 4.9). "A single representation-fidelity score would be misleading." | 3.5.2 |
| T18-N19 | "a lossy transformation MUST identify its intended scope and the information it discards when that information could become relevant. The original source SHOULD remain accessible." | 3.5.3 |
| T18-N20 | "PRT-REQ-011: Derived representations MUST be maintained as distinct artifacts or identifiable derived views of their source information." | |
| T18-N21 | "PRT-REQ-012: Materially lossy transformations MUST record their known omissions or limitations." | |
| T18-N22 | "PRT-REQ-013: A derived conclusion MUST retain links to its contributing inputs and derivation activity." | |
| T18-N23 | "For a specified task, DPSE SHOULD evaluate" 10 adequacy dimensions "not intended to be averaged into one universal score." | 3.6.2 |
| T18-N24 | "DPSE SHOULD record: intended downstream task; required information and evidence; material unresolved gaps; accepted assumptions; conditions of adequacy; known limitations; restrictions on permitted downstream use." | 3.6.4 |
| T18-N25 | "PRT-REQ-014: Representation adequacy MUST be assessed relative to an identified purpose or downstream task." | |
| T18-N26 | "PRT-REQ-015: An adequacy determination MUST expose material limitations and unresolved gaps." | |
| T18-N27 | "PRT-REQ-016: DPSE MUST NOT interpret readiness for one task as universal readiness for all downstream activities." | |
| T18-N28 | "PRT SHOULD therefore establish a common semantic foundation with task-specific projections." "DPSE SHOULD maintain stable identities ... However, it MUST NOT confuse stable identity with a single canonical interpretation." | 3.7.2-3 |
| T18-N29 | "DPSE MUST maintain traceable relationships between specialized models and the semantic objects they represent. Material changes SHOULD trigger impact analysis against dependent models." | 3.7.5 |
| T18-N30 | "PRT-REQ-017: DPSE MUST support multiple task-specific representations derived from a shared semantic foundation." | |
| T18-N31 | "PRT-REQ-018: Specialized representations MUST retain traceable links to the relevant source concepts and assumptions." | |
| T18-N32 | "PRT-REQ-019: DPSE SHOULD identify material inconsistencies between dependent representations." | |
| T18-N33 | "DPSE MUST preserve historical versions of authoritative problem representations." A new version SHOULD identify previous version, reason, change classification, triggering source, elements added/modified/invalidated, affected formulations, affected downstream artifacts, responsible actor/process, time recorded. "The system SHOULD distinguish between the time an event occurred and the time DPSE learned about it." (bitemporal) | 3.8.2 |
| T18-N34 | "DPSE SHOULD use [W3C PROV] concepts as a reference when defining its provenance model." | 3.8.3 |
| T18-N35 | "PRT-REQ-020: Material representation changes MUST be versioned and traceable." | |
| T18-N36 | "PRT-REQ-021: DPSE MUST distinguish correction, enrichment, refinement, reinterpretation, reframing, invalidation, supersession and context change." | |
| T18-N37 | "PRT-REQ-022: DPSE SHOULD maintain dependency relationships sufficient to identify potentially affected downstream artifacts." | |
| T18-N38 | "PRT-REQ-023: Invalidated assumptions MUST NOT continue to be treated as valid premises in new downstream work without explicit reassessment." | |
| T18-N39 | "The LLM should not be able to silently rewrite the authoritative representation." (lowercase should) | 3.11.1 |
| T18-N40 | "For the same declared input artifacts, schema version, transformation specification and execution environment, deterministic representation operations MUST produce reproducible results. Probabilistic interpretation results MUST record sufficient execution metadata to support auditing and evaluation ... model identity and version where available, prompt or instruction version, input references, relevant configuration and output artifact identity. The system MUST distinguish reproducibility of the execution record from reproducibility of stochastic output." | 3.11.2 |
| T18-N41 | Failure-mode safeguards, each a normative statement: Formalization MUST identify the source objectives and assumptions it relies upon (3.9.1). Material qualifiers MUST survive semantic transformation (3.9.2). Epistemic status MUST be preserved through derivation unless a documented assessment justifies changing it (3.9.3). Stakeholder positions and consensus status MUST remain distinct (3.9.4). Material exclusions MUST be documented, boundary adequacy SHOULD be challenged (3.9.5). Completeness claims MUST be scoped to known sources, declared boundaries and defined verification activities (3.9.6). Material shared assumptions MUST be identifiable and consistency-checkable across dependent models (3.9.7). Representations MUST retain relevant temporal validity and SHOULD declare reassessment triggers (3.9.8). Inferred relationships MUST be distinguished from observed or verified relationships (3.9.9). DPSE SHOULD test material formulations against alternative explanations, contradictory observations and omitted boundary conditions (3.9.10). | 3.9 |
| T18-N42 | "The conformance suite SHOULD include" 13 adversarial tests (negation reversal, ambiguous pronouns, contradictory dates, conflicting units, conditional requirements, multiple meanings for same term, different terms for same entity, unverified causal claims, missing stakeholders, incomplete source documents, misleading summaries, changed context after a decision, conflicting but individually valid measurements). "These tests should measure semantic preservation, not merely extraction accuracy." | 3.13.1 |

Chapter 3 principles (3.16): source and interpretation distinct; meaning and truth distinct; evidence and confidence distinct; stakeholder perspectives distinguishable; one problem may need multiple specialized representations; adequacy depends on task; every material transformation traceable; changes propagate through dependencies without destroying history.

### 3.4 Turn 19
No normative statements. One factual commitment: "I don't want to invent a total" for Vol II-VI chapters; "finish Volume I thoroughly before moving on".

### 3.5 Requirement id inventory

| Prefix | Ids present in slice | Source |
|---|---|---|
| DPSE-REQ | 001-003 | T16 |
| PUFE-REQ | 001-011 (001 duplicated) | T16 |
| PRT-REQ | T16: 001-004; T18: 001-023 (001 collides) | T16, T18 |
| PD-REQ | 001-004 (001 duplicated) | T16 |
| PROB-REQ | 001-009 | T17 |
| Tests | PROB-T01..T10 (T17); PRT-T01..T12 (T18) | |
| Open | PRT-OPEN-001..010 (T18) | |

---

## 4. Models

### 4.1 Document-level conceptual objects (T16 4.1)

| Object | Description |
|---|---|
| Request | what the user explicitly asks |
| Need | underlying reason, desire or deficiency |
| Desired outcome | condition requester wants |
| Current situation | observed or asserted state |
| Symptom | observable condition possibly indicating an underlying problem |
| Diagnosis | explanation of why situation exists |
| Problem | condition, gap, risk, conflict or opportunity requiring investigation or intervention |
| Proposed intervention | suggested action or mechanism |
| Problem formulation | structured representation of the problem to be investigated or solved |

Worked example: "We need to migrate our application to Kubernetes" could stem from low deployment frequency, rising infra cost, portability needs, hard recovery, a technology preference become mandate, or a decision whose rationale was lost.

### 4.2 Tuples

```
T16:  P  = (C, S, G, R, K, E, U, B, T)
      C context/environment; S current/observed situation; G goals/desired outcomes;
      R requirements and constraints; K relevant knowledge/established claims; E evidence;
      U uncertainty/unknown information; B system and problem boundaries; T temporal conditions/horizon
T17:  Recognition = f(C, A, V, X, K)    (conceptual, not numeric)
      PI = (S, P, F, O, C, E, A, U, R, V)
      S situation model; P problem perceptions; F candidate and accepted formulations;
      O objectives/values/standards; C context and boundaries; E evidence and observations;
      A assumptions and hypotheses; U unknowns and uncertainty;
      R relationships/dependencies/contradictions; V version and provenance
```

### 4.3 Entity relationship model (T17 2.10.5, as prose graph)

```
World/organizational situation
  -> Observations and evidence
  -> Stakeholder perceptions
Observations + Perceptions -> Problem understanding -> Candidate problem formulations
  -> Formulation evaluation -> Accepted formulation(s) | Rejected or deferred formulations
Accepted -> Problem Instance -> Downstream DPSE work -> New observations and evidence -> (back to) Problem understanding
```
Multiple accepted formulations explicitly permitted; the dossier must say whether they represent different stakeholders, purposes or analytical views.

Formulation-to-formulation relations: derived from, refines, reframes, supersedes, contradicts, partially overlaps, shares objectives with.

Worked reformulation chain (2.11.2): improve deployment speed -> reduce approval delays -> reduce unnecessary manual approval -> improve risk-based change authorization -> reduce lead time while maintaining required security controls.

### 4.4 Problem states (T17 2.2.1). Not a strict sequence.

| State | Meaning |
|---|---|
| Reported | Someone has described a problem |
| Recognized | System identified a potentially problematic situation |
| Substantiated | Evidence supports existence of the condition |
| Diagnosed | One or more explanatory hypotheses investigated |
| Formulated | Structured problem definition constructed |
| Accepted | Authorized actor accepts formulation for a stated purpose |
| Decision-ready | Representation adequate for a specified decision/activity |

No transition table, guards or terminal states are given. Counter-example in text: "recognized and accepted for exploratory investigation while diagnosis remains uncertain". High-consequence interventions "may require substantially stronger evidence and authorization".

### 4.5 Taxonomy of problem situations (T17 2.4), multi-label, by dominant nature not domain

| # | Type | Definition | Example in text |
|---|---|---|---|
| 1 | Deficiency | Current condition falls short of an established requirement, baseline or desired state | production service violates availability target |
| 2 | Design | A desired capability/state must be created under specified conditions | design distributed system with reliability and cost constraints |
| 3 | Diagnostic | Cause, mechanism or nature of an observed condition unknown | why churn increased |
| 4 | Conflict | Objectives/requirements/constraints/values/interests incompatible or appear so | more security, less friction, less cost |
| 5 | Risk | Uncertain future event may produce undesirable consequences | critical supplier may become unavailable |
| 6 | Opportunity | Potentially valuable state achievable but not yet realized | identify underserved market segment |
| 7 | Structural or systemic | Emerges from interactions among components, processes, actors or feedback loops | individually reasonable department policies create org-wide delay |
| 8 | Knowledge and uncertainty | Decisions blocked by insufficient, unreliable or conflicting knowledge | can technology meet untested operating requirement |

Multi-label worked example: recurring production outages = deficiency + diagnostic + systemic + risk + knowledge. Classification is used to select candidate approaches, never to dictate methodology (diagnostic could need statistics, causal analysis, controlled experiments, constraint analysis, expert interviews, simulation, historical review). Methodology selection deferred to Volume II.

### 4.6 Problem structure dimensions (T17 2.5.4). Ten independent dimensions.

| Dimension | More structured | Less structured |
|---|---|---|
| Problem definition | Agreed and explicit | Ambiguous or contested |
| Objectives | Explicit | Unclear or conflicting |
| Constraints | Known | Incomplete or disputed |
| Causality | Well understood | Uncertain or interacting |
| Solution space | Representable | Open or unknown |
| Evaluation | Agreed criteria | Contested judgment |
| Evidence | Sufficient and reliable | Incomplete or conflicting |
| Boundary | Stable | Open or changing |
| Stakeholders | Limited and aligned | Multiple and conflicting |
| Consequences | Predictable | Uncertain or emergent |

Well-structured characteristics (2.5.1): recognizable initial state; defined goals; known decision variables; explicit constraints; identifiable actions/transformations; criteria for evaluating solutions; sufficiently understood boundary. Ill-structured (2.5.2): material elements undefined (example "engineering organization is inefficient"). Wicked (2.5.3): no universally accepted definition; multiple legitimate stakeholder views; no single success criterion; interdependent causes/consequences; interventions change the situation; hard-to-reverse consequences; no definitive point at which problem is solved (example: urban traffic congestion). The closing "architectural decisions carried forward" (2.15) restates a 7-dimension version ("definition, objectives, causality, evidence, boundaries, evaluation and stakeholder agreement"), which does not match the 10-row table (drift).

### 4.7 Six-dimension "problem situation model" (T17 2.3) plus the 9-ish tuple dimension lists

Dimensions: (1) Context and environment: domain, boundaries, time, resources, external conditions; relevant context includes physical env, technical architecture, org structure, market, regulation, resources, historical decisions, external dependencies, temporal, geographic/operational boundaries. (2) Observed or asserted situation: measurements, events, behaviours, states, trends, relationships, anomalies, failures, risks, opportunities. Observation/interpretation/hypothesis three-way example (API error rate increase / latest deploy caused it / connection-pool config responsible). (3) Purpose, values and standards: business objective, contractual obligation, legal requirement, technical spec, safety threshold, personal preference, stakeholder expectation, strategic aspiration; "not equivalent sources of authority". (4) Actors and stakeholders: owners, affected parties, decision-makers, observers. (5) Knowledge state: well-established observations, strongly supported explanations, weak hypotheses, conflicting evidence, missing measurements, unavailable information, fundamental uncertainty. (6) Problem interpretation and formulation: eight guiding questions (what considered problematic; relative to which purposes; for whom; within what boundary; based on which evidence; under which assumptions; with what unresolved questions; what changes/investigations considered).

### 4.8 Roles that "may differ" (T17 2.9)

experiences the problem; reports it; owns underlying process/system; has authority to define objectives; is authorized to approve intervention; bears the consequences. Plus: problem ownership != solution authority; "technically correct solution may be inappropriate if it ignores legitimate stakeholder interests".

### 4.9 Closure outcomes (T17 2.11.3)

Resolved against specified acceptance criteria; Mitigated; Accepted as a residual risk; Deferred; Superseded by a revised formulation; Abandoned because intervention is unjustified; Inconclusive because evidence is insufficient; Reopened because new evidence invalidates previous conclusions. (Not a state machine; "precise lifecycle semantics belong in the later PUFE and Problem Dossier chapters".)

### 4.10 Boundary types (T17 2.8.2): physical, technical, organizational, functional, temporal, economic, stakeholder, knowledge. Boundary exclusions to be documented (examples: excludes training costs; assumes external API available; model omits regulatory penalties; considers only current customer segment).

### 4.11 Five representational layers (T18 3.2.3)

| Layer | Name | Content |
|---|---|---|
| 1 | Source layer | Original statements, documents, measurements, events, observations, source artifacts |
| 2 | Semantic layer | Interpreted claims, entities, objectives, constraints, questions, assumptions and relationships |
| 3 | Situation model | Structured model of environment, entities, states, events, context, dependencies |
| 4 | Problem model | Problem perceptions, alternative formulations, causal hypotheses, boundaries, purposes, unresolved issues |
| 5 | Task-specific reasoning models | Optimization, constraint, causal, simulation, decision models, other purpose-specific |

"Conceptual, not necessarily separate databases or services." Transformation between layers must stay visible. LLM interpretation sits in layer 2 and must not silently become authoritative layer-4 content.

### 4.12 Semantic type x epistemic status (T18 3.3.1), two independent axes (example values, "not exhaustive")

| Semantic type | Possible epistemic status |
|---|---|
| Observation | Reported, measured, verified, disputed |
| Causal claim | Asserted, hypothesized, inferred, supported, refuted |
| Objective | Stated, inferred, accepted, disputed |
| Constraint | Declared, verified, assumed, challenged |
| Requirement | Proposed, approved, mandatory, superseded |
| Intervention | Suggested, evaluated, rejected, authorized |
| Prediction | Speculative, model-derived, empirically calibrated, observed |

Note the status value sets are per-type, not one shared set, so the axes are not truly independent as claimed. [inference]

Confidence record fields (3.3.2): producer, evidence considered, method, relevant uncertainty, scope, time made. Reasons confidence is not status: confident person with unsupported claim; precise but irrelevant measurement; low-confidence-but-worth-testing hypothesis; multiple sources derived from one report counted as independent (PRT-T09).

### 4.13 Perspective record (T18 3.4.2)

actor/stakeholder; role and relationship; purpose of the perspective; objectives and values; claims made; evidence relied on; assumptions; authority (where relevant); limitations of knowledge. Disagreement types (3.4.4): facts; interpretation; values; authority; acceptable consequences. "The resolution mechanism depends on the type of disagreement." Positions: agreement, disagreement, silence, unresolved. Evidence and authority are different dimensions.

### 4.14 Transformation classes (T18 3.5.1)

| Transformation | Description | Example | Stated risk/execution profile |
|---|---|---|---|
| Extraction | Identify information in a source | extract a stated deadline | |
| Classification | Assign semantic type | classify sentence as requirement | |
| Normalization | Standardize representation | normalize dates, units | "often deterministic" (units) |
| Entity resolution | Determine identity relationships | two names for same service | "may require probabilistic interpretation" |
| Derivation | Produce a conclusion from inputs | infer dependency from architecture description | causal derivation "may require empirical evidence" |
| Aggregation | Combine information | monthly incident frequency | |
| Abstraction | Remove detail, preserve selected meaning | high-level system model | |
| Reframing | Construct alternative interpretation | slow approvals -> queue-capacity problem | "may require creative reasoning and stakeholder review" |
| Formalization | Convert to formal model | capacity requirement as inequality | |
| Reconciliation | Address conflicting representations | compare two inventory sources | |

### 4.15 Fidelity dimensions (8, T18 3.5.2)

Semantic; epistemic; relational; temporal; contextual; perspective; scope; provenance. No single score.

### 4.16 Adequacy dimensions (10, T18 3.6.2), not averaged

Relevance; semantic integrity; evidence sufficiency; constraint coverage; objective clarity; relationship coverage; boundary adequacy; uncertainty visibility; traceability; decision suitability.

Three-activity worked example (same representation, different adequacy): A exploratory investigation (what might cause latency) adequate with incomplete evidence; B production change proposal (should DB architecture change) inadequate; C immediate containment (temporary rate limit) conditionally adequate if reversible, authorized, risk info sufficient.

Fields DPSE SHOULD record for adequacy (3.6.4): intended downstream task; required information and evidence; material unresolved gaps; accepted assumptions; conditions under which adequate; known limitations; restrictions on permitted downstream use.

### 4.17 Representation change types (8, T18 3.8.1)

| Change | Meaning | Example |
|---|---|---|
| Correction | Previously recorded information was wrong | wrong unit |
| Enrichment | New information adds detail | newly discovered dependency |
| Refinement | Existing concept becomes more precise | broad reliability objective gains measurable criteria |
| Reinterpretation | Existing information gets a different interpretation | reported delay reclassified as approval queue problem |
| Reframing | Different problem formulation proposed | cost problem -> capacity allocation problem |
| Invalidation | Earlier information no longer valid | assumed external dependency doesn't exist |
| Supersession | Formulation replaced for a specified purpose | revised requirement replaces earlier approved version |
| Context change | The situation itself changes | new regulation changes constraints |

Version record fields (3.8.2): previous version; reason; change classification; source information that triggered it; elements added/modified/invalidated; affected formulations; affected downstream artifacts; responsible actor/process; time recorded. Plus bitemporal distinction (event time vs learned time; example incident Monday discovered Wednesday).

### 4.18 PRT failure modes (10, T18 3.9)

| # | Name | Failure | Required safeguard |
|---|---|---|---|
| 1 | Premature formalization | ambiguous request -> formal model before objective established ("improve customer satisfaction" -> "minimize support response time") | Formalization MUST identify source objectives and assumptions |
| 2 | Semantic compression | summary drops condition ("without degrading recovery capability during regional failures") | material qualifiers MUST survive |
| 3 | Epistemic promotion | hypothesis becomes fact ("may explain" -> "causes") | epistemic status MUST be preserved through derivation unless documented assessment |
| 4 | False consensus | disagreements merged into synthesized objective | positions and consensus status MUST stay distinct |
| 5 | Boundary blindness | excludes important external dependencies (procurement ignores maintenance, downtime, disposal) | exclusions MUST be documented; boundary adequacy SHOULD be challenged |
| 6 | False completeness | "all requirements identified" because extraction finished | completeness claims MUST be scoped to sources, boundaries, verification activities |
| 7 | Model drift | task models diverge (10k rps vs 5k vs 3k vs tested 2k) | shared assumptions MUST be identifiable and consistency-checkable |
| 8 | Stale representation | reflects old environment (old regulation) | MUST retain temporal validity; SHOULD declare reassessment triggers |
| 9 | Hallucinated relationships | model invents plausible dependency/causal link | inferred relationships MUST be distinguished from observed/verified |
| 10 | Representation overfitting | coherent model excludes unseen observations | SHOULD test against alternative explanations, contradictory observations, omitted boundary conditions |

### 4.19 PRT architecture: seven logical capabilities (T18 3.10), "not necessarily microservices"

| Capability | Responsibilities |
|---|---|
| Representation construction | accept source artifacts; extract semantic elements; identify entities/relationships; maintain source references; create candidate representations |
| Semantic integrity | preserve meaning; detect semantic loss; track transformations; maintain qualifiers/context; identify ambiguous interpretations |
| Epistemic management | record claims and evidence; maintain knowledge status; track uncertainty; represent disagreement; prevent unsupported certainty promotion |
| Perspective management | maintain stakeholder perspectives; identify shared/conflicting claims; record objectives and values; distinguish authority from evidence; preserve unresolved disagreements |
| Representation composition | build situation and problem models; maintain shared semantic objects; generate specialized task models; maintain links; detect material inconsistencies |
| Representation evaluation | evaluate adequacy for purpose; identify missing information; check traceability; detect boundary limitations; identify internal contradictions; record limitations and gaps |
| Representation evolution | versioning; change classification; provenance; dependency analysis; invalidation; reassessment triggers; historical reconstruction |

Products: situation model; problem model; alternative formulations; specialized reasoning models; version and provenance history. Flow in the diagram: inputs (NL input, documents/records, measurements/events, external observations) -> construction -> semantic integrity -> {epistemic, perspective} -> composition -> evaluation -> evolution -> (loop back to composition).

### 4.20 Deterministic vs probabilistic responsibility table (T18 3.11)

| Operation | Execution model |
|---|---|
| Natural-language interpretation | Probabilistic or cognitive |
| Entity and concept extraction | Probabilistic, with deterministic validation |
| Semantic classification | Hybrid |
| Epistemic classification | Hybrid |
| Source and provenance recording | Deterministic |
| Schema and type validation | Deterministic |
| Identity and version management | Deterministic |
| Relationship consistency checks | Deterministic where formally specified |
| Contradiction discovery | Hybrid |
| Contradiction registration | Deterministic |
| Alternative formulation generation | Probabilistic or cognitive |
| Representation adequacy assessment | Hybrid |
| Dependency impact analysis | Deterministic over declared dependencies |
| Historical reconstruction | Deterministic, subject to recorded information |

LLM-proposal protocol (3.11.1) for a proposed contradiction: (1) register the statements; (2) preserve sources; (3) record proposed contradiction relationship; (4) record classification as provisional; (5) track whether a human or further investigation confirmed it. The "deterministic shell around a probabilistic core" idea.

### 4.21 Provenance model (T18 3.8.3), W3C PROV concepts: entities, activities, agents, derivation, responsibility. Example chain: original incident report -> extraction activity -> extracted observation -> causal analysis activity (+ telemetry evidence) -> causal hypothesis -> revised problem formulation; investigator/responsible process is the agent of both activities. Questions answerable: which activity generated it; sources used; responsible actor; earlier version derived from; evidence that influenced conclusion; process that produced current representation. "Provenance does not prove that a claim is correct."

### 4.22 Dependency-aware invalidation algorithm (conceptual, T18 3.8.4)

Chain: causal assumption -> investigation model -> candidate solutions -> {cost comparison, validation plan} -> decision dossier. New contradictory evidence -> assumption invalidation -> impact analysis -> reassessment of investigation model, candidates, cost comparison, validation plan, decision dossier. Rule: "determine the scope of invalidation rather than blindly deleting all dependent work" (a candidate may remain viable). No algorithm given for scope determination. [inference: this is the part that would need a real dependency graph with typed edges.]

### 4.23 Multi-model example (T18 3.7.1): data platform needs stakeholder, system-context, dependency graph, constraint, financial, risk, causal, optimization models and narrative. Requirement identity example: "platform must recover from a regional outage without losing committed transactions" appears in original statement, normalized requirement, architecture model, failure-mode model, validation plan, acceptance criteria as references to one semantic object.

### 4.24 Test catalogues (verification)

PROB-T01..T10 (T17 2.13): proposed technology without underlying need -> distinguish intervention from established problem; abnormal metric with no target -> not auto-classed as deficiency; two stakeholders describe same situation differently -> both represented; interacting causes -> Problem System; well-defined optimization with unresolved stakeholder conflict -> conflict preserved; new evidence invalidates causal hypothesis -> prior formulation traceable and assumptions reassessed; local intervention improves one metric, worsens another -> trade-off exposed; resolved problem but context changes -> reopen/revise; observation reveals possible new problem w/o request -> candidate problem created; boundary excludes material external dependency -> limitation recorded and surfaced.

PRT-T01..T12 (T18 3.13): multi-condition statement keeps conditions traceable; confident hypothesis not auto-verified; omitted dependency info -> no conclusion of no dependency; contradictory stakeholder positions both kept; summary excluding constraint -> omission identified or limitation recorded; alternative formulation -> original recoverable; change shared requirement -> dependents identified; invalidate causal hypothesis -> dependents identified without discarding unrelated work; multiple sources derived from one -> not independent corroboration; decision-ready model from incomplete info -> adequacy exposes gaps; conflicting temporal validity -> kept, not silently merged; different task-specific representations -> shared semantic elements identifiable.

### 4.25 Open decisions (T16 sec 8) and open questions (T18 3.15), see section 8.

---

## 5. Diagrams

| Diagram | Turn/section | Type | Shows | Source |
|---|---|---|---|---|
| PUFE-PRT relationship | T16 5.3 | flowchart TD | request/observation/opportunity + PRT feed PUFE -> semantic interpretation -> evidence and epistemic assessment -> structure and relationship models -> gap discovery and reframing -> Problem Dossier -> readiness assessment; conditional/blocked loops back through clarification and investigation to PUFE; ready goes to "DPSE Problem Intelligence Engine" -> solution discovery and validation, which feeds back to PUFE on new evidence/invalidated assumptions | mermaid (see below) |
| Problem situation model | T17 2.3 | layout box diagram (not mermaid) | Context and environment on top; four cells (Observed situation, Purpose and values, Actors and stakeholders, Knowledge state); Problem interpretation and formulation at bottom | markup |
| Taxonomy list | T17 2.4 | illustrated list | eight types | markup |
| Problem System example | T17 2.6.2 | flowchart TD | delivery-throughput feedback loop: Long approval queues -> Large deployment batches -> Higher failure diagnosis time -> Increased production incidents -> More unplanned engineering work -> {Insufficient delivery throughput, Higher infrastructure expenditure}; Insufficient throughput -> Long approval queues (closes the reinforcing loop). Labelled "illustrative hypothesis graph" | mermaid |
| Hierarchy tree | T17 2.6.4 | text tree | Enterprise > Department > Process > (Activity, Resource); Department > Capability; Enterprise > Cross-department. Not a strict tree | text |
| Lifecycle loop | T17 2.7.4 | flowchart TD | Discover -> Understand/formulate -> Explore solutions -> Validate -> Evaluate and decide -> Implement or experiment -> Observe real-world effects -> decision "evidence supports formulation?" (No -> Understand; Yes -> continue/improve/close) and decision "new problem or opportunity?" (Yes -> Discover) | mermaid |
| Relationship model | T17 2.10.5 | flowchart TD | situation -> observations/perceptions -> understanding -> candidate formulations -> evaluation -> accepted vs rejected/deferred -> Problem Instance -> downstream work -> new evidence -> understanding | mermaid |
| Five-layer stack | T18 3.2.3 | stacked box diagram | source -> semantic -> situation model -> problem model -> task-specific models | markup |
| Representation graph | T18 3.7.4 | flowchart TD | Sources -> claims/semantic objects -> {evidence/epistemic assessments, stakeholder perspectives} -> shared semantic foundation -> problem representation -> {causal, constraint, system/dependency, decision, formal optimization models} -> validation and feedback -> back to problem representation | mermaid |
| Provenance example | T18 3.8.3 | flowchart TD | see 4.21 | mermaid |
| Invalidation chain | T18 3.8.4 | flowchart TD | see 4.22 | mermaid |
| PRT architecture overview | T18 3.10.8 | flowchart TB with subgraphs | see 4.19 | mermaid |

Source of the T16 5.3 diagram (under 40 lines):

```mermaid
flowchart TD
    A["Request, observation or opportunity"] --> B["PUFE"]
    C["Problem Representation Theory"] --> B
    B --> D["Semantic interpretation"]
    D --> E["Evidence and epistemic assessment"]
    E --> F["Problem structure and relationship models"]
    F --> G["Gap discovery and reframing"]
    G --> H["Problem Dossier"]
    H --> I["Readiness assessment"]
    I -->|Conditional or blocked| J["Clarification and investigation"]
    J --> B
    I -->|Ready for hand-off| K["DPSE Problem Intelligence Engine"]
    K --> L["Solution discovery and validation"]
    L -->|New evidence or invalidated assumptions| B
```

Lifecycle loop (T17 2.7.4):

```mermaid
flowchart TD
    A["Discover potential problem"] --> B["Understand and formulate"]
    B --> C["Explore solutions"]
    C --> D["Validate candidates"]
    D --> E["Evaluate and decide"]
    E --> F["Implement or experiment"]
    F --> G["Observe real-world effects"]
    G --> H{"Does the evidence support the formulation?"}
    H -->|Yes| I["Continue, improve or close"]
    H -->|No| B
    G --> J{"New problem or opportunity?"}
    J -->|Yes| A
    J -->|No| I
```

---

## 6. Methods and techniques

| Method / source | Role in the text | Stage |
|---|---|---|
| Simon, ill-structured problems (1973) | Basis for "structure is not binary, depends on solver capability"; states/transformations/test criteria view of well-structured problems | Ch2 2.1, 2.5; problem classification |
| Rittel and Webber, wicked problems (1973) | Characterization of problems with no definitive formulation; motivates multi-stakeholder, contested objectives, non-reversible interventions | Ch2 2.5.3 |
| Checkland, Soft Systems Methodology | Starts from a problematical situation; learning/debate among viewpoints; real-world situation vs conceptual models; motivates perspective-as-first-class and "no manufactured consensus" | Ch2 2.1, 2.9.3; Ch3 3.1.1, 3.4.1 |
| Ackoff, mess / systems approach | Problems as interconnected systems, not isolated tasks; motivates Problem System and local-vs-global optimization warning | Ch2 2.6 |
| W3C PROV (PROV-DM, PROV Primer) | Reference model for provenance: entities, activities, agents, derivation, responsibility | Ch3 3.8.3 |
| W3C OWL / open-world vs closed-world reasoning | Reference for open-world default | Ch3 3.3.3 |
| Bitemporal modelling (not named as such) | Event time vs learned time | Ch3 3.8.2 [inference: this is standard bitemporal data modelling, the text does not name it] |
| Formal optimization (decision variables, objective, constraints) | Treated as a downstream task-specific model (layer 5), valid only after sufficient problem understanding | Ch1 4.2, Ch2 2.10.6, Ch3 3.7 |
| Conformance suite / adversarial tests | Verification of PROB and PRT requirements; must not rely on an LLM's narrative answer | Ch2 2.13, Ch3 3.13 |
| Impact analysis / dependency-aware invalidation | Re-assess dependent artifacts when an assumption is invalidated | Ch3 3.8.4, PRT-REQ-022 |

Techniques mentioned only as deferred (Volume II, per turn 19): TRIZ, C-K theory, morphological analysis, optimization, metareasoning, methodology intelligence. Turn 19 Vol IV names SDD, workflows, skills, harnesses, agents, capability packages, software factories; Vol V ERP, identity, BI, economics; Vol VI normative contracts, security, audit, conformance.

---

## 7. Decisions and rejected alternatives

### 7.1 Settled (as proposals, not ratified by the user beyond "proceed" / "good" / "Next")

1. Build as a **specification series**, Volume I = DPSE only; the Agentic Factory is out of scope for Vol I except interface boundaries (T16).
2. Treat it as a **research and architecture specification under development**, not a finished standard; preserve unresolved questions rather than harden hypotheses (T16).
3. Document is not an IETF RFC or ISO standard; uses RFC-style keywords plus PROPOSED/OPEN (T16).
4. Determinism is a **process** guarantee, not a claim about truth, outcomes or stochastic outputs (T16 3.3).
5. Request is distinct from problem; PUFE is iterative, not a one-shot preprocessor (T16 1.2, 5.4).
6. Problem definition: broad, relational, purpose/standard-dependent (T17).
7. Multi-label taxonomy; multidimensional structure assessment; problem states non-sequential (T17).
8. Separate Situation model vs Problem model (T17 2.11.1; proposed as first-class entities).
9. Problem Systems as graphs, not trees (T17 2.6; "I recommend investigating this seriously").
10. Multiple models over a shared semantic foundation; canonical identity not canonical interpretation (T18 3.7).
11. Open-world default (T18 3.3.3).
12. LLM output is provisional until registered by a deterministic layer (T18 3.11.1).
13. Chapters are developed one at a time as full specification units; consolidation into the authoritative downloadable document deferred until chapters have substantive content (T16 closing).
14. "Finish Volume I thoroughly before moving on" and not to invent chapter counts for Vol II-VI (T19).

### 7.2 Explicitly rejected / ruled out

| Rejected | Why | Where |
|---|---|---|
| Treating DPSE as a chat assistant, prompt framework, task decomposition engine, search engine, requirements parser, optimizer, collection of reasoning techniques, autonomous executor, or "a system that treats an LLM's confidence as evidence" | None of these alone constitutes the system | T16 1.3 |
| Assuming all problems are software/optimization problems with a single correct answer | breadth of domains | T16 1.1 |
| One-time preprocessing that freezes the initial problem statement | new info invalidates earlier assumptions | T16 5.4 |
| Adopting one theory (Simon, Rittel, Checkland, Ackoff) as universal | they are "not identical"; DPSE must reconcile | T17 2.1 |
| Forcing a problem into one category | discards information | T17 2.4.1 |
| A single well/ill-structured label as the assessment | structure is multidimensional | T17 2.5.4 |
| Averaging incompatible stakeholder values into a score; manufacturing consensus | false consensus | T17 2.9.3, T18 3.4.3, 3.9.4 |
| A single readiness score / single fidelity score / single confidence percentage / averaged adequacy score | opaque, misleading | T16 PUFE-REQ-009; T18 3.3.2, 3.5.2, 3.6.2 |
| Closed-world default | enterprise data is incomplete | T18 3.3.3 |
| One universal representation format or graph or document | oversimplifies or over-complicates | T18 3.7 |
| Defining representation quality by document size, number of facts, apparent complexity | completeness is not absolute | T18 3.6.1 |
| Blindly deleting all dependent work on invalidation | candidates may remain viable | T18 3.8.4 |
| Expanding the boundary indefinitely | system unusable | T17 2.8.4 |
| Methodology dictated by problem category | one classification insufficient | T17 2.4.2 |
| Reading provenance as proof of correctness | provenance only supports evaluation | T18 3.8.3 |
| Strict linear pipeline | solving reveals misdiagnosis | T17 2.7.4 |

---

## 8. Open questions (raised or deferred by the text)

### 8.1 T16 sec 8 "Initial open design decisions"

1. DPSE expansion (keep "Deterministic Problem-Solving Engine" or a broader term).
2. Dossier: single authoritative artifact or versioned aggregate of independently authoritative sub-artifacts.
3. Representation formalism: typed entities, property graphs, logical statements, constraint models, evidence records, which combination.
4. Competing formulations: when may PUFE eliminate one; which decisions need explicit human approval.
5. Maturity as independent dimensions vs a linear sequence.
6. Readiness gates for exploratory work, reversible experiments, high-consequence decisions, irreversible interventions.
7. Causal reasoning: which claims inferable computationally, which need empirical investigation, which stay hypotheses.
8. Unknown unknowns: how to search for missing dimensions without claiming to enumerate them.
9. Stakeholder conflict: representing incompatible but legitimate objectives without forced consensus.
10. Representation change: which downstream artifacts invalidated or recomputed.

### 8.2 T17 "Architectural decisions carried forward" (3 proposals awaiting design review)

1. Real-world situation vs stakeholder perception vs validated problem instance as separate first-class entities.
2. Problem Systems as first-class graph with their own lifecycle, not just parent-child.
3. Multidimensional structure model vs single maturity classification.

Deferred explicitly: stakeholder/authority model (Ch11 per T16, "later governance and factory volumes" per 2.9.2); boundary formalization (Ch6); closure lifecycle semantics (PUFE and Dossier chapters); methodology selection (Vol II); final PRT ontology.

### 8.3 T18 PRT-OPEN-001..010

| Id | Question | Why it matters (as stated) |
|---|---|---|
| PRT-OPEN-001 | Is the shared semantic foundation best represented as a graph, a typed relational model, or a combination? | how concepts, claims and relationships are stored and queried |
| PRT-OPEN-002 | Formal distinction between situation model and problem model? | prevents facts and interpretations being conflated |
| PRT-OPEN-003 | Should every interpretation be an independently versioned artifact? | provenance and change-management granularity |
| PRT-OPEN-004 | How compare competing representations without a universal ranking? | disputed multi-stakeholder problems |
| PRT-OPEN-005 | How test semantic fidelity for probabilistic interpretations? | reliable LLM integration |
| PRT-OPEN-006 | What is sufficient adequacy for different classes of downstream activity? | connects PRT to readiness |
| PRT-OPEN-007 | How manage unknown unknowns? | prevents false completeness |
| PRT-OPEN-008 | How does a change in one representation propagate to other models? | invalidation and recomputation semantics |
| PRT-OPEN-009 | How represent normative judgments that cannot be empirically verified? | organizational and societal problems |
| PRT-OPEN-010 | How preserve multiple temporal perspectives (historical truth vs current validity)? | stale information contamination |

Also T18 3.15.1: "I recommend investigating [Representation Integrity] as a core PRT invariant" (hypothesis, not decided). T16 sec 9 lists Volume I completion criteria (see T16-N53).

---

## 9. External claims needing verification

| Claim | Location | Note |
|---|---|---|
| Simon (1973), "The Structure of Ill-Structured Problems", *Artificial Intelligence* 4, 181-201, DOI 10.1016/0004-3702(73)90011-8 | T17 2.14 (1) | Bibliographic detail; plausible, verify. The text attributes to Simon the claim that the well/ill-structured boundary is "not an absolute boundary and depends partly on the capabilities of the problem-solving system", and the states/transformations/test-criteria characterization of well-structured problems (2.5.1) |
| Rittel and Webber (1973), "Dilemmas in a General Theory of Planning", *Policy Sciences* 4, 155-169, DOI 10.1007/BF01405730 | T17 2.5.3, 2.14 (2) | Verify. The seven wicked-problem characteristics given are a loose paraphrase, not Rittel and Webber's ten |
| Checkland (1989) "Soft Systems Methodology", *Human Systems Management* 8(4), 273-289, DOI 10.3233/HSM-1989-8405 | T17 2.14 (3); T18 3.14 (1) | Verify |
| Checkland and Poulter (2010) "Soft Systems Methodology" in *Systems Approaches to Managing Change: A Practical Guide* | T17 2.14 (4) | Verify; no pages or DOI given |
| Ackoff (1974) *Redesigning the Future* | T17 2.14 (5), 2.6 | Verify; the concept of "mess" is attributed here; the text cites it to a single search hit |
| Checkland and Haynes (1994) "Varieties of Systems Thinking: The Case of Soft Systems Methodology", *System Dynamics Review* 10(2-3), 189-197, DOI 10.1002/sdr.4260100207 | T18 3.14 (2) | Verify |
| Checkland (2000) "Soft Systems Methodology: A Thirty Year Retrospective", *Systems Research and Behavioral Science* 17, S11-S58 | T18 3.14 (6) | Verify |
| W3C PROV-DM (2013), PROV Primer (2013) as W3C Recommendations | T18 3.8.3, 3.14 (3-4) | Verify publication years and recommendation status |
| W3C OWL 2 Overview as source for open-world vs closed-world distinction | T18 3.3.3, 3.14 (5) | The distinction itself is standard; the text frames it as "W3C's knowledge representation work" |
| SSM "makes a particularly useful distinction between the real-world situation and the conceptual models" | T18 3.1.1 | Standard SSM teaching; verify against primary source |
| Citation markers (`turn182819search*`, `turn348856search*`) | T17, T18 | Opaque search-result ids from the ChatGPT session. They cannot be resolved offline; each citation should be re-fetched before reuse |

No benchmark numbers, pass rates or product claims appear in this slice. Turn 19 contains only a plan.

---

## 10. Weaknesses (critical read)

1. **Numbering and plan drift (T16 vs T19).** See section 0. A reader cannot trust "Chapter N" cross-references. T19 misnames Ch1 and Ch2, double-counts PRT, and replaces an 18-chapter plan with a 15-chapter plan without saying why or what happened to Verification and conformance (T16 Ch17) and Open research questions (T16 Ch18). Because T16 sec 9 "completion criteria" requires "normative requirements have traceable verification criteria", dropping the conformance chapter from the plan contradicts the stated completion bar.
2. **Duplicate requirement ids with different text** (PRT-REQ-001 x3, PUFE-REQ-001 x2, PD-REQ-001 x2). T16 sec 2 says every requirement "SHOULD be accompanied by an identifier so that it can be traced". The ids cannot trace anything as is. T18 admits only that "final wording ... will be reconciled".
3. **Determinism is asserted in the name and retracted in every definition.** The title says "Deterministic Problem Solving", T16 3.3 limits it to process reproducibility, T18 3.11 makes the representation layer hybrid, and the table shows most semantically important operations (interpretation, extraction, classification, contradiction discovery, formulation, adequacy) are probabilistic or hybrid. The claim "same inputs and deterministic algorithm SHOULD produce the same result" is nearly tautological. T18 3.11.2 requires reproducibility "under the same declared execution environment" but gives no mechanism (pinning, seeding, replay of recorded LLM outputs, content-addressing). The only real mechanism offered is "record the execution metadata", which gives auditability, not determinism. The text itself says reproducibility of the record is not reproducibility of the output.
4. **Verifiability claims with no mechanism.** "Semantic integrity validation identifies the omission" (PRT-T05), "Detect semantic loss", "identify information loss", "detect material inconsistencies", "determine the scope of invalidation": each presumes a checker for meaning-preservation, which is the hard open problem. PRT-OPEN-005 admits "how should semantic fidelity be tested for probabilistic interpretations?" is unsolved, yet 3.2.4 and PRT-REQ-005 make "MUST NOT silently discard a material qualifier" a MUST. "Material" is undefined; no criterion distinguishes a material qualifier from an immaterial one. Same for "material" in dozens of requirements (material uncertainty, material loss, material change).
5. **"Testable wherever practical" (T16-N11) hides that most requirements are testable only by human judgment.** PROB-T01..T10 give scenarios and prose "expected behavior" but no oracle, input corpus, pass criterion or metric. Test PROB-T02 "System does not automatically classify it as a deficiency" is a negative with no definition of "automatically". 2.13 demands success "without relying solely on an LLM's unverified narrative response" with no alternative named.
6. **Circular and overlapping definitions.** Problem (three definitions), Problem Formulation vs Problem Representation vs Problem Model vs Problem Instance vs Problem Dossier. The relation among them is never fixed (T18 PRT-OPEN-002 and T17 "architectural decisions carried forward" admit this). The five-layer model (T18 3.2.3) puts "Problem model" at layer 4, while T17 defines "Problem model" in 2.11.1 as a distinct concept and T17 defines Problem Instance as the versioned container. Is the Dossier the Problem Instance? Not stated.
7. **Two competing tuples** (4.2) with clashing letters and no reconciliation; both are labelled "conceptual", so neither is implementable.
8. **Two orthogonal axes that are not orthogonal.** T18 3.3.1 says semantic type and epistemic status are "independent dimensions", but its own table gives each type its own status vocabulary (Requirement: proposed/approved/mandatory/superseded vs Observation: reported/measured/verified/disputed). Some of those values are lifecycle states (approved, superseded, authorized), not knowledge states. This conflates epistemic status with workflow state.
9. **State vocabularies pile up without a model.** Problem states (T17 2.2.1, 7), structure dimensions (10), maturity (T16 Ch13 plan), epistemic statuses (per type), change types (8), closure outcomes (8), formulation relations (7), perspective states (4). No state machine, transition rule, guard or invariant is given for any of them. "Not necessarily sequential" is stated for problem states but "readiness" gates are promised without defining the states they gate.
10. **PROB-REQ-001 omits a state it lists.** The table has seven states; the requirement lists six and drops "Decision-ready". The architectural-decisions section then restates structure as seven dimensions while the table has ten (2.15 vs 2.5.4).
11. **Scope creep.** A "Deterministic Problem-Solving Engine" spec now includes stakeholder legitimacy, organisational ownership and authority (2.9), value-pluralism ("values, cultural conflicts" in the Ch18 plan), wicked policy problems (urban traffic), and a generic epistemology. T19 pushes the ambition to six volumes including an ERP/enterprise factory. No MVP or prioritised vertical slice is defined; nothing says what the first runnable subset is. [inference] A careful engineer would ask for the smallest end-to-end loop (intake -> dossier -> readiness verdict) before 12 more chapters.
12. **Normative language overloaded.** Many "MUST"s are aspirational capabilities ("MUST be capable of identifying when the stated objective is not the underlying objective", T16-N23) that no test can falsify. Lowercase "must" and "should" appear in normative positions (T16-N5, T18-N39), and T16 sec 2 does not define lowercase.
13. **"Open-world default" is stated as a rule but the cost is not examined.** If every unmentioned proposition stays "unknown", a Dossier never reaches a verdict about completeness (PRT-T10, false completeness 3.9.6). The text does not specify how readiness is ever positively declared. [inference]
14. **Source citations are unreliable as written.** Two inconsistent search-result id schemes, a Checkland 1989 paper cited for a point (Ch2) and a thirty-year retrospective (Ch3) for another, and the Rittel/Webber wicked-problem list reduced to seven from ten. Treat citations as leads, not evidence.
15. **Representation Integrity (T18 3.15.1)** is introduced as a "core invariant" with nine properties but the text itself says it is "stronger than ordinary data provenance". It is a wish list: "what changes would invalidate it" (item 9) is undecidable in general for most claims. No operational definition of "demonstrate".
16. **Counting and status are inflated.** T19 calls the first three chapters "completed" while each carries status "Draft 0.1 ... ontology, formal semantics and operational contracts remain to be developed". "Completed" in T19 conflicts with T17/T18 closing statuses.
17. **Human approval points are vague.** Accepted/approved are states but "who is authorized" is deferred to unnamed later "governance and factory volumes" (2.9.2), yet PUFE-REQ-007 already needs "user-approved formulation".

---

## 11. Mapping to the TaskSpec effort

Reference: `/home/snoorullah/work/dots/docs/taskspec/map.md` and `GLOSSARY.md`. Tickets cited by number/slug as they exist under `docs/taskspec/issues/`. Observation: DPSE is about understanding and formulating a *problem* upstream of work; TaskSpec is about the contract for a *unit of work* (a Task), and is downstream of that. The overlap is mostly in "what must be nailed down before work is delegated". [inference]

### 11.1 SUPPORTS (a TaskSpec decision that this slice backs up)

| TaskSpec item | DPSE evidence | Note |
|---|---|---|
| Ticket 02 "What must every TaskSpec state?" (eight required fields; tests must fail at the base) and Glossary **Gate** (fail at base, pass with reference, fail against stub) | DPSE PRT-REQ-014..016 and PUFE-REQ-008..010: adequacy/readiness is purpose-dependent, with explicit conditions and unresolved issues rather than an opaque score; PRT-T10 "decision-ready model from incomplete info -> adequacy exposes gaps" | Same stance: "ready" is a checkable condition list, not a number |
| Glossary **Boundary** (write scope vs read scope), **Asset**, **Limits** | DPSE boundary types (2.8.2) and PROB-REQ-008/009 (record material boundary assumptions and excluded consequences); "boundary blindness" failure mode (3.9.5) | TaskSpec's write-scope/read-scope split is a concrete, enforceable special case of DPSE's boundary types |
| Ticket 17 priority models ("ordinal arithmetic forbidden", "the output is a tier and a queue position, not a score") and map decision "effort share is explicitly not progress" | DPSE PUFE-REQ-009, 3.5.2 (no single fidelity score), 3.6.2 (adequacy dimensions "not averaged into one universal score"), 2.9.3 ("MUST NOT manufacture consensus by averaging incompatible values into an arbitrary score") | Independent convergence on "no composite score" |
| Ticket 31 grounding impact ("six grounds ... taken as a max and never summed"; agents may fetch evidence but never author a tier) and ticket 09 | DPSE 3.3 (confidence is not evidence; "a single confidence percentage MUST NOT substitute for the underlying evidence and reasoning"); 3.4 evidence vs assertion | Supports grounded rather than asserted scores |
| Ticket 02 "estimates are the validator's output, never the author's" and map "authoring is Claude, validator checks" | DPSE 3.11.1: the LLM proposes, a deterministic layer registers; "The LLM should not be able to silently rewrite the authoritative representation" | Same architecture: probabilistic author, deterministic checker |
| Ticket 13 "What does the validator check, and what does it output?" ("failure modes must be data, not prose") and Glossary **Run** typed stop reasons | DPSE failure modes with named safeguards (3.9), conformance tests with expected behaviours (2.13, 3.13), 3.11 table splitting deterministic vs probabilistic operations | The deterministic/hybrid/probabilistic table is a useful template for deciding which validator checks are pure functions |
| Ticket 20 controlled languages / ticket 07 fixed vocabulary / **Register** (append-only, stable ids) and ticket 06 notation | DPSE sec 2 keyword table (RFC-style) and requirement ids; "register" of claims/evidence/assumptions/unknowns/contradictions planned in Ch14 | Both borrow RFC 2119 verbs and stable requirement ids; ticket 29 (verifying RFC 2119 words) is the counterexample that the other DPSE keywords cannot be checked |
| Ticket 08 hierarchy ("every level carries a spec; four edge types; blocks acyclic") and ticket 30 level set | DPSE 2.6 Problem System (graph, not tree; multiple parents) and 2.6.4 hierarchy; 4.4 "Decomposition MUST NOT automatically imply independence" | Supports TaskSpec's edge types and its noted open amendment (member-of edge: one item belonging to several parents). Note TaskSpec requires **exactly one named parent** for a Task, DPSE explicitly allows multiple parents; see 11.2 |

### 11.2 CONTRADICTS (or is in tension with)

| TaskSpec decision | DPSE position | Tension |
|---|---|---|
| Glossary **Task**/**Parent**: "exactly one named parent" | T17 2.6.4: "One problem may belong to multiple parent problem systems"; "contextual relationships, not necessarily a strict tree" | Not a real contradiction if Problem != Task [inference], but if DPSE problems become Goals/Epics above Tasks, ticket 30's "member-of edge" must be added. Flags the open amendment on ticket 08 |
| Ticket 02 "closed schema" and ticket 06 "typed closed record with controlled-English slots" | T16 5.4, T17 2.5.2: representation "progressively constructed"; open-world default; PRT-REQ-006 | A closed schema assumes the shape is known up front. DPSE is built for ill-structured input. They do not conflict if DPSE sits upstream and TaskSpec is the closed downstream artifact. [inference] |
| Ticket 03 "What does deterministic mean for a Task" (open, decided from experiment; candidates: deterministic verdict vs deterministic output) | T16 3.3 / T18 3.11.2: determinism = reproducible process under declared environment; stochastic output explicitly not guaranteed | Closest match is "deterministic verdict". DPSE's reproducibility-of-the-record vs of-the-output distinction is exactly the verdict/output split. It supports, but it also pre-judges ticket 03, which the user said to decide from experiment |
| Map note "Authoring: Claude drafts TaskSpecs from the user's intent" and Out of scope "TaskSpecs written by hand or by cheap models" | DPSE T16 3.6 requires the system to *challenge* the user's framing before solving; "MUST NOT silently impose its own interpretation" | Map assumes the intent is taken as the contract source; DPSE says the intent may be a solution in disguise. See 11.3 for what TaskSpec lacks |

### 11.3 EXTENDS (concepts TaskSpec lacks)

| DPSE concept | Candidate TaskSpec home | Notes |
|---|---|---|
| **Request vs need vs desired outcome vs symptom vs diagnosis vs proposed intervention** (T16 4.1) | Ticket 11 "authoring and approval"; `outcome` field in ticket 02 | TaskSpec has an `outcome` field but no rule that the outcome is not a proposed intervention. Many of the 7 failed delegate specs (ticket 14) may be intervention-as-outcome. Worth a validator check: outcome sentence states an observable condition, not an implementation. [inference] |
| **Assertion vs evidence vs inference vs hypothesis vs unknown** (PRT-REQ-001 T16/6.2) | Ticket 07/**Controlled slot** and the **Register** | A claim-status tag on spec statements, particularly "assumption" statements. The TaskSpec has no place for stated assumptions or unknowns, only assets, tests, boundary, size |
| **Assumption registry with dependency-aware invalidation** (PRT-REQ-022..023, 3.8.4) | Map "Not yet specified: Task state and history"; **TaskSpec revision history**; ticket 08 edges | When a TaskSpec is revised, which child Tasks, tests and Runs depend on the invalidated assumption? TaskSpec has `blocks` edges but no "depends on assumption" link. Strong candidate for a field and an edge type |
| **Readiness as purpose-dependent, with conditional hand-off** (PUFE-REQ-008..011; PRT-REQ-014..016) | Ticket 13 validator; "unfit/fit" verdict | The validator emits fit/unfit. DPSE suggests three outcomes: ready, conditional (with recorded residual uncertainty), blocked (with blocking gaps and contradictions named). Matches the user's acceptance "flags unfit and passes a rewrite" but adds the conditional middle case |
| **Closure outcomes** (resolved, mitigated, accepted-as-residual-risk, deferred, superseded, abandoned, inconclusive, reopened) (T17 2.11.3) | "Task state and history" (unspecified in map) and typed stop reasons on **Run** | A ready-made vocabulary for Task terminal states beyond `passed`. Note: *Run* stop reasons describe attempts; closure outcomes describe the Task |
| **Local vs global optimization warning** (PROB-REQ-006) | Ticket 09 impact/risk, ticket 08 hierarchy | A Task could pass its own tests and harm its parent. Impact "inherits as ceiling multiplied by whether parent fails without this child" is a partial answer; DPSE adds the check that the child doesn't degrade a sibling's objective |
| **Source-vs-derived separation and original-statement preservation** (PRT-REQ-001/004/005, PUFE-REQ-001) | Authoring path: user intent -> TaskSpec | TaskSpec map says Claude drafts from intent, but doesn't require the original intent be stored and linked. Add a `source` Ref (immutable pin) to the user's words so the TaskSpec can be audited against the intent (semantic compression failure 3.9.2 is exactly "the spec dropped a qualifier") |
| **Epistemic-status-preserved-through-derivation** (3.9.3) | Decomposition from Goal to Sprint to Task (ticket 08/30) | When a parent hypothesis ("this will reduce latency") is decomposed into a Task, the Task must not state it as fact. TaskSpec has no hypothesis flag |
| **Bitemporal records** (event time vs learned time) | Map: "Task state and history"; ticket 27 reference management (re-resolve drift checks) | Revision history should keep when something was true vs when the spec learned it; relevant to Reference drift |
| **Open-world vs closed-world declaration** | **Boundary** read scope, ticket 02 | "Every relevant file is listed" is a closed-world assumption about the repo. TaskSpec's "default-deny" (ticket 29: "MAY is unnecessary under default-deny") is closed-world by design; DPSE says declare such assumptions explicitly. Already matched in spirit |
| **Perspective / stakeholder / consensus status** (PRT-REQ-008..010) | Ticket 11 authoring and approval; "the user approves" | Today a single approver. DPSE's separation of "authority vs evidence" and "agreement/disagreement/silence" has no counterpart. Low priority for a single-user factory [inference] |
| **PROV-style provenance** (entity/activity/agent/derivation) | Ticket 12 task system; `dots-task` record; ledger | A Run is an activity, the executor is an agent, the TaskSpec and diffs are entities. W3C PROV vocabulary could name the ledger's records. [inference] |
| **Hybrid determinism table** (3.11) | Ticket 13 validator design | Classifies each check as deterministic (schema, identity, hashing, size), probabilistic (outcome sentence reads as intervention?), or hybrid. Useful to separate the pass/fail validator from advisory lints |

### 11.4 Not applicable / out of scope for TaskSpec

Stakeholder legitimacy, wicked policy problems, value-pluralism, Problem Dossier internals, causal-inference limits, unknown unknowns. [inference] They belong to a layer above the Goal/Sprint levels, if anywhere, and match the map's "Out of scope: work-intelligence layer".

### 11.5 Terminology collision to avoid

DPSE "Problem Dossier" / "formulation" vs TaskSpec "Task" / "TaskSpec". DPSE "readiness" vs TaskSpec "fit". DPSE `PRT-T**` and `PROB-T**` tests vs TaskSpec "Task-level test" (a scenario about observable outcome, not a conformance test of the system). DPSE "assumption" has no TaskSpec counterpart. DPSE "MUST/SHOULD/MAY" vs TaskSpec "MUST and MUST NOT the only obligation verbs" (ticket 07/29: the rest of RFC 2119 was dropped; DPSE keeps SHOULD, SHOULD NOT, MAY and adds PROPOSED and OPEN).

---
End of extract F.
