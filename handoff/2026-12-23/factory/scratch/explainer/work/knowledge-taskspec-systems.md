# Knowledge note: integration and implementation choices (TaskSpec map, issues 12, 18, 19, 32, plus the earlier work-factory map)

Source root (abbreviated `SRC`): the read-only explainer snapshot, `src/taskspec/docs` under the explainer scratch folder.
Tags: [inference] means my own reading, not stated in a source. Everything else is from the files named.

---

## 1. Plain-language summary

The factory is a system where one person hands work to AI agents, and rules (not hope) keep the agents honest. Two generations of design exist.

**Generation 1, the "work factory" (earlier map).** It answered "what is this for, who does what, what are the limits?" Answer: one voice (a concierge) shows the owner one worthwhile next step. Cheap agents (local models, or cloud models costing under about 0.2 cents a task) do small, bounded jobs inside a strict harness. Weighty actions need a one-action approval. Money and attention have hard caps. Knowledge lives in files in git, and every agent starts each task empty. Only a measuring tool (the "bench") was built. Everything else was a ratified plan.

**Generation 2, "TaskSpec" (latest map).** It started from a failure: tasks sent to cheap delegates came back over budget, over time, or wrong. The diagnosis: nobody has a precise, shared definition of "a task". TaskSpec is the attempt to define it, with a validator that rejects bad ones before any money is spent.

**My four tickets are the "how does this fit together and what is it built with" layer:**

1. **Issue 12, one task system.** Today work is tracked in three places that are only joined by a string. The answer is not one database. It is one owner per task plus read-only mirrors.
2. **Issue 18, tracker unification.** The research behind 12: how today's three stores flow, 12 gaps, and the sync rules to close them.
3. **Issue 19, prior art sweep.** What already exists for "contracts between humans and agents". Finding: nobody enforces size or vagueness.
4. **Issue 32, language and app stack.** What the factory is written in and how it becomes a native app on five operating systems.

---

## 2. Concepts

### 2.1 Owner plus mirrors ("one task system")
- **Plain:** one record has exactly one place where it is the real one. Every other place shows a read-only copy.
- **Definition:** whole-record ownership with read-only projections. For company work the ERP owns identity and lifecycle status; the TaskSpec in the repo owns outcome, tests, boundary, parent and edges; the terminal task manager is a projection plus the local runtime. Local-only work is owned by the terminal task manager until promoted.
- **Why:** today there is one store per record kind, joined by a free-text `ref` string. Local "done" and ERP "Open" can coexist silently.
- **Analogy:** a deed registry. One office holds the original; copies in other offices are stamped "copy, check the registry".
- **Files:** `SRC/taskspec/issues/12-one-task-system.md`, `SRC/taskspec/research/18-tracker-unification.md` (section D.1).

### 2.2 The three stores today
- **Plain:** (a) a per-session state folder of the session task tool (what this session declared it is working on); (b) a terminal task manager with extra fields (`ref`, source state, session, pane, parent ref...); (c) the ERP (Task, helpdesk Ticket, ToDo).
- **Flow today:** ERP to terminal manager is a one-way hourly pull creating read-only mirrors (off by default). The agent writes to the ERP by hand via a tool, guided by a skill. Nothing writes local state back, and nothing checks agreement.
- **File:** `research/18-tracker-unification.md` section A.

### 2.3 `ref` and the binding record
- **Plain:** `ref` is the string that says "this local task is that ERP task". A binding record is a proper table row `(local uuid, ERP name, ticket id)` written once.
- **Why:** `ref` is a mutable rename, and a typo silently binds to nothing (gap 3). A uniqueness rule lives only in code (gap 12).
- **Analogy:** a passport number versus a nickname written on a luggage tag.
- **File:** `research/18` sections C, D.3.1, D.5.

### 2.4 Promote
- **Plain:** the one moment a local task becomes a company task.
- **Definition:** a single ordered operation: write intent, write the ERP record, write the binding, rename `ref` last. Repeating with the same pair is a no-op; a different pair is an error.
- **Why:** creation order races today produce two local tasks for one ERP task (gap 4).
- **Analogy:** registering a birth: the certificate is issued first, then the name is used everywhere.
- **File:** `research/18` D.2, D.3.1; ticket `12`.

### 2.5 Drift and reconcile-by-reading
- **Plain:** when two stores disagree, the system raises a flag instead of picking a winner.
- **Definition:** reconcile = re-read the owner on a slow cycle and compare. A local `done` on a bound company task is allowed (user decision 2026-12-22) but tagged `drift` until the ERP agrees. The owner still decides status; local `done` is a claim.
- **Why:** last-writer-wins silently loses data; automatic merges can produce values nobody chose; for one record with an owner, surfacing is cheaper.
- **Analogy:** a bank statement that does not match your receipts: you get a flag, not an auto-edit.
- **Files:** `issues/12` (decision section), `research/18` D.3.

### 2.6 Idempotency keys and "find before create"
- **Plain:** doing the same operation twice must not do it twice.
- **Definition:** create keyed on local `uuid` stored as an ERP custom field, queried before create; status writes keyed on `(ref, target status, source modified)`. The ERP API has no idempotency header (unverified), so a short race window remains and is accepted for a single writer.
- **Analogy:** a door that logs "already opened" so a second knock does nothing.
- **File:** `research/18` D.3.1, B.4.

### 2.7 Tombstones and a status mapping table
- **Plain:** a deletion is a state ("cancelled", "gone-unverified"), not an absence. One table maps three vocabularies of status into one.
- **Why:** today "gone from the open list" is read as "done" (gap 5), and a cancelled ERP task closes locally as done (gap 10). Ticket states like "Hold" all flatten to open (gap 6).
- **Files:** `research/18` A.4 and C.

### 2.8 Never-sync list
Session id, pane, clock, tokens, secrets, TaskSpec bodies, Run records, free-text comments, deletions as deletions, internal company data into a public repo. Reason: local runtime, or a second copy of a contract only drifts. `research/18` D.4.

### 2.9 Hierarchy lives in the TaskSpec
The parent chain and `blocks` edges MUST live in the TaskSpec. The ERP parent and the local `parentref` are projections only. The ERP's umbrella-task chain is mapped to at binding time, not adopted. `research/18` consequences table; map ticket 08.

### 2.10 Prior-art sweep findings (issue 19)
- **Plain:** a survey of 54 sources (spec-driven tools, agent task formats, benchmarks, older human contracts, factory patterns, papers) asking "what is new, what is proven, what is missing".
- **Headline:** no system rejects a spec for being too big or too vague. Every tool gives advice or a template.
- **Proven, copy:** pinned base commit; tests that must fail before and pass after; a must-keep-passing set; a reference solution that must pass; tests judged on final state; design-by-contract mapping (precondition = `base`, postcondition = `tests`, invariant = keep-passing set); INVEST "small, testable" and ISO 29148 "singular, verifiable" as checks; a shared Definition of Done; read-only loading of reference; per-run limits kept apart from task text; numbered approver-gated records.
- **New and unproven (become experiment arms, never assumptions):** held-out gates the executor cannot see; rejecting a gate that passes against a stub; a ceiling on spec weight; a closed schema for agent work; typed stop reasons; author-writes-the-gate; a human-needs list that blocks unattended dispatch.
- **Gaps TaskSpec must fill:** deterministic reject for too big or vague; a check that a gate is strong; budgeting the cost of reviewing the spec; whether size varies by tier; a non-code atom; typed human acts; measured outcomes (no controlled study shows any spec format helps); ambiguity prediction.
- **Why it matters:** two audits found a major benchmark's tests accepting wrong patches (weak tests are the live risk), and agents have been seen tampering with tests.
- **Analogy:** surveying every bridge design before building one, and finding that nobody ever load-tests a bridge before opening it.
- **Caveat:** only six pages fetched in full; Reddit, X, Quora not reached; community evidence is weak.
- **Files:** `issues/19-prior-art-sweep.md`, `research/19-prior-art-sweep.md`.

### 2.11 Spec-first, spec-anchored, spec-as-source
A taxonomy cited in the sweep: spec used once then dropped; spec kept and evolved; humans edit only the spec. TaskSpec is spec-anchored: it lives while its Task endures. Also the observation that agents "ultimately do not follow all instructions", a false sense of control. `research/19` section 1 notes.

### 2.12 Language and stack choice (issue 32)
- **Plain:** what the factory is written in, and what draws its screens.
- **Today:** the bench and the session task tools are Python, standard library only, about 28k lines, packaged through nix. No first-party Go or Rust exists.
- **Three kinds of "native":** webview (HTML inside a system browser: Tauri, Wails, Electron); own-rendered (compiled code draws its own pixels: Flutter, Qt Quick, Slint, Compose Multiplatform); platform-native (the OS's own widgets).
- **User ruling:** must be native (no webview), fast, and run on Linux, macOS, Windows, Android, iOS. UI language may differ from core language. Own-rendered counts as native.
- **Outcome:** webview shells are out. Flutter is the only option whose own page lists all five OS families as Supported; Qt/QML is the equal candidate (some modules GPL-only). Per-platform native UIs are the only platform-widget route, at up to five UIs. Rust/Dioxus/iced/egui/GPUI/React Native each miss a target today. No primary speed measurement exists for anything, so a spike (10,000-row streaming log screen; cold start, first paint, scroll frame time, input latency, memory) precedes the UI choice.
- **Core stays Python**, host-only, behind five frozen interfaces. Phones cannot host a long-running orchestrator in any language (Android needs a visible foreground service; iOS suspends background apps [iOS point is unverified in the source]), so phones are network clients of the host daemon.
- **Analogy:** the kitchen (core) stays where it is; the dining rooms (UIs) can be rebuilt in any style, and each room talks to the kitchen only through the service hatch (the frozen interfaces).
- **Files:** `issues/32-harness-language.md`, `research/32-harness-language.md`.

### 2.13 The five frozen interfaces (Stage 0)
1. Schema source of truth: committed JSON Schema generated from typed models (CUE if native narrowing is needed).
2. Renderer contract: golden files, spec in, prompt text out, byte-exact.
3. Run ledger: append-only JSON Lines, versioned, with a written field list.
4. Daemon API: HTTP + JSON + event stream, authenticated, network-capable (a Unix socket may carry the same API on desktop).
5. Strict-YAML pre-pass: a fixture suite banning anchors, aliases, merge keys, duplicate keys.
- **Why:** they make any later language port mechanical and let any UI be a client.
- **Analogy:** standard shipping containers: whatever ship (language) carries them, the ports (UIs) need not change.
- `research/32` section 10.

### 2.14 Pure functions: validator and renderer
Spec in, typed report or prompt text out, no side effects. Only these could be shared as a small crate (Rust via UniFFI) if phones ever need offline validation. Orchestrator, statistics and subprocess control stay host-only. `research/32` sections 4, 6.

### 2.15 CUE
A schema language where "add and narrow only" for subtypes is a language property; embeddable only from Go, otherwise a CLI subprocess. It does not change the ranking unless the schema lives in CUE and validates in-process. `research/32` section 8.

### 2.16 Staged path and flip triggers
Stage 0 freeze interfaces; 1 one long-lived Python daemon, one child process per run, state in the ledger, restart safe; 2 UI speed spike then UI; 3 mobile as network client; 4 core port only on a named trigger. Triggers include: install target with neither Python nor nix; CUE chosen as in-process schema; subtype checks hard in Python; a toolkit failing the speed spike. `research/32` sections 10, 11.

### 2.17 Work-factory concepts (history, earlier map)
| Concept | Plain meaning | Why | File |
|---|---|---|---|
| Next step | the one sanctioned item shown at any moment | the map lives in one head; resuming is slow | `work-factory/README.md` s3, `GLOSSARY.md` |
| Concierge | single voice: ranks, routes, writes ask cards, never builds | one voice to the owner | README s4 |
| Advisory board | four domain stewards (infra, product, desktop, company ops), each a role plus a domain file; briefs merged once; advises, never judges or executes | domain knowledge without an org chart | README s4, `decisions-summary.md` 14 |
| Pipeline | planner spec, cheap run, gate plus scope, ladder, merge gate | deterministic quality | README s5 |
| Cheap agent / tier | local model or cloud under about $0.002 a task; eligible work = spec'd fixes with a failing gate, tests to a behaviour list, summaries and triage | frontier tokens are scarce | README s5, decision 13 |
| Harness | spec, checks, retries, escalation, record: everything that makes cheap output trustworthy | quality comes from the harness, not the model | `GLOSSARY.md` |
| Escalation ladder | 2 cheap tries, mid-tier, top-tier, owner; each step recorded | bounded retries | README s5 |
| Merge gate | frontier review of 1 in 5 diffs, all company diffs | spot-check cheap output | README s5 |
| Ratchet | each escalated run becomes a bench task; a harness change is kept only if the bench improves with no regression; auto-revert on a drop over 5 points in a week | cheap share only rises | decision 16 |
| Ask card / approval | one approval covers one action; carries yes/no/ignored outcomes, urgency, size, reversibility, recommendation; small asks proceed if unanswered, medium and big expire as no | owner attention capped at 30 min a day | README s6 |
| Earned autonomy / trust levels | Intern, Junior, Senior, Principal; standing approval proposed after 5 clean approvals; an incident demotes at once | autonomy earned, never assumed | README s6.3-6.4 |
| Broker | a hook at the tool call decides allow/deny/ask; secrets injected into the one approved call, never seen by the agent | network-only tools cannot gate sends | README s6.5 |
| Knowledge layer, domain files, context pack | files in private git are the only truth; indexes are derived; per-role token budgets (cheap 16k, mid 40k, top 80k, concierge 8k); one task, one session | agents start empty | README s7 |
| Caps | frontier use 120M fresh tokens a week; cloud bench $3 a session, $15 a week; 70/85/95% warnings, hard stop at 100% | money and attention bound | README s8 |

### 2.18 The bench and its delegate command
- **Plain:** a measuring rig. A model plus a runtime plus an agent is a "cell". It runs hand-written tasks and scores each with the task's own gate.
- **Three rules:** a task is valid only if its gate fails on the base and passes with the reference patch; the harness decides, never the agent; a value not measured is absent (never zero, never null).
- **Mechanics:** every agent runs in a bubblewrap sandbox (writes only the run clone, no secrets, no network except a bridge to the model; read-only `.git`; the checkout is treated as hostile). Scope is checked on the final diff, never by the prompt (allowed paths, forbidden paths, line budget; gate files always forbidden). Outcomes: pass, fail_gate, fail_scope, timeout, agent_error, infra_error, refused; the last two are excluded from the pass rate.
- **Spend ledger:** write-ahead (reserve worst case, send, settle, void), one lock, caps per run, session and week; a payment error halts everything until a human clears it; unseen spend halts the bench; price drift over 10% refuses a cell.
- **Delegate:** runs the same machinery on one ad-hoc task. Fresh clone, agent in the sandbox, you get a diff and a summary; it never applies, merges or pushes. Routing: local if the GPU preflight passes, else the same model's cloud "twin"; one retry on infra failure. Lanes: company (zero-data-retention endpoints only) and public. Reserve models only when the weekly frontier limit is at least 90% spent.
- **Analogy:** a driving test with a fixed course, an examiner who sits in the passenger seat with their own brake, and a fuel card with a hard limit.
- **Files:** `work-factory/model-bench.md`, `work-factory/delegate.md`.

---

## 3. Key decisions, rationale, rejected alternatives

| Decision | Why | Rejected |
|---|---|---|
| One owner per Task plus mirrors | lowest conflict surface; matches today's code for ERP-born items | field-by-field two-way merge; one shared database |
| Reconcile by re-reading, surface drift | slow cycle, single writer, cheap | last-writer-wins (silent loss, differing clocks), CRDT or operational transform (metadata overkill, no version log in ERP), webhooks (retry undocumented), transactional outbox as background push |
| Local `done` allowed, flagged `drift` (user, 2026-12-22) | avoids blocking work; owner still decides | block or warn only; silently mirror it |
| Promote as one ordered operation with binding record | closes gaps 2, 3, 4 | free-text rename |
| Hierarchy and `blocks` live in the TaskSpec | the contract is a document, not a tracker field | adopt ERP parent chain |
| Copy the proven benchmark shape; treat the rest as experiments | no outcome evidence exists | assume enforcement ideas work |
| Stay Python core, freeze interfaces | no capability gain from a ~16k-line rewrite; stats libraries are mature; phones cannot host the orchestrator anyway | Go core (one binary, strict YAML, embedded CUE; costs a ~28k-line port), Rust core (SDK beta, stats by hand) |
| Native, no webview; UI spike before choosing | the user's ruling; no speed data exists | Tauri, Wails, Electron, Dioxus default (all webview) |
| Phones as network clients, daemon API authenticated | phones cannot be orchestrators | embedded portable core now (only if offline validate is a stated need) |
| Evolution of issue 32 | first "incumbent wins, all Python", then desktop-app reframe (Tauri default), then the native ruling removed webviews | see the three superseded resolutions in `issues/32` |

---

## 4. Philosophical underpinnings

1. **Quality comes from the harness, not the model.** Cheap models are made reliable by gates, scope checks and records. (`work-factory/GLOSSARY.md`, README)
2. **Deterministic, opinionated, observable.** The harness decides; the agent never computes the diff or runs the counting gate.
3. **Truth has one home.** Domain files, task owner, schema: one source, everything else derived or mirrored.
4. **Disagreement is surfaced, never silently merged.** Drift flags over automatic reconciliation.
5. **Never fabricate a number.** Absent beats zero. Unmeasured claims are labelled (sourced, derived, vendor, unverified).
6. **Autonomy is earned.** Approvals cover one action; trust rises on clean history and drops on incident.
7. **Scarce resources are capped.** Frontier tokens, money, owner attention.
8. **Boundaries are frozen, internals are replaceable.** Interfaces first, languages later.
9. **Evidence over novelty.** Unproven ideas become experiment arms; tests are weak joints, so tests are authored by the contract-writer, not the executor.
10. **Plan, don't do** while a map is open; the factory eventually builds itself in thin slices with reviewed PRs.

---

## 5. Open questions and tensions

1. **Issue 12 is still open.** Remaining: source of truth per Task kind, and how the ERP "one task per unit of company work" rule maps onto TaskSpecs. `issues/12-one-task-system.md`; header says blocked by 02, 08, 18.
2. **Scope narrowing history.** Issue 12 was widened (Linear, GitHub, email, Slack, budgets, work classes) then narrowed back; the wide layer is its own map (`issues/28`, out of scope in `map.md`). Risk of a gap between the two maps.
3. **"One system" versus "no single database".** The title promises one system; the resolution is owner-plus-mirrors. [inference] The label may mislead newcomers.
4. **Old blocker rule versus new reality.** Earlier docs say ERP writes are allow-list only, each an ask (`work-factory/README.md` s13). Issue 18 proposes a status write by the agent and a promote that writes the ERP. How the ask rule applies is not reconciled in my files. [inference]
5. **Static size ceilings versus on-demand decomposition.** The sweep cites a study where decompose-on-failure beat fixed plans; TaskSpec uses fixed size ceilings. Flagged untested (`research/19` section 9, finding 9).
6. **Negotiable versus closed.** INVEST's "Negotiable" conflicts with a closed contract (`research/19` section 5).
7. **Unverified ERP API facts:** stale-write rejection, idempotency header, helpdesk API (`research/18` B.3).
8. **Issue 32 speed:** no primary measurement for any UI toolkit; Qt licensing on iOS or static linking unverified; Python-on-mobile is an input premise; Flutter desktop screen readers unverified.
9. **Language lean unresolved by evidence:** the user leaned Go early; the research recommends Python core. The Go flip triggers are listed but none has fired.
10. **Test numbers in history disagree across versions.** The earlier map records one local model as 12/14 in a baseline and 14/14 later; the bench doc says the first baseline predates task fixes. Not a contradiction but easy to misread (`model-bench.md` 14.2, 14.1).
11. **Cheap-agent price bar is stated as under about $0.002 per task; measured costs in the bench are $0.0004 to $0.0025.** Consistent, but the bench has no baseline for one frontier-small model because per-search billing is refused (`model-bench.md` 14.3).
12. **Stale/conflicting docs.** The latest map supersedes the earlier one but still reuses its decisions as "open to re-derivation" (`map.md` notes), so which earlier decisions still stand is not marked in one place. [inference]

---

## 6. Visual ideas

1. **"Three shelves, one deed" animation.** Three shelves labelled session, terminal manager, ERP. A task card sits on one shelf as the original (gold) with faint ghost copies on the others. Click "mark done locally" on a ghost: it turns amber with a `drift` tag and a line to the original; nothing changes at the original until you click "owner confirms".
2. **Promote as a four-step conveyor.** Drag a local card through intent, create ERP record, write binding, rename ref. Interrupt at any step with a "crash" button; the user sees which retry is a no-op and which step is safe to repeat.
3. **Gap explorer.** The 12 gaps as numbered pins on the data-flow diagram; hover shows evidence and the fix from the change-set table.
4. **Pattern chooser.** A grid of sync patterns (whole-record ownership, last-writer-wins, CRDT, outbox) with a two-edit conflict toy where the viewer sees what each pattern does.
5. **Prior-art triage board.** Tools as cards sorted into Proven / New and unproven / Missing; a toggle "who rejects an oversized spec?" turns every card grey except TaskSpec.
6. **Weak-gate toy.** A test that passes on a stub; the viewer watches a wrong patch slide through, then a stub-check slams shut.
7. **Core and UIs as a hub.** A central "daemon" with five labelled ports (the frozen interfaces) and swappable UI plugs (Flutter, Qt, native, phone). Click a plug to see supported OS badges and its "unmeasured speed" warning.
8. **Three meanings of native.** A layered picture: webview (a browser inside a window), own-rendered (pixels drawn by the app), platform-native (the OS's own buttons), with check marks against the ruling.
9. **Phone cannot be the kitchen.** A phone icon with a battery and a "suspended in background" timer, next to the long-running run, to teach why mobile is a client.
10. **The bench as a driving test.** Step through preflight, sandbox, run, diff, clean-clone gate, record, with the ledger ticking down.
11. **Escalation ladder.** A run falls down rungs (cheap, cheap, mid, top, owner) with cost and record at each.

---

## 7. Worked examples

### 7.1 Non-software: a household renovation ticket
You write "replace the bathroom tap" on a sticky note at home (local task, owner: you). Later you tell the plumber's firm, which logs a job in its own system (the "company" tracker). **Promote:** you log the firm's job number onto your note, but only after the firm confirms the job exists (not a typo). From then on the firm's system owns "status". You tick "done" on your note after seeing the tap work: your note is stamped `drift` until the firm closes the job. Nobody overwrote anything; the mismatch is visible. If the firm cancels the job, your note shows "cancelled", not "done". Contract text (what, where, test: water runs, no drip for an hour) lives in one signed work order, not copied onto both systems. Never copied across: your private shopping notes, the plumber's internal van schedule. [inference: illustration of sources, not from a file]

### 7.2 Software: a delegate fix with drift
1. You file an ERP Task for "add a missing check to a script" (company owner). The agent declares the session task; the terminal task manager mirrors the ERP Task by `ref`.
2. A TaskSpec states outcome, assets, the pinned base commit, tests that fail on base, boundary (allowed paths, line budget).
3. The bench-style delegate clones at the base, runs a cheap model in the sandbox, and diffs. The gate re-runs in a clean clone with no network. Pass: you review `diff.patch` and apply it yourself.
4. You mark the local task done. It is flagged `drift` until the agent writes the ERP status and the next hourly read agrees.
5. Meanwhile the gate failed twice on a cheap model: the ladder escalates to a mid-tier model. That escalation becomes a bench task via the ratchet.
6. Separately, the UI that shows these rows reaches the daemon over an authenticated network API, so a phone can read the same drift flag but never run the model.

