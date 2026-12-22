# Knowledge note: Delegation and model routing

Sources (all under `/home/snoorullah/work/dots/.scratch/explainer/src/`):
- `orchestration/model-routing.md` (routing rules)
- `taskspec/nix/pkgs/model-bench/README.md` (the bench and delegate runner)
- `taskspec/docs/taskspec/research/14-why-delegates-failed.md`
- `taskspec/docs/taskspec/research/16-estimating-agent-work.md`

Product-stack names are generalised on purpose: "local runner", "cloud broker", "coding harness".

---

## 1. Plain-language summary

The factory has a scarce, expensive resource: the strongest AI models, which are rationed by a weekly limit. Most work does not need them.

So the factory runs like a kitchen brigade.
- A **head chef** (top tier) decides what to cook and tastes the result.
- **Line cooks** (cheap models) do the chopping from a written recipe.
- A **checker** (a deterministic test) decides if the dish is acceptable. Nobody's opinion counts, only the test.

Cheap models run either on the owner's own graphics card (free) or, when that is busy, as the same model in the cloud for a fraction of a cent per task.

The cheap model works in a locked room. It sees only a copy of the code, has no secrets, no internet except one pipe to its model, and cannot push anything. A diff comes back. A human or a stronger model reviews it. Only then is it applied.

Money is guarded by an append-only ledger with hard caps. Seven early delegations failed. The post-mortem found the cause was mostly specs that were too big or too vague, not stupid models. That finding shaped how tasks are written (see the TaskSpec notes).

> The rule in one line: expensive models specify and judge, cheap models type, deterministic checks decide.

---

## 2. Concepts

Each entry: what it is, why it exists, an analogy, source.

**2.1 Tiers of models**
- *Definition.* A ladder. Tier 0 local free models. Tier 0.5 sandboxed delegate runs. Tier 1 small fast hosted model. Tier 2 mid hosted model (default for workflow agents). Tier 3 top model, "only when the cost of being wrong is high or the mid tier already failed".
- *Why.* Match cost to difficulty. Pick the cheapest tier that can do the job reliably.
- *Analogy.* Hospital staffing: nurse, resident, specialist, chief surgeon. You do not call the chief for a plaster.
- *Assignments in the source.*
  - Tier 1: read-only objective checks ("does X exist", "is the PR merged"), single-file exact-spec edits.
  - Tier 2: multi-file implementation, tests, ordinary review.
  - Tier 3: architecture, risky reviews (security, migrations, hard to reverse), or debugging after two mid-tier failures.
- Source: `orchestration/model-routing.md`.

**2.2 Offload first / "The expensive model specs and judges, cheap models type"**
- *Definition.* Before writing code or prose yourself, ask whether a cheap model could do it from a spec. If yes: write the spec (files, behaviour, check command), run it, spend the expensive model only on reviewing the diff and running the check.
- *Why.* The weekly limit is the scarce resource.
- *Analogy.* An architect drawing plans rather than laying bricks.
- Source: `orchestration/model-routing.md`.

**2.3 Escalate one tier after one real failure**
- *Definition.* Do not pre-emptively use a bigger model. Fail once, then step up exactly one tier.
- *Why.* Pre-emptive escalation burns the scarce resource on tasks that did not need it. Escalating after a failure is evidence-based.
- *Analogy.* Seeing a GP first; the specialist only if the GP's treatment fails.
- Source: `orchestration/model-routing.md`.

**2.4 Local models (Tier 0)**
- *Definition.* Models running on the owner's single GPU through a local runner. Free per token. One model at a time; others queue, so "slow" can mean queued, not broken.
- *Measured result.* On 14 specified coding tasks with deterministic gates, one 27B-class local model passed 14/14 and a 30B coder model passed 6/14. The first is used for agentic coding; the second kept for fast one-shot text (summaries, commit messages) where speed wins.
- *Handed to them by default.* Fixes with named files and a failing test, tests written to a stated behaviour list, mechanical edits, boilerplate, summaries.
- *Kept for the expensive tier.* Architecture, cross-repo design, security and secrets, anything irreversible, final review.
- *Rule: output is a draft.* Something deterministic or a stronger agent must check it before it counts. Over ~200 lines of any output: summarise locally first, then read only the decisive lines from the raw source.
- *Analogy.* An in-house intern: free, fast, needs supervision, one desk.
- Source: `orchestration/model-routing.md`.

**2.5 Delegate run (Tier 0.5)**
- *Definition.* One command hands a coding task to a sandboxed agent and returns a diff. It clones the repo at a commit, runs the agent, routes to local if the GPU is free else to a cloud twin of the same model, runs your gate, prints a diff. It never applies, merges or pushes.
- *Exit code.* 0 only if the agent finished, the diff is non-empty and the gate passed.
- *Why.* Make delegation safe and cheap enough to be a habit.
- *Analogy.* Sending a contractor to work in a model house, then inspecting a photograph of the result before touching the real house.
- Details: you must commit first (it clones a commit, so uncommitted work is invisible to the agent). A smaller model has a named "twin" for cloud routing. A later `delegate-result` command records what became of the diff (applied, edited, discarded; open for more than 24 hours becomes "unknown").
- Source: `model-routing.md`; `model-bench/README.md`.

**2.6 Gate**
- *Definition.* A list of commands that must all exit 0. The task's own test is the judge. The gate runs on a second, clean clone with the agent's diff applied, with no network at all.
- *Why.* Models cannot be trusted to grade themselves. The checker must be outside the agent's control.
- *Analogy.* A driving examiner. The student cannot mark their own test.
- *Detail.* The gate's own files are forbidden to the agent. A task whose gate only passes with network access is invalid at validate time. `validate` also requires that the gate fails on the base and passes with the reference solution.
- Source: `model-bench/README.md`.

**2.7 Sandbox**
- *Definition.* Every agent runs inside a Linux namespace jail, mandatory, no off switch. Whole filesystem read-only except the run clone. Home, runtime sockets and other top-level directories are empty. Environment cleared. No network except an HTTP-aware forwarder to the model, which allows only listed method+path pairs; anything else gets 403 and is logged. Process dies with the harness.
- *Why.* The agent executes model-written commands. Treat it as untrusted.
- *Analogy.* A workshop with a single window onto the model, bolted-down tools, and no door to the office.
- *Honest limits.* World-readable system files are visible; an agent can send any body to an allowed route; a kernel escape defeats it (namespaces, not a VM).
- Source: `model-bench/README.md`.

**2.8 The hostile checkout**
- *Definition.* After the agent exits, the harness runs git on the agent's clone, which is a code-execution risk (git hooks, config, filters, symlinks). So the harness: makes `.git` read-only inside the jail; copies `.git` to a private place before the agent starts; refuses the run if `.git` changed (inode, config, hooks); diffs with a hardened environment; treats symlinks, gitlinks and nested repos as scope violations.
- *Why.* The agent's output is attacker-shaped data until proven otherwise.
- *Analogy.* Opening a parcel from a stranger with gloves, in a ventilated room.
- Source: `model-bench/README.md`.

**2.9 Bench (the measuring stand)**
- *Definition.* A tool that runs hand-written task specs through every model x runtime x agent combination ("cell"), scores each with the task's gate, and records everything. "Every number it prints comes from a recorded run." A value it could not measure is absent, never zero, never estimated.
- *Why.* Routing decisions should come from measured pass rates, not vibes.
- *Analogy.* A dynamometer for engines.
- *Pieces.* `preflight` (refuses when disk busy, RAM short, load high, foreign GPU process, sandbox broken; records `refused`). `validate`. `vet`. `run`. `replay`. `ledger`. `report`. `delegate`. Outcomes: `pass`, `fail_gate`, `fail_scope`, `timeout`, `agent_error`, `infra_error`, `refused`. Public tasks live in the repo; private tasks only outside it.
- Source: `model-bench/README.md`.

**2.10 Task spec for the bench (and its scope)**
- Fields include id, base commit, spec text, allowed and forbidden paths, gate, max diff lines, timeout, max turns. Overlay files (such as the failing test) are copied in. Scope violations are caught separately from gate failures.
- Source: `model-bench/README.md`.

**2.11 Model vetting**
- *Definition.* Before loading a model file, check its hash against a pinned one, look for trailing bytes after the last tensor, validate the header, and scan the embedded chat template for code-like or shell-like content. Never renders the template. Unknown tensor types fail closed.
- *Why.* A downloaded model file is also an input from outside. A template can carry injected behaviour.
- *Honest limit.* A pure prompt-injection template with no code passes; the recorded template hash and optional pin exist for that.
- Source: `model-bench/README.md`.

**2.12 Cell transitions**
- When a cell ends, the bench unloads, then waits until the runtime and GPU memory confirm it is free. Otherwise the next cell would see leftover memory and misjudge. If the deadline passes, the next runs are `refused` with numbers attached. Nothing runs on a half-freed GPU.
- Source: `model-bench/README.md`.

**2.13 Lanes: company vs public**
- *Definition.* A lane is a data-handling class. `company` (default): zero-data-retention endpoints only, data collection denied. `public`: public open code only, may use free endpoints. A private task never runs on a public-lane cell.
- *Why.* Prompts leave the machine when the cloud twin is used. Retention and training on that data is the risk.
- *Analogy.* Sending a document by sealed courier that shreds it after delivery, versus a public noticeboard.
- Rule: never put secrets or personal data into a spec.
- Source: `model-routing.md`; `model-bench/README.md`.

**2.14 Cloud twin and routing**
- The same model weights hosted by a broker, used when the local GPU is busy. Measured cost about three tenths of a cent per small task.
- Source: `model-routing.md`.

**2.15 Budget picks and reserve models**
- Two cheap cloud cells are named as free-to-use budget picks (one at about 0.65 of the mid tier on public benchmarks at about 5% of its token price; one that passed 14/14 on the bench).
- Two stronger cloud models are **reserve only**, used only when the weekly limit of the main provider is at least 90% spent. Below that, escalate normally.
- Source: `model-routing.md`.

**2.16 Spend ledger**
- *Definition.* An append-only file, one lock for every dispatcher. Every billed request is first **reserved** at its worst-case cost (max tokens x price plus input estimate plus a 10% margin) and fsynced; then **settled** with the real cost. A cut-off or cost-less request stays charged at its reservation until `reconcile` reads the true charge.
- *Caps.* Total test cap, work-session cap, ISO-week cap, per-run cap (3x the unpadded profile, minimum half a cent, zero for free models), 30 requests per run including retries. A request over any cap is denied before it is sent.
- *Halt.* A 402, or a 403 naming a limit, halts the whole bench for every dispatcher. Only `clear-halt --why` ends it.
- *More guards.* Live price vs pinned price drift over 10% refuses the cell. After each cell the key's own usage growth is compared to the ledger; unexplained spend halts. A paid cell is refused unless the key itself has a spending limit close to the cap. The agent never sees the key, a price or the balance.
- *Why.* An autonomous loop with a credit card is the classic runaway.
- *Analogy.* A prepaid card with a cashier who writes every purchase in a ledger before handing over goods.
- Source: `model-bench/README.md`.

**2.17 Replay**
- Recorded request bodies from local runs on public tasks are re-sent, in order, to one cloud cell to test it cheaply with no agent. It holds no key. It stops at the first failure and has a required dollar cap. Stage experiments use synthetic bodies and flags to test caching (cache-busting, response cache, repeats).
- Source: `model-bench/README.md`.

**2.18 Why delegates failed (post-mortem)**
- *Facts.* Seven spec lineages, nine attempts on 2026-12-14. Total cloud spend on failures about 24 cents plus two 8-minute local timeouts. No run touched forbidden paths.
- *Failure modes.* Wall-clock timeout (local, 480 s); cost cap hit; model changed nothing because one 8192-token reply was almost all hidden reasoning and ended on a length stop (four of nine attempts); a gate that imported a test file the executor was told to write but never did; false preconditions (a spec said something "already exists" that existed only in the author's uncommitted tree).
- *Contrast.* The same cheap model passed first try on a spec of 2 functions + 1 option + 3 test files for $0.007. A spec of 10 functions + 1 subcommand + 3 test files failed. "Size is the strongest single predictor in this data."
- *Pattern in the specs.* Several outcomes under one title; contradictory or trailing prose ("see below"); the executor made to write the tests that formed the gate; no pointers, so models spent most tokens re-reading and searching (prompt tokens 7x to 12x completion tokens); formulas missing; a grep check that a stub would pass.
- *Design verdict.* The TaskSpec design caught 3 of 7 cleanly and 4 partly. The gaps listed: per-request reasoning budget (G1), tier-dependent limits (G2), prose contradictions (G3), unchecked before-state and dirty dispatch base (G4), gate that cannot run or proves nothing (G5), who writes tests and who pays (G6), discovery cost (G7), size measuring output not spec weight (G8), no slot for definitions (G9), failure modes collapsed into text (G10).
- *Analogy.* Handing a new hire a 7-page, self-contradicting brief that references a document on your desk, then blaming them.
- Source: `research/14-why-delegates-failed.md`.

**2.19 Estimating agent work (reference-class estimator)**
- *Definition.* The proposal: a validator estimates cost and success of a spec by looking up logged outcomes of comparable past runs, per executor tier, reporting quantiles (p10/p50/p90) and a count with an interval, never a bare average or a point. Output is labelled `calibrated` (n of at least 15 and inside range), `thin` (5 to 14), `insufficient data` (1 to 4 or outside range), or `no estimate`. Thresholds are starting values to be set by a hold-out check.
- *Hard rules first, no data needed.* Lint finding, gate dry-run failing, passing at base, or passing on a stub, over any ceiling: `unfit`. Needs a human mid-run but dispatched unattended: `not dispatchable`. Weight at or above the largest known pass: reasoning risk high, advise split.
- *Why.* Authors under-estimate (planning fallacy); models are overconfident about themselves (some that pass 22% predicted 77%); story points drift. So estimates are computed, never authored or model-guessed.
- *Analogy.* An insurer pricing from claims history, who says "no data" for a new kind of risk instead of inventing a price.
- *Key findings from prior art (secondary, abstract-level).* Run-to-run noise is about as large as between-task spread; costliest run roughly 2x the cheapest; input tokens dominate cost because history is resent every turn; success is more predictable (AUC around 0.8) than cost; the executor is the strongest predictor and is not a property of the spec; success decays with step count and with accumulated constraints.
- *Local data.* 779 ledger records; 480 usable on 20 small public tasks (at most 90 diff lines). Correlations weak (spec words vs pass rate -0.15). Data cannot support extrapolation to the size of the failed specs, hence "insufficient data" is first class.
- *Two ceilings.* Output-volume (files, diff lines) and specification weight (counted behaviours, MUST clauses, literals, definitions) are separate; a spec can be small in output and over weight. Gate-authoring cost is its own line: "no data" until recorded.
- Source: `research/16-estimating-agent-work.md`.

**2.20 Hard "never" rules**
- Never the 25%-costlier top-tier variant; use the pinned one. Never a forked sub-agent for delegated work (it inherits the parent's model); use typed agents with an explicit model. Never let a local model act unchecked: no push/merge, no cluster writes, no GitHub writes, no secrets, no final go/no-go.
- Source: `orchestration/model-routing.md`.

**2.21 Workflow conventions**
- Every agent call sets a model from the tiers. Implementers mid tier, verifiers small tier unless judgement needed, risky reviews top tier. Prompts tell agents to summarise big outputs locally and to never ship local-model output unchecked. Local harness runs go in their own visible pane.
- Source: `orchestration/model-routing.md`.

---

## 3. Key decisions and rationale

| Decision | Why | Rejected alternative |
|---|---|---|
| Cheapest-reliable tier, escalate after one failure | Protect the weekly limit; evidence-based | Always use the strongest; pre-emptive escalation |
| Gate is deterministic and runs outside the agent, no network | Agents cannot grade themselves; gate executes agent-written code | Agent self-report; LLM judge |
| Diff returned, never applied | Human or strong model is the commit point | Auto-merge |
| Sandbox mandatory, no flag | A flag gets turned off under deadline pressure | Opt-in sandbox |
| Key never reaches the agent; only bridge talks upstream | Prompt-injected agent cannot spend or leak | Give agent the key with a limit |
| Reserve-before-settle ledger with a halt | Worst case is known before money moves | Post-hoc billing check |
| Absent, never zero or estimated | A made-up number poisons the table | Fill gaps with defaults |
| Estimates computed from past runs with support labels | Authors and models mis-estimate | Author-stated points; model self-estimate |
| "Insufficient data" is an answer | Honest degradation | Always output a number |
| Reserve models only at 90% limit spent | Keep the strongest outside models as a last resort | Use whenever convenient |
| Zero-retention default lane | Prompts leave the machine | Cheapest endpoint by default |

---

## 4. Philosophical underpinnings

1. **Scarcity drives design.** The binding constraint is the expensive model's quota, so everything is a routing question.
2. **Separate making from judging.** The generator is never the judge; the judge is a mechanism, not an opinion.
3. **Trust nothing the agent produces or touches.** Output is a draft; its checkout is hostile; its gate runs jailed.
4. **Measure, do not believe.** Every number from a recorded run; unknowns stay unknown.
5. **Fail loud and early, cap the blast radius.** Preflight refusals, hard caps, halts.
6. **Failure is data about the spec.** The seven failures were treated as a signal about how specs are written, not about the models. [inference: this is why delegate failures fed the TaskSpec design.]
7. **Honest uncertainty over false precision.** Ranges, support labels, "no data".

---

## 5. Open questions and tensions

1. **Reasoning-budget gap.** The per-request reasoning cap in the run config was not honoured by the provider, and no spec field addresses it (`research/14`, G1; `research/16` section 4).
2. **Local vs cloud ceilings.** Both local timeouts were on work a cloud tier could do; whether size ceilings should differ by tier is unresolved (G2).
3. **Who writes the tests, and who pays.** Red-at-base tests shift cost to the expensive tier and shrink the cheap executor's role (G6).
4. **Definitions slot.** "State what, not how" conflicts with needing a formula (G9).
5. **Contradiction between two stated tier models.** `model-routing.md` says Tier 0 local models were benchmarked at 14/14 and are "the default for every local coding-agent task", yet also says the same local reasoning model "still writes subtly broken shell". Not a true contradiction (benchmark gates vs shell), but a tension to flag. Path: `orchestration/model-routing.md`.
6. **Two "cheap" ideas that differ.** Routing says escalate "after one real failure"; the top tier is only for when the mid tier "failed twice on the same problem". Slight mismatch between the general rule and the Tier 3 debugging rule. Path: same file.
7. **Statement of "free".** Local models are described as free, but they queue on one GPU; the cost is time, not money.
8. **Known sandbox gaps** are accepted, not closed (world-readable files, unbounded body, namespace-not-VM).
9. **Estimator is a proposal.** The local data cannot yet support it; the research file lists recording fields to add first. Several prior-art figures are marked unverified at snippet level (`research/16` section 8).
10. **A batch-model-suffix tightening** is noted as an owner decision, not done (`model-bench/README.md`).

---

## 6. Visual ideas

1. **The kitchen brigade ladder.** Vertical tiers with a task card that drops down from the head chef; slider "difficulty" moves the card to the cheapest tier that can take it; a "failed" button bumps it one tier.
2. **The locked room diagram.** A box (sandbox) containing the agent and a clone; one pipe out labelled "model only"; hover forbidden arrows (home, secrets, internet, push) to see the 403 or empty directory.
3. **Delegate pipeline.** Animated: commit, clone, agent works, diff, gate on a second clean clone, exit 0 or reason, human review. Toggle "GPU busy" to see routing to the cloud twin.
4. **Ledger simulator.** A bar of cap segments (per run, session, week, total); each request first reserves (hatched), then settles (solid). Drag a "max tokens" slider and watch a request be denied before it is sent. A red halt button.
5. **Spec size vs outcome scatter.** The 7 failures plotted by write files and behaviours against the passing contrast spec, coloured by failure mode; click a dot for the post-mortem line.
6. **Reasoning-burn bar.** One 8192-token reply shown as a bar almost all "thinking" and no output.
7. **Estimator support dial.** Pick a spec size; the dial shows calibrated, thin, insufficient data, and the printed output changes from quantiles to only upper bounds.

---

## 7. Worked-example material

**Non-software: renovating a bathroom.**
- Owner (head chef) writes the spec: replace the tap, same position, test = no drip after ten minutes at full pressure.
- The apprentice (cheap tier) works in a mock-up room, with no keys to the house and no phone except to ask the plumber's manual.
- The inspector (gate) is a separate person on a clean copy of the result; the apprentice cannot touch the inspector's tools.
- A diff is a photo plus a list of changes. The owner reviews before anything real changes.
- Budget: a prepaid card, each purchase pre-authorised at worst case price, capped per job, per day, per week.
- Failure lesson: "redo the whole house, see the notes below" fails; "replace one tap" passes. If the notes say "the new tap is already delivered" but it is only in the owner's garage, the job fails before it starts.

**Software: fix a rounding bug.**
1. Author commits a failing test and a spec naming two files and a check command.
2. `delegate` clones at that commit; local GPU is busy, so it routes to the cloud twin on a zero-retention endpoint.
3. Ledger reserves worst case, agent edits two files, ledger settles at a fraction of a cent.
4. The gate runs in a clean, offline clone: green. Exit 0, a diff path printed.
5. Reviewer reads the diff, applies it, records "applied".
6. Counter-example: the same spec for ten functions, with the agent to write the tests. It burns most of its tokens re-reading files, one reply is all reasoning, nothing is written. That is the post-mortem pattern.
