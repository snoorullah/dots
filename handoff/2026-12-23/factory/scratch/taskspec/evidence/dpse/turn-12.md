# Turn 12

## USER

okay. i'll read this later. but right now, how would this change if we added an enterprise grade ERP and good number of self hosted tools like Forgejo, Authentik, and many more tools and truly want the Factory to be submerged and work in realtime with the company and its workers? including BI and analytics tools and so much more.

## ASSISTANT

The integration model is taking shape: the ERP and specialist tools remain authoritative in their domains; the factory coordinates across them. The crucial addition is an **event and data integration fabric**, with separate synchronous APIs, asynchronous business events and analytical data flows. I'm now connecting that to identity, employee experience, security boundaries and what “real time” should actually mean.

# The Enterprise Factory — deeply integrated with the organization

This changes the architecture quite significantly.

What we were previously describing as a Factory Engine now needs to evolve into something closer to an **Enterprise Operating and Execution Fabric**.

The difference is that the factory would no longer receive work only through explicitly submitted tasks. It would continuously observe relevant business events, understand the state of organizational operations, coordinate activities across enterprise systems, and make its capabilities available to both human workers and automated processes.

Imagine this:

- A customer order enters the ERP.
- The factory detects the order.
- It checks credit, inventory, delivery capacity and applicable business rules.
- It coordinates procurement or production if necessary.
- It assigns work to the relevant departments.
- Forgejo receives software-related work if an application change is needed.
- The IT and security systems receive their respective tasks.
- Workers see the activities relevant to them.
- The ERP remains authoritative for the order, inventory and financial records.
- BI receives the resulting operational and financial information.
- The factory measures the cost, time, quality and business outcome of the entire process.

No employee needs to manually tell the factory to begin each of these activities. The organization itself produces the events that initiate the processes.

That's a substantially different ambition from an AI coding factory.

## 1. Change the mental model: from factory to enterprise nervous system

I would use three analogies to understand this.

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    <title size="lg">A. The nervous system</title>
    **The organization produces signals; the factory coordinates responses.**

    An order, incident, customer enquiry, payment or employee request is a signal. The factory receives relevant signals, identifies what they mean operationally, and coordinates the appropriate response.

    But the factory isn't the ERP, CRM or security tool. Those systems continue to own their respective responsibilities.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">B. The central railway signalling system</title>
    **The factory coordinates movement without owning every train.**

    Multiple departments and software systems perform work independently. The factory manages process coordination, dependencies, permissions and handoffs.

    It should know which work can proceed, which must wait, and which requires authorization.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <title size="lg">C. The enterprise's operating fabric</title>
    **The organization remains distributed, but its operations become observable and coordinated.**

    A worker can continue using Forgejo, the ERP, a CRM, an accounting tool or a security console. The factory coordinates activities across them without requiring everyone to abandon their existing interfaces.
  </box>
</box>

The most important architectural decision follows from these analogies:

**The factory must integrate with the enterprise, not attempt to replace the enterprise's existing operational systems.**

That means ERP, identity, source control, ticketing, HR, accounting, BI and other systems remain independent systems with their own responsibilities.

The Factory Engine becomes the coordination, execution, assurance and improvement layer across them.

---

## 2. The biggest new concept: systems of record versus systems of execution

We need to distinguish four categories of enterprise software.

| Category | Responsibility | Examples |
|---|---|---|
| Systems of record | Maintain authoritative business information. | ERP, accounting, HRIS, CRM. |
| Systems of work | Provide specialized operational environments. | Forgejo, issue trackers, security platforms, ITSM. |
| Systems of execution | Coordinate processes and perform assigned work. | Factory Engine, workflow runtimes, rules engines, agents. |
| Systems of insight | Analyze operational and business performance. | Data warehouses, BI, reporting and analytics. |

These categories can overlap. An ERP might have its own workflow engine, and an ITSM system may also be a system of record for incidents.

But separating these responsibilities helps us decide where information should originate, where actions should be executed and where decisions should be recorded.

### A practical example

Suppose an employee requests a new laptop.

- HRIS establishes who the employee is and their organizational role.
- Authentik handles identity and authentication.
- ERP or procurement manages the purchase requisition, vendor and financial commitments, depending on the organization's configuration.
- Inventory software records available equipment.
- ITSM manages the service request.
- The Factory Engine coordinates the end-to-end fulfilment process.
- The employee's manager provides required approval.
- BI measures fulfilment time, cost and service quality.

The factory doesn't become the authoritative owner of every record.

It coordinates the process and preserves the relationships between these systems.

This is a critical distinction because otherwise we would accidentally build a second ERP, second CRM, second ITSM system and second identity system inside the factory.

## 3. Add a new architectural plane: enterprise integration

Previously, we had five logical planes. With an ERP and a large self-hosted ecosystem, I would introduce a dedicated **Enterprise Integration and Interoperability Plane** between the organization's systems and the Factory Engine.

This is not just a collection of API connectors.

It needs to manage the continuous exchange of information, events, commands and identity context between independently operating systems.

### The revised architecture

```mermaid
flowchart TB
    subgraph ENTERPRISE["Enterprise systems and people"]
        ERP["ERP / Finance / Procurement"]
        HR["HRIS / Workforce"]
        CRM["CRM / Marketing / Sales"]
        DEV["Forgejo / CI / Software"]
        SEC["Security / ITSM / Monitoring"]
        BI["BI / Analytics"]
        PEOPLE["Employees / Managers"]
    end

    subgraph INTEGRATION["Enterprise integration plane"]
        API["API Gateway / Connectors"]
        EVENTS["Event Bus / Event Streaming"]
        CDC["Webhooks / CDC / Polling"]
        ID["Identity Federation / Provisioning"]
        MAP["Canonical IDs / Data Mapping"]
    end

    subgraph FACTORY["Enterprise Factory"]
        INTAKE["Event and Work Intake"]
        PROCESS["Process / Case / Workflow Engine"]
        POLICY["Decision and Policy Engine"]
        CAP["Capability Registry"]
        EXEC["Execution Gateway"]
        HUMAN["Human Work and Approval"]
    end

    subgraph WORKERS["Execution capabilities"]
        AGENTS["AI Agents / Skills / Harnesses"]
        CODE["Scripts / Services / APIs"]
        HUMANS["Human Workers"]
    end

    subgraph ASSURANCE["Assurance and intelligence"]
        AUDIT["Business Audit / Provenance"]
        OBS["Operational Observability"]
        LAKE["Operational Data / Warehouse"]
        EXP["Evaluation / Experimentation"]
    end

    ERP <--> API
    HR <--> API
    CRM <--> API
    DEV <--> API
    SEC <--> API

    ERP --> CDC
    HR --> CDC
    CRM --> CDC
    DEV --> CDC
    SEC --> CDC

    CDC --> EVENTS
    EVENTS --> INTAKE
    API <--> EXEC
    ID --> PROCESS

    INTAKE --> PROCESS
    PROCESS <--> POLICY
    PROCESS <--> CAP
    PROCESS <--> HUMAN

    CAP --> EXEC
    EXEC <--> AGENTS
    EXEC <--> CODE
    EXEC <--> HUMANS
    HUMAN <--> PEOPLE

    PROCESS --> AUDIT
    EXEC --> OBS
    EVENTS --> LAKE
    ERP --> LAKE
    CRM --> LAKE
    DEV --> LAKE
    LAKE --> BI
    AUDIT --> EXP
    OBS --> EXP
    EXP --> PROCESS
```

The most significant change is that the factory now participates in the organization's continuous operational information flow.

It can observe changes, correlate them with existing work, initiate processes and measure the outcomes.

But it must retain a clear boundary between observing a system, proposing an action and being authorized to execute that action.

---

## 4. Establish an enterprise event architecture

This is the concept I would study particularly carefully.

If you want the factory to operate in real time with dozens of enterprise systems, you need a reliable mechanism through which systems publish events and other systems react to them.

This is called *event-driven architecture*.

Think of it as the nervous system from the earlier analogy.

A customer updates an address in the ERP. The ERP publishes an event. Several interested systems can react independently:

- CRM may update the customer view.
- Logistics may reconsider an active delivery.
- The Factory Engine may identify affected workflows.
- Analytics may update customer-related metrics.
- A notification service may inform a relevant employee.

The ERP doesn't need to know all of these consumers.

Apache Kafka describes event streaming as capturing, storing, processing and routing events from systems such as databases, services and applications. It also supports replay and retrospective processing of stored event streams. <Cite refs={["turn172778search0","turn172778search5"]}/>

### 4.1 Commands versus events

This is a fundamental distinction.

| Command | Event |
|---|---|
| `ApprovePurchaseOrder` | `PurchaseOrderApproved` |
| `CreateRepository` | `RepositoryCreated` |
| `AssignEmployeeToTask` | `EmployeeAssignedToTask` |
| `ReleasePayment` | `PaymentReleased` |
| `RevokeAccess` | `AccessRevoked` |

A command expresses an intention to perform an action.

An event records that something happened.

A command might be rejected. An event should describe a fact that has already occurred in the context of its producer.

This leads to a powerful rule:

**The factory may receive events from many systems, but consequential commands must pass through the target system's authorized command interface.**

For example, don't publish a `PaymentReleased` event to make the ERP release a payment. Send an authorized payment command to the ERP; subsequently consume its payment-confirmation event.

### 4.2 Normalize events without erasing their origins

Different applications have different event formats.

Forgejo calls its repository notifications webhooks and provides headers identifying the event type and delivery. Its documentation includes repository event payloads and configurable organization-wide hooks. <Cite refs={["turn336379search0","turn288659search6"]}/>

Frappe, which underpins ERPNext, provides REST/RPC integration, configurable document-event webhooks and realtime Socket.IO events. <Cite refs={["turn288659search2","turn288659search0","turn288659search7"]}/>

The factory should not build independent business-process logic around every application's native event format.

I recommend normalizing incoming events into a common envelope, while retaining the original payload.

The <Entity value="CloudEvents" category="software" disambig="CNCF event metadata specification"/> specification is a useful starting point. Its standard event attributes include:

- `id`: unique event identity within its source.
- `source`: origin of the event.
- `type`: event category.
- `subject`: affected object.
- `time`: occurrence time, when available.
- `specversion`: version of the event format.

The specification explicitly allows consumers to recognize duplicate deliveries using the source and event ID combination. <Cite refs={["turn743725search0","turn743725search1","turn743725search3"]}/>

A conceptual normalized event could look like this:

```json
{
  "specversion": "1.0",
  "id": "evt-98231",
  "source": "forgejo/the-employer/a-work-project",
  "type": "com.enterprise.repository.pull_request.opened",
  "subject": "repository/a-work-project/pull/142",
  "time": "2026-12-08T14:30:00Z",
  "data": {
    "repository": "a-work-project",
    "pull_request": 142,
    "author": "developer-17"
  }
}
```

This is illustrative, not a Forgejo-native payload.

It gives DPSE a standard event envelope while preserving the source's identity and original event details.

### 4.3 The event-processing contract

Every integration connector should account for:

- Duplicate event delivery.
- Delayed event delivery.
- Out-of-order events.
- Unavailable source systems.
- Malformed payloads.
- Schema changes.
- Authentication failures.
- Event replay.
- Failed event processing.

For example, receiving the same invoice-created event three times must not result in three payment workflows.

That requires idempotent event consumers and persistent event identities.

I would also introduce an integration dead-letter queue, where events that repeatedly fail processing can be investigated without disappearing.

### 4.4 Three different integration paths

I would not make every interaction go through the same mechanism.

<box border radius="lg" padding={3} gap={3}>
  **Path 1 — Synchronous API**

  Use when a caller needs an immediate answer or authorization result.

  Example: Can this user access this customer's financial information?

  <text color="secondary" size="xs">Request → API → Response</text>
  <divider color="subtle"/>
  **Path 2 — Asynchronous event stream**

  Use when other systems need to react to something that happened.

  Example: A purchase order was approved, so procurement and fulfilment processes can proceed.

  <text color="secondary" size="xs">Producer → Event broker → Multiple consumers</text>
  <divider color="subtle"/>
  **Path 3 — Data synchronization / CDC**

  Use when changes in operational databases need to be captured for other purposes, especially analytical projections.

  Example: Continuously update the warehouse from ERP changes.

  <text color="secondary" size="xs">Source database → CDC connector → Data platform</text>
</box>

The third approach is particularly interesting when a system has no sufficiently rich event interface.

For systems you control, the transactional outbox pattern is valuable. It ensures a business change and the corresponding event record are committed together, so a downstream consumer does not miss the event simply because the application failed between two separate writes. Debezium documents an outbox event router for capturing these records and publishing them. <Cite refs={["turn336379search1","turn336379search6"]}/>

For an existing ERP, I would prefer its official API, webhook or integration interface. CDC should be used only where the vendor and deployment model support it safely. I would never make the Factory Engine dependent on directly modifying an ERP's internal database tables.

---

## 5. ERP becomes an important operational anchor—but not the master of everything

There is a subtle point here.

An ERP is usually an integrated system for managing core resources and transactions. But it doesn't necessarily own every piece of enterprise information.

For example:

| Business information | Likely authoritative system |
|---|---|
| Purchase orders and procurement transactions | ERP / procurement system |
| General ledger and financial postings | ERP / accounting system |
| Inventory | ERP / inventory management |
| Employee employment status | HRIS / ERP, depending on deployment |
| User authentication | Authentik or the enterprise IdP |
| Repository and pull-request state | Forgejo |
| Security incidents | Security/ITSM platform |
| Customer relationship records | CRM |
| Workflow execution history | Factory Engine |
| Cross-system process performance | Factory analytics platform |
| Agent evaluation and promotion evidence | Factory governance system |

We need a concept called **authoritative data ownership**.

For each important business entity and attribute, the enterprise must establish which system owns it.

For example:

An employee's department might be sourced from HRIS. Their login identity might exist in Authentik. Their software contributions might exist in Forgejo. Their assigned work might exist in the Factory Engine.

All four refer to the same person, but none should silently overwrite the others' authoritative information.

### 5.1 Introduce a canonical enterprise identity map

The factory will need to understand that different systems refer to the same underlying entity.

For example:

```text
Employee
 ├── HRIS employee ID: EMP-1042
 ├── Authentik user ID: user-882
 ├── Forgejo username: noor-dev
 ├── ERP employee ID: E-1042
 └── Factory principal ID: principal-73
```

Likewise, a customer might be represented differently in ERP, CRM, support and billing.

The factory should maintain cross-system identity mappings without insisting that all tools use the same internal IDs.

This will be part of an **Enterprise Context Model**.

I'd introduce these common entities:

- Organization
- Legal entity
- Department
- Business unit
- Employee
- External party
- Customer
- Supplier
- Product
- Service
- Asset
- Project
- Contract
- Order
- Invoice
- Payment
- Repository
- Incident
- Work item

These are not intended to replace the ERP's data model. They provide the shared vocabulary needed for cross-system coordination.

### 5.2 The factory should maintain operational projections

Consider an order that spans ERP, inventory, procurement, logistics and support.

Instead of copying every system's entire database into the Factory Engine, maintain a smaller operational representation:

```text
Order #10082
   │
   ├── ERP order reference
   ├── Inventory reservation reference
   ├── Procurement request reference
   ├── Logistics shipment reference
   ├── Customer support case reference
   └── Factory workflow instance
```

This representation lets the factory understand the end-to-end process while the original systems remain authoritative for their records.

I would call this an **Enterprise Operational Context Graph**.

It is related to what we were developing with PRT, but it has a different purpose:

| PRT | Enterprise Operational Context Graph |
|---|---|
| Models a problem and the reasoning around it. | Models real business entities, operational relationships and process context. |
| Contains claims, evidence, assumptions and formulations. | Contains customer, employee, supplier, order, service and system references. |
| Represents how the system understands a problem. | Represents how the enterprise's operational information connects. |
| Can hold competing hypotheses. | Can hold cross-system identity and relationship mappings. |

The two should connect, but they must not become the same graph.

---

## 6. Authentik becomes an enterprise identity foundation

<row align="center" gap={3}>
  <AsyncImage query="Authentik identity provider logo" aspectRatio="1:1" maxWidth="72px"/>
  <box flex="1" gap={1}>
    **<Entity value="Authentik" category="software" disambig="Open-source identity provider and single sign-on platform"/>**

    <text color="secondary" size="xs"><Link url="https://docs.goauthentik.io/" title="Official documentation"/></text>
  </box>
</row>

In this architecture, Authentik is no longer just a login solution for a few self-hosted applications.

It can become the central identity provider through which employees authenticate to the integrated ecosystem.

Its documented capabilities include OAuth2/OIDC, SAML, LDAP, application providers, external identity sources and user/group provisioning. <Cite refs={["turn743725search4","turn288659search1","turn743725search5"]}/>

But there is an important distinction:

**Authentication, identity management, authorization and business approval are four different responsibilities.**

| Concern | Responsibility |
|---|---|
| Authentication | Is this person or service who it claims to be? |
| Identity lifecycle | Is this identity active, suspended or removed? |
| Authorization | Is this identity permitted to perform this operation on this resource? |
| Business approval | Has the authorized decision-maker approved this particular action? |

Authentik can provide the identity and authentication foundation, with role and group management for access to applications and Authentik-managed resources. Its application providers and policies help control access to integrated applications. <Cite refs={["turn288659search3","turn288659search4","turn288659search12"]}/>

The Factory Engine still needs its own authorization enforcement for business operations.

For example:

An authenticated user may have access to the accounting application, but that does not mean they can approve every payment.

### 6.1 We need three identity classes

I would distinguish:

**Human identities:** employees, managers, contractors and external users.

**Service identities:** connectors, integration workers, process engines and scheduled jobs.

**Agent identities:** agent instances or agent execution principals with explicitly bounded permissions.

The agent should not inherit an employee's full identity and permissions merely because that employee submitted the original request.

Instead, use explicit delegation:

- Who initiated the task?
- Which agent is executing it?
- What operation is delegated?
- What resources can it access?
- On whose behalf?
- For how long?
- Can it create further delegated authority?

This is where on-behalf-of delegation and scoped OAuth tokens become important architectural subjects.

A useful rule would be:

**An agent gets the permissions needed for the task, not the permissions possessed by the person who requested it.**

---

## 7. Forgejo becomes part of the enterprise development environment

<row align="center" gap={3}>
  <AsyncImage query="Forgejo git forge logo" aspectRatio="1:1" maxWidth="72px"/>
  <box flex="1" gap={1}>
    **<Entity value="Forgejo" category="software" disambig="Self-hosted Git collaboration and development platform"/>**

    <text color="secondary" size="xs"><Link url="https://forgejo.org/docs/latest/" title="Official documentation"/></text>
  </box>
</row>

Forgejo becomes much more than a place where the coding agents submit changes.

The Factory Engine can observe and coordinate development work using its API and webhooks.

For example:

<box border radius="lg" padding={3} gap={2}>
  **Forgejo event integration**

  <box background="surface-secondary" radius="md" padding={2}>
    Developer opens an issue in Forgejo.
  </box>
  <icon name="arrow-down" color="secondary"/>
  <box background="surface-secondary" radius="md" padding={2}>
    Forgejo publishes an issue event.
  </box>
  <icon name="arrow-down" color="secondary"/>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={2}>
    Factory Engine identifies the repository, project, owner, issue type and applicable process.
  </box>
  <icon name="arrow-down" color="secondary"/>
  <box background="surface-secondary" radius="md" padding={2}>
    It creates or updates the relevant work item, applies process policies and determines the next activity.
  </box>
  <icon name="arrow-down" color="secondary"/>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={2}>
    Software workflow proceeds: specification → tasks → implementation → tests → review → merge.
  </box>
</box>

It can also connect development events to the wider enterprise.

For example:

A security team reports a critical vulnerability against a deployed service.

That could initiate:

- A security incident process.
- A software remediation process.
- A change-management process.
- A deployment approval process.
- A customer communication process, if required.

The Factory Engine maintains the relationships among these tasks, while Forgejo remains authoritative for repository, branch and pull-request state.

Forgejo's documentation covers repository webhooks and API integration, and its v17 release introduced expanded workflow-job webhook notifications. That makes it useful as an event-producing system, not merely a passive code repository. <Cite refs={["turn336379search0","turn288659search6","turn288659search14","turn288659search15"]}/>

# Part 4 — BI, analytics and organizational intelligence

## 8. BI becomes an independent feedback and measurement system

<row align="center" gap={3}>
  <AsyncImage query="Apache Superset analytics dashboard logo" aspectRatio="1:1" maxWidth="72px"/>
  <box flex="1" gap={1}>
    **<Entity value="Apache Superset" category="software" disambig="Open-source business intelligence and data visualization platform"/>**

    <text color="secondary" size="xs"><Link url="https://superset.apache.org/docs/" title="Official documentation"/></text>
  </box>
</row>

This is where the factory starts becoming economically observable at an organizational level.

You don't just want a dashboard showing how many agent tasks ran.

You want to understand how the organization is performing and whether the factory is improving it.

That requires bringing together information from multiple domains.

For example, the following might all be required to measure lead-generation efficiency:

- Marketing campaign expenditure.
- Lead acquisition source.
- CRM qualification status.
- Sales opportunity conversion.
- ERP customer revenue.
- Actual gross margin.
- Agent and human processing costs.

No individual system contains all this information.

### 8.1 Introduce a dedicated enterprise data platform

I would distinguish three data environments:

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    **Operational systems**

    ERP, Forgejo, CRM, HRIS, ITSM and other tools.

    They process the organization's day-to-day transactions.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary"/>
  </box>
  <box gap={1}>
    **Operational integration and projections**

    Event streams, data synchronization, process projections and cross-system entity mappings.

    They provide an integrated view of operational activity.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary"/>
  </box>
  <box gap={1}>
    **Analytical data platform**

    Data warehouse or lakehouse, historical event data, semantic definitions, analytical transformations and governed metrics.
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary"/>
  </box>
  <box gap={1}>
    **BI and decision support**

    Superset, dashboards, reports, business intelligence, performance analysis and management decision support.
  </box>
</box>

The BI platform should primarily read from analytical stores, rather than continuously querying the ERP's transactional database for everything.

For a concrete self-hosted example, Apache Superset connects to numerous database engines and provides visualization, SQL analysis and a lightweight semantic layer for defined metrics and dimensions. <Cite refs={["turn172778search4","turn336379search12"]}/>

### 8.2 Why the semantic layer is important

Imagine three departments all report revenue.

Marketing reports attributed revenue.

Sales reports closed-won deal value.

Finance reports recognized revenue.

They might all call the metric `revenue`, but those numbers mean different things.

The factory should not silently combine them.

We need a centrally governed business metric catalogue:

| Metric | Definition | Authoritative inputs |
|---|---|---|
| Qualified leads | Leads meeting the agreed qualification definition | CRM |
| Bookings | Confirmed commercial contract value | CRM / ERP |
| Recognized revenue | Revenue recognized under the accounting policy | General ledger |
| Gross margin | Revenue less defined cost components | ERP / finance |
| Lead acquisition cost | Attributable acquisition expenditure / qualifying leads | Marketing + CRM + finance |
| Invoice processing cost | Attributable process expenditure / validated invoices | ERP + factory accounting |
| Mean time to resolution | Defined resolution duration across incidents | ITSM + factory |
| Agent cost per accepted task | Attributable agent execution cost / accepted tasks | Factory execution records |

Every metric should have:
- A formal definition.
- An accountable owner.
- Its source data.
- Its calculation.
- Its dimensions and filters.
- Its update frequency.
- Its quality conditions.
- Its version history.

This is particularly important because your factory itself will use these metrics to determine whether to promote process or capability improvements.

### 8.3 Distinguish three types of analytics

| Analytics type | Purpose | Example |
|---|---|---|
| Operational analytics | Understand what is happening now. | Which orders, incidents and approvals are currently delayed? |
| Business analytics | Understand how the organization is performing. | Which sales channels deliver the highest margin? |
| Factory analytics | Understand how the factory performs. | Which process versions deliver the best validated business outcomes per unit cost? |

These three should be connected but not conflated.

For example, a security team's high task completion rate does not necessarily imply reduced organizational security risk.

You need actual outcome evidence to establish the latter.

---

## 9. Separate operational observability from business audit

I would actually introduce two complementary forms of history.

### A. Technical observability

This is about understanding software execution.

OpenTelemetry provides a vendor-neutral standard framework for collecting traces, metrics and logs. Context propagation allows signals from different services to be connected into distributed traces. <Cite refs={["turn172778search2","turn336379search8","turn172778search9"]}/>

Example:

An ERP event triggers a Factory workflow, which invokes an agent, which queries Forgejo and creates an issue.

A distributed trace should help you investigate:

- Which component was slow?
- Where did the request fail?
- How many retries occurred?
- Which downstream systems were called?
- Which service consumed the resources?

### B. Business and governance audit

This is about understanding what happened in the organization.

For example:

- Which workflow authorized an invoice payment?
- Which policy version was evaluated?
- Which manager approved the action?
- Which agent proposed the result?
- What evidence supported the decision?
- Which ERP transaction was created?
- What was the financial impact?
- Who authorized a policy change?

Technical tracing cannot answer these questions by itself.

A successful HTTP request does not prove that the associated business action was authorized.

### C. Link the two

Every cross-system execution should have correlatable identifiers:

- `enterprise_id`
- `process_instance_id`
- `work_item_id`
- `activity_id`
- `trace_id`
- `correlation_id`
- `causation_id`
- `initiating_principal`
- `executing_principal`

This allows an auditor to start with a financial transaction and trace it back through the entire business process and all technical execution activity.

I would regard this as one of the Factory Engine's most important capabilities.

---

# Part 5 — Truly integrating with the workers

## 10. The factory should live where the work already happens

This is another significant change.

You don't want employees to have to open a new Factory application for every activity.

The factory should make itself available through the tools people already use.

For example:

- A software developer sees a generated work item and its status from the Forgejo workflow or a linked workbench.
- A finance manager sees an approval request linked to the corresponding ERP invoice.
- A security analyst sees investigation tasks alongside their existing incident records.
- A sales representative receives a qualified lead in their CRM queue.
- A department manager sees outstanding approvals and process exceptions in a unified inbox.

I would create three human-facing interfaces.

| Interface | Purpose |
|---|---|
| Enterprise workbench | Unified view of assigned tasks, approvals, exceptions and deadlines. |
| Contextual integration | Relevant tasks and actions surfaced inside existing systems. |
| Management console | Process health, staffing, business outcomes, cost, risk and improvement. |

### 10.1 The employee's experience

Imagine a manager opens an invoice record in the ERP.

They see that it requires approval.

The factory has already:
- Received the invoice event.
- Verified the invoice.
- Matched the purchase order.
- Evaluated the applicable policy.
- Checked the manager's approval authority.
- Prepared the relevant evidence.

The manager receives the exact decision required, with supporting context.

They approve or reject it.

The manager's decision becomes a recorded business event. The Factory Engine resumes the workflow and sends the next authorized command to the ERP.

The ERP updates its own invoice state.

The manager does not need to understand the internal workflow orchestration.

**The factory should reduce coordination overhead, not introduce a second job-management burden for employees.**

### 10.2 Human authority remains explicit

A human approval is not just a notification followed by a button.

It needs:
- A defined decision.
- An authorized decision-maker.
- Sufficient evidence.
- A deadline or escalation policy.
- A recorded result.
- A link to the business object.
- A traceable identity.

A manager cannot approve an action simply because a workflow happened to notify them. Their authority must be independently checked.

## 11. Security and governance become cross-enterprise concerns

Once the factory can access ERP, financial systems, HR, source code, security infrastructure and employee data, the security model becomes much more important than it is in an isolated coding factory.

I would establish five separate control mechanisms.

### 11.1 Identity and authentication

Who is the principal?

- Employee.
- External contractor.
- Service account.
- Agent execution identity.
- Integration connector.

Authentik can provide a central identity foundation for supported applications using OIDC, SAML, LDAP and other integrations. <Cite refs={["turn743725search4","turn743725search5"]}/>

### 11.2 Authorization

What may this principal access or perform?

We need a policy engine that understands:

- Resource.
- Action.
- Principal.
- Department.
- Business context.
- Data classification.
- Environment.
- Scope.
- Applicable approval requirements.

This should be evaluated independently of whether an LLM thinks an action is appropriate.

### 11.3 Data governance

Which data may be read, modified, exported or passed into an AI model?

For example:

An agent researching a customer might be allowed to read public company information and selected CRM fields, but not employee payroll information or unrelated financial records.

### 11.4 Operational security

How are the following controlled?

- Credentials.
- API tokens.
- Secrets.
- Service accounts.
- Agent sandboxes.
- Network access.
- Tool permissions.
- Data exfiltration.
- Privileged operations.
- Temporary access.

### 11.5 Business governance

Which actions require approval, and who has the authority to approve them?

This needs to follow organizational responsibility structures and business policy, not simply application access.

<box border radius="lg" padding={3} gap={2}>
  **Example: Agent wants to release a payment**

  <list marker="number" gap={2}>
    <list-item>Agent identity is authenticated.</list-item>
    <list-item>Its capability is checked: payment preparation is allowed, direct release is not.</list-item>
    <list-item>Factory policy evaluates payment eligibility.</list-item>
    <list-item>Required manager approval is checked against current organizational authority.</list-item>
    <list-item>The authorized command is sent to the ERP.</list-item>
    <list-item>ERP confirms the payment transaction.</list-item>
    <list-item>The factory records the complete business and technical execution history.</list-item>
  </list>
</box>

The principle is that an agent may participate in a business process without inheriting unrestricted authority over it.

---

## 12. What does real-time actually mean?

We should be careful with the word *real-time*.

An enterprise does not have one universal latency requirement.

A newly opened security incident might need a response almost immediately. A dashboard displaying yesterday's gross margin does not.

I would define event and workflow service levels by business importance.

| Operational category | Illustrative expectation | Examples |
|---|---|---|
| Immediate interaction | Synchronous response | Authentication, policy authorization |
| Near-real-time operational | Seconds | Incidents, new orders, approvals, repository events |
| Short-delay coordination | Seconds to minutes | Lead enrichment, invoice workflows, procurement |
| Periodic analytics | Minutes to hours | Campaign performance, operational summaries |
| Batch and historical analysis | Scheduled | Financial consolidation, long-range process analysis |

These are design examples, not performance promises.

Every important process should define:
- Maximum acceptable event-to-processing delay.
- Maximum queue age.
- Allowed processing duration.
- Escalation threshold.
- Expected recovery behaviour.
- Acceptable data staleness.

### 12.1 Don't confuse real-time integration with global consistency

Suppose an ERP approves an order and publishes an event.

The factory receives it. Procurement creates a request. Inventory updates its reservation. Analytics updates an operational view.

These changes may happen at slightly different times.

That is normal in a distributed enterprise.

We should generally prefer explicit asynchronous coordination over attempting to make every independent system participate in one global database transaction.

For multi-system business processes, use durable orchestration with controlled retries, explicit completion conditions and compensating actions where appropriate.

For example, if a supplier rejects an order after stock was reserved, the factory may initiate a release-reservation process rather than pretending the original actions never occurred.

### 12.2 The three critical reliability controls

I would make these mandatory.

**Idempotency:** Duplicate events or repeated commands must not create duplicate business effects.

**Reconciliation:** Periodically compare the factory's process records with the authoritative records in connected systems.

**Replayability:** The factory should be able to reprocess retained events or rebuild projections without unintentionally repeating payments, emails or other external side effects.

Debezium's documentation provides a concrete example of durable change capture, while CloudEvents provides an event identity convention useful for duplicate detection. <Cite refs={["turn172778search12","turn336379search1","turn743725search0"]}/>

---

## 13. A connector architecture for dozens or hundreds of tools

We cannot realistically hard-code every integration into the central workflow engine.

That would create a tightly coupled, difficult-to-maintain system.

Instead, I would create a standardized **Enterprise Connector Framework**.

Every integration would have a common contract.

<box border radius="lg" padding={3} gap={2}>
  **Connector package**

  | Component | Responsibility |
  |---|---|
  | System identity | Identifies the connected application and instance. |
  | Authentication | Handles its supported authentication mechanism. |
  | Entity mapping | Maps external object identities to enterprise identities. |
  | Command interface | Defines supported operations. |
  | Query interface | Defines supported reads. |
  | Event interface | Defines events the integration can receive or publish. |
  | Schema mapping | Normalizes payloads and versions. |
  | Permissions | Defines minimum scopes and authorization requirements. |
  | Reliability | Retry, idempotency and error handling. |
  | Reconciliation | Detects missing or divergent information. |
  | Observability | Emits health, latency, error and audit information. |
</box>

For example:

<box border radius="lg" padding={3} gap={2}>
  **Forgejo connector**

  - Reads repositories, issues, pull requests and workflow states.
  - Subscribes to repository and workflow events.
  - Creates or updates authorized issues and pull requests.
  - Records external IDs and links to Factory work items.
  - Maps Git identities to enterprise principals.
  <divider color="subtle"/>
  **Authentik connector**

  - Resolves user and group identity.
  - Integrates authentication and application provisioning.
  - Observes relevant identity and access lifecycle events.
  - Connects authenticated principals to Factory identities.
  <divider color="subtle"/>
  **ERP connector**

  - Reads authoritative business objects.
  - Submits permitted business commands.
  - Consumes transaction and document events.
  - Maps customers, suppliers, orders, invoices and payments.
  - Supports reconciliation against the ERP's current state.
</box>

The ERP connector must respect the actual integration interfaces available in the selected ERP.

For example, Frappe provides standard REST resources and whitelisted RPC methods, configurable document-event webhooks, and client/server realtime publishing. This is an example of how one connector can expose different integration mechanisms without forcing the Factory Engine to understand the ERP's internal implementation. <Cite refs={["turn288659search2","turn288659search0","turn288659search7"]}/>

### The important design principle

A connector is an adapter, not the owner of business logic.

It should translate and expose capabilities. The business process definition determines when those capabilities are used.

That allows one ERP to be replaced with another without having to redesign the entire enterprise factory.

---

# Part 6 — The revised enterprise architecture

## 14. The new architectural components

The addition of ERP, identity, departmental applications, BI and employee integration means I would expand the previous five-plane architecture into nine logical components.

| Component | Main responsibility |
|---|---|
| 1. Enterprise application ecosystem | ERP, HRIS, CRM, Forgejo, security, ITSM, document management and other systems. |
| 2. Identity and trust plane | Human, service and agent identities; authentication and delegated authority. |
| 3. Integration and event plane | APIs, webhooks, CDC, event streaming and connectors. |
| 4. Enterprise context plane | Canonical entity identities, cross-system relationships and operational projections. |
| 5. Factory definition plane | Process definitions, policies, decision models, capability packages and organizational configuration. |
| 6. Factory execution plane | Scheduling, orchestration, work allocation, agents, humans, tools and deterministic execution. |
| 7. Assurance and governance plane | Permissions, validation, audit, compliance, provenance and operational controls. |
| 8. Data and intelligence plane | Operational analytics, warehouse/lakehouse, semantic metrics, BI and process mining. |
| 9. Experimentation and evolution plane | Controlled improvements, evaluations, promotion, rollback and economic optimization. |

Here's how I would visualize the relationships:

```mermaid
flowchart TB
    subgraph APP["1. Enterprise Application Ecosystem"]
        ERP["ERP / Finance"]
        PEOPLE["HRIS / Workforce"]
        CRM["CRM / Sales / Marketing"]
        DEV["Forgejo / CI"]
        IT["IT / Security / ITSM"]
        DOCS["Documents / Collaboration"]
    end

    ID["2. Identity and Trust Plane"]

    subgraph INT["3. Integration and Event Plane"]
        API["API / Command Interfaces"]
        BUS["Event Streaming"]
        CDC["Webhooks / CDC / Polling"]
        CONNECT["Connector Registry"]
    end

    CONTEXT["4. Enterprise Context Model"]

    subgraph DEF["5. Factory Definition Plane"]
        PROCESS["Process / Case Definitions"]
        POLICY["Business Policies / Decision Models"]
        CAP["Capability Packages"]
    end

    subgraph EXEC["6. Factory Execution Plane"]
        ENGINE["Factory Control Engine"]
        DISPATCH["Task and Resource Dispatcher"]
        WORKERS["Agents / Human Workers / Services"]
    end

    subgraph GOVERN["7. Assurance and Governance"]
        AUTH["Authorization and Approval"]
        AUDIT["Business Audit / Provenance"]
        VERIFY["Validation and Compliance"]
    end

    subgraph DATA["8. Data and Intelligence"]
        STORE["Operational Read Models"]
        WH["Warehouse / Lakehouse"]
        BI["BI / Analytics / Process Mining"]
    end

    subgraph IMPROVE["9. Experimentation and Evolution"]
        EVAL["Evaluation"]
        EXP["Experiments"]
        PROMOTE["Promotion / Rollback"]
    end

    APP <--> API
    APP --> CDC
    CDC --> BUS
    API <--> CONNECT
    CONNECT <--> ENGINE
    BUS --> ENGINE
    BUS --> CONTEXT

    ID --> AUTH
    ID --> ENGINE

    CONTEXT <--> ENGINE

    PROCESS --> ENGINE
    POLICY --> ENGINE
    CAP --> DISPATCH
    ENGINE --> DISPATCH
    DISPATCH <--> WORKERS

    ENGINE --> AUTH
    AUTH --> VERIFY
    VERIFY --> ENGINE

    ENGINE --> AUDIT
    BUS --> STORE
    APP --> WH
    STORE --> WH
    WH --> BI

    AUDIT --> EVAL
    BI --> EXP
    EVAL --> EXP
    EXP --> PROMOTE
    PROMOTE --> PROCESS
    PROMOTE --> CAP
```

This is a logical reference architecture. It doesn't imply nine separate applications or nine Kubernetes deployments.

I would initially implement a relatively small number of well-separated subsystems and allow them to evolve independently.

## 15. An additional enterprise concept: process mining

There's another discipline we should add to our learning map.

**Process mining** is the study of how business processes actually execute, using event data collected from operational systems.

This is extremely relevant to your objective because enterprises don't always follow their documented processes.

For example:

The procurement department's official process says:

`Request → Manager approval → Procurement → Purchase order → Receipt`

But the actual system records reveal:

- Many requests are returned before approval.
- Some purchases bypass the expected procurement stage.
- Certain departments experience repeated delays.
- Manual rework is responsible for much of the process duration.

The factory could use this information to discover the real process, compare it with the approved process and identify bottlenecks or policy deviations.

I would give this three capabilities:

1. **Process discovery:** infer how work actually flows from operational event histories.
2. **Conformance checking:** compare actual execution with the approved process definition.
3. **Performance analysis:** identify delays, rework, bottlenecks, exceptions and unnecessary steps.

This creates an important feedback loop:

`Actual enterprise activity → Process mining → Process improvement hypotheses → Controlled experiments → Approved process revision`

It also connects naturally to our earlier PRT work. If an organization cannot accurately describe its existing process, the factory should be capable of helping discover it before attempting to automate it.

---

## 16. How BI, business events and Factory execution connect

I want to stress one boundary here.

**The analytics platform should inform the Factory Engine, but it should not silently become the authority that executes enterprise actions.**

Imagine BI identifies that purchase-order approval takes unusually long in one department.

BI produces an observation or alert.

The Factory Engine can then:

1. Identify the affected process.
2. Inspect execution histories.
3. Determine whether the slowdown is abnormal.
4. Generate an investigation.
5. Ask the department owner to validate the finding.
6. Propose a process improvement.
7. Test it against historical or shadow executions.
8. Obtain approval.
9. Deploy a revised process definition.
10. Measure whether performance improved.

The analytical platform observes. The factory investigates and coordinates. The authorized process owner approves material changes.

This prevents a metric anomaly from automatically becoming an unauthorized change to enterprise policy.

### A useful distinction between the two types of data

| Data | Primary role |
|---|---|
| Business transaction data | Records actual enterprise transactions. |
| Business event history | Records that business events occurred. |
| Factory execution data | Records process and task execution. |
| Technical telemetry | Records service and system behaviour. |
| Analytical data | Combines and transforms information for measurement. |
| PRT reasoning records | Records claims, evidence, assumptions and problem formulations. |

These should be linkable, but not all be stored in one undifferentiated database.

For instance, OpenTelemetry can correlate technical operations across services, while the Factory's business audit ledger captures who authorized a payment and why. <Cite refs={["turn172778search2","turn336379search8"]}/>

---

# Part 7 — A complete enterprise scenario

## 17. Follow one business event across the entire company

Let's test the architecture with a more realistic example.

Suppose the organization receives a large customer order.

<box border radius="lg" padding={3} gap={2}>
  <title size="lg">Business event: large customer order received</title>
  <text color="secondary" size="xs">Illustrative enterprise process</text>
  <box background="surface-secondary" radius="md" padding={2}>
    **ERP**

    Order is created and its transaction identity is established.
  </box>
  <icon name="arrow-down" color="secondary"/>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={2}>
    **Integration plane**

    Receives the order event, validates its source, identifies its customer and correlates it with other business records.
  </box>
  <icon name="arrow-down" color="secondary"/>
  <box background="surface-secondary" radius="md" padding={2}>
    **Factory Engine**

    Starts the order-fulfilment process using the approved process definition.
  </box>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        **Finance**

        Verify customer credit and payment conditions.
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        **Inventory**

        Check availability and reserve stock.
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        **Procurement**

        Initiate purchasing if stock is insufficient.
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        **Operations**

        Schedule production or fulfilment.
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        **Security / IT**

        Verify required system and access conditions for any affected operational services.
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        **Sales**

        Update customer expectations and delivery coordination.
      </box>
    </grid-item>
  </grid>
  <icon name="arrow-down" color="secondary"/>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={2}>
    **ERP and other authoritative systems**

    Record approved transactions, reservations, purchase orders and fulfilment status.
  </box>
  <icon name="arrow-down" color="secondary"/>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={2}>
    **Data platform and BI**

    Measure fulfilment time, working capital, margin, procurement costs and service performance.
  </box>
</box>

The factory coordinates the dependencies, but departments remain accountable for their respective business decisions.

For instance, the factory may coordinate credit verification, but the authorized credit policy determines eligibility. It may initiate a purchase requisition, but the procurement system remains authoritative for that transaction.

### What makes this truly integrated?

The factory knows that the finance task, inventory reservation, procurement request and delivery activity all belong to one customer order.

It doesn't merely automate isolated applications.

It understands the end-to-end business process and can explain its current state.

This is what I mean by being submerged in the company.

---

## 18. Don't build an integration mesh of direct connections

One significant architecture risk appears when many tools are involved.

Imagine connecting:

- ERP to CRM.
- CRM to Forgejo.
- Forgejo to ITSM.
- ITSM to HR.
- HR to Authentik.
- Authentik to ERP.
- ERP to BI.
- BI to CRM.
- And so on.

Every application starts communicating directly with every other application.

As the ecosystem grows, the number of relationships and integration dependencies becomes difficult to manage.

I would avoid this through three architectural controls:

**First: connector isolation.** Each external system has a controlled integration adapter.

**Second: event-based decoupling.** Applications publish relevant events. Subscribers consume the events they need.

**Third: authoritative data ownership.** The enterprise determines which system owns each important business record and field.

This doesn't mean that every request must go through a broker. Direct synchronous APIs remain appropriate when a response or immediate command acknowledgement is needed.

The goal is to avoid uncontrolled point-to-point dependencies.

---

# Part 8 — New architectural principles

## 19. Rules I would put into the Enterprise Factory constitution

The larger ecosystem changes the requirements enough that I would add these principles to the constitution we previously discussed.

| ID | Principle |
|---|---|
| EF-001 | The Factory Engine must not become the authoritative system of record for every integrated business domain. |
| EF-002 | Every authoritative data domain must have an explicitly identified owner. |
| EF-003 | All external integrations must use versioned, documented connector contracts. |
| EF-004 | Cross-system events must preserve their origin and identity. |
| EF-005 | Commands must be distinguished from events. |
| EF-006 | Every consequential external action must pass through an authorization boundary. |
| EF-007 | Human, service and agent identities must remain distinguishable. |
| EF-008 | An agent may not inherit a human's full permissions merely because the human initiated a task. |
| EF-009 | Business workflow state must not silently diverge from authoritative external transaction state. |
| EF-010 | All material cross-system operations must be traceable to the initiating process. |
| EF-011 | BI must not bypass business authorization or directly mutate transactional state. |
| EF-012 | Process definitions, policies and capability packages must be independently versioned. |
| EF-013 | Process improvements require controlled evaluation and appropriate authorization. |
| EF-014 | Business outcomes must be distinguished from operational activity metrics. |
| EF-015 | Failure of the LLM infrastructure must not disable deterministic enterprise operations. |
| EF-016 | Integration failure must not cause silent loss of business events. |
| EF-017 | Reconciliation must be available for systems that can become inconsistent or temporarily disconnected. |
| EF-018 | Each process must declare its consistency, timing, retention and recovery requirements. |

I would also introduce one organizational principle:

**Departmental process owners retain authority over their business procedures, while the Factory Engine provides common execution and governance infrastructure.**

This avoids centralizing every decision in one massive enterprise workflow team.

---

## 20. What happens to PRT and PUFE in this larger architecture?

They become more valuable, not less.

Previously, PUFE primarily examined a problem supplied by a user.

Now, it can receive problems and opportunities discovered from the enterprise itself.

Examples:

- BI identifies a recurring drop in gross margin.
- ERP shows unusual procurement delays.
- ITSM reveals repeated incidents in one application.
- Forgejo shows that a particular class of changes frequently causes failed deployments.
- Security analytics identifies a pattern of unresolved vulnerabilities.
- HR identifies an organizational capacity problem.

The Factory Engine could generate an investigation case and send it to PUFE.

PUFE would then:

1. Correlate the relevant enterprise records.
2. Establish the problem's context.
3. Separate observations from claims and causal hypotheses.
4. Identify which teams and stakeholders are involved.
5. Identify unknowns and missing evidence.
6. Develop competing problem formulations.
7. Propose investigations.
8. Create an evidence-backed problem dossier.

PRT would provide the formal representation of the investigation.

The enterprise operational context graph would supply the underlying organizational and system relationships.

The factory would execute the approved investigations and resulting processes.

We therefore get a relationship like this:

```mermaid
flowchart TD
    A["Enterprise activity and events"] --> B["Enterprise Context Model"]
    B --> C["Analytics and anomaly detection"]
    C --> D["Potential problem or opportunity"]
    D --> E["PUFE"]
    E --> F["PRT problem representation"]
    F --> G["Investigation and formulation authorization"]
    G --> H["Factory process execution"]
    H --> I["Cross-system business operations"]
    I --> J["New enterprise events and outcomes"]
    J --> A
```

This is a major evolution of DPSE.

Instead of solving only the problems people bring to it, it can help an enterprise discover, investigate and prioritize problems that are already occurring in its operations.

It should still distinguish a detected anomaly from an actual problem. An unusual metric is a signal for investigation, not automatic evidence of failure.

---

## 21. What I would deliberately not build

A larger ecosystem makes it tempting to create one universal database, one mega-agent, one universal ontology and one omnipotent orchestrator.

I would resist all four.

| Temptation | Why I would avoid it |
|---|---|
| One universal business database | Creates competing sources of truth and enormous data-governance complexity. |
| One central enterprise agent | Makes probabilistic reasoning the hidden controller for many business processes. |
| One giant workflow for everything | Mixes unrelated business responsibilities and makes change difficult. |
| One shared permission model | Ignores the different security semantics of finance, HR, source control and security systems. |
| One universal trust score | Hides capability-specific strengths and risks. |
| One dashboard as the enterprise truth | Dashboards are analytical views; they don't replace authoritative transaction records. |

Instead, I would prefer:

- Shared identity, integration and process infrastructure.
- Federated domain ownership.
- Common contracts and event formats.
- Modular process and capability packages.
- A shared audit and observability framework.
- Domain-specific policies, semantics and decision models.

---

# Part 9 — How I would approach building this

## 22. Don't start by integrating every application

I would approach this incrementally, because the integration architecture is potentially more consequential than the choice of individual tools.

<box border radius="lg" padding={3} gap={3}>
  <list connector="solid" marker="number" gap={3}>
    <list-item>
      **Establish the enterprise model**

      Define departments, business processes, authoritative systems, business entities, stakeholders, responsibilities and data ownership.
    </list-item>
    <list-item>
      **Establish identity and trust**

      Integrate Authentik, define human and machine identities, provision permissions and establish delegated execution.
    </list-item>
    <list-item>
      **Build the integration foundation**

      Create connector contracts, event intake, API access, identity mapping, event normalization, reliability controls and audit correlation.
    </list-item>
    <list-item>
      **Integrate the ERP and a small number of operational tools**

      Start with authoritative reads and event subscriptions. Introduce controlled writes after validation and authorization are established.
    </list-item>
    <list-item>
      **Introduce the Factory Engine**

      Add process definitions, decision models, workflow instances, task assignments, approvals and durable execution.
    </list-item>
    <list-item>
      **Integrate employees**

      Add a unified work inbox, contextual approvals, notifications, SSO and links into existing systems.
    </list-item>
    <list-item>
      **Build the analytical platform**

      Connect transaction and process data to the warehouse, define governed business metrics and provide departmental and executive BI.
    </list-item>
    <list-item>
      **Introduce agentic capabilities**

      Add skills, harnesses, bounded agents, evaluations, shadow execution and capability-specific promotion.
    </list-item>
    <list-item>
      **Introduce continuous improvement**

      Add process mining, controlled experiments, economic attribution, capability improvements and governed process evolution.
    </list-item>
  </list>
</box>

I would integrate existing native functionality wherever possible. For example, if an ERP already has a mature procurement approval process, the Factory Engine should generally coordinate around that process rather than unnecessarily implement a competing version.

The factory should own cross-enterprise coordination. The ERP should own ERP-domain transactions.

## 23. The new subjects we need to learn

The earlier learning path should now expand.

| Learning domain | Why we need it |
|---|---|
| Enterprise architecture | Understand departments, systems, ownership and boundaries. |
| Domain-driven design | Establish domain models and bounded contexts without forcing one universal data model. |
| Master data management | Resolve customer, employee, supplier and other cross-system identities. |
| Identity and access management | Integrate Authentik, users, services, agents and delegated permissions. |
| API architecture | Understand commands, queries, service interfaces and integration contracts. |
| Event-driven architecture | Coordinate systems through business events and event streaming. |
| Change data capture | Capture changes from supported systems without tightly coupling applications. |
| Distributed systems | Understand consistency, retries, idempotency, sagas and failure recovery. |
| BPMN, DMN and CMMN | Model business processes, decisions and adaptive cases. |
| Data engineering | Build operational projections, warehouses and analytical pipelines. |
| Business intelligence | Define trustworthy metrics and organizational performance views. |
| Process mining | Discover how the organization actually operates. |
| Security engineering | Manage identities, permissions, secrets, audit and risk. |
| Experimentation and evaluation | Measure improvement and safely promote new capabilities. |

The key is that agentic engineering becomes only one part of this much larger discipline.

---

## 24. Some existing technologies worth studying

These are examples of architectural categories, not a proposed final technology stack.

<box border radius="lg" padding={3} gap={3}>
  **Enterprise applications**

  <row align="center" gap={2}>
    <AsyncImage query="ERPNext logo" aspectRatio="1:1" maxWidth="40px"/>
    <box flex="1">
      **<Entity value="ERPNext" category="software" disambig="Open-source ERP and business management software"/>**

      <text color="secondary" size="xs">ERP, accounting, inventory, procurement, HR-related processes.</text>
      <text size="xs"><Link url="https://docs.erpnext.com/" title="Documentation"/></text>
    </box>
  </row>
  <row align="center" gap={2}>
    <AsyncImage query="Forgejo logo" aspectRatio="1:1" maxWidth="40px"/>
    <box flex="1">
      **Forgejo**

      <text color="secondary" size="xs">Source code and development work.</text>
      <text size="xs"><Link url="https://forgejo.org/docs/latest/" title="Documentation"/></text>
    </box>
  </row>
  <row align="center" gap={2}>
    <AsyncImage query="Authentik logo" aspectRatio="1:1" maxWidth="40px"/>
    <box flex="1">
      **Authentik**

      <text color="secondary" size="xs">Identity and access infrastructure.</text>
      <text size="xs"><Link url="https://docs.goauthentik.io/" title="Documentation"/></text>
    </box>
  </row>
  <divider color="subtle"/>
  **Integration and event streaming**

  - <Entity value="Apache Kafka" category="software"/> — durable event streaming and event processing. <Link url="https://kafka.apache.org/documentation/" title="Documentation"/>
  - <Entity value="Debezium" category="software"/> — change data capture and outbox integration. <Link url="https://debezium.io/documentation/" title="Documentation"/>
  - <Entity value="CloudEvents" category="software"/> — common event envelope. <Link url="https://cloudevents.io/" title="Specification"/>
  - <Entity value="Temporal" category="software"/> — durable workflow execution. <Link url="https://docs.temporal.io/" title="Documentation"/>
  <divider color="subtle"/>
  **Analytics and observability**

  - <Entity value="Apache Superset" category="software"/> — BI and dashboards. <Link url="https://superset.apache.org/docs/" title="Documentation"/>
  - <Entity value="OpenTelemetry" category="software"/> — traces, metrics and logs. <Link url="https://opentelemetry.io/docs/" title="Documentation"/>
</box>

One caveat about ERPNext: it is a useful open-source ERP reference for studying this architecture, but I wouldn't automatically conclude it is the right ERP for every enterprise. The actual choice will depend on the company's functional, legal, accounting, scale and integration requirements.

---

## 25. The most important architectural insight

I would now distinguish four interconnected models inside the enterprise factory:

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    **1. Enterprise Context Model**

    What exists in the organization?

    Employees, customers, suppliers, departments, services, orders, invoices, repositories, assets and their relationships.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    **2. Enterprise Process Model**

    How does the organization operate?

    Business processes, cases, activities, decisions, policies, responsibilities, exceptions and approvals.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    **3. Factory Execution Model**

    What is happening right now?

    Process instances, tasks, agent executions, human assignments, external commands, state transitions, evidence and audit.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    **4. Enterprise Intelligence Model**

    How well is the organization performing, and what should improve?

    Business outcomes, costs, process performance, risk, experimentation, capability evaluation and organizational improvement.
  </box>
</box>

PRT and PUFE connect to these models by helping the factory understand ambiguous situations, investigate problems and formulate improvements.

This is much more powerful than one gigantic knowledge graph that tries to represent everything.

## 26. My recommendation for our next architectural exploration

I would actually pause the detailed study of individual tools and frameworks for a moment.

Before selecting a particular ERP, event broker, workflow engine or BI platform, we should establish the **Enterprise Context and Integration Model**.

Its scope should be:

1. What are the fundamental entities that exist in an enterprise?
2. Which systems own which entities and attributes?
3. How do we identify the same entity across different tools?
4. How does information move between systems?
5. What is an event, command, query and business transaction?
6. How do we maintain consistency without a single shared database?
7. How do we represent people, departments, authority and responsibility?
8. How does the factory know what work is happening across the organization?
9. How do we connect business events to workflow instances and audit history?
10. How do we establish a reliable analytical view of organizational performance?

Once that is understood, we can incorporate the ERP, Forgejo, Authentik, BI and other self-hosted tools without letting individual products dictate the architecture.

**The distinction I want to preserve is this:**

The ERP manages the enterprise's transactions. The departmental applications manage specialist work. Authentik establishes identity. The data platform provides organizational intelligence. The Factory Engine coordinates and executes work across all of them.

And the enterprise remains the owner of its processes, policies and authority.

That is the foundation of an enterprise factory that is genuinely embedded in an organization—not merely a collection of autonomous agents connected to its applications.
