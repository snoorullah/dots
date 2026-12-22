# Turn 9

## USER

proceed with it.

## ASSISTANT

I’ll specify the behavioural layer now: lifecycle state machines, temporal semantics, dependency propagation/invalidation, and branch reconciliation. I’ll also make a key distinction throughout: a new assessment can change what DPSE currently believes without rewriting what it previously believed or what was true at the time.

The key safeguard is now explicit: PRT will not have one universal “status” for a piece of knowledge. A hypothesis can be active, its proposition can be weakly supported, and the related experiment can be authorized—all at once. I’m extending that separation to gaps, investigations, formulations and decisions before defining propagation rules.

The temporal model is now explicit: “what we currently believe about the past” and “what the system believed at that time” will be separately queryable. Next is the most consequential part: when something changes, how DPSE discovers which other conclusions, formulations and decisions actually depend on it—without invalidating everything indiscriminately.

# PRT — Lifecycle, Temporal Semantics and Dependency Management
<text color="secondary" size="sm">Formal ontology specification · Draft v0.3</text>

This is the next layer of the ontology: how it behaves as information changes.

The central design decision is:

**PRT must preserve the history of what it knew, what it believed, why it believed it, and how that understanding changed.**

A proposition can be challenged without being deleted. An assumption can stop being usable without erasing the reasoning that once depended on it. A formulation can be superseded without making its previous revision disappear.

I am treating this as an extension of the ontology we've already established, not a new architecture.

There are three established foundations particularly relevant here:

- Jon Doyle's Truth Maintenance Systems: recording justifications for beliefs so that a reasoning system can revise its beliefs when assumptions are contradicted. <Cite refs={["turn162850view3","turn207839search2"]}/>
- W3C PROV-O: representing entities, activities, agents, derivations, revisions and invalidations. <Cite refs={["turn162850view0","turn195064view1","turn195064view0"]}/>
- Bitemporal data modelling: distinguishing when a fact applies in the represented world from when the system recorded it. <Cite refs={["turn162850view4"]}/>

These provide useful foundations, but the following rules are my proposed DPSE-specific design.

## 1. Separate lifecycle, epistemic status and authorization

Before defining individual state machines, we need an important correction to the earlier model.

These are three independent dimensions.

| Dimension | Question answered | Example |
|---|---|---|
| Lifecycle | What stage is this entity at? | A hypothesis is under investigation. |
| Epistemic assessment | How well is its content justified? | Its proposition is provisionally supported. |
| Authorization | What is the system permitted to do with it? | An operator authorized testing based on it. |

Consider a hypothesis that is provisionally supported.

It might be:
- Still under investigation.
- Supported by current evidence.
- Not sufficiently established for an irreversible intervention.
- Authorized for a further experiment.

There is no contradiction.

The ontology must never use one status field to represent all of these dimensions.

<box border radius="lg" padding={3} gap={2}>
  **Example: one hypothesis, three independent states**

  <grid columns={3} gap={2}>
    <grid-item>
      <text color="secondary" size="xs">Lifecycle</text>
      **Under investigation**
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Epistemic</text>
      **Provisionally supported**
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Authorization</text>
      **Testing permitted**
    </grid-item>
  </grid>
</box>

I propose that all state transitions be recorded as separate events. The current status is a derived view of those events, not the complete historical record.

---

## 2. Lifecycle state machines

### 2.1 Proposition lifecycle

A proposition represents content. It is not inherently true, false, accepted or rejected.

This means propositions should not have a truth lifecycle.

Instead, their content is immutable once established. A material semantic correction creates a new proposition or a new version, with an explicit relationship to the earlier one.

| Operation | Result |
|---|---|
| Proposition created | New proposition identity. |
| Semantic clarification | New proposition version or a more precise proposition. |
| Proposition split | One proposition is decomposed into multiple propositions. |
| Proposition merged | Equivalent propositions are consolidated with identity lineage. |
| Proposition withdrawn | A retraction event is recorded where appropriate. |
| Proposition challenged | A new epistemic assessment is recorded. |
| Proposition contradicted | Contradictory evidence and an assessment are recorded. |

**Important:** A proposition is not destroyed because evidence changes.

For example:

Original proposition:

> PostgreSQL contributes significantly to API latency.

Later evidence demonstrates that it does not contribute significantly.

The proposition remains part of the historical record. Its current assessment changes.

### 2.2 Hypothesis lifecycle

A hypothesis is a proposition assigned an investigative role.

<badge color="info">Proposed state machine</badge>

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> AwaitingInvestigation
    Proposed --> Withdrawn

    AwaitingInvestigation --> UnderInvestigation
    AwaitingInvestigation --> Withdrawn

    UnderInvestigation --> ProvisionallySupported
    UnderInvestigation --> ProvisionallyRejected
    UnderInvestigation --> Inconclusive

    ProvisionallySupported --> UnderInvestigation: Further testing
    ProvisionallySupported --> AcceptedForScope: Scope decision
    ProvisionallySupported --> Withdrawn

    ProvisionallyRejected --> UnderInvestigation: New evidence
    ProvisionallyRejected --> Withdrawn

    Inconclusive --> UnderInvestigation
    Inconclusive --> Withdrawn

    AcceptedForScope --> UnderInvestigation: Reopened
    AcceptedForScope --> Superseded

    Withdrawn --> [*]
    Superseded --> [*]
```

| State | Definition |
|---|---|
| `proposed` | A candidate explanatory or predictive proposition. |
| `awaiting_investigation` | Selected for investigation but not started. |
| `under_investigation` | At least one relevant investigation is active. |
| `provisionally_supported` | Available results support the hypothesis, subject to stated limitations. |
| `provisionally_rejected` | Available results challenge the hypothesis. |
| `inconclusive` | Available evidence does not distinguish the relevant alternatives. |
| `accepted_for_scope` | Explicitly accepted for a defined context or purpose. |
| `withdrawn` | No longer being pursued. |
| `superseded` | Replaced by another hypothesis or a materially revised proposition. |

A hypothesis should be accepted only for an explicit scope.

For example, evidence may support the proposition that database contention is causing latency under peak load. It does not necessarily establish that the database is the primary bottleneck under normal traffic.

### 2.3 Important refinement: hypothesis lifecycle is not hypothesis outcome

The diagram above illustrates the possible progression of a hypothesis, but for the formal specification we should separate its two state dimensions more strictly.

**Hypothesis lifecycle:**

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Queued
    Proposed --> Withdrawn
    Queued --> Active
    Queued --> Withdrawn
    Active --> Paused
    Paused --> Active
    Active --> Completed
    Active --> Withdrawn
    Completed --> Reopened
    Reopened --> Active
    Completed --> Archived
    Withdrawn --> Archived
    Archived --> [*]
```

**Hypothesis assessment outcome**, maintained independently:

- `unassessed`
- `supports`
- `partially_supports`
- `challenges`
- `contradicts`
- `inconclusive`
- `not_testable_with_available_methods`

A completed hypothesis investigation could yield an inconclusive result. A hypothesis could also be reopened after new evidence, even if its previous assessment was strong.

`accepted_for_scope` should be represented as a decision or adoption record, not a truth-status transition.

This is exactly the sort of distinction that Truth Maintenance Systems were designed to preserve: the system records why it maintains a belief and revises that belief when supporting assumptions change. <Cite refs={["turn207839search2","turn162850view3"]}/>

### 2.4 Assumption-use lifecycle

An assumption is a particular use of a proposition in an argument, formulation or investigation.

| State | Meaning |
|---|---|
| `proposed` | Potential assumption, not yet adopted. |
| `active` | Currently being relied upon. |
| `challenged` | Evidence or reasoning calls it into question. |
| `suspended` | Reliance is temporarily disallowed pending review. |
| `withdrawn` | The assumption is no longer being used. |
| `discharged` | Its role is no longer necessary or it has been replaced by established information. |
| `superseded` | Replaced by another assumption-use record. |

A proposition may remain valid as a general statement while a particular assumption-use becomes invalid in a specific formulation.

Example:

- Proposition: "The service supports horizontal scaling."
- Assumption-use in formulation A: "The service can scale sufficiently without architectural changes."

The first may be true while the second is not.

### 2.5 Knowledge-gap lifecycle

```mermaid
stateDiagram-v2
    [*] --> Identified
    Identified --> Triaged
    Triaged --> Planned
    Triaged --> Deferred
    Triaged --> AcceptedUnresolved
    Planned --> UnderInvestigation
    UnderInvestigation --> PartiallyResolved
    UnderInvestigation --> Resolved
    UnderInvestigation --> Unresolvable
    PartiallyResolved --> UnderInvestigation
    PartiallyResolved --> Resolved
    Deferred --> Planned
    AcceptedUnresolved --> Reopened
    Unresolvable --> Reopened
    Resolved --> Reopened
    Reopened --> Triaged
```

| State | Meaning |
|---|---|
| `identified` | A knowledge deficiency has been detected. |
| `triaged` | Its significance and affected entities have been assessed. |
| `planned` | An investigation or resolution approach exists. |
| `under_investigation` | Work is actively addressing the gap. |
| `partially_resolved` | Some uncertainty has been reduced, but the gap remains. |
| `resolved` | The required information has been established for the specified purpose. |
| `deferred` | Work has deliberately been postponed. |
| `accepted_unresolved` | The operator accepts the remaining uncertainty for a defined purpose. |
| `unresolvable` | Available methods cannot resolve it within the defined conditions. |
| `reopened` | New information or circumstances make it unresolved again. |

A gap being `resolved` does not mean the underlying proposition is necessarily true. It means the particular information deficiency has been addressed to the required standard.

### 2.6 Question lifecycle

| State | Meaning |
|---|---|
| `draft` | Question generated but not issued. |
| `ready` | Its target, rationale and answer requirements have been established. |
| `issued` | Question communicated to its intended recipient or system. |
| `partially_answered` | Some requested information received. |
| `answered` | A response has been received. |
| `evaluated` | The answer has been assessed against the target gap. |
| `cancelled` | No longer required. |
| `superseded` | Replaced by a better-defined question. |

An answer is a source of information, not necessarily a resolution of the gap. It may create new propositions, disagreements or investigations.

### 2.7 Investigation lifecycle

The investigation's execution state must be separated from the outcome of its findings.

**Execution state:**

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Planned
    Proposed --> Cancelled
    Planned --> Ready
    Planned --> Cancelled
    Ready --> Running
    Running --> Paused
    Paused --> Running
    Running --> Completed
    Running --> Failed
    Running --> Cancelled
    Failed --> Ready: Retry or revise plan
    Completed --> [*]
    Cancelled --> [*]
```

**Investigation outcome:**

- `not_evaluated`
- `conclusive`
- `partially_conclusive`
- `inconclusive`
- `unexpected_result`
- `methodologically_invalid`
- `no_relevant_finding`

This distinction matters.

A database tracing investigation might execute perfectly but produce an inconclusive result. Another investigation might fail halfway through but still produce a useful measurement.

Neither situation should be misrepresented as a failed hypothesis.

### 2.8 Formulation lifecycle

A candidate formulation needs a lifecycle of its own, independent of readiness and authorization.

| State | Meaning |
|---|---|
| `draft` | Initial construction. |
| `candidate` | Sufficiently structured for consideration. |
| `under_review` | Being evaluated or challenged. |
| `active_for_inquiry` | Currently directing one or more investigations. |
| `superseded` | Replaced by a newer formulation in its lineage. |
| `withdrawn` | Removed from consideration. |
| `archived` | Preserved for historical or reference purposes. |

A formulation being merged is better represented through a `FormulationMergeActivity` and lineage relationships than by treating `merged` as an ordinary lifecycle state.

**Readiness** is evaluated separately.

**Authorization** is a separate decision record.

The result is that a formulation can be active for inquiry, not yet ready for a deployment decision, and still be authorized for further research.

### 2.9 Decisions and authorization

A decision is an event, not a mutable status field.

For example:

- Decision D1 authorizes investigating formulation A.
- Decision D2 later authorizes testing formulation B.
- Decision D3 supersedes D1 for a particular operation.

All three decisions remain in history.

An authorization can have its own lifecycle:

`issued → active → expired / revoked / consumed`

A revocation is a new event with a reason. It does not rewrite the original authorization.

---

## 3. State transition contract

Every transition must be an explicit, auditable event.

I propose the following minimum record:

| Attribute | Purpose |
|---|---|
| `transition_id` | Unique event identity. |
| `target_entity` | Entity whose state is changing. |
| `state_dimension` | Lifecycle, authorization or another defined dimension. |
| `previous_state` | State before the transition. |
| `new_state` | State after the transition. |
| `trigger` | Evidence, decision, activity, time condition or authorized action. |
| `reason` | Explanation for the transition. |
| `performed_by` | Agent or process responsible. |
| `recorded_at` | Time recorded. |
| `scope` | Applicable scope. |
| `related_entities` | Evidence, propositions, decisions or activities involved. |

### Transition rules

1. Only declared transitions are permitted.
2. An invalid transition must produce a validation error, not silently modify the entity.
3. Automated transitions must identify the rule or process that triggered them.
4. Human authorization must identify the responsible actor.
5. A new transition must never erase the previous transition.
6. New evidence may trigger reassessment, but it must not automatically determine a final conclusion without a defined evaluation rule.
7. A transition affecting downstream dependencies must initiate impact analysis.
8. A transition may be reversed only through a new transition, not by deleting history.

SHACL can help validate the structural contract of transition records, although the actual transition logic will require an execution or rules layer. <Cite refs={["turn162850view1","turn195064view6"]}/>

# Part II — Temporal semantics

## 4. Why PRT needs more than timestamps

Consider this sequence:

- A service failure begins at 13:00.
- Monitoring detects it at 13:04.
- The event reaches DPSE at 13:06.
- Investigation identifies the likely cause at 13:40.
- A later review establishes that the failure actually began at 12:57.

A simple `created_at` field cannot accurately represent this history.

We need to know what happened, when it happened, when it was observed, when DPSE learned about it, and when its assessment was made.

This is closely related to bitemporal data modelling. Its two central dimensions are:

- **Valid time:** when information applies in the represented reality.
- **Transaction time:** when information is recorded in the information system.

The 2026 systematic review of bitemporal database research describes these two dimensions and their importance for traceability and historical reconstruction. <Cite refs={["turn162850view4"]}/>

PRT should use that as its foundation, with additional event-specific times where necessary.

## 5. The PRT temporal model

I propose six distinct temporal attributes.

| Temporal attribute | Meaning | Example |
|---|---|---|
| `valid_time` | Period during which a proposition or relationship applies in the modeled world. | Service unavailable between 12:57 and 13:22. |
| `occurred_at` | When an event actually happened. | Deployment began at 12:50. |
| `observed_at` | When a measurement or observation was made. | Monitoring detected high latency at 13:04. |
| `source_time` | When the source asserted, published or recorded the information. | Incident report published at 13:35. |
| `recorded_at` | When DPSE received and persisted the information. | Event ingested at 13:06. |
| `assessed_at` | When an epistemic or other assessment was performed. | Root cause assessed at 13:40. |

These fields are context-dependent. A proposition does not need all six. A measurement, however, normally needs an observation time or an explicitly documented time uncertainty.

### 5.1 Valid time

Valid time describes the period in which something is applicable.

It should support:

- Exact instants.
- Closed intervals.
- Open intervals.
- Approximate periods.
- Unknown start or end.
- Estimated ranges.
- Temporal qualifications.

Example:

```yaml
valid_time:
  start: "2026-12-08T12:57:00+05:30"
  end: "2026-12-08T13:22:00+05:30"
  precision: second
  certainty: estimated
  basis: monitoring_reconstruction
```

The precision and certainty fields are important. DPSE must not turn an approximate incident start into a false claim of second-level certainty.

### 5.2 Transaction time

Transaction time answers:

> What did DPSE have recorded at a particular point in its history?

We need to preserve this independently of valid time.

For example:

| Version | Valid time | Recorded time | Meaning |
|---|---|---|---|
| V1 | Failure began at 13:00 | 13:06 | Initial estimate. |
| V2 | Failure began at 12:57 | 14:15 | Corrected estimate. |

Both records remain accessible.

A historical query can then ask:

- What did DPSE believe at 13:10?
- What does DPSE currently believe about the period around 13:00?
- Which evidence led to the correction?
- What conclusions depended on the earlier estimate?

### 5.3 Bitemporal revision rules

I propose:

1. Recorded history is never destructively overwritten.
2. A correction produces a new transaction-time version or assessment.
3. A correction may change the valid-time interpretation of an earlier period.
4. The earlier recorded understanding remains retrievable.
5. A historical query must specify whether it wants the best current understanding of the past or the information available at that past time.

This gives us two different query modes:

`AS_KNOWN_AT(t)` — reconstruct what DPSE knew at time t.

`CURRENT_UNDERSTANDING_OF(t)` — retrieve the current understanding of the state of the world at time t.

Those are fundamentally different queries.

## 6. Temporal semantics must apply to relationships too

Suppose the ontology contains:

`Database capacity → constrains → throughput`

That relationship may be true under one operating condition and no longer applicable after infrastructure changes.

Therefore, material world-model relationships need temporal and scope qualifications.

The same applies to:

- Causal hypotheses.
- Dependencies.
- Resource constraints.
- Stakeholder authority.
- Organizational policies.
- Requirements.
- Environmental conditions.

We should not allow a relationship created under an earlier context to silently appear universally valid.

### 6.1 Validity versus record status

An entity can be historically valid but no longer applicable.

For example:

A server configuration may be accurate for the previous deployment but obsolete for the current deployment.

That does not mean the historical configuration was false.

We should distinguish:

- `historically_valid`: applicable in an earlier period.
- `currently_valid`: applicable now.
- `expired`: no longer applicable after a defined time.
- `corrected`: its previous temporal interpretation was amended.
- `superseded`: replaced by a newer record for current use.
- `disputed`: its validity is under challenge.

These should not all be treated as the same lifecycle.

### 6.2 Provenance and temporal events

W3C PROV-O already provides useful concepts for modelling generation, usage, revision and invalidation events. Its model connects entities, activities and agents, and allows relationships such as generation and revision to carry additional qualification. <Cite refs={["turn162850view0","turn195064view2","turn195064view1","turn195064view0"]}/>

I recommend using this as an interoperability reference for PRT's provenance and temporal event semantics.

---

## 7. Temporal validity of assessments and decisions

Epistemic assessments themselves also need time.

Suppose evidence available in December supports a hypothesis, but new evidence in January challenges it.

The December assessment should remain intact.

A new January assessment becomes the current assessment.

Similarly, a readiness assessment made for a particular operation cannot automatically be reused after the formulation's objectives, constraints or assumptions change.

I therefore propose that all assessments and decisions have:

- Their own identity.
- Their assessment or decision time.
- Their subject revision.
- Their applicable scope.
- Their evidence and reasoning references.
- Their validity or review conditions, where applicable.

A readiness assessment should reference an exact formulation revision—not merely a formulation's stable identity.

That way, a change in the formulation cannot silently inherit an old readiness result.

# Part III — Dependency and invalidation semantics

## 8. The fundamental dependency model

This is arguably the most important behavioural capability in PRT.

A reasoning system must know not just what it currently concludes, but **why it concludes it and which assumptions, evidence and other conclusions that result depends on.**

Consider:

```mermaid
flowchart TD
    A["Assumption A: Database is primary bottleneck"] --> C["Conclusion C: Database optimization required"]
    B["Evidence B: Database wait times elevated"] --> C
    C --> D["Formulation D: Database performance problem"]
    D --> E["Decision E: Prioritize database work"]
    E --> F["Action F: Database optimization"]
```

Now suppose new evidence contradicts Assumption A.

What should happen?

The system should not simply delete Conclusion C. It should identify that C relied on A, reevaluate whether B independently supports C, and determine which downstream entities require review.

It may turn out that:
- C remains supported by B.
- D remains a viable formulation.
- E needs reconsideration.
- F is still useful, but for a different reason.

Or it may turn out that the entire line of reasoning has collapsed.

DPSE needs to distinguish these possibilities.

## 9. Introduce a first-class justification model

I recommend two new supporting entities:

- `Justification`: a recorded reasoning basis for a proposition or conclusion.
- `SupportSet`: one particular combination of premises and assumptions sufficient to support that conclusion under a defined rule.

Why both?

Because a conclusion can have several independent justifications.

For example:

**Conclusion:** Database saturation contributes materially to application latency.

It may have two different support paths:

<box border radius="lg" padding={3} gap={2}>
  **Conclusion C**

  Database saturation contributes materially to application latency.

  <divider color="subtle"/>
  **Support set 1 — Diagnostic evidence**

  - Observation A: Elevated database wait times.
  - Observation B: Distributed traces show database time dominates requests.
  - Rule: Defined diagnostic inference.
  <badge color="success">Support path 1</badge>
  <divider color="subtle"/>
  **Support set 2 — Controlled experiment**

  - Observation C: Reducing database contention reduces response latency.
  - Observation D: Other relevant variables were held sufficiently stable.
  - Rule: Experimental inference.
  <badge color="success">Support path 2</badge>
</box>

If support set 1 is invalidated, support set 2 may still stand.

This is why a simple dependency chain is insufficient.

### 9.1 AND/OR dependency semantics

We need to represent two kinds of dependency:

**AND dependency:** all required premises must hold for a particular justification to remain usable.

**OR dependency:** multiple independent justification paths can support the same conclusion.

```mermaid
flowchart TD
    C["Conclusion"] 
    A["Premise A"] --> S1["Support set 1"]
    B["Premise B"] --> S1
    D["Premise D"] --> S2["Support set 2"]
    E["Premise E"] --> S2
    S1 --> C
    S2 --> C
```

Here:

- A AND B support C through support set 1.
- D AND E support C through support set 2.
- Either complete support set may be sufficient, subject to the rule governing C.

The representation must preserve the rule and conditions. We cannot assume that any two pieces of evidence automatically constitute a valid logical combination.

This is closely related to Doyle's work on truth maintenance and dependency-directed backtracking. His research describes maintaining recorded justifications, revising beliefs incrementally and identifying the assumptions on which conclusions depend. <Cite refs={["turn162850view3","turn207839search2","turn207839search6"]}/>

### 9.2 Proposed `Justification` entity

| Attribute | Purpose |
|---|---|
| `id` | Stable identity. |
| `conclusion` | Proposition or result being justified. |
| `support_sets` | Alternative combinations of premises. |
| `inference_rule` | Reasoning rule or method employed. |
| `assumptions` | Contextual assumptions used. |
| `scope` | Conditions under which the reasoning applies. |
| `limitations` | Known weaknesses or exclusions. |
| `generated_by` | Agent or activity producing the justification. |
| `validity_assessment` | Current assessment of its applicability. |

### 9.3 New dependency relationship classifications

| Dependency type | Meaning |
|---|---|
| `inferential` | A conclusion was derived from another proposition. |
| `assumption` | An argument relies on a provisional proposition. |
| `evidential` | A conclusion relies on evidence. |
| `data_derivation` | A result was calculated from input data. |
| `parameter` | A model depends on a parameter or estimate. |
| `model_structure` | A result relies on the structure of a model. |
| `scope` | A conclusion applies only under a particular boundary. |
| `normative` | A decision depends on a value, preference or requirement. |
| `temporal` | A result depends on information remaining temporally applicable. |
| `authorization` | An operation depends on a valid permission. |
| `operational` | An execution result depends on a configuration or system state. |

A dependency must also record its importance:

- `required`: the justification cannot stand without it.
- `contributory`: it strengthens or informs the justification.
- `optional`: it was considered but is not essential.
- `alternative`: it belongs to another support path.

This is a proposed PRT vocabulary, not an assertion that the existing TMS literature uses these exact classifications.

---

## 10. The invalidation model

We need to be extremely careful with the word *invalidation*.

Not every change to an input invalidates a conclusion.

A new observation might:
- Support a conclusion further.
- Challenge it.
- Have no bearing on it.
- Change its scope.
- Make its evidence obsolete.
- Require fresh computation without changing its underlying meaning.

Therefore, I propose that PRT classify changes before propagating their consequences.

### 10.1 Invalidation trigger types

| Trigger | Example |
|---|---|
| Proposition challenge | A previously used assumption is contradicted. |
| Evidence correction | A data source is found to contain an error. |
| Evidence withdrawal | A source retracts its results. |
| Scope change | The problem now includes additional systems. |
| Temporal expiry | A previously applicable condition no longer holds. |
| Model revision | A causal or mathematical model changes. |
| Parameter change | A model input is corrected. |
| Definition change | The meaning of a requirement or metric changes. |
| Requirement change | A stakeholder revises the success criteria. |
| Authorization change | An operation is revoked or its authority expires. |
| Identity resolution | Two records previously treated as distinct are found to represent the same entity. |
| Methodology change | The inference or measurement procedure is discovered to be unsuitable. |

Each trigger should produce an explicit `ChangeEvent` or `InvalidationEvent` record.

### 10.2 Impact states

I propose these statuses for dependent entities:

| Status | Meaning |
|---|---|
| `unaffected` | The change does not materially affect this entity. |
| `review_required` | Its supporting basis needs evaluation. |
| `stale` | Its inputs or contextual assumptions are outdated. |
| `invalidated` | Its previous justification is no longer valid. |
| `revalidation_required` | The entity needs fresh testing or assessment. |
| `revalidated` | It has been assessed again and remains usable. |
| `superseded` | A newer entity or revision replaces it. |

These are impact statuses, not replacements for lifecycle or epistemic assessments.

For example, a conclusion can simultaneously be:

- Lifecycle: current.
- Epistemic assessment: provisionally supported.
- Impact status: review required.

The fact that it needs review does not itself establish that it is wrong.

### 10.3 Proposed invalidation procedure

```mermaid
flowchart TD
    A["New change event"] --> B["Classify change"]
    B --> C["Find direct dependencies"]
    C --> D["Evaluate affected justification sets"]
    D --> E{"Any valid support path remains?"}
    E -->|Yes| F["Reassess confidence and scope"]
    E -->|No| G["Invalidate affected justification"]
    F --> H{"Material uncertainty remains?"}
    G --> H
    H -->|Yes| I["Mark review required"]
    H -->|No| J["Revalidate or retain as appropriate"]
    I --> K["Generate investigation tasks"]
    J --> L["Recompute downstream consequences"]
    K --> L
    L --> M["Reassess dependent decisions"]
    M --> N["Record impact and provenance"]
```

The critical part is the justification evaluation.

We must not propagate invalidation indiscriminately through every downstream node.

---

## 11. Invalidation propagation rules

I propose the following rules.

### Rule 1 — A changed premise affects its direct justifications first

If proposition A changes, DPSE finds the support sets and arguments that explicitly use A.

It does not immediately invalidate every formulation and decision that can be reached through an arbitrary graph traversal.

### Rule 2 — Alternative support paths must be preserved

If a conclusion has multiple independently valid support sets, the failure of one does not automatically invalidate the conclusion.

The surviving support sets must be evaluated against their own requirements and limitations.

### Rule 3 — Assumption failure triggers dependency-directed review

If an active assumption becomes contradicted, every justification relying on that assumption becomes a candidate for review.

The system should identify the precise assumption-use record, rather than treating every use of the underlying proposition as invalid.

### Rule 4 — Evidence changes trigger reassessment, not automatic rejection

An evidence source being withdrawn does not automatically establish that the proposition it supported is false.

It means that one source of justification is no longer available.

### Rule 5 — Scope changes must propagate to scope-dependent conclusions

If the problem boundary changes, the system must identify conclusions, measurements and requirements whose applicability depends on the original boundary.

### Rule 6 — Time expiry must not rewrite historical validity

A constraint that expired today may have been perfectly valid yesterday.

Historical conclusions remain valid for the period to which they applied, unless their evidence is separately challenged.

### Rule 7 — Authorization changes affect permitted actions

When authorization is revoked, operations depending on it must be blocked or reviewed.

The underlying factual proposition does not become false merely because an authorization has changed.

### Rule 8 — Decisions require reconsideration, not automatic reversal

A previous decision may need review following an invalidation event.

But DPSE must not silently reverse an external action or pretend that an already executed operation never happened.

An explicit decision-making authority is still required for that.

## 12. Change-impact analysis algorithm

The following is the proposed operational contract for handling any material change.

<list connector="solid" marker="number" gap={2}>
  <list-item>
    **Record the change**

    Store the original change event, source, agent, timestamp, applicable scope and affected entity.
  </list-item>
  <list-item>
    **Classify the change**

    Determine whether it affects content, evidence, epistemic assessment, scope, time, identity, authorization or a formal model.
  </list-item>
  <list-item>
    **Find direct dependents**

    Traverse explicit justification, derivation and dependency relationships.
  </list-item>
  <list-item>
    **Evaluate justification sets**

    Determine whether each affected conclusion still has a complete and valid support path.
  </list-item>
  <list-item>
    **Classify the impact**

    Mark each affected entity as unaffected, review required, stale, invalidated or requiring revalidation.
  </list-item>
  <list-item>
    **Determine required work**

    Recompute deterministic results, reassess semantic judgments, request new evidence or seek operator authorization.
  </list-item>
  <list-item>
    **Propagate material consequences**

    Identify affected formulations, readiness assessments, decisions and downstream operations.
  </list-item>
  <list-item>
    **Record the outcome**

    Store new assessments, revisions, decisions and the complete impact trail.
  </list-item>
</list>

### 12.1 A subtle but important distinction: different graphs have different rules

PRT will contain several kinds of graph.

They must not all use the same propagation algorithm.

| Graph | Purpose | Cycle policy |
|---|---|---|
| Semantic relationship graph | Describes relationships in the situation. | Cycles may be valid. |
| Causal model | Represents causal mechanisms and feedback. | Feedback cycles may be valid. |
| Derivation graph | Records how outputs are produced from prior inputs. | Must be acyclic within a given derivation lineage. |
| Justification graph | Records reasons supporting conclusions. | Must be evaluated using explicit support rules; cycles cannot be treated as independent proof. |
| Formulation lineage graph | Records version and branch history. | Must be acyclic. |
| Investigation workflow graph | Records intended and executed inquiry dependencies. | Cycles require explicit iteration semantics. |

For example, a business system may have a genuine feedback loop:

```mermaid
flowchart LR
    A["Lower service quality"] --> B["Higher customer complaints"]
    B --> C["More support workload"]
    C --> D["Less time for improvement"]
    D --> A
```

That is a legitimate causal model.

But a result cannot derive from itself through a circular chain of justification and thereby become self-supporting.

This distinction prevents the dependency engine from confusing real-world feedback with reasoning circularity.

### 12.2 Deterministic versus cognitive revalidation

Not all affected entities should be reconsidered in the same way.

| Affected item | Appropriate treatment |
|---|---|
| Arithmetic result | Recompute from corrected inputs. |
| Mathematical constraint | Recheck feasibility. |
| Database query result | Re-execute if data or query changes. |
| Structural validation | Run the relevant validator again. |
| LLM-generated hypothesis | Reassess under the revised evidence and context. |
| Causal explanation | Reevaluate assumptions and alternative explanations. |
| Stakeholder preference | Re-engage the stakeholder when necessary. |
| Authorized decision | Notify its authority and request reconsideration. |

This supports DPSE's central separation between deterministic execution and probabilistic interpretation.

### 12.3 Impact propagation must be bounded

A single change can affect hundreds or thousands of dependent entities.

PRT therefore needs:

- A maximum propagation scope per change event.
- Prioritization of affected decisions and formulations.
- Grouped impact reports.
- Deduplication of repeated invalidation tasks.
- A record of dependencies not yet evaluated.
- Explicit escalation when the impact graph is too large or ambiguous.

The system must never mark a result as unaffected merely because it stopped traversing the graph.

An incomplete impact analysis must be represented as incomplete.

---

# Part IV — Branching and reconciliation

## 13. Why branches are necessary

We have already established that one problem situation can have several plausible formulations.

Now we need to specify how those formulations develop independently.

Consider a vague request:

> We need to improve the reliability of our platform.

PUFE might develop three investigation branches:

- Branch A: release engineering and deployment failures.
- Branch B: infrastructure availability and failure recovery.
- Branch C: application architecture and resilience.

All three share the original input and some evidence, but each may require different investigations and assumptions.

The system needs to support that naturally.

## 14. Introduce an explicit InquiryBranch entity

An `InquiryBranch` is an independently maintained line of investigation originating from a particular state of a problem case or another branch.

| Attribute | Purpose |
|---|---|
| `branch_id` | Stable identity. |
| `problem_case_id` | Parent case. |
| `parent_branch_id` | Branch from which it originated, if any. |
| `fork_revision` | Exact state from which it diverged. |
| `branch_purpose` | Why this branch exists. |
| `active_formulations` | Candidate formulations it investigates. |
| `branch_local_assumptions` | Assumptions specific to this line of inquiry. |
| `branch_local_hypotheses` | Hypotheses being investigated. |
| `branch_context` | Any context or scope special to the branch. |
| `lifecycle_status` | Current branch lifecycle. |
| `created_by` | Originating agent or process. |
| `created_at` | Branch creation time. |

Proposed lifecycle:

`created → active → paused → completed`

Alternative outcomes:

- `abandoned`
- `merged`
- `rejected`
- `archived`

Again, a merged branch remains in history. It is not deleted.

### 14.1 What is shared, and what is branch-local?

This is an important identity and isolation rule.

| Information | Shared across branches? |
|---|---|
| Original user input | Yes |
| Source artifacts | Yes |
| Established observations | Yes, with scope preserved |
| Proposition identity | Yes, when semantically identical |
| Evidence assessments | Not automatically; assessments may differ by inquiry context. |
| Hypothesis assignments | Usually branch-specific |
| Assumption-use records | Branch-specific |
| Candidate formulations | Branch-specific |
| Investigation results | Shared if genuinely relevant, with provenance intact |
| Stakeholder decisions | Shared only within their actual authority and scope |

A branch should reuse an existing proposition or source whenever it genuinely refers to the same thing.

But it should not automatically inherit an assessment or conclusion from another branch.

For example, Branch A may consider a database bottleneck hypothesis provisionally supported. Branch B might have evidence showing that the same database is not responsible for the particular reliability issue it investigates.

Those findings may coexist because they concern different outcomes and scopes.

### 14.2 Branch inheritance

A branch should inherit a reference to its base state, not create an entirely new copy of every entity.

I propose:

- The fork point is immutable.
- Shared records remain referenceable.
- Branch-specific changes create new records.
- Branch-specific assessments do not overwrite shared assessments.
- Branch-specific decisions have explicit scope.
- The parent branch remains unchanged by the creation of a child.

This reduces duplication and makes lineage much clearer.

## 15. Branch reconciliation and merging

We need to avoid a common mistake in multi-agent and multi-hypothesis workflows:

**Combining findings does not mean selecting one winning branch.**

Two branches may:
- Reach the same conclusion independently.
- Produce compatible but different findings.
- Contradict one another.
- Reveal different aspects of the same situation.
- Remain genuinely incompatible.
- Discover that they were investigating different problem boundaries all along.

We therefore need several possible reconciliation outcomes.

| Outcome | Meaning |
|---|---|
| `full_merge` | Findings can be integrated into a coherent formulation. |
| `partial_merge` | Some findings are integrated; others remain separate. |
| `convergent` | Branches independently reach sufficiently equivalent conclusions. |
| `complementary` | Branches explain different but compatible parts of the situation. |
| `conflicting` | Material contradictions or incompatible assumptions remain. |
| `unresolved` | There is insufficient evidence to reconcile the branches. |
| `kept_separate` | The branches remain independent because they address different purposes or scopes. |

### 15.1 Merge is an explicit activity

I propose a new entity:

`BranchReconciliation`

It should record:

- Source branches.
- Exact revisions being considered.
- Common starting point.
- Compatible findings.
- Conflicting findings.
- Duplicate or equivalent propositions.
- Differences in scope and assumptions.
- Reconciliation decisions.
- Unresolved issues.
- Resulting formulation revision, if one is produced.
- Responsible agent or authority.

The resulting merged formulation must have a new identity or revision, with links to all parent revisions.

It must not overwrite either branch.

### 15.2 Reconciliation procedure

```mermaid
flowchart TD
    A["Select branches for comparison"] --> B["Align problem boundaries"]
    B --> C["Resolve entity and proposition identity"]
    C --> D["Compare objectives and constraints"]
    D --> E["Compare assumptions and hypotheses"]
    E --> F["Compare evidence and assessments"]
    F --> G["Identify agreements and conflicts"]
    G --> H{"Can findings be integrated?"}
    H -->|Fully| I["Full reconciliation"]
    H -->|Partially| J["Partial reconciliation"]
    H -->|No| K["Preserve separate branches"]
    I --> L["Create new formulation revision"]
    J --> L
    K --> M["Record unresolved differences"]
    L --> N["Trace parent branches and evidence"]
```

### 15.3 Merge validation rules

Before merging, PRT should check:

1. Whether the branches refer to the same underlying situation.
2. Whether their time and system boundaries are compatible.
3. Whether proposition identities have been resolved correctly.
4. Whether their assumptions can coexist.
5. Whether objectives and constraints conflict.
6. Whether evidence is genuinely independent or duplicated.
7. Whether causal explanations are mutually compatible.
8. Whether the resulting formulation preserves unresolved questions.

A merge that cannot satisfy these conditions may still produce a useful integrated report, but it must not claim that all underlying disagreements have been resolved.

### 15.4 Never silently discard a branch

A branch may be deprioritized or rejected as a candidate formulation.

But its investigation history, evidence and reasoning must remain retrievable.

This is especially important when new information later makes a previously rejected explanation relevant again.

---

## 16. Formulation versioning and lineage

We now have three distinct structures:

- `ProblemFormulation`: a continuing candidate formulation.
- `FormulationRevision`: an immutable version of that formulation.
- `InquiryBranch`: an independent investigation path containing one or more formulations and their revisions.

I recommend the following lineage model:

```mermaid
flowchart TD
    A["Problem Case"] --> B["Initial shared state"]
    B --> C["Branch A"]
    B --> D["Branch B"]
    B --> E["Branch C"]

    C --> F["Formulation A / Rev 1"]
    D --> G["Formulation B / Rev 1"]
    E --> H["Formulation C / Rev 1"]

    F --> I["Formulation A / Rev 2"]
    G --> J["Formulation B / Rev 2"]

    I --> K["Reconciliation activity"]
    J --> K

    K --> L["Integrated formulation / Rev 1"]
    H --> M["Preserved independent branch"]
```

### 16.1 Revision rules

Every revision must record:

| Attribute | Description |
|---|---|
| `revision_id` | Unique identity. |
| `formulation_id` | Stable formulation identity. |
| `revision_number` | Sequence within the formulation lineage. |
| `parent_revisions` | One or more source revisions. |
| `branch_id` | Context in which it was created. |
| `change_summary` | Human-readable description of changes. |
| `changed_entities` | Propositions, assumptions, objectives, constraints, etc. |
| `triggering_events` | Evidence, investigations or decisions that caused the revision. |
| `generated_by` | Responsible agent or activity. |
| `created_at` | Creation time. |
| `validation_results` | Structural and semantic validation findings. |

Revision numbers are convenient labels, not identifiers. The stable identity is the revision ID.

### 16.2 What constitutes a new revision?

Create a new revision when a material part of the formulation changes, including:

- Problem statement.
- Scope.
- Objectives.
- Requirements.
- Constraints.
- Assumptions.
- Hypotheses.
- Explanatory model.
- Success criteria.
- Intended downstream purpose.

A purely cosmetic wording change need not create a new formulation revision, although it can create a document or presentation revision.

This requires a definition of material change so that the system does not generate hundreds of meaningless formulation versions.

### 16.3 Multiple-parent revisions

A reconciliation may combine findings from multiple branches.

In this case, the new revision must preserve all parent references.

This gives us a lineage graph that is a directed acyclic graph rather than a simple linear version sequence.

We should never pretend that a merged formulation was derived from just one parent when several contributed.

---

## 17. What happens when a branch is invalidated?

Let's connect branching and dependency management.

Imagine:

- Branch A assumes the database is the primary performance bottleneck.
- Branch B investigates application-level processing.
- Branch C investigates infrastructure capacity.

New evidence disproves Branch A's main assumption.

The system should:

1. Reassess Branch A's dependent justifications.
2. Mark affected conclusions for review.
3. Reconsider the formulation built on those conclusions.
4. Preserve the historical reasoning.
5. Leave Branch B and Branch C untouched unless they share the affected dependencies.
6. Evaluate whether the new evidence is also relevant to those branches.
7. Create a new branch or revision if a materially different investigation is needed.

The shared knowledge graph can therefore evolve without forcing all branches to change together.

This is one of the reasons we need contextual assumption-use and independent epistemic assessments rather than global true/false flags.

---

# Part V — Putting the behavioural model together

## 18. The complete change-management architecture

We can now describe how the different mechanisms interact.

<box border radius="lg" padding={3} gap={2}>
  <title size="lg">PRT behavioural architecture</title>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={3}>
    **Knowledge representation**

    Propositions · Evidence · Assumptions · Hypotheses · Formulations · Constraints
  </box>
  <box align="center">
    <icon name="arrow-down-up" color="secondary" size="lg"/>
  </box>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Lifecycle manager**

        State transitions and entity status
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Temporal manager**

        Valid time, recorded time and historical views
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Justification manager**

        Premises, assumptions and support paths
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Impact manager**

        Dependency traversal and revalidation
      </box>
    </grid-item>
    <grid-item span={2}>
      <box background="surface-secondary" radius="md" padding={2}>
        **Branch and reconciliation manager**

        Forking, independent investigation and controlled integration
      </box>
    </grid-item>
  </grid>
  <box align="center">
    <icon name="arrow-down-up" color="secondary" size="lg"/>
  </box>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={3}>
    **Problem formulation and authorization**

    Readiness assessments · Formulation decisions · Revisions · DPSE hand-off
  </box>
</box>

These are logical responsibilities, not necessarily separate services or deployable components.

The ontology defines what the entities mean. The behavioural rules define how their states and relationships evolve. The eventual implementation may combine several responsibilities.

## 19. Formal invariants for the behavioural ontology

These are the rules I would now add to the PRT specification.

| ID | Invariant |
|---|---|
| PRT-L01 | Lifecycle, epistemic assessment and authorization are independent dimensions. |
| PRT-L02 | Every state transition is recorded with its reason, trigger and responsible agent or process. |
| PRT-L03 | A proposition is not deleted or rewritten merely because its epistemic assessment changes. |
| PRT-L04 | Every assumption-use record identifies its particular reasoning context. |
| PRT-L05 | Investigation execution state and investigation outcome are separate. |
| PRT-T01 | Time-sensitive propositions and relationships must support explicit temporal scope. |
| PRT-T02 | Recorded time and valid time must be distinguishable. |
| PRT-T03 | Historical assessments and decisions remain retrievable. |
| PRT-T04 | Corrections must preserve the previous recorded understanding. |
| PRT-D01 | Material conclusions must have traceable justifications. |
| PRT-D02 | Justifications must identify their required premises and assumptions. |
| PRT-D03 | Alternative support paths must be evaluated independently. |
| PRT-D04 | Evidence changes must trigger reassessment, not automatic rejection. |
| PRT-D05 | Impact propagation must follow typed dependencies, not arbitrary graph reachability. |
| PRT-D06 | An incomplete impact analysis must be explicitly reported as incomplete. |
| PRT-D07 | Previous decisions may be flagged for reconsideration but never silently reversed. |
| PRT-B01 | A branch has an identifiable, immutable fork point. |
| PRT-B02 | Branch-local assumptions and assessments must not overwrite shared records. |
| PRT-B03 | A merge creates a new formulation revision and preserves its parent lineage. |
| PRT-B04 | Unresolved disagreements must survive reconciliation. |
| PRT-B05 | Rejected or abandoned branches remain historically accessible. |
| PRT-V01 | A material formulation change creates a new revision. |
| PRT-V02 | Revision and derivation lineage must be acyclic. |
| PRT-V03 | A readiness assessment applies to a specific formulation revision and intended operation. |

One particularly important qualification: PRT's logical history must be append-preserving, but that does not require us to commit to a particular event-sourcing database architecture. The logical requirement is preservation of historical state and derivation. Implementation remains open.

W3C PROV-O provides a useful standard vocabulary for relating generated entities to activities and agents, including revision and invalidation. Doyle's Truth Maintenance Systems provide the complementary reasoning foundation for maintaining and revising justifications. <Cite refs={["turn162850view0","turn195064view1","turn195064view0","turn162850view3"]}/>

## 20. A complete worked change-impact example

Let's test the behavioural model end to end.

Initial situation:

A company believes database saturation is the main cause of API latency.

<box border radius="lg" padding={3} gap={2}>
  **Initial knowledge state**

  | Record | State |
  |---|---|
  | Proposition P1 | Database saturation causes major latency. |
  | Evidence E1 | Elevated database waits observed. |
  | Evidence E2 | Distributed traces show database time is high. |
  | Assumption A1 | Other relevant services are not the main bottleneck. |
  | Conclusion C1 | Database optimization should be prioritized. |
  | Formulation F1 | Database performance problem. |
  | Decision D1 | Investigate database optimization. |
  <badge color="success">Initially justified</badge>
</box>

Now a new investigation establishes that an external service accounts for most of the observed latency.

<box border radius="lg" padding={3} gap={2}>
  **New information**

  E3: Distributed traces reveal that the external service contributes most of the request latency.

  Assessment of A1: contradicted.

  Assessment of P1: materially challenged within the checkout API scope.
  <badge color="warning">Impact analysis triggered</badge>
</box>

The resulting effects:

| Entity | Required action |
|---|---|
| A1 | Record as challenged or contradicted in its original context. |
| P1 | Create a new epistemic assessment. |
| C1 | Evaluate whether its support paths remain valid. |
| F1 | Mark for formulation review. |
| D1 | Flag for reconsideration. |
| E1 and E2 | Preserve their original measurements and assessments; reassess their significance. |
| Branch B | Remains unchanged unless it depends on A1 or the affected conclusions. |

The new investigation may establish an alternative conclusion:

> External service latency is the primary cause of the checkout API degradation.

This creates a new formulation revision, with its own evidence and reasoning.

We retain the original formulation, decision and investigation history.

The system has learned something without falsifying its own historical record.

That is the behaviour I want PRT to guarantee.

---

# 21. Where PRT stands now

<badge color="success">Behavioural specification — draft v0.3 established</badge>

We have now specified the missing behavioural layer.

| Area | Result |
|---|---|
| Lifecycle state machines | Defined for key entity types |
| Epistemic state separation | Defined |
| Authorization separation | Defined |
| Temporal model | Six temporal attributes and bitemporal semantics |
| Historical reconstruction | Defined |
| Justification model | Introduced |
| AND/OR dependency semantics | Defined |
| Invalidation triggers | Classified |
| Impact propagation | Defined |
| Revalidation | Defined |
| Branch identity and inheritance | Defined |
| Branch reconciliation | Defined |
| Formulation revision lineage | Defined |
| Behavioural invariants | 25 initial rules |

We now have three substantial parts of PRT:

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **PRT v0.1 — Conceptual foundation**
    <badge color="success">Established</badge>
  </row>
  What constitutes a problem and how it should be represented.
  <divider color="subtle"/>
  <row align="center" justify="between">
    **PRT v0.2 — Vocabulary and relationships**
    <badge color="success">Established</badge>
  </row>
  Entities, attributes, relationship semantics and identity.
  <divider color="subtle"/>
  <row align="center" justify="between">
    **PRT v0.3 — Behaviour and evolution**
    <badge color="success">Established</badge>
  </row>
  Lifecycles, temporal semantics, justifications, invalidation and branching.
</box>

These are working specifications, not yet a formally validated or machine-readable ontology.

## 22. The next step: competency questions and ontology acceptance testing

I would now move to the fourth step we originally outlined.

Before implementing the ontology, we should establish a rigorous set of questions that PRT must be able to answer.

This is called *competency-question-driven ontology development*: an ontology is evaluated partly by whether it can represent enough information to answer the questions for which it was designed.

I propose tests in five categories:

1. **Structural questions:** What entities, relationships and boundaries exist?
2. **Epistemic questions:** Which claims are supported, challenged or unknown, and why?
3. **Causal and explanatory questions:** What explains the observed situation, and what alternative explanations remain?
4. **Temporal and dependency questions:** What changed, what depended on it, and what needs revalidation?
5. **Decision and formulation questions:** Which alternative formulations remain viable, and what is authorized for the next operation?

Then we should run the five representative domains—software troubleshooting, product design, organizational strategy, scientific investigation and constrained optimization—against the same question suite.

The decisive test is not whether all five can be stored in the ontology. It is whether DPSE can reason over them without losing domain-specific precision or inventing certainty.

**I consider the right next deliverable to be the PRT Competency Question Catalogue and Acceptance Test Suite.** That will let us challenge the ontology before we freeze its formal structure.
