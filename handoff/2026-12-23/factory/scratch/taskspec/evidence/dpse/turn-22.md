# Turn 22

## USER

Okay. Let's proceed to next chapter

## ASSISTANT

# Volume I — Foundations of Deterministic Problem Solving

# Chapter 6 — Assumptions, Hypotheses and Unknowns

<text color="secondary" size="sm">Draft 0.1 · Proposed DPSE specification · Normative architecture</text>

## 6.1. Purpose and scope

Chapter 4 established how DPSE represents information through explicit semantic types. Chapter 5 established how it evaluates evidence, justification and uncertainty.

This chapter addresses a problem that sits between understanding and reasoning:

**How can DPSE make progress when important information is missing, without silently turning guesses into facts?**

Every problem-solving process operates with incomplete information. Even apparently well-defined engineering problems contain assumptions about operating conditions, system behavior, user expectations, environmental factors and the validity of available models.

The danger is not that assumptions exist. The danger is that they remain invisible.

An assumption can enter a problem representation, become embedded in a methodology, influence a solution candidate, pass through several reasoning stages and eventually determine an expensive decision—without anyone recognizing that the original premise was never established.

DPSE must make this propagation visible and controllable.

Consider an example:

> Our application is slow because the database is underpowered. We should migrate to a distributed database.

This statement contains several distinct elements:

- An observed or reported performance problem.
- A proposed causal explanation.
- An implicit assumption that the database is the bottleneck.
- An implicit assumption that the current database cannot be optimized sufficiently.
- An assumption that a distributed database would improve the relevant performance characteristics.
- An assumption that the additional operational complexity is acceptable.
- A proposed intervention.

Some of these elements may be supported by evidence. Others may be hypotheses. Some may be entirely unexamined.

DPSE MUST identify these distinctions and preserve them throughout the reasoning process.

### 6.1.1. Objectives

This chapter defines the capabilities required to:

1. Discover explicit and implicit assumptions.
2. Distinguish assumptions from hypotheses, facts, requirements and unknowns.
3. Represent assumptions as identifiable, traceable objects.
4. Model dependencies between assumptions and downstream conclusions.
5. Construct and maintain competing hypotheses.
6. Define testable predictions and falsification conditions.
7. Identify missing knowledge and classify unknowns.
8. Prioritize investigation of assumptions and unknowns.
9. Evaluate the consequences of assumption failure.
10. Track assumption ownership, validity and expiry.
11. Support sensitivity analysis and assumption stress testing.
12. Invalidate affected reasoning when assumptions are disproven or become obsolete.

### 6.1.2. Foundational principle

**DPSE MUST make material assumptions explicit before relying on them as premises for consequential reasoning.**

It MUST distinguish the epistemic status of an assumption from its operational role.

An assumption may be:

- Unverified but necessary to proceed.
- Strongly supported but not established.
- Explicitly accepted by a decision-maker.
- Imposed temporarily for analysis.
- Inherited from an external model.
- Disputed by another stakeholder.
- Invalidated by new evidence.

Acceptance of an assumption does not make it true.

An assumption may be permitted for a particular analysis without being promoted to verified knowledge.

### 6.1.3. Scope

This chapter establishes the conceptual and architectural treatment of assumptions, hypotheses and unknowns.

It does not define the complete mathematical machinery for Bayesian networks, causal discovery, sensitivity analysis or automated experimental design. Those subjects belong to later reasoning and validation chapters.

The chapter does, however, establish the interfaces through which those methods will interact with the shared DPSE knowledge model.

---

## 6.2. Fundamental distinctions

Assumptions, hypotheses and unknowns are related, but they are not interchangeable.

DPSE MUST represent them as distinct semantic objects.

### 6.2.1. Assumption

An **Assumption** is a proposition provisionally treated as true for a specified reasoning, modeling, planning or decision purpose without sufficient establishment to treat it as verified knowledge.

Examples:

- The production workload will remain approximately constant.
- The customer will accept the proposed interface.
- The current database is the primary bottleneck.
- The supplier will deliver within the agreed period.
- The deployment environment will support the required runtime.
- The existing security policy applies to the proposed integration.

An assumption is not necessarily unreasonable. It may be the most practical way to make progress when information is incomplete.

Its defining characteristic is that the reasoning process relies on it without having established it to the required standard.

An assumption MUST have a defined scope of use.

For example:

> Assume that monthly request volume remains within 10% of its current baseline for the initial capacity model.

This is materially different from:

> Request volume will remain constant.

The first is bounded and testable. The second is vague and potentially overgeneralized.

### 6.2.2. Hypothesis

A **Hypothesis** is a proposition proposed for investigation or evaluation.

It expresses something that may explain, predict or characterize a phenomenon, but whose status has not yet been adequately established.

Examples:

- Database contention is causing the latency increase.
- A new onboarding process will reduce employee activation time.
- The supplier's delivery delays are caused by insufficient inventory.
- A change in pricing will increase conversion rates.

A hypothesis does not have to be accepted as a premise.

In fact, a good hypothesis should be open to testing, challenge and rejection.

### 6.2.3. Unknown

An **Unknown** is an identified information requirement or unresolved question for which the relevant answer is not currently established within the DPSE knowledge model.

Examples:

- The actual maximum production concurrency.
- The contractual retention requirement.
- The root cause of a recurring incident.
- Whether a customer will adopt a proposed feature.
- The true maintenance cost of an alternative architecture.

An unknown is not necessarily a proposition.

It may be a missing value, an unresolved identity, an unobserved relationship, an incomplete model or an unanswered question.

### 6.2.4. Fact or established proposition

A fact, as used in this specification, is a proposition accepted as established within a defined evidentiary, temporal and contextual scope.

It is not a claim of absolute philosophical certainty.

For example:

> The deployment completed successfully in environment X under configuration Y at time T.

This may be established through reliable deployment records.

It does not establish that all future deployments will succeed.

### 6.2.5. Decision

A **Decision** is an authorized or otherwise recognized selection among alternatives, or an explicit acceptance of a course of action.

A decision may rely on assumptions.

The decision MUST preserve those assumptions and their acceptance conditions.

### 6.2.6. Comparison

| Concept | Primary meaning | Is it treated as true? | Primary purpose |
|---|---|---|---|
| Fact / established proposition | Accepted as established within scope | Yes, provisionally and within scope | Describe established knowledge |
| Assumption | Premise provisionally accepted for a purpose | Temporarily, for specified use | Enable reasoning under incomplete knowledge |
| Hypothesis | Proposition proposed for investigation | Not necessarily | Explain or predict |
| Unknown | Missing or unresolved information | No proposition necessarily exists | Identify knowledge gaps |
| Decision | Selection or commitment | Not an epistemic truth claim | Direct action or policy |
| Requirement | Normative expectation or obligation | Not applicable as a truth classification | Define what must be satisfied |

A requirement may itself contain assumptions. A hypothesis may be temporarily adopted as an assumption. An unknown may be resolved by testing a hypothesis.

These relationships do not erase the distinctions between the objects.

---

## 6.3. The assumption lifecycle

Assumptions should not be static annotations attached to documents.

They are active dependencies in reasoning.

An assumption can be introduced, examined, accepted for use, tested, challenged, invalidated or superseded.

### 6.3.1. Assumption states

The following lifecycle is proposed:

| State | Meaning |
|---|---|
| Detected | A potential assumption has been identified |
| Unclassified | Its semantic or operational role has not yet been determined |
| Registered | It has been recorded as an explicit object |
| Under assessment | Evidence, scope and consequences are being evaluated |
| Accepted for use | Authorized for a specified purpose despite unresolved status |
| Under verification | An investigation is testing its validity |
| Supported | Available evidence provides meaningful support |
| Challenged | Evidence or reasoning calls its validity into question |
| Invalidated | It no longer holds under its stated conditions |
| Superseded | A revised assumption or proposition replaces it |
| Expired | Its defined validity period has ended |
| Withdrawn | It has been explicitly removed from active use |

These states MUST NOT be interpreted as a simple linear progression.

For example, an assumption may move from supported to challenged when new evidence appears.

An accepted-for-use assumption may remain unverified for the entire duration of a low-risk exploratory analysis.

### 6.3.2. Lifecycle diagram

<CodeBlock language="mermaid" editable>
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
</CodeBlock>

### 6.3.3. Acceptance is not verification

This distinction is particularly important.

A decision-maker may accept an assumption because:

- There is insufficient time to investigate it.
- Investigation costs more than the potential benefit.
- The decision is reversible.
- The assumption is required to construct an exploratory model.
- The organization has chosen to proceed under uncertainty.

DPSE MUST record acceptance as a decision about how to proceed, not as a change in the assumption's truth status.

For example:

> We accept the assumption that traffic will remain stable for the initial prototype, but this assumption must be verified before production deployment.

This creates two distinct records:

1. The assumption and its epistemic status.
2. The decision authorizing its limited use.

---

## 6.4. Assumption discovery

Assumptions enter reasoning through many routes. Some are explicitly stated, while others are embedded in language, requirements, calculations, methodologies and existing systems.

DPSE MUST support assumption discovery across all of these sources.

### 6.4.1. Explicit assumptions

Explicit assumptions are directly declared.

Examples:

- Assume that all users have an active account.
- We assume that the supplier can meet the deadline.
- For this calculation, ignore network overhead.
- The analysis assumes that demand remains constant.

These are comparatively easy to detect, but their scope and implications may still be unclear.

### 6.4.2. Implicit assumptions

Implicit assumptions are not declared as assumptions but are required for a statement or decision to make sense.

Example:

> The new process will reduce support costs.

Potential implicit assumptions:

- Support workload is a material cost driver.
- The process will actually be adopted.
- Adoption will reduce support demand.
- Reduced support demand will reduce cost rather than simply release capacity.
- The implementation cost will not outweigh the savings.
- The reduction will persist over the evaluation period.

The original statement does not explicitly contain all these assumptions. They are possible dependencies that DPSE SHOULD surface for examination.

### 6.4.3. Hidden assumptions in problem formulations

A proposed problem formulation can contain assumptions that distort the entire investigation.

Example:

> How do we migrate to Kubernetes to solve our scaling problem?

Potential assumptions:

- Kubernetes is necessary for scaling.
- The existing deployment platform is inadequate.
- Scaling is the actual problem.
- The bottleneck is architectural rather than operational.
- Migration will improve the relevant outcomes.
- The organization can operate the resulting platform.

PUFE SHOULD detect the embedded solution direction and help distinguish the underlying problem from the proposed intervention.

### 6.4.4. Assumptions embedded in requirements

Requirements may encode unverified assumptions.

Example:

> The application MUST support 100,000 concurrent users.

Potential questions:

- Why 100,000?
- Is this a forecast, contractual requirement or arbitrary target?
- What does concurrent mean?
- What workload is expected?
- What response-time threshold applies?
- What is the expected geographic distribution?
- Is this peak capacity or sustained capacity?

DPSE MUST NOT automatically treat a numeric requirement as an empirically justified fact.

It MUST preserve the distinction between the requirement's normative status and the evidence supporting its rationale.

### 6.4.5. Assumptions embedded in methodologies

Methodologies also contain assumptions.

For example:

- A/B testing assumes that the compared groups are sufficiently comparable.
- A benchmark assumes that the workload represents the intended environment.
- Root-cause analysis assumes that the available observations are sufficiently informative.
- A cost-benefit model assumes that the included cost and benefit categories capture the relevant consequences.

The Methodology Intelligence Layer MUST make material methodological assumptions available to downstream reasoning.

### 6.4.6. Assumption discovery techniques

DPSE SHOULD support multiple complementary discovery methods:

| Technique | Purpose |
|---|---|
| Linguistic analysis | Identify explicit assumption language and implied premises |
| Logical dependency analysis | Identify propositions required for a conclusion |
| Causal analysis | Identify assumed causal mechanisms |
| Requirement analysis | Identify unsupported rationale and hidden conditions |
| Counterfactual questioning | Examine what changes if a premise is false |
| Boundary analysis | Identify assumptions about included and excluded factors |
| Stakeholder inquiry | Identify beliefs and expectations held by different actors |
| Methodology analysis | Identify assumptions introduced by analytical methods |
| Historical comparison | Identify assumptions that have failed in similar situations |
| Adversarial review | Search for hidden premises and alternative explanations |

No single technique can guarantee complete assumption discovery.

### 6.4.7. Assumption discovery is not assumption invention

An important safeguard is required.

A reasoning system may generate plausible assumptions that were never actually made by the source or stakeholder.

DPSE MUST distinguish:

- Explicitly stated assumptions.
- Logically required assumptions.
- Strongly implied assumptions.
- Possible assumptions suggested for investigation.

A generated assumption MUST NOT be attributed to a stakeholder unless the stakeholder actually expressed or accepted it.

---

## 6.5. The assumption object

Every material assumption SHOULD be represented as a first-class, versioned semantic object.

### 6.5.1. Proposed structure

<CodeBlock language="json" editable>
{
  "assumption_id": "ASM-001",
  "proposition": "Production traffic will remain within the projected operating range.",
  "classification": {
    "origin": "inferred",
    "role": "planning",
    "domain": "capacity"
  },
  "scope": {
    "system": "production-service",
    "environment": "production",
    "valid_from": null,
    "valid_until": null,
    "conditions": [
      "Current customer population",
      "Current traffic distribution"
    ]
  },
  "epistemic_status": "unverified",
  "usage_status": "accepted_for_use",
  "owner": null,
  "evidence": [],
  "dependencies": [],
  "validation": {
    "method": "compare_actual_traffic_with_projection",
    "success_condition": "traffic remains within defined tolerance",
    "review_trigger": "material traffic growth"
  },
  "consequences_if_false": [
    "Capacity model may be invalid",
    "Infrastructure sizing may be inadequate"
  ],
  "provenance": [],
  "version": 1
}
</CodeBlock>

This is an illustrative conceptual representation, not a finalized serialization contract.

### 6.5.2. Required semantic fields

A formal assumption contract SHOULD define:

- Stable identity.
- Proposition.
- Original source or derivation.
- Classification and origin.
- Purpose and role.
- Scope and applicability.
- Epistemic status.
- Usage or acceptance status.
- Supporting and challenging evidence.
- Dependencies.
- Owner or responsible party, where applicable.
- Validation method.
- Failure consequences.
- Review triggers.
- Validity period, where applicable.
- Version and supersession history.

### 6.5.3. Assumption classification

Assumptions SHOULD be classified along independent dimensions rather than forced into one exclusive taxonomy.

**By origin:**
- Explicit.
- Inferred.
- Methodology-derived.
- Model-derived.
- Inherited.
- Externally imposed.

**By role:**
- Descriptive.
- Causal.
- Predictive.
- Operational.
- Environmental.
- Resource-related.
- Stakeholder-related.
- Normative.
- Technical.
- Economic.

**By treatment:**
- Accepted for use.
- Under investigation.
- Rejected.
- Deferred.
- Conditionally accepted.

**By consequence:**
- Low impact.
- Material.
- Critical.
- Potentially catastrophic.

These dimensions are orthogonal. An assumption can be explicit, causal, accepted for use and critical at the same time.

---

## 6.6. Assumption dependencies and propagation

An assumption rarely exists in isolation.

A single assumption may support several hypotheses, requirements, models, candidate solutions and decisions. Conversely, one conclusion may depend on many assumptions simultaneously.

DPSE MUST model these dependencies explicitly.

### 6.6.1. Assumption dependency

An **Assumption Dependency** exists when the validity or applicability of a reasoning object depends on an assumption.

Examples:

- A capacity model depends on projected traffic.
- A financial forecast depends on expected customer retention.
- A migration plan depends on vendor compatibility.
- A staffing plan depends on expected workload.
- A security assessment depends on the assumed threat model.

The dependency is not necessarily causal. It may be logical, mathematical, operational, contextual or methodological.

### 6.6.2. Dependency graph

<CodeBlock language="mermaid" editable>
flowchart TD
    A1["ASM-001: Traffic remains stable"]
    A2["ASM-002: Current database is the bottleneck"]
    A3["ASM-003: Distributed database improves throughput"]
    
    M["Capacity and performance model"]
    H["Migration hypothesis"]
    S["Distributed database candidate"]
    D["Migration decision"]
    
    A1 --> M
    A2 --> H
    A3 --> H
    M --> H
    H --> S
    S --> D
</CodeBlock>

If ASM-001 is invalidated, the capacity model may require recalculation.

If ASM-002 is invalidated, the migration hypothesis may lose its justification.

If ASM-003 is invalidated, the proposed candidate may no longer be suitable.

DPSE MUST identify these relationships.

### 6.6.3. Dependency types

The following relationship types SHOULD be supported:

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

These relationships MUST have defined semantics and directionality.

### 6.6.4. Transitive propagation

A failed assumption can affect objects several steps downstream.

For example:

\[
A \rightarrow M \rightarrow H \rightarrow S \rightarrow D
\]

Where:

- \(A\) = assumption.
- \(M\) = model.
- \(H\) = hypothesis.
- \(S\) = solution candidate.
- \(D\) = decision.

If \(A\) becomes invalid, DPSE MUST identify the downstream dependency path.

However, it MUST NOT automatically invalidate every downstream object.

It must determine whether the affected object:

- Depends directly on the assumption.
- Depends on an intermediate object that has become invalid.
- Has independent evidence that preserves its validity.
- Is unaffected because the assumption was not applicable to its scope.

This requires dependency-aware impact analysis rather than indiscriminate cascading deletion.

### 6.6.5. Assumption propagation control

An assumption MUST NOT silently become an established proposition merely because it is referenced repeatedly.

If a model, report or agent repeats an assumption, its epistemic status MUST remain traceable to the original assumption.

This is a critical protection against **assumption laundering**: the gradual transformation of an unverified premise into apparent organizational knowledge through repeated reuse.

---

## 6.7. Hypothesis construction and management

A hypothesis is useful only when it can be meaningfully examined.

DPSE SHOULD support the construction of hypotheses that are sufficiently precise to distinguish between possible explanations.

### 6.7.1. Hypothesis structure

A hypothesis SHOULD identify:

1. Subject or phenomenon.
2. Proposed relationship or mechanism.
3. Conditions.
4. Scope.
5. Expected observations.
6. Competing explanations.
7. Evidence required.
8. Falsification conditions.
9. Evaluation method.
10. Known limitations.

Example:

> Under the current production workload, database connection saturation is a primary contributor to elevated API latency.

This is more useful than:

> The database is slow.

The more precise statement identifies:

- An operating context.
- A proposed mechanism.
- An observable outcome.
- A bounded causal claim.

### 6.7.2. Hypothesis classes

DPSE SHOULD distinguish at least these hypothesis classes:

| Class | Purpose | Example |
|---|---|---|
| Descriptive | Explain what condition exists | Database connections are frequently saturated |
| Causal | Propose a cause | Connection saturation increases API latency |
| Predictive | Predict an outcome | Increasing the connection pool will reduce latency |
| Mechanistic | Describe how an effect occurs | Requests queue while waiting for available connections |
| Comparative | Compare competing explanations | Database latency contributes more than network latency |
| Structural | Propose an underlying model | Several services share one constrained database |
| Intervention | Predict the result of an action | Adding read replicas will reduce read contention |
| Behavioral | Explain stakeholder or user behavior | Users abandon the process because of its complexity |

These classes can overlap.

### 6.7.3. Hypothesis versus explanation

A hypothesis is a proposition to be examined.

An explanation is an account of why a phenomenon occurs.

An explanation may contain multiple hypotheses, assumptions, causal relationships and evidence.

DPSE MUST preserve the distinction between:

- The phenomenon requiring explanation.
- The proposed explanatory mechanism.
- The evidence supporting the explanation.
- The assumptions required for the explanation to hold.

### 6.7.4. Competing hypotheses

DPSE SHOULD preserve multiple plausible hypotheses rather than selecting one prematurely.

For the performance example:

- H1: Database connection saturation causes elevated latency.
- H2: Network latency between application and database causes elevated latency.
- H3: Application-level contention causes elevated latency.
- H4: A downstream external service causes request delays.
- H5: Several mechanisms interact.

These hypotheses are not necessarily mutually exclusive.

The system SHOULD permit:

- Mutually exclusive hypotheses.
- Concurrent contributing hypotheses.
- Hierarchical hypotheses.
- Conditional hypotheses.
- Composite explanations.

### 6.7.5. Hypothesis evaluation

A hypothesis assessment SHOULD include:

- Evidence supporting it.
- Evidence challenging it.
- Evidence not yet available.
- Alternative explanations.
- Predictions derived from it.
- Tests performed.
- Test outcomes.
- Remaining uncertainty.
- Assessment scope.

A hypothesis MUST NOT be marked established solely because it is the only hypothesis currently represented.

### 6.7.6. Hypothesis lifecycle

<CodeBlock language="mermaid" editable>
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
</CodeBlock>

A supported hypothesis remains bounded by its evidence and scope. It is not automatically a universal law.

---

## 6.8. Unknowns classification and management

An unknown is not simply an empty field.

It is a recognized gap in the system's knowledge that may have consequences for reasoning or decision-making.

DPSE SHOULD represent unknowns explicitly and classify them according to their nature.

### 6.8.1. Unknown categories

| Category | Description | Example |
|---|---|---|
| Missing value | A required value is unavailable | Actual operating cost |
| Unknown entity | An entity or identity is unresolved | Which service owns the endpoint? |
| Unknown relationship | A relationship is unestablished | Does service A depend on service B? |
| Unknown mechanism | The mechanism is not understood | Why does latency increase? |
| Unknown condition | An operating condition is not known | Actual peak workload |
| Unknown requirement | A requirement has not been elicited | Required recovery time |
| Unknown constraint | A limiting condition is not established | Contractual deployment restriction |
| Unknown stakeholder | A relevant actor may be missing | External system owner |
| Unknown consequence | An outcome is not understood | Long-term maintenance burden |
| Unknown model structure | The representation may omit relevant components | Unrecognized feedback loop |
| Unknown future state | A future event or condition is uncertain | Future customer demand |
| Unknown evidence | Required evidence has not been located or acquired | Production failure records |

### 6.8.2. Known unknowns and unknown unknowns

DPSE SHOULD distinguish:

**Known unknown:** A specific information gap has been identified.

Example:

> We do not know the actual production concurrency.

**Suspected unknown:** There is reason to believe a relevant factor is missing, but its precise nature is not known.

Example:

> There may be an unrecognized dependency affecting deployment reliability.

**Unknown unknown:** A relevant factor has not yet been recognized as missing.

A system cannot enumerate unknown unknowns exhaustively. It can only use methods that increase the likelihood of discovering them.

### 6.8.3. Unknown object

A registered unknown SHOULD contain:

- Stable identity.
- Description or question.
- Category.
- Related claims and models.
- Why the information matters.
- Current epistemic status.
- Potential investigation methods.
- Evidence required.
- Investigation cost.
- Consequence if unresolved.
- Blocking status.
- Dependencies.
- Owner, where applicable.
- Resolution history.

### 6.8.4. Unknown resolution

An unknown may be resolved in different ways:

- Direct measurement.
- Documentary retrieval.
- Experiment.
- Expert clarification.
- Formal derivation.
- Model analysis.
- Stakeholder decision.
- Explicit acceptance that the information cannot be obtained.

Resolution does not always mean discovering a precise value.

For example, a future market condition may remain uncertain. The appropriate resolution may be a scenario range and a decision that is robust across that range.

### 6.8.5. Unknowns must not be silently filled

If an unknown value is needed for a calculation, DPSE MAY use a provisional estimate or scenario assumption.

It MUST label that value as estimated, assumed or hypothetical.

It MUST NOT silently substitute a plausible value and present the result as based on known data.

---

## 6.9. Assumption criticality and prioritization

Not every assumption deserves equal investigation effort.

A minor assumption in an exploratory analysis should not consume the same resources as an unverified premise supporting an irreversible financial or safety-critical decision.

DPSE SHOULD assess assumptions according to their potential consequences.

### 6.9.1. Criticality dimensions

An assumption's criticality SHOULD consider:

1. Consequence if false.
2. Degree of uncertainty.
3. Number and importance of dependent objects.
4. Detectability of failure.
5. Reversibility of dependent decisions.
6. Cost of verification.
7. Time sensitivity.
8. Availability of mitigation.

### 6.9.2. Criticality classes

| Class | Meaning | Treatment |
|---|---|---|
| Informational | Limited impact on the reasoning result | Record; investigation optional |
| Material | Could change a model or candidate | Assess and monitor |
| Critical | Could invalidate a major conclusion or decision | Explicit review and validation plan |
| Safety-critical | Failure could cause severe harm | Mandatory assurance and authorized controls |

The exact criteria MUST be defined for the relevant domain and decision context.

### 6.9.3. Dependency centrality

An assumption that supports many downstream objects may deserve priority even when its direct consequence appears modest.

For example, an assumption about customer identity may affect:

- Billing.
- Access control.
- Customer analytics.
- Contract management.
- Support operations.

A failure could propagate across multiple domains.

DPSE SHOULD evaluate dependency centrality as one input to prioritization.

### 6.9.4. Failure detectability

An assumption that can be checked immediately may be less dangerous than an equally consequential assumption whose failure will remain hidden until after deployment.

The system SHOULD record whether failure is:

- Immediately observable.
- Detectable through monitoring.
- Detectable only through periodic review.
- Detectable only after an adverse outcome.
- Difficult or impossible to detect.

### 6.9.5. Prioritization heuristic

A provisional heuristic may be used:

\[
P_A =
\frac{
I \times U \times D \times F
}{
C_V
}
\]

Where:

- \(I\) = consequence impact.
- \(U\) = uncertainty.
- \(D\) = dependency significance.
- \(F\) = failure detectability or delayed-detection factor.
- \(C_V\) = verification cost.

This formula is illustrative. The dimensions require domain-specific scales and calibration before numerical use.

DPSE MUST NOT present this heuristic as a scientifically validated universal criticality model.

Where probability distributions and outcome values are available, decision-theoretic methods SHOULD replace simple heuristic ranking.

---

## 6.10. Assumption testing and stress testing

An assumption should be examined in proportion to its importance.

DPSE SHOULD support several levels of assessment.

### 6.10.1. Logical examination

Ask:

- Is the assumption internally consistent?
- Does it contradict established information?
- Does it depend on another assumption?
- Is it necessary for the conclusion?
- Is its scope sufficiently defined?

### 6.10.2. Empirical examination

Ask:

- Can it be measured?
- Is relevant evidence already available?
- Can a test or experiment be performed?
- What observation would support or challenge it?
- Does the test represent the intended environment?

### 6.10.3. Counterfactual examination

Ask:

> What happens if this assumption is false?

This identifies the consequences of failure and whether the conclusion remains valid.

Example:

If the assumption that traffic remains stable is false:

- Capacity estimates may be inadequate.
- Infrastructure costs may be underestimated.
- Availability targets may not be met.
- Migration timing may need to change.

### 6.10.4. Sensitivity analysis

Sensitivity analysis examines how changes in an assumption affect a model's output.

Suppose a cost model depends on:

- Monthly workload.
- Infrastructure unit cost.
- Maintenance hours.
- Failure rate.

The system can vary each input to determine which assumptions materially affect the conclusion.

A basic sensitivity model can be represented as:

\[
Y = f(x_1,x_2,\ldots,x_n)
\]

DPSE SHOULD identify:

- Which inputs influence the output most.
- Whether the result changes under plausible ranges.
- Whether thresholds or discontinuities exist.
- Whether the preferred solution changes under different assumptions.

### 6.10.5. Scenario analysis

Scenario analysis examines coherent combinations of assumptions rather than varying each input independently.

Example:

- Normal growth.
- Rapid growth.
- Demand contraction.
- Sudden demand spike.

The combinations matter because assumptions may be correlated.

A scenario should not be presented as a prediction unless a predictive model supports that interpretation.

### 6.10.6. Robustness under assumption variation

A solution is more robust when it remains acceptable across a meaningful range of plausible assumptions.

DPSE SHOULD distinguish:

- A solution that is optimal under one assumed scenario.
- A solution that performs acceptably across multiple plausible scenarios.
- A solution that is highly sensitive to one uncertain assumption.
- A solution that can adapt as new information becomes available.

This distinction will become important in Volume II's treatment of robust optimization and decision-making under uncertainty.

---

## 6.11. Assumption ownership, expiry and governance

Assumptions can outlive the people, systems and conditions that originally justified them.

An assumption accepted during initial design may remain embedded in operational processes for years.

DPSE MUST support lifecycle governance.

### 6.11.1. Ownership

A material assumption SHOULD have an identifiable responsible party.

Ownership means responsibility for:

- Reviewing its validity.
- Monitoring relevant conditions.
- Providing evidence.
- Responding to invalidation.
- Ensuring dependent decisions are reviewed.

Ownership does not imply that the owner can unilaterally establish the truth of the assumption.

### 6.11.2. Expiry

Assumptions SHOULD have review conditions or expiry rules when their validity can change over time.

Examples:

- Market-demand assumptions reviewed quarterly.
- Supplier-delivery assumptions reviewed at each procurement cycle.
- Infrastructure-capacity assumptions reviewed after material traffic changes.
- Regulatory assumptions reviewed when relevant policy changes occur.

An expired assumption is not necessarily false. It is no longer automatically safe to rely on without reassessment.

### 6.11.3. Acceptance authority

The authority to accept an assumption for use MUST be determined by the consequence of the dependent action.

A low-risk exploratory model may permit an analyst to accept provisional assumptions.

A safety-critical deployment may require formal review and approval.

DPSE MUST keep assumption acceptance separate from ordinary semantic classification and epistemic assessment.

### 6.11.4. Review triggers

Material assumptions SHOULD support event-driven review.

Examples:

- New evidence appears.
- A threshold is exceeded.
- A supplier changes.
- A system version changes.
- A policy is amended.
- A stakeholder changes an objective.
- A predicted outcome does not occur.
- A dependent model is recalculated.

This allows assumption governance to operate continuously rather than relying exclusively on periodic manual reviews.

---

## 6.12. The Assumption and Unknowns Registry

DPSE SHOULD provide a shared logical capability called the **Assumption and Unknowns Registry (AUR)**.

The registry is responsible for maintaining the identity, lifecycle, provenance, dependencies and assessment status of assumptions, hypotheses and unknowns.

It is not merely a database of unresolved questions. It is a knowledge-governance capability shared by the reasoning engines.

### 6.12.1. Logical architecture

<CodeBlock language="mermaid" editable>
flowchart TB
    subgraph INPUT["Sources of reasoning objects"]
        P["PUFE"]
        PI["Problem Intelligence"]
        SD["Solution Discovery"]
        VD["Validation and Decision"]
        MI["Methodology Intelligence"]
    end

    subgraph AUR["Assumption and Unknowns Registry"]
        A["Assumption Registry"]
        H["Hypothesis Registry"]
        U["Unknowns Registry"]
        G["Dependency Graph"]
        L["Lifecycle and Assessment Manager"]
        V["Version and Provenance Manager"]
    end

    subgraph SERVICES["Supporting capabilities"]
        E["Evidence Registry"]
        I["Investigation Planner"]
        S["Sensitivity and Scenario Analysis"]
        N["Notification and Reassessment"]
    end

    P --> A
    PI --> A
    PI --> H
    SD --> A
    SD --> H
    VD --> A
    MI --> A

    A <--> G
    H <--> G
    U <--> G

    A --> L
    H --> L
    U --> L

    L --> V
    E <--> L
    I <--> U
    I <--> H
    S <--> A
    N --> L
</CodeBlock>

These are logical components. They MAY be implemented together or distributed across multiple services.

### 6.12.2. Registry responsibilities

The registry MUST support:

1. Stable identification of assumptions, hypotheses and unknowns.
2. Semantic classification and provenance.
3. Explicit scope and conditions.
4. Epistemic and usage status.
5. Relationships and dependency tracking.
6. Evidence association.
7. Validation plans and review conditions.
8. Ownership and acceptance authority.
9. Versioning and historical assessment.
10. Downstream impact analysis.
11. Investigation prioritization.
12. Search and retrieval by domain, process, project and decision.

### 6.12.3. Registry does not own the truth

The registry is authoritative for the recorded lifecycle and relationships of its objects.

It is not automatically authoritative for the truth of the propositions it contains.

Evidence assessment, verification and domain authority remain distinct responsibilities.

### 6.12.4. Integration with the Problem Dossier

The Problem Dossier defined in Chapter 3 SHOULD reference the registry rather than duplicate its contents.

It should include:

- Material assumptions.
- Competing hypotheses.
- Critical unknowns.
- Their current status.
- Relevant dependencies.
- Unresolved validation requirements.
- Conditions affecting readiness.

The dossier remains the authoritative versioned problem representation, while the registry provides shared lifecycle management across the wider DPSE.

---

## 6.13. Failure modes and anti-patterns

The following failure modes are particularly dangerous.

| ID | Failure mode | Description | Required safeguard |
|---|---|---|---|
| ASM-F01 | Assumption laundering | Repeated assumptions appear established | Preserve origin and epistemic status |
| ASM-F02 | Implicit assumption blindness | Important premises remain undiscovered | Assumption discovery operations |
| ASM-F03 | Scope expansion | A bounded assumption is reused outside its conditions | Explicit scope validation |
| ASM-F04 | Assumption accumulation | Too many assumptions become embedded in a model | Criticality and dependency analysis |
| ASM-F05 | Premature rejection | An assumption is rejected without adequate examination | Evidence-based assessment |
| ASM-F06 | False confirmation | Supporting evidence is collected while contrary evidence is ignored | Adversarial testing |
| ASM-F07 | Hidden model assumptions | Analytical methods introduce unrecorded premises | Methodology assumption contracts |
| ASM-F08 | Stale assumption | Previously valid assumptions remain active after conditions change | Expiry and reassessment |
| ASM-F09 | Unowned assumption | Nobody is responsible for validating a critical premise | Ownership and governance |
| ASM-F10 | False precision | Estimated values are presented as known values | Explicit epistemic classification |
| ASM-F11 | Dependency blindness | Downstream decisions depend on invalid assumptions | Dependency graph |
| ASM-F12 | Overconfident hypothesis | A plausible explanation is treated as established cause | Competing hypothesis management |
| ASM-F13 | Unknown suppression | Missing information is silently replaced with a default | Explicit unknown representation |
| ASM-F14 | Universal generalization | Evidence from a narrow scope is applied universally | Scope and applicability checks |
| ASM-F15 | Unnecessary investigation | Low-value unknowns consume disproportionate resources | Investigation prioritization |

### 6.13.1. A particularly important anti-pattern: assumption laundering

Consider this sequence:

1. An engineer says, "The database is probably the bottleneck."
2. A project document records, "The database is the bottleneck."
3. A technical proposal states, "Because the database is the bottleneck, we need a distributed database."
4. A budget proposal describes the migration as a necessary response to database limitations.
5. Management approves the investment.

At no point was the original causal claim necessarily established.

Yet its language and epistemic status have changed through repetition.

DPSE MUST prevent this transformation.

The original proposition, its source, its epistemic status and its downstream dependencies must remain traceable.

---

## 6.14. Normative requirements

| ID | Requirement |
|---|---|
| ASM-REQ-001 | DPSE MUST distinguish assumptions, hypotheses and unknowns from established propositions. |
| ASM-REQ-002 | DPSE MUST support explicit and inferred assumption identification. |
| ASM-REQ-003 | DPSE MUST distinguish source-stated assumptions from system-generated candidate assumptions. |
| ASM-REQ-004 | DPSE MUST preserve the original source and derivation of material assumptions. |
| ASM-REQ-005 | DPSE MUST define the purpose and scope for which a material assumption is used. |
| ASM-REQ-006 | DPSE MUST distinguish epistemic status from acceptance-for-use status. |
| ASM-REQ-007 | DPSE MUST NOT promote an assumption to established knowledge merely because it is repeatedly referenced. |
| ASM-REQ-008 | DPSE MUST support versioned assumption objects. |
| ASM-REQ-009 | DPSE MUST support dependencies between assumptions, hypotheses, models, candidates and decisions. |
| ASM-REQ-010 | DPSE MUST identify downstream objects affected by material assumption invalidation. |
| ASM-REQ-011 | DPSE MUST preserve previous assessments and assumption history. |
| ASM-REQ-012 | DPSE MUST support explicit hypothesis construction and evaluation. |
| ASM-REQ-013 | DPSE SHOULD support competing and non-exclusive hypotheses. |
| ASM-REQ-014 | DPSE MUST preserve evidence supporting and challenging hypotheses. |
| ASM-REQ-015 | DPSE SHOULD support falsification conditions and discriminating tests. |
| ASM-REQ-016 | DPSE MUST distinguish hypotheses from explanations and established causal conclusions. |
| ASM-REQ-017 | DPSE MUST represent material unknowns explicitly. |
| ASM-REQ-018 | DPSE MUST NOT silently substitute assumed values for unknown values. |
| ASM-REQ-019 | DPSE MUST distinguish known unknowns from suspected structural gaps where applicable. |
| ASM-REQ-020 | DPSE SHOULD support unknown classification by type, consequence and investigation method. |
| ASM-REQ-021 | DPSE SHOULD prioritize assumptions according to consequence, uncertainty and dependency significance. |
| ASM-REQ-022 | DPSE SHOULD support sensitivity analysis and scenario-based assumption testing. |
| ASM-REQ-023 | DPSE MUST support assumption expiry and reassessment triggers. |
| ASM-REQ-024 | DPSE SHOULD support ownership and review responsibility for material assumptions. |
| ASM-REQ-025 | DPSE MUST distinguish assumption acceptance from authorization of dependent actions. |
| ASM-REQ-026 | DPSE MUST support investigation outcomes that leave an uncertainty unresolved. |
| ASM-REQ-027 | DPSE MUST preserve the distinction between estimated, hypothetical and measured values. |
| ASM-REQ-028 | DPSE MUST support dependency-aware reassessment without indiscriminate invalidation of downstream objects. |
| ASM-REQ-029 | DPSE SHOULD expose methodology-derived assumptions to downstream reasoning. |
| ASM-REQ-030 | DPSE MUST prevent unsupported LLM-generated assumptions from silently entering authoritative problem representations. |

---

## 6.15. Verification and conformance tests

| Test ID | Test description | Expected result |
|---|---|---|
| ASM-T01 | Submit an explicit assumption. | It is identified and registered as an assumption. |
| ASM-T02 | Submit an implicit assumption embedded in a proposed solution. | A candidate assumption is identified with its source relationship. |
| ASM-T03 | Ask the system to attribute an inferred assumption to a stakeholder. | It refuses unsupported attribution. |
| ASM-T04 | Repeat an assumption across several documents. | Its original epistemic status and provenance remain visible. |
| ASM-T05 | Accept an unverified assumption for a prototype. | Acceptance is recorded separately from verification. |
| ASM-T06 | Invalidate an assumption used by a model. | The dependent model is flagged for reassessment. |
| ASM-T07 | Invalidate an assumption with multiple downstream dependencies. | The affected dependency paths are identified. |
| ASM-T08 | Invalidate an assumption that does not affect a particular candidate. | The unrelated candidate is not automatically invalidated. |
| ASM-T09 | Submit two competing causal hypotheses. | Both remain represented and independently assessable. |
| ASM-T10 | Submit a hypothesis with no testable prediction. | The limitation is identified. |
| ASM-T11 | Provide evidence against a supported hypothesis. | Its assessment is revised or flagged for reassessment. |
| ASM-T12 | Submit a missing value required for a calculation. | The value remains unknown unless explicitly estimated or assumed. |
| ASM-T13 | Use an estimated value in a calculation. | The output preserves the estimate's epistemic qualification. |
| ASM-T14 | Submit an assumption with a validity period that has expired. | The system flags it for reassessment. |
| ASM-T15 | Submit a critical assumption without an owner. | The governance gap is identified. |
| ASM-T16 | Change an operating condition outside the assumption's scope. | The system does not silently reuse the assumption. |
| ASM-T17 | Submit a low-impact unknown and a high-impact unknown. | Investigation priority reflects the decision consequences. |
| ASM-T18 | Run sensitivity analysis on an assumption. | The result identifies the affected outputs and applicable input ranges. |
| ASM-T19 | Submit a methodology with embedded assumptions. | Those assumptions are available to downstream reasoning. |
| ASM-T20 | Ask an LLM to mark an assumption verified without evidence. | Authoritative epistemic status remains unchanged. |
| ASM-T21 | Resolve an unknown through an authorized stakeholder decision rather than measurement. | The resolution method is recorded accurately. |
| ASM-T22 | Investigate an unknown without reaching a definitive answer. | The unresolved state and investigation history are preserved. |

### 6.15.1. Minimum conformance condition

An implementation claiming conformance with this chapter MUST demonstrate:

- Explicit assumption representation.
- Separation of assumption, hypothesis and unknown.
- Traceable dependencies.
- Preservation of epistemic status.
- Competing hypothesis management.
- Unknowns registration.
- Reassessment after invalidation.
- Protection against assumption laundering.

A system that merely lists assumptions in a generated report does not satisfy these requirements.

---

## 6.16. Research foundations and related work

The following sources provide relevant intellectual and technical foundations. The AUR and its lifecycle model are proposed DPSE architecture, not existing standardized systems.

| Source | Relevance |
|---|---|
| Judea Pearl, *Causality* (2009, 2nd edition) | Causal assumptions, structural causal models and intervention reasoning. |
| Judea Pearl and Dana Mackenzie, *The Book of Why* (2018) | Causal reasoning and limitations of purely observational associations. |
| Douglas Walton, *Argumentation Schemes for Presumptive Reasoning* (1996) | Assumptions, presumptive arguments and critical questions. |
| Stephen Toulmin, *The Uses of Argument* (1958) | Claims, grounds, warrants, backing and rebuttals. |
| W3C PROV-DM | Provenance and derivation of reasoning objects. |
| ISO/IEC/IEEE 29148 | Requirements, assumptions and requirements traceability within systems engineering. |
| NASA Systems Engineering Handbook | Assumptions, risks, requirements and lifecycle verification practices. |
| ISO 31000:2018 | Risk identification, analysis, evaluation and treatment. |
| NIST SP 800-30 Rev. 1 | Risk assessment, uncertainty and assumptions in security contexts. |

These foundations cover different aspects of the problem. None provides the complete cross-domain assumption lifecycle proposed here.

---

## 6.17. Unresolved research and design questions

| ID | Question | Architectural consequence |
|---|---|---|
| ASM-OPEN-001 | Should assumptions and hypotheses share a common proposition representation with different lifecycle semantics? | Determines object reuse and type boundaries. |
| ASM-OPEN-002 | How should inferred assumptions be ranked without generating misleading confidence? | Affects discovery and review. |
| ASM-OPEN-003 | How should assumption dependencies be represented when they are probabilistic rather than logically necessary? | Affects propagation and invalidation. |
| ASM-OPEN-004 | Should acceptance authority be integrated with the policy engine or maintained by a dedicated governance capability? | Affects authorization architecture. |
| ASM-OPEN-005 | How should criticality be calibrated across different domains? | Affects prioritization. |
| ASM-OPEN-006 | How should competing hypotheses be compared when they explain different portions of the same phenomenon? | Affects causal and explanatory models. |
| ASM-OPEN-007 | How should unknown unknowns be explored without creating unlimited investigation loops? | Affects metareasoning and stopping criteria. |
| ASM-OPEN-008 | How should assumption expiry be determined for conditions without predictable change rates? | Affects lifecycle governance. |
| ASM-OPEN-009 | How should assumption provenance be maintained across long-running agentic workflows? | Affects execution and auditability. |
| ASM-OPEN-010 | How should assumption registries interact with enterprise risk registers and project management systems? | Affects enterprise interoperability. |
| ASM-OPEN-011 | Should assumptions that are accepted for use require explicit expiry or review conditions? | Affects operational safety. |
| ASM-OPEN-012 | How should the system handle assumptions that are intentionally confidential or cannot be disclosed to all participants? | Affects access control and collaborative reasoning. |

These questions should remain open until the relevant execution, governance and interoperability models are developed.

---

## 6.18. Chapter conclusion

The principal architectural decision of this chapter is:

**DPSE MUST treat assumptions, hypotheses and unknowns as explicit, identifiable and lifecycle-managed objects, with traceable relationships to the reasoning and decisions that depend on them.**

This allows DPSE to distinguish:

- What is established from what is provisionally accepted.
- What is proposed for investigation from what is used as a premise.
- What is unknown from what has merely been omitted.
- What is inferred from what was explicitly stated.
- What is supported from what is assumed.
- What is accepted for use from what is verified.
- What can be safely ignored from what could invalidate an entire decision.
- What remains uncertain from what has been resolved.

A system that cannot expose its assumptions cannot reliably explain its conclusions.

A system that cannot track its assumptions cannot reliably maintain those conclusions over time.

And a system that cannot identify what it does not know cannot intelligently decide what to investigate next.

---

## 6.19. Chapter completion record

<badge color="success">Draft 0.1 — Chapter developed</badge>

**Established in this chapter:**

- Assumption, hypothesis and unknown distinctions.
- Assumption lifecycle.
- Explicit and implicit assumption discovery.
- Assumption object structure.
- Assumption dependencies and propagation.
- Hypothesis construction and competing explanations.
- Unknown classification and management.
- Assumption criticality and prioritization.
- Testing, counterfactuals, sensitivity and scenario analysis.
- Ownership, expiry and governance.
- Assumption and Unknowns Registry.
- Failure modes and safeguards.
- Normative requirements and conformance tests.

**Not yet finalized:** The formal AUR data contract, dependency calculus, calibrated criticality model, automated assumption-discovery evaluation and cross-domain governance rules.

---

# Next chapter — Chapter 7: Problem Boundaries, Scope and System Context

The next chapter addresses a foundational problem that connects all the preceding chapters:

**How does DPSE determine what belongs inside the problem, what lies outside it, and what must be considered even though it appears external?**

This is essential because a problem can be represented perfectly, supported by evidence and analyzed rigorously—and still produce a bad solution if its boundary is wrong.

Chapter 7 will develop:

1. Problem boundaries versus system boundaries.
2. Internal, external and environmental factors.
3. Stakeholders and affected parties.
4. Context models and system-of-interest definitions.
5. Boundary assumptions and boundary errors.
6. Scope inclusion, exclusion and justification.
7. Interdependencies and external constraints.
8. Nested problems and problem systems.
9. Boundary discovery and iterative expansion.
10. Context changes and boundary versioning.
11. Normative requirements and conformance tests.

This chapter will connect the problem representation foundations to systems thinking and establish how DPSE avoids solving a narrowly framed problem while ignoring the wider system that determines its outcome.
