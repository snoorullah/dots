# Turn 8

## USER

okay. procee

## ASSISTANT

# PRT — Formal Ontology Specification
<text color="secondary" size="sm">Draft v0.2 · Vocabulary and relationship semantics</text>

This phase formalizes the conceptual model from v0.1. We are not yet choosing a database, programming language or serialization format.

I am making one architectural adjustment before freezing the vocabulary:

**We need to distinguish a thing in the world, a representation of that thing, and a record describing that representation.**

For example:

- The actual production application is a system.
- Our understanding of that application's architecture is a model.
- The information recorded about that model is an ontology instance.

These are not interchangeable. The same distinction applies to stakeholders, scientific phenomena, organizations, products and mathematical systems.

The ontology will therefore have three overarching categories:

1. **Referents:** things, actors, events and situations being discussed.
2. **Representations:** propositions, models, interpretations, goals and formulations describing or evaluating those things.
3. **Inquiry records:** sources, evidence assessments, investigations, decisions and revisions documenting how the representations were produced and assessed.

This separation will help prevent DPSE from confusing its internal understanding with the reality it is attempting to understand.

# Part I — Vocabulary and identity

## 1. Formal entity hierarchy

The following is the proposed core vocabulary. The word *entity* here means an identifiable ontology instance, not necessarily a physical object.

```mermaid
flowchart TD
    A["PRT Entity"] --> B["Situation and Context"]
    A --> C["Agents and Stakeholders"]
    A --> D["Sources and Interpretation"]
    A --> E["Knowledge and Evidence"]
    A --> F["Intent and Requirements"]
    A --> G["Models and Formulations"]
    A --> H["Inquiry and Investigation"]
    A --> I["Decision and Governance"]
    A --> J["Provenance and Revision"]

    B --> B1["SituationOfConcern"]
    B --> B2["SituationRepresentation"]
    B --> B3["Context"]
    B --> B4["Boundary"]

    D --> D1["SourceArtifact"]
    D --> D2["SourceFragment"]
    D --> D3["Interpretation"]

    E --> E1["Proposition"]
    E --> E2["Assertion"]
    E --> E3["EvidenceItem"]
    E --> E4["EvidenceAssessment"]
    E --> E5["Argument"]
    E --> E6["EpistemicAssessment"]

    F --> F1["Need"]
    F --> F2["Goal"]
    F --> F3["Objective"]
    F --> F4["Requirement"]
    F --> F5["Constraint"]

    G --> G1["ProblemFormulation"]
    G --> G2["CausalModel"]
    G --> G3["HypothesisAssignment"]
    G --> G4["AssumptionUse"]

    H --> H1["KnowledgeGap"]
    H --> H2["Question"]
    H --> H3["InquiryPlan"]
    H --> H4["Investigation"]
    H --> H5["InvestigationResult"]

    I --> I1["FormulationDecision"]
    I --> I2["Authorization"]
    I --> I3["ReadinessAssessment"]
```

This hierarchy is conceptual. An entity may participate in several roles, so the final formal ontology should not force every object into exactly one mutually exclusive category. OWL, for example, permits an individual to belong to multiple classes, which is useful for representing overlapping roles. <Cite refs={["turn424499view0","turn424499view1"]}/>

## 2. Canonical entity definitions

I am refining the earlier entity list into a more precise vocabulary.

| Class | Formal definition | Required identity information |
|---|---|---|
| `ProblemCase` | Persistent inquiry concerning one or more situations of concern. | Case ID |
| `SituationOfConcern` | The real, hypothetical or proposed situation that motivates inquiry. | Referent identity or explicit hypothetical identity |
| `SituationRepresentation` | A particular model of a situation, with a specified scope and knowledge state. | Model ID and revision |
| `Context` | Conditions and circumstances relevant to an inquiry or representation. | Context ID and scope |
| `Boundary` | A definition of the extent of a system or inquiry. | Boundary ID and scope |
| `Actor` | An entity capable of acting or bearing responsibility. | Actor identity |
| `Stakeholder` | An actor considered in relation to interests, consequences or authority in a particular case. | Actor reference and stakeholder role |
| `SourceArtifact` | An original information-bearing artifact. | Source identity and version |
| `SourceFragment` | An identifiable portion of a source artifact. | Source version and fragment locator |
| `Interpretation` | A candidate representation of the meaning of a source fragment. | Interpretation ID and source reference |
| `Proposition` | A structured, truth-apt statement with defined scope and qualification. | Proposition identity |
| `Assertion` | A communicative act in which an agent expresses a stance toward a proposition. | Assertion event ID |
| `EvidenceItem` | Information or an observation that may be relevant to evaluating a proposition. | Evidence identity |
| `EvidenceAssessment` | A scoped assessment of an evidence item relative to a proposition or inquiry. | Assessment ID |
| `Argument` | A structured justification connecting premises to a conclusion. | Argument ID |
| `EpistemicAssessment` | An assessment of the justification or evidential standing of a proposition. | Assessment ID |
| `Need` | An underlying concern or desired capability. | Need ID and originating stakeholder/context |
| `Goal` | A desired state or outcome. | Goal ID and owner/context |
| `Objective` | A more specific operational expression of a goal. | Objective ID and target definition |
| `ValuePreference` | A preference that influences evaluation or prioritization. | Preference ID and stakeholder |
| `SuccessCriterion` | A condition used to determine whether an intended outcome has been achieved. | Criterion ID and evaluation context |
| `Requirement` | A normative statement specifying something that must be satisfied. | Requirement ID and authority/source |
| `Constraint` | A restriction on permissible states, decisions or solutions. | Constraint ID and scope |
| `ProblemFormulation` | A candidate explanation and/or definition of what needs investigation, change or decision. | Formulation identity |
| `FormulationRevision` | An immutable version of a problem formulation. | Revision ID and parent reference |
| `CausalModel` | A structured representation of proposed or established causal mechanisms. | Model ID and revision |
| `HypothesisAssignment` | The use of a proposition as a hypothesis in a particular inquiry. | Assignment ID |
| `AssumptionUse` | The provisional adoption of a proposition within a particular reasoning or decision context. | Use ID |
| `KnowledgeGap` | An identified deficiency in the current understanding. | Gap ID and affected context |
| `Question` | A defined request for information or clarification. | Question ID |
| `InquiryPlan` | A proposed method for acquiring or assessing information. | Plan ID and revision |
| `Investigation` | An actual information-gathering or testing activity. | Activity ID |
| `InvestigationResult` | A recorded output of an investigation. | Result ID and source activity |
| `FormulationDecision` | A decision about a candidate formulation. | Decision ID and decision-maker |
| `Authorization` | Permission to perform a defined downstream operation. | Authorization ID and authority |
| `ReadinessAssessment` | An assessment of suitability for a specified next operation. | Assessment ID and evaluation criteria |

Some important corrections have been made here:

- `SituationOfConcern` and `SituationRepresentation` are separate.
- `ProblemFormulation` and `FormulationRevision` are separate.
- `Hypothesis` and `Assumption` are not duplicate kinds of propositions.
- `Question` and `Investigation` are separate.
- `InvestigationResult` is separate from the source evidence used to produce it.

These distinctions should survive implementation.

## 3. The most important semantic distinction: proposition versus its role

Let's formalize this carefully.

A `Proposition` is the content that can be evaluated.

For example:

> The PostgreSQL database is responsible for 70% of request latency.

That proposition can participate in several contexts.

| Context | Role of the proposition |
|---|---|
| User conversation | Assertion made by the user. |
| Investigation A | Hypothesis being tested. |
| Formulation B | Assumption provisionally accepted. |
| Investigation result | Conclusion supported by a particular analysis. |
| Independent investigation | Disputed proposition. |
| Subsequent review | Previously supported proposition now contradicted. |

Therefore, I propose that we do not create independent competing copies of `Claim`, `Fact`, `Assumption`, `Hypothesis` and `Conclusion` as though each were a fundamentally different kind of statement.

Instead, we model:

<box border radius="lg" padding={3} gap={2}>
  **Proposition**

  "PostgreSQL accounts for 70% of request latency."

  <divider color="subtle"/>
  **Its recorded roles and relationships**

  <box background="surface-secondary" radius="md" padding={2}>
    `Assertion` — the user expressed it
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `HypothesisAssignment` — investigation A is testing it
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `AssumptionUse` — formulation B relies on it provisionally
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `Argument` — analysis C derives a conclusion involving it
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `EvidenceAssessment` — trace data supports or challenges it
  </box>
  <divider color="subtle"/>
  **Epistemic assessments**

  Different assessments, by different agents and methods, at different times and within different scopes.
</box>

This avoids a major source of semantic confusion.

An assertion is a communicative event. A hypothesis is an investigative role. An assumption is a contextual use. A conclusion is the result of a reasoning process. A fact is an epistemic characterization of a proposition that is adequately established within a declared scope.

They are related, but they are not synonyms.

## 4. Attribute specifications

We should distinguish three classes of attributes:

- **Identity attributes:** establish which entity we are referring to.
- **Descriptive attributes:** describe its contents or characteristics.
- **Assessment attributes:** describe how someone has evaluated it.

The following definitions establish the minimum attribute contract.

### 4.1 Proposition

<box border radius="lg" padding={3} gap={2}>
  **`Proposition`**

  | Attribute | Type | Requirement |
  |---|---|---|
  | `id` | Identifier | Required |
  | `subject` | Entity reference or structured concept | Required when identifiable |
  | `predicate` | Controlled vocabulary or relation | Required when structured |
  | `object` | Entity reference or value | Required when structured |
  | `content` | Semantic content | Required |
  | `polarity` | Positive / negative | Required |
  | `modality` | Actual / possible / necessary / probable / desired / conditional | Required |
  | `scope` | Scope reference | Required where applicable |
  | `valid_time` | Time interval | Optional, explicit unknown permitted |
  | `conditions` | Structured conditions | Optional |
  | `qualifiers` | Structured qualifications | Optional |
  | `definition_refs` | Concept and measurement definitions | Optional |
  | `source_text_refs` | Source fragments | Required when derived from communication |
</box>

The `content` field preserves meaning even when a proposition cannot yet be converted into a clean subject-predicate-object structure.

This is important: the ontology must not force the NLP system to manufacture precise structure when the input is ambiguous.

### 4.2 Assertion

| Attribute | Type | Requirement |
|---|---|---|
| `id` | Identifier | Required |
| `proposition` | Proposition reference | Required |
| `asserting_actor` | Actor reference | Optional if unknown |
| `communicative_force` | Assert / deny / question / qualify | Required |
| `commitment` | Strong / tentative / hypothetical / unknown | Optional |
| `source_fragment` | SourceFragment reference | Required when communication-derived |
| `asserted_at` | Timestamp | Required when known |

A user's statement is not automatically an accepted proposition. It is an assertion linked to a proposition.

### 4.3 Evidence and assessment

An `EvidenceItem` stores the information. An `EvidenceAssessment` explains how that information bears on a proposition.

| Attribute | EvidenceItem | EvidenceAssessment |
|---|---|---|
| Identity | `id` | `id` |
| Content | Artifact, observation, dataset or result reference | Assessment outcome |
| Origin | Source and provenance | Assessor and method |
| Time | Observation or publication time | Assessment time |
| Scope | What it concerns | Proposition and conditions assessed |
| Method | How information was obtained | How evidential value was judged |
| Limitations | Measurement/source limitations | Relevance, reliability, bias and coverage limitations |
| Integrity | Hash/version where relevant | Assessment version |

The assessment should include:
- Direction: supports, challenges, neutral, or unclear.
- Relevance to the proposition.
- Reliability of the source and method.
- Measurement or sampling limitations.
- Independence from other evidence.
- Whether the evidence is direct or indirect.
- Scope of applicability.

We must not assume two sources constitute independent corroboration just because there are two records. They may reproduce the same underlying source.

### 4.4 Assumption and hypothesis usage

These must be contextual records.

| Field | `AssumptionUse` | `HypothesisAssignment` |
|---|---|---|
| Target | Proposition | Proposition |
| Context | Formulation, argument or investigation | Inquiry or investigation |
| Purpose | Provisionally rely on proposition | Investigate proposition |
| Rationale | Why it is being adopted | Why it is worth testing |
| Consequence if false | Required | Required where material |
| Review trigger | Defined condition or new evidence | Evidence or investigation outcome |
| Lifecycle | Active, withdrawn, superseded | Proposed, testing, supported, rejected, etc. |

One proposition can be an assumption in one formulation and a hypothesis in another.

### 4.5 Formulation

A `ProblemFormulation` should identify:

| Attribute | Requirement |
|---|---|
| `id` | Required |
| `problem_case` | Required |
| `formulation_type` | Required |
| `problem_statement` | Required |
| `target_situation` | Required |
| `scope` | Required |
| `intended_outcome` | Required when known |
| `objectives` | Zero or more |
| `success_criteria` | Zero or more |
| `constraints` | Zero or more |
| `assumption_uses` | Zero or more |
| `hypothesis_assignments` | Zero or more |
| `known_gaps` | Zero or more |
| `limitations` | Zero or more |
| `revision` | Required |
| `lifecycle_status` | Required |

An initially vague formulation may have unknown objectives or an incomplete scope. These should be explicitly marked unresolved, not fabricated to satisfy a schema.

# Part II — Relationship semantics

## 5. Relationship design rules

We need to establish a consistent grammar for all relationships.

A relationship has:

- A subject.
- A predicate.
- An object.
- A declared domain and range.
- A direction.
- A meaning.
- An optional scope and temporal qualification.
- Provenance and epistemic assessment when the relationship is an assertion about the world.

For example:

`Database → contributesTo → API latency`

The direction matters. The reverse relationship does not mean the same thing.

The W3C OWL 2 guidance explicitly emphasizes that relationship direction must be defined unambiguously. It also supports declaring property hierarchies, inverse properties and property characteristics. <Cite refs={["turn424499view1","turn212867view0"]}/>

### 5.1 Three relationship categories

This distinction will govern the entire ontology.

<box border radius="lg" padding={3} gap={2}>
  **Category A — Structural relationships**

  Describe the organization of records or models.

  Examples: `partOf`, `hasRevision`, `containsSource`, `represents`.

  These are normally treated as established facts about the ontology's own records.
  <divider color="subtle"/>
  **Category B — Semantic relationships**

  Describe the meaning or reasoning relationships between concepts.

  Examples: `expresses`, `inferredFrom`, `supports`, `contradicts`, `satisfies`.

  Some are direct structural links; others require a qualified assessment.
  <divider color="subtle"/>
  **Category C — World-model relationships**

  Make claims about the situation being represented.

  Examples: `causes`, `contributesTo`, `dependsOn`, `conflictsWith`, `correlatesWith`.

  These must not automatically become established facts. They require scope, provenance and, where relevant, an epistemic assessment.
</box>

This prevents us from making a subtle but serious mistake: treating a proposed real-world relationship as though it were simply a database relationship.

## 6. Canonical relationship catalogue

The following is the first relationship contract. Cardinalities express the number of related objects permitted per source entity, not how many entities must exist in every incomplete investigation.

### A. Case, situation and context

| Relationship | Domain → Range | Cardinality | Meaning |
|---|---|---:|---|
| `containsSituation` | ProblemCase → SituationOfConcern | 0..* | Case examines a situation. |
| `containsFormulation` | ProblemCase → ProblemFormulation | 0..* | Case contains candidate formulations. |
| `containsSource` | ProblemCase → SourceArtifact | 0..* | Source is part of the case record. |
| `represents` | SituationRepresentation → SituationOfConcern | 1..1 | Representation models a particular situation. |
| `situatedWithin` | SituationRepresentation → Context | 0..* | Representation applies within contexts. |
| `hasBoundary` | SituationRepresentation → Boundary | 0..* | Representation uses a declared boundary. |
| `hasStakeholder` | ProblemCase → Stakeholder | 0..* | Stakeholder is relevant to the case. |
| `playedBy` | Stakeholder → Actor | 1..1 | Identifies the underlying actor. |

### B. Source and semantic interpretation

| Relationship | Domain → Range | Cardinality | Meaning |
|---|---|---:|---|
| `hasFragment` | SourceArtifact → SourceFragment | 0..* | Source contains identifiable fragments. |
| `partOf` | SourceFragment → SourceArtifact | 1..1 | Fragment belongs to a source version. |
| `interprets` | Interpretation → SourceFragment | 1..1 | Interpretation is derived from a fragment. |
| `hasAlternativeInterpretation` | SourceFragment → Interpretation | 0..* | Source can have multiple interpretations. |
| `producesProposition` | Interpretation → Proposition | 0..* | Interpretation produces structured propositions. |
| `expresses` | Assertion → Proposition | 1..1 | Assertion expresses a proposition. |
| `madeBy` | Assertion → Actor | 0..1 | Identifies the asserting agent. |
| `derivedFrom` | Proposition → SourceArtifact / Interpretation / Argument | 0..* | Records the origin or derivation of content. |

### C. Evidence and reasoning

| Relationship | Domain → Range | Cardinality | Meaning |
|---|---|---:|---|
| `evaluatesEvidence` | EvidenceAssessment → EvidenceItem | 1..1 | Identifies the evidence being assessed. |
| `assessesProposition` | EvidenceAssessment → Proposition | 1..1 | Identifies the proposition being evaluated. |
| `assessedWithin` | EvidenceAssessment → Context / Investigation | 1..1 | Defines the assessment context. |
| `hasPremise` | Argument → Proposition | 1..* | Identifies the argument's premises. |
| `hasConclusion` | Argument → Proposition | 1..1 | Identifies its conclusion. |
| `hasWarrant` | Argument → Proposition / Rule | 0..* | Identifies reasoning connecting premises to conclusion. |
| `assesses` | EpistemicAssessment → Proposition | 1..1 | Identifies the proposition being assessed. |
| `supports` | EvidenceAssessment → Proposition | Indirect | A qualified assessment, not an unconditional truth link. |
| `challenges` | EvidenceAssessment → Proposition | Indirect | Evidence challenges a proposition. |
| `assumes` | AssumptionUse → Proposition | 1..1 | Provisionally adopts a proposition. |
| `usedWithin` | AssumptionUse → FormulationRevision / Argument / Investigation | 1..1 | Identifies the context relying on it. |
| `assignsHypothesis` | HypothesisAssignment → Proposition | 1..1 | Assigns a proposition a hypothesis role. |
| `investigatedWithin` | HypothesisAssignment → Investigation / InquiryPlan | 1..1 | Identifies its investigation. |

### D. Intent and requirements

| Relationship | Domain → Range | Cardinality | Meaning |
|---|---|---:|---|
| `motivatedBy` | Goal → Need | 0..* | Goal responds to a need. |
| `heldBy` | Need / Goal / ValuePreference → Stakeholder | 0..* | Identifies relevant stakeholder. |
| `decomposesInto` | Goal → Objective | 0..* | Goal has more specific objectives. |
| `measuredBy` | Objective → SuccessCriterion | 0..* | Defines success assessment. |
| `satisfies` | CandidateIntervention / Outcome → Requirement | Qualified | Claims an outcome meets a requirement. |
| `constrainedBy` | ProblemFormulation / CandidateIntervention → Constraint | 0..* | Identifies applicable constraints. |
| `conflictsWith` | Goal / Requirement / Constraint / ValuePreference → same or compatible class | Qualified | Expresses potential incompatibility or tension. |
| `prioritizedOver` | Goal / Objective / ValuePreference → same class | Qualified | Expresses a priority relationship. |

### E. Formulation and explanation

| Relationship | Domain → Range | Cardinality | Meaning |
|---|---|---:|---|
| `formulates` | ProblemFormulation → SituationOfConcern | 1..* | Identifies what is being formulated. |
| `usesRevision` | ProblemCase → FormulationRevision | 0..* | Records formulation versions. |
| `hasRevision` | ProblemFormulation → FormulationRevision | 1..* once established | Groups revisions of a formulation. |
| `derivedFromRevision` | FormulationRevision → FormulationRevision | 0..* | Records derivation from earlier revisions. |
| `includesObjective` | FormulationRevision → Objective | 0..* | Identifies the intended outcomes. |
| `includesConstraint` | FormulationRevision → Constraint | 0..* | Identifies constraints. |
| `includesAssumption` | FormulationRevision → AssumptionUse | 0..* | Identifies provisional dependencies. |
| `includesHypothesis` | FormulationRevision → HypothesisAssignment | 0..* | Identifies explanatory hypotheses. |
| `hasLimitation` | ProblemFormulation → Proposition / KnowledgeGap | 0..* | Records limitations. |
| `explains` | CausalModel → Observation / Proposition | 0..* | Identifies what the model seeks to explain. |

### F. Inquiry and investigation

| Relationship | Domain → Range | Cardinality | Meaning |
|---|---|---:|---|
| `identifiesGap` | AnalysisActivity → KnowledgeGap | 0..* | Analysis identifies deficiencies. |
| `affects` | KnowledgeGap → Proposition / FormulationRevision / Decision | 1..* | Identifies what a gap affects. |
| `targetsGap` | Question → KnowledgeGap | 1..* | Question addresses one or more gaps. |
| `targetsProposition` | Question → Proposition | 0..* | Question seeks clarification or evaluation. |
| `designedToAddress` | InquiryPlan → KnowledgeGap / Question / HypothesisAssignment | 1..* | Plan identifies its purpose. |
| `executesPlan` | Investigation → InquiryPlan | 0..1 | Connects an execution to its plan, if one exists. |
| `investigates` | Investigation → Proposition / SituationOfConcern / KnowledgeGap | 1..* | Identifies inquiry targets. |
| `usesEvidence` | Investigation → EvidenceItem | 0..* | Identifies information used. |
| `generatesResult` | Investigation → InvestigationResult | 0..* | Records investigation outputs. |
| `producesEvidence` | InvestigationResult → EvidenceItem | 0..* | Connects results to evidence. |

### G. Decisions and governance

| Relationship | Domain → Range | Cardinality | Meaning |
|---|---|---:|---|
| `decidesAbout` | FormulationDecision → FormulationRevision | 1..* | Identifies formulations considered. |
| `decidedBy` | FormulationDecision → Actor | 1..1 | Identifies the responsible decision-maker. |
| `authorizes` | Authorization → FormulationRevision / Investigation / DPSE operation | 1..* | Defines the authorized scope. |
| `issuedBy` | Authorization → Actor | 1..1 | Identifies authority. |
| `assessesReadinessOf` | ReadinessAssessment → FormulationRevision | 1..1 | Evaluates formulation suitability. |
| `readyFor` | ReadinessAssessment → OperationType | 1..1 | Defines the intended next operation. |

This catalogue is deliberately broad. Some relationships are direct and simple; others should be implemented as qualified records with additional attributes.

For example, `supports` is not intended to mean that an evidence item universally proves a proposition. Its actual meaning is conveyed by an `EvidenceAssessment` containing the scope, method and limitations.

## 7. Qualified relationships: when an edge is not enough

Some relations cannot safely be represented as a simple connection between two nodes.

I propose a general mechanism called `RelationshipClaim`.

It represents a relationship that someone or some process asserts about the situation.

| Attribute | Purpose |
|---|---|
| `id` | Stable relationship-claim identity. |
| `subject` | First participant. |
| `predicate` | Proposed relationship type. |
| `object` | Second participant. |
| `scope` | Circumstances where it applies. |
| `conditions` | Required conditions. |
| `mechanism` | Explanation of the relationship, if applicable. |
| `origin` | Source or generating activity. |
| `epistemic_assessment` | Current assessment. |
| `valid_time` | When it applies. |
| `recorded_time` | When DPSE recorded it. |

Example:

<box border radius="lg" padding={3} gap={2}>
  **RelationshipClaim: REL-001**

  <box background="surface-secondary" padding={2} radius="md">
    Database load
  </box>
  <row justify="center">
    <icon name="arrow-down" color="secondary"/>
  </row>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={2}>
    **contributesTo**

    API latency
  </box>
  | Property | Value |
  |---|---|
  | Claim type | Causal hypothesis |
  | Source | Performance investigation |
  | Scope | Peak traffic |
  | Mechanism | Database contention |
  | Assessment | Provisionally supported |
  | Limitation | Concurrent downstream latency not isolated |
</box>

The same model can represent:

- `causes`
- `contributesTo`
- `correlatesWith`
- `dependsOn`
- `conflictsWith`
- `satisfies`
- `contradicts`
- `supports`

Not every one of these should be an ordinary graph property. Where a relationship is disputed, inferred or conditional, its assertion should be independently identifiable and assessable.

### When can relationships be direct?

I suggest the following rule:

| Relationship type | Representation |
|---|---|
| Stable record ownership | Direct relationship |
| Source-fragment membership | Direct relationship |
| Revision lineage | Direct relationship |
| Provenance attribution | Qualified when relevant |
| Evidence support | EvidenceAssessment |
| Causal explanation | RelationshipClaim / CausalModel |
| Requirement conflict | ConflictAssessment |
| Contradiction | ContradictionAssessment |
| Stakeholder disagreement | StakeholderPosition / Assertion records |

This gives us two useful capabilities:

1. Queries can traverse established structural relationships efficiently.
2. The system can inspect the evidence and justification behind contested or inferred relationships.

### Contradictions deserve their own assessment object

A contradiction is not just a generic edge.

I propose:

`ContradictionAssessment`

with:
- `proposition_a`
- `proposition_b`
- `comparison_scope`
- `temporal_scope`
- `semantic_basis`
- `contradiction_type`
- `assessment`
- `supporting_reasoning`

Possible outcomes:

- `genuine`
- `conditional`
- `apparent`
- `resolvable_by_decomposition`
- `caused_by_scope_mismatch`
- `caused_by_definition_mismatch`
- `undetermined`

This prevents DPSE from treating two superficially different statements as logically incompatible when they actually refer to different time periods, definitions or conditions.

## 8. Relationship constraints and formal semantics

We also need to establish how the relations behave.

I propose the following policies:

| Property characteristic | PRT policy |
|---|---|
| Direction | Every relationship has a defined direction and meaning. |
| Inverse | Declare an inverse only when it has an unambiguous meaning. |
| Symmetry | Only declare when both directions genuinely mean the same thing. |
| Transitivity | Never assume it merely because a relationship sounds hierarchical. |
| Reflexivity | Declare only when required by its formal meaning. |
| Irreflexivity | Use only when self-relationships are impossible by definition. |
| Exclusivity | State incompatible classes explicitly when the domain supports that conclusion. |
| Cardinality | Define requirements per entity and lifecycle stage. |
| Temporal applicability | Preserve the scope and applicable period for time-sensitive relationships. |
| Epistemic qualification | Required for relationships that assert uncertain claims about reality. |

For instance, if A depends on B and B depends on C, we cannot automatically assert that A depends on C in exactly the same sense. The dependency may be indirect, conditional or of a different type.

Similarly, `contradicts` should not automatically be symmetric at the record level unless both propositions are being compared under the same formal semantics.

OWL 2 provides formal constructs for classes, properties, class disjointness, equality and property characteristics. But PRT's business-specific validation requirements will need a separate validation layer. SHACL is expressly designed to validate graph structures against conditions such as cardinality, types and required properties. <Cite refs={["turn212867view0","turn424499view1","turn212867view1"]}/>

## 9. Identity policy

This is the final part of the vocabulary specification, and it is extremely important.

We need to distinguish:

- **Identity:** whether two records refer to the same entity.
- **Similarity:** whether two records describe similar entities or concepts.
- **Equivalence:** whether two representations mean the same thing under defined conditions.
- **Derivation:** whether one record was produced from another.
- **Replacement:** whether a later record supersedes an earlier one.

These must not be conflated.

### 9.1 Global identity rules

I propose:

1. Every persistent ontology entity receives a stable, globally unique identifier within the DPSE identity namespace.
2. Identifiers must never depend on display names, descriptions or mutable content.
3. Display names and natural-language descriptions may change without changing entity identity.
4. A semantically material change creates a new version or a new entity, depending on the entity's identity model.
5. Similarity alone never permits automatic identity merging.
6. When entity identity is uncertain, DPSE preserves alternative identity hypotheses instead of silently merging records.
7. Every merge or identity resolution must retain the history of the records involved.

Use opaque IDs or stable URIs. For example:

```text
prty://case/01J...
prty://proposition/01J...
prty://formulation/01J...
prty://revision/01J...
```

The exact URI format is not yet a technology commitment.

### 9.2 Identity rules by entity

| Entity | Identity rule |
|---|---|
| ProblemCase | One continuous inquiry retains its case identity. |
| Actor | Refers to a particular real or declared agent. |
| SourceArtifact | Distinguishes source versions; changed content is a new artifact version. |
| SourceFragment | Identified relative to an exact source version and locator. |
| Proposition | Same meaning, subject, predicate, polarity, modality, scope and material qualifiers. |
| Assertion | Each communicative act has its own identity, even when it repeats an existing proposition. |
| EvidenceItem | Each distinct observation, artifact or result has an identity. |
| EvidenceAssessment | Each assessment has its own identity; reassessing evidence creates a new record. |
| AssumptionUse | Each contextual adoption has its own identity. |
| HypothesisAssignment | Each assignment to an investigation has its own identity. |
| ProblemFormulation | One continuing line of formulation retains its identity across revisions. |
| FormulationRevision | Every immutable snapshot has a distinct identity. |
| KnowledgeGap | A continuing deficiency retains identity until resolved or redefined. |
| Investigation | Each actual execution is a distinct activity, including repeated runs. |
| InvestigationResult | Each result has a distinct identity and provenance. |
| Decision | Each decision event is unique and immutable. |

### 9.3 Proposition identity deserves special treatment

These two statements are not necessarily the same proposition:

- "The application has 200 ms latency."
- "The application had 200 ms latency under peak load on December 1."

The second has explicit temporal and operating scope. The first doesn't.

Likewise:

- "The application may be slow."
- "The application is slow."

One is modal; the other is an assertion about a state.

Proposition identity must therefore incorporate all material semantic qualifiers.

I would not generate proposition IDs by hashing the raw user sentence. Natural-language paraphrases, ambiguity and incomplete context make that unreliable.

Instead:

- Generate a provisional proposition.
- Normalize its semantic structure.
- Preserve its qualifiers and uncertainty.
- Resolve possible identity with existing propositions.
- Establish equivalence only when sufficiently justified.

OWL has equality and inequality constructs, but the decision that two real-world descriptions identify the same thing is still an ontology-engineering and evidence problem. <Cite refs={["turn424499view1","turn212867view0"]}/>

## 10. Additional supporting vocabulary

The relationship specification exposed a few entities that need to be explicitly included in the core. Adding them now avoids hidden dependencies later.

| Entity | Definition |
|---|---|
| `Activity` | An operation performed by an agent or system that uses or generates information or changes something. |
| `AnalysisActivity` | An activity that evaluates or structures information. |
| `InterpretationActivity` | An activity that produces one or more interpretations. |
| `AssessmentActivity` | An activity that evaluates evidence, propositions or readiness. |
| `DecisionActivity` | An activity through which an authorized actor makes a decision. |
| `RelationshipClaim` | An assertion that a particular relationship exists between two entities. |
| `ContradictionAssessment` | An assessment of whether two propositions are genuinely incompatible. |
| `ConflictAssessment` | An assessment of incompatibility or tension between objectives, constraints or preferences. |
| `StakeholderPosition` | A recorded position held or expressed by a stakeholder. |
| `CandidateIntervention` | A proposed action or mechanism intended to change or investigate a situation. |
| `OperationType` | A defined category of downstream operation for which readiness or authorization can be established. |
| `Rule` | A defined reasoning, inference or domain rule used in an argument or formal model. |

These are supporting entities, not additional mandatory stages in PUFE.

---

# Part III — Formal specification decisions

## 11. What is now established?

<badge color="success">Vocabulary and relationship semantics — draft established</badge>

We have made the following architectural decisions.

| Design question | PRT decision |
|---|---|
| Is the problem a document? | No. It is an evolving, relational representation. |
| Is a proposition the same as a claim? | No. An assertion expresses a proposition. |
| Is evidence inherently proof? | No. Evidence requires an assessment relative to a proposition. |
| Is an assumption a fact? | No. It is a contextual use of a proposition. |
| Is a hypothesis a separate kind of truth? | No. It is a proposition assigned an investigative role. |
| Is a conclusion simply a proposition? | No. It is a proposition produced through a reasoning process. |
| Can there be multiple formulations? | Yes, as independent candidate formulations. |
| Are all relationships simple graph edges? | No. Contested and qualified relationships need first-class records. |
| Does an updated formulation overwrite its predecessor? | No. Revisions are immutable. |
| Does missing evidence mean false? | No. Absence of evidence is not automatically evidence of absence. |
| Are similar records identical? | Not necessarily. Identity must be established separately. |
| Is readiness a universal score? | No. It is assessed for a specific next operation. |

### One important implementation observation

When we eventually formalize this in RDF/OWL, we should avoid relying on OWL alone to enforce completeness.

OWL provides formally defined ontology semantics and reasoning over classes and properties. SHACL is designed to validate whether actual graph data conforms to explicit constraints, including cardinality and type restrictions. They are complementary rather than interchangeable. <Cite refs={["turn212867view0","turn212867view1"]}/>

I suggest the eventual implementation use three distinct validation layers:

1. **Ontological consistency:** Are the declared concepts and relationships logically compatible?
2. **Record integrity:** Do individual entities satisfy their required structure?
3. **Epistemic integrity:** Are claims, evidence, assumptions and conclusions being represented with adequate justification and provenance?

The third will require DPSE-specific validation rules beyond ordinary schema checks.

## 12. What is not frozen yet?

I would keep the following open until the next stage:

- Exact lifecycle transition rules for each entity.
- Temporal relationships and propagation rules.
- Whether two records may be merged and under what authority.
- How changes to propositions propagate to dependent arguments and formulations.
- Whether a formulation branch can be reconciled with another branch.
- Detailed cardinality profiles for different problem maturity stages.
- The formal mathematical representation model.

In particular, the cardinalities above are the initial contract, not yet universal implementation constraints. A partially understood problem must be allowed to have incomplete records. We need to distinguish an invalid record from a valid but incomplete one.

---

# 13. Next: lifecycle, temporal semantics and dependency invalidation

I recommend that we now tackle the third specification step.

The central question is:

**How does PRT behave as its understanding changes?**

We need to specify four closely connected systems.

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    **A. Lifecycle state machines**

    Define every legal transition for propositions, hypotheses, assumptions, gaps, investigations, formulations and decisions.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    **B. Temporal semantics**

    Define the difference between when something was true, when it was observed, when DPSE learned it and when a particular assessment was made.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    **C. Dependency and invalidation propagation**

    Determine what must be reconsidered when an assumption, proposition, relationship, evidence assessment or formulation changes.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    **D. Branching and reconciliation**

    Define how competing formulations and independent investigations evolve, converge, remain separate or are rejected.
  </box>
</box>

I want to emphasize C because it is potentially one of DPSE's most important capabilities.

Suppose a solution was selected based on three assumptions. Later, one assumption is disproven.

DPSE should be able to traverse its dependency graph and answer:

- Which conclusions depended on it?
- Which formulations relied on those conclusions?
- Which investigations used those formulations?
- Which decisions are now questionable?
- Which results must be recomputed?
- Which parts remain valid independently?

That is how PRT becomes a living reasoning model rather than a static knowledge graph.

After that, we will build the competency-question suite and run all five domains through the formal ontology. That will give us an actual acceptance test for the theory before we move toward implementation or the Methodology Atlas.

**The vocabulary and relationship model are now our working baseline. The next step is to formalize their behaviour over time.**
