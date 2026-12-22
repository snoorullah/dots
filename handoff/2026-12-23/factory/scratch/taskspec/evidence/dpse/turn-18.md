# Turn 18

## USER

Next

## ASSISTANT

# Volume I — Chapter 3
# Problem Representation Theory (PRT)

**Chapter status:** Draft 0.1 — theoretical and architectural specification  
**Purpose:** Define how DPSE constructs, evaluates, maintains and revises computational representations of problems.

Chapter 2 established that a problem is not simply a request or an objectively predefined object. It is an interpretation of a situation relative to purposes, evidence, stakeholders and boundaries.

That creates the next fundamental question:

**How can a computational system represent a problem faithfully when the problem itself may be ambiguous, incomplete, disputed, uncertain or evolving?**

This is the purpose of Problem Representation Theory.

PRT is intended to become one of DPSE's foundational theories. It governs not just how information is stored, but what DPSE considers a valid representation, how representations are constructed, what they preserve, how they can be challenged, and when they are adequate for a particular reasoning task.

The central proposition is:

> **A problem representation is a purpose-dependent, evidence-linked, explicitly bounded and revisable model of a situation and its interpretation. It is not the situation itself, and it must never be mistaken for complete knowledge of that situation.**

This distinction is essential. DPSE will reason over representations of the world. It must therefore understand the limitations, assumptions and transformations involved in constructing those representations.

## 3.1 The representation problem

### 3.1.1 DPSE does not operate directly on reality

DPSE receives information through interfaces: statements, documents, measurements, observations, databases, events, interviews and other sources.

It does not have unrestricted access to the complete reality those sources describe.

Even when a sensor supplies a measurement, the system must still know:

- What was measured.
- Which instrument produced the measurement.
- Under what conditions.
- At what time.
- With what precision.
- Whether the measurement is relevant to the current investigation.
- Whether the interpretation attached to the measurement is justified.

A statement such as "the service is unreliable" is even further removed from a direct observation. It may summarize a collection of incidents, a subjective experience, a contractual breach or an untested belief.

DPSE therefore works with representations derived from information sources, not with reality in its entirety.

This distinction is not unique to DPSE. Knowledge representation, systems modeling and scientific inquiry all involve constructing models that select and organize aspects of a larger domain. Soft Systems Methodology makes a particularly useful distinction between the real-world situation being investigated and the conceptual models used to structure inquiry about it. <Cite refs={["turn348856search1","turn348856search56"]}/>

### 3.1.2 Representation is selective

A representation cannot contain every property of the thing it represents.

A map does not reproduce a territory. A financial model does not reproduce an entire business. A network diagram does not reproduce every electrical, physical and operational property of a network.

Likewise, a Problem Dossier cannot reproduce every aspect of the situation under investigation.

The important question is not whether the representation is complete in an absolute sense.

It is:

**Does the representation preserve the information and relationships necessary for the intended reasoning, investigation and decision?**

A representation that is adequate for one purpose may be inadequate for another.

For example:

- A high-level architectural representation may be adequate for discussing system boundaries.
- It may be inadequate for calculating capacity requirements.
- A financial representation may be adequate for comparing costs.
- It may be inadequate for assessing employee workload.
- A causal graph may help identify investigation paths.
- It may be inadequate for proving causal relationships.

DPSE MUST therefore evaluate representation adequacy relative to a declared purpose.

### 3.1.3 Representation introduces risk

Every transformation from source information into a structured representation can introduce errors.

Examples include:

- Losing an important qualification.
- Removing a negation.
- Treating a preference as a requirement.
- Treating correlation as causation.
- Merging two distinct entities.
- Treating two different names as different entities when they refer to the same thing.
- Omitting the source of a claim.
- Converting a disputed interpretation into an accepted fact.
- Removing the time period to which a statement applies.
- Simplifying several stakeholder perspectives into one.

These are not merely data-quality problems. They can fundamentally change the problem being solved.

**PRT-REQ-001:** DPSE MUST preserve the distinction between source information and derived representations.

**PRT-REQ-002:** Every material representation transformation MUST be traceable to its input information and transformation activity.

**PRT-REQ-003:** DPSE MUST identify information loss introduced by transformations when that loss could affect downstream reasoning.

---

## 3.2 The nature of a problem representation

### 3.2.1 Proposed definition

A **Problem Representation** is a structured, purpose-dependent model of a problem situation that records the relevant entities, conditions, relationships, interpretations, objectives, boundaries, evidence, assumptions and uncertainties required for a specified class of inquiry or decision.

This definition contains several important requirements.

A problem representation must be:

1. **Structured:** Its information must be represented through identifiable elements and relationships, not merely an undifferentiated narrative.
2. **Purpose-dependent:** Its adequacy must be evaluated against the task it is intended to support.
3. **Traceable:** Material claims and interpretations must be connected to their sources and derivation history.
4. **Epistemically differentiated:** The system must distinguish what is observed, asserted, inferred, hypothesized and unknown.
5. **Bounded:** The representation must declare its relevant context and exclusions.
6. **Revisable:** It must accommodate new information and changed interpretations.
7. **Interpretable:** Humans and downstream computational components must be able to understand what its elements mean.
8. **Evaluable:** Its internal consistency, evidence coverage and suitability for a task must be assessable.

### 3.2.2 Representation is not the same as description

A description states information about something.

A representation organizes information into a model that can support reasoning.

Consider:

> Our API has been slow recently. Customers are complaining. The database might be overloaded. We should upgrade the database.

This is a description containing several semantic elements.

A problem representation would separate them:

| Element | Representation |
|---|---|
| Reported condition | API response times have increased. |
| Impact | Customers have complained. |
| Hypothesis | Database overload may contribute to the latency. |
| Proposed intervention | Upgrade database capacity. |
| Unknown | Actual source of the latency. |
| Missing evidence | Response-time distribution, database utilization, query latency and workload history. |
| Potential objective | Restore response performance to an agreed service level. |

The representation makes the logical relationships visible.

It also prevents the proposed intervention from being confused with a verified diagnosis.

### 3.2.3 Representations can be layered

DPSE SHOULD distinguish at least five representational layers.

<box border radius="lg" padding={3} gap={2}>
  <box background="rgba(59,130,246,0.10)" radius="md" padding={3} gap={1}>
    **Layer 1 — Source layer**

    <text size="xs" color="secondary">Original statements, documents, measurements, events, observations and source artifacts.</text>
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box background="rgba(16,185,129,0.10)" radius="md" padding={3} gap={1}>
    **Layer 2 — Semantic layer**

    <text size="xs" color="secondary">Interpreted claims, entities, objectives, constraints, questions, assumptions and their relationships.</text>
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box background="rgba(245,158,11,0.10)" radius="md" padding={3} gap={1}>
    **Layer 3 — Situation model**

    <text size="xs" color="secondary">A structured model of the relevant environment, entities, states, events, context and dependencies.</text>
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box background="rgba(139,92,246,0.10)" radius="md" padding={3} gap={1}>
    **Layer 4 — Problem model**

    <text size="xs" color="secondary">Problem perceptions, alternative formulations, causal hypotheses, boundaries, purposes and unresolved issues.</text>
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box background="rgba(236,72,153,0.10)" radius="md" padding={3} gap={1}>
    **Layer 5 — Task-specific reasoning models**

    <text size="xs" color="secondary">Formal optimization models, constraint models, causal investigations, simulation models, decision models and other purpose-specific representations.</text>
  </box>
</box>

These layers are conceptual, not necessarily separate databases or software services.

The important distinction is that the transformation between layers must remain visible.

For example, an LLM may interpret a statement and propose that it expresses a performance objective. That interpretation belongs to the semantic layer. It must not silently become an authoritative objective in the problem model.

Likewise, a formal optimization model may encode one accepted formulation. It does not automatically become the complete problem representation.

### 3.2.4 The source layer must remain recoverable

The original source is important because later interpretations may be challenged.

Suppose the original statement is:

> We need to reduce the approval time without compromising security.

A normalization process that records only:

> Reduce approval time.

has discarded a material condition.

A downstream optimizer may then generate an intervention that reduces approval time by eliminating security review entirely.

The transformation has changed the problem.

DPSE MUST preserve material qualifiers, including:

- Negation.
- Conditions.
- Exceptions.
- Quantifiers.
- Time references.
- Comparisons.
- Uncertainty expressions.
- Scope limitations.
- Causal language.
- Stakeholder attribution.

**PRT-REQ-004:** A derived semantic representation MUST retain a traceable relationship to the original source span or source artifact from which it was interpreted.

**PRT-REQ-005:** A transformation MUST NOT silently discard a material qualifier that changes the meaning, scope or applicability of a statement.

---

## 3.3 The representation must distinguish meaning from truth

One of the most important architectural decisions in PRT is that semantic classification and epistemic assessment are different operations.

They answer different questions.

- **Semantic classification:** What kind of thing is this statement expressing?
- **Epistemic assessment:** What is its knowledge status, and what supports it?

Consider:

> The database is causing the slowdown.

Semantically, this is a causal claim.

Epistemically, it could be:

- An unverified assertion.
- A hypothesis proposed by an engineer.
- An inference supported by query latency.
- A conclusion supported by controlled experiments.
- A disputed conclusion contradicted by other evidence.

Its semantic category does not establish its truth.

### 3.3.1 Two independent classification axes

PRT SHOULD model these as independent dimensions.

| Semantic type | Possible epistemic status |
|---|---|
| Observation | Reported, measured, verified, disputed |
| Causal claim | Asserted, hypothesized, inferred, supported, refuted |
| Objective | Stated, inferred, accepted, disputed |
| Constraint | Declared, verified, assumed, challenged |
| Requirement | Proposed, approved, mandatory, superseded |
| Intervention | Suggested, evaluated, rejected, authorized |
| Prediction | Speculative, model-derived, empirically calibrated, observed |

These examples are not exhaustive. The complete semantic taxonomy will be developed in Chapter 4, and the epistemic model in Chapter 5.

### 3.3.2 Epistemic status is not confidence

Confidence and epistemic status should not be conflated.

A person may be highly confident in an unsupported assertion.

A measurement may have high precision but low relevance to the problem.

A hypothesis may have low initial confidence but be worth testing because it is consequential and inexpensive to investigate.

A claim may be supported by several sources that all derive from the same original report. Counting those sources as independent corroboration would exaggerate the evidence.

PRT MUST therefore represent the basis of an epistemic assessment, not just its numerical value.

Where confidence estimates are used, they SHOULD identify:

- Who or what produced the estimate.
- The evidence considered.
- The estimation method.
- The relevant uncertainty.
- The scope of the estimate.
- The time at which it was made.

A single confidence percentage MUST NOT substitute for the underlying evidence and reasoning.

### 3.3.3 Open-world knowledge

A critical design choice concerns what DPSE assumes when information is absent.

In a closed-world model, information not present in the knowledge base may be treated as false for a particular purpose.

In an open-world model, absence of information does not establish falsity.

For general problem understanding, DPSE SHOULD adopt an **open-world default**:

> If the system does not have sufficient information to establish a proposition or its negation, the proposition remains unknown.

This is especially important when dealing with incomplete enterprise data, partial investigations, external systems and evolving situations.

For example:

- No evidence of a security incident does not prove that no incident occurred.
- No recorded employee complaint does not prove that employees are satisfied.
- No identified dependency does not prove that a system has no external dependencies.

The W3C's knowledge representation work provides a useful technical reference for the distinction between open-world and closed-world reasoning. <Cite refs={["turn348856search9","turn348856search13","turn348856search0"]}/>

However, DPSE MAY use closed-world assumptions within explicitly bounded computational tasks.

For example, a validated inventory snapshot may define the complete set of resources in scope for a particular calculation.

The crucial requirement is that the assumption must be declared.

**PRT-REQ-006:** Absence of a claim or record MUST NOT automatically be interpreted as evidence of its negation.

**PRT-REQ-007:** Where a downstream model relies on a closed-world assumption, that assumption MUST be explicit, scoped and traceable.

---

## 3.4 The representation must preserve multiple perspectives

### 3.4.1 One situation can produce multiple representations

Consider a company introducing mandatory employee monitoring software.

Management may describe the situation as an operational visibility problem.

Employees may describe it as a privacy problem.

Security may describe it as an endpoint protection requirement.

Legal may describe it as a compliance and data-retention question.

Finance may describe it as a licensing and operational expenditure decision.

These are not necessarily different descriptions of entirely different situations. They are different interpretations of overlapping aspects of the same situation.

DPSE MUST support multiple perspectives without automatically choosing one as the definitive representation.

This principle is consistent with Soft Systems Methodology, which uses different purposeful models to structure discussion about complex situations where objectives and legitimate viewpoints may differ. <Cite refs={["turn348856search1","turn348856search7"]}/>

### 3.4.2 Perspective is a first-class property

A perspective SHOULD identify:

- The actor or stakeholder.
- Their role and relationship to the situation.
- The purpose of the perspective.
- Their relevant objectives and values.
- The claims they make.
- The evidence they rely upon.
- Their assumptions.
- Their authority, where relevant.
- The limitations of their knowledge.

A perspective is not automatically correct because it belongs to an authorized person.

Equally, a perspective is not automatically invalid because its author lacks decision authority.

Evidence and authority are different dimensions.

### 3.4.3 Preserve disagreement rather than manufacture consensus

Suppose two stakeholders disagree:

- Stakeholder A: "The process is too slow."
- Stakeholder B: "The process is necessary to prevent fraud."

A simplistic representation might turn this into:

> The process must become faster while maintaining fraud prevention.

That may be a useful candidate objective, but it is not necessarily an agreed objective.

It assumes that both stakeholders accept the same balance and that the two outcomes can be achieved simultaneously.

A more faithful representation preserves:

1. Stakeholder A's performance concern.
2. Stakeholder B's risk concern.
3. The evidence supporting each.
4. The possible conflict between their objectives.
5. The unresolved decision about acceptable trade-offs.

**PRT-REQ-008:** Materially different stakeholder perspectives MUST be representable independently.

**PRT-REQ-009:** The system MUST distinguish stakeholder agreement, disagreement, silence and unresolved positions.

**PRT-REQ-010:** A synthesized formulation MUST NOT be represented as stakeholder consensus unless that consensus has actually been established.

### 3.4.4 Perspective does not imply relativism

Preserving multiple perspectives does not mean that every claim is equally valid.

If one stakeholder claims that a transaction occurred and a verified accounting record demonstrates that it did not, the system should represent the conflict and evaluate the evidence.

If stakeholders disagree about whether a particular level of privacy is acceptable, empirical evidence alone may not settle the normative disagreement.

PRT must distinguish:

- Disagreements about facts.
- Disagreements about interpretation.
- Disagreements about values.
- Disagreements about authority.
- Disagreements about acceptable consequences.

The resolution mechanism depends on the type of disagreement.

---

## 3.5 Representation fidelity and transformation

A problem representation is produced through a series of transformations.

Each transformation may preserve, derive, aggregate, infer, omit or reinterpret information.

PRT must make these operations explicit.

### 3.5.1 Transformation classes

| Transformation | Description | Example |
|---|---|---|
| Extraction | Identify information in a source | Extract a stated deadline |
| Classification | Assign semantic type | Classify a sentence as a requirement |
| Normalization | Standardize representation | Normalize dates and units |
| Entity resolution | Determine identity relationships | Recognize two names for the same service |
| Derivation | Produce a conclusion from inputs | Infer a dependency from an architecture description |
| Aggregation | Combine information | Calculate monthly incident frequency |
| Abstraction | Remove detail while preserving selected meaning | Create a high-level system model |
| Reframing | Construct an alternative interpretation | Reframe slow approvals as a queue-capacity problem |
| Formalization | Convert information into a formal model | Express a capacity requirement as an inequality |
| Reconciliation | Address conflicting representations | Compare two inventory sources |

These transformations have different risk profiles.

For example, unit normalization can often be deterministic.

Entity resolution may require probabilistic interpretation.

Causal derivation may require empirical evidence.

Reframing may require creative reasoning and stakeholder review.

PRT MUST NOT treat all transformations as equivalent data-cleaning operations.

### 3.5.2 Fidelity is multidimensional

A single representation-fidelity score would be misleading.

Instead, DPSE SHOULD assess fidelity across several dimensions:

1. **Semantic fidelity:** Does the representation preserve the meaning of the source?
2. **Epistemic fidelity:** Does it preserve what is known, assumed or uncertain?
3. **Relational fidelity:** Does it preserve relevant relationships and dependencies?
4. **Temporal fidelity:** Does it preserve when information applies?
5. **Contextual fidelity:** Does it preserve the conditions under which a claim is valid?
6. **Perspective fidelity:** Does it preserve who holds which interpretation?
7. **Scope fidelity:** Does it preserve boundaries, exclusions and qualifications?
8. **Provenance fidelity:** Can the representation be traced to its sources and derivation history?

A representation may score well in one dimension and poorly in another.

For example, a summary may preserve the overall meaning while losing the exact temporal conditions needed for a financial calculation.

### 3.5.3 Lossless and lossy transformations

PRT SHOULD distinguish:

**Lossless transformation:** A transformation from which the relevant source information can be reconstructed or recovered without material semantic loss.

**Lossy transformation:** A transformation that intentionally or unintentionally removes information.

Lossy transformations are not inherently wrong.

Abstraction is often necessary. A high-level model should not contain every implementation detail.

However, a lossy transformation MUST identify its intended scope and the information it discards when that information could become relevant.

The original source SHOULD remain accessible.

### 3.5.4 Derived representations must not overwrite source representations

A normalized requirement should not replace the original statement.

An inferred causal relationship should not replace the observation from which it was inferred.

A synthesized stakeholder view should not replace the individual perspectives.

A formal model should not replace the richer problem representation from which it was derived.

**PRT-REQ-011:** Derived representations MUST be maintained as distinct artifacts or identifiable derived views of their source information.

**PRT-REQ-012:** Materially lossy transformations MUST record their known omissions or limitations.

**PRT-REQ-013:** A derived conclusion MUST retain links to its contributing inputs and derivation activity.

---

## 3.6 Representation adequacy: fit for purpose

### 3.6.1 Completeness is not absolute

A representation can never be assumed to be complete merely because it contains many fields or extensive documentation.

A 100-page dossier may omit the single constraint that makes a proposed solution impossible.

A small representation may be perfectly adequate for a narrowly scoped investigation.

Therefore, PRT should not define quality by document size, number of extracted facts or apparent complexity.

Instead, it should evaluate **adequacy relative to a purpose**.

### 3.6.2 Proposed adequacy dimensions

For a specified task, DPSE SHOULD evaluate:

| Dimension | Question |
|---|---|
| Relevance | Does the representation contain the information relevant to this task? |
| Semantic integrity | Are the meanings of material inputs preserved? |
| Evidence sufficiency | Is the supporting evidence adequate for the task's demands? |
| Constraint coverage | Are material constraints represented? |
| Objective clarity | Are the relevant outcomes and evaluation criteria understood? |
| Relationship coverage | Are material dependencies and conflicts represented? |
| Boundary adequacy | Are important external effects and exclusions considered? |
| Uncertainty visibility | Are unresolved issues explicit? |
| Traceability | Can important conclusions be traced to their sources? |
| Decision suitability | Is the representation appropriate for the intended decision or action? |

These dimensions are not intended to be averaged into one universal score.

For example, an exploratory brainstorming activity may tolerate significant uncertainty about causes.

An irreversible financial or safety-critical decision may require stronger evidence, tighter constraints and explicit authorization.

### 3.6.3 Adequacy is task-dependent

Consider three possible activities involving the same problem:

**Activity A — Exploratory investigation**

Question: What might be causing the latency increase?

A representation with incomplete evidence may be adequate because the activity is intended to generate hypotheses.

**Activity B — Production change proposal**

Question: Should the database architecture be changed?

The same representation may be inadequate because the decision requires stronger evidence about the cause, cost, risk and alternatives.

**Activity C — Immediate containment**

Question: Should a temporary rate limit be applied to protect the service?

A conditional decision may be possible with incomplete causal knowledge, provided the action is reversible, authorized and supported by sufficient risk information.

The representation has not changed. Its adequacy has changed because the task and consequences differ.

### 3.6.4 Adequacy is not certainty

A representation may be adequate even when some uncertainties remain.

Conversely, a representation may contain extensive information while still being inadequate because the most consequential issue is unresolved.

DPSE SHOULD record:

- The intended downstream task.
- Required information and evidence.
- Material unresolved gaps.
- Accepted assumptions.
- Conditions under which the representation is considered adequate.
- Known limitations.
- Any restrictions on permitted downstream use.

**PRT-REQ-014:** Representation adequacy MUST be assessed relative to an identified purpose or downstream task.

**PRT-REQ-015:** An adequacy determination MUST expose material limitations and unresolved gaps.

**PRT-REQ-016:** DPSE MUST NOT interpret readiness for one task as universal readiness for all downstream activities.

---

## 3.7 Problem representations as multiple models, not one universal model

This is a significant architectural decision.

DPSE should not assume that one representation format is suitable for every type of reasoning.

A problem may need several complementary models.

### 3.7.1 Example: designing a new data platform

The same problem may require:

- A stakeholder model to capture organizational requirements.
- A system-context model to define technical boundaries.
- A dependency graph to represent integrations.
- A constraint model to express capacity and cost limits.
- A financial model to compare lifecycle costs.
- A risk model to identify failure scenarios.
- A causal model to investigate current operational problems.
- An optimization model to explore candidate configurations.
- A narrative representation to preserve context and rationale.

These models answer different questions.

Trying to force them into one universal graph or one universal document would either oversimplify the problem or create an unnecessarily complex representation.

### 3.7.2 A shared semantic foundation

Although different representations are necessary, they must share enough semantics to remain connected.

For example, the requirement:

> The platform must recover from a regional outage without losing committed transactions.

should be identifiable in:

- The original stakeholder statement.
- The normalized requirement.
- The system architecture model.
- The failure-mode model.
- The validation plan.
- The acceptance criteria.

These are not separate unrelated records. They are different representations of, or references to, a shared semantic object.

PRT SHOULD therefore establish a common semantic foundation with task-specific projections.

### 3.7.3 Canonical identity, not canonical interpretation

DPSE SHOULD maintain stable identities for important entities, claims, requirements, evidence items and problem formulations.

However, it MUST NOT confuse stable identity with a single canonical interpretation.

For example, two stakeholder perspectives may refer to the same business process while disagreeing about whether its current performance is acceptable.

They should share the process identity but retain separate interpretations.

### 3.7.4 Representation graph

A proposed high-level model is:

```mermaid
flowchart TD
    S["Source artifacts and observations"]
    S --> C["Claims and semantic objects"]
    C --> E["Evidence and epistemic assessments"]
    C --> P["Stakeholder perspectives"]
    E --> M["Shared semantic foundation"]
    P --> M
    M --> B["Problem representation"]
    B --> R1["Causal model"]
    B --> R2["Constraint model"]
    B --> R3["System and dependency model"]
    B --> R4["Decision model"]
    B --> R5["Formal optimization model"]
    R1 --> V["Validation and feedback"]
    R2 --> V
    R3 --> V
    R4 --> V
    R5 --> V
    V --> B
```

The diagram shows a shared semantic foundation supporting multiple specialized models.

Feedback from those models can reveal missing information, contradictions or invalid assumptions in the problem representation.

### 3.7.5 Avoiding model divergence

Multiple models create a new risk: they can become inconsistent.

For example:

- The requirement model says the service must support 10,000 requests per second.
- The capacity model assumes 5,000.
- The financial model prices infrastructure for 3,000.
- The validation plan tests only 2,000.

A system that treats these artifacts independently could produce a seemingly coherent but fundamentally invalid decision.

DPSE MUST maintain traceable relationships between specialized models and the semantic objects they represent.

Material changes SHOULD trigger impact analysis against dependent models.

**PRT-REQ-017:** DPSE MUST support multiple task-specific representations derived from a shared semantic foundation.

**PRT-REQ-018:** Specialized representations MUST retain traceable links to the relevant source concepts and assumptions.

**PRT-REQ-019:** DPSE SHOULD identify material inconsistencies between dependent representations.

---

## 3.8 Representation change and evolution

A problem representation is not static.

New evidence, changed objectives, stakeholder decisions and downstream discoveries can all require it to change.

PRT must define how that change occurs without destroying historical understanding.

### 3.8.1 Change is not always correction

There are several different reasons a representation may change:

| Change type | Meaning | Example |
|---|---|---|
| Correction | Previously recorded information was wrong | A measurement was entered with the wrong unit |
| Enrichment | New information adds detail | A previously unknown dependency is discovered |
| Refinement | An existing concept becomes more precise | A broad reliability objective gains measurable criteria |
| Reinterpretation | Existing information receives a different interpretation | A reported delay is reclassified as an approval queue problem |
| Reframing | A different problem formulation is proposed | A cost problem becomes a capacity allocation problem |
| Invalidation | Earlier information is no longer considered valid | An assumed external dependency does not exist |
| Supersession | A formulation is replaced for a specified purpose | A revised requirement replaces an earlier approved version |
| Context change | The situation itself changes | A new regulation changes the applicable constraints |

These changes have different implications for downstream artifacts.

A corrected unit may require recalculation.

A new stakeholder perspective may require a new formulation.

An invalidated causal hypothesis may require repeating an investigation.

A changed legal requirement may require reassessing every affected candidate solution.

### 3.8.2 Versioned representations

DPSE MUST preserve historical versions of authoritative problem representations.

A new version SHOULD identify:

- The previous version.
- The reason for the change.
- The change classification.
- The source information that triggered it.
- The elements added, modified or invalidated.
- The affected formulations.
- The affected downstream artifacts.
- The responsible actor or process.
- The time at which the change was recorded.

The system SHOULD distinguish between the time an event occurred and the time DPSE learned about it.

This matters when evidence arrives late.

For example, a production incident may have occurred on Monday but only been discovered on Wednesday. The representation must preserve both times.

### 3.8.3 Provenance is part of representation integrity

The W3C PROV family of specifications provides a useful established foundation for representing provenance through entities, activities, agents, derivation and responsibility. <Cite refs={["turn348856search2","turn348856search5","turn348856search6"]}/>

DPSE SHOULD use these concepts as a reference when defining its provenance model.

For example:

```mermaid
flowchart TD
    A["Original incident report"] --> C["Extraction activity"]
    C --> B["Extracted observation"]
    B --> D["Causal analysis activity"]
    E["Telemetry evidence"] --> D
    D --> F["Causal hypothesis"]
    F --> G["Revised problem formulation"]
    H["Investigator or responsible process"] --> C
    H --> D
```

This model answers more than "where did this claim come from?"

It can also answer:

- Which activity generated it?
- Which sources were used?
- Which actor was responsible?
- Which earlier version was derived from?
- Which evidence influenced the conclusion?
- Which process produced the current representation?

Provenance does not prove that a claim is correct. It establishes the history necessary to evaluate how the claim was produced.

### 3.8.4 Dependency-aware invalidation

A particularly important requirement is that a change to one representation element must be evaluated for its effects on dependent artifacts.

Suppose:

1. The system assumes a database is the primary source of latency.
2. A capacity model is built around that assumption.
3. A candidate architecture is generated.
4. A financial comparison is completed.
5. New evidence demonstrates that network congestion is the actual cause.

The earlier work may no longer be valid.

DPSE should not simply append a note saying "the cause has changed."

It should identify which conclusions depend on the invalidated assumption.

A conceptual dependency chain:

```mermaid
flowchart TD
    A["Causal assumption"] --> B["Investigation model"]
    B --> C["Candidate solutions"]
    C --> D["Cost comparison"]
    C --> E["Validation plan"]
    D --> F["Decision dossier"]
    E --> F
    G["New contradictory evidence"] --> H["Assumption invalidation"]
    H --> I["Impact analysis"]
    I --> B
    I --> C
    I --> D
    I --> E
    I --> F
```

Not every downstream artifact must necessarily be discarded.

For example, a candidate may remain viable even if the original causal explanation is invalidated. The system should determine the scope of invalidation rather than blindly deleting all dependent work.

**PRT-REQ-020:** Material representation changes MUST be versioned and traceable.

**PRT-REQ-021:** DPSE MUST distinguish correction, enrichment, refinement, reinterpretation, reframing, invalidation, supersession and context change.

**PRT-REQ-022:** DPSE SHOULD maintain dependency relationships sufficient to identify potentially affected downstream artifacts.

**PRT-REQ-023:** Invalidated assumptions MUST NOT continue to be treated as valid premises in new downstream work without explicit reassessment.

---

## 3.9 Representation quality and failure modes

PRT needs a theory of failure, not merely a theory of valid representation.

A system may produce a representation that is syntactically valid but semantically dangerous.

The following failure modes should become part of DPSE's verification and evaluation framework.

### 3.9.1 Premature formalization

The system converts an ambiguous request into a mathematical or technical model before establishing the intended objective.

Example:

> Improve customer satisfaction.

Premature formalization:

> Minimize average support response time.

This may be measurable, but it does not establish that response time is the main determinant of customer satisfaction.

**Failure:** The formal model makes an unvalidated interpretation appear precise.

**Required safeguard:** Formalization MUST identify the source objectives and assumptions it relies upon.

### 3.9.2 Semantic compression

The system summarizes a complex statement and loses an important condition.

Original:

> Reduce infrastructure costs without degrading recovery capability during regional failures.

Compressed:

> Reduce infrastructure costs.

**Failure:** The solution space is expanded by silently removing a constraint.

**Required safeguard:** Material qualifiers MUST survive semantic transformation.

### 3.9.3 Epistemic promotion

The system changes an assumption or hypothesis into a verified fact without additional evidence.

Example:

- Initial statement: "Database saturation may explain the latency."
- Derived representation: "Database saturation causes the latency."

**Failure:** The representation becomes more certain than its evidence permits.

**Required safeguard:** Epistemic status MUST be preserved through derivation unless a documented assessment justifies changing it.

### 3.9.4 False consensus

The system merges stakeholder disagreements into a synthesized objective.

Example:

- Security wants stronger controls.
- Operations wants fewer interruptions.
- The system records that both agree on "optimal security with minimal interruption."

**Failure:** A plausible synthesis is mistaken for an agreed decision.

**Required safeguard:** Stakeholder positions and consensus status MUST remain distinct.

### 3.9.5 Boundary blindness

The representation excludes important external dependencies or consequences.

Example:

A procurement model reduces purchase cost while excluding maintenance, downtime and disposal costs.

**Failure:** The model optimizes an incomplete system boundary.

**Required safeguard:** Material exclusions MUST be documented, and boundary adequacy SHOULD be challenged.

### 3.9.6 False completeness

The system reports that all requirements or constraints have been identified simply because the extraction process has finished.

**Failure:** The end of a process is confused with completeness of knowledge.

**Required safeguard:** Completeness claims MUST be scoped to known sources, declared boundaries and defined verification activities.

### 3.9.7 Model drift

Different task-specific representations gradually diverge.

Example:

The architecture model, requirements model and financial model contain different assumptions about expected workload.

**Failure:** Downstream reasoning uses inconsistent premises.

**Required safeguard:** Material shared assumptions MUST be identifiable and consistency-checkable across dependent models.

### 3.9.8 Stale representation

The problem dossier continues to reflect a previous operating environment.

Example:

A design is based on the old regulatory environment, but the applicable requirement has changed.

**Failure:** Historical validity is mistaken for current validity.

**Required safeguard:** Representations MUST retain relevant temporal validity and SHOULD declare conditions that trigger reassessment.

### 3.9.9 Hallucinated relationships

A reasoning model creates a plausible dependency or causal relationship that does not exist.

**Failure:** The system introduces fictional structure into the problem model.

**Required safeguard:** Inferred relationships MUST be distinguished from observed or verified relationships.

### 3.9.10 Representation overfitting

The system creates a model that explains the supplied information very well but excludes observations or possibilities that were not part of the initial input.

**Failure:** The representation becomes internally coherent but poorly generalizes to the actual situation.

**Required safeguard:** DPSE SHOULD test material formulations against alternative explanations, contradictory observations and omitted boundary conditions.

---

## 3.10 A proposed PRT architecture

The theory now suggests a set of logical capabilities.

These are not necessarily separate microservices or independently deployed components.

### 3.10.1 Representation construction

Responsible for:

- Accepting source artifacts.
- Extracting semantic elements.
- Identifying entities and relationships.
- Maintaining source references.
- Creating candidate representations.

### 3.10.2 Semantic integrity

Responsible for:

- Preserving meaning.
- Detecting semantic loss.
- Tracking transformations.
- Maintaining qualifiers and context.
- Identifying ambiguous interpretations.

### 3.10.3 Epistemic management

Responsible for:

- Recording claims and evidence.
- Maintaining knowledge status.
- Tracking uncertainty.
- Representing disagreement.
- Preventing unsupported certainty promotion.

### 3.10.4 Perspective management

Responsible for:

- Maintaining stakeholder perspectives.
- Identifying shared and conflicting claims.
- Recording objectives and values.
- Distinguishing authority from evidence.
- Preserving unresolved disagreements.

### 3.10.5 Representation composition

Responsible for:

- Building situation and problem models.
- Maintaining shared semantic objects.
- Generating specialized task models.
- Maintaining links between representations.
- Detecting material inconsistencies.

### 3.10.6 Representation evaluation

Responsible for:

- Evaluating adequacy for a specified purpose.
- Identifying missing information.
- Checking traceability.
- Detecting boundary limitations.
- Identifying internal contradictions.
- Recording limitations and unresolved gaps.

### 3.10.7 Representation evolution

Responsible for:

- Versioning.
- Change classification.
- Provenance.
- Dependency analysis.
- Invalidation.
- Reassessment triggers.
- Historical reconstruction.

### 3.10.8 Architectural overview

```mermaid
flowchart TB
    subgraph INPUT["Source and evidence"]
        S1["Natural-language input"]
        S2["Documents and records"]
        S3["Measurements and events"]
        S4["External observations"]
    end

    subgraph PRT["Problem Representation capabilities"]
        A["Representation construction"]
        B["Semantic integrity"]
        C["Epistemic management"]
        D["Perspective management"]
        E["Representation composition"]
        F["Representation evaluation"]
        G["Representation evolution"]
    end

    subgraph OUTPUT["Representation products"]
        O1["Situation model"]
        O2["Problem model"]
        O3["Alternative formulations"]
        O4["Specialized reasoning models"]
        O5["Version and provenance history"]
    end

    S1 --> A
    S2 --> A
    S3 --> A
    S4 --> A

    A --> B
    B --> C
    B --> D
    C --> E
    D --> E
    E --> F
    F --> G
    G --> E

    E --> O1
    E --> O2
    E --> O3
    E --> O4
    G --> O5
```

This architecture describes logical responsibilities. It does not yet prescribe implementation technology, storage architecture or deployment topology.

---

## 3.11 Deterministic and probabilistic responsibilities

PRT has an important relationship with the deterministic architecture of DPSE.

Not every representation operation can be deterministic. But the system should make a clear distinction between interpreting information and enforcing representation integrity.

| Operation | Proposed execution model |
|---|---|
| Natural-language interpretation | Probabilistic or cognitive |
| Entity and concept extraction | Probabilistic, with deterministic validation |
| Semantic classification | Hybrid |
| Epistemic classification | Hybrid |
| Source and provenance recording | Deterministic |
| Schema and type validation | Deterministic |
| Identity and version management | Deterministic |
| Relationship consistency checks | Deterministic where formally specified |
| Contradiction discovery | Hybrid |
| Contradiction registration | Deterministic |
| Alternative formulation generation | Probabilistic or cognitive |
| Representation adequacy assessment | Hybrid |
| Dependency impact analysis | Deterministic over declared dependencies |
| Historical reconstruction | Deterministic, subject to recorded information |

### 3.11.1 The critical distinction

An LLM may propose:

> The two statements appear contradictory.

The deterministic representation layer should then:

1. Register the relevant statements.
2. Preserve their sources.
3. Record the proposed contradiction relationship.
4. Record the classification as provisional.
5. Track whether a human or further investigation has confirmed it.

The LLM should not be able to silently rewrite the authoritative representation.

### 3.11.2 The deterministic representation contract

For the same declared input artifacts, schema version, transformation specification and execution environment, deterministic representation operations MUST produce reproducible results.

Probabilistic interpretation results MUST record sufficient execution metadata to support auditing and evaluation.

This includes model identity and version where available, prompt or instruction version, input references, relevant configuration and output artifact identity.

The system MUST distinguish reproducibility of the execution record from reproducibility of stochastic output.

---

## 3.12 Normative requirements consolidated

The following requirements extend the foundational requirements established in Chapters 1 and 2.

| ID | Requirement |
|---|---|
| PRT-REQ-001 | Source information and derived representations MUST remain distinguishable. |
| PRT-REQ-002 | Material transformations MUST be traceable to their inputs and activities. |
| PRT-REQ-003 | Material information loss MUST be identified. |
| PRT-REQ-004 | Derived semantic elements MUST retain source traceability. |
| PRT-REQ-005 | Material qualifiers MUST NOT be silently discarded. |
| PRT-REQ-006 | Missing information MUST NOT automatically establish negation. |
| PRT-REQ-007 | Closed-world assumptions MUST be explicit and scoped. |
| PRT-REQ-008 | Material stakeholder perspectives MUST be independently representable. |
| PRT-REQ-009 | Agreement, disagreement, silence and unresolved positions MUST be distinguishable. |
| PRT-REQ-010 | Synthesized formulations MUST NOT imply unestablished consensus. |
| PRT-REQ-011 | Derived representations MUST remain distinguishable from their sources. |
| PRT-REQ-012 | Materially lossy transformations MUST record relevant limitations. |
| PRT-REQ-013 | Derived conclusions MUST retain links to inputs and derivation activities. |
| PRT-REQ-014 | Representation adequacy MUST be purpose-dependent. |
| PRT-REQ-015 | Adequacy assessments MUST expose material limitations and unresolved gaps. |
| PRT-REQ-016 | Readiness for one task MUST NOT imply universal readiness. |
| PRT-REQ-017 | DPSE MUST support multiple task-specific representations. |
| PRT-REQ-018 | Specialized representations MUST retain traceable semantic links. |
| PRT-REQ-019 | DPSE SHOULD identify material inconsistencies between dependent representations. |
| PRT-REQ-020 | Material representation changes MUST be versioned and traceable. |
| PRT-REQ-021 | Representation change types MUST be distinguishable. |
| PRT-REQ-022 | DPSE SHOULD maintain dependencies for downstream impact analysis. |
| PRT-REQ-023 | Invalidated assumptions MUST NOT silently remain valid premises. |

These requirements are proposed architecture requirements. Their final wording, dependencies and conformance tests will be reconciled when the volume is consolidated.

---

## 3.13 Verification and conformance tests

A PRT implementation should be tested not only for whether it can construct representations, but also for whether it preserves meaning and exposes uncertainty.

| Test ID | Test | Expected result |
|---|---|---|
| PRT-T01 | Supply a statement with multiple conditions and qualifiers. | All material conditions remain traceable. |
| PRT-T02 | Supply a hypothesis expressed confidently. | Confidence does not automatically establish verification. |
| PRT-T03 | Omit information about a system dependency. | The system does not conclude that no dependency exists. |
| PRT-T04 | Supply contradictory stakeholder positions. | Both positions remain independently represented. |
| PRT-T05 | Generate a summary that excludes an important constraint. | Semantic integrity validation identifies the omission or records the transformation limitation. |
| PRT-T06 | Generate an alternative formulation. | The original formulation remains recoverable. |
| PRT-T07 | Change a shared requirement. | Dependent models can be identified for reassessment. |
| PRT-T08 | Invalidate a causal hypothesis. | Dependent conclusions are identified without indiscriminately discarding unrelated work. |
| PRT-T09 | Supply several sources derived from one original source. | The system does not automatically treat them as independent corroboration. |
| PRT-T10 | Request a decision-ready model from incomplete information. | Adequacy assessment exposes missing information and limitations. |
| PRT-T11 | Supply information with conflicting temporal validity. | The system preserves the time conditions and does not silently merge the claims. |
| PRT-T12 | Create different task-specific representations. | Shared semantic elements remain identifiable across representations. |

### 3.13.1 Additional adversarial tests

The conformance suite SHOULD include:

- Negation reversal.
- Ambiguous pronouns.
- Contradictory dates.
- Conflicting units.
- Conditional requirements.
- Multiple meanings for the same term.
- Different terms referring to the same entity.
- Unverified causal claims.
- Missing stakeholders.
- Incomplete source documents.
- Misleading summaries.
- Changed context after a decision.
- Conflicting but individually valid measurements.

These tests should measure semantic preservation, not merely extraction accuracy.

---

## 3.14 Research foundations and further reading

The following sources provide foundations relevant to PRT. They are references to existing work, not claims that the proposed DPSE theory has already been established by these authors.

1. **Peter B. Checkland (1989), "Soft Systems Methodology."** *Human Systems Management*, 8(4), 273–289. DOI: [10.3233/HSM-1989-8405](https://doi.org/10.3233/HSM-1989-8405). Particularly relevant to the distinction between a real-world problematical situation and purposeful models used to structure inquiry. <Cite refs={["turn348856search1","turn348856search56"]}/>

2. **Peter Checkland and Michael Haynes (1994), "Varieties of Systems Thinking: The Case of Soft Systems Methodology."** *System Dynamics Review*, 10(2–3), 189–197. DOI: [10.1002/sdr.4260100207](https://doi.org/10.1002/sdr.4260100207). Useful for understanding models as instruments of structured inquiry rather than direct copies of reality. <Cite refs={["turn348856search3"]}/>

3. **W3C (2013), PROV-DM: The PROV Data Model.** [W3C Recommendation](https://www.w3.org/TR/prov-dm/). An important technical foundation for entity, activity, agent, derivation and provenance relationships. <Cite refs={["turn348856search2","turn348856search10"]}/>

4. **W3C (2013), PROV Primer.** [W3C Recommendation](https://www.w3.org/TR/prov-primer/). An accessible explanation of provenance, version derivation, attribution and responsibility. <Cite refs={["turn348856search5"]}/>

5. **W3C, OWL and knowledge representation resources.** [OWL 2 Overview](https://www.w3.org/TR/owl2-overview/). Relevant to the distinction between knowledge representation and assumptions made by reasoning systems. The open-world and closed-world distinction requires particular attention in DPSE. <Cite refs={["turn348856search9","turn348856search0"]}/>

6. **Peter Checkland (2000), "Soft Systems Methodology: A Thirty Year Retrospective."** *Systems Research and Behavioral Science*, 17, S11–S58. Useful for examining how a systems methodology itself changes as its conceptual foundations evolve. <Cite refs={["turn348856search56"]}/>

---

## 3.15 Open research questions and architectural decisions

The chapter establishes a conceptual model, but several important questions remain open.

| ID | Question | Why it matters |
|---|---|---|
| PRT-OPEN-001 | Is the shared semantic foundation best represented as a graph, a typed relational model, or a combination? | Determines how concepts, claims and relationships are stored and queried. |
| PRT-OPEN-002 | What is the formal distinction between a situation model and a problem model? | Prevents facts and interpretations from being conflated. |
| PRT-OPEN-003 | Should every interpretation be represented as an independently versioned artifact? | Determines provenance and change-management granularity. |
| PRT-OPEN-004 | How should competing representations be compared without forcing a universal ranking? | Necessary for disputed and multi-stakeholder problems. |
| PRT-OPEN-005 | How should semantic fidelity be tested for probabilistic interpretations? | Essential to reliable language-model integration. |
| PRT-OPEN-006 | What constitutes sufficient representation adequacy for different classes of downstream activity? | Connects PRT to the readiness model. |
| PRT-OPEN-007 | How should the system manage unknown unknowns? | Prevents false completeness and overconfidence. |
| PRT-OPEN-008 | How should a change in one representation propagate to other specialized models? | Determines invalidation and recomputation semantics. |
| PRT-OPEN-009 | How should PRT represent normative judgments that cannot be empirically verified? | Necessary for organizational and societal problems. |
| PRT-OPEN-010 | How should representations preserve multiple temporal perspectives, including historical truth and current validity? | Prevents stale information from silently contaminating decisions. |

### 3.15.1 A particularly important research hypothesis

I propose that PRT should eventually be built around a principle called **Representation Integrity**.

This is a proposed DPSE concept, not an established external standard.

Representation Integrity would mean that the system can demonstrate, for every material element of its authoritative problem model:

1. What the element means.
2. Where it came from.
3. How it was interpreted or derived.
4. What evidence supports it.
5. What assumptions it depends upon.
6. Which perspectives accept or dispute it.
7. Where and when it applies.
8. Which downstream artifacts depend upon it.
9. What changes would invalidate it.

This is stronger than ordinary data provenance.

Provenance tells us where information came from and how it was produced. Representation Integrity additionally asks whether its meaning, epistemic status, context and dependencies have survived the transformations performed by DPSE.

I recommend investigating this as a core PRT invariant.

---

## 3.16 Chapter conclusion

PRT establishes that DPSE must not treat its internal problem model as a simple summary of user input.

It must construct a representation that preserves the distinction between:

- The situation being investigated.
- The information available about that situation.
- The interpretations attached to that information.
- The purposes and values that make the situation relevant.
- The alternative formulations of the problem.
- The models created for specific reasoning tasks.
- The uncertainty and limitations that remain.

The most important architectural consequences are:

1. **Source and interpretation must remain distinct.**
2. **Meaning and truth must remain distinct.**
3. **Evidence and confidence must remain distinct.**
4. **Stakeholder perspectives must remain distinguishable.**
5. **One problem may require multiple specialized representations.**
6. **Representation adequacy is dependent on the intended task.**
7. **Every material transformation must be traceable.**
8. **Representation changes must propagate through dependencies without destroying history.**

The goal is not to construct a representation that claims to contain the whole truth.

The goal is to construct one that makes its knowledge, assumptions, limitations and derivation sufficiently explicit that both humans and computational systems can reason responsibly over it.

**Chapter 3 status:** Draft 0.1 — foundational theory proposed; formal ontology, artifact contracts and detailed verification remain open for subsequent chapters.

---

## What comes next

**Chapter 4 — Semantic Ontology**

We now need to define the actual building blocks from which the problem representation is constructed.

This is where we will go much deeper into the semantic structure of information:

- What exactly is a claim?
- How is a fact different from an observation?
- What is an assertion versus an inference?
- How do requirements, objectives, preferences and constraints differ?
- How should proposed solutions and existing decisions be represented?
- How should relationships, dependencies, causal claims, negation, conditions and quantifiers be encoded?
- How should the system preserve the original language while creating machine-usable semantic objects?

My recommendation is to make Chapter 4 particularly rigorous. Its ontology will become the common vocabulary used by PUFE, the Problem Dossier, the Solution Discovery Engine and eventually the wider DPSE architecture.
