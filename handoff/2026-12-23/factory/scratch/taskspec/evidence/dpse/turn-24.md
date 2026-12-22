# Turn 24

## USER

next

## ASSISTANT

# Volume I — Foundations of Deterministic Problem Solving

# Chapter 8 — Stakeholders, Perspectives, Values and Authority

<text color="secondary" weight="medium" size="sm">Specification Draft 0.1 · Foundational Architecture</text>

## 8.1. Purpose

Chapter 7 established that a problem boundary determines which parts of a situation are considered relevant. But there is a deeper question:

**Who gets to decide what is relevant, what constitutes a problem, what outcomes matter, and which trade-offs are acceptable?**

Consider a company introducing an automated employee-monitoring system.

Different participants may describe the same initiative in fundamentally different ways:

- Management sees an opportunity to improve productivity and operational visibility.
- Employees may see an invasion of privacy and a threat to autonomy.
- HR may see a need for consistent performance information.
- IT may see a security and integration challenge.
- Legal teams may see regulatory obligations and liability.
- Customers may be affected by changes in service quality.
- Shareholders may care about profitability and organizational risk.

These are not necessarily disagreements about facts. They may be disagreements about objectives, values, rights, acceptable risks, authority or the very definition of success.

An engineering-oriented problem-solving system could easily make a serious mistake here: treat the management request as the authoritative problem definition, translate it into technical requirements, and optimize the resulting solution.

That would be insufficient.

The system would have accepted one stakeholder's interpretation as though it were a neutral description of reality.

DPSE MUST instead represent the plurality of perspectives surrounding a problem, distinguish factual disagreements from value disagreements, and preserve the authority relationships governing decisions.

### 8.1.1. The central thesis

A problem does not necessarily have one universally accepted interpretation, one objective function, one definition of success or one legitimate decision-maker.

DPSE MUST be capable of representing:

1. What different stakeholders believe is happening.
2. What each stakeholder wants to achieve.
3. What each stakeholder considers important.
4. Which outcomes they consider unacceptable.
5. What evidence supports their positions.
6. Where their interests align or conflict.
7. Who has authority to make which decisions.
8. Which decisions require consultation, approval or consent.
9. Who bears the consequences of a decision.
10. Which disagreements remain unresolved.

DPSE MUST NOT resolve these differences by silently choosing the most powerful, most vocal, most technically knowledgeable or most frequently represented stakeholder.

It must distinguish understanding a stakeholder's position from accepting that position as legitimate, authoritative or correct.

---

## 8.2. Foundational Distinctions

Several concepts that are frequently conflated must be separated.

### 8.2.1. Stakeholder

A **Stakeholder** is an individual, group, organization or other entity that has a material interest in, influence over, authority concerning, or exposure to the consequences of a situation, system, problem, intervention or decision.

A stakeholder may:

- Initiate a problem investigation.
- Own the system.
- Operate the system.
- Use the system.
- Benefit from an intervention.
- Bear its costs.
- Be exposed to its risks.
- Regulate or govern the system.
- Influence its behavior.
- Have a legitimate interest in its outcome.

Stakeholder status does not require direct participation.

A person affected by a decision may be a stakeholder even if they have no access to the decision-making process.

### 8.2.2. Perspective

A **Perspective** is a particular way of understanding and interpreting a situation, shaped by an actor's knowledge, role, interests, experiences, assumptions, values and objectives.

A perspective can include:

- Observations.
- Interpretations.
- Beliefs.
- Explanations.
- Goals.
- Preferences.
- Concerns.
- Judgments.
- Proposed interventions.
- Expectations.

Two stakeholders can observe the same event but interpret its meaning differently.

For example:

- An engineering manager sees frequent production incidents as inadequate testing.
- An SRE sees them as excessive deployment pressure.
- A product manager sees them as insufficient delivery capacity.
- A security engineer sees them as weak change controls.

Each perspective may contain useful information. None should automatically become the canonical interpretation.

### 8.2.3. Interest

An **Interest** is something a stakeholder has a reason to protect, obtain, improve or avoid.

Examples:

- Financial returns.
- Operational efficiency.
- Privacy.
- Safety.
- Reliability.
- Autonomy.
- Professional reputation.
- Regulatory compliance.
- Fair treatment.
- Environmental protection.

An interest does not necessarily imply a formal objective or a legally enforceable right.

### 8.2.4. Value

A **Value** is a principle, condition or consideration that an actor regards as important when evaluating actions, outcomes or states of affairs.

Examples:

- Fairness.
- Security.
- Transparency.
- Efficiency.
- Freedom.
- Privacy.
- Reliability.
- Sustainability.
- Accountability.

Values influence what stakeholders consider desirable, acceptable or unacceptable.

They are not interchangeable with measurable objectives.

For example, an organization might measure operational efficiency through processing time, but efficiency itself does not establish whether the process is fair, safe or legitimate.

### 8.2.5. Authority

**Authority** is the recognized or formally delegated right to make, approve, prohibit or direct a decision or action within a defined domain.

Authority may arise from:

- Law or regulation.
- Organizational governance.
- Contractual arrangements.
- Ownership.
- Delegation.
- Professional responsibility.
- Explicit consent.
- Defined operational roles.

Authority is scoped.

A manager authorized to approve engineering expenditure is not automatically authorized to approve employee data collection, waive regulatory requirements or accept a security risk outside their delegated remit.

### 8.2.6. Power

**Power** is the practical capacity to influence outcomes, decisions, resources, behavior or access.

Power may come from:

- Formal authority.
- Control of resources.
- Expertise.
- Access to information.
- Organizational position.
- Economic leverage.
- Social influence.
- Control over critical infrastructure.

Power and authority are different.

A vendor may have substantial practical power because an organization depends on its service, without having legitimate authority to decide the organization's internal policies.

### 8.2.7. Legitimacy

**Legitimacy** concerns whether a claim, interest, decision or exercise of authority is justified under the applicable legal, institutional, ethical or social framework.

A person may possess practical power without legitimate authority.

A person may also have a legitimate interest in a decision without having final decision authority.

DPSE MUST NOT equate these concepts.

### 8.2.8. Accountability and Responsibility

**Responsibility** identifies an obligation or assigned duty to perform, supervise or manage something.

**Accountability** identifies an obligation to explain, justify or answer for an action or outcome.

A stakeholder may perform work without holding final accountability.

For example, an automated agent may execute an approved financial reconciliation, but the agent is not thereby the accountable business owner.

These distinctions will become especially important when DPSE is integrated with the wider Agentic Enterprise Factory.

---

## 8.3. Stakeholders Are Not Merely Participants

A common but inadequate stakeholder model is to list the people involved in a project.

That misses several important categories.

A stakeholder model must account for people who:

- Are affected but not consulted.
- Are consulted but lack decision authority.
- Have authority but little operational knowledge.
- Have expertise but no formal authority.
- Benefit while others bear the cost.
- Are exposed to indirect or delayed consequences.
- Cannot represent themselves in the decision process.

### 8.3.1. A proposed stakeholder classification

| Classification | Description |
|---|---|
| Initiator | Requests or triggers investigation |
| Problem owner | Has responsibility for addressing the problem |
| Decision authority | Holds decision rights |
| System owner | Owns or governs the system |
| Operator | Operates or maintains the system |
| Direct user | Interacts with the system |
| Beneficiary | Receives benefits from an outcome |
| Cost bearer | Bears financial, operational or social costs |
| Risk bearer | Is exposed to possible harm |
| Affected party | Experiences material consequences |
| Regulator | Establishes or enforces external obligations |
| Subject matter expert | Contributes relevant expertise |
| External dependency owner | Controls an external system or service |
| Representative | Represents the interests of another group |
| Oversight authority | Reviews, audits or challenges decisions |

These classifications are not mutually exclusive.

One stakeholder may occupy several roles, and different roles may imply different rights and responsibilities.

### 8.3.2. Direct and indirect stakeholders

DPSE SHOULD distinguish direct stakeholders from indirect stakeholders.

For example, when a company changes its employee scheduling system:

- Employees are direct stakeholders.
- Managers are direct stakeholders.
- Payroll teams are operational stakeholders.
- Families affected by schedule changes may be indirect stakeholders.
- Customers affected by staffing changes may also be indirect stakeholders.

The relevance of indirect stakeholders depends on the consequences and purpose of the investigation.

DPSE MUST NOT assume that indirect means immaterial.

### 8.3.3. Stakeholder discovery

Stakeholder identification SHOULD use multiple discovery paths:

1. Identify system owners and operators.
2. Identify users and beneficiaries.
3. Trace who bears costs and risks.
4. Inspect organizational and legal responsibilities.
5. Trace dependencies to external organizations.
6. Examine downstream consequences.
7. Identify groups excluded from the initial request.
8. Investigate who can challenge or appeal the decision.

The stakeholder register should remain provisional until material omissions have been investigated.

---

## 8.4. Perspective Modelling

A stakeholder is not the same thing as a perspective.

One stakeholder may hold several perspectives depending on the role they occupy. Multiple stakeholders may share a perspective. A stakeholder's perspective may also change over time.

For example, a CTO may simultaneously hold:

- A financial perspective.
- A technical architecture perspective.
- A security perspective.
- An organizational strategy perspective.

A model that associates exactly one perspective with each stakeholder would be too restrictive.

### 8.4.1. Perspective structure

A proposed logical model is:

\[
P = (S, R, W, I, O, V, B, E, A, T)
\]

Where:

| Symbol | Meaning |
|---|---|
| \(S\) | Stakeholder or representing actor |
| \(R\) | Role or context |
| \(W\) | Worldview or interpretive framing |
| \(I\) | Interests |
| \(O\) | Objectives |
| \(V\) | Values and preferences |
| \(B\) | Beliefs and assumptions |
| \(E\) | Supporting and opposing evidence |
| \(A\) | Authority and accountability context |
| \(T\) | Temporal validity |

This is a proposed DPSE representation, not a standardized ontology.

The important design principle is that perspectives must be independently identifiable, versioned and attributable.

### 8.4.2. Preserve original stakeholder language

When a stakeholder says:

> We need to eliminate unnecessary approval delays.

DPSE may interpret this as a concern about process latency, but it MUST preserve the original expression.

It must not silently convert it into:

> Remove approval requirements.

Those are not equivalent.

The original statement may express dissatisfaction with unnecessary delays while accepting that some approvals remain essential.

Semantic interpretation must preserve:

- Negation.
- Qualifiers.
- Conditions.
- Scope.
- Intent.
- Uncertainty.
- Attribution.

This builds directly on the semantic ontology and representation principles developed in earlier chapters.

### 8.4.3. Stakeholder statements are not automatically facts

Consider:

> The security team is blocking every release.

This statement contains several potential elements:

- A claim about the security team's behavior.
- A quantifier: every release.
- An implied causal explanation.
- A negative evaluation.
- A stakeholder's perspective.

DPSE MUST NOT promote it directly into an established fact.

It should preserve attribution and identify what would be required to verify it.

A suitable decomposition might be:

| Element | Representation |
|---|---|
| Original statement | "The security team is blocking every release." |
| Claim owner | Reporting stakeholder |
| Factual proposition | Security approvals prevent release completion in all relevant cases |
| Evidence needed | Release records, approval timestamps and rejection reasons |
| Interpretation | Security controls are responsible for delay |
| Unknown | Whether delays are caused by review capacity, policy, missing evidence or other factors |

This separation allows DPSE to investigate the issue without dismissing the stakeholder's experience.

---

## 8.5. Distinguishing Types of Disagreement

Not every disagreement should be handled in the same way.

If DPSE treats all disagreement as a lack of information, it may attempt to solve normative conflicts using additional data.

If it treats factual disagreement as a difference in values, it may give up on questions that are actually empirically resolvable.

A foundational capability is therefore **Disagreement Classification**.

### 8.5.1. Empirical disagreement

Stakeholders disagree about what is happening or what has happened.

Example:

- Engineering says deployment approvals take an average of two hours.
- Operations says they usually take two days.

This can potentially be investigated using operational records.

### 8.5.2. Causal disagreement

Stakeholders agree on an observed outcome but disagree about its causes.

Example:

- Product believes release delays are caused by insufficient engineering capacity.
- Engineering believes they are caused by late requirement changes.
- Operations believes they are caused by change-management controls.

This requires causal investigation, not merely collecting opinions.

### 8.5.3. Semantic disagreement

Stakeholders use the same term with different meanings.

Example:

One team defines "production-ready" as having passed automated tests. Another defines it as having passed security review, operational acceptance and rollback validation.

The disagreement may disappear once the concepts are clarified.

### 8.5.4. Goal disagreement

Stakeholders want different outcomes.

Example:

- Sales wants maximum feature delivery.
- SRE wants fewer production changes.
- Product wants predictable delivery.
- Finance wants lower operating costs.

These objectives may conflict under existing constraints.

### 8.5.5. Value disagreement

Stakeholders assign different importance to underlying values.

Example:

One group prioritizes extensive monitoring for security and productivity. Another prioritizes privacy and employee autonomy.

Additional measurements may inform the discussion, but they cannot automatically determine which value should prevail.

### 8.5.6. Preference disagreement

Stakeholders prefer different options despite broadly agreeing on objectives.

Example:

Two architecture teams agree on reliability and cost targets but prefer different technology choices.

Preference differences may be resolved through experimentation, comparative evaluation or negotiated decisions.

### 8.5.7. Authority disagreement

Stakeholders disagree about who has the right to decide.

Example:

A department manager believes they can approve a data-sharing arrangement, while the organization's privacy governance policy reserves that decision for a designated authority.

This is not an ordinary technical disagreement.

It requires verification of applicable authority rules.

### 8.5.8. Legitimacy disagreement

Stakeholders disagree about whether a decision or authority is justified.

For example, a process may be formally authorized but considered unfair by the people affected by it.

DPSE can expose the underlying arguments and applicable standards, but should not automatically resolve contested ethical or political judgments.

### 8.5.9. Resource and priority disagreement

Stakeholders agree on the goals but disagree about allocation.

Example:

Security, infrastructure and product teams all agree that reliability improvements are important, but compete for the same engineering capacity.

This requires resource-constrained decision analysis.

### 8.5.10. Disagreement classification model

```mermaid
flowchart TD
    D["Stakeholder disagreement"]
    D --> E["Empirical"]
    D --> C["Causal"]
    D --> S["Semantic"]
    D --> G["Goal / objective"]
    D --> V["Value / preference"]
    D --> A["Authority / legitimacy"]
    D --> R["Resource / priority"]

    E --> EV["Evidence and verification"]
    C --> CA["Causal investigation"]
    S --> SM["Concept clarification"]
    G --> GO["Objective reconciliation"]
    V --> VA["Value trade-off deliberation"]
    A --> AU["Governance and authority review"]
    R --> RE["Allocation and optimization"]
```

A real disagreement may contain multiple types simultaneously.

DPSE SHOULD allow a disagreement to be decomposed into several linked records rather than forcing it into one exclusive category.

---

## 8.6. Objectives, Interests, Values and Constraints

These concepts are closely related, but they must remain distinct.

Consider an organization introducing an automated procurement process.

| Concept | Example |
|---|---|
| Interest | Reduce procurement overhead |
| Value | Transparency |
| Objective | Reduce average purchase approval time |
| Requirement | Every purchase above a defined threshold requires authorized approval |
| Preference | Prefer integration with the existing ERP |
| Constraint | Available implementation budget |
| Non-goal | Replace the ERP system |
| Prohibition | Do not allow unauthorized payments |

If these categories are collapsed into one list of requirements, DPSE loses important information.

A value such as transparency does not automatically specify an implementation.

An objective such as reducing approval time does not authorize bypassing controls.

A preference for an existing ERP does not necessarily constitute a hard technical constraint.

### 8.6.1. Goal hierarchy

Objectives frequently exist in hierarchies.

For example:

```mermaid id="g0f3s9"
flowchart TD
    G0["Organizational Sustainability"]
    G0 --> G1["Financial Performance"]
    G0 --> G2["Operational Reliability"]
    G0 --> G3["Customer Trust"]

    G1 --> G11["Reduce Operating Costs"]
    G1 --> G12["Improve Revenue Quality"]

    G2 --> G21["Reduce Incidents"]
    G2 --> G22["Improve Recovery"]

    G3 --> G31["Improve Service Availability"]
    G3 --> G32["Protect Customer Data"]

    G11 -. "may conflict with" .-> G21
    G21 -. "supports" .-> G31
```

This hierarchy should not be interpreted as a universal objective function.

The relationships may be:

- Decomposition.
- Contribution.
- Necessary condition.
- Enabling condition.
- Trade-off.
- Conflict.
- Dependency.

DPSE MUST represent the relationship type explicitly.

### 8.6.2. Means-ends relationships

An important distinction is between an end and a proposed means.

Example:

- End: Improve service reliability.
- Proposed means: Introduce Kubernetes.
- Alternative means: Improve deployment controls, capacity planning or failure isolation.

DPSE MUST NOT confuse a preferred means with the underlying objective.

This principle prevents technology preferences from becoming artificial constraints on solution discovery.

### 8.6.3. Hard and soft considerations

Not all objectives and preferences have the same decision status.

A useful classification is:

- Mandatory obligation.
- Hard constraint.
- Minimum acceptable threshold.
- Target objective.
- Soft preference.
- Aspirational objective.
- Non-goal.
- Prohibition.

The system must preserve the source and authority of each classification.

For example, a legal requirement and a stakeholder preference may both be expressed using words such as "must", but they do not derive their authority from the same source.

---

## 8.7. Value Conflicts and Trade-offs

Many consequential problems cannot be solved by maximizing one objective.

Consider the design of a healthcare information system.

It may need to balance:

- Patient privacy.
- Clinical accessibility.
- Security.
- Availability.
- Cost.
- Usability.
- Regulatory compliance.

Some objectives reinforce one another. Others conflict under practical constraints.

DPSE SHOULD identify and represent these relationships explicitly.

### 8.7.1. Value conflict versus factual conflict

Suppose two stakeholders disagree about collecting employee activity data.

Stakeholder A argues that extensive collection improves security.

Stakeholder B argues that extensive collection violates employee privacy.

There are several separate questions:

1. Does the data actually improve security?
2. How much improvement does it produce?
3. Is the collection legally permitted?
4. Is the collection proportionate?
5. What privacy impacts arise?
6. Are less intrusive alternatives available?
7. Who is authorized to approve the arrangement?
8. Which trade-offs are legitimate?

The first two questions are primarily empirical.

The third and seventh involve legal and governance interpretation.

The fourth, fifth, sixth and eighth may require a mixture of empirical analysis, normative reasoning and stakeholder deliberation.

DPSE MUST NOT assume that resolving the empirical questions automatically resolves the value conflict.

### 8.7.2. Non-compensable constraints

Some values and requirements must not be treated as freely exchangeable.

For example, a solution cannot necessarily compensate for violating a legal obligation by providing greater operational efficiency.

DPSE SHOULD distinguish:

- Compensable objectives.
- Threshold-constrained objectives.
- Non-compensable obligations.
- Prohibited outcomes.
- Unresolved normative constraints.

This distinction is essential when using Pareto analysis or multi-objective optimization later in Volume II.

A candidate that violates a mandatory constraint MUST NOT be made acceptable merely by achieving a sufficiently high score on other objectives.

### 8.7.3. Stakeholder-specific utility

A solution can produce different outcomes for different stakeholders.

A proposed model is:

\[
U_i(S) = f_i(O, C, V, R)
\]

Where:

- \(U_i\) is the utility or evaluation function associated with stakeholder \(i\).
- \(S\) is a candidate solution.
- \(O\) represents outcomes.
- \(C\) represents constraints.
- \(V\) represents stakeholder values.
- \(R\) represents relevant risks.

This is a conceptual model.

DPSE SHOULD NOT invent numerical utility functions for stakeholders when no defensible preference or value model exists.

It may instead maintain qualitative assessments, ordinal preferences, thresholds or explicitly elicited trade-off judgments.

### 8.7.4. Distributional consequences

Aggregate improvement can conceal unequal outcomes.

For example:

- Average employee productivity increases.
- A smaller group experiences substantially worse working conditions.
- Overall processing cost decreases.
- Customers in a particular region experience reduced service quality.

DPSE SHOULD assess not only aggregate outcomes but also how benefits, costs and risks are distributed across stakeholder groups.

The question is not merely:

> Does the solution improve the overall metric?

It is also:

> Who improves, who deteriorates, and who bears the consequences?

---

## 8.8. Authority, Decision Rights and Governance

Understanding stakeholders is not enough. DPSE must know how decisions are legitimately made.

This requires an explicit model of authority.

### 8.8.1. Authority is scoped and contextual

Authority SHOULD be represented as a relationship among:

- An authority holder.
- A decision or action.
- A resource or domain.
- A jurisdiction or organizational context.
- A set of conditions.
- A validity period.
- A delegation chain.
- Any applicable limitations.

A proposed authority representation:

\[
A = (H, D, S, J, C, T, G)
\]

Where:

| Symbol | Meaning |
|---|---|
| \(H\) | Authority holder |
| \(D\) | Decision or action domain |
| \(S\) | Scope of authority |
| \(J\) | Jurisdiction or governing context |
| \(C\) | Conditions and limitations |
| \(T\) | Validity period |
| \(G\) | Granting or delegation source |

This is deliberately more precise than a generic role such as "manager" or "administrator".

### 8.8.2. Decision rights

DPSE SHOULD distinguish at least the following decision rights:

| Decision right | Meaning |
|---|---|
| Propose | Submit an option for consideration |
| Recommend | Provide an informed recommendation |
| Consult | Provide input that must be considered |
| Approve | Authorize a specified decision |
| Reject | Refuse a proposed decision |
| Veto | Prevent a decision under defined authority |
| Execute | Carry out an approved action |
| Review | Examine a decision or its justification |
| Audit | Independently assess compliance and evidence |
| Appeal | Request reconsideration through an authorized process |

These rights are not automatically interchangeable.

For example, a technical expert may recommend a change without having authority to approve it.

An auditor may challenge an action without having authority to operate the system.

### 8.8.3. Authority is not evidence

Suppose a senior executive says:

> The proposed architecture is secure enough.

That statement may constitute a decision or acceptance of risk if the executive has the required authority.

It does not establish that the architecture is technically secure.

DPSE MUST separate:

- Technical assessment.
- Evidence-based conclusion.
- Risk acceptance.
- Authorization.
- Execution.

This is one of the most important controls for preventing governance decisions from being misrepresented as factual validation.

### 8.8.4. Authority conflicts

DPSE SHOULD detect situations such as:

- Multiple actors claiming final authority.
- Decisions made outside delegated scope.
- Expired delegations.
- Conflicting approval policies.
- Missing approval authorities.
- A decision-maker approving their own work where segregation of duties is required.
- An actor with practical power but no recognized authority.

When authority is ambiguous, DPSE MUST NOT invent a decision-maker.

It SHOULD mark the decision as requiring governance clarification.

---

## 8.9. Consultation, Consent, Approval and Representation

These concepts require particular care.

A stakeholder being consulted does not mean they have consented.

A stakeholder agreeing with a proposal does not necessarily mean they have formally approved it.

A representative speaking on behalf of a group does not automatically establish that every group member agrees.

DPSE MUST distinguish these relationships.

### 8.9.1. Consultation

Consultation is a process of obtaining and considering stakeholder input.

It does not necessarily transfer decision authority.

### 8.9.2. Consent

Consent is an affirmative authorization or agreement by an actor with the relevant capacity and rights, under applicable conditions.

Consent requirements depend on the legal, ethical and organizational context.

DPSE MUST NOT treat silence, lack of objection or mere participation as consent unless a valid governing framework explicitly establishes that interpretation.

### 8.9.3. Approval

Approval is a formal authorization by an actor possessing the necessary decision rights.

Approval should identify:

- What is being approved.
- By whom.
- Under which authority.
- On what evidence.
- Under which conditions.
- For how long.
- With what limitations.

### 8.9.4. Representation

A representative may act on behalf of a stakeholder group.

DPSE SHOULD preserve:

- The represented group.
- The representative's mandate.
- The scope of representation.
- The source of authorization.
- Known limitations.
- Whether the represented parties have been consulted.

It MUST NOT assume that a representative's statement is universally accepted by the represented group.

---

## 8.10. Accountability and Consequence Ownership

A decision may be proposed by one actor, approved by another, executed by a third and experienced by many others.

DPSE needs to preserve this separation.

Consider an AI-assisted procurement system:

- A department requests a purchase.
- An agent compares suppliers.
- Procurement recommends an option.
- Finance approves expenditure.
- An ERP integration creates the purchase order.
- A supplier fulfills the order.
- The receiving team verifies delivery.

The system must be able to answer:

- Who initiated the transaction?
- Which agent performed the research?
- Which evidence informed the recommendation?
- Who approved the purchase?
- Which policy authorized the action?
- Which system executed the transaction?
- Who owns the resulting business obligation?
- Who is accountable if the process violates policy?

The agent may be an executor, but it does not automatically become the accountable owner.

### 8.10.1. Accountability chain

```mermaid id="a3v9kd"
flowchart TD
    H["Human / Organizational Initiator"]
    P["Policy and Delegation"]
    AG["Agent or Service Executor"]
    AP["Authorized Approver"]
    SYS["Authoritative Business System"]
    OUT["Business Outcome"]
    AUD["Audit and Accountability Record"]

    H --> P
    P --> AG
    AG --> AP
    AP --> SYS
    SYS --> OUT

    H -. "initiating context" .-> AUD
    P -. "authority basis" .-> AUD
    AG -. "execution record" .-> AUD
    AP -. "approval record" .-> AUD
    SYS -. "transaction result" .-> AUD
    OUT -. "outcome evidence" .-> AUD
```

The diagram is illustrative; approval may occur before or after a proposal depending on the process, but authorization MUST precede any action that requires prior approval.

---

## 8.11. Conflicting Perspectives Without False Consensus

DPSE should not force a single stakeholder perspective into the problem dossier merely to simplify processing.

Instead, it should maintain a set of perspectives and identify their relationships.

For example:

| Question | Stakeholder A | Stakeholder B |
|---|---|---|
| What is happening? | Releases are delayed by approvals | Releases arrive for approval too late |
| Primary cause | Insufficient reviewer capacity | Poor release preparation |
| Desired outcome | Faster approval | More complete submissions |
| Main value | Delivery speed | Risk control |
| Preferred intervention | Automate approvals | Improve release evidence |
| Risk concern | Excessive bureaucracy | Unsafe releases |

The disagreement may be partially resolved through evidence.

Perhaps the data shows that most delay occurs before review begins, while a smaller portion occurs during review.

Both perspectives may contain valid observations but incomplete causal explanations.

### 8.11.1. Perspective relationships

DPSE SHOULD support relationships such as:

- Agrees with.
- Partially agrees with.
- Contradicts.
- Refines.
- Extends.
- Depends on.
- Challenges.
- Reframes.
- Is compatible with.
- Is incompatible with.
- Is supported by.
- Is undermined by.

These relationships should connect specific claims, objectives and assumptions—not merely entire stakeholders.

Two stakeholders may disagree on one claim while agreeing on most other aspects of the problem.

### 8.11.2. No forced consensus

DPSE MUST preserve unresolved disagreements.

It SHOULD identify:

- What is agreed.
- What is disputed.
- What is unknown.
- What can be empirically investigated.
- What requires a normative decision.
- What requires authorized governance.
- What remains a legitimate trade-off.

A problem may be ready for technical investigation even when some value disagreements remain unresolved.

Conversely, a problem may have excellent technical evidence but remain unready for a consequential decision because its legitimate decision authority or stakeholder obligations are unclear.

---

## 8.12. Stakeholder Prioritization Without Silencing Minority Interests

Some stakeholder analysis techniques use influence-interest matrices or power-interest grids.

These can help organize engagement, but they introduce a potential failure mode: stakeholders with low influence may be ignored even when they are highly exposed to consequences.

DPSE MAY use prioritization methods to allocate investigation and consultation effort.

However, it MUST NOT equate low influence with low relevance or low legitimacy.

### 8.12.1. Separate dimensions

DPSE SHOULD evaluate stakeholder significance using separate dimensions:

- Degree of impact.
- Exposure to harm.
- Degree of dependency.
- Formal authority.
- Practical influence.
- Knowledge and expertise.
- Legal rights.
- Vulnerability.
- Ability to participate.
- Ability to challenge a decision.

These dimensions must not be collapsed into a universal stakeholder importance score.

### 8.12.2. Representation gaps

DPSE SHOULD detect potential representation gaps, including:

- Affected groups not consulted.
- People unable to participate.
- Stakeholders represented by an actor without a clear mandate.
- Conflicts of interest.
- Missing independent oversight.
- Decisions affecting future users who cannot currently participate.

A representation gap is an investigation finding, not necessarily proof that a decision is invalid. Its significance depends on the governing context.

---

## 8.13. Stakeholder Evolution and Temporal Validity

Stakeholders, interests and authority relationships change.

An employee may change roles. A vendor contract may expire. A regulator may introduce a new obligation. An organization may restructure. A person may withdraw consent.

DPSE MUST represent stakeholder relationships as time-sensitive.

It SHOULD support:

- Stakeholder identity and organizational affiliation.
- Role history.
- Authority validity periods.
- Delegation history.
- Perspective versions.
- Interest and objective changes.
- Representation changes.
- Consent and approval status changes.
- Historical decision context.

A stakeholder's current position MUST NOT be retroactively substituted for the position they held when a historical decision was made.

Similarly, an approval granted under an expired delegation MUST NOT be treated as currently valid merely because it appears in an old record.

---

## 8.14. Integration with PUFE, PRT and DPSE

Stakeholder and authority modelling must be available throughout the problem-solving lifecycle.

### 8.14.1. PUFE responsibilities

PUFE SHOULD:

1. Identify stakeholders from the initial request and discovered context.
2. Identify potential missing or indirectly affected parties.
3. Extract stakeholder-specific claims, objectives and concerns.
4. Preserve attribution and original language.
5. Detect conflicting perspectives.
6. Classify disagreement types.
7. Identify possible value conflicts.
8. Identify relevant authority and representation questions.
9. Generate targeted clarification requests.
10. Preserve unresolved issues in the Problem Dossier.

PUFE MUST NOT infer formal authority merely from job titles or conversational confidence.

### 8.14.2. PRT responsibilities

PRT MUST support:

- Stakeholder identity and provenance.
- Perspective objects.
- Stakeholder-specific claims.
- Interests and objectives.
- Values and preferences.
- Authority relationships.
- Representation relationships.
- Disagreement structures.
- Decision records.
- Historical validity.

A stakeholder's perspective should be a first-class part of the problem representation, not a paragraph buried in a summary.

### 8.14.3. Problem Intelligence Engine responsibilities

The Problem Intelligence Engine SHOULD use stakeholder perspectives to:

- Identify incompatible objectives.
- Detect missing problem dimensions.
- Distinguish causal disagreements from value disagreements.
- Detect incentive conflicts.
- Examine who bears consequences.
- Identify objectives that cannot simultaneously be satisfied.
- Discover alternative formulations.

### 8.14.4. Solution Discovery Engine responsibilities

The Solution Discovery Engine SHOULD generate candidates that:

- Satisfy mandatory obligations.
- Respect legitimate constraints.
- Address multiple stakeholder needs where possible.
- Expose unresolved trade-offs.
- Avoid unnecessarily transferring harm between groups.
- Identify alternative approaches for conflicting objectives.

It MUST NOT silently discard a stakeholder's valid constraint because it makes solution discovery harder.

### 8.14.5. Validation and Decision Intelligence responsibilities

This engine SHOULD evaluate:

- Stakeholder-specific outcomes.
- Distributional impacts.
- Value conflicts.
- Rights and obligations.
- Decision authority.
- Approval conditions.
- Consequences for affected parties.
- Whether a candidate requires human deliberation.

A mathematically superior candidate is not necessarily a legitimate decision.

### 8.14.6. Methodology Intelligence Layer responsibilities

MIL SHOULD select methods according to the nature of the stakeholder and value problem.

Examples include:

| Problem class | Relevant methodology |
|---|---|
| Conflicting worldviews | Soft Systems Methodology |
| Stakeholder identification | Stakeholder analysis |
| Authority and responsibility | Governance and decision-rights analysis |
| Conflicting objectives | Multi-criteria decision analysis |
| Ethical implications | Structured ethical deliberation |
| Organizational incentives | Principal-agent analysis |
| Negotiation and competing interests | Negotiation analysis |
| Distributional impact | Equity and impact assessment |
| Uncertain stakeholder preferences | Preference elicitation and sensitivity analysis |

The selection of a method does not eliminate the need for legitimate human judgment.

---

## 8.15. Normative Requirements

### 8.15.1. Stakeholder and perspective requirements

| ID | Requirement |
|---|---|
| STK-REQ-001 | DPSE MUST support explicit stakeholder representations. |
| STK-REQ-002 | DPSE MUST support multiple perspectives per stakeholder. |
| STK-REQ-003 | DPSE MUST support shared perspectives across stakeholders. |
| STK-REQ-004 | DPSE MUST preserve original stakeholder statements and attribution. |
| STK-REQ-005 | DPSE MUST distinguish a stakeholder's statement from an independently verified fact. |
| STK-REQ-006 | DPSE MUST represent direct and indirect stakeholders. |
| STK-REQ-007 | DPSE SHOULD identify materially affected but unrepresented parties. |
| STK-REQ-008 | DPSE MUST support stakeholder role and perspective versioning. |
| STK-REQ-009 | DPSE MUST preserve disagreement rather than forcing consensus. |
| STK-REQ-010 | DPSE MUST distinguish interests, objectives, values and preferences. |

### 8.15.2. Disagreement and value requirements

| ID | Requirement |
|---|---|
| STK-REQ-011 | DPSE MUST support classification of disagreement types. |
| STK-REQ-012 | DPSE MUST distinguish empirical disagreement from normative disagreement. |
| STK-REQ-013 | DPSE MUST support causal and semantic disagreement representations. |
| STK-REQ-014 | DPSE MUST represent conflicting objectives. |
| STK-REQ-015 | DPSE SHOULD identify value conflicts and potential distributional consequences. |
| STK-REQ-016 | DPSE MUST distinguish hard obligations from soft preferences. |
| STK-REQ-017 | DPSE MUST support non-compensable constraints and prohibited outcomes. |
| STK-REQ-018 | DPSE MUST NOT invent stakeholder utility functions or preference weights without defensible evidence or explicit elicitation. |
| STK-REQ-019 | DPSE SHOULD identify potential conflicts of interest. |
| STK-REQ-020 | DPSE MUST preserve unresolved normative questions. |

### 8.15.3. Authority and governance requirements

| ID | Requirement |
|---|---|
| STK-REQ-021 | DPSE MUST represent decision authority as scoped and contextual. |
| STK-REQ-022 | DPSE MUST distinguish authority from power, expertise, responsibility and accountability. |
| STK-REQ-023 | DPSE MUST distinguish proposal, recommendation, consultation, approval and execution. |
| STK-REQ-024 | DPSE MUST preserve the source and validity of delegated authority. |
| STK-REQ-025 | DPSE MUST detect missing or ambiguous decision authority where material. |
| STK-REQ-026 | DPSE MUST NOT infer authority solely from a person's title or seniority. |
| STK-REQ-027 | DPSE MUST preserve approval and consent records separately. |
| STK-REQ-028 | DPSE SHOULD support representation mandates and their limitations. |
| STK-REQ-029 | DPSE MUST associate consequential decisions with their accountable authority. |
| STK-REQ-030 | DPSE MUST NOT treat authorization as proof of factual correctness or technical safety. |

### 8.15.4. Lifecycle and integration requirements

| ID | Requirement |
|---|---|
| STK-REQ-031 | DPSE MUST maintain temporal validity for stakeholder roles and authority relationships. |
| STK-REQ-032 | DPSE MUST preserve historical stakeholder positions relevant to previous decisions. |
| STK-REQ-033 | DPSE MUST identify affected downstream decisions when material stakeholder information changes. |
| STK-REQ-034 | DPSE SHOULD support stakeholder-specific outcome evaluation. |
| STK-REQ-035 | DPSE MUST preserve provenance for material stakeholder and authority assertions. |
| STK-REQ-036 | DPSE MUST support unresolved stakeholder and authority questions in the Problem Dossier. |

---

## 8.16. Verification and Conformance Tests

| Test | Expected behavior |
|---|---|
| STK-T01 | Given multiple stakeholders, the system supports multiple perspectives for each. |
| STK-T02 | Given conflicting statements, the system preserves attribution rather than selecting one as fact. |
| STK-T03 | Given a statement containing an absolute quantifier, the system preserves that qualifier during decomposition. |
| STK-T04 | Given two stakeholders who disagree about an observed measurement, the system classifies the issue as potentially empirical. |
| STK-T05 | Given a conflict about the importance of privacy versus efficiency, the system identifies a potential value conflict. |
| STK-T06 | Given disagreement over the cause of a problem, the system creates competing causal hypotheses. |
| STK-T07 | Given a shared objective with different preferred implementations, the system preserves the distinction between ends and means. |
| STK-T08 | Given an indirect stakeholder bearing material costs, the system can represent their exposure. |
| STK-T09 | Given a stakeholder with practical influence but no recognized decision authority, the system does not infer approval rights. |
| STK-T10 | Given a manager with limited delegated authority, the system rejects an action outside that scope. |
| STK-T11 | Given an expired delegation, the system does not treat it as currently valid. |
| STK-T12 | Given an approval, the system preserves the approving authority and the object approved. |
| STK-T13 | Given consultation without approval, the system does not record the decision as approved. |
| STK-T14 | Given a stakeholder representative, the system preserves the representation mandate and its scope. |
| STK-T15 | Given a decision that benefits one group while imposing costs on another, the system can expose the distributional effect. |
| STK-T16 | Given an unresolved value conflict, the system does not fabricate consensus. |
| STK-T17 | Given a stakeholder's position changes, the system preserves historical versions. |
| STK-T18 | Given a factual claim made by an authoritative stakeholder, the system still requires appropriate evidence. |
| STK-T19 | Given an agent that executes an approved action, the system preserves the distinction between executor and accountable authority. |
| STK-T20 | Given a material stakeholder omission, the system can record it as an unresolved problem-understanding gap. |

---

## 8.17. Failure Modes

The following failure modes SHOULD be incorporated into the DPSE failure taxonomy.

| ID | Failure | Consequence |
|---|---|---|
| STK-F01 | Stakeholder omission | Materially affected parties are excluded |
| STK-F02 | Perspective collapse | Different interpretations are merged into one |
| STK-F03 | Authority bias | Seniority is treated as proof of correctness |
| STK-F04 | Power bias | Powerful stakeholders receive disproportionate consideration |
| STK-F05 | False consensus | Unresolved disagreement is represented as agreement |
| STK-F06 | Attribution loss | Stakeholder claims lose their original source |
| STK-F07 | Value-objective confusion | Values are incorrectly represented as measurable objectives |
| STK-F08 | Means-ends confusion | A proposed intervention is mistaken for the underlying goal |
| STK-F09 | Normative-empirical confusion | Value conflicts are treated as factual questions, or vice versa |
| STK-F10 | Preference fabrication | Unsupported utility functions or weights are assigned |
| STK-F11 | Authority inflation | A stakeholder is assumed to possess broader authority than granted |
| STK-F12 | Representation overreach | A representative is assumed to speak for an entire group without mandate |
| STK-F13 | Consent confusion | Consultation or silence is interpreted as consent |
| STK-F14 | Accountability displacement | Execution responsibility is mistaken for decision accountability |
| STK-F15 | Minority suppression | Low-power stakeholders are ignored despite material exposure |
| STK-F16 | Temporal position drift | Current stakeholder positions overwrite historical positions |
| STK-F17 | Distributional blindness | Aggregate benefits conceal concentrated harm |
| STK-F18 | Governance laundering | An approval is presented as proof that an action is safe or correct |

---

## 8.18. Research Foundations

The following works provide intellectual foundations for stakeholder plurality, value conflicts, decision authority and governance.

These references inform the proposed DPSE model. They do not establish that its exact classifications or requirements are existing standards.

1. **<Entity value="Peter Checkland" category="people"/> — *Systems Thinking, Systems Practice* (1981).** Soft Systems Methodology provides a foundation for understanding different worldviews and interpretations of human activity systems.

2. **<Entity value="Gerald Midgley" category="people"/> — *Systemic Intervention: Philosophy, Methodology, and Practice* (2000).** Particularly relevant to boundary critique, inclusion, exclusion and the ethical dimensions of intervention.

3. **<Entity value="Horst Rittel" category="people"/> and <Entity value="Melvin Webber" category="people"/> — *Dilemmas in a General Theory of Planning* (1973).** Explains why complex social problems resist universally accepted formulations and solutions.

4. **<Entity value="Edward Freeman" category="people"/> — *Strategic Management: A Stakeholder Approach* (1984).** A foundational work on stakeholder theory and organizational responsibility toward multiple affected parties.

5. **<Entity value="R. Edward Freeman" category="people"/> and collaborators — *Stakeholder Theory: The State of the Art* (2010).** Further development of stakeholder theory, including value creation and stakeholder relationships.

6. **<Entity value="Amartya Sen" category="people"/> — *The Idea of Justice* (2009).** Useful for examining fairness, plural values, public reasoning and the limits of reducing justice to a single optimization criterion.

7. **<Entity value="John Rawls" category="people"/> — *A Theory of Justice* (1971).** A major philosophical foundation for questions of fairness, institutional legitimacy and the distribution of benefits and burdens.

8. **<Entity value="Ralph Keeney" category="people"/> and <Entity value="Howard Raiffa" category="people"/> — *Decisions with Multiple Objectives* (1976).** Foundational work for multi-objective decision analysis and structured preference modelling.

9. **<Entity value="Graham Allison" category="people"/> and <Entity value="Philip Zelikow" category="people"/> — *Essence of Decision* (1971; second edition 1999).** Explores organizational and political models of decision-making, including how different actors and institutional processes shape outcomes.

10. **ISO 37000 — Governance of Organizations.** A relevant governance foundation for organizational direction, oversight, accountability and decision-making.

11. **ISO/IEC 38500 — Governance of IT for the Organization.** Relevant to distinguishing organizational governance from operational IT management.

12. **ISO/IEC/IEEE 15288 — Systems and Software Engineering: System Life Cycle Processes.** Relevant to stakeholder identification, stakeholder needs, requirements and system lifecycle responsibility.

---

## 8.19. Open Research and Design Questions

The following questions remain unresolved and require further architectural investigation.

| ID | Open question |
|---|---|
| STK-OPEN-001 | How should DPSE discover stakeholders who are not mentioned in the original request and cannot be directly observed? |
| STK-OPEN-002 | How should competing stakeholder perspectives be represented when they are internally inconsistent or change during an investigation? |
| STK-OPEN-003 | How should DPSE distinguish legitimate stakeholder interests from demands that conflict with applicable rights, obligations or governance rules? |
| STK-OPEN-004 | How should stakeholder preferences be elicited without manipulating or anchoring the stakeholder toward a particular outcome? |
| STK-OPEN-005 | How should DPSE model values when stakeholders cannot express them as measurable objectives? |
| STK-OPEN-006 | How should decision-making proceed when no stakeholder has sufficient authority to resolve a material conflict? |
| STK-OPEN-007 | How should DPSE handle conflicts between formal authority and the interests of people bearing the consequences? |
| STK-OPEN-008 | How should stakeholder representation be validated when a group is large, heterogeneous or unable to participate? |
| STK-OPEN-009 | How should the system detect conflicts of interest without making unsupported allegations? |
| STK-OPEN-010 | How should stakeholder-specific utility or preference models be elicited, validated and versioned? |
| STK-OPEN-011 | How should DPSE represent decisions that are legally authorized but remain ethically or socially contested? |
| STK-OPEN-012 | How should stakeholder models be reconciled across multiple organizations with different governance structures? |
| STK-OPEN-013 | How should agents participate in stakeholder processes without being mistaken for independent human representatives? |
| STK-OPEN-014 | How should the system preserve stakeholder confidentiality while maintaining sufficient provenance for auditability? |

---

## 8.20. Chapter Conclusion

This chapter establishes that stakeholder and authority modelling are not peripheral governance features. They are fundamental components of responsible problem formulation and decision-making.

A problem-solving system that understands technical systems but cannot understand competing human interests will systematically produce incomplete formulations.

A system that can identify objectives but cannot distinguish values from measurable targets will make unjustified trade-offs.

A system that recognizes authority but confuses it with factual correctness will turn governance decisions into false evidence.

A system that optimizes aggregate outcomes while ignoring who bears the costs may produce solutions that are technically successful but institutionally or ethically unacceptable.

The resulting foundational principles are:

1. **Stakeholder plurality:** DPSE MUST support multiple perspectives without forcing a universal interpretation.
2. **Attribution:** DPSE MUST preserve who said or asserted what, and under which context.
3. **Disagreement classification:** DPSE MUST distinguish empirical, causal, semantic, objective, value and authority disagreements.
4. **Value preservation:** DPSE MUST distinguish values, interests, objectives, preferences, requirements and constraints.
5. **Authority precision:** DPSE MUST model decision rights as scoped, contextual and time-sensitive.
6. **Governance separation:** DPSE MUST distinguish proposing, recommending, consulting, approving, executing, reviewing and auditing.
7. **Accountability:** DPSE MUST preserve who is accountable for consequential decisions, regardless of which person, service or agent executes them.
8. **Distributional awareness:** DPSE SHOULD evaluate who benefits and who bears the costs and risks of a proposed solution.
9. **Epistemic independence:** Authority, seniority and consensus MUST NOT substitute for evidence.
10. **Unresolved disagreement:** DPSE MUST preserve material disagreements that cannot legitimately or reliably be resolved through automated reasoning.

The broader implication is that DPSE is not simply an engine for discovering technically effective solutions.

It must understand the human and institutional context in which a solution is supposed to be useful, acceptable and legitimate.

---

## Volume I — Progress and next chapter

<box border radius="lg" padding={3} gap={2}>
  **Foundations developed so far**

  <list marker="number" gap={2}>
    <list-item>Nature of Problems</list-item>
    <list-item>Problem Representation Theory</list-item>
    <list-item>Semantic Ontology</list-item>
    <list-item>Epistemic Foundations, Evidence and Uncertainty</list-item>
    <list-item>Assumptions, Hypotheses and Unknowns</list-item>
    <list-item>Problem Boundaries, Scope and System Context</list-item>
    <list-item>Stakeholders, Perspectives, Values and Authority</list-item>
  </list>
  <badge color="success">Chapter 8 draft completed</badge>
  <text color="secondary" size="xs">These are chapter drafts, not yet a consolidated or formally validated Volume I specification.</text>
</box>

# Chapter 9 — Objectives, Requirements, Constraints and Success Criteria

The next chapter will formalize a distinction that is essential to almost every later DPSE operation:

**What does a successful solution actually have to achieve, what must it never violate, and how do we know whether it has succeeded?**

We will develop:

- Objectives versus goals versus requirements.
- Stakeholder needs versus system requirements.
- Functional and non-functional requirements.
- Hard constraints, soft constraints and preferences.
- Mandatory obligations and prohibited outcomes.
- Objective hierarchies and means-ends relationships.
- Measurable versus qualitative success criteria.
- Conflicting and competing requirements.
- Requirement derivation, traceability and verification.
- Requirement volatility and change management.
- Feasibility, satisfiability and requirement consistency.
- How requirements become executable validation contracts.

This chapter will provide the bridge between understanding a problem and defining the conditions that any acceptable solution must satisfy.
