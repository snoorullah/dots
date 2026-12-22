# The work factory: overview

A personal system where agents do the owner's work.
A deterministic harness controls them.
The owner approves what matters and sees one next step.

> Status: design ratified, build not started.
> Only the model bench exists today (see `model-bench.md`).

---

**TL;DR**

1. One person, many agents, one voice (the concierge).
2. Cheap agents do bounded work. Gates and scope checks judge it.
3. Weighty actions need an approval. Autonomy is earned, never assumed.
4. Knowledge lives in files in git. Agents start empty each task.
5. Money and attention both have hard caps.

---

## 1. What exists today versus what is planned

| Part | State | Evidence |
|---|---|---|
| Model bench (measure models and harness) | **exists**, on a feature branch | tests, 14 tasks, recorded runs |
| 24 ratified decisions | **exists**, written | `decisions.md` |
| Re-derived build plan (22 slices) | **exists** as a draft plan | not built |
| Concierge, board, planner, foreman, watcher | **planned** | no code yet |
| Approval broker, ask cards, standing approvals | **planned** | no code yet |
| Knowledge layer (domain files, indexes, packs) | **planned** | no code yet |
| Daily view, weekly review, ratchet | **planned** | no code yet |

Every size and time figure for the build is an estimate.
Only bench and model numbers are measured.

---

## 2. The problem

The owner works across many repos, tickets and clusters.
Three things go wrong:

1. **The map lives in one head.** After a day away, resuming is slow.
2. **Frontier-model tokens are spent on routine work.** Most work is small and bounded.
3. **Controls rot.** Dead buttons, wrong numbers and silent failures end trust in a tool.

---

## 3. North star and outcomes

> One system that always shows the next thing worth my time,
> while a small named crew of agents does the rest:
> cheaply, visibly, and without me holding the map.

Four outcomes, in priority order:

| # | Outcome | Working at 4 weeks (target) |
|---|---|---|
| 1 | A sanctioned **next step** is always shown | no "what now" gap over 10 min in a work session |
| 2 | Agents do the work, **cheaply** | cheap share 40%+ by task count, gates passed, spend inside caps |
| 3 | One **trustworthy surface** | zero dead controls |
| 4 | **Map and proof outside the head** | resume after a day away from the shell alone |

Failure signs (stop or redesign):

- The owner stops opening it for a week.
- Cheap share under 40% after 4 weeks, or frontier spend not falling.
- Any cap breached, or cost per task rising two weeks running.
- More time fixing agent output than doing the work directly.

*Targets, not measurements. None has been measured yet.*

---

## 4. The agents

```
YOU  <-- one voice: ranked next steps + ask cards
 |
CONCIERGE   cheap-model router; convenes the board for plans
 |
ADVISORY BOARD (on demand, medium/big work only)
 |- infra steward        -+
 |- product steward      -| each = a role + a domain file
 |- desktop/dots steward -| (decisions, history, runbooks,
 |- company-ops steward  -+  open work)
 |   briefs -> one synthesis -> YOUR APPROVAL (ask card)
 v
PIPELINE: planner spec -> cheap run -> gate+scope -> ladder -> merge gate   (foreman)
 |
run records -> domain files + nightly ratchet      OPS WATCHER: infra, budgets, incidents
```

| Agent | Does | Never does |
|---|---|---|
| **Concierge** | ranks next steps, writes ask cards, routes work, convenes the board | build anything |
| **Advisory board** (4 stewards) | each writes a short brief from its domain file; one agent merges them | judge quality, execute, approve its own work |
| **Planner** | turns an approved plan into specs and the day's typed blocks | run code |
| **Foreman** | cheap runs, escalation ladder, merge gate, nightly ratchet | decide what to build |
| **Ops watcher** | watches infra and budgets, raises incidents, makes emergency calls within bounds | act outside a written runbook |

Model choices:

- Concierge: a cheap router. It escalates to a mid-tier model for judgment calls.
- Board synthesis: top-tier model for big plans, mid-tier otherwise.
- No debate rounds. Briefs merge once.
- Small work skips the board and goes straight to the pipeline.

---

## 5. How work flows

```
 approved plan
     |
 [1] SPEC        named files, gate argv, forbidden paths, limits
     |           (gate must FAIL on the base commit first)
 [2] CHEAP RUN   clean worktree, sandboxed, 2 tries on different models
     |
 [3] GATE+SCOPE  gate re-run in a clean worktree; diff must stay in scope
     |
 [4] LADDER      cheap x2 -> mid-tier model -> top-tier model -> ask the owner
     |           every step recorded
 [5] MERGE GATE  random 1 in 5 diffs reviewed by a frontier model
     |           (every diff on company repos)
     v
 draft PR the owner merges
```

Rules the harness enforces, not the prompt:

1. The spec names files, the gate, forbidden paths and a diff-line budget.
2. Tests and gate files are off limits to the agent.
3. One worktree and one append-only run record per run.
4. Temperature 0 and a seed where the endpoint supports one.
5. Pinned endpoint and quantisation.
6. Cheap agents give no review verdicts.

**Cheap-eligible work:**

- Spec'd fixes with a failing gate and a bounded diff.
- Tests written to a stated behaviour list.
- Summaries, drafts and triage, checked by a schema or a spot check.

**Cheap tier** = local models, plus cloud models measured under about $0.002 per task.
Company work goes only to zero-data-retention endpoints.

**The ratchet** (planned, nightly, on a fixed token budget):

1. Every escalated run becomes a labelled bench task.
2. A change to a spec template, gate or routing is kept only if the bench improves with no regression.
3. A drop of more than 5 points in a week auto-reverts the change.

---

## 6. The approval model

### 6.1 Ask cards

An **ask** is anything the factory needs from the owner.
Every card carries:

- What happens on yes, on no, and if ignored.
- Urgency and deadline, with the reason.
- Size (small / medium / big) and reversibility.
- The recommendation, one-line why, cost, and a link to full context.

If unanswered at the deadline:

| Size | Result |
|---|---|
| small | proceeds on the recommendation |
| medium, big | expires as "no" |

### 6.2 What always needs an ask (by default)

Mail and messages, using secrets, deploys, cluster applies, merges, releases.
**One approval covers one action and nothing after it.**
Secrets are injected into the one approved call by a broker.
The agent names the secret and never sees the value.

### 6.3 Earned autonomy

| Mechanism | Rule |
|---|---|
| Rule table | action kind x repo x reversibility. Matches are never asked. No match = asked. Owner can see and edit it. |
| Standing approval | proposed after 5 clean approvals in a row. Owner decides. Revocable. |
| Emergency call | only after an incident alert is unanswered 10 min (or owner away), and only a written, reversible runbook step. Reported afterwards. |
| Never standing | messages to people, spend past a cap, production releases |

### 6.4 Trust levels

| Level | Meaning |
|---|---|
| **Intern** | read-only |
| **Junior** | one approval per action |
| **Senior** | standing approval |
| **Principal** | nightly unattended |

An incident traced to a standing approval demotes that kind to Junior at once.
It must re-earn 5 clean approvals.

### 6.5 The broker (planned)

```
agent tool call --PreToolUse hook--> policy engine: allow | deny | ask
                                          |
                                     ask card + desktop banner
                                          |
                               approve -> injector runs the one call
```

- Policy engine: Microsoft's open-source agent governance toolkit, pinned.
- Our part: ask card, banner, secret injection, the gate for a second agent runtime.
- Network-only tools cannot gate sends, deploys or merges, so the hook sits at the tool call.

---

## 7. The knowledge layer (planned)

```
DOMAIN FILES (private git)   the only truth; edits via checked proposals
   | indexed by (derived, rebuildable, never hand-edited)
   |- qmd         search over files + run records       day 1
   |- mempalace   verbatim sessions, tiered loading     day 1, benchmarked vs qmd
   '- Graphiti    facts-valid-now graph                  only if a recall eval shows misses
PACK BUILDER     reads indexes + a code graph, fixed budget per role, cites sources
LIVE SOURCES     cluster / ERP / git read at pack time, never stored as memory
```

1. **Domain files are the only truth.** Every index is derived.
2. **Writes are proposals.** Agents propose edits as git branches.
3. **Checks gate them.** A secret/PII scan and a schema check run first.
4. **A nightly merge applies them.** A wrong fact is fixed by a revert.
5. **Live state is read, not remembered.**

Context packs, fixed per role:

| Role | Pack budget (tokens) |
|---|---|
| Cheap agent | 16k |
| Mid-tier model | 40k |
| Top-tier model | 80k |
| Concierge | 8k |

The builder trims to fit and logs what it dropped.

**One task = one session.** The concierge too.
Every session ends with its task, under a turn cap.
Resuming means a fresh session and a new pack.

---

## 8. Budgets and caps

| Cap | Value | Basis |
|---|---|---|
| Frontier-model use | 120M fresh tokens per week | decided; cache reads not counted |
| Cloud bench spend | $3 per work session (decided as $3/day), $15/week | implemented in the bench ledger |
| Owner attention | 30 min/day on asks | decided |
| Owner build time | 300 min/week | decided |

- Warnings at 70%, 85% and 95%. Hard stop at 100%.
- Raising any cap is an ask.
- The 120M cap is a start. It is lowered as cheap share rises.
- Baseline context (measured, 28 days): 40M to 180M fresh tokens per week.
  A heavy week will hit the stop.

Attention overflow: asks are ranked by urgency x size.
What fits is shown. The rest is held, with a count and what holding costs.

---

## 9. The day and week

| Item | Rule |
|---|---|
| Plannable | about 70% of a week; 30% reserve |
| Blocks | 45, 90 or 180 min, ending before fixed daily anchors |
| Block types | priority, energy, effort, importance, urgency |
| Per block | one main goal, a few small alternates |
| Interrupts | only incidents break a block; urgent senior asks are done now, others queue |
| Bookends | morning ranked plan; evening recap; weekly review |

---

## 10. How it is observed

Decided:

- Daily view: spend vs cap, asks shown vs held, blocks plan vs actual, cheap share, escalations.
- Cadence: daily glance, weekly review, monthly calibration.
- Every run leaves an append-only record.

Loudness by urgency:

| Event | Signal |
|---|---|
| incident | sound + banner |
| urgent ask | banner |
| everything else | a badge in the next-step list, no sound |

Trust rules:

- A broken control is hidden until fixed, with proof.
- A wrong number or silent failure is a first-class incident.

Not yet decided: which surface hosts the views, and what an audit looks like.

---

## 11. The trust ladder for autonomy

```
1. Drafts       every job ends as a draft the owner merges
2. Standing     after 2 clean weeks, standing approvals start
3. Nightly      unattended runs, personal repo only
```

- Company work joins only after the personal repo meets the 4-week marks.
- Company jobs start read-only: summaries, triage, drafts.
- Earliest company check: the end of week 7 of the build (estimate).
- Never enters the factory: secret values, customer or candidate PII.

---

## 12. The build (estimate)

1. Thin slices of every part, by a frontier model in reviewed PRs (weeks 1-3).
2. Then the factory builds itself: first jobs are the owner's known pain fixes (weeks 4-6).
3. 22 slices, about 650 min of owner time, about 118 agent-hours (estimates, unmeasured).
4. Owner build time stays under the 300 min/week cap.
5. First slices: model pin, bench on main, public-repo name lint, run record and spec schema, spend ledger.

---

## 13. Explicit limits

- Agents never read secret values.
- Local-only data may be read by local, cloud and frontier models. It is never synced or written upstream.
- Free cloud endpoints may keep prompts. Personal data goes only to paid no-retention endpoints.
- Writes to the company ERP: an allow-list only (comment, status, link on owned tasks), each an ask.
- Hard stops: money caps, secrets, PII, the ask-first list, off-list writes, new public-repo leaks.
