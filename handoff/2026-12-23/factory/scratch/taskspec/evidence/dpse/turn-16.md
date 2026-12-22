# Turn 16

## USER

Sure proceed with it then

## ASSISTANT

We’ll build this as a **specification series**, beginning with DPSE itself. The Agentic Factory will remain outside the scope of Volume I except where a future interface or architectural boundary needs to be identified.

I’m going to treat this as a research and architecture specification under development—not pretend it is already a finished standard. We’ll establish the theory, terminology, formal models, and requirements first; then develop the architecture and testable contracts. We will preserve unresolved design questions rather than prematurely turning hypotheses into requirements.

The first deliverable is the **Volume I specification baseline**: its scope, normative conventions, foundational model, complete chapter structure, and the first substantive architectural requirements.

<WritingBlock id="64182" variant="document"># DPSE — Volume I
# Foundations of Deterministic Problem Solving and Problem Representation

**Document identifier:** DPSE-VOL-I  
**Version:** 0.1 — Foundational Specification Baseline  
**Status:** Proposed architecture specification; under research and development  
**Normative language:** RFC-style  
**Scope:** DPSE foundations, problem understanding, problem representation, formulation and readiness  
**Supersedes:** No previous specification. Earlier architecture documents remain preliminary reference material.

---

## Document status and interpretation

This document establishes the initial foundations of the Deterministic Problem-Solving Engine (DPSE).

The name *Deterministic Problem-Solving Engine* is retained provisionally. Its final expansion and precise interpretation remain open for architectural review. In particular, the term *deterministic* MUST NOT be interpreted as a guarantee that every generated solution, conclusion or real-world outcome is predictable.

This is a proposed technical specification. It is not an official IETF RFC, ISO standard or other formally adopted standard.

The document distinguishes three categories:

- **Established foundations:** concepts supported by existing disciplines, formal methods, research or established engineering practice.
- **Proposed DPSE requirements:** architectural rules being introduced for this system.
- **Open research questions:** matters that require investigation, experimentation or architectural decisions before standardization.

Requirements in this document are normative only within the proposed DPSE architecture. They do not claim universal validity outside it.

---

# Part I — Foundations

## 1. Purpose and scope

### 1.1 Purpose

DPSE is intended to be a general-purpose problem-solving system capable of investigating, understanding, formulating, exploring, validating and comparing solutions to complex problems.

It MUST support problems whose domains, objectives, constraints and available evidence differ substantially.

Examples include:

- Designing a distributed software architecture.
- Diagnosing a production reliability problem.
- Improving an organization's procurement process.
- Reducing operational expenditure.
- Developing a new product or service.
- Investigating a scientific or engineering question.
- Resolving conflicting organizational requirements.
- Discovering opportunities that have not yet been articulated as explicit problems.

DPSE MUST NOT be designed around the assumption that all problems are software problems, optimization problems, or questions with a single objectively correct answer.

Its architecture must accommodate formal, empirical, exploratory, creative, strategic and human-centered problem-solving activities.

### 1.2 The central architectural proposition

A problem-solving system SHOULD NOT begin by immediately generating solutions to a stated request.

It MUST first establish, to the extent reasonably possible:

1. What has actually been stated?
2. What is the underlying need or desired outcome?
3. What situation or condition is being described?
4. Is there sufficient evidence that a problem exists?
5. What is the problem, as distinct from its symptoms?
6. Which assumptions are embedded in the description?
7. Which constraints are real, and which are merely preferences or inherited decisions?
8. What information is missing?
9. Are there alternative ways to formulate the problem?
10. What must be established before solution exploration can proceed responsibly?

This leads to a foundational principle:

> **DPSE MUST distinguish the request presented to it from the problem that ought to be solved.**

A request may contain a valid problem, an incorrect diagnosis, a premature solution, an incomplete objective, a false assumption, or several different problems combined into one statement.

The system MUST be able to recognize these possibilities.

### 1.3 The problem-solving boundary

DPSE is not merely:

- A conversational assistant.
- A prompt-engineering framework.
- A task decomposition engine.
- A search engine.
- A requirements parser.
- An optimization solver.
- A collection of reasoning techniques.
- An autonomous agent that executes arbitrary actions.
- A system that treats an LLM's confidence as evidence of correctness.

These capabilities may contribute to DPSE, but none individually constitutes the system.

DPSE is intended to provide a disciplined environment in which multiple reasoning methods, computational techniques, evidence sources and human decisions can work together under explicit contracts.

### 1.4 Scope of Volume I

Volume I establishes:

- The conceptual foundations of DPSE.
- The meaning and structure of a problem.
- The distinction between requests, needs, symptoms, diagnoses and formulations.
- The theory of problem representation.
- The Problem Understanding and Formulation Engine (PUFE).
- The Problem Representation Theory (PRT).
- The semantic and epistemic models used to represent problem information.
- Evidence, assumptions, uncertainty and unknowns.
- Causal, dependency and contradiction models.
- Problem boundaries and stakeholder perspectives.
- Alternative problem formulations.
- Problem maturity and readiness.
- The Problem Dossier and its lifecycle.
- The interface between problem understanding and downstream problem solving.

Volume I does not fully specify solution-generation algorithms, methodology selection, validation algorithms or enterprise orchestration. Those are addressed in subsequent volumes.

---

## 2. Normative conventions

The key words below are to be interpreted as normative requirements.

| Term | Meaning |
|---|---|
| MUST / REQUIRED | An absolute requirement within the specification. |
| MUST NOT / SHALL NOT | An absolute prohibition. |
| SHOULD | Recommended unless a documented reason justifies deviation. |
| SHOULD NOT | Discouraged unless a documented reason justifies deviation. |
| MAY | An optional capability or behavior. |
| PROPOSED | A design currently under consideration. |
| OPEN | A question not yet resolved. |

A requirement SHOULD be accompanied by an identifier so that it can be traced into implementation, verification and conformance testing.

Example:

**PUFE-REQ-001:** PUFE MUST preserve the original user-provided problem statement without silently replacing it with a normalized or inferred formulation.

**PRT-REQ-001:** The problem representation MUST distinguish asserted information from verified evidence, inference, hypothesis and unknown information.

**PD-REQ-001:** Every authoritative Problem Dossier version MUST be identifiable and traceable to the inputs and evidence from which it was constructed.

Normative requirements MUST be testable wherever practical. Where a requirement depends on human judgment or empirical assessment, its evaluation procedure and limitations MUST be documented.

---

## 3. Foundational principles

### 3.1 Problem understanding precedes problem solving

A system can solve the wrong problem extremely well.

The quality of downstream reasoning is constrained by the quality of the problem representation on which it operates.

Consequently, DPSE MUST treat problem understanding as a first-class capability rather than an informal preliminary step.

### 3.2 Problem formulation is a hypothesis

A problem formulation is not necessarily an objective fact.

It is a structured interpretation of available information, context, objectives, constraints and evidence.

Multiple formulations MAY be valid simultaneously, particularly when:

- Stakeholders have different objectives.
- The causal structure is uncertain.
- The system boundary is disputed.
- Available evidence supports multiple explanations.
- Different time horizons produce different priorities.
- The problem is inherently value-dependent.

DPSE MUST preserve materially different formulations until there is sufficient justification to eliminate or deprioritize them.

### 3.3 Determinism applies to process guarantees, not universal truth

DPSE aims to make its methodology execution, artifact handling, validation and decision procedures reproducible and auditable.

However, it MUST distinguish:

- Deterministic computation.
- Stochastic generation.
- Probabilistic inference.
- Empirical observation.
- Human judgment.
- Unpredictable external events.

The same inputs and deterministic algorithm SHOULD produce the same result under the same declared execution environment.

The system MUST NOT claim that a stochastic model will necessarily produce identical outputs merely because its prompt and model version are recorded.

### 3.4 Evidence is distinct from assertion

A statement does not become verified merely because it is expressed confidently, repeated frequently or supplied by an authoritative-sounding source.

DPSE MUST preserve the distinction between:

- A claim being made.
- Evidence supporting that claim.
- The quality and applicability of that evidence.
- An inference drawn from that evidence.
- A conclusion accepted for a particular decision.

### 3.5 Uncertainty must remain visible

DPSE MUST NOT silently convert missing information into assumed facts.

It MUST represent relevant unknowns, disputed claims, unresolved contradictions and limitations of evidence.

Where a decision must proceed despite uncertainty, the system SHOULD record the uncertainty and its potential consequences.

### 3.6 The system must be capable of challenging the framing

DPSE MUST be capable of identifying when:

- The stated objective is not the underlying objective.
- The proposed intervention does not address the apparent cause.
- A constraint is actually a preference.
- A requirement conflicts with another requirement.
- A problem boundary excludes an important dependency.
- The request presupposes an unverified diagnosis.
- An alternative formulation could produce materially different solutions.

The system SHOULD challenge a formulation constructively, with explicit reasoning and traceable evidence.

It MUST NOT silently impose its own interpretation as the user's intended problem.

### 3.7 Solution discovery is not equivalent to optimization

Some problems have no agreed objective function, no reliable probability distribution and no complete search space.

DPSE MUST support exploratory solution discovery and concept expansion in addition to formal optimization.

It SHOULD be able to investigate solutions that are structurally different from existing approaches, rather than merely improving known candidates within a predefined design space.

---

# Part II — Conceptual model

## 4. What constitutes a problem?

### 4.1 A request is not necessarily a problem

Consider the request:

> We need to migrate our application to Kubernetes.

This sentence expresses a desired direction. It does not establish why migration is necessary, what condition is unsatisfactory, or whether Kubernetes is the appropriate intervention.

Possible underlying situations include:

- Deployment frequency is too low.
- Infrastructure costs are increasing.
- The organization needs greater deployment portability.
- Operational failures are difficult to recover from.
- A technology preference has become an organizational mandate.
- A decision was made previously but its rationale was lost.

These are materially different problems. They may require different investigations and solutions.

DPSE MUST therefore distinguish at least the following conceptual objects:

| Object | Description |
|---|---|
| Request | What the user explicitly asks the system to do. |
| Need | The underlying reason, desire or deficiency motivating the request. |
| Desired outcome | The condition the requester wants to achieve. |
| Current situation | The observed or asserted state of the relevant environment. |
| Symptom | An observable condition that may indicate an underlying problem. |
| Diagnosis | An explanation of why the situation exists. |
| Problem | A condition, gap, risk, conflict or opportunity requiring investigation or intervention. |
| Proposed intervention | A suggested action or mechanism for changing the situation. |
| Problem formulation | A structured representation of the problem to be investigated or solved. |

These objects MUST NOT be collapsed into one undifferentiated text description.

### 4.2 A provisional formal model

For architectural discussion, a problem instance MAY be represented as:

\[
P = (C, S, G, R, K, E, U, B, T)
\]

Where:

- \(C\): context and environment.
- \(S\): current or observed situation.
- \(G\): goals and desired outcomes.
- \(R\): requirements and constraints.
- \(K\): relevant knowledge and established claims.
- \(E\): evidence.
- \(U\): uncertainty and unknown information.
- \(B\): system and problem boundaries.
- \(T\): temporal conditions and relevant time horizon.

This tuple is a proposed conceptual model, not yet a final implementation schema.

It is deliberately broader than a conventional optimization problem.

A mathematical optimization problem may be represented using decision variables, an objective function and constraints. That representation is valuable when the problem has been sufficiently formalized. It is not sufficient as the universal representation of every problem DPSE may encounter.

### 4.3 Problems may be discovered, not just supplied

DPSE SHOULD support two entry modes:

**Request-driven entry:** A person or external system supplies a problem statement, question, requirement or proposed intervention.

**Discovery-driven entry:** The system identifies a potential problem or opportunity from observations, evidence, process behavior, operational data or previously established knowledge.

For example, an operational system might reveal a persistent increase in invoice processing delays. That observation is a signal, not yet a complete problem diagnosis.

DPSE should investigate whether the delay is real, where it occurs, whom it affects, why it matters and what conditions explain it.

The distinction is important: detecting an anomaly does not automatically establish that an intervention is necessary.

### 4.4 Problems can be nested and interconnected

A problem may contain several subproblems. It may also be part of a larger problem or depend on problems outside its immediate boundary.

DPSE SHOULD support:

- Decomposition into subproblems.
- Relationships between problems.
- Shared causes.
- Conflicting objectives.
- Common constraints.
- Dependencies between interventions.
- Parent and child formulations.
- Cross-domain effects.

Decomposition MUST NOT automatically imply independence.

A system that splits a problem into smaller tasks without preserving their dependencies can produce locally valid but globally incompatible solutions.

---

## 5. Problem understanding and formulation architecture

### 5.1 PUFE

The **Problem Understanding and Formulation Engine (PUFE)** is the proposed subsystem responsible for establishing and maintaining a structured understanding of a problem before and during downstream solution work.

Its central question is:

> What should we actually be solving, and what must we know before we can responsibly solve it?

PUFE is not simply a natural-language parser.

It is responsible for interpreting the request, investigating its assumptions, identifying gaps, constructing alternative formulations and maintaining a traceable problem representation.

### 5.2 PRT

**Problem Representation Theory (PRT)** is the proposed theoretical foundation governing how DPSE constructs, evaluates, questions and evolves its representation of a problem.

PRT is broader than a data schema.

It concerns:

- What information constitutes a problem representation.
- How information is classified.
- How evidence and claims relate.
- How uncertainty is expressed.
- How competing interpretations coexist.
- How causal and dependency relationships are represented.
- How the representation changes when new evidence appears.
- How the system determines whether a formulation is adequate for a particular purpose.

PRT provides the conceptual rules. PUFE operationalizes those rules.

### 5.3 Relationship between PUFE and PRT

The proposed relationship is:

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

This is a conceptual interaction model. It does not prescribe a final deployment topology or implementation technology.

### 5.4 PUFE is iterative

PUFE MUST NOT be implemented as a one-time preprocessing stage that permanently freezes the initial problem statement.

New information may invalidate earlier assumptions or reveal that the original formulation was incomplete.

For example:

1. A user reports that application deployments are too slow.
2. PUFE identifies deployment duration as an asserted problem.
3. Investigation reveals that deployment execution itself is fast, but approval waiting time is substantial.
4. The original diagnosis is weakened.
5. A revised formulation focuses on approval flow and organizational policy.
6. Solution exploration reveals a further dependency on security review.
7. The dossier is revised again.

Each revision MUST preserve the history of previous interpretations and the evidence that motivated the change.

---

# Part III — Initial requirements baseline

## 6. Foundational requirements

The following requirements establish the initial baseline for subsequent chapters.

### 6.1 Input and interpretation

**DPSE-REQ-001:** DPSE MUST accept problem inputs that are not already expressed as formal problem definitions.

**DPSE-REQ-002:** DPSE MUST distinguish the original request from interpretations and normalized representations derived from it.

**DPSE-REQ-003:** DPSE MUST preserve the original input and its provenance.

**PUFE-REQ-001:** PUFE MUST identify, where applicable, requests, needs, outcomes, symptoms, diagnoses, proposed interventions and constraints as distinct semantic objects.

**PUFE-REQ-002:** PUFE MUST preserve ambiguity where the available information does not justify a unique interpretation.

**PUFE-REQ-003:** PUFE MUST be capable of maintaining multiple competing interpretations.

### 6.2 Evidence and uncertainty

**PRT-REQ-001:** The problem representation MUST distinguish assertions, observations, evidence, assumptions, hypotheses, inferences and unknowns.

**PRT-REQ-002:** Evidence MUST retain its source and relevant context.

**PRT-REQ-003:** The system MUST NOT represent an unsupported assertion as verified fact.

**PRT-REQ-004:** Material uncertainty MUST remain visible in the authoritative problem representation.

### 6.3 Formulation and reframing

**PUFE-REQ-004:** PUFE MUST identify material differences between the stated request and candidate underlying problem formulations.

**PUFE-REQ-005:** PUFE MUST preserve the original formulation when generating alternatives.

**PUFE-REQ-006:** PUFE SHOULD explain the rationale, assumptions and evidence associated with each proposed alternative formulation.

**PUFE-REQ-007:** PUFE MUST NOT silently replace a user-approved formulation with an unapproved alternative.

### 6.4 Readiness and hand-off

**PUFE-REQ-008:** PUFE MUST assess whether the problem representation is adequate for the intended downstream activity.

**PUFE-REQ-009:** Readiness MUST be represented through explicit conditions and unresolved issues, not solely through an opaque aggregate score.

**PUFE-REQ-010:** A readiness decision MUST identify material blocking gaps and unresolved contradictions.

**PUFE-REQ-011:** A conditional hand-off MAY be permitted when the remaining uncertainty is explicitly recorded and the downstream activity can safely proceed.

### 6.5 Evolution and traceability

**PD-REQ-001:** The Problem Dossier MUST be versioned.

**PD-REQ-002:** A new version MUST NOT silently overwrite the historical record of an earlier formulation.

**PD-REQ-003:** Changes to material claims, evidence, constraints, objectives or assumptions MUST be traceable.

**PD-REQ-004:** When new evidence invalidates an earlier assumption, affected downstream artifacts SHOULD be identified for reassessment.

---

# Part IV — Volume I structure and research agenda

## 7. Planned chapter structure

The following is the intended complete scope of Volume I. Chapters are not considered complete merely because their headings or initial requirements appear in this baseline.

### Chapter 1 — Purpose, scope and foundational principles
- DPSE's purpose and boundaries.
- Normative conventions.
- Determinism and uncertainty.
- Problem understanding before solution generation.
- The distinction between request and problem.

### Chapter 2 — A theory of problems
- What constitutes a problem.
- Problem existence versus problem perception.
- Problems, opportunities, risks and conflicts.
- Symptoms, causes, conditions and interventions.
- Problems as nested and interconnected structures.
- Problem discovery versus problem solving.

### Chapter 3 — Problem Representation Theory
- Representation as a model of an interpreted situation.
- Representation completeness and adequacy.
- Semantic fidelity.
- Lossy versus lossless normalization.
- Multiple representations and viewpoints.
- Representation uncertainty and incompleteness.
- Representation quality and fitness for purpose.

### Chapter 4 — Semantic ontology
- Descriptive information.
- Intent and outcome information.
- Restrictions and boundaries.
- Epistemic information.
- Proposed mechanisms and interventions.
- Relationships and implications.
- Negation, quantifiers, conditions and temporal references.
- Compound and ambiguous statements.

### Chapter 5 — Epistemology and evidence
- Claims versus evidence.
- Evidence provenance.
- Empirical verification.
- Mathematical proof.
- Logical derivation.
- Subjective and normative claims.
- Predictive claims.
- Unverifiable claims.
- Evidence quality, applicability and conflict.
- Confidence, uncertainty and limitations.

### Chapter 6 — Context and boundary discovery
- System boundaries.
- Environmental conditions.
- Internal and external dependencies.
- Stakeholder boundaries.
- Organizational and technical context.
- Temporal boundaries.
- Scope expansion and scope reduction.
- Boundary assumptions and their consequences.

### Chapter 7 — Intent, objectives and value models
- Stated and underlying intent.
- Goals, objectives and preferences.
- Means versus ends.
- Goal hierarchies.
- Non-goals.
- Success and failure criteria.
- Conflicting stakeholder values.
- Time horizons and changing objectives.
- Normative versus empirical objectives.

### Chapter 8 — Constraints and requirements
- Hard and soft constraints.
- Physical, logical, legal, technical and organizational constraints.
- Resource limitations.
- Dependencies and prerequisites.
- Invariants.
- Preferences mistaken for constraints.
- Inherited constraints and historical decisions.
- Constraint provenance and validation.

### Chapter 9 — Assumptions, unknowns and contradictions
- Assumption identification and classification.
- Explicit and implicit assumptions.
- Unknowns and knowledge gaps.
- Contradiction types.
- Conditional and apparent contradictions.
- Contradiction resolution and preservation.
- Assumption invalidation.
- Dependency-aware reassessment.

### Chapter 10 — Causal and dependency models
- Causal versus correlational claims.
- Cause, mechanism and symptom.
- Causal hypotheses.
- Directed dependency graphs.
- Feedback loops.
- Temporal and conditional causality.
- Counterfactual reasoning.
- Causal uncertainty.
- Limits of causal inference.

### Chapter 11 — Stakeholders and competing perspectives
- Stakeholder identification.
- Stakeholder objectives.
- Conflicting interests.
- Authority and decision rights.
- Different interpretations of the same situation.
- Representation of minority or dissenting perspectives.
- Stakeholder impact and externalities.

### Chapter 12 — Problem reframing
- Root-cause reframing.
- Objective reframing.
- Mechanism reframing.
- Boundary reframing.
- Opportunity reframing.
- Inversion and assumption challenge.
- Alternative formulation generation.
- Comparison and preservation of alternatives.
- Human acceptance and rejection.

### Chapter 13 — Problem maturity and readiness
- Problem articulation maturity.
- Evidence maturity.
- Causal maturity.
- Constraint maturity.
- Objective maturity.
- Decision readiness.
- Conditional readiness.
- Blocking conditions.
- Readiness as purpose-dependent rather than absolute.

### Chapter 14 — The Problem Dossier
- Authoritative representation.
- Identity and versioning.
- Artifact contracts.
- Provenance.
- Claim and evidence registries.
- Assumption and unknown registries.
- Contradiction and dependency graphs.
- Alternative formulations.
- Gap Register.
- Validation status.

### Chapter 15 — PUFE operational lifecycle
- Intake.
- Interpretation.
- Classification.
- Evidence assessment.
- Structural analysis.
- Gap discovery.
- Clarification planning.
- Investigation.
- Reframing.
- Formulation.
- Readiness assessment.
- Downstream hand-off.
- Feedback and revision.

### Chapter 16 — Integration with the wider DPSE
- Hand-off to the Problem Intelligence Engine.
- Feedback from solution discovery.
- Feedback from validation.
- Assumption invalidation.
- Formulation revision.
- Version propagation.
- Reproducibility and traceability.

### Chapter 17 — Verification and conformance
- Structural validation.
- Semantic consistency checks.
- Provenance checks.
- Evidence traceability tests.
- Contradiction tests.
- Versioning tests.
- Readiness-gate tests.
- Adversarial and ambiguous input tests.
- Conformance profiles.

### Chapter 18 — Open research questions
- Limits of automated problem understanding.
- Unknown unknowns.
- Formalizing problem adequacy.
- Measuring representation quality.
- Managing large and evolving problem graphs.
- Human-machine disagreement.
- Normative and cultural value conflicts.
- The boundary between understanding and judgment.

---

## 8. Initial open design decisions

The following questions are intentionally unresolved.

1. **DPSE expansion:** Should the name remain Deterministic Problem-Solving Engine, or should it describe a broader deterministic problem-solving environment or system?

2. **Problem representation:** Should the Problem Dossier be the single authoritative artifact, or should it be a versioned aggregate of independently authoritative sub-artifacts?

3. **Representation formalism:** Which combination of typed entities, property graphs, logical statements, constraint models and evidence records provides the most appropriate foundation?

4. **Competing formulations:** Under what conditions may PUFE eliminate an alternative formulation, and which decisions require explicit human approval?

5. **Problem maturity:** Should maturity be modeled as a set of independent dimensions rather than a linear sequence?

6. **Readiness:** How should readiness gates differ for exploratory work, reversible experiments, high-consequence decisions and irreversible interventions?

7. **Causal reasoning:** Which causal claims can be inferred computationally, which require empirical investigation, and which must remain hypotheses?

8. **Unknown unknowns:** How can DPSE actively search for missing dimensions without claiming that it can enumerate everything it does not know?

9. **Stakeholder conflict:** How should the system represent incompatible but legitimate objectives without forcing an artificial consensus?

10. **Representation change:** Which downstream artifacts must be invalidated or recomputed when a problem representation changes?

---

## 9. Completion criteria for Volume I

Volume I MUST NOT be considered complete until:

- Its terminology is defined consistently.
- The problem ontology is sufficiently precise for implementation and testing.
- PRT's principles and boundaries are explicitly described.
- PUFE's lifecycle and responsibilities are specified.
- The Problem Dossier has a defined logical model and lifecycle.
- Evidence, uncertainty, assumptions and contradictions have explicit semantics.
- Competing formulations can be preserved and compared.
- Readiness criteria are defined for distinct classes of downstream activity.
- The relationship between PUFE and downstream DPSE engines is specified.
- Normative requirements have traceable verification criteria.
- Open research questions are documented rather than hidden behind arbitrary design decisions.

**End of Volume I — Foundational Specification Baseline, Version 0.1.**</WritingBlock>

## How we should develop it

This is the baseline, not the finished Volume I. The next step is to develop **Chapter 2 — A Theory of Problems** in depth, because every later subsystem depends on what DPSE considers a problem in the first place.

I’ll treat each chapter as a proper specification unit: conceptual foundations, competing theories, proposed DPSE model, normative requirements, diagrams, examples, failure cases and verification criteria. We should only consolidate it into the authoritative downloadable document after the chapters have substantive content.
