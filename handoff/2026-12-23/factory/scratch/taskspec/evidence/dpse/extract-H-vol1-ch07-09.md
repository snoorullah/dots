# Extract H: Volume I, Chapters 7-9 (turns 23, 24, 25)

PRIVATE. Source: `turn-23.md`, `turn-24.md`, `turn-25.md`. Not for commit.

Confirmed chapter identities (the brief asked me to verify):

| Turn | Chapter actually drafted | Notes |
|---|---|---|
| 23 | Ch 7 "Problem Boundaries, Scope and System Context" | full draft, 7.1-7.20 |
| 24 | Ch 8 "Stakeholders, Perspectives, Values and Authority" | full draft, 8.1-8.20. Ends with only a **preview** of Ch 9 (bullet list of topics), no Ch 9 body |
| 25 | Ch 9 "Objectives, Requirements, Constraints and Success Criteria" | full draft, 9.1-9.25. Ends with a preview of Ch 10 (Causality, Root Causes, Problem Dynamics) |

All three are labelled "Specification Draft 0.1 - Foundational Architecture". Turn 24/25 progress boxes say these are "chapter drafts, not yet a consolidated or formally validated Volume I specification" and "subject to cross-chapter consistency review, formalization and conformance validation."

---

## 1. Section map

### Turn 23 (Ch 7)
7.1 Purpose (7.1.1 fundamental principle: six things not to equate) / 7.2 Foundational Concepts (7.2.1 Situation, .2 System, .3 System-of-Interest, .4 Problem Boundary, .5 System Boundary, .6 Scope Boundary, .7 Context Boundary, .8 Analytical Boundary, .9 Temporal Boundary, .10 Operational Boundary) / 7.3 Boundaries Must Not Be Collapsed (7.3.1 formal tuple B) / 7.4 Situation, System, Problem, Project differ / 7.5 Internal, External, Boundary-crossing (7.5.1 control/influence/observability, 7.5.2 influence classification) / 7.6 Stakeholders and Affected Parties (7.6.1 categories, 7.6.2 relationships, 7.6.3 boundary critique) / 7.7 System Context Modelling (7.7.1 software delivery example, 7.7.2 context is not ownership) / 7.8 Boundary Errors (7.8.1-7.8.9) / 7.9 Scope Inclusion, Exclusion, Justification (Boundary Register, 7.9.1 explicit exclusions, 7.9.2 re-entry) / 7.10 Nested Problems, Problem Systems, Systems-of-Systems / 7.11 Boundary Discovery and Expansion (7.11.1-7.11.7) / 7.12 Boundary Adequacy (7.12.1 statuses) / 7.13 Versioning and Change Management (7.13.1 change types, 7.13.2 dependency-aware invalidation) / 7.14 Relationship to PUFE, PRT, engines, MIL / 7.15 Normative Requirements (BND-REQ-001..030) / 7.16 Conformance Tests (BND-T01..T16) / 7.17 Failure Modes (BND-F01..F16) / 7.18 Research Foundations (8 refs) / 7.19 Open Questions (BND-OPEN-001..010) / 7.20 Conclusion / Next: Ch 8 teaser.

### Turn 24 (Ch 8)
8.1 Purpose (8.1.1 central thesis, 10 things DPSE must represent) / 8.2 Foundational Distinctions (Stakeholder, Perspective, Interest, Value, Authority, Power, Legitimacy, Accountability and Responsibility) / 8.3 Stakeholders Are Not Merely Participants (8.3.1 classification, 8.3.2 direct/indirect, 8.3.3 discovery) / 8.4 Perspective Modelling (8.4.1 tuple P, 8.4.2 preserve original language, 8.4.3 statements are not facts) / 8.5 Types of Disagreement (8.5.1-8.5.9 nine types, 8.5.10 classification model) / 8.6 Objectives, Interests, Values, Constraints (8.6.1 goal hierarchy, 8.6.2 means-ends, 8.6.3 hard and soft) / 8.7 Value Conflicts and Trade-offs (8.7.1 value vs factual conflict, 8.7.2 non-compensable constraints, 8.7.3 stakeholder utility, 8.7.4 distributional) / 8.8 Authority, Decision Rights, Governance (8.8.1 tuple A, 8.8.2 ten decision rights, 8.8.3 authority is not evidence, 8.8.4 authority conflicts) / 8.9 Consultation, Consent, Approval, Representation / 8.10 Accountability and Consequence Ownership (8.10.1 accountability chain) / 8.11 Conflicting Perspectives Without False Consensus (8.11.1 relationships, 8.11.2 no forced consensus) / 8.12 Stakeholder Prioritization Without Silencing Minorities (8.12.1 dimensions, 8.12.2 representation gaps) / 8.13 Temporal Validity / 8.14 Integration with PUFE, PRT, engines, MIL / 8.15 Normative Requirements (STK-REQ-001..036) / 8.16 Tests (STK-T01..T20) / 8.17 Failure Modes (STK-F01..F18) / 8.18 Research Foundations (12 refs) / 8.19 Open Questions (STK-OPEN-001..014) / 8.20 Conclusion (10 principles) / Volume I progress box / Ch 9 preview (topic bullets only).

### Turn 25 (Ch 9)
9.1 Purpose (9.1.1 core principle: ten things to distinguish) / 9.2 Fundamental Concepts (Goal, Objective, Requirement, Constraint, Preference, Success Criterion, Acceptance Criterion, Non-goal, Prohibition) / 9.3 How They Relate (table + flow) / 9.4 Means-Ends (9.4.1 hierarchy, 9.4.2 proposals as hypotheses) / 9.5 Requirement Taxonomy (9.5.1-9.5.11) / 9.6 Strength and Authority (9.6.1 authority classes, 9.6.2 authority is not priority) / 9.7 Constraints (9.7.1 categories, .2 hard, .3 soft, .4 resource, .5 structural, .6 derived, .7 constraints vs assumptions) / 9.8 Multi-objective (9.8.1 classification, .2 direction, .3 Pareto, .4 Pareto does not pick winner) / 9.9 Success Criteria (9.9.1 types, .2 quant/qual, .3 baselines and targets, .4 measurement validity, .5 Goodhart) / 9.10 Verification, Validation, Acceptance / 9.11 Requirement Quality (9.11.1 dimensions, .2 weak example, .3 refined, .4 decomposition) / 9.12 Conflicts, Inconsistency, Satisfiability (9.12.1 conflict types, .2 constraint satisfaction, .3 satisfiability vs desirability) / 9.13 Traceability and Change (9.13.1 graph, .2 lifecycle, .3 change impact, .4 baselines) / 9.14 Requirements to Executable Contracts (9.14.1 automation classes, 9.14.2 pipeline) / 9.15 Unified Logical Model "ORM" (9.15.1 object types, .2 relationships, .3 requirement object) / 9.16 Prioritization (9.16.1 dimensions, .2 methods, .3 priority vs feasibility) / 9.17 Feasibility and Readiness (9.17.1 dimensions, .2 states) / 9.18 Waivers, Exceptions, Constraint Changes (9.18.1 negotiation) / 9.19 Relationship to earlier chapters and engines / 9.20 Normative Requirements (OBJ-REQ-001..036) / 9.21 Tests (OBJ-T01..T22) / 9.22 Failure Modes (OBJ-F01..F18) / 9.23 Research Foundations (11 refs) / 9.24 Open Questions (OBJ-OPEN-001..012) / 9.25 Conclusion (10 principles) / progress box / Ch 10 preview.

---

## 2. Defined terms

### Ch 7 (turn 23)

| Term | Definition (close paraphrase / quote) |
|---|---|
| Problem boundary (7.1) | "an explicit statement about what the reasoning process considers relevant"; determines entities, external entities, stakeholders, relationships, effects/costs/risks, time horizons, permitted interventions, deliberate exclusions. Not a project scope or feature list. |
| Situation | "the broader state of affairs within which a perceived or actual problem exists." Not necessarily problematic; becomes relevant when an actor perceives a condition conflicting with objective, value, expectation or requirement. |
| System | "a set of interacting or interdependent elements considered together for a particular purpose." Boundary often defined by an observer. |
| System-of-Interest (SoI) | system selected as primary object of analysis, intervention, development or evaluation. Answers "Which system are we primarily trying to understand or change?" May change when evidence shows boundary was inadequate. |
| Problem Boundary (7.2.4) | portion of situation and relationships DPSE considers relevant to a particular problem. Specifies included/excluded, cross-boundary relationships, boundary assumptions, rationale, reconsideration conditions. "analytical." |
| System Boundary | separates SoI elements from external environment. Not the same as problem boundary (e.g. problem boundary includes cloud provider, IdP, upstream services though SoI is the application). |
| Scope Boundary | what an investigation/project/intervention is "authorized or expected to address." Answers "What are we actually undertaking to change or accomplish?" |
| Context Boundary | external conditions, entities, interfaces, relationships to consider to understand the SoI. "not a statement that everything inside it is controllable." |
| Analytical Boundary | what a particular model/calculation/simulation includes. Different models may use different boundaries (performance, financial, security examples). |
| Temporal Boundary | period and horizons: history, occurrence period, intervention duration, future consequences, lifecycle. |
| Operational Boundary | extent of operational responsibility, authority and control: who can observe, influence, directly modify, authorize modification, accept consequences. |
| Internal / External / Boundary-crossing / Unresolved / Contextual (7.5) | structural classification of any entity relative to SoI; "not degrees of importance." |
| Control / Influence / Observability / Authority / Responsibility (7.5.1) | five independent dimensions; Control = can directly determine behaviour; Influence = can affect without direct control; Observability = can obtain meaningful information; Authority = permitted to act; Responsibility = accountable for outcome. |
| Influence categories (7.5.2) | Directly controllable; Authorized but indirect; Influenceable; Observable only; Unobservable or poorly observable; Unresolved. Must be contextual. |
| System Context Model | relationship between SoI and relevant external actors, systems, conditions. |
| Boundary Register | proposed logical record of boundary decisions (12 fields, see section 4). |
| Problem System | "a collection of interrelated problems whose causes, consequences, constraints or interventions interact"; may have no single owner or accepted formulation. |
| System-of-Systems | "a collection of independently managed systems that cooperate to produce capabilities or outcomes that no individual system can provide alone." |
| Decision-sensitive boundary | preferred solution changes materially under a plausible alternative boundary. Must be surfaced. |
| Boundary Adequacy Assessment | ten-dimension evaluation (section 4). "adequate for purpose" explicitly not "complete." |
| Boundary critique | from systems thinking / critical systems heuristics; questions about who decides relevance, whose interests included/excluded, who benefits, who bears consequences. |

### Ch 8 (turn 24)

| Term | Definition |
|---|---|
| Stakeholder | individual, group, organization or entity with "a material interest in, influence over, authority concerning, or exposure to the consequences of a situation, system, problem, intervention or decision." No participation required. |
| Perspective | "a particular way of understanding and interpreting a situation, shaped by an actor's knowledge, role, interests, experiences, assumptions, values and objectives." Contains observations, interpretations, beliefs, explanations, goals, preferences, concerns, judgments, proposed interventions, expectations. Stakeholder != perspective (many-to-many). |
| Interest | "something a stakeholder has a reason to protect, obtain, improve or avoid." Not necessarily a formal objective or enforceable right. |
| Value | "a principle, condition or consideration that an actor regards as important when evaluating actions, outcomes or states of affairs." Not interchangeable with measurable objectives. |
| Authority | "recognized or formally delegated right to make, approve, prohibit or direct a decision or action within a defined domain." Scoped. Sources: law, governance, contract, ownership, delegation, professional responsibility, consent, operational roles. |
| Power | "practical capacity to influence outcomes, decisions, resources, behavior or access." != authority. |
| Legitimacy | whether a claim/interest/decision/exercise of authority "is justified under the applicable legal, institutional, ethical or social framework." |
| Responsibility | "obligation or assigned duty to perform, supervise or manage something." |
| Accountability | "obligation to explain, justify or answer for an action or outcome." Executor may lack accountability (agent example). |
| Disagreement Classification | capability to type disagreements: empirical, causal, semantic, goal, value, preference, authority, legitimacy, resource/priority (nine in prose, seven in the diagram). |
| Consultation | process of obtaining and considering stakeholder input; does not transfer authority. |
| Consent | "affirmative authorization or agreement by an actor with the relevant capacity and rights, under applicable conditions." Silence is not consent. |
| Approval | formal authorization by an actor with decision rights; should record what, by whom, authority, evidence, conditions, duration, limitations. |
| Representation | acting on behalf of a group; must preserve represented group, mandate, scope, authorization source, limitations, whether represented parties were consulted. |
| Non-compensable constraint | cannot be traded for gains elsewhere (e.g. legal obligation vs efficiency). |
| Representation gap | affected groups not consulted, people unable to participate, rep without mandate, conflicts of interest, missing oversight, future users. "an investigation finding, not necessarily proof that a decision is invalid." |

Eight-way item list in 8.6 (Interest, Value, Objective, Requirement, Preference, Constraint, Non-goal, Prohibition) is given by example table only.

### Ch 9 (turn 25)

| Term | Definition |
|---|---|
| Goal | "a desired state or outcome that an actor intends to achieve." Direction, not precise acceptance condition. |
| Objective | "a more explicitly defined desired result that provides direction for evaluation and decision-making." Should specify: what changes, entity/population, scope, measurement/assessment method, target/direction, time horizon, responsible stakeholder. |
| Requirement | "a documented, attributable and sufficiently precise statement of a condition or capability that must be satisfied by a specified subject within a defined context." Origins: stakeholder needs, contracts, laws, policies, standards, safety, architecture, derived behaviour. |
| Constraint | "a condition that restricts the set of acceptable problem formulations, solutions, actions or outcomes." Not necessarily a requirement in the SE sense. |
| Preference | "one option or outcome is favored over another without necessarily making alternatives unacceptable." Influences selection, must not automatically eliminate. |
| Success Criterion | "an observable or assessable condition by which achievement of an objective or satisfaction of a requirement can be judged." Must say how assessed and what evidence accepted. |
| Acceptance Criterion | "a condition that a particular deliverable... must satisfy before it can be accepted by an authorized party." "Acceptance is a decision. Verification evidence informs that decision but does not necessarily make the decision automatically." |
| Non-goal | explicitly not intended by the current activity. Does not establish irrelevance to the wider problem. |
| Prohibition | explicitly disallows an action/condition/outcome. Must not be treated as ordinary preference. |
| Hard Constraint | "must satisfy to be considered admissible under the current problem formulation." Not necessarily immutable; challengeable via process. |
| Soft Constraint | desirable condition that may be violated "subject to an explicit penalty, trade-off or acceptance process." |
| Resource / Structural / Derived constraints | resource: money, time, people, compute, storage, energy, data, space, attention; structural: from environment architecture; derived: discovered by analysis, must cite derivation and evidence. |
| Derived requirement | produced by analysis of higher-level requirements, architecture, hazards, interfaces. Must keep traceability; must not be presented as a stakeholder statement. |
| Verification | "Did we build or perform what was specified?" conformance to defined requirements. |
| Validation | "Does the resulting system, process or outcome actually meet the intended need?" |
| Acceptance | "Has the authorized party formally accepted this result under the applicable decision process?" |
| Requirement Baseline | "explicitly identified, versioned set of requirements accepted for a defined purpose." Supports reproducible evaluation, change control, authorization, conformance, historical reconstruction. |
| ORM (Objective and Requirement Model) | proposed DPSE subsystem model; explicitly "not... Object-Relational Mapping". |
| Waiver / exception | authorized traceable exception to a requirement's application; does not erase the requirement. |
| Pareto-dominated / frontier | standard definitions given (9.8.3). |
| Metric misalignment | metric is "an operational proxy for an objective, not necessarily the objective itself." |

Inconsistencies in definitions (flagged):
- "Requirement" (9.2.3: must be satisfied, attributable) vs 9.6.1 authority classes that include "Preference" and "Hypothesized requirement", and 9.15.3 mandatory status "Mandatory, conditional, preferred, optional". A "preferred/optional requirement" contradicts 9.2.3 and 9.2.5 (preference is not a requirement).
- "Mandatory/hard/soft" taxonomy appears four times with different cuts: Ch8 8.6.3 (8 classes), Ch9 9.6.1 (10 authority classes), 9.7.2/9.7.3 (hard/soft constraint), 9.8.1 (8 objective classes), 9.18.1 (5 constraint-changeability classes). No mapping given between them.
- "Scope" is a boundary type (7.2.6), a requirement attribute (9.15.3 Scope = applicable system/population) and a conflict type (9.12.1). Three senses.
- "Priority" used in 8.5.9 (resource and priority disagreement), 9.6.2 (attribute), 9.16 (prioritization), and Ch7 none; fine, but 9.6.2 vs 9.16.1 differ on what priority is (a dimension vs an output of many dimensions).
- Symbol collisions across the three formal tuples (see Weaknesses).

---

## 3. Normative statements

Ids: `T23-Nx` Ch7, `T24-Nx` Ch8, `T25-Nx` Ch9. The numbered requirement tables carry their own ids (BND-REQ, STK-REQ, OBJ-REQ) and are reproduced in full in section 4 rather than repeated here. Prose statements:

### Turn 23
- T23-N1 (7.1): "DPSE MUST establish and continuously evaluate the boundary within which a problem is understood, investigated and solved."
- T23-N2 (7.1.1): "DPSE MUST NOT equate: 1. What the user mentions. 2. What the organization initially believes is relevant. 3. What is inside the current system boundary. 4. What is inside the authorized scope of intervention. 5. What is causally relevant to the problem. 6. What must be considered when evaluating a solution."
- T23-N3 (7.2.3): "The SoI MUST be identified in relation to the purpose of the investigation. It MUST NOT automatically be equated with the organizational department, software application, physical asset or project that originally reported the problem."
- T23-N4 (7.2.6): "DPSE MUST preserve the distinction between understanding the wider problem and being authorized to intervene in every part of it."
- T23-N5 (7.2.9): "DPSE MUST NOT silently assume that the observation period and the evaluation period are identical."
- T23-N6 (7.3): "DPSE MUST support multiple simultaneous boundaries rather than requiring one universal boundary for an entire problem." Boundaries "must, however, remain traceably related."
- T23-N7 (7.4): "DPSE MUST retain these objects separately. It MUST NOT automatically transform a proposed project into an accepted problem definition."
- T23-N8 (7.5): "For every material entity, condition or influence, DPSE SHOULD establish its relationship to the System-of-Interest."
- T23-N9 (7.5.1): "DPSE SHOULD assess the following independently: Control, Influence, Observability, Authority, Responsibility."
- T23-N10 (7.5.2): "This classification MUST be contextual." (same entity controllable by one org, not another)
- T23-N11 (7.6.1): "DPSE SHOULD identify, where relevant:" twelve stakeholder categories (problem initiators, owners, decision-makers, operators, direct users, beneficiaries, cost/risk bearers, affected third parties, regulators, external providers, experts, people whose interests are not adequately represented).
- T23-N12 (7.6.2): "DPSE SHOULD distinguish" nine stakeholder attributes. "DPSE MUST NOT treat a stakeholder's authority as proof that their interpretation is factually correct." "Authority determines decision rights. It does not automatically establish empirical truth."
- T23-N13 (7.6.3): "DPSE SHOULD make these choices visible rather than presenting them as neutral technical facts."
- T23-N14 (7.7): a System Context Model "SHOULD identify" external entities, interfaces, inputs, outputs, events, dependencies, constraints, trust relationships, ownership relationships, environmental conditions.
- T23-N15 (7.7.1): "DPSE MUST preserve that epistemic distinction." (hypothesised vs verified relationship)
- T23-N16 (7.7.2): "DPSE SHOULD represent ownership separately from dependency."
- T23-N17 (7.8): "DPSE MUST actively look for the following failure classes." (nine, 7.8.1-7.8.9)
- T23-N18 (7.9): "DPSE SHOULD maintain a Boundary Register."
- T23-N19 (7.9.1): "An exclusion MUST NOT be interpreted as proof of irrelevance. DPSE MUST distinguish:" seven exclusion reasons (irrelevant; immaterial to current objective; outside authorized scope; information unavailable; investigation cost disproportionate; temporarily pending clarification; explicit stakeholder decision).
- T23-N20 (7.9.2): "Every material exclusion SHOULD have an explicit condition under which it must be reconsidered."
- T23-N21 (7.10.1): "DPSE SHOULD support:" parent/child problem relationships, shared causes, shared constraints, competing objectives, cross-problem dependencies, conflicting interventions, shared stakeholders, aggregated/distributed consequences.
- T23-N22 (7.10.2): "DPSE MUST NOT assume that decomposing a complex problem into smaller problems makes those problems independent. Decomposition must preserve important interactions."
- T23-N23 (7.10.3): "DPSE SHOULD distinguish: Component system. Parent system. System-of-Systems. Shared infrastructure. Cross-system dependency. Cross-system authority. Cross-system outcome."
- T23-N24 (7.11): "The following methods SHOULD be available": stakeholder mapping, causal analysis, dependency analysis, value-chain analysis (DPSE "SHOULD evaluate whether the proposed boundary captures the relevant end-to-end outcome"), environmental scanning ("must be proportional to the problem and its uncertainty"), counterfactual boundary testing, outside-the-boundary test.
- T23-N25 (7.11.6): "DPSE SHOULD test whether conclusions change when the boundary changes... If the preferred solution changes materially under a plausible alternative boundary, the boundary is decision-sensitive. That sensitivity MUST be surfaced."
- T23-N26 (7.11.7): "DPSE SHOULD repeatedly ask: What must be true outside the current boundary for this problem formulation or proposed solution to remain valid?"
- T23-N27 (7.12): "DPSE SHOULD NOT reduce these dimensions into one arbitrary universal score. A numerical aggregation may conceal a critical omission." System "should expose each dimension, its evidence, its unresolved issues and its relevance."
- T23-N28 (7.12.1): "DPSE must avoid presenting an assessed boundary as a complete representation of reality."
- T23-N29 (7.13): "boundary management MUST be versioned." 7.13.1 "DPSE SHOULD distinguish" ten change types.
- T23-N30 (7.13.2): "DPSE MUST record which downstream artifacts depend on the previous boundary version. Previous versions MUST remain available for audit and reproducibility. A new boundary version MUST NOT silently overwrite the historical basis of an earlier decision."
- T23-N31 (7.14.1): "PUFE SHOULD produce a provisional boundary model in the Problem Dossier."
- T23-N32 (7.14.4): Solution Discovery Engine "MUST NOT assume that the current intervention scope is the complete solution search space."
- T23-N33 (7.14.5): "A candidate solution MUST NOT be declared superior solely because it performs better inside an artificially narrow analytical boundary."
- T23-N34 (7.14.6): "MIL SHOULD select methods according to the type of boundary problem." Registry "should document the applicable problem classes, assumptions, limitations and expected outputs of each method."
- T23-N35 (7.20 conclusion): seven numbered MUSTs restating the above (distinguish boundaries; multiple/overlapping/evolving; represent external dependencies; account for stakeholders incl. those not in request; preserve assumptions, exclusions, justifications, provenance; reassess on change; evaluate against boundaries appropriate to the decision). Closing rule: "A deterministic problem-solving system cannot be reliable if the definition of what it is solving is allowed to remain implicit, static or unchallengeable."

### Turn 24
- T24-N1 (8.1): "DPSE MUST instead represent the plurality of perspectives surrounding a problem, distinguish factual disagreements from value disagreements, and preserve the authority relationships governing decisions."
- T24-N2 (8.1.1): "DPSE MUST be capable of representing" ten items (beliefs, wants, importance, unacceptable outcomes, evidence, align/conflict, who has authority for which decisions, which require consultation/approval/consent, who bears consequences, unresolved disagreements). "DPSE MUST NOT resolve these differences by silently choosing the most powerful, most vocal, most technically knowledgeable or most frequently represented stakeholder." Must distinguish "understanding a stakeholder's position from accepting that position as legitimate, authoritative or correct."
- T24-N3 (8.2.7): "DPSE MUST NOT equate these concepts." (power, authority, legitimate interest)
- T24-N4 (8.3.2): "DPSE SHOULD distinguish direct stakeholders from indirect stakeholders... DPSE MUST NOT assume that indirect means immaterial."
- T24-N5 (8.3.3): "Stakeholder identification SHOULD use multiple discovery paths" (eight listed). "The stakeholder register should remain provisional until material omissions have been investigated."
- T24-N6 (8.4.2): DPSE "MUST preserve the original expression" of stakeholder language; semantic interpretation must preserve negation, qualifiers, conditions, scope, intent, uncertainty, attribution.
- T24-N7 (8.4.3): "DPSE MUST NOT promote it directly into an established fact." (a stakeholder claim). "It should preserve attribution and identify what would be required to verify it."
- T24-N8 (8.5.10): "DPSE SHOULD allow a disagreement to be decomposed into several linked records rather than forcing it into one exclusive category."
- T24-N9 (8.6.1): "DPSE MUST represent the relationship type explicitly." (decomposition, contribution, necessary condition, enabling condition, trade-off, conflict, dependency)
- T24-N10 (8.6.2): "DPSE MUST NOT confuse a preferred means with the underlying objective."
- T24-N11 (8.6.3): "The system must preserve the source and authority of each classification." (legal "must" vs preference "must" differ in source.)
- T24-N12 (8.7): "DPSE SHOULD identify and represent these relationships explicitly." 8.7.1: "DPSE MUST NOT assume that resolving the empirical questions automatically resolves the value conflict."
- T24-N13 (8.7.2): "DPSE SHOULD distinguish: Compensable objectives. Threshold-constrained objectives. Non-compensable obligations. Prohibited outcomes. Unresolved normative constraints." "A candidate that violates a mandatory constraint MUST NOT be made acceptable merely by achieving a sufficiently high score on other objectives."
- T24-N14 (8.7.3): "DPSE SHOULD NOT invent numerical utility functions for stakeholders when no defensible preference or value model exists. It may instead maintain qualitative assessments, ordinal preferences, thresholds or explicitly elicited trade-off judgments."
- T24-N15 (8.7.4): "DPSE SHOULD assess not only aggregate outcomes but also how benefits, costs and risks are distributed across stakeholder groups." Key question: "Who improves, who deteriorates, and who bears the consequences?"
- T24-N16 (8.8.1): "Authority SHOULD be represented as a relationship among" holder, decision/action, resource/domain, jurisdiction, conditions, validity period, delegation chain, limitations.
- T24-N17 (8.8.3): "DPSE MUST separate: Technical assessment. Evidence-based conclusion. Risk acceptance. Authorization. Execution." ("one of the most important controls for preventing governance decisions from being misrepresented as factual validation")
- T24-N18 (8.8.4): "DPSE SHOULD detect" seven authority-conflict situations. "When authority is ambiguous, DPSE MUST NOT invent a decision-maker. It SHOULD mark the decision as requiring governance clarification."
- T24-N19 (8.9): "DPSE MUST distinguish these relationships." (consulted != consented; agreeing != approved; representative != group agreement). 8.9.2: "DPSE MUST NOT treat silence, lack of objection or mere participation as consent unless a valid governing framework explicitly establishes that interpretation." 8.9.4: "It MUST NOT assume that a representative's statement is universally accepted by the represented group."
- T24-N20 (8.10.1): "authorization MUST precede any action that requires prior approval."
- T24-N21 (8.11.2): "DPSE MUST preserve unresolved disagreements." and "SHOULD identify" agreed/disputed/unknown/empirically investigable/normative/governance/trade-off.
- T24-N22 (8.12): "DPSE MAY use prioritization methods to allocate investigation and consultation effort. However, it MUST NOT equate low influence with low relevance or low legitimacy." 8.12.1: ten dimensions "must not be collapsed into a universal stakeholder importance score."
- T24-N23 (8.13): "DPSE MUST represent stakeholder relationships as time-sensitive." "A stakeholder's current position MUST NOT be retroactively substituted for the position they held when a historical decision was made." "an approval granted under an expired delegation MUST NOT be treated as currently valid."
- T24-N24 (8.14.1): PUFE SHOULD do ten things; "PUFE MUST NOT infer formal authority merely from job titles or conversational confidence."
- T24-N25 (8.14.2): "PRT MUST support" ten items (identity+provenance, perspective objects, claims, interests/objectives, values/preferences, authority, representation, disagreement structures, decision records, historical validity).
- T24-N26 (8.14.4): Solution Discovery "MUST NOT silently discard a stakeholder's valid constraint because it makes solution discovery harder."
- T24-N27 (8.14.5): "A mathematically superior candidate is not necessarily a legitimate decision." (rule stated as a principle)
- T24-N28 (8.14.6): "The selection of a method does not eliminate the need for legitimate human judgment."
- T24-N29 (8.20): ten principles: plurality, attribution, disagreement classification, value preservation, authority precision, governance separation (propose/recommend/consult/approve/execute/review/audit), accountability "regardless of which person, service or agent executes them", distributional awareness (SHOULD), epistemic independence ("Authority, seniority and consensus MUST NOT substitute for evidence"), unresolved disagreement.

### Turn 25
- T25-N1 (9.1.1): "DPSE MUST distinguish" ten items: what stakeholders want; why; outcomes desired; mandatory conditions; prohibited; preferred; resources/boundaries constraining; how success recognized; how compliance/achievement demonstrated; who is authorized to accept. "DPSE must preserve the difference between the desired end and the proposed means."
- T25-N2 (9.3): "DPSE MUST support these relationships without forcing every requirement to originate from a goal."
- T25-N3 (9.4.1): "DPSE MUST preserve this distinction." (means are possible interventions, not mandatory requirements)
- T25-N4 (9.4.2): proposed solution "should initially be represented as a candidate mechanism or hypothesis unless the problem context establishes it as a binding constraint or authorized decision." DPSE "should still distinguish the mandate from the underlying objective" and "should not silently decide that the mandate is invalid."
- T25-N5 (9.5.9): "DPSE MUST preserve the original authority and applicable scope of these requirements." (regulatory/contractual)
- T25-N6 (9.5.11): "Derived requirements MUST preserve traceability to their originating rationale. They MUST NOT be presented as direct stakeholder statements."
- T25-N7 (9.6): "The word 'must' alone does not establish the source or strength of a requirement. DPSE MUST distinguish requirement semantics from requirement authority."
- T25-N8 (9.6.2): "DPSE SHOULD maintain independent attributes for: Authority. Mandatory status. Priority. Risk if unsatisfied. Dependency significance. Verification cost. Temporal urgency. A universal single ranking would conceal important distinctions."
- T25-N9 (9.7.2): "DPSE MUST NOT silently relax a hard constraint merely because doing so makes solution generation easier."
- T25-N10 (9.7.6): "Derived constraints MUST identify their derivation and supporting evidence."
- T25-N11 (9.7.7): "DPSE MUST NOT classify it as an immutable hard constraint until its basis has been established or it has been explicitly accepted as binding for the current investigation." (e.g. "We cannot change the ERP.") "This connects directly to Chapter 6."
- T25-N12 (9.8.1): "DPSE SHOULD distinguish: Primary, Secondary, Supporting, Enabling, Threshold, Aspirational, Conflicting objectives, Non-objectives." "These categories describe relationships and roles, not a universal priority hierarchy."
- T25-N13 (9.8.4): "DPSE MUST NOT present a Pareto frontier as a complete decision."
- T25-N14 (9.9): "DPSE MUST distinguish implementation completion from outcome achievement."
- T25-N15 (9.9.4): "DPSE MUST examine whether the selected metric actually measures the intended objective." "DPSE SHOULD preserve the relationship between: Objective. Indicator. Measurement. Interpretation. Success criterion. Decision."
- T25-N16 (9.9.5): "DPSE SHOULD identify situations where optimizing a metric can undermine the underlying objective." "Success criteria should therefore be accompanied by relevant guardrail measures and checks for unintended behavior."
- T25-N17 (9.10.3): "DPSE MUST NOT collapse verification, validation and acceptance into one status."
- T25-N18 (9.11): "DPSE SHOULD evaluate requirement quality before treating requirements as executable contracts." "every material requirement should have an assessment approach."
- T25-N19 (9.11.3): "The exact thresholds and evaluation methods must be established from the problem context rather than invented."
- T25-N20 (9.11.4): "Decomposition must preserve traceability to the original requirement and rationale."
- T25-N21 (9.12): "DPSE MUST evaluate requirement sets collectively, not merely one requirement at a time."
- T25-N22 (9.13.1): "DPSE SHOULD support many-to-many relationships."
- T25-N23 (9.13.3): "DPSE SHOULD identify affected" objectives, constraints, assumptions, candidates, architecture decisions, test cases, validation results, acceptance records. "A changed requirement MUST NOT silently preserve a verification result that depended on its earlier version."
- T25-N24 (9.14.2): "The transformation must preserve the original meaning and authority. A language model may assist with requirement extraction and refinement, but deterministic structural validation and explicit approval must govern promotion into an authoritative baseline."
- T25-N25 (9.15.1/2): ORM "SHOULD support" 18 object types and 17 relationships. 9.15.3: "A requirement that has been proposed but not accepted must not be treated as equivalent to an approved requirement."
- T25-N26 (9.16): "prioritization must not be confused with authority or admissibility. A low-priority legal obligation does not become optional. A high-priority preference does not automatically override a mandatory security constraint." 9.16.1 dimensions "SHOULD remain separately inspectable." 9.16.2: "No method should be treated as universally appropriate. In particular, DPSE MUST NOT apply a numerical prioritization formula to mandatory requirements in a way that allows them to be traded away."
- T25-N27 (9.16.3): "DPSE SHOULD expose these situations instead of hiding them behind one priority ranking."
- T25-N28 (9.17): "DPSE SHOULD evaluate requirement readiness separately from problem readiness." 12 readiness dimensions; 9 readiness states "describe lifecycle status, not a universal quality score."
- T25-N29 (9.18): "DPSE MUST distinguish a legitimate, authorized exception from silently ignoring a requirement." A waiver "SHOULD identify" ten things. "A waiver does not erase the original requirement."
- T25-N30 (9.18.1): "DPSE SHOULD distinguish" five constraint-changeability states.
- T25-N31 (9.25 conclusion): ten principles: ends before means; semantic precision; authority preservation; constraint integrity; objective plurality; measurable success (SHOULD); metric integrity; satisfiability (SHOULD); traceability; independent validation. Closing rule: "A solution is not successful merely because it satisfies the conditions someone wrote down. It is successful only to the extent that it achieves the intended outcomes, respects legitimate obligations, and produces acceptable consequences under the actual problem context."

Note: the chapters never state their own convention for MUST/SHOULD/MAY (no RFC 2119 reference) although they use all three, plus lower-case "must/should/shall". Chapter 9 sample requirements use "shall".

---

## 4. Models

### 4.1 Ch 7: Boundary tuple and register

`B = (E, X, R, T, A, J, V)`

| Symbol | Meaning |
|---|---|
| E | Included entities and conditions |
| X | Excluded entities and conditions |
| R | Relevant relationships across and within boundaries |
| T | Temporal extent |
| A | Authority and control assumptions |
| J | Justification for boundary decisions |
| V | Version and provenance |

Declared "a proposed DPSE abstraction, not an established universal standard."

Boundary types (BND-REQ-002 and Register): problem, system, context, scope, analytical, temporal (and operational is defined in 7.2.10 but absent from the Register type list and from BND-REQ-002).

Boundary Register fields (12): Boundary ID; Boundary type (Problem, system, context, analytical, temporal or scope); Included elements; Excluded elements; Rationale; Evidence; Assumptions; Stakeholders; Dependencies (material boundary-crossing relationships); Re-entry conditions; Owner (responsible authority); Version.

Nesting picture (7.3): Situation contains Context Boundary contains System Boundary (SoI and its internal elements) contains analytical models; Problem Boundary and Scope Boundary sit inside the context box. Caption: "Conceptual illustration, not a claim that all boundaries are geometrically nested. In practice, they may overlap, intersect or have different extents."

Four objects that must stay separate (7.4): Situation, System, Problem, Project/task (the intervention). Example: "Our customer onboarding process takes too long. Build an automated onboarding system."

Entity classification vs SoI (7.5): Internal; External; Boundary-crossing; Unresolved; Contextual.

Influence classification (7.5.2):

| Category | Example |
|---|---|
| Directly controllable | Internal deployment configuration |
| Authorized but indirect | Enterprise security policy |
| Influenceable | Vendor service terms |
| Observable only | Public internet routing |
| Unobservable or poorly observable | Undocumented third-party internals |
| Unresolved | Unknown upstream dependency |

Stakeholder categories 7.6.1 (12): initiators, owners, decision-makers, system operators, direct users, beneficiaries, people bearing costs or risks, affected third parties, regulators and oversight, external service providers, people with expertise, people whose interests are not adequately represented.

Stakeholder attributes 7.6.2 (9): relationship to system; stated objectives; inferred interests; expectations; authority; exposure to consequences; access to evidence; ability to influence the problem; ability to challenge the formulation.

Boundary error classes (7.8.1-9): too narrow; too broad; stakeholder exclusion; temporal truncation; causal truncation; organizational silo; solution-driven boundaries; externality displacement; hidden dependency exclusion. Each has example + consequence.

Exclusion reasons (7.9.1, 7): irrelevant; immaterial to current objective; outside authorized scope; information unavailable; investigation cost disproportionate; temporarily pending clarification; explicit stakeholder decision.

Re-entry condition examples (7.9.2, 7): new evidence of causal relationship; stakeholder reports unrecognized consequence; solution introduces a new dependency; external constraint changes; intervention fails validation criteria; cost/risk exceeds agreed threshold; evaluation horizon changes.

Boundary Adequacy dimensions (7.12, 10): purpose alignment; causal; stakeholder; dependency; temporal; economic; authority; evidence; alternative; change sensitivity. No aggregate score.

Boundary adequacy status machine (7.12.1, states only, no transition table given):

| Status | Meaning |
|---|---|
| Unassessed | No meaningful assessment performed |
| Provisional | Initial boundary exists but has unresolved material issues |
| Conditionally adequate | Adequate for a limited purpose under explicit assumptions |
| Adequate for purpose | No known material boundary defect for the declared purpose |
| Challenged | New evidence or perspective questions the boundary |
| Invalidated | Boundary no longer supports the intended reasoning |
| Superseded | A new boundary version replaces it |

Boundary change types (7.13.1, 10): expansion; contraction; reclassification; temporal extension; temporal reduction; perspective revision; authority revision; purpose revision; invalidation; supersession.

Dependency-aware invalidation chain (7.13.2): Boundary vN -> Context Model -> Assumptions -> Solution Candidates -> Validation Results -> Decision; new evidence -> Boundary vN+1 -> revised chain; B2 "supersedes" B1.

Engine responsibilities (7.14): PUFE (discover boundary, produce provisional boundary model in Dossier); PRT (keep boundary identity/version, in/exclusions, crossings, scope/authority distinctions, assumptions, evidence, alternative boundaries, adequacy assessments, invalidation conditions: "not merely metadata"); Problem Intelligence Engine (causal structure, dependencies, externalities, system vs local objectives, problem interactions, reassessment); Solution Discovery Engine; Validation and Decision Intelligence Engine (total vs local cost, direct vs displaced, short vs lifecycle, stakeholder outcomes, external dependency risk, sensitivity); MIL.

MIL method map (7.14.6): Missing stakeholders -> stakeholder mapping; complex system interactions -> systems thinking; feedback loops -> causal loop analysis; process-wide optimization -> value-chain analysis; hidden technical dependencies -> dependency analysis; conflicting stakeholder perspectives -> boundary critique / SSM; externality detection -> lifecycle and impact analysis; uncertain system context -> scenario analysis.

BND-REQ (verbatim):

| ID | Requirement |
|---|---|
| BND-REQ-001 | DPSE MUST represent problem boundaries explicitly. |
| 002 | MUST distinguish problem, system, context, scope, analytical and temporal boundaries. |
| 003 | MUST support multiple simultaneous boundaries for one problem. |
| 004 | MUST identify the System-of-Interest and its purpose. |
| 005 | MUST preserve the distinction between a problem and a proposed intervention. |
| 006 | MUST preserve explicit inclusions and exclusions. |
| 007 | MUST record the rationale for material boundary decisions. |
| 008 | MUST distinguish external entities from irrelevant entities. |
| 009 | MUST represent material relationships crossing system boundaries. |
| 010 | MUST support unresolved boundary classifications. |
| 011 | MUST support system context models. |
| 012 | MUST represent material external dependencies. |
| 013 | MUST distinguish control, influence, observability, authority and responsibility. |
| 014 | SHOULD identify materially affected stakeholders. |
| 015 | MUST preserve conflicting stakeholder perspectives. |
| 016 | MUST NOT treat stakeholder authority as proof of factual correctness. |
| 017 | SHOULD identify possible omitted stakeholders and externalities. |
| 018 | MUST support nested and interdependent problems. |
| 019 | MUST assess boundary adequacy relative to the declared purpose. |
| 020 | SHOULD evaluate plausible alternative boundaries. |
| 021 | MUST identify material boundary assumptions. |
| 022 | MUST support explicit re-entry conditions for material exclusions. |
| 023 | MUST version boundary changes. |
| 024 | MUST preserve historical boundary versions. |
| 025 | MUST identify downstream artifacts affected by boundary changes. |
| 026 | MUST support dependency-aware invalidation and reassessment. |
| 027 | MUST NOT silently treat a provisional boundary as complete. |
| 028 | SHOULD test whether solution rankings are sensitive to plausible boundary changes. |
| 029 | MUST distinguish local optimization from system-level outcome improvement. |
| 030 | MUST preserve the provenance of material boundary decisions. |

BND-T01..T16 (conformance tests, "Given X, the system Y"): T01 distinguishes problem boundary from SoI boundary; T02 does not treat implementation scope as problem boundary; T03 represents external dependency's influence without classifying it internal; T04 preserves reason for exclusion; T05 can mark membership unresolved; T06 preserves conflicting stakeholder perspectives; T07 can flag omission of external stakeholder; T08 distinguishes observation period from evaluation horizon; T09 can represent displaced cost; T10 represents parent-child and cross-problem relationships; T11 can create new boundary version on hidden dependency; T12 identifies dependent assumptions and artifacts; T13 exposes differences between narrow and broad boundary conclusions; T14 flags boundary-sensitive ranking; T15 identifies exact boundary version a historical decision used; T16 can reopen assessment when re-entry condition met. Note: "These tests verify behavior, not the completeness of the underlying problem understanding."

BND-F01..F16: boundary collapse; premature closure; scope capture (proposed solution determines what counts as problem); stakeholder blindness; dependency blindness; causal truncation; temporal truncation; externality displacement; authority confusion (influence, control, permission conflated); organizational siloing; false completeness; boundary immutability; silent boundary mutation; over-expansion; boundary laundering (exclusion used to conceal consequence); perspective suppression.

BND-OPEN-001..010: discovery without uncontrolled scope expansion; compare competing stakeholder boundaries; can adequacy be tested deterministically and what needs human judgment (003); overlapping non-hierarchical boundaries; when does further boundary investigation cost exceed decision value (005); unknown unknowns; coordination across independently governed orgs; externalities when affected parties cannot participate; propagation through large dependency graphs without needless recomputation; legitimate scope limits vs concealing exclusions.

### 4.2 Ch 8: Perspective, authority, disagreement

`P = (S, R, W, I, O, V, B, E, A, T)`

| Symbol | Meaning |
|---|---|
| S | Stakeholder or representing actor |
| R | Role or context |
| W | Worldview or interpretive framing |
| I | Interests |
| O | Objectives |
| V | Values and preferences |
| B | Beliefs and assumptions |
| E | Supporting and opposing evidence |
| A | Authority and accountability context |
| T | Temporal validity |

Principle: "perspectives must be independently identifiable, versioned and attributable."

`A = (H, D, S, J, C, T, G)`: H authority holder; D decision or action domain; S scope of authority; J jurisdiction or governing context; C conditions and limitations; T validity period; G granting or delegation source.

`U_i(S) = f_i(O, C, V, R)`: stakeholder-i utility of candidate solution S from outcomes, constraints, values, risks. Conceptual only; SHOULD NOT be invented.

Stakeholder classification (8.3.1, 15, non-exclusive): Initiator; Problem owner; Decision authority; System owner; Operator; Direct user; Beneficiary; Cost bearer; Risk bearer; Affected party; Regulator; Subject matter expert; External dependency owner; Representative; Oversight authority. Also seven "not merely participants" categories (affected-not-consulted, consulted-without-authority, authority-without-knowledge, expertise-without-authority, benefit-while-others-bear-cost, delayed consequences, cannot represent themselves).

Stakeholder discovery paths (8): system owners/operators; users/beneficiaries; who bears cost/risk; organizational/legal responsibilities; external dependencies; downstream consequences; groups excluded from the request; who can challenge or appeal.

Statement decomposition (8.4.3) for "The security team is blocking every release.": Original statement; Claim owner; Factual proposition; Evidence needed; Interpretation; Unknown. Preservation list: negation, qualifiers, conditions, scope, intent, uncertainty, attribution.

Disagreement types (8.5): Empirical; Causal (needs causal investigation); Semantic (term meaning, e.g. "production-ready"); Goal; Value; Preference (resolvable by experiment/comparison/negotiation); Authority (verify applicable authority rules); Legitimacy (expose arguments and standards; do not auto-resolve ethical/political judgments); Resource and priority (resource-constrained decision analysis). Diagram collapses to seven branches (Empirical, Causal, Semantic, Goal/objective, Value/preference, Authority/legitimacy, Resource/priority) with a resolution mode each: evidence and verification; causal investigation; concept clarification; objective reconciliation; value trade-off deliberation; governance and authority review; allocation and optimization. "A real disagreement may contain multiple types simultaneously." Note nine in prose vs seven in diagram (preference merged with value; legitimacy merged with authority).

Eight-concept distinction table (8.6) using procurement example: Interest (reduce procurement overhead); Value (transparency); Objective (reduce avg approval time); Requirement (purchases above threshold need authorized approval); Preference (prefer existing ERP); Constraint (implementation budget); Non-goal (replace the ERP); Prohibition (no unauthorized payments).

Goal hierarchy relationship types (8.6.1): decomposition, contribution, necessary condition, enabling condition, trade-off, conflict, dependency. Mermaid example: Organizational Sustainability -> Financial Performance / Operational Reliability / Customer Trust -> subgoals, with "may conflict with" and "supports" dotted edges. "should not be interpreted as a universal objective function."

Hard/soft classification (8.6.3, 8): Mandatory obligation; Hard constraint; Minimum acceptable threshold; Target objective; Soft preference; Aspirational objective; Non-goal; Prohibition.

Compensability classes (8.7.2, 5): compensable objectives; threshold-constrained objectives; non-compensable obligations; prohibited outcomes; unresolved normative constraints.

Value vs factual conflict decomposition (8.7.1, 8 questions for employee-data collection): improves security? how much? legal? proportionate? privacy impacts? less intrusive alternatives? who authorizes? which trade-offs legitimate? Q1-2 empirical, Q3+7 legal/governance, Q4,5,6,8 mixed.

Decision rights (8.8.2, 10): Propose; Recommend; Consult; Approve; Reject; Veto; Execute; Review; Audit; Appeal.

Separated activities (8.8.3, 5): technical assessment; evidence-based conclusion; risk acceptance; authorization; execution.

Authority conflicts to detect (8.8.4, 7): multiple actors claim final authority; decisions outside delegated scope; expired delegations; conflicting approval policies; missing approval authorities; segregation-of-duties violation (decision-maker approving own work); practical power without recognized authority. Rule: when ambiguous do not invent a decision-maker; mark "requiring governance clarification".

Approval record (8.9.3, 7): what is approved; by whom; under which authority; on what evidence; under which conditions; for how long; with what limitations.

Representation record (8.9.4, 6): represented group; mandate; scope; authorization source; known limitations; whether represented parties consulted.

Accountability questions (8.10, 8): initiator; which agent researched; evidence; approver; authorizing policy; executing system; owner of business obligation; who is accountable if policy violated. Chain diagram: Human/Org Initiator -> Policy and Delegation -> Agent/Service Executor -> Authorized Approver -> Authoritative Business System -> Business Outcome; each node dotted to an "Audit and Accountability Record" (initiating context, authority basis, execution record, approval record, transaction result, outcome evidence). Note "approval may occur before or after a proposal depending on the process, but authorization MUST precede any action that requires prior approval".

Perspective relationships (8.11.1, 12): agrees with; partially agrees with; contradicts; refines; extends; depends on; challenges; reframes; is compatible with; is incompatible with; is supported by; is undermined by. "should connect specific claims, objectives and assumptions - not merely entire stakeholders."

Perspective comparison grid (8.11): rows What is happening / Primary cause / Desired outcome / Main value / Preferred intervention / Risk concern across stakeholders A and B.

Stakeholder significance dimensions (8.12.1, 10): degree of impact; exposure to harm; degree of dependency; formal authority; practical influence; knowledge/expertise; legal rights; vulnerability; ability to participate; ability to challenge. No composite.

Representation gaps (8.12.2, 6): affected groups not consulted; people unable to participate; representative without clear mandate; conflicts of interest; missing independent oversight; future users.

Temporal validity items (8.13, 9): identity and affiliation; role history; authority validity periods; delegation history; perspective versions; interest/objective changes; representation changes; consent/approval status changes; historical decision context.

PUFE duties (8.14.1, 10): identify stakeholders from request and context; potential missing/indirect parties; extract stakeholder-specific claims/objectives/concerns; preserve attribution and original language; detect conflicting perspectives; classify disagreement types; identify value conflicts; identify authority and representation questions; generate targeted clarification requests; preserve unresolved issues in the Problem Dossier.

MIL method map (8.14.6): conflicting worldviews -> Soft Systems Methodology; stakeholder identification -> stakeholder analysis; authority and responsibility -> governance and decision-rights analysis; conflicting objectives -> multi-criteria decision analysis; ethical implications -> structured ethical deliberation; organizational incentives -> principal-agent analysis; negotiation/competing interests -> negotiation analysis; distributional impact -> equity and impact assessment; uncertain stakeholder preferences -> preference elicitation and sensitivity analysis.

STK-REQ (36, verbatim, prefix "DPSE" elided where obvious):

| ID | Requirement |
|---|---|
| STK-REQ-001 | MUST support explicit stakeholder representations. |
| 002 | MUST support multiple perspectives per stakeholder. |
| 003 | MUST support shared perspectives across stakeholders. |
| 004 | MUST preserve original stakeholder statements and attribution. |
| 005 | MUST distinguish a stakeholder's statement from an independently verified fact. |
| 006 | MUST represent direct and indirect stakeholders. |
| 007 | SHOULD identify materially affected but unrepresented parties. |
| 008 | MUST support stakeholder role and perspective versioning. |
| 009 | MUST preserve disagreement rather than forcing consensus. |
| 010 | MUST distinguish interests, objectives, values and preferences. |
| 011 | MUST support classification of disagreement types. |
| 012 | MUST distinguish empirical disagreement from normative disagreement. |
| 013 | MUST support causal and semantic disagreement representations. |
| 014 | MUST represent conflicting objectives. |
| 015 | SHOULD identify value conflicts and potential distributional consequences. |
| 016 | MUST distinguish hard obligations from soft preferences. |
| 017 | MUST support non-compensable constraints and prohibited outcomes. |
| 018 | MUST NOT invent stakeholder utility functions or preference weights without defensible evidence or explicit elicitation. |
| 019 | SHOULD identify potential conflicts of interest. |
| 020 | MUST preserve unresolved normative questions. |
| 021 | MUST represent decision authority as scoped and contextual. |
| 022 | MUST distinguish authority from power, expertise, responsibility and accountability. |
| 023 | MUST distinguish proposal, recommendation, consultation, approval and execution. |
| 024 | MUST preserve the source and validity of delegated authority. |
| 025 | MUST detect missing or ambiguous decision authority where material. |
| 026 | MUST NOT infer authority solely from a person's title or seniority. |
| 027 | MUST preserve approval and consent records separately. |
| 028 | SHOULD support representation mandates and their limitations. |
| 029 | MUST associate consequential decisions with their accountable authority. |
| 030 | MUST NOT treat authorization as proof of factual correctness or technical safety. |
| 031 | MUST maintain temporal validity for stakeholder roles and authority relationships. |
| 032 | MUST preserve historical stakeholder positions relevant to previous decisions. |
| 033 | MUST identify affected downstream decisions when material stakeholder information changes. |
| 034 | SHOULD support stakeholder-specific outcome evaluation. |
| 035 | MUST preserve provenance for material stakeholder and authority assertions. |
| 036 | MUST support unresolved stakeholder and authority questions in the Problem Dossier. |

STK-T01..T20 (one line each): T01 multiple perspectives per stakeholder; T02 conflicting statements keep attribution; T03 absolute quantifier preserved; T04 measurement dispute classed potentially empirical; T05 privacy vs efficiency flagged as value conflict; T06 cause dispute creates competing causal hypotheses; T07 ends/means distinction kept; T08 indirect cost-bearing stakeholder representable; T09 influence without authority -> no inferred approval rights; T10 action outside delegated scope rejected; T11 expired delegation not valid; T12 approval keeps authority and object; T13 consultation without approval not recorded as approved; T14 representative's mandate and scope kept; T15 distributional effect exposed; T16 unresolved value conflict not fabricated into consensus; T17 stakeholder position changes keep history; T18 authoritative factual claim still needs evidence; T19 executor vs accountable authority distinct; T20 stakeholder omission recordable as an unresolved problem-understanding gap.

STK-F01..F18: stakeholder omission; perspective collapse; authority bias; power bias; false consensus; attribution loss; value-objective confusion; means-ends confusion; normative-empirical confusion; preference fabrication; authority inflation; representation overreach; consent confusion; accountability displacement; minority suppression; temporal position drift; distributional blindness; governance laundering (approval presented as proof of safety).

STK-OPEN-001..014: discovery of unobservable stakeholders; inconsistent/changing perspectives; legitimate interests vs demands conflicting with rights; elicitation without anchoring; values not expressible as measures; no stakeholder has enough authority; formal authority vs people bearing consequences; validating representation of large groups; conflict-of-interest detection without unsupported allegations; elicit/validate/version utility models; legally authorized but ethically contested decisions; reconcile across organizations; how agents participate without being mistaken for human reps (013); confidentiality vs auditability provenance (014).

### 4.3 Ch 9: Objectives, requirements, constraints, success

Concept table (9.3, software delivery example): Goal = Improve software delivery; Objective = Reduce delivery lead time; Requirement = Every production release must have an auditable change record; Constraint = Cannot replace current source-control platform; Preference = Prefer self-hosted infrastructure; Success criterion = Reduce median lead time by 25%; Acceptance criterion = Demonstrate the target over the agreed observation period; Non-goal = Replace the ERP and HR systems; Prohibition = No production deployment without mandatory authorization.

Flow (9.3 diagram): Stakeholder Needs and Goals -> Objectives -> Requirements; Objectives -> Success Criteria; Constraints and Prohibitions -> Requirements; Preferences -> Candidate Evaluation; Requirements -> Candidate Evaluation; Success Criteria -> Candidate Evaluation -> Acceptance Criteria. Text: "a conceptual flow, not a mandatory one-way derivation. Requirements can originate independently from objectives, including legal and safety obligations. Constraints can be discovered through investigation. Success criteria can also expose missing or incorrectly formulated objectives."

Objective spec fields (9.2.2, 7): what changes; entity/population affected; scope; measurement/assessment method; target or direction; time horizon; responsible stakeholder.

Requirement taxonomy (9.5, 11): stakeholder; business; system; functional; quality (needs context and evaluation method; "'Highly available' is not yet an adequately defined requirement"); interface; data; operational; regulatory and contractual; safety and security; derived.

Requirement authority classes (9.6.1, 10): Legal obligation; Contractual obligation; Safety obligation; Organizational policy; Governance decision; Stakeholder requirement; Derived requirement; Project commitment; Preference; Hypothesized requirement. Accompanied by provenance, jurisdiction, validity, applicable scope.

Independent requirement attributes (9.6.2, 7): authority; mandatory status; priority; risk if unsatisfied; dependency significance; verification cost; temporal urgency.

Constraint categories (9.7.1, 11): Physical; Mathematical; Financial; Temporal; Technical; Resource; Organizational; Legal; Contractual; Security; Environmental. Plus hard, soft, resource, structural, derived (9.7.2-6). Constraint-vs-assumption candidates for "We cannot change the ERP" (6): contractual prohibition; organizational policy; temporary project decision; budget limitation; stakeholder preference; untested assumption.

Objective classes (9.8.1, 8): primary; secondary; supporting; enabling; threshold; aspirational; conflicting; non-objectives. Directions (9.8.2, 7): minimize; maximize; maintain within range; reach threshold; avoid prohibited state; improve relative to baseline; preserve existing property.

Pareto (9.8.3): illustrative scatter chart cost vs reliability, 9 candidates, flagged "conceptual".

Success criterion types (9.9.1, 10): Outcome; Performance; Quality; Reliability; Financial; Security; Compliance; Operational; Stakeholder; Strategic. Baseline/target example (9.9.3): baseline median lead time 90 min -> target 60 min; evaluation period; population (eligible production deployments); exclusions; evidence (deployment event records). Chain to preserve (9.9.4): Objective -> Indicator -> Measurement -> Interpretation -> Success criterion -> Decision.

Goodhart examples (9.9.5): incident count minimized by discouraging reporting; support cost cut by hindering access; deployment frequency up by cutting validation; utilization up by eliminating learning/maintenance time.

Verification/validation/acceptance (9.10) flow: Defined Requirements -> Implemented Solution -> Verification -> Validation Against Intended Need -> Authorized Acceptance; verification fail loops to solution; "need not satisfied" loops to "Revisit Problem / Requirements".

Requirement quality dimensions (9.11.1, 12): necessary; clear; unambiguous; consistent; feasible; verifiable or otherwise assessable; traceable; scoped; attributable; non-duplicative; internally coherent; appropriately prioritized.

Weak requirement example: "The system should be fast, secure and easy to use." five problems listed (no workload/threshold; no threat model; no user population/assessment; qualities may conflict; no authority/provenance).

Decomposition example (9.11.4): "The Factory must execute enterprise processes securely." -> 7 derived: identifiable initiating principal; defined executor identity; authorization per external command; privileged actions scoped; approvals enforced; outcomes auditable; failed actions have recovery.

Conflict types (9.12.1, 9): Logical; Resource; Temporal; Technical; Security; Performance; Organizational; Value; Scope. Constraint example `x+y<=100, x>=60, y>=50` unsatisfiable (110>100) and "a deterministic constraint solver can establish the inconsistency" but "cannot independently determine whether the budget limit should increase."

Traceability graph (9.13.1): Stakeholder Need -> Objective -> Requirement -> Derived Requirement -> Solution Component -> Verification Test -> Validation Evidence -> Acceptance Decision; many-to-many.

Requirement lifecycle (9.13.2, 13 steps): Captured; Classified; Attributed; Analyzed; Clarified; Derived or refined; Reviewed; Accepted for the current baseline; Implemented or addressed; Verified; Validated; Accepted, waived or rejected; Superseded or retired. "challenged or invalidated at any stage."

Automation classes (9.14.1, 6): Deterministically verifiable (schema, arithmetic, policy, state checks); Empirically verifiable (performance, reliability, user behaviour); Simulation-verifiable; Expert-assessed (maintainability, usability, architecture quality); Normatively assessed (fairness, legitimacy, ethics); Authority-dependent (approval, risk acceptance, consent). "A single requirement may need several evaluation methods."

Requirement-to-contract pipeline (9.14.2): Original Statement/Source -> Semantic Classification -> Authority and Provenance Assessment -> Formal Requirement -> Derived Conditions -> Executable or Assessable Contract -> Verification/Assessment -> Evidence and Result -> Authorized Acceptance. Example logical contract `Deploy(x) => AuthorizedApproval(x)` (an "abstract logical statement"; production must define identity, scope, policy version, authorization context, evidence).

ORM object types (9.15.1, 18): Goal; Objective; Requirement; Constraint; Preference; Non-goal; Prohibition; Success criterion; Acceptance criterion; Indicator; Measurement definition; Baseline; Target; Waiver; Exception; Verification method; Validation method; Acceptance decision.

ORM relationships (9.15.2, 17): derived from; supports; contributes to; refines; decomposes into; constrains; conflicts with; satisfies; verifies; validates; measures; accepts; waives; supersedes; depends on; prohibits; requires approval from.

Requirement object (9.15.3, 16 attributes): Requirement ID; Statement (normalized); Original source; Requirement type; Authority class; Mandatory status (Mandatory, conditional, preferred, optional); Priority (relative implementation or decision priority); Scope; Rationale; Derivation; Conditions; Evidence; Assumptions; Verification method; Acceptance authority; Version. Must also represent uncertainty and disputed status.

Prioritization dimensions (9.16.1, 10): Authority; Mandatory status; Strategic contribution; Risk reduction; Dependency significance; Urgency; Cost; Uncertainty; Reversibility; Stakeholder impact. Methods (9.16.2, 7): MoSCoW; weighted scoring; AHP; MCDA; risk-based; dependency-based; Cost of Delay. Feasibility/priority matrix examples (9.16.3, 5 cells).

Requirement readiness (9.17): 12 dimensions: semantic clarity; source attribution; authority validity; scope definition; applicability; consistency; feasibility; verification method; acceptance conditions; traceability; assumption exposure; change sensitivity. 9 states:

| State | Meaning |
|---|---|
| Captured | Original statement exists |
| Understood provisionally | Interpreted, needs confirmation |
| Clarification required | Material ambiguity remains |
| Under analysis | Dependencies and feasibility being examined |
| Conflicted | Inconsistent with another requirement or constraint |
| Ready for baseline | Sufficiently defined and authorized for stated purpose |
| Rejected | Not accepted as applicable or legitimate |
| Superseded | Replaced by newer version |
| Waived | Explicitly excepted by authorized decision |

Waiver record (9.18, 10): affected requirement; reason; requesting party; approving authority; affected scope; duration; risks introduced; compensating controls; expiry/review conditions; supporting evidence.

Constraint changeability states (9.18.1, 5): cannot be changed; changeable with authorization; negotiable; unverified assumption; deliberately fixed for the current investigation.

Engine duties (9.19): PUFE extracts and distinguishes goals/needs/requirements/preferences/proposed solutions/constraints/non-goals and flags missing success criteria and conflicts; PRT keeps versioned requirements with source, authority, relationship; Problem Intelligence checks objectives reflect need, requirements derive from justified objectives, constraints genuine, objectives conflict, success criteria measure intended outcomes; Solution Discovery explores alternative means; Validation and Decision Intelligence evaluates requirement satisfaction, objective achievement, constraint violations, quality trade-offs, stakeholder outcomes, evidence sufficiency, acceptance conditions; MIL picks techniques (elicitation, RE, constraint analysis, objective decomposition, multi-objective optimization, satisfiability checking, V&V, acceptance planning).

OBJ-REQ (36, verbatim):

| ID | Requirement |
|---|---|
| OBJ-REQ-001 | MUST distinguish goals, objectives, requirements, constraints, preferences, non-goals and prohibitions. |
| 002 | MUST distinguish desired outcomes from proposed mechanisms. |
| 003 | MUST preserve the original source and attribution of requirements. |
| 004 | MUST distinguish stakeholder requirements from derived requirements. |
| 005 | MUST preserve the authority and applicability of each material requirement. |
| 006 | MUST distinguish mandatory obligations from preferences. |
| 007 | MUST support quantitative and qualitative objectives. |
| 008 | MUST support multiple objectives and conflicting objectives. |
| 009 | MUST distinguish constraints from assumptions. |
| 010 | MUST distinguish requirement priority from requirement authority. |
| 011 | MUST support hierarchical objective models. |
| 012 | MUST support means-ends relationships. |
| 013 | MUST support hard and soft constraints. |
| 014 | MUST support resource, technical, temporal, legal and organizational constraints. |
| 015 | MUST preserve the provenance of derived constraints. |
| 016 | MUST identify conflicts among objectives, requirements and constraints. |
| 017 | SHOULD support formal satisfiability analysis where requirements can be expressed formally. |
| 018 | MUST distinguish formal satisfiability from overall solution desirability. |
| 019 | MUST NOT silently relax a mandatory constraint. |
| 020 | SHOULD identify negotiable constraints and the authority required to change them. |
| 021 | MUST support explicit success criteria for material objectives. |
| 022 | MUST distinguish objectives from their measurement indicators. |
| 023 | SHOULD preserve measurement baselines, targets and observation periods. |
| 024 | MUST distinguish implementation completion from outcome achievement. |
| 025 | MUST distinguish verification, validation and acceptance. |
| 026 | MUST identify the authority responsible for consequential acceptance decisions. |
| 027 | SHOULD identify potential metric distortion and unintended optimization incentives. |
| 028 | SHOULD evaluate stakeholder-specific and distributional outcomes. |
| 029 | MUST support requirement traceability across the problem-solving lifecycle. |
| 030 | MUST version requirements and requirement baselines. |
| 031 | MUST identify downstream artifacts affected by material requirement changes. |
| 032 | MUST preserve authorized waivers and exceptions without deleting original requirements. |
| 033 | MUST support requirement readiness assessment. |
| 034 | MUST distinguish accepted requirements from proposed or hypothesized requirements. |
| 035 | SHOULD support transformation of sufficiently formalized requirements into executable or assessable contracts. |
| 036 | MUST preserve the distinction between deterministic verification and assessments requiring empirical or human judgment. |

OBJ-T01..T22 (one line each): T01 technology not auto-classed requirement; T02 preference not mandatory; T03 legal obligation keeps authority/applicability; T04 incompatible requirements flagged; T05 unverified constraint retained as assumption; T06 multiple objectives with relationships and conflicts; T07 solution mapped to objectives it targets; T08 qualitative objective gets assessment method; T09 quantitative criterion keeps measurement definition, baseline, target; T10 gameable metric flagged; T11 satisfiable set not auto-declared desirable; T12 unsatisfiable set flagged without relaxing a constraint; T13 derivation traceability; T14 requirement change identifies affected tests and prior validation; T15 waiver keeps original requirement; T16 verification success vs validation failure; T17 approval distinguished from technical verification; T18 unconfirmed requirement not in baseline; T19 no invented numerical utility weight; T20 verification gap identified; T21 expired exception not authorized; T22 distributional difference exposed.

OBJ-F01..F18: means-ends confusion; requirement inflation; authority confusion (strength from wording); constraint laundering; objective collapse; metric substitution; metric gaming; requirement ambiguity; requirement contradiction; false satisfiability; priority-authority confusion; acceptance conflation; requirement drift; traceability loss; waiver laundering; false precision; outcome blindness (project completion = problem resolved); distributional blindness.

OBJ-OPEN-001..012: mandatory vs mistaken convention; reconcile derived requirements from conflicting objectives; unmeasurable objectives; elicit objective weights without false precision; time-varying objectives; detect Goodhart distortion early; prioritize under resource limits; jurisdiction-specific obligations; solvers vs qualitative/normative requirements; success criteria with delayed or unattributable effects; versioning when interpretation changes without wording change (011); when is a requirement specified enough to become an executable contract (012).

---

## 5. Diagrams

| Turn | Section | Type | Shows |
|---|---|---|---|
| 23 | 7.3 | nested box (rendering markup) | Situation > Context > System boundary > analytical models; Problem and Scope boundaries inside context; caption says not geometrically nested |
| 23 | 7.4 | mermaid flowchart | Situation, System, Problem formulation, Proposed intervention, Project scope; project dotted-edge "may reveal incorrect assumptions" to Problem; Problem dotted "may require boundary revision" to System |
| 23 | 7.7.1 | mermaid flowchart | Software delivery system context: Developers, Security/Compliance, IdP, Forgejo, CI/CD, Artifact Registry, Cloud, Ops, Customers around SoI subgraph (Build and Validation, Release Management, Deployment) |
| 23 | 7.10.1 | mermaid flowchart | Nested problem tree "Enterprise Growth Problem" (lead gen, qualification, conversion, retention + leaves) with cross-branch dotted "affects" edges; "not necessarily a strict decomposition tree" |
| 23 | 7.13.2 | mermaid flowchart | Boundary v1 -> Context Model -> Assumptions -> Candidates -> Validation -> Decision; new evidence -> Boundary v2 chain; B2 supersedes B1 |
| 24 | 8.5.10 | mermaid flowchart | Disagreement type -> resolution mode (7 branches) |
| 24 | 8.6.1 | mermaid flowchart | Goal hierarchy (Organizational Sustainability tree) with "may conflict with" and "supports" |
| 24 | 8.10.1 | mermaid flowchart | Accountability chain: initiator -> policy/delegation -> executor -> approver -> authoritative system -> outcome, all dotted to an audit record |
| 24 | progress | box list | seven foundations completed so far |
| 25 | 9.3 | mermaid flowchart | concept relationship flow (needs/goals -> objectives -> requirements/success criteria -> candidate evaluation -> acceptance) |
| 25 | 9.4.1 | mermaid flowchart | means-ends hierarchy for "Improve Service Reliability", leaf nodes as "possible means" |
| 25 | 9.8.3 | scatter chart | illustrative cost vs reliability Pareto candidates (9 points, flagged not empirical) |
| 25 | 9.10 | mermaid flowchart | Requirements -> Solution -> Verification -> Validation -> Acceptance with failure/need-not-satisfied loops |
| 25 | 9.13.1 | mermaid flowchart | traceability chain Need -> Objective -> Requirement -> Derived -> Component -> Test -> Validation Evidence -> Decision |
| 25 | 9.14.2 | mermaid flowchart | requirement-to-contract pipeline (9 boxes, see 4.3) |
| 25 | progress | box list | eight chapters drafted |

All mermaid sources are under 40 lines. The 9.14.2 and 9.10 ones are the most reusable for TaskSpec (see section 11); sources reproduced here:

```mermaid
flowchart TD
    R["Defined Requirements"]
    S["Implemented Solution"]
    V["Verification"]
    N["Validation Against Intended Need"]
    A["Authorized Acceptance"]
    R --> S
    S --> V
    V --> N
    N --> A
    V -. "failure" .-> S
    N -. "need not satisfied" .-> P["Revisit Problem / Requirements"]
    P --> R
```

```mermaid
flowchart TD
    SRC["Original Statement / Source"]
    SEM["Semantic Classification"]
    AUTH["Authority and Provenance Assessment"]
    FORM["Formal Requirement"]
    DER["Derived Conditions"]
    CONTRACT["Executable or Assessable Contract"]
    TEST["Verification / Assessment"]
    RESULT["Evidence and Result"]
    ACCEPT["Authorized Acceptance"]
    SRC --> SEM --> AUTH --> FORM --> DER --> CONTRACT --> TEST --> RESULT --> ACCEPT
```
(second one compacted from the chain of edges the source lists one by one.)

---

## 6. Methods and techniques

| Method | Role in text | Stage |
|---|---|---|
| Boundary critique (Ulrich CSH lineage, Midgley) | ask who decides relevance, whose interests in/out, who benefits/bears cost; "boundaries can encode power relationships" (7.6.3) | PUFE boundary discovery |
| Soft Systems Methodology (Checkland) | conflicting worldviews, human activity systems (7.14.6, 8.14.6) | MIL pick |
| Systems thinking, causal loop analysis | feedback loops and complex interactions (7.14.6) | MIL |
| Stakeholder mapping / analysis | discover missing perspectives, not just list (7.11.1, 8.3.3) | PUFE |
| Causal analysis | find relevant causes outside the boundary (7.11.2) | Problem Intelligence |
| Dependency analysis | technical, organizational, resource, regulatory, data, human, economic dependencies (7.11.3) | Problem Intelligence |
| Value-chain analysis | end-to-end outcome capture (7.11.4) | business problems |
| Environmental scanning | market, regulatory, vendor, technology, economic, competitor, societal (7.11.5); proportional to uncertainty | context |
| Counterfactual boundary testing | re-run conclusions under alternative boundaries; flag decision-sensitivity (7.11.6) | Validation |
| Outside-the-boundary test | "What must be true outside the current boundary..." (7.11.7) | continuous |
| Lifecycle and impact analysis; scenario analysis | externality detection; uncertain context (7.14.6) | MIL |
| Influence-interest / power-interest grids | allowed only to allocate effort; may silence minorities (8.12) | stakeholder engagement |
| MCDA; Keeney-Raiffa multi-objective analysis | conflicting objectives (8.14.6, 9.16.2) | Validation and decision |
| Governance and decision-rights analysis | authority questions (8.14.6) | governance |
| Structured ethical deliberation; principal-agent analysis; negotiation analysis; equity and impact assessment; preference elicitation and sensitivity analysis | named in 8.14.6 | MIL |
| Pareto analysis | eliminate dominated candidates; "does not select the winner" (9.8.3-4) | Validation |
| MoSCoW; weighted scoring; AHP; risk-based; dependency-based; Cost of Delay | prioritization options, none universal (9.16.2) | requirement prioritization |
| Constraint satisfaction / solver | detect unsatisfiable formal requirement sets (9.12.2) | Problem Intelligence |
| Verification / validation / acceptance (ISO 15288, 29148) | three separate gates (9.10) | lifecycle |
| Requirement baselines and traceability graph | reproducibility and change control (9.13) | lifecycle |
| Goodhart-aware guardrail metrics | guardrails with every success criterion (9.9.5) | success-criteria design |
| EARS / STE / controlled language | not mentioned in these chapters | n/a |

---

## 7. Decisions and rejected alternatives

Settled (as drafted; none is a user decision in these turns, the user only said "next"):

| Decision | Chapter |
|---|---|
| Multiple simultaneous, versioned boundaries; no universal boundary | 7.3 |
| Boundary adequacy gets per-dimension statuses, no aggregated score | 7.12 |
| Exclusions carry typed reasons and re-entry conditions | 7.9 |
| Boundary versions append-only; dependency-aware invalidation | 7.13 |
| Stakeholder != perspective; perspectives versioned and attributed | 8.4 |
| Nine-way disagreement typing; disagreements linked not forced into one type | 8.5 |
| Authority scoped (tuple A), distinct from power, expertise, evidence | 8.8 |
| Non-compensable constraints cannot be bought off by score | 8.7.2 |
| No invented stakeholder utility or weights | 8.7.3, STK-REQ-018 |
| Ends vs means separated; proposed technology is a hypothesis unless a mandate with provenance | 9.4 |
| Requirement authority is separate from "must" wording and from priority | 9.6 |
| Verification, validation, acceptance are three statuses | 9.10 |
| Waiver preserves original requirement | 9.18 |
| Requirements become executable contracts only after formalization; LLM may assist, deterministic structural validation + explicit approval promote into baseline | 9.14.2 |

Explicitly rejected or ruled out:
- A single universal boundary (7.3), a single boundary-adequacy score (7.12), a single stakeholder importance score (8.12.1), a single universal priority ranking (9.6.2), one objective function (8.6.1, 9.8), numeric utility without elicitation (8.7.3), Pareto frontier as a complete decision (9.8.4), consent from silence (8.9.2), one perspective per stakeholder (8.4), inferring authority from title or seniority (STK-REQ-026), treating authority/approval as proof of correctness or safety (8.8.3, STK-REQ-030), forcing consensus (8.11.2), treating a stakeholder claim as fact (8.4.3), treating "must" as proof of strength (9.6), applying a numeric formula that lets mandatory requirements be traded away (9.16.2), silently relaxing hard constraints (9.7.2), treating "We cannot change the ERP" as immutable before its basis is established (9.7.7), collapsing V/V/A (9.10.3).
- Not rejected but deferred: whether adequacy has deterministic tests (BND-OPEN-003), whether specificity suffices for contract (OBJ-OPEN-012).

---

## 8. Open questions the text raises

All listed above by id: BND-OPEN-001..010, STK-OPEN-001..014, OBJ-OPEN-001..012 (36 total). The ones that bear most on TaskSpec: BND-OPEN-003 (deterministic tests for adequacy), BND-OPEN-005 (cost of further investigation vs decision value), OBJ-OPEN-004 (weights without false precision), OBJ-OPEN-007 (priority under resource limits), OBJ-OPEN-012 (when is a requirement specified enough to be an executable contract), OBJ-OPEN-001 (mandatory vs mistaken convention), STK-OPEN-013 (agents vs human representatives).

---

## 9. External claims needing verification

All from memory of the text; none checked here.

| Where | Claim |
|---|---|
| T23 7.18 | von Bertalanffy, General System Theory (1968); Checkland, Systems Thinking, Systems Practice (1981); Rittel and Webber, Dilemmas in a General Theory of Planning (1973); Ackoff, Redesigning the Future (1974); Midgley, Systemic Intervention (2000); Meadows, Thinking in Systems (2008); ISO/IEC/IEEE 15288 and 29148 |
| T23 7.6.3 | boundary critique is "associated with systems thinking and critical systems heuristics" (CSH is Ulrich's; chapter does not cite Ulrich) |
| T24 8.18 | Freeman 1984 and 2010; Sen, The Idea of Justice (2009); Rawls, A Theory of Justice (1971); Keeney and Raiffa (1976); Allison and Zelikow, Essence of Decision (1971, 2nd ed 1999); ISO 37000; ISO/IEC 38500; ISO/IEC/IEEE 15288 |
| T25 9.23 | ISO 29148, 15288; Dijkstra, A Discipline of Programming (1976); Keeney-Raiffa; Saaty AHP (1980); Brooks, Mythical Man-Month (1975, 1995); Knuth TAOCP; Goodhart; Strathern, Improving Ratings (1997) |
| T25 9.9.5 | "When a measure becomes a target, it can cease to be a good measure." is presented as Goodhart's Law; this wording is Strathern's paraphrase [inference from background knowledge], Goodhart's original was about monetary policy statistical regularities |
| T25 9.12.2 | x+y<=100, x>=60, y>=50 unsatisfiable: arithmetic checks (110>100) |
| numbers | No performance figures or benchmark claims appear in these chapters. The only numbers are illustrative: "25%" lead-time cut, "90 -> 60 minutes", "99.9%" availability, "ten minutes" deployment, Pareto data points flagged non-empirical |

---

## 10. Weaknesses

1. **Requirement catalogue without mechanism (all three).** 102 requirement rows, 58 tests, 52 failure modes across three chapters. Statements like BND-T01 "the system distinguishes the problem boundary from the System-of-Interest boundary" have no input format, no output, no oracle. They cannot be run. Turn 23 7.16 admits "These tests verify behavior, not the completeness of the underlying problem understanding." The title claims determinism; BND-OPEN-003 asks whether adequacy can be tested deterministically at all, so the chapter that matters most for determinism concedes it does not know.
2. **Only one determinism mechanism, and it is a sentence.** 9.14.2: LLM may extract requirements, "deterministic structural validation and explicit approval must govern promotion." No description of what the structural validation checks, what its schema is, or what "formalized enough" means (OBJ-OPEN-012). Compare 9.14: the logical contract `Deploy(x) => AuthorizedApproval(x)` is a one-line implication with the real work (identity, policy version, evidence) deferred.
3. **Taxonomy sprawl and overlap.** Four-plus cuts of "how binding is this" (Ch8 8.6.3, Ch9 9.6.1, 9.7.2/.3, 9.8.1, 9.18.1) with no mapping table. "Preference" is both a non-requirement (9.2.5) and a requirement authority class (9.6.1); "Mandatory status" has values "preferred, optional" (9.15.3) that contradict 9.2.3's requirement definition. A reader cannot tell which axis a validator would check.
4. **Symbol collisions across the formal tuples.** `B=(E,X,R,T,A,J,V)`, `P=(S,R,W,I,O,V,B,E,A,T)`, `A=(H,D,S,J,C,T,G)`, `U_i(S)=f_i(O,C,V,R)`: S is stakeholder in P, scope in A, candidate solution in U; R is relationships in B, role in P, risks in U; V is version in B, values in P and U; A is authority assumptions in B, accountability context in P, and the whole authority tuple; T is temporal extent in B and validity in P and A; B is the boundary and also "beliefs and assumptions" in P. These are "proposed logical" forms never used in an algorithm, so the collisions are cosmetic now but a trap later.
5. **Unbounded scope.** Ch 8 pulls in ethics, justice, power, minority rights, consent law (Rawls, Sen). Ch 7 requires counterfactual re-runs under alternative boundaries (BND-REQ-020/028, 7.11.6) with no cost bound (BND-OPEN-005 admits it). No chapter defines a minimum viable subset, an effort cap, or a size limit for a Problem Dossier. A 12-field register, 10 adequacy dimensions, 16 tests and 16 failure modes per boundary cannot be applied to every small problem. Tension with TaskSpec ticket 02 (size is the strongest predictor of delegate failure).
6. **MUST/SHOULD used without a stated convention.** The chapters never cite RFC 2119, mix "must", "shall", "MUST", "should", "SHOULD", "MAY" (8.12 only), and use MUST for properties that cannot be verified ("MUST preserve provenance", "MUST NOT silently..."). TaskSpec ticket 29 found RFC 2119 words other than MUST/MUST NOT unverifiable. Here "silently" appears in 11+ MUST NOTs ("silently relax", "silently overwrite", "silently choosing", "silently assume"): no mechanism can detect silence, only a diff.
7. **"Adequate for purpose" is unfalsifiable as defined** (7.12.1: "No known material boundary defect"): unknowns never block it. Same for "provisional until material omissions have been investigated" (8.3.3) with no stopping rule.
8. **Statuses without transitions.** 7.12.1 (7 states), 9.13.2 (13-step lifecycle), 9.17.2 (9 states) are lists; no transition table, no guard conditions, no owner of each transition. The 13-step lifecycle and the 9-state readiness list overlap (Captured appears in both) and are not reconciled. Compare TaskSpec's open "Task state and history."
9. **Disagreement taxonomy inconsistent with its own diagram.** Nine types in 8.5.1-9 but seven nodes in 8.5.10 (preference folded into value; legitimacy into authority; STK-T04..T06 test only three).
10. **Citation padding and duplicates.** Ch 9 lists Dijkstra twice (items 3, 4, one a non-citation "and formal methods research traditions"), Saaty twice (6, 7), Knuth and Brooks with thin relevance; Ch 8 splits Freeman into two entities (items 4, 5). Items 4 and 7 in Ch 9 cite no specific work. Padding weakens the claim that the sources "inform the design."
11. **Priority vs risk terminology conflicts with itself.** 9.6.2 lists "Risk if unsatisfied" as an independent attribute; 9.16.1 lists "Risk reduction" as a prioritization dimension next to "Reversibility". Both treat risk as a ranking input, while 8.7.2/9.16.2 say mandatory items must not be rank-tradeable. How a risk-driven priority avoids trading away a mandatory obligation is not stated.
12. **Weighted scoring and AHP listed (9.16.2) while OBJ-REQ and OBJ-F16 forbid invented weights.** AHP derives weights from elicited pairwise judgments, which is allowed, but the chapter does not say so and does not say how elicitation is validated (OBJ-OPEN-004).
13. **Ch 8 preview vs Ch 9 content.** Turn 24's Ch 9 preview promises: "Requirement volatility and change management", "Feasibility, satisfiability and requirement consistency", "How requirements become executable validation contracts". Ch 9 delivers all three but "requirement volatility" is only traceability/baselines; no volatility measure. Minor.
14. **Operational boundary dropped.** 7.2.10 defines it; BND-REQ-002 and the Register type list omit it.
15. **No worked end-to-end example.** Every example is a one-line illustration (software delivery, procurement, monitoring). Nothing shows a Problem Dossier fragment with real field values, so none of the tuples/objects has been exercised.

---

## 11. Mapping to the TaskSpec effort

Sources read: `map.md`, `GLOSSARY.md`, tickets 09, 17, 31. Ticket numbers: 01 what is a Task, 02 what a TaskSpec states, 04 Task-level tests, 07 vocabulary, 08 hierarchy, 09 impact/risk/priority, 14 why delegates failed, 17 priority models, 29 RFC 2119, 30 level set, 31 grounding impact.

### 11.1 Outcome, tests, Gate vs objectives, success criteria, requirements

| DPSE concept (Ch 9) | TaskSpec counterpart | Relation |
|---|---|---|
| Goal / Objective | Goal level of the hierarchy (ticket 08, 30: every level carries a spec, only a Task is dispatched) | SUPPORTS. A Task's `parent` "claims the outcome is needed" (GLOSSARY Parent); Ch 9's Goal -> Objective -> Requirement -> Success criterion chain is a decomposition TaskSpec could borrow for the non-Task WorkItem subtypes. |
| Requirement (9.2.3, attributable, precise, satisfied by a subject) | **Task-level test** + MUST clauses in controlled slots (ticket 04, 07) | SUPPORTS the "precise and attributable" bar. EXTENDS: DPSE keeps the source and authority class per requirement; TaskSpec only has `parent` for attribution. No field says "this MUST comes from a legal/policy/derived/preference source". |
| Success criterion (observable/assessable, baseline + target + window + population + exclusions + evidence) | **Task-level test** that "fails at the Base" (ticket 02, Base) | SUPPORTS. Ch 9.9.3's baseline is TaskSpec's Base; the test is the target. EXTENDS: DPSE adds measurement window, population, exclusions, evidence source: only needed for non-code outcome tasks where "done" is a metric over time (sales/marketing, ops runbook). |
| Acceptance criterion / Acceptance (a decision by an authorized party) | **Gate** ("decides whether a Task is done") | **CHALLENGES.** GLOSSARY defines the Gate as the thing that decides done. Ch 9.10.3 and OBJ-REQ-025: verification, validation and acceptance MUST NOT collapse into one status. TaskSpec's Gate is pure verification (conformance to spec tests). It is not validation (did the parent's need get met) nor acceptance (an authorized party decided). The delegation design may be defensible: the user approves the spec before dispatch, so Gate-pass = pre-authorized acceptance. But that is nowhere stated, and "Task state and history" (map, not yet specified) should record `verified` and `accepted` separately. |
| Validation ("meets the intended need") | **No counterpart.** Closest: ticket 04 "Task-level test, not a code test: a unit test can pass while the Task-level test fails" and ticket 01 "smallest independently verifiable complete outcome carrying its own value". | EXTENDS/GAP. At Task scale, validation is arguably the parent's job. But no TaskSpec level checks "children all passed, parent's outcome achieved" except "required derived from parent's tests" (ticket 17 step 1). Recommend an explicit parent-level outcome check, because Ch 9's OBJ-F17 "outcome blindness" is exactly the map's own finding that effort share measures effort and calls it progress. |
| Implementation completion vs outcome achievement (OBJ-REQ-024) | map note: "effort share ... is explicitly not progress" (ticket 08) | **STRONGLY SUPPORTS.** Ch 9 gives the name and the principle. |
| Verification automation classes (9.14.1: deterministic, empirical, simulation, expert, normative, authority-dependent) | Gate requirement: "fail at the Base, pass with a reference solution, fail against a stub, run inside executor's sandbox" | EXTENDS. The Gate rules assume the deterministic class. The three non-code subtypes (ops runbook, sales/marketing, personal admin) will land in empirical/expert/authority-dependent classes. The validator needs a `gate_class` or an explicit "non-deterministic Gate: declared as human-judged" state, rather than pretending every Gate is a reproducible script. |
| Means-ends (9.4) | Outcome sentence vs Assets and Boundary (ticket 02) | EXTENDS. Assets name *what* changes (a means); outcome and tests state the end. When Claude drafts a TaskSpec "from the user's intent" (map Notes), a means can be baked into Assets/outcome (OBJ-F01, BND-F03 "scope capture"). Worth a validator rule: tests must be stated on observable outcomes, not on the chosen mechanism. [inference] |
| Requirement quality dimensions (9.11.1: clear, unambiguous, consistent, verifiable, traceable, scoped, attributable, non-duplicative...) | validator checks: closed schema, register lookup, clause templates, size Limits, fails-at-base (tickets 02, 07, 15, 20) | SUPPORTS. TaskSpec is a concrete, stricter instance (STE/EARS grammar check). `non-duplicative` and `consistent` map to the `duplicates` edge and a sibling-conflict check, which TaskSpec has not specified [inference]. |
| Collective satisfiability (9.12) | validator checks one spec in isolation (Destination in map) | EXTENDS. Ch 9 says requirement sets must be checked collectively. For TaskSpec: sibling Tasks with overlapping write scope, or tests that contradict each other under one parent. Not in any ticket. |
| Baseline (9.13.4), no silent preservation of verification (9.13.3) | TaskSpec "id+hash", Register version recorded, spec "revisable while Task endures" (GLOSSARY TaskSpec, Register) | SUPPORTS. The hash is the baseline identity. EXTENDS: a Run's `passed` must be bound to the spec hash it ran against, and a revised spec invalidates earlier passes. Not stated in the glossary. [inference] |
| Waiver (9.18) | none | GAP/EXTENDS. TaskSpec has no way to say "this test is waived by X until Y". Under "tests must fail at Base" a waived test is a state that currently has no home. |
| Non-goal, Prohibition (9.2.8-9) | write scope with default-deny (ticket 29 "MAY unnecessary under default-deny"), `Boundary` | PARTIAL. Default-deny covers Prohibition for scope. No Non-goal field to stop executor drift on read-side. |
| Constraints: hard vs soft; preference (9.7, 9.2.5) | ticket 29 dropped SHOULD/MAY; Limits are hard; no preference slot | TENSION. TaskSpec deliberately drops soft obligations so every clause is verifiable. That is right for a leaf Task given to a cheap executor. At WorkItem levels above (Goal, Sprint) preferences and soft constraints exist in real life and have no field. Decide explicitly that they live in the parent's prose or in references, not in Task specs. |
| Requirement authority classes (9.6.1) | Register entries "who settled it" (ticket 07) | EXTENDS. Register tracks who settled a *term*, not who imposed a *requirement*. For company work, an obligation from a client contract, law or policy vs a user preference is exactly what ticket 31's M5 "external obligation" ground needs. |
| Constraint vs assumption (9.7.7) | `grounding: none`, "unscored" state (tickets 17, 31) | SUPPORTS the philosophy: a claim whose basis is not established is held in a named non-answer state, never a middle value. |
| ORM object list (18 types) and 17 relationships | TaskSpec WorkItem types (ticket 30) and four edges + open `member-of` (ticket 08) | EXTENDS. Missing from TaskSpec's edge set and worth considering: `conflicts-with`, `constrains`, `contributes-to` (vs necessary), `verifies/validates/satisfies` (test -> outcome), `waives`, `requires approval from`. Most are not needed for a leaf Task; `conflicts-with` and `requires approval from` are likely. |

### 11.2 Impact, risk, priority (tickets 09, 17, 31)

Settled TaskSpec positions: two authored scores (impact, risk) and a deadline date; impact grounded in observable metrics (M1-M6, max not sum); impact inherits as a ceiling `min(authored, ceiling)` times 0/1 criticality; risk local, never raises rank, sets token allowance; priority = tier from a lookup (effective impact x deadline class), P0-P4, queue position by earliest deadline then unblocked size; ordinal arithmetic forbidden; agents never author a tier; `grounding: none` gets a fixed appetite.

| Ch 7-9 statement | Effect on ticket 09/17/31 |
|---|---|
| 9.6.2 / 9.16.1: independent attributes, no single ranking; "Authority is not priority" | **SUPPORTS ticket 17** (no priority score, tier + queue position with basis shown). Same conclusion reached independently. |
| 9.16.2 "MUST NOT apply a numerical prioritization formula to mandatory requirements in a way that allows them to be traded away"; OBJ-F11 priority-authority confusion; 9.16 "A low-priority legal obligation does not become optional." | **SUPPORTS ticket 17's ban on arithmetic**, but **EXPOSES A GAP**: 17/31 can rank a mandatory obligation low if its deadline is far (M5 gives impact, but tier = f(impact, deadline), so an obligation due in a year may sit in a low tier). Nothing in TaskSpec marks "must be done, only when is negotiable" versus "drop if appetite runs out" (`grounding: none`). The ticket 31 appetite mechanism ("ships inside budget or is dropped") must not apply to obligation-grounded work. Recommend a `mandatory` / authority flag orthogonal to tier: tier orders it, it cannot be dropped by appetite, only waived by an authority. [inference] |
| 9.3: "Requirements can originate independently from objectives, including legal and safety obligations... without forcing every requirement to originate from a goal." | **CONFLICTS with ticket 09 rule 3** (impact inherits downward as a ceiling): an obligation-driven Task nested under a low-impact parent would be clamped by `min(authored, ceiling)` although its own M5 ground is high. Ticket 30's "permitted roots" and the open `member-of` amendment on ticket 08 are the right place: let an obligation Task have its own root or a second `member-of` parent. Ch 9's many-to-many traceability (9.13.1) also argues against single-parent rigidity for *derived* work, though TaskSpec's "exactly one named parent" is a defensible Task-level simplification. |
| 9.6.2 lists "risk if unsatisfied" and 9.16.1 lists "risk reduction" as ranking inputs | **TERMINOLOGY CLASH, not a real contradiction.** DPSE "risk if unsatisfied" = consequence of not doing it = TaskSpec **impact** (M3 exposure, M4 incident). DPSE "reversibility" (9.16.1) = TaskSpec **risk** (ticket 31: reversibility belongs to risk). Ticket 17 rule 5: risk never raises rank. If the user reads DPSE and TaskSpec together, the same word means two things. Fix by naming: keep TaskSpec risk = likelihood/cost of the *work* going wrong; use "consequence of omission" for the DPSE sense and record it as impact. |
| 9.16.1 "Cost", "Uncertainty", "Verification cost", "Dependency significance", "Urgency" | Maps to: Cost -> size/tokens, not a priority input (ticket 08, 17); Dependency significance -> M6 derived unblocking; Urgency -> deadline date; Uncertainty -> not in TaskSpec. **EXTENDS**: Uncertainty (how well the requirement is understood) is carried in DPSE readiness states; TaskSpec has none. Candidate for the "unscored/ungroundable" family. |
| 8.7.3 + STK-REQ-018: no invented utilities or preference weights; 9.20 OBJ-T19; OBJ-F16 false precision | **STRONGLY SUPPORTS ticket 31** rejection of free-scale value scores, confidence multipliers, agent-authored impact tiers, and "the irreducible judgement authored by the principal only". Ch 8/9 supplies the principled name: preference fabrication (STK-F10). |
| 8.8.3: authority is not evidence; STK-REQ-030 authorization != factual correctness | **SUPPORTS** 31's split: an agent may fetch evidence, may not author the tier; the principal's authority sets weights but does not make a metric true. Also maps to ticket 02/14: the Gate is written by the author, never by the executor (segregation of duties, 8.8.4). |
| 8.12.1: stakeholder significance dimensions must not collapse | **SUPPORTS** no-score outcome (17). |
| 9.9.5 Goodhart / guardrails; OBJ-REQ-027 | **EXTENDS ticket 31's seven drift checks and rejection of "effort or token spend as proxy for value"**. Chapter adds: pair every success criterion with a guardrail measure. TaskSpec's tests have no guardrail/non-regression concept except write scope [inference]. M2 "time recovered" and M4 "incident evidence" are both gameable (suppress incident reporting, 9.9.5 example): ticket 31's monthly blind-rank drift check is the right counter; add "incident reporting rate" as a guardrail to M4. |
| 9.8.3-4 Pareto does not pick the winner; non-compensable obligations | **SUPPORTS** 17: "tiers plus lexicographic keys, not a score." Lexicographic order is a deliberate non-compensatory rule. Ch 8.7.2's compensability classes (compensable, threshold-constrained, non-compensable, prohibited) is a cleaner statement of why lexicographic is right than 17 gives. Could cite. |
| 9.16.2 lists WSJF-like "Cost of Delay", AHP, weighted scoring, MoSCoW as options | **CONTRADICTS the settled position in 17** if taken as recommendations: 17 forbids arithmetic on ordinal scores, including weighted scoring and AHP-style aggregation of ordinal inputs. Ch 9 itself says no method is universal and bans formulas over mandatory items, but still lists them. Treat as unverified prior art; 17's research (Cox 2008) overrides. |
| 9.6.2 "Dependency significance" and 9.13 graph | **SUPPORTS** M6 derived unblocking and the `blocks` edge. |
| 7.11.6 / BND-REQ-028 sensitivity to alternative boundary; 7.12 no single score | **EXTENDS** ticket 17: tier output could carry a "decision-sensitive" flag if the tier changes under a different ceiling or grounding. 17 already shows "which inherited input decided it". Natural. |

Will the chapters change the decisions in tickets 09, 17, 31? Summary:
1. **Add** a mandatory/obligation attribute orthogonal to tier, and exempt it from appetite-drop (gap, not a contradiction of the written decision).
2. **Revisit** the single-parent ceiling for obligation-derived Tasks (conflict with rule 3 of ticket 09, resolvable through ticket 08 `member-of` and ticket 30 roots).
3. **Rename** to avoid the risk/impact word collision with the DPSE vocabulary.
4. **Add** a guardrail or non-regression concept next to grounding.
5. **No change** to: no-arithmetic rule, tier + queue output, no agent-authored tier, `grounding: none` appetite, max-not-sum.

### 11.3 Boundary, stakeholders, authority

| DPSE | TaskSpec | Relation |
|---|---|---|
| Scope Boundary ("what we are authorized or expected to address") | **Boundary: write scope** (GLOSSARY) | SUPPORTS: same idea, narrowest form. |
| Context Boundary (what must be considered to understand) | **Boundary: read scope** | SUPPORTS. |
| Problem / System / Analytical / Temporal / Operational boundaries | none | GAP by design: these are Problem-Dossier concepts, above the Task. |
| BND-REQ-005 / 7.4: problem != project; never turn a requested project into an accepted problem | Task = smallest verifiable outcome with a parent that "claims it is needed" (ticket 01) | SUPPORTS. The parent holds the problem; the Task holds the intervention. Ticket 08's `parent` is the place to record the problem. |
| Re-entry conditions for exclusions (7.9.2), reason codes for exclusion (7.9.1) | write scope default-deny; no exclusion rationale | EXTENDS. Typed reasons for exclusion would help the "no Run broke scope" finding stay true when scope was drawn wrongly; "scope too narrow" is a documented failure (BND-F03, 7.8.1). |
| Boundary versioned append-only, downstream artifacts recorded (7.13.2, BND-REQ-023..026) | spec hash, revision history, Register append-only (ticket 07) | SUPPORTS. The same pattern. Dependency-aware invalidation: a changed parent outcome invalidates children's passes. Not yet specified in TaskSpec. |
| Control / influence / observability / authority / responsibility (7.5.1) | Asset write scope, `references` read-only | PARTIAL. TaskSpec only needs "can the executor change it". Observe-only and authority are not modelled. |
| Stakeholder / authority tuples, decision rights (8.8.2), approval record (8.9.3), accountability chain (8.10) | `human-needs` optional field (ticket 02); ERP assignee and dots-task; "the user approves" (map) | EXTENDS. TaskSpec has no named accountable owner, no approver record, no delegation expiry. For company work through the ERP link that may live in the ERP, but a Task executed by an agent should record the principal who authorized it (STK-F14 accountability displacement). |
| Authority is scoped, time-bound (8.8.1, 8.13) | none | EXTENDS: relevant when TaskSpecs are authored by Claude under delegated user authority (ticket map note: "Claude drafts... the user approves"). |
| Authorization MUST precede action requiring approval (8.10.1) | dispatch only after the user approves the spec | SUPPORTS. |

### 11.4 Concepts TaskSpec lacks entirely (candidates, not recommendations)

1. Separate `verified` / `validated` / `accepted` statuses (OBJ-REQ-025).
2. Authority class per obligation clause; mandatory flag orthogonal to priority.
3. Waiver / exception record with expiry.
4. Guardrail measures paired with a success criterion.
5. Gate class by verification kind (deterministic vs empirical vs expert vs authority).
6. Collective consistency check across siblings (conflicting tests, overlapping write scope).
7. Requirement readiness states (9.17.2: Captured, Understood provisionally, Clarification required, Under analysis, Conflicted, Ready for baseline, Rejected, Superseded, Waived) as an input to the unspecified "Task state and history" ticket. Mapping sketch [inference]: Captured/Understood provisionally/Clarification required = draft before validator pass; Ready for baseline = validated spec; Waived/Superseded/Rejected = terminal.
8. Non-goal field.
9. Provenance of "why this clause exists" (rationale) separate from parent.
10. Typed exclusion reasons and re-entry conditions.

### 11.5 What to import, in one line each

- Import wholesale: verification vs validation vs acceptance split; implementation completion vs outcome achievement; ends vs means; authority is not evidence; non-compensable constraints; no invented weights; append-only versioned baselines.
- Import selectively: readiness states, waivers, authority class, collective consistency.
- Do not import: the object-model sprawl (18 object types, 17 relations, 12-field register, 9 stakeholder-significance axes). It exceeds TaskSpec's size discipline and the 12-property hypotheses in `00-problem.md` [not read in this pass].
