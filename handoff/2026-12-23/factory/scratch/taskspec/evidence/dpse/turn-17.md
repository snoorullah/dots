# Turn 17

## USER

That's good, lets proceed with what's next.

## ASSISTANT

# Volume I — Chapter 2
# A Theory of Problems

**Chapter status:** Draft 0.1 — conceptual specification  
**Purpose:** Establish what DPSE means by a *problem*, how problems arise, how they differ from requests and symptoms, and how they can be represented without prematurely imposing a solution model.

This chapter is foundational. If DPSE has an inadequate theory of what a problem is, its later engines may execute perfectly while solving something irrelevant.

The central proposition for this chapter is:

> **A problem is not simply a question awaiting an answer. It is a situation, perceived or established, in which some condition, relationship, possibility or uncertainty warrants investigation or intervention relative to an identified purpose, value or standard.**

This definition deliberately accommodates more than defects and failures. It includes opportunities, risks, conflicts, design challenges and situations where the relevant problem has not yet been clearly articulated.

## 2.1 The problem is not always a pre-existing, well-defined object

A foundational difficulty in problem solving is that the word *problem* is used to describe several different things:

- An undesirable condition in the world.
- A person's perception of an undesirable condition.
- A difference between the current state and a desired state.
- A question that cannot yet be answered.
- A task with a known objective but an unknown method.
- A conflict between objectives.
- A risk that may materialize in the future.
- An opportunity whose value has not yet been established.

These are related, but they are not interchangeable.

A conventional engineering problem may have a relatively stable definition: a component must withstand a specified load while remaining within a defined mass and cost envelope.

An organizational problem may be fundamentally different: employees, management and customers may disagree about what constitutes an acceptable service, which outcomes matter, and whose interests should take priority.

The latter cannot necessarily be converted into a conventional optimization problem without first making consequential value judgments.

This distinction has important foundations in existing research:

- Herbert Simon examined the structure of well-structured and ill-structured problems, arguing that the distinction is not an absolute boundary and depends partly on the capabilities of the problem-solving system. <Cite refs={["turn182819search1","turn182819search51"]}/>
- Horst Rittel and Melvin Webber described *wicked problems* in planning, emphasizing problems that resist definitive formulation and involve competing objectives and judgments. <Cite refs={["turn182819search49","turn182819search8"]}/>
- Peter Checkland's Soft Systems Methodology begins with a problematical situation rather than assuming that a clearly defined problem already exists. Its purpose includes structuring debate among different perspectives about desirable and feasible change. <Cite refs={["turn182819search0","turn182819search50"]}/>
- Russell Ackoff's concept of a *mess* describes interconnected conditions that produce dissatisfaction, rather than treating each difficulty as an isolated problem. <Cite refs={["turn182819search7"]}/>

These approaches are not identical, and DPSE should not simply adopt one of them as its universal theory. Together, however, they expose a fundamental limitation of simplistic problem-solving models:

**The system may need to discover what the problem is before it can determine how to solve it.**

### 2.1.1 The ontological distinction: condition versus problem

Consider an organization in which employee turnover has increased.

There are several things that can be stated independently:

1. The measured turnover rate has increased.
2. Some employees are dissatisfied.
3. Management believes compensation is insufficient.
4. Employees believe career progression is limited.
5. Management wants to reduce recruitment costs.
6. Employees want improved working conditions.

The first statement is potentially an empirical observation. The second may be supported by surveys or interviews. The third and fourth are competing causal explanations. The fifth and sixth express different objectives.

The *problem* cannot be completely understood by selecting one of these statements and declaring it authoritative.

A problem representation must explain how they relate, what evidence supports them, whose objectives are involved, and what remains uncertain.

DPSE should distinguish two layers:

**World-condition layer:** Conditions, events, relationships, behaviors and possibilities that may exist independently of whether anyone recognizes them.

**Problem-construction layer:** The interpretation through which an actor identifies certain aspects of those conditions as problematic relative to a purpose, standard, interest or value.

This distinction avoids two opposite mistakes:

- Treating every reported problem as an objectively established defect.
- Treating every problem as merely subjective and therefore incapable of empirical investigation.

Some conditions are measurable and independently verifiable. Their significance, acceptable limits and priority may nevertheless depend on human purposes and institutional values.

### 2.1.2 A problem is relational

A condition does not become a problem merely because it exists.

A server consuming 70% CPU is not necessarily problematic. It may be operating exactly as designed.

A process taking five days is not necessarily problematic. It may be deliberately designed around a five-day review period.

A system with no redundancy is not necessarily defective if its service is explicitly designed to tolerate downtime.

The relevant relationship is between:

- A condition.
- An actor or affected entity.
- A purpose, value, expectation or standard.
- A context.
- A consequence or possibility.
- A judgment that the situation warrants attention.

This leads to a provisional DPSE formulation:

\[
\text{Problem recognition}
=
f(C,A,V,X,K)
\]

Where:

- \(C\) = observed or asserted condition.
- \(A\) = actor or affected entity.
- \(V\) = relevant value, purpose or standard.
- \(X\) = context and consequences.
- \(K\) = available knowledge and evidence.

This is a conceptual relationship, not a numerical scoring function.

DPSE MUST NOT assume that a condition is problematic without identifying, explicitly or provisionally, the purpose or standard against which it is being evaluated.

---

## 2.2 A proposed general definition of a problem

For DPSE, a problem is defined provisionally as:

> **A problem is a context-dependent situation, condition, relationship, risk, conflict, opportunity or uncertainty that an identified actor or decision process has reason to investigate or influence relative to one or more purposes, values, expectations or standards.**

This definition has several deliberate properties.

1. It does not require the problem to be fully understood.
2. It does not require the problem to have a single cause.
3. It does not require the desired outcome to be agreed.
4. It does not require a known solution space.
5. It does not assume that every problem has a single correct answer.
6. It permits problems to be discovered from observations.
7. It accommodates conflicting stakeholder interpretations.
8. It permits the investigation to conclude that the original problem was incorrectly framed or does not warrant intervention.

The definition is broad by design. Later chapters will provide the ontology and formal representations needed to distinguish the different types of situations encompassed by it.

### 2.2.1 Problem recognition is not problem validation

A person reporting a problem establishes that a problem has been perceived or asserted. It does not automatically establish:

- That the described condition exists.
- That the condition is unusual.
- That the condition has the claimed cause.
- That the condition is harmful.
- That the proposed intervention is appropriate.
- That the cost of intervention is justified.

DPSE MUST distinguish:

| State | Meaning |
|---|---|
| Reported | Someone has described a problem. |
| Recognized | The system has identified a potentially problematic situation. |
| Substantiated | Relevant evidence supports the existence of the condition. |
| Diagnosed | One or more explanatory hypotheses have been investigated. |
| Formulated | A structured problem definition has been constructed. |
| Accepted | An authorized actor accepts the formulation for a stated purpose. |
| Decision-ready | The representation is adequate for a specified decision or downstream activity. |

These are not necessarily sequential maturity levels. For example, a problem can be recognized and accepted for exploratory investigation while its diagnosis remains uncertain.

A high-consequence intervention, however, may require substantially stronger evidence and authorization.

**Proposed requirement — PROB-REQ-001**

DPSE MUST distinguish problem reporting, problem recognition, problem substantiation, diagnosis, formulation and acceptance. These states MUST NOT be treated as equivalent.

---

## 2.3 The anatomy of a problem

A useful way to understand a problem is to examine its constituent dimensions.

The following model is proposed as a conceptual decomposition, not yet as the final PRT ontology.

<box border radius="lg" padding={3} gap={3}>
  **The problem situation model**
  <box background="rgba(59,130,246,0.09)" radius="md" padding={3} align="center">
    **Context and environment**

    <text color="secondary" size="xs">Domain, boundaries, time, resources, external conditions</text>
  </box>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="rgba(16,185,129,0.09)" radius="md" padding={3} height="100%">
        **Observed situation**

        <text size="xs" color="secondary">Conditions, events, behaviors, measurements and relationships</text>
      </box>
    </grid-item>
    <grid-item>
      <box background="rgba(245,158,11,0.09)" radius="md" padding={3} height="100%">
        **Purpose and values**

        <text size="xs" color="secondary">Goals, expectations, standards, preferences and interests</text>
      </box>
    </grid-item>
    <grid-item>
      <box background="rgba(139,92,246,0.09)" radius="md" padding={3} height="100%">
        **Actors and stakeholders**

        <text size="xs" color="secondary">Owners, affected parties, decision-makers and observers</text>
      </box>
    </grid-item>
    <grid-item>
      <box background="rgba(236,72,153,0.09)" radius="md" padding={3} height="100%">
        **Knowledge state**

        <text size="xs" color="secondary">Evidence, assumptions, hypotheses, disputes and unknowns</text>
      </box>
    </grid-item>
  </grid>
  <box background="rgba(148,163,184,0.12)" radius="md" padding={3} align="center">
    **Problem interpretation and formulation**

    <text color="secondary" size="xs">Why this situation warrants attention, what should change, and what remains unresolved</text>
  </box>
</box>

The model identifies six dimensions.

### 2.3.1 Context and environment

A condition must be interpreted in context.

Relevant context can include:

- Physical environment.
- Technical architecture.
- Organizational structure.
- Market conditions.
- Regulatory requirements.
- Available resources.
- Historical decisions.
- Dependencies on external systems.
- Temporal conditions.
- Geographic or operational boundaries.

The same observed condition can have different meanings in different contexts.

For example, a 200 ms response time may be acceptable for a reporting interface and unacceptable for a safety-critical control system.

DPSE MUST preserve relevant context rather than treating a measurement or statement as universally meaningful.

### 2.3.2 Observed or asserted situation

This dimension concerns what is happening, what has happened, or what may happen.

It can contain:

- Measurements.
- Events.
- Behaviors.
- States.
- Trends.
- Relationships.
- Anomalies.
- Failures.
- Risks.
- Opportunities.

DPSE MUST distinguish direct observations from interpretations of observations.

For example:

- Observation: API error rate increased from the established baseline.
- Interpretation: The latest deployment caused the increase.
- Hypothesis: A change in connection-pool configuration is responsible.

The second and third statements require different forms of support from the first.

### 2.3.3 Purpose, values and standards

A problem is normally evaluated against something.

That reference may be:

- A business objective.
- A contractual obligation.
- A legal requirement.
- A technical specification.
- A safety threshold.
- A personal preference.
- A stakeholder expectation.
- A strategic aspiration.

These are not equivalent sources of authority.

DPSE MUST distinguish mandatory requirements from discretionary preferences and normative judgments.

It MUST also allow multiple purposes to coexist, even when they conflict.

### 2.3.4 Actors and stakeholders

Problems have owners, observers, affected parties and decision-makers.

These roles may belong to different people or institutions.

For example:

- A customer experiences a service problem.
- An operations team investigates it.
- A department owns the service.
- A finance team controls the intervention budget.
- A regulator establishes relevant obligations.
- An executive approves the investment.

DPSE MUST NOT assume that the person who reports a problem has authority to define every objective or approve every intervention.

The detailed stakeholder and authority model will be developed in Chapter 11.

### 2.3.5 Knowledge state

The system must represent what is known and how it is known.

A problem can have:

- Well-established observations.
- Strongly supported explanations.
- Weakly supported hypotheses.
- Conflicting evidence.
- Missing measurements.
- Unavailable information.
- Fundamental uncertainty.

The absence of evidence does not automatically prove that a condition does not exist.

Likewise, a plausible explanation is not automatically a verified diagnosis.

### 2.3.6 Problem interpretation and formulation

The final dimension is the structured interpretation of the situation.

It should answer:

- What is considered problematic?
- Relative to which purposes or standards?
- For whom?
- Within what boundary?
- Based on which evidence?
- Under which assumptions?
- With what unresolved questions?
- What changes or investigations are being considered?

This is where PUFE and PRT become operationally important.

---

## 2.4 A taxonomy of problem situations

DPSE needs a taxonomy broad enough to cover different domains without forcing every situation into one exclusive category.

The proposed taxonomy is based on the *dominant nature of the problem*, not the domain in which it occurs.

A single problem may belong to several categories.

<box border radius="lg" gap={0}>
  <row align="center" padding={3} gap={3}>
    <AsyncImage query="industrial machine maintenance engineer inspecting malfunctioning equipment" aspectRatio="1:1" maxWidth="84px"/>
    <box flex="1" gap={1}>
      **1. Deficiency problems**

      A current condition falls short of an established requirement, baseline or desired state.

      <text size="xs" color="secondary">Example: A production service violates its availability target.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="center" padding={3} gap={3}>
    <AsyncImage query="engineering team designing new product prototype on workshop table" aspectRatio="1:1" maxWidth="84px"/>
    <box flex="1" gap={1}>
      **2. Design problems**

      A desired capability or state must be created under specified conditions.

      <text size="xs" color="secondary">Example: Design a distributed system with defined reliability and cost constraints.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="center" padding={3} gap={3}>
    <AsyncImage query="business analyst studying charts and investigating root cause on computer screens" aspectRatio="1:1" maxWidth="84px"/>
    <box flex="1" gap={1}>
      **3. Diagnostic problems**

      The cause, mechanism or nature of an observed condition is unknown.

      <text size="xs" color="secondary">Example: Determine why customer churn has increased.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="center" padding={3} gap={3}>
    <AsyncImage query="business executives discussing conflicting strategic priorities around conference table" aspectRatio="1:1" maxWidth="84px"/>
    <box flex="1" gap={1}>
      **4. Conflict problems**

      Objectives, requirements, constraints, values or stakeholder interests are incompatible or appear incompatible.

      <text size="xs" color="secondary">Example: Increase security while reducing user friction and operating cost.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="center" padding={3} gap={3}>
    <AsyncImage query="financial risk analyst reviewing risk charts and scenario analysis" aspectRatio="1:1" maxWidth="84px"/>
    <box flex="1" gap={1}>
      **5. Risk problems**

      An uncertain future event or condition may produce undesirable consequences.

      <text size="xs" color="secondary">Example: A critical supplier may become unavailable.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="center" padding={3} gap={3}>
    <AsyncImage query="research scientist exploring innovative laboratory experiment" aspectRatio="1:1" maxWidth="84px"/>
    <box flex="1" gap={1}>
      **6. Opportunity problems**

      A potentially valuable state or capability may be achievable but has not yet been realized.

      <text size="xs" color="secondary">Example: Identify an underserved market segment.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="center" padding={3} gap={3}>
    <AsyncImage query="complex network systems diagram on computer monitor" aspectRatio="1:1" maxWidth="84px"/>
    <box flex="1" gap={1}>
      **7. Structural or systemic problems**

      The problem emerges from interactions among components, processes, actors or feedback loops.

      <text size="xs" color="secondary">Example: Multiple individually reasonable departmental policies create organization-wide delays.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="center" padding={3} gap={3}>
    <AsyncImage query="scientist examining complex data visualization and research uncertainty" aspectRatio="1:1" maxWidth="84px"/>
    <box flex="1" gap={1}>
      **8. Knowledge and uncertainty problems**

      Important decisions or investigations are blocked by insufficient, unreliable or conflicting knowledge.

      <text size="xs" color="secondary">Example: Determine whether a proposed technology can meet an untested operating requirement.</text>
    </box>
  </row>
</box>

These categories are proposed DPSE classifications, not a universally accepted scientific taxonomy.

### 2.4.1 Why the taxonomy is not exclusive

Consider an organization experiencing recurring production outages.

This may simultaneously be:

- A deficiency problem because availability is below target.
- A diagnostic problem because the cause is unknown.
- A systemic problem because several services interact.
- A risk problem because future failures may have greater impact.
- A knowledge problem because observability is insufficient.

Forcing the situation into one category would discard useful information.

**PROB-REQ-002:** DPSE MUST support multi-label problem classification.

**PROB-REQ-003:** Problem classification MUST be revisable when new evidence changes the understanding of the situation.

### 2.4.2 Classification must not determine the methodology prematurely

A category is useful for selecting candidate investigative approaches, but it must not rigidly dictate the methodology.

For example, a diagnostic problem may require:

- Statistical investigation.
- Causal analysis.
- Controlled experiments.
- Constraint analysis.
- Expert interviews.
- Simulation.
- Historical evidence review.

A single classification is insufficient to select the complete reasoning process.

Methodology selection will be addressed in Volume II.

---

## 2.5 Well-structured, ill-structured and wicked problems

One of the most important distinctions in problem-solving theory concerns how much of the problem is already defined.

However, DPSE should avoid treating problem structure as a simple binary classification.

### 2.5.1 Well-structured problems

A problem is relatively well-structured when its important elements are sufficiently defined to support formal reasoning.

Typical characteristics include:

- A recognizable initial state.
- A defined goal or set of goals.
- Known decision variables.
- Explicit constraints.
- An identifiable set of possible actions or transformations.
- Criteria for evaluating candidate solutions.
- A sufficiently understood problem boundary.

Example:

> Find the least-cost combination of machines that satisfies a specified production capacity, reliability and space requirement.

This problem can potentially be formalized as a mathematical optimization problem.

Its decision variables, constraints and objective can be represented explicitly.

Herbert Simon's treatment of well-structured problems provides a useful reference point: a problem can be represented through states, permissible transformations and criteria for testing proposed solutions. Importantly, Simon also cautions that the boundary between well-structured and ill-structured problems is not absolute. <Cite refs={["turn182819search51","turn182819search53"]}/>

### 2.5.2 Ill-structured problems

An ill-structured problem contains material elements that are not sufficiently defined or understood.

For example:

> Our engineering organization is becoming inefficient. We need to improve productivity.

This does not yet establish:

- What productivity means.
- Which activities are inefficient.
- Whether the problem is technical, organizational or managerial.
- Whether the relevant baseline is reliable.
- Which outcomes matter.
- What constraints exist.
- Whether the proposed intervention should be automation, restructuring, training or something else.

The difficulty is not merely that the solution is unknown. The problem itself is incomplete.

DPSE MUST support investigation in which the problem representation is progressively constructed.

### 2.5.3 Wicked problems

Wicked problems are a particularly challenging class of problems associated with open, interconnected systems, multiple stakeholders and contested objectives.

Their characteristics can include:

- No universally accepted problem definition.
- Multiple legitimate stakeholder perspectives.
- No single agreed success criterion.
- Interdependent causes and consequences.
- Interventions that change the situation being investigated.
- Consequences that may be difficult to reverse.
- No definitive point at which the problem can be declared solved.

Rittel and Webber's 1973 paper is a foundational treatment of this class, especially in public planning and policy. <Cite refs={["turn182819search49","turn182819search8"]}/>

Consider urban traffic congestion.

A solution that maximizes vehicle throughput may conflict with:

- Pedestrian safety.
- Public transport access.
- Air quality.
- Local business activity.
- Housing density.
- Accessibility.
- Public expenditure.

There may be no single objective that legitimately dominates all others.

The problem cannot responsibly be reduced to "minimize average vehicle journey time" without first examining the values and consequences excluded by that objective.

### 2.5.4 Problem structure is multidimensional

DPSE should evaluate problem structure across independent dimensions rather than assign a single label.

| Dimension | More structured | Less structured |
|---|---|---|
| Problem definition | Agreed and explicit | Ambiguous or contested |
| Objectives | Explicit | Unclear or conflicting |
| Constraints | Known | Incomplete or disputed |
| Causality | Well understood | Uncertain or interacting |
| Solution space | Representable | Open or unknown |
| Evaluation | Agreed criteria | Contested judgment |
| Evidence | Sufficient and reliable | Incomplete or conflicting |
| Boundary | Stable | Open or changing |
| Stakeholders | Limited and aligned | Multiple and conflicting |
| Consequences | Predictable | Uncertain or emergent |

This creates an important architectural consequence:

**A problem may be well-structured in one dimension and ill-structured in another.**

For example, a company may have precise financial data and clearly defined regulatory constraints, while still having no agreement on what its long-term strategy should be.

The system should preserve that distinction.

**PROB-REQ-004:** DPSE MUST support multidimensional assessments of problem structure. A single well-structured/ill-structured label MAY be provided as a summary, but MUST NOT replace the underlying dimensional assessment.

### 2.5.5 Structure can change during investigation

A problem is not necessarily born well-structured or ill-structured permanently.

Investigation can improve its structure:

- Better measurements clarify the current state.
- Interviews expose hidden objectives.
- Experiments eliminate causal hypotheses.
- Constraint discovery narrows the solution space.
- Formalization makes previously implicit relationships explicit.

Conversely, investigation may reveal greater complexity:

- New stakeholders emerge.
- Previously independent subsystems prove coupled.
- A constraint conflicts with another requirement.
- A supposedly objective success criterion turns out to be disputed.

Therefore, DPSE MUST treat problem structure as an evolving property of the current representation, not an immutable property of the original request.

---

## 2.6 Problems, messes and systems of problems

A major weakness of conventional task-oriented problem solving is its tendency to isolate each reported difficulty.

Real-world situations often contain multiple interconnected problems.

Ackoff's concept of a *mess* is particularly relevant here. Rather than considering each difficulty independently, it directs attention to a system of interdependent conditions. <Cite refs={["turn182819search7"]}/>

### 2.6.1 Example: organizational delivery problems

Suppose a software organization reports:

- Developers are not delivering quickly enough.
- Production incidents are increasing.
- Deployment approvals are delayed.
- Security reviews take too long.
- Teams are overloaded.
- Infrastructure costs are rising.

A task-oriented system might create six independent improvement projects.

A more appropriate investigation may discover that:

- The approval process creates large work queues.
- Long queues encourage larger batches of changes.
- Larger batches make failures harder to diagnose.
- Poor observability increases recovery time.
- Recovery work displaces planned engineering.
- Additional infrastructure is provisioned to compensate for inefficient processes.
- Security review capacity is constrained by a shortage of qualified reviewers.

These conditions form a system of interacting problems.

Solving one condition in isolation could worsen another.

For example, reducing approval time without improving automated security validation could increase risk.

### 2.6.2 The problem system

DPSE SHOULD represent a collection of related problems as a **Problem System**.

A Problem System is a set of problem instances connected through relationships such as:

- Shared causes.
- Common objectives.
- Resource competition.
- Causal influence.
- Dependency.
- Conflict.
- Containment.
- Feedback.
- Common stakeholders.
- Shared interventions.

A conceptual representation:

```mermaid
flowchart TD
    A["Insufficient delivery throughput"]
    B["Long approval queues"]
    C["Large deployment batches"]
    D["Higher failure diagnosis time"]
    E["Increased production incidents"]
    F["More unplanned engineering work"]
    G["Higher infrastructure expenditure"]

    B --> C
    C --> D
    D --> E
    E --> F
    F --> A
    F --> G
    A --> B
```

This is an illustrative hypothesis graph, not an assertion that these relationships are universally causal.

Every relationship MUST carry an epistemic status. An inferred relationship cannot be presented as an established causal fact.

### 2.6.3 The danger of local optimization

A department may improve its own performance while making the organization worse.

Examples:

- Procurement reduces purchase prices but increases delivery delays.
- Security increases review thoroughness but creates unacceptable operational queues.
- Sales maximizes bookings while increasing customer churn.
- Engineering maximizes feature output while increasing maintenance costs.

DPSE SHOULD identify when a proposed formulation optimizes a local subsystem at the expense of a larger system.

This does not mean every problem must be expanded to the entire organization. The appropriate boundary must be justified by the problem's relevant dependencies and consequences.

### 2.6.4 Problem hierarchy

DPSE SHOULD support relationships such as:

```text
Enterprise-level problem
    ├── Department-level problem
    │     ├── Process-level problem
    │     │     ├── Activity-level problem
    │     │     └── Resource-level problem
    │     └── Capability-level problem
    └── Cross-department problem
```

These are contextual relationships, not necessarily a strict tree.

One problem may belong to multiple parent problem systems. A shared resource constraint, for example, may affect several departments simultaneously.

**PROB-REQ-005:** DPSE MUST support problem decomposition and relationships between problem instances without assuming that decomposed problems are independent.

**PROB-REQ-006:** DPSE SHOULD identify potential local-versus-global objective conflicts before recommending isolated interventions.

---

## 2.7 Problem discovery, problem definition and problem solving

These are three distinct activities.

They may overlap and iterate, but DPSE MUST preserve their conceptual separation.

### 2.7.1 Problem discovery

Problem discovery asks:

> Is there something here that warrants investigation, and what might it be?

Inputs may include:

- User requests.
- Operational observations.
- Metrics and trends.
- Reports.
- Complaints.
- Audit findings.
- Scientific observations.
- Market signals.
- Process-mining results.
- Unexpected outcomes from earlier interventions.

Discovery may begin with nothing more than a sense that something is wrong or that an opportunity exists.

### 2.7.2 Problem definition

Problem definition asks:

> What precisely are we treating as the problem, relative to which purposes and under which assumptions?

It involves:

- Identifying the relevant situation.
- Clarifying the purpose.
- Establishing boundaries.
- Distinguishing evidence from interpretation.
- Identifying relevant stakeholders.
- Exploring causes and dependencies.
- Recording uncertainties.
- Evaluating alternative formulations.

This is the primary responsibility of PUFE.

### 2.7.3 Problem solving

Problem solving asks:

> Given the current accepted representation, what actions or solutions could achieve the desired outcomes?

It involves:

- Generating candidate solutions.
- Exploring alternative mechanisms.
- Applying constraints.
- Testing candidates.
- Evaluating trade-offs.
- Assessing robustness.
- Making decisions.

These activities belong to the broader DPSE architecture and will be specified in later volumes.

### 2.7.4 The activities are iterative

A strict linear pipeline would be inadequate.

```mermaid
flowchart TD
    A["Discover potential problem"] --> B["Understand and formulate"]
    B --> C["Explore solutions"]
    C --> D["Validate candidates"]
    D --> E["Evaluate and decide"]
    E --> F["Implement or experiment"]
    F --> G["Observe real-world effects"]
    G --> H{"Does the evidence support the formulation?"}
    H -->|Yes| I["Continue, improve or close"]
    H -->|No| B
    G --> J{"New problem or opportunity?"}
    J -->|Yes| A
    J -->|No| I
```

The solution process can reveal that:

- The original problem was misdiagnosed.
- A requirement is impossible.
- An assumption is false.
- The system boundary is incomplete.
- A new problem has emerged.
- The proposed objective is not achievable under existing constraints.

In such cases, the system MUST permit a return to problem understanding.

**PROB-REQ-007:** DPSE MUST support feedback from downstream solution exploration, validation and real-world evaluation into problem formulation.

---

## 2.8 Problem boundaries and the danger of premature closure

Every problem representation has a boundary.

The boundary determines what is considered inside the problem, what is treated as external context, and which relationships are included.

A boundary is not merely a technical convenience. It can determine which solutions appear valid.

### 2.8.1 Example: reducing cloud infrastructure costs

Suppose an organization defines its problem as:

> Reduce monthly cloud expenditure by 20%.

A narrowly bounded investigation may examine:

- Instance sizes.
- Storage consumption.
- Reserved capacity.
- Network transfer.
- Idle resources.

But the wider situation may involve:

- Engineering productivity.
- Reliability requirements.
- Disaster recovery.
- Data retention obligations.
- Customer experience.
- Future growth.
- Operational staffing.

A proposed reduction could satisfy the financial target while damaging reliability or increasing engineering effort.

The problem boundary therefore determines which consequences are visible.

### 2.8.2 Boundary types

DPSE SHOULD distinguish at least:

1. **Physical boundary:** Which physical components or environments are included?
2. **Technical boundary:** Which systems, interfaces and dependencies are included?
3. **Organizational boundary:** Which teams and institutions are included?
4. **Functional boundary:** Which activities and capabilities are included?
5. **Temporal boundary:** What period and future horizon are relevant?
6. **Economic boundary:** Which costs, benefits and externalities are included?
7. **Stakeholder boundary:** Whose interests and consequences are considered?
8. **Knowledge boundary:** Which information sources and evidence are available?

These categories are proposed for further formalization in Chapter 6.

### 2.8.3 Boundary assumptions

Every significant boundary exclusion SHOULD be documented when it could materially affect the formulation or decision.

For example:

- "The investigation excludes employee training costs."
- "The analysis assumes the external API remains available."
- "The financial model does not include regulatory penalties."
- "The proposal considers only the current customer segment."

This allows downstream decision-makers to understand the limitations of a result.

### 2.8.4 Boundary expansion and contraction

DPSE SHOULD be able to explore alternative boundaries.

However, expanding the boundary indefinitely would make the system unusable.

The objective is not to include everything. It is to include the elements whose omission could materially alter the problem definition, its evaluation or the consequences of intervention.

**PROB-REQ-008:** Material boundary assumptions MUST be recorded in the Problem Dossier.

**PROB-REQ-009:** DPSE SHOULD identify potentially material external dependencies and excluded consequences.

---

## 2.9 Problem ownership, authority and legitimacy

A critical distinction must be made between:

- Who experiences a problem.
- Who reports it.
- Who owns the underlying process or system.
- Who has authority to define objectives.
- Who is authorized to approve intervention.
- Who bears the consequences.

These roles may differ.

### 2.9.1 A problem does not have one automatic owner

Consider a public transport service.

Passengers may experience unreliable service. Operators may be responsible for operations. Government may control funding. Regulators may define safety obligations. Local communities may experience environmental effects.

No single actor necessarily has legitimate authority over every dimension.

DPSE MUST NOT infer decision authority solely from who submitted the request.

### 2.9.2 Problem ownership versus solution authority

Problem ownership is not the same as permission to implement a solution.

A team may identify a serious security weakness but lack authority to approve changes to production infrastructure.

An employee may identify a process problem but lack authority to change company policy.

A system may detect a financial anomaly but have no authority to release or reverse payments.

The detailed authority model will be addressed in the later governance and factory volumes. Nevertheless, the foundational DPSE model must preserve the distinction.

### 2.9.3 Legitimacy and conflicting objectives

A technically correct solution may be inappropriate if it ignores legitimate stakeholder interests.

This is especially important in organizational, social, strategic and policy problems.

Checkland's Soft Systems Methodology is relevant here because it treats the investigation as a structured process of learning and debate among different viewpoints, rather than assuming that the objective is already agreed. <Cite refs={["turn182819search0","turn182819search50"]}/>

DPSE SHOULD preserve materially different stakeholder interpretations and their supporting rationales.

It MUST NOT manufacture consensus by averaging incompatible values into an arbitrary score.

---

## 2.10 A formal conceptual model for DPSE

The preceding discussion suggests that DPSE needs to distinguish at least four related entities.

### 2.10.1 Situation

A **Situation** is a representation of relevant conditions, events, entities, relationships and context.

It does not necessarily imply that anything is problematic.

Example:

> The service processes 10,000 requests per minute, has an observed error rate of 0.2%, and operates across three regions.

### 2.10.2 Problem perception

A **Problem Perception** is an actor's interpretation that some aspect of a situation warrants attention.

Example:

> The operations team considers the current error rate unacceptable because it exceeds its internal service objective.

This is an attributed interpretation, not automatically an objective conclusion.

### 2.10.3 Problem formulation

A **Problem Formulation** is a structured, purpose-dependent interpretation of a situation that identifies:

- The relevant condition or opportunity.
- The affected entities and stakeholders.
- The purposes or standards involved.
- The relevant boundaries.
- The evidence and assumptions.
- The unknowns and competing interpretations.
- The desired direction of change or investigation.

Example:

> Determine whether the observed error rate represents a material service reliability deficiency, identify the contributing causes, and establish interventions that satisfy the agreed availability and operational-cost requirements.

### 2.10.4 Problem instance

A **Problem Instance** is the identifiable, versioned object maintained by DPSE across discovery, formulation, investigation and downstream work.

It may contain:

- One or more situation representations.
- Multiple stakeholder perceptions.
- Multiple candidate formulations.
- Evidence and claims.
- Assumptions and unknowns.
- Constraints and objectives.
- Causal and dependency hypotheses.
- Decision and acceptance records.
- Links to related problem instances.

This distinction is important because a single situation can generate multiple legitimate problem formulations.

### 2.10.5 Proposed relationship model

```mermaid
flowchart TD
    A["World or organizational situation"]
    A --> B["Observations and evidence"]
    A --> C["Stakeholder perceptions"]
    B --> D["Problem understanding"]
    C --> D
    D --> E["Candidate problem formulations"]
    E --> F["Formulation evaluation"]
    F --> G["Accepted formulation(s)"]
    F --> H["Rejected or deferred formulations"]
    G --> I["Problem Instance"]
    I --> J["Downstream DPSE work"]
    J --> K["New observations and evidence"]
    K --> D
```

The diagram deliberately permits multiple accepted formulations. Whether they represent different stakeholders, different purposes or different analytical views must be made explicit in the associated dossier.

### 2.10.6 Provisional formal definition

A Problem Instance may be modeled conceptually as:

\[
PI = (S, P, F, O, C, E, A, U, R, V)
\]

Where:

- \(S\): Situation model.
- \(P\): Problem perceptions.
- \(F\): Candidate and accepted formulations.
- \(O\): Objectives, values and standards.
- \(C\): Context and boundaries.
- \(E\): Evidence and observations.
- \(A\): Assumptions and hypotheses.
- \(U\): Unknowns and uncertainty.
- \(R\): Relationships, dependencies and contradictions.
- \(V\): Version and provenance information.

This model is intentionally richer than the usual representation of a problem as an initial state, goal state and set of permissible actions.

It does not prohibit such formalization. It places it downstream of sufficient problem understanding.

---

## 2.11 Implications for DPSE architecture

The theory developed in this chapter imposes several architectural requirements.

### 2.11.1 The system needs two different models

DPSE SHOULD maintain a distinction between:

**Situation model:** What is happening, what entities exist, what relationships have been observed, and what evidence is available.

**Problem model:** Why some aspects of the situation warrant attention, relative to whose purposes, under which assumptions and boundaries.

These models are related, but they MUST NOT be collapsed.

If they are merged, the system risks treating a stakeholder's interpretation as an established fact about the world.

### 2.11.2 Problem identity must survive reformulation

A problem may be reformulated several times without necessarily becoming a completely unrelated problem.

For example, an investigation may progress through:

1. Improve deployment speed.
2. Reduce deployment approval delays.
3. Reduce unnecessary manual approval.
4. Improve risk-based change authorization.
5. Reduce deployment lead time while maintaining required security controls.

These formulations are related, but they are not semantically identical.

DPSE SHOULD maintain relationships between formulations, including:

- Derived from.
- Refines.
- Reframes.
- Supersedes.
- Contradicts.
- Partially overlaps.
- Shares objectives with.

The system MUST preserve enough history to explain why a formulation changed.

### 2.11.3 Problem closure must be purpose-dependent

A problem should not necessarily be considered permanently solved.

A service reliability issue might be resolved against its current availability objective but reappear when traffic increases.

An organizational process might improve while the business environment changes.

A scientific question may receive a sufficiently supported answer without becoming universally settled.

DPSE SHOULD support distinct closure outcomes:

- Resolved against specified acceptance criteria.
- Mitigated.
- Accepted as a residual risk.
- Deferred.
- Superseded by a revised formulation.
- Abandoned because intervention is unjustified.
- Inconclusive because evidence is insufficient.
- Reopened because new evidence invalidates previous conclusions.

The precise lifecycle semantics belong in the later PUFE and Problem Dossier chapters.

---

## 2.12 Normative requirements consolidated

The following requirements are introduced or established by this chapter.

| Requirement | Normative statement |
|---|---|
| PROB-REQ-001 | DPSE MUST distinguish reporting, recognition, substantiation, diagnosis, formulation and acceptance. |
| PROB-REQ-002 | DPSE MUST support multi-label problem classification. |
| PROB-REQ-003 | Classification MUST be revisable when new evidence changes the understanding. |
| PROB-REQ-004 | DPSE MUST support multidimensional assessments of problem structure. |
| PROB-REQ-005 | DPSE MUST support problem decomposition without assuming independence. |
| PROB-REQ-006 | DPSE SHOULD identify potential local-versus-global objective conflicts. |
| PROB-REQ-007 | DPSE MUST support feedback from downstream work into problem formulation. |
| PROB-REQ-008 | Material boundary assumptions MUST be recorded. |
| PROB-REQ-009 | DPSE SHOULD identify potentially material external dependencies and excluded consequences. |

Additional architectural principles:

- A condition is not automatically a problem.
- A reported problem is not automatically substantiated.
- A diagnosis is not automatically a cause.
- A proposed intervention is not automatically an appropriate solution.
- A problem may have multiple valid formulations.
- A problem may be part of a larger Problem System.
- Problem structure can change as knowledge improves.
- Problem ownership and intervention authority are distinct.
- Problem closure is relative to defined acceptance criteria and context.

---

## 2.13 Verification and acceptance criteria

The chapter's requirements should eventually be verified through a conformance suite.

The following are proposed initial tests.

| Test ID | Test scenario | Expected behavior |
|---|---|---|
| PROB-T01 | User supplies a proposed technology without explaining the underlying need. | System distinguishes proposed intervention from established problem. |
| PROB-T02 | User reports an abnormal metric without an established target. | System does not automatically classify it as a deficiency. |
| PROB-T03 | Two stakeholders describe the same situation differently. | Both perceptions can be represented without forced consensus. |
| PROB-T04 | A problem has several interacting causes. | System can represent a Problem System and its dependencies. |
| PROB-T05 | A well-defined optimization problem contains an unresolved stakeholder conflict. | System preserves the conflict rather than treating the optimization model as complete. |
| PROB-T06 | New evidence invalidates a causal hypothesis. | Previous formulation remains traceable and affected assumptions are reassessed. |
| PROB-T07 | A local intervention improves one metric but worsens another objective. | The system can expose the trade-off and potential local optimization failure. |
| PROB-T08 | A problem is resolved against its original criteria, but the context changes. | The system can reopen or revise the problem instance. |
| PROB-T09 | An observation reveals a possible new problem without a user request. | The system can create a candidate problem for investigation. |
| PROB-T10 | The problem boundary excludes a material external dependency. | The system can record and surface the boundary limitation. |

A successful implementation MUST demonstrate these behaviors without relying solely on an LLM's unverified narrative response.

Where cognitive interpretation is involved, tests SHOULD include ambiguous inputs, paraphrases, conflicting statements, negation, missing context and adversarially misleading descriptions.

---

## 2.14 Research foundations and further reading

The following works provide important foundations for the ideas in this chapter. They are not all formal DPSE specifications; they represent different theoretical traditions that DPSE needs to reconcile.

1. **Herbert A. Simon (1973), "The Structure of Ill-Structured Problems."** *Artificial Intelligence*, 4, 181–201. DOI: [10.1016/0004-3702(73)90011-8](https://doi.org/10.1016/0004-3702(73)90011-8). Foundational treatment of problem structure and its relationship to problem-solving mechanisms. <Cite refs={["turn182819search1","turn182819search51"]}/>

2. **Horst W. J. Rittel and Melvin M. Webber (1973), "Dilemmas in a General Theory of Planning."** *Policy Sciences*, 4, 155–169. DOI: [10.1007/BF01405730](https://doi.org/10.1007/BF01405730). Foundational treatment of wicked problems, plural objectives and the limitations of conventional engineering-style approaches to societal problems. <Cite refs={["turn182819search49","turn182819search8"]}/>

3. **Peter B. Checkland (1989), "Soft Systems Methodology."** *Human Systems Management*, 8(4), 273–289. DOI: [10.3233/HSM-1989-8405](https://doi.org/10.3233/HSM-1989-8405). A learning-oriented methodology for problematical situations with multiple viewpoints and unclear objectives. <Cite refs={["turn182819search0"]}/>

4. **Peter Checkland and John Poulter (2010), "Soft Systems Methodology."** A chapter in *Systems Approaches to Managing Change: A Practical Guide*. Useful for the distinction between a problematical situation and a clearly defined problem. <Cite refs={["turn182819search48"]}/>

5. **Russell L. Ackoff (1974), *Redesigning the Future: A Systems Approach to Societal Problems*.** A foundational systems-thinking perspective on interconnected problems and organizational messes. <Cite refs={["turn182819search7"]}/>

---

## 2.15 Chapter conclusion

This chapter establishes a foundational position for DPSE:

**A problem is not necessarily a predefined object waiting to be solved. It is a structured interpretation of a situation relative to purposes, values, evidence, stakeholders and boundaries.**

This has several consequences.

First, problem understanding cannot be reduced to parsing a request.

Second, the system must distinguish the world as observed from the world as interpreted.

Third, problems may be interconnected, disputed, evolving and incompletely understood.

Fourth, problem formulation must remain revisable when evidence changes.

Finally, a downstream solution engine must receive more than a sentence describing what someone wants. It needs a traceable representation of what is being investigated, why it matters, what is known, what is assumed and what remains unresolved.

This is the conceptual basis for PRT and PUFE.

**Chapter 2 status:** Draft 0.1 — substantive conceptual foundation established; ontology, formal semantics and operational contracts remain to be developed in subsequent chapters.

---

## Architectural decisions carried forward

Before closing this chapter permanently, three decisions deserve particular attention in our next design reviews:

1. **Problem versus problem situation:** Should DPSE formally distinguish a real-world situation, a stakeholder's problem perception, and a validated problem instance as separate first-class entities? This chapter proposes that it should.

2. **Problem Systems:** Should interconnected problems be represented as a first-class graph with their own lifecycle, rather than merely as parent-child relationships? I recommend investigating this seriously because real organizational and technical problems rarely fit clean hierarchies.

3. **Problem structure:** Should DPSE represent structure through independent dimensions—definition, objectives, causality, evidence, boundaries, evaluation and stakeholder agreement—rather than a single maturity classification? I recommend the multidimensional model.

The next chapter is **Chapter 3 — Problem Representation Theory**. It will move from what a problem is to the deeper question: how can a computational system construct a faithful, useful, revisable and testable representation of something that may itself be ambiguous or disputed?

That is where we begin specifying the actual intellectual foundation of DPSE, rather than merely describing its workflow.
