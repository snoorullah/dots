# Extract C: turns 08 and 09 (PRT v0.2 ontology, PRT v0.3 behaviour)

PRIVATE. Source: turn-08.md (PRT Formal Ontology Specification, Draft v0.2) and turn-09.md (PRT Lifecycle, Temporal Semantics and Dependency Management, Draft v0.3).

> SCOPE WARNING. The coordinator's note says these turns run the ontology "across problem types" and contain worked examples per domain. THEY DO NOT. Neither turn contains the competency-question suite or any run of the five domains (software troubleshooting, product design, organizational strategy, scientific investigation, constrained optimization). Turn 09 ends by PROPOSING that as the next deliverable (T9 section 22). The only worked examples in the slice are all software/ops (database vs API latency, an incident timeline, a reliability request, a feedback loop, a checkout API). Section 4.9 lists every example anyway. Nothing about product design, strategy, science or optimisation is tested here.

---

## 1. Section map

### Turn 08 (v0.2, vocabulary and relationships)
| # | Heading |
|---|---|
| - | Preamble: thing vs representation vs record; three overarching categories |
| Part I | Vocabulary and identity |
| 1 | Formal entity hierarchy (mermaid, 9 groups) |
| 2 | Canonical entity definitions (34-row table) + 5 corrections |
| 3 | Proposition versus its role |
| 4 | Attribute specifications: 4.1 Proposition, 4.2 Assertion, 4.3 Evidence and assessment, 4.4 Assumption/hypothesis usage, 4.5 Formulation |
| Part II | Relationship semantics |
| 5 | Relationship design rules; 5.1 three categories A/B/C |
| 6 | Canonical relationship catalogue (A to G, 7 tables) |
| 7 | Qualified relationships: RelationshipClaim, direct-vs-qualified table, ContradictionAssessment |
| 8 | Relationship constraints and formal semantics (10-row property policy) |
| 9 | Identity policy: 9.1 global rules, 9.2 by entity, 9.3 proposition identity |
| 10 | Additional supporting vocabulary (12 entities) |
| Part III | Formal specification decisions |
| 11 | What is now established (12 decisions; 3 validation layers) |
| 12 | What is not frozen yet |
| 13 | Next: lifecycle, temporal, dependency invalidation (A to D) |

### Turn 09 (v0.3, behaviour)
| # | Heading |
|---|---|
| - | Preamble, three foundations (TMS, PROV-O, bitemporal) |
| 1 | Separate lifecycle, epistemic status and authorization |
| 2 | Lifecycle state machines: 2.1 Proposition, 2.2 Hypothesis, 2.3 Hypothesis refinement (lifecycle vs outcome), 2.4 Assumption-use, 2.5 Knowledge-gap, 2.6 Question, 2.7 Investigation, 2.8 Formulation, 2.9 Decisions and authorization |
| 3 | State transition contract + 8 transition rules |
| Part II | Temporal semantics |
| 4 | Why more than timestamps |
| 5 | Six temporal attributes; 5.1 Valid time; 5.2 Transaction time; 5.3 Bitemporal revision rules |
| 6 | Temporal semantics for relationships; 6.1 validity vs record status; 6.2 PROV-O |
| 7 | Temporal validity of assessments and decisions |
| Part III | Dependency and invalidation |
| 8 | Fundamental dependency model |
| 9 | Justification model; 9.1 AND/OR; 9.2 Justification entity; 9.3 dependency types and importance |
| 10 | Invalidation model; 10.1 triggers; 10.2 impact states; 10.3 procedure |
| 11 | Eight propagation rules |
| 12 | Change-impact algorithm (8 steps); 12.1 graph kinds; 12.2 deterministic vs cognitive revalidation; 12.3 bounded propagation |
| Part IV | Branching and reconciliation |
| 13 | Why branches |
| 14 | InquiryBranch; 14.1 shared vs local; 14.2 inheritance |
| 15 | Reconciliation; 15.1 BranchReconciliation; 15.2 procedure; 15.3 merge validation; 15.4 never discard a branch |
| 16 | Formulation versioning and lineage; 16.1 revision rules; 16.2 what is a new revision; 16.3 multi-parent |
| 17 | Branch invalidation |
| Part V | Integration |
| 18 | Change-management architecture (five managers) |
| 19 | 24 formal invariants (the text says "25") |
| 20 | Complete worked change-impact example |
| 21 | Where PRT stands |
| 22 | Next step: competency questions and acceptance tests |

---

## 2. Defined terms

### 2.1 Framing terms (T8 preamble)
| Term | Definition |
|---|---|
| Referent | "things, actors, events and situations being discussed" (category 1) |
| Representation | "propositions, models, interpretations, goals and formulations describing or evaluating those things" (category 2) |
| Inquiry record | "sources, evidence assessments, investigations, decisions and revisions documenting how the representations were produced and assessed" (category 3) |
| system / model / ontology instance | The production app is a *system*; our understanding of its architecture is a *model*; the information recorded about that model is an *ontology instance*. |
| entity | "an identifiable ontology instance, not necessarily a physical object" |
| PRT version tags | v0.1 conceptual foundation (earlier turns, not in slice); v0.2 vocabulary/relationships; v0.3 behaviour/evolution |

### 2.2 Core entity classes (T8 section 2, 34 rows) with required identity information
| Class | Definition | Required identity info |
|---|---|---|
| ProblemCase | Persistent inquiry concerning one or more situations of concern | Case ID |
| SituationOfConcern | Real, hypothetical or proposed situation that motivates inquiry | Referent identity or explicit hypothetical identity |
| SituationRepresentation | A particular model of a situation, with specified scope and knowledge state | Model ID and revision |
| Context | Conditions and circumstances relevant to an inquiry or representation | Context ID and scope |
| Boundary | Definition of the extent of a system or inquiry | Boundary ID and scope |
| Actor | Entity capable of acting or bearing responsibility | Actor identity |
| Stakeholder | Actor considered in relation to interests, consequences or authority in a particular case | Actor reference and stakeholder role |
| SourceArtifact | Original information-bearing artifact | Source identity and version |
| SourceFragment | Identifiable portion of a source artifact | Source version and fragment locator |
| Interpretation | Candidate representation of the meaning of a source fragment | Interpretation ID and source reference |
| Proposition | Structured, truth-apt statement with defined scope and qualification | Proposition identity |
| Assertion | Communicative act in which an agent expresses a stance toward a proposition | Assertion event ID |
| EvidenceItem | Information or observation that may be relevant to evaluating a proposition | Evidence identity |
| EvidenceAssessment | Scoped assessment of an evidence item relative to a proposition or inquiry | Assessment ID |
| Argument | Structured justification connecting premises to a conclusion | Argument ID |
| EpistemicAssessment | Assessment of the justification or evidential standing of a proposition | Assessment ID |
| Need | Underlying concern or desired capability | Need ID and originating stakeholder/context |
| Goal | Desired state or outcome | Goal ID and owner/context |
| Objective | More specific operational expression of a goal | Objective ID and target definition |
| ValuePreference | Preference that influences evaluation or prioritization | Preference ID and stakeholder |
| SuccessCriterion | Condition used to determine whether an intended outcome has been achieved | Criterion ID and evaluation context |
| Requirement | Normative statement specifying something that must be satisfied | Requirement ID and authority/source |
| Constraint | Restriction on permissible states, decisions or solutions | Constraint ID and scope |
| ProblemFormulation | Candidate explanation and/or definition of what needs investigation, change or decision | Formulation identity |
| FormulationRevision | Immutable version of a problem formulation | Revision ID and parent reference |
| CausalModel | Structured representation of proposed or established causal mechanisms | Model ID and revision |
| HypothesisAssignment | Use of a proposition as a hypothesis in a particular inquiry | Assignment ID |
| AssumptionUse | Provisional adoption of a proposition within a particular reasoning or decision context | Use ID |
| KnowledgeGap | Identified deficiency in current understanding | Gap ID and affected context |
| Question | Defined request for information or clarification | Question ID |
| InquiryPlan | Proposed method for acquiring or assessing information | Plan ID and revision |
| Investigation | Actual information-gathering or testing activity | Activity ID |
| InvestigationResult | Recorded output of an investigation | Result ID and source activity |
| FormulationDecision | Decision about a candidate formulation | Decision ID and decision-maker |
| Authorization | Permission to perform a defined downstream operation | Authorization ID and authority |
| ReadinessAssessment | Assessment of suitability for a specified next operation | Assessment ID and evaluation criteria |

(The table has 36 rows; the text never counts them. ValuePreference, SuccessCriterion appear in the table but NOT in the section-1 hierarchy diagram. See weaknesses.)

### 2.3 Supporting vocabulary (T8 section 10)
| Entity | Definition |
|---|---|
| Activity | Operation performed by an agent or system that uses or generates information or changes something |
| AnalysisActivity | Activity that evaluates or structures information |
| InterpretationActivity | Activity that produces one or more interpretations |
| AssessmentActivity | Activity that evaluates evidence, propositions or readiness |
| DecisionActivity | Activity through which an authorized actor makes a decision |
| RelationshipClaim | Assertion that a particular relationship exists between two entities |
| ContradictionAssessment | Assessment of whether two propositions are genuinely incompatible |
| ConflictAssessment | Assessment of incompatibility or tension between objectives, constraints or preferences |
| StakeholderPosition | Recorded position held or expressed by a stakeholder |
| CandidateIntervention | Proposed action or mechanism intended to change or investigate a situation |
| OperationType | Defined category of downstream operation for which readiness or authorization can be established |
| Rule | Defined reasoning, inference or domain rule used in an argument or formal model |
"These are supporting entities, not additional mandatory stages in PUFE."

### 2.4 Added in turn 09
| Term | Definition |
|---|---|
| Justification | "a recorded reasoning basis for a proposition or conclusion" |
| SupportSet | "one particular combination of premises and assumptions sufficient to support that conclusion under a defined rule" |
| InquiryBranch | "an independently maintained line of investigation originating from a particular state of a problem case or another branch" |
| BranchReconciliation | explicit merge activity entity (fields in 4.7) |
| FormulationMergeActivity | named in 2.8: merging a formulation is an activity plus lineage, not a lifecycle state "merged" |
| ChangeEvent / InvalidationEvent | record produced by each invalidation trigger (not given fields) |
| StateTransition record | the transition contract (section 4.5); the text does not name the entity |
| Document or presentation revision | distinct from formulation revision; cosmetic wording changes may create only these |
| Valid time | when information applies in the represented reality |
| Transaction time | when information is recorded in the information system |
| AS_KNOWN_AT(t) | reconstruct what DPSE knew at time t |
| CURRENT_UNDERSTANDING_OF(t) | current understanding of the state of the world at time t |

### 2.5 Role semantics for statements (T8 section 3, T9 section 2.1)
- Proposition = "the content that can be evaluated". Content is immutable once established.
- Assertion = "a communicative event".
- Hypothesis = "an investigative role".
- Assumption = "a contextual use".
- Conclusion = "the result of a reasoning process" (a proposition produced through reasoning).
- Fact = "an epistemic characterization of a proposition that is adequately established within a declared scope".
- "They are related, but they are not synonyms."

### 2.6 Identity vocabulary (T8 section 9)
Identity (same entity?), Similarity (similar entities/concepts?), Equivalence (same meaning under defined conditions?), Derivation (produced from another?), Replacement (later record supersedes earlier?). "These must not be conflated."

### 2.7 Inconsistent or doubly defined terms (flags)
1. **"Hypothesis lifecycle"** is defined twice. T9 2.2 gives a 9-state machine mixing progress and outcome (proposed, awaiting_investigation, under_investigation, provisionally_supported, provisionally_rejected, inconclusive, accepted_for_scope, withdrawn, superseded). T9 2.3 then replaces it with a 7-state progress machine (Proposed, Queued, Active, Paused, Completed, Reopened, Archived, plus Withdrawn) and a separate 7-value outcome list. 2.2 is never formally retracted; 2.3 says "for the formal specification we should separate". Treat 2.3 as normative.
2. **"Superseded"** appears as a state in hypothesis (2.2), assumption-use, question, formulation, and as an impact status, and as a temporal record status. Same word, different dimensions (lifecycle vs impact vs record validity).
3. **"Assessment"** is used for EvidenceAssessment, EpistemicAssessment, ReadinessAssessment, ContradictionAssessment, ConflictAssessment, "assessment outcome" (hypothesis), and "validity_assessment". Differing meanings and subjects; "epistemic assessment" is never given its value vocabulary.
4. **"Status"** : T9 says never use one status field, then lists lifecycle status, epistemic status, authorization status, impact status, validity/record status (6.1) and an "assessment outcome" and an "investigation outcome". That is at least six dimensions; the text names three ("independent dimensions") then adds impact states as a fourth ("not replacements for lifecycle or epistemic assessments") and record validity as a fifth.
5. **Entity vs Model:** "Model" is used as a SituationRepresentation, CausalModel and "formal mathematical representation model" (deferred). SituationRepresentation requires "Model ID and revision" while ProblemFormulation uses a separate FormulationRevision.
6. **Decision** : T8 has FormulationDecision; T9 and T8 identity table say "Decision" generally and T9 2.9 treats decision as an event. T8 relationship catalogue calls the actor relation `decidedBy` on FormulationDecision only.
7. **Observation** is used in `explains` (CausalModel → Observation / Proposition) but Observation is not a defined entity (EvidenceItem covers "observation").
8. **"Conclusion"** is used throughout T9 but is not an entity class. It is said to be "a proposition produced through a reasoning process" and the Justification points at "Proposition or result being justified".

---

## 3. Normative statements

The text uses almost no RFC-2119 verbs; rules appear as "I propose", "must", "should", "never". Verbatim, in order.

### Turn 08
- T8-N1 "PRT will therefore have three overarching categories: Referents; Representations; Inquiry records." (stated as design)
- T8-N2 "the final formal ontology should not force every object into exactly one mutually exclusive category."
- T8-N3 "An initially vague formulation may have unknown objectives or an incomplete scope. These should be explicitly marked unresolved, not fabricated to satisfy a schema."
- T8-N4 "the ontology must not force the NLP system to manufacture precise structure when the input is ambiguous."
- T8-N5 "A user's statement is not automatically an accepted proposition. It is an assertion linked to a proposition."
- T8-N6 "We must not assume two sources constitute independent corroboration just because there are two records. They may reproduce the same underlying source."
- T8-N7 "One proposition can be an assumption in one formulation and a hypothesis in another."
- T8-N8 Relationship design rules (section 5): every relationship has subject, predicate, object, declared domain and range, direction, meaning, optional scope and temporal qualification, "Provenance and epistemic assessment when the relationship is an assertion about the world."
- T8-N9 Category C world-model relationships "must not automatically become established facts. They require scope, provenance and, where relevant, an epistemic assessment."
- T8-N10 "Where a relationship is disputed, inferred or conditional, its assertion should be independently identifiable and assessable."
- T8-N11 Property policies (section 8): Direction: "Every relationship has a defined direction and meaning." Inverse: "Declare an inverse only when it has an unambiguous meaning." Symmetry: "Only declare when both directions genuinely mean the same thing." Transitivity: "Never assume it merely because a relationship sounds hierarchical." Reflexivity: "Declare only when required by its formal meaning." Irreflexivity: "Use only when self-relationships are impossible by definition." Exclusivity: "State incompatible classes explicitly when the domain supports that conclusion." Cardinality: "Define requirements per entity and lifecycle stage." Temporal applicability: "Preserve the scope and applicable period for time-sensitive relationships." Epistemic qualification: "Required for relationships that assert uncertain claims about reality."
- T8-N12 `contradicts` "should not automatically be symmetric at the record level unless both propositions are being compared under the same formal semantics."
- T8-N13 Global identity rules (9.1), verbatim list:
  1. "Every persistent ontology entity receives a stable, globally unique identifier within the DPSE identity namespace."
  2. "Identifiers must never depend on display names, descriptions or mutable content."
  3. "Display names and natural-language descriptions may change without changing entity identity."
  4. "A semantically material change creates a new version or a new entity, depending on the entity's identity model."
  5. "Similarity alone never permits automatic identity merging."
  6. "When entity identity is uncertain, DPSE preserves alternative identity hypotheses instead of silently merging records."
  7. "Every merge or identity resolution must retain the history of the records involved."
- T8-N14 "Use opaque IDs or stable URIs" (example `prty://case/01J...`, `prty://proposition/01J...`, `prty://formulation/01J...`, `prty://revision/01J...`; "The exact URI format is not yet a technology commitment.")
- T8-N15 "Proposition identity must therefore incorporate all material semantic qualifiers." "I would not generate proposition IDs by hashing the raw user sentence." Process: generate provisional proposition; normalize semantic structure; preserve qualifiers and uncertainty; resolve possible identity with existing propositions; "Establish equivalence only when sufficiently justified."
- T8-N16 "we should avoid relying on OWL alone to enforce completeness." Three validation layers: ontological consistency, record integrity, epistemic integrity.
- T8-N17 "A partially understood problem must be allowed to have incomplete records. We need to distinguish an invalid record from a valid but incomplete one."
- T8-N18 Cardinalities "are the initial contract, not yet universal implementation constraints."
- T8-N19 Design decisions table (section 11): problem is not a document; proposition is not a claim; evidence is not proof; assumption is not a fact; hypothesis is not a separate truth kind; conclusion is not simply a proposition; multiple formulations allowed; not all relationships are edges; revisions immutable (no overwrite); "Absence of evidence is not automatically evidence of absence"; similar records not necessarily identical; readiness not a universal score.

### Turn 09
- T9-N1 "PRT must preserve the history of what it knew, what it believed, why it believed it, and how that understanding changed."
- T9-N2 "The ontology must never use one status field to represent all of these dimensions."
- T9-N3 "all state transitions be recorded as separate events. The current status is a derived view of those events, not the complete historical record."
- T9-N4 "propositions should not have a truth lifecycle." "their content is immutable once established. A material semantic correction creates a new proposition or a new version, with an explicit relationship to the earlier one."
- T9-N5 "A proposition is not destroyed because evidence changes."
- T9-N6 "A hypothesis should be accepted only for an explicit scope." and "`accepted_for_scope` should be represented as a decision or adoption record, not a truth-status transition."
- T9-N7 Transition rules (section 3), verbatim:
  1. "Only declared transitions are permitted."
  2. "An invalid transition must produce a validation error, not silently modify the entity."
  3. "Automated transitions must identify the rule or process that triggered them."
  4. "Human authorization must identify the responsible actor."
  5. "A new transition must never erase the previous transition."
  6. "New evidence may trigger reassessment, but it must not automatically determine a final conclusion without a defined evaluation rule."
  7. "A transition affecting downstream dependencies must initiate impact analysis."
  8. "A transition may be reversed only through a new transition, not by deleting history."
- T9-N8 "A revocation is a new event with a reason. It does not rewrite the original authorization."
- T9-N9 "DPSE must not turn an approximate incident start into a false claim of second-level certainty."
- T9-N10 Bitemporal revision rules: (1) "Recorded history is never destructively overwritten." (2) correction produces new transaction-time version or assessment. (3) correction may change valid-time interpretation of an earlier period. (4) earlier recorded understanding remains retrievable. (5) "A historical query must specify whether it wants the best current understanding of the past or the information available at that past time."
- T9-N11 "We should not allow a relationship created under an earlier context to silently appear universally valid."
- T9-N12 "all assessments and decisions have: their own identity; assessment or decision time; subject revision; applicable scope; evidence and reasoning references; validity or review conditions, where applicable." "A readiness assessment should reference an exact formulation revision—not merely a formulation's stable identity."
- T9-N13 "We must not propagate invalidation indiscriminately through every downstream node."
- T9-N14 Eight propagation rules (11): R1 changed premise affects direct justifications first, not arbitrary reachability. R2 alternative support paths must be preserved. R3 assumption failure triggers dependency-directed review at the precise assumption-use record. R4 evidence changes trigger reassessment, not automatic rejection. R5 scope changes propagate to scope-dependent conclusions. R6 time expiry must not rewrite historical validity. R7 authorization changes affect permitted actions, not factual truth. R8 decisions require reconsideration, not automatic reversal; "DPSE must not silently reverse an external action or pretend that an already executed operation never happened."
- T9-N15 "The system must never mark a result as unaffected merely because it stopped traversing the graph. An incomplete impact analysis must be represented as incomplete."
- T9-N16 "a result cannot derive from itself through a circular chain of justification and thereby become self-supporting."
- T9-N17 "Combining findings does not mean selecting one winning branch."
- T9-N18 "The resulting merged formulation must have a new identity or revision, with links to all parent revisions. It must not overwrite either branch." "We should never pretend that a merged formulation was derived from just one parent when several contributed."
- T9-N19 "A merge that cannot satisfy these conditions may still produce a useful integrated report, but it must not claim that all underlying disagreements have been resolved."
- T9-N20 "Never silently discard a branch." (heading 15.4)
- T9-N21 "Revision numbers are convenient labels, not identifiers. The stable identity is the revision ID."
- T9-N22 "A purely cosmetic wording change need not create a new formulation revision" and "This requires a definition of material change".
- T9-N23 "PRT's logical history must be append-preserving, but that does not require us to commit to a particular event-sourcing database architecture."

### 3.1 Formal invariants (T9 section 19) verbatim
| ID | Invariant |
|---|---|
| PRT-L01 | Lifecycle, epistemic assessment and authorization are independent dimensions. |
| PRT-L02 | Every state transition is recorded with its reason, trigger and responsible agent or process. |
| PRT-L03 | A proposition is not deleted or rewritten merely because its epistemic assessment changes. |
| PRT-L04 | Every assumption-use record identifies its particular reasoning context. |
| PRT-L05 | Investigation execution state and investigation outcome are separate. |
| PRT-T01 | Time-sensitive propositions and relationships must support explicit temporal scope. |
| PRT-T02 | Recorded time and valid time must be distinguishable. |
| PRT-T03 | Historical assessments and decisions remain retrievable. |
| PRT-T04 | Corrections must preserve the previous recorded understanding. |
| PRT-D01 | Material conclusions must have traceable justifications. |
| PRT-D02 | Justifications must identify their required premises and assumptions. |
| PRT-D03 | Alternative support paths must be evaluated independently. |
| PRT-D04 | Evidence changes must trigger reassessment, not automatic rejection. |
| PRT-D05 | Impact propagation must follow typed dependencies, not arbitrary graph reachability. |
| PRT-D06 | An incomplete impact analysis must be explicitly reported as incomplete. |
| PRT-D07 | Previous decisions may be flagged for reconsideration but never silently reversed. |
| PRT-B01 | A branch has an identifiable, immutable fork point. |
| PRT-B02 | Branch-local assumptions and assessments must not overwrite shared records. |
| PRT-B03 | A merge creates a new formulation revision and preserves its parent lineage. |
| PRT-B04 | Unresolved disagreements must survive reconciliation. |
| PRT-B05 | Rejected or abandoned branches remain historically accessible. |
| PRT-V01 | A material formulation change creates a new revision. |
| PRT-V02 | Revision and derivation lineage must be acyclic. |
| PRT-V03 | A readiness assessment applies to a specific formulation revision and intended operation. |

Count: 5 L + 4 T + 7 D + 5 B + 3 V = 24. T9 section 21 says "25 initial rules". Miscount.

---

## 4. Models (complete)

### 4.1 Entity hierarchy (T8 section 1; nine groups)
```
PRT Entity
├─ Situation and Context:       SituationOfConcern, SituationRepresentation, Context, Boundary
├─ Agents and Stakeholders:     (no children listed in diagram; table adds Actor, Stakeholder)
├─ Sources and Interpretation:  SourceArtifact, SourceFragment, Interpretation
├─ Knowledge and Evidence:      Proposition, Assertion, EvidenceItem, EvidenceAssessment, Argument, EpistemicAssessment
├─ Intent and Requirements:     Need, Goal, Objective, Requirement, Constraint   (table also: ValuePreference, SuccessCriterion)
├─ Models and Formulations:     ProblemFormulation, CausalModel, HypothesisAssignment, AssumptionUse   (table also: FormulationRevision)
├─ Inquiry and Investigation:   KnowledgeGap, Question, InquiryPlan, Investigation, InvestigationResult
├─ Decision and Governance:     FormulationDecision, Authorization, ReadinessAssessment
└─ Provenance and Revision:     (no children listed)
```
Note: ProblemCase is not in the hierarchy at all. "This hierarchy is conceptual. An entity may participate in several roles" (multi-class membership as in OWL).

Overarching categories (T8 preamble) map [inference]: Referents = SituationOfConcern, Actor, Stakeholder (partly); Representations = Proposition, SituationRepresentation, CausalModel, Goal, ProblemFormulation, Interpretation; Inquiry records = SourceArtifact, EvidenceAssessment, Investigation, Decision, Revision. The text gives no explicit mapping of classes to the three categories.

### 4.2 Attribute classes (T8 section 4)
Three attribute kinds: **identity** (which entity), **descriptive** (contents/characteristics), **assessment** (how someone evaluated it).

**Proposition**
| Attribute | Type | Requirement |
|---|---|---|
| id | Identifier | Required |
| subject | Entity reference or structured concept | Required when identifiable |
| predicate | Controlled vocabulary or relation | Required when structured |
| object | Entity reference or value | Required when structured |
| content | Semantic content | Required |
| polarity | Positive / negative | Required |
| modality | Actual / possible / necessary / probable / desired / conditional | Required |
| scope | Scope reference | Required where applicable |
| valid_time | Time interval | Optional, explicit unknown permitted |
| conditions | Structured conditions | Optional |
| qualifiers | Structured qualifications | Optional |
| definition_refs | Concept and measurement definitions | Optional |
| source_text_refs | Source fragments | Required when derived from communication |
`content` preserves meaning when SPO structure cannot yet be produced.

**Assertion**
| Attribute | Type | Requirement |
|---|---|---|
| id | Identifier | Required |
| proposition | Proposition ref | Required |
| asserting_actor | Actor ref | Optional if unknown |
| communicative_force | Assert / deny / question / qualify | Required |
| commitment | Strong / tentative / hypothetical / unknown | Optional |
| source_fragment | SourceFragment ref | Required when communication-derived |
| asserted_at | Timestamp | Required when known |

**EvidenceItem vs EvidenceAssessment** (parallel rows)
| Facet | EvidenceItem | EvidenceAssessment |
|---|---|---|
| Identity | id | id |
| Content | Artifact, observation, dataset or result reference | Assessment outcome |
| Origin | Source and provenance | Assessor and method |
| Time | Observation or publication time | Assessment time |
| Scope | What it concerns | Proposition and conditions assessed |
| Method | How information was obtained | How evidential value was judged |
| Limitations | Measurement/source limitations | Relevance, reliability, bias and coverage limitations |
| Integrity | Hash/version where relevant | Assessment version |
Assessment must include: direction (supports / challenges / neutral / unclear); relevance; reliability of source and method; measurement or sampling limitations; independence from other evidence; direct vs indirect; scope of applicability.

**AssumptionUse vs HypothesisAssignment**
| Field | AssumptionUse | HypothesisAssignment |
|---|---|---|
| Target | Proposition | Proposition |
| Context | Formulation, argument or investigation | Inquiry or investigation |
| Purpose | Provisionally rely on proposition | Investigate proposition |
| Rationale | Why adopted | Why worth testing |
| Consequence if false | Required | Required where material |
| Review trigger | Defined condition or new evidence | Evidence or investigation outcome |
| Lifecycle | Active, withdrawn, superseded | Proposed, testing, supported, rejected, etc. |
(Lifecycle values here differ from the T9 state lists; see weaknesses.)

**ProblemFormulation**
| Attribute | Requirement |
|---|---|
| id | Required |
| problem_case | Required |
| formulation_type | Required |
| problem_statement | Required |
| target_situation | Required |
| scope | Required |
| intended_outcome | Required when known |
| objectives | Zero or more |
| success_criteria | Zero or more |
| constraints | Zero or more |
| assumption_uses | Zero or more |
| hypothesis_assignments | Zero or more |
| known_gaps | Zero or more |
| limitations | Zero or more |
| revision | Required |
| lifecycle_status | Required |
Note: `problem_statement`, `target_situation`, `scope` are "Required" yet the text also says a vague formulation may have incomplete scope "explicitly marked unresolved". The mechanism for "marked unresolved" is not defined.

**RelationshipClaim** (T8 section 7)
| Attribute | Purpose |
|---|---|
| id | Stable identity |
| subject | First participant |
| predicate | Proposed relationship type |
| object | Second participant |
| scope | Circumstances where it applies |
| conditions | Required conditions |
| mechanism | Explanation, if applicable |
| origin | Source or generating activity |
| epistemic_assessment | Current assessment |
| valid_time | When it applies |
| recorded_time | When DPSE recorded it |
Can express: causes, contributesTo, correlatesWith, dependsOn, conflictsWith, satisfies, contradicts, supports.

**ContradictionAssessment** fields: proposition_a, proposition_b, comparison_scope, temporal_scope, semantic_basis, contradiction_type, assessment, supporting_reasoning. Outcomes: genuine, conditional, apparent, resolvable_by_decomposition, caused_by_scope_mismatch, caused_by_definition_mismatch, undetermined. (Fields for ConflictAssessment and StakeholderPosition are not given.)

### 4.3 Relationship grammar and categories (T8 section 5)
Relationship = subject, predicate, object, declared domain and range, direction, meaning, optional scope + temporal qualification, provenance + epistemic assessment (when asserting about the world). Example `Database → contributesTo → API latency`.

| Category | What | Examples | Status rule |
|---|---|---|---|
| A Structural | organisation of records/models | partOf, hasRevision, containsSource, represents | "normally treated as established facts about the ontology's own records" |
| B Semantic | meaning/reasoning links between concepts | expresses, inferredFrom, supports, contradicts, satisfies | "Some are direct structural links; others require a qualified assessment." |
| C World-model | claims about the situation | causes, contributesTo, dependsOn, conflictsWith, correlatesWith | must not become facts automatically; need scope, provenance, epistemic assessment |
(The catalogue is NOT labelled with A/B/C per relation. Mapping is left to the reader. Note the letter A to G of the catalogue sections is a different lettering from categories A to C.)

### 4.4 Relationship catalogue (T8 section 6; cardinality is per source entity)
**A. Case, situation, context**
| Rel | Domain → Range | Card. | Meaning |
|---|---|---|---|
| containsSituation | ProblemCase → SituationOfConcern | 0..* | Case examines a situation |
| containsFormulation | ProblemCase → ProblemFormulation | 0..* | Case contains candidate formulations |
| containsSource | ProblemCase → SourceArtifact | 0..* | Source is part of case record |
| represents | SituationRepresentation → SituationOfConcern | 1..1 | Representation models a situation |
| situatedWithin | SituationRepresentation → Context | 0..* | Applies within contexts |
| hasBoundary | SituationRepresentation → Boundary | 0..* | Uses a declared boundary |
| hasStakeholder | ProblemCase → Stakeholder | 0..* | Stakeholder relevant to case |
| playedBy | Stakeholder → Actor | 1..1 | Identifies underlying actor |

**B. Source and semantic interpretation**
| Rel | Domain → Range | Card. | Meaning |
|---|---|---|---|
| hasFragment | SourceArtifact → SourceFragment | 0..* | Contains identifiable fragments |
| partOf | SourceFragment → SourceArtifact | 1..1 | Fragment belongs to a source version |
| interprets | Interpretation → SourceFragment | 1..1 | Derived from a fragment |
| hasAlternativeInterpretation | SourceFragment → Interpretation | 0..* | Multiple interpretations |
| producesProposition | Interpretation → Proposition | 0..* | Produces structured propositions |
| expresses | Assertion → Proposition | 1..1 | Assertion expresses a proposition |
| madeBy | Assertion → Actor | 0..1 | Asserting agent |
| derivedFrom | Proposition → SourceArtifact / Interpretation / Argument | 0..* | Origin or derivation of content |

**C. Evidence and reasoning**
| Rel | Domain → Range | Card. | Meaning |
|---|---|---|---|
| evaluatesEvidence | EvidenceAssessment → EvidenceItem | 1..1 | Evidence assessed |
| assessesProposition | EvidenceAssessment → Proposition | 1..1 | Proposition evaluated |
| assessedWithin | EvidenceAssessment → Context / Investigation | 1..1 | Assessment context |
| hasPremise | Argument → Proposition | 1..* | Premises |
| hasConclusion | Argument → Proposition | 1..1 | Conclusion |
| hasWarrant | Argument → Proposition / Rule | 0..* | Reasoning connecting premises to conclusion |
| assesses | EpistemicAssessment → Proposition | 1..1 | Proposition assessed |
| supports | EvidenceAssessment → Proposition | Indirect | Qualified assessment, not unconditional truth link |
| challenges | EvidenceAssessment → Proposition | Indirect | Evidence challenges proposition |
| assumes | AssumptionUse → Proposition | 1..1 | Provisionally adopts |
| usedWithin | AssumptionUse → FormulationRevision / Argument / Investigation | 1..1 | Context relying on it |
| assignsHypothesis | HypothesisAssignment → Proposition | 1..1 | Assigns hypothesis role |
| investigatedWithin | HypothesisAssignment → Investigation / InquiryPlan | 1..1 | Its investigation |

**D. Intent and requirements**
| Rel | Domain → Range | Card. | Meaning |
|---|---|---|---|
| motivatedBy | Goal → Need | 0..* | Goal responds to need |
| heldBy | Need / Goal / ValuePreference → Stakeholder | 0..* | Relevant stakeholder |
| decomposesInto | Goal → Objective | 0..* | Goal has objectives |
| measuredBy | Objective → SuccessCriterion | 0..* | Success assessment |
| satisfies | CandidateIntervention / Outcome → Requirement | Qualified | Outcome meets requirement |
| constrainedBy | ProblemFormulation / CandidateIntervention → Constraint | 0..* | Applicable constraints |
| conflictsWith | Goal / Requirement / Constraint / ValuePreference → same or compatible class | Qualified | Incompatibility or tension |
| prioritizedOver | Goal / Objective / ValuePreference → same class | Qualified | Priority relation |
("Outcome" is not a defined entity.)

**E. Formulation and explanation**
| Rel | Domain → Range | Card. | Meaning |
|---|---|---|---|
| formulates | ProblemFormulation → SituationOfConcern | 1..* | What is formulated |
| usesRevision | ProblemCase → FormulationRevision | 0..* | Records formulation versions |
| hasRevision | ProblemFormulation → FormulationRevision | 1..* once established | Groups revisions |
| derivedFromRevision | FormulationRevision → FormulationRevision | 0..* | Derivation from earlier revisions |
| includesObjective | FormulationRevision → Objective | 0..* | Intended outcomes |
| includesConstraint | FormulationRevision → Constraint | 0..* | Constraints |
| includesAssumption | FormulationRevision → AssumptionUse | 0..* | Provisional dependencies |
| includesHypothesis | FormulationRevision → HypothesisAssignment | 0..* | Explanatory hypotheses |
| hasLimitation | ProblemFormulation → Proposition / KnowledgeGap | 0..* | Limitations |
| explains | CausalModel → Observation / Proposition | 0..* | What the model seeks to explain |

**F. Inquiry and investigation**
| Rel | Domain → Range | Card. | Meaning |
|---|---|---|---|
| identifiesGap | AnalysisActivity → KnowledgeGap | 0..* | Analysis identifies deficiencies |
| affects | KnowledgeGap → Proposition / FormulationRevision / Decision | 1..* | What a gap affects |
| targetsGap | Question → KnowledgeGap | 1..* | Question addresses gaps |
| targetsProposition | Question → Proposition | 0..* | Seeks clarification or evaluation |
| designedToAddress | InquiryPlan → KnowledgeGap / Question / HypothesisAssignment | 1..* | Plan purpose |
| executesPlan | Investigation → InquiryPlan | 0..1 | Execution to plan, if exists |
| investigates | Investigation → Proposition / SituationOfConcern / KnowledgeGap | 1..* | Inquiry targets |
| usesEvidence | Investigation → EvidenceItem | 0..* | Information used |
| generatesResult | Investigation → InvestigationResult | 0..* | Outputs |
| producesEvidence | InvestigationResult → EvidenceItem | 0..* | Results to evidence |

**G. Decisions and governance**
| Rel | Domain → Range | Card. | Meaning |
|---|---|---|---|
| decidesAbout | FormulationDecision → FormulationRevision | 1..* | Formulations considered |
| decidedBy | FormulationDecision → Actor | 1..1 | Decision-maker |
| authorizes | Authorization → FormulationRevision / Investigation / DPSE operation | 1..* | Authorized scope |
| issuedBy | Authorization → Actor | 1..1 | Authority |
| assessesReadinessOf | ReadinessAssessment → FormulationRevision | 1..1 | Suitability |
| readyFor | ReadinessAssessment → OperationType | 1..1 | Intended next operation |

**Direct vs qualified (T8 section 7)**
| Relationship type | Representation |
|---|---|
| Stable record ownership | Direct relationship |
| Source-fragment membership | Direct relationship |
| Revision lineage | Direct relationship |
| Provenance attribution | Qualified when relevant |
| Evidence support | EvidenceAssessment |
| Causal explanation | RelationshipClaim / CausalModel |
| Requirement conflict | ConflictAssessment |
| Contradiction | ContradictionAssessment |
| Stakeholder disagreement | StakeholderPosition / Assertion records |
Purpose: (1) queries traverse structural relations efficiently; (2) the system can inspect justification behind contested relations.

Relationships added in T9 (not in the catalogue): fork_revision, parent_branch_id, parent_revisions, `constrains` (example), dependency typing (4.6), AS_KNOWN_AT queries.

### 4.5 Lifecycles and state machines (T9)

**Three independent dimensions (T9 section 1)**
| Dimension | Question | Example |
|---|---|---|
| Lifecycle | What stage is this entity at? | Hypothesis under investigation |
| Epistemic assessment | How well is its content justified? | Provisionally supported |
| Authorization | What is the system permitted to do with it? | Testing permitted |
Plus later: **impact status** (T9 10.2) and **temporal/record validity** (T9 6.1). Transitions are events; current status is a derived view.

**2.1 Proposition** has no lifecycle; operations table:
| Operation | Result |
|---|---|
| created | new proposition identity |
| semantic clarification | new version or more precise proposition |
| split | one decomposed into several |
| merged | equivalent propositions consolidated with identity lineage |
| withdrawn | retraction event recorded where appropriate |
| challenged | new epistemic assessment recorded |
| contradicted | contradictory evidence and assessment recorded |

**2.2 Hypothesis (first version, 9 states)** Proposed; AwaitingInvestigation; UnderInvestigation; ProvisionallySupported; ProvisionallyRejected; Inconclusive; AcceptedForScope; Withdrawn; Superseded.
Transitions:
```
[*] → Proposed
Proposed → AwaitingInvestigation | Withdrawn
AwaitingInvestigation → UnderInvestigation | Withdrawn
UnderInvestigation → ProvisionallySupported | ProvisionallyRejected | Inconclusive
ProvisionallySupported → UnderInvestigation (further testing) | AcceptedForScope (scope decision) | Withdrawn
ProvisionallyRejected → UnderInvestigation (new evidence) | Withdrawn
Inconclusive → UnderInvestigation | Withdrawn
AcceptedForScope → UnderInvestigation (reopened) | Superseded
Withdrawn → [*] ; Superseded → [*]
```
State definitions: proposed = candidate explanatory/predictive proposition; awaiting_investigation = selected, not started; under_investigation = at least one relevant investigation active; provisionally_supported = results support, subject to limitations; provisionally_rejected = results challenge; inconclusive = evidence does not distinguish alternatives; accepted_for_scope = explicitly accepted for defined context/purpose; withdrawn = no longer pursued; superseded = replaced by another hypothesis or materially revised proposition.

**2.3 Hypothesis lifecycle (refined, normative)**
```
[*] → Proposed
Proposed → Queued | Withdrawn
Queued → Active | Withdrawn
Active → Paused | Completed | Withdrawn
Paused → Active
Completed → Reopened | Archived
Reopened → Active
Withdrawn → Archived
Archived → [*]
```
Independent **assessment outcome** (7 values): unassessed, supports, partially_supports, challenges, contradicts, inconclusive, not_testable_with_available_methods.
Rules: a completed investigation may be inconclusive; a hypothesis may be reopened after new evidence even if previously strongly assessed; accepted_for_scope is a decision/adoption record.

**2.4 Assumption-use lifecycle** (7): proposed (potential, not adopted); active (relied upon); challenged (evidence/reasoning calls it into question); suspended (reliance temporarily disallowed pending review); withdrawn (no longer used); discharged (role no longer necessary or replaced by established information); superseded (replaced by another assumption-use record). No transition diagram given, only states. Key point: proposition can stay valid while a particular assumption-use is invalid (example: "service supports horizontal scaling" true; "can scale sufficiently without architectural changes" in formulation A false).

**2.5 Knowledge-gap lifecycle** (10 states) identified, triaged, planned, under_investigation, partially_resolved, resolved, deferred, accepted_unresolved, unresolvable, reopened.
```
[*] → Identified → Triaged
Triaged → Planned | Deferred | AcceptedUnresolved
Planned → UnderInvestigation
UnderInvestigation → PartiallyResolved | Resolved | Unresolvable
PartiallyResolved → UnderInvestigation | Resolved
Deferred → Planned
AcceptedUnresolved → Reopened
Unresolvable → Reopened
Resolved → Reopened
Reopened → Triaged
```
Definitions: triaged = significance and affected entities assessed; planned = an investigation or resolution approach exists; partially_resolved = some uncertainty reduced, gap remains; resolved = required information established for the specified purpose; deferred = deliberately postponed; accepted_unresolved = operator accepts remaining uncertainty for a defined purpose; unresolvable = available methods cannot resolve it under defined conditions; reopened = new information makes it unresolved again. "A gap being `resolved` does not mean the underlying proposition is necessarily true."
(No state diagram terminal; Reopened has no direct exit except to Triaged.)

**2.6 Question lifecycle** (8, no diagram): draft; ready (target, rationale, answer requirements established); issued; partially_answered; answered; evaluated (answer assessed against target gap); cancelled; superseded. "An answer is a source of information, not necessarily a resolution of the gap."

**2.7 Investigation** Execution state:
```
[*] → Proposed
Proposed → Planned | Cancelled
Planned → Ready | Cancelled
Ready → Running
Running → Paused | Completed | Failed | Cancelled
Paused → Running
Failed → Ready (retry or revise plan)
Completed → [*] ; Cancelled → [*]
```
Independent **outcome** (7): not_evaluated, conclusive, partially_conclusive, inconclusive, unexpected_result, methodologically_invalid, no_relevant_finding. Examples: tracing run perfect but inconclusive; run fails halfway but yields a useful measurement. "Neither situation should be misrepresented as a failed hypothesis."

**2.8 Formulation lifecycle** (7): draft; candidate (sufficiently structured); under_review; active_for_inquiry (currently directing investigations); superseded; withdrawn; archived. `merged` is NOT a state: use `FormulationMergeActivity` + lineage. Readiness evaluated separately; authorization is a separate decision record. Example: "active for inquiry, not yet ready for a deployment decision, and still authorized for further research."

**2.9 Decisions and authorization** Decision = event, not mutable status. D1 authorizes investigating formulation A; D2 later authorizes testing B; D3 supersedes D1 for a particular operation; all stay in history. Authorization lifecycle: `issued → active → expired / revoked / consumed`.

**Branch lifecycle (T9 14)**: `created → active → paused → completed`; alternative outcomes `abandoned`, `merged`, `rejected`, `archived`. (Mixes progress states with outcomes, in contradiction to the principle used for hypotheses/investigations.)

**Epistemic assessment value set**: never given as a closed list. Used terms: "provisionally supported", "weakly supported", "contradicted", "materially challenged", "disputed". EvidenceAssessment direction: supports/challenges/neutral/unclear.

### 4.6 State transition contract (T9 section 3)
| Attribute | Purpose |
|---|---|
| transition_id | Unique event identity |
| target_entity | Entity whose state changes |
| state_dimension | Lifecycle, authorization or another defined dimension |
| previous_state | State before |
| new_state | State after |
| trigger | Evidence, decision, activity, time condition or authorized action |
| reason | Explanation |
| performed_by | Agent or process responsible |
| recorded_at | Time recorded |
| scope | Applicable scope |
| related_entities | Evidence, propositions, decisions, activities involved |
Plus the 8 rules in T9-N7. "SHACL can help validate the structural contract of transition records, although the actual transition logic will require an execution or rules layer."

### 4.7 Temporal model (T9 Part II)
Six attributes:
| Attribute | Meaning | Example |
|---|---|---|
| valid_time | Period a proposition/relationship applies in the modeled world | Service unavailable 12:57 to 13:22 |
| occurred_at | When an event actually happened | Deployment began 12:50 |
| observed_at | When a measurement/observation was made | Monitoring detected high latency 13:04 |
| source_time | When the source asserted/published/recorded it | Incident report published 13:35 |
| recorded_at | When DPSE received and persisted it | Ingested 13:06 |
| assessed_at | When an epistemic or other assessment was performed | Root cause assessed 13:40 |
"A proposition does not need all six. A measurement, however, normally needs an observation time or an explicitly documented time uncertainty."

Valid time supports: exact instants, closed intervals, open intervals, approximate periods, unknown start/end, estimated ranges, temporal qualifications. YAML sample:
```yaml
valid_time:
  start: "2026-12-08T12:57:00+05:30"
  end: "2026-12-08T13:22:00+05:30"
  precision: second
  certainty: estimated
  basis: monitoring_reconstruction
```
Transaction-time version example: V1 valid "failure began 13:00", recorded 13:06 (initial estimate); V2 valid "failure began 12:57", recorded 14:15 (corrected). Both remain accessible. Queries: what did DPSE believe at 13:10; what does it currently believe about the period around 13:00; which evidence led to the correction; which conclusions depended on the earlier estimate.
Query modes: `AS_KNOWN_AT(t)` and `CURRENT_UNDERSTANDING_OF(t)`.

Record validity statuses (T9 6.1), "should not all be treated as the same lifecycle": historically_valid, currently_valid, expired, corrected, superseded, disputed.
Temporal relationship example: `Database capacity → constrains → throughput`. Items needing temporal and scope qualification: causal hypotheses, dependencies, resource constraints, stakeholder authority, organizational policies, requirements, environmental conditions.
Assessments and decisions carry: own identity, assessment/decision time, subject revision, applicable scope, evidence and reasoning references, validity/review conditions. Readiness references exact revision. December vs January assessment example: December stays intact, January becomes current.

### 4.8 Dependency and justification model (T9 Part III)
**Justification**
| Attribute | Purpose |
|---|---|
| id | Stable identity |
| conclusion | Proposition or result being justified |
| support_sets | Alternative combinations of premises |
| inference_rule | Reasoning rule or method |
| assumptions | Contextual assumptions used |
| scope | Conditions of applicability |
| limitations | Known weaknesses or exclusions |
| generated_by | Agent or activity |
| validity_assessment | Current assessment of applicability |
**SupportSet**: entity named, no attribute table given (a combination of premises and assumptions sufficient under a defined rule).

AND/OR semantics: AND = all required premises of one justification must hold; OR = multiple independent justification paths support the same conclusion. Diagram: A,B → Support set 1 → C ; D,E → Support set 2 → C. "Either complete support set may be sufficient, subject to the rule governing C."

Dependency types (11): inferential, assumption, evidential, data_derivation, parameter, model_structure, scope, normative, temporal, authorization, operational (with meanings in text). Importance (4): required, contributory, optional, alternative. "This is a proposed PRT vocabulary, not an assertion that the existing TMS literature uses these exact classifications."

Invalidation triggers (12): Proposition challenge; Evidence correction; Evidence withdrawal; Scope change; Temporal expiry; Model revision; Parameter change; Definition change; Requirement change; Authorization change; Identity resolution; Methodology change. Each produces a `ChangeEvent`/`InvalidationEvent`.

Impact statuses (7): unaffected, review_required, stale, invalidated, revalidation_required, revalidated, superseded. Not replacements for lifecycle or epistemic. Example: conclusion is simultaneously lifecycle current, epistemic provisionally supported, impact review required. "The fact that it needs review does not itself establish that it is wrong."

Procedure (10.3 flowchart): new change event → classify change → find direct dependencies → evaluate affected justification sets → decision "any valid support path remains?" Yes → reassess confidence and scope; No → invalidate affected justification → "material uncertainty remains?" Yes → mark review required → generate investigation tasks; No → revalidate or retain → recompute downstream consequences → reassess dependent decisions → record impact and provenance.

Change-impact algorithm (12), 8 steps: 1 record the change (event, source, agent, timestamp, scope, affected entity); 2 classify (content, evidence, epistemic assessment, scope, time, identity, authorization, formal model); 3 find direct dependents (justification, derivation, dependency relationships); 4 evaluate justification sets; 5 classify impact (unaffected / review required / stale / invalidated / revalidation required); 6 determine required work (recompute deterministic results, reassess semantic judgments, request new evidence, seek operator authorization); 7 propagate material consequences (formulations, readiness assessments, decisions, downstream operations); 8 record the outcome (assessments, revisions, decisions, complete impact trail).

Graph kinds (12.1)
| Graph | Purpose | Cycle policy |
|---|---|---|
| Semantic relationship graph | Relationships in the situation | Cycles may be valid |
| Causal model | Causal mechanisms and feedback | Feedback cycles may be valid |
| Derivation graph | Outputs from prior inputs | Acyclic within a derivation lineage |
| Justification graph | Reasons supporting conclusions | Evaluated with explicit support rules; cycles cannot be independent proof |
| Formulation lineage graph | Version and branch history | Must be acyclic |
| Investigation workflow graph | Intended and executed inquiry dependencies | Cycles require explicit iteration semantics |
Feedback loop example: Lower service quality → Higher customer complaints → More support workload → Less time for improvement → (back to) Lower service quality.

Deterministic vs cognitive revalidation (12.2)
| Affected item | Treatment |
|---|---|
| Arithmetic result | Recompute from corrected inputs |
| Mathematical constraint | Recheck feasibility |
| Database query result | Re-execute if data or query changes |
| Structural validation | Run validator again |
| LLM-generated hypothesis | Reassess under revised evidence and context |
| Causal explanation | Reevaluate assumptions and alternative explanations |
| Stakeholder preference | Re-engage the stakeholder |
| Authorized decision | Notify authority, request reconsideration |
Bounded propagation (12.3): maximum propagation scope per change event; prioritisation of affected decisions/formulations; grouped impact reports; dedup repeated invalidation tasks; record of dependencies not yet evaluated; explicit escalation when graph too large or ambiguous. No numeric limits given.

### 4.9 Branching and lineage (T9 Part IV)
**InquiryBranch**: branch_id, problem_case_id, parent_branch_id, fork_revision, branch_purpose, active_formulations, branch_local_assumptions, branch_local_hypotheses, branch_context, lifecycle_status, created_by, created_at.

Shared vs branch-local
| Information | Shared? |
|---|---|
| Original user input | Yes |
| Source artifacts | Yes |
| Established observations | Yes, scope preserved |
| Proposition identity | Yes, when semantically identical |
| Evidence assessments | Not automatically (may differ by inquiry context) |
| Hypothesis assignments | Usually branch-specific |
| Assumption-use records | Branch-specific |
| Candidate formulations | Branch-specific |
| Investigation results | Shared if genuinely relevant, provenance intact |
| Stakeholder decisions | Only within actual authority and scope |
Inheritance rules: fork point immutable; branch inherits a reference to base state, not a copy; shared records remain referenceable; branch-specific changes create new records; branch-specific assessments never overwrite shared; branch-specific decisions have explicit scope; parent unchanged by creating a child.

Reconciliation outcomes (7): full_merge, partial_merge, convergent, complementary, conflicting, unresolved, kept_separate.
**BranchReconciliation** records: source branches; exact revisions considered; common starting point; compatible findings; conflicting findings; duplicate/equivalent propositions; scope and assumption differences; reconciliation decisions; unresolved issues; resulting formulation revision (if any); responsible agent or authority. (Listed prose, no field names.)
Procedure: select branches → align problem boundaries → resolve entity and proposition identity → compare objectives and constraints → compare assumptions and hypotheses → compare evidence and assessments → identify agreements and conflicts → decision "can findings be integrated?" Fully → full reconciliation; Partially → partial; No → preserve separate branches + record unresolved differences; full/partial → new formulation revision → trace parent branches and evidence.
Merge validation (8): same underlying situation; compatible time and system boundaries; proposition identities resolved correctly; assumptions can coexist; objectives/constraints don't conflict; evidence genuinely independent not duplicated; causal explanations mutually compatible; resulting formulation preserves unresolved questions.

**FormulationRevision** record: revision_id, formulation_id, revision_number, parent_revisions (one or more), branch_id, change_summary, changed_entities, triggering_events, generated_by, created_at, validation_results.
What is material: problem statement, scope, objectives, requirements, constraints, assumptions, hypotheses, explanatory model, success criteria, intended downstream purpose. Cosmetic wording: may produce only a document/presentation revision. Lineage is a DAG (multi-parent). "This requires a definition of material change" (not given).
Branch-invalidation procedure (T9 17): reassess A's dependent justifications; mark conclusions for review; reconsider formulation built on them; preserve history; leave B and C untouched unless they share affected dependencies; evaluate whether new evidence is relevant to them; create new branch or revision if materially different investigation needed.

### 4.10 Behavioural architecture (T9 section 18)
Five logical managers (not services): Lifecycle manager (state transitions and entity status); Temporal manager (valid time, recorded time, historical views); Justification manager (premises, assumptions, support paths); Impact manager (dependency traversal, revalidation); Branch and reconciliation manager (forking, independent investigation, controlled integration). Sits between "Knowledge representation" (propositions, evidence, assumptions, hypotheses, formulations, constraints) and "Problem formulation and authorization" (readiness assessments, formulation decisions, revisions, DPSE hand-off).

### 4.11 Validation layers (T8 section 11)
1 Ontological consistency (declared concepts/relations logically compatible; OWL). 2 Record integrity (entities satisfy required structure; SHACL). 3 Epistemic integrity (claims, evidence, assumptions, conclusions have adequate justification and provenance; "will require DPSE-specific validation rules beyond ordinary schema checks").

### 4.12 Identity rules by entity (T8 9.2)
| Entity | Rule |
|---|---|
| ProblemCase | One continuous inquiry retains case identity |
| Actor | A particular real or declared agent |
| SourceArtifact | Distinguishes source versions; changed content is a new artifact version |
| SourceFragment | Relative to exact source version and locator |
| Proposition | Same meaning, subject, predicate, polarity, modality, scope and material qualifiers |
| Assertion | Each communicative act has own identity even if it repeats a proposition |
| EvidenceItem | Each distinct observation/artifact/result has identity |
| EvidenceAssessment | Own identity; reassessing creates a new record |
| AssumptionUse | Each contextual adoption own identity |
| HypothesisAssignment | Each assignment to an investigation own identity |
| ProblemFormulation | One continuing line retains identity across revisions |
| FormulationRevision | Every immutable snapshot distinct identity |
| KnowledgeGap | Continuing deficiency retains identity until resolved or redefined |
| Investigation | Each actual execution distinct, including repeated runs |
| InvestigationResult | Distinct identity and provenance |
| Decision | Each decision event unique and immutable |
Proposition identity examples: "200 ms latency" vs "200 ms latency under peak load on December 1" (different scope); "may be slow" vs "is slow" (modal vs state).

### 4.13 Worked examples in the slice (all software/ops; fit-check data)
| # | Where | Domain | Content | Ontology elements it exercises |
|---|---|---|---|---|
| E1 | T8 s3 | Software perf | Proposition "PostgreSQL accounts for 70% of request latency" with 6 roles: user Assertion; Investigation A Hypothesis; Formulation B Assumption; Investigation result Conclusion; independent investigation Disputed; later review contradicted | Proposition, Assertion, HypothesisAssignment, AssumptionUse, Argument, EvidenceAssessment, EpistemicAssessment |
| E2 | T8 s7 | Software perf | RelationshipClaim REL-001: Database load → contributesTo → API latency. Type causal hypothesis; source performance investigation; scope peak traffic; mechanism database contention; assessment provisionally supported; limitation concurrent downstream latency not isolated | RelationshipClaim, Category C |
| E3 | T8 s8 | Generic | A depends on B, B on C does not imply A depends on C "in exactly the same sense" | transitivity policy |
| E4 | T8 s9.3 | Software perf | 200 ms latency vs under peak load Dec 1; may be slow vs is slow | proposition identity |
| E5 | T9 s2.1 | Software perf | "PostgreSQL contributes significantly to API latency" later disproved; proposition stays, assessment changes | proposition immutability |
| E6 | T9 s2.3 | Software perf | Contention causes latency at peak load, not shown primary bottleneck at normal traffic | acceptance for explicit scope |
| E7 | T9 s2.4 | Software | "service supports horizontal scaling" vs assumption-use "can scale sufficiently without architectural changes" | AssumptionUse vs Proposition |
| E8 | T9 s2.7 | Software perf | tracing investigation executes perfectly, inconclusive; another fails halfway but yields a measurement | execution vs outcome |
| E9 | T9 s4 to 5 | Incident ops | Failure begins 13:00 (later corrected 12:57); monitoring detects 13:04; reaches DPSE 13:06; likely cause 13:40; incident report published 13:35; service unavailable 12:57 to 13:22; deployment began 12:50; V1 13:00 recorded 13:06, V2 12:57 recorded 14:15 | six temporal attributes, bitemporal, AS_KNOWN_AT |
| E10 | T9 s6 | Ops config | server config accurate for previous deployment, obsolete now: historically_valid vs expired | record validity |
| E11 | T9 s7 | Software perf | December evidence supports hypothesis; January evidence challenges it | assessment time |
| E12 | T9 s8 | Software perf | A (assumption DB is primary bottleneck) + B (DB wait times elevated) → C (DB optimization required) → D (formulation DB performance problem) → E (decision prioritize DB work) → F (action DB optimization) | dependency chain; AND |
| E13 | T9 s9 | Software perf | Conclusion C "DB saturation contributes materially to latency": support set 1 = obs A elevated waits + obs B traces show DB time dominates + diagnostic rule; support set 2 = obs C reducing contention reduces latency + obs D other variables stable + experimental inference rule | Justification, SupportSet, OR |
| E14 | T9 s12.1 | Business ops | feedback loop: lower service quality → complaints → support workload → less time for improvement → | causal model cycles legit |
| E15 | T9 s13 | Reliability | "improve the reliability of our platform": Branch A release engineering and deployment failures; Branch B infrastructure availability and failure recovery; Branch C application architecture and resilience | InquiryBranch |
| E16 | T9 s14.1 | Software | Branch A finds DB bottleneck provisionally supported; Branch B has evidence DB not responsible for its reliability issue; both may coexist | branch-local assessments |
| E17 | T9 s16 | lineage | Case → shared state → Branch A,B,C → Formulation A/Rev1→Rev2, B/Rev1→Rev2 → Reconciliation → Integrated formulation Rev1; C preserved independent | lineage DAG |
| E18 | T9 s17 | Software | Branch A assumes DB bottleneck; B application-level; C infrastructure capacity; evidence disproves A's assumption | branch invalidation |
| E19 | T9 s20 | Software perf (checkout API) | Full end-to-end: P1 "DB saturation causes major latency"; E1 elevated DB waits; E2 traces show DB time high; A1 "other relevant services not the main bottleneck"; C1 "DB optimization should be prioritized"; F1 "DB performance problem"; D1 "Investigate DB optimization". New E3: traces show external service contributes most latency. Effects: A1 challenged/contradicted in original context; P1 new epistemic assessment (materially challenged within checkout API scope); C1 evaluate support paths; F1 formulation review; D1 flag for reconsideration; E1,E2 preserve and reassess significance; Branch B unchanged unless depends on A1. New conclusion "External service latency is the primary cause of the checkout API degradation" → new formulation revision | everything |

#### Fit check observations on E19 [inference]
- A1 is named "Assumption" but the ontology says an assumption is an AssumptionUse of a Proposition; the example uses A1 as if it were the object. The proposition "Other relevant services are not the main bottleneck" and its AssumptionUse record are not separated in the example.
- C1 is a "Conclusion" with no corresponding entity class; it would be a Proposition + Argument/Justification.
- D1 "Decision: investigate database optimization" is called a decision, F1 a formulation: the example reuses D and F letters in a different sense from E12 (where D = formulation, E = decision). Cosmetic but confusing.
- The example never shows the Justification / SupportSet instances for C1, and never states whether E1/E2 independently support C1 (the exact question the OR model exists to answer).
- No temporal attributes, no authorization, no readiness assessment appear in E19, so v0.3's three-dimension claim is not demonstrated in the one worked example.

---

## 5. Diagrams

| # | Turn/sec | Type | Shows |
|---|---|---|---|
| D1 | T8 s1 | mermaid flowchart TD | PRT Entity → 9 groups → children (4.1) |
| D2 | T9 s2.2 | mermaid stateDiagram-v2 | first hypothesis state machine (4.5) |
| D3 | T9 s2.3 | stateDiagram-v2 | refined hypothesis lifecycle |
| D4 | T9 s2.5 | stateDiagram-v2 | knowledge-gap lifecycle |
| D5 | T9 s2.7 | stateDiagram-v2 | investigation execution state |
| D6 | T9 s8 | flowchart TD | A (assumption) + B (evidence) → C → D → E → F |
| D7 | T9 s9.1 | flowchart TD | two support sets, AND inside, OR between |
| D8 | T9 s10.3 | flowchart TD | invalidation procedure with two decision diamonds |
| D9 | T9 s12.1 | flowchart LR | service-quality feedback loop |
| D10 | T9 s15.2 | flowchart TD | reconciliation procedure |
| D11 | T9 s16 | flowchart TD | case → shared state → branches → revisions → reconciliation → integrated revision |
| D12 | T9 s18 | UI box layout | five managers between knowledge representation and formulation/authorization |
Mermaid sources for D2 to D5 are transcribed as transition lists in 4.5 (equivalent content). D6:
```mermaid
flowchart TD
    A["Assumption A: Database is primary bottleneck"] --> C["Conclusion C: Database optimization required"]
    B["Evidence B: Database wait times elevated"] --> C
    C --> D["Formulation D: Database performance problem"]
    D --> E["Decision E: Prioritize database work"]
    E --> F["Action F: Database optimization"]
```
D7:
```mermaid
flowchart TD
    C["Conclusion"]
    A["Premise A"] --> S1["Support set 1"]
    B["Premise B"] --> S1
    D["Premise D"] --> S2["Support set 2"]
    E["Premise E"] --> S2
    S1 --> C
    S2 --> C
```
D8 (10.3): New change event → Classify change → Find direct dependencies → Evaluate affected justification sets → {Any valid support path remains? Yes→Reassess confidence and scope; No→Invalidate affected justification} → {Material uncertainty remains? Yes→Mark review required→Generate investigation tasks; No→Revalidate or retain} → Recompute downstream consequences → Reassess dependent decisions → Record impact and provenance. (Note: "Generate investigation tasks" feeds into recompute: from both I and J paths.)

---

## 6. Methods and techniques

| Method | Role in the text | Stage |
|---|---|---|
| OWL 2 (W3C) | Formal class/property semantics; multi-class membership; property characteristics (inverse, symmetric, transitive, reflexive, disjointness); equality/inequality; reasoning. Explicitly NOT trusted for completeness | Eventual formalization (T8 s1, s8, s11) |
| SHACL | Validate graph conformance: cardinality, type, required properties; also validate structure of transition records | Record-integrity layer (T8 s8, s11; T9 s3) |
| W3C PROV-O | Interoperability reference for provenance and temporal event semantics: entities, activities, agents, derivation, revision, invalidation, qualified generation/revision | Provenance, revision (T9 s6.2, s19) |
| Jon Doyle's Truth Maintenance Systems (TMS) | Recorded justifications; belief revision when assumptions are contradicted; dependency-directed backtracking | Justification and invalidation (T9 s2.3, s9, s9.1, s19) |
| Bitemporal data modelling (valid time vs transaction time; "2026 systematic review") | Foundation for six temporal attributes and AS_KNOWN_AT vs CURRENT_UNDERSTANDING_OF | Temporal model (T9 s4 to 5) |
| Competency-question-driven ontology development | Evaluate the ontology by whether it can answer its design questions; proposed five categories (structural, epistemic, causal/explanatory, temporal/dependency, decision/formulation) then run five domains | Next step (T9 s22), acceptance test |
| Event sourcing | Mentioned only to say it is NOT committed to ("append-preserving" logical requirement) | Implementation, open |
| Dependency-graph traversal with typed edges | Impact analysis | Impact manager |
| Reconciliation (branch comparison) | Eight-step procedure | Branch manager |
Not named in slice: TRIZ, C-K, Cynefin, MECE. The "five domains" are named: software troubleshooting, product design, organizational strategy, scientific investigation, constrained optimization.
Citation markers (`<Cite refs=...>`) refer to external sources by opaque ids (turn424499view0 etc.); the source titles are not in the slice.

---

## 7. Decisions and rejected alternatives

### Settled (T8 s11 table plus text)
| Question | Decision |
|---|---|
| Is the problem a document? | No, an evolving relational representation |
| Proposition = claim? | No; an assertion expresses a proposition |
| Evidence = proof? | No; needs assessment relative to a proposition |
| Assumption = fact? | No; contextual use of a proposition |
| Hypothesis a separate truth kind? | No; a proposition with an investigative role |
| Conclusion = proposition? | No; a proposition produced through reasoning |
| Multiple formulations? | Yes, independent candidates |
| All relationships simple edges? | No; contested ones are first-class records |
| Updated formulation overwrites? | No; revisions immutable |
| Missing evidence = false? | No |
| Similar records identical? | No; identity separately established |
| Readiness a universal score? | No; per specific next operation |
Also: referent/representation/record separation; SituationOfConcern vs SituationRepresentation; ProblemFormulation vs FormulationRevision; Question vs Investigation; InvestigationResult vs source evidence; no copies of Claim/Fact/Assumption/Hypothesis/Conclusion as kinds; no independent global status field; hypothesis lifecycle separate from outcome; investigation execution separate from outcome; decisions are events; accepted_for_scope is a decision/adoption record; `merged` not a formulation state; bitemporal with six attributes; Justification + SupportSet added; typed dependencies (11) and importance (4); impact statuses separate; six graph types with different cycle rules; branches as first-class entity; reconciliation as an explicit activity; DAG lineage; logical roles of five managers, not services.

### Rejected / ruled out
- One universal status per knowledge item (T9 s1).
- A truth lifecycle for propositions (T9 2.1).
- Hashing the raw user sentence to make proposition IDs (T8 9.3), because paraphrase, ambiguity, incomplete context.
- Identity merging by similarity alone (T8 9.1 rule 5).
- Assuming transitivity of "hierarchical-sounding" relations (T8 s8).
- Indiscriminate downstream invalidation / arbitrary graph reachability (T9 s10, s11).
- Automatic rejection when evidence changes (T9 R4, PRT-D04).
- Silent reversal of decisions or pretending executed actions did not happen (T9 R8).
- "Selecting one winning branch" as the meaning of merge (T9 s15).
- Overwrite of earlier branch / silent discard of a branch.
- Relying on OWL alone for completeness (T8 s11).
- Treating real-world feedback loops and justification circularity as the same graph (T9 12.1).
- Committing to a technology: DB, language, serialization, URI format, event-sourcing DB (T8 preamble, 9.1; T9 s19).

---

## 8. Open questions the text raises or defers

T8 s12 "not frozen yet": exact lifecycle transition rules per entity (partly done in T9); temporal relationships and propagation rules (partly done); whether two records may be merged and under what authority; how changes to propositions propagate to dependent arguments and formulations (partly done T9); whether a formulation branch can be reconciled with another (done T9 s15); detailed cardinality profiles per problem-maturity stage; the formal mathematical representation model (never addressed).
T9 deferred or implied: definition of "material change" for new revision (T9 16.2); maximum propagation scope numbers (12.3); how the six graph kinds are stored/queried; epistemic assessment value vocabulary; SupportSet attributes; StakeholderPosition / ConflictAssessment / ChangeEvent fields; inference-rule representation (`Rule`); who has authority to merge identities; what counts as "independent" evidence (flagged as a risk, no test); evaluation rule for "new evidence may trigger reassessment ... without a defined evaluation rule" (no rule set given); competency question catalogue and acceptance tests (T9 s22); run of five domains; handling of unstructured/NLP ambiguity beyond `content` field; storage architecture.

---

## 9. External claims needing verification

| Claim | Where |
|---|---|
| OWL permits an individual to belong to multiple classes | T8 s1 |
| W3C OWL 2 guidance emphasizes relationship direction must be defined unambiguously; supports property hierarchies, inverse, property characteristics | T8 s5.1 |
| OWL 2 provides class disjointness, equality, property characteristics; SHACL "expressly designed to validate graph structures against conditions such as cardinality, types and required properties" | T8 s8, s11 |
| "OWL has equality and inequality constructs" | T8 s9.3 |
| Jon Doyle's TMS: records justifications, revises beliefs incrementally, dependency-directed backtracking, identifies assumptions on which conclusions depend | T9 intro, 2.3, 9.1 |
| W3C PROV-O: entities, activities, agents, derivations, revisions, invalidations; qualified generation/revision | T9 intro, 6.2, s19 |
| Bitemporal: two dimensions valid time / transaction time | T9 s4 |
| "The 2026 systematic review of bitemporal database research describes these two dimensions and their importance for traceability and historical reconstruction." (not named; verify existence, authors) | T9 s4 |
| Competency-question-driven ontology development evaluates ontologies by whether they answer design questions | T9 s22 (uncited) |
| PRT-specific classification of dependencies is "not an assertion that the existing TMS literature uses these exact classifications" (self-flagged as own design) | T9 9.3 |
Citations are given as opaque handles (turn424499view0, turn212867view0, turn162850view3, turn195064view1 etc.); the actual sources are not recoverable from the slice.

---

## 10. Weaknesses

1. **The promised domain tests are absent.** Coordinator expected cross-domain runs. T9 s22 defers them. Everything validated so far is one software-latency scenario (E1 to E19). Claim "PRT v0.1/0.2/0.3 ... Established" (T8 s11, T9 s21) is unearned: nothing has been tested against product design, strategy, science or optimisation. Strongest weakness. [T9 s21 to 22]
2. **Count mismatch:** T9 s21 says "25 initial rules"; s19 lists 24. T8 s2 says "refining the earlier entity list" with no count. [T9 s19, s21]
3. **Hypothesis lifecycle contradicted by its own refinement.** T8 4.4 lists HypothesisAssignment lifecycle as "Proposed, testing, supported, rejected, etc." (mixed outcome into lifecycle); T9 2.2 gives 9 mixed states; T9 2.3 splits them. T8 4.4 and 2.2 never retracted. Likewise Branch lifecycle (`created, active, paused, completed` + `abandoned, merged, rejected, archived`) and Question lifecycle repeat the lifecycle/outcome mixing that PRT-L05 forbids for investigations, and the "merged" ban for formulations (2.8) is violated by the branch `merged`. [T9 2.2, 2.3, 2.8, 14]
4. **"Never one status field" yet at least six status dimensions** (lifecycle, epistemic, authorization, impact, record validity, outcome). Only three are named "independent" in PRT-L01; impact and validity appear later as add-ons. No rule for which dimensions apply to which entity, or for consistency across them (e.g., can a `withdrawn` lifecycle entity be `review_required`?). [T9 s1, 6.1, 10.2]
5. **Epistemic assessment is the load-bearing concept and is never given a value set, scale, method or rule.** "Provisionally supported", "weakly supported", "materially challenged" appear as examples. The text itself says new evidence "must not automatically determine a final conclusion without a defined evaluation rule" and never supplies one. Hence "Determine whether a valid support path remains" (10.3) has no mechanism. [T9 3 rule 6; 10.3; 12 step 4]
6. **Determinism claimed without mechanism.** 12.2 asserts deterministic vs cognitive revalidation supports DPSE's "central separation" but the classification of a node into arithmetic vs LLM judgment is a manual tag no entity carries (no `Justification` field says whether its rule is deterministic). The impact algorithm step 6 ("Determine required work") is just a restatement. [T9 12.2]
7. **Typing of dependency vs. relationship vocabulary is duplicated.** Eleven dependency types (T9 9.3), relationship catalogue (T8 6), three relationship categories, RelationshipClaim predicates, Argument.hasPremise/hasWarrant, Justification.support_sets, derivedFrom, includesAssumption: five overlapping ways to say "depends on". No statement of which is authoritative for PRT-D05 ("follow typed dependencies"). Argument and Justification overlap heavily (both premises → conclusion, rule); relationship is unstated. [T8 6C; T9 9.2]
8. **Undefined or dangling entities:** Outcome (satisfies range), Observation (explains range), Decision (generic), Conclusion, ChangeEvent/InvalidationEvent, SupportSet attributes, Scope (used as a type everywhere, never defined: "Scope reference"), Rule, Authority/authority (Authorization needs "authority" but no Authority entity), Document/presentation revision. `ProblemCase` missing from the hierarchy; `ValuePreference` and `SuccessCriterion` in the table but not the hierarchy; Actor and Stakeholder group has no children in D1. [T8 s1, s2, s6]
9. **Cardinality contradictions.** `partOf` SourceFragment → SourceArtifact 1..1 but also `hasFragment` 0..*; `usesRevision` and `hasRevision` overlap; `hasRevision` "1..* once established" is not a cardinality; `assessedWithin` 1..1 to "Context / Investigation" (union). `affects` is 1..* yet a gap that affects nothing yet is valid at "identified". Text admits cardinalities are provisional but the "Required" markers in ProblemFormulation (problem_statement, target_situation, scope Required) conflict with "may have unknown ... scope ... explicitly marked unresolved". [T8 4.5, 6]
10. **Hand-waved identity.** Proposition identity requires "same meaning" plus qualifiers, and prohibits sentence hashing, but gives no procedure for deciding "same meaning" or "sufficiently justified" equivalence. This is the hardest NLP problem and it sits at the foundation of dedup, merge validation (15.3 step 3) and branch sharing (14.1 "Yes, when semantically identical"). [T8 9.3]
11. **Independence of evidence** is repeatedly invoked (T8 4.3, T9 15.3 step 6, 9.1 support sets "independent") but no representation of shared provenance/common cause is defined. OR semantics are therefore unsound as specified: two support sets that share a hidden common source are not independent. [T8 4.3; T9 9.1]
12. **Material change undefined** (T9 16.2) yet PRT-V01 makes "A material formulation change creates a new revision" an invariant. Unenforceable invariant; the text admits it.
13. **Bounded propagation has no bound** and no ordering (12.3). "Incomplete analysis represented as incomplete" (PRT-D06) needs a marker entity/status that does not exist (impact statuses lack an `analysis_incomplete`/`unevaluated` value; "unaffected" is the only negative, and the text forbids using it for unvisited nodes).
14. **Cycles:** Justification graph "cycles cannot be treated as independent proof" but no cycle-detection or well-founded-support algorithm is given (TMS literature handles this via labelling; not discussed). Same for "Investigation workflow ... explicit iteration semantics" (undefined).
15. **Temporal model overspecified for most entities.** Six time attributes plus valid_time precision/certainty/basis, bitemporal queries, per-relationship temporal scope, for every proposition/relationship/assessment/decision: heavy. No minimal profile; the text only says "a proposition does not need all six". Scope creep toward a full temporal knowledge-graph database; `AS_KNOWN_AT` needs storage commitments the text refuses to make.
16. **Scope creep versus the stated mission.** The preamble of DPSE is problem understanding; v0.3 builds a TMS, a bitemporal store, a version-control/branching system, a change-management engine and an authorization system. The "Decision and Governance" group (Authorization, ReadinessAssessment, OperationType) pulls execution-governance into a representation ontology. [T8 s1; T9 s2.9, s18]
17. **Inconsistent categorisation of the three-way split.** The referent/representation/record split is asserted as the key insight but the 34-class table never labels each class with its category, and the hierarchy diagram uses a different 9-way grouping. An implementer cannot tell which category a class belongs to. [T8 preamble vs s1]
18. **Unverified authority citations** (2026 bitemporal review, PROV-O/OWL/SHACL claims) via opaque handles; the TMS "dependency-directed backtracking" is invoked for propagation, but TMS itself does incremental label propagation, not typed review queues: the text acknowledges its classification is its own.
19. **Cosmetic example inconsistencies:** E12 letters (D formulation, E decision) vs E19 (F1 formulation, D1 decision). E19 has no temporal, authorization or readiness content. [T9 s8, s20]
20. **Process claims** at the head of T9 ("I'm extending that separation...", "temporal model is now explicit") are narration, not content.

---

## 11. Mapping to the TaskSpec effort

Read from /home/snoorullah/work/dots/docs/taskspec/map.md and GLOSSARY.md. Tickets referenced by number/title as in the map.

### 11.1 SUPPORTS
| PRT element | TaskSpec decision | Note |
|---|---|---|
| Immutable revisions; "FormulationRevision" never overwrites; revisions have parents | Ticket 01 / GLOSSARY **TaskSpec**: "revisable while the Task endures"; map "Task state and history ... revision history" (Not yet specified) | PRT supplies a concrete revision record (revision_id, parent_revisions, change_summary, changed_entities, triggering_events, validation_results) for the unspecified TaskSpec revision history |
| Transition contract (target, dimension, previous/new state, trigger, reason, performed_by, recorded_at) and "only declared transitions" | Map "Task state and history" (not yet specified); **Run** (GLOSSARY): typed stop reason, `passed`, `gate_failed` ... | Run stop reasons are the same idea as PRT "outcome separate from execution state" (PRT-L05). Direct support for keeping `Run` stop reason apart from Task lifecycle |
| Execution state vs outcome (Investigation Completed + outcome `inconclusive`) | **Run** typed stop reason; Task is "independently verifiable complete outcome" (ticket 01) | A Run `gate_failed` is not a failed Task; same distinction as "execution perfect but inconclusive" |
| Authorization is a separate dimension from lifecycle and readiness (authorizations issued, active, expired/revoked/consumed) | Map "Authoring: Claude drafts, the user approves"; ticket 31 "agents may fetch evidence but never author a tier" | Supports a separate approval record rather than a spec field |
| Closed vocabularies; "unresolved, not fabricated to satisfy a schema" (T8-N3) | Ticket 07 **Register / Controlled slot**; ticket 02 "estimates are the validator's output, never the author's" | Shared stance: do not let the author invent values; mark unknown explicitly. Compare `grounding: none` in ticket 31 |
| Identity by stable opaque ID, not by display name; version a changed artifact (T8 9.1) | Ticket 02 "id+hash", ticket 27 **Ref** (immutable pin, "Position is a fallback ... never its identity") | Strongly aligned: PRT SourceFragment = Ref locator + pinned version |
| "Similarity alone never permits automatic identity merging" | Ticket 08 four edge types incl. `duplicates` | Supports modelling duplicate as an explicit edge, not a silent merge |
| DAG lineage; acyclic revision/derivation graph (PRT-V02) | Ticket 08 `blocks` acyclic; `supersedes` | Supports acyclic enforcement; PRT's per-graph cycle policy table is a good template for ticket 08/30 |
| Branch fork with immutable fork_revision; branch-local records | **Base** (GLOSSARY: commit pin; spec valid only if tests fail at Base) | Same shape: work starts from an immutable pin; PRT calls it fork_revision |
| Append-only, history never rewritten | **Register** is append-only; "a changed meaning is a new entry" | Same invariant |
| Readiness references exact revision, not identity (PRT-V03) | **TaskSpec** records the Register version it validated against | Same pin-the-version idea; ticket 27 immutable pins |
| Distinguish invalid vs valid-but-incomplete (T8-N17) | Validator "checks a TaskSpec deterministically" | Gives a vocabulary: `invalid` vs `incomplete`; TaskSpec validator currently only has pass/fail |

### 11.2 CONTRADICTS or creates tension
| PRT element | TaskSpec decision | Tension |
|---|---|---|
| PRT lets any entity have multiple concurrent branches with branch-local assumptions and "kept_separate" outcomes | Ticket 01: a Task has "exactly one named parent" and one current TaskSpec; ticket 30 depth cap 6, allowed-parent table | PRT lineage is a DAG with multi-parent revisions; TaskSpec parent is a tree. Not a conflict for specs (parent ≠ revision parent) but a multi-parent merged formulation has no TaskSpec counterpart. Ticket 30's open "member-of edge" amendment may relate |
| Rich epistemic assessment (provisional support etc.) on every claim | Ticket 16 estimating: "a reference-class lookup ..., not a model"; ticket 17 "ordinal arithmetic forbidden ... output is a tier"; ticket 31 "taken as a max and never summed" | TaskSpec deliberately avoids numerical/graded epistemic scoring; PRT's qualitative assessments have no combination rule, which TaskSpec would reject as unverifiable |
| Six temporal attributes, bitemporal queries | Ticket 02 one `base` and `size`; map "Task state and history" unspecified | TaskSpec needs far less: a Base pin and revision time. PRT's temporal machinery is over-spec for a task contract [inference] |
| Many status dimensions per entity | GLOSSARY **Task**: "has an identity, a state and a history" (a single state) | PRT forbids a single status; TaskSpec glossary currently implies one. The map's "Task state" gap should decide whether lifecycle / outcome / approval stay separate |
| Hypotheses, assumptions as first-class contextual records | Ticket 02 closed schema of eight required fields plus optional human-needs; "closed schema" | PRT's open-ended ontology (60+ classes) vs a closed 8-field schema. Importing PRT would violate the closed-schema/smallness stance |
| Cosmetic wording change need not be a new revision (T9 16.2) | Ticket 02/07: `id+hash` of the spec; changes to controlled slots are checked by the Register | A hash changes on any edit, so TaskSpec treats cosmetic changes as new hashes; "material change" is undefined in PRT, whereas hashing is mechanical. Prefer the hash rule |

### 11.3 EXTENDS (concepts TaskSpec could borrow)
- **Justification / SupportSet / AND-OR / typed dependency with importance (required, contributory, optional, alternative)** extends ticket 08 edge types (`blocks, supersedes, duplicates, relates-to`). A "required vs contributory" mark could refine `blocks`. Also informs ticket 31's "derived unblocking" ground and the computed "unblocked share".
- **Impact-state set (unaffected, review_required, stale, invalidated, revalidation_required, revalidated, superseded)** gives a vocabulary for what happens to a TaskSpec when its Base pin or a Ref drifts or when a parent changes. TaskSpec hands drift detection to the reference-layer map (ticket 27, "Hand-off to the reference-layer map"); PRT's `stale` and `review_required` statuses are directly the interface that map would need to emit [inference].
- **Incomplete analysis must be reported as incomplete (PRT-D06)** matches the validator ideal: a validator should return `not_checked` rather than `pass` for unevaluated clauses; extends ticket "What does the validator check, and what does it output?".
- **Deterministic vs cognitive revalidation table (12.2)** extends the validator: arithmetic, constraint, query, structural validators are exactly the checks the TaskSpec validator can run deterministically vs "LLM-generated hypothesis" requiring an executor.
- **ContradictionAssessment outcomes** (conditional, apparent, caused_by_scope_mismatch, caused_by_definition_mismatch) extend ticket 07/29: detecting a spec clause that contradicts another is a validator job; scope/definition mismatch maps to Register term mismatch.
- **Transition contract and "reversal only by a new transition"** extend the unspecified "Task state and history".
- **Three validation layers (ontological consistency, record integrity, epistemic integrity)** parallel the validator's layers: schema (record integrity), Register/vocabulary (consistency), tests-must-fail-at-Base and Gate rules (epistemic integrity) [inference].
- **Branch/merge of formulations** extends ticket 30 (levels above a Task: Goal/Sprint decomposition) for the case where two decompositions of a Goal are compared.
- **Question / KnowledgeGap / Investigation** entities correspond to TaskSpec "optional human-needs" (ticket 02) and to research tickets; a gap resolved only "for the specified purpose" is analogous to a Task-level test scoped to an outcome.

### 11.4 Concepts TaskSpec lacks entirely
- Epistemic status of claims (assumption vs hypothesis vs fact); TaskSpec has no assumption register (ticket 14 gaps mention reference drift but not assumption tracking).
- Dependency-directed invalidation of decisions when an upstream premise changes (a decision to build X rests on assumption Y). TaskSpec has `blocks` edges only.
- Bitemporal "as known at t" querying of a spec.
- Explicit authorization records with revoke/expire/consume lifecycle.
- Stakeholder, Need, ValuePreference, Goal-to-Objective decomposition with conflict/priority edges: closest TaskSpec concept is ticket 17/31 priority and impact grounding, but those are lookup tiers, not stakeholder-held preferences.
- Contradiction and conflict assessment as first-class records.
- Competency-question acceptance testing of the schema. [Related: TaskSpec's acceptance is "flags today's 7 failed delegate specs ... passes a rewrite of each", and ticket 21 experiment method. The competency-question idea is the same discipline applied to ontology; worth reusing.]

### 11.5 Caution for reuse [inference]
TaskSpec is a contract for delegated, cheaply executable work with a closed schema and deterministic validator; PRT v0.2/0.3 is an open, research-grade problem-understanding ontology. Borrow patterns (immutable revisions, run outcome vs execution state, incomplete-vs-invalid, impact states, AND/OR required/alternative edges), not the class inventory.
