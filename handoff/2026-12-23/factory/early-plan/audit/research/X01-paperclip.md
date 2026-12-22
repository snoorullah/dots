# X01 paperclip in depth

> **Verdict:** steal the model (hierarchy, wakeups, budget policies, approvals, atomic checkout).
> Do not run it. It is a 100+ table Postgres/TypeScript SaaS built for autonomous companies.

Source: shallow clone of `paperclipai/paperclip` at HEAD (2026-12-03), read in code.
Repo: https://github.com/paperclipai/paperclip
Docs: https://docs.paperclip.ing , https://mintlify.com/paperclipai/paperclip/concepts/org-structure

---

## 1. What it is

| Item | Fact |
|---|---|
| License | **MIT**, Paperclip Labs Inc (`LICENSE`) |
| Language | TypeScript, Node, React UI, pnpm + turbo monorepo |
| DB | PostgreSQL (embedded locally), Drizzle ORM, ~200 schema files in `packages/db/src/schema/` |
| Optional | Python local runner, Rust native runner (`packages/paperclip-runner`) |
| Layout | `server/`, `ui/`, `cli/`, `packages/{db,shared,adapters,mcp-server,...}`, `doc/` |
| Launched | 2026-03-02 (per secondary articles) |

Core stance, from `doc/GOAL.md`:

> The control plane does not run agents. It orchestrates them. Agents run elsewhere and phone home.

Two layers: control plane (registry, tasks, budgets, approvals, audit) and adapters (how a heartbeat is invoked).

---

## 2. Data model

Key tables (`packages/db/src/schema/`):

| Table | Purpose | Notable columns |
|---|---|---|
| `companies` | tenant, one instance runs many | `issuePrefix` (PAP), `issueCounter`, `budgetMonthlyCents`, `requireBoardApprovalForNewAgents`, `budgetOwnerUserId`, `defaultDecisionOwnerUserId` |
| `agents` | every employee | `role`, `title`, `reportsTo` (self FK), `capabilities` (free text for discovery), `adapterType`, `adapterConfig`, `runtimeConfig`, `status`, `budgetMonthlyCents`, `spentMonthlyCents`, `pauseReason`, `lastHeartbeatAt`, `permissions` |
| `goals` | goal tree | `level`, `parentId`, `ownerAgentId` |
| `issues` | the task | `parentId`, `goalId`, `projectId`, **single** `assigneeAgentId` or `assigneeUserId`, `checkoutRunId`, `executionRunId`, `executionLockedAt`, `identifier` (PAP-123), `billingCode`, `requestDepth`, `originKind/originId`, `kvLabels`, `executionPolicy`, `monitorNextCheckAt` |
| `heartbeat_runs` | one wake execution | `agentId`, `issueId`, `invocationSource`, `status`, `usageJson`, `resultJson`, `sessionIdBefore/After`, `exitCode`, log ref + sha256 |
| `agent_wakeup_requests` | wake queue | `source`, `reason`, `coalescedCount`, `idempotencyKey`, `runId` |
| `approvals` | board gates | `type`, `requestedByAgentId`, `status`, `payload`, `decisionNote` |
| `budget_policies` / `budget_incidents` | limits and breaches | see section 4 |
| `cost_events` | token ledger | `agentId`, `issueId`, `projectId`, `goalId`, `heartbeatRunId`, `provider`, `model`, in/cached/out tokens, `costCents`, `idempotencyKey` |
| `activity_log` | audit trail | actor attribution |

Enums (`packages/shared/src/constants.ts`):

| Enum | Values |
|---|---|
| Agent status | `active paused idle running error pending_approval terminated` |
| Agent role | `ceo cto cmo cfo security engineer designer pm qa devops researcher general` |
| Issue status | `backlog todo in_progress in_review done blocked cancelled` |
| Approval type | `hire_agent approve_ceo_strategy budget_override_required request_board_approval` |
| Budget scope | `company agent project` |
| Budget window | `calendar_month_utc lifetime` |

---

## 3. Hierarchy

Three trees, all plain self-referencing FKs:

```
org tree      agents.reportsTo      CEO -> CTO/CMO -> engineers
work tree     issues.parentId       sub-issues, request_depth capped
goal tree     goals.parentId        company -> team -> agent -> task
```

Rules (`doc/PRODUCT.md`):

1. Every task traces to the company goal via parents ("why am I doing this").
2. CEO has no manager. It proposes a strategy; board approves (`approve_ceo_strategy`).
3. Managers assign to reports. Costs roll up the org tree.
4. New hires can require board approval (`hire_agent`).
5. `capabilities` text lets agents find who can help.

Our mapping: this is small enough to copy as a 3-table SQLite schema.

---

## 4. Budgets

`budget_policies`: `scopeType` x `scopeId` x `metric` x `windowKind`, unique per combo.

| Field | Meaning |
|---|---|
| `amount` | limit in cents |
| `warnPercent` | soft threshold, default 80 |
| `hardStopEnabled` | default true |
| `reservationCents` | headroom reserved for in-flight runs |
| `unpricedUsagePolicy` | default `block`: unknown cost is treated as a breach |

Flow:

1. Run finishes, adapter reports usage, a `cost_events` row is written (idempotent key).
2. `budget-evaluation-work` queue re-evaluates affected policies.
3. Soft crossing creates a `budget_incidents` row (`soft`), notifies.
4. Hard crossing pauses the scope (`pauseReason`), cancels queued work, creates a `budget_override_required` approval.
5. Human resolves: `keep_paused` or `raise_budget_and_resume`. Resume continues cancelled work (`budget-resume-continuation.ts`).
6. Admission control (`budget-admission-controls.ts`) takes a lock so concurrent wakes cannot overshoot.

Gaps versus the user's ask:

| User wants | Paperclip has |
|---|---|
| Daily and weekly limits | only `calendar_month_utc` and `lifetime` |
| Token budgets | metric is `billed_cents` only; tokens recorded but not budgeted |
| Per-task estimate vs actual | `billingCode` and `cost_events.issueId`, no estimate field |
| Projection and calibration | none found |
| Throttling (slow, not stop) | only hard stop or pause |

Those are our additions. See "steal" below.

---

## 5. Heartbeats and wakeups

Source: `doc/spec/agent-runs.md` section 8, `doc/heartbeat-internals.md`.

Wake sources (`HEARTBEAT_INVOCATION_SOURCES`): `timer`, `assignment`, `on_demand`, `automation`.

Per-agent `runtimeConfig.heartbeat`:
`enabled`, `intervalSec`, `wakeOnAssignment`, `wakeOnOnDemand`, `wakeOnAutomation`, `cooldownSec`.

1. Single wakeup coordinator enqueues a request row. Duplicates coalesce (`coalescedCount`).
2. Worker claims request, creates `heartbeat_runs` row, calls the adapter.
3. Paused, terminated or budget-stopped agents never get new wakes.
4. New agents default to **no timer**; on-demand and assignment wakes only. Idle agents cost nothing.
5. Queued dispatch order (`queued-run-dispatch-order.ts`): tier 1 person-asked, 2 agent work, 3 recovery. Every 4th start goes to the oldest run over 60 min (anti-starvation).
6. Orphan recovery: after a 5 min grace, stranded agent states are repaired; max 25 per pass.

Adapter for Claude (`packages/adapters/claude-local/src/server/execute.ts`):
spawns `claude --print --output-format stream-json --verbose`, adds `--resume <sessionId>` when a session exists, parses `total_cost_usd` and `modelUsage` from the result event. So a token ledger needs only the stream-json result line. We can read the same from transcripts.

---

## 6. Task flow and agent-to-agent handoff

No message bus. Handoff is **state change on a shared record**:

1. Agent A creates a sub-issue, assigns it to agent B. Assignment fires a wake for B.
2. **Atomic checkout:** `issues.checkoutRunId` and `executionLockedAt` give one run exclusive execution. Single assignee only.
3. Comments and @mentions on an issue thread are the conversation; a comment wakes the assignee.
4. Parent resumes when children finish (`issue_children_completed` wake).
5. Review: `in_review` status plus `reviewPolicy` and `issue_approvals`.
6. Blockers and `issue_relations` hold work; liveness recovery re-wakes agent-owned `in_progress` tasks with no live run.
7. **Task watchdog** (`doc/TASK-WATCHDOG.md`): opt-in per issue, a verifier agent checks stopped subtrees and restarts if the stop was a mistake. Verification-shaped, not execution-shaped.
8. Experimental **Cases** (`doc/case-handoffs.md`): one primary task moves between agents with a `phase` and instructions, and a Markdown workflow doc with a Mermaid `stateDiagram-v2`. Transitions are advisory.
9. Routines: scheduled recurring task creation.

Agent identity: each agent gets an Ed25519 keypair (`doc/AGENT-IDENTITY.md`), `keyId = sha256:<b64url>`. Agents authenticate to the API with keys (`agent_api_keys`).

---

## 7. Approvals and governance

1. Types are only four (section 2). Everything else is a plain issue comment or `in_review`.
2. Board = the humans. `decisions` / `decision_queues` give a "Needs You" inbox, routed to `defaultDecisionOwnerUserId`.
3. Budget hard stop lands in the budget owner's "For you" list with two buttons: **Raise limit** / **Keep paused**.
4. Everything is audited in `activity_log` with actor type and id.
5. Permissions are per agent (`permissions` JSON, `doc/agent-permission-defaults.md`).

---

## 8. Dashboard and UI

Pages in `ui/src/pages/`: `Dashboard`, `Org`/`OrgChart`, `Agents`, `AgentDetail` (tabs: costs, budgets, audit, tools, advanced), `Issues`, `Goals`, `Approvals`, `Costs`, `Routines`, `Inbox`, `DecisionQueuePage`, `Cases`.

Dashboard (`Dashboard.tsx`):

| Element | Content |
|---|---|
| 4 metric cards | Agents Enabled, Tasks In Progress, Month Spend, Pending Approvals |
| `ActiveAgentsPanel` | up to 4 live run cards with streaming transcript (`RunChatSurface`) |
| Charts | run activity, priority, issue status, success rate |
| Activity feed | `ActivityRow` list, attributed |
| Banners | budget incidents inline |

Agent status presentation: Agent-owned tasks show **In Progress only while a run is queued or running**. After a run ends the status reflects Blocked / In Review / Monitoring / Todo. That honest-status rule is directly relevant to the user's "nothing is blocking, all running" detour bug.

---

## 9. Mapping onto herdr versus our own daemon

Assumes herdr = spaces/windows/panes that host agent CLI sessions (per brief). Not verified against herdr source in this task.

| Paperclip concept | herdr can do | Needs our daemon |
|---|---|---|
| Agent process runtime | pane running `claude`, `pi` | spawn with env identity |
| Agent "workplace" | space per project, pane per agent | naming convention enforcement |
| Live transcript | pane scrollback | structured stream-json tail |
| Wake queue, coalescing | no | **yes** (SQLite queue) |
| Heartbeat timer / assignment wake | no | **yes** (systemd timer or Go loop) |
| Atomic checkout lock | no | **yes** (row lock, `BEGIN IMMEDIATE`) |
| Budget policy, admission | no | **yes** |
| Cost ledger | no | **yes**, from transcript result events |
| Approvals / Needs-you inbox | no | **yes**, CC panel renders |
| Org tree, goals | no | **yes** (small tables) |
| Orphan recovery, cleanup | pane/space list gives liveness | **yes** reconciler comparing DB vs `herdr` list |

Direction: daemon is the source of truth; herdr is the execution surface. Reconciler runs every N seconds.

---

## 10. Reuse versus re-implement

| Item | Reuse? | Why |
|---|---|---|
| Code | **No** | TS/Postgres, constraint 5 prefers Python/Go; sheer size |
| MIT schema ideas | **Yes** (re-implement) | field lists above are facts, not code |
| Dispatch order + fairness numbers | Copy the idea | 4-tier, every 4th to oldest |
| Wakeup source taxonomy | Copy | 4 sources |
| Claude stream-json cost parsing | Re-implement ~50 lines Python | |
| UI components | No | QML shell |
| Skills / teams catalogs | Glance only | `packages/skills-catalog`, `teams-catalog` |

If any literal text or code is copied, keep the MIT notice. Plan assumes none is.

---

## 11. What to steal for this user

| # | Steal | Why for this user |
|---|---|---|
| 1 | **Wake, don't poll.** Agents idle at zero cost; wake on `assignment`, `on_demand`, `automation`, optional `timer`. Coalesce duplicates. | Fixes cost; "few main agents, rest automated" |
| 2 | **Honest status rule.** Running only while a run exists; else Blocked / In Review / Todo. | Fixes detour logic and "all running, none blocking" |
| 3 | **Cost ledger row per run**: agent, issue, project, model, in/cached/out tokens, idempotency key. | Token and time per task, estimates, projections |
| 4 | **Budget policy as data**: scope x window x warn% x hard stop x reservation. Add `daily`, `weekly`, `tokens` metric, and a `throttle` action. | Daily/weekly caps, throttling |
| 5 | **Budget incident with two buttons** (Raise / Keep paused) in the inbox. | Dismiss/act instead of dummy buttons |
| 6 | **Atomic checkout + single assignee.** | No two agents on one ticket |
| 7 | **Handoff = state change on the ticket** (assign, comment) not chat. Maps cleanly to ERP/HD comments. | Cross-agent comms without long contexts |
| 8 | **Task watchdog**: opt-in verifier that revives wrongly stopped trees. | Auto-cleanup, less babysitting |
| 9 | **Goal parentage**: every task answers "why". | Week/day goals tracking |
| 10 | **Dispatch tiers + oldest-share**: person-asked first, every 4th to oldest. | Fair queue under token limit |
| 11 | **Agent `capabilities` text + stable identifier** (`PAP-123` style key, `keyId` hash). | Non-ambiguous agent lookup |
| 12 | **Orphan reconciler** with grace period and per-pass cap. | Herdr space/pane cleanup |
| 13 | **Dashboard**: 4 cards (agents, in progress, spend, pending approvals) + live run cards + attributed activity feed. | CC Agents panel layout |
| 14 | **Case/phase handoff doc** with Mermaid state diagram. | Pipelines as readable Markdown |
| 15 | **Approvals as a small closed enum** (4 types). | Keeps "board" queue short for ADHD |

---

## 12. What NOT to copy

1. **Full company simulation.** CEO/CMO/CFO personas for a one-person org add cost and noise. Keep 3 to 5 roles.
2. **Monthly-only money budgets.** User thinks in tokens, daily, weekly.
3. **Heavy infra**: Postgres, multi-tenant, auth, invites, Slack/Discord/voice connectors, secrets vault, cloud runners. Single user, local SQLite.
4. **Timer heartbeats on every agent.** Burns tokens. Default off.
5. **One DB for everything including timetrack.** Constraint 2: timetrack data must not enter this ledger or egress.
6. **Private keys inside the DB** for agent identity. Overkill; a stable ID plus socket permissions is enough.
7. **Fire-and-forget on unpriced usage = block** default is fine, but their `block` on unknown cost would halt local-model runs. Mark local models as cost 0 explicitly.
8. **The 200-table sprawl.** Core is about 10 tables.
9. **Advisory-only transitions** in Cases. We want deterministic state machines (pstack:statechart) for pipelines.
10. **Their UI stack** (React). QML only.

---

## 13. Decisions this research surfaces for the user

| # | Decision | Recommended |
|---|---|---|
| D1 | Daemon language: Python or Go | Python for v1 (stream-json parse, SQLite), Go only if reconciler needs it |
| D2 | Where the ledger lives | local SQLite, separate from timetrack db; ERP gets summaries only |
| D3 | Does the cost ledger count as "ERP integration" given timetrack constraint | Yes allowed; timetrack stays out, agent token data is a different dataset |
| D4 | Budget action on breach | warn at 80%, throttle at 100%, hard stop only at 120% |
| D5 | Roles to ship first | Concierge (router), Projects lead, Planner; rest are pipelines, not agents |

---

## 14. Gaps in this research

1. Did not run Paperclip or view live UI. No screenshots reviewed, only source.
2. Did not read `server/src/services/heartbeat/` internals beyond docs and the dispatch notes.
3. Herdr mapping in section 9 comes from the brief, not from herdr's API.
4. Mintlify docs pages were only skimmed via search results; code is the authority here.
5. Paperclip's ~200 tables vary in maturity; some docs say "target model, aspirational" (`doc/TASKS.md`).

Sources:
- https://github.com/paperclipai/paperclip
- https://docs.paperclip.ing
- https://mintlify.com/paperclipai/paperclip/concepts/org-structure
- https://betterstack.com/community/guides/ai/paperclip-multi-agent/
- https://dev.to/truongpx396/paperclip-deep-dive-a-build-guide-for-an-ai-company-control-plane-dda
- https://VPS-B.com/blog/what-is-paperclip-ai/
