# DPSE master register (DRAFT for review)

**Purpose.** One list of every volume and chapter of the DPSE series, so no concept
silently disappears. Each chapter has a stable id, a scope, exclusions, dependencies, a status
and the source concepts it absorbs. Ticket: [01](issues/01-master-register.md). Map: [map.md](map.md).

**Status of this file.** Draft. Nothing here is decided until the user reacts.
All text is restated in our own words from a private design conversation. Chapters are
work-agnostic: software, IT and security operations, research, marketing, sales, accounts and
personal admin are all instances, never the default.

---

## 1. Legend and id scheme

| Status | Meaning |
|---|---|
| `planned` | No text exists |
| `drafted-in-source` | A first draft exists in the private source; not yet restated, anonymised or checked here |
| `reviewed` | Restated here, checked against the chapter definition of done (ticket 06) |
| `final` | Reviewed, and every normative statement has its checker and fixtures |

- **Id:** `V<volume>.C<nn>`, for example `V1.C04`. Ids are permanent. A chapter that moves
  keeps its id; a chapter that splits keeps the id on the larger half and gains a new id.
- **Order:** within a volume, the id order is the proposed reading order, except where the
  Volume I note in section 2 says otherwise.
- **Overlap column:** `TS-nn` = settled or open TaskSpec ticket nn; `TS-H1..H8` = the DPSE
  ideas already harvested into the TaskSpec map (outcome not intervention, verify/validate/accept
  split, edge amendments, mandatory flag, register change classes, typed assumptions,
  operation purity table, gap register); `WI` = the future work-intelligence map; `none` = no
  overlap.

**Renamed terms.** The TaskSpec glossary owns these words, so DPSE chapters use the right-hand form.

| TaskSpec term | DPSE form |
|---|---|
| Task | unit of work |
| Gate | check, readiness check |
| Boundary | extent (problem extent, scope extent) |
| Run | attempt, execution record |
| Register | ledger, catalogue |
| Ref | pointer, citation |

---

## 2. Volume I: Foundations of problem understanding and formulation

**Reconciliation.** The source planned 18 chapters (turn 16), then silently 15 (turn 19),
then drafted a different order. The drafted chapters 1 to 9 are fixed; they keep their numbers.
The plan below has **17 chapters**: 9 drafted, 8 planned.

| What moved | Why |
|---|---|
| Old 10 (boundaries, context, stakeholders) split into C07 and C08 | Drafted that way; the two topics need different models |
| Values moved from old 8 into C08 | Values belong to who holds them, not to the objective list |
| Constraints moved from old 9 into C09 | Drafted together; feasibility and trade-offs stay separate as C12 |
| Causality moved from old 7 to C11 | Causal questions need extent (C07) and objectives (C09) first |
| New C10 (identity, time, revision, justification) | The source theory (versioned identity, valid time vs record time, branching, invalidation) fills two turns and has no chapter in either plan |
| Verification and conformance dropped from Volume I | Absorbed by `V3.C05`, `V3.C07` and `V6.C04` |
| Open research questions dropped as a chapter | Each chapter keeps its own list; the series-wide one is `V6.C10` |
| Plan-18 "integration with wider DPSE" merged into C17 | Same subject as the handoff |

Reading note: C10 is foundational but numbered after C09 to leave drafted numbering alone.
Whether to renumber is open question 1.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V1.C01 | Foundations and baseline concepts | Purpose, the central proposition (understand before solving), principles, normative conventions, what the series is | Any method or engine detail | none | drafted-in-source (baseline document only, no standalone chapter) | determinism as process guarantee not truth; formulation is a hypothesis; evidence differs from assertion; uncertainty stays visible; system may challenge the frame; naming of the series | none |
| V1.C02 | The nature of problems | What a problem is: condition versus problem, relational definition, anatomy, taxonomy of situations, well-structured to wicked, problem systems, discovery vs definition vs solving, premature closure, ownership | Representation (C03), method choice (Vol II) | C01 | drafted-in-source | six-dimension situation model; eight situation types (multi-label); ten structure dimensions; mess and problem hierarchy; closure outcomes; roles that may differ | TS-08 (hierarchy) |
| V1.C03 | Problem representation theory | Why representation is selective and risky; layered representation; fidelity, adequacy, transformation; multiple models; representation change; failure modes | Concrete type catalogue (C04), truth model (C05) | C02 | drafted-in-source | five representation layers; meaning vs truth axes; perspective record; transformation classes; eight fidelity and ten adequacy dimensions; ten failure modes; seven logical capabilities; deterministic vs probabilistic duty table | TS-H7 |
| V1.C04 | Semantic ontology | The typed objects and relations of a problem: utterance, proposition, claim, observation, goal, requirement, constraint, proposed solution, intervention, decision, perspective | Epistemic assessment (C05), lifecycle and time (C10) | C03 | drafted-in-source | five independent dimensions (type, epistemic status, provenance, time, authority); entity catalogue; relation catalogue; qualifiers; extensibility; open-world rule; solution-direction audit | TS-H1 |
| V1.C05 | Epistemology, evidence and uncertainty | How the engine knows: evidence model, quality, provenance, seven uncertainty kinds, conflicts, falsification, sufficiency, value of information, epistemic limits | Specific investigation methods (Vol II), assumption handling (C06) | C04 | drafted-in-source | evidence classes; acquisition record; verification vs validation; competing evidence; seven sufficiency states; assessment lifecycle; limitations ledger; humility outputs; reassess-not-falsify rule | TS-H2 |
| V1.C06 | Assumptions, hypotheses and unknowns | Typed records and lifecycle for assumptions, hypotheses and unknowns, discovery, dependency propagation, criticality, stress testing, expiry, the assumption and unknowns ledger | Truth assessment (C05), solution search | C04, C05 | drafted-in-source | twelve-state assumption lifecycle; assumption laundering; unknown categories; criticality dimensions; ownership and expiry; failure modes | TS-H6 |
| V1.C07 | Extent, system edge and context | Situation vs system vs problem vs scope; the kinds of extent; control, influence and observability; decision-sensitive extent; the extent ledger; adequacy | Who the stakeholders are (C08) | C02, C04, C06 | drafted-in-source | system of interest; problem, scope, context, analytical, temporal, operational extent; boundary critique; problem system; system of systems | TS-02 (write and read scope) |
| V1.C08 | Stakeholders, perspectives, values and authority | Who is affected or decides; perspectives kept in original words; authority vs power vs legitimacy; disagreement types; consultation, consent, approval, representation | Objective structure (C09) | C04, C07 | drafted-in-source | interest, value, power, accountability; nine disagreement types; non-compensable constraint; representation gap; user is authority on values | TS-H4 |
| V1.C09 | Objectives, requirements, constraints and success criteria | Means and ends; goal to acceptance criterion; requirement taxonomy; hard and soft constraints; requirement baseline; waivers; verification vs validation vs acceptance | Feasibility testing and trade-offs (C12) | C04, C08 | drafted-in-source | non-goal, prohibition, derived requirement, metric misalignment, Pareto language, requirement baseline | TS-H1, TS-H2, TS-04 |
| V1.C10 | Identity, time, revision and justification | Stable identity rules; valid time vs record time; append-only revision; justification as support sets; invalidation and bounded propagation; branching and reconciliation | Domain content of objects (C04), solving | C04, C05, C06 | planned | proposition identity (no sentence hashes); six temporal attributes; relation validity; support sets (and within, or across); eight propagation rules; change-impact algorithm; inquiry branches and reconciliation; lifecycle vs epistemic vs authorization state machines | TS-H3, TS-08 |
| V1.C11 | Causality, dependencies and contradictions | Causal models with a status per link, dependency types, contradiction taxonomy and its resolution classes | Causal analysis methods (V2.C06), assumption propagation (C06) | C07, C09, C10 | planned | symptom vs cause; correlation vs causation; seven contradiction kinds; five resolution classes; assumption graph | none |
| V1.C12 | Feasibility and trade-offs | Admissibility against hard constraints, feasibility evidence, trade-off dimensions as representation, hidden costs surfaced at formulation time | Search and optimisation (Vol II) | C09, C11 | planned | feasible-set definition; trade-off dimensions; non-compensable limits; frontier language | TS-09 |
| V1.C13 | Discovery, diagnosis and reframing | Problem finding vs framing vs formulation; five user states; seven ways the request may be wrong; reframing operations; keeping the original statement | Gap handling (C14) | C02, C08, C11 | planned | problem frame analysis; root-cause, objective, mechanism, extent and opportunity reframes; solution presented as problem; alternatives recorded not overwritten | TS-H1 |
| V1.C14 | Maturity, readiness and clarification | Readiness as a list of conditions per next operation; maturity model; gap ledger (blocking, material, optional); question selection; stopping | The engine that runs it (C15) | C05, C06, C13 | planned | six maturity states; readiness outcomes blocked, conditional, ready; gap priority and its replacement by value of information; question budget; sufficiency vs authority | TS-H8, TS-02 (human needs) |
| V1.C15 | The formulation engine | The processing steps from raw request to candidate formulations; decomposition, verification, clarification loop; autonomy line; what a model may propose vs what the deterministic layer records | Dossier format (C16) | C03 to C14 | planned | ten processing steps; layers 0 to 3; model proposes, engine registers; operation purity table; reproducibility of decomposition (research ticket 03) | TS-11, TS-H7 |
| V1.C16 | The problem dossier | Structure, versioning and lifecycle of the versioned view over the representation; what it contains; human and machine forms; views for different readers | Handoff contract (C17) | C10, C15 | planned | dossier contents; never overwritten; alternatives retained; conformance of a dossier | none |
| V1.C17 | Formulation-to-solving handoff | The contract between formulation and everything downstream, including parent-level TaskSpecs; what must be ready; what is passed; what returns upstream | Solution methods | C14, C16 | planned | interface to solving; readiness verdict for the next operation; feedback to formulation when solving breaks an assumption | TS-11, TS-08 |

---

## 3. Volume II: Reasoning and solution discovery

Sixteen chapters. The source gave method names (TRIZ, C-K, morphological analysis,
quality-diversity, Pareto, value of information) and a pipeline sketch, but no mechanism for any.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V2.C01 | Reasoning architecture | The engines (problem intelligence, solution discovery, validation and decision), the shared core, feedback loops between them; answer vs solution | Individual methods | V1.C17 | planned | seven-stage lifecycle replaced by engines and loops; generate vs prove vs decide separation; independent evaluator; reduce uncertainty rather than find "the best" | none |
| V2.C02 | Solution-space representation | Candidates, design variables, lineage, the candidate record, the archive of candidates and why each was kept | Search procedures | V1.C04, V2.C01 | planned | candidate record; exploration operators; assumptions carried per candidate | none |
| V2.C03 | Problem regimes and method applicability | Classifying a problem or sub-problem by its dominant regime; why classification informs but never fixes method | The methods themselves | V1.C02, V2.C01 | planned | complexity regimes; structure dimensions to solver family; regime may differ per sub-problem | none |
| V2.C04 | Methodology objects and registry | A method as an executable object: purpose, preconditions, steps, outputs, when not to use, cost; the registry | Choosing among methods (C05) | V2.C03, V3.C02 | planned | methodology spec fields; three automation levels; methodology taxonomy; methodology evaluation metrics | none |
| V2.C05 | Methodology selection, composition and switching | Choosing, ordering, composing and abandoning methods using applicability and expected information gain | Individual methods | V2.C04, V2.C14 | planned | methodology intelligence layer; composition as search over a graph of methods; diminishing returns | none |
| V2.C06 | Decomposition and causal analysis methods | First-principles questioning, issue trees with completeness checks, bottleneck-first analysis, root-cause methods, function analysis | Causal representation (V1.C11) | V1.C11, V2.C04 | planned | facts vs assumptions disguised as facts; MECE; constraint-focused improvement steps; 5 whys, fishbone, fault trees, causal graphs, interventions; reasoning modes (abduction, deduction, induction) | none |
| V2.C07 | Contradiction-driven invention | Naming a contradiction, resolving it by separation or principle, ideal outcome thinking; generator not oracle | Concept expansion (C08) | V1.C11, V2.C04 | planned | TRIZ toolkit; OTSM and related contradiction schemes; detect the contradiction before invoking a principle | none |
| V2.C08 | Concept expansion and knowledge-concept search | Alternating between what is known and what is conceivable to open new solution families | Enumeration (C09) | V2.C02, V2.C04 | planned | C-K theory two spaces; expansion operators; research status flagged P1 | none |
| V2.C09 | Design-space enumeration and consistency | Parameter grids, pairwise consistency pruning, how the space is kept tractable | Evolutionary search (C10) | V2.C02 | planned | morphological analysis; cross-consistency assessment; constraint solvers as pruning checks; method limits | none |
| V2.C10 | Quality-diversity and evolutionary search | Archives of diverse elites, novelty search, generate-execute-evaluate-evolve loops with an external evaluator | Choosing the objective | V2.C02, V2.C09 | planned | MAP-Elites style archives; novelty types; evaluator plugins; evolving program patterns; why the evaluator must be outside the generator | none |
| V2.C11 | Constraint solving, planning and optimisation | Choosing a solver family from problem structure; formal models; feasibility screens | Multi-objective choice (C12) | V1.C12, V2.C03 | planned | CSP, COP, SAT/SMT, LP/IP, classical planning; solver backends table; evaluator mapping; blueprint-then-model | none |
| V2.C12 | Multi-objective trade-offs | The frontier instead of one score; ranking aids as views over the frontier; hidden-cost discovery; lifetime cost; trade-off dimensions | Robustness (C13) | V1.C09, V2.C11 | planned | Pareto optimality; decision-analysis ranking methods as views; thirteen trade-off dimensions; hidden-cost passes; weighted-sum false precision | TS-17 (no ordinal arithmetic applies here too) |
| V2.C13 | Robustness, regret and sensitivity | Deciding under uncertainty: regret, slack, reversibility, sensitivity, scenarios, estimation when tests are impossible | Value of information (C14) | V1.C05, V2.C12 | planned | minimax regret; info-gap; slack and reversibility; sensitivity questions; scenario and Monte Carlo; Fermi ranges | none |
| V2.C14 | Value of information and metareasoning | When to investigate, test or stop; the cost of thinking; ordering questions and experiments | Evidence quality (V1.C05) | V1.C05, V1.C14 | planned | expected value of information; metareasoning; question selection from gaps; stopping rules; uncertainty-reduction progression | TS-H8 |
| V2.C15 | Validation and decision intelligence | Evidence generation and the verification ladder, adversarial review, judge calibration, decision records | Execution mechanics (Vol III) | V1.C05, V2.C12, V2.C13 | planned | testing ladder (property, metamorphic, differential, mutation, fault injection, formal); experimental design; pre-mortem and failure-mode analysis; judge protocol (pairwise, rubric, order swap); decision record linked to its inputs | TS-04, TS-H2 |
| V2.C16 | Closed-loop refinement and reasoning primitives | Counterexample-driven refinement, return of findings to formulation, and the small set of reasoning primitives the rest is built from | Method details | V2.C15, V1.C10 | planned | counterexample loop; findings that invalidate assumptions; twelve reasoning primitives (a hypothesis, not claimed minimal) | none |

---

## 4. Volume III: Deterministic execution and evaluation

Eleven chapters. Most of this volume is what TaskSpec and its experiment plan already build; it
should be the thinnest of the volumes and mostly point there.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V3.C01 | The determinism contract | What "deterministic" can mean: control reproducible from recorded input, state and rule versions, never identical model output; one defined sense only | Mechanisms (later chapters) | V1.C01 | planned | three senses of the word in the source collapsed to one; control plane table; limits of determinism | TS-01, TS-H7 |
| V3.C02 | Execution blueprints | Turning a method into a runnable process: steps, inputs, outputs, ordering, branching | Method content (Vol II) | V3.C01, V2.C04 | planned | blueprint-first approach; step types | TS-08 |
| V3.C03 | State machines and artifact contracts | Typed artifacts, one state vocabulary per artifact kind with explicit transitions | Domain content | V3.C01 | planned | six unmapped status vocabularies unified; transition contract and rules; lifecycle vs epistemic vs authorization kept apart | TS-02 (task state) |
| V3.C04 | Where models may act | Where a model may propose, where only a deterministic layer may register or authorise; input and output contracts | Executor classes (V4.C06) | V3.C01, V1.C15 | planned | LLM proposes, engine registers; autonomy line; structured output; retry on invalid proposal | TS-H7 |
| V3.C05 | Checkers, validators and fixtures | The catalogue of deterministic checks; every normative statement compiles to schema, checker and fixtures or is demoted to rationale | Experiment design (C08) | V3.C03, V6.C02 | planned | mechanism-first rule; conformance test inventory; fixture format | TS-04, TS-06, TS-07 |
| V3.C06 | Execution records, provenance and reproducibility | What is recorded per attempt, how an attempt is replayed, provenance chain of results | Business audit (V5.C08) | V3.C01, V3.C03 | planned | reproducible control record; run manifest; provenance model; derived never overwrites source | TS-01 (Run) |
| V3.C07 | Evaluation harnesses and oracles | Test scenarios with inputs and expected outputs, oracle design, held-out sets, judge use | Statistics (C08) | V3.C05, V2.C15 | planned | evaluation harness vs executor harness; oracles missing in the source; scenario suites per work kind | TS-04, TS-22 |
| V3.C08 | Experiments and benchmarking | Pre-registered arms, baselines, power, replication; benchmarking methods and capabilities | Harness mechanics (C07) | V3.C07 | planned | methodology effectiveness questions; promotion statistics caution; causal caution | TS-21, TS-24 |
| V3.C09 | Failure handling and recovery | Typed stop reasons, retries, rollback, compensation, escalation | Enterprise sagas (V5.C12) | V3.C06 | planned | failure classes; partial completion; invalidation on failed assumption | TS-01 (stop reasons) |
| V3.C10 | Budgets and resource accounting | Size, token, time and attempt budgets; accounting per attempt; tokens not money | Business economics (V5.C11) | V3.C06 | planned | cost caps; diminishing returns; estimation by reference class | TS-08, TS-16 |
| V3.C11 | Human involvement in execution | Where people approve, answer or take over; what a person needs to see | Enterprise approvals (V5.C07) | V3.C03, V1.C14 | planned | human needs, approval points, autonomy ladder at the execution level | TS-02 (human needs) |

---

## 5. Volume IV: Agentic engineering and factory architecture

Eleven chapters. The "factory" is any system that turns intents into verified work through
mixed human, script and model executors. Software production is one instance.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V4.C01 | Work as state change | State, events, activities, rules, resources, outcomes; seven concepts not to confuse (specification, workflow, policy, capability instruction, executor harness, engine, factory) | Mechanisms | V1.C01 | planned | work decomposition; plant and nervous-system analogies kept as teaching text; "model removed" test | WI |
| V4.C02 | Specification-driven work | Intent to specification to plan to units to convergence, for any kind of work; what a specification does and does not guarantee | Contract schema (TaskSpec) | V4.C01 | planned | specification-driven practice generalised beyond code; constitution as top-level rules; stated limits | TS-01, TS-02, TS-06 |
| V4.C03 | Process, decision and case models | Definition vs instance; prescribed vs adaptive work; decision tables; orchestration vs choreography; durable execution | Engines as products | V4.C01 | planned | process, decision and case notations; instance contract; determinism of routing from event history | TS-08 |
| V4.C04 | Capability packages | Packaged procedural knowledge plus scripts, schemas, policy pointers, tests, owner, version, promotion state | Runtime | V4.C01 | planned | progressive disclosure; package model; instruction-to-enforcement table; independent versioning | none |
| V4.C05 | Executor harness | Context assembly, tool mediation, session record; the harness owns no business state; harness vs evaluation harness | Registry (C06) | V4.C04 | planned | agent loop; safety interlocks; session record | none |
| V4.C06 | Executor classes and capability registry | Human, script, service, model executors; routing; execution gateway; output contract | Trust levels (C08) | V4.C05 | planned | executor classes; registry fields; gateway; output contract | WI |
| V4.C07 | Control plane and execution plane | Eligibility, readiness, version selection, dispatch vs performing; engine, instance, process levels; always-on factory with on-demand executors | Integration (Vol V) | V4.C03, V4.C06 | planned | five planes; scheduling; "24 hours does not mean 24-hour executors" | WI |
| V4.C08 | Trust and promotion | Per-capability trust, dimensions, tiers, safety rule, shadow, canary, rollback | Evaluation statistics (V3.C08) | V4.C04, V3.C08 | planned | contextual trust (never one global score); tiers 0 to 5; trust attaches to package versions; targeted re-evaluation | WI |
| V4.C09 | Delegation and multi-executor coordination | Splitting work among executors, handing context over, merging results, conflicts between executors | Registry (C06) | V4.C06, V4.C07 | planned | decomposition of work units, handoff records | TS-08, TS-01 |
| V4.C10 | The improvement loop | Candidates, evaluation stages, learning from outcomes, seven improvement types | Business metrics (V5.C09) | V4.C08, V3.C08 | planned | improvement objects; promotion path; learning from failed attempts | TS-14, WI |
| V4.C11 | Intake, routing and work classes | Receiving requests across kinds of work, classifying, routing to a playbook or process, same engine across departments | Enterprise integrations (V5.C04) | V4.C03, V4.C06 | planned | six department flows; routing; planned vs unplanned vs routine vs urgent | WI (TS-28 closed) |

---

## 6. Volume V: Enterprise factory architecture (generic)

Fourteen chapters. Names tool categories only (system of record, identity provider,
source forge, business intelligence, event broker, workflow engine) and never products or a
specific company's stack. Whole volume overlaps the work-intelligence map; where it ends is for the user to draw.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V5.C01 | The enterprise as a work system | Four system roles (record, work, execution, insight); the factory sits above and between existing systems; four models (context, process, execution, intelligence); what not to build | Detail of each plane | V4.C01, V4.C07 | planned | six temptations to refuse; no universal ontology; factory is not a replacement system | WI |
| V5.C02 | Enterprise context and canonical identity | Shared entity pointers, identity map across systems, bounded contexts, data products | Ownership rules (C03) | V5.C01 | planned | canonical references; mapping contracts instead of one schema | WI, TS-27 |
| V5.C03 | Authoritative ownership and federation | Which system owns which fact; system of record as anchor not master; federated domain ownership; operational graph vs problem-knowledge graph | Integration mechanics | V5.C02 | planned | ownership table by category; the two graphs never merged | WI |
| V5.C04 | Integration plane and connectors | Connector contract, three integration paths, no direct writes into foreign stores, no point-to-point mesh | Event format (C05) | V5.C03 | planned | connector semantics; reliability rules; reconciliation | WI |
| V5.C05 | Commands, events and delivery | Commands vs events, event envelope, deduplication, ordering, atomic change-and-event publication, change capture, replay | Connector packaging (C04) | V5.C04 | planned | event-processing contract; dead-letter handling; open envelope standard | WI |
| V5.C06 | Enterprise identity, authorisation and delegation | Human, service and executor identities; authentication vs authorisation vs approval; attribute-based rules; on-behalf-of delegation; separation of duties | AI-specific threats (V6.C05) | V5.C03 | planned | three identity classes; scoped delegation; notification is not approval | none |
| V5.C07 | Human work, approvals and interfaces | Where people do and approve work; human authority; employee-facing views | Execution-level handoffs (V3.C11) | V5.C06, V3.C11 | planned | three human interfaces; approval record contents | WI |
| V5.C08 | Business audit, provenance and observability | Audit (what happened and under whose authority) vs telemetry (how software behaved); correlation; retention and integrity | Execution records (V3.C06) | V5.C05, V5.C06 | planned | business audit record; provenance; integrity and retention | none |
| V5.C09 | Data platform, metrics and analytics | Data environments, metric catalogue with one definition per metric, three analytics classes; intelligence informs but does not execute | Process mining (C10) | V5.C02 | planned | three data environments; semantic layer; analytics classes | WI |
| V5.C10 | Process intelligence | Discovering real processes from event logs, conformance, performance, improvement hypotheses | Metrics (C09) | V5.C05, V5.C09 | planned | process mining families | WI |
| V5.C11 | Economic observability and business value | Output vs outcome, cost attribution, unit economics, guardrails | Token budgets (V3.C10) | V5.C09, V3.C10 | planned | eleven economic questions; outcome definition; attribution against baselines | WI, TS-09 |
| V5.C12 | Continuous operation and reliability | Failure classes, long-running business actions and compensation, availability, what "real time" means, no global consistency | Execution failure (V3.C09) | V5.C05, V3.C09 | planned | sagas; latency table; three reliability controls | none |
| V5.C13 | Representative process threads | Worked threads across unlike work: change delivery, incident response, lead to revenue, procure to pay, equipment request, analytical investigation | New concepts | V5.C01 to V5.C12 | planned | six process threads; large-order scenario | none |
| V5.C14 | Enterprise problem discovery | Problems found by the enterprise (anomalies, process mining, customer signals) feeding formulation; how the two graphs meet | Formulation itself (Vol I) | V1.C13, V5.C10 | planned | enterprise-discovered problems enter the formulation engine; DPSE and factory interface | none |

---

## 7. Volume VI: Conformance, security and operational governance

Ten chapters.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V6.C01 | Conformance model and profiles | Claims, profile levels, what a conformance statement must contain, no external certification | Tests (C04) | all volumes | planned | profile ladder EF-0 to EF-4; principle list; core acceptance tests | TS-validator |
| V6.C02 | Requirement language and the series ledger | MUST and MUST NOT only; permanent requirement ids with no collisions; change classes (additive, refinement, deprecation, semantic, breaking) | Domain rules | none | planned | id collisions in source; change classes; revision recording; drafted does not mean complete | TS-07, TS-29, TS-H5 |
| V6.C03 | Contract schemas and wire formats | Consolidated machine-readable contracts and versioning | Prose rationale | V3.C03, V6.C02 | planned | process, event, work and evaluation contracts; schema compatibility | TS-06 |
| V6.C04 | Verification of the specification | Traceability from requirement to checker to fixture; five-work-kind scenario suite; adversarial tests | Product testing | V3.C05, V3.C07 | planned | conformance tests per chapter; acceptance scenarios; competency questions | TS-04, TS-24 |
| V6.C05 | Security profiles | Threat model, least privilege, secrets, executor-specific threats (injection, tool abuse, leakage, memory poisoning) | Identity design (V5.C06) | V5.C06, V4.C05 | planned | AI-specific security; data classification of problem content | none |
| V6.C06 | Governance, risk and policy | Policy lifecycle, mandatory obligations vs ranked work, accountability, alignment with external management frameworks | Business audit mechanics | V6.C02, V5.C06 | planned | governance alignment; mandatory flag separate from tier | TS-H4, TS-09 |
| V6.C07 | Audit and evidence requirements | What evidence conformance and governance claims need; retention; tamper evidence | Audit record format (V5.C08) | V5.C08 | planned | evidence of conformance; integrity | none |
| V6.C08 | Operational requirements | Availability, recovery, runbooks, 24-hour controls | Design (V5.C12) | V5.C12 | planned | operating model controls | none |
| V6.C09 | Implementation profiles and adoption | Staged adoption, minimal vertical slice, tool categories, learning experiments | Product recommendations | V6.C01 | planned | eleven-stage adoption sequence; first vertical slice; seven learning experiments; reference-tool positioning kept as categories | none |
| V6.C10 | Limitations, open questions and series review | Claims not made; consolidated open questions; volume-level review for omissions and overlaps | New design | all | planned | limitations; per-chapter open lists; coverage tracking | none |

---

## 8. Totals

| Volume | Chapters | Source estimate | Drafted-in-source |
|---|---|---|---|
| I | 17 | 15 | 9 |
| II | 16 | 14 to 18 | 0 |
| III | 11 | 12 to 16 (below range) | 0 |
| IV | 11 | 12 to 16 (below range) | 0 |
| V | 14 | 14 to 18 | 0 |
| VI | 10 | 10 to 14 | 0 |
| **Total** | **79** | 77 to 97 | **9** |

III and IV fall below the source range on purpose: most of III is TaskSpec, and IV overlaps the work-intelligence map.

---

## 9. Coverage check

Every major source concept and the chapter that absorbs it. Concepts are in our own words.

| Source concept | Home |
|---|---|
| Request is not the problem; need, outcome, symptom, diagnosis, intervention kept apart | `V1.C04`, `V1.C13` |
| Five independent dimensions (type, epistemic status, provenance, time, authority) | `V1.C04`, `V1.C10` |
| Proposition is immutable; assertion, assumption, hypothesis, conclusion are roles | `V1.C04`, `V1.C06` |
| Append-only revision; failed assumption means reassess dependents, never delete | `V1.C06`, `V1.C10` |
| Model proposes, deterministic layer registers, model never authorises | `V1.C15`, `V3.C04` |
| Verification vs validation vs acceptance | `V1.C05`, `V1.C09`, `V2.C15` |
| Gap ledger ranked by decision impact; fewest high-value questions | `V1.C14`, `V2.C14` |
| Readiness is conditions per next operation, never one score | `V1.C14`, `V1.C17` |
| Original statement preserved; reframes stored as alternatives | `V1.C13`, `V1.C16` |
| Assumption laundering; assumption and unknowns ledger | `V1.C06` |
| Contradiction taxonomy and resolution classes | `V1.C11` |
| Extent kinds, control and influence, boundary critique | `V1.C07` |
| Stakeholders, disagreement types, authority vs power | `V1.C08` |
| Goal to acceptance criterion chain; hard and soft constraints; waivers | `V1.C09` |
| Bitemporal time, support sets, invalidation, branching and reconciliation | `V1.C10` |
| Problem maturity states; user states; seven ways the request may be wrong | `V1.C13`, `V1.C14` |
| Ten-step formulation processing; layers 0 to 3 | `V1.C15` |
| Problem dossier | `V1.C16` |
| Solution-direction audit | `V1.C04`, `V1.C13` |
| Methodology as executable object; methodology intelligence layer | `V2.C04`, `V2.C05` |
| TRIZ and OTSM; C-K; morphological + consistency; quality-diversity | `V2.C07`, `V2.C08`, `V2.C09`, `V2.C10` |
| Regime classification; first principles; bottleneck-first; causal analysis | `V2.C03`, `V2.C06` |
| Solver backends; planning; constraint solving | `V2.C11` |
| Pareto frontier; ranking methods as views; hidden costs | `V2.C12` |
| Regret, slack, reversibility, sensitivity | `V2.C13` |
| Value of information; metareasoning | `V2.C14` |
| Judge protocol; testing ladder; counterexample loop; reasoning primitives | `V2.C15`, `V2.C16` |
| Three senses of "deterministic"; control plane table | `V3.C01` |
| Execution blueprint; state machines; status vocabularies | `V3.C02`, `V3.C03` |
| Evaluation harness; methodology benchmarking | `V3.C07`, `V3.C08` |
| Seven concepts not to confuse; work = state, events, activities, rules, resources, outcomes | `V4.C01` |
| Process, decision, case; orchestration vs choreography; durable execution | `V4.C03` |
| Skills as packages; instruction-to-enforcement table | `V4.C04` |
| Harness vs evaluation harness; executor classes; registry; gateway | `V4.C05`, `V4.C06` |
| Control vs execution plane; engine, instance, process | `V4.C07` |
| Per-capability trust; tiers; shadow, canary, rollback | `V4.C08` |
| Improvement loop and its seven types | `V4.C10` |
| Same engine across departments | `V4.C11` |
| System roles; ownership; canonical identity; two graphs never merged | `V5.C01` to `V5.C03` |
| Connectors; commands vs events; envelope; outbox and capture; reconciliation | `V5.C04`, `V5.C05` |
| Identity classes; delegation; approval is not notification | `V5.C06`, `V5.C07` |
| Audit vs telemetry; business audit record | `V5.C08` |
| Metric catalogue; analytics classes; process mining | `V5.C09`, `V5.C10` |
| Output vs outcome; cost attribution; economic guardrails | `V5.C11` |
| Failure classes; sagas; real-time semantics | `V5.C12` |
| Process threads | `V5.C13` |
| Enterprise-discovered problems | `V5.C14` |
| Conformance profiles; constitution-style principle list; acceptance tests | `V6.C01`, `V6.C04` |
| Requirement-id collisions; change classes | `V6.C02` |
| Security and AI-specific threats; governance alignment | `V6.C05`, `V6.C06` |
| Adoption sequence; learning experiments; reference-tool positioning | `V6.C09` |
| Limitations; open questions; "drafted is not complete" rule | `V6.C10`, `V6.C02` |

**Concepts with no clean home (flagged).**

| Concept | Problem | Proposal |
|---|---|---|
| Teaching analogies (plant, nervous system, signalling) | Illustrative, not normative | Non-normative sidebars in `V4.C01` and `V5.C01`; no chapter |
| Portfolio of many problems at once (prioritising across dossiers, shared assumptions between dossiers) | Source treats one problem at a time; only the problem hierarchy touches it | Likely belongs to TaskSpec hierarchy and priority; confirm, else add a chapter to Volume I |
| Series name and system extent ("what DPSE is") | Source flagged it provisional and never closed it | Settle in `V1.C01`; open question 5 |
| Per-chapter example rule (three unlike kinds of work) | A rule, not a topic | Enforced by the chapter definition of done (ticket 06), not a chapter |
| Instruments for capturing source utterances (documents, meetings, messages) | Only input-side semantics exist | Partly `V1.C04` and `V1.C15`; needs a decision whether intake is in scope |

No other major concept in the synthesis or the extracts lacks a home.

---

## 10. Open questions

1. **Numbering.** Keep drafted chapter numbers and put the new identity, time and revision chapter at `V1.C10` (out of reading order), or renumber and update the cross-references in nine drafted chapters?
2. **Volume I size.** Accept 17 chapters (source said 15), or merge `V1.C12` (feasibility) into `V1.C09` and `V1.C16` (dossier) into `V1.C15` to get 15?
3. **Volumes III and IV below the source range.** Keep them thin because TaskSpec and the work-intelligence map cover them, or pad to the source estimate?
4. **Volume V ownership.** Should Volume V live in this map at all, or move wholesale to the work-intelligence map and stay here as a stub?
5. **Name.** Keep "DPSE" and its expansion, or rename now (the source left it provisional)?
6. **Portfolio of problems.** Is cross-problem prioritisation a DPSE concern (new Volume I chapter) or TaskSpec hierarchy and priority only?
