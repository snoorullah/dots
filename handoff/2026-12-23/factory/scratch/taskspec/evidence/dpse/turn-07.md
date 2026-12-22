# Turn 7

## USER

this is good. keep it to the side lets just continue with: "What I recommend doing next
Before building the Methodology Atlas, we should turn this conceptual foundation into a formal Problem Representation Ontology.

That means specifying:
- Every fundamental entity and its attributes.
- Every relationship between entities.
- The distinction between claims, evidence, assumptions and conclusions.
- The representation of competing formulations.
- How hypotheses and their epistemic statuses evolve.
- How gaps, questions and investigations are connected.
- How formulation versions are created and invalidated.
Then we should test it against several very different problem types: software troubleshooting, product design, organizational strategy, scientific investigation and constrained optimization.

If the same fundamental representation can accommodate all five without forcing them into an unnatural structure, we will have a much stronger foundation for DPSE.

My central conclusion: PRT should be the theory of how DPSE constructs, questions, maintains and validates its understanding of a problem—not merely a schema into which it puts the user's words."

## ASSISTANT

I’ll keep Attractor and CXDB out of this thread for now and focus entirely on the ontology. I’m going to define a domain-neutral core first, then test whether it can represent all five problem types without forcing their domain-specific concepts into generic fields. I’ll also separate the conceptual ontology from any eventual database schema or implementation format.

# DPSE — Problem Representation Ontology
<text color="secondary" size="sm">Conceptual ontology specification · Draft v0.1</text>

I want to make one important correction to the direction we had been taking:

**Claims, evidence, assumptions and conclusions should not be four mutually exclusive types of information. They represent different aspects of how knowledge is used and justified.**

For example, consider the statement:

> PostgreSQL is causing our application latency.

It can simultaneously be:
- A proposition expressed by the user.
- An assertion made by a particular person.
- A hypothesis in a particular investigation.
- An assumption used by one candidate solution.
- A conclusion derived from a particular set of observations.
- A disputed claim in another investigation.

The words haven't changed. Their roles and justification have.

This means our ontology must separate at least four dimensions:

1. **What something says:** its semantic content.
2. **Where it came from:** its source and provenance.
3. **How it is being used:** assertion, assumption, hypothesis, evidence or conclusion.
4. **What we currently know about it:** its epistemic assessment.

This separation is foundational. Without it, DPSE will eventually confuse an assertion with a fact, an assumption with a verified requirement, or a conclusion with an established truth.

## 1. Ontology design principles

I propose eight principles for the first version.

| Principle | Meaning |
|---|---|
| Domain neutrality | Represent different types of problems without embedding one domain's vocabulary into the core. |
| Semantic traceability | Every extracted interpretation must link to its original source. |
| Epistemic separation | Content, evidence, justification and epistemic status must be independently represented. |
| Multiple formulations | A problem situation can have several competing formulations simultaneously. |
| Explicit relationships | Dependencies, contradictions, causes, assumptions and support relationships must be first-class. |
| Temporal integrity | Preserve what was believed at a particular time and when that information became available. |
| Extensibility | Domain-specific concepts must extend the core, not distort it. |
| Revision without erasure | New information must create traceable revisions rather than silently overwrite previous conclusions. |

These principles are consistent with several established foundations.

- **OWL 2:** a formal language for representing classes, properties, individuals and their relationships. <Cite refs={["turn749900search1","turn749900search5"]}/>
- **W3C PROV-O:** a model of entities, activities, agents and information provenance. <Cite refs={["turn749900search3"]}/>
- **SHACL:** a way to validate structured graphs against explicit constraints. <Cite refs={["turn749900search2"]}/>
- **ISO/IEC/IEEE 29148:** requirements discovery, elicitation, traceability, validation and management. <Cite refs={["turn749900search0"]}/>
- **NASA Systems Engineering Handbook:** a useful example of tracing stakeholder needs into goals, objectives, assumptions, constraints and technical requirements. <Cite refs={["turn223905search0","turn223905search2","turn223905search7"]}/>

These are foundations to draw from, not a specification we should blindly copy.

## 2. Define the ontology's fundamental entities

I recommend dividing the ontology into eight modules. Each module handles a different aspect of problem understanding, while sharing common identities and relationships.

### Module A — Problem and situation

| Entity | Definition | Important attributes |
|---|---|---|
| `ProblemCase` | The complete inquiry into a situation. | ID, title, initiating concern, purpose, owner, creation date, lifecycle. |
| `ProblemSituation` | The real or hypothesized situation being examined. | Description, domain, relevant time period, affected systems, observed state. |
| `Context` | Circumstances in which the situation exists. | Environment, location, time horizon, operating conditions. |
| `Boundary` | The declared scope of what is included or excluded. | Included elements, exclusions, rationale, scope level. |
| `ContextEntity` | An entity relevant to the situation. | Type, identity, properties, relationships. |
| `Actor` | A person, organization or autonomous system participating in the situation. | Role, identity, authority, capabilities. |
| `Stakeholder` | An actor with an interest in or exposure to the situation. | Interests, values, expectations, exposure, authority. |

A `ProblemCase` is not the problem statement. It is the persistent container for the investigation.

A `ProblemSituation` is what we are investigating. It can exist independently of whether we have accurately understood it.

### Module B — Source and semantic interpretation

| Entity | Definition | Important attributes |
|---|---|---|
| `SourceArtifact` | Original material supplied or obtained. | Source type, URI/location, author, timestamp, version, integrity hash. |
| `SourceFragment` | Precisely identifiable part of an artifact. | Start/end location, quotation, timestamp, speaker, language. |
| `CommunicativeAct` | What the source is doing linguistically. | Assert, deny, ask, request, suggest, prefer, hypothesize, instruct. |
| `Interpretation` | A candidate semantic reading of a source fragment. | Structured meaning, ambiguity, language, parser/model, interpretation status. |
| `SemanticElement` | A normalized unit extracted from an interpretation. | Type, meaning, scope, conditions, temporal qualifiers. |

The crucial entity here is `Interpretation`.

One sentence may have multiple possible interpretations. PUFE should be able to preserve those alternatives until there is sufficient information to resolve them.

For example:

> We need faster deployments.

Could mean:
- Deployment execution must take less time.
- Deployment frequency must increase.
- The lead time from code completion to production must decrease.
- Releases must require less human intervention.

These are different requirements. The original sentence alone does not establish which one is intended.

### Module C — Propositions, assertions and epistemic knowledge

This is the most important module.

| Entity | Definition | Important attributes |
|---|---|---|
| `Proposition` | A structured, truth-apt statement about something. | Subject, predicate, object, qualifiers, scope, temporal applicability. |
| `Assertion` | An agent's communicative commitment to a proposition. | Agent, source, polarity, modality, time, qualification. |
| `EvidenceItem` | Material that may support or challenge a proposition. | Type, source, content, method, provenance, integrity. |
| `Observation` | A recorded observation or measurement of something. | Target, property, value, unit, time, method, measurement uncertainty. |
| `EvidenceAssessment` | An evaluation of an evidence item's relevance and quality for a particular proposition. | Assessment method, assessor, scope, limitations, result. |
| `Argument` | A structured justification connecting premises to a conclusion. | Premises, warrant, backing, conclusion, qualifiers, rebuttals. |
| `EpistemicAssessment` | An assessment of what is currently justified about a proposition. | Status, scope, basis, assessor, time, limitations. |
| `AssumptionUse` | A record that a proposition is being provisionally accepted for a particular purpose. | Reason, scope, dependent formulation, consequences if false. |
| `Hypothesis` | A proposition proposed for investigation or testing. | Explanation/prediction, expected observations, testability, scope. |
| `Inference` | A reasoning operation deriving a proposition from other propositions. | Premises, rule, assumptions, result, agent or method. |

There are several important rules here.

**Rule 1: Evidence is not the same thing as a conclusion.**

A measurement may be evidence for a hypothesis, but its interpretation requires a reasoning connection.

**Rule 2: An assumption is a role, not necessarily an inherently uncertain proposition.**

A proposition may be well established generally but assumed to apply in a particular situation without checking.

**Rule 3: A conclusion must have a derivation.**

The ontology should record the premises, assumptions, reasoning and applicable limitations.

The Toulmin argument model is useful here because it explicitly separates claims, grounds, warrants, backing, qualifiers and rebuttals. <Cite refs={["turn234549search2","turn234549search11"]}/>

**Rule 4: Never assign one global confidence score to a proposition.**

We need to distinguish:

- Interpretation confidence: how confident the system is that it understood the source correctly.
- Evidence quality: how reliable and relevant the evidence is.
- Epistemic assessment: how well the proposition is justified.
- Decision relevance: how much the proposition matters to the action being considered.

Those are four different things.

### Module D — Intent, value and requirements

| Entity | Definition | Important attributes |
|---|---|---|
| `Need` | An underlying concern, desired capability or unmet condition. | Origin, stakeholder, rationale, priority. |
| `Goal` | A desired state or outcome. | Target state, stakeholder, timeframe, scope. |
| `Objective` | A more specific expression of a goal. | Target, magnitude, conditions, timeframe. |
| `ValuePreference` | A preference or value used in evaluating alternatives. | Direction, priority, stakeholder, trade-off conditions. |
| `SuccessCriterion` | A condition used to judge whether an outcome is acceptable. | Metric, threshold, method, context. |
| `Requirement` | A sufficiently precise normative statement expressing a need and its constraints or conditions. | Subject, required behaviour, condition, verification method, source need. |
| `Constraint` | A condition limiting the acceptable solution space. | Type, scope, severity, negotiability, authority, rationale. |
| `NonGoal` | An outcome explicitly excluded from the intended scope. | Exclusion, rationale, authority, affected objectives. |

I want to preserve the distinction between a need, goal, objective and requirement.

NASA's systems engineering guidance explicitly distinguishes needs from goals and objectives, and emphasizes tracing the resulting technical requirements back to stakeholder expectations. ISO/IEC/IEEE 29148 similarly treats requirement engineering as an iterative process of discovery, analysis, validation and management. <Cite refs={["turn223905search45","turn749900search0"]}/>

This is important because otherwise a proposed solution can accidentally become a requirement.

### Module E — Formulations and explanatory models

| Entity | Definition | Important attributes |
|---|---|---|
| `ProblemFormulation` | A structured candidate representation of what should be investigated, explained, changed or decided. | Frame, issue, scope, objectives, constraints, assumptions, hypotheses. |
| `FormulationComponent` | A particular part of a formulation. | Role, referenced entity, inclusion/exclusion status. |
| `CausalModel` | A model of proposed causal mechanisms and relationships. | Variables/factors, causal links, boundary assumptions, feedback. |
| `CausalHypothesis` | A proposed causal relationship or explanation. | Cause, effect, mechanism, conditions, evidence, alternatives. |
| `AlternativeFormulation` | A formulation that offers a materially different interpretation of the situation. | Differences, rationale, evidence, limitations. |
| `CandidateIntervention` | A proposed action or mechanism for changing or investigating the situation. | Target, mechanism, expected outcomes, assumptions, risks. |

A formulation is not just a paragraph describing a problem. It is a structured configuration of entities from the other modules.

### Module F — Gaps and inquiry

| Entity | Definition | Important attributes |
|---|---|---|
| `KnowledgeGap` | An identified deficiency or ambiguity in the current representation. | Type, description, significance, affected entities, status. |
| `Question` | An information request intended to reduce a gap. | Target, rationale, addressee, expected answer type. |
| `Investigation` | An activity designed to acquire or test information. | Purpose, method, scope, inputs, cost, expected information value. |
| `InvestigationResult` | The output of an investigation. | Findings, evidence, failed tests, limitations, unresolved issues. |
| `InquiryBranch` | An independently maintained line of investigation. | Parent branch, formulation, working assumptions, current state. |

A question is not the same as an investigation.

Asking a stakeholder whether Kubernetes is mandatory is one inquiry. Inspecting the existing infrastructure, measuring scaling limits or testing a deployment pipeline are other inquiries.

PUFE needs to represent all of them.

### Module G — Decisions and authorization

| Entity | Definition | Important attributes |
|---|---|---|
| `FormulationDecision` | A formal decision about how to proceed with a formulation. | Decision, decision-maker, rationale, conditions, date. |
| `Authorization` | Approval for a specific downstream activity. | Authorized formulation, permitted activity, limits, authority. |
| `ReadinessAssessment` | An evaluation of whether a formulation is sufficiently mature for a particular next step. | Intended operation, blocking issues, qualifications, assessment. |
| `AcceptedRisk` | A known unresolved risk explicitly accepted by an authorized actor. | Risk, consequence, owner, rationale, review trigger. |

Authorization must be distinct from epistemic confidence.

An operator might authorize proceeding with a formulation despite unresolved uncertainty because the next step is a low-cost experiment. That does not mean the formulation has become more factually certain.

### Module H — Provenance, lifecycle and versioning

| Entity | Definition | Important attributes |
|---|---|---|
| `ProvenanceRecord` | The origin and derivation history of an entity. | Source, creator, activity, timestamp, derivation. |
| `Revision` | An immutable change to an ontology instance or formulation. | Previous version, new version, change reason, author, time. |
| `StatusTransition` | A recorded change in lifecycle or epistemic status. | Previous status, new status, reason, supporting evidence. |
| `DependencyRecord` | A record of dependencies between conclusions, assumptions and decisions. | Dependent entity, prerequisite, dependency type. |
| `InvalidationRecord` | A record that a previous conclusion or result needs reconsideration. | Trigger, affected entities, reason, required action. |

These eight modules form the initial core ontology.

## 3. Define the relationships

Entities alone are not enough. The relationships between them are what make the representation useful.

I propose dividing relationships into six families.

### 3.1 Context and structural relationships

| Relationship | Meaning |
|---|---|
| `occursWithin` | A situation occurs within a context. |
| `hasBoundary` | A problem case or formulation has a scope boundary. |
| `includes` / `excludes` | An entity is included in or excluded from a scope. |
| `affects` | A situation or event affects an entity or stakeholder. |
| `partOf` | An entity belongs to a larger system or whole. |
| `dependsOn` | An entity or outcome depends on another entity or condition. |
| `interactsWith` | Two entities interact, without asserting causality. |

### 3.2 Semantic and provenance relationships

| Relationship | Meaning |
|---|---|
| `derivedFrom` | One representation was derived from another. |
| `interprets` | An interpretation represents a source fragment. |
| `assertedBy` | An assertion originates from an agent. |
| `supportedBySource` | A proposition or assertion traces to a source. |
| `generatedBy` | An entity was generated through an activity. |
| `usedBy` | An entity was used in an investigation or reasoning activity. |
| `wasRevisedFrom` | A new version derives from a previous version. |

### 3.3 Epistemic and argumentative relationships

| Relationship | Meaning |
|---|---|
| `supports` | Evidence or a premise supports a proposition. |
| `contradicts` | Two propositions cannot both hold under the same applicable conditions. |
| `refutes` | Evidence or an argument challenges a proposition. |
| `undercuts` | An argument attacks the reasoning connecting premises to a conclusion. |
| `assumes` | A formulation or argument provisionally relies on a proposition. |
| `inferredFrom` | A conclusion was derived from one or more premises. |
| `qualifies` | A condition limits the applicability of a proposition. |
| `rebuts` | A counterargument identifies circumstances that defeat an argument. |

### 3.4 Intent and normative relationships

| Relationship | Meaning |
|---|---|
| `seeksToAchieve` | An actor or formulation pursues a goal. |
| `motivatedBy` | A goal or decision derives from an underlying need. |
| `measuredBy` | An objective is assessed using a success criterion. |
| `satisfies` | An outcome or candidate satisfies a requirement. |
| `constrainedBy` | A formulation or candidate is limited by a constraint. |
| `conflictsWith` | Two requirements, preferences or goals are incompatible or in tension. |
| `prioritizedOver` | One objective or preference takes priority over another. |
| `authorizedBy` | A decision or action has been approved by an authorized actor. |

### 3.5 Causal and explanatory relationships

| Relationship | Meaning |
|---|---|
| `causes` | A proposed or established causal effect. |
| `contributesTo` | A factor contributes to an outcome without necessarily being sufficient. |
| `mediates` | A factor lies along a proposed causal pathway. |
| `moderates` | A factor changes the strength or direction of a relationship. |
| `correlatesWith` | Two variables are associated without asserting causation. |
| `explains` | A model or hypothesis accounts for an observation or phenomenon. |

### 3.6 Inquiry and lifecycle relationships

| Relationship | Meaning |
|---|---|
| `identifiesGap` | An analysis identifies a knowledge gap. |
| `asksAbout` | A question targets a particular gap or proposition. |
| `investigates` | An investigation examines a question, hypothesis or situation. |
| `produces` | An investigation generates results or evidence. |
| `updates` | New information updates an assessment or representation. |
| `supersedes` | A new entity replaces an earlier version for a specified purpose. |
| `invalidates` | A change requires previous dependent results to be reconsidered. |
| `branchesFrom` | An inquiry branch originates from an earlier investigation state. |
| `mergesInto` | Results from multiple branches are incorporated into a common formulation. |

### An important technical detail: relationships also need provenance

Suppose our ontology says:

`PostgreSQL causes application latency`

We cannot treat that relationship as an uncontested fact simply because it appears in the graph.

The relationship itself needs:
- An origin.
- A supporting argument or evidence.
- A scope.
- An epistemic assessment.
- A time of applicability.
- Potential counterarguments.

I therefore propose representing important relationships as **qualified relation assertions**, rather than storing every edge as an unqualified truth.

This is especially important for causal relationships, contradictions, dependencies and requirements conflicts.

For example:

<box border radius="lg" padding={3} gap={2}>
  **Qualified causal relationship**

  <box background="surface-secondary" radius="md" padding={2}>
    `Database saturation` → `increases` → `API latency`
  </box>
  | Attribute | Illustrative value |
  |---|---|
  | Relationship type | Causal hypothesis |
  | Source | Distributed tracing investigation |
  | Evidence | Correlated database wait times and API latency |
  | Scope | Checkout API, peak traffic |
  | Alternative explanation | External service delays |
  | Assessment | Provisionally supported |
  | Limitation | Causality not yet isolated experimentally |
</box>

This prevents the knowledge graph from turning every proposed relationship into a fact.

## 4. The epistemic model: how knowledge changes

We need to be especially precise here because this is where many knowledge systems become misleading.

### 4.1 Do not create a single universal truth-status field

I propose separate status dimensions.

**A. Interpretation status**

How well has the system understood the original communication?

- `candidate`
- `ambiguous`
- `clarification_requested`
- `confirmed`
- `rejected`
- `superseded`

**B. Epistemic assessment**

How well is a proposition justified within a particular scope?

- `unassessed`
- `unsupported`
- `provisionally_supported`
- `supported`
- `corroborated`
- `disputed`
- `contradicted`
- `inconclusive`
- `unverifiable_in_current_context`

`Verified` can also be an outcome, but only when a verification procedure and acceptance condition are explicitly defined. For example, a software version might be verified from a deployment manifest. A broad causal explanation generally cannot be declared verified in the same simple sense.

**C. Hypothesis lifecycle**

Where is a hypothesis in the investigation?

- `proposed`
- `awaiting_investigation`
- `under_investigation`
- `provisionally_supported`
- `provisionally_rejected`
- `inconclusive`
- `accepted_for_scope`
- `withdrawn`
- `superseded`

**D. Formulation lifecycle**

What is happening to the candidate problem formulation?

- `draft`
- `candidate`
- `under_review`
- `active_for_investigation`
- `conditionally_authorized`
- `authorized`
- `rejected`
- `merged`
- `superseded`
- `withdrawn`

These are different lifecycles. A formulation can be authorized while containing a disputed hypothesis. A hypothesis can be supported but not relevant to the selected formulation.

### 4.2 Status must have context

Every meaningful epistemic assessment should answer:

- What exactly is being assessed?
- Against which scope and conditions?
- Using which evidence?
- By which person, process or system?
- At what time?
- Under which method?
- With which limitations?

For example, a hypothesis may be supported for a particular application under peak traffic, but not for the entire infrastructure.

We should not promote a scoped observation into a universal proposition.

### 4.3 Separate world time from knowledge time

This is another important requirement.

Suppose a software system suffered a failure on December 1, but the investigation discovered the cause on December 5.

Those are different times:

- `valid_time`: when the condition existed in the world.
- `recorded_time`: when DPSE learned or recorded it.

I recommend that all time-sensitive assertions, observations and assessments support both.

This will become particularly important for scientific investigations, financial data, strategy decisions and historical troubleshooting.

---

## 5. How competing formulations should work

This should be a first-class part of the ontology, not a feature added later.

A `ProblemCase` may contain multiple `ProblemFormulation` instances.

Each formulation is a candidate model of the situation, constructed from shared evidence and context but potentially using different assumptions, objectives, boundaries and explanations.

Consider this example:

> Our application is slow. We need to optimize PostgreSQL.

PUFE may develop three formulations:

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    **Formulation A — Database performance**

    The database is causing excessive request latency.
    <text color="secondary" size="xs">Assumes database workload is a major contributor. Investigate query plans, locks and waits.</text>
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    **Formulation B — End-to-end application performance**

    The actual problem is excessive user-facing latency, whose source is not established.
    <text color="secondary" size="xs">Does not assume PostgreSQL is responsible. Investigate the full request path.</text>
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    **Formulation C — Infrastructure economics**

    The application is consuming more compute resources than necessary while maintaining its current service level.
    <text color="secondary" size="xs">The primary objective is cost efficiency, not necessarily minimum latency.</text>
  </box>
</box>

These formulations may overlap. A and B could both be relevant. C may lead to different priorities.

### 5.1 Formulation data model

Every `ProblemFormulation` should contain:

| Field | Description |
|---|---|
| `id` | Stable identity. |
| `problem_case_id` | Parent problem case. |
| `statement` | Human-readable formulation. |
| `formulation_kind` | Diagnosis, explanation, design, decision, optimization, exploration, etc. |
| `target_situation` | Situation or entity being addressed. |
| `scope` | Included and excluded boundaries. |
| `primary_need` | Underlying need being addressed. |
| `objectives` | Outcomes being pursued. |
| `success_criteria` | Conditions for judging success. |
| `constraints` | Applicable limitations. |
| `hypotheses` | Explanatory or predictive hypotheses. |
| `assumptions` | Propositions provisionally accepted in this formulation. |
| `known_gaps` | Unresolved knowledge gaps. |
| `supporting_evidence` | Relevant evidence and assessments. |
| `alternative_explanations` | Other plausible accounts. |
| `limitations` | What this formulation does not explain. |
| `status` | Current lifecycle status. |
| `parent_revision` | Revision or formulation from which it originated. |

### 5.2 Compare formulations without prematurely selecting one

The comparison itself should be structured.

Each candidate should be evaluated for:

- Alignment with the user's actual intent.
- Explanatory adequacy.
- Evidence support.
- Assumption burden.
- Scope completeness.
- Stakeholder coverage.
- Constraint compatibility.
- Residual uncertainty.
- Consequences of being wrong.
- Investigation cost.

I would not collapse these into one weighted score by default.

A formulation may be highly explanatory but poorly aligned with the stakeholder's goals. Another may be goal-aligned but lack causal evidence.

Those differences should remain visible.

### 5.3 Preserve the original and the alternatives

The original formulation supplied by the user must never be silently replaced.

Every generated alternative should have:
- Its own stable identity.
- Its derivation history.
- Its differences from the original.
- Its supporting and opposing evidence.
- Its assumptions.
- Its status and authorization history.

This is how we preserve the user's intent while challenging the user's framing.

## 6. Gap, question and investigation model

The gap model is where PUFE becomes capable of directing its own learning process.

A gap is not merely an empty field in a form. It is a known deficiency in the current understanding that might affect the quality of a formulation or a subsequent decision.

### 6.1 Gap taxonomy

I propose the following initial categories:

| Gap type | Example |
|---|---|
| Semantic ambiguity | "Faster deployments" has several possible meanings. |
| Missing information | Current deployment frequency is unknown. |
| Evidence gap | The claim that PostgreSQL causes latency has not been tested. |
| Causal gap | The mechanism producing the observed latency is unknown. |
| Contradiction | Two sources report incompatible availability figures. |
| Boundary gap | The impact on an external dependency hasn't been considered. |
| Stakeholder gap | The people affected by a proposed change have not been identified. |
| Intent gap | It is unclear whether cost or reliability is the primary objective. |
| Requirement gap | The minimum acceptable performance has not been established. |
| Measurement gap | The objective has no operational definition or measurement method. |
| Model gap | An important variable or dependency is missing from the current model. |
| Feasibility gap | The required resources or capabilities have not been established. |
| Temporal gap | The relevant timeframe or expected rate of change is unknown. |
| Value conflict | Stakeholders have incompatible priorities. |

Each gap should carry:

```yaml
gap:
  id: GAP-001
  type: causal_gap
  description: "The source of API latency is not established."
  affects:
    - FORMULATION-001
    - HYPOTHESIS-003
  materiality: high
  blocking_for:
    - database_migration_decision
  status: open
  investigation_options:
    - distributed_trace_analysis
    - database_wait_analysis
    - controlled_load_test
```

The `materiality` and `blocking_for` fields are illustrative, not a universal scoring scheme.

### 6.2 Questions and investigations are different entities

A gap might be addressed through several kinds of inquiry.

For example:

<box border radius="lg" padding={3} gap={2}>
  **GAP-001: Actual cause of application latency unknown**

  <box background="surface-secondary" radius="md" padding={2}>
    **Question Q1**

    Is database processing a significant contributor to request latency?

    <text color="secondary" size="xs">Directed to the engineer responsible for the database.</text>
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    **Investigation I1**

    Analyze distributed traces and database wait events.

    <text color="secondary" size="xs">Evidence acquisition; may identify where time is spent.</text>
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    **Investigation I2**

    Run a controlled experiment changing database workload.

    <text color="secondary" size="xs">Causal investigation; tests whether changing the factor changes latency.</text>
  </box>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={2}>
    **Potential results**

    Each investigation produces evidence, assessments and potentially new gaps.
  </box>
</box>

A question can address several gaps. An investigation can answer a question partially, completely or not at all.

An investigation can also create new questions.

That is not a failure of the model. It is how investigation progresses.

### 6.3 Gap lifecycle

I recommend:

`identified → prioritized → queued → under_investigation → partially_resolved → resolved`

Additional outcomes:

- `accepted_unresolved`: the operator accepts the uncertainty.
- `deferred`: investigation is not currently worthwhile.
- `unresolvable`: available methods cannot resolve it.
- `reopened`: new information makes the gap relevant again.

### 6.4 Prioritize inquiry by decision impact

The next investigation should not simply be the easiest question or the one that removes the most uncertainty.

It should be the one most likely to improve the understanding or change the next decision relative to its cost.

The relevant decision-theoretic foundation is Value of Information. <Cite refs={["turn922081view5","turn325357search73"]}/>

In practical terms, PUFE should ask:

1. Which possible decisions or formulations depend on this gap?
2. Could resolving it change what we believe or do?
3. How consequential would it be to get it wrong?
4. What investigation could resolve it?
5. What would that investigation cost?
6. Could the same information be obtained through a cheaper route?

The system should be able to choose among asking, researching, observing, measuring, experimenting, simulating and formally proving.

---

## 7. Versioning and invalidation

This needs to be designed into the ontology from the beginning.

I propose a model in which **the problem case has a stable identity, but its understanding evolves through immutable revisions.**

### 7.1 What gets versioned?

| Object | Versioning requirement |
|---|---|
| Original source | Immutable; corrections are new source artifacts. |
| Interpretation | New interpretation when meaning or ambiguity changes. |
| Proposition | Preserve identity where semantic content is unchanged; create a new proposition when meaning changes. |
| Assertion | Append new assertions, corrections or retractions. |
| Evidence | Preserve original artifact; update assessments separately. |
| Hypothesis | Maintain a history of investigation and epistemic assessments. |
| Formulation | Create a new version or competing branch. |
| Gap | Preserve status transitions and resolution history. |
| Investigation | Preserve inputs, methods, results and execution history. |
| Decision | Record each decision and its rationale; never silently overwrite. |

### 7.2 Revision model

```mermaid id="prtv01"
flowchart TD
    A["Problem Case"] --> B["Revision 1"]
    B --> C["Initial formulation"]
    C --> D["New evidence discovered"]
    D --> E["Revision 2"]
    E --> F["Revised causal model"]
    E --> G["Alternative formulation"]
    F --> H["New readiness assessment"]
    G --> H
    H --> I["Authorization decision"]
    I --> J["DPSE hand-off"]
```

A revision should record:

- What changed.
- Why it changed.
- Which source, observation or investigation triggered it.
- Which propositions or assumptions changed.
- Which formulations were affected.
- Which earlier conclusions are now invalidated.
- Which assessments need to be repeated.
- Who authorized the change, where authorization is required.

### 7.3 Invalidation is not deletion

Suppose evidence establishes that PostgreSQL is not the primary source of latency.

We should not delete the earlier PostgreSQL hypothesis or its derived analysis.

Instead:

1. Preserve the old hypothesis.
2. Record the new contradictory evidence.
3. Update its epistemic assessment.
4. Create a new formulation revision.
5. Identify all conclusions that depend on the earlier hypothesis.
6. Mark affected conclusions as requiring reassessment.
7. Re-evaluate downstream decisions.

An important distinction:

- **Superseded:** a newer version replaces an older one for current use.
- **Invalidated:** an earlier result can no longer safely support its dependent reasoning.
- **Withdrawn:** an authorized actor or originating source retracts a statement or proposal.
- **Rejected:** a particular claim or formulation was assessed and not accepted.

Those outcomes should never be treated as interchangeable.

### 7.4 Common record envelope

All ontology records should share a consistent metadata envelope where applicable:

| Attribute | Purpose |
|---|---|
| `id` | Stable identifier. |
| `entity_type` | Ontological class. |
| `created_at` | Creation time. |
| `created_by` | Responsible agent or process. |
| `source_refs` | Provenance links. |
| `scope` | Applicability and boundary. |
| `valid_time` | Period in which the information applies. |
| `recorded_time` | When DPSE learned or recorded it. |
| `lifecycle_status` | Current lifecycle state. |
| `revision` | Revision identity. |
| `supersedes` | Earlier version, if applicable. |

Epistemic status should not be placed in this universal envelope because not every entity has an epistemic status. It belongs to a separate assessment record connected to the relevant proposition, relationship or hypothesis.

## 8. Stress-testing the ontology against five problem types

Now comes the most important test.

Can the same ontology represent problems that differ fundamentally in what they are trying to accomplish?

I will use five illustrative examples. The domain-specific details are intentionally different; the common representation should remain recognizable.

### Test 1 — Software troubleshooting

<badge color="success">Core model fits</badge>

**Problem statement**

"The checkout API has become slow after the latest deployment. PostgreSQL is probably responsible. We need to get latency below 500 ms without downtime."

**What the ontology represents**

| Ontology concept | Software-specific instance |
|---|---|
| Problem situation | Degraded checkout API performance. |
| Context entity | Application, database, services, deployment environment. |
| Observation | API latency measurements, traces, logs, errors. |
| Event | Latest deployment. |
| Assertion | PostgreSQL is responsible. |
| Hypothesis | Database workload causes the latency increase. |
| Goal | Improve checkout response time. |
| Success criterion | Defined latency threshold. |
| Constraint | No downtime. |
| Gap | Actual cause of degradation unknown. |
| Investigation | Trace analysis, database analysis, controlled tests. |
| Candidate intervention | Query optimization, rollback, capacity changes. |

**Important relationships**

```mermaid id="prtsw"
flowchart TD
    A["Deployment event"] --> B["Latency increase"]
    C["Database workload"] -. "causal hypothesis" .-> B
    D["Distributed traces"] --> E["Evidence"]
    F["Goal: latency below 500 ms"] --> G["Problem formulation"]
    H["No downtime"] --> G
    E --> G
```

The graph can preserve the fact that the deployment preceded the performance change without automatically concluding that it caused it.

**Domain extension required:** `SoftwareComponent`, `DeploymentEvent`, `Incident`, `TelemetryObservation`, `Trace`, `FailureMode`, and `ServiceLevelObjective`.

The common ontology handles the problem, while a software engineering profile provides precise technical concepts.

### Test 2 — Product design

<badge color="success">Core model fits</badge>

**Problem statement**

"Users are abandoning our onboarding process. We need to redesign it to make it simpler."

This is an important test because the user may know the observed outcome but not the actual unmet need.

| Ontology concept | Product-specific instance |
|---|---|
| Problem situation | Users abandoning onboarding. |
| Stakeholders | Users, product team, business owners. |
| Observations | Drop-off rates, user interviews, recordings. |
| Assertions | Onboarding is too complicated. |
| Hypotheses | Certain steps create unnecessary friction. |
| Need | Users need to complete onboarding successfully. |
| Goal | Improve successful onboarding completion. |
| Success criteria | Completion, time, errors, satisfaction. |
| Constraints | Compliance, accessibility, engineering capacity. |
| Gap | Reasons for user abandonment unknown. |
| Investigation | Interviews, usability tests, funnel analysis. |
| Candidate interventions | Different onboarding flows and interaction designs. |

**What the ontology prevents**

It doesn't automatically convert "redesign onboarding" into an established requirement.

Alternative formulations could include:

- The process is too long.
- The instructions are unclear.
- Users don't understand why information is requested.
- A particular verification step is preventing completion.
- Users are trying to accomplish something other than the product team assumes.

**Domain extension required:** `UserSegment`, `UserJourney`, `UserTask`, `ProductConcept`, `Prototype`, `UsabilityFinding`, and `MarketEvidence`.

One particularly important consideration is that stakeholder preferences and observed user behaviour are not interchangeable. A product team may prefer a design that users do not.

### Test 3 — Organizational strategy

<badge color="success">Core model fits, with richer stakeholder support</badge>

**Problem statement**

"We need to reduce operating costs by 20% without layoffs or degrading service quality."

Here we have a complex situation involving multiple stakeholders, competing values, resource dependencies and strategic uncertainty.

| Ontology concept | Organizational instance |
|---|---|
| Problem situation | Operating costs exceed the desired level. |
| Stakeholders | Employees, executives, customers, suppliers. |
| Assertions | Current operating model is too expensive. |
| Objectives | Reduce costs by 20%. |
| Constraints | No layoffs; maintain service quality. |
| Value preferences | Financial sustainability, employee welfare, customer experience. |
| Hypotheses | Process duplication drives excessive spending. |
| Gaps | Cost drivers and change consequences unknown. |
| Investigations | Cost analysis, process audits, stakeholder interviews. |
| Formulations | Procurement reform, process simplification, product rationalization. |
| Decision | Select an acceptable organizational strategy. |

This example reveals why we need to distinguish three things:

- **Disagreement:** two stakeholders believe different things.
- **Contradiction:** two propositions cannot simultaneously be true under the same conditions.
- **Conflict:** two desired outcomes or requirements cannot simultaneously be satisfied.

For example, "reduce expenditure" and "maintain service quality" are not necessarily contradictory. They might be achievable together through process improvement, or they might involve a difficult trade-off.

The ontology must not confuse a perceived conflict with an established impossibility.

**Domain extension required:** `OrganizationalUnit`, `Capability`, `BusinessProcess`, `ResourceAllocation`, `StrategicOption`, `Scenario`, and `PerformanceIndicator`.

This test also demonstrates why formulation authorization may require more than one stakeholder.

### Test 4 — Scientific investigation

<badge color="success">Core model fits, with a formal observation and experiment profile</badge>

**Research question**

"Does intervention X reduce outcome Y under conditions Z?"

This differs from troubleshooting. The objective is not necessarily to change an existing system immediately; it may be to establish whether a proposition is supported by empirical evidence.

| Ontology concept | Scientific instance |
|---|---|
| Problem situation | An unexplained phenomenon or knowledge gap. |
| Research question | Does X affect Y? |
| Hypothesis | X produces a specified change in Y. |
| Variables | Independent, dependent and controlled variables. |
| Operational definition | Precisely how X and Y are measured. |
| Evidence | Observations, measurements and experimental results. |
| Investigation | Experimental protocol or observational study. |
| Assumptions | Model assumptions and population conditions. |
| Gaps | Unknown mechanism, insufficient sample, measurement limitations. |
| Assessment | Statistical results, uncertainty and alternative explanations. |
| Conclusion | What the evidence supports within the study's scope. |

This is where the ontology needs to represent more than a simple evidence document.

It must support:

- Observation procedures.
- Measurement instruments.
- Samples and sampling methods.
- Observed properties.
- Experimental conditions.
- Data and derived results.
- Measurement uncertainty.

The W3C's SOSA/SSN ontology is a particularly useful existing reference for these concepts. It models observations, samples, sensors, procedures and observed properties, and its modular design is relevant to our proposed domain-extension approach. <Cite refs={["turn234549search0","turn234549search3"]}/>

**Domain extension required:** `ResearchQuestion`, `ScientificHypothesis`, `Construct`, `Variable`, `Sample`, `Protocol`, `ExperimentalCondition`, `Dataset`, `StatisticalResult`, and `UncertaintyModel`.

The shared PRT model can represent the knowledge and reasoning, while the scientific profile preserves methodological precision.

### Test 5 — Constrained optimization

<badge color="success">Core model fits, but requires a mathematical modelling profile</badge>

**Problem statement**

"Find the optimal allocation of our resources to maximize returns while staying within budget and risk limits."

This is much more formally structured than the preceding examples.

| Ontology concept | Optimization instance |
|---|---|
| Problem situation | Limited resources must be allocated. |
| Decision-maker | Responsible operator. |
| Decision variables | Resource allocation quantities. |
| Objective | Maximize returns. |
| Constraints | Budget and risk limits. |
| Parameters | Cost, return, resource availability. |
| Model | Mathematical optimization model. |
| Candidate solutions | Feasible allocations. |
| Evaluation | Objective values and constraint satisfaction. |
| Decision | Select an allocation. |
| Evidence | Input data, parameter estimates, model validity evidence. |
| Uncertainty | Parameter uncertainty, model risk. |

There is one important distinction here.

The objective function is not simply a goal in natural language. It is a formal mathematical representation of an objective.

Similarly, a constraint expression is not just a textual limitation. It is a formal restriction on the solution space.

The ontology should therefore support a general `FormalModel` entity, with specialized model types:

- `CausalModel`
- `StatisticalModel`
- `MathematicalModel`
- `OptimizationModel`
- `SimulationModel`
- `ConceptualModel`

The optimization profile then introduces:

- `DecisionVariable`
- `Parameter`
- `ObjectiveFunction`
- `ConstraintExpression`
- `FeasibleRegion`
- `CandidateSolution`
- `OptimalityCertificate`
- `SensitivityAnalysis`

This lets DPSE preserve exact mathematical expressions and their types rather than flattening them into natural-language descriptions.

---

## 9. Results of the five-domain test

<box border radius="lg" padding={3} gap={2}>
  <title size="lg">PRT domain coverage</title>
  | Problem type | Shared core | Domain extension |
  |---|---|---|
  | Software troubleshooting | <badge color="success">Yes</badge> | Software systems and telemetry |
  | Product design | <badge color="success">Yes</badge> | Users, journeys and prototypes |
  | Organizational strategy | <badge color="success">Yes</badge> | Capabilities, resources and scenarios |
  | Scientific investigation | <badge color="success">Yes</badge> | Experiments, samples and measurements |
  | Constrained optimization | <badge color="success">Yes</badge> | Mathematical models and solvers |
</box>

The five cases demonstrate that the same fundamental concepts remain useful:

- Context and stakeholders.
- Sources and interpretations.
- Propositions and assertions.
- Evidence and assessments.
- Goals and constraints.
- Models and hypotheses.
- Competing formulations.
- Gaps and investigations.
- Decisions and revisions.

But the examples also reveal a requirement we should incorporate explicitly:

**PRT needs a general model and formal-expression layer, with specialized domain profiles.**

Without it, scientific and mathematical problems would be reduced to overly generic statements, losing the precision that makes those disciplines work.

That is not a problem with the core ontology. It is precisely why the ontology should be modular.

## 10. Ontology validation rules

A formal ontology needs more than definitions. It needs rules that determine whether a representation is structurally valid.

I propose these as the first set of **PRT invariants**.

| ID | Validation rule |
|---|---|
| PRT-001 | Every extracted semantic element must have traceability to a source fragment or a recorded generation activity. |
| PRT-002 | Every interpretation must identify the source fragment it interprets. |
| PRT-003 | Every assertion must identify the proposition, its source or origin, and its asserting agent where known. |
| PRT-004 | Evidence must be distinguished from the proposition it is being used to support. |
| PRT-005 | An evidential support relationship must be qualified by its scope and assessment. |
| PRT-006 | Every derived conclusion must have a traceable inference or argument, unless explicitly classified as an unverified assertion. |
| PRT-007 | Every assumption must identify the formulation or inquiry branch in which it is used. |
| PRT-008 | Every material hypothesis must specify its scope and proposed means of investigation, or explain why it cannot be tested. |
| PRT-009 | Every candidate formulation must identify its purpose, scope, target and current status. |
| PRT-010 | Every material gap must identify what it affects and why it matters. |
| PRT-011 | Every question must identify the gap, claim or decision it is intended to address. |
| PRT-012 | Every investigation must record its purpose, method, inputs and outcome, including unsuccessful outcomes. |
| PRT-013 | Every authorized formulation must identify the authority and intended downstream operation. |
| PRT-014 | Every significant status transition must retain its previous status, new status and reason. |
| PRT-015 | No causal relationship may be represented as established solely because two events are associated or sequential. |
| PRT-016 | No absence of information may automatically be interpreted as evidence that a proposition is false. |

A few deserve special emphasis.

### Contradiction, disagreement and conflict must be separate

This distinction is important enough to make a formal ontology rule.

**Contradiction**

Two propositions cannot both be true under the same scope, time and conditions.

**Disagreement**

Two agents make different assertions or support different interpretations. They might not be logically incompatible.

**Conflict**

Two objectives, preferences or requirements cannot simultaneously be satisfied, or compete for limited resources.

For example:

- "The system is available" versus "The system is unavailable" at the same time and under the same definition: potential contradiction.
- Two engineers disagree about the cause of a failure: disagreement.
- Maximize availability while minimizing expenditure under an insufficient budget: potential conflict.

The system must establish scope and context before declaring any two statements contradictory.

### Why the distinction matters for implementation

There is an important technical consideration if we later formalize PRT using W3C technologies.

OWL 2 uses an open-world assumption: missing information is not automatically false. It also provides logical reasoning but is not intended to function as a conventional required-field validation schema. <Cite refs={["turn467517search0","turn749900search1"]}/>

SHACL, on the other hand, can validate whether graph records satisfy specified requirements. It can report missing properties, incorrect structures and other violations. <Cite refs={["turn749900search2"]}/>

This gives us a useful conceptual separation:

- Ontology reasoning establishes what can be inferred from the represented knowledge.
- Structural validation establishes whether the representation satisfies its prescribed rules.
- Evidence assessment evaluates whether the knowledge itself is adequately justified.

Passing the structural validation does not establish that a claim is true.

---

## 11. Recommended ontology architecture

I would structure the ontology as a common core with optional domain profiles.

<box border radius="lg" padding={3} gap={2}>
  <title size="lg">PRT ontology modules</title>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={3}>
    **PRT Core**

    ProblemCase · ProblemSituation · Context · Boundary · Actor · Stakeholder
  </box>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Semantic module**

        Sources · Fragments · Interpretations · Assertions
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Epistemic module**

        Propositions · Evidence · Assessments · Arguments · Hypotheses
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Intent module**

        Needs · Goals · Objectives · Requirements · Constraints
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Formulation module**

        Formulations · Causal models · Models · Interventions
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Inquiry module**

        Gaps · Questions · Investigations · Results
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Governance module**

        Decisions · Authorization · Readiness
      </box>
    </grid-item>
  </grid>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={3}>
    **Cross-cutting infrastructure**

    Provenance · Versioning · Temporal validity · Dependencies · Invalidation
  </box>
  <divider color="subtle"/>
  **Domain profiles**

  <grid columns={2} gap={2}>
    <grid-item>
      <box border radius="md" padding={2}>Software engineering</box>
    </grid-item>
    <grid-item>
      <box border radius="md" padding={2}>Product design</box>
    </grid-item>
    <grid-item>
      <box border radius="md" padding={2}>Organizational systems</box>
    </grid-item>
    <grid-item>
      <box border radius="md" padding={2}>Scientific research</box>
    </grid-item>
    <grid-item span={2}>
      <box border radius="md" padding={2}>Mathematical modelling and optimization</box>
    </grid-item>
  </grid>
</box>

The architecture deliberately separates the common vocabulary from domain-specific concepts.

The W3C PROV-O model is useful for provenance, while SOSA/SSN provides a good precedent for having a lightweight core observation model alongside richer specialized modules. <Cite refs={["turn749900search3","turn234549search0"]}/>

I would also retain the following as architectural constraints:

1. A domain profile may extend the core but should not redefine the meaning of its fundamental entities.
2. An extension should be optional unless a particular problem type requires it.
3. Specialized mathematical, scientific and engineering data should retain their native precision.
4. Different domain profiles should be able to exchange their common concepts.
5. PRT should not require a specific storage technology or programming language.

## 12. How we should formalize it technically

I am not recommending an immediate commitment to RDF or OWL. The conceptual ontology should come first.

However, one candidate implementation stack would be:

| Concern | Relevant technology |
|---|---|
| Common entity and relationship model | RDF |
| Formal class and property semantics | OWL 2 |
| Structural validation | SHACL |
| Entity and activity provenance | PROV-O |
| Observation and measurement representation | SOSA/SSN |
| Domain-specific mathematical expressions | Typed mathematical expression model |
| Human-readable representation | JSON/YAML views generated from the canonical model |

RDF provides a graph-based representation of entities and relationships. OWL provides formally defined ontology semantics. SHACL provides graph validation. These complement each other but serve different purposes. <Cite refs={["turn223905search1","turn749900search1","turn749900search2","turn749900search3"]}/>

I would not yet commit to this stack. A property graph or relational representation could also implement the conceptual ontology.

More importantly, the ontology does not make natural-language interpretation deterministic. It makes the resulting representation explicit and structurally verifiable. The interpretation process remains open to uncertainty and must be assessed independently.

---

## 13. What we have established

<badge color="success">PRT conceptual foundation — v0.1</badge>

I think we have reached a significant milestone.

The ontology now has:

| Requirement | Status |
|---|---|
| Fundamental entity categories | Defined |
| Entity attributes | Initial definitions established |
| Relationships | Six relationship families defined |
| Claims versus evidence versus assumptions versus conclusions | Separated |
| Competing formulations | First-class entities |
| Hypothesis lifecycle | Defined |
| Epistemic assessment | Defined independently from lifecycle |
| Gap/question/investigation model | Defined |
| Versioning and invalidation | Defined |
| Cross-domain applicability | Tested across five domains |
| Structural invariants | Initial set of 16 |
| Technical formalization direction | Identified, not committed |

There are still aspects to refine, particularly entity identity, formal relationship semantics, cardinality, mathematical expressions and the detailed lifecycle transition rules. I would not call this a finalized machine-readable ontology yet.

### Three conclusions I consider particularly important

**1. A problem is not a text document.**

It is a structured, evolving representation of a situation, an inquiry and the intentions surrounding it.

**2. Knowledge is not a collection of facts.**

It is a network of propositions, sources, observations, assessments, inferences, assumptions and unresolved disagreements. The justification for each proposition matters as much as the proposition itself.

**3. A problem formulation is not a permanent definition.**

It is a versioned, evidence-informed model that can be challenged, revised, compared with alternatives and eventually authorized for a particular purpose.

## 14. What comes next

I recommend moving from the conceptual ontology to its formal specification through four steps:

1. **Vocabulary and identity specification:** Freeze the definitions of entities and relationships, and define when two records represent the same underlying thing.
2. **Formal relationship specification:** Define relationship domains, ranges, qualifiers, cardinality and validity rules.
3. **Lifecycle and temporal specification:** Define exact state transitions, revision rules, branching and invalidation propagation.
4. **Competency-question testing:** Establish questions the ontology must be able to answer, then encode the five example problems and test whether it can answer them.

The fourth step is particularly important. We should not declare the ontology successful simply because it can store the five examples. It must be able to answer meaningful questions about them.

For example:

- What is the actual objective, and who established it?
- Which claims are unsupported?
- What evidence supports a particular explanation?
- Which conclusions depend on a specific assumption?
- What alternative formulations remain viable?
- Which missing information could change the next decision?
- What changed between formulation versions?
- Which conclusions became invalid after new evidence arrived?

These become our acceptance tests for PRT.

**My recommendation is to formalize the vocabulary and relationship semantics next, before touching implementation.** Once those are stable, we can define the actual ontology specification and use the five domains as a regression suite. That gives DPSE a foundation we can build on without repeatedly redesigning what a problem, a claim, evidence or a formulation means.
