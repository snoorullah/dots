# DPSE master register

**Purpose.** One list of every volume and chapter of the DPSE series, so no concept
silently disappears. Each chapter has a stable id, a scope, exclusions, dependencies, a status
and the source concepts it absorbs. Ticket: [01](issues/01-master-register.md). Map: [map.md](map.md).

**Status of this file.** Reviewed with the user on 2026-12-22; the six open questions it
carried are all answered, and section 11 records them. All text is restated in our own words
from a private design conversation. Chapters are work-agnostic: software, IT and security
operations, research, marketing, sales, accounts and personal admin are all instances, never
the default.

---

## 1. Legend and id scheme

| Status | Meaning |
|---|---|
| `planned` | No text exists |
| `drafted-in-source` | A first draft exists in the private source; not yet restated, anonymised or checked here |
| `reviewed` | Restated here and meets [CHAPTER-DOD.md](CHAPTER-DOD.md): five headings, every normative statement with an id, a named check and a fixture, and worked examples that are not software-first. **This is the series' exit bar** |
| `final` | Reviewed, and every named check has a running checker and fixtures. A later, separate effort |
| `parked` | Kept on the books, but outside this series' scope; waiting for a home |

- **Id:** `V<volume>.C<nn>`, for example `V1.C04`.
- **Id permanence.** Ids are permanent **from this revision onward**. This revision renumbers
  once, while no chapter text exists outside the private source, so that id order and reading
  order agree. Section 10 maps every old id to its new one. After this, a chapter that moves
  keeps its id, and a chapter that splits keeps the id on the larger half and gains a new id.
- **Order:** within a volume, id order is the reading order, with no exceptions.
- **Pointer chapter:** a chapter whose body is mostly a statement of what it delegates to
  TaskSpec, plus the DPSE-specific remainder. Marked in the Overlap column.
- **Overlap column:** `TS-nn` = a TaskSpec ticket, marked `(open)` where that ticket is not yet
  resolved, so "TaskSpec covers it" is never overstated; `TS-H1..H8` = the DPSE ideas already
  harvested into the TaskSpec map (outcome not intervention, verify/validate/accept split, edge
  amendments, mandatory flag, register change classes, typed assumptions, operation purity
  table, gap register); `WI` = the future work-intelligence map, which does not exist yet
  (TaskSpec ticket 28 is closed as out of scope); `none` = no overlap.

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

**Nineteen chapters**: 9 drafted in the source, 10 planned. The source planned 18 chapters,
then silently 15, then drafted a different order again. This volume is now in reading order:
ids were reassigned once (section 10) rather than left to drift.

| What changed | Why |
|---|---|
| Source chapter 10 (boundaries, context, stakeholders) split into `V1.C08` and `V1.C09` | Drafted that way; the two topics need different models |
| Values moved into `V1.C09` | Values belong to who holds them, not to the objective list |
| Constraints moved into `V1.C10` | Drafted together; feasibility and trade-offs stay separate as `V1.C12` |
| Causality moved to `V1.C11` | Causal questions need extent and objectives first |
| New `V1.C07` (identity, time, revision, justification) | The source theory (versioned identity, valid time versus record time, branching, invalidation) fills two turns and has no chapter in either plan |
| New `V1.C14` (problem intake and enterprise discovery) | Was `V5.C14`. It is the only Volume V chapter that serves formulation, so it moves here and the rest of Volume V is parked (section 6) |
| New `V1.C18` (problem portfolios) | Cross-dossier representation had no home; the source treats one problem at a time |
| Verification and conformance dropped from Volume I | Absorbed by `V3.C07`, `V4.C06` and `V6.C04` |
| Open research questions dropped as a chapter | Each chapter keeps its own list; the series-wide one is `V6.C12` |
| "Integration with wider DPSE" merged into `V1.C19` | Same subject as the handoff |

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V1.C01 | Foundations and baseline concepts | Purpose, the central proposition (understand before solving), principles, normative conventions, what the series is and what its name means | Any method or engine detail | none | drafted-in-source (baseline document only, no standalone chapter) | determinism as process guarantee not truth; formulation is a hypothesis; evidence differs from assertion; uncertainty stays visible; system may challenge the frame; the series name, settled as DPSE | none |
| V1.C02 | The nature of problems | What a problem is: condition versus problem, relational definition, anatomy, taxonomy of situations, well-structured to wicked, problem systems, discovery versus definition versus solving, premature closure, ownership | Representation (`V1.C03`), method choice (Volume II) | V1.C01 | drafted-in-source | six-dimension situation model; eight situation types (multi-label); ten structure dimensions; mess and problem hierarchy; closure outcomes; roles that may differ | TS-08 (hierarchy) |
| V1.C03 | Problem representation theory | Why representation is selective and risky; layered representation; fidelity, adequacy, transformation; multiple models; representation change; failure modes | Concrete type catalogue (`V1.C04`), truth model (`V1.C05`) | V1.C02 | drafted-in-source | five representation layers; meaning versus truth axes; perspective record; transformation classes; eight fidelity and ten adequacy dimensions; ten failure modes; seven logical capabilities; deterministic versus probabilistic duty table | TS-H7 |
| V1.C04 | Semantic ontology | The typed objects and relations of a problem: utterance, proposition, claim, observation, goal, requirement, constraint, proposed solution, intervention, decision, perspective | Epistemic assessment (`V1.C05`), lifecycle and time (`V1.C07`) | V1.C03 | drafted-in-source | five independent dimensions (type, epistemic status, provenance, time, authority); entity catalogue; relation catalogue; qualifiers; extensibility; open-world rule; solution-direction audit | TS-H1 |
| V1.C05 | Epistemology, evidence and uncertainty | How the engine knows: evidence model, quality, provenance, seven uncertainty kinds, conflicts, falsification, sufficiency, value of information, epistemic limits | Specific investigation methods (Volume II), assumption handling (`V1.C06`) | V1.C04 | drafted-in-source | evidence classes; acquisition record; verification versus validation; competing evidence; seven sufficiency states; assessment lifecycle; limitations ledger; humility outputs; reassess-not-falsify rule | TS-H2 |
| V1.C06 | Assumptions, hypotheses and unknowns | Typed records and lifecycle for assumptions, hypotheses and unknowns, discovery, dependency propagation, criticality, stress testing, expiry, the assumption and unknowns ledger | Truth assessment (`V1.C05`), solution search | V1.C04, V1.C05 | drafted-in-source | twelve-state assumption lifecycle; assumption laundering; unknown categories; criticality dimensions; ownership and expiry; failure modes | TS-H6 |
| V1.C07 | Identity, time, revision and justification | Stable identity rules; valid time versus record time; append-only revision; justification as support sets; invalidation and bounded propagation; branching and reconciliation | Domain content of objects (`V1.C04`), solving | V1.C04, V1.C05, V1.C06 | planned | proposition identity (no sentence hashes); six temporal attributes; relation validity; support sets (and within, or across); eight propagation rules; change-impact algorithm; inquiry branches and reconciliation; lifecycle versus epistemic versus authorization state machines | TS-H3, TS-08 |
| V1.C08 | Extent, system edge and context | Situation versus system versus problem versus scope; the kinds of extent; control, influence and observability; decision-sensitive extent; the extent ledger; adequacy | Who the stakeholders are (`V1.C09`) | V1.C02, V1.C04, V1.C06 | drafted-in-source | system of interest; problem, scope, context, analytical, temporal, operational extent; boundary critique; problem system; system of systems | TS-02 (write and read scope) |
| V1.C09 | Stakeholders, perspectives, values and authority | Who is affected or decides; perspectives kept in original words; authority versus power versus legitimacy; disagreement types; consultation, consent, approval, representation | Objective structure (`V1.C10`) | V1.C04, V1.C08 | drafted-in-source | interest, value, power, accountability; nine disagreement types; non-compensable constraint; representation gap; user is authority on values | TS-H4 |
| V1.C10 | Objectives, requirements, constraints and success criteria | Means and ends; goal to acceptance criterion; requirement taxonomy; hard and soft constraints; requirement baseline; waivers; verification versus validation versus acceptance | Feasibility testing and trade-offs (`V1.C12`) | V1.C04, V1.C09 | drafted-in-source | non-goal, prohibition, derived requirement, metric misalignment, Pareto language, requirement baseline | TS-H1, TS-H2, TS-04 (open) |
| V1.C11 | Causality, dependencies and contradictions | Causal models with a status per link, dependency types, contradiction taxonomy and its resolution classes | Causal analysis methods (`V2.C06`), assumption propagation (`V1.C06`) | V1.C07, V1.C08, V1.C10 | planned | symptom versus cause; correlation versus causation; seven contradiction kinds; five resolution classes; assumption graph | none |
| V1.C12 | Feasibility and trade-offs | Admissibility against hard constraints, feasibility evidence, trade-off dimensions as representation, hidden costs surfaced at formulation time | Search and optimisation (Volume II) | V1.C10, V1.C11 | planned | feasible-set definition; trade-off dimensions; non-compensable limits; frontier language | TS-09 (open) |
| V1.C13 | Discovery, diagnosis and reframing | Problem finding versus framing versus formulation; five user states; seven ways the request may be wrong; reframing operations; keeping the original statement | Gap handling (`V1.C15`), intake of signals (`V1.C14`) | V1.C02, V1.C09, V1.C11 | planned | problem frame analysis; root-cause, objective, mechanism, extent and opportunity reframes; solution presented as problem; alternatives recorded not overwritten | TS-H1 |
| V1.C14 | Problem intake and enterprise discovery | How a candidate problem arrives: a request, or a signal an organisation detects (anomaly, process deviation, customer complaint, audit finding); a signal is not proof of a problem; the rule that the operational graph and the problem-knowledge graph never merge | The systems that produce the signals (parked Volume V material); formulation itself | V1.C13 | planned | enterprise-discovered problems enter the formulation engine; DPSE and factory interface; two graphs never merged | none |
| V1.C15 | Maturity, readiness and clarification | Readiness as a list of conditions per next operation; maturity model; gap ledger (blocking, material, optional); question selection; stopping | The engine that runs it (`V1.C16`) | V1.C05, V1.C06, V1.C13 | planned | six maturity states; readiness outcomes blocked, conditional, ready; gap priority and its replacement by value of information; question budget; sufficiency versus authority | TS-H8, TS-02 (human needs) |
| V1.C16 | The formulation engine | The processing steps from raw request to candidate formulations; decomposition, verification, clarification loop; autonomy line; what a model may propose versus what the deterministic layer records | Dossier format (`V1.C17`) | V1.C03 to V1.C15 | planned | ten processing steps; layers 0 to 3; model proposes, engine registers; operation purity table; reproducibility of decomposition (research ticket 03) | TS-11 (open), TS-H7 |
| V1.C17 | The problem dossier | Structure, versioning and lifecycle of the versioned view over the representation; what it contains; human and machine forms; views for different readers | Handoff contract (`V1.C19`), many dossiers at once (`V1.C18`) | V1.C07, V1.C16 | planned | dossier contents; never overwritten; alternatives retained; conformance of a dossier | none |
| V1.C18 | Problem portfolios | How several live problems relate: shared assumptions across dossiers, duplicate and overlapping problems, dependency between problems, and what invalidating one assumption does to the others | **Ranking and sequencing problems against each other** (TaskSpec hierarchy and priority own that); solving | V1.C06, V1.C17 | planned | portfolio of many problems at once; shared assumptions between dossiers | TS-08, TS-17 (ranking stays there) |
| V1.C19 | Formulation-to-solving handoff | The contract between formulation and everything downstream, settled in [HANDOFF.md](HANDOFF.md): a parent TaskSpec plus a dossier pin, a blocking open-items register and an authorisation; what returns upstream | Solution methods | V1.C15, V1.C17 | planned | interface to solving; readiness verdict for the next operation; feedback to formulation when solving breaks an assumption | TS-11 (open), TS-08 |

---

## 3. Volume II: Reasoning and solution discovery

Sixteen chapters. The source gave method names (TRIZ, C-K, morphological analysis,
quality-diversity, Pareto, value of information) and a pipeline sketch, but no mechanism for any.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V2.C01 | Reasoning architecture | The engines (problem intelligence, solution discovery, validation and decision), the shared core, feedback loops between them; answer versus solution | Individual methods | V1.C19 | planned | seven-stage lifecycle replaced by engines and loops; generate versus prove versus decide separation; independent evaluator; reduce uncertainty rather than find "the best" | none |
| V2.C02 | Solution-space representation | Candidates, design variables, lineage, the candidate record, the archive of candidates and why each was kept | Search procedures | V1.C04, V2.C01 | planned | candidate record; exploration operators; assumptions carried per candidate | none |
| V2.C03 | Problem regimes and method applicability | Classifying a problem or sub-problem by its dominant regime; why classification informs but never fixes method | The methods themselves | V1.C02, V2.C01 | planned | complexity regimes; structure dimensions to solver family; regime may differ per sub-problem | none |
| V2.C04 | Methodology objects and registry | A method as an executable object: purpose, preconditions, steps, outputs, when not to use, cost; the registry | Choosing among methods (`V2.C05`) | V2.C03, V3.C04 | planned | methodology spec fields; three automation levels; methodology taxonomy; methodology evaluation metrics | none |
| V2.C05 | Methodology selection, composition and switching | Choosing, ordering, composing and abandoning methods using applicability and expected information gain | Individual methods | V2.C04, V2.C14 | planned | methodology intelligence layer; composition as search over a graph of methods; diminishing returns | none |
| V2.C06 | Decomposition and causal analysis methods | First-principles questioning, issue trees with completeness checks, bottleneck-first analysis, root-cause methods, function analysis | Causal representation (`V1.C11`) | V1.C11, V2.C04 | planned | facts versus assumptions disguised as facts; MECE; constraint-focused improvement steps; 5 whys, fishbone, fault trees, causal graphs, interventions; reasoning modes (abduction, deduction, induction) | none |
| V2.C07 | Contradiction-driven invention | Naming a contradiction, resolving it by separation or principle, ideal outcome thinking; generator not oracle | Concept expansion (`V2.C08`) | V1.C11, V2.C04 | planned | TRIZ toolkit; OTSM and related contradiction schemes; detect the contradiction before invoking a principle | none |
| V2.C08 | Concept expansion and knowledge-concept search | Alternating between what is known and what is conceivable to open new solution families | Enumeration (`V2.C09`) | V2.C02, V2.C04 | planned | C-K theory two spaces; expansion operators; research status flagged P1 | none |
| V2.C09 | Design-space enumeration and consistency | Parameter grids, pairwise consistency pruning, how the space is kept tractable | Evolutionary search (`V2.C10`) | V2.C02 | planned | morphological analysis; cross-consistency assessment; constraint solvers as pruning checks; method limits | none |
| V2.C10 | Quality-diversity and evolutionary search | Archives of diverse elites, novelty search, generate-execute-evaluate-evolve loops with an external evaluator | Choosing the objective | V2.C02, V2.C09 | planned | MAP-Elites style archives; novelty types; evaluator plugins; evolving program patterns; why the evaluator must be outside the generator | none |
| V2.C11 | Constraint solving, planning and optimisation | Choosing a solver family from problem structure; formal models; feasibility screens | Multi-objective choice (`V2.C12`) | V1.C12, V2.C03 | planned | CSP, COP, SAT/SMT, LP/IP, classical planning; solver backends table; evaluator mapping; blueprint-then-model | none |
| V2.C12 | Multi-objective trade-offs | The frontier instead of one score; ranking aids as views over the frontier; hidden-cost discovery; lifetime cost; trade-off dimensions | Robustness (`V2.C13`) | V1.C10, V2.C11 | planned | Pareto optimality; decision-analysis ranking methods as views; thirteen trade-off dimensions; hidden-cost passes; weighted-sum false precision | TS-17 (no ordinal arithmetic applies here too) |
| V2.C13 | Robustness, regret and sensitivity | Deciding under uncertainty: regret, slack, reversibility, sensitivity, scenarios, estimation when tests are impossible | Value of information (`V2.C14`) | V1.C05, V2.C12 | planned | minimax regret; info-gap; slack and reversibility; sensitivity questions; scenario and Monte Carlo; Fermi ranges | none |
| V2.C14 | Value of information and metareasoning | When to investigate, test or stop; the cost of thinking; ordering questions and experiments | Evidence quality (`V1.C05`) | V1.C05, V1.C15 | planned | expected value of information; metareasoning; question selection from gaps; stopping rules; uncertainty-reduction progression | TS-H8 |
| V2.C15 | Validation and decision intelligence | Evidence generation and the verification ladder, adversarial review, judge calibration, decision records | Execution mechanics (Volume III) | V1.C05, V2.C12, V2.C13 | planned | testing ladder (property, metamorphic, differential, mutation, fault injection, formal); experimental design; pre-mortem and failure-mode analysis; judge protocol (pairwise, rubric, order swap); decision record linked to its inputs | TS-04 (open), TS-H2 |
| V2.C16 | Closed-loop refinement and reasoning primitives | Counterexample-driven refinement, return of findings to formulation, and the small set of reasoning primitives the rest is built from | Method details | V1.C07, V2.C15 | planned | counterexample loop; findings that invalidate assumptions; twelve reasoning primitives (a hypothesis, not claimed minimal) | none |

---

## 4. Volume III: Executable process and its evidence

**Eleven chapters.** The cut against Volume IV: **Volume III is the thing executed and the
evidence it leaves; Volume IV is the actors that execute it and how they earn trust.** Four
chapters are pointer chapters. Note that most TaskSpec tickets cited here are still open, so
"TaskSpec already builds it" is a plan, not a fact.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V3.C01 | Work as state change | State, events, activities, rules, resources, outcomes; seven concepts not to confuse (specification, workflow, policy, capability instruction, executor harness, engine, factory) | Mechanisms | V1.C01 | planned | work decomposition; plant and nervous-system analogies kept as non-normative sidebars; "model removed" test | none |
| V3.C02 | Specification-driven work | Intent to specification to plan to units to convergence, for any kind of work; what a specification does and does not guarantee | Contract schema (TaskSpec) | V3.C01 | planned | specification-driven practice generalised beyond code; constitution as top-level rules; stated limits | TS-08, TS-30 |
| V3.C03 | The determinism contract | What "deterministic" can mean: control reproducible from recorded input, state and rule versions, never identical model output; one defined sense only | Mechanisms (later chapters) | V1.C01, V3.C01 | planned | three senses of the word in the source collapsed to one; control plane table; limits of determinism | TS-03 (open), TS-H7 — pointer |
| V3.C04 | Execution blueprints, process, decision and case models | Turning a method into a runnable process: steps, inputs, outputs, ordering, branching; definition versus instance; prescribed versus adaptive work; decision tables; orchestration versus choreography; durable execution | Method content (Volume II), engines as products | V3.C03 | planned | blueprint-first approach; step types; process, decision and case notations; instance contract; determinism of routing from event history | TS-02 (open step arm) |
| V3.C05 | State machines and artifact contracts | Typed artifacts, one state vocabulary per artifact kind with explicit transitions | Domain content | V3.C03 | planned | six unmapped status vocabularies unified; transition contract and rules; lifecycle versus epistemic versus authorization kept apart | none (TaskSpec task state is not specified anywhere yet) |
| V3.C06 | Where models may act | Where a model may propose, where only a deterministic layer may register or authorise; input and output contracts | Executor classes (`V4.C03`) | V1.C16, V3.C03 | planned | LLM proposes, engine registers; autonomy line; structured output; retry on invalid proposal | TS-H7 |
| V3.C07 | Checkers, validators and fixtures | The catalogue of deterministic checks; every normative statement compiles to schema, checker and fixtures or is demoted to rationale | Experiment design (`V4.C07`) | V3.C05, V6.C02 | planned | mechanism-first rule; conformance test inventory; fixture format | TS-13 (open), TS-04 (open), TS-06, TS-07 — pointer |
| V3.C08 | Execution records, provenance and reproducibility | What is recorded per attempt, how an attempt is replayed, provenance chain of results | Business audit (`V6.C08`) | V3.C03, V3.C05 | planned | reproducible control record; run manifest; provenance model; derived never overwrites source | TS-01 (Run), TS-02, TS-16 |
| V3.C09 | Failure handling and recovery | Typed stop reasons, retries, rollback, compensation, escalation | Long-running business compensation (parked `V5.C12`) | V3.C08 | planned | failure classes; partial completion; invalidation on failed assumption | TS-02 (stop reasons), TS-29 |
| V3.C10 | Budgets and resource accounting | Size, token, time and attempt budgets; accounting per attempt; tokens not money | Business economics (parked `V5.C11`) | V3.C08 | planned | cost caps; diminishing returns; estimation by reference class | TS-05 (open), TS-08, TS-16 — pointer |
| V3.C11 | Human involvement in execution | Where people approve, answer or take over; what a person needs to see | Enterprise approvals (parked `V5.C07`) | V1.C15, V3.C05 | planned | human needs, approval points, autonomy ladder at the execution level | TS-02 (human needs) |

---

## 5. Volume IV: Executors, evaluation and improvement

**Ten chapters.** The actors that do the work, the evidence that judges them, and the loop that
improves them. Evaluation (`V4.C06`, `V4.C07`) sits here because trust and improvement are its
only consumers. The "factory" is any system that turns intents into verified work through mixed
human, script and model executors; software production is one instance.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V4.C01 | Capability packages | Packaged procedural knowledge plus scripts, schemas, policy pointers, tests, owner, version, promotion state | Runtime | V3.C01 | planned | progressive disclosure; package model; instruction-to-enforcement table; independent versioning | none |
| V4.C02 | Executor harness | Context assembly, tool mediation, session record; the harness owns no business state; harness versus evaluation harness | Registry (`V4.C03`) | V4.C01 | planned | agent loop; safety interlocks; session record | TS-26 (open, adjacent) |
| V4.C03 | Executor classes and capability registry | Human, script, service, model executors; routing; execution gateway; output contract | Trust levels (`V4.C08`) | V4.C02 | planned | executor classes; registry fields; gateway; output contract | none |
| V4.C04 | Control plane and execution plane | Eligibility, readiness, version selection, dispatch versus performing; engine, instance, process levels; always-on factory with on-demand executors | Integration (parked Volume V) | V3.C04, V4.C03 | planned | five planes; scheduling; "24 hours does not mean 24-hour executors" | none |
| V4.C05 | Delegation and multi-executor coordination | Splitting work among executors, handing context over, merging results, conflicts between executors | Registry (`V4.C03`) | V4.C03, V4.C04 | planned | decomposition of work units, handoff records | TS-11 (open), TS-08 |
| V4.C06 | Evaluation harnesses and oracles | Test scenarios with inputs and expected outputs, oracle design, held-out sets, judge use | Statistics (`V4.C07`) | V2.C15, V3.C07 | planned | evaluation harness versus executor harness; oracles missing in the source; scenario suites per work kind | TS-22 (open), TS-23 (open) |
| V4.C07 | Experiments and benchmarking | Pre-registered arms, baselines, power, replication; benchmarking methods and capabilities | Harness mechanics (`V4.C06`) | V4.C06 | planned | methodology effectiveness questions; promotion statistics caution; causal caution | TS-21, TS-24 — pointer |
| V4.C08 | Trust and promotion | Per-capability trust, dimensions, tiers, safety rule, shadow, canary, rollback | Evaluation statistics (`V4.C07`) | V4.C01, V4.C07 | planned | contextual trust (never one global score); tiers 0 to 5; trust attaches to package versions; targeted re-evaluation | none |
| V4.C09 | The improvement loop | Candidates, evaluation stages, learning from outcomes, seven improvement types | Business metrics (parked `V5.C09`) | V4.C07, V4.C08 | planned | improvement objects; promotion path; learning from failed attempts | TS-21, TS-24, TS-25 (open) |
| V4.C10 | Intake, routing and work classes | Receiving requests across kinds of work, classifying, routing to a playbook or process, same engine across departments | Enterprise integrations (parked Volume V) | V3.C04, V4.C03 | planned | six department flows; routing; planned versus unplanned versus routine versus urgent | WI — **candidate for transfer** (see section 6) |

---

## 6. Volume V: parked, pending a home

Volume V was fourteen chapters of enterprise factory architecture. A chapter belongs in DPSE
only if its contract takes or produces a problem-formulation object (a claim, assumption, gap,
dossier, formulation), or is needed to formulate or solve a problem. On that test:

- `V5.C14` (enterprise problem discovery) is the only one that passes. It is now `V1.C14`.
- `V5.C06` (identity, authorisation, delegation) and `V5.C08` (business audit and provenance)
  are governance and security, and Volume VI already depended on both. They are now `V6.C05`
  and `V6.C08`.
- The remaining **eleven** chapters are how an organisation owns, moves, integrates, measures
  and keeps running its work records. They are parked below with their ids, scopes and
  coverage-check entries intact, so no concept is lost, and offered as the seed backlog when a
  work-intelligence map is charted.

**Two things to know before transferring them.** The work-intelligence map does not exist: the
TaskSpec ticket for it ([28](../taskspec/issues/28-work-intelligence-layer.md)) is closed as out
of scope and says to chart it fresh. And its stated scope there is tracker unification, capture
from mail and chat, work classes and budgets, which is narrower than this list: `V5.C04`,
`V5.C05`, `V5.C09`, `V5.C10` and `V5.C12` are not in it at all. Either that map's destination
widens to take them, or these become a third effort.

| Id | Title | Scope (one line) | Status | Candidate home |
|---|---|---|---|---|
| V5.C01 | The enterprise as a work system | Four system roles (record, work, execution, insight); the factory sits above and between existing systems; what not to build | parked | work-intelligence |
| V5.C02 | Enterprise context and canonical identity | Shared entity pointers, identity map across systems, bounded contexts, data products | parked | work-intelligence; partly the reference layer (TS-27) |
| V5.C03 | Authoritative ownership and federation | Which system owns which fact; system of record as anchor not master; federated domain ownership | parked | work-intelligence |
| V5.C04 | Integration plane and connectors | Connector contract, three integration paths, no direct writes into foreign stores, no point-to-point mesh | parked | work-intelligence (outside ticket 28's stated scope) |
| V5.C05 | Commands, events and delivery | Commands versus events, event envelope, deduplication, ordering, atomic change-and-event publication, change capture, replay | parked | work-intelligence (outside ticket 28's stated scope) |
| V5.C07 | Human work, approvals and interfaces | Where people do and approve work; human authority; employee-facing views | parked | work-intelligence (`V3.C11` keeps execution-level handoffs) |
| V5.C09 | Data platform, metrics and analytics | Data environments, metric catalogue with one definition per metric, three analytics classes | parked | work-intelligence (outside ticket 28's stated scope) |
| V5.C10 | Process intelligence | Discovering real processes from event logs, conformance, performance, improvement hypotheses | parked | work-intelligence (feeds `V1.C14`) |
| V5.C11 | Economic observability and business value | Output versus outcome, cost attribution, unit economics, guardrails | parked | work-intelligence; **conflicts with TaskSpec 17 and 08 (tokens, never money)** and must be settled there |
| V5.C12 | Continuous operation and reliability | Failure classes, long-running business actions and compensation, availability, what "real time" means, no global consistency | parked | work-intelligence (outside ticket 28's stated scope) |
| V5.C13 | Representative process threads | Worked threads across unlike work: change delivery, incident response, lead to revenue, procure to pay, equipment request, analytical investigation | parked | work-intelligence; the three-unlike-kinds example rule is enforced per chapter by ticket 06, so DPSE needs no such chapter |

`V4.C10` (intake, routing and work classes) is the one chapter still in an active volume whose
subject is work-intelligence. It is left in Volume IV, flagged, rather than transferred without
a decision.

---

## 7. Volume VI: Conformance, security and operational governance

**Twelve chapters**, including the two that moved here from Volume V.

| Id | Title | Scope (one line) | Excludes | Depends on | Status | Source concepts absorbed | Overlap |
|---|---|---|---|---|---|---|---|
| V6.C01 | Conformance model and profiles | Claims, profile levels, what a conformance statement must contain, no external certification | Tests (`V6.C04`) | all volumes | planned | profile ladder EF-0 to EF-4; principle list; core acceptance tests | TS-13 (open, validator) |
| V6.C02 | Requirement language and the series ledger | MUST and MUST NOT only; permanent requirement ids with no collisions; change classes (additive, refinement, deprecation, semantic, breaking) | Domain rules | none | planned | id collisions in source; change classes; revision recording; drafted does not mean complete | TS-07, TS-29, TS-H5 |
| V6.C03 | Contract schemas and wire formats | Consolidated machine-readable contracts and versioning | Prose rationale | V3.C05, V6.C02 | planned | process, event, work and evaluation contracts; schema compatibility | TS-06 |
| V6.C04 | Verification of the specification | Traceability from requirement to checker to fixture; five-work-kind scenario suite; adversarial tests | Product testing | V3.C07, V4.C06 | planned | conformance tests per chapter; acceptance scenarios; competency questions | TS-04 (open), TS-24 |
| V6.C05 | Identity, authorisation and delegation | Human, service and executor identities; authentication versus authorisation versus approval; attribute-based rules; on-behalf-of delegation; separation of duties | AI-specific threats (`V6.C06`); ownership of facts across systems (parked `V5.C03`) | V4.C03 | planned | three identity classes; scoped delegation; notification is not approval | none (TaskSpec Boundary covers only task-scoped permission) |
| V6.C06 | Security profiles | Threat model, least privilege, secrets, executor-specific threats (injection, tool abuse, leakage, memory poisoning) | Identity design (`V6.C05`) | V4.C02, V6.C05 | planned | AI-specific security; data classification of problem content | none |
| V6.C07 | Governance, risk and policy | Policy lifecycle, mandatory obligations versus ranked work, accountability, alignment with external management frameworks | Audit mechanics (`V6.C08`) | V6.C02, V6.C05 | planned | governance alignment; mandatory flag separate from tier | TS-H4, TS-09 (open) |
| V6.C08 | Business audit, provenance and observability | Audit (what happened and under whose authority) versus telemetry (how software behaved); correlation; retention and integrity | Execution records (`V3.C08`); event delivery (parked `V5.C05`) | V6.C05 | planned | business audit record; provenance; integrity and retention | none |
| V6.C09 | Audit and evidence requirements | What evidence conformance and governance claims need; retention; tamper evidence | Audit record format (`V6.C08`) | V6.C08 | planned | evidence of conformance; integrity | none |
| V6.C10 | Operational requirements | Availability, recovery, runbooks, 24-hour controls | Reliability design (parked `V5.C12`) | V3.C09 | planned | operating model controls | none |
| V6.C11 | Implementation profiles and adoption | Staged adoption, minimal vertical slice, tool categories, learning experiments | Product recommendations | V6.C01 | planned | eleven-stage adoption sequence; first vertical slice; seven learning experiments; reference-tool positioning kept as categories | none |
| V6.C12 | Limitations, open questions and series review | Claims not made; consolidated open questions; volume-level review for omissions and overlaps | New design | all | planned | limitations; per-chapter open lists; coverage tracking | none |

---

## 8. Totals

| Volume | Chapters | Source estimate | Drafted-in-source |
|---|---|---|---|
| I | 19 | 15 | 9 |
| II | 16 | 14 to 18 | 0 |
| III | 11 | 12 to 16 (below range) | 0 |
| IV | 10 | 12 to 16 (below range) | 0 |
| V | 0 active, 11 parked | 14 to 18 | 0 |
| VI | 12 | 10 to 14 | 0 |
| **Total** | **68 active**, 11 parked | 77 to 97 | **9** |

III and IV fall below the source range on purpose: six of their chapters are pointer chapters
or stubs whose substance belongs to TaskSpec or to work-intelligence. The series is below the
source's total because Volume V's eleven parked chapters were never DPSE.

---

## 9. Coverage check

Every major source concept and the chapter that absorbs it. Concepts are in our own words.

| Source concept | Home |
|---|---|
| Request is not the problem; need, outcome, symptom, diagnosis, intervention kept apart | `V1.C04`, `V1.C13` |
| Five independent dimensions (type, epistemic status, provenance, time, authority) | `V1.C04`, `V1.C07` |
| Proposition is immutable; assertion, assumption, hypothesis, conclusion are roles | `V1.C04`, `V1.C06` |
| Append-only revision; failed assumption means reassess dependents, never delete | `V1.C06`, `V1.C07` |
| Model proposes, deterministic layer registers, model never authorises | `V1.C16`, `V3.C06` |
| Verification versus validation versus acceptance | `V1.C05`, `V1.C10`, `V2.C15` |
| Gap ledger ranked by decision impact; fewest high-value questions | `V1.C15`, `V2.C14` |
| Readiness is conditions per next operation, never one score | `V1.C15`, `V1.C19` |
| Original statement preserved; reframes stored as alternatives | `V1.C13`, `V1.C17` |
| Assumption laundering; assumption and unknowns ledger | `V1.C06` |
| Contradiction taxonomy and resolution classes | `V1.C11` |
| Extent kinds, control and influence, boundary critique | `V1.C08` |
| Stakeholders, disagreement types, authority versus power | `V1.C09` |
| Goal to acceptance criterion chain; hard and soft constraints; waivers | `V1.C10` |
| Bitemporal time, support sets, invalidation, branching and reconciliation | `V1.C07` |
| Problem maturity states; user states; seven ways the request may be wrong | `V1.C13`, `V1.C15` |
| Ten-step formulation processing; layers 0 to 3 | `V1.C16` |
| Problem dossier | `V1.C17` |
| Portfolio of many problems at once; shared assumptions between dossiers | `V1.C18` |
| Solution-direction audit | `V1.C04`, `V1.C13` |
| Enterprise-discovered problems; the two graphs never merged | `V1.C14` |
| Methodology as executable object; methodology intelligence layer | `V2.C04`, `V2.C05` |
| TRIZ and OTSM; C-K; morphological plus consistency; quality-diversity | `V2.C07`, `V2.C08`, `V2.C09`, `V2.C10` |
| Regime classification; first principles; bottleneck-first; causal analysis | `V2.C03`, `V2.C06` |
| Solver backends; planning; constraint solving | `V2.C11` |
| Pareto frontier; ranking methods as views; hidden costs | `V2.C12` |
| Regret, slack, reversibility, sensitivity | `V2.C13` |
| Value of information; metareasoning | `V2.C14` |
| Judge protocol; testing ladder; counterexample loop; reasoning primitives | `V2.C15`, `V2.C16` |
| Seven concepts not to confuse; work = state, events, activities, rules, resources, outcomes | `V3.C01` |
| Three senses of "deterministic"; control plane table | `V3.C03` |
| Execution blueprint; process, decision, case; orchestration versus choreography; durable execution | `V3.C04` |
| State machines; the six status vocabularies unified | `V3.C05` |
| Skills as packages; instruction-to-enforcement table | `V4.C01` |
| Harness versus evaluation harness; executor classes; registry; gateway | `V4.C02`, `V4.C03`, `V4.C06` |
| Control versus execution plane; engine, instance, process | `V4.C04` |
| Evaluation harness; oracles; methodology benchmarking | `V4.C06`, `V4.C07` |
| Per-capability trust; tiers; shadow, canary, rollback | `V4.C08` |
| Improvement loop and its seven types | `V4.C09` |
| Same engine across departments | `V4.C10` |
| System roles; ownership; canonical identity | `V1.C14` (the two-graph rule), `V5.C01` to `V5.C03` (parked) |
| Connectors; commands versus events; envelope; outbox and capture; reconciliation | `V5.C04`, `V5.C05` (parked) |
| Identity classes; delegation; approval is not notification | `V6.C05` |
| Human interfaces and enterprise approvals | `V3.C11`, `V5.C07` (parked) |
| Audit versus telemetry; business audit record | `V6.C08` |
| Metric catalogue; analytics classes; process mining | `V5.C09`, `V5.C10` (parked) |
| Output versus outcome; cost attribution; economic guardrails | `V5.C11` (parked, conflicts with TaskSpec 08) |
| Failure classes; sagas; real-time semantics | `V3.C09`, `V5.C12` (parked) |
| Process threads | `V5.C13` (parked) |
| Conformance profiles; constitution-style principle list; acceptance tests | `V6.C01`, `V6.C04` |
| Requirement-id collisions; change classes | `V6.C02` |
| Security and AI-specific threats; governance alignment | `V6.C06`, `V6.C07` |
| Adoption sequence; learning experiments; reference-tool positioning | `V6.C11` |
| Limitations; open questions; "drafted is not complete" rule | `V6.C12`, `V6.C02` |

**Concepts still without a clean home.**

| Concept | Problem | Proposal |
|---|---|---|
| Teaching analogies (plant, nervous system, signalling) | Illustrative, not normative | Non-normative sidebars in `V3.C01`; no chapter |
| _(none)_ | | |

Resolved since the draft: the problem portfolio (`V1.C18`), the series name (`V1.C01`, kept as
DPSE), the per-chapter example rule (a rule enforced by ticket 06, not a chapter), the
teaching analogies (non-normative sidebars in `V3.C01`), and capture instruments (ruled out of
scope by ticket 07; `V1.C14` keeps signal intake, the instruments go with the parked material).

---

## 10. Id changes in this revision

Ids are permanent from here. This is the one renumbering, recorded in full.

| Old | New | Note |
|---|---|---|
| V1.C07 | V1.C08 | Extent, system edge and context |
| V1.C08 | V1.C09 | Stakeholders, perspectives, values and authority |
| V1.C09 | V1.C10 | Objectives, requirements, constraints and success criteria |
| V1.C10 | V1.C07 | Identity, time, revision and justification: moved into reading order |
| V1.C14 | V1.C15 | Maturity, readiness and clarification |
| V1.C15 | V1.C16 | The formulation engine |
| V1.C16 | V1.C17 | The problem dossier |
| — | V1.C18 | New: problem portfolios |
| V1.C17 | V1.C19 | Formulation-to-solving handoff |
| V4.C01 | V3.C01 | Work as state change: framing for the process volume |
| V4.C02 | V3.C02 | Specification-driven work |
| V3.C01 | V3.C03 | The determinism contract |
| V3.C02 + V4.C03 | V3.C04 | Merged: blueprints and process, decision and case models were the same chapter twice |
| V3.C03 | V3.C05 | State machines and artifact contracts |
| V3.C04 | V3.C06 | Where models may act |
| V3.C05 | V3.C07 | Checkers, validators and fixtures |
| V3.C06 | V3.C08 | Execution records, provenance and reproducibility |
| V3.C07 | V4.C06 | Evaluation harnesses and oracles: moved beside its consumers |
| V3.C08 | V4.C07 | Experiments and benchmarking: moved with it |
| V3.C09, V3.C10, V3.C11 | unchanged | Failure handling, budgets, human involvement |
| V4.C04 | V4.C01 | Capability packages |
| V4.C05 | V4.C02 | Executor harness |
| V4.C06 | V4.C03 | Executor classes and capability registry |
| V4.C07 | V4.C04 | Control plane and execution plane |
| V4.C09 | V4.C05 | Delegation and multi-executor coordination |
| V4.C08 | unchanged | Trust and promotion |
| V4.C10 | V4.C09 | The improvement loop |
| V4.C11 | V4.C10 | Intake, routing and work classes |
| V5.C14 | V1.C14 | Problem intake and enterprise discovery |
| V5.C06 | V6.C05 | Identity, authorisation and delegation |
| V5.C08 | V6.C08 | Business audit, provenance and observability |
| V6.C05 to V6.C10 | V6.C06 to V6.C12 | Shifted by the two chapters that moved in |
| V5.C01 to C05, C07, C09 to C13 | unchanged | Parked with their ids (section 6) |

---

## 11. Decisions recorded on review (2026-12-22)

| # | Question | Decision |
|---|---|---|
| 1 | Numbering | Renumber into reading order, once, now (section 10). Ids permanent from here |
| 2 | Volume I size | Accept the larger volume: 19 chapters. The source's 15 was an estimate that had already drifted twice |
| 3 | Volumes III and IV | Different subjects, leaking at two seams. Rescoped and re-split: III is the thing executed and its evidence, IV is the actors and how they earn trust. Blueprints merged with process models; evaluation moved beside trust; the Overlap column corrected and every open TaskSpec ticket marked |
| 4 | Volume V | Rescoped and split. One chapter serves formulation (`V1.C14`), two are governance (`V6.C05`, `V6.C08`), eleven are parked as the seed backlog for a work-intelligence map that does not exist yet |
| 5 | Name | Keep DPSE. `V1.C01` states the expansion; the question is closed |
| 6 | Portfolio of problems | A Volume I chapter (`V1.C18`), representation only: shared assumptions, duplicates, dependencies between problems. Ranking and sequencing stay with TaskSpec hierarchy and priority |
| 7 | Chapter definition of done | [CHAPTER-DOD.md](CHAPTER-DOD.md), ticket 06. `reviewed` is the series' exit bar |
| 8 | Handoff to TaskSpec | [HANDOFF.md](HANDOFF.md), ticket 07. Capture instruments ruled out of scope |

**Still open, not blocking.** Whether `V4.C10` (intake, routing and work classes) transfers to
work-intelligence with the parked chapters.
