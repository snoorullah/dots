# Turn 23

## USER

lets proceed with the next

## ASSISTANT

# Volume I — Foundations of Deterministic Problem Solving

# Chapter 7 — Problem Boundaries, Scope and System Context

<text color="secondary" weight="medium" size="sm">Specification Draft 0.1 · Foundational Architecture</text>

## 7.1. Purpose

A problem can be represented accurately, supported by evidence, and analyzed rigorously—and still produce a fundamentally wrong solution because the boundary of the problem was defined incorrectly.

Consider a company experiencing frequent delays in software releases.

An initial formulation might be:

> The deployment pipeline is too slow.

The organization might then optimize CI/CD execution, purchase faster infrastructure, introduce caching, or parallelize builds.

But what if the actual delay originates from security approvals, unclear ownership, manual change-management procedures, environment provisioning, or dependencies on another team?

The deployment pipeline may be slow, but the pipeline itself may not be the principal problem.

Now consider a more subtle possibility: speeding up deployments increases the rate at which defects reach production, increasing incident-response costs and reducing overall organizational performance.

A narrowly defined solution could improve one subsystem while making the wider system worse.

This is the central concern of this chapter:

**DPSE MUST establish and continuously evaluate the boundary within which a problem is understood, investigated and solved.**

A problem boundary determines:

- Which entities, processes and conditions are considered part of the problem.
- Which external entities and conditions must nevertheless be considered.
- Which stakeholders and affected parties matter.
- Which relationships and dependencies must be represented.
- Which effects, costs and risks are included in evaluation.
- Which time horizons are relevant.
- Which interventions are permitted.
- Which exclusions are deliberate and justified.

A boundary is not merely a project scope or a list of included features. It is an explicit statement about what the reasoning process considers relevant.

### 7.1.1. The fundamental principle

DPSE MUST NOT equate:

1. What the user mentions.
2. What the organization initially believes is relevant.
3. What is inside the current system boundary.
4. What is inside the authorized scope of intervention.
5. What is causally relevant to the problem.
6. What must be considered when evaluating a solution.

These are different concepts.

Something may be outside the system boundary but still materially affect the system. Something may be inside the system boundary but outside the authority of the person solving the problem. Something may be outside the project scope but still produce a consequential externality.

The architecture must preserve these distinctions.

---

## 7.2. Foundational Concepts and Definitions

Before defining boundary management mechanisms, DPSE needs a precise vocabulary.

### 7.2.1. Situation

A **Situation** is the broader state of affairs within which a perceived or actual problem exists.

It can contain:

- People and organizations.
- Physical and digital systems.
- Processes and activities.
- Resources and limitations.
- Events and historical conditions.
- Relationships and dependencies.
- Environmental conditions.
- Competing objectives and interests.

A situation is not necessarily problematic.

It becomes relevant to problem-solving when an actor perceives, experiences, predicts or establishes a condition that conflicts with some objective, value, expectation or requirement.

### 7.2.2. System

A **System** is a set of interacting or interdependent elements considered together for a particular purpose.

A system may be:

- Physical.
- Biological.
- Social.
- Organizational.
- Technical.
- Economic.
- Informational.
- Socio-technical.
- A combination of these.

The system is not necessarily a naturally isolated object. Its boundary is often defined by an observer, designer, organization or analytical purpose.

For example, an organization's software delivery system might include developers, repositories, CI/CD infrastructure, security controls, release processes, operational teams and production environments.

Whether finance, HR, customer support or external vendors belong in the same system depends on the question being investigated.

### 7.2.3. System-of-Interest

The **System-of-Interest (SoI)** is the system selected as the primary object of analysis, intervention, development or evaluation.

It answers:

> Which system are we primarily trying to understand or change?

The SoI MUST be identified in relation to the purpose of the investigation.

It MUST NOT automatically be equated with the organizational department, software application, physical asset or project that originally reported the problem.

For example:

- If investigating build performance, the SoI may be the build and execution pipeline.
- If investigating release delays, the SoI may be the wider software delivery process.
- If investigating delivery predictability, the SoI may include planning, development, review, security, release and operational feedback.

The system selected as the SoI may change when new evidence reveals that the original boundary was inadequate.

### 7.2.4. Problem Boundary

The **Problem Boundary** defines the portion of the situation and its relationships that DPSE considers relevant to understanding and addressing a particular problem.

It specifies:

- Included entities and conditions.
- Excluded entities and conditions.
- Relevant relationships across the boundary.
- Boundary assumptions.
- The rationale for inclusion and exclusion.
- Conditions under which the boundary must be reconsidered.

The problem boundary is analytical. It determines what the reasoning process must consider.

### 7.2.5. System Boundary

The **System Boundary** distinguishes the elements considered part of the System-of-Interest from its external environment.

It answers:

> What is considered part of the system under analysis?

A system boundary is not the same as a problem boundary.

For example, a production application may be the System-of-Interest, while the problem boundary includes the cloud provider, customer network conditions, identity provider and upstream services because these external elements influence application availability.

### 7.2.6. Scope Boundary

The **Scope Boundary** defines what a particular investigation, project, intervention or execution activity is authorized or expected to address.

It answers:

> What are we actually undertaking to change or accomplish?

A problem can be understood more broadly than the intervention scope.

For example, an investigation may establish that release delays are caused by organizational approval policies, but the engineering team's authorized scope may only include automating the evidence collection required by those policies.

DPSE MUST preserve the distinction between understanding the wider problem and being authorized to intervene in every part of it.

### 7.2.7. Context Boundary

The **Context Boundary** defines the external conditions, entities, interfaces and relationships that must be considered to understand the System-of-Interest and its behavior.

It includes relevant:

- External actors.
- Systems and services.
- Environmental conditions.
- Regulatory requirements.
- Market conditions.
- Dependencies.
- Infrastructure.
- Events and influences.

The context boundary is not a statement that everything inside it is controllable.

### 7.2.8. Analytical Boundary

The **Analytical Boundary** defines what is included in a particular model, investigation, calculation, simulation or evaluation.

Different analytical activities may legitimately use different boundaries.

For example:

- A performance model may focus on CPU, memory and network behavior.
- A financial model may include infrastructure costs, engineering time and incident costs.
- A security model may include trust relationships, identities, permissions and external attack surfaces.

These models may describe the same System-of-Interest while including different variables and relationships.

### 7.2.9. Temporal Boundary

The **Temporal Boundary** specifies the period and time horizons relevant to the problem.

It may include:

- Historical conditions needed to understand the present.
- The period during which the problem occurs.
- The expected duration of an intervention.
- Future consequences.
- Long-term lifecycle effects.

A solution may appear beneficial over a short period but become harmful over a longer horizon.

DPSE MUST NOT silently assume that the observation period and the evaluation period are identical.

### 7.2.10. Operational Boundary

The **Operational Boundary** defines the extent of operational responsibility, authority and control associated with a system or intervention.

It identifies who can:

- Observe a condition.
- Influence its behavior.
- Directly modify it.
- Authorize modifications.
- Accept the resulting consequences.

This boundary is especially important in enterprise environments, where technical dependencies frequently cross organizational and administrative ownership.

---

## 7.3. The Different Boundaries Must Not Be Collapsed

The following model summarizes the distinctions.

<box border radius="lg" padding={3} gap={3}>
  **Conceptual relationship between boundaries**

  <box background="surface-secondary" radius="md" padding={3} gap={2}>
    <title size="lg">Situation</title>
    <text color="secondary" size="xs">The broader state of affairs</text>
    <box border radius="md" padding={3} gap={2}>
      <title size="md">Context Boundary</title>
      <text size="xs" color="secondary">Relevant external actors, dependencies and conditions</text>
      <box background="surface" border radius="md" padding={3} gap={2}>
        <title size="md">System Boundary</title>
        <text size="xs" color="secondary">System-of-Interest and its internal elements</text>
        <box background="surface-secondary" radius="md" padding={2}>
          **Analytical models**

          <text size="xs" color="secondary">Different models select different variables and relationships.</text>
        </box>
      </box>
      <box border radius="md" padding={2}>
        **Problem Boundary**

        <text color="secondary" size="xs">Relevant conditions and relationships, including those outside the System-of-Interest.</text>
      </box>
      <box border radius="md" padding={2}>
        **Scope Boundary**

        <text color="secondary" size="xs">Authorized investigation or intervention.</text>
      </box>
    </box>
  </box>
  <caption>Conceptual illustration, not a claim that all boundaries are geometrically nested. In practice, they may overlap, intersect or have different extents.</caption>
</box>

A critical consequence follows:

**DPSE MUST support multiple simultaneous boundaries rather than requiring one universal boundary for an entire problem.**

A problem investigation, causal model, financial evaluation and implementation project may all have different boundaries.

They must, however, remain traceably related.

### 7.3.1. Formal boundary representation

A proposed logical representation is:

\[
B = (E, X, R, T, A, J, V)
\]

Where:

| Symbol | Meaning |
|---|---|
| \(E\) | Included entities and conditions |
| \(X\) | Excluded entities and conditions |
| \(R\) | Relevant relationships across and within boundaries |
| \(T\) | Temporal extent |
| \(A\) | Authority and control assumptions |
| \(J\) | Justification for boundary decisions |
| \(V\) | Version and provenance |

This representation is intentionally broader than a simple set of included objects.

A boundary must explain not only what it contains, but why its limits are appropriate.

The model is a proposed DPSE abstraction, not an established universal standard.

---

## 7.4. Situation, System, Problem and Project Are Different Objects

One of the most common sources of incorrect problem-solving is treating the reported project or requested intervention as though it were the problem itself.

Consider this example:

> Our customer onboarding process takes too long. Build an automated onboarding system.

There are at least four distinct objects:

1. **Situation:** Customers currently experience delays during onboarding.
2. **System:** The organizational and technical processes responsible for onboarding.
3. **Problem:** The current onboarding experience fails to satisfy defined expectations concerning time, quality, cost or customer experience.
4. **Project/task:** Build or improve an automated onboarding capability.

The requested project is a proposed intervention, not proof of the actual cause or the best solution.

The relationships can be represented as:

```mermaid
flowchart TD
    S["Situation"]
    SYS["System under consideration"]
    P["Problem formulation"]
    PR["Proposed intervention"]
    PJ["Project / execution scope"]

    S --> SYS
    S --> P
    SYS --> P
    P --> PR
    PR --> PJ

    PJ -. "may reveal incorrect assumptions" .-> P
    P -. "may require boundary revision" .-> SYS
```

DPSE MUST retain these objects separately.

It MUST NOT automatically transform a proposed project into an accepted problem definition.

---

## 7.5. Internal, External and Boundary-Crossing Factors

A boundary is useful only if DPSE can reason about what happens on either side of it.

For every material entity, condition or influence, DPSE SHOULD establish its relationship to the System-of-Interest.

A useful initial classification is:

| Classification | Meaning |
|---|---|
| Internal | Considered part of the System-of-Interest |
| External | Outside the System-of-Interest |
| Boundary-crossing | Participates in an interaction across the boundary |
| Unresolved | Insufficient information to classify |
| Contextual | Relevant condition that influences interpretation or behavior |

These categories describe structural relationships, not degrees of importance.

An external dependency can be more important than an internal component.

### 7.5.1. Control, influence and observability

Location relative to a system boundary must be distinguished from the ability to affect an entity.

DPSE SHOULD assess the following independently:

- **Control:** Can an actor directly determine or modify the entity's behavior?
- **Influence:** Can an actor affect the entity without having direct control?
- **Observability:** Can the actor obtain meaningful information about the entity?
- **Authority:** Is the actor permitted to perform the action?
- **Responsibility:** Is the actor accountable for the outcome?

These dimensions are not interchangeable.

For example, a company may:

- Observe its cloud provider's service availability.
- Influence service selection through contractual choices.
- Control its own workload configuration.
- Lack authority to modify the provider's infrastructure.
- Remain accountable to its customers for its service-level commitments.

A system model that treats everything outside organizational control as irrelevant is structurally inadequate.

### 7.5.2. Proposed influence classification

| Influence category | Description | Example |
|---|---|---|
| Directly controllable | Can be modified directly | Internal deployment configuration |
| Authorized but indirect | Can be changed through an approved process | Enterprise security policy |
| Influenceable | Can be affected through negotiation or incentives | Vendor service terms |
| Observable only | Can be monitored but not controlled | Public internet routing |
| Unobservable or poorly observable | Relevant behavior cannot currently be measured adequately | Undocumented third-party internals |
| Unresolved | Relationship is not yet established | Unknown upstream dependency |

This classification MUST be contextual.

The same entity may be controllable by one organization and uncontrollable by another.

---

## 7.6. Stakeholders and Affected Parties

A problem boundary is not only a technical decision. It is also a decision about whose experiences, interests, costs and outcomes matter.

A system may appear successful from one perspective and unsuccessful from another.

Consider an automated employee performance-management system.

Management may value:

- Reduced administrative effort.
- Improved reporting.
- Better resource allocation.

Employees may value:

- Fair evaluation.
- Transparency.
- Privacy.
- The ability to challenge incorrect records.

HR may value:

- Policy consistency.
- Legal compliance.
- Reliable documentation.

IT may value:

- Security.
- Maintainability.
- Integration reliability.

These interests can conflict.

If DPSE only models management's stated objectives, it may produce a technically valid solution that fails broader organizational or ethical requirements.

### 7.6.1. Stakeholder categories

DPSE SHOULD identify, where relevant:

1. Problem initiators.
2. Problem owners.
3. Decision-makers.
4. System operators.
5. Direct users.
6. Beneficiaries.
7. People bearing costs or risks.
8. Affected third parties.
9. Regulators and oversight bodies.
10. External service providers.
11. People with relevant expertise.
12. People whose interests are not adequately represented.

A stakeholder does not need to be an active participant in the conversation to be materially affected.

### 7.6.2. Stakeholder relationships

For each material stakeholder, DPSE SHOULD distinguish:

- Their relationship to the system.
- Their stated objectives.
- Their inferred interests.
- Their expectations.
- Their authority.
- Their exposure to consequences.
- Their access to relevant evidence.
- Their ability to influence the problem.
- Their ability to challenge the formulation.

Importantly, DPSE MUST NOT treat a stakeholder's authority as proof that their interpretation is factually correct.

Authority determines decision rights. It does not automatically establish empirical truth.

### 7.6.3. Boundary critique

A particularly useful intellectual foundation is **boundary critique**, associated with systems thinking and critical systems heuristics.

It asks questions such as:

- Who decides what counts as relevant?
- Whose interests are included?
- Whose interests are excluded?
- Who benefits from the current definition?
- Who bears the consequences?
- Which assumptions about authority and expertise are being made?
- Could a different boundary produce a materially different problem formulation?

This is important because boundaries can encode power relationships.

DPSE SHOULD make these choices visible rather than presenting them as neutral technical facts.

---

## 7.7. System Context and Context Modelling

The System-of-Interest cannot be understood in isolation.

DPSE requires a structured representation of its environment and interactions.

A **System Context Model** describes the relationship between the System-of-Interest and relevant external actors, systems and conditions.

It SHOULD identify:

- External entities.
- Interfaces.
- Inputs.
- Outputs.
- Events.
- Dependencies.
- Constraints.
- Trust relationships.
- Ownership relationships.
- Relevant environmental conditions.

### 7.7.1. Example: Software delivery system

Suppose the System-of-Interest is an enterprise software delivery process.

Its context may include:

- Developers.
- Forgejo.
- CI/CD infrastructure.
- Artifact registries.
- Identity providers.
- Security scanning services.
- Cloud infrastructure.
- Change-management processes.
- Production operations.
- Customers.
- External vendors.

A context diagram could look like this:

```mermaid
flowchart TB
    DEV["Developers"]
    SEC["Security / Compliance"]
    IDP["Identity Provider"]
    VCS["Forgejo"]
    CI["CI/CD Platform"]
    REG["Artifact Registry"]
    CLOUD["Cloud Provider"]
    OPS["Operations"]
    CUST["Customers"]

    subgraph SOI["System-of-Interest: Software Delivery System"]
        BUILD["Build and Validation"]
        RELEASE["Release Management"]
        DEPLOY["Deployment"]
    end

    DEV --> VCS
    VCS --> BUILD
    IDP --> BUILD
    SEC --> RELEASE
    BUILD --> REG
    REG --> RELEASE
    RELEASE --> DEPLOY
    CLOUD --> DEPLOY
    DEPLOY --> OPS
    OPS --> CUST
    CUST -. "feedback / incidents" .-> OPS
    OPS -. "operational feedback" .-> BUILD
```

This is a simplified context model. Its purpose is to identify important interfaces, not to assert that every relationship is already verified.

For example, the relationship between a security approval process and release management may initially be a hypothesis.

DPSE MUST preserve that epistemic distinction.

### 7.7.2. Context is not the same as ownership

A system context model describes relevant relationships. It does not imply that the System-of-Interest owns every connected system.

DPSE SHOULD represent ownership separately from dependency.

This is essential in enterprises with independently governed applications and departments.

---

## 7.8. Boundary Errors and Their Consequences

Boundary mistakes can invalidate otherwise sophisticated reasoning.

DPSE MUST actively look for the following failure classes.

### 7.8.1. Boundary too narrow

The model excludes factors that materially influence the problem.

Example:

A company optimizes API response time but excludes the latency introduced by an external identity provider.

The internal service becomes faster, but users still experience slow authentication.

**Consequence:** Local optimization without meaningful outcome improvement.

### 7.8.2. Boundary too broad

The model includes too many unrelated elements, making the problem unnecessarily complex.

Example:

An investigation into slow database queries expands into a complete redesign of the enterprise technology landscape without evidence that the broader scope is necessary.

**Consequence:** Investigation cost, decision complexity and delay increase without proportional value.

### 7.8.3. Stakeholder exclusion

A group bearing material consequences is excluded.

Example:

A system is optimized for management efficiency while ignoring the operational burden placed on frontline employees.

**Consequence:** Hidden costs, resistance, unfair outcomes or failure to satisfy actual requirements.

### 7.8.4. Temporal truncation

The analysis considers only short-term effects.

Example:

A cheaper infrastructure architecture reduces current expenditure but increases future migration, reliability and operational costs.

**Consequence:** Lifecycle costs and delayed consequences are omitted.

### 7.8.5. Causal truncation

The analysis includes the immediate cause but excludes upstream causes or feedback loops.

Example:

Repeated production incidents are treated as deployment failures, while the underlying cause is an organizational incentive structure that rewards release frequency over reliability.

**Consequence:** Symptoms are repeatedly treated while the underlying mechanism remains unchanged.

### 7.8.6. Organizational silo boundaries

The problem is defined within one department even though its causes or consequences cross departments.

Example:

Sales promises delivery dates without consulting engineering capacity. Engineering is then measured against commitments it did not establish.

**Consequence:** A locally reasonable solution may shift costs or responsibility to another department.

### 7.8.7. Solution-driven boundaries

The problem boundary is constructed to justify a solution that has already been selected.

Example:

An organization wants to purchase an AI platform and frames every existing process limitation as an AI automation problem.

**Consequence:** Alternative interventions are excluded before comparison.

### 7.8.8. Externality displacement

The proposed intervention improves the measured system by moving costs or risks outside the evaluation boundary.

Example:

A business reduces internal support costs by outsourcing customer support, but customers experience worse service and the total cost increases.

**Consequence:** Apparent optimization without genuine system-level improvement.

### 7.8.9. Hidden dependency exclusion

A dependency is omitted because it is not visible in the immediate architecture.

Example:

A supposedly independent service depends on a shared identity provider, DNS service or network control plane.

**Consequence:** Incorrect assumptions about reliability, isolation and failure behavior.

---

## 7.9. Scope Inclusion, Exclusion and Justification

A boundary decision must be explicit and reviewable.

DPSE SHOULD maintain a **Boundary Register**.

A proposed logical record:

| Field | Description |
|---|---|
| Boundary ID | Stable identifier |
| Boundary type | Problem, system, context, analytical, temporal or scope |
| Included elements | Entities, conditions and relationships included |
| Excluded elements | Explicit exclusions |
| Rationale | Why each material boundary decision exists |
| Evidence | Supporting evidence and sources |
| Assumptions | Unverified assumptions behind the boundary |
| Stakeholders | Perspectives relevant to the boundary |
| Dependencies | Material boundary-crossing relationships |
| Re-entry conditions | Conditions requiring reconsideration |
| Owner | Responsible authority |
| Version | Version and provenance |

### 7.9.1. Explicit exclusions

An exclusion MUST NOT be interpreted as proof of irrelevance.

DPSE MUST distinguish:

- Excluded because irrelevant.
- Excluded because immaterial to the current objective.
- Excluded because outside authorized scope.
- Excluded because information is unavailable.
- Excluded because investigation cost is disproportionate.
- Excluded temporarily pending clarification.
- Excluded by explicit stakeholder decision.

These are materially different justifications.

For example, excluding a vendor dependency because the investigation cannot currently inspect its internal infrastructure does not mean the dependency is unimportant.

### 7.9.2. Re-entry conditions

Every material exclusion SHOULD have an explicit condition under which it must be reconsidered.

Examples:

- New evidence indicates a causal relationship.
- A stakeholder reports a previously unrecognized consequence.
- A solution introduces a new dependency.
- An external constraint changes.
- The intervention fails its validation criteria.
- A cost or risk exceeds an agreed threshold.
- The evaluation horizon changes.

This prevents an initial scope decision from becoming permanently protected from contrary evidence.

---

## 7.10. Nested Problems, Problem Systems and Systems-of-Systems

Real-world problems rarely exist as isolated objects.

A problem may be part of a larger problem, contain smaller problems, or interact with several other problems.

Consider enterprise customer acquisition.

It may involve:

- Marketing lead generation.
- Lead qualification.
- CRM data quality.
- Sales follow-up.
- Pricing.
- Product-market fit.
- Customer onboarding.
- Customer retention.
- Revenue recognition.

Improving one component does not necessarily improve the overall outcome.

For example, increasing lead generation may worsen sales performance if qualification quality decreases and the sales team cannot process the additional volume.

### 7.10.1. Nested problem model

```mermaid
flowchart TD
    P0["Enterprise Growth Problem"]

    P0 --> P1["Lead Generation"]
    P0 --> P2["Lead Qualification"]
    P0 --> P3["Sales Conversion"]
    P0 --> P4["Customer Retention"]

    P1 --> P11["Channel Performance"]
    P1 --> P12["Audience Targeting"]

    P2 --> P21["Data Quality"]
    P2 --> P22["Qualification Criteria"]

    P3 --> P31["Sales Process"]
    P3 --> P32["Pricing / Proposals"]

    P4 --> P41["Product Experience"]
    P4 --> P42["Customer Support"]

    P21 -. "affects" .-> P31
    P32 -. "affects" .-> P41
```

This is not necessarily a strict decomposition tree. Relationships may cross between branches.

DPSE SHOULD support:

- Parent and child problem relationships.
- Shared causes.
- Shared constraints.
- Competing objectives.
- Cross-problem dependencies.
- Conflicting interventions.
- Shared stakeholders.
- Aggregated and distributed consequences.

### 7.10.2. Problems versus problem systems

A **Problem System** is a collection of interrelated problems whose causes, consequences, constraints or interventions interact.

A problem system may have no single owner or universally accepted formulation.

DPSE MUST NOT assume that decomposing a complex problem into smaller problems makes those problems independent.

Decomposition must preserve important interactions.

### 7.10.3. Systems-of-systems

A System-of-Systems is a collection of independently managed systems that cooperate to produce capabilities or outcomes that no individual system can provide alone.

This is particularly relevant to enterprise environments.

An ERP, CRM, identity provider, repository platform, analytics platform and Factory Engine may each be independently operated but collectively participate in an enterprise process.

DPSE SHOULD distinguish:

- Component system.
- Parent system.
- System-of-Systems.
- Shared infrastructure.
- Cross-system dependency.
- Cross-system authority.
- Cross-system outcome.

The architecture must allow problems to be formulated at different levels.

---

## 7.11. Boundary Discovery and Expansion

A boundary should not be accepted simply because it was provided by the user or selected by an analyst.

DPSE needs explicit mechanisms for discovering whether the boundary is adequate.

The following methods SHOULD be available.

### 7.11.1. Stakeholder mapping

Identify actors who:

- Experience the problem.
- Cause or influence relevant conditions.
- Operate the system.
- Own dependencies.
- Bear costs.
- Receive benefits.
- Authorize interventions.
- Are exposed to risks.

The goal is not merely to list stakeholders but to discover missing perspectives.

### 7.11.2. Causal analysis

Investigate whether relevant causes exist outside the current boundary.

Useful questions:

- What produces the observed condition?
- What produces those causes?
- Which conditions reinforce the problem?
- Which feedback loops sustain it?
- Which external variables change its behavior?

### 7.11.3. Dependency analysis

Identify dependencies that can influence the system's behavior or intervention outcomes.

This includes:

- Technical dependencies.
- Organizational dependencies.
- Resource dependencies.
- Regulatory dependencies.
- Data dependencies.
- Human dependencies.
- Economic dependencies.

### 7.11.4. Value-chain analysis

For business problems, trace the wider flow of value creation and delivery.

A local process improvement may simply move work, cost or delay to another stage.

DPSE SHOULD evaluate whether the proposed boundary captures the relevant end-to-end outcome.

### 7.11.5. Environmental scanning

Investigate external conditions that may materially affect the problem:

- Market conditions.
- Regulatory changes.
- Vendor behavior.
- Technology changes.
- Economic conditions.
- Environmental conditions.
- Competitor behavior.
- Societal effects.

Environmental scanning must be proportional to the problem and its uncertainty.

### 7.11.6. Counterfactual boundary testing

DPSE SHOULD test whether conclusions change when the boundary changes.

For example:

- What happens if a supplier is included?
- What happens if employee time is included in the cost model?
- What happens if the evaluation period is extended?
- What happens if customer outcomes are included?
- What happens if the system's upstream dependencies are considered?

If the preferred solution changes materially under a plausible alternative boundary, the boundary is decision-sensitive.

That sensitivity MUST be surfaced.

### 7.11.7. The outside-the-boundary test

DPSE SHOULD repeatedly ask:

> What must be true outside the current boundary for this problem formulation or proposed solution to remain valid?

This question is particularly useful for detecting hidden dependencies and unsupported assumptions.

---

## 7.12. Boundary Adequacy and Evaluation

A boundary is not adequate merely because it is documented.

It must be evaluated against the purpose of the problem investigation.

A proposed **Boundary Adequacy Assessment** should examine:

1. **Purpose alignment:** Does the boundary include what is necessary to answer the actual question?
2. **Causal adequacy:** Are material causal relationships represented?
3. **Stakeholder adequacy:** Are materially affected perspectives considered?
4. **Dependency adequacy:** Are important external dependencies represented?
5. **Temporal adequacy:** Are relevant historical and future effects included?
6. **Economic adequacy:** Are costs and benefits displaced outside the boundary identified?
7. **Authority adequacy:** Are control and decision rights represented correctly?
8. **Evidence adequacy:** Are inclusion and exclusion decisions supported or explicitly marked as assumptions?
9. **Alternative adequacy:** Have plausible alternative boundaries been considered?
10. **Change sensitivity:** Are there conditions under which the boundary must be revised?

DPSE SHOULD NOT reduce these dimensions into one arbitrary universal score.

A numerical aggregation may conceal a critical omission.

Instead, the system should expose each dimension, its evidence, its unresolved issues and its relevance to the current decision.

### 7.12.1. Boundary adequacy statuses

A proposed classification:

| Status | Meaning |
|---|---|
| Unassessed | No meaningful assessment performed |
| Provisional | Initial boundary exists but has unresolved material issues |
| Conditionally adequate | Adequate for a limited purpose under explicit assumptions |
| Adequate for purpose | No known material boundary defect for the declared purpose |
| Challenged | New evidence or perspective questions the boundary |
| Invalidated | Boundary no longer supports the intended reasoning |
| Superseded | A new boundary version replaces it |

The phrase **adequate for purpose** is important.

No practical model can guarantee that every relevant factor has been discovered.

DPSE must avoid presenting an assessed boundary as a complete representation of reality.

---

## 7.13. Boundary Versioning and Change Management

Boundaries evolve as knowledge changes.

A new stakeholder may be discovered. A dependency may become visible. A previously excluded factor may prove important. A proposed intervention may introduce new risks.

Therefore, boundary management MUST be versioned.

### 7.13.1. Types of boundary changes

DPSE SHOULD distinguish:

- **Expansion:** Additional elements or relationships included.
- **Contraction:** Previously included elements removed.
- **Reclassification:** An entity changes its boundary relationship.
- **Temporal extension:** The time horizon expands.
- **Temporal reduction:** The time horizon narrows.
- **Perspective revision:** Stakeholder representation changes.
- **Authority revision:** Control or responsibility assumptions change.
- **Purpose revision:** The reason for the boundary changes.
- **Invalidation:** The existing boundary is no longer valid for its intended purpose.
- **Supersession:** A new version replaces the earlier version.

### 7.13.2. Dependency-aware invalidation

A boundary change can invalidate downstream reasoning.

For example:

1. A new vendor dependency is discovered.
2. The system context model is expanded.
3. Reliability assumptions are invalidated.
4. Candidate architectures require reevaluation.
5. Cost and risk estimates must be recomputed.
6. The previous recommendation may no longer be valid.

This must not be treated as an ordinary text edit.

DPSE MUST record which downstream artifacts depend on the previous boundary version.

```mermaid
flowchart TD
    B1["Boundary Version 1"]
    C1["Context Model"]
    A1["Assumptions"]
    S1["Solution Candidates"]
    V1["Validation Results"]
    D1["Decision"]

    B1 --> C1
    C1 --> A1
    A1 --> S1
    S1 --> V1
    V1 --> D1

    NEW["New evidence: hidden dependency"]
    NEW --> B2["Boundary Version 2"]
    B2 --> C2["Revised Context Model"]
    C2 --> A2["Reassessed Assumptions"]
    A2 --> S2["Reevaluated Candidates"]
    S2 --> V2["New Validation"]
    V2 --> D2["Reassessed Decision"]

    B2 -. "supersedes" .-> B1
```

Previous versions MUST remain available for audit and reproducibility.

A new boundary version MUST NOT silently overwrite the historical basis of an earlier decision.

---

## 7.14. Relationship to PUFE, PRT and the DPSE Engines

Boundary management is a cross-cutting capability.

It should not be implemented as a one-time preprocessing step.

### 7.14.1. PUFE

PUFE uses boundary discovery to establish:

- What situation is being discussed.
- Which system is relevant.
- Which stakeholders and perspectives are missing.
- Which causal and contextual factors need investigation.
- Which exclusions are unjustified.
- Whether the original problem framing is too narrow or too broad.

PUFE SHOULD produce a provisional boundary model in the Problem Dossier.

### 7.14.2. PRT

PRT must preserve boundary information as part of the problem representation.

It should maintain:

- Boundary identity and version.
- Included and excluded entities.
- Boundary-crossing relationships.
- Scope and authority distinctions.
- Boundary assumptions.
- Supporting evidence.
- Alternative boundaries.
- Adequacy assessments.
- Invalidation conditions.

Boundary information is not merely metadata attached to the representation. It affects the meaning and validity of the representation itself.

### 7.14.3. Problem Intelligence Engine

The Problem Intelligence Engine uses boundary models to:

- Analyze causal structure.
- Identify dependencies.
- Detect externalities.
- Identify system-level versus local objectives.
- Discover problem interactions.
- Reassess the problem when boundaries change.

### 7.14.4. Solution Discovery Engine

The Solution Discovery Engine uses boundaries to understand:

- Where an intervention may occur.
- Which constraints apply.
- Which external dependencies matter.
- Which effects must be considered.
- Which unconventional solutions may exist outside the initial scope.

It MUST NOT assume that the current intervention scope is the complete solution search space.

### 7.14.5. Validation and Decision Intelligence

The Validation and Decision Intelligence Engine uses boundary models to evaluate:

- Total versus local cost.
- Direct versus displaced consequences.
- Short-term versus lifecycle outcomes.
- Stakeholder-specific outcomes.
- External dependency risks.
- Sensitivity to boundary changes.

A candidate solution MUST NOT be declared superior solely because it performs better inside an artificially narrow analytical boundary.

### 7.14.6. Methodology Intelligence Layer

MIL SHOULD select methods according to the type of boundary problem.

Examples:

| Boundary challenge | Potential method |
|---|---|
| Missing stakeholders | Stakeholder mapping |
| Complex system interactions | Systems thinking |
| Feedback loops | Causal loop analysis |
| Process-wide optimization | Value-chain analysis |
| Hidden technical dependencies | Dependency analysis |
| Conflicting stakeholder perspectives | Boundary critique / Soft Systems Methodology |
| Externality detection | Lifecycle and impact analysis |
| Uncertain system context | Scenario analysis |

The methodology registry should document the applicable problem classes, assumptions, limitations and expected outputs of each method.

---

## 7.15. Normative Requirements

The following requirements define the proposed baseline conformance expectations for boundary management.

### 7.15.1. Boundary representation requirements

| ID | Requirement |
|---|---|
| BND-REQ-001 | DPSE MUST represent problem boundaries explicitly. |
| BND-REQ-002 | DPSE MUST distinguish problem, system, context, scope, analytical and temporal boundaries. |
| BND-REQ-003 | DPSE MUST support multiple simultaneous boundaries for one problem. |
| BND-REQ-004 | DPSE MUST identify the System-of-Interest and its purpose. |
| BND-REQ-005 | DPSE MUST preserve the distinction between a problem and a proposed intervention. |
| BND-REQ-006 | DPSE MUST preserve explicit inclusions and exclusions. |
| BND-REQ-007 | DPSE MUST record the rationale for material boundary decisions. |
| BND-REQ-008 | DPSE MUST distinguish external entities from irrelevant entities. |
| BND-REQ-009 | DPSE MUST represent material relationships crossing system boundaries. |
| BND-REQ-010 | DPSE MUST support unresolved boundary classifications. |

### 7.15.2. Context and stakeholder requirements

| ID | Requirement |
|---|---|
| BND-REQ-011 | DPSE MUST support system context models. |
| BND-REQ-012 | DPSE MUST represent material external dependencies. |
| BND-REQ-013 | DPSE MUST distinguish control, influence, observability, authority and responsibility. |
| BND-REQ-014 | DPSE SHOULD identify materially affected stakeholders. |
| BND-REQ-015 | DPSE MUST preserve conflicting stakeholder perspectives. |
| BND-REQ-016 | DPSE MUST NOT treat stakeholder authority as proof of factual correctness. |
| BND-REQ-017 | DPSE SHOULD identify possible omitted stakeholders and externalities. |
| BND-REQ-018 | DPSE MUST support nested and interdependent problems. |

### 7.15.3. Evaluation and lifecycle requirements

| ID | Requirement |
|---|---|
| BND-REQ-019 | DPSE MUST assess boundary adequacy relative to the declared purpose. |
| BND-REQ-020 | DPSE SHOULD evaluate plausible alternative boundaries. |
| BND-REQ-021 | DPSE MUST identify material boundary assumptions. |
| BND-REQ-022 | DPSE MUST support explicit re-entry conditions for material exclusions. |
| BND-REQ-023 | DPSE MUST version boundary changes. |
| BND-REQ-024 | DPSE MUST preserve historical boundary versions. |
| BND-REQ-025 | DPSE MUST identify downstream artifacts affected by boundary changes. |
| BND-REQ-026 | DPSE MUST support dependency-aware invalidation and reassessment. |
| BND-REQ-027 | DPSE MUST NOT silently treat a provisional boundary as complete. |
| BND-REQ-028 | DPSE SHOULD test whether solution rankings are sensitive to plausible boundary changes. |
| BND-REQ-029 | DPSE MUST distinguish local optimization from system-level outcome improvement. |
| BND-REQ-030 | DPSE MUST preserve the provenance of material boundary decisions. |

---

## 7.16. Verification and Conformance Tests

The following tests are proposed to establish whether an implementation satisfies the requirements.

| Test | Expected behavior |
|---|---|
| BND-T01 | Given a problem, the system distinguishes the problem boundary from the System-of-Interest boundary. |
| BND-T02 | Given a proposed solution, the system does not automatically treat its implementation scope as the problem boundary. |
| BND-T03 | Given an external dependency, the system can represent its influence without incorrectly classifying it as internal. |
| BND-T04 | Given an excluded factor, the system preserves the reason for exclusion. |
| BND-T05 | Given missing information, the system can mark boundary membership unresolved. |
| BND-T06 | Given multiple stakeholders, the system preserves materially conflicting perspectives. |
| BND-T07 | Given an external stakeholder with material consequences, the system can flag their omission for investigation. |
| BND-T08 | Given a temporal boundary, the system can distinguish the observation period from the evaluation horizon. |
| BND-T09 | Given an intervention that displaces cost externally, the system can represent the displaced cost. |
| BND-T10 | Given a nested problem, the system can represent parent-child and cross-problem relationships. |
| BND-T11 | Given new evidence of a hidden dependency, the system can create a new boundary version. |
| BND-T12 | Given a boundary change, the system identifies dependent assumptions and artifacts requiring reassessment. |
| BND-T13 | Given a narrow and broad alternative boundary, the system can expose material differences in conclusions. |
| BND-T14 | Given a boundary-sensitive candidate ranking, the system can flag the decision as sensitive to boundary assumptions. |
| BND-T15 | Given a historical decision, the system can identify the exact boundary version on which it depended. |
| BND-T16 | Given an excluded factor that meets its re-entry condition, the system can reopen the relevant boundary assessment. |

These tests verify behavior, not the completeness of the underlying problem understanding.

---

## 7.17. Failure Modes

The following failure modes should be included in the DPSE failure taxonomy.

| ID | Failure | Consequence |
|---|---|---|
| BND-F01 | Boundary collapse | Distinct boundary types are treated as one |
| BND-F02 | Premature closure | Initial boundary is accepted without investigation |
| BND-F03 | Scope capture | Proposed solution determines what counts as the problem |
| BND-F04 | Stakeholder blindness | Affected parties are omitted |
| BND-F05 | Dependency blindness | External dependencies are ignored |
| BND-F06 | Causal truncation | Relevant upstream causes are excluded |
| BND-F07 | Temporal truncation | Long-term consequences are ignored |
| BND-F08 | Externality displacement | Costs or harms are shifted outside the model |
| BND-F09 | Authority confusion | Influence, control and permission are conflated |
| BND-F10 | Organizational siloing | Departmental boundaries hide system-level problems |
| BND-F11 | False completeness | An adequate-for-purpose model is presented as complete |
| BND-F12 | Boundary immutability | New evidence cannot revise the boundary |
| BND-F13 | Silent boundary mutation | Historical reasoning changes without traceability |
| BND-F14 | Over-expansion | Investigation grows without proportional relevance |
| BND-F15 | Boundary laundering | An exclusion is used to conceal a material consequence |
| BND-F16 | Perspective suppression | Conflicting interpretations are forced into false consensus |

---

## 7.18. Research Foundations

The following works provide intellectual and methodological foundations for the proposed DPSE boundary model.

These references inform the design; they do not establish that the specific DPSE requirements or data structures are existing standards.

1. **<Entity value="Ludwig von Bertalanffy" category="people"/> — General System Theory (1968).** Foundational work on systems, interdependence and the limitations of reductionist analysis.

2. **<Entity value="Peter Checkland" category="people"/> — Systems Thinking, Systems Practice (1981; later editions).** Soft Systems Methodology, particularly relevant to human activity systems, differing worldviews and problem situations.

3. **<Entity value="Horst Rittel" category="people"/> and <Entity value="Melvin Webber" category="people"/> — Dilemmas in a General Theory of Planning (1973).** The nature of wicked problems and the difficulty of defining problem boundaries in complex social contexts.

4. **<Entity value="Russell Ackoff" category="people"/> — Redesigning the Future (1974).** Systems of problems, messes and the importance of understanding interrelated organizational issues.

5. **<Entity value="Gerald Midgley" category="people"/> — Systemic Intervention: Philosophy, Methodology, and Practice (2000).** Boundary critique, stakeholder perspectives and the ethical dimensions of systems intervention.

6. **ISO/IEC/IEEE 15288 — Systems and Software Engineering: System Life Cycle Processes.** A useful foundation for system-of-interest, system context, stakeholder and lifecycle concepts.

7. **ISO/IEC/IEEE 29148 — Requirements Engineering.** Relevant to stakeholder requirements, system context and requirements boundaries.

8. **<Entity value="Donella Meadows" category="people"/> — Thinking in Systems: A Primer (2008).** Feedback, system behavior, leverage points and the consequences of choosing an inadequate system boundary.

---

## 7.19. Open Research and Design Questions

The following issues require further design work before this chapter can be considered finalized.

| ID | Open question |
|---|---|
| BND-OPEN-001 | How should DPSE discover potentially relevant boundary elements without encouraging uncontrolled scope expansion? |
| BND-OPEN-002 | How should competing stakeholder boundaries be represented and compared when no consensus exists? |
| BND-OPEN-003 | Can boundary adequacy be evaluated through reusable deterministic tests, and which aspects necessarily require human judgment? |
| BND-OPEN-004 | How should the system represent boundaries that overlap without forming a clean hierarchy? |
| BND-OPEN-005 | How should DPSE determine when the cost of further boundary investigation exceeds its expected decision value? |
| BND-OPEN-006 | How should unknown unknowns be represented when their existence cannot yet be established? |
| BND-OPEN-007 | How should boundaries be coordinated across independently governed systems and organizations? |
| BND-OPEN-008 | How should externalities be identified when affected parties cannot participate in the investigation? |
| BND-OPEN-009 | How should boundary changes propagate through large dependency graphs without causing unnecessary recomputation? |
| BND-OPEN-010 | How should DPSE distinguish legitimate scope limitations from exclusions that conceal material risks or consequences? |

---

## 7.20. Chapter Conclusion

The fundamental conclusion of this chapter is that **the boundary of a problem is itself a consequential reasoning decision.**

It determines what DPSE observes, what it ignores, which relationships it considers, whose interests it recognizes, what costs it measures and which interventions it considers legitimate.

Therefore:

1. DPSE MUST distinguish the problem boundary from the system boundary and intervention scope.
2. DPSE MUST support multiple, overlapping and evolving boundaries.
3. DPSE MUST explicitly represent external dependencies and material boundary-crossing relationships.
4. DPSE MUST account for stakeholders and affected parties, including those not directly represented in the initial request.
5. DPSE MUST preserve boundary assumptions, exclusions, justifications and provenance.
6. DPSE MUST reassess boundaries when evidence, context, objectives or proposed interventions change.
7. DPSE MUST evaluate solutions against boundaries appropriate to the actual decision, rather than allowing artificially narrow boundaries to manufacture apparent success.

The wider architectural implication is important:

**A deterministic problem-solving system cannot be reliable if the definition of what it is solving is allowed to remain implicit, static or unchallengeable.**

Boundary management is therefore a foundational capability of PUFE and PRT, and a shared dependency of every subsequent DPSE engine.

---

## Next: Chapter 8 — Stakeholders, Perspectives, Values and Authority

Chapter 7 established what belongs inside and outside the problem's boundaries. The next chapter examines a deeper issue:

**When multiple people experience the same situation differently, whose interpretation, objectives and values should DPSE represent—and who has the authority to decide?**

This will cover stakeholder plurality, conflicting objectives, value systems, decision rights, legitimacy, power, accountability, normative versus empirical disagreements, and how DPSE avoids silently privileging one stakeholder's worldview.
