# Extract E: DPSE turns 13-15 (RFC-style paper, its audit, the six-volume plan)

PRIVATE. Source: `turn-13.md`, `turn-14.md`, `turn-15.md`. Not for commit.

What the slice is:

| Turn | Content |
|---|---|
| 13 | User asks for a "multi page downloadable research paper" in "normative language like ISO or internet RFC". Assistant only reads python-docx/PDF skill files. No content. |
| 14 | User: "it should include everything we have discussed and developed so far." Assistant writes ~1,000 lines of python-docx that generate the 38-page "DPSE Enterprise Factory Architecture Draft 0.1" (EF-ARCH-001). Extracted below from the code. A later patch pass (inside the same turn) changed some prose, added refs [31]-[37], rebuilt 3 diagrams. Extract reflects the PATCHED final text. |
| 15 | User: the RFC "includes way less than what we have discussed even just in terms of the DPSE". Assistant audits its own document, concedes it is badly underdeveloped, proposes a six-volume series and an eight-level specification method. |

Final deliverable (turn 14 closing message): "38 pages, ~14,000 words, 37 references", PDF + DOCX, "accessibility audit reports no outstanding findings". (Mid-turn the model also says "full 36-page draft". Inconsistent; see Weaknesses.)

Document identity: title "A Deterministic Enterprise Factory: Reference Architecture"; subtitle "Reference Architecture for Policy-Governed, Auditable, Economically Observable and Agent-Augmented Work"; Document ID `EF-ARCH-001`; Version 0.1 (Working Draft); Date 10 December 2026; Status "Proposed / Experimental / Non-Standard"; file name `DPSE_Enterprise_Factory_Architecture_Draft_0.1`; header "DPSE / ENTERPRISE FACTORY ARCHITECTURE  EF-ARCH-001 | DRAFT 0.1"; footer "Experimental Architecture Specification". Cover disclaimer: "not an issued IETF RFC, ISO standard, OMG specification, or certification profile." Author metadata: "Architecture Research Working Group".

---

## 1. Section map

All sections come from turn 14 (generated doc). Turn 15 adds the plan in section 7 of this extract.

| # | Heading | Notes |
|---|---|---|
| front | Cover | title, ID, status, non-standard disclaimer |
| front | Abstract | 3 paragraphs + 1 status paragraph |
| front | Status of This Memo | RFC 2119 / 8174 usage |
| front | Document conventions and normative language | keyword table |
| front | Table of Contents | static, 2-column table, page numbers hand-typed |
| 1 | Introduction | 4 paragraphs |
| 2 | Purpose, scope, objectives, and non-goals | 2.1 Purpose; 2.2 In-scope capabilities (9 bullets); 2.3 Non-goals (6 bullets); 2.4 Design objectives (table, 8 rows) |
| 3 | Foundational model and mental models | 3.1 Work as a state-changing activity; 3.2 Manufacturing-plant analogy; 3.3 Nervous-system analogy; 3.4 Systems of record, work, execution, insight (table) |
| 4 | Terminology | one table, 20 terms |
| 5 | Architectural principles and invariants | one table, EF-001 to EF-025 |
| 6 | Separation of concerns: specification, process, policy, skill, harness, and factory | table of 10 concepts; 6.1 SDD; 6.2 Business process, decision, case models; 6.3 Workflow vs workflow engine; 6.4 Orchestration vs choreography; 6.5 Durable execution |
| 7 | Skills, capability packages, agent harnesses, and engineering playbooks | 7.1 Agent Skills; 7.2 PStack; 7.3 Matt Pocock skills; 7.4 Tessl; 7.5 Capability package model; 7.6 Agent harness vs evaluation harness; 7.7 Reference project positioning (table) |
| 8 | DPSE, PUFE, and PRT: the problem-solving subsystem | 8.1 PUFE; 8.2 PRT and ontology; 8.3 PRT foundational dimensions; 8.4 Core ontology modules; 8.5 Proposition/assertion/evidence/assumption/hypothesis/conclusion; 8.6 Epistemic status and lifecycle independent; 8.7 Temporal semantics; 8.8 Justification, dependencies, invalidation; 8.9 Branching and reconciliation; 8.10 Problem maturity and readiness; 8.11 Discovery, framing, formulation; 8.12 Problem dossier |
| 9 | DPSE problem-solving engines and methodology intelligence | table of 4 subsystems + 2 paragraphs |
| 10 | Enterprise Factory reference architecture | Figure 1; 10.1 Logical planes; 10.2 Control vs execution plane; 10.3 Engine / Instance / Process; 10.4 Federated domain ownership |
| 11 | Enterprise context and data ownership model | 11.1 Canonical entity references; 11.2 Authoritative ownership; 11.3 Operational context graph; 11.4 Bounded contexts and data products |
| 12 | Enterprise integration and event architecture | Figure 2; 12.1 Connector framework; 12.2 Commands and events; 12.3 Event envelope; 12.4 Transport and CDC; 12.5 Integration paths; 12.6 Reliability rules; 12.7 Reconciliation |
| 13 | Process definition and execution semantics | 13.1 Definition contract; 13.2 Instance contract; 13.3 Task/activity states; 13.4 Workflow determinism; 13.5 Scheduling; 13.6 Human work and approval |
| 14 | Capability registry and execution boundary | 14.1 Executor classes; 14.2 Registry; 14.3 Execution gateway; 14.4 Harness responsibilities; 14.5 Agent output contract |
| 15 | Identity, authorization, and security governance | 15.1 Identity classes; 15.2 AuthN/AuthZ/approval; 15.3 ABAC; 15.4 Delegation; 15.5 AI-specific security; 15.6 Governance alignment |
| 16 | Assurance, audit, provenance, and observability | 16.1 Audit vs telemetry; 16.2 Business audit record; 16.3 Provenance; 16.4 Technical observability; 16.5 Integrity and retention |
| 17 | Data platform, BI, and enterprise intelligence | 17.1 Three data environments; 17.2 Metric catalogue; 17.3 Three analytics classes; 17.4 Process mining |
| 18 | Economic observability and business value | 18.1 Output is not outcome; 18.2 Cost attribution; 18.3 Example metrics; 18.4 Economic guardrails |
| 19 | Experimentation, evaluation, trust, and promotion | Figure 3; 19.1 Improvement objects; 19.2 Evaluation stages; 19.3 Capability-specific trust; 19.4 Trust dimensions; 19.5 Promotion tiers; 19.6 Statistical and causal caution |
| 20 | Twenty-four-hour operating model and reliability | 20.1 Continuous factory, on-demand agents; 20.2 Failure classes; 20.3 Sagas; 20.4 Availability and recovery; 20.5 24/7 controls |
| 21 | Representative enterprise process threads | 21.1 Software change; 21.2 IT incident/security; 21.3 Lead-to-revenue; 21.4 Procure-to-pay; 21.5 Employee equipment request; 21.6 Scientific/analytical investigation |
| 22 | Reference projects and technology positioning | table, 8 rows |
| 23 | Conformance profiles and acceptance criteria | profile table EF-0..EF-4; 23.1 Core acceptance tests (10) |
| 24 | Recommended learning, research, and adoption sequence | 11-stage table; 24.1 Suggested initial vertical slice |
| 25 | Open design questions and unresolved decisions | table, 12 rows |
| 26 | Limitations and claims not made | 8 bullets + 1 paragraph |
| 27 | Conclusion | 4 paragraphs |
| App A | PRT ontology reference | A.1 Entity families; A.2 Relationship families; A.3 Epistemic and temporal fields; A.4 Identity rules |
| App B | Illustrative process-definition contract | YAML |
| App C | Illustrative work and event contracts | C.1 work item envelope (YAML); C.2 normalized event envelope (JSON) |
| App D | Evaluation and promotion record | YAML |
| App E | Five-domain PRT acceptance scenarios | table, 5 rows |
| App F | Suggested competency questions | 14 numbered questions |
| refs | References | [1]-[37] |
| (removed) | Document history | deleted in a later patch ("captured in the cover metadata") |

Static TOC page numbers (final): 1→3, 2→4, 3→5, 4→6, 5→7, 6→8, 7→9, 8→11, 9→15, 10→15, 11→17, 12→18, 13→19, 14→21, 15→21, 16→23, 17→24, 18→24, 19→26, 20→28, 21→29, 22→29, 23→30, 24→31, 25→32, 26→32, 27→32, App A→33, B→34, C→35, D→36, E→36, F→37, References→37. TOC titles are abbreviated vs real headings (e.g. "6. Specification, process, policy, skill, harness, factory").

---

## 2. Defined terms

Source: Section 4 table (20 terms) unless noted. Quoted/closely paraphrased.

| Term | Definition |
|---|---|
| DPSE | "The emerging deterministic problem-solving environment/framework. Its exact expansion and system boundary remain provisional. In this paper it denotes the problem-solving and decision-intelligence capability family." |
| EFE / Factory Engine | "The deterministic enterprise work coordination and execution platform described by this specification." |
| PUFE | Problem Understanding and Formulation Engine; "interprets requests, investigates context and ambiguity, and produces candidate problem formulations." |
| PRT | After patch: "Problem Representation Theory: the architecture-specific name used by this specification for its proposed model of problem understanding, evidence, assumptions, formulations, dependencies, revisions, and justifications. It is not claimed to be a pre-existing standards-defined theory." |
| Problem dossier | "A versioned human-readable and machine-readable view of the PRT representation for a problem case." |
| Process definition | "A versioned specification of activities, states, events, decisions, dependencies, constraints, exceptions, and completion conditions." |
| Workflow instance | "One durable execution of a process definition with its own state, inputs, history, and correlation identifiers." |
| Case | "A work container whose path may adapt as new evidence and decisions emerge; it need not follow a completely predeclared sequence." |
| Policy | "An enforceable rule determining whether an action or state is permitted, required, or prohibited under defined conditions." |
| Decision model | "An explicit representation of a business decision and its inputs, logic, and outputs." |
| Capability | "A named ability that can be provided by a human, function, service, tool, or agent configuration." |
| Skill | "A package of procedural instructions and optional resources that an agent can load when relevant; it is not itself an authorization or workflow engine." |
| Agent harness | "The runtime scaffolding that assembles context, invokes a model, exposes tools, mediates execution, and records the agent session." |
| Evaluation harness | "A repeatable environment for executing test scenarios and measuring system or agent behaviour against expected outcomes." |
| Connector | "An adapter exposing a target system's API, event, query, command, identity, schema, and reliability semantics to the integration fabric." |
| Event | "A record that something happened; it is not a request to make it happen." |
| Command | "A request for an authorized action to be performed; it may be rejected." |
| Deterministic control | "Control decisions that are reproducible from the same recorded input, state, policy, and rule versions." |
| Probabilistic execution | "An operation whose result may vary, such as LLM interpretation, generative output, or uncertain external observation." |
| Business outcome | "A validated change in organizational value or condition, not merely an activity count or task completion marker." |
| Promotion | "A governed change that makes a candidate process, policy, skill, agent configuration, or tool version eligible for a higher-impact operating environment." |

Terms defined inline elsewhere in the document (not in Section 4):

| Term | Where | Definition |
|---|---|---|
| Work | 3.1 | "Work = State + Events + Activities + Rules + Resources + Outcomes", "conceptual rather than algebraic... a decomposition used to prevent category errors". |
| Activity / event / process / decision / outcome | 3.1 | Activity consumes inputs and resources, follows rules and permissions, produces outputs or changes. Event records that something happened. Process coordinates activities over time. Decision selects or authorizes a path. Outcome is evaluated against an intended result. |
| System of record / work / execution / insight | 3.4 | Authoritative domain transactions / specialist operational workspace / cross-system process coordination and bounded work dispatch / historical analysis and decision support. "Architectural roles, not mutually exclusive product categories." |
| SDD (Specification-Driven Development) | 6.1 | "A family of practices in which requirements, constraints, acceptance criteria, and implementation intent are made explicit before and during construction. The exact term is not a single universal standard." |
| Workflow / workflow engine / process definition / workflow instance / task / activity / event | 6.3 | Workflow = model of work (activities, events, gateways, dependencies, states, deadlines, exceptions, completion conditions). Engine = runtime that creates and advances instances. Process definition = reusable template. Instance = one execution with data, state, events, history. Task = unit of assigned work. Activity = defined operation. |
| Orchestration vs choreography | 6.4 | Orchestration: a process authority coordinates sequence and state. Choreography: independent participants react to events with no single controller. |
| Durable execution | 6.5 | Preserves workflow progress across process and infrastructure failures. |
| Agent Skills format | 7.1 | Directory with at least SKILL.md (YAML frontmatter + Markdown), optional scripts, references, assets; progressive disclosure. "Procedural knowledge for an agent. It is not a workflow definition, policy, authorization grant, or deterministic guarantee." |
| Capability package | 7.5 | Composition (not conflation) of: skill instructions; deterministic scripts; tool/API references; input/output schemas; policy references; data-access declarations; evaluation scenarios; provenance; license; dependencies; version; compatibility; owner; promotion state. |
| Agent harness vs evaluation harness | 7.6 | Distinct systems. "A production harness is not proof of correctness; an evaluation harness is not the production process controller." |
| PUFE (functional) | 8.1 | Upstream subsystem: interprets NL requests and enterprise evidence, identifies known/unknown, separates intent from proposed means, identifies assumptions and contradictions, constructs candidate formulations. |
| PRT (functional) | 8.2 | "Defines how the system constructs, questions, maintains, and validates its understanding of a problem... a versioned, provenance-aware representation that distinguishes real-world referents, representations, inquiry records, and assessments." |
| Formulation | 8.2 | "A hypothesis about what should be investigated, explained, changed, or decided; it is not an immutable definition of reality." |
| Proposition | 8.5 | "A structured truth-apt content item." |
| Assertion | 8.5 | "A communicative act expressing a stance toward a proposition." |
| EvidenceItem | 8.5 | "Information or an observation relevant to assessing a proposition." |
| EvidenceAssessment | 8.5 | Records how an item supports, challenges, or is neutral to a proposition within a defined scope. |
| AssumptionUse | 8.5 | Records a proposition provisionally relied on in a particular formulation, argument, or investigation. |
| HypothesisAssignment | 8.5 | Assigns a proposition an investigative role. |
| Conclusion | 8.5 | "A proposition produced through a traceable argument or inference." |
| Lifecycle vs epistemic assessment vs authorization | 8.6 | Lifecycle = where an entity is in its operational life. Epistemic assessment = degree and scope of justification. Authorization = permission for a particular action. Stored separately. |
| Justification | 8.8 | Records premises, inference rules, assumptions, scope, limitations, one or more SupportSets. |
| SupportSet | 8.8 | "A combination of premises sufficient under a defined rule." AND within a set; OR across independent sets. |
| InquiryBranch | 8.9 | A line of investigation with an immutable fork point. |
| Reconciliation | 8.9 | Explicit activity with parent branch references, compatible findings, conflicts, identity resolutions, unresolved issues. |
| Readiness | 8.10 | Evaluated for a specified next operation; outcomes blocked / conditional / ready. |
| Problem finding / framing / formulation | 8.11 | Finding = recognizes a concern or opportunity. Framing = explores alternative boundaries and perspectives. Formulation = develops a reasoned model of what to investigate or change. |
| Problem Dossier (functional) | 8.12 | Versioned view over PRT records; contents list in 8.12. |
| MIL (methodology intelligence layer) | 9 | "Selects, composes, orders, and switches methods using applicability, prerequisites, expected information gain, output requirements, limitations, cost, and diminishing returns." |
| Control plane / execution plane | 10.2 | Control = what is eligible, which process version, what is ready, which capability, which policy checks, which state transition. Execution = performs the activity through human, script, API, service or agent. |
| Factory Engine / Enterprise Factory Instance / Factory Process | 10.3 | Reusable platform / one organization's configured environment / versioned process or case definition run as one or more instances. |
| Operational context graph vs PRT graph | 11.3 | Operational graph models enterprise entities and relationships; PRT models claims, evidence, assumptions, hypotheses, formulations. "Not the same." |
| Command vs event | 12.2 | Command requests an action and may be rejected; event is a statement from its source that something happened. |
| Business audit vs technical telemetry | 16.1 | Telemetry: how software behaved. Audit: what happened in the organization, who, under what authority, which decision, which system recorded it. |
| Output vs outcome | 18.1 | Output = task counts, runs, PRs, invoices, emails, leads. Outcome = margin, cycle time, risk reduction, defects, service, conversion, rework, working capital. |
| Capability-specific trust | 19.3 | Contextual to capability, task class, agent/model version, skill version, tool set, harness, policy version, environment, risk level. |
| Saga / compensating action | 20.3 | Compensation "is not deletion: the audit trail retains the original operation and the compensating operation." |

Flags on defined terms:
- **"deterministic" has three senses**: title "A Deterministic Enterprise Factory"; abstract "deterministic, policy-governed"; Section 4 "Deterministic control" (reproducible from recorded input, state, policy, rule versions); 13.4 "Workflow determinism" (routing/transitions reproducible from event history). Turn 14 preface says "I'm also treating 'deterministic' precisely: control decisions should be reproducible from recorded state, policy and inputs; external systems and probabilistic agents can still produce variable outcomes". DPSE's own expansion in this doc is "deterministic problem-solving environment/framework" and is "provisional", while the user's usage elsewhere is "Deterministic Problem Solving Engine". Inconsistent name for DPSE.
- **"Factory Engine / EFE / Enterprise Factory / Enterprise Factory Engine"**: used interchangeably; 10.3 splits Engine / Instance / Process; Section 25 lists the DPSE/EFE relationship as an open question.
- **Document conventions says**: "The terms 'deterministic', 'agentic', 'factory', 'capability', and 'real-time' are used with the definitions in Section 3." Wrong section (terminology is Section 4); and "agentic", "factory", "real-time" have NO definition in Section 4 at all. "deterministic" and "capability" do.
- **Case** (Section 4 / CMMN) vs **ProblemCase** (PRT entity) vs "case" in "Business audit"/"incident case" in 21.2: same word, three uses.
- **Task** (6.3 "a unit of assigned work") vs "task" in 13.3 "Task and activity states" (work item) vs "work item" in App C. Task/activity/work item are used without a clear mapping.
- **Authorization** appears as: factory-level authorization decision (EF-005), PRT Authorization entity (permission to act on a formulation), and authorization lifecycle state. 8.6 says authorization "records permission for a particular action"; 15.2 splits authN / authZ / business approval.
- **Promotion**: defined for factory capabilities; the audit (turn 15) uses Volume IV "agent trust and promotion". No PRT-level promotion.

---

## 3. Normative statements

Doc-wide keyword table (front matter, verbatim):

| Keyword | Meaning in this document |
|---|---|
| MUST / MUST NOT | Absolute requirement or prohibition for a conforming implementation. |
| REQUIRED / SHALL | Equivalent to MUST where used in uppercase. |
| SHOULD / SHOULD NOT | Strong recommendation; an implementation may depart only after understanding and documenting the implications. |
| RECOMMENDED | Equivalent to SHOULD. |
| MAY / OPTIONAL | Permitted implementation choice. |
| Non-normative text | "Examples, rationale, analogies, diagrams, candidate technologies, and research observations do not create requirements unless explicitly stated as normative." |

Status of This Memo: "Its normative statements apply only to implementations that claim conformance to this document or to a profile derived from it. Implementers SHOULD treat the requirements as design targets until a formal conformance suite has been ratified." "Only the uppercase forms defined in those references [RFC 2119, RFC 8174] carry the special normative meanings."

The only formally numbered requirements are **EF-001 to EF-025** (Section 5) and the five conformance profiles **EF-0 to EF-4** (Section 23). Full text of those is in section 12 of this extract (Requirement inventory). Every other normative statement is unnumbered in the source; I assign ids `T14-Nn` in document order. Statements quoted verbatim (the sentence or clause containing the keyword).

Note on ids: EF-xxx are the document's own. T14-Nn are mine. Bullets in lists that carry no uppercase keyword but are phrased as rules are marked (rule).

| id | § | Statement (verbatim) |
|---|---|---|
| T14-N1 | 1 | "The factory MUST own process state, route work according to versioned definitions, enforce authorization, verify outputs, preserve execution history, and measure outcomes. AI agents MAY contribute bounded cognitive capabilities, but they MUST NOT become the source of authority for business policy, workflow state, or externally authoritative transactions." |
| T14-N2 | 3.3 | "[The nervous-system analogy] MUST NOT be interpreted as permission for the factory to act without policy or authorization." |
| T14-N3 | 3.4 | "The design MUST identify authoritative ownership at the entity and attribute level instead of assuming a single universal master database." |
| T14-N4 | 6 | The concepts (formulation, SDD, BPMN/CMMN, DMN, workflow engine, skill, tool, agent harness, evaluation harness, enterprise factory) "MUST NOT be collapsed into one 'agent workflow' abstraction." |
| T14-N5 | 6.1 | "The factory MUST still use independent tests, schema validation, policy checks, and review gates." |
| T14-N6 | 6.2 | DMN "1.7 beta existed at the research date and MUST NOT be treated as a final formal release." |
| T14-N7 | 6.2 | "The factory SHOULD support all three classes of work [BPMN predictable flow, DMN decision logic, CMMN adaptive case]." |
| T14-N8 | 6.2 | "Open-ended agent autonomy SHOULD NOT replace a well-defined, repeatable approval or transaction process." |
| T14-N9 | 6.4 | "The factory SHOULD use orchestration for auditable, approval-sensitive, cross-domain processes and event choreography where independent systems need loosely coupled reactions." |
| T14-N10 | 6.5 | "The Factory Engine SHOULD use a durable execution model or provide equivalent guarantees for long-running business workflows, timers, approvals, retries, and external signals." |
| T14-N11 | 7.1 | "For enterprise use, a skill MUST be versioned, reviewed, scanned, evaluated, dependency-identified, and associated with an accountable owner." |
| T14-N12 | 7.1 | "Its scripts MUST be treated as executable software and subjected to supply-chain and security controls. Its instructions MUST NOT override factory policy or expand execution permissions." |
| T14-N13 | 7.5 | "The EFE SHOULD define a capability package that composes, but does not conflate, the following typed artifacts: [list in section 2]." |
| T14-N14 | 7.5 | "Process definitions MUST reference capability identifiers and version constraints rather than embedding unversioned Markdown or tool logic inline." |
| T14-N15 | 7.6 | "The Factory Engine MUST retain ownership of business workflow state and authorize external effects through a separate execution boundary." |
| T14-N16 | 8.1 | PUFE "MUST NOT treat the user's first proposed solution as an established requirement. It MUST preserve the original input and trace each interpretation to its source." |
| T14-N17 | 8.2 | "The model SHOULD preserve multiple competing formulations until evidence, decision criteria, and operator authorization justify convergence." |
| T14-N18 | 8.3 | "The PRT design SHOULD make four philosophical perspectives explicit: ontology..., epistemology..., axiology..., and methodology..." (added by patch) |
| T14-N19 | 8.4 | "Domain profiles MAY reuse established external vocabularies where they fit... Such reuse MUST preserve domain meaning and MUST NOT force every PRT observation into a sensor-centric model." (added by patch; SOSA/SSN) |
| T14-N20 | 8.5 | Proposition/assertion/evidence/assessment/assumption/hypothesis/conclusion "are different roles and records; they MUST NOT be reduced to one universal 'fact' flag." |
| T14-N21 | 8.6 | "A hypothesis may be active, provisionally supported, and authorized for another test at the same time. These dimensions MUST be stored separately." |
| T14-N22 | 8.7 | "PRT MUST distinguish at least valid time... from recorded time... It SHOULD additionally record occurrence time, observation time, source time, and assessment time when relevant." |
| T14-N23 | 8.7 | "Corrections MUST preserve the earlier recorded understanding." |
| T14-N24 | 8.8 | "Material conclusions SHOULD have explicit justifications." |
| T14-N25 | 8.8 | "If one premise changes, the system MUST assess affected support sets rather than automatically invalidating every graph-reachable conclusion." |
| T14-N26 | 8.8 | "A prior decision may require reconsideration; it MUST NOT be silently reversed." |
| T14-N27 | 8.9 | "Shared sources and propositions may be referenced across branches, but branch-local assumptions, assessments, and conclusions MUST NOT overwrite one another." |
| T14-N28 | 8.9 | "A merged formulation MUST be a new revision and preserve lineage." |
| T14-N29 | 8.10 | "Readiness MUST be evaluated for a specified next operation, not as a universal scalar." |
| T14-N30 | 8.11 | "The system SHOULD permit deliberate, emergent, or hybrid inquiry according to uncertainty, stakes, reversibility, and information availability." |
| T14-N31 | 8.12 | "A Problem Dossier SHOULD include [list in 8.12]... Stable identifiers and provenance links MUST be preserved." |
| T14-N32 | 9 | "The engines SHOULD operate through feedback loops rather than a rigid one-way pipeline." |
| T14-N33 | 9 | (rule, lowercase "should", so by the doc's own convention NOT normative) "Method execution should distinguish deterministic operations, bounded cognitive operations, and human/real-world empirical operations." |
| T14-N34 | 10.2 | "The control plane MUST remain authoritative for process state and action eligibility. The execution plane MUST return typed results and evidence." |
| T14-N35 | 10.4 | "The enterprise MUST identify a business owner for every material process and policy." |
| T14-N36 | 10.4 | "The factory SHOULD provide common execution infrastructure without centralizing all business decisions into one 'mega-agent' or one universal process team." |
| T14-N37 | 11.1 | "The mapping itself MUST preserve source system, scope, confidence or resolution status, and history." |
| T14-N38 | 11.2 | "The enterprise MUST declare authoritative ownership at the entity and material attribute level. The factory MUST NOT silently overwrite source-system records because a synchronized projection appears different. Conflicts MUST be surfaced through reconciliation and ownership rules." |
| T14-N39 | 11.3 | "The factory SHOULD maintain a lightweight operational context model linking business entities to their native records and current process instances." |
| T14-N40 | 11.4 | "The enterprise context model SHOULD use domain boundaries and explicit mapping contracts rather than forcing every department into a single universal schema." |
| T14-N41 | 12.1 | "Each connector MUST declare system identity, supported API/query/command/event interfaces, authentication mechanism, schema versions, entity mappings, rate limits, retry behaviour, idempotency semantics, error taxonomy, reconciliation method, data classification, and observability contract." |
| T14-N42 | 12.1 | "Connectors SHOULD use documented application APIs and event hooks. Direct writes to foreign system databases are NOT RECOMMENDED." |
| T14-N43 | 12.2 | "The factory MUST NOT use a synthetic 'success event' as a substitute for a confirmed target-system transaction." |
| T14-N44 | 12.3 | "The factory SHOULD adopt CloudEvents or a documented compatible envelope, while preserving the original source payload and source schema version." |
| T14-N45 | 12.3 | "An event identity MUST be unique within the declared source scope; consumers MUST retain enough identity to detect duplicates." |
| T14-N46 | 12.4 | "An event broker MAY provide durable event streams, routing, retention, replay, and multiple consumer groups." |
| T14-N47 | 12.4 | "The transactional outbox pattern is RECOMMENDED for applications the enterprise controls when business state and event publication must be committed consistently." |
| T14-N48 | 12.6 | "Consumers MUST be idempotent for operations exposed to duplicate event delivery." |
| T14-N49 | 12.6 | "Event processing MUST handle delayed, duplicated, malformed, and out-of-order events explicitly." |
| T14-N50 | 12.6 | "Events that cannot be processed after bounded retries MUST be retained in an observable dead-letter or exception path." |
| T14-N51 | 12.6 | "Replay MUST NOT repeat irreversible external side effects without an idempotency key or explicit replay policy." |
| T14-N52 | 12.6 | "Connectors MUST expose health, lag, error, rate-limit, and authentication-failure metrics." |
| T14-N53 | 12.6 | "Cross-system workflows SHOULD use durable orchestration and compensating actions where a global atomic transaction is unavailable." |
| T14-N54 | 12.6 | "The factory MUST distinguish event receipt, workflow creation, command dispatch, target acknowledgement, and business completion." |
| T14-N55 | 12.7 | "The factory MUST NOT assume global consistency across independent systems. It SHOULD track expected cross-system state transitions and reconcile them against authoritative systems." |
| T14-N56 | 13.1 | "A process definition SHOULD contain: process identity and version; owner; purpose; trigger types; input and output schemas; initial state; activities; dependencies; decision references; policy references; capability requirements; timers; retry and timeout policies; exception paths; approval conditions; completion and cancellation semantics; retention requirements; service objectives; and evaluation references." |
| T14-N57 | 13.2 | "A workflow instance MUST contain: instance ID; process definition ID and version; tenant/enterprise scope; business-object references; correlation and causation IDs; current state; pending and completed tasks; event history; deadlines; authorizations; output references; and audit/telemetry correlation. Process instances MUST survive worker restarts and recover according to declared durability requirements." |
| T14-N58 | 13.3 | "A rejection is not a technical failure. Waiting is not failure. A timeout may be a technical or business condition according to the process definition. The engine MUST represent these separately." |
| T14-N59 | 13.4 | "The engine MUST make routing, state transitions, eligibility checks, retries, and authorization decisions reproducible from the same recorded event history, process definition, policy versions, and inputs." |
| T14-N60 | 13.4 | "Such variability MUST be captured as input or result evidence and handled by explicit exception policy." |
| T14-N61 | 13.5 | "The scheduler SHOULD allocate tasks based on declared capability, availability, cost, latency, risk, locality, data access, workload, and policy constraints." |
| T14-N62 | 13.5 | "A task requiring human approval MUST NOT be assigned to an agent as a substitute approver unless the enterprise explicitly defines and authorizes that decision authority. Resource allocation decisions SHOULD be recorded for economic analysis." |
| T14-N63 | 13.6 | "Human tasks MUST identify the required decision or action, authorized role or principal attributes, due date or escalation rule, relevant evidence, source-system object, and recorded outcome." |
| T14-N64 | 13.6 | "A notification is not an approval. The factory MUST validate the approver's current authority at the time the decision is recorded. Employees SHOULD be able to act through existing systems where appropriate or through a unified workbench that links to the authoritative system." |
| T14-N65 | 14.2 | "The Capability Registry MUST maintain capability identity, version, owner, executor type, supported task classes, input/output contracts, prerequisites, permissions, dependencies, cost profile, evaluation record, compatibility, operational status, and promotion tier." |
| T14-N66 | 14.2 | "The registry MUST NOT treat a capability name as proof of eligibility; each invocation must evaluate current constraints and authorization." |
| T14-N67 | 14.3 | "Every consequential action SHOULD pass through an execution gateway that checks principal, task scope, resource, action, policy, approval, environment, and idempotency." |
| T14-N68 | 14.3 | "The gateway MUST bind the resulting command to the initiating process and task. Agents SHOULD return action requests or typed proposals; the gateway decides whether an external effect may be performed." |
| T14-N69 | 14.4 | "The harness SHOULD assemble minimum necessary context, load approved skills, expose only permitted tools, enforce execution limits, mediate approvals, record model and prompt/configuration identity, capture tool requests and responses, and terminate or suspend sessions according to policy." |
| T14-N70 | 14.4 | "The harness MUST NOT be the sole business-policy authority. The Factory Engine MUST own workflow state independently of the agent session." |
| T14-N71 | 14.5 | "Every production agent task MUST declare the expected output schema, evidence requirements, uncertainty representation, allowed data sources, permitted actions, and completion conditions." |
| T14-N72 | 14.5 | "Free-form text MAY be included as an explanatory artifact, but it MUST NOT be the only representation for a consequential business result where structured data is feasible." |
| T14-N73 | 15.2 | "Authentication, authorization, and business approval... These responsibilities MUST remain distinct." |
| T14-N74 | 15.3 | "The factory SHOULD support policy decisions based on subject, object, action, and environment attributes." |
| T14-N75 | 15.4 (rule) | "An agent MUST receive only the minimum scopes required for its assigned task." |
| T14-N76 | 15.4 | "Delegated authority MUST identify the delegator, delegate, purpose, resource scope, action scope, validity period, and revocation mechanism." |
| T14-N77 | 15.4 | "An agent MUST NOT grant permissions, approve its own promotion, modify its own policy, or expand its own access." |
| T14-N78 | 15.4 | "High-impact operations MUST require a current independent authorization decision." |
| T14-N79 | 15.4 | "Credentials MUST be short-lived where practical, stored in an approved secrets system, and unavailable to untrusted prompt content." |
| T14-N80 | 15.4 | "Tool and connector credentials MUST be separated by environment and tenant boundary." |
| T14-N81 | 15.5 | "The security model MUST address goal hijacking, tool misuse, identity and privilege abuse, agent supply-chain vulnerabilities, unexpected code execution, memory/context poisoning, insecure inter-agent communication, cascading failures, human-agent trust exploitation, and rogue-agent behaviour." |
| T14-N82 | 15.5 | "Skills, prompts, tool descriptions, retrieved documents, model outputs, memory records, and inter-agent messages MUST be treated as untrusted inputs unless authenticated and validated. An agent MUST NOT be able to elevate its own privileges by persuading another agent or worker to execute an unapproved command." |
| T14-N83 | 15.6 | "The architecture SHOULD be designed to support enterprise information-security and AI-management governance." |
| T14-N84 | 16.1 | "The architecture MUST maintain both forms of evidence [business audit and technical telemetry] and correlate them." |
| T14-N85 | 16.3 | "PRT SHOULD align its provenance concepts with PROV-O where useful. Every material conclusion MUST be traceable to sources, activities, premises, and assessments." |
| T14-N86 | 16.4 | "The factory SHOULD propagate correlation identifiers across connectors, workflow activities, harness calls, and external APIs. Technical spans SHOULD record latency, retries, status, service identity, and dependency. Sensitive business payloads SHOULD NOT be copied into telemetry without data-classification and retention controls." |
| T14-N87 | 16.5 | "Audit records MUST be tamper-evident and access-controlled. The architecture SHOULD use append-preserving records or equivalent controls for material decisions and state transitions. Retention MUST follow legal, contractual, privacy, and business policy." |
| T14-N88 | 17.1 | "The analytical platform SHOULD consume governed events and supported data interfaces. BI workloads SHOULD NOT place uncontrolled load on transactional ERP or HR systems." |
| T14-N89 | 17.2 | "A metric MUST have an accountable owner, definition, unit, numerator/denominator where applicable, source systems, transformation logic, dimensions, filters, refresh expectation, data-quality conditions, and version. Metrics with the same display name but different business meaning MUST remain distinct... these MUST NOT be silently combined." |
| T14-N90 | 17.4 | "The factory SHOULD preserve event logs with case identifiers, activity names, timestamps, resource identities, and relevant attributes sufficient to analyze actual process paths... The architecture SHOULD distinguish an observed process from its approved normative model." |
| T14-N91 | 18.1 | "Each process MUST distinguish output measures from outcome measures." |
| T14-N92 | 18.2 | "A process SHOULD attribute direct and allocated costs to workflow instances and validated outcomes. Cost categories MAY include human time, model usage, compute, storage, API fees, external subscriptions, tool licensing, review effort, rework, failure recovery, and exception handling. Attribution method, allocation basis, and uncertainty MUST be documented." |
| T14-N93 | 18.2 | "The organization MUST define its benefit model and avoid double counting... the dashboard MUST distinguish observed correlation from measured incremental impact." |
| T14-N94 | 18.4 | "An efficiency improvement MUST NOT be accepted solely because it reduces unit cost if it materially degrades correctness, security, compliance, fairness, customer outcomes, or long-term maintainability. Process owners MUST define guardrail metrics and unacceptable risk thresholds before promoting a candidate version." |
| T14-N95 | 19.1 | "The factory SHOULD treat each proposed improvement as an experiment with an explicit hypothesis, target process/capability, baseline, candidate version, test population, expected benefit, guardrails, evaluation method, owner, approval, and rollback plan." |
| T14-N96 | 19.3 | "Trust MUST be contextual to the capability, task class, agent/model version, skill version, tool set, harness, policy version, environment, and risk level. A single global score such as 'Agent A is 95% trusted' is inadequate." |
| T14-N97 | 19.5 | "Promotion MUST require version-specific evidence and an authorized decision. An agent MUST NOT promote itself, change its own trust tier, or expand its own allowed tools. Demotion and suspension conditions SHOULD include critical policy violation, material quality regression, security incident, model/skill/tool change, drift, or unexplained increase in exceptions." |
| T14-N98 | 19.6 | "Evaluation SHOULD use representative samples, fixed scenarios, suitable control or baseline comparisons, stratification by task/risk class, confidence intervals where applicable, and explicit treatment of selection bias." |
| T14-N99 | 20.1 | "Agent sessions SHOULD be invoked only when an activity requires them." |
| T14-N100 | 20.3 | "The process definition SHOULD specify compensating actions for operations that can be reversed or semantically offset." |
| T14-N101 | 20.4 | "Each process MUST declare service objectives, maximum queue age, maximum event-to-start latency, execution timeout, retry policy, escalation threshold, recovery procedure, and data-retention requirement. The platform SHOULD support worker restarts, durable timers, process history, dead-letter inspection, replay with side-effect protection, backup/restore, and tested disaster recovery." |
| T14-N102 | 20.5 (rule) | 6 bullets, no keywords: separate liveness from business completion; bounded concurrency and quotas per tenant/department/process/capability; circuit breakers, backpressure, queue limits; expose event lag, workflow age, task age, exception rate, agent latency, tool failures, human approval delay; safe pause/resume/cancel/drain/maintenance; preserve process-definition version compatibility for in-flight instances or define explicit migration. |
| T14-N103 | 21.2 | "[Agents] MUST NOT perform privileged changes outside the approved runbook and authorization." |
| T14-N104 | 21.4 | "Payment authorization MUST be evaluated independently and the command MUST be issued through the ERP connector with idempotency and reconciliation." |
| T14-N105 | 23 | "A system claiming conformance to this experimental specification MUST identify the profile and requirements it implements." |
| T14-N106 | 24 | "The architecture SHOULD be developed through controlled experiments rather than a broad first deployment." |
| T14-N107 | 24.1 | "The first vertical slice SHOULD be a small lead-qualification or invoice-verification process." |
| T14-N108 | 26 | "[The system] MUST represent residual uncertainty and the coverage limitations of its investigations." |
| T14-N109 | App A.3 | "Epistemic assessment SHOULD record subject proposition, scope, assessor, method, evidence references, assessment result, limitations, assessed_at, and review triggers. Time-sensitive records SHOULD distinguish valid_time and recorded_time, and SHOULD capture occurred_at, observed_at, and source_time when relevant." |
| T14-N110 | App A.3 | "Proposition identity MUST include material semantic qualifiers; raw sentence hashes MUST NOT be treated as semantic identity." |
| T14-N111 | App A.4 | "Every persistent entity MUST have a stable identifier independent of mutable display text." |
| T14-N112 | App A.4 | "Source fragments MUST be identified against an exact source artifact version and locator." |
| T14-N113 | App A.4 | "An assertion is a distinct communicative event even when it repeats an existing proposition." (rule, phrased as fact) |
| T14-N114 | App A.4 | "An assessment is a distinct record; reassessment creates a new assessment rather than overwriting the old one." (rule) |
| T14-N115 | App A.4 | "A formulation retains a stable identity across revisions; each immutable revision has its own identity." (rule) |
| T14-N116 | App A.4 | "Similarity MUST NOT be treated as identity. Merges and equivalence decisions MUST preserve lineage." |
| T14-N117 | App A.4 | "Derivation and formulation lineage graphs MUST be acyclic; causal models may include feedback cycles where meaningful." |
| T14-N118 | App C.2 | "Sensitive data SHOULD be stored in appropriately classified storage and referenced by controlled identifier rather than copied indiscriminately into the event bus, traces, or model context." |
| T14-N119 | App D | "Numeric thresholds MUST be established by the process and risk owner. This paper intentionally does not prescribe universal trust scores or pass thresholds." |
| T14-N120 | 8 (rule) | Principle without keyword: "Lifecycle states... Authorization... These dimensions MUST be stored separately" is T14-N21. Also 2.3 non-goals (rule): "It does not require that every enterprise process use an AI agent"; "does not require one workflow engine, event broker, graph database, BI platform, or identity product." |

Other rule-like text without keywords: Section 8.5 "Conclusion ... traceable"; Section 15.1 "required treatment" column (see Models); 13.3 state semantic distinctions; 19.3 "A capability may be eligible for supervised research yet not be eligible to approve a payment".

---

## 4. Models

### 4.1 Work model (3.1)
`Work = State + Events + Activities + Rules + Resources + Outcomes` (conceptual, non-algebraic). Examples: lead/invoice/repository/employee/incident/order = business entity; "Validate invoice totals" = activity; "Invoice approved" = event or state transition; "Amount above threshold requires manager approval" = policy; workflow instance coordinates sequence and history.

### 4.2 System classes (3.4)

| Class | Responsibility | Examples |
|---|---|---|
| System of record | Authoritative domain transactions and records | ERP, accounting, HRIS, CRM, inventory |
| System of work | Specialist operational workspace | Forgejo, ITSM, security consoles, document platforms |
| System of execution | Cross-system process coordination, bounded work dispatch | Enterprise Factory Engine, workflow runtime, policy engine |
| System of insight | Historical analysis, decision support | Warehouse/lakehouse, BI, metrics, process mining |

### 4.3 Design objectives (2.4)

| Objective | Required architectural property |
|---|---|
| Control independence | Core process control remains operational if LLM/model providers are unavailable |
| Business ownership | Departments retain authority over domain policies and authoritative records |
| Traceability | Material actions and conclusions link to initiating events, identities, policy versions, inputs, evidence |
| Composability | Processes reference reusable capabilities; capabilities not hard-coded into one process |
| Interoperability | Connectors expose versioned contracts, preserve native system identity and provenance |
| Economic observability | Each process attributes cost, effort, quality, business outcome to a defined unit of work |
| Governed evolution | Changes evaluated, authorized, versioned, monitored, reversible where technically possible |
| Human integration | Employees review, approve, contribute evidence, perform tasks in existing tools or a unified workbench |

In-scope (2.2, 9 bullets): capture events/requests/schedules/signals; versioned process/case/decision/policy/capability definitions; durable workflows with explicit state, event, retry, timer, exception, approval semantics; integrate ERP/CRM/HRIS/source control/ITSM/security/collaboration/identity/BI/data; allocate work to humans, functions, services, bounded agents; preserve business audit, provenance, authorization, telemetry, economics; measure outputs/outcomes/costs/risk/quality vs baselines; governed experimentation and promotion; use PUFE/PRT for enterprise problems.
Non-goals (2.3, 6): no universal ERP data model; not every process uses an agent; no single mandated workflow engine/broker/graph DB/BI/identity product; no promise of deterministic outcomes from external systems, humans, models; no single ontology replacing domain semantics; no final protocol or machine schema.

### 4.4 Separation of concerns (Section 6 table)

| Concept | Primary question | Primary artifact | Authority |
|---|---|---|---|
| Problem formulation | Are we solving the right problem? | Problem dossier / competing formulations | PUFE + authorized operator |
| SDD | What should be built and why? | Specification, plan, tasks, acceptance criteria | Product / process owner |
| BPMN / CMMN | How does work proceed? | Process or case model | Business process owner |
| DMN / policy | Which decision or rule applies? | Decision tables / policy rules | Business policy owner |
| Workflow engine | What happens next? | Workflow instance and state transitions | Factory Engine |
| Skill | How should an agent perform a task? | Versioned procedural package | Capability/package owner |
| Tool/API | What operation can be performed? | Tool contract and implementation | Target system owner |
| Agent harness | How is an agent session executed? | Session, context, tool calls, trace | Runtime operator |
| Evaluation harness | How is behaviour tested? | Scenarios, measurements, reports | Evaluation owner |
| Enterprise factory | How is organizational work coordinated and improved? | Processes, executions, audits, outcomes | Enterprise governance |

SDD sequence (6.1): constitution or governing principles; problem/feature specification; clarification; technical plan; task decomposition; consistency analysis; implementation; convergence against the approved specification.

Capability package directory (7.1 code block): `capability-package/ manifest.yaml, SKILL.md, scripts/, references/, assets/, schemas/, policies/, evaluations/`.

### 4.5 Reference project positioning (7.7 and 22)

| Project | Contributes | Does not replace |
|---|---|---|
| GitHub Spec Kit [23] | Specification-to-plan/task/implementation/convergence templates; bug-fix and idea-assessment processes | Business process engine, policy authority, enterprise integration |
| PStack [25] | Task routing into SWE playbooks and principles; `/poteto-mode` entry point | General cross-department process control |
| Matt Pocock skills [26] | Composable practices: interrogation (grilling), domain modelling, research, to-spec, to-tickets, TDD, implementation, review | Deterministic enforcement of process/business policy |
| Tessl [27] | Versioned skills/rules/plugins (plugins may include MCP servers and deterministic hooks), evaluations with and without a skill, event-triggered factory loops | A general enterprise operating fabric |
| StrongDM Attractor [28] | DOT-based graph spec for AI workflows: parallelism, branches, human review, validation | Systems of record, enterprise authorization, PRT ontology |
| StrongDM CXDB [29] | Immutable branch-friendly turn DAG, content-addressed blobs, context heads, branch-from-turn | Semantic knowledge graph or authoritative problem ontology |
| Temporal [11] | Durable workflow execution, event history | Enterprise process semantics or policy model |
| Kafka / Debezium [9][10] | Durable event streaming; outbox / CDC | Event contracts, ownership, governance |

PStack lesson: task router selecting playbooks, parallel work ownership, verification, safe pausing, PR lifecycle. Pocock lesson: small composable practices, explicit domain language/spec/ticket dependencies/test-first/review artifacts. Attractor "best treated as workflow-graph reference"; CXDB "reasoning/session-history reference". "Their potential use is intentionally left open."

### 4.6 PUFE dimensions (8.1)

| Dimension | Questions represented |
|---|---|
| Intent | What outcome is wanted? By whom? What values, non-goals, preferences, acceptance criteria matter? |
| Reality | What is observed? Current state? Which systems, actors, resources, boundaries? |
| Diagnosis | What may cause the condition? Causal hypotheses vs correlations? |
| Direction | What solutions, tools, technologies, prior decisions, interventions are proposed? |
| Uncertainty | What is ambiguous, missing, disputed, unverifiable, not yet investigated? |

### 4.7 PRT foundational dimensions (8.3, nine)

| Dimension | Core contents |
|---|---|
| Context and boundaries | Domain, environment, scope, time horizon, included/excluded entities, dependencies |
| Actors and perspectives | Stakeholders, interests, values, authority, knowledge, exposure |
| Current reality | Observations, measurements, events, symptoms, trends, source claims |
| Intent and values | Needs, goals, objectives, preferences, non-goals, success criteria |
| Explanatory model | Causes, mechanisms, dependencies, causal hypotheses, alternative explanations |
| Proposed directions | Interventions, technologies, previous decisions, candidate solutions |
| Feasibility boundaries | Hard and soft constraints, resource limits, legal/ethical/security restrictions |
| Knowledge and uncertainty | Evidence, propositions, assertions, assumptions, inferences, disagreements, unknowns |
| Consequences and risks | Trade-offs, externalities, reversibility, second-order effects, decision risk |

Four-pillar lens (patched in, citing [33]): ontology (what entities and conditions), epistemology (what is known and how justified), axiology (whose values and outcomes matter), methodology (how inquiry is conducted). "A design lens; it does not claim that one philosophical position resolves every domain-specific question."

### 4.8 PRT ontology modules (8.4) and Appendix A.1 (entity families)

| Module (8.4) | Entities |
|---|---|
| Problem and situation | ProblemCase, SituationOfConcern, SituationRepresentation, Context, Boundary, Actor, Stakeholder |
| Source and semantics | SourceArtifact, SourceFragment, CommunicativeAct, Interpretation, SemanticElement |
| Knowledge and evidence | Proposition, Assertion, EvidenceItem, Observation, EvidenceAssessment, Argument, EpistemicAssessment, AssumptionUse, HypothesisAssignment, Inference |
| Intent and requirements | Need, Goal, Objective, ValuePreference, SuccessCriterion, Requirement, Constraint, NonGoal |
| Models and formulations | ProblemFormulation, FormulationRevision, CausalModel, CausalHypothesis, FormalModel, CandidateIntervention |
| Inquiry | KnowledgeGap, Question, InquiryPlan, Investigation, InvestigationResult, InquiryBranch, BranchReconciliation |
| Decision and governance | FormulationDecision, Authorization, ReadinessAssessment, AcceptedRisk |
| Provenance and lifecycle | Activity, ProvenanceRecord, Revision, StatusTransition, DependencyRecord, InvalidationRecord, Justification, SupportSet |

Appendix A.1 families differ slightly from 8.4 (different groupings): adds ContextEntity; adds "Actors and perspectives: Actor, Stakeholder, StakeholderPosition" as its own family; adds RelationshipClaim, ContradictionAssessment, ConflictAssessment under "Lifecycle/provenance"; drops ProvenanceRecord from A.1; "Intent and restriction" = same as intent and requirements; "Governance" = FormulationDecision, Authorization, ReadinessAssessment, AcceptedRisk. [inference] 8.4 and A.1 are two inconsistent entity lists.

SOSA/SSN note (patch): for scientific/sensor-rich investigations reuse W3C SOSA/SSN (observations, samples, sensors, procedures, observed properties) [37].

### 4.9 PRT relationship families (A.2)

| Family | Representative predicates |
|---|---|
| Context/structure | containsSituation, represents, situatedWithin, hasBoundary, partOf, includes, excludes, affects |
| Semantics/provenance | interprets, expresses, assertedBy, derivedFrom, generatedBy, usedBy, wasRevisedFrom |
| Epistemic/argument | supports, challenges, refutes, undercuts, assumes, inferredFrom, qualifies, rebuts |
| Intent/normative | motivatedBy, seeksToAchieve, measuredBy, satisfies, constrainedBy, conflictsWith, prioritizedOver |
| Causal/explanatory | causes, contributesTo, mediates, moderates, correlatesWith, explains |
| Inquiry/lifecycle | identifiesGap, asksAbout, investigates, produces, updates, supersedes, invalidates, branchesFrom, mergesInto |

### 4.10 PRT state dimensions (8.6) — each is an independent state machine value-set (no transitions given except as noted)

| Dimension | Values |
|---|---|
| Interpretation status | candidate, ambiguous, clarification_requested, confirmed, rejected, superseded |
| Epistemic assessment | unassessed, unsupported, provisionally_supported, supported, corroborated, disputed, contradicted, inconclusive, unverifiable_in_current_context |
| Hypothesis lifecycle | proposed, queued, active, paused, completed, withdrawn, archived, reopened |
| Assumption-use lifecycle | proposed, active, challenged, suspended, withdrawn, discharged, superseded |
| Gap lifecycle | identified, triaged, planned, under_investigation, partially_resolved, resolved, deferred, accepted_unresolved, unresolvable, reopened |
| Investigation outcome | not_evaluated, conclusive, partially_conclusive, inconclusive, unexpected_result, methodologically_invalid, no_relevant_finding |
| Formulation lifecycle | draft, candidate, under_review, active_for_inquiry, superseded, withdrawn, archived |
| Authorization lifecycle | not_granted, issued, active, expired, revoked, consumed |

Dependent-entity impact states (8.8): unaffected, review_required, stale, invalidated, revalidation_required, revalidated. Change events: proposition challenge, evidence correction or withdrawal, scope change, temporal expiry, model revision, parameter correction, requirement change, method invalidation, identity resolution, authorization revocation. Branch reconciliation outcomes (8.9): full merge, partial merge, convergent, complementary, conflicting, unresolved, kept separate. Readiness outcomes (8.10): blocked, conditional, ready; readiness considers intent, context, stakeholder coverage, objectives, constraints, evidence, causality, alternatives, uncertainty, consequences, traceability. No transition tables are given for any of these lifecycles; they are value lists only.

Temporal fields (8.7, A.3): valid time vs recorded time (required); occurrence time, observation time, source time, assessment time (should). Queries must separate "what the system knew then" from "what the system currently believes about that past period".

Problem Dossier contents (8.12): original input; semantic decomposition; source and evidence registry; context and boundary; stakeholder perspectives; objectives and constraints; claims and assessments; assumptions; hypotheses; contradictions; dependency and causal graphs; alternative formulations; gap and inquiry registers; readiness assessment; decisions; authorization; validation status.

### 4.11 DPSE subsystems (Section 9)

| Subsystem | Responsibility | Representative techniques |
|---|---|---|
| Problem Intelligence | Understand the situation; model goals, constraints, stakeholders, causes, risks, uncertainty | Problem structuring methods, Cynefin as a heuristic, Is/Is-Not, requirements engineering, causal modelling, Theory of Constraints |
| Solution Discovery | Generate diverse candidates; expose contradictions and alternative designs | TRIZ/OTSM-TRIZ, morphological analysis and cross-consistency assessment, C-K theory, first principles, inversion, analogy, quality-diversity |
| Validation and Decision Intelligence | Test candidates; expose robustness, trade-offs, risk, decision sensitivity | CSP/SAT/SMT, simulation, property-based testing, formal checks, FMEA, Pareto analysis, sensitivity, regret, value of information |
| Deterministic execution foundation | Select and execute versioned methods with typed I/O, gates, provenance, reproducible manifests | Methodology registry, state machine, artifact contracts, evaluation harness, run manifest, policy gates |

MIL selection criteria: applicability, prerequisites, expected information gain, output requirements, limitations, cost, diminishing returns. Operation classes: deterministic (enumeration, arithmetic, schema validation, constraint checks, Pareto computation, fixed-input simulation); bounded cognitive (hypothesis generation, analogy, semantic interpretation, candidate synthesis, probabilistic under strict I/O contracts); human/real-world empirical (stakeholder value choices, real-world experiments, privileged approvals).

### 4.12 Logical planes (10.1)

| Plane | Responsibilities |
|---|---|
| Enterprise application ecosystem | ERP, HRIS, CRM, procurement, accounting, inventory, Forgejo, CI/CD, ITSM, security, documents, collaboration, data, BI apps |
| Identity and trust | Human/service/agent principals, SSO, authN, identity lifecycle, delegated identity, authZ attributes |
| Integration and event | Connectors, APIs, webhooks, event transport, schema mapping, CDC, retries, dedup, replay |
| Enterprise context | Canonical IDs, entity mappings, authoritative ownership, cross-system relationships, operational projections |
| Factory definition | Process/case definitions, DMN decision models, policy references, capability manifests, SLAs, KPIs |
| Factory execution | Intake, scheduler, workflow/case runtime, task dispatch, resource allocation, execution gateway, human work queues |
| Assurance and governance | Authorization, approvals, output validation, audit, provenance, privacy, security, policy conformance |
| Data and intelligence | Operational read models, warehouse/lakehouse, semantic metrics, BI, process mining, historical analysis |
| Experimentation and evolution | Offline evaluation, shadow runs, canaries, promotion, rollback, capability/process improvement |

Levels (10.3): Factory Engine (reusable platform) / Enterprise Factory Instance (one org's configuration: legal entities, departments, identities, systems, processes, policies, capability registry, data domains, governance) / Factory Process.
Federation (10.4): platform team owns shared runtime, integration standards, identity integration, audit interfaces, platform reliability; domain owners own domain definitions, data quality, business rules, approval authority.

### 4.13 Ownership examples (11.2, deployment-specific)

| Entity/attribute | Example authority |
|---|---|
| Employee employment status and department | HRIS / ERP HR module |
| Authentication identity and sessions | Enterprise IdP such as Authentik |
| Repository, branch, issue, PR | Forgejo or designated forge |
| Customer commercial account | CRM or ERP per master-data policy |
| PO, invoice, ledger entry, payment | ERP/accounting |
| Security incident | Designated security/ITSM |
| Factory workflow state and task history | Factory Engine |
| Cross-process analytical metric | Governed analytical platform and metric catalogue |

Canonical principal example (11.1): one canonical enterprise principal maps to HRIS employee ID, Authentik user ID, Forgejo username, ERP employee ID, factory principal ID. Order example (11.3): ERP order, CRM opportunity, inventory reservation, procurement request, shipment, support case, factory workflow instance.

### 4.14 Integration (12)

Integration paths:

| Path | Use | Example |
|---|---|---|
| Synchronous API | Immediate query, command ack, authorization decision | Check whether a principal may approve a purchase |
| Asynchronous event | Notify independent consumers | PurchaseOrderApproved starts fulfilment |
| CDC / data synchronization | Capture source changes for projections/analytics | ERP changes feed governed warehouse pipeline |
| Batch reconciliation | Detect divergence/missing updates | Compare factory payment references with ERP payment status |

Event envelope: CloudEvents core attributes id, source, type, subject, time, specversion; preserve original payload and source schema version. Command/event example: factory sends authorized `ReleasePayment` command to ERP and consumes ERP's `PaymentReleased` event or authoritative response. Five distinct milestones: event receipt, workflow creation, command dispatch, target acknowledgement, business completion.

### 4.15 Process contracts (13)

Process definition fields (13.1, 19): identity+version, owner, purpose, trigger types, input/output schemas, initial state, activities, dependencies, decision refs, policy refs, capability requirements, timers, retry and timeout policies, exception paths, approval conditions, completion and cancellation semantics, retention, service objectives, evaluation refs.
Workflow instance fields (13.2, 12): instance ID, process definition ID+version, tenant/enterprise scope, business-object refs, correlation and causation IDs, current state, pending/completed tasks, event history, deadlines, authorizations, output refs, audit/telemetry correlation.

Task/activity states (13.3, 11 states; NO transition table given):

| State | Meaning |
|---|---|
| created | Created, not yet evaluated for execution |
| eligible | Preconditions and required data satisfied |
| scheduled | Executor or resource slot assigned |
| running | In progress |
| waiting | Waiting for external event, human approval, timer, or dependency |
| completed | Declared output and completion conditions satisfied |
| failed | Technical failure; needs retry or exception handling |
| rejected | A valid business decision rejected the outcome |
| cancelled | Cancelled through an authorized process |
| compensating | Defined compensating action in progress |
| closed | Terminal under process policy |

[inference] Likely flow created→eligible→scheduled→running→(waiting|completed|failed|rejected)→(compensating)→closed; the doc does not state it.

### 4.16 Executor classes (14.1) and registry (14.2)

| Executor class | Suitable work | Control requirement |
|---|---|---|
| Deterministic function/script | Arithmetic, normalization, document checks, schema validation, fixed transformation | Versioned binary/script, typed I/O, tests, resource limits |
| External service/API | CRM update, ERP command, source-control op, notification | Connector contract, target authZ, idempotency, reconciliation |
| Human worker | Judgment, approval, negotiation, exception resolution, physical action | Authenticated principal, role/attribute authority, decision record |
| AI agent | Research, extraction, synthesis, hypothesis generation, draft content, code proposal | Bounded context, scoped tools, harness, output schema, evidence, validation, evaluation |
| Hybrid capability | Agent proposal + deterministic validators + human approval | Explicitly separated probabilistic and deterministic steps |

Registry record: identity, version, owner, executor type, supported task classes, I/O contracts, prerequisites, permissions, dependencies, cost profile, evaluation record, compatibility, operational status, promotion tier. Gateway checks: principal, task scope, resource, action, policy, approval, environment, idempotency.

### 4.17 Principals (15.1)

| Class | Examples | Required treatment |
|---|---|---|
| Human | Employee, manager, contractor, auditor, external partner | Enterprise identity, lifecycle, authN, role/attribute context, accountability |
| Service | Connector, workflow worker, data pipeline, scheduler | Dedicated workload identity, secret rotation, least privilege, service-level audit |
| Agent execution | One agent session or task principal | Bounded, short-lived, task-scoped identity; no implicit inheritance of requester permissions |
| External system | ERP, Forgejo, Authentik, security platform | Connector identity, trust configuration, source provenance, scoped API access |

ABAC example: "a finance manager in the relevant legal entity may approve a purchase below a defined limit while the requester is not the same person" (segregation of duties).

### 4.18 Business audit record (16.2)

| Field | Purpose |
|---|---|
| enterprise_id / tenant_id | Organization and data boundary |
| process_definition_id + version | Applicable process semantics |
| workflow_instance_id / task_id / activity_id | Execution identity |
| initiating_principal / executing_principal | Who requested and who executed |
| delegation_reference | Authority under which execution occurred |
| policy_version / decision_id | Why permitted or rejected |
| input/output references | What was used/produced, with integrity references |
| source and target system IDs | Where information originated and action applied |
| event / command / correlation / causation IDs | Cross-system traceability |
| timestamps | Occurred, received, started, completed, assessed, committed |
| validation / approval / result | Evidence of completion and acceptance |
| cost and resource record | Attributable economic and operational usage |

### 4.19 Data environments and analytics (17)

| Environment | Purpose | Contents |
|---|---|---|
| Operational systems | Execute and record transactions | ERP documents, CRM opportunities, HR records, issues, incidents, inventory, payments |
| Operational projections | Cross-system process context and read models | Correlated order/employee/customer/workflow/incident/capability refs |
| Analytical platform | Historical analysis, governed metrics, decision support | Event history, transaction facts, dimensional models, cost data, quality measures, business outcomes |

| Analytics class | Question | Example |
|---|---|---|
| Operational | What is happening now? | Which orders/incidents/approvals/workflow instances are delayed? |
| Business | How is the organization performing? | Which segments produce sustainable gross margin? |
| Factory | How well does the factory execute and improve work? | Which process version gives best validated outcome per unit cost and risk? |

Metric definition fields (17.2): accountable owner, definition, unit, numerator/denominator, source systems, transformation logic, dimensions, filters, refresh expectation, data-quality conditions, version. "Revenue" ambiguity: attributed pipeline, bookings, invoiced amount, collected cash, recognized revenue. Process mining (17.4): event logs with case identifiers, activity names, timestamps, resource identities, attributes; discovery, conformance checking, performance analysis; deviations may mean noncompliance, undocumented necessary work, poor design, incomplete instrumentation.

### 4.20 Economics (18)

```
Cost per validated outcome = Attributable process cost / Count of validated outcomes
Net measured benefit = Measured business benefit - Incremental operating cost
```
"Simple accounting views, not universal definitions of value."

| Domain | Output metric | Outcome metric |
|---|---|---|
| Software engineering | PRs merged, tests run, changes released | Change failure rate, lead time, defects, maintenance cost, customer impact |
| IT operations | Incidents triaged, tickets closed | Availability, MTTR, user disruption, recurring incident rate |
| Security | Findings processed, patches deployed | Exposure reduction, risk-weighted remediation, recurrence, control effectiveness |
| Marketing | Campaigns published, leads collected | Incremental qualified pipeline, acquisition cost, conversion, attributable margin |
| Sales | Calls, proposals, follow-ups | Win rate, cycle time, revenue, gross margin, forecast accuracy |
| Finance | Invoices processed, reconciliations run | Cost per validated invoice, error rate, days payable, late-payment penalties |

Cost categories: human time, model usage, compute, storage, API fees, subscriptions, tool licensing, review effort, rework, failure recovery, exception handling.

### 4.21 Evaluation, trust, promotion (19)

Evaluation stages:

| Stage | Purpose | Evidence |
|---|---|---|
| Offline evaluation | Candidate vs fixed representative cases | Correctness, policy compliance, schema validity, robustness, cost |
| Shadow execution | Real inputs, no consequential commit | Diff vs production, missed cases, human comparison |
| Canary / limited production | Bounded reversible population or low-risk activity | Live quality, latency, exceptions, safety, unit economics |
| Promotion review | Predefined gates satisfied? | Evaluation report, owner approval, guardrail results, rollback readiness |
| Post-promotion monitoring | Detect drift/regression | Control charts, alerts, outcome measures, rollback triggers |

Trust dimensions (9): task correctness; process compliance; policy compliance; evidence quality; reliability; calibration; tool integrity; recovery; efficiency.

Promotion tiers:

| Tier | Meaning | Allowed effects |
|---|---|---|
| 0 Unqualified | New or materially changed capability | Offline test, isolated sandbox only |
| 1 Sandbox-qualified | Passed required evaluations and security checks | Synthetic/isolated data; no production side effects |
| 2 Shadow | Production-like tasks, does not commit | Read-only analysis and comparison |
| 3 Supervised | Bounded tasks subject to review/approval | Limited writes with explicit human or process gate |
| 4 Limited autonomy | Defined low/medium-risk tasks under strict policy | Preauthorized actions within scope and guardrails |
| 5 Expanded autonomy | Evidence for larger set of tasks/contexts | Expanded but bounded authority; continuous monitoring |

Improvement object fields (19.1): hypothesis, target process/capability, baseline, candidate version, test population, expected benefit, guardrails, evaluation method, owner, approval, rollback plan. Targets: process definitions, decision rules, policy, skill packages, tool adapters, model config, agent harness, data mappings, measurement definitions. Demotion/suspension triggers: critical policy violation, material quality regression, security incident, model/skill/tool change, drift, unexplained exception increase. Statistics (19.6): representative samples, fixed scenarios, control/baseline, stratification by task/risk class, confidence intervals, selection bias; blind human review where feasible.

### 4.22 Failure classes (20.2)

| Failure class | Required response |
|---|---|
| Transient infrastructure failure | Bounded retry with backoff, observable attempt history |
| Permanent external failure | Persist state, route to exception/operator repair; do not discard progress |
| Business rejection | Record valid negative outcome, follow defined business path |
| Human delay | Remain waiting; reminder/escalation policy |
| Agent output invalid | Reject or quarantine; request correction or alternate executor |
| Policy denial | Do not execute; record denial and policy decision |
| Duplicate event | Deduplicate; avoid duplicate business effects |
| Unknown target-system state | Reconcile before retrying a consequential command |
| Security incident | Suspend affected capability/connector, invoke incident process |

### 4.23 Conformance profiles (23)

See section 12 (EF-0 to EF-4). Core acceptance tests: AT-1..AT-10 in section 12.

### 4.24 Adoption sequence (24, 11 stages)

| Stage | Objective | Experiment |
|---|---|---|
| 1 Work semantics | States, events, commands, activities, policies, resources, outcomes | Model a manual invoice process without AI |
| 2 Deterministic workflow | Transitions, timers, retries, idempotency, durable history | Deterministic invoice workflow with duplicate events and worker restarts |
| 3 Decision and policy | Decision tables, policy evaluation, authorization | Invoice thresholds and segregation-of-duties |
| 4 Specification and requirements | SDD, acceptance criteria, traceability, change control | Specify a small feature, verify against its contract |
| 5 Capability packages | Skills, scripts, schemas, references, tool permissions, evaluation | Task without skill vs with skill vs skill + deterministic validators |
| 6 Agent harness | Context, tools, session identity, sandbox, result contracts | Agent may inspect and propose, denied payment or approval authority |
| 7 Integration fabric | Connectors, CloudEvents, API commands, webhooks, CDC, reconciliation | Source app + workflow consumer with failure injection |
| 8 Enterprise identity and context | Human/service/agent identities, canonical IDs, authority and ownership | Correlate employee records across HRIS, IdP, Forgejo |
| 9 BI and economic observability | Warehouse, metric catalogue, process and cost measures | Cost per validated outcome, not task count |
| 10 Experimentation and promotion | Evaluation, shadow, canary, guardrails, rollback | Compare two skill/process versions on same cases; promote only if gates pass |
| 11 Multi-department factory | Federated owners, cross-system workflows, service objectives | Run procure-to-pay or employee equipment fulfilment end to end |

Initial vertical slice (24.1): small lead-qualification or invoice-verification; deterministic rules, one human approval, one connector, one optional agent capability, output validation, audit, cost measurement; baseline works with no LLM; agent version added after; Version A vs B compared on correctness, exceptions, review time, latency, unit cost, compliance, business outcome.

### 4.25 Enterprise process threads (21)
Software change (PUFE/PRT if ambiguous; SDD artifacts; coding capability; harness loads engineering skill; tests/static/security/review gates; Forgejo authoritative; record request, spec version, agent and skill versions, test evidence, reviews, merge, release, outcome). IT incident/security (alert -> case; deterministic severity/escalation; agents summarize or propose; confirmed incident may create Forgejo issues, change requests, customer comms, post-incident review). Lead-to-revenue (dedup, consent, territory, required fields; research skill; deterministic validators; qualification by rules and/or human). Procure-to-pay (validation, PO match, budget, approval, supplier status, scheduling, payment, reconciliation; ERP authoritative). Employee equipment request (HRIS context, Authentik identity, ERP/procurement/inventory, ITSM; approvals, stock check, procurement, imaging, delivery, handover; existing portal or unified workbench). Scientific investigation (PUFE competing formulations and gaps; PRT links hypotheses to methods, datasets, instruments; approved procedures; outputs become evidence with provenance; "does not replace scientific method").

### 4.26 Open design questions (25, 12)

| Question | Why open |
|---|---|
| Exact relationship and naming between DPSE and EFE? | Complementary; product boundaries and names not frozen |
| Which process runtime used or built? | BPMN/DMN/CMMN support, durable execution, case mgmt, replay, portability, ops burden |
| Canonical event platform? | Kafka, NATS, Redpanda, RabbitMQ differ in delivery, persistence, ordering, ops |
| Authoritative data/context store? | Projections, PRT ontology, audit history, analytics have different query/consistency needs |
| Which ERP and CRM are targets? | Business scope, localization, accounting, tax, workflow, integration, licensing unspecified |
| How are PRT ontology constraints formalized? | Identity, RDF/OWL/SHACL vs property graph/relational, temporal semantics need competency tests |
| How are economic benefits attributed? | Counterfactuals, allocation, margin, avoided cost, quality and risk need domain-owned definitions |
| What autonomy tiers per risk class? | Finance, security, HR, code, marketing, customer-facing differ |
| Data retention and privacy requirements? | Auditability vs minimization, retention limits, deletion |
| How are process versions migrated in-flight? | Long-lived instances outlive their definition |
| How should cross-system compensation be governed? | Some actions irreversible; owners must define compensation, exception, escalation |
| Initial enterprise scope? | Narrow first domain needed |

### 4.27 Contract examples (Appendices B, C, D) — reproduced

Appendix B (process definition, YAML "illustrative, not a finalized schema"):
```yaml
process:
  id: procure-to-pay.invoice-verification
  version: 1.0.0
  owner: finance-operations
  purpose: Validate invoices and route them for authorized payment
  trigger:
    event_types: [com.enterprise.erp.invoice.received]
  input_contract: contracts/invoice-intake.schema.json
  output_contract: contracts/invoice-disposition.schema.json
  authority: { source_of_truth: erp, factory_owns: workflow_state }
  policies: [finance.invoice.validation.v3, finance.payment.approval.v5]
  activities:
    - { id: extract, capability: invoice.extract, executor_policy: approved-capability-only }
    - { id: validate, capability: invoice.validate, executor_policy: deterministic-preferred }
    - { id: match_purchase_order, capability: erp.po.match }
    - { id: approval, decision_model: finance.invoice.approval.dmn, human_approval_required_when: amount_exceeds_threshold }
    - { id: release_payment, capability: erp.payment.release, authorization_required: true, idempotency_key: invoice_id + payment_instruction_id }
  exceptions: [invalid_document, po_mismatch, insufficient_budget, duplicate_invoice, target_system_unavailable]
  completion: { require_target_confirmation: true, require_reconciliation_reference: true }
  observability:
    metrics: [cost_per_validated_invoice, end_to_end_cycle_time, exception_rate, payment_error_rate]
```
Appendix C.1 work item envelope:
```yaml
work_item:
  id, enterprise_id, process_instance_id,
  process_definition: { id, version },
  task_id: invoice.validate,
  business_object_refs: [{ system: erp, type: Invoice, id: INV-1042 }],
  initiator: { principal_id },
  executor: { capability_id: invoice.validate, executor_class: deterministic_function },
  authorization_context: { policy_versions: [finance.invoice.validation.v3], approval_refs: [] },
  input_ref: artifact://input/sha256:...,
  output_contract: schema://invoice-validation/1,
  correlation_id, causation_id
```
Appendix C.2 normalized event (CloudEvents JSON): `specversion "1.0"`, `id`, `source "erp/instance-01"`, `type "com.enterprise.erp.invoice.received"`, `subject "invoice/INV-1042"`, `time`, `data{ native_event_id, schema_version "erp.invoice.v4", payload_ref "artifact://payload/sha256:..." }`.
Appendix D evaluation/promotion record:
```yaml
evaluation:
  capability_id: lead-research.agent
  version: 2.1.0
  task_class: company_research
  baseline_version: 2.0.0
  scenario_suite: evals/company-research-v4
  data_scope: approved-public-and-crm-fields
  results: { correctness, evidence_completeness, policy_violations, calibration, cost_per_accepted_result, human_review_minutes: all "measured" }
  guardrails:
    critical_policy_violation: must_equal_zero
    minimum_evidence_coverage: threshold_defined_by_owner
    maximum_unit_cost: threshold_defined_by_owner
  stage: shadow
  decision: { outcome: pending, approver: capability-owner, rationale_ref: artifact://evaluation-report/..., rollback_target: 2.0.0 }
```

### 4.28 Five-domain PRT acceptance scenarios (App E)

| Domain | Example statement | Required representation test |
|---|---|---|
| Software troubleshooting | "The API is slow because PostgreSQL is poorly optimized." | Separate observed latency, causal hypothesis, proposed intervention, measurement scope, alternative causes |
| Product design | "Users abandon onboarding; redesign it to be simpler." | Separate user behaviour, product-team assertion, user need, success criterion, regulatory constraints, competing UX hypotheses |
| Organizational strategy | "Reduce operating costs by 20% without layoffs or service degradation." | Stakeholder positions, objectives, constraints, feasibility, conflicts, trade-offs |
| Scientific investigation | "Does intervention X reduce outcome Y under conditions Z?" | Hypothesis, variables, operational definitions, sample, protocol, observations, uncertainty, inference |
| Constrained optimization | "Maximize returns within budget and risk limits." | Decision variables, objective function, constraints, parameters, feasible region, candidates, sensitivity, model risk |

Pass condition: "The ontology passes this test only if it can answer competency questions about source, evidence, assumptions, competing formulations, unresolved gaps, dependencies, temporal validity, and decision readiness without flattening the domain-specific model."

### 4.29 Competency questions (App F, 14)
1 Original request and exact source fragments supporting each extracted interpretation. 2 Which proposition is asserted/assumed/hypothesized/inferred/concluded, in which context. 3 Evidence supporting or challenging a proposition, by which method and scope. 4 Assumptions required by each support set or formulation. 5 Competing formulations still viable, and what evidence distinguishes them. 6 Stakeholders with materially different positions or value preferences. 7 Gaps that could change the next decision, and expected cost of investigating. 8 What the system knew at a historical time vs its current understanding of that time. 9 Conclusions/decisions depending on a changed proposition or invalidated evidence. 10 Dependent justifications still valid through alternative support paths. 11 Workflow definition, policy, skill, model, connector versions used for an execution. 12 Principal that initiated, executed, authorized, approved a consequential action. 13 Process cost, validated outcome, baseline supporting the comparison. 14 Candidate improvement tested, guardrails applied, who authorized promotion.

### 4.30 Reference list (37) — see section 9 for verification flags
[1] RFC 2119; [2] RFC 8174; [3] ISO/IEC/IEEE 29148:2018; [4] ISO/IEC/IEEE DIS 29148 Ed.3; [5] OMG BPMN 2.0.2; [6] OMG DMN 1.6; [7] OMG CMMN 1.1; [8] CloudEvents; [9] Kafka docs; [10] Debezium outbox router; [11] Temporal durable execution; [12] W3C PROV-O; [13] OWL 2; [14] SHACL; [15] NIST SP 800-162 ABAC; [16] NIST AI 600-1; [17] OWASP Top 10 for Agentic Applications 2026; [18] OpenTelemetry signals; [19] Forgejo webhooks; [20] Frappe REST/webhooks; [21] Authentik OAuth2/OIDC; [22] Apache Superset; [23] GitHub Spec Kit; [24] Agent Skills spec; [25] Cursor Plugins PStack; [26] Pocock skills; [27] Tessl; [28] StrongDM Attractor; [29] StrongDM CXDB; [30] ISO/IEC 27001:2022; [31] ISO/IEC 42001:2023; [32] Ananth, Baer, Deichmann 2024, J. Management 51(6) "Developing Problem Representations in Organizations"; [33] Smith and Shaw 2019 EJOR 274(2) problem structuring methods review; [34] Doyle 1979 "A Truth Maintenance System"; [35] van der Aalst et al. 2011 Process Mining Manifesto; [36] Toulmin, The Uses of Argument; [37] W3C SSN/SOSA 2017.

---

## 5. Diagrams

Generated with Graphviz `dot`. Six diagrams were defined; the script shows only three `figure(...)` calls (Fig 1-3), so three appear unused [inference: work-separation, problem-cycle, lifecycle were rendered to PNG but never inserted].

**Figure 1 — Logical reference architecture (final, patched).** Linear 10-node stack, rankdir TB. Replaced an earlier 4-cluster diagram that was judged illegible.
```mermaid
flowchart TB
  SYS[ENTERPRISE SYSTEMS AND PEOPLE: ERP/HRIS/CRM/Forgejo/ITSM/Security/BI/Employees] --> INT[INTEGRATION FABRIC: connectors/APIs/webhooks/CDC/event transport]
  INT --> CTX[ENTERPRISE CONTEXT: canonical identities/authoritative ownership/cross-system refs]
  CTX --> DEF[FACTORY DEFINITION: process+case models/decision tables/policies/capability manifests]
  DEF --> CTRL[DETERMINISTIC FACTORY CONTROL: intake/state/schedule/route/authorize/allocate]
  CTRL --> EXEC[EXECUTION AND CAPABILITIES: humans/deterministic services/scripts/APIs/agent harnesses and skills]
  EXEC --> ASSURE[ASSURANCE AND OBSERVABILITY: audit/provenance/validation/telemetry/reconciliation]
  ASSURE --> DATA[ENTERPRISE DATA AND INTELLIGENCE: projections/warehouse/metrics/BI/process mining]
  DATA --> LEARN[EXPERIMENTATION AND EVOLUTION: evaluation/promotion/process revision/rollback]
  ID[IDENTITY AND TRUST: human/service/agent principals/authN/delegated authority] -.-> CTRL
  SYS -.-> DATA
  LEARN -.-> DEF
```
The earlier draft of Fig 1 (not shipped) had four clusters: Enterprise systems (ERP, HR, CRM, DEV, SEC, DOC, BI); Integration fabric (CONN -> BUS -> CTX); Factory engine (DEF -> CTRL -> CAP -> EXEC); Cross-cutting assurance (AUD, TEL -> DATA -> EVAL); edges: BUS->CTRL "business events", CTX->CTRL "context references", EXEC->ERP "authorized commands", CTRL->AUD, EXEC->TEL, EVAL->DEF "approved process revisions", DATA->BI.

**Figure 2 — Command/event separation, source transaction to workflow and back (final, vertical).**
```mermaid
flowchart TB
  SYS[System of record: commits business transaction] --> OUTBOX[Outbox/webhook/CDC capture] --> BUS[Event broker: retain/route/replay] --> CON[Factory event consumer: dedupe/validate/correlate] --> WF[Workflow instance] --> AUTH[Policy + authorization: command eligibility] --> CMD[Command adapter: target API]
  CMD -->|authorized command| SYS
  SYS --> ACK[Target response / confirmed event] -.->|confirmed result| BUS
```

**Figure 3 — Controlled improvement lifecycle.**
```mermaid
flowchart TB
  OBS[Operational evidence: results/costs/exceptions] --> IDEA[Improvement hypothesis: process/policy/skill/tool] --> SPEC[Candidate version: change + expected benefit] --> EVAL[Offline evaluation] --> SH[Shadow / canary execution] --> DEC{Promotion gate: quality + risk + economics?}
  DEC -->|pass| PROM[Version promotion: owner approval + rollback plan]
  DEC -->|fail / uncertain| REJ[Reject / revise / defer]
  PROM -.->|measure actual impact| OBS
  REJ -.->|revise candidate| IDEA
```

**Unused diagram A — work-separation.** LR: Business request/event -> Process definition ("what must happen") -> Workflow engine ("when/next/state"); Policy + decision rules ("what is allowed") -> engine; engine -> Capability selection ("who/what can do it") -> Harness/runtime ("context + tools + sandbox"); Skill package ("how agent performs task") -> harness; harness -> Typed result + evidence -> Independent validation (accept/reject/review) -> engine.

**Unused diagram B — problem-cycle.** TB: Enterprise events/user request -> PUFE (interpret, challenge, investigate) -> PRT (typed, versioned problem representation) -> Problem Intelligence/framing -> Solution discovery (multiple candidate solutions) -> Validation + decision intelligence -> Authorized process/intervention -> Observed business outcomes -> Evaluation + improvement experiments; dashed: evaluation -> PRT ("new evidence / revised framing"); outcomes -> events ("new events"). This is the only picture connecting DPSE to the factory, and it never made it into the document.

**Unused diagram C — lifecycle.** Three independent state dimensions: Lifecycle (proposed -> active -> completed/withdrawn); Epistemic assessment (unsupported/supported/disputed/inconclusive); Authorization (not granted/granted/expired/revoked); all fed by a Transition event (actor + trigger + reason + recorded time) into Immutable history (previous state remains queryable). Note: this contradicts 8.6 value lists (different lifecycle value names, e.g. "granted" vs "issued/active/consumed").

---

## 6. Methods and techniques

| Method | Role in the text | Stage |
|---|---|---|
| RFC 2119 / RFC 8174 | Normative keyword convention for the whole doc | Document-wide |
| ISO/IEC/IEEE 29148 | In bibliography only (requirements engineering); body does not use it | none (uncited) |
| SDD, GitHub Spec Kit | Spec-before-build; sequence: constitution, spec, clarify, plan, tasks, analyze, implement, converge | Factory software-change thread, adoption stage 4 |
| BPMN 2.0.2 | Predictable flow | Process definition |
| DMN 1.6 | Decision tables/logic | Decision/policy |
| CMMN 1.1 | Adaptive case work (investigation) | Case definition |
| Orchestration vs choreography | Orchestrate auditable cross-domain; choreograph loosely coupled reactions | Integration/process |
| Durable execution (Temporal) | Survive failures; event history rebuilds state | Runtime |
| Saga / compensating actions | Cross-system reversal without atomic transaction | Failure handling |
| Transactional outbox, CDC (Debezium), CloudEvents, Kafka | Reliable event capture/transport/envelope | Integration |
| ABAC (NIST SP 800-162) | Context-based authorization | AuthZ |
| OWASP Top 10 Agentic 2026; NIST AI 600-1; ISO 27001; ISO 42001 | Threat model / governance references; "no conformity claimed" | Security, governance |
| PROV-O | Align PRT provenance | PRT |
| OpenTelemetry | Traces/metrics/logs/baggage, correlation IDs | Observability |
| Process mining (van der Aalst) | Discovery, conformance, performance | Analytics |
| Toulmin argument model | Grounds, warrants, backing, qualifiers, rebuttals informing proposition/assertion/evidence separation | PRT 8.5 |
| Truth maintenance (Doyle) | Dependency-directed reassessment; SupportSets | PRT 8.8 |
| Problem structuring methods; problem finding/framing/formulating literature | Four-pillar lens; deliberate/emergent/hybrid inquiry | PRT 8.3, 8.11 |
| SOSA/SSN | Optional domain profile for observations | PRT 8.4 |
| OWL / SHACL / RDF vs property graph | Candidate formalizations; unresolved | Open question |
| TRIZ/OTSM-TRIZ, morphological analysis + cross-consistency, C-K, first principles, inversion, analogy, quality-diversity | Solution Discovery techniques (listed only) | DPSE Solution Discovery |
| Cynefin (as heuristic), Is/Is-Not, requirements engineering, causal modelling, Theory of Constraints, problem structuring | Problem Intelligence techniques (listed only) | DPSE Problem Intelligence |
| CSP/SAT/SMT, simulation, property-based testing, formal checks, FMEA, Pareto, sensitivity, regret, value of information | Validation and Decision Intelligence techniques (listed only) | DPSE Validation |
| Shadow, canary, offline eval, control charts, blind human review | Promotion pipeline | Section 19 |
| Control plane / execution plane split | Core architectural pattern | Section 10 |

DPSE methods in this doc are names in a table; nothing is specified about how any is applied (see Weaknesses and turn 15).

---

## 7. Decisions and rejected alternatives; the turn-15 audit and plan

### 7.1 Decisions embedded in the document

1. Document is an **experimental architecture specification**, explicitly not an IETF RFC, ISO standard, OMG spec or certification. RFC 2119 + RFC 8174 keywords, uppercase only.
2. "Deterministic" is narrowed to deterministic **control** (reproducible from recorded state, policy, inputs), not deterministic outcomes.
3. Factory owns process state; agents are executors/proposers, never authorities (EF-001, EF-013, EF-023).
4. Systems of record stay authoritative (EF-007); factory is a layer "above and between" existing systems, not a replacement ERP/CRM/HRIS/IdP/forge/BI.
5. Operational context graph is separate from PRT reasoning graph; "must not be collapsed into one undifferentiated graph" (27, 11.3).
6. PRT is declared an architecture-specific proposal, not a pre-existing theory (patch).
7. Lifecycle, epistemic assessment, authorization stored as independent dimensions.
8. Trust is contextual per capability/version/task class/risk, never a single global score; tiers 0-5.
9. Product examples (Spec Kit, PStack, Pocock, Tessl, Attractor, CXDB, Temporal, Kafka, Authentik, Superset, Forgejo, Frappe/ERP) are positioning references, "not a product recommendation or adoption decision".
10. Numeric thresholds and trust scores deliberately not prescribed.
11. Mid-turn patches: fixed Superset citation ([31]->[22]); added ISO 42001 [31]; added refs [32]-[37]; replaced 3 illegible diagrams; dropped the "Document history" page; made TOC a static table (page numbers hand-set and corrected twice); code blocks changed from layout tables to paragraphs for accessibility; figures given alt text.

### 7.2 Rejected / ruled out explicitly

| Rejected | Reason given |
|---|---|
| LLM-centric "autonomous employee" / "mega-agent" model | Intentionally different; authority from versioned definitions, policy, owners |
| Single universal ontology / ERP data model / master database | Domain semantics, local ownership; mapping contracts instead |
| Collapsing spec, process, policy, skill, harness, factory into one "agent workflow" abstraction | Section 6 |
| One global trust score per agent | Contextual trust required (19.3) |
| Treating DMN 1.7 beta as final | It was beta at research date |
| Synthetic "success event" instead of target confirmation | 12.2 |
| Direct writes to foreign application databases | NOT RECOMMENDED (12.1, EF-018) |
| Notification as approval | 13.6 |
| Raw sentence hashes as proposition identity; similarity as identity | A.3, A.4 |
| Mandating Kafka or any single engine/broker/graph DB/BI/IdP | Non-goal; open question |
| Automatically invalidating every graph-reachable dependent when a premise changes | Must assess support sets (8.8) |
| Readiness as a universal scalar | Per next operation (8.10) |
| Treating Superset / any product as proof of enterprise suitability | Vendor docs are not proof |
| Expanding the single document (turn 15 decision) | Replace by multi-volume series |

### 7.3 Turn 15: the audit, verbatim in substance

User's complaint (turn 15): "I believe the RFC includes way less than what we have discussed even just in terms of the DPSE excluding the rest of the agentic factory and stuff."

Assistant ran two scripts against the DOCX: (a) list all Heading/Title/Subtitle paragraphs; (b) per-Heading-1 word and paragraph counts over `doc.paragraphs`. Reported table:

| Section | Actual content |
|---|---:|
| DPSE, PUFE and PRT | ~1,026 words |
| DPSE problem-solving engines and methodology intelligence | ~155 words |
| PRT ontology appendix | ~172 words |
| Terminology | ~2 words |
| Architectural principles and invariants | ~5 words |
| Open design questions | ~7 words |

Assistant's conclusions (substance, near-verbatim):
- "I think you're right... the paper is substantially underdeveloped. The problem isn't just that it needs more pages. It's that I treated a very large body of architectural research as something that could be consolidated into a relatively compact reference architecture."
- "**We have not yet properly specified DPSE itself.**" The prior discussion covered theory, problem representation, reasoning architecture, methodology execution, solution discovery, validation, decision intelligence, deterministic orchestration, learning mechanisms. "Each represents a substantial research and specification area in its own right." The enterprise factory discussion "added another enormous domain on top of DPSE."
- "I should not have presented the 38-page document as a comprehensive consolidation of everything we'd developed."
- "Those last three are particularly revealing: important specification sections exist as headings but have barely been developed."

**Six-volume plan** (verbatim contents):

| Vol | Title | Priority | Contents |
|---|---|---|---|
| I | Foundations of Deterministic Problem Solving | Priority 1 | Theory and fundamental architecture of DPSE. What constitutes a problem? Problem discovery vs problem solving. PUFE. PRT. Complete problem representation ontology. Epistemology, claims, evidence and uncertainty. Competing formulations and hypotheses. Temporal reasoning, provenance and versioning. Problem maturity and readiness. Problem boundary and stakeholder discovery. |
| II | DPSE Reasoning and Solution Discovery Architecture | Priority 2 | "How DPSE actually solves problems." Problem Intelligence Engine. Solution Discovery Engine. Validation and Decision Intelligence Engine. Methodology Intelligence Layer. Methodology composition and execution. Novelty and quality-diversity. TRIZ, C-K, morphological analysis and other methods. Constraint solving and optimization. Pareto analysis, robustness and regret. Value of information and metareasoning. Feedback loops and counterexample-driven refinement. |
| III | Deterministic Execution and Evaluation | (none) | "How reasoning methodologies become reproducible, executable processes." Execution blueprints. State machines and artifact contracts. Deterministic versus probabilistic operations. LLM invocation boundaries. Evaluation harnesses. Reproducibility and provenance. Methodology registry and benchmarking. Failure handling and recovery. |
| IV | Agentic Engineering and Factory Architecture | (none) | SDD, workflows, skills, harnesses, software factories, capability packages, agent trust and promotion. |
| V | Enterprise Factory Architecture | (none) | ERP, enterprise context, integration, event architecture, Authentik, Forgejo, BI, business processes, departmental operations, audit, economics, continuous improvement. |
| VI | Conformance, Security and Operational Governance | (none) | Normative contracts, security profiles, conformance tests, reliability, audit requirements, implementation profiles, acceptance criteria. |

**Eight-level specification method** ("A critical change in how we write these"): not "simply expand each existing section with more prose." Every important subsystem is specified at:
1. Theory: why does this concept exist; what fundamental problem.
2. Semantics: what exactly does it mean; boundaries and relationships.
3. Architecture: components, interaction.
4. Contracts: inputs, outputs, invariants, state transitions.
5. Algorithms: how it operates; deterministic, probabilistic or human-controlled.
6. Failure semantics: what happens when assumptions fail, evidence changes, execution becomes invalid.
7. Verification: how to test conformance.
8. Examples: how the model works across fundamentally different problem domains.

Worked examples given: PRT "shouldn't be a 1,000-word explanation and a small ontology appendix. It needs its own substantial specification, including entity definitions, relationship semantics, identity rules, epistemic models, temporal semantics, lifecycle transitions, branching, reconciliation and validation rules." Solution Discovery Engine "needs to explain how candidate solutions are generated, transformed, diversified, evaluated and retained—not merely list TRIZ and morphological analysis."

**Order recommended:** "Start again with Volume I. Do not expand the enterprise architecture document first." Reason: DPSE is foundational; without specifying what a problem is, how it is represented, how knowledge is established and how formulations evolve, "the higher-level architecture will inherit unresolved conceptual ambiguity." Preserve the original 38-page doc "as an early architectural overview, not... the authoritative specification." Next deliverable: "a genuinely comprehensive **DPSE Foundations and Problem Representation Specification**, developed chapter by chapter, with explicit normative requirements, formal models, diagrams, examples and testable acceptance criteria."

Note on the audit's own correctness: see Weaknesses W1.

---

## 8. Open questions

From Section 25 (12 questions, listed in 4.26). Plus questions implied or deferred elsewhere:
- DPSE exact expansion and system boundary "remain provisional" (Section 4).
- Which of Attractor/CXDB (if either) is used: "intentionally left open" (7.7).
- Whether DMN 1.7 is final (version drift).
- Numeric trust/promotion thresholds: left to owners (App D).
- Final machine-readable schema and wire protocol: "require later specification and interoperability testing" (2.3, 26).
- Whether the doc's conformance profiles EF-0..EF-4 become an external scheme: "not an external certification scheme" (23).
- In turn 15: how Volumes I-VI divide; who writes what first; no scheduling beyond "Start again with Volume I".
- Unrepresented in doc: how EFE and DPSE concretely interface (only the unused problem-cycle diagram shows it).

---

## 9. External claims needing verification

| Claim | Where |
|---|---|
| "DMN 1.6 is the formal OMG decision-model version identified in the 2026 catalogue... DMN 1.6 formal specification, September 2026; 1.7 beta at research date" | 6.2, ref [6] |
| BPMN 2.0.2 is the formal OMG spec; CMMN 1.1 | 6.2, [5], [7] |
| "ISO/IEC/IEEE 29148:2018... reviewed and confirmed 2024"; "DIS Edition 3 under development as of 10 December 2026" | refs [3], [4] (neither cited in body) |
| GitHub Spec Kit "currently presents a workflow that carries a specification through planning, tasks, implementation, and convergence; its documented processes also include bug fixing and idea assessment" | 6.1, [23] |
| Agent Skills format: directory with SKILL.md, YAML frontmatter, progressive disclosure | 7.1, [24] |
| PStack in "Cursor plugins repository", `/poteto-mode` routes to playbooks (investigation, bug fixing, features, perf, refactor, prototypes, autonomous runs, parallel PRs) | 7.2, [25] |
| Matt Pocock skills: grilling, domain modelling, research, to-spec, to-tickets, TDD, implementation, code review; user-invoked orchestration vs model-invoked | 7.3, [26] |
| Tessl: skills, rules, plugins (skills, rules, MCP servers, deterministic hooks), event-triggered factory loops, with/without-skill evaluation | 7.4, [27] |
| StrongDM Attractor: DOT-based graph spec for AI workflows; CXDB: immutable turns, parent refs, context heads, branch-from-turn, content-addressed blobs | 7.7, [28], [29] |
| Temporal docs: event history is durable ordered record; distinguishes retryable technical failures from negative business outcomes | 6.5, [11] |
| CloudEvents core attributes id, source, type, subject, time, specversion | 12.3, [8] |
| Kafka docs wording on event streaming; Debezium outbox event router | 12.4, [9], [10] |
| NIST SP 800-162 ABAC definition (subject, object, operation, environment attributes) "updated 2019" | 15.3, [15] |
| "OWASP Top 10 for Agentic Applications 2026" lists the ten categories named in 15.5 (goal hijacking, tool misuse, identity/privilege abuse, agent supply-chain, unexpected code execution, memory/context poisoning, insecure inter-agent communication, cascading failures, human-agent trust exploitation, rogue agents) | 15.5, [17] |
| NIST AI 600-1 GenAI Profile, 26 July 2024 | 15.5, [16] |
| ISO/IEC 27001:2022; ISO/IEC 42001:2023 (Dec 2023) scope statements | 15.6, [30], [31] |
| W3C PROV-O, OWL 2 (11 Dec 2012), SHACL, SSN/SOSA (19 Oct 2017) | [12], [13], [14], [37] |
| OpenTelemetry signals: traces, metrics, logs, baggage | 16.4, [18] |
| Authentik OAuth2/OIDC provider; Apache Superset capabilities; Forgejo webhooks; Frappe REST/webhooks | 15.2, 17.1, [19]-[22] |
| Ananth, Baer, Deichmann, J. Management 51(6), online 12 Nov 2024, DOI 10.1177/01492063241291532: distinguishes problem finding / framing / formulating, deliberate and emergent approaches | 8.2, 8.11, [32] |
| Smith and Shaw, EJOR 274(2) 403-416, 2019: four-pillar (ontology, epistemology, axiology, methodology) framing "informed by" | 8.3, [33] |
| Doyle 1979, AI 12(3) 231-272: TMS records reasons for beliefs, revises dependents | 8.8, [34] |
| Process Mining Manifesto 2011 | 17.4, [35] |
| Toulmin 1958 (grounds, warrants, backing, qualifiers, rebuttals) | 8.5, [36] |
| Document size: "38 pages, ~14,000 words, 37 references" (earlier "36-page draft") | closing message of 14 |
| "Both editions rendered and checked; accessibility audit reports no outstanding findings" | closing message of 14 |
| Turn 15 word counts (above table) | turn 15 |
| Turn 14 preface: "I've verified the primary references and current project documentation" | turn 14 (no browsing shown in the slice; only local skill-file reads were executed; claim unsupported in this slice) |

Several citations were added/corrected by patch after the model noticed numbering errors, which suggests references were not cross-checked at first write: [31] initially cited for Superset (wrong), ISO 42001 first appeared without a reference.

---

## 10. Weaknesses

**W1. The turn-15 audit is itself flawed.**
- The word-count script counted only `doc.paragraphs`. It did NOT count table cells. Terminology (Section 4) is a 20-row table, Principles (Section 5) is a 25-requirement table, Open questions (Section 25) is a 12-row table. So "Terminology ~2 words, Principles ~5 words, Open design questions ~7 words" reflects the script, not the document. The assistant presented this as evidence ("particularly revealing") without noticing. Real word counts for those sections are in the hundreds each. Likewise the "~1,026 words" for DPSE/PUFE/PRT and "~155" for Section 9 ignore tables, which hold most of that content.
- The conclusion (document is thin on DPSE) is still right, but for different reasons: the content is shallow in kind (lists of names, value lists with no transitions, no algorithms), not absent.
- The first complaint ("RFC includes way less than what we have discussed") was accepted without comparison to the earlier turns' content; the audit compares the doc to itself, not to what was discussed.

**W2. The document claims comprehensiveness it lacks.** Turn 14 opens with "it should include everything we have discussed" and closes with "consolidates our work on DPSE...". Section 9 (DPSE engines) is one table and two paragraphs; TRIZ, C-K, morphological analysis, Pareto, regret, value of information, quality-diversity are named once with no definition, role, input/output or algorithm.

**W3. Normative theater.** Requirements are phrased as MUST but have no verification mechanism. Examples: EF-021 "Unresolved ambiguity ... MUST be explicitly represented"; 8.8 "MUST assess affected support sets" (assess how?); 26 "MUST represent residual uncertainty and the coverage limitations" while also admitting it "cannot guarantee exhaustive identification of unknown unknowns". Only EF-001..025 have ids; ~120 other normative statements are unnumbered, so no traceability from requirement to acceptance test (an irony given the doc's own traceability requirement; ISO 29148 is in the bibliography but never used).

**W4. Weak or missing conformance mechanics.** 23 proposes profiles EF-0..EF-4 and 10 acceptance tests, but tests are one-line English; no mapping from EF-001..025 to tests; "Minimum evidence" column is prose; profiles are cumulative-looking but never stated as such. "Replay test with same recorded inputs and policy yields same control decisions" (EF-1) is the only determinism test and says nothing about how the recorded-input set is defined.

**W5. "Deterministic" is oversold in the title and abstract** while the body narrows it to control-plane reproducibility. The doc relies on reader accepting the later definition. DPSE (the user's "Deterministic Problem Solving Engine") is in this doc redefined as "deterministic problem-solving environment/framework", provisional, and its deterministic claims for solution discovery are not addressed at all (hypothesis generation, analogy, candidate synthesis are explicitly probabilistic in Section 9).

**W6. Scope creep and conflation of two systems.** One document defines (a) a problem-reasoning system (PUFE/PRT/DPSE) and (b) an enterprise integration/workflow/BI/economics/security platform. DPSE-to-EFE interface is not specified (Section 25 lists it as open; the only diagram of it, problem-cycle, was not included). Turn 15 recognizes this and splits into six volumes.

**W7. Section 8 lists states without transitions or invariants.** Eight lifecycles of values (interpretation, epistemic, hypothesis, assumption, gap, investigation, formulation, authorization) and the 11 task states in 13.3 have no transition tables, guards or terminal-state rules. "State machine" is claimed in Section 9 but none is given. Unused diagram C even uses different values from 8.6.

**W8. Internal inconsistencies.**
- Conventions says terms are defined in "Section 3"; terminology is Section 4; "agentic", "factory", "real-time" are never defined.
- Entity lists in 8.4 vs Appendix A.1 differ (ProvenanceRecord vs RelationshipClaim/ContradictionAssessment/ConflictAssessment/ContextEntity/StakeholderPosition).
- Lowercase "should" in Section 9 and Section 3.3 "MUST NOT be interpreted" are normative-looking prose in non-normative framing sections; 20.5's bullets are rules without keywords.
- Page counts: "36-page" and "38 pages"; TOC page numbers hand-entered and corrected twice, so can drift.
- Some SHOULD requirements are checks of design quality (not testable): "SHOULD be designed to support enterprise information-security and AI-management governance" (15.6).
- 6 references in the bibliography (ISO 29148 [3], [4]; OWL [13]; SHACL [14]; Forgejo [19]; Frappe [20]) are never cited in the body.
- EF-017 is SHOULD but 19.5 / EF-016 MUST require version-specific evidence; staging (SHOULD) vs promotion evidence (MUST) leaves a gap for unstaged promotion.
- EF-025 "A process MUST declare its timing, consistency, recovery, retention, and business completion requirements" duplicates and partly conflicts with 13.1 (SHOULD contain retention requirements, service objectives) and 20.4 (MUST declare service objectives).
- EF-006 forbids inheriting human permissions by default; 15.1 says agent principals are bounded; but 21.x examples say "Agents may summarize telemetry or propose remediation" with no delegation example.

**W9. Circular or undefined notions.** "Validated outcome" depends on "validated" with no validator defined (cost per validated outcome is the central economic formula). "Independent validation" is used throughout (EF-013, 6.1 "independent tests", 15.4 "independent authorization") with no definition of independence. "Material" (material decision, material conclusion, material change, material attribute) is used 15+ times and never defined. "Consequential action" is used for the gateway rule and never defined. "High-impact" operations (15.4) undefined.

**W10. Vendor/project claims presented with confidence but sourced only from READMEs.** 7.2-7.4 and 7.7 describe PStack, Pocock skills, Tessl, Attractor, CXDB as architectural references; the doc itself concedes "vendor-published capabilities are not evidence". The turn-14 preface claim "I've verified the primary references" is not supported by any browse step in the slice.

**W11. The patch history shows quality drift.** Mid-turn the assistant found "one reference-numbering error" (Superset cited as [31]) and illegible diagrams; the TOC was hand-typed and page numbers corrected iteratively; the "Document history" page was deleted for page-count reasons. These are cosmetic fixes; no content review was done against earlier turns before declaring "ready".

**W12. Economics: simple formulas with large unstated assumptions.** "Cost per validated outcome = Attributable process cost / Count of validated outcomes" requires attribution rules and a definition of "validated". The doc admits this ("not universal definitions") but still makes output vs outcome a MUST.

**W13. Trust tiers 0-5 are asserted without derivation.** Why six tiers; criteria to move between them; evidence thresholds (explicitly deferred). Mapping tier to action risk class is an open question (25).

**W14. Risk of "spec-as-wall-of-text".** 14,000 words of mostly tables of lists. For the user's stated reading style, the artifact is unusable; for engineers, it lacks the contracts that would let anyone build from it (Appendices B-D are illustrations, "not a finalized schema").

---

## 11. Mapping to the TaskSpec effort

Read: `docs/taskspec/map.md`, `docs/taskspec/GLOSSARY.md` (terms: Task, TaskSpec, Run, Parent, Reference slot, Asset, Ref, Base, Boundary, Task-level test, Limits, Register, Controlled slot, Gate).

### 11.1 SUPPORTS a TaskSpec decision

| Doc item | TaskSpec decision it supports |
|---|---|
| 14.5 agent output contract (schema, evidence, completion conditions) + EF-013 "agent outputs are proposals until they satisfy output and evidence contracts" | Ticket 02 (what a TaskSpec states): outcome, assets, tests; Glossary **Gate** and **Task-level test** (a completion check the executor does not author) |
| EF-015 "capability MUST NOT be promoted solely on self-assessment"; EF-023 "no agent may modify its own trust tier"; 19.5 | Glossary **Gate**: "written by the author, never by the executor whose work it judges" |
| EF-004 "workflow instance identifies exact process-definition version"; EF-003 everything versioned | Ticket 02 (id + hash), Glossary **Base** (pinned point), ticket 27 pins ("immutable pin, never a branch") |
| A.4 identity rules ("stable identifier independent of display text", "similarity is not identity", "exact source artifact version and locator") | Ticket 27 / Glossary **Ref** ("position is a fallback for locating, never identity"; immutable pin); ticket 07 Register stable ids |
| EF-001..025 as one register of ids with MUST text | Ticket 07 (one append-only register, stable IDs); ticket 20 (borrow "a register with stable IDs") |
| 13.3 distinguishing failure vs rejection vs waiting, 20.2 failure classes | Glossary **Run** stop reasons (`gate_failed`, `cost_cap`, `refused`, `infra_error`): the doc's technical-failure vs negative-business-outcome split matches typed stop reasons; supports ticket 29 "stop reasons stay at eight" as typed |
| 18.1 output is not outcome; 18.4 guardrails | Ticket 31 (impact grounding: spend, time, exposure, evidence, obligation, unblocking) and ticket 09 (impact upstream of sizing); also map note "effort share is explicitly not progress" |
| 19.2 offline / shadow / canary / promotion; 19.6 statistical caution; Version A vs B (24.1) | Ticket 21 (experiment method: pre-registered arms vs baseline, held-out split, CI > 0), ticket 24 (underpowered suite) |
| 15.4 "minimum scopes required for the assigned task" + delegation fields (resource scope, action scope, validity) | Glossary **Boundary** (write scope vs read scope, default deny) |
| 14.1 executor classes (deterministic script / service / human / agent / hybrid) | Map note: "one contract shared by the user, Claude and delegated cheap models"; the doc's executor-agnostic process contract mirrors executor-independent Limits |
| 8.8 "prior decision MUST NOT be silently reversed" + A.4 "reassessment creates a new record" | Glossary **TaskSpec** ("revisable while the Task endures") and the not-yet-specified "Task state and history" (revision history, append-only Register) |
| 12.6 idempotency rules | Ticket 14 gap on rerun safety [inference: not named in the glossary] |

### 11.2 CONTRADICTS a TaskSpec decision

| Doc item | TaskSpec decision contradicted |
|---|---|
| Uses the whole RFC 2119 set: MUST, SHOULD, MAY, SHALL, REQUIRED, RECOMMENDED, OPTIONAL, NOT RECOMMENDED (≈50 SHOULD/SHOULD NOT, several MAY) | **Ticket 29** (verifying RFC 2119 words): "no, drop all five with a named replacement each; MAY is unnecessary under default-deny", and **ticket 07/20**: "MUST and MUST NOT the only obligation verbs". This doc is the counter-example: SHOULD requirements are by its own definition non-binding and unverifiable |
| Unnumbered normative prose inside paragraphs (about 120 statements) | **Ticket 07** (controlled slots, clause templates, deterministic checker); **ticket 15** (typed closed record with controlled-English slots) |
| No size, limit or weight on any unit (sections are unbounded; one 38-page document) | **Ticket 02 Limits** and ticket 14 finding: "Size is the strongest predictor" of delegate failure; the doc is the cautionary example (and turn 15 concedes by splitting into six volumes) |
| Dependencies/ordering only as prose ("Start again with Volume I") | **Ticket 08**: four typed edge types, blocks acyclic, exactly one parent |
| Free-form lifecycle value-lists without transitions | **Ticket 02** "tests must fail at the base" and the Gate's mechanical check: no checker exists for these lifecycles |

### 11.3 EXTENDS a TaskSpec decision

| Doc concept | TaskSpec ticket / term it extends |
|---|---|
| 13.3 task/activity states (created, eligible, scheduled, running, waiting, completed, failed, rejected, cancelled, compensating, closed) + 13.2 instance contract | Map "Not yet specified: **Task state and history**" ("a Task endures while its spec is revised, so it has states and a revision history. Neither is specified"). Strong candidate input. Note the doc's states mix Task-like and Run-like semantics (running, failed, rejected); TaskSpec separates Task (state, history) from Run (attempt, stop reason) |
| Three independent state dimensions (lifecycle, epistemic assessment, authorization), stored separately | Same "Task state" ticket: separate "lifecycle" from "verification status" from "permission to act" instead of one enum [inference] |
| 8.7 valid time vs recorded time; "what we knew then" vs "believe now about then" | Glossary **Reference slot** ("the time it was true") and Ref pin; revision history of a TaskSpec; reference-layer map (drift/expiry) |
| 8.8 SupportSets / dependency-directed invalidation, 8.9 branch-and-reconcile with immutable fork points | Ticket 08 edge types (blocks, supersedes, duplicates, relates-to) and the open `member-of` amendment on ticket 30; supersedes ↔ "InvalidationRecord/superseded"; no counterpart for "branch/merge of a TaskSpec" in the map |
| 16.2 business audit record fields (initiating vs executing principal, delegation reference, policy version, cost record) | Run record / ledger (ticket 16: "the ledger needs spec features and typed stop reasons"); add principal and authority fields |
| 18.2 cost attribution, "cost per validated outcome" | Ticket 16 estimating agent work; ticket 08 "size priced per tier in tokens, never money" (doc uses money; TaskSpec explicitly avoids it) |
| 19.5 promotion tiers 0-5, capability-specific trust, demotion triggers | Not in map. Relates to the "cheap-agent tier" evidence in `docs/work-factory/` (map: "open to re-derivation") and `model-bench delegate` lanes; also ticket 21 win rule "replicates on a 2nd tier" |
| 14.2 capability registry (versioned, owner, eval record, promotion tier) | Ticket 07 Register (but for people/agents/tools, not words) |
| 11.2 authoritative ownership + 11.1 canonical entity mapping with source system, confidence, history | Ticket 12 ("keeps only the Task record across dots-task, the ERP and taskwarrior") and the Migrating-existing-work item; the doc's per-entity authority rule is a direct pattern for "one task system" without a master DB |
| 12 integration (outbox, CloudEvents, dedupe, reconciliation) | Out of scope per map (work-intelligence/integration layer, ticket 28 closed, own map): noted only as prior art |
| 8 PRT (claims, evidence, assumptions, competing formulations, readiness per next operation) | Upstream of TaskSpec: the "Problem Dossier" is what a Goal-level/Initiative-level WorkItem (ticket 30) would summarise; readiness-per-next-operation ↔ validator output "is this spec fit for dispatch". [inference] |
| 21 enterprise process threads and 24 adoption sequence ("baseline works with no LLM", then add agent, compare A vs B) | Ticket 21 experiment arms: baseline free-text spec vs treated; "deterministic baseline first" parallels "free-text baseline" |

### 11.4 Concepts TaskSpec lacks entirely

1. **Authorization / approval as separate from execution** (principal classes, delegation with scope + validity + revocation, segregation of duties). TaskSpec has write/read scope but no actor-authority model; "human-needs" optional field is the nearest.
2. **Promotion tier / earned autonomy** per capability, per task class, per risk class, with demotion triggers.
3. **Compensation (saga) and reversibility** per action; "irreversible" classification gating stronger preconditions.
4. **Idempotency keys** and duplicate-effect protection for Runs.
5. **Epistemic status** of claims and evidence (supported / disputed / inconclusive) and assumptions with discharge. TaskSpec has "assets / tests" but no assumption register.
6. **Bitemporal records** (valid vs recorded time).
7. **Output vs outcome metrics and guardrail metrics** as first-class (TaskSpec grounds impact in six grounds; does not name guardrail metrics).
8. **Retention and privacy as a spec field.**
9. **Readiness-for-next-operation** (blocked/conditional/ready), a per-operation gate that is more granular than "valid / invalid".
10. **Observed vs normative process** (process mining / conformance checking) as feedback into specs.

### 11.5 What to take, in one line each (for the TaskSpec design) [inference]
- Take: requirement ids with stable scheme (`EF-nnn` style) only if each id gets a deterministic check (TaskSpec Register).
- Take: independent state dimensions for Task state ticket.
- Take: the eight-level specification method as a possible checklist for what a *Goal/Sprint-level* spec must cover, not for a Task.
- Do not take: SHOULD/MAY, unnumbered prose requirements, money-denominated sizing, "validated" and "material" without definition.

---

## 12. Requirement inventory

Source: turn 14. Ids as in the document unless prefixed. Full text for all document-numbered ids; for my T14-N ids the full verbatim text is in section 3 above (same id).

### 12.1 Section 5 principles (document ids EF-001 to EF-025), verbatim

| ID | Level | Text |
|---|---|---|
| EF-001 | MUST | The Factory Engine MUST own the lifecycle and state of its workflow instances; agents MUST NOT be authoritative for factory process state. |
| EF-002 | MUST | The Factory Engine MUST remain capable of receiving events, evaluating deterministic policies, advancing eligible workflows, recording audit data, and dispatching non-LLM work when model providers are unavailable. |
| EF-003 | MUST | Every process definition, policy, decision model, capability package, connector contract, and evaluation suite MUST be versioned. |
| EF-004 | MUST | Every workflow instance MUST identify the exact process-definition version under which it was created. |
| EF-005 | MUST | Every consequential external action MUST be authorized at the execution boundary using current identity, policy, scope, and approval data. |
| EF-006 | MUST NOT | An agent MUST NOT inherit the full permissions of a human requester by default. |
| EF-007 | MUST | A business system of record MUST remain authoritative for its assigned domain records unless the enterprise explicitly declares a different owner. |
| EF-008 | MUST | The Factory Engine MUST preserve source identity, event identity, and external object identifiers when normalizing information. |
| EF-009 | MUST | Commands and events MUST be represented as different semantic types. |
| EF-010 | MUST | Event consumers MUST be idempotent for operations that may receive duplicate delivery. |
| EF-011 | MUST | The factory MUST distinguish technical failures from negative business outcomes and expected waiting states. |
| EF-012 | MUST | Every material decision and external side effect MUST have a traceable process, task, principal, authorization, and target-system reference. |
| EF-013 | MUST | Agent outputs MUST be treated as proposals or work products until they satisfy their declared output and evidence contracts. |
| EF-014 | MUST | The factory MUST distinguish output metrics from business outcome metrics. |
| EF-015 | MUST NOT | A capability MUST NOT be promoted solely on the basis of its own self-assessment or self-reported success. |
| EF-016 | MUST | Promotion MUST be based on version-specific evaluation evidence and authorized governance. |
| EF-017 | SHOULD | Material process changes SHOULD be shadowed, canaried, or otherwise staged before broad deployment. |
| EF-018 | SHOULD | The integration fabric SHOULD prefer supported APIs, webhooks, and documented events over direct writes to foreign application databases. |
| EF-019 | MUST NOT | Analytical systems MUST NOT bypass transactional authorization to mutate systems of record. |
| EF-020 | MUST | The factory MUST preserve historical process, policy, authorization, assessment, and decision records in accordance with retention and privacy policy. |
| EF-021 | MUST | Unresolved ambiguity, missing evidence, and incomplete impact analysis MUST be explicitly represented. |
| EF-022 | MUST | Where an AI agent is used, the process MUST define the bounded task, allowed tools, data scope, output contract, validation, and escalation conditions. |
| EF-023 | MUST NOT | No agent, skill, or model version MUST be allowed to modify its own trust tier or expand its own authorization. [sic: "No ... MUST be allowed" is a double-negative drafting error] |
| EF-024 | SHOULD | Departments SHOULD retain ownership of domain policies and business definitions while using shared enterprise execution infrastructure. |
| EF-025 | MUST | A process MUST declare its timing, consistency, recovery, retention, and business completion requirements. |

Counts: 25 ids. MUST/MUST NOT 22, SHOULD 3 (EF-017, EF-018, EF-024).

### 12.2 Section 23 conformance profiles (document ids EF-0 to EF-4), verbatim

| ID | Name | Required capability set | Minimum evidence |
|---|---|---|---|
| EF-0 | Auditable foundation | Identity, source records, work items, append-preserving audit, process/version IDs, manual work dispatch. | Trace one request through identity, process, state changes and result. |
| EF-1 | Deterministic process control | Versioned process definitions, deterministic routing/policy, durable state, timers, retries, exception paths. | Replay test with same recorded inputs and policy yields same control decisions. |
| EF-2 | Governed capability execution | Capability registry, connector contracts, execution gateway, scoped human/service/agent principals, output validation. | Prove denied actions cannot be committed by unqualified executor. |
| EF-3 | Enterprise integration | ERP/CRM/HRIS/Forgejo/ITSM integration, event normalization, identity mapping, reconciliation, BI data flow. | End-to-end cross-system business process with duplicate/out-of-order/failure tests. |
| EF-4 | Measured improvement | Evaluation harness, baselines, shadow/canary, promotion/rollback, unit economics and outcome attribution. | Demonstrate safe promotion of a versioned improvement with measured benefit and guardrail evidence. |

(Name collision: profile ids EF-0..EF-4 share the `EF-` prefix with requirements EF-001..EF-025 but are a different namespace.)

### 12.3 Section 23.1 acceptance tests (unnumbered in source; I assign AT-n), verbatim

| ID | Test |
|---|---|
| AT-1 | LLM provider outage: the control plane continues to receive events, run deterministic tasks, enforce policies, record audit, and wait safely for unavailable capabilities. |
| AT-2 | Duplicate event: one business event delivered multiple times produces no duplicate irreversible effect. |
| AT-3 | Out-of-order event: the process does not regress an authoritative state based only on stale event arrival. |
| AT-4 | Policy denial: an agent cannot bypass a denied operation through an alternate connector path. |
| AT-5 | Unauthorized approver: a user with application access but without relevant business authority cannot approve a transaction. |
| AT-6 | Agent regression: a new skill/model version is held in shadow or limited deployment until evaluation gates pass. |
| AT-7 | External system divergence: reconciliation detects mismatch between factory projection and source-system record. |
| AT-8 | Audit reconstruction: an auditor can trace a business outcome to trigger, process version, task, principal, policy decision, tool call, target transaction, and evidence. |
| AT-9 | Cost attribution: process-level direct and allocated costs can be reconciled against resource usage and validated outcomes. |
| AT-10 | Problem re-framing: PUFE preserves the original request, competing formulations, assumptions, evidence, and authorization history. |

### 12.4 Unnumbered normative statements (T14-N1 to T14-N120)

Full verbatim text is in section 3. Index by topic for reuse:

| Topic | Ids |
|---|---|
| Authority, agents, ownership | T14-N1, N2, N3, N15, N34, N35, N36, N38, N70, N77 |
| Separation of concerns, process modelling | N4, N5, N6, N7, N8, N9, N10 |
| Skills, capability packages, registry, gateway, harness | N11, N12, N13, N14, N65, N66, N67, N68, N69, N71, N72 |
| PUFE / PRT / problem representation | N16, N17, N18, N19, N20, N21, N22, N23, N24, N25, N26, N27, N28, N29, N30, N31, N32, N33, N85, N109, N110, N111, N112, N113, N114, N115, N116, N117 |
| Enterprise context and data ownership | N37, N38, N39, N40 |
| Integration, events, reliability | N41, N42, N43, N44, N45, N46, N47, N48, N49, N50, N51, N52, N53, N54, N55, N118 |
| Process/instance/task semantics, scheduling, human work | N56, N57, N58, N59, N60, N61, N62, N63, N64 |
| Identity, authorization, delegation, AI security | N73, N74, N75, N76, N77, N78, N79, N80, N81, N82, N83 |
| Audit, provenance, observability, retention | N84, N85, N86, N87 |
| Data, BI, metrics | N88, N89, N90 |
| Economics | N91, N92, N93, N94 |
| Experimentation, trust, promotion | N95, N96, N97, N98, N119 |
| Operations and reliability | N99, N100, N101, N102 |
| Enterprise threads | N103, N104 |
| Conformance and adoption | N105, N106, N107 |
| Limits and claims | N108 |

Counts by level among T14-N (approx): MUST/MUST NOT about 75, SHOULD/SHOULD NOT about 38, MAY/RECOMMENDED/NOT RECOMMENDED 5, rule-without-keyword 3. Overall document: 25 EF-ids + ~120 unnumbered statements + 5 profiles + 10 acceptance tests, but only the 25 EF-ids and 5 profiles carry identifiers in the source.

Note for reuse: EF-023's wording needs repair before reuse ("No agent ... MUST be allowed" is a double negative; intended meaning is "An agent, skill or model version MUST NOT be allowed to modify its own trust tier or expand its own authorization").
