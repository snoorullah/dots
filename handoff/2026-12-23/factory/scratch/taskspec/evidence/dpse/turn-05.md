# Turn 5

## USER

makes sense, go ahead

## ASSISTANT

I’ll build the theory from the foundations outward: first define what a “problem” is as a representation, then connect intent, evidence, causality, constraints, competing frames, and information-gathering. I’ll distinguish established theory from my proposed DPSE design choices, so we don’t accidentally treat one framework as the whole answer.

# DPSE — Problem Representation Theory (PRT)
<text color="secondary" size="sm">Foundational research synthesis · Conceptual draft v0.1</text>

The first important finding is that **problem formulation is a discipline in its own right**. It is not simply an NLP preprocessing step before problem-solving.

Research across organizational studies, design, systems thinking and operational research supports the need to distinguish recognizing a problem, exploring how it might be framed, and formulating an explanation of what is causing it. A 2024 integrative review by Ananth, Baer and Deichmann identifies these as three distinct activities: problem finding, problem framing and problem formulating. It also finds that framing tends to involve divergent exploration, while formulation involves convergence. <Cite refs={["turn922081view0","turn268172view0"]}/>

That distinction gives us a strong theoretical starting point.

## 1. What is a problem, fundamentally?

I propose that DPSE distinguish four things that are often treated as though they were interchangeable:

| Concept | Meaning |
|---|---|
| **Problem situation** | The real-world situation, system or set of circumstances that someone is concerned about. |
| **Problem representation** | A model of that situation: what is happening, who is affected, what matters, what is known and what might explain it. |
| **Problem formulation** | A particular, reasoned statement of what needs to change, why, for whom and under what conditions. |
| **Problem-solving task** | The specific work authorized to investigate or achieve that change. |

These distinctions matter.

A person can describe a problem situation inaccurately. A problem representation can omit important factors. A formulation can be internally consistent but based on false assumptions. And a perfectly executed task can fail to address the underlying situation.

So the representation must be treated as a **provisional model of reality**, not as reality itself.

This is consistent with research on ill-defined problems: their symptoms may not reveal their underlying causes, their stakeholders may disagree about what the problem is, and their solution criteria may not even be established at the outset. <Cite refs={["turn922081view0","turn368947search72","turn368947search4"]}/>

## 2. The philosophical foundations

One particularly useful finding from the Problem Structuring Methods literature is that problem-structuring approaches can be examined through four philosophical dimensions: ontology, epistemology, axiology and methodology. Smith and Shaw's 2019 literature review uses these four pillars to examine the assumptions underlying different problem-structuring methods. <Cite refs={["turn515497search0","turn515497search2"]}/>

I think DPSE should adopt this as its foundational framework.

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    <title size="lg">Ontology</title>
    **What exists? What is the actual situation?**

    The system, actors, events, conditions, relationships, boundaries and changes that constitute the situation.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">Epistemology</title>
    **What can we know, and how do we know it?**

    Observations, evidence, claims, assumptions, inferences, competing explanations and unknowns.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">Axiology</title>
    **What matters, and to whom?**

    Goals, values, priorities, acceptable consequences, stakeholder interests and trade-offs.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">Methodology</title>
    **How should we investigate and structure the situation?**

    Questions, research, measurements, experiments, analytical methods and formulation procedures.
  </box>
</box>

There is an important implication here: **a problem cannot be adequately represented using facts and goals alone.**

Two people can agree on every observable fact and still disagree about the problem because they value different outcomes. Conversely, they can share the same goal but disagree about what is happening or what is causing it.

DPSE therefore needs to model reality, knowledge and values separately.

## 3. The actual content of a problem representation

The four philosophical pillars describe how DPSE should think. We also need a concrete model of what it should represent.

I would use nine interconnected dimensions.

| Dimension | What DPSE needs to represent |
|---|---|
| **1. Context and boundaries** | Domain, environment, system boundaries, time horizon, scale and external dependencies. |
| **2. Actors and perspectives** | Users, stakeholders, decision-makers, affected parties, their interests and authority. |
| **3. Current reality** | Observations, events, symptoms, measurements, trends and current state. |
| **4. Intent and values** | Needs, desired outcomes, objectives, priorities, preferences and non-goals. |
| **5. Explanatory model** | Causes, mechanisms, relationships, dependencies and competing causal hypotheses. |
| **6. Proposed directions** | Suggested solutions, preferred technologies, existing approaches, previous attempts and alternatives. |
| **7. Boundaries of feasibility** | Hard constraints, soft constraints, resources, capabilities, legal and ethical boundaries. |
| **8. Knowledge and uncertainty** | Evidence, claims, assumptions, inferences, disagreements, unknowns and unverifiable statements. |
| **9. Consequences and risks** | Expected results, unintended effects, trade-offs, externalities, reversibility and second-order consequences. |

These are not nine stages. They are nine aspects of the same representation.

They also shouldn't be treated as independent categories. For instance, a desired outcome belongs to a particular stakeholder, has a time horizon, may conflict with another desired outcome, and depends on assumptions about what is possible.

The model therefore needs to be relational.

### A particularly important distinction: ends versus means

We should be very careful about how DPSE interprets user requests.

| Concept | Example |
|---|---|
| Need | We need to handle substantially more traffic. |
| Desired outcome | The platform should handle ten times today's traffic reliably. |
| Objective | Meet defined throughput and availability targets. |
| Metric | Requests per second, latency, error rate. |
| Acceptance threshold | Minimum throughput and maximum acceptable latency. |
| Constraint | No additional operations staff. |
| Preference | We would prefer open-source technologies. |
| Proposed means | Adopt Kubernetes. |

A proposed means must not automatically become a requirement.

ISO/IEC/IEEE 29148 defines requirements engineering as encompassing discovery, elicitation, development, analysis, verification, validation, communication, documentation and management of requirements. Its definition of a requirement connects a need with associated constraints and conditions. This is a useful foundation, although DPSE must operate before requirements have necessarily been established. <Cite refs={["turn368947search0","turn381732view3"]}/>

The distinction between an objective and its measurement also matters. A metric is often only a proxy for the actual value being pursued. Optimizing the proxy can produce a worse real-world outcome.

## 4. Problem discovery, framing and formulation

The research suggests that we should not combine these into one operation.

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    <badge color="info">Activity 1 · Discovery</badge>
    **Problem finding**

    Recognize that something may be wrong, missing, undesirable or worth pursuing.

    Example: Deployment failures are increasing.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box gap={1}>
    <badge color="info">Activity 2 · Divergence</badge>
    **Problem framing**

    Explore different views of the situation. Identify additional symptoms, perspectives, boundaries and potential interpretations.

    Example: Is this a deployment problem, an architecture problem, an operational problem or a capacity problem?
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box gap={1}>
    <badge color="info">Activity 3 · Convergence</badge>
    **Problem formulating**

    Develop and compare explanations that account for the observations. Establish which formulations are sufficiently supported to guide action.

    Example: Release instability is primarily caused by an inconsistent deployment process, while capacity is a separate architectural concern.
  </box>
</box>

Ananth and colleagues' review is especially relevant here because it warns against simply choosing one frame and assuming the causes will become obvious. Reducing the number of frames too early can discard important information. Formulation needs to account for the underlying causes, not merely combine or select surface descriptions. <Cite refs={["turn268172view0","turn340828view3"]}/>

**My DPSE design proposal:** maintain multiple candidate frames and explanations until there is a defensible reason to prioritize or eliminate them.

For example:

```mermaid
flowchart TD
    A["Problem situation"] --> B["Identify symptoms and concerns"]
    B --> C["Generate alternative frames"]
    C --> D["Build competing explanatory models"]
    D --> E["Gather evidence and challenge assumptions"]
    E --> F{"Which formulations remain viable?"}
    F -->|"Several"| G["Retain multiple formulations"]
    F -->|"Sufficient basis to converge"| H["Prioritize or integrate formulations"]
    G --> E
    H --> I["Proposed problem formulation"]
    I --> J["Operator review"]
```

This isn't merely a technique for complex organizational problems. It is a general safeguard against treating the first interpretation as the correct one.

### The problem and solution can co-evolve

There is another subtle finding worth preserving.

Problem representation does not always have to be completed before any solution exploration begins. Research describes both:

- **Deliberate formulation:** understand and represent the problem before developing solutions.
- **Emergent formulation:** develop an initial representation and refine it through experiments, prototypes and interactions with candidate solutions.

For novel problems, some required knowledge may not exist until an initial experiment is conducted. A prototype might reveal user preferences that the user could not previously articulate. The research suggests deliberate approaches can reduce misformulation risks, while emergent approaches can be useful when information is inaccessible or doesn't yet exist. <Cite refs={["turn340828view1","turn340828view0"]}/>

This leads to an important DPSE principle:

**PUFE should establish an appropriate initial understanding, not demand perfect understanding before allowing exploration.**

It should select between deliberate, emergent or hybrid inquiry according to uncertainty, stakes, reversibility and information availability.

## 5. Represent knowledge without confusing it with truth

This is probably one of the most important technical foundations for PUFE.

A natural-language statement is not a fact just because it is confidently expressed.

Consider:

> Our application is slow because PostgreSQL is poorly optimized.

There are several distinct propositions hiding here:

| Component | Classification |
|---|---|
| The application is slow. | Claim about observed performance. |
| PostgreSQL is responsible. | Causal hypothesis. |
| PostgreSQL is poorly optimized. | Interpretation of the database configuration or behaviour. |
| Optimizing PostgreSQL will fix the problem. | Prediction about an intervention. |

These statements require different types of evidence.

A useful model comes from Stephen Toulmin's argumentation framework. It distinguishes:

- **Claim:** what is being asserted.
- **Grounds:** the evidence supporting it.
- **Warrant:** the reasoning connecting the evidence to the claim.
- **Backing:** support for that reasoning.
- **Qualifier:** the degree or conditions under which the claim holds.
- **Rebuttal:** circumstances that could invalidate it.

This is particularly useful for making hidden assumptions visible. <Cite refs={["turn325357search0","turn325357search1"]}/>

### Proposed atomic knowledge model

Every meaningful statement extracted by PUFE should become a traceable knowledge object.

<box border radius="lg" padding={3} gap={2}>
  **Knowledge object**

  | Field | Purpose |
  |---|---|
  | Identity | Stable identifier. |
  | Proposition | The exact claim or statement. |
  | Classification | Observation, causal claim, goal, prediction, preference, requirement, etc. |
  | Origin | Speaker, document, source or system. |
  | Source location | Original text span, document passage or data record. |
  | Scope | Applicable population, system, circumstances and time period. |
  | Epistemic status | Asserted, supported, verified, disputed, contradicted, inferred, assumed or unknown. |
  | Evidence | Sources and observations that support or challenge it. |
  | Reasoning | Warrant, assumptions and derivation. |
  | Qualification | Conditions and limitations. |
  | Relationships | Dependencies, contradictions and implications. |
  | History | Status changes, revisions and their justification. |
</box>

The classifications and epistemic statuses above are a proposed DPSE vocabulary, not an existing universal standard.

I would also avoid a simplistic `fact: true/false` field. A statement could be supported by evidence, contradicted by other evidence, or verified only within a particular scope. The system needs to preserve those distinctions.

### Provenance must be a first-class feature

The W3C PROV data model is a useful technical reference. It models entities, activities, agents, derivations and relationships that establish how information came into existence. It is specifically designed to support assessments of the quality, reliability and trustworthiness of information. <Cite refs={["turn922081view3","turn268172view5","turn268172view6"]}/>

For DPSE, this means we should be able to answer:

- Who originally asserted this?
- Where did the statement come from?
- Was it observed, measured, researched or inferred?
- Which evidence supports it?
- Which assumptions were used?
- Which later conclusions depend on it?
- What downstream results need reconsideration if it changes?

A conclusion without a traceable derivation should be treated very differently from one supported by an auditable evidence chain.

## 6. Causal reasoning: distinguish symptoms from causes

Another foundational rule:

**An observed problem is not necessarily an explanation of that problem.**

We should represent at least four different things:

1. **Symptom:** an observed undesirable condition.
2. **Association:** two conditions appear or change together.
3. **Causal hypothesis:** one condition may produce or influence another.
4. **Intervention hypothesis:** changing a particular factor is expected to change the outcome.

For example:

```mermaid
flowchart TD
    A["Deployment failures"] --> B["Observed symptom"]
    C["Configuration drift"] --> D["Possible cause"]
    E["Inconsistent release procedures"] --> D
    D --> A
    F["Database bottleneck"] --> G["Separate performance symptom"]
```

This graph represents hypotheses, not established causal facts. They must be tested.

Causal inference research makes an important distinction between observing an association and determining what would happen if a specific factor were changed. A well-defined causal inquiry needs to specify the intervention and the outcome, and its conclusions depend on assumptions about the data and circumstances. <Cite refs={["turn515497search6","turn515497search9"]}/>

For DPSE, I would therefore represent causal relationships separately from ordinary relationships.

A causal edge should carry information about:

- Whether it is observed or hypothesized.
- The mechanism proposed.
- The conditions under which it is expected to apply.
- Supporting and contradictory evidence.
- Possible confounders or alternative explanations.
- What observation or experiment could distinguish competing explanations.

We should also avoid assuming that every problem has one root cause. Many situations have several interacting causes, feedback loops and contributing conditions.

Five Whys, causal graphs, systems analysis and experiments can eventually become available methods. But the representation must remain method-independent.

## 7. A problem may have several legitimate perspectives

This deserves its own place in the model.

The person describing a problem is not necessarily:
- The person who owns the problem.
- The person authorized to decide what happens.
- The person who experiences its consequences.
- The person who implements the solution.
- The person who has the best information about it.

For organizational and societal problems, these can be different people or groups.

Imagine a company trying to reduce customer-support costs:

| Stakeholder | What they might consider the problem |
|---|---|
| Finance | Support expenditure is too high. |
| Customers | Resolution times are too long. |
| Support staff | Workload is unsustainable. |
| Management | The support model cannot scale. |
| Engineering | Product defects are generating unnecessary tickets. |

All five perspectives may be valid. They may also have genuinely conflicting objectives.

Problem Structuring Methods exist partly because traditional optimization approaches often assume a sufficiently well-defined problem, while real situations can involve competing interpretations and stakeholder views. Their purpose includes making those perspectives explicit and supporting a structured process of exploration and negotiation. <Cite refs={["turn368947search72","turn368947search73","turn368947search7"]}/>

### What DPSE should distinguish

For each stakeholder, I would maintain separate representations of:

- **Position:** What they say should happen.
- **Interest:** What outcome or concern motivates that position.
- **Values:** What they regard as important.
- **Knowledge:** What information they possess.
- **Authority:** What decisions they can make.
- **Exposure:** Which consequences they experience.
- **Constraints:** What limits their choices.

These should not be collapsed into one generic stakeholder profile.

A disagreement about facts requires an evidence process. A disagreement about priorities requires a value or decision process. A disagreement about authority requires governance or negotiation.

Research cannot necessarily resolve a genuine value conflict. More data may clarify its consequences, but someone still has to make or authorize the trade-off.

**Design implication:** PUFE must be capable of representing unresolved stakeholder disagreements rather than automatically manufacturing consensus.

## 8. Problem boundaries and problem classes

A problem's boundaries can fundamentally change its formulation.

Consider "reduce application latency."

Does the scope cover:
- One API endpoint or the entire application?
- Server-side processing or the user's complete experience?
- Normal traffic or peak traffic?
- One geographic region or all users?
- Short-term performance or long-term cost and maintainability?

Different boundaries can lead to different explanations and different solutions.

Therefore, a boundary should be explicit and versioned.

A proposed boundary model:

```yaml
problem_boundary:
  domain: application_performance
  system_scope: null
  included_entities: []
  excluded_entities: []
  affected_population: []
  geographic_scope: null
  time_horizon: null
  external_dependencies: []
  exclusions_rationale: []
  boundary_owner: null
```

The important part is not the YAML. It is that the system records what has been included, what has been excluded, and why.

### Don't classify problems using one simple label

I would avoid treating "well-defined", "ill-defined" and "wicked" as three mutually exclusive categories. A situation may have clearly measurable technical components alongside poorly understood human or organizational components.

Instead, assess several dimensions independently:

| Dimension | Possible states |
|---|---|
| Goal clarity | Clear → partially clear → ambiguous |
| Causal understanding | Established → partial → unknown → disputed |
| Solution knowledge | Known → uncertain → unexplored |
| Stakeholder agreement | Aligned → divergent → conflicting |
| Evidence availability | Abundant → incomplete → inaccessible |
| Environmental stability | Stable → changing → highly dynamic |
| Reversibility | Reversible → costly to reverse → irreversible |

This gives DPSE a problem-structure profile rather than a potentially misleading single category.

It also helps determine how much PUFE work is justified.

## 9. How should PUFE decide what to investigate next?

This is where the theory becomes operational.

It is impossible to investigate every possible unknown. There are limits on time, information, resources and access to stakeholders.

PUFE must decide which piece of information is worth pursuing next.

The decision-theoretic concept of **Value of Information (VOI)** provides a strong foundation. The expected value of an inquiry should be compared with its cost. Chater, Crocker and Pickering's work on rational inquiry describes this as choosing information-gathering activities based on their expected informational value and the costs of obtaining them. <Cite refs={["turn922081view5","turn325357search73"]}/>

For PUFE, I would extend that idea:

<box border radius="lg" padding={3} gap={2}>
  **Value of an investigation**

  An investigation is valuable when its potential result could materially improve the problem representation or change a subsequent decision.

  \[
  \text{Net VOI}
  =
  \text{Expected decision improvement}
  -
  \text{Investigation cost}
  \]

  <text color="secondary" size="xs">Conceptual expression; a numerical calculation requires defensible outcome probabilities, utilities and costs.</text>
</box>

This is different from simply asking which question reduces the most uncertainty.

For example, discovering the precise version of a database might remove some uncertainty. But establishing whether the database is actually responsible for the observed latency could fundamentally change the entire problem formulation.

The second investigation is potentially more valuable.

### Types of inquiry PUFE can initiate

| Inquiry type | What it resolves |
|---|---|
| Semantic clarification | What did the user mean? |
| Intent elicitation | What outcome actually matters? |
| Factual verification | Is this claim supported? |
| Causal investigation | What is producing the observed condition? |
| Boundary investigation | What else belongs in the situation? |
| Stakeholder inquiry | Whose interests or perspectives are missing? |
| Alternative exploration | Could this be formulated differently? |
| Experimental inquiry | What can we learn by trying something? |

The system should generate questions from identified gaps, not from a generic questionnaire.

A question should have a reason for existing:

- Which uncertainty does it address?
- Which formulation or decision might change?
- Why can't the answer be established from available evidence?
- What happens if it remains unanswered?

And sometimes the best next action is not asking the user anything. It may be researching a claim, inspecting existing data, running an experiment or comparing alternative explanations.

## 10. The core representation should be a graph, not just a document

This is my strongest architectural recommendation.

A conventional problem dossier is useful for human communication, but it shouldn't be the fundamental storage model.

I would make the underlying representation a **typed, provenance-aware knowledge graph**, with documents and reports generated as different views of that graph.

<box border radius="lg" padding={3} gap={2}>
  **Example of the graph's conceptual structure**

  <box background="rgba(59,130,246,0.08)" radius="md" padding={2}>
    **Problem situation**

    Context, boundaries and temporal scope
  </box>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Stakeholders**

        Interests, authority, values
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Observations**

        Symptoms, measurements, claims
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Objectives**

        Desired states, priorities, criteria
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Constraints**

        Resources, boundaries, dependencies
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Hypotheses**

        Explanations, assumptions, causal links
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2}>
        **Interventions**

        Existing approaches and candidate actions
      </box>
    </grid-item>
  </grid>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={2}>
    **Evidence and provenance — cross-cutting**

    Sources, derivations, verification, disagreements, revisions and unresolved questions.
  </box>
  <box background="rgba(245,158,11,0.08)" radius="md" padding={2}>
    **Competing problem formulations**

    Multiple views over the same underlying situation, each with its assumptions, evidence, limitations and status.
  </box>
</box>

The graph should support relationships such as:

`supports`, `contradicts`, `derived_from`, `causes`, `contributes_to`, `depends_on`, `constrains`, `benefits`, `harms`, `measures`, `proposes`, `belongs_to` and `excludes`.

These are proposed relation types, not a fixed universal ontology.

One particularly important rule: competing formulations should share the evidence and context they reference, rather than creating separate isolated copies of the entire problem.

That allows new evidence to update multiple hypotheses, reveal inconsistencies and identify which downstream conclusions have been affected.

### The representation needs multiple views

The same underlying graph should be capable of generating:

- A natural-language summary.
- A stakeholder map.
- A claim and evidence register.
- An assumption and contradiction graph.
- A causal hypothesis map.
- An objective and constraint model.
- A gap and investigation register.
- A comparison of alternative formulations.
- A decision-ready problem dossier.

This separates the system's internal representation from the way an operator wants to inspect it.

## 11. What happens when the user doesn't know what they want?

This is a particularly interesting PUFE problem.

The system cannot assume that every user has a clear, stable and internally consistent goal waiting to be extracted from their language.

There are at least four situations:

| Intent condition | What it means | Appropriate response |
|---|---|---|
| Articulated | The user knows the desired outcome. | Capture it and validate its meaning. |
| Partially articulated | The user knows some outcomes but not their priorities or trade-offs. | Explore priorities and success criteria. |
| Unsettled | The user knows something needs to change but cannot describe the desired outcome. | Explore scenarios, alternatives and possibilities. |
| Conflicted | The user wants outcomes that may be incompatible. | Surface the conflict and help establish priorities. |

There is also a fifth possibility: the user knows the immediate outcome but hasn't considered its broader implications.

For example, someone might want to reduce operating costs without realizing that their proposed approach could increase operational risk.

PUFE should not pretend to know what the user secretly wants. It should distinguish:

- What the user explicitly said.
- What the system thinks the user might want.
- What the user has subsequently confirmed.
- What remains unresolved.

An inferred motivation must always remain an inference.

### A useful way to elicit unclear preferences

Rather than repeatedly asking someone to describe their goals, PUFE can use:

- Contrasting scenarios.
- Concrete examples.
- Trade-off comparisons.
- Boundary cases.
- Alternative formulations.
- Small prototypes or experiments.

For example, asking someone whether they value lower costs or greater reliability may produce an abstract answer. Showing two concrete operating scenarios with different consequences may reveal a more meaningful preference.

This connects directly to the emergent problem-formulation research: interacting with candidate solutions can reveal preferences and information that were not previously available. <Cite refs={["turn340828view0","turn340828view1"]}/>

**Important design principle:** discovering intent is an interactive process, not just an extraction task.

## 12. A worked example: the Kubernetes request

Let's put the complete model together.

Suppose the user says:

> Our deployments are unreliable. We're expecting ten times the traffic, and I think we need Kubernetes. We can't hire additional operations engineers.

PUFE should not immediately produce a Kubernetes implementation plan.

It should construct something like this:

<box border radius="lg" padding={3} gap={3}>
  **Original input**

  Preserve the exact statement and its source.

  <divider color="subtle"/>
  **Extracted elements**

  | Element | Initial interpretation |
  |---|---|
  | Deployments are unreliable | Observed-state claim; evidence required. |
  | Traffic will grow 10× | Forecast; timeframe and basis unknown. |
  | Need Kubernetes | Proposed intervention. |
  | Cannot hire more operations engineers | Stated resource constraint; scope needs confirmation. |

  <divider color="subtle"/>
  **Implicit assumptions**

  - Kubernetes will improve deployment reliability.
  - Kubernetes will solve the relevant capacity problem.
  - The current infrastructure cannot accommodate the growth.
  - Introducing Kubernetes will not create an unacceptable operational burden.

  <divider color="subtle"/>
  **Potential underlying objectives**

  - Improve release reliability.
  - Accommodate future traffic.
  - Limit operational workload.
  - Avoid increasing staffing requirements.

  <divider color="subtle"/>
  **Candidate problem formulations**

  **A. Release engineering:** The deployment process does not provide sufficiently reliable releases.

  **B. Scalability:** The existing application or infrastructure architecture cannot meet projected demand.

  **C. Operational efficiency:** The current deployment and infrastructure model requires too much manual intervention.

  **D. Platform strategy:** The organization needs a scalable, maintainable platform with a manageable operational burden.
</box>

Notice that these are not mutually exclusive. There may be multiple real problems that need separate but coordinated treatment.

### What PUFE should investigate

| Gap | Why it matters |
|---|---|
| What does deployment unreliability mean? | Establish the actual failure modes and severity. |
| What is the current deployment architecture? | Identify the system being investigated. |
| What is causing release failures? | Distinguish process, configuration and infrastructure issues. |
| What does 10× traffic mean in measurable terms? | Establish realistic capacity requirements. |
| Which component is currently the bottleneck? | Avoid solving the wrong scalability problem. |
| What is the existing operations workload? | Establish the baseline for the staffing constraint. |
| Is Kubernetes mandatory or preferred? | Distinguish an actual constraint from a proposed means. |

PUFE would then produce an evidence-backed set of formulations, state the unresolved assumptions, and identify which investigations are most likely to change the eventual decision.

The downstream DPSE can work on more than one formulation if the situation warrants it.

This example illustrates why the upstream engine is valuable: it prevents the first proposed solution from dictating the entire direction of the system.

## 13. When is a problem sufficiently understood?

I would revise the earlier idea of a single problem maturity ladder.

A problem can have excellent factual evidence but poorly articulated objectives. Another can have clear goals but insufficient knowledge of the causes.

Those are different forms of incompleteness.

Instead, PUFE should maintain a **formulation readiness profile** across several dimensions:

| Dimension | Readiness question |
|---|---|
| Intent | Is the desired outcome sufficiently understood and authorized? |
| Context | Is the relevant situation and its boundaries sufficiently represented? |
| Stakeholders | Are materially affected perspectives identified? |
| Objectives | Are outcomes and success criteria sufficiently clear? |
| Constraints | Are actual constraints distinguished from preferences? |
| Evidence | Are important claims supported or explicitly qualified? |
| Causality | Are causal explanations distinguished from observations? |
| Alternatives | Have credible alternative formulations been considered? |
| Uncertainty | Are material unknowns and assumptions visible? |
| Consequences | Are significant risks and trade-offs understood? |
| Traceability | Can each important conclusion be traced to its origin and reasoning? |

No universal numerical score should decide this.

A readiness decision should be appropriate to the intended downstream operation.

<box border radius="lg" padding={3} gap={3}>
  <row align="center" gap={2}>
    <badge color="danger">Blocked</badge>
    **Insufficient basis to proceed**
  </row>
  A critical ambiguity, conflict or missing piece of information prevents responsible progression.

  <divider color="subtle"/>
  <row align="center" gap={2}>
    <badge color="warning">Conditional</badge>
    **Proceed with explicit qualifications**
  </row>
  Work can continue, but specified assumptions, risks or unresolved questions must remain visible.

  <divider color="subtle"/>
  <row align="center" gap={2}>
    <badge color="success">Ready</badge>
    **Sufficiently formulated for the next operation**
  </row>
  The operator has an adequately supported formulation and has authorized the specified next step.
</box>

For example, a problem might be ready for further investigation but not ready for an irreversible infrastructure migration.

That distinction is critical.

The gate should answer:

**Ready for what, under which assumptions, and with what remaining uncertainty?**

It should not claim that the problem is completely understood.

## 14. The resulting PUFE architecture

Bringing these foundations together, I propose the following conceptual architecture.

```mermaid
flowchart TD
    A["Natural-language input and context"] --> B["Semantic interpretation"]
    B --> C["Typed knowledge graph"]
    C --> D["Context and boundary analysis"]
    C --> E["Intent and stakeholder analysis"]
    C --> F["Evidence and epistemic analysis"]
    C --> G["Assumption and causal analysis"]

    D --> H["Problem finding"]
    E --> H
    F --> H
    G --> H

    H --> I["Problem framing: generate alternatives"]
    I --> J["Competing problem hypotheses"]
    J --> K["Gap and inquiry planning"]
    K --> L["Research, questions, observations, experiments"]
    L --> C

    J --> M["Problem formulating"]
    M --> N["Candidate formulations"]
    N --> O["Readiness and authorization gate"]

    O -->|Blocked| K
    O -->|Conditional| P["Qualified problem dossier"]
    O -->|Ready| P

    P --> Q["DPSE Problem Intelligence"]
    Q --> R["Solution discovery and validation"]
    R -->|"New evidence or failed assumptions"| C
```

The architecture has three important characteristics.

**First: the knowledge representation persists.** New discoveries update the graph; they don't require starting the entire process again.

**Second: multiple formulations remain possible.** The system can compare, combine, prioritize or reject them without losing their history.

**Third: problem understanding continues downstream.** When a proposed solution reveals that an assumption was incorrect, the information returns to PUFE.

This is consistent with the research on problem–solution co-evolution: problem representations and solution development can inform and modify one another. <Cite refs={["turn340828view0","turn340828view2"]}/>

## 15. Fundamental design principles for PRT

I would establish the following as foundational invariants of DPSE:

1. **Preserve the source:** Never lose the original user input or its context.
2. **Separate assertion from evidence:** A statement is not established truth merely because it was asserted.
3. **Separate ends from means:** A proposed solution is not automatically a requirement.
4. **Preserve multiple interpretations:** Do not prematurely commit to a single formulation.
5. **Represent stakeholder perspectives:** Do not assume that one person's interests represent everyone affected.
6. **Expose reasoning:** Record the assumptions and evidence connecting observations to conclusions.
7. **Make uncertainty explicit:** Never manufacture completeness or certainty.
8. **Investigate proportionately:** The depth of inquiry should reflect uncertainty, consequences, reversibility and cost.
9. **Never silently reframe:** Significant changes to the problem formulation must remain visible and subject to authorization.
10. **Allow continuous revision:** New evidence from any DPSE stage can reopen the formulation.

One final qualification: DPSE cannot guarantee that it will discover every hidden issue or unknown unknown. What it can do is systematically search for missing perspectives, untested assumptions, alternative explanations and boundary omissions, while recording how much of the situation has actually been examined.

---

## 16. Where I think we have arrived

<badge color="success">Foundational direction established</badge>

We now have a defensible conceptual basis for a subsystem called **Problem Representation Theory (PRT)** within PUFE.

The distinction is:

- **PRT:** Defines what constitutes a problem representation and how it should be structured.
- **PUFE:** Uses that theory to interpret, investigate, challenge and formulate problems.
- **DPSE:** Takes authorized formulations and performs systematic solution discovery, validation and decision analysis.

We have also identified several research foundations rather than inventing an entirely new discipline: problem structuring methods, systems thinking, epistemology, requirements engineering, argumentation theory, causal inference, provenance and decision theory.

### What I recommend doing next

Before building the Methodology Atlas, we should turn this conceptual foundation into a **formal Problem Representation Ontology**.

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

**My central conclusion:** PRT should be the theory of how DPSE constructs, questions, maintains and validates its understanding of a problem—not merely a schema into which it puts the user's words.
