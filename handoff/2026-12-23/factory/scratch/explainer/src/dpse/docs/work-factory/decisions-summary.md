# The 24 ratified decisions

Each decision was settled by the owner in plain words.
Ticket files are `issues/NN-*.md` in the planning notes.
Quoted figures are targets or caps, not measurements, unless labelled measured.

---

**Contents**

1. Purpose and success
2. Scope and limits
3. Day and week
4. Trust and attention
5. Cheap agents and the harness
6. Knowledge and context
7. The agents and the build

---

## 1. Purpose and success

| # | Decision | Ticket |
|---|---|---|
| 06 | **North star.** Always show the next worthwhile step; a small named crew does the rest, cheaply and visibly. Order: next step, cheap agents, trustworthy surface. At 4 weeks: next step always shown, cheap share 40%+, zero dead controls, resume after a day away. | `06-why-and-success.md` |
| 11 | **Measures.** Cheap share by task count leads; token share is a trend beside it. Frontier cap 120M fresh tokens a week, lowered by measurement. Daily view, weekly review, monthly calibration. | `11-measures.md` |
| 03 | **The 40% floor.** Holds by task count, not tokens. Judgment sessions hold most output tokens, so a token ceiling with specs is near 11% (estimate). | `03-forty-percent.md` |

## 2. Scope and limits

| # | Decision | Ticket |
|---|---|---|
| 07 | **Scope.** Personal repo first. Company work joins after the personal repo meets the 4-week marks, read-only first. Secret values and customer or candidate PII never enter. Mail, secrets, deploys, applies, merges and releases are asked, one action at a time. Secrets are injected, never read. | `07-work-scope.md` |
| 09 | **Boundaries.** Hard money caps with 70/85/95% warnings. ERP writes only on an allow-list, each an ask. Public repo: strip names forward and lint, no history rewrite. Local-only data may be read by any model, never synced. | `09-boundaries.md` |
| 04 | **Binding rules.** 25 standing rules apply from earlier decisions. Five conflicts with the brief were handed to the boundaries ticket. | `04-binding-rules.md` |
| 20 | **Approval broker research.** No product ships one approval per action with a push. Glue is needed. Shortlist fed the charter. | `20-approval-broker.md` |

## 3. Day and week

| # | Decision | Ticket |
|---|---|---|
| 10 | **Day and week.** About 70% of a week is planned. Fixed 45, 90 or 180 min blocks that end before fixed daily anchors. Each block typed by priority, energy, effort, importance, urgency. Only incidents break a block. Morning plan, evening recap, weekly review. | `10-day-and-week.md` |

## 4. Trust and attention

| # | Decision | Ticket |
|---|---|---|
| 08 | **Role and attention.** Owner alone: design approval, spend past a cap, company priorities, anything said to people, the next-step pick. Never again: ticket bookkeeping, PR babysitting, PR prose, alert and inbox triage. Up to 30 min a day of asks; 300 min a week of building. | `08-role-and-attention.md` |
| 12 | **Trust rules.** Dead buttons, wrong numbers and silent failures end trust. A visible fix with proof restores it. Loudness by urgency: incident sound, urgent banner, rest a badge. | `12-trust-rules.md` |
| 21 | **Earned autonomy.** A rule table marks trivial asks. A standing approval is proposed after 5 clean approvals. Emergency calls only for runbook-reversible fixes after 10 min unanswered. Messages to people, spend past a cap and prod releases never become standing. An incident demotes a kind at once. | `21-earned-autonomy.md` |
| 05 | **Authority models.** Four models compared. Recommended: pipeline plus merge gate behind one concierge, with a budget incident as the only interrupt. | `05-authority-models.md` |

## 5. Cheap agents and the harness

| # | Decision | Ticket |
|---|---|---|
| 13 | **Cheap tier.** Local models plus cloud models under about $0.002 per task. Work: gated fixes, tests to a spec, summaries and triage. Ladder: 2 cheap tries, mid-tier, top-tier, owner. A frontier model reviews 1 in 5 diffs, all company diffs. Structured output via a typed-function tool. | `13-cheap-agent-tier.md` |
| 02 | **Harness patterns.** 11 rules: schema-checked spec, gate must fail on base, gate files off limits, re-run in a clean worktree, bounded retries, one worktree and one append-only record per run. | `02-harness-patterns.md` |
| 16 | **Cheap-share ratchet.** Each escalation becomes a bench task. A change is kept only if the bench improves with no regression. Nightly, capped. Auto-revert on a drop over 5 points. | `16-cheap-share-ratchet.md` |
| 01 | **Local models.** First research could not measure (disk saturated). It led to the bench. | `01-local-models.md` |
| 17 | **Measure local models.** Measured on the bench: see `model-bench.md` section 14.1. Two local picks, one small fallback, one not fit. | `17-measure-local-models.md` |
| 18 | **Uncensored and tiny models.** One candidate checks out but is untested for tools. Light edits stay near base on public benchmarks. Five poisoned files found: vet every file before load. | `18-uncensored-and-tiny-models.md` |
| 19 | **Sales and marketing models.** Deterministic first, small extractor second, an LLM for leftovers. No credible public fine-tune for scoring or cold email. Cost figures are derived. | `19-sales-marketing-models.md` |

## 6. Knowledge and context

| # | Decision | Ticket |
|---|---|---|
| 22 | **Knowledge research.** Start-empty agents with per-task packs are the norm. Heavy graph retrieval is mostly unneeded. Two shortlists: files-first, or files plus a facts graph. | `22-knowledge-layer-research.md` |
| 23 | **Knowledge and context.** Layered: domain files in private git are the only truth; derived indexes; a pack builder with fixed budgets (cheap 16k, mid 40k, top 80k, concierge 8k). One task, one session. Writes are checked proposals, nightly merged, revertable. | `23-knowledge-and-context.md` |

## 7. The agents and the build

| # | Decision | Ticket |
|---|---|---|
| 14 | **Charter.** One-voice concierge, an on-demand board of 4 stewards, and a pipeline of planner, foreman and ops watcher. The board advises; it never judges or executes. The broker is self-built over a pinned policy engine. | `14-factory-charter.md` |
| 15 | **Bootstrap.** First build is thin slices of every part by a frontier model in reviewed PRs. Then the factory builds itself. First jobs: the known pain fixes. Trust ladder: drafts, standing approvals after 2 clean weeks, nightly unattended. | `15-bootstrap.md` |
| 24 | **User repos.** Adopt the governance toolkit (under the broker), a typed-output library, a code-graph tool, and the trust-level vocabulary. Ideas only for several others. Reject two for now. | `24-user-repos.md` |

---

## Open or unratified

- Where the views live and what an audit looks like.
- The naming grammar for roles and ids.
- Which ERP flows company work touches (decided after the company gate).
- How long Principal-level runs wait after standing approvals (open question).
