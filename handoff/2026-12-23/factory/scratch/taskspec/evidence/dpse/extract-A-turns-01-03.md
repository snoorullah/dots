# Extract A: DPSE conversation, turns 01-03

Private. Source: `turn-01.md`, `turn-02.md`, `turn-03.md` (read in full).
Source tags used throughout:

- `GPT-1` = ChatGPT turn 1 assistant (original DPSE proposal)
- `CL` = Claude answer pasted in turn 2 USER
- `DS` = DeepSeek answer pasted in turn 2 USER
- `GPT-2` = ChatGPT turn 2 assistant (analysis and merge of CL + DS)
- `GPT-3` = ChatGPT turn 3 assistant (PUFE; pivot of the slice)
- `U1/U2/U3` = the user's own message in each turn

User framing: U1 wants a deterministic, repeatable Agent + Code workflow that finds novel solutions within constraints, tests each, and presents "exact and actual trade-offs hidden into the solution" so the operator decides informed. U2 asks to compare the CL/DS answers and enhance DPSE. U3 (the pivot) says: step back, is the system even fed the right thing? Add a layer that parses natural-language input into information, facts (verifiable / non-verifiable), goals, gaps, user knowledge, better alternatives, implicit assumptions, and "deterministically create a starting map" for the engine.

---

## 1. Section map

### Turn 1 (GPT-1)
1. Opening claim: DPSE = Deterministic Problem-Solving Engine; "make the process deterministic, not necessarily the discovery of ideas"
2. Section 1: What we are building (12-point list; "answer vs solution")
3. Section 2: Seven stages (lifecycle)
4. Section 3: Disciplines
   - 3.1 Systems engineering
   - 3.2 First-principles reasoning
   - 3.3 TRIZ
   - 3.4 Morphological analysis
   - 3.5 Causal reasoning
   - 3.6 Operations research / optimization (incl. Pareto)
   - 3.7 Scientific method / experimental design
5. Section 4: Solution-generation engine (8 exploration operators; Pass A/B/C)
6. Section 5: Generating vs proving vs deciding (four engines)
7. Section 6: Determinism (control plane 6.1, state machine 6.2, limits 6.3)
8. Section 7: Trade-off engine (7.1 dimensions + LCC, 7.2 hidden-cost passes, 7.3 sensitivity)
9. Section 8: Verification engine (testing ladder, evidence records)
10. Section 9: Agent architecture (roles)
11. Section 10: Artifacts (traceability; 10.1 decision dossier)
12. Section 11: Worked example (reliability of distributed app, Stages A-E)
13. Section 12: Reasoning modes; uncertainty classification
14. Section 13: Research roadmap (six tracks; references)
15. Section 14: Four defining characteristics; methodology evaluation metrics
16. Section 15: Proposed starting point (methodology taxonomy; smallest set of reasoning primitives)

### Turn 2 USER (pasted)
- CL: "Deterministic problem-solving pipelines" - three ideas; methods by stage 1-7; agent/code split; LLM-judge reliability; where this breaks; next step
- DS: "Blueprint First, Model Second"; deterministic mechanics; creativity methodologies; DSE/MCDA/VOI; five-phase codified workflow

### Turn 2 ASSISTANT (GPT-2)
1. Three architectural perspectives (CL = search/discovery; DS = execution/formalization; DPSE = unified)
2. Section 1: Claude contributions: 1.1 MAP-Elites/QD (+SDEE), 1.2 Morphological + CCA, 1.3 Cynefin, 1.4 TOC, 1.5 minimax regret / slack / reversibility, 1.6 hidden-trade-off mechanisms (+ Pareto-neighbour correction), 1.7 LLM-as-judge caveats
3. Section 2: DeepSeek contributions: 2.1 Source Code Agent / Blueprint (+97.6% interpretation), 2.2 classical planning + CSP, 2.3 C-K theory, 2.4 COREX, 2.5 VOI
4. Section 3: Contribution inventory table
5. Section 4: Critical weaknesses (4.1-4.8)
6. Section 5: Synthesis, DPSE architecture v2 (three engines + core; 5.1 feedback architecture; 5.2 Methodology Intelligence Layer)
7. Section 6: Methodologies as executable objects (YAML; 6.1 three automation levels)
8. Section 7: FunSearch/AlphaEvolve pattern; evaluator plugins
9. Section 8: Priorities P0/P1/P2
10. Section 9: Five extra ideas (metareasoning, novelty types, counterexample-driven refinement, methodology composition as graph search, methodology effectiveness benchmarking)
11. Section 10: Fundamental reasoning primitives (12)
12. Section 11: Most important shift (reduce uncertainty, not find "best")
13. Section 12: Next research phase (Atlas, Reasoning and Search Theory, Execution and Composition Spec)

### Turn 3 (GPT-3, pivot)
1. PUFE introduced (Problem Understanding & Formulation Engine); seven user-misunderstanding cases
2. Section 1: Hidden types in natural language (Kubernetes example; semantic units)
3. Section 2: Semantic taxonomy (A-F; provenance; epistemic status)
4. Section 3: What the user knows/wants (five user states; 3.1 Problem Maturity Model)
5. Section 4: Implicit assumptions / gaps / framing: Problem Frame Analysis; 4.1 assumption graph; 4.2 contradictions
6. Section 5: Gap discovery (Gap Register; 5.1 prioritization; 5.2 questions from gaps)
7. Section 6: Is the user solving the right problem (reframing; 6.1 preserve original)
8. Section 7: PUFE processing architecture (10 steps; 7.1 decomposition; 7.2 verification; 7.3 clarification)
9. Section 8: Problem Dossier (structure 8.1; YAML 8.2)
10. Section 9: Problem Formulation Readiness Gate
11. Section 10: Autonomy boundary
12. Section 11: Deterministic formulation vs probabilistic interpretation
13. Section 12: Revised system boundary (Layer 0-3 + core)
14. Section 13: Next investigation (six areas; Questions A/B/C; first governing principle)

---

## 2. Defined terms

| Term | Source | Definition (quoted or close paraphrase) |
|---|---|---|
| DPSE | GPT-1 | Deterministic Problem-Solving Engine: "a disciplined method that can take an unfamiliar problem, understand its constraints, explore unconventional approaches, construct candidate solutions, prove what can be proved, expose what cannot be proved, and present the operator with a decision whose consequences are understood." Determinism is of the process (evaluation, evidence, decision), not of idea discovery. |
| Answer vs solution | GPT-1 | "An answer is a proposal. A solution is a proposal that has survived an appropriate level of validation against the problem's actual requirements." |
| Verification vs validation | GPT-1 | Verification: built it correctly against specs. Validation: built the correct solution for the actual problem. |
| Deterministic control plane | GPT-1 | Deterministic mechanisms wrapped around nondeterministic LLM reasoning (versioned problem def, state machine, typed artifacts, immutable evidence, pinned env, reproducible experiments, independent evaluators, pre-set decision rules, run manifest). |
| Discovery / Engineering / Evaluation / Decision engine | GPT-1 | Four separated roles: Discovery (creative, diversity/novelty), Engineering (analytical, feasibility/correctness), Evaluation (adversarial, find why a candidate fails), Decision (evidence-driven, make the decision transparent). |
| Evidence status ladder | GPT-1 | `UNKNOWN -> HYPOTHESIS -> SUPPORTED -> VERIFIED -> VALIDATED`; "precise definitions", not interchangeable confidence labels. (Never actually given definitions in the slice.) |
| Claim ladder | GPT-1 | Feasible / Tested / Verified / Validated / Best observed / Pareto-optimal / Globally optimal, each with what can legitimately be established (table in section 4). |
| Pareto dominated / frontier | GPT-1 | Dominated: another candidate at least as good on every objective and strictly better on one. Non-dominated set = Pareto frontier. |
| Decision boundaries | GPT-1 | Conditions under which A beats B, which assumptions flip the choice, what extra information would change the decision. |
| Decision dossier (GPT-1) | GPT-1 | Six-part final deliverable: problem understanding, solution-space exploration, validated candidates, comparative analysis, decision boundaries, operator decision. |
| Aleatory / epistemic / model uncertainty | GPT-1 | Inherent variability / insufficient knowledge / representation inadequacy. Drives response (experiments vs research vs new model). |
| Exploration passes A/B/C | GPT-1 | A conventional, B unconventional, C hybrid. |
| Constraint relaxation safeguard | GPT-1 | An operator can explore relaxing a constraint but "cannot silently remove that constraint"; result is reported "as conditional on a changed requirement". |
| Hard / soft / assumed | CL | Hard = laws of physics, law, budget ceilings. Soft = preferences with penalties. Assumed = "things everyone believes but nobody has checked"; "the assumed list is where out-of-the-box solutions come from." |
| Pareto trade-off (CL) | CL | "A trade-off is the difference between neighboring points on the frontier, and code can compute it." (Corrected by GPT-2 4/1.6.) |
| Trade-off card | CL | Per frontier solution: measured scores with uncertainty ranges; loss vs each neighbour; weight range where it wins; worst failure mode; reversibility; assumptions. |
| Source Code Agent / "Blueprint First, Model Second" | DS | Expert procedure codified into a source-code Execution Blueprint, run by a deterministic engine, LLM invoked only for bounded sub-tasks "never to decide the workflow's path". |
| Constraint-governed goal selection | DS | Select goals by elimination under constraints; an "identity layer" holds persistent constraints; admissibility over optimality. |
| Tradespace | DS | Set of Pareto-optimal or best-boundary compromises from design-space exploration. |
| VOI | DS / GPT-2 | Whether collecting more data is worth it. GPT-2 formalizes: `EU_current = max_a E[U(a,θ)]`; `EU_informed = E_Y[max_a E[U(a,θ)\|Y]]`; `EVSI = EU_informed - EU_current`; `NetVOI = EVSI - C_information - C_delay`. |
| C-K Theory | DS / GPT-2 | Concept space C (propositions about not-yet-established objects) and Knowledge space K (established knowledge); four operators C->K, K->C, C->C, K->K. "Traditional optimization selects among known solutions. Design reasoning can expand what counts as a possible solution." |
| COREX | DS / GPT-2 | OTSM-TRIZ contradiction reasoning plus the Six-Box Scheme (user-centred); GPT-2 calls it "Contradiction-Oriented Exploration" (expansion given by GPT-2, not DS). |
| SDEE | GPT-2 | Solution Diversity and Evolution Engine: archive, behavioral descriptors, novelty measures, performance measures, lineage, mutation/recombination, coverage, feasibility classification. |
| MIL | GPT-2 | Methodology Intelligence Layer: meta layer above the three engines; decides which methodologies apply, in what order, when to switch, effort allocation, what a method cannot establish. |
| Methodology Blueprint | GPT-2 | Explicit procedure spec: preconditions, required inputs, operations, decision gates, expected artifacts, failure conditions, exit conditions. |
| Deterministic Execution Engine | GPT-2 | Runs blueprint: state transitions, input validation, tool execution, constraint checks, evidence registration, retry/recovery rules. |
| Bounded Cognitive Operations | GPT-2 | LLM calls for hypothesis generation, concept creation, analogical mapping, research synthesis, adversarial critique. |
| Three automation levels | GPT-2 | L1 fully deterministic; L2 bounded cognitive (LLM under I/O contracts); L3 human or real-world empirical. |
| Three reproducibility guarantees | GPT-2 | Exact replay (recorded responses); deterministic re-execution (locked inputs/env); statistical reproducibility (distributions). |
| Normative vs knowledge status | GPT-2 | Normative: hard constraint / soft preference / objective / non-goal. Knowledge: verified fact / supported claim / assumption / unknown. Independent axes. |
| Four candidate classes | GPT-2 | Original-problem candidates; diagnostic counterfactual candidates; conditional candidates under changed requirements; feasible candidates. Counterfactuals never enter the admissible set without explicit operator change. |
| Solution / structural / problem-space novelty | GPT-2 | New mechanism; different architecture or combination; new way of defining the problem, boundaries or objectives. |
| Metareasoning / reasoning-budget controller | GPT-2 | Choose the next reasoning operation by expected reduction in decision uncertainty, expected quality improvement, cost, time, risk of acting blind, whether it could change the decision. |
| Methodology Atlas | GPT-2 | Deliverable A: detailed investigation of each methodology (mechanics, math foundations, applicability, prerequisites, limits, automation potential, relationships). |
| DPSE Reasoning and Search Theory | GPT-2 | Deliverable B: primitives, K/C expansion, problem-space exploration, QD search, evolution, evidence, uncertainty reduction, decision optimization. |
| DPSE Execution and Composition Specification | GPT-2 | Deliverable C: methodology contracts, blueprints, control plane, agent boundaries, candidate representation, evaluator interfaces, feedback loops, traceability. |
| PUFE | GPT-3 | Problem Understanding & Formulation Engine: "transform an unstructured human expression into a structured, evidence-aware, ambiguity-resolved, and sufficiently validated problem representation", and "challenge the original framing when there is reason to believe that a better problem exists." Primary question: "What should we actually be solving, and what do we need to know before we can responsibly solve it?" |
| Expression of intent vs actual problem representation | GPT-3 | "The user supplies an expression of intent. The system must discover the actual problem representation." |
| Provenance / epistemic status | GPT-3 | Two dimensions on nearly every extracted item: where it came from; how well established. "We must not confuse specificity with truth." |
| Problem Maturity Model | GPT-3 | Six states (section 4). Not necessarily linear. |
| Problem Frame Analysis | GPT-3 | Identify what must be true for the user's statements and proposed solutions to make sense: unverified assumptions, missing causal evidence, missing requirements, framing errors, alternative formulations. |
| Assumption graph | GPT-3 | Graph of statements/edges, each node/edge carrying a status (asserted, verified, inferred, hypothesized, disputed, unknown). |
| Gap Register | GPT-3 | Register of unknowns that matter, with 10 attributes (section 4). |
| Blocking / Material / Optional gap | GPT-3 | Must resolve / Should investigate / Can defer. |
| Problem Reframing and Opportunity Discovery | GPT-3 | Generate alternative interpretations of the request via five operations. |
| Problem Dossier (PD) | GPT-3 | "The authoritative, versioned representation of what DPSE currently understands"; "a collection of linked, typed artifacts", not a narrative. |
| Problem Formulation Readiness Gate | GPT-3 | Formal exit criteria for PUFE; outcomes Blocked / Conditional / Ready. |
| Layer 0..3 + core | GPT-3 | Layer 0 PUFE; Layer 1 Problem Intelligence; Layer 2 Solution Discovery; Layer 3 Validation and Decision Intelligence; cross-cutting Deterministic Execution Core. |

**Inconsistencies / double definitions to flag**

1. "Decision dossier" (GPT-1 section 10.1, a final output with six parts) vs "Problem Dossier" (GPT-3, an upstream input artifact) and "Decision Dossier" (GPT-2 flowchart node). Three dossiers, only two disambiguated. [inference: the naming collision is unresolved]
2. "Engine A/B/C" (GPT-2: Problem Intelligence, Solution Discovery, Decision Intelligence) vs GPT-1's four "engines" (Discovery, Engineering, Evaluation, Decision) vs GPT-3's "Layers 0-3". Three overlapping decompositions; GPT-3 renames Engine A to "Layer 1 Problem Intelligence" and splits Engine C only by naming. The GPT-1 Engineering/Evaluation separation is not carried into v2.
3. "Constraint" taxonomy: GPT-1 hard/soft; CL hard/soft/assumed (mutually exclusive in CL); GPT-2 corrects to two axes; GPT-3 section 2.1C lists hard/soft constraint, resource limitation, environmental constraint, dependency, scope boundary, invariant as "Type" (a third mix of kinds and normative status). In the YAML, `normative_type: hard` plus `epistemic_status: asserted` is used, matching GPT-2's two-axis rule. The "Type" table in GPT-3 contradicts the axis separation.
4. "Epistemic" statuses are defined three ways: GPT-1 ladder (UNKNOWN..VALIDATED), GPT-2 knowledge status (verified fact / supported claim / assumption / unknown), GPT-3 table D (verified knowledge, asserted, hypothesis, assumption, inference, unknown, disputed, unverifiable) plus claim-verification outcome (supported, contradicted, inconclusive, unverifiable, unknown) plus graph node status (asserted, verified, inferred, hypothesized, disputed, unknown). Four or five overlapping status vocabularies, no mapping given.
5. "Hard constraint" in the Problem Dossier YAML: `CON-001 "No additional DevOps hires"` is typed `hard` with `epistemic_status: asserted`; but GPT-3 section 10 says the system cannot decide "whether an unverified constraint can be relaxed". Consistent, but the user's stated 'I don't want to hire' is a preference by wording; classifying it `hard` already presupposes an interpretation (see weaknesses).
6. "Determinism": GPT-1 6.3 says deterministic ≠ globally optimal; CL says "Run it twice with the same manifest and you get the same result" (GPT-2 4.1 calls this too strong); GPT-3 section 11 says natural-language interpretation is probabilistic. Three levels of claim in one conversation (see section 10).
7. "Candidate-state" words: `proposed`, `feasible`, `tested`, `validated` appear in GPT-1 (state rules) and in the YAML `status: proposed`; no complete state enum.

---

## 3. Normative statements

Ids: `T<turn>-N<seq>`. Sourced from the assistant text of that turn unless tagged.
Verbatim where quoted; otherwise "paraphrase". The conversation uses "must/cannot/should" informally; no RFC 2119 convention.

### Turn 1 (GPT-1)

- T1-N1 "Make the process deterministic, not necessarily the discovery of ideas. Allow creativity in generating solutions, but make the evaluation, verification, evidence collection, and decision process controlled, repeatable, and auditable."
- T1-N2 "the system must not confuse producing an answer with solving a problem."
- T1-N3 Stages "should be distinct because they have different objectives, different reasoning methods, different tools, and different definitions of success."
- T1-N4 "Having the same agent perform both [generation and verification] without independent checks creates an obvious conflict of interest." (rule: generator not sole validator)
- T1-N5 "An agent should never silently upgrade an assumption into a fact." (classify: observed facts, correlations, suspected causes, experimentally supported causes, proven-in-model relationships)
- T1-N6 "Constraints are not objectives." Hard constraints and optimisation preferences are separate.
- T1-N7 "A solution should not simply be tested under the conditions it was designed to handle. We should actively seek conditions under which it fails."
- T1-N8 "An operator can explore relaxing a constraint, but it cannot silently remove that constraint from the solution requirements. It must report the resulting alternative as conditional on a changed requirement."
- T1-N9 Three exploration passes A, B, C are "imposed" to avoid solution-space bias.
- T1-N10 "We must not let the same reasoning mechanism control all three activities" (generating, proving, deciding).
- T1-N11 "A discovery agent should be rewarded for generating useful alternatives, not for defending its original suggestion. An evaluation agent should be rewarded for finding defects... the decision engine should not be allowed to invent evidence."
- T1-N12 "We should not build an architecture that depends on [LLM] responses being identical." Need deterministic control plane.
- T1-N13 "An LLM's output should be treated as a proposal, never as an authoritative state transition."
- T1-N14 "The agent cannot simply announce that its candidate is validated." Orchestrator validates structure, assigns next stage.
- T1-N15 Transition rules: (a) "A candidate cannot enter engineering until it has a formal solution specification." (b) "cannot be labelled feasible until hard constraints have been checked." (c) "cannot be labelled validated without appropriate evidence." (d) "cannot be labelled optimal unless the optimization model and search procedure support that claim." (e) "An unknown or untested property must remain unknown or untested."
- T1-N16 Evidence statuses "must have precise definitions. They should not be interchangeable labels used by agents to express confidence."
- T1-N17 "A deterministic workflow cannot guarantee the discovery of the globally best answer to every open-ended problem." Preserve the distinctions in the claim ladder.
- T1-N18 Trade-offs: "We should instead produce a structured consequence model for every candidate." Preserve assumptions of modelled estimates: "These are modeled estimates... We must preserve their assumptions."
- T1-N19 "We should systematically perturb the inputs and observe whether the ranking changes." (sensitivity)
- T1-N20 "The workflow should never infer that passing one class of tests establishes every other property." Every meaningful claim has an evidence record incl. limitations.
- T1-N21 Two enforced architectural principles: separation of responsibilities (generator not sole validator) and artifact-driven communication ("structured work products rather than... entire conversational histories").
- T1-N22 "It must not artificially declare a winner simply because the workflow expects one." (Stage E)
- T1-N23 Doing the same exploration "without independent checks" invalid; "A candidate cannot certify its own correctness" (control-plane table, Independent evaluators).
- T1-N24 Decision rules: "Candidate selection criteria are established before evaluation."
- T1-N25 "An operator should be able to navigate backwards from a recommendation to the exact requirement, implementation, experiment, and evidence." (traceability graph, ID chain `REQ-012 -> SOL-004 -> TEST-108 -> EVID-021 -> DEC-003`)
- T1-N26 "I would not immediately jump into implementing a multi-agent orchestration framework"; methodology must be expressible "independently of any particular LLM, agent framework, programming language".
- T1-N27 "A methodology that produces many creative ideas but consistently misses important constraints is not a good methodology... an evaluation process that rejects every unconventional approach is not doing its job." (methodology evaluation)

### Turn 2 (CL paste)

- T2-CL-N1 "Make the process deterministic, not the output." Stage order fixed; every stage a typed artifact; prompts versioned; fixed seeds; calls cached by content hash; "Code decides every gate"; run manifest records every input.
- T2-CL-N2 "Run it twice with the same manifest and you get the same result."
- T2-CL-N3 "Hard-constraint checks are plain code... The LLM's opinion on feasibility doesn't count here."
- T2-CL-N4 "A solution that is 'novel' only in wording is a duplicate."
- T2-CL-N5 "Fermi decomposition with explicit ranges, never single numbers, so uncertainty flows through to the end."
- T2-CL-N6 Red-team agent "sees only the solution, not the generator's reasoning, so it isn't anchored by it."
- T2-CL-N7 "Avoid weighted-sum scoring as the final answer"; use MCDA (TOPSIS, AHP, Pugh) "only as views over the frontier, never as the decision."
- T2-CL-N8 LLM judgment reliability: pairwise not absolute 1-10; anchored rubrics; 3-5 judgments with A/B order swapped, majority vote; "Never let a model judge its own output"; strip style before judging; record agreement ("low agreement means the criterion is badly defined").
- T2-CL-N9 "Carry ranges through every calculation." (false precision rule)
- T2-CL-N10 "Spend disproportionate effort" on stage 1: "The frame is the ceiling."
- T2-CL-N11 "Rotate the evaluators and keep a holdout check the generators never see." (Goodhart)
- T2-CL-N12 "The validation stage has to be just as strict for strange ideas as for familiar ones."
- T2-CL-N13 Picking the winner "is the operator's job."
- T2-CL-N14 Ask the operator before generating: "What would make you reject a solution that meets every stated requirement?" The answers become extra objectives.

### Turn 2 (DS paste)

- T2-DS-N1 LLM "never to decide the workflow's path."
- T2-DS-N2 Hard vs soft distinction "prevents a solver from 'quietly' treating a hard requirement as just another weighted preference."
- T2-DS-N3 "Candidates are eliminated if they violate any constraint" (constraint-governed reduction; admissibility over optimality).
- T2-DS-N4 Phase 3: hard-constraint violation -> eliminate; otherwise score on soft constraints/goals.
- T2-DS-N5 Phase 5 report must include exact performance, explicit trade-offs, hidden costs/risks tied to assumptions with VOI probabilities, novelty rationale (the TRIZ/C-K concept).

### Turn 2 (GPT-2)

- T2-N1 "Where a candidate can be translated into an executable representation, prefer executable evaluation over language-model judgment."
- T2-N2 "The evaluator is external to the generator... The LLM does not decide whether its invention is mathematically correct or computationally superior."
- T2-N3 "Our architecture should support evaluator plugins rather than one generic evaluation agent." Validation cannot be generic.
- T2-N4 "Every important technical solution should be examined both as a system of mechanisms and as an intervention in its operating environment."
- T2-N5 "No counterfactual solution should enter the final admissible set unless the operator explicitly changes the requirement."
- T2-N6 Hard/soft (normative) and assumed (epistemic) "should be separate dimensions."
- T2-N7 "We should classify at the level of subproblems and allow reclassification when new evidence appears." (Cynefin; "Do not treat it as an infallible classifier")
- T2-N8 "We should not equate a complete enumeration of the modeled space with complete exploration of the actual solution space."
- T2-N9 "TRIZ must be used as a generator, not an oracle."
- T2-N10 "Preference weights need to be elicited or otherwise supported by an explicit decision model" (constraints do not reveal weights). Pareto frontier central, MCDA supplemental.
- T2-N11 "Each novelty claim should include its reference baseline."; distinguish novelty from usefulness.
- T2-N12 "Repeated judgments do not automatically become independent observations." LLM-judging protocol: blind, normalise presentation, randomise order, anchored rubrics, repeat when uncertain, measure agreement/order sensitivity, compare against deterministic measurements and humans. "LLM judging must not replace actual engineering verification."
- T2-N13 Run manifest "should record the model identifier, model revision where available, prompt version, sampling parameters, tool versions, raw outputs, environment, input hashes, and execution artifacts."
- T2-N14 "Do not necessarily retain only one elite per cell. Where we have genuinely conflicting objectives, retain a small Pareto set per cell."
- T2-N15 "Behavioral descriptors must be carefully designed. If they only capture architectural properties we already know, the search will systematically overlook new dimensions."
- T2-N16 "The engine can implement conditional and adaptive transitions... The model can propose what should happen next. The orchestrator validates the proposed transition against the blueprint's rules and executes it." (controlled adaptability)
- T2-N17 "I would make every methodology in DPSE independently executable as a procedure blueprint."
- T2-N18 Each methodology must describe "not only how to perform it but also when not to use it."
- T2-N19 "We should explicitly record when an exploration changes the problem representation."
- T2-N20 Counterexample-driven refinement: preserve counterexamples; rerun the entire relevant verification suite after refinement.
- T2-N21 "We should not design DPSE as a machine that tries to find the single best solution. We should design it as a machine that progressively reduces uncertainty about the problem and its available solutions."
- T2-N22 Standard: make "information gaps, residual risks, search limitations, and consequences visible enough that the operator knows what they are accepting." (no claim of perfectly informed decision)
- T2-N23 "I would resist immediately building the agent framework." Three deliverables (Atlas, Search Theory, Execution Spec) "should precede the implementation PRD and technical architecture."
- T2-N24 "We should maintain a record of how well methodologies actually perform."
- T2-N25 P0/P1/P2 "are architectural priorities, not claims about difficulty or implementation effort."
- T2-N26 VOI "requires probabilities or another defensible uncertainty model, consequences, and a defined decision-maker utility function"; must not be confused with a confidence score.
- T2-N27 Minimax regret "does require an explicit scenario set and defensible loss model."
- T2-N28 Morphological CCA rules "need supporting engineering knowledge, explicit assumptions, and sometimes experimentation"; support pairwise, higher-order, conditional, resource, domain-validity constraints and unknown-compatibility states.

### Turn 3 (GPT-3)

- T3-N1 "The system must not inherit the user's proposed solution as a mandatory design constraint without establishing why it is mandatory." ("one of the most important rules")
- T3-N2 "PUFE must never silently rewrite the user's problem." Maintain original formulation, extracted interpretation, alternatives, evidence for each, reasons for change, user acceptance/rejection.
- T3-N3 "The user remains the authority on their intended outcomes and preferences... [the system] cannot independently redefine what the user should value."
- T3-N4 "Every extracted item should retain a reference to its original text span."
- T3-N5 Semantic decomposition "must not lose": original wording, context, inter-sentence relationships, negations, conditions, quantifiers, temporal references, user-expressed uncertainty.
- T3-N6 "An LLM identifying a statement as factual does not make it a fact." Verification is a separate operation with a five-step evidence lifecycle.
- T3-N7 PUFE "should not [be] one giant LLM prompt that reads the user's input and returns a JSON object."
- T3-N8 "We should ask questions as it discovers material gaps. It should not demand a complete specification before doing any useful work." Clarification is iterative.
- T3-N9 "We shouldn't ask 15 questions just because 15 unknowns exist." Ask "the smallest number of high-value questions". Questions "should be generated from gaps, not from generic templates" and must explain why they matter, connect to an assumption, name the evidence needed.
- T3-N10 Detect contradictions before invoking TRIZ ("we should detect and formalize contradictions before invoking an inventive methodology"). Classify each contradiction: genuine; conditional; apparent (wording); resolvable by decomposition; consequence of an unstated assumption.
- T3-N11 "The system should not assume the user is wrong, either." (Distinguish stated / follows logically / implied / plausible-unproven / contradicts evidence / alternative interpretations.)
- T3-N12 "Discovering what the problem actually is should itself be a first-class capability of DPSE."
- T3-N13 Gate: "We cannot simply say that the user has answered all the questions. Nor can we rely on an LLM declaring: 'Problem successfully understood.' We need formal exit criteria."
- T3-N14 "Readiness does not mean all uncertainty has disappeared... the remaining uncertainty is understood, appropriately represented, and acceptable." Gate "must be context-sensitive." Operator can authorise conditional progression and retains "explicit responsibility for unresolved assumptions."
- T3-N15 PUFE must not be completely autonomous. It may independently extract, find ambiguities, detect inconsistencies, generate alternative interpretations, research verifiable claims, propose questions, build graphs, identify framing errors. It may NOT independently establish: what the user ultimately values; whether a preference can be overridden; whether a business objective is acceptable; whether an unverified constraint can be relaxed; whether a consequential decision is authorised.
- T3-N16 "The architecture should distinguish between discovering what the user means and deciding what the user should want."
- T3-N17 Strict layer separation: LLM proposes classification, engine validates structure; LLM proposes an assumption, engine tracks status/dependencies; LLM suggests a reframe, system records an alternative "rather than silently replacing the original problem."
- T3-N18 "The Problem Dossier should be versioned, not overwritten. We need to know what changed, why it changed, and which downstream results must be invalidated and recomputed." Feedback from solution engine / validation returns to PUFE.
- T3-N19 Each Dossier item "should have a stable identifier and traceability to its originating statement, evidence, and downstream dependencies."
- T3-N20 "PUFE should... remain the system's living, evidence-aware representation of the problem throughout the entire problem-solving lifecycle", not an intake form.
- T3-N21 First governing principle (verbatim): "Never optimize a problem merely because it has been presented. First establish what the problem is, why it matters, whether its framing is justified, what is known versus assumed, and what remains necessary to know. Only then authorize the problem-solving engine to operate on it."
- T3-N22 Not all gaps are equal; classify as Blocking / Material / Optional; "Blocking unknowns resolved or explicitly accepted" is a gate condition.
- T3-N23 Ask: "minimum additional information or investigation required to establish a sufficiently good problem formulation" (Question C) to stop endless asking/researching.
- T3-N24 Gap priority formula is "a heuristic for ordering investigations, not a universal mathematical truth", to be replaced by VOI "where suitable probability and utility models exist."
- T3-N25 "Not every meaningful statement can or should be verified through empirical evidence." Preference claims are not true/false.

---

## 4. Models

### 4.1 Seven-stage lifecycle (GPT-1)

1. Problem discovery  2. Problem formalization  3. Solution-space exploration  4. Solution synthesis  5. Verification and validation  6. Trade-off and decision analysis  7. Decision and learning.
Each: "different objectives, reasoning methods, tools, and definitions of success."

### 4.2 Twelve-point problem-solving duty list (GPT-1, section 1)

Define what "reliability" means; discover real causes; identify explicit/implicit constraints; absolute vs negotiable; explore conventional/unconventional/hybrid; establish feasibility; model consequences; implement or experimentally validate; test failure conditions; identify hidden costs/limits/assumptions/operational burden; present alternatives with evidence and trade-offs; let operator decide.

### 4.3 Optimisation formulation (GPT-1)

`Find x in X` subject to `g_i(x) <= 0`, `h_j(x) = 0`, minimise `[f_1(x), ..., f_n(x)]`. Techniques table: LP, IP, constraint programming, SAT/SMT, multi-objective, robust optimisation, sensitivity analysis.

### 4.4 Latency decomposition (GPT-1 first-principles example)

`T_total = T_network + T_queue + T_compute + T_storage + T_serialization`.

### 4.5 Morphological example (GPT-1)

Dimensions: job dispatch (push/pull/hybrid), state management (database/event log/in-memory), execution (sync/async/batch), failure handling (retry/compensation/dead-letter), coordination (centralised/decentralised), scheduling (fixed/priority/adaptive). 6 dimensions x 4 = 4096. CL: 6 x 5 = 15,625.

### 4.6 TRIZ toolkit (GPT-1)

Contradiction analysis; 40 inventive principles; separation principles; Ideal Final Result; function analysis; trimming; ARIZ. Abstraction ladder: concrete problem -> abstract problem -> abstract solution principles -> concrete candidate solutions.

### 4.7 Eight exploration operators (GPT-1)

First-principles decomposition; cross-domain analogy; morphological exploration; contradiction resolution; inversion/reverse thinking; elimination and simplification; recombination and mutation; boundary and assumption relaxation.

### 4.8 Four engines pipeline (GPT-1)

Discovery (creative; diversity/novelty) -> Engineering (analytical; feasibility/correctness) -> Evaluation (adversarial; why it might not work) -> Decision (evidence-driven; transparency).

### 4.9 Determinism control plane table (GPT-1)

| Mechanism | Requirement |
|---|---|
| Versioned problem definition | identifiable input spec per run |
| Explicit state machine | defined entry/exit per stage |
| Typed artifacts | structured, validated agent output |
| Immutable evidence | claims keep sources and test results |
| Pinned execution environment | code, deps, tools, configs, datasets identifiable |
| Reproducible experiments | inputs, seeds, params recorded |
| Independent evaluators | candidate cannot certify itself |
| Decision rules | selection criteria set before evaluation |
| Run manifest | every decision traceable to the exact run |

### 4.10 GPT-1 candidate record (JSON)

`candidate_id` (e.g. SOL-004), `status` (proposed), `approach`, `claims[] {claim, evidence_status: hypothesis}`, `assumptions[]`, `validation_required[]`. Orchestrator validates structure, assigns next eligible stage, decides progress.

### 4.11 GPT-1 state machine (mermaid, see section 5 for source)

States: Problem Submitted; Discover and Clarify; Formalize Problem; [Problem Model Approved? No -> back to Discover]; Generate Candidate Solutions; Normalize and Deduplicate; Constraint and Feasibility Gate; [Feasible? No -> Generate]; Engineer and Prototype; Verification and Validation; [Validation Passed? No -> Diagnose and Revise -> Engineer]; Adversarial Evaluation; Quantify Trade-offs; Pareto and Sensitivity Analysis; Decision Package; Operator Decision; Record Outcome and Learn.

### 4.12 Claim ladder (GPT-1)

| Claim | What can legitimately be established |
|---|---|
| Feasible | satisfies specified hard constraints |
| Tested | passed specified experiments |
| Verified | satisfies defined technical requirements |
| Validated | meets intended purpose in the evaluated context |
| Best observed | outperformed alternatives in the tested comparison |
| Pareto-optimal | non-dominated within the modelled feasible set |
| Globally optimal | exact method proves optimality within a fully specified mathematical model |

### 4.13 Trade-off dimensions (GPT-1, 13) and LCC

Functional effectiveness; Financial; Performance; Reliability; Complexity; Operational; Security; Scalability; Flexibility; Dependency; Reversibility; Risk; Time.
`LCC = C_initial + sum_{t=1..T} (C_operational,t + C_maintenance,t) / (1+r)^t`.

### 4.14 Hidden-cost investigations (GPT-1, 8)

Second-order effects; operational consequences; failure consequences; dependency consequences; opportunity cost; migration consequences; temporal consequences (6/12/36 months); organisational consequences. Methods named: systems thinking, causal analysis, pre-mortems, FMEA, adversarial review.

### 4.15 Sensitivity questions (GPT-1)

Does preferred candidate change? At what input value does the decision change? Which assumptions matter most? How likely wrong? What if several fail together?

### 4.16 Testing ladder (GPT-1, 10 rows)

Example-based; boundary; property-based (Hypothesis, fast-check); metamorphic; stateful/model-based; fuzz; differential; mutation; fault injection; formal verification.

### 4.17 Evidence record (GPT-1 JSON)

`claim_id, candidate_id, claim, verification_method, test_reference, environment, result, coverage_scope{generated_cases, properties[]}, limitations[]`.

### 4.18 Agent roles (GPT-1)

Orchestrator/Process Controller (state machine, execution policy, budgets, artifact validation, audit trail). Problem Analyst; Systems Investigator; Creative Explorers; Solution Architect; Formal Analyst; Research Agent. Implementation and Experimentation. Verification Agent; Red-Team Agent; Trade-off Analyst; Decision Analyst. Output: Operator Decision Package. Roles are "logical roles, not necessarily separate models".

### 4.19 GPT-1 artifacts (15)

Problem Charter; Context Model; Requirement Ledger; Assumption Register; Uncertainty Register; Causal Model; Exploration Record; Candidate Specification; Feasibility Report; Experiment Plan; Evidence Ledger; Trade Study; Decision Record; Execution Manifest; Learning Record. Linked by stable IDs; traceability graph.

### 4.20 Reasoning modes (GPT-1, 12)

Deduction, induction, abduction, Bayesian, analogical, counterfactual, adversarial, optimisation. "Abduction generates explanations; deduction tests their logical consequences; experimentation supplies evidence; Bayesian reasoning updates confidence."

### 4.21 Six research tracks (GPT-1, 13) and methodology-taxonomy template (15)

Tracks: 1 cognitive/logical foundations; 2 problem discovery and formalisation; 3 inventive problem solving; 4 optimisation and decision science; 5 experimental science and verification; 6 agent orchestration and executable methodologies.
Taxonomy attributes per methodology: fundamental principle; mechanics; inputs; outputs; applicability; limitations; determinisation; agent implementation; code implementation; validation. Then a "unified methodology graph".

### 4.22 Methodology evaluation metrics (GPT-1, 14)

Constraint adherence; candidate diversity; novelty relative to established; feasibility detection; evidence quality; hidden-failure-mode discovery; accuracy of predicted trade-offs; reproducibility; decision stability; calibration of uncertainty.

### 4.23 CL seven-stage pipeline

| Stage | Methods |
|---|---|
| 1 Frame | Optimisation form (variables, objectives, constraints; hard/soft/assumed); Cynefin; Kepner-Tregoe is/is-not; MECE issue trees (code can check completeness); objective elicitation |
| 2 Decompose | Morphological analysis (3-6 options per dimension, cross-consistency matrix); TRIZ 39x39 matrix -> 40 principles; Theory of Constraints |
| 3 Diverge | 8 generators (below) |
| 4 Screen (all code) | hard-constraint predicates; dedupe by embedding similarity + structural features (morph cells); novelty = distance to nearest neighbours in archive and baselines |
| 5 Validate | executable tests (simulation, Monte Carlo, property tests, prototype/spike, formal checks); Fermi estimation with ranges; pre-mortem + FMEA (severity x likelihood x detectability); separate red-team; survivor evolution (loop back to stage 3) |
| 6 Frontier and trade-offs | Pareto filter; weight-sensitivity ranges; minimax regret and info-gap; constraint slack; reversibility and option value; second-order effects tagged by who bears cost |
| 7 Decide | trade-off cards; ADR linked to run manifest |

CL generators table: Morphological sampling (prefers under-explored cells); TRIZ principles; Assumption inversion; Constraint relaxation (drop one hard constraint, find ideal, work back); Ideal final result; Cross-domain analogy (restate abstractly: "move scarce resource under uncertainty"); Inversion (pre-failure); Quality-diversity archive (MAP-Elites).

CL agent vs code split:

| Agent | Code |
|---|---|
| interpret, frame, propose, critique, analogise | enumerate, filter, dedupe, score, rank, record |
| fill fixed JSON schemas | validate schemas, reject malformed |
| pairwise judgments | aggregate pairwise into rankings (Bradley-Terry / Elo) |
| red-team a solution it did not write | run simulations, tests, Monte Carlo |
| explain trade-offs in plain language | compute trade-offs (Pareto, sensitivity, regret) |

CL "Where this breaks": Goodhart; morphological explosion; false precision; novelty is not value; the frame is the ceiling.

### 4.24 DS five-phase workflow

1 Problem Codification (engine): variables, hard constraints H, soft constraints S, goal library; CSP / classical planning state. 2 Solution Space Expansion (LLM): structured prompt from TRIZ or C-K; output candidate blueprints. 3 Deterministic Validation and Constraint Elimination: hard violation -> eliminate, score soft; backtracking / branch-and-bound. 4 Tradespace and Trade-off Analysis: MCDA across cost/performance/risk/novelty plus VOI. 5 Informed Decision Presentation (operator): exact performance, explicit trade-offs ("A is 15% cheaper but increases risk metric X by 20%"), hidden costs ("30% chance this assumption is wrong"), novelty rationale.
Classical planning four-tuple `<V, A, I, G>`.

### 4.25 SDEE / MAP-Elites loop (GPT-2)

Generate candidate -> Normalise -> Check hard constraints (invalid -> reject or retain as diagnostic) -> Evaluate performance -> Compute behavioural descriptors -> Find archive cell -> [Empty cell or better?] yes: update archive; no: retain lineage and evaluation -> Select parents across archive -> Mutation/recombination -> Generate. GPT-2 amendment: keep a small Pareto set per cell, not one elite.
Example behaviour dimensions: coordination (centralised/decentralised), processing (sync/async/hybrid), state handling (stateful/stateless/event-sourced), failure handling (retry/isolation/compensation).

### 4.26 Cynefin table (GPT-2)

| Domain | Nature | Approach |
|---|---|---|
| Clear | cause/effect obvious | categorise and apply established practice |
| Complicated | discoverable via analysis | analyse, model, select among good practices |
| Complex | emerges, retrospective | probe, observe, adapt |
| Chaotic | unstable, immediate action | act to stabilise, then investigate |
| Confused | domain not yet understood | decompose; determine which applies |

Consequence: DPSE must sometimes generate experiments / run interventions rather than seek a final solution.

### 4.27 TOC five steps (GPT-2)

Identify constraint; exploit it; subordinate the rest; elevate it; repeat when it moves. Example: API 5000 req/s, DB 1000 ops/s, messaging 8000 ops/s.

### 4.28 Minimax regret, slack (GPT-2)

`Regret(a,s) = L(a,s) - min_{a'} L(a',s)`; `MinimaxRegret(a) = max_{s in S} Regret(a,s)`; `Slack = Limit - Actual` (also percent margin consumed). Reversibility = exit costs, migration feasibility, switching time, retained options, lock-in consequences; "its own analysis model."
Corrected trade-off computation: (1) pairwise objective differences between non-dominated candidates; (2) trade-off ratios where meaningful; (3) feasibility-margin changes; (4) risk/uncertainty changes; (5) reversibility/operational-burden changes. Reason: frontier may be a surface or disconnected; "neighbour" undefined.

### 4.29 Hidden-trade-off mechanisms table (GPT-2 1.6)

Weight-sensitivity; minimax regret; robustness; constraint slack; reversibility; second-order effects; value distribution ("Who bears the cost?" consequence accounting: infra savings vs engineering hours, on-call, training, incident time).

### 4.30 LLM judge protocol (GPT-2)

Cites a 2026 study: 11-14% mean flip rate on repeated pairwise evaluations; ~11 trials to stabilise. Protocol: blind identity/authorship; normalise presentation; randomise order; criterion-specific anchored rubrics; repeat when uncertain; measure agreement and order sensitivity; compare with deterministic measurement and humans.

### 4.31 DPSE architecture v2 (GPT-2)

- Engine A Problem Intelligence: regime assessment (Cynefin); Kepner-Tregoe; requirements/constraint formalisation; causal analysis and bottleneck; C-K knowledge-space construction; uncertainty and assumption management.
- Engine B Solution Discovery: first principles and analogy; TRIZ/OTSM-TRIZ; morphological/CCA; C-K concept expansion; inversion and assumption exploration; MAP-Elites/QD; mutation and recombination.
- Engine C Decision Intelligence: CSP/SAT/SMT; simulation and experimental validation; adversarial verification; Pareto; robustness and minimax regret; VOI; lifecycle cost and consequence analysis; reversibility and decision boundaries.
- Foundation Deterministic Methodology Execution Core: methodology registry; execution blueprints; workflow state machine; artifact contracts; evaluation harness; evidence provenance; reproducibility; run and audit manifests.
- A <-> B: "Knowledge and concept expansion"; B <-> C: "Candidate evaluation and evidence feedback".
- Three loops: knowledge loop; evolutionary loop; decision loop (different speeds, different termination).
- Sits above: MIL.

### 4.32 Methodology spec (YAML, GPT-2 section 6) - all fields

`methodology: id, version, purpose, applicable_problem_classes[], prerequisites[], inputs[], operations[], outputs[], execution{deterministic_operations[], cognitive_operations[]}, validation[], limitations[]`.
Example id `morphological_analysis`: prereqs problem_boundary_defined, design_dimensions_identified; inputs design_dimensions, design_options, compatibility_rules; ops identify_dimensions, generate_option_sets, construct_morphological_field, assess_cross_consistency, enumerate_valid_combinations; outputs morphological_space, compatible_configurations, unexplored_dimensions; det ops enumeration, constraint_filtering, deduplication; cognitive ops dimension_discovery, option_generation, compatibility_hypothesis; validation schema_validation, completeness_review, compatibility_verification; limitations combinatorial_explosion, incomplete_dimension_coverage, subjective_compatibility_rules.
Registry categories: Problem framing; Analytical; Inventive; Design exploration; Mathematical; Experimental; Verification; Decision. (Missing from the registry categories: nothing for "problem understanding / elicitation" - added only in turn 3.)

### 4.33 Evaluator mapping (GPT-2 section 7)

| Candidate | Evaluator |
|---|---|
| Algorithm | benchmark and correctness tests |
| DB query | execution plan and workload benchmark |
| Infra architecture | simulation, cost model, fault injection |
| Mathematical hypothesis | formal proof / reproducible computation |
| Business strategy | scenario model and empirical experiments |
| Organisational intervention | field experiments and outcome measurement |
| Software architecture | prototype, test suite, operational measurements |

Core loop: Generate -> Execute -> Evaluate -> Preserve -> Evolve (FunSearch, AlphaEvolve).

### 4.34 Solver backends table (GPT-2 2.2)

CSP `<X,D,C>`; COP; SAT; SMT; classical planning `<V,A,I,G>`; multi-objective optimisation. "Alternative solver backends, selected based on problem structure."

### 4.35 DPSE feedback architecture (GPT-2 5.1, mermaid)

Problem Input -> Problem Intelligence -> Problem Model + Knowledge Graph -> Select Methodologies -> Compile Execution Blueprint -> Solution Discovery -> Candidate Population -> Deterministic Screening -> [Feasible? No -> Revisit assumptions/model -> Problem Intelligence] -> Quality-Diversity Archive -> Prototype/Simulation/Testing -> Adversarial Validation -> [Evidence sufficient? No -> Diagnose/Experiment/Evolve -> Solution Discovery] -> Pareto + Robustness + VOI -> [Further information worthwhile? Yes -> targeted investigation -> Problem Model; No -> Decision Dossier] -> Operator Decision -> Outcome Monitoring -> Methodology and Model Learning -> Problem Intelligence.

### 4.36 Methodology composition as optimisation (GPT-2 9.4)

`M* = argmax_M (Expected Decision Quality - Reasoning Cost - Investigation Risk)` s.t. prerequisites, resources, process constraints. Example chain: Ambiguous Problem -> Kepner-Tregoe -> Causal Investigation (insufficient evidence -> Experiment Design -> back) -> Theory of Constraints -> TRIZ -> Morphological -> MAP-Elites -> CSP/SMT -> Executable Validation -> VOI + Pareto.

### 4.37 Methodology effectiveness questions (GPT-2 9.5)

TRIZ: feasible non-obvious candidates? Morphological: valid coverage? C-K: expands feasible design space? MAP-Elites: preserves alternatives without losing quality? First principles: uncovers wrong assumptions? Causal: suspected causes supported by intervention? VOI: improves decisions enough to justify cost? Record: applicability by problem class, effectiveness, limits, compute cost, human intervention needed, compatibility, failure modes.

### 4.38 Reasoning primitives (GPT-2, 12; "research hypothesis", not claimed minimal/complete)

Observe; Frame; Classify; Decompose; Represent; Generate; Transform (abstract, invert, relax, combine, eliminate, restructure); Constrain and search; Test and falsify; Compare and optimise; Decide; Learn.

### 4.39 Uncertainty-reduction progression (GPT-2 11)

Initial problem -> Structured problem space -> Expanded solution space -> Evidence-supported solution space -> Decision-ready alternatives -> Informed operator decision.

### 4.40 DPSE enhancement priorities (GPT-2 8)

- P0 foundational: blueprint-first deterministic execution; problem regime assessment; formal problem representation; methodology registry and execution contracts; knowledge/concept separation; hard-constraint enforcement and evidence provenance.
- P1 discovery: C-K concept expansion; TRIZ/OTSM-TRIZ; morphological + CCA; MAP-Elites/QD; mutation and recombination; cross-domain analogy and assumption inversion.
- P1 evidence/decision: domain evaluators; independent adversarial verification; Pareto and robust optimisation; constraint slack and minimax regret; VOI; reversibility and second-order consequences.
- P2: COREX; automated methodology selection and composition; methodology effectiveness learning; advanced LLM-eval calibration; adaptive experiment selection; multi-level evolutionary search.

### 4.41 Contribution inventory (GPT-2 section 3)

| Capability | CL | DS | DPSE decision |
|---|---|---|---|
| Cynefin | detailed | - | Adopt |
| Kepner-Tregoe | detailed | - | Adopt |
| MECE issue trees | detailed | - | Adopt with validation limits |
| Morphological | detailed | - | Core |
| Cross-consistency | detailed | - | Core |
| TRIZ | detailed | detailed | Core |
| Theory of Constraints | detailed | - | Adopt |
| MAP-Elites/QD | unique | - | Core |
| Candidate evolution | detailed | - | Core |
| Minimax regret | unique | - | Adopt |
| Constraint slack | unique | - | Core |
| Reversibility/option value | unique | - | Core |
| Source Code Agent/blueprint | - | unique | Core |
| Classical planning | - | unique | Add as solver capability |
| CSP | mentioned | detailed | Core |
| C-K | - | unique | Core research direction |
| COREX | - | unique | Research and adapt |
| VOI | - | unique | Core |
| Pareto | detailed | detailed(sic; DS "info") | Core |

### 4.42 PUFE semantic taxonomy (GPT-3 section 2.1)

| Group | Types |
|---|---|
| A Descriptive | fact claim; observation; measurement; historical event; context; relationship; causal claim |
| B Intent / outcomes | goal; objective (measurable); preference; aspiration; non-goal; success criterion |
| C Restrictions | hard constraint; soft constraint; resource limitation; environmental constraint; dependency; scope boundary; invariant |
| D Knowledge/epistemic | verified knowledge; asserted knowledge; hypothesis; assumption; inference; unknown; disputed claim; unverifiable claim |
| E Proposed mechanisms | proposed solution; preferred approach; existing implementation; suggested intervention; technology preference; prescribed methodology; prior decision |
| F Relationships / implications | causal relationships; dependencies; preconditions; consequences; trade-offs; contradictions; implied requirements; implied exclusions; stakeholder expectations |

Applied to all items: provenance + epistemic status. Example: "Our deployment process takes 45 minutes" = "a measurement claim, not yet a verified fact."
Kubernetes worked decomposition: Goals (10x traffic next year; improve deployment reliability and speed); Constraint (no extra DevOps hires); Observation (deployment slow and unreliable, "reportedly"); Assumption (K8s will solve); Proposed solution (migrate to K8s); Causal claim.

### 4.43 User-state table (GPT-3 section 3)

| User state | System action |
|---|---|
| knows problem and desired outcome | formalise and verify |
| knows symptoms not cause | investigate and diagnose |
| knows desired outcome not approach | explore solution spaces |
| knows proposed solution, not the underlying need | challenge and reconstruct the problem |
| knows something is wrong, cannot articulate | facilitate discovery and elicitation |

### 4.44 Problem Maturity Model (GPT-3 3.1, six states)

1 Unarticulated; 2 Symptomatic; 3 Conceptualized; 4 Specified; 5 Evidence-supported; 6 Decision-ready. Not necessarily linear; evidence can move it back or reveal a different problem. No transition rules or exit tests given per state.

### 4.45 Seven ways the user may be wrong (GPT-3 intro)

1 does not understand own problem; 2 understands problem not what they want; 3 knows want but wrong cause; 4 committed to solution without investigating alternatives; 5 unaware of constraints/consequences/stakeholders; 6 asking wrong question; 7 omitted information that changes the solution space.

### 4.46 Problem Frame Analysis (GPT-3 section 4)

Findings categories (Kubernetes example): 1 unverified assumptions; 2 missing causal evidence; 3 missing requirements (e.g. "10x traffic" in absolute throughput, latency, availability, acceptable failure rate, "no additional DevOps" operationally); 4 potential framing errors; 5 alternative problem formulations. Plus six-way distinction: explicit / follows logically / implied / plausible-unproven / contradicts evidence / alternative interpretations.

### 4.47 Assumption graph (GPT-3 4.1, mermaid, 14 lines)

```mermaid
flowchart TD
    A["User wants 10x traffic capacity"]
    B["Current deployment is slow"]
    C["Current deployment is unreliable"]
    D["Kubernetes migration"]
    E["Kubernetes improves deployment"]
    F["Kubernetes enables scaling"]
    G["No additional DevOps hires"]
    H["Actual bottleneck identified?"]
    A --> F
    B --> E
    C --> E
    D -. "Requires assumptions" .-> E
    D -. "Requires assumptions" .-> F
    E --> D
    F --> D
    G --> D
    H -. "Unknown" .-> F
```
Node/edge statuses: asserted / verified / inferred / hypothesized / disputed / unknown. Purpose: expose dependency chain of unverified assumptions.

### 4.48 Contradiction taxonomy (GPT-3 4.2)

| Kind | Example |
|---|---|
| Explicit | "no downtime" vs "can take system offline" |
| Objective conflict | max security vs unrestricted access |
| Resource conflict | fixed budget vs unlimited scope |
| Temporal | requirement vs deadline |
| Logical | conclusion does not follow |
| Contextual | approach conflicts with infrastructure |
| Preference conflict | max flexibility vs min complexity |

Resolution classification: genuine/irreconcilable; conditional; apparent (wording); resolvable by decomposition; consequence of unstated assumption.

### 4.49 Gap Register (GPT-3 section 5)

Example rows: actual deployment failure rate (severity; wrong prioritisation); database bottleneck (scaling architecture; wrong solution family); infra costs (cost comparison; wrong economics); traffic growth pattern; operational capacity; downtime tolerance.
Fields: unique id; description; related claims and requirements; reason it matters; independently verifiable?; verification method; required evidence; impact if unresolved; cost of obtaining; blocks progress?
Priority dimensions: decision impact, constraint impact, uncertainty, investigation cost, dependency impact.
`Priority(g) = Impact(g) x Uncertainty(g) x Dependency(g) / InvestigationCost(g)`.
Classes: Blocking (must resolve: prevents valid formulation or could change feasibility); Material (should investigate: could change selection/trade-offs); Optional (can defer).

### 4.50 Reframing operations (GPT-3 section 6)

| Operation | Question |
|---|---|
| Root-cause | what underlying cause produces the symptoms? |
| Objective | what outcome does the user actually need? |
| Mechanism | is the proposed approach unnecessarily restrictive? |
| Boundary | solving too much or too little? |
| Opportunity | is there a better outcome the user has not considered? |

PostgreSQL example: original "optimise PostgreSQL queries" -> A root cause (is DB responsible?); B system-level (end-to-end latency); C resource allocation (reduce cost of serving workload); D architectural (wrong data-access/processing model?); E user outcome (perceived responsiveness).
Preserve: original formulation; extracted interpretation; alternatives; evidence for each; reasons; user accept/reject.

### 4.51 PUFE ten-step pipeline (GPT-3 7, mermaid)

1 Semantic Decomposition (-> atomic statements and intent units) -> 2 Classification and Normalisation (-> claims/facts/goals/constraints; assumptions/hypotheses/proposals; context/preferences/relationships) -> 3 Evidence and Epistemic Assessment -> 4 Problem Frame Analysis (-> assumption and contradiction graph; causal and dependency graph) -> 5 Gap Discovery -> 6 Problem Maturity Assessment -> 7 Reframing and Alternative Exploration -> 8 Gap Prioritisation and Clarification -> [Sufficiently understood? No -> Ask Targeted Questions / Research -> back to 1] -> 9 Problem Formulation -> Structured Problem Dossier -> 10 Formulation Validation -> [Approved for downstream execution? No -> back to 1; Yes -> DPSE Problem Intelligence Engine].

### 4.52 Evidence lifecycle (GPT-3 7.2)

1 Claim extracted; 2 Verification requirement identified; 3 Evidence acquired (documents, measurements, databases, experiments); 4 Evidence assessed (credibility, relevance, freshness, methodology, consistency); 5 Epistemic status updated (supported / contradicted / inconclusive / unverifiable / unknown).
Claim types: empirically verifiable; mathematically provable; logically derivable; subjective preference; normative judgment; prediction; presently unverifiable.

### 4.53 Illustrative PUFE interaction (GPT-3 7.3)

User: migrate to K8s because deployments unreliable. PUFE splits: want reliable deployments (goal) vs believe K8s is the way (proposed solution, "not an established requirement"); asks what causes failures. User: "config errors and failed DB migrations". PUFE: reframes toward release engineering/migration safety; K8s "may still be relevant" but unestablished. User: "I mainly want reliable releases without manual intervention." PUFE updated understanding: desired outcome; potential areas (config validation, DB migration safety, automated release verification, rollback/recovery, deployment orchestration); proposed solution: not yet selected.

### 4.54 Problem Dossier structure (GPT-3 8.1, 16 sections)

1 Original input; 2 Semantic decomposition; 3 Evidence registry; 4 Context model; 5 Objective model; 6 Constraint model; 7 Assumption registry; 8 Unknowns registry; 9 Contradiction registry; 10 Dependency graph; 11 Problem maturity; 12 Alternative formulations; 13 Gap register; 14 Open questions; 15 Proposed problem definition; 16 Validation status.
Stable IDs, traceable to originating statement, evidence, downstream dependencies. Versioned (see T3-N18).

### 4.55 Problem Dossier YAML (GPT-3 8.2) - all fields shown

```yaml
problem_dossier:
  schema_version: "0.1"
  dossier_id: "PD-001"
  source: {type: natural_language, original_input: "<original user statement>"}
  problem_understanding: {maturity: conceptualized, formulation_status: provisional}
  objectives:
    - {id: OBJ-001, description: "Support 10x traffic", status: asserted, success_metric: null, verification_status: undefined}
  constraints:
    - {id: CON-001, description: "No additional DevOps hires", normative_type: hard, epistemic_status: asserted, scope: operational}
  claims:
    - {id: CLM-001, statement: "...", claim_type: observation, source: user, verification_status: unverified, evidence: []}
  proposed_solutions:
    - {id: SOL-001, description: "Migrate to Kubernetes", status: proposed, accepted_as_requirement: false}
  assumptions:
    - {id: ASM-001, statement: "...", status: unverified, supporting_evidence: []}
  gaps:
    - {id: GAP-001, description: "Root causes of deployment failures", priority: blocking, resolution_method: investigation}
  contradictions: []
  alternative_formulations: []
  open_questions:
    - {id: Q-001, question: "..."}
  proposed_problem: {statement: null, approval_status: pending}
```
Stated as "an initial schema, not the final data model". Future richer types: uncertainty, provenance, evidence quality, temporal validity, relationships, conditional requirements. Note: provenance/text-span, versioning and maturity/regime fields are required in prose (T3-N4, N18) but largely absent from the YAML (only `source.original_input`).

### 4.56 Readiness gate dimensions (GPT-3 section 9)

| Dimension | Readiness condition |
|---|---|
| Intent | desired outcomes sufficiently understood |
| Scope | boundaries established |
| Requirements | critical requirements represented |
| Constraints | binding constraints distinguished |
| Evidence | critical factual claims assessed |
| Assumptions | material assumptions surfaced |
| Gaps | blocking unknowns resolved or explicitly accepted |
| Contradictions | critical conflicts resolved or isolated |
| Causality | root-cause claims supported to required level |
| Alternatives | relevant reframings considered |
| Success | evaluation criteria defined |
| Traceability | important elements have provenance |

Outcomes: Blocked (critical information or contradictions prevent responsible progression); Conditional (progress possible; assumptions and unresolved risks travel downstream); Ready.

### 4.57 Layer execution-model split (GPT-3 section 11)

| Layer | Responsibility | Execution model |
|---|---|---|
| Semantic interpretation | interpret NL, identify possible meanings | Probabilistic |
| Semantic normalisation | map to standard types | Hybrid |
| Evidence assessment | acquire/evaluate evidence | Hybrid |
| Structural validation | schema, relationships, dependencies, invariants | Deterministic |
| Gap detection | missing required fields, unresolved dependencies | Deterministic + reasoning |
| Clarification planning | pick the most useful next question | Hybrid |
| Formulation validation | readiness rules and acceptance gates | Deterministic |
| Dossier generation | versioned structured artifacts | Deterministic |

Example ambiguity: "cheap but doesn't compromise reliability" -> cheap = lowest initial / TCO / opex / cost per transaction; reliability = 99.9% / no data loss / fast recovery / minimal human intervention.

### 4.58 Revised system boundary (GPT-3 section 12)

Layer 0 PUFE -> (Validated Problem Dossier) -> Layer 1 Problem Intelligence (understand system, model causality, classify regimes, select methodologies) -> Layer 2 Solution Discovery -> Layer 3 Validation and Decision Intelligence; cross-cutting Deterministic Execution Core. Feedback both ways: infeasible requirement or exposed false assumption returns to PUFE; Dossier versioned; downstream results invalidated and recomputed.

### 4.59 Six PUFE research areas and three questions (GPT-3 section 13)

Areas: NL to structured knowledge; epistemology and evidence management; requirements and problem formulation; critical thinking and diagnostic reasoning; interactive information elicitation; problem reframing and discovery.
Question A: what is the user saying and what can be reliably established? Question B: is the stated problem the most appropriate one to solve? Question C: minimum additional information to reach a sufficiently good formulation?

---

## 5. Diagrams

| # | Turn / source | Type | Shows |
|---|---|---|---|
| D1 | T1 GPT-1 | box list | Seven-stage lifecycle |
| D2 | T1 GPT-1 | stacked boxes | TRIZ abstraction ladder (concrete -> abstract problem -> abstract principles -> concrete solutions) |
| D3 | T1 GPT-1 | scatter chart | Illustrative cost vs complexity candidates (hypothetical data); Pareto idea |
| D4 | T1 GPT-1 | stacked boxes | Discovery -> Engineering -> Evaluation -> Decision engines |
| D5 | T1 GPT-1 | mermaid flowchart (23 lines) | DPSE state machine (below) |
| D6 | T1 GPT-1 | box tree | Orchestrator + 12 agent roles |
| D7 | T1 GPT-1 | box | Decision dossier 6 parts |
| D8 | T2 CL (referenced, not included) | pipeline/loop diagram | "one loop... Click any stage to go deeper" - not present in the slice; only text |
| D9 | T2 GPT-2 | mermaid (16 lines) | SDEE / MAP-Elites loop |
| D10 | T2 GPT-2 | boxes | Three architectural perspectives (CL, DS, DPSE) |
| D11 | T2 GPT-2 | boxes | Methodology Blueprint -> Deterministic Execution Engine -> Bounded Cognitive Operations |
| D12 | T2 GPT-2 | boxes | DPSE v2: Engines A/B/C + execution core |
| D13 | T2 GPT-2 | mermaid (32 lines) | Complete feedback architecture (three loops) |
| D14 | T2 GPT-2 | mermaid (16 lines) | Example methodology composition chain |
| D15 | T2 GPT-2 | boxes | Reasoning-primitives list; uncertainty-reduction progression |
| D16 | T3 GPT-3 | mermaid (14 lines) | Kubernetes assumption graph (reproduced in 4.47) |
| D17 | T3 GPT-3 | mermaid (39 lines) | PUFE ten-step processing flow |
| D18 | T3 GPT-3 | box | Revised system boundary (Layer 0-3 + core) |

Mermaid source, D5 (GPT-1 state machine, 23 lines):

```mermaid
flowchart TD
    A["Problem Submitted"] --> B["Discover and Clarify"]
    B --> C["Formalize Problem"]
    C --> D{"Problem Model Approved?"}
    D -->|No| B
    D -->|Yes| E["Generate Candidate Solutions"]
    E --> F["Normalize and Deduplicate"]
    F --> G["Constraint and Feasibility Gate"]
    G --> H{"Feasible Candidates?"}
    H -->|No| E
    H -->|Yes| I["Engineer and Prototype"]
    I --> J["Verification and Validation"]
    J --> K{"Validation Passed?"}
    K -->|No| L["Diagnose and Revise"]
    L --> I
    K -->|Yes| M["Adversarial Evaluation"]
    M --> N["Quantify Trade-offs"]
    N --> O["Pareto and Sensitivity Analysis"]
    O --> P["Decision Package"]
    P --> Q["Operator Decision"]
    Q --> R["Record Outcome and Learn"]
```

Mermaid D17 (PUFE pipeline, 39 lines) is reproduced in prose in 4.51; edge detail: decomposition -> atomic units -> classification (3 output groups) -> epistemic assessment -> frame analysis (two graphs) -> gap discovery -> maturity -> reframing -> prioritisation/clarification -> "Sufficiently understood?" with a loop to step 1 on No; Yes -> formulation -> Dossier -> formulation validation -> "Approved?" No -> step 1, Yes -> DPSE Problem Intelligence Engine.
Mermaid D13 (feedback architecture) is reproduced in prose in 4.35. D9 in 4.25, D14 in 4.36.

Note: in D5 the "Discover and Clarify / Formalize Problem" loop exists but is a single approval gate ("Problem Model Approved?") with no definition of approval; GPT-3's Readiness Gate and PUFE are the replacement for exactly this node.

---

## 6. Methods and techniques

| Method | Source | Role in the text | Stage |
|---|---|---|---|
| Systems engineering (requirements engineering, ConOps, functional decomposition, traceability, V&V, trade studies) | GPT-1 | "Structural backbone"; cites NASA SE Handbook | all; formalisation and V&V |
| First-principles reasoning | GPT-1 | Challenge the problem; separate necessary from inherited; ask "facts vs assumptions disguised as facts" | frame; exploration operator |
| TRIZ (contradictions, 40 principles, separation principles, IFR, function analysis, trimming, ARIZ, 39x39 matrix) | GPT-1, CL, DS | Novelty generator; "generator, not an oracle" (GPT-2 4.6); detect contradictions before invoking (GPT-3) | explore / decompose |
| OTSM-TRIZ / COREX / Six-Box Scheme | DS, GPT-2 | Contradiction reasoning plus user-centred exploration; P2, "research and adapt" | explore |
| C-K Theory | DS, GPT-2 | Concept expansion; two linked graphs (knowledge, concept); P1 core research | problem intelligence, discovery |
| Morphological analysis (Zwicky) + Cross-Consistency Assessment | GPT-1, CL, GPT-2 | Enumerate design space, prune incompatible pairs; CSP/SAT can test rules; limits listed | decompose / diverge |
| MAP-Elites / quality-diversity / novelty search (Lehman and Stanley) | CL, GPT-2 | Archive of diverse elites; core of discovery; SDEE | diverge / evolve |
| FunSearch, AlphaEvolve | CL, GPT-2 | Generate -> execute -> evaluate -> preserve -> evolve; external evaluator | evolve |
| Cynefin | CL, GPT-2 | Regime classification; at subproblem level; may switch to probe-sense-respond | frame |
| Kepner-Tregoe is/is-not | CL | Strict checklist -> interview | frame |
| Issue trees / MECE | CL | Code checks completeness | frame |
| Theory of Constraints | CL, GPT-2 | Bottleneck-first; five focusing steps | decompose / analysis |
| Causal reasoning (RCA, 5 Whys, fishbone, fault tree, causal graphs, Bayesian nets, interventions) | GPT-1 | Distinguish correlation from causation; five status classes | discovery |
| Abduction / deduction / induction / Bayesian | GPT-1 | Explicit reasoning modes | across |
| Operations research (LP, IP, CP, SAT/SMT, multi-objective, robust optimisation, sensitivity) | GPT-1 | Objective comparison; constraints vs objectives | formalise / decide |
| Pareto optimality | GPT-1, CL, DS | Present the frontier, not a single winner | decide |
| MCDA (TOPSIS, AHP, Pugh) | CL, DS | Only as views over the frontier (CL, GPT-2); DS uses it to rank | decide |
| Minimax regret, info-gap | CL, GPT-2 | Robustness under uncertainty | decide |
| Value of Information (EVSI, NetVOI) | DS, GPT-2, GPT-3 | Decide whether to investigate before deciding; basis for question prioritisation (replacement for the gap-priority heuristic) | decide; elicitation |
| Classical planning, CSP, COP, SAT/SMT | DS, GPT-2 | Solver backends chosen by problem structure | screen / feasibility |
| Source Code Agent / Blueprint First | DS, GPT-2 | Methodology blueprints executed by deterministic engine | execution core |
| Scientific method, DOE, A/B, Monte Carlo, benchmarks | GPT-1, CL | Evidence generation; adversarial experimentation | validate |
| Property-based, metamorphic, model-based, fuzz, differential, mutation, fault-injection, formal verification | GPT-1 | Layered verification ladder | validate |
| Pre-mortem, FMEA | GPT-1, CL | Hidden-cost discovery; red team | validate |
| Fermi estimation | CL | Ranges when tests are impossible | validate |
| LLM-as-judge (pairwise, rubric, order swap, Bradley-Terry/Elo) | CL, GPT-2 | Narrow use; calibrated; never replaces engineering verification | evaluation |
| Lifecycle cost (LCC) | GPT-1 | Time-horizon cost | decide |
| ADR (Architecture Decision Record) | CL | Record of choice linked to run manifest | decide |
| Requirements engineering (elicitation, success criteria, traceability) | GPT-3 | PUFE basis (research area 3) | Layer 0 |
| Semantic parsing, discourse analysis, intent recognition, entity/relation extraction | GPT-3 | PUFE step 1 research area | Layer 0 |
| Epistemology / evidence management | GPT-3 | Claim verification lifecycle | Layer 0 |
| Cognitive-bias and diagnostic reasoning | GPT-3 | Assumption detection | Layer 0 |
| Adaptive questioning / information gain | GPT-3 | Question selection (link to VOI) | Layer 0 |
| Problem-frame analysis (the term used by GPT-3; no named external method cited) | GPT-3 | Surface what must be true for user's claim | Layer 0 |

Not named in the slice: Jackson Problem Frames, goal modelling (KAOS/i*), 5W2H, Socratic questioning, Dempster-Shafer, assumption-based reasoning, speech-act theory, controlled natural languages. [inference] The PUFE area names map onto these, but the text itself never cites them.

---

## 7. Decisions and rejected alternatives

### Settled (by GPT in turn, accepted by user implicitly through continuing)

| # | Decision | Turn | Reason |
|---|---|---|---|
| S1 | DPSE determinism = control plane around nondeterministic LLM; not identical LLM outputs | T1 | LLM variability; auditable process |
| S2 | Separate discovery, engineering, evaluation, decision; independent evaluator | T1 | conflict of interest |
| S3 | Present Pareto frontier and decision boundaries rather than one scored winner | T1, CL, GPT-2 | weighted sums hide trade-offs, false precision |
| S4 | Build theory/methodology first ("not another collection of clever prompts"); no framework yet | T1, T2 | premature architecture |
| S5 | Adopt MAP-Elites/QD, morphological + CCA, Cynefin, TOC, regret/slack/reversibility, VOI, C-K, blueprints, planning/CSP, COREX (research) | T2 | complementary strengths (section 3 table) |
| S6 | Three engines + execution core + MIL (replaces 7-stage linear) | T2 | feedback loops; separating understanding, discovery, decision |
| S7 | Methodology as executable object (YAML contract, registry, "when not to use") | T2 | composability |
| S8 | Hard/soft vs assumed are two axes | T2 | normative vs epistemic |
| S9 | PUFE is Layer 0, upstream of everything, persists as living representation | T3 | wrong problem makes determinism useless |
| S10 | Problem Dossier is versioned, typed, linked; never overwritten | T3 | traceability; invalidation |
| S11 | LLM proposes, engine validates; user is authority on values | T3 | autonomy boundary |
| S12 | Original problem preserved; reframes recorded as alternatives | T3 | no silent rewrite |
| S13 | Readiness gate with Blocked/Conditional/Ready, operator may authorise conditional progression | T3 | exit criteria |
| S14 | Next artefact: after PUFE theory, then Methodology Atlas (stated order in T3: PUFE theory before Atlas) | T3 | user redirected |

### Rejected / qualified

| Alternative | Source | Why rejected or qualified | Turn |
|---|---|---|---|
| Weighted-sum / single score as final answer | CL, GPT-1 | hides trade-offs; false precision | T2, T1 |
| "Same seed = same result" | CL | Too strong; model updates, serving nondeterminism; use exact replay / re-execution / statistical | GPT-2 |
| Absolute 1-10 LLM scores | CL, GPT-1 | false precision | T2 |
| Repeated LLM votes = independent evidence | CL | same model repeats same errors; 2026 study | GPT-2 |
| Trade-off = difference between neighbouring frontier points | CL | frontier not ordered line; no neighbour metric | GPT-2 |
| Deriving MCDA weights from constraints | DS | constraints give admissibility, not preferences | GPT-2 |
| Treating hard/soft/assumed as exclusive | CL, DS | two axes | GPT-2 |
| Dropping a hard constraint silently / counterfactual enters admissible set | CL (constraint relaxation) | four candidate classes; operator must change requirement | GPT-2 |
| TRIZ matrix as oracle; Cynefin as infallible classifier | CL | statistical suggestions; subproblems differ | GPT-2 |
| Single elite per MAP-Elites cell | CL | Pareto set per cell | GPT-2 |
| Embedding similarity alone for novelty | CL | wording novelty vs mechanism novelty | GPT-2 |
| Always one rigid linear path (misreading "LLM never decides path") | DS | controlled adaptive transitions allowed | GPT-2 |
| Treat COREX as proven | DS | recent; one case study | GPT-2 |
| Immediate agent framework | T1, T2 | premature | T1/T2 |
| PUFE as a "natural-language parsing layer" | user (U3) | broader: includes challenge of framing | GPT-3 |
| PUFE as single giant LLM prompt returning JSON | GPT-3 | moves reliability problem upstream | GPT-3 |
| Fully autonomous PUFE | GPT-3 | values/authorisation are the user's | GPT-3 |
| Generic template questions / questionnaire up front | GPT-3 | ask gap-derived, minimal, explained questions | GPT-3 |
| LLM declaring "problem understood" | GPT-3 | needs formal exit criteria | GPT-3 |
| User's proposed solution as a mandatory constraint | GPT-3 | T3-N1 | GPT-3 |

---

## 8. Open questions

Stated or deferred by the text:

1. (T1) "What is the smallest set of fundamental reasoning operations?" - tentative 12 primitives in T2 (a "research hypothesis").
2. (T1) Methodology graph: which compose, complement, conflict.
3. (T1) How is a methodology "applied correctly" validated?
4. (T1) Precise definitions of evidence statuses UNKNOWN..VALIDATED - promised, not given.
5. (T2) Behavioural descriptors for MAP-Elites: how to design so they do not hide new dimensions.
6. (T2) Calibration of the quality function in `M*` methodology selection ("would need empirical calibration").
7. (T2) How to measure novelty across seven axes with baselines.
8. (T2) How are hidden/unknown compatibility states in CCA tested?
9. (T2) Domain-specific evaluator plugins for each problem class (CL: first problem class "decides what gets built in stage 5").
10. (T2) Next research artefact: Methodology Atlas, Reasoning and Search Theory, Execution and Composition Spec.
11. (T3) Richer schema types (uncertainty, provenance, evidence quality, temporal validity, relationships, conditional requirements).
12. (T3) Six PUFE research areas.
13. (T3) How to replace gap-priority heuristic with VOI where models exist.
14. (T3) Whether maturity states have transition rules (explicitly "not necessarily a linear progression").
15. (T3) Handling of conditional progression: what exactly travels downstream and how it is enforced.
16. (T3) How PUFE does verification research of user claims (what sources/tools).

Implicit gaps the text does not raise: see weaknesses.

---

## 9. External claims needing verification

| Claim | Where | Note |
|---|---|---|
| NASA explicitly distinguishes verification/validation and provides a trade-study framework (alternatives, evaluation measures, uncertainty ranges, sensitivity analysis, selection criteria) | T1 3.1, 7.3 (cites NASA SE Handbook) | generally true; check edition |
| NIST AI RMF / Generative AI Profile emphasises objective, repeatable testing, measurement uncertainty, independent assessment | T1 7.3, 13.1 | check wording |
| Altshuller Institute TRIZ body of knowledge covers principles, contradiction analysis, ARIZ, system evolution | T1 3.3 | |
| Hypothesis, fast-check support property-based testing | T1 8 | well known; fine |
| Property: MAP-Elites paper "explicitly addresses... illuminating a solution space" | T2 1.1 | check citation |
| FunSearch (program search), AlphaEvolve (algorithm/codebase evolution) pair LLM candidates with automated evaluators and an evolutionary archive | CL; GPT-2 | CL claims "DeepMind's FunSearch and AlphaEvolve use [QD/archive] pattern with LLMs"; GPT-2 softens to "generate-evaluate-evolve"; whether they use MAP-Elites specifically is not established in the slice |
| Novelty search by Lehman and Stanley | CL | well-known; fine |
| "Blueprint First, Model Second: A Framework for Deterministic LLM Workflow" is a real paper; TravelPlanner final pass rate 35.56% vs 18% baseline (same Claude Sonnet 4 backbone), +97.6% relative; constraint violations 275 -> 11 | DS (97.6%, 96.0%); GPT-2 2.1 (35.56, 18, 275 -> 11) | DS says "reducing constraint violations by 96.0%"; GPT-2's 275 -> 11 gives 96.0%, consistent. GPT-2 says it "checked the underlying publication" but the slice shows only citation ids. Verify the paper, the benchmark split (validation vs test), and baseline definition. |
| "COREX" combines OTSM-TRIZ with Six-Box Scheme; applied to adaptive seat design | DS; GPT-2 2.4 | single case study; GPT-2 supplies "Contradiction-Oriented Exploration" expansion (not in DS) - verify the acronym |
| A lunar mission MCDA framework used seven indicators (cost-effectiveness, environmental impact, science value, redundancy, resilience, strategic value, technological feasibility) | DS | |
| "Constraint-governed goal selection" with "identity layer" | DS | unsourced framework; may be a specific paper |
| "One 2026 study reported an 11-14% mean flip rate on repeated pairwise evaluations and found approximately 11 trials necessary to stabilize verdicts" | GPT-2 1.7 | verify study, model(s), setup |
| TRIZ reference states matrix suggestions are statistical and useful principles exist outside the returned set | GPT-2 4.6 | |
| Cynefin domain list with "Confused" as fifth domain (rather than "Disorder") | GPT-2 table; image query says "disorder" | naming varies ("Confusion"/"Disorder"); minor |
| C-K theory four operators C-K, K-C, C-C, K-K; developed by Hatchuel and Weil | GPT-2 2.3 | C-K theory formally has "disjunction" and "conjunction" operators with expansions; GPT-2's labelling of the operators may be a simplification. [inference] verify against Hatchuel and Weil. |
| "Pairwise judgments are far more consistent" than absolute scores | CL | research-supported in general but magnitude not given |
| "Pairwise comparisons 3-5 times with order swapped, majority vote cancels position bias" | CL | contradicted by GPT-2's cited study (needs ~11 trials) |
| "Bradley-Terry / Elo aggregation" | CL | standard |
| "Source Code Agent architecture" is "actively emerging as the frontier of reliable AI systems" | DS | promotional; unsourced |
| "Kubernetes ... " examples | GPT-3 | illustrative only, no factual claim |

---

## 10. Weaknesses

### 10.1 Overarching

1. **"Deterministic" is used in at least four senses without a fixed definition** (T1 6.1 control plane; CL "same manifest same result"; GPT-2 three reproducibility guarantees; GPT-3 table of layers Probabilistic/Hybrid/Deterministic). GPT-2 fixes CL's overclaim, but the user's original aim, "deterministically create a starting map" (U3), is delivered by GPT-3 as "probabilistic interpretation, then deterministic validation" - which does not give a repeatable map: two runs on the same text can yield different decompositions. GPT-3 says so (section 11) but then titles the pipeline "deterministic" again in section 12. The conversation never states what is the invariant (same dossier? same schema-valid dossier? same gate outcome?).
2. **No mechanism for step 1 reliability.** The entire PUFE hinges on semantic decomposition and classification (a) correctly splitting text into typed units, (b) detecting *implicit* assumptions and framing errors. Both are open-ended LLM tasks; the only control offered is "engine validates structure", which catches malformed output, not wrong output. No eval method, no ground-truth set, no inter-annotator agreement target. (T3 sections 7, 11.)
3. **Scope creep.** The slice starts as a problem-solving method and by turn 3 includes epistemology, NLP, requirements engineering, critical thinking, adaptive questioning, and "opportunity discovery". Six research areas (T3 13) are each a field. The conversation never prioritises within PUFE (contrast: GPT-2 gave P0/P1/P2 for the engine; PUFE has none).
4. **Taxonomy bloat.** T3 2.1 has ~45 item types across six groups plus provenance plus epistemic status plus maturity plus contradiction kinds plus gap classes. No claim that this set is MECE or minimal; categories overlap (goal / objective / aspiration / success criterion; assumption / hypothesis / inference; scope boundary / non-goal; dependency appears in both C and F). Two annotators would disagree. [inference]

### 10.2 Turn 1

5. Evidence-status ladder `UNKNOWN -> HYPOTHESIS -> SUPPORTED -> VERIFIED -> VALIDATED` is said to need "precise definitions" and is never defined, then used as if defined (T1 6.2, 8).
6. "Independent evaluators" claimed but all roles may be "the same model" (T1 9, "logical roles, not necessarily separate models"); independence is then only prompt-level - the exact bias CL and GPT-2 later criticise. Not reconciled in T1.
7. 7-stage model in T1 asserts "decisions rules established before evaluation" but also "decision boundaries" computed after; the pre-registration idea is stated once and never developed.
8. Claim "Globally optimal: appropriate exact method establishes optimality within a fully specified mathematical model" - for the open-ended problems in scope this is nearly never reachable; the ladder's top rung is decorative. [inference]
9. The "hidden trade-offs" the user asked for are framed as discoverable by lists of consequence classes (T1 7.2); no method that actually finds unknown unknowns, only prompts to look in categories.

### 10.3 Turn 2

10. CL "same manifest same result" (corrected by GPT-2 4.1) - good, but GPT-2 still keeps CL's "code decides every gate" while allowing "the model can propose transitions" (2.1) - the boundary between a proposed transition and a decided one is not specified beyond "validates against the blueprint's rules".
11. GPT-2 cites a 2026 judge-flip study but the same message prescribes (T2-N12) "repeat judgments where uncertainty warrants it" - no threshold; CL's 3-5 repeats vs ~11 trials is left unresolved.
12. **MAP-Elites fit is asserted, not shown.** The behaviour-descriptor space for open-ended problems (architectures, business strategies) is not measurable by code; GPT-2 flags the risk (T2-N15) but still ranks QD "Core"/P1. Who computes descriptors - an LLM? then QD's diversity guarantee depends on LLM classification (circular w.r.t. determinism). [inference]
13. **C-K as "executable"** is aspirational: the proposal of a "knowledge graph" and "concept graph" with tracked births/expansions has no algorithm; C-K is a descriptive design theory, not a procedure. DS's text claims C-K "defines reasoning as an expansion process" but gives no procedure; GPT-2 does not add one.
14. **Methodology YAML contract** (section 6) names "operations" as free strings; no typed I/O schemas, no way to verify "validation: completeness_review". "Methodology selection as argmax" (9.4) needs a quality function GPT-2 admits is uncalibrated: P2, but MIL is presented as part of the architecture.
15. VOI formulas given without a worked model; GPT-2 notes the prerequisite (probabilities, utility) is exactly what operators rarely have - then makes VOI "Core" and PUFE later asks to use it for question selection. Numbers in the ₹10,000/₹2,000/₹40,000 example are illustrative but read as precise.
16. "Reversibility" and "second-order effects" called "almost always the trade-offs nobody writes down" (CL) - and given "its own analysis model" (GPT-2) - no model defined.
17. DS answer's claim (+97.6%, 96.0%) is a single benchmark (TravelPlanner, 35.56% final pass) - GPT-2 correctly contextualises but still lists "Blueprint-first" as P0 on the strength of one planning benchmark; a different domain (open-ended design) is far from TravelPlanner's closed constraint structure. [inference]
18. Three engines + core + MIL + methodology registry + QD archive + VOI controller: the architecture grows faster than any validation of whether a simpler pipeline would do. No baseline comparison (e.g. a single strong prompt with a checklist) is proposed until "methodology effectiveness benchmarking" (9.5, P2).
19. GPT-2's 12 primitives overlap with the 7 stages and with the PUFE steps later; no mapping from primitives to blueprints.
20. Counterfactual candidates (four classes) are good governance but conflict with "Problem-space novelty" (9.2): reframing is exactly "changing the problem representation" - GPT-2 asks to record when it happens but does not say who authorises it. T3 resolves this (user authority), which shows the turn-2 architecture had a hole.
21. "Engine A/B/C" labelling in v2 omits an explicit Engineering/prototype stage from T1; "Prototype/Simulation/Testing" appears only inside the feedback flowchart.

### 10.4 Turn 3

22. **The pivot reintroduces the problem it names.** PUFE's own verification of user claims requires evidence acquisition (research agents, measurement), i.e. a full solving loop in miniature; the "minimum additional information" (Question C) is a VOI problem but VOI needs a model of the user's utility - which PUFE has not elicited yet. Circular: need the problem model to decide how much problem modelling is enough. [inference]
23. "Problem Maturity" has six named states but no entry/exit tests, no relation to the readiness gate dimensions (12 of them), and no rule saying the gate is monotone in maturity. The gate, maturity model, and dossier `formulation_status` (`provisional`) are three separate representations of "how ready".
24. **Readiness Gate "Conditional" is a escape hatch** that lets an operator pass blocking unknowns by "explicitly accepting" them (T3 9); accepted blocking unknowns then "travel downstream" with no specified enforcement and no consequence if they later prove false except versioned invalidation. Also, who qualifies as "operator" vs "user" is not defined.
25. Gap priority formula `Impact x Uncertainty x Dependency / Cost` multiplies ordinal, unitless quantities and is dimensionally meaningless; explicitly called a heuristic (T3-N24), but the same effort's neighbouring ticket (TaskSpec ticket 17) forbids ordinal arithmetic. [Also see mapping section.] Further, `Uncertainty x Impact` double-counts relative to VOI.
26. The Kubernetes worked example is a software/infra ask the model already knows well, so the demonstration (user "mostly config errors") carries a hidden assumption that decomposition quality in a familiar domain generalises to unfamiliar ones (non-technical, ambiguous, emotional input).
27. The semantic decomposition "must not lose negations, conditions, quantifiers, temporal references" - a requirement, not a mechanism; e.g. the downtime example shows a failure mode but offers no test or constraint that would catch a wrong extraction; text-span references prevent hallucinated provenance but not mis-typing.
28. The Dossier YAML omits most of what the prose requires: text-span references, version history, regime/Cynefin, maturity per item, provenance, stability of IDs across revisions, conditional-acceptance records, alternative formulations' acceptance state. The schema is "initial", but several required invariants (T3-N4, N18) have no field. Contradiction in YAML: `proposed_solutions.accepted_as_requirement` is a boolean but T3 describes a richer lifecycle (proposed / challenged / accepted with reason).
29. `normative_type: hard` for "I don't want to hire additional DevOps engineers" is itself an interpretation of a preference as a hard constraint; no field says who decided it or from which sentence, contradicting the "must not silently decide" rule it states (and "hard/soft" is exactly the thing PUFE is supposed to elicit). Also the user's phrase says "don't want", a preference-grade modal.
30. "Autonomy boundary" (T3 10) says PUFE may "research verifiable claims" but not decide "whether an unverified constraint can be relaxed". Yet reframing (Mechanism/Boundary/Opportunity) in section 6 effectively proposes relaxing constraints and goals - the line between proposing and deciding relies on the label "alternative formulation" and the user's acceptance step; no rate-limit on how many reframes can be pushed to the user (decision fatigue; the same ADHD risk as 15 questions).
31. Claim about forward-feeding: "Validated Problem Dossier" into Layer 1, but Layer 1 itself includes "Problem regime assessment (Cynefin)" and "Kepner-Tregoe problem analysis" from Engine A (T2) - these overlap heavily with PUFE (Kepner-Tregoe is/is-not is a problem-analysis method; PUFE's Problem Frame Analysis). T3 says "Not as a submodule of Problem Intelligence" but does not remove the duplicated methods from Layer 1, so two layers both claim problem analysis.
32. The statement "I think this is a fundamental architectural correction, and arguably one of the most important discoveries we've made" and "deterministic" framing are sycophantic/unsupported superlatives; the content is standard requirements engineering plus LLM wrappers.

---

## 11. Mapping to the TaskSpec effort

Context read: `/home/snoorullah/work/dots/docs/taskspec/map.md` and `GLOSSARY.md`. TaskSpec is a contract for one Task (smallest independently verifiable outcome): eight required fields (id+hash, parent, outcome, assets, base, tests, boundary, size), closed schema, controlled English, Register, Gate, Limits, Run; hierarchy via WorkItem; priority as tiers not scores; no deterministic problem-solving per se. DPSE/PUFE sit one level up: PUFE is how a vague user intent becomes something fit to be a TaskSpec (or a Goal that decomposes into Tasks).

### 11.1 SUPPORTS

| DPSE idea | TaskSpec decision supported |
|---|---|
| T3-N1 do not inherit user's proposed solution as a mandatory constraint (Kubernetes example) | Ticket 02 / GLOSSARY "Task": `outcome` is a verifiable result, not an implementation; "assets vs reference slots" - separating what is changed from what is preferred; also ticket 11 (authoring and approval: Claude drafts from intent, user approves) |
| T3-N2/N3 never silently rewrite the problem; user is authority; original + extracted + alternatives + accept/reject | Map note "Authoring: Claude drafts TaskSpecs from the user's intent... the validator checks both; the user approves"; GLOSSARY `Parent` and ticket 11. A TaskSpec's parent is "the single record above a Task that claims it" |
| T1 invariant: unknown/untested stays unknown/untested (T1-N15e); claim ladder; evidence ledger | Ticket 02 "estimates are the validator's output, never the author's"; ticket 31 "agents may fetch evidence but never author a tier; ungroundable work is `grounding: none`" - the same principle (LLM proposes, deterministic layer owns status) |
| T1-N15 transition rules ("cannot be labelled validated without appropriate evidence") | GLOSSARY `Gate`: "must fail at the Base, pass with a reference solution, fail against a stub... written by the author, never by the executor"; `Base`: "tests must fail at base" |
| CL: constrain LLM role to bounded subtasks; code decides gates; schema validation | Ticket 06/15 notation (typed closed record), 07 vocabulary (clause parser plus register lookup), 13 validator - same layering "LLM proposes, deterministic validator accepts" |
| T3 section 11 layer table (probabilistic interpretation / deterministic structural validation / readiness gate) | Ticket 13 "What does the validator check, and what does it output?" and map "Destination: validator checks a TaskSpec deterministically"; PUFE gate = analogous to the validator's "unfit" verdict (the acceptance: "flags today's 7 failed delegate specs as unfit") |
| T3 Readiness Gate outcomes Blocked / Conditional / Ready | Validator result states; GLOSSARY has no verdict set yet; Run stop reasons (`passed`, `gate_failed`, ...) are an analogue downstream |
| Provenance and stable IDs, traceability `REQ -> SOL -> TEST -> EVID -> DEC` | GLOSSARY `Register` (stable ids), `Ref`, `Parent`; ticket 08 hierarchy |
| T3 versioned dossier, invalidation of downstream results when upstream changes | Map "Task state and history... revision history" (Not yet specified); GLOSSARY `TaskSpec`: "may be revised while the Task endures"; `Ref` immutable pin |
| Gap Register with "blocks further progress" flag | Map note on human-needs optional field (ticket 02 "optional human-needs"); Task `blocks` edge (ticket 08) |
| GPT-3 clarification: ask minimum, gap-derived, explained questions | Map note "Questions go to the user through AskUserQuestion, recommended answer first. One ticket per sitting" (user's own rule) |
| Constraint vs objective distinction (T1-N6); hard / soft separation (DS, CL) | Ticket 02 `boundary` (write/read scope) and `Limits` (hard ceilings) vs objectives; ticket 17 "risk sets the allowance, never the rank" (hard vs preference separation) |
| CL "novelty only in wording is a duplicate" | Ticket 08 `duplicates` edge; ticket 07 vocabulary - dedupe of near-identical specs |
| CL/GPT-2 priority: don't collapse to one weighted score; present frontier; ticket 17 "ordinal arithmetic forbidden; lookup-table tiers" | Direct support: GPT-1 and CL independently reject weighted-sum scoring; TaskSpec's priority model rejects score arithmetic |
| CL "estimate with ranges, never single numbers" | Ticket 16 (reference-class lookup with support labels, not a model), ticket 05 size; ticket 31 "taken as a max and never summed" |

### 11.2 CONTRADICTS (or creates tension with)

| DPSE idea | TaskSpec position | Tension |
|---|---|---|
| T3 Gap Priority formula `Impact x Uncertainty x Dependency / Cost` | Ticket 17 "ordinal arithmetic forbidden" | DPSE multiplies ordinal quantities. TaskSpec would reject the formula; VOI (also in DPSE) is the compliant replacement but needs probabilities |
| T3 Problem Maturity states / gate dimensions as qualitative ordinal ladder | Ticket 17 lexicographic keys and tiers | Fine if used as tiers; conflicts if averaged or "progress" |
| GPT-2/3: free-text taxonomy of ~45 semantic types and 16-section dossier | Ticket 02 "closed schema", eight required fields; ticket 07/20 "growth gated by a human approver"; GLOSSARY `Controlled slot` | DPSE's taxonomy is open, LLM-proposed; TaskSpec requires an approved Register with unapproved words failing. PUFE types would need Register entries |
| T3 PUFE output = Problem Dossier of 16 sections feeding the engine | TaskSpec = one small contract per Task; size limit (ticket 05, "size is the strongest predictor of failure"), `Limits` (specification weight) | A Dossier is large, narrative-adjacent; TaskSpec's central empirical lesson (ticket 14, "7 lineages", size predicts failure) is that big specs fail |
| GPT-1/GPT-2: "Pareto frontier" and decision boundaries produced by the engine | Map "Out of scope": TaskSpecs written by hand or by cheap models; delegate Run executes one Task | The DPSE engine plans and decides at problem level; TaskSpec's Task is the *delegatable unit*, below that. Not a contradiction but a scale mismatch: DPSE has no notion of the Task boundary (smallest independently verifiable outcome) |
| CL: "same manifest same result" | Map "Determinism, executor variance... deferred to experiment" (ticket 03, 26) | TaskSpec explicitly defers determinism claims to experiment; DPSE asserts them (GPT-2 fixes some) |
| T3 PUFE is "living" and persistent throughout lifecycle | TaskSpec: Task has "exactly one current TaskSpec"; revised while Task endures; history unspecified | Compatible; but PUFE's continuous reinterpretation implies a high revision rate; TaskSpec has no revision-trigger rule |
| Methodologies "free" by LLM (TRIZ etc.) as engine ops | TaskSpec controlled vocabulary: MUST/MUST NOT only, no MAY (ticket 29: "drop all five [RFC 2119 words] with a named replacement each") | DPSE uses "should/may" informally everywhere; any DPSE-derived spec language must use only MUST/MUST NOT |
| PUFE "alternative formulations... accepted/rejected" with many options | Ticket 11 authoring and approval; Map "Claude drafts from user intent... the user approves" | Compatible, but decision-fatigue: TaskSpec approves one draft, DPSE proposes up to five reframes per problem (T3 6) |

### 11.3 EXTENDS

| DPSE idea | TaskSpec ticket extended | How |
|---|---|---|
| PUFE as a layer upstream of TaskSpec authoring | Ticket 11 "authoring and approval"; Map "Authoring: Claude drafts TaskSpecs from the user's intent" | Gives a structured procedure for "from intent": decomposition into typed units, assumption/gap detection, readiness gate, then spec drafting. A TaskSpec author could use PUFE's classes to classify intent sentences before mapping to the eight fields |
| Seven failure modes of user intent (T3 intro), user-state table (T3 3) | Ticket 14 (why delegates failed: 7 lineages), ticket 02 | Adds a taxonomy of *upstream* causes (wrong problem) distinct from delegate-execution causes; TaskSpec's failures were mostly size/ambiguity at Run level. PUFE targets the earlier failure: asked the wrong thing |
| Gap Register (id, why it matters, verifiable?, method, evidence, impact, cost, blocking) | Ticket 02 optional "human-needs"; ticket 08 `blocks` edge; ticket 12 one task system | A richer "unknown" record that could back an owner-step/decision ticket (per ERP tracking). [inference] |
| Readiness Gate as a pre-dispatch check | Ticket 13 validator; map acceptance ("flags... unfit") | Adds a pre-validator question: "is this the right Task?" vs the validator's "is this Task well-formed and small enough?". Validator checks form; PUFE checks fitness-for-purpose |
| Assumption registry / claim-status lifecycle | Ticket 31 grounding impact: "agents may fetch evidence but never author a tier"; ticket 27 refs and pins | The claim lifecycle (extracted -> verification requirement -> evidence -> assessed -> status) is exactly the pattern for ticket 31 grounding (`grounding: none` = unverifiable) |
| Methodology registry/contract (YAML: purpose, prerequisites, inputs, outputs, validation, limitations) | GLOSSARY `Register` (append-only terms/approved words); Ticket 07/15/32 notation and harness language | A parallel: a registry of "how to do X" with preconditions and exit conditions; could inform subtype specs (ticket 10) - each subtype as a blueprint with preconditions |
| Blueprint-first execution (Source Code Agent) | Ticket 22/23/25 experiment harness and loop; ticket 32 harness language | Gives a published precedent (if verified) for "code controls path, LLM bounded sub-tasks", i.e. the harness/validator architecture; also candidate arm vs free-text baseline |
| MIL: record methodology effectiveness over time | Ticket 21 experiment method (arms vs baseline, win bar); ticket 16 reference-class estimator | "Methodology effectiveness benchmarking" is the same loop as ticket 21; DPSE gives the metrics vocabulary (constraint adherence, diversity, calibration, reproducibility, decision stability) |
| Evidence status ladder and claim ladder | Gate states; Run stop reasons | Could be mapped onto typed Task evidence states (not currently specified) |
| Dossier versioning with invalidation of downstream results | Map "Task state and history"; ticket 12/18 tracker unification | A model for "when the parent revises, which child Tasks are invalidated" - the `supersedes` edge (ticket 08) plus staleness propagation, which TaskSpec lacks |
| Contradiction taxonomy (7 kinds) | Ticket 13 validator checks; ticket 08 edge `blocks` acyclic | A catalogue of checkable conflicts across a set of specs (e.g. two Tasks with conflicting write scope); only partly deterministic |

### 11.4 Concepts TaskSpec lacks entirely

1. **Problem/intent-level representation above the Goal level.** TaskSpec's hierarchy (ticket 30 WorkItem types) begins at a Goal/Sprint; nothing for "the user's raw statement" or whether the problem is right.
2. **Epistemic status of spec claims** (verified / asserted / assumption / unknown) per field. TaskSpec records `grounding` for impact only; other fields (e.g. `outcome` premise, `base` description for non-code) have no epistemic marker.
3. **Assumption registry and assumption graph** (what must be true for this Task to make sense; dependency of Task on unverified assumptions).
4. **Contradiction detection across requirements** within or between specs.
5. **Problem reframing / alternatives register** (alternatives to the Task itself, recorded not silently replaced); TaskSpec has `supersedes`/`duplicates` but not "alternative formulation of the same outcome".
6. **Problem-regime classification (Cynefin)**: not every request is a Task candidate; complex problems should yield experiments (probe-sense-respond), not a TaskSpec with tests. TaskSpec assumes every unit has a verifiable outcome; ticket 01 defers "non-code atom". DPSE offers a route: if the regime is complex, emit a "safe-to-fail experiment" item.
7. **Value of Information / ask-or-act decision** (whether to clarify or proceed) - TaskSpec has "human-needs" but no rule for when to ask.
8. **Counterfactual candidate classes** (diagnostic vs conditional vs admissible) - relevant to scope relaxation in specs.
9. **Metareasoning budget** - TaskSpec sets budgets on Runs, not on pre-spec investigation.
10. **Counterexample-driven refinement**: preserving counterexamples from failed Runs as new tests/requirements. TaskSpec ticket 14 "ten remaining gaps filed as notes" partially covers; no mechanism.
11. **User-state model** (knows symptoms vs knows outcome vs knows solution): affects how Claude drafts a TaskSpec from intent (ticket 11); nothing in TaskSpec.

### 11.5 Quick cross-reference of names

| DPSE name | Nearest TaskSpec term |
|---|---|
| Problem Dossier | none (TaskSpec parent chain above Task; closest is the `Parent` WorkItem's spec) |
| Requirement Ledger / Constraint model | `Limits`, `Boundary`, `Gate` |
| Assumption Register | none |
| Evidence Ledger / Evidence registry | none (ticket 31 grounding evidence is narrow); Run records stop reasons |
| Candidate Specification | TaskSpec (post-PUFE, per candidate) - note DPSE's "candidate" = a solution; TaskSpec's "Task" = a unit of work; do not conflate |
| Run manifest | Run (budget, stop reason) plus Register version recorded in TaskSpec |
| Methodology registry | Register (terms and approved words) - different content |
| Execution blueprint | TaskSpec renderer (spec-to-prompt) / harness language (ticket 32) |
| Operator | user (and Claude as author) |
| Readiness gate | validator verdict (ticket 13) plus human approval (ticket 11) |
| Decision package / trade-off card | none (TaskSpec has no multi-option decision output) |

---

## Appendix: quick checklist of everything a designer might otherwise miss

- Seven user-failure modes; five user states; six maturity states (T3).
- Counterfactual four-class split; hard vs assumed two axes (T2).
- Three reproducibility guarantees (T2).
- Three automation levels L1/L2/L3 (T2).
- Rule: PUFE keeps original formulation; user accepts/rejects reframes (T3).
- Rule: LLM proposes, engine validates, user decides values (T3).
- Assumption graph with per-node/edge status (T3).
- Gap register fields and Blocking/Material/Optional (T3).
- Evidence lifecycle five steps; seven claim types (T3).
- Gate dimensions (12) and outcomes (3) (T3).
- Layer table with execution model per layer (T3).
- First governing principle verbatim (T3-N21).
