# Turn 6

## USER

could this: https\://github.com/strongdm/attractor
and /or this: [https://github.com/strongdm/cxdb](https://github.com/strongdm/cxdb)

help us?

## ASSISTANT

I’ll inspect both repositories’ stated goals, architecture and actual capabilities, then map them against the PUFE/PRT and wider DPSE architecture. The key question is whether either provides reusable machinery, a useful design reference, or both.

The initial fit is already fairly clear: **Attractor is primarily an execution/orchestration specification; CXDB is primarily a durable, branchable history store.** Neither is a ready-made problem-understanding engine, but they may address two important infrastructure concerns in DPSE. I’m checking the details now—especially graph execution, checkpoints, human gates, and whether CXDB’s data model can represent competing problem formulations rather than just chat history.

**Yes. Both could help DPSE considerably, and I think they are worth studying together.** But they solve different architectural problems.

My assessment is:

- **Attractor** could inform how DPSE executes complex, multi-stage reasoning workflows.
- **CXDB** could inform how DPSE preserves reasoning history, provenance, and alternative investigation paths.
- **Neither** provides the actual Problem Representation Theory (PRT) or the semantic intelligence that PUFE needs.

The interesting possibility is that they could form two parts of DPSE's execution and persistence infrastructure.

# 1. Attractor — the execution and orchestration layer

<row align="center" gap={3}>
  <AsyncImage query="Graphviz directed graph workflow nodes edges software pipeline diagram" aspectRatio="1:1" maxWidth="104px"/>
  <box flex="1" gap={1}>
    **<Entity value="StrongDM Attractor" category="software" disambig="Open-source AI workflow orchestration specification"/>**

    <text color="secondary" size="xs">[GitHub repository](https://github.com/strongdm/attractor) · Apache 2.0</text>
    <badge color="success">Strong architectural fit</badge>
  </box>
</row>

Attractor describes a DOT-based pipeline runner that executes AI workflows as directed graphs.

Each node represents an operation, and edges determine what happens next. The specification explicitly covers LLM tasks, conditional routing, human review, parallel execution and other workflow operations. <Cite refs={["turn358842view0","turn335844view0"]}/>

This is interesting because it addresses a challenge we've repeatedly identified:

**How do we make a flexible reasoning process execute through a controlled, inspectable and repeatable workflow?**

### What I particularly like

| Attractor capability | Potential DPSE application |
|---|---|
| Directed workflow graphs | Represent PUFE's investigation process. |
| Conditional edges | Choose subsequent operations based on findings. |
| Parallel execution | Explore competing problem formulations simultaneously. |
| Fan-in | Compare findings from independent investigation branches. |
| Human gates | Ask the operator to clarify or authorize a formulation. |
| Checkpoints | Resume lengthy investigations after interruptions. |
| Retries and failure handling | Recover from failed research or processing stages. |
| Graph validation | Detect invalid or unreachable workflow stages. |
| Artifact store | Preserve larger intermediate outputs. |

The details are particularly relevant.

**A. Deterministic routing**

Attractor separates node execution from workflow routing. Its engine evaluates outgoing edge conditions using a defined priority sequence. This means an LLM can produce an outcome, but the engine determines the next step according to explicit routing rules. <Cite refs={["turn358842view2","turn335844view3"]}/>

This resembles our desired separation between probabilistic reasoning and deterministic execution.

**B. Parallel investigation**

Its parallel handler creates isolated context copies for branches, runs them independently and collects their outcomes. <Cite refs={["turn335844view1"]}/>

Imagine PUFE generating four possible explanations of a problem:

- Investigate the symptoms and their causes.
- Challenge the user's assumptions.
- Explore alternative problem boundaries.
- Identify missing stakeholder perspectives.

These could be investigated independently and then brought together for comparison.

One adjustment would be necessary: Attractor's fan-in can select a best candidate. PUFE should not automatically select one when several formulations remain plausible. We should preserve all viable hypotheses.

**C. Human-in-the-loop operation**

Attractor defines an interviewer interface supporting freeform questions, multiple choice, confirmation and other interactions. <Cite refs={["turn358842view5","turn477882view4"]}/>

This is particularly useful for PUFE.

Instead of treating clarification as a conversation with no formal structure, the engine could create an investigation step, record the question, wait for the answer, and continue from the appropriate state.

**D. Recovery and execution history**

Attractor checkpoints execution after nodes complete, recording completed stages, retry counters, context and logs. <Cite refs={["turn358842view4","turn358842view2"]}/>

This is an important capability for long-running DPSE investigations.

### One important limitation

Attractor does not make LLM-generated results deterministic.

It makes the **workflow traversal and control logic** deterministic and inspectable. The contents generated by an LLM remain probabilistic unless independently constrained and validated.

There is also a distinction between what the repository provides and what its specification describes.

The current Attractor repository contains natural-language specifications for building the system, rather than a ready-made executable workflow engine. It explicitly invites users to implement their own version using a coding agent. <Cite refs={["turn964831view0"]}/>

**My verdict:** Study Attractor as a potential architectural foundation for DPSE's execution engine. Don't mistake it for the problem-solving intelligence itself.

---

# 2. CXDB — the context, history and branching layer

<row align="center" gap={3}>
  <AsyncImage query="directed acyclic graph branching nodes data storage architecture visualization" aspectRatio="1:1" maxWidth="104px"/>
  <box flex="1" gap={1}>
    **<Entity value="StrongDM CXDB" category="software" disambig="Open-source AI agent context and history storage system"/>**

    <text color="secondary" size="xs">[GitHub repository](https://github.com/strongdm/cxdb) · Apache 2.0</text>
    <badge color="success">Strong architectural fit</badge>
  </box>
</row>

CXDB is an AI context store designed for agents and LLMs.

Its central idea is an immutable Turn DAG combined with a content-addressed blob store.

It supports:
- Branching from any previous turn.
- Appending new turns.
- Reusing identical payloads through content-addressed deduplication.
- Typed payloads and schema evolution.
- Retrieving a particular branch's history.
- Visualizing conversation and agent trajectories. <Cite refs={["turn371005view0","turn477882view7"]}/>

This could be extremely useful for DPSE.

### The capability I find most interesting: branching

Consider a problem investigation.

The initial information is the same, but PUFE develops three competing interpretations.

<box border radius="lg" padding={3} gap={2}>
  **Shared starting point**

  <box background="surface-secondary" radius="md" padding={2}>
    Original user statement + initial evidence
  </box>
  <grid columns={3} gap={2}>
    <grid-item>
      <box align="center" gap={1}>
        <icon name="git-branch" color="#3B82F6" size="xl"/>
        **Branch A**
        <text color="secondary" size="xs" textAlign="center">Interpretation A</text>
        <badge color="info">Investigate</badge>
      </box>
    </grid-item>
    <grid-item>
      <box align="center" gap={1}>
        <icon name="git-branch" color="#16A34A" size="xl"/>
        **Branch B**
        <text color="secondary" size="xs" textAlign="center">Interpretation B</text>
        <badge color="success">Investigate</badge>
      </box>
    </grid-item>
    <grid-item>
      <box align="center" gap={1}>
        <icon name="git-branch" color="#D97706" size="xl"/>
        **Branch C**
        <text color="secondary" size="xs" textAlign="center">Interpretation C</text>
        <badge color="warning">Investigate</badge>
      </box>
    </grid-item>
  </grid>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={2}>
    **Comparison and evidence**

    Compare the three investigations without losing their independent histories.
  </box>
</box>

CXDB's architecture makes branching from an existing turn efficient: a new context can point to an earlier immutable turn rather than copying the entire history. <Cite refs={["turn477882view7","turn477882view8"]}/>

This fits several DPSE requirements:

1. Multiple problem formulations can evolve independently.
2. Different agents can investigate competing explanations.
3. Failed investigations can be retained rather than erased.
4. Previous states can be reconstructed.
5. The system can preserve the sequence of events behind a conclusion.

This is a very useful foundation for auditability.

### Why immutable history matters

Suppose PUFE originally concludes:

"PostgreSQL is likely responsible for the latency."

Later, an investigation establishes that most of the delay originates in an external API.

We shouldn't silently replace the original conclusion.

We should preserve:

- The original hypothesis.
- The evidence available at that time.
- The reasoning behind the conclusion.
- The investigation that challenged it.
- The new evidence.
- The revised conclusion.
- Which earlier results need reconsideration.

CXDB's append-and-branch model is well suited to preserving this kind of evolution. It also supports a branch-as-edit approach, which maintains the old history rather than mutating it. <Cite refs={["turn358842view8","turn358842view9"]}/>

## The important limitation of CXDB

This distinction is crucial.

**CXDB's DAG is not the knowledge graph we discussed in PRT.**

Its fundamental model is an immutable turn with a parent pointer. A context identifies a branch head. It explicitly avoids exposing a general structural graph API. <Cite refs={["turn477882view7","turn358842view7"]}/>

That means it is excellent for representing trajectories such as:

- What happened?
- What was investigated?
- What did the agent produce?
- Which branch came from which earlier state?

But it does not inherently model semantic relationships like:

- Claim A supports Claim B.
- Evidence X contradicts Hypothesis Y.
- Requirement A conflicts with Constraint B.
- Cause X contributes to Symptom Y.

Nor does its v1 specification provide a general query language, distributed replication or multi-tenant isolation. <Cite refs={["turn358842view7","turn335844view7"]}/>

Consequently, I would not use CXDB as the sole underlying store for PRT.

It should preserve the history of reasoning, not become the only representation of knowledge.

---

# 3. How they could fit together in DPSE

This is where the two projects become particularly interesting.

They could occupy complementary architectural positions.

<box border radius="lg" padding={3} gap={3}>
  <title size="lg">Proposed DPSE architecture</title>
  <box background="rgba(59,130,246,0.08)" radius="md" padding={3} gap={1}>
    **PUFE — Problem Understanding & Formulation**

    Interprets intent, evaluates evidence, develops hypotheses and formulates the problem.
  </box>
  <box align="center">
    <icon name="arrow-down-up" color="secondary" size="lg"/>
  </box>
  <box border={{size:1,color:"#3B82F6"}} radius="md" padding={3} gap={1}>
    **PRT — Problem Representation**

    <badge color="info">Canonical semantic model</badge>

    The knowledge graph containing claims, evidence, assumptions, causal relationships, stakeholders, objectives, constraints and competing formulations.
  </box>
  <box align="center">
    <icon name="arrow-down-up" color="secondary" size="lg"/>
  </box>
  <box background="rgba(16,185,129,0.08)" radius="md" padding={3} gap={1}>
    **Attractor-inspired Execution Engine**

    <badge color="success">Workflow control plane</badge>

    Graph-based orchestration, conditional execution, parallel investigations, human gates, checkpoints and recovery.
  </box>
  <box align="center" gap={1}>
    <icon name="arrow-down-up" color="secondary" size="lg"/>
    <text color="secondary" size="xs">All executions, branches and artifacts recorded</text>
  </box>
  <box background="rgba(217,119,6,0.08)" radius="md" padding={3} gap={1}>
    **CXDB-inspired Context and History Store**

    <badge color="warning">Trajectory and provenance history</badge>

    Immutable execution events, agent conversations, tool outputs, branching histories and versioned investigation artifacts.
  </box>
  <divider color="subtle"/>
  <box background="surface-secondary" radius="md" padding={3} gap={1}>
    **Downstream DPSE engines**

    Problem Intelligence → Solution Discovery → Validation & Decision Intelligence
  </box>
</box>

There are two different graphs here, and we should preserve that distinction:

| Graph | Purpose | Possible foundation |
|---|---|---|
| Workflow graph | What operation happens next? | Attractor |
| Knowledge graph | What do we know, believe, infer or question? | Our PRT ontology |
| History DAG | How did the investigation evolve? | CXDB |

Trying to make one graph perform all three jobs would introduce unnecessary coupling.

# 4. The architecture I'd actually recommend

I would use the following division of responsibility.

| Component | Responsibility | Recommendation |
|---|---|---|
| PUFE | Semantic interpretation and problem formulation | Build our own |
| PRT | Canonical problem and knowledge representation | Build our own |
| Workflow executor | Execute versioned investigation procedures | Study Attractor closely |
| Context/history store | Persist branches, turns and execution history | Evaluate CXDB |
| Evidence storage | Store external research, files and large artifacts | Separate object storage |
| Decision engine | Constraints, Pareto, sensitivity, etc. | Build our own |

One subtle but significant design choice: **CXDB should not be the authoritative source of the current problem model.**

For example, the current accepted problem formulation should be obtainable directly from the canonical PRT store. CXDB should record how that formulation was produced and how previous versions evolved.

This avoids having to replay an entire conversation to discover what the system currently believes.

## 5. What I would reuse, and what I would not

<box border radius="lg" padding={3} gap={2}>
  **Attractor**

  <badge color="success">Reuse as architectural reference</badge>

  Study and potentially adopt:
  - Declarative graph workflow representation.
  - Explicit state transitions and routing.
  - Node-handler abstraction.
  - Parallel execution and human gates.
  - Checkpointing and recoverability.
  - Execution validation and observability.

  Don't adopt blindly:
  - Its coding-agent-specific assumptions.
  - Its use of a single winning candidate at fan-in.
  - Its execution context as a substitute for PRT.
</box>
<box border radius="lg" padding={3} gap={2}>
  **CXDB**

  <badge color="success">Evaluate as a real implementation candidate</badge>

  Study and potentially adopt:
  - Immutable event/turn history.
  - Branch-from-any-turn.
  - Content-addressed storage.
  - Typed payloads and versioning.
  - Agent-session capture.
  - Historical reconstruction.

  Don't adopt blindly:
  - Its turn DAG as the semantic knowledge graph.
  - Its single-tenant assumptions if DPSE later supports multiple users or organizations.
  - Its limited query interface as the only way to access problem information.
</box>

Both projects advertise Apache 2.0 licensing in their repositories. Attractor is a specification repository; CXDB has an actual Rust/Go/React implementation. That difference matters when estimating integration effort. <Cite refs={["turn964831view0","turn964831view1","turn371005view0"]}/>

---

# 6. My strongest recommendation: study them before defining DPSE's execution architecture

I would not immediately start implementing either one.

Instead, I suggest three focused exercises.

**Exercise A — Attractor architecture analysis**

Extract its execution semantics and compare them against DPSE's needs. In particular, examine whether its graph model can support dynamically generated investigations, nested workflows, feedback loops and long-running human interactions.

**Exercise B — CXDB architecture analysis**

Determine whether its immutable branching model can serve as DPSE's investigation-history substrate. Examine its operational characteristics, schema evolution, concurrency, retention, and integration with a separate PRT store.

**Exercise C — A combined scenario**

Use one representative problem and simulate the entire process:

1. Receive a vague user request.
2. Create its initial semantic representation.
3. Generate three competing formulations.
4. Fork three investigation branches.
5. Investigate each branch independently.
6. Record evidence and update the PRT graph.
7. Bring the results together without automatically discarding viable alternatives.
8. Ask the operator to authorize a formulation.
9. Preserve the complete investigation history.

This would test both architectures against an actual DPSE requirement rather than judging them by their features in isolation.

**One more thought:** CXDB's ability to capture Claude and Codex sessions through `cxtx` is also potentially interesting for DPSE's future agent-development and research workflows. It could provide a common record of what different agents did, although we'd need to establish how those sessions map into DPSE's own typed knowledge and execution records. <Cite refs={["turn964831view1","turn371005view0"]}/>

My overall assessment is that these are not just two interesting GitHub projects. They expose two architectural concerns we should explicitly include in DPSE: **controlled execution and durable, branchable reasoning history.** They deserve a place in our architecture research, while PRT remains our own foundational model.
