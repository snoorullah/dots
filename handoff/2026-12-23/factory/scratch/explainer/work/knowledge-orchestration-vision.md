# Knowledge note: orchestration and the long-term vision

Paths below are relative to `.scratch/explainer/src/` (the read-only snapshot) unless marked
"private evidence" (`.scratch/taskspec/evidence/dpse/`). `[inference]` marks my own reading.

Sources read in full: `orchestration/herdr-projects-README.md`, `orchestration/herdr-projects-operations.md`,
`orchestration/factory-PROJECT.md`, `orchestration/model-routing.md`, `taskspec/docs/taskspec/map.md`,
`taskspec/docs/taskspec/research/32-harness-language.md`, `taskspec/docs/taskspec/issues/32-harness-language.md`,
`taskspec/docs/work-factory/{README.md,decisions-summary.md,issues/14-factory-charter.md}`; private evidence
`extract-D-turns-10-12.md`, `extract-E-turns-13-15.md`, `SYNTHESIS.md`.

---

## 1. Plain-language summary

The "factory" is a long-running idea with three layers that are easy to blur. Keep them apart.

1. **Layer A, built and in daily use: the orchestration shell.**
   One person talks to one coordinator agent. The coordinator never does the work.
   It starts a separate agent per task, each on its own git branch, all primed with the same goal and memory.
   A sidebar shows which threads need the person, which are ready for review, which are still working.
   A written model-routing policy decides which kind of model may do which job, cheapest first.
2. **Layer B, designed and ratified, mostly unbuilt: the personal "work factory" and TaskSpec.**
   Agents do the owner's work under a deterministic harness. The owner sees one next step.
   Cheap agents do bounded jobs; gates and scope checks, not other agents, judge the results.
   TaskSpec is the strict contract every unit of work is written in. Its design tickets are resolved; building the validator is listed as not yet specified.
3. **Layer C, aspiration: an enterprise "factory" for every department.**
   Sales, finance, IT, security, marketing and software all run as encoded processes.
   The engine is deterministic, policy driven and auditable. AI agents are replaceable workers that earn trust step by step.
   The system keeps improving itself and shows its business value. This exists as a long design conversation and a draft six-volume spec plan, not as software.
   Beside it sits a desktop and mobile app direction (research 32): native, fast, a client of a host daemon.

> The one idea that ties the layers together: the machinery, not the AI, owns state, permissions and truth.

---

## 2. Concepts: orchestration (Layer A, built)

All from `orchestration/herdr-projects-README.md` and `orchestration/herdr-projects-operations.md` unless noted.

| # | Concept | Plain explanation | Precise definition | Why it exists | Analogy |
|---|---|---|---|---|---|
| 1 | **Project** | A folder that holds a body of work. | `~/.herdr-projects/<slug>/` with `PROJECT.md` (settings in TOML plus standing instructions), `AGENTS.md`, memory, `TASKS.md`, `threads/`, `inbox/`, `library/`. Plain Markdown and TOML. | One piece of work outgrows one agent session; the state must live somewhere durable. | A job folder in a site office. |
| 2 | **Coordinator** | The one agent you talk to. | An ordinary agent started in the project folder, told by `AGENTS.md` that it is the coordinator and which commands to run. It proposes threads and answers you; it "never does the work itself". Plugin code does not route messages or decide anything. | Keep one conversation always free to answer, while work happens in parallel. | A site foreman who hands out jobs and never picks up a hammer. |
| 3 | **Thread** | One task, one agent. | A separate agent in its own git worktree and branch (or its own folder or tab when there is no repo), started from a `brief.md` with goal, standing instructions, project memory and task. | Parallel tasks must not trample each other's files. | A tradesperson with their own workbench. |
| 4 | **Worktree** | A second checkout of the same repository. | A git worktree on an `hp/<project>/` branch. Removed on resolve, never with force, so uncommitted work keeps it. | Isolation without cloning the repo. | A photocopy of the blueprint you can scribble on. |
| 5 | **Brief** | The thread's starting instructions. | Written by the binary: goal, your standing instructions, memory, task. Lessons a thread reports under `## Remember` flow back into memory. | Every agent starts the same way without you retyping it. | An onboarding pack. |
| 6 | **Report** | The thread's written result. | `report.md` plus a `library/` of produced files; copied "home" to the project on resolve. | Files are the record; prompts are only nudges, so a missed prompt loses nothing. | A hand-in note on the foreman's desk. |
| 7 | **Ticker** | The background clock. | One per projects root, every 15 seconds: thread state and groups, sidebar tokens, pending prompts, changed reports, PRs (every two minutes), routines, auto-resolve, notifications; remote machines once a minute. No daemon, no database. | Someone must notice state changes without an agent burning tokens watching. | A caretaker walking the corridors on a loop. |
| 8 | **Groups** | Where each thread sits by what it needs. | Needs you (failed start, blocked on a prompt 30s, agent says "Waiting for you"), Ready for review, Landing (approved PR), Working, Idle, Resolved. | Attention is the scarce thing; sort by who must act. | A hospital triage board. |
| 9 | **Inbox and nudge** | Events for the coordinator. | The ticker writes events to `inbox/`; with `nudge = true` it prompts the coordinator with one line, only when its input box looks empty and it has been idle 60s. | Let the coordinator react without clobbering what you are typing. | A tap on the shoulder, only when you look up. |
| 10 | **Routine** | A recurring or event-driven prompt. | `routines/<name>.md`: `schedule` (every N or daily time) goes to the coordinator; `on = "pr"` goes to the thread whose PR changed. A shell `command` runs only when enabled and approved in a terminal. `pr-followup` exists in every project. | Repeating chores (fix failing checks, address review comments) should not need you. | A standing order. |
| 11 | **Profile** | A named launch setup. | Harness (agent kind), model, effort, extra args, description. The coordinator picks a profile by name, never a flag. Allow-lists per project. | Let the coordinator match model to task without being able to loosen safety. | A job-grade on a rota. |
| 12 | **Task owner** | Who a `TASKS.md` task is assigned to. | At most one owner in brackets: a person, a profile, a machine, or `profile@machine`. Checked with `assignable --check`; delegating starts the thread with that owner's profile. | Tasks should be routable to the right agent or machine. | An assignee column. |
| 13 | **Safety settings** | Soft guards. | `yolo`, `start_threads` (propose or auto), `trust_screens`, `routine_commands`, agent-arg lists. Live in `config.toml` outside any agent's working directory. | Autonomy needs a dial. | A speed limiter. |
| 14 | **Resolve and sweep** | Clean-up. | Copy report home, remove worktree, delete branch if PR merged. Auto-resolve after `auto_resolve_days` idle. The plugin never merges or pushes. | Stale branches rot. | Tidying the bench at the end of the day. |
| 15 | **Remote threads and laptop-closed operation** | Work on other machines. | Saved SSH machines; the thread runs the machine's own profile definition; reports copied home with `scp`/`rsync`. Run the whole thing on an always-on host and attach remotely. | Work should survive a closed lid. | Delegating to a branch office. |

Concept 16, **model routing** (`orchestration/model-routing.md`, also in the user's global instructions):

- **Plain:** pick the cheapest model tier that can do the job; escalate one tier after one real failure.
- **Definition:** tiers run local models (free), a sandboxed delegate lane (local when the GPU is free, else the same model on a zero-data-retention cloud endpoint, ledger-capped), a small, a mid and a large hosted tier. Local output is a draft until something deterministic checks it. A local model never gets anything it can act on unchecked: no pushes, merges, cluster writes, secrets, or go/no-go calls.
- **Why:** the hosted-model weekly limit is the scarce resource, so "the strong hosted model writes specs and judges; cheap models type".
- **Evidence:** measured on a 14-task bench with deterministic gates: one local model passed 14 of 14, another 6 of 14 (dated 2026-12-10).
- **Analogy:** a hospital where the consultant only reviews and signs; nurses and juniors do the routine.
- **Reserve rule:** two strong cloud models are used only when the weekly limit is 90% spent.

Concept 17, **the factory project itself** (`orchestration/factory-PROJECT.md`): the project named "factory" is a herdr project whose goal is the two spec maps (TaskSpec and DPSE). Its rules: use the wayfinder skill and one ticket per sitting; all questions through the question tool, recommended option first; public repo so no private names or secrets; private evidence stays git-excluded and is never copied verbatim; every subagent gets an explicit model; no paid spend or downloads without asking; never force-push, never push to the main branch, never merge; settled decisions bind (no ordinal arithmetic, MUST and MUST NOT only, tokens not money for planning).

---

## 3. Concepts: the factory vision (Layers B and C)

### 3.1 Built or ratified (Layer B)

| Concept | Definition and source | Why | Analogy |
|---|---|---|---|
| **Work factory** | A personal system where agents do the owner's work, a deterministic harness controls them, the owner approves what matters and sees one next step. Status in its own words: "design ratified, build not started"; only the model bench exists. `taskspec/docs/work-factory/README.md` | Three pains: the map lives in one head, frontier tokens go to routine work, controls rot (dead buttons, wrong numbers). | A small firm with one boss and a crew. |
| **Concierge, board, pipeline** | One voice (concierge, a cheap router); an on-demand advisory board of four domain stewards that write briefs from domain files; a pipeline of planner, foreman, ops watcher. The board advises, never judges or executes. `work-factory/issues/14-factory-charter.md` | Hide complexity from the owner; keep judgment separate from execution. | Reception desk, advisory committee, shop floor. |
| **Pipeline with a ladder** | Spec, cheap run, gate and scope check, ladder (cheap twice, mid, top, owner), merge gate (1 in 5 diffs reviewed by a frontier model, all company diffs). Draft PR the owner merges. | Bounded work should be cheap; the judge is never the doer. | Assembly line with a QC inspector. |
| **Ask card and approval broker** | Anything needing the owner is a card: what happens on yes, no, ignored; urgency, size, reversibility, recommendation. One approval covers one action. Secrets are injected into the one approved call; the agent never sees them. Broker planned, sitting on top of a pinned policy engine. | Weighty actions need a human; attention is capped (30 min a day on asks). | A countersignature slip. |
| **Earned autonomy and trust levels** | Rule table, standing approval proposed after 5 clean approvals, emergency calls only after 10 min unanswered. Levels: Intern (read-only), Junior (one approval per action), Senior (standing), Principal (nightly unattended). An incident demotes a kind at once. Never standing: messages to people, spend past a cap, production releases. `work-factory/README.md` sec 6 | Autonomy is earned, not assumed. | Apprentice to master. |
| **Cheap-share ratchet** | Every escalation becomes a bench task; a change is kept only if the bench improves with no regression; a drop of more than 5 points reverts it. Nightly, capped. | Self-improvement that cannot silently make things worse. | A ratchet wrench: moves one way. |
| **Knowledge layer** | Domain files in private git are the only truth; indexes are derived; a pack builder gives fixed budgets (cheap 16k, mid 40k, top 80k, concierge 8k tokens). One task, one session. Writes are checked proposals merged nightly, revertable. | Agents start empty; memory must be inspectable. | A reference library with a librarian. |
| **Caps** | 120M fresh frontier tokens a week; bench spend $3 a session, $15 a week; warnings at 70/85/95%, hard stop at 100%. | Money and attention both have hard limits. | A household budget. |
| **TaskSpec** | One contract for every unit of work, code and non-code, shared by the user, a strong hosted model and cheap models. A Task is the smallest independently verifiable complete outcome with exactly one parent; a TaskSpec is its contract; a Run is one attempt. `taskspec/docs/taskspec/map.md` | Seven delegate runs failed; size was the strongest predictor. | A work order with acceptance tests. |
| **TaskSpec fields and mechanisms** | Eight required fields (id+hash, parent, outcome, assets, base, tests, boundary, size) plus optional human-needs. Closed schema. Tests must fail at the base. Estimates are the validator's output, never the author's. Fixed vocabulary in an append-only register; MUST and MUST NOT the only obligation verbs. One recursive WorkItem hierarchy, depth cap 6. Priority is a tier and queue position, never a score; impact grounded in six observable grounds taken as a max. Sizes priced in tokens, never money. | Make a spec mechanically checkable instead of trusting an agent's goodwill. | A building code with an inspector. |
| **Gate** | Check on completion, "written by the author, never by the executor whose work it judges" (as quoted in the DPSE evidence mapping). | A judge who is also the doer is no judge. | Exam set by someone else. |

### 3.2 Aspiration (Layer C): from the private DPSE conversation

Everything here is design conversation, not software. The most mature written form is a 38-page draft whose own author later admitted was thin (see 6).

- **Enterprise factory.** A general work-execution system for every department. "Work = State + Events + Activities + Rules + Resources + Outcomes" (a decomposition to avoid category errors, not an equation). Software is one domain among many.
  Why: process should not be redesigned when the technology doing one step changes.
  Analogy: a manufacturing plant where a robot may do a station but never runs the plant.
- **Three levels.** Engine (reusable platform), Instance (one organisation's configuration), Process (one running process).
- **Deterministic control, redefined.** Not "same outcome every run" but "control decisions reproducible from the same recorded input, state, policy and rule versions". The acceptance test: the control plane must keep running when every AI provider is unavailable.
- **Seven things not to confuse.** Specification (what and why), workflow (how work moves state to state), policy (what is allowed), skill (how to do a task), agent harness (runtime for one agent), workflow engine (executes and tracks the process), factory (all combined); plus an evaluation harness (tests agents).
  One-line division: the skill tells the agent how to research; the workflow decides whether research is needed; the policy decides what is allowed; the harness runs the agent; the engine controls the process.
- **Agents propose, the engine commits.** Rule 1: agents submit results or action requests, never edit authoritative process state. Rule 2: every consequential action passes one authorisation and execution gateway checking identity, permissions, scope, policy, approval and idempotency.
- **Capability registry and packages.** Tasks request a capability by name; the engine resolves it to an eligible executor (human, script, service, agent). Packages are versioned and typed; process packages and capability packages are separate.
- **Contextual trust and the promotion ladder.** No global score. Trust belongs to a combination: agent, model version, skill version, tools, task class, risk. Nine independent dimensions; six tiers from unqualified, sandbox, shadow, supervised, limited autonomy, to expanded autonomy. Promotion needs evidence; demotion is automatic on policy violation, regression or change of model. An agent may never promote itself and a model is never the sole judge of its own quality.
- **Improvement loop.** Collect evidence, hypothesise, define success, build a candidate version, offline eval, shadow run, compare to baseline, canary, monitor, promote or roll back. Seven improvement types are versioned independently (process, policy, skill, agent, tool, allocation, measurement).
- **Economic observability.** Separate output (PRs, invoices processed) from outcome (defects, cost per validated invoice). Cost per validated outcome = attributable cost / validated outcomes. Net benefit = measured benefit - incremental cost. "The difficult part is attribution."
- **Enterprise integration.** The factory integrates with, never replaces, the ERP, identity provider, forge and BI. Systems of record, work, execution and insight. Each entity and attribute has one authoritative owner. Commands (intentions, may be rejected) are distinct from events (facts). Events normalised to a common envelope with the original payload kept. Idempotency, reconciliation and replayability are mandatory. Humans, services and agents are three identity classes; an agent gets task-scoped permissions, not the requester's. Technical telemetry and business audit are separate but linked by ids. BI informs but never executes. "24/7" means a continuous engine with on-demand agents, not agent sessions that never sleep.
- **The constitution.** Top line: the engine is the deterministic authority for organisational work; agents are bounded, replaceable capabilities; "No agent is the authority over the factory that executes it." Eighteen numbered principles (EF-001..018) in the conversation; a later paper has 25 (EF-001..025) with different numbering and wording.
- **Four models.** Context (what exists), Process (how it operates), Execution (what is happening), Intelligence (how well it performs). Preferred to one giant knowledge graph.
- **The DPSE and six volumes.** DPSE (a problem understanding and solving engine; the expansion itself is "provisional" in the draft) has an upstream part, PUFE and PRT, that models a problem before solving it. The plan: Vol I foundations (PUFE/PRT), II reasoning and solution discovery, III deterministic execution and evaluation, IV agentic factory, V enterprise factory, VI conformance. Only about 9 of 15 chapters of Vol I were drafted (SYNTHESIS).
- **The desktop-app direction (research 32).** The factory is to become a native app on Linux, macOS, Windows, Android, iOS. See 4.

Sources: private evidence extract D (turns 10-12), extract E (turns 13-15), SYNTHESIS.

---

## 4. Key decisions, rationale, rejected alternatives

| # | Decision | Rationale | Rejected |
|---|---|---|---|
| 1 | Coordinator never does work (herdr README) | Stays free to answer you | One long agent session; briefing agents by hand |
| 2 | Files are the record, prompts are nudges (operations) | A missed prompt loses nothing; no database | Message routing by plugin code |
| 3 | Safety config lives outside any agent's folder; some commands need a real terminal | Agents have a shell; make loosening harder | Letting the coordinator edit its own limits (still only a "soft" boundary, operations says so) |
| 4 | Coordinator picks profiles by name, never a flag | It cannot loosen safety | A raw `--agent-arg` (removed) |
| 5 | Cheapest tier first; escalate after one failure (model-routing) | Weekly hosted limit is scarce | Defaulting to the strongest model |
| 6 | Judge is never the doer (work factory, TaskSpec Gate, DPSE) | Same principle in three places | Letting a cheap agent review itself; a global self-score |
| 7 | One voice for the owner: a concierge | Attention cap | Many agents all talking to the owner |
| 8 | Earned autonomy with demotion on incident | Trust follows evidence | Standing permissions by default |
| 9 | Knowledge in files in git, derived indexes | Inspectable, revertable | Heavy graph retrieval (judged mostly unneeded) |
| 10 | Control logic deterministic, outcomes not (DPSE) | The honest meaning of "deterministic" | Making the whole factory depend on an LLM; one central enterprise agent |
| 11 | Factory integrates, never replaces, systems of record | Avoid competing truths | Factory as a second ERP; writing directly to another system's database |
| 12 | Contextual multi-dimensional trust | One serious violation must not be averaged away | A single "95% trusted" score |
| 13 | Native app, no webview (research 32, user ruling 2026-12-22) | Speed and genuine native feel | Tauri, Wails, Electron (and Dioxus default) |
| 14 | Python core stays, host-only, behind five frozen interfaces | Phones cannot run an orchestrator in any language | Rewriting about 28k lines in Go or Rust now |
| 15 | Daemon API must be network-capable and authenticated | Phones are clients | Unix socket only |
| 16 | Read-only reads first, controlled writes later (build order) | Safety before power | Integrating every app first |

The five frozen interfaces: committed JSON Schema; byte-exact renderer golden files; an append-only versioned run ledger; the daemon API; a strict-YAML pre-pass fixture suite.

---

## 5. Philosophical underpinnings

1. **Authority belongs to the machinery, not the model.** The AI is a worker; the process owns state and permission.
2. **Never mark your own homework.** Author writes the gate; owner approves; agent cannot self-promote.
3. **Instructions are not guarantees.** A written skill is advice; convert what is stable into an enforced check.
4. **Trust is earned, contextual and revocable.** Evidence not time; demotion is automatic.
5. **Attention is the scarcest resource,** then money, then tokens. Design for what the human sees.
6. **Output is not outcome.** Counting finished tasks proves nothing.
7. **Append-only history.** Corrections add records; nothing is silently overwritten.
8. **One owner per fact.** Every record and field has one authoritative home; others read mirrors.
9. **Start small and measure.** Experiments with baselines before broad rollout; "we will not assume Version B is better".
10. **Soft guards are honest.** Operations lists plainly what each safety setting does not stop.

---

## 6. Decided and built versus aspiration

| Item | Status | Evidence |
|---|---|---|
| Herdr projects orchestration | Built, third-party open source, in use | `orchestration/herdr-projects-*.md` |
| Model-routing policy | In force | `orchestration/model-routing.md` |
| Model bench and delegate lane | Built (bench of 14 tasks, recorded runs) | work-factory README table |
| Factory project and its two maps | Active | `orchestration/factory-PROJECT.md` |
| Work-factory 24 decisions | Ratified; build not started; later "evidence only", open to re-derivation | work-factory README; TaskSpec map notes |
| TaskSpec design | Many tickets resolved; validator build listed as not yet specified; J1-J3 threshold numbers unset | TaskSpec map |
| Concierge, board, broker, knowledge layer, daily view | Planned, no code | work-factory README sec 1 |
| Enterprise factory, DPSE six volumes | Aspiration; 38-page draft judged thin; one of six volumes partly drafted | private extracts |
| Native desktop and mobile app | Direction ruled; toolkit not chosen; speed spike (10,000-row streaming log screen) not yet run; provisional lean Flutter with Qt/QML an equal candidate | research 32 |

---

## 7. Open questions, tensions, contradictions

1. **Money versus tokens.** TaskSpec says size is priced in tokens, "never money" (map). The work factory sets hard dollar caps (bench spend) and token caps. The enterprise vision computes cost per outcome in currency. Three conventions coexist. Paths: `taskspec/docs/taskspec/map.md`, `work-factory/README.md` sec 8.
2. **"Deterministic" is quietly narrowed.** The user asked for a factory that does not depend on LLMs; the design retreats to "control logic reproducible from recorded inputs". The point where nondeterminism re-enters, validating an agent's output ("evidence"), has no defined validator for non-code work. Private evidence, extract D weaknesses 1-2, SYNTHESIS sec 3.
3. **Two trust ladders.** The personal factory has four levels with concrete numbers (5 clean approvals, 2 weeks). The enterprise design has six tiers with no thresholds, and the tiers are numbered 1-6 in one turn and 0-5 in the paper. Neither is reconciled.
4. **Promotion bar.** The enterprise loop promotes on "material improvement" (undefined); TaskSpec's experiment method demands +10 held-out points, CI above 0, cost within +20% and replication on a second tier. The stricter bar is the settled one [inference].
5. **Obligation words.** TaskSpec bans SHOULD and MAY; the 38-page draft uses the whole RFC 2119 set. Private evidence extract E sec 11.2.
6. **Language drift on "trigger".** A manual request is called an event in one turn and a command in another.
7. **Scope.** A question about vocabulary became "design an enterprise operating system" with no scoping decision and no cost estimate (extract D weakness 7-8). The work-intelligence and integration layer was moved to its own, separate map (TaskSpec map "Out of scope").
8. **Soft safety.** Herdr's guards can be bypassed by an agent with a shell, one thread can pose as the user, memory is re-inlined into every brief. Operations says this plainly. Tension with the factory's "strict, disciplined" ideal.
9. **Status staleness.** The work-factory README says "design ratified, build not started" while TaskSpec treats it as evidence only. Which governs is "open to re-derivation".
10. **Native versus Python.** A native UI over a Python host process is a three-language stack in practice (Python core, Dart or C++ UI, optional Rust). The "native" meaning was settled by the user (no webview) but "fast" is unmeasured. `taskspec/docs/taskspec/research/32-harness-language.md`.
11. **Open in the personal factory:** where views live, what an audit looks like, naming grammar, which ERP flows company work touches (work-factory decisions-summary).
12. **Unverified claims.** Many external citations in the enterprise conversation came from search snippets; skill-package names did not match the user's installed set. Design must not rely on them.

---

## 8. Visual ideas

1. **"Who talks to whom" map.** One person, one coordinator, fan-out to threads each in a branch lane. Click a thread to flip its state group (working, needs you, review, landing). Animated tick every 15 seconds.
2. **Attention triage board.** Cards fall into Needs you, Review, Landing, Working. The learner drags a card to see the next recommended action.
3. **Cheapest-first ladder.** Slider for task difficulty; the task climbs local, delegate, small, mid, large tiers; each failure moves it one rung; show cost per rung.
4. **"Remove the AI" switch.** Toggle every model provider off. Control plane lights stay green (intake, scheduling, rules, approvals, audit); agent stations go grey and work waits. Teaches the acceptance test.
5. **Authority layer cake.** Skill, workflow, policy, harness, engine as five layers; click an instruction ("never exceed a spending limit") and watch it move from a skill's text to an engine check.
6. **Trust ladder.** A capability token climbs tiers; pressing "agent promotes itself" is refused; an incident drops it. Contrast the personal 4-level ladder with the 6-tier enterprise one.
7. **Output versus outcome chart.** Two lines over time: tasks completed rising, defects flat. The learner picks which metric is real.
8. **Integration without a mesh.** A hub-and-spoke versus a tangle of point-to-point arrows; then show command going out, event coming back.
9. **Status ledger.** A single table with three colours: built, decided, aspirational, per section 6 above; the learner filters.
10. **App architecture split.** Host daemon in the middle; desktop and phone as clients over an authenticated network; the phone cannot host the orchestrator (toggle to see it fail).

---

## 9. Worked examples

### 9.1 Non-software: invoice with an approval threshold (from the vision)

1. An invoice arrives (event). The engine creates a work item under the current invoice-processing procedure version.
2. A deterministic step extracts and validates totals; the policy table checks "above the limit needs a manager".
3. An agent may suggest the matching purchase order, but returns only a proposal.
4. The engine validates the proposal against rules; if the amount is above the threshold, state becomes "waiting for manager". The workflow idles and holds no agent session.
5. The manager's current authority is checked at approval time (a notification is not an approval).
6. A command to pay goes through the gateway with an idempotency key; the system of record confirms; the engine reconciles and closes.
7. Cost and outcome are recorded. Later, an improvement candidate (a different matching skill) is shadowed against the baseline before promotion.

Teaches: state, rules, authority, waiting is not failure, agent as proposer, audit.

### 9.2 Software: a billing project across threads

1. Person tells the coordinator: "add export to the billing app and fix the flaky test".
2. Coordinator proposes two threads and waits for a go-ahead; the go-ahead must name the threads.
3. Each thread starts on its own worktree and branch from a brief with the project goal and memory; the profile is chosen by task (a cheap profile for the flaky test, a deeper one for the export).
4. The ticker shows one thread "working 40%"; the other blocks on a permission prompt for 30 seconds and moves to "needs you". The coordinator answers a plainly in-task prompt with `thread keys`, or brings it to the person.
5. A thread opens a PR; checks fail; the `pr-followup` routine sends the failure back to that thread to fix.
6. Person reviews and sends the thread its own "merge the PR" line; the thread merges with its own tools. The ticker resolves the thread, removes the worktree and branch, and copies the report home. Lessons under `## Remember` enter memory.
7. For the cheap job: model routing says a local model fixes it against a failing check; a deterministic gate decides; escalate one tier after one real failure.

Teaches: coordinator, thread, worktree, groups, routine, resolve, routing.

### 9.3 Small bridge: one TaskSpec

A fix is written as a Task with outcome, assets, base commit, tests that fail at the base, boundary (write scope separate from read scope) and a size. The validator, not the author, estimates cost; the gate is authored by the requester. A cheap agent runs it; the gate decides; the run ledger records the stop reason (passed, gate failed, cost cap, and so on).
