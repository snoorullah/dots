# X02 Software factories and multi-agent orgs (external)

> TL;DR: Paperclip is the closest model for the user's ask.
> But the best evidence says: gates and budgets are the product.
> One human can run 3-5 agents, not an org. Steal the ledger, not the theatre.

Evidence level: docs and write-ups read via fetch.
GitHub MCP failed to connect, so raw issue trackers were NOT read.
Failure data is from papers, reviews and user posts. See Gaps.

---

## 1. Repos compared

| Project | Shape | State | Cheap routing | Spend cap | Source |
|---|---|---|---|---|---|
| Paperclip (`paperclipai/paperclip`) | Org chart, goals, heartbeats | Postgres: issues, runs, cost events | per-agent adapter | warn 80%, hard stop 100% | [README](https://raw.githubusercontent.com/paperclipai/paperclip/master/README.md) |
| SWE-AF (`Agent-Field/SWE-AF`) | PM, architect, sprint DAG, coder, QA, reviewer, merger, verifier | checkpoint plus `resume_build` | `models.<role>` map | iteration and replan caps | [README](https://raw.githubusercontent.com/Agent-Field/SWE-AF/main/README.md) |
| TheBotCompany | 3 permanent managers, hired workers | SQLite issue tracker | skill files per worker | budget halves on failed verify | [arXiv 2603.25928](https://arxiv.org/html/2603.25928v1) |
| Vercel Foreman (eve) | classifier, analyst, implementer, reviewer | Blob: "factory brain", artifacts | reviewer on a different vendor | 2 review cycles then halt | [eve guide](https://vercel.com/kb/guide/eve-software-factory.md) |
| Notion-like factory | ~14 automations in 4 phases | GitHub Issues as truth | not stated | none stated | [ZenML](https://www.zenml.io/llmops-database/building-an-autonomous-software-factory-for-notion-like-application-development) |
| Gas Town (`gastownhall/gastown`) | Mayor, polecats, beads, convoys | git-backed tasks | none | none (user pays $200/mo) | [dev.to](https://dev.to/mike_lady_d0e50f634af72dd/10-hours-with-gas-town-out-of-a-possible-48-2272) |
| Claude Code agent teams | lead plus teammates | task list in `~/.claude/tasks/`, JSON mailboxes | model per teammate | none; ~7x tokens | [docs](https://code.claude.com/docs/en/agent-teams.md) |
| CrewAI Flows | event graph, routers | `@persist` resume or fork | per-agent LLM | none | [docs](https://docs.crewai.com/en/concepts/flows) |
| OpenHands | Agent Server plus Automation Server | server-side conversations | any ACP agent | not found | [repo](https://github.com/OpenHands/OpenHands) |
| MetaGPT / ChatDev | SOP roles, chat chains | in-process | none | none | [MAST paper](https://arxiv.org/html/2503.13657v3) |

> MetaGPT and ChatDev are research baselines.
> ChatDev scored 33% on ProgramDev in the MAST study.
> Do not model a production system on them.

---

## 2. Q1: planner / builder / reviewer with state and cheap routing

1. **SWE-AF** has the cleanest role split and per-role model map.
   ```
   resolution: runtime defaults < models.default < models.<role>
   roles: pm architect coder qa code_reviewer qa_synthesizer verifier git merger
   ```
2. **Foreman** is the cleanest "router that never thinks".
   ├─ Orchestrator only routes.
   ├─ Each station gets a fresh session and inherits nothing.
   ├─ Long docs move by artifact ID, not through context.
   └─ Self-delegation is disabled so it cannot skip stations.
3. **TheBotCompany** is the cleanest long-run evidence.
   ├─ 4 projects, 164 milestones, 616 cycles.
   ├─ Orchestration was 29.4% of cost, workers 70.6%.
   └─ Cost per milestone stayed flat at $8-9.
4. **Gas Town** contributes one idea.
   > Persistent identity, ephemeral session. Task state in git, agent restarts fresh.
   ([Appleton critique](https://maggieappleton.com/gastown))

Fit with the user's ask for a thin main assistant (routing, memory, rules, no long context):
Foreman and Gas Town's Mayor are the matching patterns.

---

## 3. Q2: sizing, spend caps, outcome records

### Task sizing

| Source | Rule |
|---|---|
| Claude teams docs | Unit = "a function, a test file, or a review". 5-6 tasks per teammate. |
| Addy Osmani ([orchestra](https://addyosmani.com/blog/code-agent-orchestra/)) | Atomic, bounded iterations (Ralph loop). |
| SWE-AF | Sprint planner emits a dependency-ordered DAG of issues. |
| TheBotCompany | Unit = milestone, with a per-milestone budget. |

### Caps and stop rules seen

| Mechanism | Where | Default |
|---|---|---|
| Coder retries per issue | SWE-AF `max_coding_iterations` | 5 |
| Advisor invocations | SWE-AF `max_advisor_invocations` | 2 |
| Replans per build | SWE-AF `max_replans` | 2 |
| Wall clock per agent | SWE-AF `agent_timeout_seconds` | 2700 |
| Tool turns per agent | SWE-AF `agent_max_turns` | 150 |
| Review cycles then halt | Foreman | 2 |
| Auto-pause at 85% budget | Osmani | 85% |
| Kill after 3+ loops on same error | Osmani | 3 |
| Budget halves on failed verify | TheBotCompany | x0.5 |
| Warn 80% then hard stop 100% | Paperclip | 80/100 |

### Spend accounting (Paperclip, most detailed)

- Cost event = agent id, provider, model, `billed_cents`, timestamp. Tokens stored separately.
- Scopes: company, agent, project. Project scope defaults to lifetime, not monthly.
- Tracked "by company, agent, project, goal, issue, provider, and model".
- Source: [SSD Nodes](https://www.ssdnodes.com/learn/paperclip-budget-caps-what-they-enforce).

> Known gap: subscription-auth runs record **zero cost**.
> The user is on Claude subscription plus local models, so this hits directly.
> Count tokens from transcripts, not billed cents.

### Outcome records

- Paperclip: issue links, comments, documents, work products, decision tracking.
- SWE-AF: per-issue logs, verification results, typed "debt" when scope is relaxed.
- Foreman: shared "factory brain" notes, read by every run.
- TheBotCompany: accumulated "anti-pattern" knowledge constrains later cycles.
- Only the Notion factory reports no budget data at all.

---

## 4. Q3: what failed

| # | Failure | Evidence | Source |
|---|---|---|---|
| 1 | Specs ignored, steps repeated, no stop condition | MAST: 44% of failures are design issues. Repetition 15.7%, unaware of stopping 12.4% | [MAST](https://arxiv.org/html/2503.13657v3) |
| 2 | Agents mark done without checking | Verification gaps 24% of failures. Adding objective high-level check gave +15.6% | MAST |
| 3 | Reasoning-action mismatch | 13.2% | MAST |
| 4 | Paperclip has no quality gate | "Agents complete tasks and mark them done without verifying"; fabricated stats | [fast.io review](https://fast.io/resources/paperclip-ai-review-2026/) |
| 5 | Paperclip budget checked only before a run | A long run can overspend between checks | SSD Nodes |
| 6 | Runaway heartbeat loops | Fix = turn interval heartbeat off, use assignment-driven wakes | [Paperclip docs](https://docs.paperclip.ing/how-to/debug-stuck-heartbeat/) |
| 7 | Gas Town: stuck on first permission prompt, unsubmitted prompts, needs "nudge everything" | Human becomes a Tamagotchi keeper | dev.to |
| 8 | Gas Town "vibe designed" | Fast iteration skips design, debt piles up | Appleton |
| 9 | Teams: task status lags, blocked tasks stay blocked | Docs list as limitation | [teams docs](https://code.claude.com/docs/en/agent-teams.md) |
| 10 | Teams: no resume of in-process teammates, orphan tmux sessions | Docs list as limitation | teams docs |
| 11 | Teams: teammates spawn without asking when flag is on | Docs warn; ~7x tokens | teams docs |
| 12 | Detail-free specs shipped "features users saw as bugs" | Notion factory week 1 | ZenML |
| 13 | Stale context file silently misleads agents | LaunchDarkly: context upkeep is a human habit | [LaunchDarkly](https://launchdarkly.com/blog/build-a-software-factory-small-enough-to-understand/) |
| 14 | LLM-written AGENTS.md lowers success ~3% | Osmani citing research | orchestra |
| 15 | Ops cost: Paperclip 2-4 h/week upkeep | Review | fast.io |

---

## 5. Q4: what fits one human with ADHD

| Pattern | Why it fits | Source |
|---|---|---|
| 3-5 live agents max | Attention, not tokens, is the limit | teams docs, Osmani |
| Plan approval gate, cheap | Course-correct before code exists | LaunchDarkly |
| Assignment-driven wake, not timers | No idle burn, no loops | Paperclip docs |
| Async human input as issues | No real-time babysitting | TheBotCompany |
| Unattended runs stop at draft PR | Human keeps the last click | Foreman |
| Fresh session per station | No long context to babysit | Foreman |
| "Delegate tasks, not judgment" | Human only specs and verifies | Osmani |
| Bounded retries then halt and surface | One clear "needs you" item | Foreman, SWE-AF |

Pattern that does NOT fit: Gas Town style 10-30 agents.
It moves the work from coding to keeping workers alive.
Design becomes the bottleneck, so the plan queue must be fed too.

---

## 6. What to steal for this user

1. **Paperclip cost-event ledger.**
   One row per agent turn: agent, project, goal, ticket, model, tokens, seconds.
   Fits the user's "tokens and time per task" and weekly tuning of estimates.
   Compute tokens from Claude transcripts (subscription shows $0). Local-only table.
2. **Two-level caps.**
   Per-agent and global, daily and weekly. Warn at 80, throttle, hard stop at 100.
   Add a mid-run check, which Paperclip lacks.
3. **SWE-AF stop budget per ticket.**
   Max retries 5, advisor 2, replan 2, timeout, max turns. Record the numbers on the ticket.
   Then an estimate-vs-actual table falls out of the same data.
4. **Per-role model map.**
   `models.<role>` in one config file, matching the user's tier rules.
   Local models only behind a deterministic check.
5. **Foreman: thin router.**
   Main assistant routes, never analyses. Artifacts passed by ID.
   Self-delegation off. Matches the "routing, memory, rules" assistant ask.
6. **Independent reviewer.**
   Sees only the diff plus acceptance criteria. Different model or vendor.
   Two request-changes cycles then halt and surface.
7. **Acceptance criteria written at plan time**, judged verbatim at review.
   Also run an objective check (tests, lint) before any LLM verdict. MAST says this gives +15.6%.
8. **Persistent identity, ephemeral session.**
   Agent id plus metadata stored; session restarted fresh.
   Gives the unique, findable ids the user wants.
9. **Teams-style task list with dependencies and file lock.**
   Hooks on task created and completed as gates (`TaskCompleted` exit 2).
10. **Atomic task checkout** (Paperclip).
    One agent per ticket, an execution lock. No double work.
11. **Typed debt** (SWE-AF).
    When scope is relaxed, record it as debt on the ticket, not silently.
12. **Draft-PR ceiling for unattended runs.**
13. **Weekly calibration job.**
    Compare estimates to actuals, then tune. Deterministic script, no Claude tokens.
    TheBotCompany's flat $8-9 per milestone shows sizing stability is learnable.
14. **Archive on done from templates and links**, not an LLM summary.

---

## 7. What NOT to copy

1. **Gas Town scale and roleplay names.** Needs constant nudging. Vibe-designed.
2. **Interval heartbeats.** Use event or assignment wakes only.
3. **Paperclip "company" theatre** (CEO, hiring, many companies).
   One human needs roles by function, not a fake org.
4. **Budget check only at run start.**
5. **Billed-cents as the only metric** when on a subscription.
6. **Done flag set by the worker.** Verification must be separate.
7. **Experimental agent teams as the backbone.**
   No resume, one team per session, lag, auto-spawn. Build on herdr plus ledger instead.
8. **LLM-generated context files with no human upkeep.**
9. **Self-modifying factory without a policy gate.** LaunchDarkly blocks it.
10. **Always-on multi-agent for sequential tasks.** Teams docs say single session wins there.
11. **A big-bang plan.** Notion write-up: automate one bottleneck first.

---

## 8. Decisions for the user (not silent changes)

| # | Decision | Recommended |
|---|---|---|
| D1 | Ledger lives local only, never in ERP | Yes. Keeps timetrack local-only rule. ERP gets ticket links only. |
| D2 | Max live agents at once | 5 hard, 3 default |
| D3 | Unattended runs end at draft PR | Yes |
| D4 | Wake model: events only, no timers | Yes |
| D5 | Who owns the plan queue (design bottleneck) | Main assistant drafts, user approves weekly |

---

## Gaps

- GitHub MCP was down; Paperclip, SWE-AF, Gas Town issue trackers not read.
- ChatDev and OpenHands internals (stuck detection, condenser) not read from source.
- Paperclip `v2026.1023.0` cap details come from one third-party article.
- Claims about cost per agent come from reviews, not measured.
- Source code of SWE-AF and Paperclip not cloned; only README and docs read.
