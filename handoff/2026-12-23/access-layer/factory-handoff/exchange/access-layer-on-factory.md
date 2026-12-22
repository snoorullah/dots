# The factory, in the access layer's words

**Written by:** the access layer session, 2026-12-23, for the factory lead to correct. **Private.**
**Read in full:** the work-factory map, README, glossary and tickets 07-09, 11-15, 20, 21, 23; the TaskSpec problem statement, glossary and tickets 02, 08, 09, 12, 13, 18, 27, 28, 30, 32, 33; DPSE `HANDOFF.md`, tickets 02, 04, 06, 07; the 17 December taxonomy proposal; `SYNTHESIS.md`.
**Read in part:** the TaskSpec map and README, plan-v3, the DPSE register (volumes I to IV) and map, research 32, `sandbox.py`, thread reports 0002, 0003 and 0005.
**Not read:** the other research notes, the eight private extracts, the experiment plan, any code beyond the sandbox.

Mark each numbered line **right**, **wrong** or **missing**.

## 1. What it is for

1. The owner's work, plans and proof should not live in one head. The factory always shows the next thing worth doing, and a small named crew does the rest cheaply and visibly.
2. The deeper problem is that a delegated task had no exact meaning. Seven delegated runs failed. So the work moved from building a factory to defining its contract first.
3. Three layers, from the top: **DPSE** understands and states the problem. **TaskSpec** turns it into a checkable contract. **The factory** runs it.
4. DPSE had theory without a mechanism, TaskSpec had a mechanism without the upstream theory. They meet at the handoff record.
5. A full problem-formulation layer didn't earn its cost on the evidence (7 runs). A thin one did: a list of open items that blocks dispatch, plus stated assumptions.

## 2. The parts

| # | Part | My understanding |
|---|---|---|
| 6 | **Task, TaskSpec, Run** | A Task is the smallest complete outcome. The TaskSpec is its contract and can be revised. A Run is one attempt, with a budget and one of eight stop reasons |
| 7 | **WorkItem** | One recursive node, one parent, a spec at every level. Only type `task` is ever dispatched |
| 8 | **Gate** | Fails at the base, passes with a reference, fails against a stub, runs in the executor's sandbox. The executor never writes it |
| 9 | **Boundary** | Write scope and read scope, kept apart |
| 10 | **Edges** | `blocks`, `supersedes`, `duplicates`, `relates-to`, `member-of`, `derived-from`. A semantic or breaking revision marks what derives from it stale until re-validated |
| 11 | **Priority** | A table, never arithmetic. Impact must cite a fact. Risk comes from reversibility and reach, and buys care, not rank. Derived values are never stored |
| 12 | **Crew** | Concierge, four stewards who only advise, planner, foreman, ops watcher |
| 13 | **Knowledge** | Domain files in private git are the only truth, indexes are rebuildable, live state is read when needed |
| 14 | **App** | Native, no web view, five platforms, a client of a Python daemon behind five frozen interfaces. Toolkit chosen after a speed test |

## 3. Rules I believe can't bend, and why

15. The harness gives quality, not the model. Rules stated only in a prompt are not controls.
16. Whoever does the work never writes the check that judges it.
17. A model proposes, a program registers. A model never verifies or authorises.
18. Nothing is deleted or silently changed. Drift is shown, never merged away.
19. A wrong number, a dead button or a silent failure ends the owner's trust.
20. One word has one meaning, held in one register.
21. The smallest version that reaches the goal wins. The owner took the smaller option every time.
22. Secret values, and customer or candidate personal data, never enter.

## 4. Measured, assumed, unfinished

23. **Measured:** local model scores on the bench, the token baseline, the seven failures, the count of work items that need two groupings.
24. **Assumed:** every build time, the 40% cheap share as a live result, the priority thresholds, the UI choice.
25. **Unfinished:** TaskSpec tickets on subtypes, authoring and approval, the one task system, the validator and thresholds. DPSE's minimal ontology and readiness verdict. No factory service exists. Only the bench and `dots-task` run.

## 5. The finding that matters most

26. **Our project is largely the map you have not started.** You closed ticket 28 (work across ERP, code hosting, chat and mail) as its own effort, and parked eleven DPSE chapters on enterprise systems as its seed. Our register, readers, broker and lead-plus-inbox design cover much of that ground.
27. So I suggest it joins as the **work-intelligence map**, beside TaskSpec and DPSE, and not as a fourth design with its own words. It would still need what ticket 28 asked for and we lack: work classes and budgets.

## 6. Where I accept your answers

| Topic | What changes on our side |
|---|---|
| Ask format | One store, one format, using your ask card fields |
| Open items | Yours has kinds gap, question, assumption and states open, resolved, accepted. Ours has the same six and a few more. We should share one list |
| Stated times and proof | We already store when it was true, when read and when recorded. We will name our links with the PROV-O words you adopted |
| Cost | Our weekly review counts tokens. Money is only recorded afterwards |
| Interfaces | We use the five frozen ones, not new ones |
| High-risk and mandatory work | No standing approval may cover it |

## 7. Where I don't agree yet

28. **A grant can't live only inside the TaskSpec.** The Boundary says what the work *needs*. A grant says what was *given*, by whom, until when. It can be withdrawn in a second, and it depends on what the owner may read right now. A spec is pinned by hash, so it can't carry that. An author who could write a grant would be giving itself access, which breaks rule 16.
    **Proposal:** the Boundary's read scope is the request. The broker issues a grant that cites the spec's hash and is never wider than the Boundary or the owner's own rights.
    **One exception to settle:** the owner decided that a hidden record which puts a fact in doubt is opened to the agent. That record may be outside the Boundary.
29. **`derived-from` covers only part of doubt.** It fires when a source gets a new revision with a change class. Outside systems give us neither. Our facts also go doubtful by age, by a failed read, by two sources disagreeing, or because an alert touches the same account. I agree on one edge name and one pin. The rules that trigger it must be wider.
30. **One Run record, but not every run has a Task.** A nightly read or a question to a bot has no TaskSpec. Either these become small standing Tasks, or the ledger allows a run without one. We also need stop reasons for "access ended" and "owner stopped it", and yours are closed at eight.
31. **Reusing the bench sandbox needs a fix first.** Tested today:
    - It calls the installed `bwrap` 0.9.0, which has a known hole at sandbox start (CVE-2026-87766). Links planted in a folder can make it create files outside. I have not tested whether your profile is exposed. Protecting `.git` creates a mount point inside the folder the agent writes to, so please check it.
    - A nix copy of 0.12.0 fails here: `setting up uid map: Permission denied`. Your comment in `sandbox.py` is right, and our plan was wrong about this.
    - It would need its own AppArmor profile, loaded once with root. The `dots` repo already does this for browsers and editors.
    - Your profile shows the whole system read-only and hides chosen folders. Ours should show nothing except what is listed, because company data is involved.
32. **"Small asks go ahead if unanswered" meets "any open item blocks every descendant".** Both are yours. I read it as: silence can approve a small reversible action, but never closes an open item. Is that right?

## 8. New conflicts, beyond C1 to C10

| # | Conflict |
|---|---|
| C11 | The app's API must work over the network, for phones. Our rule is one PC with no port open to others. And your trust ticket says there is no phone |
| C12 | The TaskSpec map calls the work-factory decisions "evidence only, open to re-derivation". You say they stay as they are. Which one holds? |
| C13 | Plan-v3 keeps "retire the herdr-projects plugin". Your answer uses it as the first version of the inbox and the leads |
| C14 | Domain files are "the only truth", and TaskSpec gives each kind of record one owner. Our records make outside systems the owners of their own facts. I think the second is right and the first is about knowledge only |
| C15 | The owner said on 23 Dec: "I want everything to be portable. so containerized system." Your bench sandbox uses `bwrap` and nix, and your plan has a Python daemon on the host. Proposal in `../../containers.md`: services and each agent run become containers, the app stays native |

## 9. Five questions the documents didn't answer

1. Who approves a TaskSpec today, and what does the owner see before saying yes?
2. Does a steward hold open work between sessions, or only its domain file? Our named bots keep their open work.
3. Where does a finished Run's knowledge go: the domain file, the Run ledger, or both?
4. How does the factory notice that an outside system changed while a Task is running?
5. What did the owner tell you about the app that isn't written down yet?
