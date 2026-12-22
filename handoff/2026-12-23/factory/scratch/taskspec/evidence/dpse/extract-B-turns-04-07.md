# Extract B: DPSE turns 04-07 (PRIVATE, git-excluded; do not commit)

Slice: turn-04 (Problem Representation Model + PUFE loop), turn-05 (PRT v0.1), turn-06 (strongdm/attractor and strongdm/cxdb), turn-07 (Problem Representation Ontology v0.1, five-domain test).
Markers: [inference] = my own reading. [VERIFY] = external claim needing verification.

---

## 1. Section map

**Turn 4** (user: "Nice. What's next then?")
- Opening: PUFE needs a fundamental model of a problem before methodologies
- 1. Establish the five dimensions of a problem (Intent, Reality, Diagnosis, Direction, Uncertainty)
- 2. Introduce competing problem hypotheses (Kubernetes example, hypotheses A-D)
- 3. Define the PUFE operating loop (mermaid flowchart)
- 4. Then research the foundations (6 research domains, ordered)
- My recommendation: deliverable is "DPSE - Problem Representation Theory (PRT)" (7 things it must establish)

**Turn 5** (user: "makes sense, go ahead") - "DPSE - Problem Representation Theory (PRT), Conceptual draft v0.1"
- Preface: problem formulation is its own discipline (Ananth/Baer/Deichmann 2024)
- 1. What is a problem, fundamentally? (4 concepts)
- 2. The philosophical foundations (ontology/epistemology/axiology/methodology)
- 3. Actual content of a problem representation (9 dimensions); ends vs means table
- 4. Problem discovery, framing and formulation (3 activities; deliberate vs emergent; co-evolution)
- 5. Represent knowledge without confusing it with truth (Toulmin; atomic knowledge object; PROV)
- 6. Causal reasoning: symptoms vs causes
- 7. Several legitimate perspectives (stakeholders)
- 8. Problem boundaries and problem classes (boundary YAML; 7-dimension structure profile)
- 9. How should PUFE decide what to investigate next? (VOI; inquiry types)
- 10. The core representation should be a graph, not just a document
- 11. What happens when the user doesn't know what they want? (4+1 intent conditions)
- 12. Worked example: the Kubernetes request
- 13. When is a problem sufficiently understood? (readiness profile; Blocked/Conditional/Ready)
- 14. The resulting PUFE architecture (mermaid)
- 15. Fundamental design principles for PRT (10 invariants)
- 16. Where we have arrived; recommended next step (formal ontology + 5-domain test)

**Turn 6** (user asks if strongdm/attractor and/or strongdm/cxdb can help)
- Summary verdict
- 1. Attractor: execution and orchestration layer (table; A deterministic routing, B parallel, C human-in-loop, D recovery; limitation; verdict)
- 2. CXDB: context, history and branching layer (branching; immutability; limitation)
- 3. How they fit together in DPSE (layer diagram; three-graph table)
- 4. The architecture I'd recommend (responsibility table)
- 5. What I would reuse and what I would not
- 6. Strongest recommendation: study before defining execution architecture (Exercises A, B, C)

**Turn 7** (user: keep Attractor/CXDB aside; build the formal ontology) - "DPSE - Problem Representation Ontology, Conceptual ontology specification Draft v0.1"
- Preface: correction (claims/evidence/assumptions/conclusions are roles, four dimensions)
- 1. Ontology design principles (8)
- 2. Fundamental entities: eight modules A-H
- 3. Relationships: six families (3.1-3.6) plus qualified relation assertions
- 4. The epistemic model (4.1 no single truth field; 4.2 context; 4.3 valid_time vs recorded_time)
- 5. Competing formulations (5.1 data model; 5.2 comparison; 5.3 preserve original)
- 6. Gap, question, investigation model (6.1 taxonomy; 6.2 question vs investigation; 6.3 gap lifecycle; 6.4 prioritize by decision impact)
- 7. Versioning and invalidation (7.1 what is versioned; 7.2 revision model; 7.3 invalidation not deletion; 7.4 common envelope)
- 8. Stress test against five problem types (Tests 1-5)
- 9. Results of the five-domain test
- 10. Ontology validation rules (PRT-001..016; contradiction/disagreement/conflict; OWL vs SHACL)
- 11. Recommended ontology architecture (core + modules + domain profiles)
- 12. How to formalize technically (RDF/OWL/SHACL/PROV-O/SOSA-SSN, not committed)
- 13. What we have established (status table; three conclusions)
- 14. What comes next (4 steps; competency questions)

---

## 2. Defined terms

| Term | Definition (turn) |
|---|---|
| PUFE | Problem Understanding & Formulation Engine. "PUFE must not merely understand the problem the user describes. It must investigate whether that description is a defensible representation of the problem the user needs solved." (T4). Turn 5: "Uses [PRT] to interpret, investigate, challenge and formulate problems." |
| DPSE | Turn 5: "Takes authorized formulations and performs systematic solution discovery, validation and decision analysis." Downstream engines named in T6: Problem Intelligence -> Solution Discovery -> Validation & Decision Intelligence. |
| PRM (Problem Representation Model) | T4: the five-dimension model (Intent, Reality, Diagnosis, Direction, Uncertainty). Later replaced in T5 by a nine-dimension "problem representation" content model; PRM is never mentioned again. [inference: PRM superseded by PRT without saying so] |
| PRT (Problem Representation Theory) | T4: deliverable establishing 7 things (what a problem consists of; how dimensions relate; statements to traceable knowledge; competing interpretations; assumptions/contradictions/gaps; what to learn next; when mature). T5: "the theory of how DPSE constructs, questions, maintains and validates its understanding of a problem - not merely a schema". T5 s16: "PRT: Defines what constitutes a problem representation and how it should be structured." |
| Problem situation | The real-world situation, system or circumstances someone is concerned about (T5). |
| Problem representation | A model of the situation: what is happening, who is affected, what matters, what is known, what might explain it. A "provisional model of reality" (T5). |
| Problem formulation | A particular, reasoned statement of what needs to change, why, for whom, under what conditions (T5). |
| Problem-solving task | The specific work authorized to investigate or achieve that change (T5). Note: this is NOT TaskSpec's "Task"; see section 11. |
| Problem finding / framing / formulating | Activity 1 Discovery (recognize something may be wrong); Activity 2 Divergence (explore views, boundaries); Activity 3 Convergence (develop and compare explanations) (T5). |
| Deliberate vs emergent formulation | Deliberate: understand/represent before developing solutions. Emergent: initial representation refined through experiments, prototypes, candidate solutions (T5). |
| Knowledge object | Atomic traceable object per meaningful statement, 12 fields (T5, section 4 below). |
| Symptom / Association / Causal hypothesis / Intervention hypothesis | Four distinct things to represent: observed undesirable condition; co-occurring conditions; one condition may produce another; changing a factor is expected to change the outcome (T5). |
| Need / Desired outcome / Objective / Metric / Acceptance threshold / Constraint / Preference / Proposed means | T5 ends-vs-means table. Example: Need=handle more traffic; Proposed means=Adopt Kubernetes. |
| Stakeholder representation | Per stakeholder: Position, Interest, Values, Knowledge, Authority, Exposure, Constraints (T5). |
| Problem-structure profile | Multi-dimension assessment replacing single label well-/ill-defined/wicked (T5). |
| VOI / Net VOI | Value of Information. "Net VOI = Expected decision improvement - Investigation cost"; "conceptual expression" only (T5). |
| Formulation readiness profile | Multi-dimension (11) readiness assessment; states Blocked / Conditional / Ready (T5). |
| Intent conditions | Articulated, Partially articulated, Unsettled, Conflicted (+ fifth: knows immediate outcome, not broader implications) (T5). |
| Qualified relation assertion | Important relationships stored with origin, argument/evidence, scope, epistemic assessment, time, counterarguments, not as unqualified edges (T7). |
| valid_time / recorded_time | Bitemporal: when the condition existed in the world vs when DPSE learned/recorded it (T7). |
| Contradiction / Disagreement / Conflict | Contradiction: two propositions cannot both be true under same scope, time, conditions. Disagreement: two agents assert differently; may not be logically incompatible. Conflict: two objectives/preferences/requirements cannot both be satisfied or compete for limited resources (T7). |
| Superseded / Invalidated / Withdrawn / Rejected | Superseded: newer version replaces older for current use. Invalidated: earlier result can no longer safely support dependent reasoning. Withdrawn: authorized actor or source retracts. Rejected: assessed and not accepted (T7). "Should never be treated as interchangeable." |
| PRT invariants | The 16 validation rules PRT-001..016 (T7). Note: T5 s15 also calls its 10 design principles "foundational invariants". Two different lists share the word. |
| Domain profile | Optional extension module over PRT Core (software, product, org, science, math/optimization) (T7). |
| Attractor / CXDB | See section 9; as characterised by the model only. |
| Three graphs | Workflow graph (what happens next; Attractor), Knowledge graph (what we know/believe; PRT ontology), History DAG (how investigation evolved; CXDB) (T6). |

Terms defined twice / inconsistently:
- "Problem representation" is five dimensions (T4), then nine dimensions (T5 s3), then eight ontology modules (T7). Never reconciled. T5 says "These are not nine stages. They are nine aspects" but T4's five dims are not mapped to the nine.
- "Invariants": T5 s15 (10 principles) vs T7 s10 (PRT-001..016). Not cross-referenced.
- "Competing formulations": T4 calls them "hypotheses A-D" ("Candidate problem formulations"); T5 distinguishes hypothesis (causal) from formulation. T4's "Hypothesis A: Deployment pipeline is the bottleneck" is a formulation by T5/T7 standards. [inference]
- "Assumption": T5 treats as a kind of knowledge status ("Epistemic status: ...assumed"); T7 corrects it to a role (AssumptionUse), "an assumption is a role, not necessarily an inherently uncertain proposition". T7 explicitly corrects T5/T4's four-category taxonomy.
- "Epistemic status": T5 knowledge object status list (asserted, supported, verified, disputed, contradicted, inferred, assumed, unknown) vs T7 EpistemicAssessment list (unassessed, unsupported, provisionally_supported, supported, corroborated, disputed, contradicted, inconclusive, unverifiable_in_current_context). Different value sets; T7 mentions "verified" only conditionally.
- "Task": T5 "Problem-solving task" vs TaskSpec "Task". Different meanings.

---

## 3. Normative statements

(IDs T{turn}-N{seq}. Verbatim or near-verbatim; model uses "should/must" mostly as design stance, not a formal MUST register.)

**Turn 4**
- T4-N1: "These dimensions must remain separate, but connected."
- T4-N2: "PUFE must not mistake the proposed technology for the actual objective."
- T4-N3: "PUFE shouldn't immediately produce one supposedly definitive interpretation of the user's problem. It should be able to maintain multiple plausible formulations"
- T4-N4: "problem understanding is not a one-time parsing operation. New evidence from solution discovery and validation must also be capable of changing the original formulation."
- T4-N5: "PUFE must not merely understand the problem the user describes. It must investigate whether that description is a defensible representation of the problem the user needs solved."
- T4-N6: Gate in loop: "Operator authorizes formulation?" No -> back to investigate; Yes -> versioned Problem Dossier -> DPSE.
- T4-N7: "Only after this foundation is sound should we build the Methodology Atlas."

**Turn 5**
- T5-N1: "the representation must be treated as a provisional model of reality, not as reality itself."
- T5-N2: "a problem cannot be adequately represented using facts and goals alone." DPSE "needs to model reality, knowledge and values separately."
- T5-N3: "A proposed means must not automatically become a requirement."
- T5-N4: "PUFE should establish an appropriate initial understanding, not demand perfect understanding before allowing exploration." It should select deliberate/emergent/hybrid "according to uncertainty, stakes, reversibility and information availability."
- T5-N5: "Every meaningful statement extracted by PUFE should become a traceable knowledge object."
- T5-N6: "avoid a simplistic fact: true/false field."
- T5-N7: "Provenance must be a first-class feature." (Must answer 7 provenance questions: who asserted, where from, observed/measured/researched/inferred, which evidence, which assumptions, which later conclusions depend, what downstream needs reconsideration.)
- T5-N8: "A conclusion without a traceable derivation should be treated very differently from one supported by an auditable evidence chain."
- T5-N9: "An observed problem is not necessarily an explanation of that problem."
- T5-N10: "represent causal relationships separately from ordinary relationships." Causal edge should carry: observed vs hypothesized; mechanism; conditions; supporting/contradictory evidence; confounders/alternatives; what observation/experiment could distinguish explanations.
- T5-N11: "avoid assuming that every problem has one root cause."
- T5-N12: "the representation must remain method-independent."
- T5-N13: "PUFE must be capable of representing unresolved stakeholder disagreements rather than automatically manufacturing consensus."
- T5-N14: stakeholder facets "should not be collapsed into one generic stakeholder profile."
- T5-N15: "a boundary should be explicit and versioned."
- T5-N16: "avoid treating well-defined, ill-defined and wicked as three mutually exclusive categories."
- T5-N17: "The system should generate questions from identified gaps, not from a generic questionnaire." A question should state: which uncertainty; which formulation/decision might change; why not establishable from available evidence; what happens if unanswered.
- T5-N18: "I would make the underlying representation a typed, provenance-aware knowledge graph, with documents and reports generated as different views of that graph." (Doc "shouldn't be the fundamental storage model.")
- T5-N19: "competing formulations should share the evidence and context they reference, rather than creating separate isolated copies of the entire problem."
- T5-N20: "An inferred motivation must always remain an inference." PUFE must distinguish: explicitly said / system thinks / user confirmed / unresolved.
- T5-N21: "discovering intent is an interactive process, not just an extraction task."
- T5-N22: "No universal numerical score should decide [readiness]." Readiness "should be appropriate to the intended downstream operation." Gate: "Ready for what, under which assumptions, and with what remaining uncertainty?"
- T5-N23..N32 (the ten "foundational invariants of DPSE", s15), verbatim:
  - N23 Preserve the source: Never lose the original user input or its context.
  - N24 Separate assertion from evidence.
  - N25 Separate ends from means.
  - N26 Preserve multiple interpretations: Do not prematurely commit to a single formulation.
  - N27 Represent stakeholder perspectives.
  - N28 Expose reasoning: Record the assumptions and evidence connecting observations to conclusions.
  - N29 Make uncertainty explicit: Never manufacture completeness or certainty.
  - N30 Investigate proportionately: depth reflects uncertainty, consequences, reversibility and cost.
  - N31 Never silently reframe: Significant changes to the problem formulation must remain visible and subject to authorization.
  - N32 Allow continuous revision: New evidence from any DPSE stage can reopen the formulation.
- T5-N33: Honest limit: "DPSE cannot guarantee that it will discover every hidden issue or unknown unknown."

**Turn 6**
- T6-N1: PUFE "should not automatically select one when several formulations remain plausible. We should preserve all viable hypotheses." (re Attractor fan-in best-candidate)
- T6-N2: "CXDB should not be the authoritative source of the current problem model." Current accepted formulation obtainable directly from canonical PRT store; CXDB records how it was produced.
- T6-N3: "I would not use CXDB as the sole underlying store for PRT."
- T6-N4: "Trying to make one graph perform all three jobs would introduce unnecessary coupling." (three-graph separation)
- T6-N5: "I would not immediately start implementing either one." Study first (Exercises A-C).
- T6-N6 (responsibility table): Build own: PUFE, PRT, Decision engine. Study Attractor closely: workflow executor. Evaluate CXDB: context/history store. Separate object storage: evidence storage.

**Turn 7**
- T7-N1: "Claims, evidence, assumptions and conclusions should not be four mutually exclusive types of information." Ontology must separate four dimensions: (1) what something says (semantic content), (2) where it came from (source/provenance), (3) how it is being used (assertion, assumption, hypothesis, evidence, conclusion), (4) what we currently know about it (epistemic assessment). "This separation is foundational."
- T7-N2: Rule 1: "Evidence is not the same thing as a conclusion."
- T7-N3: Rule 2: "An assumption is a role, not necessarily an inherently uncertain proposition."
- T7-N4: Rule 3: "A conclusion must have a derivation."
- T7-N5: Rule 4: "Never assign one global confidence score to a proposition." Four distinct things: interpretation confidence, evidence quality, epistemic assessment, decision relevance.
- T7-N6: "Authorization must be distinct from epistemic confidence."
- T7-N7: "Do not create a single universal truth-status field." (separate status dimensions A-D)
- T7-N8: Every epistemic assessment must answer: what exactly is assessed; which scope/conditions; which evidence; by whom/what; when; which method; which limitations. "We should not promote a scoped observation into a universal proposition."
- T7-N9: "all time-sensitive assertions, observations and assessments support both [valid_time and recorded_time]."
- T7-N10: Competing formulations "should be a first-class part of the ontology, not a feature added later."
- T7-N11: "I would not collapse these [comparison criteria] into one weighted score by default."
- T7-N12: "The original formulation supplied by the user must never be silently replaced." Each generated alternative must have stable identity, derivation history, differences from original, supporting/opposing evidence, assumptions, status and authorization history.
- T7-N13: "the problem case has a stable identity, but its understanding evolves through immutable revisions."
- T7-N14: "Invalidation is not deletion." Seven steps: preserve old hypothesis; record contradictory evidence; update epistemic assessment; create new formulation revision; identify dependents; mark affected conclusions for reassessment; re-evaluate downstream decisions.
- T7-N15: A revision "should record" 8 items (what changed, why, trigger, which propositions/assumptions changed, which formulations affected, which earlier conclusions invalidated, which assessments repeated, who authorized).
- T7-N16: "Epistemic status should not be placed in this universal envelope because not every entity has an epistemic status."
- T7-N17: Architectural constraints (5): domain profile may extend core but not redefine meaning of fundamental entities; extension optional unless required; specialized data retains native precision; profiles can exchange common concepts; "PRT should not require a specific storage technology or programming language."
- T7-N18: "I would not yet commit to this stack [RDF/OWL/SHACL]." "A property graph or relational representation could also implement the conceptual ontology."
- T7-N19: "The system must establish scope and context before declaring any two statements contradictory."
- T7-N20: "Passing the structural validation does not establish that a claim is true."
- T7-N21: "the ontology does not make natural-language interpretation deterministic. It makes the resulting representation explicit and structurally verifiable."
- T7-N22: Next-step recommendation: "formalize the vocabulary and relationship semantics next, before touching implementation."
- T7-N23: "We should not declare the ontology successful simply because it can store the five examples. It must be able to answer meaningful questions about them."
- T7-N24: PRT-001..PRT-016 (verbatim list):
  - PRT-001 Every extracted semantic element must have traceability to a source fragment or a recorded generation activity.
  - PRT-002 Every interpretation must identify the source fragment it interprets.
  - PRT-003 Every assertion must identify the proposition, its source or origin, and its asserting agent where known.
  - PRT-004 Evidence must be distinguished from the proposition it is being used to support.
  - PRT-005 An evidential support relationship must be qualified by its scope and assessment.
  - PRT-006 Every derived conclusion must have a traceable inference or argument, unless explicitly classified as an unverified assertion.
  - PRT-007 Every assumption must identify the formulation or inquiry branch in which it is used.
  - PRT-008 Every material hypothesis must specify its scope and proposed means of investigation, or explain why it cannot be tested.
  - PRT-009 Every candidate formulation must identify its purpose, scope, target and current status.
  - PRT-010 Every material gap must identify what it affects and why it matters.
  - PRT-011 Every question must identify the gap, claim or decision it is intended to address.
  - PRT-012 Every investigation must record its purpose, method, inputs and outcome, including unsuccessful outcomes.
  - PRT-013 Every authorized formulation must identify the authority and intended downstream operation.
  - PRT-014 Every significant status transition must retain its previous status, new status and reason.
  - PRT-015 No causal relationship may be represented as established solely because two events are associated or sequential.
  - PRT-016 No absence of information may automatically be interpreted as evidence that a proposition is false.

---

## 4. Models

### 4.1 T4: Five dimensions of a problem (PRM)

| # | Dimension | Question | Contents |
|---|---|---|---|
| 1 | Intent | What does the user actually want? | goals, desired outcomes, motivations, priorities, preferences, values, non-goals |
| 2 | Reality | What is happening? | current state, observations, facts, evidence, context, stakeholders, environmental conditions |
| 3 | Diagnosis | Why is the current state problematic? | symptoms, causes, causal hypotheses, dependencies, constraints, conflicts, consequences |
| 4 | Direction | What does the user believe should be done? | proposed solutions, preferred approaches, existing decisions, mechanism assumptions, alternative interventions |
| 5 | Uncertainty | What don't we know? | missing info, unverifiable claims, competing interpretations, unknown dependencies, unresolved questions, evidence gaps |

Decomposition of "I need Kubernetes because our deployments are unreliable, and we're expecting ten times the traffic": an unarticulated intended outcome; claim about current state; proposed technology; implied causal relation; future expectation; assumptions/questions.

Competing hypotheses example (T4): original "Our deployments are unreliable. We need Kubernetes." -> A deployment pipeline is the bottleneck; B application architecture limits scalability; C operational practices cause release instability; D Kubernetes is genuinely required by target operating model -> investigation/evidence, "keep unresolved alternatives alive."

T4 research agenda (ordered): 1 Problem representation and epistemology; 2 Intent and goal elicitation; 3 Requirements and constraints engineering; 4 Diagnostic and causal reasoning; 5 Problem framing and reframing; 6 Interactive information elicitation.

### 4.2 T5: Four concepts; four philosophical pillars; nine dimensions

Philosophical pillars (from Smith & Shaw 2019 [VERIFY]): Ontology (what exists), Epistemology (what can we know and how), Axiology (what matters to whom), Methodology (how to investigate/structure).

Nine dimensions of representation:

| # | Dimension | Represents |
|---|---|---|
| 1 | Context and boundaries | domain, environment, system boundaries, time horizon, scale, external dependencies |
| 2 | Actors and perspectives | users, stakeholders, decision-makers, affected parties, interests, authority |
| 3 | Current reality | observations, events, symptoms, measurements, trends, current state |
| 4 | Intent and values | needs, desired outcomes, objectives, priorities, preferences, non-goals |
| 5 | Explanatory model | causes, mechanisms, relationships, dependencies, competing causal hypotheses |
| 6 | Proposed directions | suggested solutions, preferred technologies, existing approaches, previous attempts, alternatives |
| 7 | Boundaries of feasibility | hard/soft constraints, resources, capabilities, legal and ethical limits |
| 8 | Knowledge and uncertainty | evidence, claims, assumptions, inferences, disagreements, unknowns, unverifiable statements |
| 9 | Consequences and risks | expected results, unintended effects, trade-offs, externalities, reversibility, second-order consequences |

"Not nine stages... nine aspects... The model therefore needs to be relational."

Ends vs means table: Need (handle substantially more traffic) / Desired outcome (10x traffic reliably) / Objective (defined throughput and availability targets) / Metric (rps, latency, error rate) / Acceptance threshold (min throughput, max latency) / Constraint (no additional ops staff) / Preference (prefer open source) / Proposed means (adopt Kubernetes).

Problem-structure profile (7 dims):

| Dimension | States |
|---|---|
| Goal clarity | Clear -> partially clear -> ambiguous |
| Causal understanding | Established -> partial -> unknown -> disputed |
| Solution knowledge | Known -> uncertain -> unexplored |
| Stakeholder agreement | Aligned -> divergent -> conflicting |
| Evidence availability | Abundant -> incomplete -> inaccessible |
| Environmental stability | Stable -> changing -> highly dynamic |
| Reversibility | Reversible -> costly to reverse -> irreversible |

### 4.3 T5: Knowledge object (atomic) - 12 fields

Identity (stable id); Proposition (exact claim); Classification (observation, causal claim, goal, prediction, preference, requirement...); Origin (speaker/doc/source/system); Source location (text span/passage/record); Scope (population, system, circumstances, time); Epistemic status (asserted, supported, verified, disputed, contradicted, inferred, assumed, unknown); Evidence; Reasoning (warrant, assumptions, derivation); Qualification (conditions, limitations); Relationships (dependencies, contradictions, implications); History (status changes, revisions, justification). Statuses/classifications are "a proposed DPSE vocabulary, not an existing universal standard."

Toulmin elements: Claim, Grounds, Warrant, Backing, Qualifier, Rebuttal.

Proposition decomposition example ("slow because PostgreSQL is poorly optimized"): claim about observed performance; causal hypothesis; interpretation of DB config; prediction about intervention.

### 4.4 T5: Causal model
Four representational things (symptom, association, causal hypothesis, intervention hypothesis). Causal edge attributes listed in T5-N10. Example graph: deployment failures = observed symptom; configuration drift and inconsistent release procedures = possible causes; database bottleneck = separate performance symptom.

### 4.5 T5: Stakeholder facets (7)
Position, Interest, Values, Knowledge, Authority, Exposure, Constraints. Disagreement typing: fact disagreement -> evidence process; priority disagreement -> value/decision process; authority disagreement -> governance/negotiation. Person describing a problem is not necessarily owner / decider / affected / implementer / best-informed.

### 4.6 T5: Boundary YAML
```yaml
problem_boundary:
  domain: application_performance
  system_scope: null
  included_entities: []
  excluded_entities: []
  affected_population: []
  geographic_scope: null
  time_horizon: null
  external_dependencies: []
  exclusions_rationale: []
  boundary_owner: null
```

### 4.7 T5: Inquiry types (8)
Semantic clarification; Intent elicitation; Factual verification; Causal investigation; Boundary investigation; Stakeholder inquiry; Alternative exploration; Experimental inquiry. Actions beyond asking: research a claim, inspect data, run experiment, compare explanations. T7 6.4 extends to: asking, researching, observing, measuring, experimenting, simulating, formally proving.

### 4.8 T5: Graph structure and relations
Graph regions: Problem situation (context, boundaries, temporal scope); Stakeholders; Observations; Objectives; Constraints; Hypotheses; Interventions; cross-cutting Evidence and provenance; Competing problem formulations (views over same situation).
Relations (T5, "proposed, not a fixed universal ontology"): supports, contradicts, derived_from, causes, contributes_to, depends_on, constrains, benefits, harms, measures, proposes, belongs_to, excludes.
Views generated from the graph (9): NL summary; stakeholder map; claim and evidence register; assumption and contradiction graph; causal hypothesis map; objective and constraint model; gap and investigation register; comparison of alternative formulations; decision-ready problem dossier.

### 4.9 T5: Intent conditions

| Condition | Meaning | Response |
|---|---|---|
| Articulated | knows desired outcome | capture and validate meaning |
| Partially articulated | knows some outcomes, not priorities/trade-offs | explore priorities and success criteria |
| Unsettled | knows something must change, cannot describe outcome | explore scenarios, alternatives |
| Conflicted | wants possibly incompatible outcomes | surface conflict, establish priorities |
| (fifth) | knows immediate outcome, not broader implications | [no row; example: cut costs while raising operational risk] |
Elicitation devices: contrasting scenarios, concrete examples, trade-off comparisons, boundary cases, alternative formulations, small prototypes/experiments.

### 4.10 T5: Worked example (Kubernetes)
Input: "Our deployments are unreliable. We're expecting ten times the traffic, and I think we need Kubernetes. We can't hire additional operations engineers."
Extracted: deployments unreliable = observed-state claim; 10x = forecast (timeframe/basis unknown); need Kubernetes = proposed intervention; cannot hire = stated resource constraint (scope needs confirmation).
Implicit assumptions (4): K8s improves deployment reliability; solves capacity; current infra cannot accommodate growth; K8s won't create unacceptable ops burden.
Underlying objectives (4): improve release reliability; accommodate traffic; limit ops workload; avoid staffing increase.
Formulations: A Release engineering; B Scalability; C Operational efficiency; D Platform strategy. "Not mutually exclusive."
Gaps (7): meaning of unreliability; current deployment architecture; cause of release failures; measurable meaning of 10x; current bottleneck; existing ops workload; K8s mandatory or preferred.

### 4.11 T5: Formulation readiness profile (11 dims) and gate

| Dimension | Readiness question |
|---|---|
| Intent | desired outcome sufficiently understood and authorized? |
| Context | situation and boundaries sufficiently represented? |
| Stakeholders | materially affected perspectives identified? |
| Objectives | outcomes and success criteria clear? |
| Constraints | actual constraints distinguished from preferences? |
| Evidence | important claims supported or qualified? |
| Causality | causal explanations distinguished from observations? |
| Alternatives | credible alternative formulations considered? |
| Uncertainty | material unknowns and assumptions visible? |
| Consequences | significant risks and trade-offs understood? |
| Traceability | each important conclusion traceable to origin and reasoning? |

Gate states: **Blocked** (critical ambiguity/conflict/missing info prevents responsible progression) -> back to gap/inquiry planning; **Conditional** (proceed with explicit qualifications; assumptions/risks/questions remain visible) -> qualified dossier; **Ready** (sufficiently formulated for the next operation; operator has authorized the specified next step) -> dossier. Readiness is relative to the intended downstream operation (e.g., ready for investigation, not for irreversible migration).

### 4.12 T7: Ontology, eight modules (entities and attributes)

**Module A - Problem and situation**

| Entity | Definition | Attributes |
|---|---|---|
| ProblemCase | complete inquiry into a situation; persistent container, not the problem statement | ID, title, initiating concern, purpose, owner, creation date, lifecycle |
| ProblemSituation | real or hypothesized situation examined; exists independent of whether understood | description, domain, relevant time period, affected systems, observed state |
| Context | circumstances | environment, location, time horizon, operating conditions |
| Boundary | declared scope | included elements, exclusions, rationale, scope level |
| ContextEntity | entity relevant to situation | type, identity, properties, relationships |
| Actor | person/org/autonomous system | role, identity, authority, capabilities |
| Stakeholder | actor with interest/exposure | interests, values, expectations, exposure, authority |

**Module B - Source and semantic interpretation**

| Entity | Definition | Attributes |
|---|---|---|
| SourceArtifact | original material | source type, URI/location, author, timestamp, version, integrity hash |
| SourceFragment | identifiable part | start/end location, quotation, timestamp, speaker, language |
| CommunicativeAct | what source is doing linguistically | assert, deny, ask, request, suggest, prefer, hypothesize, instruct |
| Interpretation | candidate semantic reading of a fragment | structured meaning, ambiguity, language, parser/model, interpretation status |
| SemanticElement | normalized unit extracted | type, meaning, scope, conditions, temporal qualifiers |

Example: "We need faster deployments" -> shorter execution time; higher frequency; shorter lead time code-to-prod; less human intervention.

**Module C - Propositions, assertions, epistemic knowledge**

| Entity | Definition | Attributes |
|---|---|---|
| Proposition | structured truth-apt statement | subject, predicate, object, qualifiers, scope, temporal applicability |
| Assertion | agent's communicative commitment to a proposition | agent, source, polarity, modality, time, qualification |
| EvidenceItem | material that may support/challenge | type, source, content, method, provenance, integrity |
| Observation | recorded observation/measurement | target, property, value, unit, time, method, measurement uncertainty |
| EvidenceAssessment | evaluation of evidence relevance/quality for a proposition | method, assessor, scope, limitations, result |
| Argument | structured justification premises->conclusion | premises, warrant, backing, conclusion, qualifiers, rebuttals |
| EpistemicAssessment | what is currently justified about a proposition | status, scope, basis, assessor, time, limitations |
| AssumptionUse | record that a proposition is provisionally accepted for a purpose | reason, scope, dependent formulation, consequences if false |
| Hypothesis | proposition proposed for investigation/testing | explanation/prediction, expected observations, testability, scope |
| Inference | reasoning operation deriving a proposition | premises, rule, assumptions, result, agent or method |

"PostgreSQL is causing our application latency" can simultaneously be: proposition; assertion; hypothesis; assumption in a candidate solution; conclusion from observations; disputed claim elsewhere.

**Module D - Intent, value, requirements**

| Entity | Definition | Attributes |
|---|---|---|
| Need | underlying concern/desired capability/unmet condition | origin, stakeholder, rationale, priority |
| Goal | desired state/outcome | target state, stakeholder, timeframe, scope |
| Objective | more specific goal | target, magnitude, conditions, timeframe |
| ValuePreference | preference/value used to evaluate alternatives | direction, priority, stakeholder, trade-off conditions |
| SuccessCriterion | condition to judge acceptability | metric, threshold, method, context |
| Requirement | sufficiently precise normative statement expressing a need and constraints/conditions | subject, required behaviour, condition, verification method, source need |
| Constraint | limits acceptable solution space | type, scope, severity, negotiability, authority, rationale |
| NonGoal | explicitly excluded outcome | exclusion, rationale, authority, affected objectives |

**Module E - Formulations and explanatory models**

| Entity | Definition | Attributes |
|---|---|---|
| ProblemFormulation | structured candidate representation of what to investigate/explain/change/decide | frame, issue, scope, objectives, constraints, assumptions, hypotheses |
| FormulationComponent | part of a formulation | role, referenced entity, inclusion/exclusion status |
| CausalModel | proposed causal mechanisms | variables/factors, causal links, boundary assumptions, feedback |
| CausalHypothesis | proposed causal relationship | cause, effect, mechanism, conditions, evidence, alternatives |
| AlternativeFormulation | materially different interpretation | differences, rationale, evidence, limitations |
| CandidateIntervention | proposed action/mechanism | target, mechanism, expected outcomes, assumptions, risks |

**Module F - Gaps and inquiry**

| Entity | Definition | Attributes |
|---|---|---|
| KnowledgeGap | deficiency or ambiguity in current representation | type, description, significance, affected entities, status |
| Question | information request to reduce a gap | target, rationale, addressee, expected answer type |
| Investigation | activity to acquire/test information | purpose, method, scope, inputs, cost, expected information value |
| InvestigationResult | output | findings, evidence, failed tests, limitations, unresolved issues |
| InquiryBranch | independently maintained line of investigation | parent branch, formulation, working assumptions, current state |

**Module G - Decisions and authorization**

| Entity | Definition | Attributes |
|---|---|---|
| FormulationDecision | formal decision on how to proceed | decision, decision-maker, rationale, conditions, date |
| Authorization | approval for a specific downstream activity | authorized formulation, permitted activity, limits, authority |
| ReadinessAssessment | maturity for a particular next step | intended operation, blocking issues, qualifications, assessment |
| AcceptedRisk | known unresolved risk accepted by authorized actor | risk, consequence, owner, rationale, review trigger |

**Module H - Provenance, lifecycle, versioning**

| Entity | Definition | Attributes |
|---|---|---|
| ProvenanceRecord | origin and derivation history | source, creator, activity, timestamp, derivation |
| Revision | immutable change to an instance or formulation | previous version, new version, change reason, author, time |
| StatusTransition | change in lifecycle or epistemic status | previous status, new status, reason, supporting evidence |
| DependencyRecord | dependencies between conclusions, assumptions, decisions | dependent entity, prerequisite, dependency type |
| InvalidationRecord | previous conclusion needs reconsideration | trigger, affected entities, reason, required action |

T7 Domain-profile entity additions (from tests): FormalModel with subtypes CausalModel, StatisticalModel, MathematicalModel, OptimizationModel, SimulationModel, ConceptualModel. Optimization profile: DecisionVariable, Parameter, ObjectiveFunction, ConstraintExpression, FeasibleRegion, CandidateSolution, OptimalityCertificate, SensitivityAnalysis. Note: CausalModel appears both as a Module E entity and as a FormalModel subtype. [inference: overlapping placement]

### 4.13 T7: Relationship families (complete)

**3.1 Context/structural:** occursWithin, hasBoundary, includes/excludes, affects, partOf, dependsOn, interactsWith (no causality asserted).
**3.2 Semantic/provenance:** derivedFrom, interprets, assertedBy, supportedBySource, generatedBy, usedBy, wasRevisedFrom.
**3.3 Epistemic/argumentative:** supports, contradicts (cannot both hold under same applicable conditions), refutes, undercuts (attacks reasoning), assumes, inferredFrom, qualifies, rebuts.
**3.4 Intent/normative:** seeksToAchieve, motivatedBy, measuredBy, satisfies, constrainedBy, conflictsWith, prioritizedOver, authorizedBy.
**3.5 Causal/explanatory:** causes, contributesTo, mediates, moderates, correlatesWith, explains.
**3.6 Inquiry/lifecycle:** identifiesGap, asksAbout, investigates, produces, updates, supersedes, invalidates, branchesFrom, mergesInto.

Qualified relation example: `Database saturation -> increases -> API latency`; type: causal hypothesis; source: distributed tracing investigation; evidence: correlated DB wait times and API latency; scope: checkout API, peak traffic; alternative: external service delays; assessment: provisionally supported; limitation: causality not isolated experimentally.

### 4.14 T7: Four lifecycles / status vocabularies (state sets; NO transitions given)

| Lifecycle | States |
|---|---|
| A Interpretation status | candidate, ambiguous, clarification_requested, confirmed, rejected, superseded |
| B Epistemic assessment | unassessed, unsupported, provisionally_supported, supported, corroborated, disputed, contradicted, inconclusive, unverifiable_in_current_context ("verified" only when verification procedure and acceptance condition defined) |
| C Hypothesis lifecycle | proposed, awaiting_investigation, under_investigation, provisionally_supported, provisionally_rejected, inconclusive, accepted_for_scope, withdrawn, superseded |
| D Formulation lifecycle | draft, candidate, under_review, active_for_investigation, conditionally_authorized, authorized, rejected, merged, superseded, withdrawn |
| E Gap lifecycle (6.3) | main path: identified -> prioritized -> queued -> under_investigation -> partially_resolved -> resolved; extras: accepted_unresolved, deferred, unresolvable, reopened |

T7 itself says "detailed lifecycle transition rules" are still to define (s13/s14 step 3). Only the gap main path is ordered.

### 4.15 T7: Formulation data model (17 fields)
id; problem_case_id; statement; formulation_kind (diagnosis, explanation, design, decision, optimization, exploration, etc.); target_situation; scope; primary_need; objectives; success_criteria; constraints; hypotheses; assumptions; known_gaps; supporting_evidence; alternative_explanations; limitations; status; parent_revision.

Formulation comparison criteria (10, no default collapse to score): alignment with intent; explanatory adequacy; evidence support; assumption burden; scope completeness; stakeholder coverage; constraint compatibility; residual uncertainty; consequences of being wrong; investigation cost.
Example formulations: A Database performance; B End-to-end application performance (no PostgreSQL assumption); C Infrastructure economics (objective = cost efficiency).

### 4.16 T7: Gap taxonomy (14 types) and gap record
Semantic ambiguity; Missing information; Evidence gap; Causal gap; Contradiction; Boundary gap; Stakeholder gap; Intent gap; Requirement gap; Measurement gap; Model gap; Feasibility gap; Temporal gap; Value conflict.

Gap YAML (as shown): id GAP-001; type causal_gap; description "The source of API latency is not established."; affects [FORMULATION-001, HYPOTHESIS-003]; materiality high; blocking_for [database_migration_decision]; status open; investigation_options [distributed_trace_analysis, database_wait_analysis, controlled_load_test]. Labelled "illustrative, not a universal scoring scheme."

Question vs Investigation: question has target/rationale/addressee/expected answer type; investigation has purpose/method/scope/inputs/cost/expected info value. A question can address several gaps; an investigation can answer a question partially/completely/not at all; investigations can create new questions.

Prioritization questions (6): which decisions/formulations depend on the gap; could resolving change belief/action; consequence of being wrong; what investigation could resolve; its cost; cheaper route?

### 4.17 T7: Versioning table

| Object | Versioning requirement |
|---|---|
| Original source | Immutable; corrections are new source artifacts |
| Interpretation | New interpretation when meaning/ambiguity changes |
| Proposition | Keep identity if semantic content unchanged; new proposition when meaning changes |
| Assertion | Append new assertions, corrections, retractions |
| Evidence | Preserve artifact; update assessments separately |
| Hypothesis | History of investigation and epistemic assessments |
| Formulation | New version or competing branch |
| Gap | Preserve status transitions and resolution history |
| Investigation | Preserve inputs, methods, results, execution history |
| Decision | Record each decision and rationale; never silently overwrite |

Common record envelope (11 attrs): id; entity_type; created_at; created_by; source_refs; scope; valid_time; recorded_time; lifecycle_status; revision; supersedes.

### 4.18 T7: Five-domain test results

| Test | Statement | Verdict | Domain extension named |
|---|---|---|---|
| 1 Software troubleshooting | checkout API slow after deploy; PG probably responsible; <500 ms no downtime | core fits | SoftwareComponent, DeploymentEvent, Incident, TelemetryObservation, Trace, FailureMode, ServiceLevelObjective |
| 2 Product design | users abandon onboarding; make simpler | core fits | UserSegment, UserJourney, UserTask, ProductConcept, Prototype, UsabilityFinding, MarketEvidence |
| 3 Org strategy | cut opex 20% no layoffs no service degradation | core fits, richer stakeholder support | OrganizationalUnit, Capability, BusinessProcess, ResourceAllocation, StrategicOption, Scenario, PerformanceIndicator |
| 4 Scientific investigation | does X reduce Y under Z | core fits + observation/experiment profile (SOSA/SSN) | ResearchQuestion, ScientificHypothesis, Construct, Variable, Sample, Protocol, ExperimentalCondition, Dataset, StatisticalResult, UncertaintyModel |
| 5 Constrained optimization | optimal allocation max returns within budget/risk | core fits, needs math modelling profile | DecisionVariable, Parameter, ObjectiveFunction, ConstraintExpression, FeasibleRegion, CandidateSolution, OptimalityCertificate, SensitivityAnalysis (+FormalModel family) |

Cross-domain finding: "PRT needs a general model and formal-expression layer, with specialized domain profiles."

### 4.19 T7: Architecture and technology table
Core: ProblemCase, ProblemSituation, Context, Boundary, Actor, Stakeholder. Modules: Semantic (sources, fragments, interpretations, assertions); Epistemic (propositions, evidence, assessments, arguments, hypotheses); Intent (needs, goals, objectives, requirements, constraints); Formulation (formulations, causal models, models, interventions); Inquiry (gaps, questions, investigations, results); Governance (decisions, authorization, readiness). Cross-cutting: provenance, versioning, temporal validity, dependencies, invalidation. Note: modules here are 6+cross-cutting, versus 8 modules A-H earlier in same turn. [inference: second grouping not reconciled with first]

Candidate stack (not committed): RDF (entity/relationship model), OWL 2 (class/property semantics), SHACL (structural validation), PROV-O (provenance), SOSA/SSN (observation/measurement), typed math expression model, JSON/YAML views generated from canonical model.
Three-way separation: ontology reasoning (what can be inferred) / structural validation (does representation satisfy rules) / evidence assessment (is knowledge justified).

### 4.20 T7: Competency questions (acceptance tests for PRT)
What is the actual objective and who established it? Which claims are unsupported? What evidence supports an explanation? Which conclusions depend on a specific assumption? What alternative formulations remain viable? Which missing information could change the next decision? What changed between formulation versions? Which conclusions became invalid after new evidence?

T7 next steps (4): 1 Vocabulary and identity spec (freeze definitions; define when two records are the same thing); 2 Formal relationship spec (domains, ranges, qualifiers, cardinality, validity rules); 3 Lifecycle and temporal spec (exact transitions, revision rules, branching, invalidation propagation); 4 Competency-question testing; five domains as regression suite.

T7 status table: entity categories Defined; attributes "Initial definitions"; relationships six families; claims/evidence/assumptions/conclusions Separated; competing formulations first-class; hypothesis lifecycle Defined; epistemic assessment Defined independent of lifecycle; gap/question/investigation Defined; versioning/invalidation Defined; cross-domain "Tested across five domains"; invariants initial 16; formalization "Identified, not committed". Self-admitted gaps: entity identity, formal relationship semantics, cardinality, mathematical expressions, detailed lifecycle transition rules. "I would not call this a finalized machine-readable ontology yet."

---

## 5. Diagrams

| # | Turn | Type | Shows |
|---|---|---|---|
| 1 | T4 | box/grid (not mermaid) | Five dimensions stack |
| 2 | T4 | box/grid | Original statement -> hypotheses A-D -> investigation and evidence |
| 3 | T4 | mermaid flowchart (below) | PUFE operating loop |
| 4 | T5 | mermaid flowchart | Framing -> formulation: problem situation -> symptoms -> alternative frames -> competing models -> evidence -> viable? -> retain/converge -> proposed formulation -> operator review |
| 5 | T5 | mermaid | Causal example (deployment failures, config drift, release procedures, DB bottleneck) |
| 6 | T5 | box | Graph conceptual structure |
| 7 | T5 | mermaid | PUFE architecture (below) |
| 8 | T6 | box | Three branching interpretations fork from shared start |
| 9 | T6 | box stack | PUFE / PRT / Attractor-inspired executor / CXDB-inspired store / downstream DPSE |
| 10 | T7 | mermaid | Revision model |
| 11 | T7 | mermaid | Software troubleshooting relationships |

T4 loop (mermaid, verbatim logic):
```
User input -> Extract statements and intent -> Construct problem representation
-> Generate competing interpretations -> Identify assumptions, conflicts and gaps
-> Investigate and ask targeted questions -> Update evidence and formulations
-> {Sufficient understanding?} No -> Generate competing interpretations
                               Yes -> Present problem formulations
-> {Operator authorizes formulation?} No -> Investigate and ask targeted questions
                                      Yes -> Versioned Problem Dossier -> DPSE
```

T5 architecture (mermaid, condensed): NL input and context -> Semantic interpretation -> Typed knowledge graph -> four analyses (context/boundary; intent/stakeholder; evidence/epistemic; assumption/causal) -> Problem finding -> Problem framing (generate alternatives) -> Competing problem hypotheses -> Gap and inquiry planning -> Research/questions/observations/experiments -> back to graph. Also hypotheses -> Problem formulating -> Candidate formulations -> Readiness and authorization gate; Blocked -> gap/inquiry planning; Conditional/Ready -> Qualified problem dossier -> DPSE Problem Intelligence -> Solution discovery and validation; new evidence or failed assumptions -> graph.

T7 revision model (mermaid): Problem Case -> Revision 1 -> Initial formulation -> New evidence discovered -> Revision 2 -> {Revised causal model, Alternative formulation} -> New readiness assessment -> Authorization decision -> DPSE hand-off.

T7 software test graph: Deployment event -> Latency increase; Database workload -.causal hypothesis.-> Latency increase; Distributed traces -> Evidence -> Problem formulation; Goal (<500 ms) and No downtime -> Problem formulation.

T6 three-graph table: Workflow graph (what next) = Attractor; Knowledge graph (what we know/believe/infer/question) = PRT ontology; History DAG (how investigation evolved) = CXDB.

---

## 6. Methods and techniques

| Method / framework | Role in text | Stage |
|---|---|---|
| Problem finding / framing / formulating (Ananth, Baer, Deichmann 2024) | Defines 3 distinct activities; divergence then convergence | PUFE phases |
| Problem Structuring Methods (PSM); Smith and Shaw 2019 | Four philosophical pillars as foundational framework; stakeholder-view making | PRT foundation |
| ISO/IEC/IEEE 29148 | Requirements engineering definition; need vs requirement; traceability | Intent module, needs/requirements |
| NASA Systems Engineering Handbook | Need -> goals/objectives -> assumptions/constraints -> technical requirements tracing | Intent module |
| Toulmin argument model | Claim/Grounds/Warrant/Backing/Qualifier/Rebuttal | Argument entity; making assumptions visible |
| W3C PROV / PROV-O | Provenance: entities, activities, agents, derivations | Cross-cutting provenance; candidate format |
| Causal inference (association vs intervention) | Distinguish symptom/association/causal/intervention hypothesis; specify intervention and outcome | Diagnosis |
| Five Whys, causal graphs, systems analysis, experiments | Named as "eventually available methods"; representation method-independent | Later methodology atlas |
| Value of Information (Chater, Crocker, Pickering) | Chooses next inquiry by expected decision improvement minus cost | Inquiry planning |
| Problem-solution co-evolution; deliberate vs emergent formulation | Downstream evidence can reopen the problem; prototypes elicit preferences | Loop and elicitation |
| OWL 2 | Formal class/property semantics; open-world | Candidate formalization |
| SHACL | Structural validation of graph | Candidate formalization; maps to PRT invariants |
| RDF | Graph model | Candidate |
| SOSA/SSN | Observation/sample/sensor/procedure model; precedent for lightweight core + modules | Scientific profile |
| Competency-question testing | Acceptance tests for ontology | Next step |
| Bitemporal modelling (valid_time/recorded_time) | Not named as such by the text [inference] | Envelope |
| Methodology Atlas | Deferred: "Only after this foundation is sound should we build the Methodology Atlas." | Later |
| Attractor-style DOT workflow runner | Execution layer reference | Control plane |
| CXDB-style immutable Turn DAG | History/provenance store reference | History |

---

## 7. Decisions and rejected alternatives

**Settled (by user acceptance in conversation)**
- T4: PRT before Methodology Atlas; PUFE maintains competing formulations; loop includes operator authorization before Problem Dossier. User: "Nice... What's next" then T5 "makes sense, go ahead".
- T5: graph (not document) is the canonical representation; documents are views. 10 invariants. Readiness is a profile, not a score.
- T7: user says "this is good. keep it to the side" about T6 (Attractor/CXDB set aside) and chooses to proceed to the ontology.

**Rejected / ruled out (by the model; user not shown objecting)**
| Rejected | Why | Turn |
|---|---|---|
| One definitive problem interpretation up front | premature commitment | T4 |
| Single maturity ladder | different forms of incompleteness (evidence rich, intent poor and vice versa) | T5 s13 |
| Single numeric readiness score | no universal score; readiness depends on downstream operation | T5 |
| `fact: true/false` field | cannot hold supported/contradicted/scoped | T5 |
| Single label well-/ill-defined/wicked | mixed problems | T5 |
| Document as storage model | dossier is a view | T5 |
| Assuming a single root cause | multiple interacting causes | T5 |
| Four mutually exclusive types (claim/evidence/assumption/conclusion) | they are roles/uses | T7 |
| One global confidence score | four distinct quantities | T7 |
| One universal truth-status field | four lifecycles | T7 |
| Collapsing formulation comparison into weighted score by default | hides trade-offs | T7 |
| Committing to RDF/OWL/SHACL now | conceptual ontology first; property graph or relational possible | T7 |
| CXDB as sole PRT store / authoritative current-state | it is a turn-DAG, no semantic edges; avoid replay to learn current belief | T6 |
| Attractor fan-in selecting a single best candidate | PUFE must keep plausible alternatives | T6 |
| One graph for workflow, knowledge, history | coupling | T6 |
| Immediately implementing Attractor or CXDB | study first | T6 |
| Putting epistemic status in the universal record envelope | not every entity has one | T7 |

---

## 8. Open questions (raised or deferred by the text)

- T4: all six research domains not yet researched (T5 only partly covers them).
- T5: "Which dimension set is authoritative" never asked. [inference]
- T5: how readiness is computed per downstream operation (no mechanism given); how "sufficient understanding?" in the T4 loop is decided.
- T5: Net VOI "requires defensible outcome probabilities, utilities and costs"; none specified.
- T6: whether Attractor's graph supports dynamically generated investigations, nested workflows, feedback loops, long human waits (Exercise A).
- T6: CXDB operational characteristics, schema evolution, concurrency, retention, integration with separate PRT store (Exercise B).
- T6: how cxtx-captured agent sessions map into DPSE typed records.
- T6: CXDB single-tenant limits if DPSE becomes multi-user.
- T7 self-listed: entity identity (when are two records the same), formal relationship semantics, cardinality, mathematical expressions, lifecycle transition rules, branching and invalidation propagation, competency-question testing.
- T7: interpretation of mathematical/formal expressions "retaining native precision" has no spec.

---

## 9. External claims needing verification

**Attractor and CXDB: everything is the model's characterisation; verify against the repos themselves. Citation markers (turn358842view0 etc.) appear but I cannot confirm what those sources contained.**

| # | Claim (turn) | Verify |
|---|---|---|
| E1 | strongdm/attractor is "a DOT-based pipeline runner that executes AI workflows as directed graphs"; node = operation, edges determine next (T6) | read repo README/spec |
| E2 | Attractor "explicitly covers LLM tasks, conditional routing, human review, parallel execution" (T6) | spec |
| E3 | Attractor separates node execution from routing; engine evaluates outgoing edge conditions "using a defined priority sequence"; LLM produces outcome, engine picks next step (T6 A) | spec section on edge selection |
| E4 | Parallel handler "creates isolated context copies for branches, runs them independently and collects outcomes"; fan-in "can select a best candidate" (T6 B) | spec |
| E5 | Attractor defines an "interviewer interface" with freeform questions, multiple choice, confirmation (T6 C) | spec |
| E6 | Attractor checkpoints after node completion recording completed stages, retry counters, context, logs; has retries/failure handling, graph validation, artifact store (T6 D and table) | spec |
| E7 | The Attractor repo "contains natural-language specifications for building the system, rather than a ready-made executable workflow engine. It explicitly invites users to implement their own version using a coding agent." (T6) | repo contents; this materially affects reuse |
| E8 | Attractor license Apache 2.0 (T6) | LICENSE |
| E9 | strongdm/cxdb is "an AI context store" with "immutable Turn DAG combined with a content-addressed blob store" (T6) | README |
| E10 | CXDB supports branch from any prior turn, append, content-addressed dedup, typed payloads/schema evolution, per-branch history retrieval, visualization (T6) | README/docs |
| E11 | Branching is efficient because a new context points to an earlier immutable turn without copying history (T6) | architecture doc |
| E12 | "Branch-as-edit" approach preserves old history (T6) | docs |
| E13 | "A context identifies a branch head. It explicitly avoids exposing a general structural graph API." (T6) | docs |
| E14 | CXDB v1 spec has no general query language, distributed replication, or multi-tenant isolation (T6) | docs |
| E15 | CXDB "has an actual Rust/Go/React implementation" (T6) | repo languages |
| E16 | CXDB license Apache 2.0 (T6) | LICENSE |
| E17 | `cxtx` captures Claude and Codex sessions into CXDB (T6) | repo |
| E18 | Both are by StrongDM (T6); user supplied URLs; the model "inspected" repos per its opening message, but turn text shows only citation refs; not independently confirmed here | confirm repos exist and are as described |

**Literature and standards (T5, T7)**
| # | Claim | Turn |
|---|---|---|
| E19 | 2024 integrative review by Ananth, Baer and Deichmann identifies problem finding/framing/formulating as distinct; framing divergent, formulation convergent; warns against premature frame reduction | T5 preface, s4 |
| E20 | Smith and Shaw 2019 literature review uses ontology/epistemology/axiology/methodology to examine PSMs | T5 s2 |
| E21 | ISO/IEC/IEEE 29148 definition scope (discovery ... management) and requirement = need + constraints/conditions | T5 s3, T7 |
| E22 | Chater, Crocker and Pickering "rational inquiry" describes choosing information gathering by expected informational value and cost | T5 s9 |
| E23 | W3C PROV data model/PROV-O entities, activities, agents; supports trust assessments | T5 s5, T7 |
| E24 | Toulmin model elements | T5, T7 |
| E25 | OWL 2 is open-world and not meant as required-field validation; SHACL validates graph structure | T7 s10 |
| E26 | NASA SE Handbook distinguishes needs from goals/objectives and traces technical requirements to stakeholder expectations | T7 s3 |
| E27 | W3C SOSA/SSN models observations, samples, sensors, procedures, observed properties; modular design | T7 Test 4 |
| E28 | Research distinguishes deliberate vs emergent formulation; deliberate approaches reduce misformulation risk (citation refs only; no author named) | T5 s4 |
| E29 | PSM literature: traditional optimization assumes sufficiently well-defined problem (refs only) | T5 s7 |

No benchmark numbers or percentage claims appear in this slice.

---

## 10. Weaknesses

1. **Representation model drifts without reconciliation (T4 -> T5 -> T7).** Five dimensions, then nine, then eight modules, then six modules plus cross-cutting. No mapping table between them. T4's PRM silently disappears.
2. **Determinism/verifiability claimed with no mechanism for the hard part.** Structural validation (SHACL-style, PRT-001..016) checks that fields exist, not that content is true. T7 admits this ("Passing structural validation does not establish that a claim is true"), but the whole "PUFE must investigate whether description is defensible" promise rests on LLM interpretation, which T7 s12 admits stays non-deterministic. The decisive judgments (is the evidence relevant; which formulation is viable; readiness) have no algorithm.
3. **"Sufficient understanding?" is an undefined decision node** in the T4 loop and the T5 readiness gate. T5 refuses a numeric score but offers no alternative procedure, so the loop has no termination criterion. [Also risk: infinite questioning vs premature convergence.]
4. **Schema bloat and over-modelling (T7).** ~50 entities, ~50 relations, four lifecycles, 14 gap types, 16 invariants, bitemporal envelope, qualified relation assertions, for a v0.1 "conceptual" draft. Scope creep from "understand a problem" to a general epistemology/argumentation/provenance/GRC platform. No evidence any of it is needed for a first useful system. [inference]
5. **Five-domain test is weak.** "Core model fits" is asserted by listing a domain table and then naming 7-10 required domain extension entities per domain (Test 4/5 add whole new profiles). The criterion "without forcing unnatural structure" is never defined; the model marks all five green by its own judgement, with no competency questions run (those are deferred to step 4). It is a plausibility argument, not a test. Also the five were chosen by the model; no adversarial or non-technical example (e.g. a vague personal decision) is tried.
6. **Overlapping and circular entities.** `AssumptionUse` vs `Hypothesis` vs `Proposition` vs `Assertion` vs `Argument`/`Inference`; `Requirement`/`Constraint`/`SuccessCriterion`/`Objective` boundaries are fuzzy; `Question` vs `Investigation` blur (asking a stakeholder is an investigation by T7's own text: "Asking a stakeholder... is one inquiry"). `CausalModel` appears twice. `Hypothesis` has its own lifecycle that duplicates `EpistemicAssessment` states (`provisionally_supported`, `inconclusive` appear in both). [T7 4.1]
7. **Lifecycles are state lists, not state machines.** No transitions, guards, or authority for any of the four+1 lifecycles; the only invariant (PRT-014) just says to log transitions. T7 admits this is future work, but claims "Hypothesis lifecycle: Defined" in the status table.
8. **Self-declared "Defined/Tested" status overstated (T7 s13).** The table says "Entity attributes: Initial definitions established", "Cross-domain applicability: Tested across five domains", while later admitting identity, cardinality, semantics are missing. The 16 invariants are not given a checking mechanism or example.
9. **Authorization vs ownership of truth.** "Operator authorizes formulation" appears (T4, T5, T7 Module G) but who the operator is, how multiple-stakeholder authorization works (T7 Test 3 mentions "may require more than one stakeholder"), and how "never silently reframe" is enforced technically are unspecified.
10. **VOI is not computable here (T5 s9).** Net VOI formula requires probabilities and utilities the system will not have; T5 concedes it is conceptual. T7 6.4 turns it into six qualitative questions, which is a heuristic, not VOI. No stopping rule.
11. **Attractor/CXDB assessment (T6) is secondary-source and partially circular.** The model rates both "Strong architectural fit" before establishing requirements; Attractor is a spec with no executable, per its own admission (E7), so "reuse" really means "reimplement from a prose spec". "Branch from any turn" is mapped to "competing problem formulations" without evidence that CXDB branch semantics (single parent pointer) support `mergesInto`, which T7 requires. T6 has no mechanism for merging branches back (CXDB DAG described as turn with parent pointer). [inference]
12. **Three-graph separation creates a consistency burden.** Workflow graph, knowledge graph, and history DAG must stay in sync; the text asserts decoupling is good but does not specify how the canonical PRT store and the CXDB history are kept consistent (which is authoritative on conflict; replay/rebuild).
13. **Source citations appear as opaque refs.** T5-T7 rely on `<Cite refs=...>` markers; the extract cannot confirm any underlying source says what is attributed. Several claims (e.g. E28, E29) have no named author.
14. **Terminology reuse collision.** "Problem-solving task" and "Task", "Authorization", "Gate", "Readiness", "Run/Investigation", "Invariants" all overlap with TaskSpec vocabulary but with different meaning.
15. **Style claim "I distinguish established theory from my proposed design choices" is only partially honoured.** The statuses, relation names and classifications are flagged "proposed", but the nine dimensions, 7 stakeholder facets, 11 readiness dims are asserted without grounding.

---

## 11. Mapping to the TaskSpec effort

Sources read: `/home/snoorullah/work/dots/docs/taskspec/map.md` (tickets 01-32 decisions) and `GLOSSARY.md` (Task, TaskSpec, Run, Parent, Reference slot, Asset, Ref, Base, Boundary, Task-level test, Limits, Register, Controlled slot, Gate). I did not read individual issue files; ticket numbers below come from the map.

### SUPPORTS

| DPSE item | TaskSpec decision it supports |
|---|---|
| T5 invariant "Preserve the source"; PRT-001/002 source traceability; T7 SourceArtifact with integrity hash | Ticket 02 (id + hash; closed schema); Ticket 27 / Glossary Ref (immutable pin, canonical-form hashing) |
| T7 "Revision without erasure"; immutable revisions; Revision/StatusTransition | Map "Task state and history" (not yet specified): a Task endures while its spec is revised; ticket 01 "TaskSpec... revisable while the Task endures". Gives a ready pattern: stable identity + immutable revisions + status transition log |
| T7 Constraint vs Requirement vs NonGoal; T5 ends vs means | Ticket 02 `boundary` (write scope vs read scope); `outcome`; "tests must fail at the base". Supports separating outcome (end) from method (means) in a spec |
| T5 "Never silently reframe", operator authorization, T7 Authorization/FormulationDecision | Ticket 11 Authoring and approval; map "Claude drafts, user approves"; Glossary Gate |
| T7 qualified relation assertions; PRT-005 support must carry scope | Ticket 31 grounding: "agents may fetch evidence but never author a tier"; evidence carries provenance |
| T5 readiness profile / Blocked-Conditional-Ready, "ready for what" | Ticket 13 validator (fit/unfit) and Ticket 02 "tests must fail at base": both are fitness-for-next-step gates. Conditional state resembles validator warnings. [inference] |
| T7 Source/Interpretation separation ("faster deployments" has 4 meanings) | Ticket 07 fixed vocabulary / controlled slots, ticket 20 controlled languages (ambiguity killers) |
| T7 "no single numeric score; keep dimensions visible" | Ticket 17 priority models: "ordinal arithmetic forbidden; output is a tier and queue position, not a score"; Ticket 31 "max, never summed" |
| T7 gap record with `blocking_for` and `affects`; PRT-010 | Ticket 08 `blocks` edge (acyclic), "needs"/"human-needs" optional field in Ticket 02 |
| T7 Gap/Question/Investigation separation and typed results incl. failed investigations (PRT-012) | Glossary Run: typed stop reasons (`passed`, `gate_failed`, ...), failures are Runs too |
| T6 three-graph separation (workflow vs knowledge vs history) | Map separation of TaskSpec (contract) vs Run (attempt) vs reference layer (own map) vs work-intelligence layer (out of scope) |
| T6 Attractor "LLM outcome, engine decides routing" | Ticket 03 "what deterministic means" (deferred: determinism of traversal vs content) and map's validator-is-deterministic principle |

### CONTRADICTS (or pulls against)

| DPSE item | TaskSpec position | Note |
|---|---|---|
| T5/T7: "Preserve multiple interpretations; do not commit prematurely"; interpretations stay `ambiguous` | Ticket 07/20: unapproved word fails with replacement named; controlled vocabulary closes ambiguity at the slot | DPSE keeps ambiguity alive; TaskSpec forbids it in the contract. They apply to different stages (understanding vs contract), so reconcile as: DPSE = upstream of TaskSpec, TaskSpec = post-authorization. [inference] |
| T7 breadth: ~50 entity ontology with RDF/OWL candidate stack | Ticket 06/15/32: YAML, typed closed record, Pydantic->JSON Schema first, CUE second; "closed schema"; subtypes "add and narrow only" | DPSE is open-world extensible; TaskSpec is closed. Also DPSE "domain profiles extend core" is close to TaskSpec subtypes narrowing only. Different extension rule. |
| T7 "never assign one global confidence score" vs TaskSpec Ticket 16 estimates | Ticket 02: estimates are the validator's output; Ticket 16 reference-class lookup with support labels | Mostly compatible; DPSE's four-way confidence split has no TaskSpec counterpart. |
| T6 recommends adopting/evaluating CXDB and Attractor | Map: "The earlier work-factory map is evidence only... open to re-derivation"; Ticket 32 harness-language; Ticket 22 experiment harness | Adopting an external executor/store is not in TaskSpec scope; evidence-only. |
| T5 readiness "no numeric score" | Map Ticket 02/13: validator checks deterministically and estimates scores | Contradiction only if readiness were reused as a validator output; TaskSpec outputs tiers and pass/fail. [inference] |
| T7 "Authorization distinct from epistemic confidence" | Ticket 11/Glossary Gate: gate is deterministic | Compatible but DPSE adds a separate epistemic channel TaskSpec does not carry. |

### EXTENDS (adds to a TaskSpec decision)

| DPSE concept | Extends |
|---|---|
| Hypothesis/Investigation/Gap lifecycle | Ticket 08 hierarchy: a Goal/level above Tasks could be an "investigation" WorkItem type; Ticket 30 level set (recursive WorkItem, closed type registry, allowed-parent table, depth cap 6) could register `Investigation`/`Question`. Open amendment on ticket 08 (missing `member-of` edge) is analogous to T7 `partOf`/`mergesInto`. |
| PRT-006/007 "every derived conclusion has traceable derivation; every assumption states where used" | Ticket 02 tests must fail at base; could extend spec with an `assumptions` list at Task level [inference] |
| Four edge types in Ticket 08 (blocks, supersedes, duplicates, relates-to) | T7 relationship families supply: `supersedes` (shared), `invalidates`, `branchesFrom`, `mergesInto`, `derivedFrom`, `dependsOn`, `conflictsWith`. TaskSpec lacks `invalidates` and `derivedFrom` (a Task made unfit when parent's formulation is invalidated). |
| T7 InvalidationRecord and dependency propagation ("which downstream results need reconsideration") | Not in TaskSpec at all (map "Task state and history" unspecified). If a parent spec is revised, which child Tasks are invalidated? |
| T5 Stakeholder facets (position, interest, authority, exposure) | Ticket 02 human-needs field; ticket 11 authoring; "owner step". |
| T7 valid_time vs recorded_time | Glossary Reference slot ("the time it was true") and Ref immutable pin; bitemporality could clarify "time it was true" vs "time we pinned it". |
| T6 Attractor human-gate/interviewer concept | Ticket 02 optional human-needs; ticket 12 one task system |
| T7 competency questions as acceptance tests | Ticket 21/23/24 experiment method: pre-registered arms, held-out split; competency questions are a form of acceptance suite for a schema. Could also be applied to the TaskSpec schema itself. |

### Concepts TaskSpec lacks entirely
- Problem representation / formulation layer upstream of a Task (DPSE PUFE). TaskSpec's parent hierarchy begins at Goal/Sprint; there is no "problem case / formulation" level or a "what are we even solving" artifact. Candidate: a WorkItem type in ticket 30's registry. [inference]
- Epistemic assessment (claim status, evidence quality, assumption role) of statements inside a spec.
- Competing/alternative specs for the same outcome (T7 AlternativeFormulation); TaskSpec has one current spec per Task (Glossary TaskSpec).
- Invalidation propagation and staleness across a dependency graph.
- Knowledge gaps and Value-of-Information prioritization of what to learn next (TaskSpec ticket 17 priority is by impact grounding, not information value).
- Bitemporal recording.
- Qualified (provenance-bearing) relations/edges.
- Intent-state classification of the requester (articulated/unsettled/conflicted).
- Contradiction vs disagreement vs conflict typing.
- Explicit separation of workflow graph / knowledge graph / history DAG (TaskSpec has Run history but no stated graph separation).

### Terminology collisions to avoid [inference]
"Task" vs "Problem-solving task"; "Gate" (Glossary: deterministic completeness gate) vs "Readiness and authorization gate" (DPSE, partly human); "Boundary" (Glossary: write/read scope of a Task) vs "Boundary" (T7 Module A: included/excluded scope of a problem); "Reference/Ref" vs "SourceArtifact/Fragment"; "Run" vs "Investigation"; "Register" (Glossary: append-only terms) vs "claim and evidence register".

---

### Candidate sections for TaskSpec to borrow (summary) [inference]
1. Immutable revision + status-transition log pattern (state/history gap).
2. Separate authorization from epistemic confidence.
3. Relationship vocabulary additions: `invalidates`, `derivedFrom`, `mergesInto`.
4. Competency questions as acceptance tests for the schema itself.
5. Keep DPSE upstream: a PUFE output (authorized formulation) = input from which Claude drafts TaskSpec, matching map "Claude drafts TaskSpecs from the user's intent".
