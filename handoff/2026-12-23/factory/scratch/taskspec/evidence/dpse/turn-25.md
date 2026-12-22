# Turn 25

## USER

next.

## ASSISTANT

# Volume I — Foundations of Deterministic Problem Solving

# Chapter 9 — Objectives, Requirements, Constraints and Success Criteria

<text color="secondary" weight="medium" size="sm">Specification Draft 0.1 · Foundational Architecture</text>

## 9.1. Purpose

The preceding chapters established how DPSE identifies a problem, constructs a representation, evaluates evidence, manages assumptions, defines boundaries and represents stakeholder perspectives.

We now arrive at a critical transition:

**What must a satisfactory solution actually accomplish, and under what conditions is it allowed to accomplish it?**

This question sounds straightforward, but it hides several different concepts.

Consider this request:

> We need to reduce our software delivery time without compromising reliability, security or maintainability.

It contains several distinct elements:

- A desired outcome: reduce delivery time.
- A constraint or obligation: preserve security.
- A desired quality: maintain reliability.
- A longer-term quality objective: maintainability.
- An implicit trade-off: faster delivery must not come at an unacceptable cost to other qualities.
- Several missing definitions: what counts as delivery time, what reliability threshold is acceptable, and how security will be assessed.

A naïve system might translate this into four requirements and start generating solutions.

A rigorous system must first establish what each statement means, where it came from, how it can be evaluated, whether the statements are compatible, and who has authority to define acceptable trade-offs.

This chapter establishes the conceptual and architectural foundations for that work.

### 9.1.1. Core principle

DPSE MUST distinguish:

1. What stakeholders want.
2. Why they want it.
3. What outcomes are desired.
4. What conditions are mandatory.
5. What is prohibited.
6. What is preferred.
7. What resources and boundaries constrain the solution.
8. How success will be recognized.
9. How compliance or achievement will be demonstrated.
10. Who is authorized to accept the result.

These distinctions are essential because a solution can satisfy a stated requirement while failing the underlying objective.

Conversely, a solution may achieve the intended outcome through a different mechanism than originally anticipated.

DPSE must preserve the difference between the desired end and the proposed means.

---

## 9.2. The Fundamental Concepts

### 9.2.1. Goal

A **Goal** is a desired state or outcome that an actor intends to achieve.

Examples:

- Improve customer retention.
- Reduce infrastructure expenditure.
- Increase software delivery predictability.
- Improve employee experience.
- Reduce security exposure.

A goal expresses direction, not necessarily a precise acceptance condition.

A goal may be broad, qualitative, hierarchical or long-term.

### 9.2.2. Objective

An **Objective** is a more explicitly defined desired result that provides direction for evaluation and decision-making.

For example:

- Goal: Improve software delivery.
- Objective: Reduce median time from approved merge to production deployment.

An objective should ideally specify:

- What is intended to change.
- Which entity or population is affected.
- The relevant scope.
- The measurement or assessment method.
- The target or acceptable direction.
- The time horizon.
- The responsible stakeholder.

Objectives may be quantitative or qualitative.

Not every legitimate objective can be reduced to a numerical metric.

### 9.2.3. Requirement

A **Requirement** is a documented, attributable and sufficiently precise statement of a condition or capability that must be satisfied by a specified subject within a defined context.

Examples:

- The system shall support authentication through the organization's identity provider.
- The deployment process must retain an auditable record of production changes.
- The service must remain available during the agreed operating period.

A requirement is not simply something desirable.

It establishes a condition against which a system, process, solution or deliverable can be evaluated.

Requirements may originate from:

- Stakeholder needs.
- Contracts.
- Laws and regulations.
- Organizational policies.
- Technical standards.
- Safety obligations.
- Architectural decisions.
- Derived system behavior.

The authority and provenance of a requirement matter.

### 9.2.4. Constraint

A **Constraint** is a condition that restricts the set of acceptable problem formulations, solutions, actions or outcomes.

Examples:

- The solution must operate within a defined budget.
- The organization cannot modify the existing ERP database schema.
- The deployment must remain within a particular regulatory jurisdiction.
- The implementation must use the organization's existing identity provider.

Constraints can arise from physical reality, mathematics, law, policy, resources, technology, contracts or organizational decisions.

A constraint is not necessarily a requirement in the conventional systems-engineering sense, although constraints may be expressed as requirements.

### 9.2.5. Preference

A **Preference** expresses that one option or outcome is favored over another without necessarily making alternatives unacceptable.

Examples:

- Prefer open-source components.
- Prefer self-hosted infrastructure.
- Prefer TypeScript over another implementation language.
- Prefer minimal operational complexity.

A preference influences selection but should not automatically eliminate otherwise viable candidates.

### 9.2.6. Success Criterion

A **Success Criterion** defines an observable or assessable condition by which achievement of an objective or satisfaction of a requirement can be judged.

Example:

> Median deployment lead time must be reduced by at least 25% over the agreed measurement period, without exceeding the approved incident-rate threshold.

This is more useful than simply saying:

> Deployment speed should improve.

A success criterion should specify how the result will be assessed and what evidence will be accepted.

### 9.2.7. Acceptance Criterion

An **Acceptance Criterion** defines a condition that a particular deliverable, system, process or result must satisfy before it can be accepted by an authorized party.

It may be derived from requirements, contracts, operational policies or explicit stakeholder agreements.

Acceptance is a decision. Verification evidence informs that decision but does not necessarily make the decision automatically.

### 9.2.8. Non-goal

A **Non-goal** explicitly identifies something that is not intended to be achieved by the current problem-solving activity.

Examples:

- Replace the existing ERP.
- Rebuild the entire application architecture.
- Automate every procurement decision.
- Eliminate all human approval.

Non-goals help prevent uncontrolled expansion and solution drift.

However, a non-goal does not establish that the excluded matter is irrelevant to the wider problem.

### 9.2.9. Prohibition

A **Prohibition** explicitly disallows an action, condition or outcome.

Examples:

- Do not expose confidential employee data to unauthorized parties.
- Do not execute a payment without the required authorization.
- Do not deploy an artifact that has failed mandatory security checks.

Prohibitions may arise from legal obligations, safety requirements, policy, contractual commitments or explicit governance decisions.

They must not be treated as ordinary preferences.

---

## 9.3. How These Concepts Relate

These concepts are related, but they are not interchangeable.

Consider a company that wants to improve its software delivery process.

| Concept | Example |
|---|---|
| Goal | Improve software delivery |
| Objective | Reduce delivery lead time |
| Requirement | Every production release must have an auditable change record |
| Constraint | Cannot replace the current source-control platform |
| Preference | Prefer self-hosted infrastructure |
| Success criterion | Reduce median lead time by 25% |
| Acceptance criterion | Demonstrate the target over the agreed observation period |
| Non-goal | Replace the ERP and HR systems |
| Prohibition | No production deployment without mandatory authorization |

A useful conceptual relationship is:

```mermaid
flowchart TD
    G["Stakeholder Needs and Goals"]
    O["Objectives"]
    R["Requirements"]
    C["Constraints and Prohibitions"]
    P["Preferences"]
    S["Success Criteria"]
    A["Acceptance Criteria"]

    G --> O
    O --> R
    O --> S
    C --> R
    P --> D["Candidate Evaluation"]
    R --> D
    S --> D
    D --> A
```

This is a conceptual flow, not a mandatory one-way derivation.

Requirements can originate independently from objectives, including legal and safety obligations. Constraints can be discovered through investigation. Success criteria can also expose missing or incorrectly formulated objectives.

DPSE MUST support these relationships without forcing every requirement to originate from a goal.

---

## 9.4. The Means–Ends Distinction

One of the most important principles in problem-solving is separating what someone wants to achieve from how they propose to achieve it.

Consider:

> We need to implement Kubernetes to improve deployment reliability.

There are two distinct statements:

- Desired end: improve deployment reliability.
- Proposed means: implement Kubernetes.

The proposed technology may be appropriate, but it is not logically implied by the objective.

Other approaches may achieve the same result:

- Improve existing orchestration.
- Introduce immutable deployment artifacts.
- Improve health checks and rollback mechanisms.
- Reduce configuration drift.
- Improve capacity management.
- Introduce better failure isolation.

If DPSE converts the proposed means into a mandatory requirement without investigation, it artificially restricts the solution space.

### 9.4.1. Means–ends hierarchy

A useful representation is:

```mermaid
flowchart TD
    G["Improve Service Reliability"]
    M1["Reduce Deployment Failures"]
    M2["Improve Recovery"]
    M3["Reduce Configuration Drift"]

    G --> M1
    G --> M2
    G --> M3

    M1 --> S1["Immutable Artifacts"]
    M1 --> S2["Pre-deployment Validation"]

    M2 --> S3["Automated Rollback"]
    M2 --> S4["Recovery Procedures"]

    M3 --> S5["Configuration Management"]
    M3 --> S6["Environment Consistency"]

    S1 -. "possible means" .-> M1
    S3 -. "possible means" .-> M2
```

The lower-level items may be possible interventions rather than mandatory requirements.

DPSE MUST preserve this distinction.

### 9.4.2. Solution proposals as hypotheses

A proposed solution should initially be represented as a candidate mechanism or hypothesis unless the problem context establishes it as a binding constraint or authorized decision.

For example:

> We must use Kubernetes because our platform standard requires it.

This contains a different situation:

- The technology preference is no longer merely a preference.
- There may be an organizational mandate.
- The mandate itself has provenance and authority.
- DPSE should still distinguish the mandate from the underlying objective.

It should not silently decide that the mandate is invalid, but it may investigate its scope, authority and applicability.

---

## 9.5. Requirement Taxonomy

A robust DPSE architecture requires a richer requirement classification than simply functional and non-functional.

### 9.5.1. Stakeholder requirements

These express what stakeholders need or expect from a system, process or outcome.

Example:

> Developers need to identify why a deployment failed without contacting three separate teams.

This is a stakeholder need. It may later be refined into system requirements.

### 9.5.2. Business requirements

These express organizational outcomes or business capabilities.

Example:

> The organization must reduce the operational cost of software delivery while maintaining agreed service reliability.

### 9.5.3. System requirements

These define required behavior, capability, properties or conditions of a system.

Example:

> The deployment service shall provide a traceable record of every deployment attempt and its final status.

### 9.5.4. Functional requirements

Functional requirements describe what a system or process must do.

Examples:

- Authenticate users.
- Generate deployment artifacts.
- Validate release prerequisites.
- Create purchase orders.
- Notify authorized approvers.
- Record transaction outcomes.

They describe behavior or capabilities.

### 9.5.5. Quality requirements

Quality requirements define required properties of a system or process.

Examples:

- Performance.
- Reliability.
- Availability.
- Security.
- Maintainability.
- Usability.
- Scalability.
- Portability.
- Interoperability.
- Resilience.

A quality requirement needs a context and an evaluation method.

"Highly available" is not yet an adequately defined requirement.

### 9.5.6. Interface requirements

These define required interactions between systems, components, organizations or actors.

Examples:

- The service shall authenticate through the designated OIDC provider.
- The Factory shall receive release events from Forgejo.
- The procurement process shall create purchase orders through the ERP's supported API.

### 9.5.7. Data requirements

These define conditions governing information.

Examples:

- Required data fields.
- Data quality.
- Data lineage.
- Retention.
- Privacy.
- Classification.
- Access.
- Integrity.
- Synchronization.
- Archival.

### 9.5.8. Operational requirements

These define conditions for operating, maintaining and supporting a system.

Examples:

- Recovery procedures.
- Monitoring.
- Backup.
- Incident response.
- Deployment procedures.
- Operational ownership.
- Maintenance windows.

### 9.5.9. Regulatory and contractual requirements

These originate from external obligations.

Examples:

- Statutory obligations.
- Regulatory controls.
- Contractual service commitments.
- Industry standards.
- Licensing restrictions.

DPSE MUST preserve the original authority and applicable scope of these requirements.

### 9.5.10. Safety and security requirements

These define protections against unacceptable harm, failure or unauthorized behavior.

Examples:

- A critical operation must require an authorized approval.
- Sensitive data must not be disclosed outside approved boundaries.
- A system must transition to a safe state when a critical dependency becomes unavailable.

### 9.5.11. Derived requirements

Derived requirements are produced through analysis of higher-level requirements, system architecture, hazards, interfaces or other constraints.

For example:

A stakeholder requirement for secure deployment may generate requirements for:

- Artifact signing.
- Identity verification.
- Deployment authorization.
- Audit logging.
- Secret management.
- Rollback capability.

Derived requirements MUST preserve traceability to their originating rationale.

They MUST NOT be presented as direct stakeholder statements.

---

## 9.6. Requirement Strength and Authority

Two requirements can have identical wording but very different authority.

Consider:

1. "The system must use PostgreSQL."
2. "The system must retain financial records for the legally required retention period."

The first might be an architectural preference, an internal standard or a binding platform decision.

The second may derive from an external legal obligation.

The word "must" alone does not establish the source or strength of a requirement.

DPSE MUST distinguish requirement semantics from requirement authority.

### 9.6.1. Requirement authority classes

A proposed classification:

| Class | Description |
|---|---|
| Legal obligation | Derived from applicable law or regulation |
| Contractual obligation | Derived from an enforceable agreement |
| Safety obligation | Required to prevent unacceptable hazards |
| Organizational policy | Required by an authorized internal policy |
| Governance decision | Required by an authorized decision |
| Stakeholder requirement | Expresses an accepted stakeholder need |
| Derived requirement | Derived from other requirements or analysis |
| Project commitment | Accepted as part of a defined project |
| Preference | Desired but not mandatory |
| Hypothesized requirement | Proposed but not yet validated |

These classes should be accompanied by provenance, jurisdiction, validity and applicable scope.

### 9.6.2. Requirement authority is not priority

A requirement can be mandatory but low in day-to-day implementation priority.

Another can be optional but strategically important.

DPSE SHOULD maintain independent attributes for:

- Authority.
- Mandatory status.
- Priority.
- Risk if unsatisfied.
- Dependency significance.
- Verification cost.
- Temporal urgency.

A universal single ranking would conceal important distinctions.

---

## 9.7. Constraints: What Limits the Solution Space?

Constraints restrict what can be considered acceptable or feasible.

They are among the most important inputs to solution discovery.

A constraint can originate from:

- Physics.
- Mathematics.
- Budget.
- Time.
- Available personnel.
- Technology.
- Infrastructure.
- Contracts.
- Law.
- Policy.
- Organizational authority.
- Environmental conditions.
- Human capabilities.

### 9.7.1. Constraint categories

| Category | Example |
|---|---|
| Physical | Equipment cannot exceed a structural load |
| Mathematical | Resource allocation cannot exceed available capacity |
| Financial | Expenditure must remain within an approved budget |
| Temporal | The migration must complete before a contractual deadline |
| Technical | The system must integrate with an existing interface |
| Resource | Only a limited number of engineers are available |
| Organizational | A department cannot authorize another department's expenditure |
| Legal | Data processing must comply with applicable law |
| Contractual | A vendor interface is available only under a specified agreement |
| Security | Only approved identities may perform privileged actions |
| Environmental | The system must operate under specified environmental conditions |

### 9.7.2. Hard constraints

A **Hard Constraint** is a condition that a candidate must satisfy to be considered admissible under the current problem formulation.

Examples:

- A payment cannot exceed an authorized limit.
- A system must not disclose prohibited information.
- A physical component must fit within a defined space.

A hard constraint is not necessarily immutable.

Its source, authority and validity can be challenged or changed through an appropriate process.

For example, a budget limit may be revised by an authorized decision-maker. A physical constraint may be addressed by changing the system design.

DPSE MUST NOT silently relax a hard constraint merely because doing so makes solution generation easier.

### 9.7.3. Soft constraints

A **Soft Constraint** expresses a desirable condition that may be violated under certain circumstances, subject to an explicit penalty, trade-off or acceptance process.

Example:

> Prefer deployment completion within ten minutes, but longer execution may be accepted when additional validation is necessary.

Soft constraints should not be treated as binary prohibitions.

### 9.7.4. Resource constraints

These limit the availability of resources:

- Money.
- Time.
- People.
- Compute.
- Storage.
- Energy.
- Data.
- Physical space.
- Organizational attention.

A resource constraint may be fixed, estimated, negotiable or dependent on other decisions.

### 9.7.5. Structural constraints

These arise from the architecture or structure of the environment.

Example:

An organization has multiple independently operated systems, each with its own authoritative records and authorization model.

A proposed solution must account for this structure unless the problem explicitly includes changing it.

### 9.7.6. Derived constraints

A constraint may be discovered through analysis rather than directly stated.

For example:

- A latency requirement combined with network distance creates a physical lower bound.
- A data-retention obligation creates a storage requirement.
- A security model creates restrictions on cross-system agent permissions.

Derived constraints MUST identify their derivation and supporting evidence.

### 9.7.7. Constraints versus assumptions

A frequently overlooked distinction:

> We cannot change the ERP.

This may be:

- A contractual prohibition.
- An organizational policy.
- A temporary project decision.
- A budget limitation.
- A stakeholder preference.
- An untested assumption.

DPSE MUST NOT classify it as an immutable hard constraint until its basis has been established or it has been explicitly accepted as binding for the current investigation.

This connects directly to Chapter 6.

---

## 9.8. Objectives and Multi-Objective Problems

Real problems frequently have multiple objectives.

For example, a software delivery system may seek to:

- Minimize delivery time.
- Minimize operational cost.
- Minimize production incidents.
- Maximize reliability.
- Maximize maintainability.
- Improve developer experience.
- Preserve security.

These objectives can conflict.

Faster delivery might require more automation and investment. Stronger controls might introduce additional process time. Lower infrastructure cost might reduce redundancy.

A single objective function may conceal these conflicts.

### 9.8.1. Objective classification

DPSE SHOULD distinguish:

- Primary objectives.
- Secondary objectives.
- Supporting objectives.
- Enabling objectives.
- Threshold objectives.
- Aspirational objectives.
- Conflicting objectives.
- Non-objectives.

These categories describe relationships and roles, not a universal priority hierarchy.

### 9.8.2. Objective direction

Objectives can have different mathematical or qualitative directions:

- Minimize.
- Maximize.
- Maintain within a range.
- Reach a threshold.
- Avoid a prohibited state.
- Improve relative to a baseline.
- Preserve an existing property.

Example:

| Objective | Direction |
|---|---|
| Delivery lead time | Minimize |
| Availability | Maximize or meet threshold |
| Operational expenditure | Minimize |
| Security exposure | Minimize |
| Maintainability | Improve against defined assessment |
| Regulatory compliance | Satisfy mandatory obligations |

Not all objectives have meaningful numerical measurements.

### 9.8.3. Pareto optimality

When objectives conflict, DPSE may need to identify Pareto-efficient candidates.

A candidate is Pareto-dominated if another candidate is at least as good on every relevant objective and strictly better on at least one.

The Pareto frontier contains candidates that cannot be improved on one objective without worsening at least one other objective, within the specified model and candidate set.

<text color="secondary" size="xs">Illustrative two-objective example: lower cost and higher reliability.</text>
<Chart content={{"chartType":"scatter","meta":{"description":"Illustrative candidates only; lower cost and higher reliability are desirable. The plot does not represent empirical measurements."},"xKey":"cost","series":[{"dataKey":"reliability","label":"Candidate reliability"}],"data":[{"cost":2,"reliability":55},{"cost":3,"reliability":68},{"cost":4,"reliability":76},{"cost":5,"reliability":84},{"cost":6,"reliability":88},{"cost":7,"reliability":90},{"cost":3.5,"reliability":61},{"cost":5.5,"reliability":78},{"cost":6.5,"reliability":82}]}}/>

The chart is conceptual. In a real evaluation, DPSE would need defined units, comparable measurements, uncertainty and candidate provenance.

### 9.8.4. Pareto optimality does not select the winner

Pareto analysis can eliminate dominated alternatives, but it does not determine which trade-off is acceptable.

The final decision may require:

- Stakeholder preferences.
- Mandatory thresholds.
- Risk tolerance.
- Budget.
- Regulatory obligations.
- Distributional consequences.
- Human authorization.

DPSE MUST NOT present a Pareto frontier as a complete decision.

---

## 9.9. Success Criteria: Defining What Success Means

Objectives express desired outcomes. Success criteria define how achievement will be recognized.

Without explicit success criteria, a solution may be declared successful because it completed its implementation rather than because it solved the problem.

Consider:

> We automated the deployment pipeline successfully.

This establishes that an implementation activity completed.

It does not establish that:

- Delivery became faster.
- Reliability improved.
- Incidents decreased.
- Operational costs decreased.
- Developers became more productive.
- The original problem was solved.

DPSE MUST distinguish implementation completion from outcome achievement.

### 9.9.1. Types of success criteria

| Type | Example |
|---|---|
| Outcome | Customer onboarding time decreases |
| Performance | API latency remains below an agreed threshold |
| Quality | Defect rates remain within acceptable limits |
| Reliability | Recovery meets the agreed objective |
| Financial | Lifecycle cost remains within the approved range |
| Security | Mandatory controls pass validation |
| Compliance | Applicable obligations are satisfied |
| Operational | Support and recovery procedures are demonstrated |
| Stakeholder | Defined user needs are met |
| Strategic | The intervention contributes to an organizational goal |

### 9.9.2. Quantitative and qualitative criteria

A criterion may be quantitative:

> 99.9% monthly service availability.

Or qualitative:

> The workflow must be understandable to authorized operators without requiring specialist intervention.

Qualitative does not mean arbitrary.

It still requires an assessment method, scope and acceptance authority.

### 9.9.3. Baselines and targets

A meaningful improvement criterion generally requires a baseline.

For example:

- Baseline: median deployment lead time is 90 minutes.
- Target: reduce median deployment lead time to 60 minutes.
- Evaluation period: a defined observation window.
- Population: eligible production deployments.
- Exclusions: explicitly specified exceptional cases.
- Evidence: deployment event records.

Without a baseline and measurement definition, an improvement claim may be impossible to verify.

### 9.9.4. Measurement validity

DPSE MUST examine whether the selected metric actually measures the intended objective.

For example:

If a company measures developer productivity only by the number of commits, developers may increase commit volume without producing greater business value.

This is a form of metric misalignment.

A metric is an operational proxy for an objective, not necessarily the objective itself.

DPSE SHOULD preserve the relationship between:

- Objective.
- Indicator.
- Measurement.
- Interpretation.
- Success criterion.
- Decision.

### 9.9.5. Goodhart's Law and metric distortion

A useful warning is commonly summarized as:

> When a measure becomes a target, it can cease to be a good measure.

DPSE SHOULD identify situations where optimizing a metric can undermine the underlying objective.

For example:

- Minimize incident count by discouraging incident reporting.
- Reduce support costs by making support harder to access.
- Increase deployment frequency by reducing necessary validation.
- Improve employee utilization by eliminating time needed for learning and maintenance.

Success criteria should therefore be accompanied by relevant guardrail measures and checks for unintended behavior.

---

## 9.10. Verification, Validation and Acceptance

These three concepts must be kept distinct.

### 9.10.1. Verification

Verification asks:

> Did we build or perform what was specified?

Examples:

- Does the API satisfy its schema?
- Does the deployment process enforce the required approval?
- Does the system meet the specified latency threshold?
- Does the generated report contain all required fields?

Verification checks conformance to defined requirements.

### 9.10.2. Validation

Validation asks:

> Does the resulting system, process or outcome actually meet the intended need?

A system can satisfy every documented requirement and still fail to solve the original problem.

For example:

A new onboarding application may work exactly as specified but fail to reduce onboarding time because the primary delays occur in external identity verification.

Validation examines whether the solution is appropriate for the actual problem and context.

### 9.10.3. Acceptance

Acceptance asks:

> Has the authorized party formally accepted this result under the applicable decision process?

Acceptance may depend on:

- Verification results.
- Validation results.
- Outstanding risks.
- Contractual obligations.
- Operational readiness.
- Human approval.
- Explicit exceptions.

DPSE MUST NOT collapse verification, validation and acceptance into one status.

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

The process may loop. Validation can expose missing or incorrect requirements, triggering a revision to the problem representation.

---

## 9.11. Requirement Quality and Formalization

A requirement that cannot be interpreted consistently or evaluated reliably is a weak foundation for deterministic execution.

DPSE SHOULD evaluate requirement quality before treating requirements as executable contracts.

### 9.11.1. Requirement quality dimensions

A requirement should be:

- Necessary.
- Clear.
- Unambiguous.
- Consistent.
- Feasible.
- Verifiable or otherwise assessable.
- Traceable.
- Scoped.
- Attributable.
- Non-duplicative.
- Internally coherent.
- Appropriately prioritized.

Not every requirement can be fully quantitative, but every material requirement should have an assessment approach.

### 9.11.2. Example of a weak requirement

> The system should be fast, secure and easy to use.

Problems:

- "Fast" has no defined workload or threshold.
- "Secure" has no threat model or security criteria.
- "Easy to use" has no user population or assessment method.
- The three qualities may conflict.
- No authority or provenance is identified.

### 9.11.3. Refined requirements

A more precise set might be:

- Under the defined workload, the API shall meet the agreed response-time threshold at the specified percentile.
- Privileged operations shall require authenticated identities with explicitly authorized permissions.
- The workflow shall enable the defined operator population to complete the specified task under the agreed usability evaluation procedure.

The exact thresholds and evaluation methods must be established from the problem context rather than invented.

### 9.11.4. Requirement decomposition

A high-level requirement may need decomposition.

Example:

> The Factory must execute enterprise processes securely.

Potential derived requirements:

1. Every execution must have an identifiable initiating principal.
2. Every executor must have a defined identity.
3. Every external command must be subject to authorization.
4. Privileged actions must be restricted by scope.
5. Approval requirements must be enforced.
6. Execution outcomes must be auditable.
7. Failed actions must have defined recovery behavior.

Decomposition must preserve traceability to the original requirement and rationale.

---

## 9.12. Requirement Conflicts, Inconsistency and Satisfiability

A collection of individually reasonable requirements may be collectively impossible.

Consider:

- The system must never reject a valid request.
- The system must never accept an invalid request.
- The system must operate with incomplete or contradictory input.
- The system must always produce an immediate answer.

Depending on the definitions and operating conditions, these requirements may be mutually incompatible.

DPSE MUST evaluate requirement sets collectively, not merely one requirement at a time.

### 9.12.1. Requirement conflict types

| Type | Example |
|---|---|
| Logical | A condition and its negation are both required |
| Resource | Required capacity exceeds available resources |
| Temporal | Two mutually exclusive deadlines apply |
| Technical | Required interface behaviors are incompatible |
| Security | Required access conflicts with mandatory access restrictions |
| Performance | Latency target conflicts with required processing complexity |
| Organizational | Two departments impose incompatible approval rules |
| Value | One requirement prioritizes privacy while another demands unrestricted data access |
| Scope | A required capability falls outside the authorized intervention boundary |

### 9.12.2. Constraint satisfaction

Some requirements can be represented as formal constraints.

A candidate solution can then be tested for satisfiability.

For example:

\[
x + y \leq 100
\]

\[
x \geq 60
\]

\[
y \geq 50
\]

These conditions cannot all be satisfied simultaneously.

A deterministic constraint solver can establish the inconsistency.

However, it cannot independently determine whether the budget limit should increase or which stakeholder's requirement should take precedence.

That remains a decision requiring authority and context.

### 9.12.3. Satisfiability versus desirability

A solution that satisfies all formal constraints is not automatically desirable.

It may still:

- Produce poor stakeholder outcomes.
- Be too expensive to maintain.
- Create unacceptable operational complexity.
- Have unmodeled risks.
- Depend on unsupported assumptions.
- Fail to address the underlying problem.

Satisfiability establishes admissibility relative to a model, not overall quality.

---

## 9.13. Requirement Traceability and Change Management

Requirements must remain connected to their origins and downstream use.

A requirement should be traceable to:

- The original stakeholder statement.
- The underlying objective.
- The relevant problem formulation.
- Its source and authority.
- Supporting evidence.
- Assumptions.
- Constraints.
- Derived requirements.
- Solution components.
- Verification procedures.
- Acceptance decisions.

### 9.13.1. Traceability graph

```mermaid
flowchart TD
    ST["Stakeholder Need"]
    OBJ["Objective"]
    REQ["Requirement"]
    DER["Derived Requirement"]
    SOL["Solution Component"]
    TEST["Verification Test"]
    VAL["Validation Evidence"]
    DEC["Acceptance Decision"]

    ST --> OBJ
    OBJ --> REQ
    REQ --> DER
    DER --> SOL
    SOL --> TEST
    TEST --> VAL
    VAL --> DEC
```

The graph is not necessarily linear.

One objective may produce multiple requirements. One requirement may support multiple objectives. A solution component may satisfy several requirements.

DPSE SHOULD support many-to-many relationships.

### 9.13.2. Requirement lifecycle

A proposed lifecycle:

1. Captured.
2. Classified.
3. Attributed.
4. Analyzed.
5. Clarified.
6. Derived or refined.
7. Reviewed.
8. Accepted for the current baseline.
9. Implemented or addressed.
10. Verified.
11. Validated.
12. Accepted, waived or rejected.
13. Superseded or retired.

A requirement may be challenged or invalidated at any stage.

### 9.13.3. Change impact analysis

If a requirement changes, DPSE SHOULD identify affected:

- Objectives.
- Constraints.
- Assumptions.
- Solution candidates.
- Architecture decisions.
- Test cases.
- Validation results.
- Acceptance records.

A changed requirement MUST NOT silently preserve a verification result that depended on its earlier version.

### 9.13.4. Baselines

A **Requirement Baseline** is an explicitly identified, versioned set of requirements accepted for a defined purpose.

Baselines support:

- Reproducible evaluation.
- Change control.
- Project authorization.
- Conformance assessment.
- Historical decision reconstruction.

A baseline does not imply that requirements can never change. It establishes which version governed a particular activity or decision.

---

## 9.14. From Requirements to Executable Contracts

This section establishes an important connection between Volume I and the later deterministic execution architecture.

A requirement can be transformed into an executable contract when its semantics and verification conditions are sufficiently formalized.

For example:

**Requirement:** Every production deployment must be associated with an authorized approval.

This may generate:

- A required identity relationship.
- An approval policy.
- A deployment precondition.
- A policy enforcement operation.
- An audit record.
- A conformance test.

A possible logical contract is:

\[
Deploy(x) \Rightarrow AuthorizedApproval(x)
\]

This is only an abstract logical statement. A production implementation must define the identity, scope, policy version, authorization context and evidence requirements.

### 9.14.1. Requirement automation classes

Not all requirements can be verified in the same way.

| Class | Typical evaluation |
|---|---|
| Deterministically verifiable | Schema, arithmetic, policy and state checks |
| Empirically verifiable | Performance, reliability and user behavior |
| Simulation-verifiable | Capacity, failure and scenario behavior |
| Expert-assessed | Maintainability, usability and architectural quality |
| Normatively assessed | Fairness, legitimacy and ethical acceptability |
| Authority-dependent | Formal approval, risk acceptance and consent |

A single requirement may need several evaluation methods.

### 9.14.2. Requirement-to-contract pipeline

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

    SRC --> SEM
    SEM --> AUTH
    AUTH --> FORM
    FORM --> DER
    DER --> CONTRACT
    CONTRACT --> TEST
    TEST --> RESULT
    RESULT --> ACCEPT
```

The transformation must preserve the original meaning and authority.

A language model may assist with requirement extraction and refinement, but deterministic structural validation and explicit approval must govern promotion into an authoritative baseline.

---

## 9.15. A Unified Logical Model

The concepts developed in this chapter suggest a logical **Objective and Requirement Model (ORM)**.

This is a proposed DPSE subsystem model, not a reference to the established Object-Relational Mapping meaning of ORM.

Its purpose is to maintain the relationship between desired outcomes, obligations, constraints, preferences and evaluation conditions.

### 9.15.1. Core object types

The model SHOULD support:

- Goal.
- Objective.
- Requirement.
- Constraint.
- Preference.
- Non-goal.
- Prohibition.
- Success criterion.
- Acceptance criterion.
- Indicator.
- Measurement definition.
- Baseline.
- Target.
- Waiver.
- Exception.
- Verification method.
- Validation method.
- Acceptance decision.

### 9.15.2. Core relationships

It SHOULD support relationships such as:

- Derived from.
- Supports.
- Contributes to.
- Refines.
- Decomposes into.
- Constrains.
- Conflicts with.
- Satisfies.
- Verifies.
- Validates.
- Measures.
- Accepts.
- Waives.
- Supersedes.
- Depends on.
- Prohibits.
- Requires approval from.

### 9.15.3. Proposed object structure

A requirement object might logically contain:

| Attribute | Meaning |
|---|---|
| Requirement ID | Stable identity |
| Statement | Normalized requirement |
| Original source | Source statement or document |
| Requirement type | Functional, quality, interface, data, etc. |
| Authority class | Legal, contractual, policy, stakeholder, derived |
| Mandatory status | Mandatory, conditional, preferred, optional |
| Priority | Relative implementation or decision priority |
| Scope | Applicable system, process or population |
| Rationale | Why the requirement exists |
| Derivation | Parent objectives or requirements |
| Conditions | Preconditions and applicability |
| Evidence | Supporting sources |
| Assumptions | Unverified dependencies |
| Verification method | How conformance is evaluated |
| Acceptance authority | Who may accept the result |
| Version | Historical identity and change state |

The model must also represent uncertainty and disputed status. A requirement that has been proposed but not accepted must not be treated as equivalent to an approved requirement.

---

## 9.16. Requirement Prioritization

Not every requirement can necessarily be implemented or satisfied simultaneously within the available resources.

DPSE therefore needs prioritization mechanisms, but prioritization must not be confused with authority or admissibility.

A low-priority legal obligation does not become optional. A high-priority preference does not automatically override a mandatory security constraint.

### 9.16.1. Independent prioritization dimensions

DPSE SHOULD assess requirements using multiple dimensions:

| Dimension | Question |
|---|---|
| Authority | Who or what establishes this requirement? |
| Mandatory status | Is satisfaction compulsory? |
| Strategic contribution | How much does it contribute to important objectives? |
| Risk reduction | What risk does it mitigate? |
| Dependency significance | Which other requirements depend on it? |
| Urgency | When must it be satisfied? |
| Cost | What resources are required? |
| Uncertainty | How well understood is the requirement? |
| Reversibility | How costly is it to change later? |
| Stakeholder impact | Who benefits or bears consequences? |

These dimensions SHOULD remain separately inspectable.

### 9.16.2. Prioritization methods

Different methods may be appropriate for different situations:

- MoSCoW: Must, Should, Could, Won't.
- Weighted scoring: compare alternatives using explicit criteria and weights.
- Analytic Hierarchy Process (AHP): derive relative priorities through pairwise comparisons.
- Multi-Criteria Decision Analysis (MCDA): evaluate alternatives across multiple criteria.
- Risk-based prioritization: prioritize based on potential consequences.
- Dependency-based prioritization: address prerequisites before dependent requirements.
- Cost of Delay: examine the consequences of postponing a requirement.

No method should be treated as universally appropriate.

In particular, DPSE MUST NOT apply a numerical prioritization formula to mandatory requirements in a way that allows them to be traded away.

### 9.16.3. Priority versus feasibility

A requirement can be:

- Highly important and feasible.
- Highly important and infeasible under current conditions.
- Low priority but mandatory.
- Desirable but disproportionately expensive.
- Feasible only if another constraint changes.

DPSE SHOULD expose these situations instead of hiding them behind one priority ranking.

---

## 9.17. Feasibility and Requirement Readiness

A requirement may be clearly written but still not be ready for implementation or evaluation.

For example:

> The platform must support high availability.

This requirement is understandable at a general level, but it is insufficiently specified to determine:

- The required availability.
- The relevant service boundary.
- The observation period.
- Planned maintenance treatment.
- Failure conditions.
- Measurement source.
- Recovery expectations.
- Acceptance authority.

DPSE SHOULD evaluate requirement readiness separately from problem readiness.

### 9.17.1. Proposed readiness dimensions

1. Semantic clarity.
2. Source attribution.
3. Authority validity.
4. Scope definition.
5. Applicability.
6. Consistency with other requirements.
7. Feasibility.
8. Verification method.
9. Acceptance conditions.
10. Traceability.
11. Assumption exposure.
12. Change sensitivity.

### 9.17.2. Readiness states

| State | Meaning |
|---|---|
| Captured | Original statement exists |
| Understood provisionally | Meaning has been interpreted but needs confirmation |
| Clarification required | Material ambiguity remains |
| Under analysis | Dependencies and feasibility are being examined |
| Conflicted | Inconsistency with another requirement or constraint exists |
| Ready for baseline | Sufficiently defined and authorized for the stated purpose |
| Rejected | Not accepted as applicable or legitimate |
| Superseded | Replaced by a newer version |
| Waived | Explicitly excepted by an authorized decision |

These states describe lifecycle status, not a universal quality score.

---

## 9.18. Waivers, Exceptions and Changes to Constraints

Sometimes an approved requirement cannot be satisfied, or a constraint must be changed.

DPSE MUST distinguish a legitimate, authorized exception from silently ignoring a requirement.

A waiver or exception SHOULD identify:

- The affected requirement.
- The reason for the exception.
- The requesting party.
- The approving authority.
- The affected scope.
- The duration.
- The risks introduced.
- The compensating controls, if any.
- The conditions for expiration or review.
- The evidence supporting the decision.

A waiver does not erase the original requirement.

It creates a traceable exception to its application.

### 9.18.1. Constraint negotiation

A constraint may sometimes be changed through an authorized process.

For example:

- An approved budget may be increased.
- A deadline may be renegotiated.
- An architectural standard may be revised.
- A vendor dependency may be replaced.

DPSE SHOULD distinguish:

1. Constraint cannot be changed.
2. Constraint can be changed but requires authorization.
3. Constraint is negotiable.
4. Constraint is an unverified assumption.
5. Constraint is deliberately fixed for the current investigation.

This distinction is valuable for solution discovery.

An apparently impossible problem may become feasible when a negotiable constraint is reconsidered.

---

## 9.19. Relationship to Earlier Chapters and DPSE Engines

The Objective and Requirement Model connects the foundational work developed so far.

### PUFE

PUFE extracts and distinguishes goals, needs, requirements, preferences, proposed solutions, constraints and non-goals from original inputs.

It identifies missing success criteria and requirement conflicts.

### PRT

PRT preserves the semantic, epistemic and provenance relationships among these objects.

It maintains versioned requirements, their sources, their authority and their relationship to the problem formulation.

### Problem Intelligence Engine

This engine examines:

- Whether objectives correctly reflect the underlying need.
- Whether requirements are derived from justified objectives.
- Whether constraints are genuine and applicable.
- Whether objectives conflict.
- Whether success criteria measure the intended outcomes.

### Solution Discovery Engine

This engine generates candidate solutions subject to applicable constraints and mandatory requirements.

It should explore alternative means rather than overfitting to an initially proposed implementation.

### Validation and Decision Intelligence

This engine evaluates:

- Requirement satisfaction.
- Objective achievement.
- Constraint violations.
- Quality trade-offs.
- Stakeholder outcomes.
- Evidence sufficiency.
- Acceptance conditions.

### Methodology Intelligence Layer

MIL selects appropriate techniques for:

- Requirements elicitation.
- Requirements engineering.
- Constraint analysis.
- Objective decomposition.
- Multi-objective optimization.
- Satisfiability checking.
- Verification and validation.
- Acceptance planning.

---

## 9.20. Normative Requirements

### 9.20.1. Semantic distinction requirements

| ID | Requirement |
|---|---|
| OBJ-REQ-001 | DPSE MUST distinguish goals, objectives, requirements, constraints, preferences, non-goals and prohibitions. |
| OBJ-REQ-002 | DPSE MUST distinguish desired outcomes from proposed mechanisms. |
| OBJ-REQ-003 | DPSE MUST preserve the original source and attribution of requirements. |
| OBJ-REQ-004 | DPSE MUST distinguish stakeholder requirements from derived requirements. |
| OBJ-REQ-005 | DPSE MUST preserve the authority and applicability of each material requirement. |
| OBJ-REQ-006 | DPSE MUST distinguish mandatory obligations from preferences. |
| OBJ-REQ-007 | DPSE MUST support quantitative and qualitative objectives. |
| OBJ-REQ-008 | DPSE MUST support multiple objectives and conflicting objectives. |
| OBJ-REQ-009 | DPSE MUST distinguish constraints from assumptions. |
| OBJ-REQ-010 | DPSE MUST distinguish requirement priority from requirement authority. |

### 9.20.2. Objective and constraint requirements

| ID | Requirement |
|---|---|
| OBJ-REQ-011 | DPSE MUST support hierarchical objective models. |
| OBJ-REQ-012 | DPSE MUST support means-ends relationships. |
| OBJ-REQ-013 | DPSE MUST support hard and soft constraints. |
| OBJ-REQ-014 | DPSE MUST support resource, technical, temporal, legal and organizational constraints. |
| OBJ-REQ-015 | DPSE MUST preserve the provenance of derived constraints. |
| OBJ-REQ-016 | DPSE MUST identify conflicts among objectives, requirements and constraints. |
| OBJ-REQ-017 | DPSE SHOULD support formal satisfiability analysis where requirements can be expressed formally. |
| OBJ-REQ-018 | DPSE MUST distinguish formal satisfiability from overall solution desirability. |
| OBJ-REQ-019 | DPSE MUST NOT silently relax a mandatory constraint. |
| OBJ-REQ-020 | DPSE SHOULD identify negotiable constraints and the authority required to change them. |

### 9.20.3. Success and acceptance requirements

| ID | Requirement |
|---|---|
| OBJ-REQ-021 | DPSE MUST support explicit success criteria for material objectives. |
| OBJ-REQ-022 | DPSE MUST distinguish objectives from their measurement indicators. |
| OBJ-REQ-023 | DPSE SHOULD preserve measurement baselines, targets and observation periods. |
| OBJ-REQ-024 | DPSE MUST distinguish implementation completion from outcome achievement. |
| OBJ-REQ-025 | DPSE MUST distinguish verification, validation and acceptance. |
| OBJ-REQ-026 | DPSE MUST identify the authority responsible for consequential acceptance decisions. |
| OBJ-REQ-027 | DPSE SHOULD identify potential metric distortion and unintended optimization incentives. |
| OBJ-REQ-028 | DPSE SHOULD evaluate stakeholder-specific and distributional outcomes. |

### 9.20.4. Lifecycle and execution requirements

| ID | Requirement |
|---|---|
| OBJ-REQ-029 | DPSE MUST support requirement traceability across the problem-solving lifecycle. |
| OBJ-REQ-030 | DPSE MUST version requirements and requirement baselines. |
| OBJ-REQ-031 | DPSE MUST identify downstream artifacts affected by material requirement changes. |
| OBJ-REQ-032 | DPSE MUST preserve authorized waivers and exceptions without deleting original requirements. |
| OBJ-REQ-033 | DPSE MUST support requirement readiness assessment. |
| OBJ-REQ-034 | DPSE MUST distinguish accepted requirements from proposed or hypothesized requirements. |
| OBJ-REQ-035 | DPSE SHOULD support transformation of sufficiently formalized requirements into executable or assessable contracts. |
| OBJ-REQ-036 | DPSE MUST preserve the distinction between deterministic verification and assessments requiring empirical or human judgment. |

---

## 9.21. Verification and Conformance Tests

| Test | Expected behavior |
|---|---|
| OBJ-T01 | Given a goal and a proposed technology, the system does not automatically classify the technology as a requirement. |
| OBJ-T02 | Given a stakeholder preference, the system does not treat it as a mandatory constraint. |
| OBJ-T03 | Given a legal obligation, the system preserves its authority and applicability. |
| OBJ-T04 | Given two requirements with incompatible conditions, the system identifies the conflict. |
| OBJ-T05 | Given an unverified constraint, the system can retain it as an assumption pending investigation. |
| OBJ-T06 | Given multiple objectives, the system can represent their relationships and conflicts. |
| OBJ-T07 | Given a proposed solution, the system can identify which objectives it is intended to satisfy. |
| OBJ-T08 | Given a qualitative objective, the system can represent an appropriate qualitative assessment method. |
| OBJ-T09 | Given a quantitative success criterion, the system can preserve its measurement definition, baseline and target. |
| OBJ-T10 | Given a metric that can be gamed, the system can identify potential divergence between the metric and the underlying objective. |
| OBJ-T11 | Given a formally satisfiable requirement set, the system does not automatically declare the solution desirable. |
| OBJ-T12 | Given an unsatisfiable constraint set, the system identifies the inconsistency without arbitrarily relaxing a constraint. |
| OBJ-T13 | Given a requirement derived from another requirement, the system preserves derivation traceability. |
| OBJ-T14 | Given a requirement change, the system identifies affected tests and previous validation results. |
| OBJ-T15 | Given a waiver, the system preserves the original requirement and records the authorized exception. |
| OBJ-T16 | Given an implementation that satisfies requirements but fails the underlying objective, the system distinguishes verification success from validation failure. |
| OBJ-T17 | Given an approval, the system distinguishes formal acceptance from technical verification. |
| OBJ-T18 | Given a proposed requirement without authority or stakeholder confirmation, the system does not treat it as an accepted baseline requirement. |
| OBJ-T19 | Given a preference with no explicit weight, the system does not invent a numerical utility weight. |
| OBJ-T20 | Given a requirement with no defensible evaluation method, the system identifies the verification gap. |
| OBJ-T21 | Given an exception that has expired, the system does not continue treating it as currently authorized. |
| OBJ-T22 | Given an aggregate improvement that conceals harm to a stakeholder group, the system can expose the distributional difference. |

---

## 9.22. Failure Modes

| ID | Failure | Consequence |
|---|---|---|
| OBJ-F01 | Means-ends confusion | Proposed solution becomes a false requirement |
| OBJ-F02 | Requirement inflation | Preferences and suggestions become mandatory |
| OBJ-F03 | Authority confusion | Requirement strength is inferred from wording alone |
| OBJ-F04 | Constraint laundering | An assumption is presented as an immutable constraint |
| OBJ-F05 | Objective collapse | Multiple objectives are reduced to one metric |
| OBJ-F06 | Metric substitution | Indicator is mistaken for the intended outcome |
| OBJ-F07 | Metric gaming | Optimization damages the underlying objective |
| OBJ-F08 | Requirement ambiguity | Different implementations satisfy different interpretations |
| OBJ-F09 | Requirement contradiction | Mutually incompatible conditions remain undetected |
| OBJ-F10 | False satisfiability | Formal constraint satisfaction is mistaken for overall success |
| OBJ-F11 | Priority-authority confusion | Mandatory obligations are traded away through ranking |
| OBJ-F12 | Acceptance conflation | Verification, validation and acceptance are treated as identical |
| OBJ-F13 | Requirement drift | Implementation changes without updating the authoritative baseline |
| OBJ-F14 | Traceability loss | Requirements become disconnected from their rationale |
| OBJ-F15 | Waiver laundering | An exception is treated as permanent removal of the original obligation |
| OBJ-F16 | False precision | Unsupported numeric targets or preference weights are introduced |
| OBJ-F17 | Outcome blindness | Project completion is treated as proof of problem resolution |
| OBJ-F18 | Distributional blindness | Aggregate results conceal concentrated negative consequences |

---

## 9.23. Research Foundations

The following references provide relevant intellectual and engineering foundations.

1. **ISO/IEC/IEEE 29148 — Requirements Engineering.** A primary reference for requirements processes, stakeholder needs, requirements definition, traceability and verification.

2. **ISO/IEC/IEEE 15288 — Systems and Software Engineering: System Life Cycle Processes.** Relevant to stakeholder needs, system requirements, architecture, verification, validation and lifecycle management.

3. **<Entity value="E. W. Dijkstra" category="people"/> — *A Discipline of Programming* (1976).** Foundational ideas concerning formal reasoning and program correctness.

4. **<Entity value="Edsger Dijkstra" category="people"/> and formal methods research traditions.** Useful for the distinction between specified properties and demonstrated correctness.

5. **<Entity value="Ralph Keeney" category="people"/> and <Entity value="Howard Raiffa" category="people"/> — *Decisions with Multiple Objectives* (1976).** Multi-objective decision analysis and preference modelling.

6. **<Entity value="Thomas Saaty" category="people"/> — *The Analytic Hierarchy Process* (1980).** Structured prioritization and pairwise comparison.

7. **<Entity value="Thomas L. Saaty" category="people"/> — Decision-making methodologies and AHP literature.** Useful for examining structured priority derivation and its limitations.

8. **<Entity value="Frederick Brooks" category="people"/> — *The Mythical Man-Month* (1975; anniversary edition 1995).** Relevant to software project constraints, complexity and the difference between activity and productivity.

9. **<Entity value="Donald Knuth" category="people"/> — *The Art of Computer Programming*.** A useful foundation for rigorous algorithmic specification and measurable properties.

10. **<Entity value="Charles Goodhart" category="people"/> — research on monetary policy and the principle commonly known as Goodhart's Law.** Relevant to the risks of turning indicators into optimization targets.

11. **<Entity value="Marilyn Strathern" category="people"/> — *Improving Ratings: Audit in the British University System* (1997).** A useful source for understanding how measurement and accountability systems can change the behavior they measure.

---

## 9.24. Open Research and Design Questions

| ID | Open question |
|---|---|
| OBJ-OPEN-001 | How should DPSE distinguish a genuinely mandatory requirement from an organizational convention incorrectly treated as mandatory? |
| OBJ-OPEN-002 | How should requirements derived from conflicting stakeholder objectives be reconciled without suppressing the original disagreement? |
| OBJ-OPEN-003 | How should DPSE represent objectives that cannot be meaningfully measured? |
| OBJ-OPEN-004 | How should objective weights be elicited and validated without introducing false precision? |
| OBJ-OPEN-005 | How should the system reason about objectives that are context-dependent or change over time? |
| OBJ-OPEN-006 | How should it detect Goodhart-style metric distortion before it produces harmful behavior? |
| OBJ-OPEN-007 | How should requirements be prioritized when resource constraints make simultaneous satisfaction impossible? |
| OBJ-OPEN-008 | How should DPSE represent obligations that apply only to particular jurisdictions, entities or operating conditions? |
| OBJ-OPEN-009 | How should formal constraint solvers interact with qualitative and normative requirements? |
| OBJ-OPEN-010 | How should success criteria be designed when outcomes have delayed effects or cannot be causally attributed to one intervention? |
| OBJ-OPEN-011 | How should requirements be versioned when their interpretation changes without their original wording changing? |
| OBJ-OPEN-012 | How should DPSE determine when a requirement is sufficiently specified to become an executable contract? |

---

## 9.25. Chapter Conclusion

This chapter establishes the formal bridge between problem understanding and solution evaluation.

The distinction between objectives, requirements and constraints is not merely a documentation concern. It determines what candidate solutions are allowed, what they should optimize, how they will be evaluated and who can accept their results.

The essential principles are:

1. **Ends before means:** DPSE MUST distinguish desired outcomes from proposed implementations.
2. **Semantic precision:** Goals, objectives, requirements, constraints, preferences and prohibitions MUST remain distinct.
3. **Authority preservation:** Every material requirement MUST retain its source and authority.
4. **Constraint integrity:** Mandatory constraints MUST NOT be silently relaxed.
5. **Objective plurality:** DPSE MUST support competing objectives and explicit trade-offs.
6. **Measurable success:** Material objectives SHOULD have defensible success criteria.
7. **Metric integrity:** Indicators MUST NOT be mistaken for the outcomes they approximate.
8. **Satisfiability:** Requirement sets SHOULD be checked for consistency and feasibility.
9. **Traceability:** Requirements MUST remain linked to their rationale, evidence, implementation and evaluation.
10. **Independent validation:** Satisfying requirements MUST NOT be mistaken for proving that the original problem has been solved.

The most important consequence is this:

**A solution is not successful merely because it satisfies the conditions someone wrote down. It is successful only to the extent that it achieves the intended outcomes, respects legitimate obligations, and produces acceptable consequences under the actual problem context.**

---

## Volume I — Progress

<box border radius="lg" padding={3} gap={2}>
  **Foundational chapters drafted**

  <list marker="number" gap={2}>
    <list-item>Nature of Problems</list-item>
    <list-item>Problem Representation Theory</list-item>
    <list-item>Semantic Ontology</list-item>
    <list-item>Epistemic Foundations, Evidence and Uncertainty</list-item>
    <list-item>Assumptions, Hypotheses and Unknowns</list-item>
    <list-item>Problem Boundaries, Scope and System Context</list-item>
    <list-item>Stakeholders, Perspectives, Values and Authority</list-item>
    <list-item>Objectives, Requirements, Constraints and Success Criteria</list-item>
  </list>
  <badge color="success">Chapter 9 draft completed</badge>
  <text color="secondary" size="xs">Drafts remain subject to cross-chapter consistency review, formalization and conformance validation.</text>
</box>

# Next: Chapter 10 — Causality, Root Causes and Problem Dynamics

This is a particularly important transition.

So far, we have established how to describe a problem and define what success means. But description alone does not explain why the problem exists or what sustains it.

Chapter 10 will investigate:

- Symptoms, events, conditions, mechanisms and root causes.
- Correlation versus causation.
- Causal graphs and dependency graphs.
- Necessary, sufficient and contributing causes.
- Feedback loops and dynamic behavior.
- Root-cause analysis and its limitations.
- Causal inference and counterfactual reasoning.
- Multiple interacting causes.
- Delayed effects and nonlinear behavior.
- Causal uncertainty and competing causal hypotheses.
- How to avoid treating the first plausible explanation as the root cause.

The central question will be:

**What mechanisms actually produce and sustain the problem, and what evidence would justify intervening in those mechanisms?**
