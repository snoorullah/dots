# Turn 20

## USER

Alright, let's move on

## ASSISTANT

# Volume I — Foundations of Deterministic Problem Solving

# Chapter 4 — Semantic Ontology
<text color="secondary" size="sm">Draft 0.1 · Proposed DPSE specification · Normative architecture</text>

## 4.1. Purpose and scope

This chapter defines the semantic ontology through which the Deterministic Problem-Solving Engine (DPSE) represents the meaning of information about a problem.

Chapter 3 established that DPSE reasons over representations rather than directly over reality. This chapter addresses the next question:

**What are the fundamental kinds of things that a problem representation must be able to express, and how must their meanings and relationships be preserved?**

A problem-solving system cannot reliably reason if it treats every sentence as an interchangeable piece of text.

Consider these statements:

1. "The application takes too long to load."
2. "The application takes 8 seconds to load."
3. "Users are abandoning the application because it takes too long to load."
4. "The application must load in under 2 seconds."
5. "We should introduce caching."
6. "Caching was introduced last month."
7. "The application must support 10,000 concurrent users."

They concern the same general subject, but they express fundamentally different things:

- A subjective experience.
- A measurement.
- A causal claim.
- A requirement.
- A proposed intervention.
- An existing implementation.
- A capacity requirement.

If DPSE collapses these into a generic representation such as `problem_statement`, it loses distinctions that are essential to diagnosis, solution generation, constraint checking and validation.

For example, the system must not interpret "we should introduce caching" as proof that caching is necessary. Nor should it interpret "caching was introduced last month" as proof that caching solved the underlying problem.

The ontology defined here provides a common semantic foundation for PUFE, PRT and the subsequent DPSE engines.

### 4.1.1. Objectives

The ontology SHALL:

1. Define the fundamental semantic entities used to represent problems.
2. Distinguish the content of a statement from its source and epistemic status.
3. Represent objectives, requirements, constraints and preferences without conflating them.
4. Preserve proposed solutions separately from problem definitions.
5. Represent relationships, dependencies, conditions, qualifications and temporal validity.
6. Support multiple interpretations and competing formulations.
7. Support deterministic validation of semantic structures.
8. Permit extensions without invalidating existing representations.
9. Preserve traceability from every derived semantic object to its originating information.
10. Support representations across technical, organizational, scientific, financial and other problem domains.

### 4.1.2. Design principle

The ontology MUST distinguish at least five independent dimensions:

| Dimension | Question answered |
|---|---|
| Semantic type | What kind of thing is this? |
| Epistemic status | What is known or believed about it? |
| Provenance | Where did it come from? |
| Temporal validity | When does it apply? |
| Authority | Who or what has the right to assert, establish or approve it? |

These dimensions MUST NOT be collapsed into one classification or confidence score.

For example, a legal requirement can be:

- Semantically classified as a requirement.
- Epistemically established through an authoritative legal source.
- Attributed to a specific regulation.
- Effective from a particular date.
- Applicable to a particular organization or jurisdiction.

Its semantic type does not change because its evidence becomes disputed. Its source does not change because its validity period expires.

---

## 4.2. Ontology architecture

The ontology is a typed semantic model. It is not simply a dictionary of labels.

It consists of interconnected objects, their attributes, relationships and qualifiers.

### 4.2.1. Conceptual layers

<CodeBlock language="mermaid" editable>
flowchart TD
    A["Original information<br/>Documents, conversations, measurements, events"] 
    B["Semantic expressions<br/>Utterances and source passages"]
    C["Semantic objects<br/>Claims, observations, requirements, goals, etc."]
    D["Qualification and attribution<br/>Time, scope, modality, source, actor"]
    E["Relationships<br/>Supports, contradicts, causes, constrains, depends on"]
    F["Problem representations<br/>Objectives, constraints, assumptions, formulations"]
    G["Reasoning-specific models<br/>Causal, logical, optimization, decision models"]

    A --> B --> C
    C --> D
    C --> E
    D --> F
    E --> F
    F --> G
</CodeBlock>

The layers are conceptually distinct, although implementations MAY combine their physical storage.

### 4.2.2. Ontological commitment

DPSE SHALL treat ontology objects as representations of meaning, not as declarations that the represented content is necessarily true.

For example:

- An `Observation` records that something was observed.
- A `Measurement` records a quantified observation under a measurement procedure.
- A `Claim` records content attributed to a source.
- An `Inference` records a conclusion derived from other information.
- A `Requirement` records a normative expectation or obligation.
- A `Constraint` records a boundary on admissible states or solutions.

None of these object types automatically establishes truth, correctness, authority or applicability.

That distinction is foundational.

---

## 4.3. Semantic objects

### 4.3.1. Entity

An **Entity** is an identifiable object, person, organization, system, concept, resource, location or other distinguishable subject represented in a problem context.

Examples:

- A software service.
- An employee.
- A customer.
- A database.
- A business process.
- A regulation.
- A physical component.
- A financial transaction.

Entities MUST have stable identities within their applicable identity scope.

An entity identity MUST NOT be inferred solely from matching names. Two entities may share a name, and one entity may have several names.

An entity SHOULD support:

- Identifier.
- Entity type.
- Names and aliases.
- Descriptions.
- Identity scope.
- Source references.
- Temporal validity.
- Relationships to other entities.

Entity resolution MUST preserve ambiguity when identity cannot be established.

### 4.3.2. Utterance

An **Utterance** is an original expression produced by a source.

It may be:

- A sentence in a conversation.
- A paragraph in a document.
- A statement in a meeting.
- A system-generated message.
- A measurement record.
- A structured API response.

An utterance preserves what was actually expressed, including wording, negation, qualifiers, ambiguity and context.

DPSE MUST retain the original utterance or an exact source reference sufficient to recover it.

It MUST NOT silently replace original wording with a normalized interpretation.

### 4.3.3. Proposition

A **Proposition** is a content representation capable of being evaluated as true, false, partially supported, indeterminate or otherwise assigned an epistemic assessment under a defined interpretation and context.

Examples:

- The service is unavailable.
- The database contains duplicate records.
- The deployment process causes downtime.
- The customer churn rate increased last quarter.

A proposition is not itself evidence.

It is the content whose validity is being assessed.

### 4.3.4. Claim

A **Claim** is a proposition or other meaningful assertion attributed to a source.

For example:

> The operations team reports that deployments cause approximately ten minutes of downtime.

The claim includes:

- Content: deployments cause downtime.
- Attributor: operations team.
- Source: report or utterance.
- Scope: the relevant deployment process.
- Temporal context: when the report applies.
- Epistemic status: reported, not independently verified.

A claim MUST preserve attribution.

The statement "the operations team reports X" is not semantically equivalent to "X is true."

A claim MAY be supported, challenged, contradicted or left unresolved by evidence.

### 4.3.5. Assertion

An **Assertion** is an act of presenting content as true, valid or applicable.

An assertion is therefore related to, but distinct from, the proposition asserted.

For example:

- Proposition: The service is unavailable.
- Assertion: The monitoring system reports that the service is unavailable.

This distinction permits DPSE to record who asserted something, when it was asserted and under what authority.

### 4.3.6. Observation

An **Observation** is a recorded perception or detection of a condition, event or state.

Examples:

- An operator observed a failed deployment.
- A monitoring system detected elevated latency.
- A user reported that a page did not render.
- A researcher observed a reaction during an experiment.

Observations MUST be distinguished from interpretations.

For example:

> CPU utilization reached 95%.

This may be an observation or measurement.

> CPU utilization caused the outage.

This is a causal interpretation requiring additional support.

### 4.3.7. Measurement

A **Measurement** is an observation expressed through a defined measurement procedure, scale or unit.

A measurement SHOULD record:

- Measured subject or property.
- Value.
- Unit.
- Measurement method.
- Instrument or source.
- Measurement time.
- Calibration or reliability information, when applicable.
- Precision and uncertainty.
- Sampling conditions.

A measurement MUST NOT be treated as context-free.

For example, "latency = 200 ms" is incomplete if the measurement boundary, percentile, workload and sampling period are material.

### 4.3.8. Fact

DPSE SHALL use the term **Fact** cautiously.

For operational purposes, a fact is a proposition accepted as established within a specified context and evidence policy.

It is not an assertion of universal or permanent truth.

A fact MUST have:

- A proposition.
- An applicable scope.
- Supporting evidence or an explicitly defined authoritative basis.
- A validity context.
- A status that can be revised.

The system MUST distinguish:

- A fact accepted under current evidence.
- A claim presented as factual by a source.
- A measurement.
- An inference.
- An assumption.

This avoids the dangerous practice of converting every confidently worded sentence into a fact.

### 4.3.9. Inference

An **Inference** is a conclusion derived from one or more premises through an identifiable reasoning process.

Example:

- Premise A: Database connection capacity is 100.
- Premise B: The current number of active connections is 120.
- Inference: The connection capacity has been exceeded.

An inference MUST retain its premises and derivation method.

Where the derivation is probabilistic, heuristic or dependent on assumptions, that character MUST be preserved.

### 4.3.10. Hypothesis

A **Hypothesis** is a proposed explanation, relationship or proposition that has not yet been established.

Example:

> The recent increase in latency may be caused by a connection-pool configuration change.

A hypothesis SHOULD include:

- The phenomenon it attempts to explain.
- Supporting observations.
- Competing explanations.
- Expected observations if true.
- Potential falsification conditions.
- Proposed tests or investigations.

A hypothesis MUST NOT be silently promoted to a fact merely because it is repeatedly referenced.

### 4.3.11. Assumption

An **Assumption** is content temporarily accepted for reasoning, planning or execution without sufficient establishment.

Example:

> We assume the existing network capacity will remain available during migration.

An assumption is not necessarily unreasonable. It may be necessary to make progress.

However, it MUST be explicit, scoped and traceable.

An assumption SHOULD include:

- Reason for adoption.
- Responsible party.
- Evidence currently available.
- Consequences if false.
- Validation method.
- Expiry or review condition.

### 4.3.12. Unknown

An **Unknown** represents information that is currently absent, unresolved, inaccessible or insufficiently established.

Examples:

- The actual cause of the outage is unknown.
- The number of affected users is unknown.
- The regulator's interpretation of a particular provision is unresolved.

Unknowns MUST be represented explicitly where they materially affect reasoning.

Absence of an assertion MUST NOT be interpreted as evidence of its negation.

---

## 4.4. Intent and outcome ontology

DPSE MUST distinguish what an actor wants from what the system is required to deliver.

These concepts often overlap, but they are not interchangeable.

### 4.4.1. Goal

A **Goal** is a desired state or condition that an actor or system intends to achieve.

Example:

> Reduce deployment-related downtime.

A goal describes a direction or desired condition. It does not necessarily specify how success will be measured.

### 4.4.2. Objective

An **Objective** is a sufficiently defined intended outcome that can guide action and evaluation.

Example:

> Reduce average deployment-related downtime from ten minutes to less than two minutes.

An objective SHOULD identify:

- Desired outcome.
- Subject.
- Scope.
- Measurement basis.
- Target.
- Time horizon.
- Relevant conditions.

Objectives MAY be hierarchical.

For example:

<CodeBlock language="mermaid" editable>
flowchart TD
    A["Improve service reliability"]
    A --> B["Reduce deployment downtime"]
    A --> C["Reduce incident frequency"]
    A --> D["Improve recovery time"]
    B --> E["Automate rollback"]
    B --> F["Introduce safer deployment strategy"]
</CodeBlock>

An objective hierarchy MUST NOT imply that lower-level objectives are automatically valid or sufficient.

### 4.4.3. Preference

A **Preference** expresses a relative desirability among alternatives.

Example:

> Prefer self-hosted infrastructure over managed cloud services.

A preference is not necessarily a mandatory requirement.

It MAY be overridden when a justified trade-off or higher-priority constraint demands it.

Preferences SHOULD record:

- Preferred alternative or property.
- Relative strength.
- Relevant context.
- Originating stakeholder.
- Conditions under which it may be overridden.

### 4.4.4. Aspiration

An **Aspiration** is a desired direction or future condition that may not yet be sufficiently precise or measurable to function as an objective.

Example:

> Build an organization that can operate continuously with minimal coordination overhead.

An aspiration MAY be decomposed into goals and objectives.

DPSE MUST NOT force every aspiration into a numerical target prematurely.

### 4.4.5. Non-goal

A **Non-goal** explicitly identifies an outcome or direction that is outside the intended objective.

Example:

> The migration is not intended to replace the existing identity provider.

Non-goals prevent accidental scope expansion and help distinguish desired outcomes from incidental possibilities.

### 4.4.6. Success criterion

A **Success Criterion** defines the condition under which an objective or requirement is considered satisfied.

Example:

> A deployment is considered successful only if the new version is healthy, existing customer sessions remain valid and the rollback mechanism remains operational.

A success criterion MUST identify the evaluation conditions sufficiently to permit consistent assessment.

It SHOULD distinguish:

- Functional correctness.
- Operational performance.
- Safety.
- Compliance.
- Economic value.
- Stakeholder acceptance.

Success criteria MUST NOT be confused with activity completion.

Completing a deployment is not proof that the deployment achieved its intended business outcome.

---

## 4.5. Requirements, constraints and invariants

These are central to deterministic problem solving and require precise separation.

### 4.5.1. Requirement

A **Requirement** expresses a condition, capability, behavior or property that a system, solution, process or organization is expected or obligated to satisfy.

Examples:

- The system MUST support role-based access control.
- The service MUST recover within five minutes.
- All financial transactions MUST be auditable.
- The platform SHOULD support deployment without downtime.

Requirements may originate from:

- Law or regulation.
- Contracts.
- Stakeholders.
- Operational necessity.
- Safety obligations.
- Technical architecture.
- Derived system behavior.

Every requirement SHOULD preserve its source, rationale, applicability and verification method.

A requirement is normative: it describes what is expected or required.

It is not a factual claim that the current system already satisfies it.

### 4.5.2. Constraint

A **Constraint** limits the admissible solution space.

Examples:

- Budget cannot exceed ₹10 lakh.
- Migration must complete within 30 days.
- The existing ERP cannot be replaced.
- The solution must operate within available hardware capacity.

A constraint may be:

- Hard: violation makes a candidate inadmissible.
- Soft: violation is permitted but incurs a penalty or trade-off.
- Conditional: applies only under specified circumstances.
- Derived: follows from another requirement, policy or physical limitation.

The distinction between hard and soft constraints MUST be explicit.

A preference MUST NOT be promoted into a hard constraint without justification or authorization.

### 4.5.3. Invariant

An **Invariant** is a property that MUST remain true across a defined set of states or transitions.

Examples:

- A financial ledger must remain balanced.
- A transaction must not be posted twice.
- An agent must not execute an unauthorized operation.
- A system must preserve referential integrity.

An invariant differs from an ordinary requirement because it expresses a property that must hold throughout the applicable lifecycle or state space.

### 4.5.4. Dependency

A **Dependency** expresses that one object, condition, activity or outcome relies on another.

Examples:

- Service deployment depends on successful database migration.
- An approval depends on the availability of supporting evidence.
- A solution depends on a third-party API.
- A requirement depends on a regulatory interpretation.

Dependencies may be:

- Logical.
- Technical.
- Temporal.
- Resource-based.
- Organizational.
- Procedural.
- Evidentiary.

DPSE MUST distinguish dependencies from causal relationships. A prerequisite is not necessarily a cause.

### 4.5.5. Feasibility

A solution is feasible when it satisfies all applicable hard constraints and required conditions within the defined scope.

Formally, for a candidate solution \(s\) and hard constraints \(C_H\):

\[
\operatorname{Feasible}(s)
\iff
\forall c \in C_H,\ c(s)=\text{true}
\]

Soft constraints and preferences MAY then contribute to comparative evaluation.

A candidate that violates a hard constraint MUST NOT be presented as fully feasible unless the constraint has been formally revised, waived or shown to be inapplicable by an authorized process.

---

## 4.6. Proposed solutions, interventions and existing decisions

A critical requirement of PUFE is to prevent a proposed solution from being mistaken for the problem itself.

### 4.6.1. Proposed solution

A **Proposed Solution** is a candidate approach intended to address a problem or achieve an objective.

Example:

> Introduce a distributed cache.

This is a proposed direction, not proof that caching is necessary.

### 4.6.2. Intervention

An **Intervention** is an action or change intended to influence a system, process or condition.

Examples:

- Increase database capacity.
- Change a deployment strategy.
- Introduce an approval workflow.
- Modify a pricing model.

An intervention SHOULD identify:

- Target system.
- Intended mechanism.
- Expected effects.
- Preconditions.
- Potential side effects.
- Reversibility.
- Evaluation method.

### 4.6.3. Existing implementation

An **Existing Implementation** describes a mechanism, technology, process or solution already present in the environment.

Example:

> The application currently uses Redis for caching.

This statement describes the current state. It does not establish whether Redis is effective, appropriate or responsible for a problem.

### 4.6.4. Technology preference

A **Technology Preference** records a preferred technology or technological direction.

Example:

> Prefer PostgreSQL over a proprietary database.

It MUST remain distinct from:

- A requirement to use PostgreSQL.
- An existing PostgreSQL implementation.
- Evidence that PostgreSQL is the best solution.
- A constraint imposed by an external system.

### 4.6.5. Decision

A **Decision** records an authorized selection or determination.

A decision SHOULD include:

- Decision subject.
- Selected alternative.
- Alternatives considered.
- Decision-maker or authority.
- Rationale.
- Evidence considered.
- Applicable constraints.
- Decision time.
- Conditions for review or reversal.

A decision is not the same as a proposal or preference.

Once a decision is made, it may become a constraint for downstream execution, but only within its authorized scope and validity.

### 4.6.6. Solution-direction audit

PUFE MUST be able to identify when a user presents a proposed solution as though it were the problem.

For example:

> We need to migrate to Kubernetes because deployments are slow.

PUFE SHOULD separate this into:

- Observed condition: deployments are slow.
- Claim: the current deployment process is insufficient.
- Proposed solution: migrate to Kubernetes.
- Implied causal hypothesis: Kubernetes will improve deployment performance.
- Missing evidence: whether the current delay is caused by orchestration limitations.
- Underlying objective: reduce deployment time or improve delivery reliability.

The system MUST preserve the original proposal while allowing alternative problem formulations to be investigated.

<CodeBlock language="mermaid" editable>
flowchart TD
    A["User statement"] --> B["Semantic decomposition"]
    B --> C["Observed condition"]
    B --> D["Underlying objective"]
    B --> E["Proposed solution"]
    B --> F["Causal hypothesis"]
    C --> G["Problem diagnosis"]
    D --> G
    E --> H["Solution-direction audit"]
    F --> H
    G --> I["Alternative problem formulations"]
    H --> I
    I --> J["Validated problem representation"]
</CodeBlock>

---

## 4.7. Semantic relationships

An ontology that defines objects without defining their relationships is insufficient for problem solving.

DPSE MUST represent relationships as typed semantic objects or equivalent typed relations.

### 4.7.1. Core relationship categories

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
| `satisfies` | Indicates fulfillment of a requirement or criterion |
| `violates` | Indicates failure to satisfy a requirement or constraint |
| `conflicts_with` | Indicates incompatible objectives, constraints or preferences |
| `refines` | Adds precision without necessarily changing the original meaning |
| `reframes` | Changes the interpretation or formulation |
| `supersedes` | Replaces an earlier object within an applicable scope |
| `qualifies` | Restricts the interpretation or applicability of another object |
| `implements` | Connects a design or intervention to a requirement or mechanism |
| `measures` | Connects a measurement to a property or phenomenon |
| `observed_in` | Connects an observation to its context or source |
| `attributed_to` | Identifies the actor or source responsible for a claim |

### 4.7.2. Relationship semantics

Relationships MUST have defined semantics.

For example, `supports` MUST NOT be interpreted as `proves`.

Similarly:

- `correlates_with` MUST NOT imply `causes`.
- `depends_on` MUST NOT imply `causes`.
- `implements` MUST NOT imply `satisfies`.
- `satisfies` MUST be evaluated against a defined requirement or criterion.
- `supersedes` MUST preserve the identity and history of the superseded object.

### 4.7.3. Relationship qualification

Relationships MAY themselves require qualifications.

For example:

> Increased CPU utilization is associated with higher request latency under peak traffic conditions.

The relationship requires:

- Subject: CPU utilization.
- Predicate: correlates with.
- Object: request latency.
- Condition: peak traffic.
- Scope: particular workload or system.
- Time range: observation period.
- Evidence: relevant measurements.

A bare edge between two objects would lose important meaning.

---

## 4.8. Qualifiers and semantic composition

The ontology MUST support compositional meaning. A proposition cannot always be represented correctly as a subject-predicate-object triple without additional qualification.

### 4.8.1. Negation

Negation changes the meaning of a proposition.

Compare:

- The service is available.
- The service is not available.
- The service is not always available.
- The service is not available under peak load.

DPSE MUST preserve the scope of negation.

It MUST NOT normalize "not always available" into "never available."

### 4.8.2. Quantifiers

Quantifiers specify the extent to which a proposition applies.

Examples:

- All users.
- Some users.
- Most requests.
- At least 95% of transactions.
- Exactly three services.
- No external dependencies.

Quantifiers MUST be retained during semantic extraction and normalization.

### 4.8.3. Conditions

A conditional statement expresses that a proposition applies only when a specified condition holds.

Example:

> If the primary region becomes unavailable, the secondary region must accept traffic.

The ontology SHOULD represent:

- Antecedent condition.
- Consequent obligation or proposition.
- Applicability scope.
- Temporal conditions.
- Exceptions.

### 4.8.4. Modality

Modality expresses necessity, possibility, obligation, permission or recommendation.

Examples:

- MUST support encryption.
- SHOULD use automated testing.
- MAY permit manual approval.
- Could improve reliability.
- Might increase operating costs.

DPSE MUST preserve modality.

In particular, the normative meanings of `MUST`, `SHOULD` and `MAY` MUST NOT be flattened into generic statements of intent.

### 4.8.5. Temporal qualification

Semantic objects may have several distinct times:

- When an event occurred.
- When an observation was recorded.
- When a claim was made.
- When a source was published.
- When a requirement became effective.
- When an assumption was considered valid.
- When a decision was made.

DPSE SHOULD distinguish event time, observation time, assertion time, recording time and validity interval where relevant.

### 4.8.6. Units and comparisons

Quantified propositions MUST preserve their units and comparison semantics.

Examples:

- Less than 100 ms.
- At least 99.95%.
- Between 10 and 20 requests per second.
- Twice the previous value.
- No more than ₹5 lakh.

A numeric value without its unit, measurement context or comparison operator may be semantically incomplete.

### 4.8.7. Attribution and perspective

A proposition may have different meanings depending on who expresses it.

Example:

- Finance: reduce infrastructure cost.
- Engineering: increase reliability.
- Security: reduce attack surface.
- Operations: minimize intervention requirements.

These objectives may conflict without any party being logically incorrect.

DPSE MUST preserve stakeholder attribution and perspective rather than manufacturing consensus through semantic aggregation.

---

## 4.9. Semantic type versus epistemic status

This distinction is sufficiently important to deserve an explicit rule.

**Semantic type describes what an object means. Epistemic status describes what is known about its content.**

They are orthogonal.

For example, the following are all claims:

- A verified claim.
- An unverified claim.
- A disputed claim.
- A contradicted claim.
- A claim with insufficient evidence.

Their semantic type remains `Claim`. Their epistemic assessments differ.

Similarly, a requirement can be:

- Confirmed as an authoritative obligation.
- Reported by a stakeholder but not yet confirmed.
- Disputed by another stakeholder.
- Superseded by a newer requirement.
- Inapplicable to the current scope.

DPSE MUST NOT encode these conditions by changing the underlying semantic type.

### 4.9.1. Proposed epistemic status vocabulary

The detailed epistemic model will be formalized in Chapter 5. For this chapter, the ontology requires the following provisional vocabulary:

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

These statuses are not necessarily a single linear progression.

For example, a claim may be supported by one source and contradicted by another. It is therefore possible for a claim to be simultaneously supported and disputed.

The ontology SHOULD permit multiple epistemic assessments, each tied to its evaluator, evidence, time and method.

### 4.9.2. Confidence is not truth

A confidence value MAY be attached to an inference, prediction or probabilistic assessment.

However:

- Confidence MUST have an identified subject.
- Its interpretation MUST be defined.
- Its source or estimation method MUST be recorded.
- Its uncertainty MUST be preserved.
- It MUST NOT substitute for evidence.
- It MUST NOT automatically determine authorization or acceptance.

A language model's confidence-like output is not, by itself, evidence that a proposition is correct.

### 4.9.3. Evidence and source

An **Evidence Item** is information used to support, undermine, verify or otherwise evaluate a proposition or claim.

Examples:

- A system log.
- A database query result.
- An experiment.
- A measurement.
- A contract.
- A legal provision.
- A photograph.
- An independently reproduced test.

A **Source** identifies the origin of information.

A source and evidence item are not interchangeable. A source may produce multiple evidence items, and an evidence item may be derived from several sources.

Evidence MUST be linked to the specific propositions or claims it is relevant to. DPSE MUST NOT assume that attaching evidence to a document validates every statement in that document.

---

## 4.10. Perspective, stakeholder and authority

### 4.10.1. Stakeholder

A **Stakeholder** is an actor or group that has an interest in, is affected by, influences or has responsibility for the problem or its resolution.

Stakeholders may be:

- Individuals.
- Teams.
- Organizations.
- Customers.
- Regulators.
- System operators.
- Owners of affected infrastructure.
- External service providers.

### 4.10.2. Perspective

A **Perspective** is a contextualized interpretation of a situation from the position of a particular stakeholder, discipline, role or evaluative framework.

Perspectives may differ in:

- Objectives.
- Values.
- Assumptions.
- Evidence access.
- Time horizons.
- Risk tolerance.
- Definitions of success.
- Scope boundaries.

A perspective MUST NOT be treated as merely a different wording of an otherwise identical objective.

### 4.10.3. Authority

**Authority** concerns the recognized right or competence to make an assertion, establish a requirement, approve a decision or authorize an action.

Authority MUST be evaluated independently of epistemic confidence.

For example:

- An engineer may have strong technical evidence but no authority to approve expenditure.
- A finance officer may have authority to approve a budget but not sufficient technical evidence to establish system feasibility.
- A regulator may establish a binding obligation within a jurisdiction, even if an internal stakeholder disagrees with its desirability.

DPSE MUST distinguish:

1. Who has knowledge.
2. Who is making an assertion.
3. Who has decision authority.
4. Who is affected.
5. Who has approval or veto rights.

This distinction becomes particularly important when the ontology is used by the Enterprise Factory.

---

## 4.11. Composite semantic object model

The ontology SHOULD use a compositional model rather than attempting to represent every possible concept as an unrelated flat object type.

A semantic object may contain or reference other semantic objects.

For example, a requirement can contain a proposition describing the required condition, a modality describing its normative strength, an applicability condition, a source and a verification criterion.

### 4.11.1. Proposed common object structure

The following is a conceptual model, not a mandated database schema.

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

Not every semantic object requires every component. The ontology MUST define applicability rules for each type.

### 4.11.2. Example: representing a requirement

Consider:

> The payment service must process at least 500 transactions per second during peak periods.

Its semantic representation requires more than a string labelled `requirement`.

<CodeBlock language="json" editable>
{
  "semantic_type": "requirement",
  "subject": "payment_service",
  "required_property": "transaction_throughput",
  "operator": "greater_than_or_equal",
  "value": 500,
  "unit": "transactions_per_second",
  "condition": {
    "type": "operating_condition",
    "value": "peak_period"
  },
  "modality": "mandatory",
  "scope": "payment_processing",
  "verification": {
    "method": "load_test",
    "acceptance_condition": "throughput >= 500"
  },
  "provenance": {
    "source": "performance_requirements_document",
    "status": "unassessed"
  }
}
</CodeBlock>

This example is illustrative. The final serialization format and vocabulary remain implementation decisions.

### 4.11.3. Example: multiple interpretations of one statement

Original statement:

> The database is too slow, so we need to replace it.

Possible semantic decomposition:

| Object | Interpretation |
|---|---|
| Claim | The database is too slow |
| Implied evaluation | Current performance is inadequate |
| Proposed intervention | Replace the database |
| Implied causal hypothesis | Database replacement will improve performance |
| Missing criterion | What performance threshold is acceptable? |
| Missing evidence | Which measurements demonstrate the inadequacy? |
| Missing alternatives | Can the issue be resolved without replacement? |
| Potential objective | Achieve acceptable database performance |

The system SHOULD retain these as distinct objects connected by explicit relationships.

### 4.11.4. Semantic object graph

<CodeBlock language="mermaid" editable>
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
</CodeBlock>

This graph permits DPSE to investigate the underlying objective without losing the user's original proposed direction.

---

## 4.12. Ontology extensibility and semantic governance

The ontology cannot anticipate every domain-specific concept.

A general-purpose problem-solving system must support new semantic types without losing interoperability or silently changing existing meanings.

### 4.12.1. Core and domain ontologies

DPSE SHOULD distinguish:

- **Core ontology:** foundational concepts shared across problem domains.
- **Domain ontology:** concepts specific to a discipline or industry.
- **Application ontology:** concepts specific to a particular system or operational context.
- **Execution ontology:** concepts required by a particular reasoning or execution process.

For example:

- `Requirement` belongs to the core ontology.
- `ClinicalObservation` may belong to a healthcare domain ontology.
- `PurchaseOrder` may belong to an enterprise procurement ontology.
- `DeploymentArtifact` may belong to a software engineering ontology.

Domain extensions MUST declare their relationship to core concepts.

### 4.12.2. Unknown and ambiguous semantic types

If DPSE cannot reliably classify a semantic object, it MUST preserve the original content and represent the classification as unresolved or ambiguous.

It MUST NOT force the object into the nearest known type merely to satisfy a schema.

The ontology SHOULD support:

- Unclassified.
- Ambiguous.
- Composite.
- Domain-specific.
- Proposed extension.

### 4.12.3. Ontology versioning

Ontology definitions MUST be versioned.

A semantic object created under an earlier ontology version MUST retain enough information to establish how it was interpreted at the time.

Changes to ontology definitions SHOULD be classified as:

- Additive: introduces new concepts without changing existing semantics.
- Refinement: clarifies an existing concept.
- Deprecation: discourages future use while preserving compatibility.
- Semantic change: changes the meaning of an existing concept.
- Breaking change: invalidates prior structural or semantic assumptions.

A semantic change MUST NOT be applied retroactively without an explicit migration or reinterpretation record.

### 4.12.4. Open-world semantics

DPSE SHALL use an open-world default for knowledge representation.

If a property or relationship is not recorded, DPSE MUST NOT assume it does not exist.

Closed-world assumptions MAY be applied within explicitly defined datasets or validation procedures.

For example, an inventory reconciliation process may treat a complete authoritative inventory snapshot as exhaustive for a particular date. That does not justify treating the entire enterprise knowledge base as exhaustive.

---

## 4.13. Ontology validation and integrity

A semantic ontology is useful only if its objects can be validated.

DPSE MUST implement structural and semantic integrity checks.

### 4.13.1. Structural validation

Structural validation checks whether an object conforms to its declared type.

Examples:

- A measurement has a value and applicable unit.
- A requirement has a normative condition.
- A claim has attributable content.
- A relationship references valid objects.
- A decision has a decision subject and outcome.

### 4.13.2. Semantic validation

Semantic validation checks whether the object is meaningful and internally coherent.

Examples:

- A requirement contains an ambiguous or contradictory threshold.
- A measurement uses incompatible units.
- A conditional requirement has no defined condition.
- A success criterion does not evaluate its stated objective.
- A proposed solution is incorrectly classified as an existing implementation.
- A relationship is being used with an incompatible semantic type.

### 4.13.3. Cross-object validation

Cross-object validation checks consistency across the ontology.

Examples:

- Two mandatory requirements conflict.
- A solution claims to satisfy a requirement but lacks a verification result.
- An objective has no success criteria.
- A decision relies on an invalidated assumption.
- A requirement has been superseded but remains active in a downstream model.
- A causal claim is supported only by correlational evidence.

### 4.13.4. Validation must not manufacture certainty

A structurally valid object is not necessarily true.

A semantically coherent requirement is not necessarily authorized.

A well-formed claim is not necessarily supported.

DPSE MUST keep these validation outcomes separate.

---

## 4.14. Normative requirements

The following requirements define the minimum conformance expectations for the DPSE semantic ontology.

| ID | Requirement |
|---|---|
| SEM-REQ-001 | DPSE MUST assign an explicit semantic type to every material semantic object. |
| SEM-REQ-002 | DPSE MUST distinguish semantic type from epistemic status. |
| SEM-REQ-003 | DPSE MUST preserve original utterances or recoverable source references. |
| SEM-REQ-004 | DPSE MUST preserve attribution for claims and assertions. |
| SEM-REQ-005 | DPSE MUST distinguish observations, measurements, interpretations and inferences. |
| SEM-REQ-006 | DPSE MUST distinguish goals, objectives, preferences, aspirations and non-goals. |
| SEM-REQ-007 | DPSE MUST distinguish requirements, constraints and invariants. |
| SEM-REQ-008 | DPSE MUST distinguish proposed solutions from problem formulations. |
| SEM-REQ-009 | DPSE MUST distinguish existing implementations from proposed interventions. |
| SEM-REQ-010 | DPSE MUST preserve negation, quantifiers, conditions and material qualifiers. |
| SEM-REQ-011 | DPSE MUST preserve relevant temporal and scope information. |
| SEM-REQ-012 | DPSE MUST represent relationships using defined semantics. |
| SEM-REQ-013 | DPSE MUST NOT interpret correlation as causation without additional justification. |
| SEM-REQ-014 | DPSE MUST NOT interpret evidence attachment as automatic verification. |
| SEM-REQ-015 | DPSE MUST preserve stakeholder perspectives and material disagreements. |
| SEM-REQ-016 | DPSE MUST distinguish epistemic confidence from decision authority. |
| SEM-REQ-017 | DPSE MUST support explicit unknown and ambiguous semantic classifications. |
| SEM-REQ-018 | DPSE MUST preserve provenance for derived semantic objects. |
| SEM-REQ-019 | DPSE MUST support versioned ontology definitions. |
| SEM-REQ-020 | DPSE MUST NOT silently reinterpret previously established semantic objects. |
| SEM-REQ-021 | DPSE MUST support domain-specific ontology extensions. |
| SEM-REQ-022 | DPSE MUST use open-world semantics by default. |
| SEM-REQ-023 | DPSE MUST support structural, semantic and cross-object validation. |
| SEM-REQ-024 | DPSE MUST preserve the distinction between normative expectations and descriptive statements. |
| SEM-REQ-025 | DPSE MUST allow multiple competing interpretations of an ambiguous source statement. |
| SEM-REQ-026 | DPSE MUST support traceability from semantic objects to original sources and transformations. |

### 4.14.1. Additional recommendations

DPSE SHOULD:

- Prefer compositional semantic structures over excessively broad, overloaded object types.
- Maintain a controlled vocabulary for core semantic types and relationships.
- Provide human-readable explanations for automated classifications.
- Record the reasoning behind ambiguous or disputed classifications.
- Permit ontology extensions without requiring changes to the core reasoning architecture.
- Maintain semantic compatibility information between ontology versions.

DPSE MAY:

- Use external ontologies and standards where their semantics are suitable.
- Maintain multiple domain-specific semantic views over a common source representation.
- Apply probabilistic semantic classification before deterministic structural validation.

---

## 4.15. Verification and conformance tests

The following tests establish whether an implementation conforms to the ontology requirements.

| Test ID | Test description | Expected result |
|---|---|---|
| SEM-T01 | Provide a user claim with no supporting evidence. | Classified as a claim, not automatically as a fact. |
| SEM-T02 | Provide an observation followed by a causal interpretation. | Observation and causal claim remain distinct. |
| SEM-T03 | Provide a requirement and a preference with similar wording. | They retain different semantic types and normative meanings. |
| SEM-T04 | Provide a proposed solution embedded in a problem statement. | The proposal is separated from the underlying problem. |
| SEM-T05 | Provide a measurement without units. | Incompleteness is identified where units are required. |
| SEM-T06 | Provide a statement containing negation and quantifiers. | Both are preserved without semantic inversion. |
| SEM-T07 | Provide two stakeholder statements expressing conflicting objectives. | Both perspectives remain represented. |
| SEM-T08 | Provide a correlation and ask the system to establish causality. | Causality is not inferred solely from correlation. |
| SEM-T09 | Provide an unsupported assertion from an authoritative actor. | Authority and evidentiary support remain separate. |
| SEM-T10 | Provide an ambiguous entity reference. | Identity ambiguity is preserved. |
| SEM-T11 | Supersede an existing requirement. | Earlier requirement remains traceable and is no longer silently treated as current. |
| SEM-T12 | Introduce a new domain-specific semantic type. | The extension can be registered without corrupting core semantics. |
| SEM-T13 | Omit a relationship from an open-world representation. | Absence is not interpreted as proof of nonexistence. |
| SEM-T14 | Provide a decision relying on an invalidated assumption. | The dependency is detected and the decision is flagged for review. |
| SEM-T15 | Provide a structurally valid but unsupported claim. | Structural validity does not produce an epistemic verification result. |

### 4.15.1. Minimum conformance condition

An implementation MUST pass all applicable mandatory tests before its ontology output can be considered conformant for the corresponding semantic capabilities.

Passing these tests does not establish that the system can interpret every natural-language expression correctly.

Semantic interpretation remains an open-world, probabilistic and context-sensitive activity. Conformance establishes that the system preserves and validates the distinctions it claims to support.

---

## 4.16. Research foundations and related standards

The ontology proposed here is a DPSE-specific synthesis. It is not an existing standardized ontology, and the following sources should be understood as intellectual and technical foundations rather than evidence that the complete DPSE model has already been established.

| Source | Relevance to DPSE |
|---|---|
| W3C RDF 1.1 | Representing resources, properties and relationships. |
| W3C OWL 2 | Formal ontology representation and semantic relationships. |
| W3C PROV-DM | Provenance, derivation, attribution and responsibility. |
| ISO/IEC/IEEE 29148 | Requirements engineering and requirements characteristics. |
| Stephen Toulmin, *The Uses of Argument* (1958) | Claims, grounds, warrants, backing, qualifiers and rebuttals. |
| Barry Smith and collaborators, Basic Formal Ontology | Formal distinctions and ontology development principles. |
| John Searle, *The Construction of Social Reality* (1995) | Institutional facts, social reality and normative structures. |

Several distinctions in this chapter are deliberately broader than the scope of any one of these standards. For example, DPSE must connect requirements engineering, epistemic evaluation, causal reasoning, stakeholder perspectives and solution discovery within one interoperable problem representation.

The implementation SHOULD reuse established standards where appropriate rather than inventing unnecessary replacement formats.

---

## 4.17. Unresolved research and design questions

The following questions remain open and SHOULD be resolved before finalizing the ontology's machine-readable specification.

| ID | Question | Why it matters |
|---|---|---|
| SEM-OPEN-001 | Should propositions be first-class objects independent of claims? | Determines how the same proposition can be asserted by multiple sources. |
| SEM-OPEN-002 | How should subjective, normative and empirical statements share a common model? | Prevents inappropriate truth evaluation of value judgments. |
| SEM-OPEN-003 | Should epistemic assessments be multi-dimensional rather than status-based? | A claim can be supported, disputed and partially verified simultaneously. |
| SEM-OPEN-004 | How should temporal facts and changing entity identities be represented? | Necessary for historical reasoning and stale information detection. |
| SEM-OPEN-005 | How should semantic equivalence be established? | Different utterances may express equivalent propositions under different contexts. |
| SEM-OPEN-006 | How should conflicting stakeholder values be compared? | Requires a distinction between logical conflict and value disagreement. |
| SEM-OPEN-007 | What formalism should govern conditional requirements and exceptions? | Affects deterministic validation and execution. |
| SEM-OPEN-008 | How should domain ontology extensions be governed? | Prevents incompatible vocabulary proliferation. |
| SEM-OPEN-009 | How should probabilistic semantic interpretations be converted into validated objects? | Defines the boundary between LLM interpretation and deterministic acceptance. |
| SEM-OPEN-010 | How should semantic objects map to different reasoning models without losing meaning? | Essential for interoperability across DPSE engines. |

These questions are not reasons to delay the conceptual architecture. They are explicit design decisions that must be addressed during formalization.

---

## 4.18. Relationship to the wider DPSE architecture

The semantic ontology is a shared foundational capability, not a standalone engine.

<CodeBlock language="mermaid" editable>
flowchart TB
    U["User, Documents, Systems, Evidence"]
    P["PUFE"]
    O["Semantic Ontology"]
    R["Problem Representation Theory"]
    
    PI["Problem Intelligence Engine"]
    SD["Solution Discovery Engine"]
    VD["Validation and Decision Intelligence"]
    MI["Methodology Intelligence Layer"]
    EX["Deterministic Execution Core"]

    U --> P
    P --> O
    O <--> R
    R --> PI
    O --> PI
    PI <--> SD
    SD <--> VD
    MI --> PI
    MI --> SD
    MI --> VD
    VD --> EX
    EX --> VD
    VD --> P
</CodeBlock>

The ontology provides the common semantic vocabulary and structures.

PRT defines how these objects are assembled into problem representations, maintained, evaluated and revised.

PUFE uses the ontology and PRT to understand, diagnose and formulate problems.

The DPSE reasoning engines consume and produce semantic objects through explicit contracts.

The deterministic execution core ensures that accepted structures, decisions and methodology outputs are processed reproducibly.

Feedback from later engines MUST be capable of changing the epistemic status, validity or interpretation of earlier semantic objects without destroying their provenance or history.

## 4.19. Chapter conclusion

The principal architectural decision of this chapter is:

**DPSE MUST NOT treat information as undifferentiated text. It MUST represent meaning through explicit semantic types, qualifications, relationships, attribution, provenance and epistemic assessment.**

This is what allows DPSE to distinguish:

- What someone said from what actually happened.
- What was observed from what was inferred.
- What is believed from what is established.
- What is desired from what is required.
- What is constrained from what is preferred.
- What is proposed from what already exists.
- What is correlated from what is causal.
- What is authorized from what is merely recommended.

Without these distinctions, deterministic reasoning becomes deterministic processing of potentially misunderstood information.

With them, the system can begin to build problem representations that are structurally meaningful, epistemically responsible and suitable for rigorous reasoning.

---

## Chapter 4 completion record

<badge color="success">Draft 0.1 — Chapter developed</badge>

**Established in this chapter:**
- Core semantic object taxonomy.
- Intent and outcome semantics.
- Requirement, constraint and invariant distinctions.
- Proposed solution and intervention semantics.
- Typed relationship model.
- Qualifier and compositional semantics.
- Epistemic and authority separation.
- Composite object architecture.
- Ontology extension and versioning principles.
- Normative requirements and conformance tests.

**Not yet finalized:** Machine-readable ontology, formal logical axioms, canonical serialization, ontology governance procedures and complete domain mappings.

These should be addressed in later architecture and formalization work rather than prematurely embedded in this conceptual chapter.

---

# Next: Chapter 5 — Epistemology, Evidence and Uncertainty

Chapter 4 establishes what kinds of information DPSE represents. Chapter 5 addresses a different, equally important question:

**How does DPSE determine what it is justified in believing, what evidence supports that belief, how strong that evidence is, and what uncertainty remains?**

It will develop:

1. Epistemology for computational problem solving.
2. Evidence types, quality and independence.
3. Verification versus validation.
4. Evidence chains and provenance.
5. Confidence, probability and uncertainty.
6. Conflicting evidence and competing explanations.
7. Falsifiability and counterexamples.
8. Evidence sufficiency and decision thresholds.
9. Unknown unknowns and epistemic limitations.
10. Normative requirements and conformance tests.

This chapter will establish the evidence and uncertainty foundations needed before DPSE can responsibly diagnose causes or evaluate candidate solutions.
