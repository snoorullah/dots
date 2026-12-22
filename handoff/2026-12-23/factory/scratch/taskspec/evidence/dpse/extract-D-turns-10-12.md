# Extract D: turns 10, 11, 12 (DPSE conversation)

Private, git-excluded. Source files: `turn-10.md`, `turn-11.md`, `turn-12.md` in this folder.
Inferences are marked [inference]. Quotes are verbatim unless marked "paraphrase".

---

## 0. Turn 10 check

Turn 10 has a USER message and an EMPTY assistant answer (the file ends at `## ASSISTANT`).
The user message is itself cut off mid-sentence ("and when building such a"). Nothing from
turn 10 is an answer. Turn 11 is the real answer to it (plus the follow-up question about
pstack / matt-pocock skills).

What turn 10 contributes (the USER's requirements, all in the user's words, paraphrased):

| # | User requirement (turn 10) |
|---|---|
| U1 | Learn: what is an SDD, workflows, harness, software factory in agentic software engineering. |
| U2 | Learn them via different mental models, simple analogies, experimentation and discovery-driven learning, from first principles. |
| U3 | Goal: build a specialized "Factory Engine" and a 24/7 "Agentic Factory". |
| U4 | The factory works beyond software: IT, Security, Marketing, lead gen, Sales, Accounts, all departments. |
| U5 | It must NOT depend on LLMs to drive. |
| U6 | It must be deterministic, business driven, economically observable, trackable with every kind of audit data. |
| U7 | Process encoding: enterprises encode their processes into it. |
| U8 | Policy driven, strict, disciplined system. |
| U9 | Experimentation, improvement, and an agent promotion / trust-score incrementation system. |
| U10 | The factory instance for an enterprise keeps improving itself with a clear business track of how it benefits the organisation. |
| U11 | Links given: github/spec-kit, Tessl pricing, specdriven.ai, speckit.org. |

Turn 11 user follow-up: "also how does the skill packages such as pstack and matt-pocock
skills relate and where do these fit in?"

Turn 12 user follow-up: how would this change if we added an enterprise-grade ERP and many
self-hosted tools (Forgejo, Authentik, BI, analytics) and the Factory is "submerged and works
in realtime with the company and its workers".

---

## 1. Section map

### Turn 11 (assistant answer)

| Heading | Notes |
|---|---|
| (intro) Learning map, not glossary | Frames: mechanics of work, control, evidence, authority; SDD/workflow/harness/factory; skills placement |
| Understanding the Agentic Factory, from first principles | Thesis: general-purpose enterprise work execution system; LLM is one worker, not the authority |
| 1. Simple analogy: a manufacturing plant | Plant analogy + "enterprise factory analogy" box stack |
| 2. Fundamental concepts before AI | 2.1 State, 2.2 Events, 2.3 Activities, 2.4 Rules, 2.5 Resources, 2.6 Outcomes, Work = sum |
| 3. Vocabulary: seven concepts that must not be confused | SDD, Workflow, Policy/business rules, Skill, Agent harness, Process/workflow engine, Software/enterprise factory; plus evaluation harness |
| 4. How the seven concepts fit together | Sales-lead walk-through; one-sentence division of labour |
| 5. What SDD contributes | Constitution to Convergence; Spec Kit; idea-assessment flow; limitation |
| 6. Workflows | 6.1 definition vs instance, 6.2 BPMN/DMN/CMMN, 6.3 orchestration vs choreography, 6.4 engines and durable execution |
| 7. Harness | Components, agent loop, harness must not own business state |
| Part 2: 8. What is an Agent Skill | SKILL.md package, progressive disclosure, limitation |
| 9. Where PStack fits | Playbooks, patterns, what not to copy |
| 10. Where Matt Pocock's skills fit | Skill table, user- vs model-invoked |
| 11. PStack vs Matt Pocock | Integrated playbooks vs composable practices; skill-to-enforcement table |
| 12. Skill packages as a managed capability library | Package contents, Tessl |
| Part 3: 13. Fundamental design decision | LLM-driven vs process-driven; "LLM removed" test |
| 14. Same engine across departments | Six department flows |
| 15. Layered architecture | Five planes, 15.1 to 15.5 |
| 16. What deterministic means | Control logic deterministic given recorded inputs |
| Part 4: 17. Trust and promotion | Per-capability trust, 9 dimensions, 6 tiers, safety rule |
| 18. How the factory improves itself | Improvement loop, example, 7 improvement types |
| 19. Economic observability | Output vs outcome, unit economics, 11 questions |
| Part 5: 20. Relationships in one table | 12-row concept table |
| 21. Place of skills | Capability Package layout |
| Part 6: 22. Learning laboratory | Experiments 0 to 6 |
| 23. Discovery questions | Per concept |
| Part 7: 24. Three levels | Factory Engine / Instance / Process |
| 25. How a task executes | Flowchart, Rules 1 and 2, 25.1 24/7 is not 24/7 agents |
| 26. Process packages and capability packages | Two registries |
| 27. Trust applies to packages | Independent versioning, targeted re-eval |
| Part 8: What to study first | 7-step learning path |
| 28. Research order | Three layers |
| 29. First experiment | Version A vs B lead qualification |
| 30. Final principle | Constitution top line |

### Turn 12 (assistant answer)

| Heading | Notes |
|---|---|
| (intro) | Factory becomes "Enterprise Operating and Execution Fabric" |
| 1. From factory to enterprise nervous system | Three analogies |
| 2. Systems of record vs systems of execution | 4 categories; laptop example |
| 3. Enterprise integration plane | Mermaid, revised architecture |
| 4. Enterprise event architecture | 4.1 commands vs events, 4.2 CloudEvents, 4.3 event-processing contract, 4.4 three integration paths, outbox |
| 5. ERP as anchor, not master | Authoritative ownership table; 5.1 canonical identity map + context model entities; 5.2 operational projections / context graph vs PRT |
| 6. Authentik | 4 concerns; 6.1 three identity classes; delegation |
| 7. Forgejo | Event flow; cross-domain security example |
| Part 4: 8. BI | 8.1 data platform; 8.2 semantic layer + metric catalogue; 8.3 three analytics types |
| 9. Operational observability vs business audit | OpenTelemetry vs governance audit; correlation ids |
| Part 5: 10. Live where the work happens | Three human interfaces; 10.1 employee experience; 10.2 human authority |
| 11. Security and governance | Five control mechanisms; payment example |
| 12. What real-time means | Latency table; 12.1 no global consistency; 12.2 three reliability controls |
| 13. Connector architecture | Connector package table; Forgejo/Authentik/ERP connectors |
| Part 6: 14. Nine components | Table + mermaid |
| 15. Process mining | Discovery, conformance, performance |
| 16. BI, events and factory execution | BI informs, does not execute; data table |
| Part 7: 17. Large-order scenario | End-to-end |
| 18. No integration mesh | Three controls |
| Part 8: 19. Constitution EF-001..EF-018 | + organisational principle |
| 20. PRT and PUFE in this architecture | Enterprise-discovered problems feed PUFE |
| 21. What not to build | Six temptations |
| Part 9: 22. Build incrementally | 9-step order |
| 23. New subjects to learn | 14-row table |
| 24. Technologies to study | ERPNext, Forgejo, Authentik, Kafka, Debezium, CloudEvents, Temporal, Superset, OpenTelemetry |
| 25. Four interconnected models | Context, Process, Execution, Intelligence |
| 26. Next architectural exploration | 10-question Enterprise Context and Integration Model scope |

---

## 2. Defined terms

### 2.1 Turn 11 (first-principles and skill-ecosystem terms)

| Term | Definition (quoted or close paraphrase) |
|---|---|
| General-purpose enterprise work execution system | "accept organizational work, understand the relevant business process, determine what operations are permitted, allocate appropriate capabilities, execute the work, verify its results, record its economic impact, and use measured outcomes to improve the process." Software engineering is "one of many possible production domains." |
| State | "the condition of something at a particular point in time" (lead: New, Qualified, Proposal sent, Negotiation, Won/Lost; invoice: Received, Validated, Approved, Scheduled for payment, Paid). Principle: "Work changes the state of business entities." |
| Event | "records that something happened"; can trigger processes; schedules, external notifications and manual requests are also triggers. |
| Activity | "something performed to achieve an intended result". May be deterministic code, human judgment, or an AI agent. |
| Rule | "establish what is allowed, required, prohibited or selected." Example: invoice above INR 100,000 needs department-manager approval; "doesn't need an LLM". |
| Resource | What activities consume: human hours, agent execution, model tokens, API calls, compute, money, inventory, permissions, organisational capacity. Introduces "an economic dimension". |
| Outcome | "A result that can be evaluated" (table: verify lead -> qualified/disqualified with evidence; review code -> findings, severity, approval; etc.). |
| Work (conceptual identity) | Work = State + Events + Activities + Rules + Resources + Outcomes. Explicitly "a conceptual decomposition, not a mathematical identity"; a test: "ask which of these fundamental elements it describes". |
| SDD (Spec/Specification-Driven Development) | "Defines what should be built and why." A methodology where specifications, requirements, acceptance criteria and constraints guide implementation. Analogy: engineering drawings and manufacturing requirements. Also: terminology "used somewhat differently by different practitioners"; "not a universal formal standard". |
| Workflow | "Defines how work moves from one state to another." Activities, dependencies, decisions, parallel work, events, exceptions, completion conditions. Analogy: the production route through the factory. |
| Policy and business rules | "Define what is permitted, required or prohibited": decisions, eligibility, thresholds, permissions, spending limits, approvals. Analogy: factory operating regulations and quality tolerances. |
| Skill | "Defines how to perform a particular kind of task." Packages procedural knowledge, instructions, examples, scripts, supporting resources. Analogy: specialist's work instruction / SOP. Formal: "A packaged unit of procedural knowledge that an AI agent can discover and use." |
| Agent harness | "Provides the runtime in which an agent operates": model interaction, context, tools, tool execution, permissions, approvals, session state. Analogy: "A workstation, its equipment, safety interlocks and operator console." Also "runtime scaffolding that connects a model to context and tools, manages the agent loop and state, and handles approval policies" (attributed to Microsoft Agent Framework / VS Code docs). |
| Process/workflow engine | "Executes and tracks the process": instances, transitions, events, schedules, retries, timers, approvals, durable progress. Analogy: factory production control system. |
| Software factory / enterprise factory | "Combines the elements into an operating production system." Software factory = produces/maintains software; enterprise factory = executes processes across many functions. Analogy: the whole plant and its operating organisation. |
| Evaluation harness | "the repeatable testing environment used to run an agent against representative scenarios, collect traces and measure whether it behaved correctly." Distinct from agent harness; "we will need both". |
| Process definition | "A reusable template" (e.g. invoice-processing procedure v3.2). |
| Workflow instance | One execution of that template with its own state, data and history (e.g. INV-2026-001 under v3.2). |
| Task instance | "The actual validation assigned to a particular executor." |
| Execution record | "What happened during this particular run." |
| Decision (workflow) | "Whether the invoice meets the automatic approval conditions." |
| BPMN / DMN / CMMN | OMG standards: BPMN "How does work flow?"; DMN "How are business decisions made?"; CMMN "How do we manage work whose path cannot be completely predetermined?" Described as "complementary". |
| Orchestration | "A central process controller coordinates the sequence of activities." |
| Choreography | "Independent participants react to events and coordinate through published messages, without one central controller." |
| Durable execution | Preserving a workflow's progress across failures, recording completed steps, replaying event history to restore state (Temporal's definition, paraphrased by the answer). Distinguishes transient failure, permanent failure, and normal negative business outcome. |
| Business outcome vs technical failure | "An invoice being rejected is not a technical failure. A network timeout is a technical failure. An invoice waiting for approval is a normal business state." |
| Agent Skill (open format) | Folder with `SKILL.md`, optional scripts/references/assets; progressive disclosure (discover from descriptions, load full instructions when relevant, use bundled resources). Claimed origin: Anthropic, later open format. |
| PStack | "an experienced engineering team lead who receives work and determines how a team should handle it." Entry `/poteto-mode`; classifies task, selects playbook, routes skills. |
| Matt Pocock's skills | "smaller, composable skills designed to address specific failure modes in agent-assisted engineering." |
| User-invoked vs model-invoked skills | User-invoked orchestrate work when explicitly requested; model-invoked are reusable practices the agent may activate. |
| Capability Registry | "Every executor advertises its available capabilities, requirements and restrictions." Tasks request a capability by name (`research_company`, `validate_invoice`, `review_code`, `classify_security_finding`, `draft_campaign_copy`); engine resolves to an eligible executor. "That is different from asking an LLM which agent should do the work." |
| Capability Package | Versioned bundle for one capability. Layout (section 21): `skill/`, `scripts/`, `schemas/`, `references/`, `tools/`, `policies/`, `evals/`, `manifest/`. Section 12 lists an overlapping set: skills, rules, policies, scripts, tools, templates, schemas, references, evaluations, evidence requirements, version/compat metadata. "These are not all equivalent kinds of artifacts. They should remain separately typed." |
| Process Package | Describes a whole business process: process definition, decision tables, policy references, state model, I/O contracts, approval requirements, exception handling, KPI definitions, required capabilities, evaluation scenarios. |
| Rules / Skills / Plugins / Registry (Tessl's distinctions) | Rules always applied as context; skills load when relevant; plugins bundle skills + rules and may include MCP servers and deterministic hooks; registry publishes/distributes. |
| Factory Engine | "The reusable platform that defines, schedules, governs, executes and measures work." |
| Enterprise Factory Instance | "One organization's configured environment, including its departments, processes, policies, capabilities and integrations." |
| Factory Process | "A particular business process running inside that instance." |
| Deterministic (this system) | NOT same real-world outcome every run. It is "the **control logic given the same recorded inputs, state, policy versions and event history**." |
| Trust (contextual) | A relationship among agent identity, model+version, skill package+version, tool permissions+version, harness version, process and policy versions, task class, operating environment, risk classification. Not "Agent A = 95% trusted" but "Agent A + Skill B v2 + Research task class + Approved tools = eligible for supervised research execution". |
| Shadow execution | Tier 3: receives real tasks, generates proposed results, performs no consequential production action. |
| Output metric vs outcome metric | Output = activity count (PRs completed); outcome = business effect (reduced defects). |
| Cost per successful outcome | Total attributable process cost / number of validated outcomes. |
| Net benefit | Measured benefit - incremental operating cost. |
| Execution/authorization gateway | The single path every consequential action must pass: "checks identity, permissions, scope, policy, approval and idempotency". |

### 2.2 Turn 12 (enterprise integration terms)

| Term | Definition |
|---|---|
| Enterprise Operating and Execution Fabric | Evolved name for the Factory Engine once integrated: continuously observes business events, understands operational state, coordinates across systems, serves humans and automated processes. |
| System of record | "Maintain authoritative business information." ERP, accounting, HRIS, CRM. |
| System of work | "Specialized operational environments." Forgejo, issue trackers, security platforms, ITSM. |
| System of execution | "Coordinate processes and perform assigned work." Factory Engine, workflow runtimes, rules engines, agents. |
| System of insight | "Analyze operational and business performance." Warehouses, BI, reporting. (Categories may overlap.) |
| Enterprise Integration and Interoperability Plane | New plane between organisation systems and the Factory Engine; "not just a collection of API connectors"; manages continuous exchange of information, events, commands and identity context. |
| Command | "an intention to perform an action" (`ApprovePurchaseOrder`); "might be rejected". |
| Event | "a fact that has already occurred in the context of its producer" (`PurchaseOrderApproved`). |
| Normalised event envelope | CloudEvents-style envelope, original payload retained. Attributes listed: `id`, `source`, `type`, `subject`, `time`, `specversion`. Duplicates recognised by source+id. |
| Integration dead-letter queue | Where events that repeatedly fail processing go "so they can be investigated without disappearing". |
| Transactional outbox | Business change and event record committed together so a consumer does not miss the event. (Debezium outbox router cited.) |
| CDC (change data capture) | Capturing operational-database changes for other uses, especially analytical projections. |
| Authoritative data ownership | "For each important business entity and attribute, the enterprise must establish which system owns it." |
| Canonical enterprise identity map | Cross-system identity mapping (Employee -> HRIS id, Authentik id, Forgejo username, ERP id, Factory principal id). Factory does not force all tools onto one internal ID. |
| Enterprise Context Model | Shared vocabulary of common entities (see model 4.7) for cross-system coordination; "not intended to replace the ERP's data model". |
| Operational projection | A smaller operational representation of an order (or similar) holding references to each system plus the factory workflow instance, instead of copying databases. |
| Enterprise Operational Context Graph | The graph of those projections/references. Distinguished from PRT (see model 4.8). |
| Authentication / identity lifecycle / authorization / business approval | Four distinct concerns: who is it; is the identity active/suspended/removed; may it do this operation on this resource; has the authorised decision-maker approved this action. |
| Human / Service / Agent identity classes | Human: employees, managers, contractors, external users. Service: connectors, integration workers, process engines, scheduled jobs. Agent: "agent instances or agent execution principals with explicitly bounded permissions". |
| Delegation (explicit) | Seven questions: who initiated, which agent executes, what operation delegated, what resources, on whose behalf, for how long, can it create further delegated authority. |
| Enterprise workbench / Contextual integration / Management console | Three human-facing interfaces: unified view of tasks, approvals, exceptions, deadlines; tasks surfaced inside existing systems; process health, staffing, outcomes, cost, risk, improvement. |
| Semantic layer / metric catalogue | Centrally governed definitions of business metrics so "revenue" does not mean three things. |
| Operational / Business / Factory analytics | Now / how the organisation performs / how the factory performs. "Connected but not conflated." |
| Technical observability | Execution traces/metrics/logs (OpenTelemetry). |
| Business and governance audit | What happened in the organisation: who authorised, which policy version, which evidence. |
| Process mining | "the study of how business processes actually execute, using event data collected from operational systems." Three capabilities: process discovery, conformance checking, performance analysis. |
| Connector package | Adapter contract (11 components, model 4.10). "A connector is an adapter, not the owner of business logic." |
| Enterprise Process Model / Factory Execution Model / Enterprise Intelligence Model | With Context Model, the "four interconnected models" (model 4.12). |

### 2.3 Inconsistencies in definitions

- **Number of planes:** turn 11 sec 15 = five planes; turn 12 sec 14 = nine components (explicitly an expansion: "expand the previous five-plane architecture into nine"); turn 12 sec 3 mermaid shows a third, intermediate view (integration plane + factory + workers + assurance). Not a contradiction, but three drawings of one architecture with different groupings.
- **"Plane" vs "component" vs "model":** turn 12 uses "plane" (sec 3), "component" (sec 14, though the table rows are called planes: "Identity and trust plane"), and "model" (sec 25). Four "models" overlap with the nine "planes" (e.g. Intelligence Model ~ plane 8+9) with no mapping given.
- **Capability Package contents:** sec 12 lists 11 artifact types (includes rules, templates, evidence requirements); sec 21 shows 8 folders (adds `manifest/`, drops rules, templates, evidence requirements); sec 26 lists a third set (skills, scripts, tools, references, schemas, harness requirements, permissions required, evaluation scenarios, version/dependency metadata). Three inconsistent inventories.
- **"Skill":** sec 3 "defines how to perform a task"; sec 8 adds package structure; sec 12 (Tessl) separates "rules" (always on) from "skills" (load when relevant). Section 3 lumps rules into "policy and business rules" (enterprise policy), a different meaning of "rule" than Tessl's "rules" (always-on agent context). Same word, two senses.
- **"Rule" (state/rules/activities):** sec 2.4 rules = business rules; sec 12 "Rules: persistent operating requirements" (agent context). Different.
- **"Deterministic":** user wants "deterministic"; sec 16 narrows it to control logic only. Consistent within the answer but weaker than the user's ask (see weaknesses).
- **Event:** turn 11 sec 2.2 treats schedules and manual requests as "trigger" events; turn 12 sec 4.1 says an event "should describe a fact that has already occurred in the context of its producer" and is not a command. A manual request and a schedule tick are not facts-after-the-fact in that sense. Mild tension.

---

## 3. Normative statements

Ids: `T11-Nn` / `T12-Nn`. The text rarely uses literal MUST/SHALL; the list below includes
every "must", "should", "required", "never", "will need" and every stated rule or invariant.
Verbatim unless the row says paraphrase.

### Turn 11

| Id | Statement |
|---|---|
| T11-N1 | "The LLM is potentially one worker in this environment. It should not be the authority that determines how the enterprise operates." |
| T11-N2 | "Work changes the state of business entities." (foundational principle) |
| T11-N3 | "A business process should not need to be redesigned just because the technology used to perform one of its activities changes." |
| T11-N4 | "The skill tells the agent how to perform research. The workflow decides whether research is needed and what happens afterward. The policy decides what is allowed. The harness runs the agent. The engine controls the business process." |
| T11-N5 | "[The LLM] does not need to decide whether the company is permitted to receive marketing emails, which geographic sales territory owns it, or whether a salesperson is authorized to offer a particular discount. Those should be explicit rules." |
| T11-N6 | "The Factory Engine must understand these differences" (business outcome vs technical failure vs normal business state). |
| T11-N7 | "I would not make the harness the owner of business process state. Its responsibility should be bounded to a particular agent execution." |
| T11-N8 | "The harness governs agent execution. The Factory Engine governs enterprise work." |
| T11-N9 | "An agent cannot decide to promote itself, change the organization's approval thresholds or authorize a payment simply because the harness lets it call a tool." |
| T11-N10 | "A skill written in Markdown is an instruction to an agent, not a deterministic guarantee that the procedure will be followed." |
| T11-N11 | "Convert stable instructions into enforceable process logic wherever possible." (+ table: skill instruction -> engine enforcement; see model 4.3) |
| T11-N12 | "The skill can still guide the agent's work, but the engine enforces the parts that matter." |
| T11-N13 | Capability-package artifacts "should remain separately typed within the package." |
| T11-N14 | "The enterprise defines the work, the policy, the permissions, the acceptable outcomes and the economic objectives. The Factory Engine executes the defined process. Human workers, deterministic software and AI agents provide capabilities within that process." |
| T11-N15 | **Acceptance test:** "The control plane must remain operational when all probabilistic reasoning providers are unavailable." (with list of 12 things the factory must still do with all LLMs off: receive events, create work items, execute deterministic processes, apply rules, schedule, call ordinary services, handle approvals, enforce spending/authorisation limits, validate outputs, recover from failures, record audit and economic data, escalate.) |
| T11-N16 | "Most importantly, the process engine, not the LLM, owns workflow state." |
| T11-N17 | "A completed task should not simply say `success`. It should provide evidence of why it is considered successful." |
| T11-N18 | Minimum audit record list (14 items, model 4.5). "At minimum, record: ..." |
| T11-N19 | "But it should never treat a higher completion count as proof of business improvement." |
| T11-N20 | "The LLM should not have discretion to override that result." (policy determination, invoice example) |
| T11-N21 | External execution "also need[s]": idempotency; durable execution state; retry and timeout policies; explicit exception paths; event deduplication; compensation or reversal; reconciliation against the system of record. |
| T11-N22 | "I would avoid a single global trust score attached to an agent." / "Trust needs to be contextual." |
| T11-N23 | Trust dimensions "should not automatically be collapsed into one number. A very high task success rate does not compensate for one serious unauthorized financial action." |
| T11-N24 | "A promotion should require evidence, not just the passage of time or a rising score." |
| T11-N25 | "It should also have automatic demotion and suspension rules." (triggers: policy violations, unusual failure rates, significant model changes, security incident) |
| T11-N26 | **Safety rule:** "An agent must not promote itself. The agent may propose that it is ready for more responsibility, but the Factory Engine must determine promotion eligibility through its independent evaluation and governance mechanisms." |
| T11-N27 | "Likewise, an LLM must never be the sole judge of its own quality." |
| T11-N28 | Improvement cycle: find opportunity, design candidate, test, authorise, deploy, measure effect are "separate operations." |
| T11-N29 | "The improvement should be accepted only if it delivers the agreed business benefit while respecting the required quality and risk thresholds." |
| T11-N30 | "We should version these changes independently wherever possible. Otherwise, we will not know what actually caused an improvement or regression." |
| T11-N31 | "I would require every process definition to have an economic and operational measurement model." |
| T11-N32 | "Output metrics versus outcome metrics: These must be distinct." |
| T11-N33 | "Every process should be able to report" cost per successful outcome (formula). |
| T11-N34 | Process-run questions the enterprise "should be able to answer" (11, see 4.6). |
| T11-N35 | "Never add two new architectural concepts at once unless you already understand the behaviour of each independently." (learning rule) |
| T11-N36 | "You should not have to develop a new orchestration engine for every enterprise. The core engine should be reusable, while the enterprise instance contains its own operational configuration and process definitions." |
| T11-N37 | **Rule 1:** "Agents submit results or action requests. They don't directly modify the enterprise's authoritative process state." |
| T11-N38 | **Rule 2:** "Every consequential action goes through an authorization and execution gateway. That gateway checks identity, permissions, scope, policy, approval and idempotency before allowing the action. This should apply even when an agent has called a seemingly harmless tool." |
| T11-N39 | "The factory should continuously monitor events, deadlines, schedules and outstanding work. But its agents should normally be invoked on demand." A workflow waiting for a human "should be persisted and idle. It should not consume an agent session." |
| T11-N40 | "Promotion and trust should apply to independently versioned components" (agent+model config, skill package, tool adapter, policy version, process definition, validation procedure). "A change in one should trigger targeted reevaluation of the dependent components." |
| T11-N41 | Detect specific regressions "rather than simply declaring the whole agent better because its average evaluation score increased." |
| T11-N42 | **Constitution top line:** "The Factory Engine is the deterministic authority for organizational work execution. Agents are bounded, replaceable capabilities that operate within explicitly defined business processes, permissions, policies and measurable acceptance conditions. No agent is the authority over the factory that executes it." |
| T11-N43 | "I'd extract its [PStack's] reusable principles, not adopt its control model wholesale." |
| T11-N44 | "I would not make PStack or Matt Pocock's skill directories directly executable as enterprise processes." |
| T11-N45 | "We will not assume that Version B is better. The experiment must establish whether the added agent capability improves the business outcome enough to justify its cost and risk." |
| T11-N46 | Learning-order rule: process execution first, agents second, economics/governance third; "If we begin with agents, it is easy to build an architecture where agents inadvertently become responsible for process control." |
| T11-N47 | Use orchestration "when process order, approvals and accountability matter"; event choreography "where independent systems need to react without becoming tightly coupled." |
| T11-N48 | "For the behaviour and commands of GitHub Spec Kit, I would use the canonical GitHub repository and its documentation as the reference rather than treating every site using the Spec Kit name as authoritative." |

### Turn 12

| Id | Statement |
|---|---|
| T12-N1 | "The factory must integrate with the enterprise, not attempt to replace the enterprise's existing operational systems." |
| T12-N2 | "It must retain a clear boundary between observing a system, proposing an action and being authorized to execute that action." |
| T12-N3 | "The factory may receive events from many systems, but consequential commands must pass through the target system's authorized command interface." (e.g. do not publish `PaymentReleased` to make the ERP pay; send an authorised command, then consume its confirmation event.) |
| T12-N4 | "I recommend normalizing incoming events into a common envelope, while retaining the original payload." |
| T12-N5 | "The factory should not build independent business-process logic around every application's native event format." |
| T12-N6 | Every connector "should account for": duplicate, delayed, out-of-order events; unavailable sources; malformed payloads; schema changes; auth failures; replay; failed processing. |
| T12-N7 | "receiving the same invoice-created event three times must not result in three payment workflows. That requires idempotent event consumers and persistent event identities." |
| T12-N8 | Introduce an integration dead-letter queue. |
| T12-N9 | "I would never make the Factory Engine dependent on directly modifying an ERP's internal database tables." CDC "only where the vendor and deployment model support it safely"; prefer the ERP's official API/webhook/integration interface. |
| T12-N10 | "For each important business entity and attribute, the enterprise must establish which system owns it." |
| T12-N11 | "All four refer to the same person, but none should silently overwrite the others' authoritative information." |
| T12-N12 | The factory "should maintain cross-system identity mappings without insisting that all tools use the same internal IDs." |
| T12-N13 | PRT graph and Operational Context Graph "should connect, but they must not become the same graph." |
| T12-N14 | "Authentication, identity management, authorization and business approval are four different responsibilities." |
| T12-N15 | "The Factory Engine still needs its own authorization enforcement for business operations." |
| T12-N16 | "The agent should not inherit an employee's full identity and permissions merely because that employee submitted the original request. Instead, use explicit delegation." |
| T12-N17 | "**An agent gets the permissions needed for the task, not the permissions possessed by the person who requested it.**" |
| T12-N18 | "The Factory Engine maintains the relationships among these tasks, while Forgejo remains authoritative for repository, branch and pull-request state." |
| T12-N19 | BI "should primarily read from analytical stores, rather than continuously querying the ERP's transactional database for everything." |
| T12-N20 | "The factory should not silently combine" differently defined metrics; "We need a centrally governed business metric catalogue." Every metric needs 8 attributes (model 4.9). |
| T12-N21 | Three analytics types "should be connected but not conflated." |
| T12-N22 | "Every cross-system execution should have correlatable identifiers" (9 ids, model 4.11); an auditor "starts with a financial transaction and traces it back through the entire business process and all technical execution activity". "I would regard this as one of the Factory Engine's most important capabilities." |
| T12-N23 | "The factory should make itself available through the tools people already use." "The factory should reduce coordination overhead, not introduce a second job-management burden for employees." |
| T12-N24 | A human approval needs: defined decision; authorised decision-maker; sufficient evidence; deadline or escalation policy; recorded result; link to the business object; traceable identity. "A manager cannot approve an action simply because a workflow happened to notify them. Their authority must be independently checked." |
| T12-N25 | Five separate control mechanisms (identity/authN, authorisation, data governance, operational security, business governance). Authorisation "should be evaluated independently of whether an LLM thinks an action is appropriate." |
| T12-N26 | "An agent may participate in a business process without inheriting unrestricted authority over it." |
| T12-N27 | Every important process should define: max event-to-processing delay, max queue age, allowed processing duration, escalation threshold, expected recovery behaviour, acceptable data staleness. |
| T12-N28 | "We should generally prefer explicit asynchronous coordination over attempting to make every independent system participate in one global database transaction." Use durable orchestration with retries, explicit completion conditions, compensating actions. |
| T12-N29 | **Three mandatory reliability controls:** Idempotency; Reconciliation ("Periodically compare the factory's process records with the authoritative records in connected systems"); Replayability ("reprocess retained events or rebuild projections without unintentionally repeating payments, emails or other external side effects"). "I would make these mandatory." |
| T12-N30 | "A connector is an adapter, not the owner of business logic." |
| T12-N31 | "The analytics platform should inform the Factory Engine, but it should not silently become the authority that executes enterprise actions." |
| T12-N32 | "It should still distinguish a detected anomaly from an actual problem. An unusual metric is a signal for investigation, not automatic evidence of failure." |
| T12-N33 | Avoid point-to-point mesh via three controls: connector isolation, event-based decoupling, authoritative data ownership. |
| T12-N34 | **EF-001 to EF-018** (full list in model 4.13) plus the organisational principle: "Departmental process owners retain authority over their business procedures, while the Factory Engine provides common execution and governance infrastructure." |
| T12-N35 | "I would integrate existing native functionality wherever possible... the Factory Engine should generally coordinate around that process rather than unnecessarily implement a competing version." "The factory should own cross-enterprise coordination. The ERP should own ERP-domain transactions." |
| T12-N36 | "Before selecting a particular ERP, event broker, workflow engine or BI platform, we should establish the Enterprise Context and Integration Model." Do not let "individual products dictate the architecture." |
| T12-N37 | Do not integrate every application first; follow the 9-step build order (model 4.15); "Start with authoritative reads and event subscriptions. Introduce controlled writes after validation and authorization are established." |

---

## 4. Models

### 4.1 Seven concepts that must not be confused (turn 11 sec 3)

| # | Concept | Answers | Analogy |
|---|---|---|---|
| 1 | SDD | What should be built and why | Engineering drawings and manufacturing requirements |
| 2 | Workflow | How work moves from state to state | Production route |
| 3 | Policy and business rules | What is permitted, required, prohibited | Operating regulations, quality tolerances |
| 4 | Skill | How to perform a kind of task | Specialist work instruction / SOP |
| 5 | Agent harness | Runtime for an agent | Workstation + equipment + safety interlocks + operator console |
| 6 | Process/workflow engine | Executes and tracks the process | Production control system |
| 7 | Software / enterprise factory | Combined operating production system | Whole plant and operating organisation |
| (+) | Evaluation harness | Repeatable testing environment for agents | (not given) |

Turn 11 sec 20 re-lists these as a 12-row concept table:

| Concept | Primary question | Output |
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
| Enterprise Factory Engine | How does the enterprise execute and improve its work? | Business outcomes, execution records, operational improvements |

Memory aid (verbatim gist): SDD specifies the factory's software; BPMN/CMMN describe flow;
DMN and policy systems describe governing decisions; skills capture specialist procedures;
harnesses run agent sessions; workflow engines execute the process; a factory combines it all.
"These are complementary, not competing approaches."

Division of labour in the lead example: **skill = how to research; workflow = whether research
is needed and what follows; policy = what is allowed; harness = runs the agent; engine =
controls the business process.**

### 4.2 Workflow anatomy (sec 6) and process-vs-instance table

A proper workflow has: starting condition; defined input; activities; preconditions; state
transitions; decisions and branching; dependencies; timers and events; failure and exception
handling; completion conditions; an execution history.

| Term | Example |
|---|---|
| Process definition | Approved invoice-processing procedure v3.2 |
| Workflow instance | Invoice INV-2026-001 under v3.2 |
| Activity | Validate invoice totals |
| Task instance | The actual validation assigned to an executor |
| Event | PO match completed |
| State | Awaiting manager approval |
| Decision | Meets automatic approval conditions? |
| Execution record | What happened in this run |

Workflow engine duties: start/persist instances; schedule tasks; handle timers and incoming
events; coordinate retries; maintain state; handle failures and recovery; record history.

### 4.3 Skill-instruction to enforcement table (turn 11 sec 11)

| Skill instruction | Factory should encode |
|---|---|
| Always reproduce a bug first | Mandatory reproduction artifact or documented exemption |
| Run all required tests | Deterministic test execution and pass/fail gate |
| Never exceed a spending threshold | External policy evaluation and authorisation check |
| Verify a customer before refund | Identity-verification precondition in the workflow |
| Check evidence before declaring resolved | Evidence requirement enforced by closure policy |
| Ask approval before publishing | Mandatory human approval state and authorisation token |

### 4.4 Agent harness (sec 7)

Conceptual components: Context assembly; Model interface; Tool and capability interface;
Permission and approval layer; Execution environment (shell, filesystem, browser, container);
Session state and tracing.

Agent loop (mermaid): receive task+context -> model reasons -> response or tool request? ->
tool request: harness checks permissions -> approved? no: deny/ask approval (back to model);
yes: execute tool -> capture result -> model reasons. Final response -> return result.
Statement: "This loop is not inherently deterministic... The harness provides a controlled
execution environment, not guaranteed correctness."

### 4.5 Five planes of the Factory Engine (turn 11 sec 15)

| # | Plane | Contents |
|---|---|---|
| 1 | Business and process definition | Process definitions, BPMN/CMMN models, decision tables, policies, service objectives, department requirements, approval models. Business should define: processes, activities, I/O contracts, state transitions, decision rules, policies, exceptions, approval requirements, roles/responsibilities, success criteria, business KPIs. "should not require an engineer to hard-code every business process." |
| 2 | Control and orchestration | Workflow engine, event routing, scheduling, process state, capability selection, resource allocation, task dispatch, execution authorisation. Decides: eligible work; process definition+version; ready activity; dependencies; which executor; which policy checks; whether human approval; what after completion/rejection/failure; resources. |
| 3 | Execution and capability | Humans, deterministic scripts, APIs, rules engines, apps, AI agents, harnesses, skill packages. Executor table: deterministic function, rules engine, external service, human, AI agent, agent+skill. |
| 4 | Assurance and observability | Validation, audit, provenance, event history, access control, security, financial accounting, quality, compliance evidence. |
| 5 | Experimentation and improvement | Evaluation scenarios, experiments, performance comparisons, capability promotion, policy changes, skill evolution, optimisation, business-impact measurement. Compares: process A vs B; skill v1 vs v2; agent config A vs B; human-assisted vs automated; allocation strategies; validation methods. |

Minimum audit record (sec 15.4): process definition+version; workflow instance; task and
activity ids; input and output references; executor identity and version; skill and policy
versions; start, completion and wait times; decisions and authorisation checks; tool calls
and external side effects; validation results; retry and exception history; human
interventions; direct operating costs; final business outcome.

Department flows (sec 14; same engine, different process/decision/policy/capability/data):

| Dept | Trigger | Flow |
|---|---|---|
| Software | New approved requirement | Specification -> Technical plan -> Tasks -> Implementation -> Tests -> Review -> Release |
| IT ops | Monitoring alert | Alert -> Classification -> Severity decision -> Diagnosis -> Remediation -> Verification -> Closure |
| Security | Security finding | Finding -> Enrichment -> Risk assessment -> Assignment -> Remediation -> Security validation -> Closure |
| Marketing/lead gen | Campaign brief or lead target | Brief -> Audience definition -> Eligibility checks -> Content preparation -> Compliance review -> Approval -> Publication -> Measurement |
| Sales | New lead/opportunity | Intake -> Deduplication -> Qualification -> Enrichment -> Assignment -> Engagement -> Follow-up -> Conversion |
| Accounts/finance | Invoice, payment request, reconciliation | Intake -> Validation -> Matching -> Approval -> Execution -> Reconciliation -> Audit |

Invoice workflow (mermaid in sec 6): received -> register -> extract fields -> validate
structure/totals -> passed? no: exception queue; yes: match PO -> matches? no: exception;
yes: approval threshold? manager required: wait for manager -> approved? no: reject/return,
yes: authorise payment; auto-eligible: authorise payment -> execute payment -> reconcile and
close.

### 4.6 Economics (sec 19)

Output vs outcome:

| Dept | Output metric | Business outcome |
|---|---|---|
| Software | PRs completed | Reduced defects, deploy lead time, maintenance cost |
| IT | Incidents handled | Reduced outage duration |
| Security | Vulnerabilities processed | Reduced risk and exposure |
| Marketing | Campaigns published | Incremental qualified pipeline or revenue |
| Lead gen | Leads collected | Qualified opportunities, conversion |
| Sales | Calls/proposals sent | Revenue, margin, win rate |
| Accounts | Invoices processed | Lower cost, fewer errors, timely reconciliation |

Formulas: `Cost per successful outcome = Total attributable process cost / Number of validated outcomes`;
`Net benefit = Measured benefit - Incremental operating cost`.

Attributable cost includes: human time, model usage, compute, API/external charges, tool
licences, rework, exception handling, review and approval, failure recovery.

Admitted difficulty: "The difficult part is attribution" (sales rise after a new workflow
does not prove causation; need baselines and, where possible, controlled comparisons).

Eleven questions every process run must answer: cost; business outcome; duration; human
share; agent share; deterministic-automation share; where time was consumed; rework;
exceptions raised; quality of final outcome; improvement vs previous process version.

### 4.7 Trust and promotion (sec 17)

Trust key (relationship among): agent identity; model + version; skill package + version;
tool permissions + version; harness version; process and policy versions; task class;
operating environment; risk classification.

Nine independent dimensions:

| Dimension | Measures |
|---|---|
| Task correctness | Correct result? |
| Process compliance | Followed approved procedure? |
| Policy compliance | Respected authorisation and restrictions? |
| Evidence quality | Claims adequately supported? |
| Reliability | Completes consistently? |
| Tool integrity | Tools used correctly, no unauthorised side effects? |
| Calibration | Expresses uncertainty appropriately? |
| Efficiency | Time and cost |
| Recovery | Recovers from errors, handles exceptions |

Six-tier promotion ladder (capability-specific):

| Tier | Name | Permission |
|---|---|---|
| 1 | Unqualified | Newly registered; offline evaluation and isolated testing only |
| 2 | Sandbox-qualified | Passed defined test scenarios + basic security and process-compliance checks |
| 3 | Shadow execution | Real tasks, proposed results, no consequential production actions |
| 4 | Supervised execution | Bounded work with human review/approval |
| 5 | Limited autonomy | Preauthorised tasks within explicit operational boundaries |
| 6 | Expanded autonomy | Wider activities after additional evidence and authorisation |

Rules on the ladder: promotion needs evidence (not time or rising score); automatic
demotion/suspension (policy violations, unusual failure rates, significant model change,
security incident); agent cannot self-promote; LLM never sole judge of own quality. No
transition table, thresholds, evidence quotas or sample sizes are given. Not stated:
whether demotion can skip tiers, how a score maps to a tier (no score is defined at all,
only "dimensions"), who the human approver is.

Trust also applies to packages (sec 27): agent+model config, skill package, tool adapter,
policy version, process definition, validation procedure.

### 4.8 Improvement loop (sec 18) state machine

Mermaid, reproduced as steps and transitions:

1. Collect execution evidence -> 2. Identify performance problem/opportunity -> 3. Generate
improvement hypothesis -> 4. Define measurable success criteria -> 5. Create candidate
process/skill/policy version -> 6. Run offline evaluation -> G1: passed? No -> "Reject or
revise candidate" -> back to 3. Yes -> 7. Shadow execution -> 8. Compare with current
baseline -> G2: material improvement without unacceptable risk? No -> reject/revise. Yes ->
9. Authorise canary promotion -> 10. Monitor production outcomes -> G3: promotion criteria
met? No -> rollback or suspend -> back to 1. Yes -> approve new version -> back to 1.

Seven improvement types, versioned independently: process (remove an approval step); policy
(clarify eligibility); skill (improve research method); agent (change model/config); tool
(more reliable CRM interface); allocation (cheaper eligible executor); measurement (improve
how "qualified lead" is defined).

Worked example (illustrative numbers, flagged as such): lead qualification at INR 80/lead,
12% qualification rate. Comparison table of current vs candidate across cost per lead,
qualification rate, false-qualification rate, sales acceptance rate, human review time,
policy violations ("must not regress"). Baselines for several are "required" (not yet
known).

### 4.9 Execution model (sec 25) flow

Event / scheduled trigger / human request -> Factory intake -> validate and create work item
-> resolve applicable process version -> deterministic workflow engine -> evaluate
preconditions and policies -> select eligible capability -> executor type? (deterministic:
script/function/API; human: work queue; agent: agent harness -> typed result) -> result
envelope -> validate output and evidence -> acceptance conditions met? no: retry / exception /
human review (back to engine); yes: commit permitted business action -> record state
transition and audit -> measure cost and business outcome -> experimentation and improvement.

Plus Rules 1 and 2 (T11-N37, T11-N38) and "24/7 does not mean 24/7 agent sessions" (T11-N39).

### 4.10 Capability Package vs Process Package (secs 12, 21, 26)

See 2.1. Relationship: "A process package can reference many capability packages. A
capability package can be used by multiple processes." Package must satisfy "its interface
and quality contract" so a skill can be updated without rewriting the workflow.

Three levels: Factory Engine (reusable platform) > Enterprise Factory Instance (one org's
configuration) > Factory Process (one process running).

### 4.11 Turn 12: systems taxonomy and ownership table

Four categories: record / work / execution / insight (see 2.2).

Authoritative-owner table (turn 12 sec 5):

| Information | Likely authoritative system |
|---|---|
| Purchase orders, procurement transactions | ERP / procurement |
| General ledger, financial postings | ERP / accounting |
| Inventory | ERP / inventory mgmt |
| Employee employment status | HRIS / ERP |
| User authentication | Authentik / enterprise IdP |
| Repository and PR state | Forgejo |
| Security incidents | Security/ITSM |
| Customer relationship records | CRM |
| Workflow execution history | Factory Engine |
| Cross-system process performance | Factory analytics platform |
| Agent evaluation and promotion evidence | Factory governance system |

Enterprise Context Model entity list (19): Organization, Legal entity, Department, Business
unit, Employee, External party, Customer, Supplier, Product, Service, Asset, Project,
Contract, Order, Invoice, Payment, Repository, Incident, Work item.

Identity-map example: Employee -> HRIS EMP-1042, Authentik user-882, Forgejo noor-dev, ERP
E-1042, Factory principal-73.

Operational projection example: Order #10082 -> ERP order ref, inventory reservation ref,
procurement request ref, logistics shipment ref, support case ref, Factory workflow instance.

PRT vs Enterprise Operational Context Graph:

| PRT | Enterprise Operational Context Graph |
|---|---|
| Models a problem and the reasoning around it | Models real business entities, relationships, process context |
| Claims, evidence, assumptions, formulations | Customer, employee, supplier, order, service, system references |
| How the system understands a problem | How the enterprise's operational info connects |
| Can hold competing hypotheses | Holds cross-system identity and relationship mappings |

### 4.12 Event contract (turn 12 sec 4)

Command/Event pairs: ApprovePurchaseOrder/PurchaseOrderApproved; CreateRepository/
RepositoryCreated; AssignEmployeeToTask/EmployeeAssignedToTask; ReleasePayment/
PaymentReleased; RevokeAccess/AccessRevoked.

CloudEvents-style normalised event (illustrative, not Forgejo-native):
`specversion` "1.0", `id` "evt-98231", `source` "forgejo/<org>/<repo>", `type`
"com.enterprise.repository.pull_request.opened", `subject` "repository/a-work-project/pull/142",
`time`, `data` {repository, pull_request, author}.

Three integration paths: (1) synchronous API, request->response, for immediate answers or
authorisation; (2) asynchronous event stream, producer -> broker -> many consumers; (3) data
sync/CDC, source DB -> CDC connector -> data platform.

Three data environments: operational systems -> operational integration and projections ->
analytical data platform -> BI and decision support.

Correlation ids (9): `enterprise_id`, `process_instance_id`, `work_item_id`, `activity_id`,
`trace_id`, `correlation_id`, `causation_id`, `initiating_principal`, `executing_principal`.

Metric catalogue columns (8): formal definition; accountable owner; source data;
calculation; dimensions and filters; update frequency; quality conditions; version history.
Example metrics: Qualified leads, Bookings, Recognised revenue, Gross margin, Lead
acquisition cost, Invoice processing cost, Mean time to resolution, Agent cost per accepted
task.

Latency tiers (illustrative, "not performance promises"): immediate/synchronous (auth,
policy authorisation); near-real-time seconds (incidents, orders, approvals, repo events);
short-delay seconds to minutes (lead enrichment, invoices, procurement); periodic analytics
minutes to hours; batch/historical scheduled.

Connector package (11 components): system identity; authentication; entity mapping; command
interface; query interface; event interface; schema mapping; permissions (minimum scopes);
reliability (retry, idempotency, error handling); reconciliation; observability (health,
latency, error, audit).

Example connectors: Forgejo (read repos/issues/PRs/workflow states; subscribe to repo and
workflow events; create/update authorised issues and PRs; record external ids and links;
map Git identities to principals); Authentik (resolve user/group identity; integrate
authentication and app provisioning; observe identity/access lifecycle events; connect
principals to Factory identities); ERP (read authoritative objects; submit permitted
commands; consume transaction/document events; map customers, suppliers, orders, invoices,
payments; reconcile against current ERP state).

### 4.13 Nine components (turn 12 sec 14)

| # | Component | Responsibility |
|---|---|---|
| 1 | Enterprise application ecosystem | ERP, HRIS, CRM, Forgejo, security, ITSM, doc mgmt |
| 2 | Identity and trust plane | Human/service/agent identities; authN; delegated authority |
| 3 | Integration and event plane | APIs, webhooks, CDC, event streaming, connectors |
| 4 | Enterprise context plane | Canonical entity ids, cross-system relationships, operational projections |
| 5 | Factory definition plane | Process definitions, policies, decision models, capability packages, org config |
| 6 | Factory execution plane | Scheduling, orchestration, work allocation, agents, humans, tools, deterministic execution |
| 7 | Assurance and governance plane | Permissions, validation, audit, compliance, provenance, operational controls |
| 8 | Data and intelligence plane | Operational analytics, warehouse/lakehouse, semantic metrics, BI, process mining |
| 9 | Experimentation and evolution plane | Controlled improvements, evaluations, promotion, rollback, economic optimisation |

Mapping from the five-plane model [inference]: old 1 -> new 5; old 2+3 -> new 6; old 4 ->
new 7 (and part of 8); old 5 -> new 9; new 1-4 and 8 are additions.

Component-level mermaid shows: APP<->API; APP->CDC->BUS; CONNECT<->ENGINE; BUS->ENGINE and
CONTEXT; ID->AUTH and ENGINE; PROCESS/POLICY->ENGINE; CAP->DISPATCH; ENGINE->DISPATCH
<->WORKERS; ENGINE->AUTH->VERIFY->ENGINE; ENGINE->AUDIT; BUS->STORE; APP->WH; STORE->WH->BI;
AUDIT->EVAL; BI->EXP; EVAL->EXP->PROMOTE->PROCESS and CAP. "A logical reference
architecture. It doesn't imply nine separate applications or nine Kubernetes deployments";
"initially implement a relatively small number of well-separated subsystems."

### 4.14 Constitution EF-001..EF-018 (turn 12 sec 19)

| ID | Principle |
|---|---|
| EF-001 | Factory Engine must not become the authoritative system of record for every integrated business domain |
| EF-002 | Every authoritative data domain must have an explicitly identified owner |
| EF-003 | All external integrations must use versioned, documented connector contracts |
| EF-004 | Cross-system events must preserve their origin and identity |
| EF-005 | Commands must be distinguished from events |
| EF-006 | Every consequential external action must pass through an authorization boundary |
| EF-007 | Human, service and agent identities must remain distinguishable |
| EF-008 | An agent may not inherit a human's full permissions merely because the human initiated a task |
| EF-009 | Business workflow state must not silently diverge from authoritative external transaction state |
| EF-010 | All material cross-system operations must be traceable to the initiating process |
| EF-011 | BI must not bypass business authorization or directly mutate transactional state |
| EF-012 | Process definitions, policies and capability packages must be independently versioned |
| EF-013 | Process improvements require controlled evaluation and appropriate authorization |
| EF-014 | Business outcomes must be distinguished from operational activity metrics |
| EF-015 | Failure of the LLM infrastructure must not disable deterministic enterprise operations |
| EF-016 | Integration failure must not cause silent loss of business events |
| EF-017 | Reconciliation must be available for systems that can become inconsistent or temporarily disconnected |
| EF-018 | Each process must declare its consistency, timing, retention and recovery requirements |

Note: the earlier constitution (turn 11 sec 30) has one sentence and is not numbered; EF-001..018
are described as additions to "the constitution we previously discussed".

### 4.15 Four models; build order; learning subjects

Four interconnected models (turn 12 sec 25): Enterprise Context Model (what exists);
Enterprise Process Model (how it operates); Factory Execution Model (what is happening now:
instances, tasks, agent executions, human assignments, external commands, transitions,
evidence, audit); Enterprise Intelligence Model (how well it performs and what should improve:
outcomes, costs, process performance, risk, experimentation, capability evaluation,
improvement). "much more powerful than one gigantic knowledge graph."

Nine-step build order (sec 22): 1 enterprise model (departments, processes, authoritative
systems, entities, stakeholders, responsibilities, data ownership); 2 identity and trust
(Authentik, human/machine ids, permissions, delegated execution); 3 integration foundation
(connector contracts, event intake, API access, identity mapping, normalisation, reliability,
audit correlation); 4 ERP + a few operational tools (authoritative reads and event
subscriptions first, controlled writes later); 5 Factory Engine (process definitions,
decision models, instances, assignments, approvals, durable execution); 6 employees (inbox,
contextual approvals, notifications, SSO, links); 7 analytical platform (warehouse, governed
metrics, BI); 8 agentic capabilities (skills, harnesses, bounded agents, evals, shadow,
promotion); 9 continuous improvement (process mining, experiments, economic attribution,
governed evolution).

Turn 11 build order differs: learning path (7 steps) puts state machines first, agents sixth.

Fourteen learning domains (sec 23): enterprise architecture; domain-driven design; master
data management; IAM; API architecture; event-driven architecture; CDC; distributed systems
(consistency, retries, idempotency, sagas, recovery); BPMN/DMN/CMMN; data engineering; BI;
process mining; security engineering; experimentation and evaluation.

Next architectural exploration (sec 26): Enterprise Context and Integration Model with 10
questions (entities; ownership; cross-tool identity; information movement; event/command/
query/transaction definitions; consistency without a shared DB; people/departments/authority/
responsibility; how the factory knows what work is happening; linking business events to
workflow instances and audit; reliable analytical view).

### 4.16 Learning laboratory (turn 11 sec 22)

| Exp | Name | What it adds | Test | Discovery |
|---|---|---|---|---|
| 0 | Manual factory | Paper invoice process (Receive -> Check -> Approve -> Pay -> Reconcile); who/what info/rules/parallelism/validation fail/authorisation | none | Process exists independent of software or AI |
| 1 | Deterministic workflow | Explicit states and transitions, fixed rules | Same invoice repeatedly: same decision for same input, state, policy version? then duplicates, invalid inputs, network failure, delayed approval, restarts | State machines, idempotency, retries, event history, durable execution |
| 2 | Business rules | DMN-like decision tables | Every combination yields expected decision | Orchestration and decision logic are different responsibilities |
| 3 | Skill package | Invoice-verification skill; compare no skill / skill / skill + deterministic scripts | identical inputs | Instructions vs enforced rules differ |
| 4 | Agent harness | Agent with bounded invoice tools, cannot approve or pay | malformed outputs, unapproved actions, missing evidence, tool failures | Harness runs agent; workflow and policy govern authority |
| 5 | The factory | Event source, queue, scheduler, concurrent instances, history, monitoring | Kill a worker mid-invoice, restart: recovers without duplicate payment? | Need durable state, resource mgmt, controlled side effects |
| 6 | Evaluation and promotion | Second skill version; same scenarios; shadow before supervised | | Capability measured, compared, gradually promoted without self-granted authority |

Discovery questions (sec 23) grouped by SDD, workflows, skills, harnesses, factories (4-5 each).

First experiment (sec 29): lead qualification A (deterministic rules + qualification formula
+ human receives result) vs B (same plus agent research with approved skill, deterministic
validation of its proposal). Compare correctness, missing info, human time, cost per
validated lead, processing time, policy compliance, quality of resulting opportunities.

### 4.17 SDD and Spec Kit details (sec 5)

SDD artifact sequence: Constitution -> Specification -> Clarification -> Plan -> Tasks ->
Implementation -> Convergence ("Check whether the implementation and its requirements have
actually converged"). Spec Kit minimal flow: `/speckit-constitution -> /speckit-specify ->
/speckit-plan -> /speckit-tasks -> /speckit-implement -> /speckit-converge`; extended path
inserts clarification, checklist, analysis; commands run as agent skills, user reviews
stage outputs. Idea-assessment flow: `Intake -> Research -> Define -> Shape -> Decide`,
ending `go`, `needs-clarification`, or `kill`. Limitation: "SDD does not by itself make
development deterministic."

PStack playbooks listed: investigation, bug fix, performance, hillclimb, feature,
refactoring, prototype; autonomous patterns: independent PR execution, parallel agent
work, multi-stage tasks, PR monitoring and recovery, session pickup, review of
agent-generated work; `autopilot-full` (independent PRs through verification and merging)
vs `autopilot-stack` (operator review before landing). Claimed: 22 playbooks, 24 principles.
Five lessons: single entry point with routing; explicit playbooks; parallelism needs
ownership + verification; measure before optimising; reusable engineering principles.

Matt Pocock skills named: `grill-me`, `grill-with-docs`, `domain-modeling`, `to-spec`,
`to-tickets`, `tdd`, `implement`, `code-review`, `research`. Three highlighted: grill-me
(requester clarification; ties to PUFE), domain-modeling (shared vocabulary; ties to PRT
and process modelling), tdd (behaviour as independently verifiable tests). Chain: conversation
-> specification -> traceable work items -> verified implementation.

---

## 5. Diagrams

| # | Turn | Type | Shows | Source |
|---|---|---|---|---|
| D1 | 11 sec 1 | Box stack | Enterprise factory analogy: orders -> planning/control -> stations + workers -> inspection/QC -> delivery/outcomes -> continuous improvement loop | Not mermaid; in 4.5 and sec 1 text |
| D2 | 11 sec 4 | Box stack | One lead through the system: event -> workflow engine -> policy engine -> agent task -> validation -> workflow transition | Described in 4.1 |
| D3 | 11 sec 6 | Mermaid flowchart | Invoice workflow with exception queue, PO match, approval threshold | Described in 4.5 (steps) |
| D4 | 11 sec 7 | Mermaid flowchart | Agent loop with permission check | Described in 4.4 |
| D5 | 11 sec 15 | Box stack | Five logical planes | Table 4.5 |
| D6 | 11 sec 18 | Mermaid flowchart (~22 lines) | Improvement loop, 3 gates, rollback | Described step by step in 4.8 |
| D7 | 11 sec 21 | Box stack | Capability Package folder contents | In 2.1 |
| D8 | 11 sec 25 | Mermaid flowchart | Execution model with executor-type branch and result envelope | Described in 4.9 |
| D9 | 12 sec 3 | Mermaid flowchart TB (~80 lines) | Integration-plane architecture: enterprise systems -> API/CDC/events -> factory (intake, process engine, policy, capability registry, execution gateway, human work) -> workers; assurance (audit, observability, lake, evaluation) | Over 40 lines, summarised: ERP/HR/CRM/DEV/SEC <-> API; same -> CDC -> EVENTS -> INTAKE; API <-> EXEC; ID -> PROCESS; INTAKE -> PROCESS <-> POLICY, CAP, HUMAN; CAP -> EXEC <-> AGENTS, CODE, HUMANS; HUMAN <-> PEOPLE; PROCESS -> AUDIT; EXEC -> OBS; EVENTS/ERP/CRM/DEV -> LAKE -> BI; AUDIT/OBS -> EXP -> PROCESS |
| D10 | 12 sec 14 | Mermaid flowchart TB (~85 lines) | The nine components | Summarised in 4.13 |
| D11 | 12 sec 17 | Box stack | Large-order scenario: ERP -> integration plane -> factory -> six departments (Finance, Inventory, Procurement, Operations, Security/IT, Sales) -> authoritative systems -> data platform and BI | Text in sec 17 |
| D12 | 12 sec 20 | Mermaid flowchart (~12 lines) | PUFE feedback loop: enterprise activity/events -> Enterprise Context Model -> analytics and anomaly detection -> potential problem/opportunity -> PUFE -> PRT problem representation -> investigation and formulation authorisation -> factory process execution -> cross-system business operations -> new events and outcomes -> back to activity | Source: `A -> B -> C -> D -> E -> F -> G -> H -> I -> J -> A` with those labels |
| D13 | 12 sec 1 | Box stack | Three analogies (nervous system, railway signalling, operating fabric) | In 2.2 and below |
| D14 | 12 sec 7 | Box stack | Forgejo event integration: issue opened -> event -> factory identifies repo/project/owner/type/process -> creates/updates work item -> software workflow | Text in sec 7 |

---

## 6. Methods and techniques

| Method | Role in the text | Stage |
|---|---|---|
| Spec-Driven Development (Spec Kit flow) | Defines what to build; improves inputs and intermediate artefacts; not deterministic by itself | Software production; "how we specify the factory's software" |
| BPMN | Prescribed process: activities, gateways, events | Process definition plane |
| DMN | Decision tables / business rules, separated from orchestration | Policy / decision engine; Experiment 2 |
| CMMN | Adaptive case work (security investigation) | Process definition plane |
| Orchestration vs choreography | Orchestration when order/approval/accountability matter; choreography for loosely coupled reaction | Control plane vs integration plane |
| Durable execution (Temporal) | Persist progress, replay history, distinguish technical failure from business outcome | Control plane; Experiment 5 |
| Idempotency, retries, timeouts, compensation/sagas, reconciliation, event dedup | Reliability set for external side effects | Control + integration |
| State machines | First learning topic | Experiment 1 |
| Skills / progressive disclosure (Agent Skills) | Procedural knowledge packaging | Execution plane |
| Tessl lifecycle (create, review, evaluate, version, distribute, maintain) and skill evaluation with/without plugin | Reference for skill registry and evals | Capability registry; Experiment 6 |
| PStack playbook routing | Inspiration for task router and integrated playbooks | Intake / dispatch |
| Matt Pocock composable skills | Inspiration for individual reusable procedures | Capability packages |
| Evaluation harness | Offline test of agents/skills | Experimentation plane |
| Shadow execution, canary promotion, rollback | Safe rollout of candidate versions | Improvement loop, trust ladder |
| A/B-style comparison with baselines, controlled comparison | Attribution of benefit | Economics |
| Event-driven architecture | Decoupling systems | Integration plane |
| CloudEvents | Event envelope | Integration plane |
| Transactional outbox (Debezium) | Atomic business change + event | For systems the factory controls |
| CDC | Analytical sync where vendor supports | Data path 3 |
| Kafka event streaming (replay) | Durable event stream | Integration plane |
| Dead-letter queue | Failed events not lost | Integration plane |
| OpenTelemetry | Technical tracing, context propagation | Observability |
| Semantic layer / metric catalogue (Superset cited) | One definition per metric | Data and intelligence plane |
| Process mining (discovery, conformance, performance) | Find real process, detect deviations, feed improvement hypotheses | Data/intelligence + improvement |
| Domain-driven design, master data management, enterprise architecture | Bounded contexts; cross-system identity; ownership | Study list |
| On-behalf-of delegation, scoped OAuth tokens | Agent identity and bounded delegation | Identity plane |
| System-of-record/work/execution/insight taxonomy | Placement of data and decisions | Architecture |
| Manufacturing-plant, nervous-system, railway-signalling analogies | Teaching analogies | Learning |
| Experiments 0 to 6, "one new concept at a time" | Learning method | Learning |

Analogy inventory (every analogy in the slice):

| Analogy | Maps to |
|---|---|
| Manufacturing plant (orders, stations, robots, QC, traceability) | Whole enterprise factory; "does not surrender control of the entire factory to a robot" |
| Engineering drawings | SDD |
| Production route | Workflow |
| Operating regulations and quality tolerances | Policy |
| Specialist work instruction / SOP | Skill |
| Workstation, equipment, safety interlocks, operator console | Harness |
| Production control system | Workflow engine |
| Whole plant + operating organisation | Factory |
| Specialist employee needing info, tools, permissions, procedures, supervisor, records | Why an agent needs a harness |
| Experienced engineering team lead routing work | PStack |
| Smaller composable procedures for specific failure modes | Matt Pocock skills |
| Nervous system (signals and responses; factory is not the organ) | Turn 12 whole |
| Central railway signalling (coordinates movement without owning every train) | Factory coordination role |
| Operating fabric (distributed org, observable and coordinated) | Integration without replacement |
| Point-to-point mesh | The anti-pattern (no analogy name, "integration mesh") |
| "Orchestration vs choreography" examples (invoice workflow vs customer-created reactions) | Two coordination styles |

---

## 7. Decisions and rejected alternatives

### Settled in the conversation (assistant's recommendations; user did not push back in these turns)

| # | Decision | Turn |
|---|---|---|
| S1 | The factory is a general enterprise work execution system; software is one domain | 11 |
| S2 | Deterministic engine owns workflow state, policy, authorisation; agents are bounded, replaceable executors | 11 |
| S3 | Harness bounded to one agent execution; Factory Engine governs enterprise work | 11 |
| S4 | Control plane must run with all LLMs off (acceptance test) | 11 |
| S5 | "Deterministic" means control logic given same recorded inputs/state/policy versions/events | 11 |
| S6 | Trust is contextual per capability, multi-dimensional, tiered, with evidence-based promotion and automatic demotion; no self-promotion | 11 |
| S7 | Skills are portable versioned work instructions; wrap in Capability Packages; do not execute PStack/Matt skills as enterprise processes | 11 |
| S8 | Convert skill instructions into engine-enforced logic where stable | 11 |
| S9 | Separate Process Packages and Capability Packages | 11 |
| S10 | Agents invoked on demand; 24/7 belongs to the runtime, not to live LLM sessions | 11 |
| S11 | Learning path is process machinery first, agents second, economics/governance third; next topic state machines | 11 |
| S12 | Factory integrates with, never replaces, ERP/CRM/ITSM/identity; ERP is an anchor, not master | 12 |
| S13 | Commands vs events; commands go through target system's authorised interface | 12 |
| S14 | Normalise events to a common envelope, keep original payload | 12 |
| S15 | Idempotency, reconciliation, replayability are mandatory | 12 |
| S16 | Three identity classes; agent gets task-scoped permissions, not requester's | 12 |
| S17 | Separate technical observability from business audit, link by ids | 12 |
| S18 | BI observes and informs; never executes or mutates | 12 |
| S19 | Factory reaches workers through existing tools (workbench, contextual integration, console) | 12 |
| S20 | Nine logical components, not nine deployments; start with a few subsystems | 12 |
| S21 | Process mining added to the learning map and improvement loop | 12 |
| S22 | PRT/PUFE get fed by enterprise-detected anomalies; Context Graph and PRT stay separate graphs | 12 |
| S23 | Next work: Enterprise Context and Integration Model before picking tools | 12 |
| S24 | Build order: model, identity, integration, ERP reads, engine, employees, analytics, agents, improvement | 12 |

### Explicitly rejected / avoided

| Rejected | Why (as stated) | Turn |
|---|---|---|
| LLM-driven enterprise (central agent decides processes, tools, permissions, business decisions) | "The business process is effectively hidden inside an LLM's instructions and reasoning." | 11 |
| Harness owning business process state | Scope creep of harness; agent could self-authorise | 11 |
| Single global agent trust score | Hides capability-specific strengths/risks; "Agent A = 95% trusted" is meaningless | 11, 12 |
| Collapsing trust dimensions into one number | One unauthorised financial action not offset by success rate | 11 |
| Treating completion count as improvement proof | Output is not outcome | 11 |
| Using PStack's control model wholesale | It is model-driven routing and delegation for AI coding | 11 |
| Treating Markdown skills as guarantees | "Instruction to an agent, not a deterministic guarantee" | 11 |
| Treating every site named Spec Kit as authoritative | Separate web properties (specdriven.ai, speckit.org vs GitHub) | 11 |
| Starting with agent frameworks | Agents would end up controlling the process | 11 |
| Adding two new concepts at once while learning | Cannot attribute failures | 11 |
| Factory as second ERP/CRM/ITSM/identity system | Competing sources of truth | 12 |
| Direct modification of ERP internal DB tables | Never | 12 |
| CDC where vendor does not support it safely | Prefer official API/webhook | 12 |
| Global distributed transaction across systems | Prefer async coordination + compensation | 12 |
| BI querying ERP transactional DB for everything | Read from analytical stores | 12 |
| Point-to-point integration mesh | Unmanageable dependencies | 12 |
| One universal business DB; one central enterprise agent; one giant workflow; one shared permission model; one universal trust score; one dashboard as enterprise truth | Table in sec 21 with reasons: competing truths; probabilistic hidden controller; mixed responsibilities and hard change; ignores differing security semantics; hides capability-specific risk; dashboards are views not records | 12 |
| One gigantic knowledge graph | Four models are more powerful | 12 |
| Merging PRT graph with Operational Context Graph | Different purpose | 12 |
| Making real-time mean global consistency | Prefer async + compensation | 12 |
| Auto-converting a BI anomaly into a policy change | Anomaly is a signal, not evidence of failure; owner approval needed | 12 |
| Picking a specific ERP/broker/engine/BI product first | Products would dictate architecture; ERPNext is "a useful reference", "wouldn't automatically conclude it is the right ERP" | 12 |
| Orchestrating everything or choreographing everything | Both needed | 11 |

---

## 8. Open questions (raised or deferred by the text)

| # | Question | Where |
|---|---|---|
| Q1 | How should the "Factory Engine constitution" be fleshed out beyond one sentence + EF-001..018? | T11 sec 30, T12 sec 19 |
| Q2 | Is the deterministic business-process engine built or bought (Temporal named only as reference)? | T11 sec 6.4 |
| Q3 | How to attribute business benefit to a process change ("The difficult part is attribution") | T11 sec 19.1 |
| Q4 | Baselines for false qualification, sales acceptance, human review time, policy violations "required" | T11 sec 18 |
| Q5 | First experiment: does agent assistance (Version B) beat deterministic (Version A) for lead qualification? "We will not assume B is better." | T11 sec 29 |
| Q6 | Which executor classes should each capability use; which tasks genuinely need an LLM | T11 sec 29 |
| Q7 | Whether the five/nine planes become separate services or modules | T11 sec 15; T12 sec 14 |
| Q8 | Which ERP is right ("depends on functional, legal, accounting, scale and integration requirements") | T12 sec 24 |
| Q9 | The Enterprise Context and Integration Model: ten scoping questions (see 4.15) | T12 sec 26 |
| Q10 | Latency/SLA values per process ("design examples, not performance promises") | T12 sec 12 |
| Q11 | Where authoritative ownership is ambiguous (HRIS vs ERP for employment status; ITSM overlapping a record system) | T12 sec 2, 5 |
| Q12 | When state machines/durable execution deep-dive happens (stated as the immediate next topic at end of turn 11) | T11 end |
| Q13 | How agent-detected problems are prioritised ("help an enterprise discover, investigate and prioritize problems") | T12 sec 20 |
| Q14 | Whether turn 10's user prompt completes (it is truncated) | T10 |

---

## 9. External claims needing verification

| Claim | Where | Note |
|---|---|---|
| Microsoft Agent Framework and VS Code docs define a harness as runtime scaffolding connecting model, context, tools; loop, state, approvals | T11 sec 3, 7 (cites `turn901061search0/1`) | Verify wording; "harness" is used loosely across vendors |
| specdriven.ai presents cycle: constitution, specification, clarification, planning, task decomposition, implementation | T11 sec 5 | |
| GitHub Spec Kit commands `/speckit-constitution ... /speckit-converge`, "converge" stage, idea-assessment `Intake -> Research -> Define -> Shape -> Decide` ending `go`/`needs-clarification`/`kill`; commands run as agent skills | T11 sec 5 | Command and stage names may have changed; `converge` and the idea-assessment flow are unusual details to check |
| OMG BPMN, DMN, CMMN are complementary standards with the stated focus | T11 sec 6.2 | Well-known; low risk |
| Temporal's durable-execution definition; distinguishes transient failure, permanent failure, normal negative business outcome | T11 sec 6.4 | Verify the three-way distinction is in Temporal docs |
| Agent Skills open format: folder with `SKILL.md`, optional scripts/references/assets; originally Anthropic, now open; progressive disclosure | T11 sec 8 | Verify at agentskills.io |
| PStack by "Lauren Tan (poteto)" at `github.com/cursor/plugins/tree/main/pstack`; entry `/poteto-mode`; "22 playbooks and 24 engineering principles"; `autopilot-full` vs `autopilot-stack`; configurable per-role models, multi-model review panels | T11 sec 9 | Counts and names need checking against the repo. Note the repo here (user's own installed pstack) lists skills such as `principle-*` and `poteto-mode`; counts not cross-checked |
| Matt Pocock skills repo list (`grill-me`, `grill-with-docs`, `domain-modeling`, `to-spec`, `to-tickets`, `tdd`, `implement`, `code-review`, `research`) and user-invoked vs model-invoked distinction | T11 sec 10 | The user's own installed set shows `grilling`, `domain-modeling`, `tdd`, `research`, `code-review`, `prototype`, `pr`, `wizard` etc., so names differ from those quoted (`grill-me` vs `grilling`; `to-spec`, `to-tickets`, `implement` not in the user's list). Version drift or error |
| Tessl: rules/skills/plugins/registry distinction; factory turns labelled GitHub or Linear issue into PR and shepherds feedback; skill evaluation compares with/without plugin; Enterprise offers mandatory skills, publishing controls, audit logs, BYOK, self-hosting | T11 sec 12 | Vendor claims |
| Tessl pricing: Free $0, Team $100/month, Enterprise custom; shared credit model | T11 sec 12 | Prices change; stated as "current" |
| Kafka: capture, store, process, route events; replay | T12 sec 4 | Low risk |
| Forgejo: webhooks with event-type and delivery headers; org-wide hooks; "v17 release introduced expanded workflow-job webhook notifications" | T12 sec 4.2, 7 | The v17 claim is specific and checkable |
| Frappe/ERPNext: REST/RPC, document-event webhooks, Socket.IO realtime | T12 sec 4.2, 13 | |
| CloudEvents attributes `id`, `source`, `type`, `subject`, `time`, `specversion`; duplicates via source+id | T12 sec 4.2 | Required attributes are id, source, specversion, type; `subject` and `time` are optional. The text lists all six without saying so [inference from the spec; verify] |
| Debezium outbox event router | T12 sec 4.4 | |
| Authentik: OAuth2/OIDC, SAML, LDAP, application providers, external sources, user/group provisioning | T12 sec 6 | |
| Superset: connects to many DB engines; visualisation; SQL; lightweight semantic layer | T12 sec 8.1 | |
| OpenTelemetry: traces, metrics, logs; context propagation | T12 sec 9 | Low risk |
| Numbers: INR 100,000 approval threshold; INR 150,000 invoice; INR 80/lead; 12% qualification; Procurement department; policy v4 | T11 | Illustrative; the text says "The exact values are illustrative" for the lead case |
| Latency tiers (seconds, minutes) | T12 sec 12 | "design examples, not performance promises" |
| Cite tags like `turn901061search0` | T11, T12 | Citations are opaque handles to a search session; sources not in the file, so none of the above are checkable from the transcript alone |

No benchmark or percentage claims about model performance appear in these turns.

---

## 10. Weaknesses

1. **"Deterministic" is quietly redefined.** The user asked for a system that "doesn't depend
   on LLMs" and is "deterministic". Turn 11 sec 16 redefines it as "control logic given the
   same recorded inputs, state, policy versions and event history." That is reasonable, but
   the redefinition is introduced mid-answer without saying the user's wording is being
   narrowed. The mechanism for determinism (replay of recorded event history, versioned
   policy) is named but no design is given. The accept/reject boundary of agent output
   ("Validate output and evidence", "Acceptance conditions met?") is where non-determinism
   re-enters, and that validator is undefined (turn 11 sec 25).

2. **"Evidence" and "validation" are the load-bearing words with no mechanism.** "Evidence
   requirements", "validate output and evidence", "evidence quality" (trust dimension),
   "sufficient evidence" (human approval) recur (T11 secs 11, 15.4, 17.2, 25; T12 sec 10.2)
   but no evidence schema, no validator type, no definition of "sufficient" is given. For
   non-code work (a marketing campaign, lead research) there is no oracle equivalent to a
   test suite. The text says validators "check required fields, evidence, source freshness
   and policy restrictions" (T11 sec 4), which checks form, not truth.

3. **The trust ladder has no scoring.** The user asked for a "trust score incrementation"
   system. The answer explicitly refuses a single score and offers nine dimensions and six
   tiers, but gives no thresholds, no sample-size rule, no transition conditions, no demotion
   ladder semantics, no definition of "material improvement" (T11 sec 18, gate G2), and no
   statistical test. "Automatic demotion" triggers are listed qualitatively ("unusual failure
   rates"). Promotion decisions say "the Factory Engine must determine eligibility" but who
   or what decides is circular: an engine that is itself deterministic needs thresholds that
   someone must set (T11 sec 17.3 to 17.4).

4. **Experiment design is shallow.** The improvement loop says "Shadow execution",
   "Compare with current baseline", "material improvement" but no power, no sample size, no
   multiple-comparison handling, no held-out set, no guard against Goodhart (metrics being
   gamed). Compare with TaskSpec ticket 21/24 which has all of these. "Controlled comparison"
   for attribution is mentioned once (T11 sec 19.1) and not developed.

5. **Skills are both the thing to rely on and the thing not to rely on.** T11 sec 8: skills
   are not guarantees. Sec 11: convert stable instructions to enforced logic. But sec 21's
   Capability Package places `skill/` beside `policies/`, `evals/` with no statement of
   which wins on conflict, and no definition of "stable". The claim "you could install or
   update a skill without rewriting the entire workflow, provided the skill continues to
   satisfy its interface and quality contract" assumes an interface contract and quality
   contract exist for a Markdown instruction. They do not in the current Agent Skills format.

6. **Package inventories are inconsistent** (see 2.3): three different lists of what a
   Capability Package contains, and the nine planes versus four models versus five planes
   versus "components" vocabulary shift across the two turns.

7. **Scope creep, enormously.** The user asked what SDD, workflow, harness and factory mean.
   Turn 11 ends with a full enterprise operating system; turn 12 expands to ERP, identity,
   data warehouse, BI, process mining, MDM, event streaming and 14 learning domains. The
   conversation has moved from "learn the vocabulary" to "design an enterprise OS" without a
   scoping decision. The text itself notes agentic engineering "becomes only one part of this
   much larger discipline" (T12 sec 23) and recommends pausing tool study (sec 26).

8. **No cost or feasibility estimate.** The nine-step build order (T12 sec 22) lists work
   that normally takes teams years (MDM, process mining, enterprise data platform) with no
   size, risk or sequencing evidence. The economic section demands cost-per-outcome but
   never costs the factory itself.

9. **Unverified authority citations.** The skill-package section describes PStack and Matt
   Pocock's skills with specific counts (22 playbooks, 24 principles) and skill names that do
   not match the user's own installed skill set (`grill-me` vs `grilling`; `to-spec`,
   `to-tickets`, `implement` absent from the user's list). Either the repos changed or the
   assistant described them from search snippets. Do not design from these names.

10. **Event and command definitions drift.** T11 sec 2.2 treats schedules and manual
    requests as events; T12 sec 4.1 defines an event as "a fact that has already occurred"
    and says commands are intentions. A human request is a command, not an event.

11. **Authority paradox in "agents may not promote themselves; LLM never sole judge".** If
    the evaluator is also an LLM (LLM-as-judge) with a human absent, the rule is violated in
    spirit. No alternative judge is named (deterministic tests exist for code but not for
    campaign copy or lead research). Weak for non-code domains.

12. **Governance gap: who owns the Register-equivalent?** EF-001..018 and the constitution
    are authored by the assistant; no change-control rule for the constitution itself, no
    owner. Contrast with TaskSpec's append-only Register (ticket 07).

13. **Integration reality understated.** "Replayability" without repeating payments,
    exactly-once effects across ERP and email, and "reconciliation" are stated as mandatory
    but are the hard part of the whole system. The text names the controls and not the
    mechanism (e.g. idempotency keys at each target, outbox, saga state).

14. **"Real-time ... submerged" is not given a decision.** The user wanted real-time; the
    answer defines tiers but concedes "illustrative", then recommends starting with reads
    and event subscriptions.

---

## 11. Mapping to the TaskSpec effort

Read: `docs/taskspec/map.md` and `docs/taskspec/GLOSSARY.md`.

### 11.1 What belongs to the work-intelligence layer (out of scope per the map)

The map's Out of scope says: "The work-intelligence and integration layer across Linear,
GitHub, herdr projects, email and Slack, with work classes (planned, unplanned, routine,
urgent) and budgets: its own map." Closed ticket 28. Ticket 12 keeps only the Task record
across dots-task, the ERP and taskwarrior.

Mapping of this slice to that boundary:

| Material in turns 11/12 | Belongs to |
|---|---|
| Entire turn 12 integration plane: event bus, CDC, connectors, normalised events, dead-letter queue, outbox, command-vs-event, connector package | **Work-intelligence/integration layer** (out of scope) |
| Systems of record/work/execution/insight taxonomy; authoritative data ownership; canonical identity map; Enterprise Context Model and Operational Context Graph | Work-intelligence layer / reference-layer map (identity and refs). For TaskSpec: only the `Ref` kind vocabulary and tracker links are relevant |
| Identity classes (human, service, agent), delegation, Authentik, scoped OAuth | Work-intelligence layer; TaskSpec only touches "who may be executor / author" (see Boundary) |
| BI, warehouse, semantic layer, metric catalogue, factory analytics, process mining | Work-intelligence layer. TaskSpec touches only the ledger fields that Runs must emit (ticket 16) |
| Work-intake from enterprise events (ERP order, Forgejo issue, BI anomaly creating work items); Enterprise workbench/management console | Work-intelligence layer (work classes, budgets) and "Where a TaskSpec is seen" (Not yet specified) |
| Real-time latency tiers, SLA per process | Work-intelligence layer |
| Nine components, EF-001..018, four enterprise models, build order | Out of scope as a whole; this is an enterprise architecture, not a unit-of-work contract |
| PUFE/PRT feedback loop from enterprise anomalies | Different effort (DPSE/PUFE). TaskSpec Parent/hierarchy could hold the resulting investigation Task, but PRT itself is not in map |
| Security/data governance five control mechanisms | Out of scope; TaskSpec only has the Boundary (write scope, read scope) |

### 11.2 What is IN scope for TaskSpec and which ticket it touches

| Slice idea | Relation | TaskSpec ticket / term | Detail |
|---|---|---|---|
| Skills are instructions, not guarantees; convert stable instruction into enforced rule (T11-N10, N11; table 4.3) | **SUPPORTS** | ticket 02 `Gate` ("written by the author, never by the executor"), ticket 07 fixed vocabulary, ticket 04 Task-level tests | TaskSpec already encodes enforcement in the Gate and in the validator that flags specs deterministically. Direct support for "a spec is not a prompt" |
| Control plane owns state; agent submits results, not state changes (T11-N16, N37) | **SUPPORTS** | `Run` (typed stop reason, `refused`, `gate_failed`), `Parent`, ticket 12 one task system | A Run reports an outcome; the task system owns the Task state |
| Agent must not self-promote; LLM not sole judge of own quality (T11-N26, N27) | **SUPPORTS** | `Gate` ("written by the author, never by the executor whose work it judges") | Same principle, stated better and already formal in TaskSpec |
| Process definition vs instance (4.2) | **EXTENDS** | `Task` vs `Run`; `TaskSpec` revision | TaskSpec has Task (identity, spec, revisions) and Run (one attempt). The slice adds a template-vs-instance distinction. A Task is roughly an instance; a "TaskSpec subtype" is roughly a process definition [inference]. Possible term to consider: whether subtypes should be versioned as reusable templates. Related to ticket 06 (subtypes add and narrow only) |
| Capability Registry and Capability Packages (versioned, typed artefacts, interface and quality contract) | **EXTENDS** | Not in TaskSpec. Nearest: `Register` (versioned approved language), delegate lanes in CLAUDE.md model routing | TaskSpec has no notion of which executor may take a Task. The map says only "delegated cheap models" and tier pricing in ticket 08. A capability-to-executor eligibility table could be a later subject but is currently unclaimed |
| Trust ladder (unqualified to expanded autonomy), per-capability trust | **EXTENDS** | Nearest: ticket 21 experiment method (win criteria), ticket 16 estimation by reference class with support labels | TaskSpec has no promotion/demotion for executors. The slice says trust is contextual (agent+skill version+task class); TaskSpec's reference-class estimator groups Runs the same way. A possible bridge: a Run's recorded executor tier and typed stop reasons are the evidence a promotion ladder would read. Out of current scope |
| Evidence-based promotion with demotion on policy violation | **CONTRADICTS (mildly)** | Ticket 21: win = +10 pts held-out, CI > 0, cost <= +20%, replicates on a 2nd tier | The slice's loop promotes on "material improvement" without those statistics. TaskSpec's bar is stricter and should win |
| Economic observability: cost per successful outcome, output vs outcome metrics, cost attribution | **EXTENDS** | Ticket 08 (size priced per tier in tokens, never money), ticket 31 (grounding impact: six grounds, max not sum), ticket 17 priority | TaskSpec prices size in tokens "never money". Slice computes cost in currency, benefit minus cost, with human time. **CONTRADICTS** the "never money" decision if adopted literally. TaskSpec ground for impact `spend at stake` is an input, not an output. Output vs outcome distinction supports ticket 08's "effort share is explicitly not progress" |
| "Never treat completion count as proof of improvement" | **SUPPORTS** | Ticket 08 "effort share is not progress", map note on effort vs progress | Same insight |
| Impact grounded in observable measures, no summed scores | n/a | Ticket 31 | The slice's 8-attribute metric catalogue (definition, owner, source, calculation, dimensions, frequency, quality, version) is a **possible template for how a grounding metric should be declared**, complementing ticket 31's grounds. Candidate EXTENDS, low priority |
| Controlled vocabulary and a register | **SUPPORTS** | Ticket 07, `Register` | Turn 11's repeated insistence on "do not confuse these seven terms", the concept table (4.1), and the Matt-Pocock `domain-modeling` role all mirror ticket 07. The slice does not offer a mechanism; TaskSpec does |
| SDD artefact chain: constitution, specification, clarification, plan, tasks, implementation, convergence | **SUPPORTS / EXTENDS** | Ticket 08 hierarchy (every level carries a spec in the same schema), ticket 30 level set, `Task`, `Parent` | SDD's tasks stage = TaskSpec Tasks; plan stage = a level above a Task. TaskSpec's recursion (one WorkItem type, closed registry) is more principled than SDD's fixed list. "Convergence" (checking implementation vs requirement) has no TaskSpec counterpart explicitly; the nearest is the Task-level test and Gate [inference] |
| Spec Kit's idea-assessment (`go`, `needs-clarification`, `kill`) | **EXTENDS** | Not in TaskSpec; `Run` has `refused` | A spec-level verdict (go/needs-clarification/kill) before any Run is not modelled. Task state/history is in Not yet specified; a `kill` or `needs-clarification` state should be considered there |
| Business-outcome vs technical-failure vs normal business state (T11 sec 6.4) | **EXTENDS** | `Run` stop reasons (`passed`, `gate_failed`, `cost_cap`, `time_cap`, `length_stop`, `no_change`, `refused`, `infra_error`) | The slice's three-way distinction is a good check on the eight stop reasons: `infra_error` = technical failure; `gate_failed`/`refused` = negative business outcome; waiting-for-human (a normal business state) is **absent** from Run stop reasons because a Run is one attempt. It belongs on Task state ("Task state and history", Not yet specified). Support for ticket 29's decision that stop reasons stay at eight (no waiting state needed on a Run) |
| "A 24/7 factory does not mean 24/7 agent sessions": persist and idle when waiting | **SUPPORTS** | `Run` is one attempt under one budget; Task endures | Same separation: Task state persists, Runs are bounded |
| Idempotency, replay, reconciliation, compensation | **EXTENDS** | Not in TaskSpec | The `Base` (commit pin) and "tests must fail at base" give idempotent-style re-validation for code; non-code Base is a "described world-state". Slice's idempotency concerns side effects on external systems; TaskSpec has no side-effect or re-run rule. Relevant to ticket 12 (task system across tracker/ERP): sync of Task state with ERP is exactly the "workflow state must not silently diverge from authoritative external state" problem (EF-009). **EXTENDS** ticket 12 |
| Authoritative data ownership: "which system owns each record and field" | **SUPPORTS** | Ticket 12 (one task system across dots-task, ERP, taskwarrior); ticket 28 (tracker links) | The slice states the discipline (every field has exactly one owner); ticket 12 should assign an owner to each Task field |
| Canonical identity map | **EXTENDS** | `Ref` (kind, locator, pin), ticket 27 | Ref has no concept of "same thing under different ids in different systems". Lives in the reference-layer map, not here |
| Commands vs events | **EXTENDS** | None; Run stop reasons are events | TaskSpec has no command/event vocabulary. If the task system emits events (Task created, spec revised, Run ended), the distinction is directly useful and could enter the Register |
| Human approval needs six elements (decision, authorised maker, evidence, deadline/escalation, recorded result, link to object, identity) | **EXTENDS** | TaskSpec "optional human-needs" field in ticket 02 | The seven-element list is a ready checklist for what a `human-needs` entry should contain. Candidate for ticket 02 amendment |
| Per-task identity and delegated permissions ("agent gets task permissions, not requester's") | **SUPPORTS** | Ticket 02 `Boundary` (write scope separate from read scope), default-deny (ticket 29) | A TaskSpec's boundary is exactly a task-scoped permission grant; slice's principle matches |
| Process package vs capability package; independently versioned | **EXTENDS** | `Register` is versioned; TaskSpec records the Register version it validated against | Suggests recording versions of the executor's inputs (skill/prompt version) on the Run, not only Register version [inference] |
| Departmental owners retain procedures; factory provides common infra | n/a | Ticket 08 (decomposed from Goal, Sprint) | Not relevant to the contract |
| "One universal trust score" etc. rejected | **SUPPORTS** | Ticket 17, ticket 31 (no summed scores; max not sum; "output is a tier and a queue position, not a score") | Same design stance as TaskSpec |
| Learning laboratory Experiments 0 to 6 | **EXTENDS** | Ticket 21/24 experiment method; experiments/PLAN.md | Experiment 3 (no skill / skill / skill + deterministic scripts) is almost exactly a TaskSpec arm design (free-text baseline vs enforced). Candidate arm: "skill-only vs skill + validator". Already in map as "enforcement ideas ... become arms" |
| PStack playbooks and Matt skills as inspiration | **SUPPORTS** | `project-flow` skill; notes: harness rules, cheap-agent tier, ratchet, context packs are "evidence only" | The user's installed stack already is these packages; no new TaskSpec decision, but turn 11 names a boundary: skills are not the authority |

### 11.3 Concepts the slice has that TaskSpec lacks entirely

| Concept | Why it might matter | Disposition |
|---|---|---|
| Task state machine with a `waiting-for-human` normal state, escalation deadlines | "Task state and history" is in Not yet specified | Likely IN scope when that ticket graduates |
| Executor eligibility / capability matching | Delegation to cheap models today is by lane/cell in `model-bench`; TaskSpec has no eligibility rule | Candidate new ticket, or defer to work-intelligence layer |
| Promotion ladder / shadow mode for an executor | Nightly experiment loop (ticket 25) is the nearest | Defer; touches executors, not specs |
| Spec-level go / needs-clarification / kill verdict | Part of lifecycle before dispatch | Candidate for Task state ticket |
| Cost in money vs tokens | Conflicts with ticket 08 "never money" | Needs an explicit decision; slice is a counter-example to take seriously only if ERP time-tracking is added |
| Reconciliation of Task state against the ERP/tracker | EF-009/EF-017 | Relevant to ticket 12 (one task system) and "Migrating existing work" |
| Business audit ids (correlation, causation, initiating vs executing principal) | Traceability of a Task through nested levels | Partly provided by `Parent`; initiating vs executing principal is absent; could be a Run field |
| Output vs outcome metric distinction | Already implicit in ticket 08 and ticket 31 | Already covered |

### 11.4 Strongest single link

The sec 11 table (T11) mapping each skill instruction to an engine-enforced check, together
with T11-N10 ("a Markdown skill is an instruction, not a guarantee"), is the same thesis as
TaskSpec tickets 02, 04 and 07: a spec's obligations must be mechanically checkable (Gate,
closed schema, Register), not left to an agent's goodwill. It independently arrives at the
Gate rule that the checker is never the executor.
