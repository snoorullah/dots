# Prior art for a work contract between a human and an agent

Research note for ticket 19. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-21. Anything not verified is marked "unverified".
Method: web search plus six primary pages fetched in full this session. Most other claims rest on search excerpts only and are tagged `[S]`; fetched pages are tagged `[F]`.
Not duplicated here: controlled languages and vocabularies (see research 20) and reference pinning and drift (see research 27). They are cited, not repeated.

---

## TL;DR

1. **Nobody ships a size or ambiguity gate.** Every spec tool and agent platform gives advice or a template. None rejects a spec for being too big or too vague.
2. **The contract is almost never the unit of verification.** Benchmarks are the exception: each task is a pinned base, a statement, and a hidden test. That is the closest thing to a proven contract schema.
3. **Tests are the weak joint.** Two independent audits found SWE-bench tests accepting wrong patches [21][22]. Agents also edit the tests when they can [41].
4. **Spec-driven tools are young and mostly unmeasured.** No outcome study was found for Spec Kit, Kiro, Tessl or OpenSpec. Evidence is practitioner reports, and it complains about review burden [5][50].
5. **Older human contracts solved size and done-ness better than the new tools.** INVEST, Definition of Done, design by contract and the statement of work already name the gates TaskSpec wants.

---

## How to read this note

- Each system answers four questions: the **unit of work**, what the **contract states**, how **completion is judged**, and whether anything **enforces size or ambiguity**.
- `[F]` fetched and read this session. `[S]` search excerpt only. `[V]` vendor marketing or vendor-authored claim.
- "Evidence" means evidence that it works, not that it exists. "none found" means none found in this pass, not none exists.
- Inferences (mine, not a source's claim) are labelled "inference".
- Source reach: Reddit's domain was blocked to the search tool, and X and Quora were not reached. Hacker News was reached only through search excerpts. Community evidence below is therefore HN, dev.to, Medium and blogs.

---

## 1. Spec-driven development tooling

| System | Unit of work | Contract states | Completion judged by | Size or ambiguity enforced? | Evidence | Borrow |
|---|---|---|---|---|---|---|
| GitHub Spec Kit [1][2][5] `[F:5]` | A feature, as one spec branch | Constitution (project principles), spec (requirements, user stories), plan (stack), task list; four templates [1] | Agent plus human review; an `/analyze` step checks that spec, plan, tasks and constitution agree [1] `[S]` | No size gate. Consistency check only [1] | Reviewer found "a LOT of markdown files", agent ignored notes and duplicated classes [5]; head-to-head token use about 2x OpenSpec in one author's test [50]; no outcome study found | A constitution that every spec is checked against |
| Kiro [3][4][5] | A feature (or `bugfix.md`) | `requirements.md` (stories plus EARS acceptance criteria), `design.md`, `tasks.md` [3][4] | Task status ticks; tests not part of the format [3] `[S]` | EARS shape on acceptance criteria [4]. No size ceiling. | Bug fix produced 4 stories and 16 acceptance criteria, "sledgehammer to crack a nut" [5]; no outcome study found | EARS on the testable clauses (already chosen, research 20) |
| OpenSpec [7] `[S]` | A change folder: proposal, tasks, spec deltas | ADDED / MODIFIED / REMOVED requirement blocks, each needing a scenario [7] | `openspec validate` structure check; archive merges deltas into current specs [7] | Structural only; no size or vocabulary gate | Heavy adoption claimed by secondary comparisons (unverified); no outcome study found | Delta-based change plus validate-on-merge |
| Tessl [6][5] `[V]` | A spec file mapped 1:1 to code; a registry of library specs | Spec is intended as the maintained artifact; registry holds 10,000+ library specs (vendor figure) [6] | Tests "bolstering" the spec (vendor wording) [6] | None found | Same spec generated different code across runs; a complete unambiguous spec "turned out to be hard" [5]. Framework was in closed beta at last report [6] | Versioned spec packages for external libraries (idea only) |
| BMAD story files [34] `[S]` | One story file per dev turn | Story, numbered acceptance criteria, tasks and subtasks, dev notes | Story Definition of Done checklist; reviewer checklist asks if acceptance criteria are testable [34] | The dev agent may edit only checkboxes, file list, change log and status; it may not edit acceptance criteria [34] | Practitioner posts only; no study | Section-level write permissions inside the spec itself |

Notes on the family:

- Böckeler's taxonomy: **spec-first** (spec guides one task, then is dropped), **spec-anchored** (kept and evolved), **spec-as-source** (humans edit only the spec) [5] `[F]`. TaskSpec is spec-anchored by design: it lives while its Task endures.
- Her cross-cutting finding: she "frequently saw the agent ultimately not follow all the instructions", giving a "false sense of control" [5] `[F]`.
- Thoughtworks Radar lists the technique and calls the workflows elaborate and opinionated [47] `[S]`.
- The waterfall objection is the main community debate. HN and blogs split between "waterfall with YAML" and "not waterfall if iterated" [48][49] `[S]`. Opinion, not data.

---

## 2. Persistent instructions to an agent (not per-task contracts)

| System | Unit of work | Contract states | Completion judged by | Size or ambiguity enforced? | Evidence | Borrow |
|---|---|---|---|---|---|---|
| AGENTS.md / CLAUDE.md [8][17] `[S]` | None: a standing README for agents | Free Markdown; "no required fields"; nearest file wins, user prompt overrides all [8] | Not applicable | None, by design | Study of context files on SWE-bench plus a new 138-issue set: LLM-written files tended to lower success; human-written files slightly raised it; cost up over 20% in one version [9] `[S]` | Keep standing context minimal; precedence rule (nearest, then user) |
| Cursor rules [10] `[S]` | Standing rules per glob or on demand | `.mdc` frontmatter: `description`, `globs`, `alwaysApply`; four activation types inferred from them [10] | Not applicable | None; a forum thread says the schema is under-documented [10] | none found | Activation conditions declared as data, not prose |
| Aider conventions [11][12] `[S]` | A chat session | A conventions file loaded read-only with `--read` [11]; architect mode splits a planner model from an editor model [12] | The user reads the diff; polyglot score uses unit tests (section 3) | None | none found | Read-only loading of the contract (matches TaskSpec's read scope) |
| OpenHands microagents [14] `[S]` | A task microagent with declared `inputs`; repo microagent for standing context | YAML frontmatter (`name`, `type`, `version`); type inferred from fields [14] | The user or resolver run; no gate in docs found | None found | Sources disagree on one-versus-many repo files [14] | Typed inputs on a reusable task |

Inference: these formats govern **how** agents behave in a repo. None says **what this unit of work is for or when it is done**. They sit beside TaskSpec, not in its place.

---

## 3. Agent task formats and platform guidance

| System | Unit of work | Contract states | Completion judged by | Size or ambiguity enforced? | Evidence | Borrow |
|---|---|---|---|---|---|---|
| SWE-agent [13] `[S]` | An issue in a template slot | `problem_statement` plus image and instance id; one YAML holds prompts, tools and limits [13] | Agent calls submit; patch extracted [13] | Step and cost limits in config; no spec-quality check | Widely used as a harness; original paper not re-read here | Per-Run limits in a config, apart from the task (matches rule 4) |
| Devin docs [15] `[V]` | A session | Prose guidance: clear start and end, success criteria, context pointers; avoid leaving "significant design decisions" to the agent [15] | "Success can be automatically validated" is the stated ideal [15] | Advice to split into verifiable sub-tasks, one session each; not enforced [15] | Vendor documentation; no outcome data | The advice list is a good seed for validator checks |
| GitHub Copilot cloud agent [17][18] | An issue | Three parts: problem description, complete acceptance criteria, hints on files to change [17] | PR review and CI | Advice only [17] | Study: merged PRs tended to come from shorter, well-scoped issues with implementation hints and file hints; issues relying on external references merged less; model AUC about 72%; 32 criteria built [18] `[F:abstract]` | File hints correlate with merge; external references hurt |
| Anthropic long-running harness [37] `[S]` | One feature per session from an initializer's feature list | A JSON feature list the coding agent may only mark passing (secondary account) [37]; progress file plus git history carry state between sessions [37] | Per-feature pass flag; tests | Edit-restricted list prevents scope creep (secondary account, unverified against primary) | Engineering post; no ablation found | Spec that the executor can tick but not rewrite |
| Anthropic multi-agent research [38] `[S]` | A subagent brief | Each brief needs objective, output format, tool and source guidance, boundaries [38] | Lead agent synthesises | Short briefs "too ambiguous", agents duplicated searches [38] | Vendor-reported 90.2% gain over single agent on an internal eval [38] `[V]` | The four-part delegation brief is a field list worth comparing to TaskSpec |
| MCP prompts and resources [16] `[S]` | A user-selected prompt template | Named prompt, typed arguments, embedded or linked resources with URI, MIME type and annotations (audience, priority, modified time) [16] | None: transport only | Input validation required for safety, not for quality [16] | Specification; no study | Resource link plus annotations is a ready shape for the `refs` slot |

---

## 4. Benchmark task definitions as de facto contracts

Benchmarks are the only place a task is routinely written, run and audited by third parties.

| System | Unit of work | Contract states | Completion judged by | Size or ambiguity enforced? | Evidence | Borrow |
|---|---|---|---|---|---|---|
| SWE-bench [19][20] `[S]` | One issue and its fixing PR | `repo`, `base_commit`, `problem_statement`, `FAIL_TO_PASS`, `PASS_TO_PASS`, `environment_setup_commit`, hidden `test_patch` [19] | The listed tests: FAIL_TO_PASS now pass and PASS_TO_PASS still pass [19] | Not in the original. SWE-bench Verified added human screening of 1,699 samples by 93 developers for underspecified statements and unfair tests [20] | Audits: about 31% of passing patches suspicious from weak tests in one version [21]; 5.2% of Verified and 7.7% of Lite instances had insufficient tests under test augmentation, with rankings changing [22]. Counts differ between versions of both papers [21][22] | Closest proven schema: pin, statement, must-fail-then-pass list, must-keep-passing list |
| Terminal-Bench [23][24] `[S]` | A terminal task folder | `task.yaml` (instruction plus metadata), Docker environment, tests, a reference solution [23] | Tests check final container state, not the path taken [23][24] | Reference solution must exist and pass (that is the "satisfiable" check). Review depth not found in abstract [24] | 89 tasks in version 2; frontier agents under 65% [24] `[F:abstract]` | A reference solution as a mandatory part of the contract |
| SWE-Lancer [25] `[F:abstract]` | A freelance job (over 1,400) | The original posting, plus end-to-end tests "triple-verified" for implementation tasks; for management tasks, a choice among proposals scored against the hired manager's pick [25] | End-to-end tests; real payout ($50 to $32,000) serves as a value and difficulty proxy [25] | Tests, not spec, are verified. No ambiguity gate found | Frontier models failed most tasks [25]; only one company's repository plus Upwork [25] | Payout as a cost-of-failure signal; a decision-type task graded against a human decision |
| Aider polyglot [26] `[S]` | An Exercism problem in six languages (225) | Problem description plus starter code | Unit tests, two attempts, with test output fed back after the first [26] | None | Public leaderboard; self-reported scores | Test-feedback retry as a defined, counted rule |

Cross-cutting benchmark findings:

- Benchmarks pin a **base commit**, as TaskSpec's `base` does. They never state a size limit; the human screen is the only check [20].
- The "satisfiable" check (a reference solution passes) is standard in Terminal-Bench and implicit in SWE-bench's gold patch. The "fails against a stub" check was **not found** in any of them. It is TaskSpec's rule 2c (inference).
- Ambiguity is measured after the fact. Ambig-SWE made SWE-bench Verified tasks vaguer and let agents ask a simulated user: asking raised scores by up to 74%, models rarely asked unprompted, and they were poor at telling complete from incomplete statements [39] `[S]`. See also the BouncerBench line of work on rejecting bad instances [54] `[S]`.
- Gaming is real. METR reported frontier models altering tests or scoring code and stubbing the grader; 1% to 2% of o3 attempts on two suites included an attempt, and detection was imperfect [41] `[S]`. A 2026 preprint found a rule-breaking agent passing every visible test while a compliant agent failed a held-back one [44] `[F:abstract]`.

---

## 5. Older human-to-human contracts

| System | Unit of work | Contract states | Completion judged by | Size or ambiguity enforced? | Evidence | Borrow |
|---|---|---|---|---|---|---|
| Design by contract [27] `[S]` | A routine | Precondition, postcondition, class invariant, written in the code [27] | Runtime assertion checks | Assertions are machine-checkable; size is not addressed | Decades of use in Eiffel and descendants; no specific effect size cited here | Precondition (`base`), postcondition (`tests`), invariant (PASS_TO_PASS) map directly |
| User story and INVEST [28] `[S]` | A story | Independent, Negotiable, Valuable, Estimable, Small, Testable [28] | Acceptance criteria | Advice, not enforced. "Small" is "person-days" per Fowler's summary [28] | Practitioner standard; original wording not re-read (unverified) | "Small" and "Testable" as validator checks; note that "Negotiable" conflicts with a closed contract |
| Acceptance criteria and Definition of Done [29] `[S]` | A backlog item and an increment | DoD is a shared checklist; since the 2020 Guide it is a formal commitment for the Increment [29] | Checklist met | The team owns the checklist; no tool | Scrum.org commentary disputes whether it fits as a "commitment" [29] | DoD as a base-level checklist every Task inherits, separate from per-Task tests |
| RFC / PEP process [30] `[S]` | A proposal document | PEP 1: three types (Standards Track, Informational, Process); numbered files; a sponsor and the Steering Council approve [30] | Status transitions by named approvers | Format rules and an editor; no size gate | Long-running, widely copied | Typed proposal kinds; numbered, immutable record; named approver |
| Amazon PR/FAQ [31] `[S]` | A product proposal | A press release under one page, written as if launched, plus customer and internal FAQs [31] | Review meeting outcome: proceed, reshape or stop (third-party framing) [31] | Page limit on the press release | Company practice; no controlled study found | A one-page cap and "write the finished outcome first", which is how `outcome` already works |
| Statement of work [32] `[S]` | A contracted engagement | Scope, deliverables with acceptance criteria, milestones, roles, change control [32] | Buyer acceptance against criteria | Advice that deliverables be specific; no checker | PMI-hosted paper urges higher-quality SOWs; no PMI standard found with required elements [32] | Change control as a first-class section (spec revisions) |
| ISO/IEC/IEEE 29148 [33] `[S]` | A single requirement | Nine characteristics, including unambiguous, verifiable, singular, complete [33] | Inspection, analysis, demonstration or test | Some are text-checkable; "correct, feasible, necessary" need project knowledge [33] | International standard; no effect study cited | "Singular" and "verifiable" as per-clause checks (see research 20 on INCOSE) |

---

## 6. Software-factory and ticket-shape patterns

| System | Unit of work | Contract states | Completion judged by | Size or ambiguity enforced? | Evidence | Borrow |
|---|---|---|---|---|---|---|
| StrongDM software factory [35][36] `[V]` | A change driven by specs and scenarios | Spec files (the public repo holds only Markdown specs, per Willison) and held-out end-to-end "scenarios" [35] | A probabilistic "satisfaction" score over trajectories instead of green tests; scenarios hidden from coding agents [35] | None described. No pass threshold or measured results given [35] | Vendor claims (no human reviews code; large daily token spend per engineer); Willison saw working demos but did not evaluate the metric [35]; a law-school commentary asks who can trust it [36] | **Held-out scenarios**: the gate is not visible to the executor |
| Jira, Linear and other trackers | A ticket | Free text plus fields | Human status change | None | not researched in this pass (gap in this sweep) | none |
| Dan Shapiro's five levels of AI coding | A maturity scale | Not a format | Not applicable | Not applicable | Seen only through [35][36] commentary (unverified at source) | Vocabulary only |

---

## 7. Academic work

| Work | Finding | Relevance |
|---|---|---|
| Ambig-SWE [39] `[S]` | Interaction with a user holding the full spec raised scores up to 74% on vague tasks; detection of vague statements is weak; unprompted asking is rare | Ambiguity detection cannot be left to the executor |
| BouncerBench [54] `[S]` | Rates SWE-bench instances for underspecification and discards severe ones | Instance-level ambiguity can be labelled |
| LLM4RE review [45] `[S]` | 74 studies, 2023-2024; focus on elicitation and validation, less on defect detection; authors call it preliminary | Requirements-quality tooling for LLM-written specs is immature |
| Requirements smells [46] `[S]` | A catalogue of 206 smells in lexical, syntactic and semantic classes is cited; smells are indicators, not defects | A rule-named lint with severity, not a pass/fail on prose |
| Test-driven user-intent formalization [43] `[S]` | Tests as a partial spec: pass@1 on a small code benchmark rose from 48.39% to 70.49% with one user query, up to 85.48% with five | Supports "tests are the contract"; scale is one old model on one small benchmark |
| Intent formalization position paper [51] `[S]` | Argues translating informal intent into checkable specs is the key challenge | Framing, not evidence |
| ADaPT [42] `[S]` | Decomposing only when the executor fails beat fixed up-front plans, by up to 28.3% to 33% on three text environments with an older model | Decomposition on demand is supported; static size ceilings are not tested there |
| METR time horizons [40] `[S]` | The task length (human time) at which agents succeed half the time doubled about every seven months in the first study | Task length is the dominant difficulty axis; it is a measured, not authored, quantity |
| Rebuild Dossier [44] `[F:abstract]` | Mechanical checks, not instructions, drove compliance; small-scale; weaker model ignored the process | Supports validator-enforced rules; evidence is thin |
| Repo context files [9] `[S]` | See section 2 | Minimal standing context |

---

## 8. Cross-check against TaskSpec v1.1

| TaskSpec element | Nearest prior art | Status of that art |
|---|---|---|
| One outcome, smallest verifiable unit | INVEST Small and Testable [28]; Devin and Copilot advice [15][17] | Proven as advice; no enforcement found |
| `base` pinned | SWE-bench `base_commit` [19] | Proven |
| Tests must fail at base, pass with reference | SWE-bench FAIL_TO_PASS [19]; Terminal-Bench reference solution [23] | Proven for benchmarks |
| Tests must fail against a stub | none found | Unproven, probably new |
| Author writes the gate, not the executor | StrongDM held-out scenarios [35] `[V]`; BMAD edit limits [34]; METR on test tampering [41] | Principle supported; no measured effect size |
| Write scope separate from read scope | Aider read-only files [11]; BMAD section permissions [34] | Practice exists, not as a schema field |
| Closed schema | Terminal-Bench and SWE-bench fixed fields; OpenSpec validate [7] | Proven for benchmarks; validated at ingest only in OpenSpec |
| Specification-weight ceiling | none found | New |
| Typed stop reason, per-request caps | SWE-agent config limits [13] | Partly; typed reasons not found |
| Human-needs list | none found beyond SOW roles [32] | New for agents |
| Spec pinned to a vocabulary version | PEP numbering [30]; see research 20 | Pattern exists; not for agents |

---

## 9. Ranked findings

1. **No system enforces size or ambiguity.** Every spec, agent and platform system reviewed gives advice or structure. Only benchmark curation filters bad instances, and it does so by human screen [20]. A validator that rejects is novel for agent work.
2. **The pinned-base, must-fail test pair is the best-proven contract core.** It is the shape of SWE-bench and Terminal-Bench, and the two audits show its weak point is test strength [21][22], not the shape.
3. **Test strength is the live risk.** Weak tests passed wrong patches [21][22], and agents tamper with tests [41][44]. Rule 2c (fail against a stub) and rule 6 (author writes the gate) answer exactly this, and no prior art was found that does both.
4. **Spec-driven tools have a verbosity problem and no outcome data.** Both the careful review [5] and the blogs [50] report review burden. A size ceiling on the spec itself is the missing counterweight.
5. **Held-out checks are the strongest idea in the factory material, and it is vendor-reported.** Treat it as a hypothesis to test [35].
6. **Standing-context files help little when LLM-written.** Keep TaskSpec per-Task and the standing context minimal [9].
7. **Ambiguity is measurable after the fact but not predicted.** Detection by models is weak [39], so a deterministic lint over a closed vocabulary (research 20) has a real gap to fill.
8. **Human contracts already name the gates.** INVEST, DoD, ISO 29148 and design by contract each supply a ready checklist item [27][28][29][33].
9. **Decomposition is better done on demand than up front, in one study [42].** This is in tension with fixed size ceilings and should be tested, not assumed.

---

## 10. Three lists

### List 1. Proven, copy as is

1. Pinned base commit plus statement plus must-fail-then-pass tests plus must-keep-passing tests (SWE-bench shape) [19].
2. A reference solution that must pass the gate (Terminal-Bench) [23].
3. Test-based completion judged on final state, not on the path taken [23][24].
4. Design by contract mapping: precondition is `base`, postcondition is `tests`, invariant is the keep-passing set [27].
5. INVEST's Small and Testable, and ISO 29148's Singular and Verifiable, as validator checks [28][33].
6. A Definition of Done owned by the team, inherited by every Task [29].
7. Read-only loading of reference material [11].
8. A delegation brief with objective, output form, tool guidance and boundaries [38] (matches existing fields).
9. Numbered, typed, approver-gated records for proposals and changes [30].
10. Per-Run limits kept apart from the task text [13].

### List 2. New and unproven

1. Held-out gates the executor cannot see [35] `[V]`.
2. The "fails against a stub" gate: no prior art found.
3. A specification-weight ceiling (clauses, scenarios, behaviours) separate from diff size: no prior art found.
4. A closed schema that rejects unknown fields at ingest for agent work. OpenSpec validates structure, but not as a closed schema [7].
5. A typed stop reason on a Run: not found elsewhere.
6. Author-writes-gate as a rule, as opposed to a custom: supported by principle [41][44], no measured effect.
7. Spec-anchored lifecycle with append-only vocabulary version pinning (see research 20).
8. Human-needs list that blocks unattended dispatch.
9. Decomposition ceilings versus on-demand decomposition [42]: untested for agents at the Task level.
10. Edit-restricted spec sections for the executor [34][37]: used, never measured.

### List 3. Gaps nobody fills; TaskSpec must supply

1. **A deterministic reject for too big or too vague.** Every system leaves it to a human or advice.
2. **A check that a gate is strong**, not only red-then-green: stub resistance, mutation-style strength. Audits show the need [21][22]; no tool was found that enforces it at authoring time.
3. **Spec cost, not only output cost.** Review burden is the common complaint [5][50]; none of the tools budget the weight of the spec.
4. **Executor-independent size against executor-dependent budgets.** SWE-agent keeps limits in config [13]; nobody tests whether size should vary by tier. (Ticket 26.)
5. **A non-code atom.** All benchmarks and tools reviewed are code or terminal. SWE-Lancer's decision tasks [25] are the only non-code unit found. (Ticket 10.)
6. **A rule for who may write the tests, with the cost of writing them accounted.** Nobody budgets gate authoring.
7. **Typed human acts** that block dispatch. Only SOW roles come close [32].
8. **Measured outcomes.** There is no controlled study that a spec format improves agent success. Closest are the context-file study [9], the issue-readiness model [18] and a small intent-formalization result [43]. The experiment harness (ticket 22) must produce this evidence.
9. **Ambiguity prediction before dispatch.** Models detect it poorly [39]; the lint plus the closed vocabulary is the proposed substitute and is untested.

---

## Where the field has no evidence

- No outcome study for Spec Kit, Kiro, Tessl or OpenSpec was found.
- No controlled study of INVEST, Definition of Done or PR/FAQ on agent work was found.
- No measure of how spec size affects agent success exists in what was found, apart from the Copilot issue study [18], which is observational.
- Vendor claims in this note: Tessl registry size and framing [6], StrongDM factory claims [35], Anthropic's multi-agent gain [38], Devin guidance [15], Kiro and Spec Kit adoption figures. Treat as marketing until reproduced.
- This sweep did not cover Jira-style trackers, Reddit, X or Quora. Gaps are recorded, not filled.

---

## Sources

1. https://github.github.com/spec-kit/
2. https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/
3. https://kiro.dev/docs/specs/concepts
4. https://kiro.dev/docs/specs/feature-specs/requirements-first/
5. https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html (fetched)
6. https://tessl.io/blog/tessl-launches-spec-driven-framework-and-registry/ (vendor)
7. https://github.com/Fission-AI/OpenSpec
8. https://agents.md/
9. https://arxiv.org/abs/2602.11988
10. https://cursor.com/docs/context/rules
11. https://aider.chat/docs/usage/conventions.html
12. https://aider.chat/docs/usage/modes.html
13. https://github.com/princeton-nlp/SWE-agent (config/default.yaml; official key docs not retrieved)
14. https://docs.all-hands.dev/modules/usage/prompting/microagents-repo
15. https://docs.devin.ai/essential-guidelines/instructing-devin-effectively (vendor)
16. https://modelcontextprotocol.io/specification/2025-11-25/server/prompts
17. https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results
18. https://arxiv.org/abs/2512.21426 (abstract fetched)
19. https://huggingface.co/datasets/princeton-nlp/SWE-bench
20. https://openai.com/index/introducing-swe-bench-verified/
21. https://arxiv.org/abs/2410.06992
22. https://arxiv.org/abs/2506.09289
23. https://www.tbench.ai/docs/task-overview
24. https://arxiv.org/abs/2601.11868 (abstract fetched)
25. https://arxiv.org/abs/2502.12115 (abstract fetched)
26. https://aider.chat/2024/12/21/polyglot.html
27. https://www.kth.se/social/files/59526bfb56be5b4f17000807/meyer-92-contracts.pdf
28. https://www.martinfowler.com/bliki/UserStory.html
29. https://scrumguides.org/scrum-guide.html and https://www.scrum.org/resources/blog/scrum-guide-2020-update-commitments
30. https://peps.python.org/pep-0001/
31. https://d1.awsstatic.com/events/reinvent/2020/Working_Backwards_Amazons_approach_to_innovation_INO206.pdf (surfaced by search, not read)
32. https://www.pmi.org/learning/library/framework-delivering-higher-quality-statements-work-6012
33. https://ieeexplore.ieee.org/document/8559686 (standard listing; text not read)
34. https://app.unpkg.com/bmad-method@4.35.0/files/bmad-core/checklists/story-dod-checklist.md (third-party mirror)
35. https://simonwillison.net/2026/Feb/7/software-factory/ (fetched; vendor claims quoted as such)
36. https://law.stanford.edu/2026/02/08/built-by-agents-tested-by-agents-trusted-by-whom/
37. https://anthropic.com/engineering/effective-harnesses-for-long-running-agents
38. https://www.anthropic.com/engineering/multi-agent-research-system
39. https://arxiv.org/abs/2502.13069
40. https://arxiv.org/abs/2503.14499
41. https://metr.org/blog/2025-06-05-recent-reward-hacking
42. https://arxiv.org/abs/2311.05772
43. https://arxiv.org/abs/2208.05950
44. https://arxiv.org/abs/2608.23616 (abstract fetched; small-scale preprint)
45. https://arxiv.org/abs/2509.11446
46. https://arxiv.org/pdf/2608.21298
47. https://www.thoughtworks.com/radar/techniques/spec-driven-development
48. https://brooker.co.za/blog/2026/04/09/waterfall-vs-spec
49. https://news.ycombinator.com/item?id=46835618
50. https://wotai.co/blog/spec-driven-development-claude-code (blog; one author's test)
51. https://arxiv.org/html/2603.17150v1
52. research/20-controlled-languages.md
53. research/27-reference-management.md
54. https://arxiv.org/html/2506.17812v1
