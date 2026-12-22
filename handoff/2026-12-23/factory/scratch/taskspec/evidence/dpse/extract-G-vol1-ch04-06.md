# Extract G: DPSE Volume I, Chapters 4-6 (turns 20, 21, 22)

PRIVATE. Git-excluded. Do not commit or copy.
Source: `turn-20.md`, `turn-21.md`, `turn-22.md` (read in full).

Actual chapter titles match the expectation, no numbering drift:

| Turn | Chapter as titled | Draft tag |
|---|---|---|
| 20 | Chapter 4 - Semantic Ontology | Draft 0.1, "Proposed DPSE specification", "Normative architecture" |
| 21 | Chapter 5 - Epistemology, Evidence and Uncertainty | same |
| 22 | Chapter 6 - Assumptions, Hypotheses and Unknowns | same |

Chapter 4 says Chapter 3 established "DPSE reasons over representations rather than reality" and defined the Problem Dossier (6.12.4 refers back to it).
Chapter 7 is announced as "Problem Boundaries, Scope and System Context".

---

## 1. Section map

### Turn 20 - Ch 4 Semantic Ontology
| § | Heading |
|---|---|
| 4.1 | Purpose and scope (4.1.1 Objectives: 10 items; 4.1.2 Design principle: five dimensions) |
| 4.2 | Ontology architecture (4.2.1 Conceptual layers; 4.2.2 Ontological commitment) |
| 4.3 | Semantic objects (4.3.1 Entity ... 4.3.12 Unknown) |
| 4.4 | Intent and outcome ontology (4.4.1 Goal ... 4.4.6 Success criterion) |
| 4.5 | Requirements, constraints and invariants (.1 Requirement, .2 Constraint, .3 Invariant, .4 Dependency, .5 Feasibility) |
| 4.6 | Proposed solutions, interventions, existing decisions (.1 Proposed solution, .2 Intervention, .3 Existing implementation, .4 Technology preference, .5 Decision, .6 Solution-direction audit) |
| 4.7 | Semantic relationships (.1 core categories, .2 semantics, .3 qualification) |
| 4.8 | Qualifiers and semantic composition (negation, quantifiers, conditions, modality, temporal, units, attribution/perspective) |
| 4.9 | Semantic type versus epistemic status (.1 status vocabulary, .2 confidence is not truth, .3 evidence and source) |
| 4.10 | Perspective, stakeholder and authority |
| 4.11 | Composite semantic object model (.1 common structure, .2 requirement example, .3 multiple interpretations, .4 object graph) |
| 4.12 | Ontology extensibility and semantic governance (core/domain, unknown types, versioning, open-world) |
| 4.13 | Ontology validation and integrity (structural, semantic, cross-object, no manufactured certainty) |
| 4.14 | Normative requirements (SEM-REQ-001..026, extra SHOULD/MAY lists) |
| 4.15 | Verification and conformance tests (SEM-T01..T15) |
| 4.16 | Research foundations |
| 4.17 | Unresolved questions (SEM-OPEN-001..010) |
| 4.18 | Relationship to wider DPSE architecture |
| 4.19 | Chapter conclusion, completion record, "Next: Chapter 5" |

### Turn 21 - Ch 5 Epistemology
| § | Heading |
|---|---|
| 5.1 | Purpose and scope (.1 Objectives: 11; .2 Foundational principle; .3 Scope boundary) |
| 5.2 | Epistemology as a computational discipline (belief/justification/knowledge claim; context-dependence; epistemic responsibility) |
| 5.3 | The evidence model (definition, claim-relative, evidence vs source, 12 evidence classes, not truth by attachment, evidence graph) |
| 5.4 | Evidence quality and applicability (relevance, reliability, validity, accuracy/precision, completeness, independence, timeliness, applicability, quality profile Q(E,C)) |
| 5.5 | Evidence acquisition and provenance (acquisition record, provenance chain, integrity, independence graphs, provenance failure) |
| 5.6 | Evidence vs verification vs validation (formal proof and correspondence; assurance chain) |
| 5.7 | Uncertainty: seven types and taxonomy table |
| 5.8 | Probability, confidence, uncertainty (frequentist, Bayesian, qualitative, false precision) |
| 5.9 | Competing evidence and contradictory claims (evidence conflict, claim contradiction, handling, reconciliation, normative disagreement) |
| 5.10 | Falsifiability, testing, counterexamples (adversarial search, confirmation-bias controls) |
| 5.11 | Evidence sufficiency and decision thresholds (7 sufficiency states, decision gates, conditional decisions, sufficiency is not authority) |
| 5.12 | Value of information and investigation planning (VOI, priority heuristic, discriminating evidence, plan, stopping) |
| 5.13 | Unknown unknowns and epistemic limitations (limitations register, humility) |
| 5.14 | Epistemic assessment lifecycle (8 states, assessment record, reassessment triggers, dependency-aware invalidation) |
| 5.15 | Epistemic architecture (10 shared services; interactions with PUFE, Problem Intelligence, Solution Discovery, Validation and Decision, Methodology Intelligence) |
| 5.16 | Deterministic and probabilistic responsibility boundaries (table; LLM may/must-not; deterministic acceptance) |
| 5.17 | Normative requirements (EPI-REQ-001..030) |
| 5.18 | Conformance tests (EPI-T01..T20) |
| 5.19 | Research foundations |
| 5.20 | Unresolved questions (EPI-OPEN-001..012) |
| 5.21 | Conclusion |
| 5.22 | Completion record; "Next: Chapter 6" |

### Turn 22 - Ch 6 Assumptions, Hypotheses, Unknowns
| § | Heading |
|---|---|
| 6.1 | Purpose and scope (.1 Objectives: 12; .2 Principle; .3 Scope) |
| 6.2 | Fundamental distinctions (Assumption, Hypothesis, Unknown, Fact, Decision, comparison table) |
| 6.3 | Assumption lifecycle (12 states, state diagram, acceptance is not verification) |
| 6.4 | Assumption discovery (explicit, implicit, hidden in formulations, in requirements, in methodologies, 10 techniques, discovery is not invention) |
| 6.5 | The assumption object (JSON structure, required fields, four orthogonal classifications) |
| 6.6 | Dependencies and propagation (dependency graph, 10 relationship types, transitive propagation, propagation control / laundering) |
| 6.7 | Hypothesis construction (structure, 8 classes, hypothesis vs explanation, competing, evaluation, lifecycle) |
| 6.8 | Unknowns classification (12 categories, known/suspected/unknown-unknown, unknown object, resolution, never silently fill) |
| 6.9 | Criticality and prioritization (8 dimensions, 4 classes, centrality, detectability, heuristic P_A) |
| 6.10 | Testing and stress testing (logical, empirical, counterfactual, sensitivity, scenario, robustness) |
| 6.11 | Ownership, expiry, governance (ownership, expiry, acceptance authority, review triggers) |
| 6.12 | Assumption and Unknowns Registry (AUR) (architecture, 12 responsibilities, does not own truth, Dossier integration) |
| 6.13 | Failure modes (ASM-F01..F15; laundering anti-pattern, 5-step example) |
| 6.14 | Normative requirements (ASM-REQ-001..030) |
| 6.15 | Conformance tests (ASM-T01..T22) |
| 6.16 | Research foundations |
| 6.17 | Unresolved questions (ASM-OPEN-001..012) |
| 6.18-6.19 | Conclusion, completion record, "Next: Chapter 7" |

---

## 2. Defined terms

Every term the three chapters define or coin.

### 2a. Semantic objects (Ch 4)
| Term | Definition (close paraphrase) | § |
|---|---|---|
| Semantic type | "What kind of thing is this?" What an object means. | 4.1.2, 4.9 |
| Epistemic status | "What is known or believed about it?" What is known about the content. Orthogonal to type. | 4.1.2, 4.9 |
| Provenance | Where it came from. | 4.1.2 |
| Temporal validity | When it applies. | 4.1.2 |
| Authority | Who or what has the right to assert, establish or approve it. | 4.1.2, 4.10.3 |
| Entity | Identifiable object, person, organization, system, concept, resource, location or other distinguishable subject. Identity not inferred from names. | 4.3.1 |
| Utterance | An original expression produced by a source (sentence, paragraph, meeting statement, system message, measurement record, API response). Preserves wording, negation, qualifiers. | 4.3.2 |
| Proposition | Content representation that can be evaluated true, false, partially supported, indeterminate. Not itself evidence. | 4.3.3 |
| Claim | A proposition or other meaningful assertion attributed to a source. Preserves attribution. | 4.3.4 |
| Assertion | The act of presenting content as true, valid or applicable. Distinct from the proposition asserted. | 4.3.5 |
| Observation | Recorded perception or detection of a condition, event or state. Distinct from interpretation. | 4.3.6 |
| Measurement | An observation expressed through a defined procedure, scale or unit. Never context-free. | 4.3.7 |
| Fact | "A proposition accepted as established within a specified context and evidence policy." Not universal or permanent. Revisable. | 4.3.8, 6.2.4 |
| Inference | Conclusion derived from one or more premises through an identifiable reasoning process; retains premises and method. | 4.3.9 |
| Hypothesis | Proposed explanation, relationship or proposition not yet established. | 4.3.10, 6.2.2 |
| Assumption | Content temporarily accepted for reasoning, planning or execution without sufficient establishment. Must be explicit, scoped, traceable. | 4.3.11, 6.2.1 |
| Unknown | Information currently absent, unresolved, inaccessible or insufficiently established. Absence is not negation. | 4.3.12, 6.2.3 |
| Goal | Desired state or condition an actor intends to achieve. No measure implied. | 4.4.1 |
| Objective | Sufficiently defined intended outcome that guides action and evaluation. | 4.4.2 |
| Preference | Relative desirability among alternatives. Not mandatory; overridable. | 4.4.3 |
| Aspiration | Desired direction not yet precise or measurable enough to be an objective. | 4.4.4 |
| Non-goal | Explicitly identified outcome outside the intended objective. | 4.4.5 |
| Success Criterion | Condition under which an objective or requirement is satisfied. Not activity completion. | 4.4.6 |
| Requirement | Condition, capability, behavior or property a system is expected or obligated to satisfy. Normative, not a factual claim. | 4.5.1 |
| Constraint | Limits the admissible solution space. | 4.5.2 |
| Invariant | Property that MUST remain true across a defined set of states or transitions. | 4.5.3 |
| Dependency | One object, condition, activity or outcome relies on another. | 4.5.4 |
| Feasible | Satisfies all applicable hard constraints within scope; Feasible(s) iff for all c in C_H, c(s)=true. | 4.5.5 |
| Proposed Solution | Candidate approach to address a problem. Not proof it is necessary. | 4.6.1 |
| Intervention | Action or change intended to influence a system, process or condition. | 4.6.2 |
| Existing Implementation | Mechanism, technology, process already present. Describes current state, not effectiveness. | 4.6.3 |
| Technology Preference | Preferred technology or direction. Distinct from requirement, existing implementation, evidence of best, external constraint. | 4.6.4 |
| Decision | Authorized selection or determination. Not a proposal or preference. May become a constraint downstream within its authorized scope and validity. | 4.6.5 |
| Solution-direction audit | PUFE capability: detect a proposed solution presented as the problem and decompose it. | 4.6.6 |
| Evidence Item | Information used to support, undermine, verify or evaluate a proposition (4.9.3); 5.3.1 widens to "identifiable information product relevant to evaluating a claim, proposition, hypothesis, requirement or decision". | 4.9.3, 5.3.1 |
| Source | Origin of information. Not interchangeable with evidence item. | 4.9.3 |
| Stakeholder | Actor or group that has interest in, is affected by, influences, or is responsible for the problem or its resolution. | 4.10.1 |
| Perspective | Contextualized interpretation from a stakeholder, discipline, role or framework. Not mere rewording. | 4.10.2 |
| Core / Domain / Application / Execution ontology | Four ontology tiers (see 4.12.1). | 4.12.1 |
| Open-world semantics | Unrecorded property or relationship is not assumed absent. | 4.12.4 |

### 2b. Epistemic terms (Ch 5)
| Term | Definition | § |
|---|---|---|
| Belief / Justification / Knowledge claim | Belief: proposition treated as true by an actor. Justification: reasons/evidence/methods supporting it. Knowledge claim: proposition presented as established within a defined framework. | 5.2.1 |
| Acquisition record | Per-evidence record (12 fields, see section 4). | 5.5.1 |
| Provenance chain | Derivation chain of evidence transformations. | 5.5.2 |
| Verification | Determines whether a defined object/process/result satisfies specified requirements. "Did we establish that the specified thing conforms to the specified conditions?" | 5.6.2 |
| Validation | Determines whether the result is suitable for intended purpose and actual needs. "Did we establish that the right thing has been produced for the intended use?" | 5.6.3 |
| Accuracy / Precision | Accuracy: closeness to reference/true value. Precision: repeatability/dispersion. | 5.4.4 |
| Aleatory uncertainty | Inherent variability or randomness. | 5.7.1 |
| Epistemic uncertainty | Incomplete or imperfect knowledge; reducible by investigation. | 5.7.2 |
| Model uncertainty | Representation may not capture the system. | 5.7.3 |
| Measurement uncertainty | Limits of the measurement process. | 5.7.4 |
| Semantic uncertainty | Meaning or reference unclear ("fast", "recently"). | 5.7.5 |
| Structural uncertainty | Which entities/relations/mechanisms/constraints belong in the model. | 5.7.6 |
| Decision uncertainty | Uncertainty about consequences, desirability or relative value of alternatives. | 5.7.7 |
| Evidence Conflict | Two or more evidence items appear to support incompatible assessments. | 5.9.1 |
| Claim Contradiction | Two claims express incompatible propositions under overlapping conditions and scope. | 5.9.2 |
| Counterexample | Instance showing a proposition/rule does not hold universally under its stated conditions. | 5.10.2 |
| Value of Information (VOI) | Expected benefit of obtaining information before deciding. VOI = EV_with - EV_without - C_info. | 5.12.1 |
| Epistemic limitations register | Record of material limitations (9 fields, see section 4). | 5.13.3 |
| Epistemic humility | System must be able to say "insufficient", "sources disagree", "mechanism not established", etc. as valid outputs. | 5.13.4 |
| Assessment | A recorded epistemic evaluation of a target (13-field record). | 5.14.2 |
| Dependency-aware invalidation | When an assessment changes, identify downstream dependents; they need reassessment, not automatic falsification. | 5.14.4 |
| Conditional decision | Decision justified only if named conditions hold. | 5.11.5 |
| Decision gate / evidence gate | Check before consequential action. | 5.11.4 |

### 2c. Terms from Ch 6
| Term | Definition | § |
|---|---|---|
| Assumption (6.2.1) | "A proposition provisionally treated as true for a specified reasoning, modeling, planning or decision purpose without sufficient establishment to treat it as verified knowledge." MUST have a defined scope of use. | 6.2.1 |
| Hypothesis (6.2.2) | "A proposition proposed for investigation or evaluation." Explains, predicts or characterizes; need not be accepted as a premise. | 6.2.2 |
| Unknown (6.2.3) | "An identified information requirement or unresolved question ... not currently established within the DPSE knowledge model." Not necessarily a proposition. | 6.2.3 |
| Decision (6.2.5) | "An authorized or otherwise recognized selection among alternatives, or an explicit acceptance of a course of action." | 6.2.5 |
| Assumption Dependency | Validity or applicability of a reasoning object depends on an assumption; not necessarily causal. | 6.6.1 |
| Assumption laundering | Gradual transformation of an unverified premise into apparent organizational knowledge through repeated reuse. | 6.6.5 |
| Explanation | Account of why a phenomenon occurs; may contain multiple hypotheses, assumptions, causal relations, evidence. Distinct from hypothesis. | 6.7.3 |
| Known unknown / Suspected unknown / Unknown unknown | Specific gap identified / reason to believe a factor is missing / not yet recognized as missing. | 6.8.2 |
| Assumption and Unknowns Registry (AUR) | Shared logical capability maintaining identity, lifecycle, provenance, dependencies and assessment status of assumptions, hypotheses, unknowns. Authoritative for lifecycle and relationships, not truth. | 6.12 |
| Dependency centrality | How many downstream objects rely on an assumption. | 6.9.3 |
| Failure detectability | How visible an assumption failure would be (5 levels). | 6.9.4 |

### 2d. Duplicate or inconsistent definitions (flagged)
1. **Fact** 4.3.8 and 6.2.4: consistent. 4.3.8 adds five required components (proposition, scope, evidence or authoritative basis, validity context, revisable status). 6.2.4 drops them. Minor.
2. **Hypothesis** 4.3.10 ("explanation, relationship or proposition not yet established") vs 6.2.2 ("proposition proposed for investigation"): 6.2.2 is narrower; 6.7.3 then separates explanation.
3. **Assumption** 4.3.11 ("temporarily accepted ... without sufficient establishment") vs 6.2.1 ("provisionally treated as true for a specified purpose"). 6.2.1 adds a mandatory purpose scope. Consistent, 6.x stricter.
4. **Unknown** 4.3.12 ("information absent, unresolved, inaccessible") vs 6.2.3 ("not necessarily a proposition": missing value, unresolved identity, incomplete model). 6.2.3 wider.
5. **Decision** 4.6.5 (authorized selection) vs 6.2.5 (adds "otherwise recognized" and "explicit acceptance of a course of action"). 6.2.5 broadens.
6. **Evidence Item** 4.9.3 vs 5.3.1: consistent; 5.3.1 widens targets to requirement and decision.
7. **Epistemic status vs semantic type overlap (real inconsistency).** 4.9 says type and status are orthogonal and "MUST NOT encode these conditions by changing the underlying semantic type". But the 4.9.1 status vocabulary includes `Hypothesized`, `Assumed`, `Unknown`, `Inferred`, `Superseded`, which are also semantic types (Hypothesis, Assumption, Unknown, Inference) or relationships (`supersedes`).
8. **Overlapping status vocabularies** (4.9.1 thirteen statuses; 5.11.3 seven sufficiency states; 5.14.1 eight assessment states; 5.16.2 five assessment statuses; 6.3.1 twelve assumption states; 6.7.6 hypothesis lifecycle). No chapter maps them. Listed in full in section 4.
9. **Assumption origin defined three ways:** 6.4.7 (explicitly stated / logically required / strongly implied / possible-suggested), 6.5.1 JSON `"origin": "inferred"`, 6.5.3 (explicit / inferred / methodology-derived / model-derived / inherited / externally imposed). Not reconciled.
10. **`"epistemic_status": "unverified"`** in the 6.5.1 JSON is not in the 4.9.1 vocabulary (nearest: Unassessed or Assumed). `role: "planning"` is not in the 6.5.3 role list.

---

## 3. Normative statements

Numbering: T20-Nn (Ch 4), T21-Nn (Ch 5), T22-Nn (Ch 6). The three formal requirement tables are verbatim. Inline MUST/SHALL/SHOULD statements not in the tables follow, verbatim where short and grouped where they come as lists (quoted text is verbatim; "..." marks elisions).

### 3a. Ch 4 - formal requirement table (4.14), verbatim
T20-N1 SEM-REQ-001 DPSE MUST assign an explicit semantic type to every material semantic object.
T20-N2 SEM-REQ-002 DPSE MUST distinguish semantic type from epistemic status.
T20-N3 SEM-REQ-003 DPSE MUST preserve original utterances or recoverable source references.
T20-N4 SEM-REQ-004 DPSE MUST preserve attribution for claims and assertions.
T20-N5 SEM-REQ-005 DPSE MUST distinguish observations, measurements, interpretations and inferences.
T20-N6 SEM-REQ-006 DPSE MUST distinguish goals, objectives, preferences, aspirations and non-goals.
T20-N7 SEM-REQ-007 DPSE MUST distinguish requirements, constraints and invariants.
T20-N8 SEM-REQ-008 DPSE MUST distinguish proposed solutions from problem formulations.
T20-N9 SEM-REQ-009 DPSE MUST distinguish existing implementations from proposed interventions.
T20-N10 SEM-REQ-010 DPSE MUST preserve negation, quantifiers, conditions and material qualifiers.
T20-N11 SEM-REQ-011 DPSE MUST preserve relevant temporal and scope information.
T20-N12 SEM-REQ-012 DPSE MUST represent relationships using defined semantics.
T20-N13 SEM-REQ-013 DPSE MUST NOT interpret correlation as causation without additional justification.
T20-N14 SEM-REQ-014 DPSE MUST NOT interpret evidence attachment as automatic verification.
T20-N15 SEM-REQ-015 DPSE MUST preserve stakeholder perspectives and material disagreements.
T20-N16 SEM-REQ-016 DPSE MUST distinguish epistemic confidence from decision authority.
T20-N17 SEM-REQ-017 DPSE MUST support explicit unknown and ambiguous semantic classifications.
T20-N18 SEM-REQ-018 DPSE MUST preserve provenance for derived semantic objects.
T20-N19 SEM-REQ-019 DPSE MUST support versioned ontology definitions.
T20-N20 SEM-REQ-020 DPSE MUST NOT silently reinterpret previously established semantic objects.
T20-N21 SEM-REQ-021 DPSE MUST support domain-specific ontology extensions.
T20-N22 SEM-REQ-022 DPSE MUST use open-world semantics by default.
T20-N23 SEM-REQ-023 DPSE MUST support structural, semantic and cross-object validation.
T20-N24 SEM-REQ-024 DPSE MUST preserve the distinction between normative expectations and descriptive statements.
T20-N25 SEM-REQ-025 DPSE MUST allow multiple competing interpretations of an ambiguous source statement.
T20-N26 SEM-REQ-026 DPSE MUST support traceability from semantic objects to original sources and transformations.

### 3b. Ch 4 - inline statements (not in the table)
T20-N27 (4.1.1) "The ontology SHALL: 1. Define the fundamental semantic entities used to represent problems. 2. Distinguish the content of a statement from its source and epistemic status. 3. Represent objectives, requirements, constraints and preferences without conflating them. 4. Preserve proposed solutions separately from problem definitions. 5. Represent relationships, dependencies, conditions, qualifications and temporal validity. 6. Support multiple interpretations and competing formulations. 7. Support deterministic validation of semantic structures. 8. Permit extensions without invalidating existing representations. 9. Preserve traceability from every derived semantic object to its originating information. 10. Support representations across technical, organizational, scientific, financial and other problem domains."
T20-N28 (4.1.2) "The ontology MUST distinguish at least five independent dimensions" (semantic type, epistemic status, provenance, temporal validity, authority). "These dimensions MUST NOT be collapsed into one classification or confidence score."
T20-N29 (4.2.2) "DPSE SHALL treat ontology objects as representations of meaning, not as declarations that the represented content is necessarily true." Invariant: "None of these object types automatically establishes truth, correctness, authority or applicability."
T20-N30 (4.2.1) Layers are "conceptually distinct, although implementations MAY combine their physical storage."
T20-N31 (4.3.1) "Entities MUST have stable identities within their applicable identity scope." "An entity identity MUST NOT be inferred solely from matching names." "Entity resolution MUST preserve ambiguity when identity cannot be established." Entity SHOULD support: identifier, entity type, names and aliases, descriptions, identity scope, source references, temporal validity, relationships.
T20-N32 (4.3.2) "DPSE MUST retain the original utterance or an exact source reference sufficient to recover it. It MUST NOT silently replace original wording with a normalized interpretation."
T20-N33 (4.3.4) "A claim MUST preserve attribution." "A claim MAY be supported, challenged, contradicted or left unresolved by evidence."
T20-N34 (4.3.6) "Observations MUST be distinguished from interpretations."
T20-N35 (4.3.7) A measurement SHOULD record: subject/property, value, unit, method, instrument/source, time, calibration/reliability, precision and uncertainty, sampling conditions. "A measurement MUST NOT be treated as context-free."
T20-N36 (4.3.8) "DPSE SHALL use the term Fact cautiously." "A fact MUST have: A proposition. An applicable scope. Supporting evidence or an explicitly defined authoritative basis. A validity context. A status that can be revised." "The system MUST distinguish: a fact accepted under current evidence; a claim presented as factual by a source; a measurement; an inference; an assumption."
T20-N37 (4.3.9) "An inference MUST retain its premises and derivation method." Probabilistic, heuristic or assumption-dependent character "MUST be preserved."
T20-N38 (4.3.10) A hypothesis SHOULD include: phenomenon explained, supporting observations, competing explanations, expected observations if true, falsification conditions, proposed tests. "A hypothesis MUST NOT be silently promoted to a fact merely because it is repeatedly referenced."
T20-N39 (4.3.11) An assumption "MUST be explicit, scoped and traceable." SHOULD include: reason for adoption, responsible party, evidence available, consequences if false, validation method, expiry or review condition.
T20-N40 (4.3.12) "Unknowns MUST be represented explicitly where they materially affect reasoning. Absence of an assertion MUST NOT be interpreted as evidence of its negation."
T20-N41 (4.4) "DPSE MUST distinguish what an actor wants from what the system is required to deliver."
T20-N42 (4.4.2) Objective SHOULD identify: desired outcome, subject, scope, measurement basis, target, time horizon, relevant conditions. "Objectives MAY be hierarchical." "An objective hierarchy MUST NOT imply that lower-level objectives are automatically valid or sufficient."
T20-N43 (4.4.3) Preference SHOULD record: preferred alternative/property, relative strength, context, originating stakeholder, override conditions. "It MAY be overridden when a justified trade-off or higher-priority constraint demands it."
T20-N44 (4.4.4) "DPSE MUST NOT force every aspiration into a numerical target prematurely."
T20-N45 (4.4.6) "A success criterion MUST identify the evaluation conditions sufficiently to permit consistent assessment." SHOULD distinguish: functional correctness, operational performance, safety, compliance, economic value, stakeholder acceptance. "Success criteria MUST NOT be confused with activity completion."
T20-N46 (4.5.1) "Every requirement SHOULD preserve its source, rationale, applicability and verification method." "A requirement is normative ... It is not a factual claim that the current system already satisfies it."
T20-N47 (4.5.2) "The distinction between hard and soft constraints MUST be explicit." "A preference MUST NOT be promoted into a hard constraint without justification or authorization."
T20-N48 (4.5.4) "DPSE MUST distinguish dependencies from causal relationships. A prerequisite is not necessarily a cause."
T20-N49 (4.5.5) "A candidate that violates a hard constraint MUST NOT be presented as fully feasible unless the constraint has been formally revised, waived or shown to be inapplicable by an authorized process."
T20-N50 (4.6.2) Intervention SHOULD identify: target system, intended mechanism, expected effects, preconditions, potential side effects, reversibility, evaluation method.
T20-N51 (4.6.4) Technology Preference "MUST remain distinct from" a requirement to use it, an existing implementation, evidence it is best, an external constraint.
T20-N52 (4.6.5) Decision SHOULD include: subject, selected alternative, alternatives considered, decision-maker or authority, rationale, evidence considered, applicable constraints, decision time, conditions for review or reversal. "Once a decision is made, it may become a constraint for downstream execution, but only within its authorized scope and validity."
T20-N53 (4.6.6) "PUFE MUST be able to identify when a user presents a proposed solution as though it were the problem." "The system MUST preserve the original proposal while allowing alternative problem formulations to be investigated."
T20-N54 (4.7) "DPSE MUST represent relationships as typed semantic objects or equivalent typed relations." "Relationships MUST have defined semantics." `supports` MUST NOT be interpreted as `proves`; `correlates_with` MUST NOT imply `causes`; `depends_on` MUST NOT imply `causes`; `implements` MUST NOT imply `satisfies`; "`satisfies` MUST be evaluated against a defined requirement or criterion"; "`supersedes` MUST preserve the identity and history of the superseded object."
T20-N55 (4.8) "The ontology MUST support compositional meaning." "DPSE MUST preserve the scope of negation. It MUST NOT normalize 'not always available' into 'never available.'" "Quantifiers MUST be retained during semantic extraction and normalization." Conditions: "The ontology SHOULD represent: antecedent, consequent, applicability scope, temporal conditions, exceptions." "DPSE MUST preserve modality. In particular, the normative meanings of MUST, SHOULD and MAY MUST NOT be flattened into generic statements of intent." "DPSE SHOULD distinguish event time, observation time, assertion time, recording time and validity interval where relevant." "Quantified propositions MUST preserve their units and comparison semantics." "DPSE MUST preserve stakeholder attribution and perspective rather than manufacturing consensus through semantic aggregation."
T20-N56 (4.9) "DPSE MUST NOT encode these conditions by changing the underlying semantic type." "The ontology SHOULD permit multiple epistemic assessments, each tied to its evaluator, evidence, time and method."
T20-N57 (4.9.2) Confidence: "MUST have an identified subject"; "Its interpretation MUST be defined"; "Its source or estimation method MUST be recorded"; "Its uncertainty MUST be preserved"; "It MUST NOT substitute for evidence"; "It MUST NOT automatically determine authorization or acceptance." "A language model's confidence-like output is not, by itself, evidence that a proposition is correct."
T20-N58 (4.9.3) "Evidence MUST be linked to the specific propositions or claims it is relevant to. DPSE MUST NOT assume that attaching evidence to a document validates every statement in that document."
T20-N59 (4.10.2-3) "A perspective MUST NOT be treated as merely a different wording of an otherwise identical objective." "Authority MUST be evaluated independently of epistemic confidence." "DPSE MUST distinguish: 1. Who has knowledge. 2. Who is making an assertion. 3. Who has decision authority. 4. Who is affected. 5. Who has approval or veto rights."
T20-N60 (4.11) "The ontology SHOULD use a compositional model rather than attempting to represent every possible concept as an unrelated flat object type." "The ontology MUST define applicability rules for each type" (which of the 11 components apply).
T20-N61 (4.12) "DPSE SHOULD distinguish" core, domain, application, execution ontologies. "Domain extensions MUST declare their relationship to core concepts." "If DPSE cannot reliably classify a semantic object, it MUST preserve the original content and represent the classification as unresolved or ambiguous. It MUST NOT force the object into the nearest known type merely to satisfy a schema." "Ontology definitions MUST be versioned." "A semantic object created under an earlier ontology version MUST retain enough information to establish how it was interpreted at the time." "A semantic change MUST NOT be applied retroactively without an explicit migration or reinterpretation record." "DPSE SHALL use an open-world default for knowledge representation." "If a property or relationship is not recorded, DPSE MUST NOT assume it does not exist." "Closed-world assumptions MAY be applied within explicitly defined datasets or validation procedures."
T20-N62 (4.13) "DPSE MUST implement structural and semantic integrity checks." "DPSE MUST keep these validation outcomes separate" (structurally valid != true; coherent != authorized; well-formed != supported).
T20-N63 (4.14.1) DPSE SHOULD: prefer compositional structures over broad overloaded types; maintain a controlled vocabulary for core semantic types and relationships; provide human-readable explanations for automated classifications; record reasoning behind ambiguous or disputed classifications; permit ontology extensions without requiring changes to the core reasoning architecture; maintain semantic compatibility information between ontology versions. DPSE MAY: use external ontologies and standards; maintain multiple domain-specific semantic views over a common source representation; "Apply probabilistic semantic classification before deterministic structural validation."
T20-N64 (4.15.1) "An implementation MUST pass all applicable mandatory tests before its ontology output can be considered conformant." "Conformance establishes that the system preserves and validates the distinctions it claims to support." (Not that it interprets natural language correctly.)
T20-N65 (4.16) "The implementation SHOULD reuse established standards where appropriate rather than inventing unnecessary replacement formats."
T20-N66 (4.18) "Feedback from later engines MUST be capable of changing the epistemic status, validity or interpretation of earlier semantic objects without destroying their provenance or history."
T20-N67 (4.19) "DPSE MUST NOT treat information as undifferentiated text. It MUST represent meaning through explicit semantic types, qualifications, relationships, attribution, provenance and epistemic assessment."

### 3c. Ch 5 - formal requirement table (5.17), verbatim
T21-N1 EPI-REQ-001 DPSE MUST distinguish claims from evidence.
T21-N2 EPI-REQ-002 DPSE MUST distinguish evidence sources from evidence items.
T21-N3 EPI-REQ-003 DPSE MUST link material evidence to the specific claims or propositions it supports or challenges.
T21-N4 EPI-REQ-004 DPSE MUST preserve evidence provenance and material transformations.
T21-N5 EPI-REQ-005 DPSE MUST distinguish direct observations from interpretations and inferences.
T21-N6 EPI-REQ-006 DPSE MUST preserve measurement units, conditions and material uncertainty.
T21-N7 EPI-REQ-007 DPSE MUST assess evidence relative to its target claim and intended use.
T21-N8 EPI-REQ-008 DPSE MUST support multidimensional evidence quality assessment.
T21-N9 EPI-REQ-009 DPSE MUST distinguish reliability, relevance, validity and applicability.
T21-N10 EPI-REQ-010 DPSE MUST identify known dependencies between evidence sources.
T21-N11 EPI-REQ-011 DPSE MUST NOT treat repeated dependent sources as independent corroboration.
T21-N12 EPI-REQ-012 DPSE MUST support evidence freshness and temporal validity.
T21-N13 EPI-REQ-013 DPSE MUST distinguish verification from validation.
T21-N14 EPI-REQ-014 DPSE MUST preserve the scope and assumptions of formal proofs and simulations.
T21-N15 EPI-REQ-015 DPSE MUST support multiple categories of uncertainty.
T21-N16 EPI-REQ-016 DPSE MUST distinguish aleatory uncertainty from epistemic uncertainty.
T21-N17 EPI-REQ-017 DPSE MUST support qualitative uncertainty when numerical probability is unjustified.
T21-N18 EPI-REQ-018 DPSE MUST NOT manufacture numerical precision unsupported by its evidence or model.
T21-N19 EPI-REQ-019 DPSE MUST preserve contradictory evidence and unresolved disagreement.
T21-N20 EPI-REQ-020 DPSE MUST distinguish empirical disagreement from normative disagreement.
T21-N21 EPI-REQ-021 DPSE SHOULD support falsification-oriented investigation and counterexample search.
T21-N22 EPI-REQ-022 DPSE MUST evaluate evidence sufficiency relative to the intended decision.
T21-N23 EPI-REQ-023 DPSE MUST distinguish evidence sufficiency from decision authority.
T21-N24 EPI-REQ-024 DPSE SHOULD support value-of-information analysis where an appropriate model exists.
T21-N25 EPI-REQ-025 DPSE MUST represent material epistemic limitations explicitly.
T21-N26 EPI-REQ-026 DPSE MUST support versioned epistemic assessments.
T21-N27 EPI-REQ-027 DPSE MUST identify downstream dependencies affected by invalidated assessments.
T21-N28 EPI-REQ-028 DPSE MUST preserve earlier assessments and their provenance.
T21-N29 EPI-REQ-029 DPSE MUST support conditional decisions under explicitly stated uncertainty.
T21-N30 EPI-REQ-030 DPSE MUST prevent an LLM-generated assessment from automatically becoming an authoritative verification result.

### 3d. Ch 5 - inline statements
T21-N31 (5.1.2) "DPSE MUST distinguish: What is asserted. What is observed. What is measured. What is inferred. What is supported by evidence. What has been verified. What remains uncertain. What is accepted for a particular decision. What is authorized for action." "A system may be justified in acting under uncertainty without being justified in claiming certainty."
T21-N32 (5.2.1) "DPSE MUST NOT treat belief as equivalent to knowledge. It MUST NOT treat a justification as automatically valid merely because it is recorded. It MUST preserve the distinction between a proposition and the reasons offered in its support."
T21-N33 (5.2.2) "Evidence sufficiency MUST be evaluated relative to a specified claim, context and intended decision."
T21-N34 (5.2.3) "DPSE MUST preserve the limits of its knowledge. It MUST NOT: Convert plausible explanations into established causes. Treat repeated statements as independent corroboration. Treat an authoritative source as infallible. Treat a successful test as proof of all possible behavior. Treat a model prediction as an observation. Treat missing evidence as evidence of absence. Treat a confidence value as a substitute for justification. Conceal material disagreement between sources." "The system SHOULD make the reasoning behind material epistemic assessments inspectable."
T21-N35 (5.3.2) "DPSE MUST explicitly associate evidence with the proposition it is intended to support or challenge. It MUST NOT assign a generic evidence quality score to an item and assume that score applies to every claim."
T21-N36 (5.3.3) "An evidence item MUST be distinguishable from its source."
T21-N37 (5.3.5-6) "DPSE MUST NOT assume that an evidence item validates every proposition contained in its source." "The system SHOULD represent evidence relationships explicitly." "The evidence graph MUST preserve provenance and must allow one evidence item to participate in multiple assessments without duplicating or changing its original meaning."
T21-N38 (5.4) "DPSE SHOULD assess evidence using explicit dimensions." Relevance "MUST be assessed relative to the target claim and its scope." "These concepts [accuracy, precision] MUST NOT be conflated." Completeness: "DPSE SHOULD record known coverage gaps. It MUST NOT interpret an incomplete dataset as an exhaustive description unless an explicit completeness guarantee exists." Independence: "DPSE MUST identify known common origins and dependencies between evidence sources. It SHOULD distinguish independent corroboration from repeated propagation." Timeliness: "DPSE SHOULD assess" six time attributes; "Evidence freshness MUST be evaluated according to the subject's rate of change and the intended decision." Applicability: "DPSE MUST record material applicability conditions."
T21-N39 (5.4.9) "DPSE MUST NOT blindly combine these dimensions into a single score."
T21-N40 (5.5) "DPSE MUST preserve not only the evidence itself but also how it came into existence." "Every material evidence item SHOULD have an acquisition record." "The ontology and evidence contracts MUST define the required fields for each class." "DPSE MUST preserve the derivation chain for material evidence." "A derived result MUST NOT be presented as though it were directly observed." Integrity: "DPSE SHOULD support" content hashes, signatures, append-only records, source authentication, version identification, chain of custody, access logs; "Cryptographic integrity establishes that recorded content has not been changed relative to a trusted reference. It does not establish that the original content was accurate. This distinction MUST be preserved." "Provenance MUST support relationships between evidence items." "If a material source or transformation cannot be identified, DPSE MUST mark the provenance limitation. It MAY still use the evidence provisionally if the intended decision permits it. However, it MUST NOT silently assign the evidence the same provenance status as independently traceable evidence."
T21-N41 (5.6) "DPSE MUST preserve the distinction between: 1. A property proven about a model. 2. Evidence that the model represents the intended system. 3. Evidence that the implementation corresponds to the model. 4. Evidence that the deployed system behaves as expected." "Not every problem requires every stage. DPSE MUST determine the applicable assurance requirements based on the problem's risk, context and intended decision."
T21-N42 (5.7) "DPSE MUST identify the nature of material uncertainty before selecting an uncertainty-reduction method." "DPSE SHOULD retain measurement uncertainty alongside the measured value where it is material." "DPSE SHOULD permit multiple uncertainty classifications for the same problem or proposition."
T21-N43 (5.8) A probability assessment SHOULD identify event, reference class, time horizon, conditioning information, model or method, assumptions, estimate uncertainty. "DPSE MUST distinguish: Statistical confidence intervals. Bayesian credible intervals. Subjective confidence. Model confidence. Evidence sufficiency. Operational readiness." "DPSE SHOULD support qualitative uncertainty descriptions ... These descriptions MUST have documented interpretation criteria ... They MUST NOT be presented as universally calibrated numerical equivalents." "DPSE MUST NOT produce numerical precision that is unsupported by the evidence or model." Where no model exists "the system SHOULD state the uncertainty qualitatively and explain what would be required to quantify it."
T21-N44 (5.9) "DPSE MUST investigate compatibility before declaring the evidence contradictory." "DPSE SHOULD classify conflicts" into six classes. "The system MUST preserve the original evidence and claims regardless of resolution." Reconciliation (9 steps, SHOULD). "A conflict MUST NOT be resolved merely by selecting the most recent statement or the most confident source." "The system MUST distinguish empirical disagreement from normative disagreement."
T21-N45 (5.10) "DPSE MUST not merely collect evidence that supports a preferred hypothesis. It MUST actively seek information that could demonstrate that the hypothesis is wrong." "DPSE SHOULD actively search for counterexamples when evaluating universal or categorical claims." "The system SHOULD support refinement of a proposition while retaining its earlier form and the evidence that motivated the refinement." "DPSE SHOULD support a structured adversarial review"; challenges "SHOULD be tied to identifiable claims, assumptions, mechanisms or evidence gaps." "DPSE SHOULD maintain a distinction between" evidence sought to test, discovered incidentally, selected because it supports, selected because it challenges. "The system MUST NOT interpret the absence of contradictory evidence as strong confirmation unless the investigation was sufficiently capable of detecting relevant contradictions."
T21-N46 (5.11) "DPSE MUST evaluate evidence sufficiency relative to the consequence of the decision." Threshold SHOULD consider nine factors. "DPSE SHOULD support evidence gates before consequential actions." "The decision gate MUST account for urgency and the consequences of waiting. It MUST NOT block every action merely because uncertainty exists." "DPSE SHOULD represent such decisions as conditional decisions rather than unconditional approvals. The conditions MUST be traceable and verifiable." "The system MUST maintain separate checks for: Epistemic justification. Policy compliance. Decision authority. Execution authorization. This distinction is mandatory for any future agentic execution architecture."
T21-N47 (5.12) "Where these [defined decision model, outcome values, uncertainty model] are unavailable, DPSE MUST NOT present a heuristic estimate as a formal VOI calculation." "DPSE SHOULD construct an investigation plan" with 10 elements. "Investigation SHOULD stop when" six conditions. "DPSE MUST record why investigation stopped when material uncertainty remains."
T21-N48 (5.13) "DPSE MUST NOT claim exhaustive knowledge of an open-world problem merely because its current representation is complete according to a schema." "DPSE SHOULD support" eleven exposure methods. "Material limitations SHOULD be recorded explicitly." "DPSE MUST be capable of saying: The evidence is insufficient. The available sources disagree. The causal mechanism is not established. The result depends on an unverified assumption. The model may omit relevant variables. The conclusion applies only under specified conditions. The system cannot currently determine the answer." These are "valid outputs of a problem-solving system, not failures to produce an answer."
T21-N49 (5.14) "Epistemic assessments MUST be revisable." "DPSE MUST NOT treat an epistemic assessment as a permanent attribute of a claim." "Every material assessment SHOULD preserve" 13 fields. "DPSE MUST support reassessment when:" ten triggers. "When an assessment changes, downstream objects that depend on it MUST be identifiable." "Invalidation MUST NOT automatically mean that every downstream object is false. It means that the justification chain requires reassessment." "DPSE MUST preserve previous assessments and decisions for auditability."
T21-N50 (5.15) PUFE "MUST preserve uncertainty rather than prematurely producing a definitive problem diagnosis." Problem Intelligence "MUST distinguish causal evidence from mere association." Solution Discovery: "Candidate generation MAY proceed under uncertainty, but its assumptions and applicability MUST remain visible." Validation and Decision "MUST NOT report an alternative as validated beyond the scope of its actual validation evidence." Methodology Intelligence Layer "MUST consider epistemic requirements when selecting methods."
T21-N51 (5.16.1) "An LLM MUST NOT, by itself: Declare a material claim verified. Establish the authenticity of evidence. Invent missing provenance. Certify the validity of an external measurement. Override a failed deterministic validation. Remove a material uncertainty without justification. Authorize an action requiring independent authority." (LLM MAY: identify potentially relevant evidence, suggest competing explanations, propose discriminating experiments, identify possible source limitations, explain why a claim may be unsupported, generate candidate interpretations, suggest counterexamples.)
T21-N52 (5.16.2) "acceptance into authoritative problem representations MUST follow defined validation and governance contracts." The five assessment statuses "MUST NOT be represented as interchangeable."
T21-N53 (5.18.1) "An implementation claiming epistemic conformance MUST demonstrate: 1. Traceable evidence-to-claim relationships. 2. Explicit evidence limitations. 3. Distinct uncertainty classifications. 4. Preservation of contradictory evidence. 5. Decision-relative evidence sufficiency. 6. Reassessment after material changes. 7. Separation of epistemic assessment and authorization." "A system that merely attaches citations to generated answers does not satisfy this specification."

### 3e. Ch 6 - formal requirement table (6.14), verbatim
T22-N1 ASM-REQ-001 DPSE MUST distinguish assumptions, hypotheses and unknowns from established propositions.
T22-N2 ASM-REQ-002 DPSE MUST support explicit and inferred assumption identification.
T22-N3 ASM-REQ-003 DPSE MUST distinguish source-stated assumptions from system-generated candidate assumptions.
T22-N4 ASM-REQ-004 DPSE MUST preserve the original source and derivation of material assumptions.
T22-N5 ASM-REQ-005 DPSE MUST define the purpose and scope for which a material assumption is used.
T22-N6 ASM-REQ-006 DPSE MUST distinguish epistemic status from acceptance-for-use status.
T22-N7 ASM-REQ-007 DPSE MUST NOT promote an assumption to established knowledge merely because it is repeatedly referenced.
T22-N8 ASM-REQ-008 DPSE MUST support versioned assumption objects.
T22-N9 ASM-REQ-009 DPSE MUST support dependencies between assumptions, hypotheses, models, candidates and decisions.
T22-N10 ASM-REQ-010 DPSE MUST identify downstream objects affected by material assumption invalidation.
T22-N11 ASM-REQ-011 DPSE MUST preserve previous assessments and assumption history.
T22-N12 ASM-REQ-012 DPSE MUST support explicit hypothesis construction and evaluation.
T22-N13 ASM-REQ-013 DPSE SHOULD support competing and non-exclusive hypotheses.
T22-N14 ASM-REQ-014 DPSE MUST preserve evidence supporting and challenging hypotheses.
T22-N15 ASM-REQ-015 DPSE SHOULD support falsification conditions and discriminating tests.
T22-N16 ASM-REQ-016 DPSE MUST distinguish hypotheses from explanations and established causal conclusions.
T22-N17 ASM-REQ-017 DPSE MUST represent material unknowns explicitly.
T22-N18 ASM-REQ-018 DPSE MUST NOT silently substitute assumed values for unknown values.
T22-N19 ASM-REQ-019 DPSE MUST distinguish known unknowns from suspected structural gaps where applicable.
T22-N20 ASM-REQ-020 DPSE SHOULD support unknown classification by type, consequence and investigation method.
T22-N21 ASM-REQ-021 DPSE SHOULD prioritize assumptions according to consequence, uncertainty and dependency significance.
T22-N22 ASM-REQ-022 DPSE SHOULD support sensitivity analysis and scenario-based assumption testing.
T22-N23 ASM-REQ-023 DPSE MUST support assumption expiry and reassessment triggers.
T22-N24 ASM-REQ-024 DPSE SHOULD support ownership and review responsibility for material assumptions.
T22-N25 ASM-REQ-025 DPSE MUST distinguish assumption acceptance from authorization of dependent actions.
T22-N26 ASM-REQ-026 DPSE MUST support investigation outcomes that leave an uncertainty unresolved.
T22-N27 ASM-REQ-027 DPSE MUST preserve the distinction between estimated, hypothetical and measured values.
T22-N28 ASM-REQ-028 DPSE MUST support dependency-aware reassessment without indiscriminate invalidation of downstream objects.
T22-N29 ASM-REQ-029 DPSE SHOULD expose methodology-derived assumptions to downstream reasoning.
T22-N30 ASM-REQ-030 DPSE MUST prevent unsupported LLM-generated assumptions from silently entering authoritative problem representations.

### 3f. Ch 6 - inline statements
T22-N31 (6.1) "DPSE MUST identify these distinctions and preserve them throughout the reasoning process." (6.1.2) "DPSE MUST make material assumptions explicit before relying on them as premises for consequential reasoning." "It MUST distinguish the epistemic status of an assumption from its operational role." "Acceptance of an assumption does not make it true."
T22-N32 (6.2) "DPSE MUST represent them [assumption, hypothesis, unknown] as distinct semantic objects." "An assumption MUST have a defined scope of use." (Good: "Assume monthly request volume within 10% of baseline for the initial capacity model." Bad: "Request volume will remain constant.") "The decision MUST preserve those assumptions and their acceptance conditions." Table note: "A requirement may itself contain assumptions. A hypothesis may be temporarily adopted as an assumption. An unknown may be resolved by testing a hypothesis. These relationships do not erase the distinctions between the objects."
T22-N33 (6.3) Lifecycle states "MUST NOT be interpreted as a simple linear progression." "DPSE MUST record acceptance as a decision about how to proceed, not as a change in the assumption's truth status." Acceptance creates two records: (1) the assumption and its epistemic status; (2) the decision authorizing its limited use.
T22-N34 (6.4) "DPSE MUST support assumption discovery across all of these sources." Implicit assumptions: "DPSE SHOULD surface for examination." "PUFE SHOULD detect the embedded solution direction and help distinguish the underlying problem from the proposed intervention." "DPSE MUST NOT automatically treat a numeric requirement as an empirically justified fact. It MUST preserve the distinction between the requirement's normative status and the evidence supporting its rationale." "The Methodology Intelligence Layer MUST make material methodological assumptions available to downstream reasoning." "DPSE SHOULD support multiple complementary discovery methods." "DPSE MUST distinguish: Explicitly stated assumptions. Logically required assumptions. Strongly implied assumptions. Possible assumptions suggested for investigation. A generated assumption MUST NOT be attributed to a stakeholder unless the stakeholder actually expressed or accepted it."
T22-N35 (6.5) "Every material assumption SHOULD be represented as a first-class, versioned semantic object." Required fields: 16 (see section 4). "Assumptions SHOULD be classified along independent dimensions rather than forced into one exclusive taxonomy."
T22-N36 (6.6) "DPSE MUST model these dependencies explicitly." "These relationships MUST have defined semantics and directionality." "If A becomes invalid, DPSE MUST identify the downstream dependency path. However, it MUST NOT automatically invalidate every downstream object." "An assumption MUST NOT silently become an established proposition merely because it is referenced repeatedly." "If a model, report or agent repeats an assumption, its epistemic status MUST remain traceable to the original assumption."
T22-N37 (6.7) "DPSE SHOULD support the construction of hypotheses that are sufficiently precise to distinguish between possible explanations." Hypothesis SHOULD identify 10 elements. "DPSE MUST preserve the distinction between: the phenomenon requiring explanation; the proposed explanatory mechanism; the evidence supporting the explanation; the assumptions required for the explanation to hold." "DPSE SHOULD preserve multiple plausible hypotheses rather than selecting one prematurely." "A hypothesis MUST NOT be marked established solely because it is the only hypothesis currently represented."
T22-N38 (6.8) "DPSE SHOULD represent unknowns explicitly and classify them according to their nature." "DPSE MAY use a provisional estimate or scenario assumption. It MUST label that value as estimated, assumed or hypothetical. It MUST NOT silently substitute a plausible value and present the result as based on known data."
T22-N39 (6.9) "DPSE SHOULD assess assumptions according to their potential consequences." "The exact criteria MUST be defined for the relevant domain and decision context." "DPSE SHOULD evaluate dependency centrality as one input to prioritization." "The system SHOULD record whether failure is: Immediately observable. Detectable through monitoring. Detectable only through periodic review. Detectable only after an adverse outcome. Difficult or impossible to detect." "DPSE MUST NOT present this heuristic as a scientifically validated universal criticality model." "Where probability distributions and outcome values are available, decision-theoretic methods SHOULD replace simple heuristic ranking."
T22-N40 (6.10) "DPSE SHOULD support several levels of assessment." "A scenario should not be presented as a prediction unless a predictive model supports that interpretation." "DPSE SHOULD distinguish" four solution kinds under assumption variation.
T22-N41 (6.11) "DPSE MUST support lifecycle governance." "A material assumption SHOULD have an identifiable responsible party." "Ownership does not imply that the owner can unilaterally establish the truth of the assumption." "Assumptions SHOULD have review conditions or expiry rules when their validity can change over time." "An expired assumption is not necessarily false." "The authority to accept an assumption for use MUST be determined by the consequence of the dependent action." "DPSE MUST keep assumption acceptance separate from ordinary semantic classification and epistemic assessment." "Material assumptions SHOULD support event-driven review."
T22-N42 (6.12) "DPSE SHOULD provide a shared logical capability called the Assumption and Unknowns Registry (AUR)." "The registry MUST support" 12 responsibilities. "The Problem Dossier defined in Chapter 3 SHOULD reference the registry rather than duplicate its contents."
T22-N43 (6.13.1) "DPSE MUST prevent this transformation [assumption laundering]. The original proposition, its source, its epistemic status and its downstream dependencies must remain traceable."
T22-N44 (6.15.1) Chapter conformance: "MUST demonstrate: Explicit assumption representation. Separation of assumption, hypothesis and unknown. Traceable dependencies. Preservation of epistemic status. Competing hypothesis management. Unknowns registration. Reassessment after invalidation. Protection against assumption laundering." "A system that merely lists assumptions in a generated report does not satisfy these requirements."

---

## 4. Models (reproduced completely)

### 4.1 The five independent dimensions (4.1.2)
| Dimension | Question |
|---|---|
| Semantic type | What kind of thing is this? |
| Epistemic status | What is known or believed about it? |
| Provenance | Where did it come from? |
| Temporal validity | When does it apply? |
| Authority | Who or what has the right to assert, establish or approve it? |

Rule: never collapsed into one classification or confidence score. Worked example: a legal requirement has type Requirement; is epistemically established via an authoritative source; is attributed to a regulation; is effective from a date; applies to an organization or jurisdiction. "Its semantic type does not change because its evidence becomes disputed. Its source does not change because its validity period expires."

### 4.2 Conceptual layer stack (4.2.1, 7 layers)
| # | Layer | Content |
|---|---|---|
| A | Original information | Documents, conversations, measurements, events |
| B | Semantic expressions | Utterances and source passages |
| C | Semantic objects | Claims, observations, requirements, goals, etc. |
| D | Qualification and attribution | Time, scope, modality, source, actor |
| E | Relationships | Supports, contradicts, causes, constrains, depends on |
| F | Problem representations | Objectives, constraints, assumptions, formulations |
| G | Reasoning-specific models | Causal, logical, optimization, decision models |

Edges: A->B->C; C->D; C->E; D->F; E->F; F->G.

### 4.3 Entity catalogue (every semantic object type in Ch 4, 5, 6)

**(M)** = text says MUST for that attribute. Attributes are exactly those the text names.

| # | Type | § | Attributes the text names | Distinguish-from rules |
|---|---|---|---|---|
| 1 | Entity | 4.3.1 | identifier (M, stable within identity scope), entity type, names and aliases, descriptions, identity scope, source references, temporal validity, relationships to other entities | Identity never from name match; ambiguity preserved |
| 2 | Utterance | 4.3.2 | wording, negation, qualifiers, ambiguity, context; original or exact source ref retained (M) | Not replaced by normalized interpretation |
| 3 | Proposition | 4.3.3 | content evaluable true/false/partial/indeterminate under an interpretation and context | Not evidence; the content being assessed |
| 4 | Claim | 4.3.4 | content; attributor; source; scope; temporal context; epistemic status. Attribution (M) | "operations team reports X" != "X is true" |
| 5 | Assertion | 4.3.5 | who asserted, when, under what authority | Act, distinct from proposition asserted. Prop "service unavailable"; Assertion "monitoring system reports service unavailable" |
| 6 | Observation | 4.3.6 | recorded perception/detection of condition, event, state | Not interpretation ("CPU 95%" vs "CPU caused outage") |
| 7 | Measurement | 4.3.7 | subject/property, value, unit, method, instrument/source, time, calibration/reliability, precision and uncertainty, sampling conditions | Observation with a procedure; never context-free |
| 8 | Fact | 4.3.8 | proposition (M), applicable scope (M), supporting evidence or authoritative basis (M), validity context (M), revisable status (M) | vs claim presented as factual, measurement, inference, assumption |
| 9 | Inference | 4.3.9 | premises (M), derivation method (M); probabilistic/heuristic/assumption-dependent character preserved | n/a |
| 10 | Hypothesis | 4.3.10; 6.7.1 | ch4: phenomenon explained, supporting observations, competing explanations, expected observations if true, falsification conditions, proposed tests. ch6 (10): subject/phenomenon, proposed relationship or mechanism, conditions, scope, expected observations, competing explanations, evidence required, falsification conditions, evaluation method, known limitations | Not silently promoted to fact |
| 11 | Assumption | 4.3.11; 6.5 | ch4: reason for adoption, responsible party, evidence available, consequences if false, validation method, expiry/review condition; explicit, scoped, traceable (M). ch6: see 4.7 | n/a |
| 12 | Unknown | 4.3.12; 6.8.3 | ch4: explicit where material (M). ch6: 14 fields, see 4.8 | Absence != negation |
| 13 | Goal | 4.4.1 | desired state; no measure required | vs objective |
| 14 | Objective | 4.4.2 | desired outcome, subject, scope, measurement basis, target, time horizon, relevant conditions; may be hierarchical | Lower objectives not automatically valid or sufficient |
| 15 | Preference | 4.4.3 | preferred alternative/property, relative strength, context, originating stakeholder, override conditions | Not mandatory; not to be promoted to hard constraint without justification/authorization |
| 16 | Aspiration | 4.4.4 | direction, not yet measurable; decomposable into goals/objectives | No forced numeric target |
| 17 | Non-goal | 4.4.5 | explicitly out-of-intent outcome | Prevents scope expansion |
| 18 | Success Criterion | 4.4.6 | evaluation conditions (M); distinguishes functional correctness, operational performance, safety, compliance, economic value, stakeholder acceptance | Not activity completion |
| 19 | Requirement | 4.5.1 | source, rationale, applicability, verification method (SHOULD). Origins: law/regulation, contracts, stakeholders, operational necessity, safety obligations, technical architecture, derived system behaviour | Normative, not factual |
| 20 | Constraint | 4.5.2 | kind: hard / soft / conditional / derived; hard-vs-soft explicit (M) | Preference != hard constraint |
| 21 | Invariant | 4.5.3 | property true across a defined set of states or transitions (ledger balanced, no double-post, no unauthorized agent operation, referential integrity) | vs ordinary requirement: holds throughout lifecycle/state space |
| 22 | Dependency | 4.5.4 | seven kinds: logical, technical, temporal, resource-based, organizational, procedural, evidentiary | Prerequisite != cause (M) |
| 23 | Feasibility | 4.5.5 | derived predicate over hard constraints C_H | Soft constraints/preferences only rank the feasible set |
| 24 | Proposed Solution | 4.6.1 | candidate approach | Not proof it is necessary |
| 25 | Intervention | 4.6.2 | target system, intended mechanism, expected effects, preconditions, side effects, reversibility, evaluation method | n/a |
| 26 | Existing Implementation | 4.6.3 | mechanism/technology/process already present | Not evidence of effectiveness or blame |
| 27 | Technology Preference | 4.6.4 | preferred technology/direction | Distinct from requirement, existing implementation, evidence of best, external constraint |
| 28 | Decision | 4.6.5; 6.2.5 | subject, selected alternative, alternatives considered, decision-maker/authority, rationale, evidence considered, applicable constraints, decision time, review/reversal conditions | Not proposal or preference; may become a constraint within scope/validity; not an epistemic truth claim (6.2.6) |
| 29 | Stakeholder | 4.10.1 | individuals, teams, organizations, customers, regulators, operators, infrastructure owners, external providers | n/a |
| 30 | Perspective | 4.10.2 | differs in objectives, values, assumptions, evidence access, time horizons, risk tolerance, definitions of success, scope boundaries | Not mere rewording |
| 31 | Authority | 4.10.3 | right/competence to assert, establish requirement, approve decision, authorize action | Independent of epistemic confidence |
| 32 | Evidence Item | 4.9.3; 5.3 | acquisition record, see 4.10 | Not Source; not truth by attachment |
| 33 | Source | 4.9.3; 5.3.3 | origin of information; may produce many evidence items | Not the measurement |
| 34 | Epistemic Assessment | 4.9.1; 5.14.2 | 13-field record, see 4.10 | Multiple allowed, each tied to evaluator, evidence, time, method |
| 35 | Evidence Conflict | 5.9.1 | incompatible assessments by 2+ evidence items; 6 classes | Investigate compatibility before declaring |
| 36 | Claim Contradiction | 5.9.2 | incompatible propositions under overlapping scope | n/a |
| 37 | Counterexample | 5.10.2 | instance breaking a universal under its stated conditions | n/a |
| 38 | Epistemic Limitation | 5.13.3 | 9 fields, see 4.10 | n/a |
| 39 | Investigation Plan | 5.12.4 | 10 elements, see 4.10 | n/a |
| 40 | Explanation | 6.7.3 | phenomenon + mechanism + evidence + required assumptions, separately preserved | Not a hypothesis |
| 41 | Assumption Dependency | 6.6.1 | validity of an object depends on an assumption; logical, mathematical, operational, contextual or methodological | Not necessarily causal |
| 42 | Unclassified / Ambiguous / Composite / Domain-specific / Proposed-extension | 4.12.2 | fallback type states when classification fails | Never forced into nearest type |

Referenced as dependency endpoints (6.6) but never defined as objects: Model, Candidate / Solution candidate, Problem Dossier, Methodology.

### 4.4 Common object structure (4.11.1, 11 components)
| Component | Purpose |
|---|---|
| Identity | Stable object identifier |
| Semantic type | Classification of the object |
| Content | Meaning or proposition represented |
| Attribution | Actor or source responsible for the expression |
| Provenance | Origin and transformation history |
| Epistemic assessment | Knowledge and evidence status |
| Temporal qualification | Relevant times and validity intervals |
| Scope | Conditions and boundaries of applicability |
| Modality | Necessity, obligation, possibility or preference |
| Relationships | Connections to other semantic objects |
| Version | Revision identity and lifecycle state |

"Not every semantic object requires every component. The ontology MUST define applicability rules for each type." (No applicability matrix is supplied.) "Conceptual model, not a mandated database schema."

Example requirement object (4.11.2), verbatim shape:
```json
{
  "semantic_type": "requirement",
  "subject": "payment_service",
  "required_property": "transaction_throughput",
  "operator": "greater_than_or_equal",
  "value": 500,
  "unit": "transactions_per_second",
  "condition": {"type": "operating_condition", "value": "peak_period"},
  "modality": "mandatory",
  "scope": "payment_processing",
  "verification": {"method": "load_test", "acceptance_condition": "throughput >= 500"},
  "provenance": {"source": "performance_requirements_document", "status": "unassessed"}
}
```
Stated as "illustrative; final serialization format and vocabulary remain implementation decisions."

Multiple-interpretation decomposition (4.11.3) of "The database is too slow, so we need to replace it": Claim (db too slow); Implied evaluation (performance inadequate); Proposed intervention (replace); Implied causal hypothesis (replacement improves performance); Missing criterion (what threshold?); Missing evidence (which measurements?); Missing alternatives (resolve without replacement?); Potential objective (acceptable db performance).

Solution-direction audit (4.6.6) of "We need to migrate to Kubernetes because deployments are slow": Observed condition (deployments slow); Claim (current process insufficient); Proposed solution (migrate); Implied causal hypothesis (K8s improves deployment performance); Missing evidence (is delay caused by orchestration limits?); Underlying objective (reduce deployment time or improve delivery reliability).

### 4.5 Relationship catalogue

**4.7.1 Core relationships (19):**
| Relationship | Meaning |
|---|---|
| `supports` | Provides support for a claim or proposition |
| `undermines` | Weakens support for a claim |
| `contradicts` | Expresses an incompatible proposition |
| `derived_from` | Identifies the premises or sources of a derived object |
| `depends_on` | Identifies a prerequisite or dependency |
| `causes` | Represents a causal relationship |
| `correlates_with` | Represents an observed association |
| `constrains` | Limits admissible states or solutions |
| `satisfies` | Fulfillment of a requirement or criterion |
| `violates` | Failure to satisfy a requirement or constraint |
| `conflicts_with` | Incompatible objectives, constraints or preferences |
| `refines` | Adds precision without necessarily changing the original meaning |
| `reframes` | Changes the interpretation or formulation |
| `supersedes` | Replaces an earlier object within an applicable scope |
| `qualifies` | Restricts the interpretation or applicability of another object |
| `implements` | Connects a design or intervention to a requirement or mechanism |
| `measures` | Connects a measurement to a property or phenomenon |
| `observed_in` | Connects an observation to its context or source |
| `attributed_to` | Identifies the actor or source responsible for a claim |

Semantics rules: supports != proves; correlates_with != causes; depends_on != causes; implements != satisfies; satisfies needs a defined requirement/criterion; supersedes preserves identity and history. Qualified relationship (4.7.3) needs: subject, predicate, object, condition, scope, time range, evidence. "A bare edge between two objects would lose important meaning." Example: CPU utilization correlates_with request latency, condition peak traffic.

**6.6.3 Assumption/reasoning relationship types (10; "MUST have defined semantics and directionality", directions not given):**
| Relationship | Meaning |
|---|---|
| Depends on | An object requires another object to hold or remain applicable |
| Assumes | A reasoning operation explicitly relies on a premise |
| Derived from | An object was produced using another object |
| Supports | An assumption or evidence item provides justification |
| Constrains | A condition limits the possible interpretation or action |
| Conditions | An object applies only when another condition holds |
| Contradicts | Two propositions cannot both hold under the specified scope |
| Supersedes | A newer object replaces an earlier object |
| Invalidates | A change makes a dependent assessment unreliable |
| Mitigates | An action reduces the consequence of an assumption failing |

Overlap with 4.7.1: depends_on, derived_from, supports, constrains, contradicts, supersedes. New in 6.6.3: Assumes, Conditions, Invalidates, Mitigates. Naming style differs (snake_case vs words); not reconciled.

**5.5.4 Evidence-provenance relationships (8):** Derived from; Copied from; Aggregated from; Independently reproduced by; Generated by the same instrument; Based on the same dataset; Reviewed by; Modified by.

**5.3.5 What an evidence item may do to a claim (7):** support; undermine; contradict; narrow the scope; establish a condition under which the claim holds; leave unresolved; be irrelevant.

Relationships used in prose but in no list: `explains`, `tests`, `refutes`, `blocks`, `duplicates`, `part of`/`member of`.

### 4.6 Every epistemic status and lifecycle vocabulary

**(a) Epistemic status vocabulary, 13 values (4.9.1, "provisional; formalized in Chapter 5"):**
| Status | Meaning |
|---|---|
| Unassessed | No epistemic evaluation has been performed |
| Asserted | Presented by a source |
| Supported | Has relevant supporting evidence |
| Corroborated | Supported by multiple sufficiently independent sources |
| Verified | Satisfied a specified verification procedure |
| Inferred | Derived from other information |
| Hypothesized | Proposed but not established |
| Assumed | Temporarily accepted for reasoning |
| Disputed | Material disagreement exists |
| Contradicted | Relevant evidence or propositions conflict with it |
| Unknown | Cannot currently be established |
| Refuted | Rejected under a specified evaluation procedure |
| Superseded | Replaced by a later valid representation |

"Not necessarily a single linear progression"; a claim can be simultaneously supported and disputed; the ontology SHOULD permit multiple assessments each tied to evaluator, evidence, time and method. Example claim statuses: verified, unverified, disputed, contradicted, insufficient evidence. Example requirement statuses: confirmed as authoritative obligation; reported by a stakeholder but not confirmed; disputed by another stakeholder; superseded by a newer requirement; inapplicable to current scope. (Chapter 5 never formalizes this 13-value list; it substitutes the lifecycles below.)

**(b) Evidence sufficiency states, 7 (5.11.3):**
| State | Meaning |
|---|---|
| Insufficient | Available evidence cannot support the intended conclusion or decision |
| Preliminary | Supports further investigation or low-consequence provisional action |
| Conditional | Adequate only under explicitly stated assumptions or conditions |
| Sufficient for purpose | Meets defined decision-specific requirements |
| Strongly established | Multiple appropriate lines of evidence provide robust support |
| Inconclusive | Does not permit a justified determination |
| Superseded | A newer assessment or changed context invalidates the earlier one |

"Not universal truth rankings."

**(c) Epistemic assessment lifecycle, 8 (5.14.1):** 1 Unassessed (no formal evaluation); 2 Under assessment (evidence and applicability being examined); 3 Provisionally assessed (initial assessment, unresolved limitations); 4 Assessed (defined procedure completed); 5 Accepted for purpose (sufficient for a specified decision or use); 6 Reassessment required (material evidence or context changed); 7 Superseded (later assessment replaces earlier); 8 Withdrawn (explicitly withdrawn). "Describe the assessment process, not a universal progression toward truth." No transition diagram.

**(d) Assessment provenance statuses, 5 (5.16.2, MUST NOT be interchangeable):** Proposed assessment; Machine-checked assessment; Expert-reviewed assessment; Authorized assessment; Accepted-for-purpose assessment.

**(e) Qualitative uncertainty descriptors, 7 (5.8.5):** Well established; Strongly supported; Provisionally supported; Weakly supported; Unresolved; Materially disputed; Unknown. Require documented criteria; not numerically calibrated.

**(f) Contradiction classes, 6 (5.9.3):** apparent conflict from differing scopes/contexts; conflict from differing definitions; conflict from measurement or methodological differences; conflict from source reliability differences; genuine incompatible evidence; unresolved conflict.

**(g) Assumption states, 12 (6.3.1) and diagram (6.3.2):**
| State | Meaning |
|---|---|
| Detected | A potential assumption has been identified |
| Unclassified | Its semantic or operational role has not yet been determined |
| Registered | Recorded as an explicit object |
| Under assessment | Evidence, scope and consequences being evaluated |
| Accepted for use | Authorized for a specified purpose despite unresolved status |
| Under verification | An investigation is testing its validity |
| Supported | Available evidence provides meaningful support |
| Challenged | Evidence or reasoning calls its validity into question |
| Invalidated | It no longer holds under its stated conditions |
| Superseded | A revised assumption or proposition replaces it |
| Expired | Its defined validity period has ended |
| Withdrawn | Explicitly removed from active use |

```mermaid
stateDiagram-v2
    [*] --> Detected
    Detected --> Registered
    Registered --> UnderAssessment
    UnderAssessment --> AcceptedForUse
    UnderAssessment --> UnderVerification
    UnderVerification --> Supported
    UnderVerification --> Challenged
    Supported --> Challenged
    Challenged --> Invalidated
    Supported --> Expired
    AcceptedForUse --> UnderVerification
    AcceptedForUse --> Invalidated
    Registered --> Withdrawn
    Invalidated --> Superseded
    Expired --> Superseded
    Superseded --> [*]
    Withdrawn --> [*]
```
Gaps in the diagram [inference]: `Unclassified` has no transition; `Challenged` can only go to `Invalidated` (cannot return to Supported); AcceptedForUse cannot Expire; only `Registered` can be Withdrawn.

**(h) Hypothesis lifecycle, 10 states (6.7.6):**
```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Structured
    Structured --> UnderInvestigation
    UnderInvestigation --> ProvisionallySupported
    UnderInvestigation --> Challenged
    UnderInvestigation --> Inconclusive
    ProvisionallySupported --> SupportedWithinScope
    ProvisionallySupported --> Challenged
    Challenged --> Rejected
    Challenged --> Refined
    Inconclusive --> UnderInvestigation
    Refined --> UnderInvestigation
    SupportedWithinScope --> ReassessmentRequired
    ReassessmentRequired --> UnderInvestigation
    Rejected --> [*]
```
(Only terminal state is Rejected; no Withdrawn/Superseded.) "A supported hypothesis remains bounded by its evidence and scope."

**(i) Assumption classification (6.5.3), four orthogonal dimensions:**
| Dimension | Values |
|---|---|
| Origin | Explicit; Inferred; Methodology-derived; Model-derived; Inherited; Externally imposed |
| Role | Descriptive; Causal; Predictive; Operational; Environmental; Resource-related; Stakeholder-related; Normative; Technical; Economic |
| Treatment | Accepted for use; Under investigation; Rejected; Deferred; Conditionally accepted |
| Consequence | Low impact; Material; Critical; Potentially catastrophic |

**(j) Criticality classes (6.9.2):**
| Class | Meaning | Treatment |
|---|---|---|
| Informational | Limited impact on the reasoning result | Record; investigation optional |
| Material | Could change a model or candidate | Assess and monitor |
| Critical | Could invalidate a major conclusion or decision | Explicit review and validation plan |
| Safety-critical | Failure could cause severe harm | Mandatory assurance and authorized controls |
(Labels differ from the Consequence list in (i).)

**(k) Failure detectability levels, 5 (6.9.4):** immediately observable; detectable through monitoring; detectable only through periodic review; detectable only after an adverse outcome; difficult or impossible to detect.

**(l) Hypothesis classes, 8 (6.7.2):** Descriptive; Causal; Predictive; Mechanistic; Comparative; Structural; Intervention; Behavioral. Hypothesis set relations (6.7.4): mutually exclusive; concurrent contributing; hierarchical; conditional; composite. Worked competing set: H1 connection saturation; H2 network latency; H3 application-level contention; H4 downstream external service; H5 several interact.

**(m) Unknown categories, 12 (6.8.1):** Missing value; Unknown entity; Unknown relationship; Unknown mechanism; Unknown condition; Unknown requirement; Unknown constraint; Unknown stakeholder; Unknown consequence; Unknown model structure; Unknown future state; Unknown evidence. Known / Suspected / Unknown-unknown (6.8.2). Resolution modes, 8 (6.8.4): direct measurement; documentary retrieval; experiment; expert clarification; formal derivation; model analysis; stakeholder decision; explicit acceptance that the information cannot be obtained.

**(n) Ontology change classes, 5 (4.12.3):** Additive (new concepts, existing semantics unchanged); Refinement (clarifies); Deprecation (discourages future use, preserves compatibility); Semantic change (changes meaning); Breaking change (invalidates prior structural or semantic assumptions).

**(o) Constraint kinds (4.5.2):** Hard (violation makes candidate inadmissible); Soft (violation permitted with penalty); Conditional (applies under specified circumstances); Derived (follows from another requirement, policy or physical limit).

**(p) Time kinds (4.8.5):** event time; observation time; claim-made time; source publication time; requirement effective time; assumption-valid time; decision time. DPSE SHOULD distinguish event, observation, assertion, recording time and validity interval. 5.4.7 adds retrieval time and expected rate of change.

### 4.7 The assumption object (6.5.1 JSON, verbatim fields)
```json
{
  "assumption_id": "ASM-001",
  "proposition": "Production traffic will remain within the projected operating range.",
  "classification": {"origin": "inferred", "role": "planning", "domain": "capacity"},
  "scope": {"system": "production-service", "environment": "production",
            "valid_from": null, "valid_until": null,
            "conditions": ["Current customer population", "Current traffic distribution"]},
  "epistemic_status": "unverified",
  "usage_status": "accepted_for_use",
  "owner": null,
  "evidence": [],
  "dependencies": [],
  "validation": {"method": "compare_actual_traffic_with_projection",
                 "success_condition": "traffic remains within defined tolerance",
                 "review_trigger": "material traffic growth"},
  "consequences_if_false": ["Capacity model may be invalid", "Infrastructure sizing may be inadequate"],
  "provenance": [],
  "version": 1
}
```
"Illustrative conceptual representation, not a finalized serialization contract."

Required semantic fields (6.5.2, 16): stable identity; proposition; original source or derivation; classification and origin; purpose and role; scope and applicability; epistemic status; usage or acceptance status; supporting and challenging evidence; dependencies; owner or responsible party; validation method; failure consequences; review triggers; validity period; version and supersession history.

Key design move: **two status axes on one assumption**, `epistemic_status` (what is known) versus `usage_status` (is it authorized for use). Acceptance creates a separate Decision record (6.3.3). Acceptance reasons (5): insufficient time; investigation costs more than benefit; decision reversible; needed for an exploratory model; organization chose to proceed under uncertainty.

### 4.8 Unknown object (6.8.3, 14 fields)
Stable identity; description or question; category; related claims and models; why the information matters; current epistemic status; potential investigation methods; evidence required; investigation cost; consequence if unresolved; **blocking status**; dependencies; owner where applicable; resolution history.

### 4.9 Hypothesis assessment (6.7.5, 9 items)
Evidence supporting; evidence challenging; evidence not yet available; alternative explanations; predictions derived; tests performed; test outcomes; remaining uncertainty; assessment scope. "A hypothesis MUST NOT be marked established solely because it is the only hypothesis currently represented."

### 4.10 Evidence model, assessment and investigation structures

**Evidence classes, 12 (5.3.4):** Direct observation; Instrument measurement; Experimental; Operational; Documentary; Test; Mathematical; Formal proof; Simulation; Expert; Statistical; Historical. Not mutually exclusive. Origins listed in 5.3.1 (13): direct observation, instrument measurement, experiment, controlled test, operational telemetry, documentary record, mathematical derivation, formal proof, simulation, expert assessment, historical data, survey or interview, external research.

**Evidence quality dimensions (5.4):** Relevance; Reliability; Validity (sub-kinds: measurement, construct, internal, external, model validity, implementation correspondence); Accuracy/precision; Completeness; Independence; Timeliness; Applicability. Vector Q(E,C) = {R, Rel, V, A, I, T, P}: R reliability, Rel relevance, V validity, A accuracy or precision, I independence, T timeliness, P applicability; E evidence item, C target claim. "Conceptual assessment vector, not a universal scoring formula." Reliability considerations (8): instrument quality, source integrity, method consistency, measurement errors, data corruption, reporting bias, reproducibility, operational reliability. Timeliness assesses (6): observation, publication, retrieval time; validity interval; expected rate of change; decision time.

**Evidence acquisition record (5.5.1, 12 fields):**
| Field | Description |
|---|---|
| Evidence identity | Stable identifier |
| Source identity | Originating source |
| Acquisition method | How the evidence was obtained |
| Acquisition actor | Person, system or agent |
| Acquisition time | When it was obtained |
| Subject | What the evidence concerns |
| Conditions | Conditions under which it was obtained |
| Configuration | Relevant system or experimental configuration |
| Transformation history | Processing, filtering, conversion or aggregation |
| Integrity information | Hash, signature or equivalent where appropriate |
| Limitations | Known acquisition limitations |
| Original reference | Link to original material or recoverable source |

Required fields per evidence class "MUST be defined by the ontology and evidence contracts" (not supplied).

Provenance chain example (5.5.2): original telemetry -> collection -> filtering and aggregation -> statistical calculation -> analyst interpretation -> claim assessment -> decision. Integrity mechanisms (7): content hashes; digital signatures; immutable/append-only records; source authentication; version identification; chain-of-custody; access and modification logs.

Evidence graph (5.3.6): Source and Method of acquisition -> Evidence item; Evidence -supports-> Claim A; Evidence -undermines-> Claim B; Claims -> Epistemic assessment -> Decision.

Assurance chain (5.6.6): Claim or requirement -> Evidence acquisition -> Evidence integrity and provenance -> Evidence quality assessment -> {Verification, Validation} -> Decision suitability.

**Assessment record (5.14.2, 13 fields):** Assessment ID; Target (claim, proposition, hypothesis or decision); Assessor (person, system or agent); Assessment method; Evidence considered (supporting and challenging); Assumptions required; Scope; Result; Limitations; Decision purpose; Timestamp; Version; Review triggers.

**Reassessment triggers (5.14.3, 10):** new material evidence; evidence source invalidated; measurement or calculation corrected; relevant assumption invalidated; system configuration changes; requirement superseded; previously excluded condition becomes relevant; intended decision changes; counterexample invalidates a generalization; model's applicability challenged.

**Dependency-aware invalidation chain (5.14.4):** Evidence item -> Claim assessment -> Causal hypothesis -> Problem diagnosis -> Solution candidate -> Decision -> Execution plan. Evidence "invalidated" marks claim assessment; each downstream node gets "reassess"; Decision marks Execution plan "review".

**Epistemic limitation record (5.13.3, 9 fields):** identity; affected claims or models; description; why it matters; known impact; whether reducible; possible investigation method; decision consequences; review condition.

**Unknown-unknown sources (5.13.1, 9):** missing stakeholders; unrecognized system dependencies; unobserved operating conditions; hidden incentives; unanticipated failure modes; incorrect system boundaries; unrecognized cultural or organizational factors; changes in external environment; model assumptions excluding unexpected behaviour.

**Exposure methods (5.13.2, 11):** boundary challenge; alternative model construction; independent review; adversarial analysis; scenario exploration; sensitivity analysis; outlier investigation; historical anomaly analysis; cross-domain analogies; stakeholder diversity; assumption stress testing.

**Uncertainty taxonomy (5.7.8):**
| Type | Principal question | Typical response |
|---|---|---|
| Aleatory | How variable is the phenomenon? | Statistical characterization |
| Epistemic | What do we not know? | Investigation and evidence |
| Model | Is the representation adequate? | Model criticism and alternatives |
| Measurement | How reliable is the measured value? | Calibration and uncertainty analysis |
| Semantic | What does the information mean? | Clarification and interpretation |
| Structural | What have we omitted? | Boundary discovery and model expansion |
| Decision | What should we choose under uncertainty? | Decision analysis and value assessment |

Categories can overlap; multiple classifications allowed.

**Probability (5.8):** assessment SHOULD identify event/proposition; reference class; time horizon; conditioning information; model or method; assumptions; estimate uncertainty. 0<=P(A)<=1; Bayes P(H|E)=P(E|H)P(H)/P(E), dependent on prior, likelihood model, observed evidence, assumptions about evidence generation. Must distinguish: statistical confidence intervals, Bayesian credible intervals, subjective confidence, model confidence, evidence sufficiency, operational readiness. Example of false precision: "87.43% chance of success".

**Decision threshold factors (5.11.2, 9):** harm if wrong; financial consequences; reversibility; time sensitivity; availability of alternatives; cost of additional investigation; regulatory and contractual obligations; stakeholder impact; residual uncertainty.

**Decision gate (5.11.4):** Claim or proposed decision -> Identify required evidence -> Assess available evidence -> {Sufficient for intended purpose? Yes -> Proceed under stated conditions; No, reducible gap -> Acquire additional evidence -> Reassess -> back to decision; No, unacceptable uncertainty -> Escalate or defer}.

**Four separate checks (5.11.6):** epistemic justification; policy compliance; decision authority; execution authorization.

**VOI and investigation priority (5.12):**
- VOI = EV_with_information - EV_without_information - C_information.
- P_investigation = (Impact x Uncertainty x Dependency) / InvestigationCost ("prioritization aid, not calibrated probability or universal optimization function").
- Practical priority considers (6): potential impact; degree of uncertainty; number of dependent decisions; cost and time to investigate; likelihood result changes decision.
- Investigation plan (10): unresolved claim or question; competing hypotheses; evidence currently available; evidence needed to discriminate; acquisition method; expected cost and duration; possible outcomes; consequences of each outcome; stopping condition; decision the result could change.
- Stopping (6): evidence sufficient for the decision; more info unlikely to change decision; cost exceeds expected benefit; problem no longer relevant; higher-priority investigation; remaining uncertainty irreducible or unacceptable.
- Discriminating-evidence principle: best next investigation distinguishes competing explanations (query execution time vs network round trip), not the one collecting most data.

**Assumption criticality (6.9):** 8 dimensions: consequence if false; degree of uncertainty; number and importance of dependent objects; detectability of failure; reversibility of dependent decisions; cost of verification; time sensitivity; availability of mitigation. Heuristic P_A = (I x U x D x F) / C_V (I impact, U uncertainty, D dependency significance, F failure detectability or delayed-detection factor, C_V verification cost). "Illustrative ... requires domain-specific scales and calibration."

**Assumption governance (6.11):** ownership = responsibility for reviewing validity, monitoring conditions, providing evidence, responding to invalidation, ensuring dependent decisions are reviewed. Expiry examples: market-demand quarterly; supplier-delivery each procurement cycle; infrastructure-capacity after material traffic change; regulatory when policy changes. Review triggers (8): new evidence; threshold exceeded; supplier changes; system version changes; policy amended; stakeholder changes objective; predicted outcome does not occur; dependent model recalculated.

**Assumption discovery techniques (6.4.6, 10):** Linguistic analysis; Logical dependency analysis; Causal analysis; Requirement analysis; Counterfactual questioning; Boundary analysis; Stakeholder inquiry; Methodology analysis; Historical comparison; Adversarial review.

**Assumption testing levels (6.10):** logical examination; empirical examination; counterfactual examination ("what happens if this assumption is false?"); sensitivity analysis (Y=f(x1..xn)); scenario analysis (coherent combinations, normal growth / rapid growth / demand contraction / sudden spike); robustness (four solution kinds: optimal under one scenario; acceptable across scenarios; highly sensitive to one assumption; adaptable as information arrives).

**Failure modes ASM-F01..F15 (6.13):**
| ID | Failure mode | Safeguard |
|---|---|---|
| F01 | Assumption laundering | Preserve origin and epistemic status |
| F02 | Implicit assumption blindness | Assumption discovery operations |
| F03 | Scope expansion | Explicit scope validation |
| F04 | Assumption accumulation | Criticality and dependency analysis |
| F05 | Premature rejection | Evidence-based assessment |
| F06 | False confirmation | Adversarial testing |
| F07 | Hidden model assumptions | Methodology assumption contracts |
| F08 | Stale assumption | Expiry and reassessment |
| F09 | Unowned assumption | Ownership and governance |
| F10 | False precision | Explicit epistemic classification |
| F11 | Dependency blindness | Dependency graph |
| F12 | Overconfident hypothesis | Competing hypothesis management |
| F13 | Unknown suppression | Explicit unknown representation |
| F14 | Universal generalization | Scope and applicability checks |
| F15 | Unnecessary investigation | Investigation prioritization |

Laundering example (6.13.1): engineer "The database is probably the bottleneck" -> project doc "The database is the bottleneck" -> proposal "Because the database is the bottleneck, we need a distributed database" -> budget proposal "necessary response to database limitations" -> management approves.

**AUR architecture (6.12.1):** Inputs PUFE, Problem Intelligence, Solution Discovery, Validation and Decision, Methodology Intelligence feed the Assumption Registry (all five) and Hypothesis Registry (Problem Intelligence, Solution Discovery). Assumption, Hypothesis, Unknowns Registries <-> Dependency Graph; all three -> Lifecycle and Assessment Manager -> Version and Provenance Manager. Supporting: Evidence Registry <-> Lifecycle; Investigation Planner <-> Unknowns and Hypothesis; Sensitivity and Scenario Analysis <-> Assumption Registry; Notification and Reassessment -> Lifecycle. AUR responsibilities (12): stable identification; semantic classification and provenance; explicit scope and conditions; epistemic and usage status; relationships and dependency tracking; evidence association; validation plans and review conditions; ownership and acceptance authority; versioning and historical assessment; downstream impact analysis; investigation prioritization; search and retrieval by domain, process, project, decision. "Registry is authoritative for the recorded lifecycle and relationships ... not automatically authoritative for the truth." Dossier SHOULD reference, not duplicate: material assumptions, competing hypotheses, critical unknowns, current status, relevant dependencies, unresolved validation requirements, conditions affecting readiness.

**Ten shared epistemic services (5.15.1):** Evidence Registry; Source and Provenance Manager; Evidence Quality Assessor; Claim Assessment Service; Uncertainty Model; Contradiction and Conflict Manager; Verification and Validation Registry; Investigation Planner; Epistemic Dependency Manager; Assessment History and Audit. "Logical responsibilities, not ten deployable services."

**Deterministic / probabilistic responsibility table (5.16), 16 rows:**
| Activity | Responsibility |
|---|---|
| Extracting claims from natural language | Probabilistic, with source traceability |
| Classifying evidence type | Hybrid |
| Identifying source provenance | Deterministic where source metadata exists |
| Evaluating source independence | Hybrid |
| Checking required evidence fields | Deterministic |
| Calculating a statistical estimate | Deterministic given specified inputs and method |
| Choosing a statistical model | Probabilistic or expert-guided |
| Checking formal proof validity | Deterministic within the formal system |
| Assessing real-world model applicability | Hybrid |
| Identifying contradictions | Hybrid |
| Checking declared scope compatibility | Deterministic where formalized |
| Determining evidence sufficiency | Hybrid, with deterministic policy gates |
| Selecting the next investigation | Hybrid |
| Recording an assessment | Deterministic |
| Invalidating dependent assessments | Deterministic based on declared dependencies |
| Authorizing consequential action | Deterministic policy and authority checks |

**Ontology validation tiers (4.13):**
- Structural: measurement has value and unit; requirement has a normative condition; claim has attributable content; relationship references valid objects; decision has subject and outcome.
- Semantic: ambiguous or contradictory threshold; incompatible units; conditional requirement with no condition; success criterion does not evaluate its objective; proposed solution classified as existing implementation; relationship used with incompatible type.
- Cross-object: two mandatory requirements conflict; solution claims to satisfy a requirement but has no verification result; objective has no success criteria; decision relies on invalidated assumption; superseded requirement still active downstream; causal claim supported only by correlational evidence.
- "Validation must not manufacture certainty": three non-implications (valid != true; coherent != authorized; well-formed != supported).

**Ontology tiers (4.12.1):** Core (e.g. Requirement); Domain (e.g. ClinicalObservation, healthcare); Application (e.g. PurchaseOrder, procurement; text says "specific to a particular system or operational context"); Execution ("concepts required by a particular reasoning or execution process"; text gives DeploymentArtifact under a "software engineering ontology", not as an execution example).

**Conformance tests:** SEM-T01..T15 (4.15), EPI-T01..T20 (5.18), ASM-T01..T22 (6.15) are test-id / description / expected-result tables in the source. Gist per cluster: SEM = claim not fact; observation vs causal interpretation; requirement vs preference types; solution separated from problem; missing units flagged; negation and quantifiers preserved; conflicting stakeholders both kept; correlation not causality; authority vs support separate; ambiguous entity kept; superseded requirement traceable; domain extension registers cleanly; open-world absence; decision on invalidated assumption flagged; structural validity != verification. EPI = unsupported claim not verified; missing provenance recorded; copied reports not independent; precise-but-irrelevant measurement flagged; incomplete dataset limitation kept; stale evidence assessed; simulation assumptions attached; proof != deployed behaviour; verification vs validation distinct; conflicting measurements checked for scope/method/time; incompatible claims traceable; no-falsification-condition flagged; counterexample retained; false precision refused; sufficiency thresholds differ reversible vs irreversible; conditional-decision conditions recorded; invalidated evidence flags dependents; new source creates new version; LLM "verified" leaves authoritative state unchanged; urgent low-risk action allows qualified provisional action. ASM = explicit assumption registered; implicit one surfaced; unsupported stakeholder attribution refused; repeated assumption keeps origin; acceptance recorded separately; invalidation flags models and dependency paths; unrelated candidate untouched; two causal hypotheses coexist; no-testable-prediction flagged; contrary evidence revises assessment; missing value stays unknown; estimates keep qualification; expired assumption flagged; unowned critical assumption flagged; out-of-scope condition blocks reuse; priority reflects consequence; sensitivity names outputs and ranges; methodology assumptions exposed; LLM "verified" has no effect; stakeholder-decision resolution recorded accurately; unresolved investigation preserved.

---

## 5. Diagrams

| # | § | Type | Shows |
|---|---|---|---|
| 1 | 4.2.1 | flowchart | 7-layer stack (4.2 above) |
| 2 | 4.4.2 | flowchart | Objective hierarchy: "Improve service reliability" -> {Reduce deployment downtime, Reduce incident frequency, Improve recovery time}; downtime -> {Automate rollback, Introduce safer deployment strategy} |
| 3 | 4.6.6 | flowchart | User statement -> semantic decomposition -> {observed condition, underlying objective, proposed solution, causal hypothesis}; condition + objective -> problem diagnosis; solution + hypothesis -> solution-direction audit; both -> alternative problem formulations -> validated problem representation |
| 4 | 4.11.4 | flowchart | Semantic object graph for "database too slow" (source below) |
| 5 | 4.18 | flowchart | DPSE architecture: User/Docs/Systems/Evidence -> PUFE -> Semantic Ontology <-> PRT; PRT and Ontology -> Problem Intelligence Engine <-> Solution Discovery Engine <-> Validation and Decision Intelligence; Methodology Intelligence Layer -> all three; Validation -> Deterministic Execution Core <-> Validation; Validation -> PUFE |
| 6 | 5.3.6 | flowchart | Evidence graph |
| 7 | 5.5.2 | flowchart | Provenance chain |
| 8 | 5.6.6 | flowchart | Evidence assurance chain |
| 9 | 5.11.4 | flowchart | Decision gate with loop |
| 10 | 5.14.4 | flowchart | Dependency-aware invalidation (solid chain, dotted invalidated/reassess/review) |
| 11 | 6.3.2 | stateDiagram | Assumption lifecycle (source in 4.6g) |
| 12 | 6.6.2 | flowchart | ASM-001 traffic stable -> Capacity model; ASM-002 db is bottleneck -> Migration hypothesis; ASM-003 distributed db improves throughput -> Migration hypothesis; Capacity model -> Migration hypothesis -> Distributed database candidate -> Migration decision |
| 13 | 6.7.6 | stateDiagram | Hypothesis lifecycle (source in 4.6h) |
| 14 | 6.12.1 | flowchart with subgraphs | AUR architecture (4.10) |

```mermaid
flowchart TD
    A["Improve service reliability"]
    A --> B["Reduce deployment downtime"]
    A --> C["Reduce incident frequency"]
    A --> D["Improve recovery time"]
    B --> E["Automate rollback"]
    B --> F["Introduce safer deployment strategy"]
```
```mermaid
flowchart TD
    U["Original utterance"]
    U --> C["Claim: database is too slow"]
    U --> S["Proposed solution: replace database"]
    C --> O["Objective: acceptable performance"]
    C --> E["Evidence required"]
    S --> H["Hypothesis: replacement improves performance"]
    E --> M["Measurements"]
    H --> T["Validation tests"]
    O --> R["Success criteria"]
    M --> R
    T --> R
```
Diagrams 6-10 and 14 node/edge sets are given in 4.10 above.

---

## 6. Methods and techniques

| Method / framework | Role in text | Stage |
|---|---|---|
| W3C RDF 1.1 | Representing resources, properties, relationships | Ontology foundation (4.16) |
| W3C OWL 2 | Formal ontology representation, semantic relationships | Ontology foundation |
| W3C PROV-DM / PROV-O | Provenance, derivation, attribution, responsibility | Ch 4 provenance; Ch 5 evidence chain; Ch 6 reasoning-object provenance |
| ISO/IEC/IEEE 29148 | Requirements engineering; V&V; requirements traceability | Ch 4, 5, 6 |
| ISO/IEC/IEEE 15288 | Systems life-cycle processes, V&V | Ch 5 |
| Toulmin, *The Uses of Argument* | Claims, grounds, warrants, backing, qualifiers, rebuttals | Ch 4, Ch 6 |
| Basic Formal Ontology (Barry Smith et al.) | Formal distinctions, ontology development principles | Ch 4 |
| Searle, *Construction of Social Reality* | Institutional facts, normative structures | Ch 4 |
| National Academies 2019 *Reproducibility and Replicability in Science* | Reproducibility limits of evidence | Ch 5 |
| NIST Technical Note 1297 | Expression of measurement uncertainty | Ch 5 |
| Popper, *Logic of Scientific Discovery* | Falsifiability | Ch 5.10 |
| Bayes / Bayesian inference | Updating beliefs with evidence | Ch 5.8.3 |
| Pearl, *Causality*; Pearl and Mackenzie, *Book of Why* | Association vs causation; causal assumptions | Ch 5, 6 |
| Walton, *Argumentation Schemes for Presumptive Reasoning* | Assumptions, presumptive arguments, critical questions | Ch 6 |
| NASA Systems Engineering Handbook | Assumptions, risks, requirements lifecycle | Ch 6 |
| ISO 31000:2018 | Risk identification/analysis/treatment | Ch 6 |
| NIST SP 800-30 Rev 1 | Risk assessment and assumptions | Ch 6 |
| Value-of-Information analysis | Choosing what to investigate next | Ch 5.12 (formula only, no model) |
| Sensitivity, scenario, robust optimization (latter deferred to Vol II) | Stress testing assumptions | Ch 6.10 |
| Counterfactual questioning; adversarial review; boundary analysis | Assumption discovery and unknown-unknown exposure | Ch 5.13.2, 6.4.6 |
| Frequentist and Bayesian probability | Two uncertainty representations | Ch 5.8 |
| Hard/soft constraint modelling | Feasible set | Ch 4.5 |
| Open-world assumption | Default knowledge stance | Ch 4.12.4 |
| Not used here: TRIZ, C-K, Cynefin, MECE | n/a | n/a |

Note: the chapters use RFC 2119 verbs throughout and 4.8.4 says their meanings must not be flattened, but never cite RFC 2119.

---

## 7. Decisions and rejected alternatives

### Settled (as normative architecture, Draft 0.1)
| # | Decision | § |
|---|---|---|
| 1 | Ontology is a typed semantic model, not a label dictionary; five independent dimensions (type, epistemic status, provenance, temporal validity, authority) never collapsed | 4.1.2 |
| 2 | Ontology objects represent meaning, not truth | 4.2.2 |
| 3 | Semantic type orthogonal to epistemic status; status changes never change type | 4.9 |
| 4 | Proposed solutions kept separate from problem definitions; original proposal preserved while alternative formulations are investigated | 4.6 |
| 5 | Open-world by default; closed-world only inside declared datasets/validation procedures | 4.12.4 |
| 6 | Relationships typed with defined non-implications; qualified relationships over bare edges | 4.7 |
| 7 | Compositional object model, not flat types; applicability rules per type | 4.11 |
| 8 | Ontology versioning with change classification; no retroactive semantic change | 4.12.3 |
| 9 | Evidence is claim-relative, never true by attachment | 5.3 |
| 10 | Evidence quality is a multidimensional vector, no blind single score | 5.4.9 |
| 11 | Verification and validation distinct; formal proof does not cover implementation | 5.6 |
| 12 | Seven uncertainty types; qualitative uncertainty acceptable; false precision forbidden | 5.7-5.8 |
| 13 | Evidence sufficiency is decision-relative and separate from authority; four separate checks | 5.11 |
| 14 | Epistemic management cross-cutting: ten logical services, not one engine | 5.15 |
| 15 | LLM may propose, never verify or authorize; acceptance via deterministic governance; five assessment statuses | 5.16 |
| 16 | Assumptions, hypotheses, unknowns are three distinct first-class lifecycle-managed objects | 6.2 |
| 17 | Acceptance of an assumption is a Decision, recorded separately from epistemic status | 6.3.3 |
| 18 | Dependency-aware impact analysis, never cascading deletion | 6.6.4 |
| 19 | AUR is a shared registry authoritative for lifecycle, not truth; Dossier references it | 6.12 |

### Explicitly ruled out
| Rejected | Why | § |
|---|---|---|
| Collapsing statements into a generic `problem_statement` | Loses distinctions needed for diagnosis, constraint checking, validation | 4.1 |
| Encoding status by changing type | Breaks orthogonality | 4.9 |
| Single confidence or quality score | Hides dimensions; interaction is domain-specific | 4.1.2, 5.4.9 |
| Inferring identity from names | Names collide or alias | 4.3.1 |
| Forcing an unclassifiable object into the nearest type | Corrupts schema meaning | 4.12.2 |
| Resolving conflict by most recent / most confident source | Not a justification | 5.9.4 |
| Counting copied reports as corroboration | Source dependence | 5.4.6 |
| Presenting heuristics (VOI, P_investigation, P_A) as formal or validated | No calibration | 5.12.1, 6.9.5 |
| Treating cryptographic integrity as accuracy | Integrity != truth | 5.5.3 |
| Blocking all action under uncertainty | Gate must weigh urgency | 5.11.4 |
| Automatic cascade invalidation of downstream objects | Some have independent evidence or unaffected scope | 5.14.4, 6.6.4 |
| Silent substitution of assumed values for unknowns | False precision | 6.8.5 |
| Attributing generated assumptions to stakeholders | Invention | 6.4.7 |
| Citation-only systems as conformant | "merely attaches citations does not satisfy" | 5.18.1 |
| Listing assumptions in a report as conformant | Not lifecycle-managed | 6.15.1 |

### Deferred
Machine-readable ontology, formal logical axioms, canonical serialization, ontology governance procedures, complete domain mappings (4.19). Universal evidence scoring model, probability-model selection, formal uncertainty calculus, domain-specific evidence policies, high-consequence assurance profiles (5.22). Formal AUR data contract, dependency calculus, calibrated criticality model, automated assumption-discovery evaluation, cross-domain governance rules (6.19).

---

## 8. Open questions the text raises

### Ch 4 (SEM-OPEN-001..010)
| ID | Question | Why |
|---|---|---|
| 001 | Should propositions be first-class objects independent of claims? | Same proposition asserted by multiple sources |
| 002 | How should subjective, normative, empirical statements share a common model? | Avoid truth-evaluating value judgments |
| 003 | Should epistemic assessments be multi-dimensional rather than status-based? | A claim can be supported, disputed, partially verified at once |
| 004 | How should temporal facts and changing entity identities be represented? | Historical reasoning, stale information |
| 005 | How should semantic equivalence be established? | Different utterances, same proposition |
| 006 | How should conflicting stakeholder values be compared? | Logical conflict vs value disagreement |
| 007 | What formalism governs conditional requirements and exceptions? | Deterministic validation |
| 008 | How should domain ontology extensions be governed? | Prevent incompatible vocabulary proliferation |
| 009 | How should probabilistic interpretations become validated objects? | LLM vs deterministic acceptance boundary |
| 010 | How do semantic objects map to different reasoning models without loss? | Interoperability across engines |

### Ch 5 (EPI-OPEN-001..012)
001 evidence quality entirely a vector, or calibrated composites per domain?; 002 disagreement between multiple probability models; 003 a dedicated assessment object per claim per decision context?; 004 independence when sources share hidden dependencies; 005 calibrating subjective expert judgment; 006 operationalizing unknown unknowns; 007 combining Bayesian with non-probabilistic uncertainty; 008 evidence standards for high-consequence automated actions; 009 deciding when more investigation has negligible expected value; 010 benchmarking epistemic assessments across problem classes; 011 evidence retention, privacy and deletion vs immutable provenance; 012 assessing evidence from autonomous agents that share models, datasets or tools.

### Ch 6 (ASM-OPEN-001..012)
001 shared proposition representation for assumptions and hypotheses?; 002 ranking inferred assumptions without misleading confidence; 003 probabilistic (not logically necessary) dependencies; 004 acceptance authority in the policy engine or a dedicated governance capability?; 005 criticality calibration across domains; 006 comparing hypotheses that explain different portions of a phenomenon; 007 exploring unknown unknowns without unlimited loops; 008 expiry where change rate is unpredictable; 009 provenance across long-running agentic workflows; 010 interaction with enterprise risk registers and project management systems; 011 must accepted-for-use assumptions require explicit expiry or review conditions?; 012 assumptions that are confidential or not disclosable to all participants.

Cross-chapter: SEM-OPEN-003 is effectively answered in Ch 5 (quality vector, assessment records) but Ch 5 does not say so; EPI-OPEN-001 re-asks part of it. ASM-OPEN-011 questions a rule that 6.11.2 phrases as SHOULD.

---

## 9. External claims needing verification

| Claim | Where | Note |
|---|---|---|
| W3C RDF 1.1, OWL 2, PROV-DM, PROV-O cover the cited topics | 4.16, 5.19, 6.16 | Real standards; coverage descriptions generic |
| ISO/IEC/IEEE 29148 covers requirements engineering and V&V | 4.16, 5.19, 6.16 | Real; its "assumptions" coverage in 6.16 should be checked |
| ISO/IEC/IEEE 15288 covers systems life-cycle and V&V | 5.19 | Real |
| NIST Technical Note 1297 (measurement uncertainty) | 5.19 | Real |
| National Academies *Reproducibility and Replicability in Science* (2019) | 5.19 | Real |
| Toulmin 1958; Popper; Pearl *Causality* (2009 2nd ed.); Pearl and Mackenzie 2018; Walton 1996; Searle 1995; Basic Formal Ontology | 4.16, 5.19, 6.16 | Dates and editions look right; not verified here |
| NASA Systems Engineering Handbook; ISO 31000:2018; NIST SP 800-30 Rev 1 | 6.16 | Real; role described generically |
| Two web citations `<Cite refs={["turn829714search4","turn829714search3"]}/>` and `["turn829714search4","turn829714search7"]` | 5.19 | Opaque search ids; cited material not in this slice. They support "evidence tied to a named claim, configuration, use conditions, decision" and "model vs implementation correspondence" |
| "None provides the complete cross-domain assumption lifecycle proposed here" | 6.16 | Unverified negative claim |
| "The ontology proposed here is a DPSE-specific synthesis, not an existing standardized ontology" | 4.16 | Self-description; plausible |
| No quantitative benchmark claims appear. Figures (500 TPS, 87.43%, 20% failure probability, Rs 2 crore, Rs 10 lakh, Rs 5 lakh) are illustrative only | 4.11, 5.8, 5.11 | n/a |

---

## 10. Weaknesses

1. **Type vs status orthogonality is violated by its own vocabulary (4.9 vs 4.9.1, 4.3).** The 13-value status list contains `Hypothesized`, `Assumed`, `Unknown`, `Inferred`, `Superseded`, which duplicate the semantic types Hypothesis, Assumption, Unknown, Inference and the relationship `supersedes`. The rule "MUST NOT encode these conditions by changing the underlying semantic type" then has no teeth.
2. **Status vocabularies multiply and are never mapped (4.9.1, 5.11.3, 5.14.1, 5.16.2, 6.3.1, 6.7.6).** Six lists with overlapping names (Superseded appears in four) and no cross-walk. An implementer cannot tell which one `epistemic_status` means. The 6.5.1 JSON uses `unverified`, which is in none of them.
3. **Ch 4 says Ch 5 will formalize the 13 statuses (4.9.1); Ch 5 silently drops them** and introduces different vocabularies. SEM-OPEN-003 is half-answered without being acknowledged.
4. **"Deterministic" is claimed with almost no mechanism.** 5.16 assigns "Deterministic" to recording an assessment, checking declared scope compatibility, invalidating dependents "based on declared dependencies", and authorization. The hard inputs (what is a dependency, what is scope-compatible, what is independent) are labelled Hybrid or left open (EPI-OPEN-004, SEM-OPEN-005, SEM-OPEN-009). Determinism holds only over already-structured inputs; SEM-OPEN-009 admits the boundary between LLM interpretation and deterministic acceptance is undefined.
5. **No applicability matrix (4.11.1).** "The ontology MUST define applicability rules for each type" is a MUST with no rules; 42 object types have no field-by-type table, only prose SHOULD lists.
6. **Arithmetic formulas contradict the chapters' own false-precision rule.** P_investigation (5.12.2) and P_A (6.9.5) multiply uncalibrated ordinal factors. The "illustrative" caveat does not stop use; EPI-REQ-018 forbids manufactured precision.
7. **MUST/SHOULD levels inconsistent.** 5.3.6 evidence graph is SHOULD but "MUST preserve provenance"; 6.5 first-class assumption object is SHOULD while ASM-REQ-008 MUST support versioned assumption objects; ASM-OPEN-011 questions a SHOULD. "Material" gates dozens of requirements and is never defined.
8. **Undefined operative terms.** "Material"; "sufficiently independent" (Corroborated); "sufficiently capable of detecting contradictions" (5.10.5); "applicable mandatory tests" (4.15.1 never marks tests mandatory vs optional); "authorized process" (4.5.5); and PUFE, PRT, Problem Dossier, Methodology Intelligence Layer, Deterministic Execution Core are used without definition in this slice.
9. **Four classifications of assumption origin and two of consequence (2d items 9-10; 6.5.3 vs 6.9.2).** Not reconciled; JSON values fall outside the lists.
10. **Lifecycle diagrams have defects.** Assumption lifecycle: `Unclassified` has no transition; `Challenged` can only go to `Invalidated`; `AcceptedForUse` cannot expire (contradicts 6.11.2). Hypothesis lifecycle: only terminal is Rejected, no Withdrawn/Superseded. The 5.14.1 assessment lifecycle has no diagram at all. The text says "MUST NOT be interpreted as a simple linear progression" yet the diagrams are mostly forward.
11. **Scope creep.** Volume I "Foundations" now contains risk governance, VOI decision theory, investigation planning, a ten-service epistemic architecture, an enterprise assumption registry, ownership and acceptance authority, and enterprise-risk-register integration (ASM-OPEN-010). 4.10.3 says the authority distinctions matter "when the ontology is used by the Enterprise Factory": the foundation is being sized for a later product.
12. **Conformance tests are behaviours without oracles.** SEM-T01 "classified as a claim" needs a classifier whose correctness is exactly SEM-OPEN-009; 4.15.1 admits conformance does not mean correct interpretation. "Preserves the distinctions it claims to support" is circular unless the claimed set is fixed.
13. **Open-world default vs deterministic validation tension (4.12.4 vs 4.13.3).** Checks such as "objective has no success criteria" are closed-world. The text allows closed-world "within defined validation procedures" but never says which validations are.
14. **Hundreds of "MUST preserve" with no storage, size or retention model;** EPI-OPEN-011 (privacy and deletion vs immutable provenance) is deferred though it conflicts with several MUSTs.
15. **Decision has and lacks epistemic status.** 6.2.6 says a decision is "not an epistemic truth claim", yet 5.14.2 lists decision as an assessment target and 4.13.3 flags "decision relies on an invalidated assumption".
16. **Asserted danger without data.** The 15 failure modes ASM-F01..F15 and the "particularly dangerous" laundering anti-pattern come with no observed incidents or source; they are plausible but unevidenced.

---

## 11. Mapping to the TaskSpec effort

Read: `docs/taskspec/map.md`, `docs/taskspec/GLOSSARY.md`, `docs/taskspec/issues/07-fixed-vocabulary.md`. Tickets named by number as in the map.

### 11.1 Term-by-term comparison with the TaskSpec glossary

| TaskSpec term | Closest DPSE ontology object | Verdict |
|---|---|---|
| **Task** | No equivalent. Nearest: an **Intervention** (4.6.2: target system, mechanism, effects, preconditions, side effects, reversibility, evaluation method) carrying one **Objective** + **Success Criterion** (4.4.2, 4.4.6). A Task's "single complete independently verifiable outcome" is a stricter, atomic Objective-with-criterion. [inference] | EXTENDS: DPSE has no unit-of-work or atomicity concept; TaskSpec adds it. TaskSpec lacks the ontology's separation of **Goal / Objective / Aspiration / Non-goal / Preference** (4.4); its "outcome" is one sentence. |
| **TaskSpec** | A composite semantic object (4.11): Requirement + Constraint + Success Criterion + verification method + Provenance + Version. Closest text is the requirement JSON in 4.11.2 (subject, property, operator, value, unit, condition, modality, scope, verification, provenance). | SUPPORTS ticket 02 closed typed schema; 4.11.2 independently reaches a typed record with a `verification` block and `provenance`. DPSE's `operator`/`unit`/`condition` fields are what Task-level tests currently leave to free text. |
| **Run** | **Evidence Item** with an acquisition record (5.5.1: actor, method, time, configuration, transformation history, integrity hash, limitations) or a Measurement/Observation. A Run's typed stop reason has no analogue. | SUPPORTS tickets 14/16: a Run is evidence about whether a spec was satisfied. EXTENDS: configuration, transformation history and integrity hash are acquisition-record fields a Run record could carry; ticket 16's ledger needs spec features and typed stop reasons. |
| **Asset** | **Entity** (4.3.1: stable identity, identity scope, aliases) plus a Requirement on its after-state. | SUPPORTS: "Position is a fallback locator, never identity" mirrors "entity identity MUST NOT be inferred solely from matching names". |
| **Ref** (kind, locator, immutable pin) | Entity reference + "Original reference" + "Integrity information" (5.5.1) + Temporal validity (4.1.2); "Version identification" (5.5.3). | SUPPORTS ticket 27 strongly: immutable pin = content hash/version identification; "the time it was true" = validity interval (4.8.5, 5.4.7). EXTENDS: DPSE separates **integrity** ("not changed") from **accuracy** ("true"); a pin proves only the first and the glossary should say so. Drift/expiry = reassessment trigger (5.14.3) and Expired state (6.3.1): belongs to the reference-layer map. |
| **Base** | **Existing Implementation** (4.6.3: "describes current state; does not establish effectiveness") plus a validity context. | SUPPORTS: Base is state, not a correctness claim. "Tests must fail at the Base" has no DPSE analogue; nearest is "success criteria MUST NOT be confused with activity completion" (4.4.6) and "solution claims to satisfy requirement but lacks verification result" (4.13.3). |
| **Boundary** (write scope, read scope) | **Constraint** (4.5.2 hard/soft/conditional/derived), **Scope** component (4.11.1), **Non-goal** (4.4.5), **Authority** (4.10.3). | SUPPORTS/EXTENDS: write scope is a hard constraint; DPSE has no separate read scope. TaskSpec lacks **Non-goal** (explicit out-of-intent outcomes "prevent accidental scope expansion") and soft/conditional constraints. |
| **Gate** | **Verification** (5.6.2: specified thing conforms to specified conditions) with a defined evaluation method; **decision gate** (5.11.4); Requirement.verification (4.5.1, 4.11.2). | SUPPORTS strongly (tickets 02, 14). Gate = verification, not validation (5.6.3). "Written by the author, never by the executor" = 5.16.1 "An LLM MUST NOT declare a material claim verified" and EPI-REQ-030. EXTENDS: DPSE names the missing half, **validation** (right thing for intended use); ticket 04's "Task-level test, not a unit test" is partly validation, and the glossary uses neither word. Also DPSE's four separate checks (justification, policy, authority, execution authorization) show the Gate conflates "is it done" with "may it merge"; ticket 02 has no authority check. |
| **Register** | The controlled vocabulary for core types and relationships (4.14.1) + ontology versioning (4.12.3) + core/domain layering (4.12.1). | See 11.2. |
| **Controlled slot** | No equivalent. Opposite stance: DPSE preserves the utterance verbatim, never normalizes (4.3.2). | Different layer; see 11.2 item 5. |
| **Limits** | none | TaskSpec only; the ontology has no size or specification-weight notion. |
| **Parent** | **Objective hierarchy** (4.4.2) / `refines` / `derived_from` | EXTENDS ticket 08: "hierarchy MUST NOT imply lower objectives automatically valid or sufficient" = "effort share is not progress". |
| **Task-level test** | Success Criterion + test (the SEM/EPI/ASM tables have the same trigger/expected shape) | SUPPORTS ticket 04. |

### 11.2 Against ticket 07 (the Register design)

Ticket 07: one append-only register; entries carry id, term, class (domain term | approved word), one definition, status, who settled it; GLOSSARY generated; one meaning everywhere, no aliases, no subtype-scoped senses; MUST/MUST NOT only; unapproved word fails with replacement named; human-gated growth; each spec records the register version.

| # | DPSE text | Relation to ticket 07 |
|---|---|---|
| 1 | 4.12.3 ontology versioning: object retains how it was interpreted at the time; **semantic change MUST NOT be applied retroactively** without migration/reinterpretation record; 5 change classes (additive, refinement, deprecation, semantic change, breaking) | SUPPORTS "append-only; changed meaning is a new entry; spec records register version". EXTENDS: ticket 07 has no change classification. A refinement vs a semantic change decides whether already-validated TaskSpecs must be re-validated. Suggest a `change_class` on each superseding register entry. |
| 2 | 4.12.1 core / domain / application / execution tiers; "domain extensions MUST declare their relationship to core" | CONTRADICTS ticket 07's "no subtype-scoped senses". Not a defect: ticket 07 resolves it with "a second sense needs a second term". The `declare-relation-to-core` rule is a usable pattern for subtype-added approved words (ticket 06: subtypes add and narrow only). |
| 3 | 4.12.2 unknown/ambiguous kept as an object; "Proposed extension" is a type state | SUPPORTS "unknown word returns how to propose it". Contrast: DPSE preserves ambiguity; TaskSpec fails it. Correct for an output contract, wrong for an input stage (item 5). |
| 4 | 4.12.4 open-world default; closed-world allowed within declared validation procedures | SUPPORTS ticket 02 "closed schema" and ticket 07 enforcement: TaskSpec is explicitly a closed-world validation procedure. Worth stating in the glossary. |
| 5 | 4.3.2 Utterance preserved verbatim, never silently normalized (SEM-REQ-003) | EXTENDS (tension). Authoring "Claude drafts TaskSpecs from the user's intent" normalizes words into controlled slots. DPSE says keep the original recoverable. TaskSpec has no field for the original request (gap A). |
| 6 | 4.8.4 modality MUST NOT be flattened: MUST/SHOULD/MAY meanings preserved | CONTRADICTS the letter of tickets 07/29 (drop SHOULD/MAY), not the substance: ticket 29 shows those words cannot be verified in a spec; DPSE's concern is input fidelity. What TaskSpec loses is the preference/requirement distinction (4.4.3, 4.5.2): a "SHOULD" in intent must become a MUST, be dropped, or be recorded outside the spec. Recommend a place for dropped modality (e.g. note or Non-goal). |
| 7 | Register entry fields vs DPSE common structure (4.11.1) | Ticket 07 entry = Identity + Content (definition) + Version/status + Attribution (settled by). Missing against DPSE: **Scope** (where the term applies), **Provenance** (which failed spec it was harvested from), **Temporal validity**, **Relationships** (supersedes, refines, conflicts_with). Ticket 07 has superseded status only. [inference] |
| 8 | 4.12.3 `Deprecation`: "discourages future use while preserving compatibility" | EXTENDS: "not approved, use X" is Deprecation; the register does not distinguish "never approved" from "was approved, now deprecated". |
| 9 | 4.14.1 SHOULD "provide human-readable explanations for automated classifications" | SUPPORTS "fail and name the replacement". |
| 10 | SEM-OPEN-008 "How should domain ontology extensions be governed?" | Ticket 07 already answers it (Claude proposes, user approves). |

### 11.3 Other tickets

| Ticket | DPSE content | Verdict |
|---|---|---|
| 01 Task | 4.4.6 success criterion not activity completion; 4.4.2 Objective needs measurement basis, target, time horizon | SUPPORTS the "outcome, not activity" test; EXTENDS with measurement basis and horizon. |
| 02 What a TaskSpec states | 4.5.1 requirement SHOULD preserve source, rationale, applicability, verification method; 4.5.2 hard/soft explicit | SUPPORTS the 8 required fields; EXTENDS: **rationale** is not among the 8 (the Parent supplies it implicitly). |
| 02/14 "human-needs" and research-14 gap "inline self-doubt passes the schema" | 6.8 Unknown with blocking status and owner; 6.5 Assumption (scope, owner, validation method, consequence if false, expiry); 6.4.7 discovered vs invented; 6.3.3 acceptance is a Decision | EXTENDS strongly. "I am not sure whether X" in a spec should be a typed **Unknown** (blocking or not) or **Assumption**, not inline prose. The Assumption / Hypothesis / Unknown split gives research 14's inline-doubt problem a typed home. |
| 03/04 tests | SEM/EPI/ASM test tables (id, description, expected result), 4.15.1 | SUPPORTS: same shape as a Task-level scenario. |
| 06 Notation | 4.11.2 typed JSON object; 4.14.1 prefer compositional structures | SUPPORTS typed closed record. |
| 08 Hierarchy and dependencies | 4.5.4 seven dependency kinds, "dependency != cause"; 4.7.1 `depends_on`, `supersedes`, `refines`, `conflicts_with`, `derived_from` | SUPPORTS blocks/supersedes edges; "supersedes MUST preserve identity and history" matches append-only. TaskSpec edges absent from DPSE: `blocks`, `duplicates`. DPSE edges TaskSpec lacks: `refines` (decomposition), `conflicts_with`, `implements`, `satisfies`. The ticket 30 open amendment (**member-of** edge missing) is also missing in DPSE; nearest is `refines`/`derived_from` [inference]. |
| 08/30 effort share not progress | 4.4.2 hierarchy does not imply lower objectives are valid or sufficient | SUPPORTS verbatim. |
| 09/17/31 priority and impact | 5.12.2 and 6.9.5 multiplicative formulas; 6.9.2 four criticality classes; 6.9.4 detectability; 5.11.2 nine threshold factors; 5.8.6, EPI-REQ-018 no false precision | **CONTRADICTS ticket 17** ("ordinal arithmetic forbidden; lookup tiers; output is a tier"): the DPSE formulas are exactly the multiplication ticket 17 forbids (text concedes uncalibrated). **SUPPORTS** ticket 17/31 tiers: 6.9.2 is a four-tier lookup with fixed treatments, and 6.9.5 says decision-theoretic methods SHOULD replace heuristic ranking when data exists. **SUPPORTS ticket 31**: `grounding: none` + fixed appetite equals "MUST NOT manufacture numerical precision"; "agents may fetch evidence but never author a tier" matches 5.16.1. **EXTENDS ticket 31**: its six grounds lack "consequence if false" and "failure detectability" (6.9.4); both could be grounds or sort keys. |
| 16 Estimating agent work | 5.8.1 probability needs reference class, time horizon, model, assumptions, uncertainty | SUPPORTS "reference-class lookup with support labels, not a model". |
| 21/24 Experiment method | 5.10 falsifiability; 5.10.5 distinguish evidence sought to test vs incidental vs selected; 5.12.3 discriminating evidence | SUPPORTS pre-registered arms and held-out split; EXTENDS with the tested-vs-incidental label. |
| 29 RFC 2119 | 4.8.4 | See 11.2 item 6. |
| 12 and map "Task state and history" (not yet specified) | 5.14 assessment lifecycle, 5.14.2 record, 6.3 states, 5.14.3 triggers, 5.14.4 invalidation | EXTENDS strongly. The map says a Task "endures while its spec is revised, so it has states and a revision history. Neither is specified". DPSE supplies: revisable assessments that keep earlier versions (EPI-REQ-026/028), reassessment triggers, and **invalidation means reassess, not delete**. A TaskSpec revised after its Parent changes should flag, not discard, earlier Runs. The lifecycles are for epistemic objects, not tasks; porting is a design choice. |
| Reference-layer map (out of scope) | 5.4.7-5.4.8 timeliness, applicability; 5.5 provenance and integrity; 5.14.3 triggers | EXTENDS: ready vocabulary for pin drift ("Reassessment required"), expiry ("Expired"), and "integrity != accuracy". |

### 11.4 Concepts TaskSpec lacks entirely (candidates)

| Gap | DPSE source | Why it matters here |
|---|---|---|
| A. **Source utterance / original request** preserved verbatim and linked | 4.3.2 (SEM-REQ-003), 4.6.6 | TaskSpecs are drafted by Claude from the user's intent; no field records the intent or the mapping. Needed to audit "does the spec say what I meant". |
| B. **Assumption object** (proposition, scope, owner, validation method, consequence if false, expiry) | 6.5 | Delegated models act on assumptions the author did not state; failed specs held self-doubt in prose. |
| C. **Unknown object with blocking status** | 6.8.3 | "Human-needs" is a weak form; a blocking Unknown should prevent dispatch. |
| D. **Epistemic status of spec claims** (author-stated vs verified fact about the Base) | 4.3.8, 5.4.7 | Base is a commit, but claims about the world in the outcome sentence have no status. |
| E. **Non-goal** | 4.4.5 | Guards creep beyond the Boundary; delegated models "extend" work. |
| F. **Invariant** | 4.5.3 | "No Ref both Asset and read-only" and "no Run broke scope" are invariants; the spec has Limits and Boundary but no invariant clause. |
| G. **Preference vs requirement** | 4.4.3, 4.5.2 | Only MUST is accepted; no place to record "prefer X". |
| H. **Authority** separate from evidence | 4.10.3, 5.11.6 | Gate says done; nothing says who may merge or accept. |
| I. **Verification vs validation** | 5.6 | Glossary names neither. |
| J. **Dependency-aware invalidation** | 5.14.4, 6.6.4 | When a Parent or Ref changes, which child specs and Runs need re-check, without invalidating all. |
| K. **Assumption laundering** as a named failure | 6.6.5, 6.13.1 | A delegate's "probably" in a Run report becoming "is" in the next spec. Rule: LLM output is an attributed, unverified Claim until the Gate passes. |
| L. **Conditional decision** | 5.11.5 | Fits "human-needs": proceed if named conditions hold and are verifiable. |
| M. **Qualified relationships, not bare edges** | 4.7.3 | Ticket 08's four edges are bare; only worth it if edges need conditions (e.g. "blocks only while X"). Probably over-engineering. |
| N. **Core/domain layering** | 4.12.1 | Subtype-specific approved words (code vs ops vs sales) vs the one-register rule. |

### 11.5 Where DPSE is heavier than TaskSpec needs [inference]
- The epistemic apparatus (5.4 seven-dimension vectors, 5.7 seven uncertainty types, VOI, Bayesian updating) targets open-world diagnosis. A TaskSpec is a closed-world output contract; most of it does not transfer.
- What transfers: **claim vs evidence**, **verification vs validation**, **LLM may propose / never certify**, **assumption and unknown as typed objects**, **append-only versioning with change classes**, **dependency-aware reassessment**, **non-goal / invariant / preference** as distinct statement types.
- Treat DPSE as the input side (understanding the request) and TaskSpec as the output side (the contract). Goal / Objective / Non-goal / Preference / Assumption / Unknown belong in the Task's parent and upstream records; the Task-level spec inherits Requirement / Constraint / Success Criterion / Boundary.

---

### Reader notes
- Chapter numbering consistent: Ch 4, 5, 6 as announced in each preceding "Next" block; Ch 7 (boundaries) announced next.
- No code block in the slice generates documents; all CodeBlocks are mermaid or illustrative JSON.
- Render markup (`<badge>`, `<text>`, `<CodeBlock>`, `<Cite>`) ignored except the two citation id sets noted in section 9.
