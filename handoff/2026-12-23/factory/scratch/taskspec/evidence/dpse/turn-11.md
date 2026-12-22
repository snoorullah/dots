# Turn 11

## USER

also how does the skill packages such as pstack and matt-pocock skills relate and where do these fit in?

## ASSISTANT

I’ll build this as a learning map rather than a glossary: start with the underlying mechanics of work, control, evidence and authority; distinguish SDD, workflows, harnesses and factories; then place skills such as PStack and Matt Pocock’s in the architecture. I’ll inspect the linked projects and the specific skill packages so we can distinguish what they actually implement from what their names suggest.

# Understanding the Agentic Factory — from first principles

<text color="secondary" size="sm">Learning and architectural research · December 2026 · Part 1</text>

I think the most important thing to understand about your idea is that you're not simply trying to build a better coding agent.

You're describing a **general-purpose enterprise work execution system**, in which software engineering is one of many possible production domains.

The system would accept organizational work, understand the relevant business process, determine what operations are permitted, allocate appropriate capabilities, execute the work, verify its results, record its economic impact, and use measured outcomes to improve the process.

The LLM is potentially one worker in this environment. It should not be the authority that determines how the enterprise operates.

That distinction is going to guide everything below.

## 1. Start with a very simple analogy: a manufacturing plant

Imagine an automobile manufacturing plant.

It receives orders, obtains raw materials, assigns workstations, performs operations, checks quality, records costs, handles failures, and delivers completed vehicles.

The plant does not need an intelligent automobile designer to decide every time what happens after a wheel is installed.

The production process already knows:

- Which station comes next.
- What inputs are required.
- What operation is permitted.
- What quality checks must pass.
- What happens when a part is defective.
- Who is responsible for approving exceptions.
- What to record for traceability.

It can use sophisticated robots for some operations, but the production system does not surrender control of the entire factory to a robot.

Now translate that into an enterprise:

<box border radius="lg" padding={3} gap={3}>
  <title size="lg">The enterprise factory analogy</title>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={3} gap={1}>
    **Orders entering the factory**

    Customer requests, business objectives, incidents, leads, invoices, security findings, software tickets and operational requests.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box background="surface-secondary" radius="md" padding={3} gap={1}>
    **Production planning and control**

    Process selection, eligibility, priorities, resource allocation, dependencies, policies and deadlines.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        **Production stations**

        Software engineering, IT operations, marketing, sales, accounting and security.
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        **Workers and capabilities**

        Humans, agents, scripts, APIs, rules engines, software tools and robotic processes.
      </box>
    </grid-item>
  </grid>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={3} gap={1}>
    **Inspection and quality control**

    Validation, testing, policy checks, approvals, reconciliations, audit and evidence.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={3} gap={1}>
    **Delivery and business outcomes**

    Completed work, revenue, customer satisfaction, reduced costs, risk reduction and operational improvement.
  </box>
  <box align="center">
    <icon name="refresh-cw" color="secondary" size="lg"/>
    **Continuous improvement**
    <text color="secondary" size="xs" textAlign="center">Measured performance feeds back into policies, processes, capabilities and resource allocation.</text>
  </box>
</box>

The analogy immediately reveals that we need to understand multiple concepts independently.

A factory is not a workflow. A workflow is not a worker. A worker is not a skill. A skill is not a quality-control system. And none of those alone is an enterprise operating system.

Let's build those distinctions from the ground up.

---

## 2. The fundamental concepts before we introduce AI

There are six basic ideas that underpin almost every enterprise process.

### 2.1 State

A state describes the condition of something at a particular point in time.

Consider a sales opportunity:

`New → Qualified → Proposal sent → Negotiation → Won / Lost`

Each state has meaning.

A lead in `New` is not the same business object in the same condition as a lead in `Qualified`.

Likewise, an invoice might be:

`Received → Validated → Approved → Scheduled for payment → Paid`

The first foundational concept is therefore:

**Work changes the state of business entities.**

### 2.2 Events

An event records that something happened.

Examples:

- A customer submitted an enquiry.
- A payment was received.
- A security vulnerability was discovered.
- A deployment failed.
- A manager approved a purchase.
- A sales opportunity changed its status.

Events are important because they can trigger processes.

A recurring schedule is also a trigger, as are external system notifications and manual requests.

### 2.3 Activities

An activity is something performed to achieve an intended result.

Examples:

- Verify a customer's identity.
- Calculate an invoice.
- Review a pull request.
- Contact a prospective customer.
- Rotate a compromised credential.

Some activities are entirely executable through deterministic code. Others require human judgment. Others may use an AI agent.

### 2.4 Rules

Rules establish what is allowed, required, prohibited or selected.

For example:

> An invoice above ₹100,000 requires approval from a department manager.

This rule doesn't need an LLM to make the decision.

Given a validated invoice amount and the configured approval policy, a deterministic rules engine can evaluate the requirement.

### 2.5 Resources

Activities consume or require resources.

These might include:

- Human working hours.
- Software agent execution.
- Model tokens.
- API calls.
- Compute.
- Money.
- Inventory.
- Permissions.
- Organizational capacity.

This introduces an economic dimension: every operation has a cost, and potentially a measurable benefit.

### 2.6 Outcomes

An operation should produce a result that can be evaluated.

For example:

| Activity | Observable outcome |
|---|---|
| Verify lead | Qualified or disqualified lead, with evidence. |
| Review code | Findings, severity, approval or rejection. |
| Process invoice | Validated, rejected or exception result. |
| Investigate security alert | Confirmed incident, false positive or unresolved. |
| Run campaign | Leads, conversions, expenditure and attributed revenue. |

We can combine these ideas into one foundational expression:

\[
\text{Work} =
\text{State}
+
\text{Events}
+
\text{Activities}
+
\text{Rules}
+
\text{Resources}
+
\text{Outcomes}
\]

This is a conceptual decomposition, not a mathematical identity.

It gives us a useful test: whenever we encounter a new term in agentic engineering, we should ask which of these fundamental elements it describes.

## 3. The vocabulary: seven concepts that must not be confused

Let's establish the basic definitions first.

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    <title size="lg">1. SDD — Specification-Driven Development</title>
    **Defines what should be built and why.**

    It is a development methodology in which specifications, requirements, acceptance criteria and constraints guide implementation.

    Analogy: The engineering drawings and manufacturing requirements for a product.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">2. Workflow</title>
    **Defines how work moves from one state to another.**

    It describes activities, dependencies, decisions, parallel work, events, exceptions and completion conditions.

    Analogy: The production route through the factory.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">3. Policy and business rules</title>
    **Define what is permitted, required or prohibited.**

    They govern decisions, eligibility, thresholds, permissions, spending limits and approvals.

    Analogy: Factory operating regulations and quality tolerances.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">4. Skill</title>
    **Defines how to perform a particular kind of task.**

    It packages procedural knowledge, instructions, examples, scripts and supporting resources.

    Analogy: A specialist's work instruction or standard operating procedure.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">5. Agent harness</title>
    **Provides the runtime in which an agent operates.**

    It manages the model interaction, context, tools, tool execution, permissions, approvals and session state.

    Analogy: A workstation, its equipment, safety interlocks and operator console.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">6. Process/workflow engine</title>
    **Executes and tracks the process.**

    It manages process instances, state transitions, events, schedules, retries, timers, approvals and durable progress.

    Analogy: The factory's production control system.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">7. Software factory / enterprise factory</title>
    **Combines the elements into an operating production system.**

    A software factory specializes in producing and maintaining software. Your proposed enterprise factory would execute processes across many organizational functions.

    Analogy: The entire manufacturing plant and its operating organization.
  </box>
</box>

The distinction between an agent and its harness is not merely terminology. Microsoft's Agent Framework and VS Code documentation describe a harness as the runtime scaffolding that connects a model to context and tools, manages the agent loop and state, and handles approval policies. The model reasons and requests actions; the harness coordinates their execution. <Cite refs={["turn901061search0","turn901061search1"]}/>

One more term is worth adding: an **evaluation harness**.

That is different from an agent harness. It is the repeatable testing environment used to run an agent against representative scenarios, collect traces and measure whether it behaved correctly. We will need both kinds.

## 4. How the seven concepts fit together

Let's use a concrete example: processing a new enterprise sales lead.

A prospective customer submits an enquiry.

1. The business process says how an enquiry should be handled.
2. The workflow engine creates a workflow instance and controls its progress.
3. Business rules determine eligibility, territory, consent requirements and qualification thresholds.
4. A research skill tells an agent how to investigate the company.
5. The agent harness provides the model, context, tools and permitted execution environment.
6. The agent returns a structured research result with evidence.
7. Deterministic validators evaluate the result, and the workflow engine decides which transition is permitted.
8. The factory records the result, time, cost and business impact.

Here's the important distinction:

**The skill tells the agent how to perform research. The workflow decides whether research is needed and what happens afterward. The policy decides what is allowed. The harness runs the agent. The engine controls the business process.**

<box border radius="lg" padding={3} gap={2}>
  <title size="lg">How one task travels through the system</title>
  <box background="surface-secondary" radius="md" padding={2}>
    **Event:** New sales lead received
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary"/>
  </box>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={2}>
    **Workflow engine:** Create case and select the lead-processing process.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary"/>
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    **Policy engine:** Check territory, consent and eligibility.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary"/>
  </box>
  <box background="rgba(217,119,6,0.08)" radius="md" padding={2}>
    **Agent task:** Research the company using the approved research skill and tools.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary"/>
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    **Validation:** Check required fields, evidence, source freshness and policy restrictions.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary"/>
  </box>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={2}>
    **Workflow transition:** Qualified, rejected or sent for human review.
  </box>
</box>

An LLM can help interpret a company's website or summarize its business. It does not need to decide whether the company is permitted to receive marketing emails, which geographic sales territory owns it, or whether a salesperson is authorized to offer a particular discount.

Those should be explicit rules.

---

## 5. What SDD actually contributes

SDD stands for *Spec-Driven Development* or *Specification-Driven Development*. The terminology is used somewhat differently by different practitioners, but the common idea is that a structured specification guides implementation instead of treating the initial prompt as sufficient instructions.

The website you linked, [Spec-Driven AI](https://specdriven.ai/), presents this as a cycle of constitution, specification, clarification, planning, task decomposition and implementation. That is a useful conceptual introduction, not a universal formal standard. <Cite refs={["turn175956view4","turn755902search2"]}/>

### The traditional problem

Suppose you say:

> Build a sales dashboard.

A coding agent might create a dashboard with charts, tables and filters. It may look excellent but still fail to solve the actual business requirement.

What kind of sales dashboard?

Who uses it?

Which sales stages exist?

What does revenue mean?

Are cancellations excluded?

How is the data reconciled?

What permissions apply?

Without answers, implementation is a guessing exercise.

### SDD changes the starting point

Instead of starting with code, create a sequence of increasingly precise artifacts.

<box border radius="lg" padding={3} gap={2}>
  <list connector="solid" marker="number" gap={2}>
    <list-item>
      **Constitution**

      Persistent principles and constraints governing the project.
    </list-item>
    <list-item>
      **Specification**

      What needs to be built, who needs it and what outcomes are required.
    </list-item>
    <list-item>
      **Clarification**

      Resolve ambiguities, edge cases and missing requirements.
    </list-item>
    <list-item>
      **Plan**

      Technical architecture, data models, dependencies and implementation choices.
    </list-item>
    <list-item>
      **Tasks**

      Break the work into small, ordered, verifiable units.
    </list-item>
    <list-item>
      **Implementation**

      Build the system and verify it against the specification.
    </list-item>
    <list-item>
      **Convergence**

      Check whether the implementation and its requirements have actually converged.
    </list-item>
  </list>
</box>

### Spec Kit is an example of putting this into practice

<row align="center" gap={3}>
  <AsyncImage query="GitHub Spec Kit logo specification driven development" aspectRatio="1:1" maxWidth="80px"/>
  <box flex="1" gap={1}>
    **<Entity value="GitHub Spec Kit" category="software" disambig="Open-source specification-driven development toolkit"/>**

    <text color="secondary" size="xs">[Official repository](https://github.com/github/spec-kit) · [Documentation](https://github.github.io/spec-kit/)</text>
  </box>
</row>

Its current documented minimal process is:

`/speckit-constitution → /speckit-specify → /speckit-plan → /speckit-tasks → /speckit-implement → /speckit-converge`

The more extensive path inserts clarification, checklist and analysis stages. Its commands run as agent skills, with the user reviewing stage outputs rather than treating all stages as one uninterrupted generation. <Cite refs={["turn857193view8","turn986639search9"]}/>

An additional interesting feature is its idea-assessment workflow:

`Intake → Research → Define → Shape → Decide`

It can end with `go`, `needs-clarification` or `kill`. That is particularly relevant to the distinction we've been developing in PUFE: sometimes the right outcome is not implementation, but a better understanding or a decision not to proceed. <Cite refs={["turn857193view10"]}/>

**The limitation:** SDD does not by itself make development deterministic. It improves the quality of inputs and intermediate artifacts. The agent still interprets the specification and generates code probabilistically. Testing and enforcement mechanisms must independently check the result.

Also, the links `specdriven.ai` and `speckit.org` are separate web properties. For the behaviour and commands of GitHub Spec Kit, I would use the canonical GitHub repository and its documentation as the reference rather than treating every site using the Spec Kit name as authoritative. <Cite refs={["turn786299view0","turn786299view6"]}/>

## 6. Workflows: the actual machinery of process execution

We need to go one level deeper into workflows because they will be central to your Factory Engine.

A workflow is not merely a list of instructions.

A proper workflow has:

- A starting condition.
- A defined input.
- Activities.
- Preconditions.
- State transitions.
- Decisions and branching.
- Dependencies.
- Timers and events.
- Failure and exception handling.
- Completion conditions.
- An execution history.

Let's take invoice processing.

```mermaid
flowchart TD
    A["Invoice received"] --> B["Register invoice"]
    B --> C["Extract invoice fields"]
    C --> D["Validate structure and totals"]
    D --> E{"Validation passed?"}
    E -->|No| F["Exception queue"]
    E -->|Yes| G["Match purchase order"]
    G --> H{"PO matches?"}
    H -->|No| F
    H -->|Yes| I{"Approval threshold?"}
    I -->|Manager approval required| J["Wait for manager"]
    I -->|Auto-eligible| K["Authorize payment"]
    J --> L{"Approved?"}
    L -->|No| M["Reject or return"]
    L -->|Yes| K
    K --> N["Execute payment"]
    N --> O["Reconcile and close"]
```

Notice that this workflow describes the business process, not the intelligence of the agents or software used in each activity.

At `Extract invoice fields`, we could use OCR, a deterministic parser, an LLM, or a combination.

The workflow remains the same.

This is the first major architectural insight:

**A business process should not need to be redesigned just because the technology used to perform one of its activities changes.**

### 6.1 Process definition versus workflow instance

These are two different things.

| Term | Example |
|---|---|
| Process definition | The approved invoice-processing procedure, version 3.2. |
| Workflow instance | Invoice INV-2026-001 being processed under version 3.2. |
| Activity | Validate invoice totals. |
| Task instance | The actual validation assigned to a particular executor. |
| Event | Purchase order match completed. |
| State | Awaiting manager approval. |
| Decision | Whether the invoice meets the automatic approval conditions. |
| Execution record | What happened during this particular run. |

A process definition is a reusable template. A workflow instance is one execution of that template with its own state, data and history.

This distinction is fundamental to building a 24/7 system. You might have thousands of instances running simultaneously against several approved versions of the same process.

### 6.2 Three important enterprise process standards

Here is where I think you should invest some learning time.

The Object Management Group (OMG) defines three complementary standards:

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    <title size="lg">BPMN — Business Process Model and Notation</title>
    **How does work flow?**

    Defines the process: activities, events, gateways, sequences, participants and interactions.

    Example: An invoice arrives, is validated, matched, approved and paid.

    <text color="secondary" size="xs">[OMG BPMN](https://www.omg.org/bpmn/)</text>
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">DMN — Decision Model and Notation</title>
    **How are business decisions made?**

    Defines decision logic, business rules, inputs, outputs and decision tables.

    Example: Which invoice approval level is required based on amount, department and risk?

    <text color="secondary" size="xs">[OMG DMN](https://www.omg.org/dmn/)</text>
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">CMMN — Case Management Model and Notation</title>
    **How do we manage work whose path cannot be completely predetermined?**

    Models evolving cases where actions depend on emerging information, circumstances and human decisions.

    Example: A complex security investigation with new evidence continually changing the appropriate next actions.

    <text color="secondary" size="xs">[OMG CMMN](https://www.omg.org/cmmn/)</text>
  </box>
</box>

These are particularly relevant to your goal because they separate prescribed processes, business decisions and adaptive knowledge work. OMG explicitly describes BPMN, DMN and CMMN as complementary standards. <Cite refs={["turn723502search0","turn901061search4","turn549199search1"]}/>

I would not assume every enterprise activity can be represented as a fixed linear workflow.

Some work is predictable. Some is governed by decision tables. Some is investigative and case-driven.

An enterprise factory needs all three modes.

### 6.3 Orchestration versus choreography

There is another distinction worth learning.

**Orchestration:** A central process controller coordinates the sequence of activities.

For example, the invoice workflow tells the validation service to run, waits for its result, and then decides whether approval is required.

**Choreography:** Independent participants react to events and coordinate through published messages, without one central controller commanding every step.

For example, when a customer is created, independent systems may respond by creating a CRM record, opening a billing profile and provisioning a support account.

You will probably need both.

Use orchestration when process order, approvals and accountability matter. Use event-driven choreography where independent systems need to react without becoming tightly coupled.

### 6.4 Workflow engines and durable execution

A workflow definition alone does not execute itself.

A workflow engine must:

- Start and persist workflow instances.
- Schedule tasks.
- Handle timers and incoming events.
- Coordinate retries.
- Maintain state.
- Handle failures and recovery.
- Record execution history.

This is why durable execution is a useful concept for your 24/7 architecture.

For example, Temporal defines durable execution as preserving a workflow's progress across failures, recording completed steps and replaying its recorded event history to restore execution state. It also distinguishes transient failures from permanent failures and normal negative business outcomes. <Cite refs={["turn549199search0","turn549199search5"]}/>

That last point is important.

An invoice being rejected is not a technical failure. A network timeout is a technical failure. An invoice waiting for approval is a normal business state.

The Factory Engine must understand these differences.

---

## 7. Harness: the agent's operating environment

Let's return to the harness.

Imagine you employ a specialist to research a company, write a report and update a CRM record.

That person needs:

- Information about the task.
- Access to approved sources.
- A computer and tools.
- Permissions.
- Procedures.
- A place to save work.
- A way to ask for help.
- A supervisor or authorization process.
- Records of what they did.

An agent harness provides the runtime equivalent.

It coordinates the interaction between the agent, model, tools, context, execution environment and session state.

<box border radius="lg" padding={3} gap={2}>
  **Agent harness — conceptual components**
  <box background="surface-secondary" radius="md" padding={2}>
    **Context assembly**

    Task, instructions, relevant records, history and skill material.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    **Model interface**

    Sends requests to a model and receives responses or tool requests.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    **Tool and capability interface**

    Defines which operations are available to the agent.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    **Permission and approval layer**

    Checks whether requested operations are allowed.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    **Execution environment**

    Provides the shell, filesystem, browser, container or other execution resources.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    **Session state and tracing**

    Records messages, tool calls, results, context and execution status.
  </box>
</box>

VS Code's description of agent harnesses makes this distinction particularly clear: a model requests actions, while the harness prepares model inputs, coordinates tool calls, applies permission and approval rules, and maintains session history. <Cite refs={["turn901061search0","turn901061search1"]}/>

### The agent loop

A typical agent session follows this pattern:

```mermaid
flowchart TD
    A["Receive task and context"] --> B["Model reasons"]
    B --> C{"Response or tool request?"}
    C -->|Tool request| D["Harness checks permissions"]
    D --> E{"Approved?"}
    E -->|No| F["Deny or request approval"]
    E -->|Yes| G["Execute tool"]
    G --> H["Capture result"]
    H --> B
    F --> B
    C -->|Final response| I["Return result"]
```

This loop is not inherently deterministic. The model may reason differently on repeated runs, select different tools or produce different content.

The harness provides a controlled execution environment, not guaranteed correctness.

### The most important thing about harnesses for your architecture

I would not make the harness the owner of business process state.

Its responsibility should be bounded to a particular agent execution.

The Factory Engine owns the business workflow. It creates a task, invokes the appropriate harness, receives the agent's result, validates the result and decides what happens next.

An agent cannot decide to promote itself, change the organization's approval thresholds or authorize a payment simply because the harness lets it call a tool.

**The harness governs agent execution. The Factory Engine governs enterprise work.**

# Part 2 — Skills, PStack, Matt Pocock and the agentic engineering ecosystem

## 8. What exactly is an Agent Skill?

An Agent Skill is a packaged unit of procedural knowledge that an AI agent can discover and use.

The open Agent Skills format uses a folder with a `SKILL.md` file, optionally accompanied by scripts, references, templates and other resources. It was originally developed by Anthropic and has since been published as an open format. <Cite refs={["turn723502search2","turn723502search3"]}/>

A simplified package might look like this:

```text
invoice-verification/
│
├── SKILL.md
│
├── scripts/
│   ├── validate-totals.py
│   └── normalize-invoice.py
│
├── references/
│   ├── invoice-policy.md
│   └── tax-rules.md
│
└── assets/
    └── verification-report-template.md
```

What do these components do?

| Component | Purpose |
|---|---|
| `SKILL.md` | Instructions for performing the task. |
| Scripts | Executable operations. |
| References | Domain knowledge and supporting information. |
| Assets | Templates and resources. |

Think of the skill as a specialist's work instruction, not as the complete workflow.

An agent might load an invoice-verification skill when assigned invoice verification. The skill explains the procedure; scripts perform certain operations; the harness exposes permitted tools.

### How skills are loaded

The open format supports progressive disclosure:

1. The agent discovers available skills from their descriptions.
2. When a skill appears relevant, it loads the complete instructions.
3. It follows those instructions and uses any bundled resources or scripts. <Cite refs={["turn723502search2","turn986639search4"]}/>

This is efficient because the agent doesn't need the entire enterprise's procedural library in its context for every task.

But there is an important limitation:

**A skill written in Markdown is an instruction to an agent, not a deterministic guarantee that the procedure will be followed.**

That distinction is essential to your Factory Engine.

A script can enforce a calculation. A schema validator can reject missing information. A policy engine can deny an unauthorized action. A Markdown instruction can tell the agent what it should do, but it cannot independently guarantee compliance.

## 9. Where PStack fits

<row align="center" gap={3}>
  <AsyncImage query="Cursor editor logo dark background" aspectRatio="1:1" maxWidth="72px"/>
  <box flex="1" gap={1}>
    **<Entity value="PStack by Lauren Tan (poteto)" category="software" disambig="AI coding agent engineering skills and workflow plugin"/>**

    <text color="secondary" size="xs">[Official source: Cursor plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)</text>
  </box>
</row>

PStack is especially interesting because it combines procedural skills, engineering principles, playbooks, agent delegation and more autonomous execution patterns.

It isn't merely a folder of independent prompts.

Its main entry point is `/poteto-mode`. It classifies the engineering task, selects a playbook and routes to other skills as needed. The current upstream README documents 22 playbooks and 24 engineering principles. <Cite refs={["turn960917search0","turn857193view5","turn857193view6"]}/>

### Its mental model

Think of PStack as an experienced engineering team lead who receives work and determines how a team should handle it.

For example:

| Playbook | What it teaches the agent to do |
|---|---|
| Investigation | Answer a technical question without unnecessarily changing code. |
| Bug fix | Reproduce, diagnose, fix and verify a defect. |
| Performance | Measure a baseline, identify bottlenecks and improve against the baseline. |
| Hillclimb | Repeatedly test improvements against one measured objective. |
| Feature | Implement new behaviour from a defined data shape. |
| Refactoring | Change structure while preserving behaviour. |
| Prototype | Build something cheaply to resolve a design question. |

It also documents more autonomous patterns:

- Independent PR execution.
- Parallel agent work.
- Multi-stage tasks.
- PR monitoring and recovery.
- Session pickup.
- Review of agent-generated work.

For example, its `autopilot-full` playbook coordinates independent PRs through verification and merging, while `autopilot-stack` retains an operator review step before landing the work. <Cite refs={["turn857193view4","turn175956view1"]}/>

### What PStack teaches us

There are several patterns I would pay particular attention to.

**1. A single entry point with task-specific routing**

The user should not need to choose from twenty different engineering skills. A routing layer can classify the request and select a relevant procedure.

**2. Work should be divided into explicit playbooks**

A bug fix and a feature implementation should not blindly follow identical procedures.

**3. Parallelism needs ownership and verification**

Parallel agents should have clearly bounded responsibilities, isolated working areas and an explicit integration process.

**4. Measure before optimizing**

Its performance and hillclimb playbooks encourage baseline measurement and evidence of improvement rather than accepting plausible-looking code.

**5. Engineering principles should be reusable**

The 24 principles include foundational thinking, attacking a flawed premise, minimizing unnecessary complexity and preferring small, high-quality changes. <Cite refs={["turn857193view6","turn960917search0"]}/>

### What I would not copy into your Factory Engine

PStack is designed around AI-assisted software engineering.

It uses model selection, model-driven routing and agent delegation. Its own README describes configuring different models for different roles and using multi-model review panels. <Cite refs={["turn175956view1","turn960917search0"]}/>

That makes it an excellent example of an agentic engineering methodology, but not the right authority for a general enterprise process engine.

I'd extract its reusable principles, not adopt its control model wholesale.

## 10. Where Matt Pocock's skills fit

<row align="center" gap={3}>
  <AsyncImage query="Matt Pocock TypeScript Total TypeScript logo" aspectRatio="1:1" maxWidth="72px"/>
  <box flex="1" gap={1}>
    **<Entity value="Matt Pocock's Agent Skills" category="software" disambig="Composable AI agent software engineering practices"/>**

    <text color="secondary" size="xs">[Official repository](https://github.com/mattpocock/skills)</text>
  </box>
</row>

Matt's collection takes a somewhat different approach.

Rather than centering everything around one integrated operating mode, it provides smaller, composable skills designed to address specific failure modes in agent-assisted engineering. <Cite refs={["turn960917search1","turn175956view0"]}/>

Some particularly relevant ones:

| Skill | Purpose |
|---|---|
| `grill-me` | Interview the user deeply until the design or plan is sufficiently understood. |
| `grill-with-docs` | Conduct that process while maintaining supporting documentation. |
| `domain-modeling` | Sharpen domain concepts, terminology and the project glossary. |
| `to-spec` | Turn a discussed change into a structured specification. |
| `to-tickets` | Break a specification or plan into trackable implementation tickets. |
| `tdd` | Use a red-green-refactor testing process. |
| `implement` | Implement specified work, using TDD and review practices. |
| `code-review` | Review changes against coding standards and specification requirements. |
| `research` | Investigate a question using high-trust primary sources. |

The repository also distinguishes user-invoked skills, which orchestrate work when explicitly requested, from model-invoked skills, which provide reusable practices the agent can activate when relevant. <Cite refs={["turn857193view0","turn857193view1","turn857193view2","turn857193view3"]}/>

### What Matt's skills teach us

I think three are especially important to your wider project.

**`grill-me`:** Before work begins, discover what the requester actually means. This reinforces our PUFE thinking.

**`domain-modeling`:** Build and continuously sharpen a shared vocabulary. This is highly relevant to PRT and enterprise process modelling.

**`tdd`:** Encode expected behaviour as tests before implementation. This moves part of the agent's intended behaviour into an independently verifiable form.

The repository's `to-spec`, `to-tickets` and `implement` skills also demonstrate how a conversation can become a specification, then a set of traceable work items, then verified implementation. <Cite refs={["turn857193view2","turn857193view3"]}/>

## 11. PStack versus Matt Pocock: the important difference

<box border radius="lg" padding={3} gap={3}>
  <grid columns={2} gap={3}>
    <grid-item>
      **PStack**

      <badge color="info">Integrated engineering playbooks</badge>

      <text size="sm">A lead-oriented system that classifies tasks, selects a workflow, routes skills, coordinates agents and supports longer autonomous runs.</text>
    </grid-item>
    <grid-item>
      **Matt Pocock**

      <badge color="success">Composable engineering practices</badge>

      <text size="sm">Smaller, focused procedures for clarification, modelling, specification, testing, implementation and review.</text>
    </grid-item>
  </grid>
  <divider color="subtle"/>
  **A useful combination**

  PStack can inspire the task router and integrated playbook concept.

  Matt's skills can inspire individual reusable procedures within those playbooks.
</box>

They overlap in some areas, such as TDD, teaching and specification work, but their overall organization differs.

And both depend on an agent interpreting and following instructions.

That is not a criticism. It is simply their operating model.

### The really important insight for your factory

You can think of a skill package as a **portable, versioned work-instruction package**.

But the Factory Engine needs another step:

Convert stable instructions into enforceable process logic wherever possible.

For example:

| Skill instruction | What the factory should eventually encode |
|---|---|
| Always reproduce a bug first. | Mandatory reproduction artifact or documented exemption. |
| Run all required tests. | Deterministic test execution and pass/fail gate. |
| Never exceed a spending threshold. | External policy evaluation and authorization check. |
| Verify a customer before processing a refund. | Identity-verification precondition in the workflow. |
| Check the evidence before declaring an issue resolved. | Evidence requirement enforced by closure policy. |
| Ask for approval before publishing. | Mandatory human approval state and an authorization token. |

The resulting process is no longer dependent on an agent remembering the instruction.

The skill can still guide the agent's work, but the engine enforces the parts that matter.

---

## 12. Skill packages as a managed enterprise capability library

I would go one step further and give the Factory Engine its own versioned capability-package registry.

A package could contain:

- Skills: procedural instructions.
- Rules: persistent operating requirements.
- Policies: executable authorization and eligibility rules.
- Scripts: deterministic helpers.
- Tools: external capabilities or API definitions.
- Templates: structured output formats.
- Schemas: input/output contracts.
- References: department-specific knowledge.
- Evaluations: test scenarios and expected properties.
- Evidence requirements: what the operation must demonstrate.
- Version and compatibility metadata.

These are not all equivalent kinds of artifacts. They should remain separately typed within the package.

### Where Tessl fits

<row align="center" gap={3}>
  <AsyncImage query="Tessl software factory logo" aspectRatio="1:1" maxWidth="72px"/>
  <box flex="1" gap={1}>
    **<Entity value="Tessl" category="software" disambig="Agent skill management and software factory automation platform"/>**

    <text color="secondary" size="xs">[Documentation](https://docs.tessl.io/) · [Pricing](https://tessl.io/pricing)</text>
  </box>
</row>

Tessl is worth studying because it combines several concepts we are discussing.

It treats agent context as software with a lifecycle: create, review, evaluate, version, distribute and maintain.

Its documentation distinguishes:

- Rules, which are always applied as context.
- Skills, which load when relevant.
- Plugins, which bundle skills and rules, and may include MCP servers and deterministic hooks.
- A registry for publishing and distributing these assets. <Cite refs={["turn175956view2","turn986639search5"]}/>

It also has an actual software-factory concept.

Its documented factory currently uses loops to turn a labeled GitHub issue or supported Linear issue into a PR, shepherd the PR through feedback and checks, and handle related changes. <Cite refs={["turn755902search1","turn355967view7","turn755902search3"]}/>

That is a useful production example of how:

`Trigger → Workflow loop → Agent skill → Pull request → Review → Feedback`

can be assembled into a working factory.

Its skill evaluation feature is also relevant: it compares agent performance on scenarios with and without a plugin, giving a way to test whether a skill improves the result. Its documentation describes versioning and publishing a skill after review and evaluation. <Cite refs={["turn355967view10","turn355967view11"]}/>

**My assessment:** Tessl is a useful reference for the skill registry, skill lifecycle, automated evaluation and narrow software-factory implementation. Its current factory is coding-oriented and agent-powered, not the broad deterministic enterprise process engine you are describing.

The pricing page currently lists Free at $0, Team at $100/month and Enterprise at custom pricing, with a shared credit model for agent sessions, evaluations and reviews. Its Enterprise offering advertises mandatory skills, publishing controls, audit logs, BYOK and self-hosted deployment options. These are current vendor-published features and prices, not an independent assurance of enterprise suitability. <Cite refs={["turn755902search0","turn175956view3"]}/>

# Part 3 — Your Factory Engine: a deterministic enterprise operating architecture

## 13. The fundamental design decision

I would frame your requirement as follows:

> The enterprise defines the work, the policy, the permissions, the acceptable outcomes and the economic objectives. The Factory Engine executes the defined process. Human workers, deterministic software and AI agents provide capabilities within that process.

This is a much stronger design than an autonomous AI agent that is simply told to run an entire department.

The distinction:

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    <badge color="danger">Architecture to avoid</badge>
    **LLM-driven enterprise**

    A central agent receives organizational requests, decides which processes to run, chooses tools, determines permissions and makes business decisions.

    <text color="secondary" size="sm">The business process is effectively hidden inside an LLM's instructions and reasoning.</text>
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <badge color="success">Architecture to pursue</badge>
    **Process-driven enterprise with agentic capabilities**

    A deterministic business engine owns process state, transitions, policies and authorization. The engine assigns narrowly scoped work to appropriate executors. Agents are one executor type among several.
    
    <text color="secondary" size="sm">The business process exists independently of the model, and every action is evaluated against explicit controls.</text>
  </box>
</box>

That is the central architectural distinction I would preserve.

### What happens when the LLM is removed?

This is a particularly good test of your design.

Suppose you switch off all LLM providers.

The factory should still be capable of:

- Receiving events.
- Creating work items.
- Executing deterministic processes.
- Applying business rules.
- Scheduling activities.
- Calling ordinary software services.
- Handling approvals.
- Enforcing spending and authorization limits.
- Validating outputs.
- Recovering from failures.
- Recording audit and economic data.
- Escalating unresolved activities.

Some activities may become unavailable because an AI capability has been disabled. The entire enterprise factory should not collapse.

I would make this a formal architectural acceptance test:

**The control plane must remain operational when all probabilistic reasoning providers are unavailable.**

---

## 14. An example: the same factory engine across different departments

Let's look at how this works without creating a different orchestration system for every department.

<box border radius="lg" padding={3} gap={3}>
  **A. Software engineering**

  <text color="secondary" size="xs">Trigger: New approved software requirement</text>

  `Specification → Technical plan → Tasks → Implementation → Tests → Review → Release`

  Agents might write code, explain architectural trade-offs or investigate failures. Deterministic tests, build gates and approval policies control progression.
  <divider color="subtle"/>
  **B. IT operations**

  <text color="secondary" size="xs">Trigger: Monitoring alert</text>

  `Alert → Classification → Severity decision → Diagnosis → Remediation → Verification → Closure`

  An agent might investigate logs and propose a remediation. The workflow determines whether the proposed action is permitted and whether a human must approve it.
  <divider color="subtle"/>
  **C. Security**

  <text color="secondary" size="xs">Trigger: Security finding</text>

  `Finding → Enrichment → Risk assessment → Assignment → Remediation → Security validation → Closure`

  Agents may research vulnerabilities or prepare patches. Severity thresholds, access restrictions, mandatory checks and incident-handling rules remain independently enforced.
  <divider color="subtle"/>
  **D. Marketing and lead generation**

  <text color="secondary" size="xs">Trigger: Campaign brief or lead-generation target</text>

  `Brief → Audience definition → Eligibility checks → Content preparation → Compliance review → Approval → Publication → Measurement`

  Agents may research audiences, prepare content and summarize results. Consent, brand, legal and campaign-budget policies remain governed externally.
  <divider color="subtle"/>
  **E. Sales**

  <text color="secondary" size="xs">Trigger: New lead or sales opportunity</text>

  `Intake → Deduplication → Qualification → Enrichment → Assignment → Engagement → Follow-up → Conversion`

  Agents may research accounts and draft communications. Territory, qualification and commercial authorization rules are deterministic.
  <divider color="subtle"/>
  **F. Accounts and finance**

  <text color="secondary" size="xs">Trigger: Invoice, payment request or reconciliation event</text>

  `Intake → Validation → Matching → Approval → Execution → Reconciliation → Audit`

  Extraction and exception analysis might use AI. Financial calculations, approval thresholds, payment permissions and reconciliation rules should be independently validated.
</box>

The same engine handles all six.

What changes is the process definition, decision model, policy configuration, capabilities and domain data.

This is how we avoid building six disconnected automation platforms.

## 15. A layered architecture for the Factory Engine

I would divide the system into five logical planes.

<box border radius="lg" padding={3} gap={3}>
  <title size="lg">Enterprise Factory Engine</title>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={3} gap={1}>
    **1. Business and process definition plane**

    Process definitions, BPMN/CMMN models, decision tables, policies, service objectives, department-specific requirements and approval models.
  </box>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={3} gap={1}>
    **2. Control and orchestration plane**

    Workflow engine, event routing, scheduling, process state, capability selection, resource allocation, task dispatch and execution authorization.
  </box>
  <box background="rgba(217,119,6,0.08)" radius="md" padding={3} gap={1}>
    **3. Execution and capability plane**

    Human workers, deterministic scripts, APIs, rules engines, software applications, AI agents, agent harnesses and skill packages.
  </box>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={3} gap={1}>
    **4. Assurance and observability plane**

    Validation, audit, provenance, event history, access control, security, financial accounting, quality and compliance evidence.
  </box>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={3} gap={1}>
    **5. Experimentation and improvement plane**

    Evaluation scenarios, experiments, performance comparisons, capability promotion, policy changes, skill evolution, optimization and business impact measurement.
  </box>
</box>

These are logical separation boundaries. We can later decide whether they should be independent services, modules or a combination.

### 15.1 Business and process definition plane

This is where an enterprise encodes how it works.

The business should be able to define:

- Processes.
- Activities.
- Inputs and output contracts.
- State transitions.
- Decision rules.
- Policies.
- Exceptions.
- Approval requirements.
- Roles and responsibilities.
- Success criteria.
- Business KPIs.

This plane is particularly important because your factory should not require an engineer to hard-code every business process.

It needs a process-definition system that can represent and version organizational procedures.

The standards to investigate here are BPMN, DMN and CMMN.

### 15.2 Control and orchestration plane

This is the actual engine.

Its responsibility is to determine:

- What work is eligible to run.
- What process definition and version apply.
- What activity is ready.
- Which dependencies must be completed.
- Which executor has the appropriate capability.
- Which policy checks must pass.
- Whether human approval is required.
- What happens after completion, rejection or failure.
- What resources may be allocated.

Most importantly, the process engine—not the LLM—owns workflow state.

### 15.3 Execution and capability plane

This is where skills and harnesses enter.

An activity might be executed through:

| Executor | Example |
|---|---|
| Deterministic function | Calculate invoice totals. |
| Rules engine | Apply payment eligibility rules. |
| External service | Update the CRM. |
| Human | Approve a payment. |
| AI agent | Research a company or summarize a report. |
| Agent plus skill | Conduct technical code review using a specific engineering methodology. |

I would introduce a **Capability Registry**.

Every executor advertises its available capabilities, requirements and restrictions.

A task can request a capability such as:

`research_company`, `validate_invoice`, `review_code`, `classify_security_finding` or `draft_campaign_copy`.

The engine resolves that capability to an eligible executor.

That is different from asking an LLM which agent should do the work.

### 15.4 Assurance and observability plane

Every execution should have a traceable identity.

At minimum, record:

- Process definition and version.
- Workflow instance.
- Task and activity IDs.
- Input and output references.
- Executor identity and version.
- Skill and policy versions.
- Start, completion and wait times.
- Decisions and authorization checks.
- Tool calls and external side effects.
- Validation results.
- Retry and exception history.
- Human interventions.
- Direct operating costs.
- Final business outcome.

A completed task should not simply say `success`.

It should provide evidence of why it is considered successful.

### 15.5 Experimentation and improvement plane

This is what turns a static automation system into an improving factory.

The system should be able to compare:

- Process version A against process version B.
- Skill version 1 against skill version 2.
- Agent configuration A against configuration B.
- Human-assisted execution against automated execution.
- Different allocation strategies.
- Different validation methods.

But it should never treat a higher completion count as proof of business improvement.

The important outcome is whether the enterprise is measurably better off.

---

## 16. What does deterministic really mean here?

I want to clarify an important point before we get deeper into architecture.

An enterprise process contains things outside the system's control:

- People may respond late.
- APIs may fail.
- External data may change.
- Model outputs may vary.
- Financial services may report delayed results.
- Events may arrive twice or out of order.

So the system cannot guarantee that every end-to-end execution produces exactly the same real-world outcome.

What we can make deterministic is the **control logic given the same recorded inputs, state, policy versions and event history**.

For example:

Given:

- Invoice amount = ₹150,000.
- Approval threshold = ₹100,000.
- Department = Procurement.
- Invoice validation = Passed.
- Policy version = 4.

The policy engine should consistently determine that the invoice requires the designated higher-level approval.

The LLM should not have discretion to override that result.

For external execution, we also need:

- Idempotency to prevent duplicate side effects.
- Durable execution state.
- Retry and timeout policies.
- Explicit exception paths.
- Event deduplication.
- Compensation or reversal processes where appropriate.
- Reconciliation against the system of record.

The durable-execution approach described by Temporal is a useful technical reference for this kind of reliability. <Cite refs={["turn549199search0","turn549199search5"]}/>

# Part 4 — Agent trust, experimentation and economic improvement

## 17. The trust and promotion system

This is one of the more interesting parts of your proposal.

You want agents to improve their standing through demonstrated performance, and eventually be trusted with more responsibility.

I agree with the idea, but I would avoid a single global trust score attached to an agent.

An agent can be excellent at researching software libraries but unreliable at making financial classifications. It might be good with one skill version and worse after that skill changes.

Trust needs to be contextual.

### 17.1 Trust should be measured per capability

I would model trust as a relationship among:

- Agent identity.
- Model and model version.
- Skill package and version.
- Tool permissions and version.
- Harness version.
- Process and policy versions.
- Task class.
- Operating environment.
- Risk classification.

For example:

An agent has demonstrated strong performance researching vendors under one approved tool set and process. That does not automatically authorize it to approve vendor contracts or make payments.

So rather than:

`Agent A = 95% trusted`

We should be able to say:

`Agent A + Skill B v2 + Research task class + Approved tools = eligible for supervised research execution`

That is much more meaningful.

### 17.2 Measure different dimensions independently

| Dimension | What it measures |
|---|---|
| Task correctness | Did the task produce the correct result? |
| Process compliance | Did it follow the approved procedure? |
| Policy compliance | Did it respect authorization and restrictions? |
| Evidence quality | Are its claims adequately supported? |
| Reliability | Does it complete the task consistently? |
| Tool integrity | Were tools used correctly, without unauthorized side effects? |
| Calibration | Does it express uncertainty appropriately? |
| Efficiency | How much time and cost did execution consume? |
| Recovery | Can it recover from errors and handle exceptions appropriately? |

These should not automatically be collapsed into one number.

A very high task success rate does not compensate for one serious unauthorized financial action.

### 17.3 Promotion tiers

I would introduce a capability-specific promotion ladder.

<box border radius="lg" padding={3} gap={3}>
  <list connector="solid" marker="number" gap={2}>
    <list-item>
      **Unqualified**

      Newly registered capability. Only offline evaluation and isolated testing permitted.
    </list-item>
    <list-item>
      **Sandbox-qualified**

      Has passed defined test scenarios and basic security and process-compliance checks.
    </list-item>
    <list-item>
      **Shadow execution**

      Receives real tasks and generates proposed results, but does not perform consequential production actions.
    </list-item>
    <list-item>
      **Supervised execution**

      Can perform bounded work with human review or approval.
    </list-item>
    <list-item>
      **Limited autonomy**

      Can execute preauthorized tasks within explicit operational boundaries.
    </list-item>
    <list-item>
      **Expanded autonomy**

      Eligible for a wider set of activities after additional evidence and authorization.
    </list-item>
  </list>
</box>

A promotion should require evidence, not just the passage of time or a rising score.

It should also have automatic demotion and suspension rules.

For example, policy violations, unusual failure rates, significant model changes or a security incident may immediately suspend a capability's authorization.

### 17.4 A critical safety rule

An agent must not promote itself.

The agent may propose that it is ready for more responsibility, but the Factory Engine must determine promotion eligibility through its independent evaluation and governance mechanisms.

Likewise, an LLM must never be the sole judge of its own quality.

---

## 18. How the factory improves itself

I would design a dedicated continuous-improvement cycle.

```mermaid
flowchart TD
    A["Collect execution evidence"] --> B["Identify performance problem or opportunity"]
    B --> C["Generate improvement hypothesis"]
    C --> D["Define measurable success criteria"]
    D --> E["Create candidate process / skill / policy version"]
    E --> F["Run offline evaluation"]
    F --> G{"Evaluation passed?"}
    G -->|No| H["Reject or revise candidate"]
    H --> C
    G -->|Yes| I["Shadow execution"]
    I --> J["Compare with current baseline"]
    J --> K{"Material improvement without unacceptable risk?"}
    K -->|No| H
    K -->|Yes| L["Authorize canary promotion"]
    L --> M["Monitor production outcomes"]
    M --> N{"Promotion criteria met?"}
    N -->|No| O["Rollback or suspend"]
    N -->|Yes| P["Approve new version"]
    P --> A
    O --> A
```

The key idea is to separate:

- Finding an opportunity to improve.
- Designing a candidate improvement.
- Testing it.
- Authorizing it.
- Deploying it.
- Measuring its actual effect.

These are separate operations.

### Example: improve lead qualification

Suppose the current process costs ₹80 per lead and produces a 12% qualification rate.

A candidate research skill and agent configuration is developed to improve the process.

We need to compare:

| Metric | Current version | Candidate version |
|---|---:|---:|
| Cost per lead | ₹80 | To be measured |
| Qualification rate | 12% | To be measured |
| False qualification rate | Baseline required | To be measured |
| Sales acceptance rate | Baseline required | To be measured |
| Human review time | Baseline required | To be measured |
| Policy violations | Baseline required | Must not regress |

The improvement should be accepted only if it delivers the agreed business benefit while respecting the required quality and risk thresholds.

The exact values are illustrative; the important point is that we need a comparable baseline.

### 18.1 Separate the kinds of improvement

A new result could come from different types of change:

| Improvement type | Example |
|---|---|
| Process improvement | Remove an unnecessary approval step. |
| Policy improvement | Clarify lead qualification eligibility. |
| Skill improvement | Improve how company research is conducted. |
| Agent improvement | Change the model or its bounded configuration. |
| Tool improvement | Use a more reliable CRM interface. |
| Allocation improvement | Assign research to a cheaper eligible executor. |
| Measurement improvement | Improve how qualified leads are defined. |

We should version these changes independently wherever possible.

Otherwise, we will not know what actually caused an improvement or regression.

## 19. Economic observability: the business has to see what the factory produces

This is a major difference between your proposed system and a collection of AI agents.

I would require every process definition to have an economic and operational measurement model.

### Output metrics versus outcome metrics

These must be distinct.

| Department | Output metric | Business outcome |
|---|---|---|
| Software | PRs completed | Reduced defects, deployment lead time and maintenance cost |
| IT | Incidents handled | Reduced outage duration and service disruption |
| Security | Vulnerabilities processed | Reduced risk and remediation exposure |
| Marketing | Campaigns published | Incremental qualified pipeline or revenue |
| Lead generation | Leads collected | Qualified opportunities and conversion |
| Sales | Calls and proposals sent | Revenue, margin and win rate |
| Accounts | Invoices processed | Lower processing cost, fewer errors and timely reconciliation |

A factory that processes ten thousand tasks without improving business outcomes is not necessarily successful.

### 19.1 Unit economics

Every process should be able to report something like:

\[
\text{Cost per successful outcome}
=
\frac{\text{Total attributable process cost}}
{\text{Number of validated outcomes}}
\]

Total attributable process cost may include:

- Human time.
- Model usage.
- Compute.
- API and external service charges.
- Tool licenses.
- Rework.
- Exception handling.
- Review and approval.
- Failure recovery.

And we should separately estimate benefits:

\[
\text{Net benefit}
=
\text{Measured benefit}
-
\text{Incremental operating cost}
\]

The difficult part is attribution.

For example, an increase in sales after a new lead-generation workflow does not necessarily prove that workflow caused the increase. We need appropriate baselines and, where possible, controlled comparisons.

### 19.2 What every process run should reveal

I would want the enterprise to be able to answer:

- What did this process cost?
- What business outcome did it produce?
- How long did it take?
- How much work was performed by humans?
- How much was performed by agents?
- How much was deterministic automation?
- Where did time get consumed?
- How much rework occurred?
- Which exceptions were raised?
- What was the quality of the final outcome?
- Did it improve on the previous process version?

This is the foundation of an economically observable factory.

---

# Part 5 — Bringing all the concepts together

## 20. The relationships in one table

This is the table I would keep as a permanent reference while learning and designing the Factory Engine.

| Concept | Primary question | Artifact or system output |
|---|---|---|
| PUFE / problem formulation | Are we solving the right problem? | Validated problem representation |
| SDD | What are we building, and why? | Specification, architecture plan, acceptance criteria |
| BPMN / CMMN | How does the business work proceed? | Process or case definition |
| DMN / policy engine | Which decisions and rules apply? | Decision tables and enforceable policies |
| Workflow engine | What happens next? | Persisted workflow instance and task transitions |
| Agent Skill | How should an agent perform this task? | Versioned procedural package |
| Tool / API | What operation can be performed? | Executable capability |
| Agent | What reasoning or judgment can be provided? | Proposed result, analysis or action request |
| Agent harness | How does the agent execute? | Managed agent session and trace |
| Evaluation harness | How do we test whether it works? | Repeatable evaluation results |
| Software factory | How do we produce and maintain software? | Code, tests, PRs, releases |
| Enterprise Factory Engine | How does the enterprise execute and improve its work? | Business outcomes, execution records and operational improvements |

There's a useful way to remember all of this:

- SDD is how we specify the factory's software.
- BPMN/CMMN are ways to describe how work should flow.
- DMN and policy systems describe the decisions that govern that flow.
- Skills capture specialist procedures.
- Harnesses run agent sessions.
- Workflow engines execute the process.
- A factory combines everything into a production system.

These are complementary, not competing approaches.

## 21. The exact place of skills in your future Factory Engine

I would not make PStack or Matt Pocock's skill directories directly executable as enterprise processes.

I would introduce an abstraction called a **Capability Package**.

A package might contain different types of artifacts:

<box border radius="lg" padding={3} gap={2}>
  **Capability Package — `enterprise-lead-research`**

  <box background="surface-secondary" radius="md" padding={2}>
    `skill/` — Research procedure for the agent.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `scripts/` — Deterministic data normalization and checks.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `schemas/` — Structured input and output contracts.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `references/` — Sales research methodology and evidence requirements.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `tools/` — Approved research and CRM capabilities.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `policies/` — Permission restrictions and data handling rules.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `evals/` — Test cases and quality evaluation criteria.
  </box>
  <box background="surface-secondary" radius="md" padding={2}>
    `manifest/` — Version, dependencies, compatibility and ownership.
  </box>
</box>

The workflow references the package when it needs that capability.

The agent harness loads its relevant skill instructions.

The execution gateway exposes its permitted tools.

The assurance system validates the outputs.

The evaluation system tests the package before it is promoted.

This means you could install or update a skill without rewriting the entire workflow, provided the skill continues to satisfy its interface and quality contract.

It also allows you to treat skills as versioned enterprise assets rather than miscellaneous Markdown files scattered across developers' machines.

---

# Part 6 — How I recommend learning this: experimentation before architecture

I don't think the best way to learn this is to read twenty different agent frameworks and then attempt to assemble an architecture.

You should discover the concepts by constructing small systems that reveal the differences.

The most effective approach would be to use one simple business process throughout the experiments and progressively add capabilities.

## 22. The learning laboratory

Let's use an invoice-processing process as our recurring example because it contains deterministic calculations, policies, external integrations, human approvals and possible AI tasks.

<box border radius="lg" padding={3} gap={3}>
  <title size="lg">Experiment 0 — The manual factory</title>
  <badge color="success">No AI, no code required</badge>

  Describe how an organization receives and processes an invoice.

  Start with the simplest possible paper process:

  `Receive → Check → Approve → Pay → Reconcile`

  Then identify:
  - Who performs each activity?
  - What information is needed?
  - What rules apply?
  - Which activities can happen in parallel?
  - What happens when validation fails?
  - Where is authorization required?

  **Discovery:** You will realize that a business process exists independently of any software or AI agent.
  <divider color="subtle"/>
  <title size="lg">Experiment 1 — The deterministic workflow</title>
  <badge color="info">Introduce state and process execution</badge>

  Implement or model the invoice process using explicit states and transitions.

  Use deterministic input data and fixed business rules.

  **Test:** Submit the same invoices repeatedly. Does the engine make the same decision when the inputs, current state and policy version are identical?

  Then introduce:
  - Duplicate invoice events.
  - Invalid inputs.
  - Network failures.
  - Delayed approvals.
  - Process restarts.

  **Discovery:** State machines, idempotency, retries, event history and durable execution become concrete rather than abstract vocabulary.
  <divider color="subtle"/>
  <title size="lg">Experiment 2 — Add business rules</title>
  <badge color="info">Introduce DMN and policy evaluation</badge>

  Move the invoice approval logic into explicit decision tables.

  Vary invoice amounts, departments, supplier status and risk conditions.

  Test whether every combination produces the expected decision.

  **Discovery:** Process orchestration and business decision logic are different responsibilities.
  <divider color="subtle"/>
  <title size="lg">Experiment 3 — Add a skill package</title>
  <badge color="info">Introduce Agent Skills</badge>

  Create a simple invoice-verification skill.

  Compare the result of the same task:
  - With no skill.
  - With a skill.
  - With a skill and deterministic validation scripts.

  Use identical test inputs where possible.

  **Discovery:** Instructions can improve behaviour, but instructions and enforced rules are not the same thing.
  <divider color="subtle"/>
  <title size="lg">Experiment 4 — Add an agent harness</title>
  <badge color="info">Introduce agent runtime</badge>

  Give an agent access to a bounded set of invoice tools.

  It can extract information, investigate discrepancies and generate a structured result.

  It cannot approve or pay invoices.

  **Test:** Try malformed outputs, unapproved actions, missing evidence and tool failures.

  **Discovery:** The harness runs the agent, while the workflow and policy systems govern its authority.
  <divider color="subtle"/>
  <title size="lg">Experiment 5 — Add the factory</title>
  <badge color="info">Introduce 24/7 execution</badge>

  Add an event source, queue, scheduler, multiple concurrent workflow instances, persistent history and execution monitoring.

  **Test:** Stop a worker while it is processing an invoice. Restart the runtime. Does the workflow recover without issuing duplicate payments?

  **Discovery:** A long-running production system needs durable state, resource management and controlled side effects—not just an agent loop.
  <divider color="subtle"/>
  <title size="lg">Experiment 6 — Add evaluation and promotion</title>
  <badge color="info">Introduce improvement and trust</badge>

  Create a second version of the invoice-verification skill.

  Evaluate both against the same representative scenarios.

  Use shadow execution before allowing the new version to perform supervised production work.

  **Discovery:** Agent capability can be measured, compared and gradually promoted without allowing the agent to grant itself authority.
</box>

One learning rule is worth following across all seven experiments:

**Never add two new architectural concepts at once unless you already understand the behaviour of each independently.**

That way, when something fails, we know which concept we are investigating.

## 23. A few discovery questions to ask yourself during every experiment

Rather than memorize definitions, try to answer these from the behaviour you observe.

**About SDD**

- Could an implementation pass its tests but still fail the business requirement?
- Which requirements can be machine-verified?
- Which require human judgment?
- What happens when the specification changes after implementation?

**About workflows**

- Does every action need a preceding action?
- Which activities can happen in parallel?
- What happens when an event occurs twice?
- What happens when the process waits for a human for three days?

**About skills**

- Can two different agents use the same skill package?
- Can you evaluate whether a skill improves performance?
- What happens when a skill instructs an agent to do something that policy prohibits?
- Which parts should become deterministic scripts instead?

**About harnesses**

- Who controls the available tools?
- Can an agent act outside its assigned task?
- What state survives a runtime restart?
- How can an execution be stopped or recovered?

**About factories**

- How many workflow instances can run simultaneously?
- How do we know which version of a procedure was executed?
- How do we attribute operating cost to a business result?
- How do we know that the latest version is actually better?

These questions are more useful than memorizing ten framework names.

---

# Part 7 — The 24/7 Factory as an operating system

## 24. Three levels of architecture

I would distinguish three things in the eventual design.

| Level | Definition |
|---|---|
| **Factory Engine** | The reusable platform that defines, schedules, governs, executes and measures work. |
| **Enterprise Factory Instance** | One organization's configured environment, including its departments, processes, policies, capabilities and integrations. |
| **Factory Process** | A particular business process running inside that instance. |

This separation is important.

You should not have to develop a new orchestration engine for every enterprise. The core engine should be reusable, while the enterprise instance contains its own operational configuration and process definitions.

For example, one enterprise might have:

- Software engineering factory.
- IT operations factory.
- Security operations factory.
- Marketing factory.
- Sales factory.
- Finance and accounts factory.

They share the same underlying execution, governance, evidence and economic infrastructure.

They do not necessarily share the same business rules, data model, approval authority or process definitions.

## 25. How a task should actually execute

Here is the execution model I would aim for:

```mermaid
flowchart TD
    A["Event / Scheduled trigger / Human request"] --> B["Factory intake"]
    B --> C["Validate and create work item"]
    C --> D["Resolve applicable process version"]
    D --> E["Deterministic workflow engine"]

    E --> F["Evaluate preconditions and policies"]
    F --> G["Select eligible capability"]
    
    G --> H{"Executor type?"}
    H -->|Deterministic| I["Script / Function / API"]
    H -->|Human| J["Human work queue"]
    H -->|Agent| K["Agent harness"]

    K --> L["Agent returns typed result"]
    I --> M["Result envelope"]
    J --> M
    L --> M

    M --> N["Validate output and evidence"]
    N --> O{"Acceptance conditions met?"}

    O -->|No| P["Retry / Exception / Human review"]
    P --> E

    O -->|Yes| Q["Commit permitted business action"]
    Q --> R["Record state transition and audit"]
    R --> S["Measure cost and business outcome"]
    S --> T["Experimentation and improvement"]
```

There are two especially important rules.

**Rule 1: Agents submit results or action requests.**

They don't directly modify the enterprise's authoritative process state.

**Rule 2: Every consequential action goes through an authorization and execution gateway.**

That gateway checks identity, permissions, scope, policy, approval and idempotency before allowing the action.

This should apply even when an agent has called a seemingly harmless tool.

### 25.1 A 24/7 factory doesn't mean 24/7 agent sessions

This is another important economic insight.

The factory should continuously monitor events, deadlines, schedules and outstanding work.

But its agents should normally be invoked on demand.

A workflow waiting for manager approval should be persisted and idle. It should not consume an agent session for three days waiting for someone to click Approve.

A workflow waiting for a payment confirmation should resume when the relevant event arrives.

This is where durable workflow execution, queues and event-driven processing become essential.

The continuous operation belongs to the factory runtime, not necessarily to continuously active LLMs. <Cite refs={["turn549199search0","turn549199search5"]}/>

## 26. Process packages and capability packages

I would eventually maintain two related but separate package registries.

**Process Package**

Describes an entire business process:

- Process definition.
- Decision tables.
- Policy references.
- State model.
- Input/output contracts.
- Approval requirements.
- Exception handling.
- KPI definitions.
- Required capabilities.
- Evaluation scenarios.

**Capability Package**

Describes a reusable capability:

- Skills.
- Scripts.
- Tools.
- Domain references.
- Schemas.
- Harness requirements.
- Permissions required.
- Evaluation scenarios.
- Version and dependency metadata.

A process package can reference many capability packages. A capability package can be used by multiple processes.

This creates reusable components without entangling an organization's complete business process with one particular agent's instructions.

## 27. The trust model must apply to capability packages too

It isn't only agents that should earn trust.

A skill may become worse after an update. A tool may become unreliable. A process definition may introduce a regression.

Therefore, promotion and trust should apply to independently versioned components:

- Agent and model configuration.
- Skill package.
- Tool adapter.
- Policy version.
- Process definition.
- Validation procedure.

A change in one should trigger targeted reevaluation of the dependent components.

For example, a new version of an invoice-verification skill might be excellent at extracting values but worse at identifying suspicious invoices.

The factory should be able to detect that specific regression rather than simply declaring the whole agent better because its average evaluation score increased.

---

# Part 8 — What I would study first

I don't want you to spend months exploring agent frameworks before understanding the underlying enterprise machinery.

Here is the learning sequence I recommend.

<box border radius="lg" padding={3} gap={3}>
  <title size="lg">Learning path</title>
  <list connector="solid" marker="number" gap={3}>
    <list-item>
      **State machines, events and process execution**

      Learn states, transitions, events, commands, timers, retries, idempotency, process instances and durable execution.

      Reference: [Temporal — Durable Execution](https://docs.temporal.io/durable-execution)
    </list-item>
    <list-item>
      **Enterprise process modelling**

      Learn BPMN, DMN and CMMN. Understand processes, decisions, cases, gateways, events, participants and exception flows.

      References: [BPMN](https://www.omg.org/bpmn/), [DMN](https://www.omg.org/dmn/), [CMMN](https://www.omg.org/cmmn/).
    </list-item>
    <list-item>
      **Specification-driven development**

      Learn requirements, acceptance criteria, traceability, technical planning and specification-to-implementation workflows.

      Reference: [GitHub Spec Kit](https://github.com/github/spec-kit).
    </list-item>
    <list-item>
      **Agent Skills and procedural knowledge**

      Learn skill anatomy, progressive disclosure, package structure, metadata, scripts, versioning and skill evaluation.

      Reference: [Agent Skills specification](https://agentskills.io/).
    </list-item>
    <list-item>
      **Agent harnesses**

      Learn model loops, context construction, tool calls, handoffs, permissions, state, sandboxing, tracing and guardrails.

      References: [VS Code Agent Harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses), [Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/concepts/harness).
    </list-item>
    <list-item>
      **Agentic engineering playbooks**

      Study how practitioners encode engineering discipline and coordinate agents.

      References: [PStack](https://github.com/cursor/plugins/tree/main/pstack), [Matt Pocock Skills](https://github.com/mattpocock/skills).
    </list-item>
    <list-item>
      **Factories, skill registries and continuous improvement**

      Study versioned skills, automated loops, process execution, evaluation, deployment and measurable improvements.

      Reference: [Tessl documentation](https://docs.tessl.io/).
    </list-item>
  </list>
</box>

I would use the links as learning references, not as a list of technologies we have already decided to adopt.

---

## 28. My recommendation for the actual research and experimentation order

There are three layers I want us to understand before we begin designing a Factory Engine specification.

**First: the science of executing work.**

We should understand process modelling, event-driven architectures, durable execution, decision engines, policies and state machines.

**Second: the science of executing work through agents.**

We should understand Agent Skills, harnesses, tool interfaces, bounded autonomy, evaluation and agent orchestration.

**Third: the economics and governance of operating a factory.**

We should understand measurement, resource allocation, risk, authorization, auditability, experimentation, promotion and continuous improvement.

The order matters. If we begin with agents, it is easy to build an architecture where agents inadvertently become responsible for process control, even though that is exactly what you want to avoid.

---

## 29. The first experiment I want us to perform

Before we study all the frameworks, I recommend one small exercise that will establish whether we share the same mental model.

Let's design a very simple sales-lead qualification process in two versions.

<box border radius="lg" padding={3} gap={2}>
  **Version A — Traditional deterministic automation**

  A lead enters the system. Rules check its territory, consent, required fields and existing CRM records. A predefined qualification formula calculates eligibility. A human receives the result.

  <divider color="subtle"/>
  **Version B — Agent-assisted automation**

  The same process runs, but an agent researches the company using an approved skill, gathers supporting evidence and proposes a qualification result. Deterministic validation and business rules evaluate that proposal before the process proceeds.

  <divider color="subtle"/>
  **What we compare**

  - Correctness.
  - Missing information.
  - Human time consumed.
  - Cost per validated lead.
  - Processing time.
  - Policy compliance.
  - Quality of the resulting sales opportunities.
</box>

This one experiment will help establish:

- Which tasks genuinely need an LLM.
- Which tasks should remain deterministic.
- What a skill contributes.
- What the harness contributes.
- What the workflow engine contributes.
- How the factory measures economic improvement.

We will not assume that Version B is better. The experiment must establish whether the added agent capability improves the business outcome enough to justify its cost and risk.

---

## 30. One final architectural principle

I would put this at the top of the eventual Factory Engine constitution:

> **The Factory Engine is the deterministic authority for organizational work execution. Agents are bounded, replaceable capabilities that operate within explicitly defined business processes, permissions, policies and measurable acceptance conditions. No agent is the authority over the factory that executes it.**

This has a major consequence.

You are not building a system that automates departments by putting an LLM in charge of each department.

You are building a system that encodes how the enterprise operates and provides a controlled way to allocate humans, software and AI capabilities to that work.

And I think that is the much more interesting engineering problem.

**My recommended immediate next topic is state machines, events, transitions and durable execution.** We should get those concepts deeply clear through a small example before moving into BPMN, DMN, agent harnesses and Factory Engine design.
