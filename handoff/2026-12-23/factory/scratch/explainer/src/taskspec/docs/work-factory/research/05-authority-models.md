# 05 Authority models for an agent organisation serving one human

> **TL;DR**
> 1. Four real models exist: **Board** (Paperclip), **Mayor** (Gas Town), **Pipeline** (Foreman), **Merge gate** (Copilot agent).
> 2. They differ on one axis: where the human's single decision point sits.
> 3. Best fit for ADHD: **Pipeline + Merge gate** as the spine, a **Board-style budget incident** as the only interrupt.
> 4. Avoid Mayor-style severity escalation as the default; it makes the human a pager.
> 5. Attention numbers below are **my estimates**, not measured.

---

## 1. Comparison

| | Board | Mayor | Pipeline | Merge gate |
|---|---|---|---|---|
| Real system | Paperclip | Gas Town | Vercel Foreman | Copilot coding agent |
| Who decides | CEO agent plans, board approves | Mayor decomposes | Fixed station order | Human, at the end |
| Who acts | Role agents (eng, qa...) | Polecats | One session per station | One agent, sandboxed |
| Who approves | Human, closed list of 4 types | Human, final | Reviewer (other vendor), then human for non-draft | Human with write access |
| Escalation | Approval request, budget incident | `gt escalate` by severity | Halt after 2 retries, comment | Agent stops, PR or session log |
| Budget binds | Warn 80%, hard stop, human resumes | None | Retry caps, not money | Plan quotas, not per-task |
| Human attention/week (est.) | 1-2 h | 4-8 h | 1-2 h | 2-3 h |
| Main failure | Org theatre, no quality gate | Human becomes keeper | Rigid, stalls on odd work | Review fatigue, rubber-stamp |

---

## 2. Model A: Board (Paperclip)

**Description**
1. Human is "the board". Agents form a tree via `reportsTo`; every task traces to a goal.
2. CEO agent proposes strategy; board approves it.
3. Managers assign to reports; exactly one assignee per task, atomic checkout.
4. Approvals are a closed enum: `hire_agent`, `approve_ceo_strategy`, `budget_override_required`, `request_board_approval`.
5. Budget per company/agent/project; soft at 80%, hard stop pauses the scope; human picks Raise or Keep paused.

**Real system:** Paperclip, <https://github.com/paperclipai/paperclip> (MIT). Governance doc: `doc/PRODUCT.md`. Local read: `.audit/agentic-factory/research/X01-paperclip.md`.

**Human cost:** about 1-2 h/week if approvals stay few (a "Needs You" inbox, one decision owner).

**Failure mode**
- No quality gate. Reviewers say agents "mark done without verifying" ([fast.io review](https://fast.io/resources/paperclip-ai-review-2026/)).
- Budget checks are "best effort" per its own docs, so a long run can overshoot.
- Persona tree (CEO/CMO/CFO) is theatre for one person.

**For this user:** a tidy inbox of yes/no buttons, but it invites you to run a company instead of getting work done.

---

## 3. Model B: Mayor (Gas Town)

**Description**
1. You talk to one agent, the Mayor, with full context.
2. Mayor splits work into convoys and spawns polecats (persistent identity, throwaway session).
3. Witness and Deacon supervise health; they decide recovery, not scope.
4. Blockers escalate by severity: Deacon, then Mayor, then you (CRITICAL / HIGH / MEDIUM).
5. Human keeps strategic authority and final approval. No money cap.

**Real system:** Gas Town, <https://github.com/gastownhall/gastown> (README: roles, `gt escalate -s HIGH`). Critique: <https://maggieappleton.com/gastown>.

**Human cost:** 4-8 h/week, bursty and unpredictable.

**Failure mode**
- Human becomes the keeper: stuck permission prompts, "nudge everything" (dev.to field report, via X02).
- No budget binding; user pays flat rate and hopes.
- Fast iteration skips design; debt piles up.

**For this user:** one conversational front door is natural, but unscheduled severity pings are an interrupt machine.

---

## 4. Model C: Pipeline with a structural ceiling (Foreman)

**Description**
1. Fixed stations: classifier, analyst, implementer, reviewer. Router never thinks.
2. Each station is a fresh session; long docs pass by artifact id.
3. Reviewer is a different model vendor and returns approve / request changes / reject.
4. Ceiling is structural: unattended runs can only open **draft** PRs.
5. Retries are capped at 2, then the line halts and posts findings as a comment.

**Real system:** Vercel Foreman, <https://vercel.com/kb/guide/eve-software-factory.md>. Supporting data: TheBotCompany, <https://arxiv.org/html/2603.25928v1> (orchestration 29% of cost, flat $8-9 per milestone).

**Human cost:** 1-2 h/week: read halted lines and promote drafts.

**Failure mode**
- Rigid: odd work fits no station, so it halts or is misclassified.
- A bad classifier verdict poisons everything downstream.
- Retry cap bounds effort, not money.

**For this user:** closest to the standing preference (deterministic, trackable, quality from harness). Work waits quietly until you choose to look.

---

## 5. Model D: Merge gate (Copilot coding agent)

**Description**
1. Agent works alone in a sandbox on a branch; it cannot merge.
2. Authority is borrowed from the human: without write access the session is read-only.
3. The human reviews the PR; "logs do not replace your own review".
4. Repo rulesets and branch protection can forbid the agent touching PRs or branches.
5. Escalation is passive: the agent stops and the PR or log waits.

**Real system:** GitHub Copilot coding agent, <https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent>.

**Human cost:** 2-3 h/week, scales with how much work lands.

**Failure mode**
- Review fatigue: the gate becomes a rubber stamp as volume grows.
- Authority is all-or-nothing per repo; no per-task money or risk tiers.

**For this user:** simplest to understand, and you only ever decide at the end. Needs batching or it becomes a stream of reviews.

---

## 6. What combines well

| Combine | Why |
|---|---|
| C + D | Pipeline produces drafts; the human merge gate is the single decision point. Both are deterministic. |
| + A budgets | Paperclip's incident (warn 80%, hard stop, **Raise / Keep paused**) is the only budget interrupt. Add daily/weekly and token metrics; Paperclip has monthly cents only. |
| + A approvals | Keep a closed approval enum (4 types) so the inbox stays short. |
| + A atomic checkout | One assignee per task, no two agents on one ticket. |
| + B front door only | One concierge to talk to; drop severity paging and the Deacon tier. |

Avoid: persona hierarchy (A), human as escalation target by default (B), money-less caps (B, C).

**Proposed spine (a hypothesis, not a decision)**
1. You talk to one concierge.
2. Work flows through fixed stations, cheap agents inside a harness.
3. Output stops at a draft; you decide in a scheduled batch.
4. Escalation = a halted line with a comment, never a ping, unless a hard budget stop.

---

## 7. Open questions for the grilling tickets

1. Is the human gate per task, or per daily batch? (drives attention cost most)
2. Which actions get a hard ceiling regardless of agent confidence? (mail send, cluster writes, merges)
3. Does a hard budget stop interrupt, or wait for the next batch?
4. Is the reviewer a different model tier or a deterministic check?

---

## 8. Evidence quality

- Paperclip: read from repo docs (`PRODUCT.md`) and a prior code read (X01). Budget text says checks are best effort.
- Gas Town, Foreman, Copilot: official README/docs, read via fetch, summarised by a small model; quotes not independently re-checked.
- Failure modes for Gas Town and Paperclip quality come from third-party reviews (secondary).
- Attention hours: estimates from the described workflows; no source measures them.
- GitHub MCP was unavailable; issue trackers were not read.
