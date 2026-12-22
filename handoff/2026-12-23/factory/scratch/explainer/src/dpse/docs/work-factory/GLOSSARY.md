# Work factory

The user's personal system for getting work done with agents: what it is for, who does what,
and the limits it runs inside. Kept beside the map, not at the repo root, because the dots repo is public.

## Language

**Work factory**:
The whole agent organisation that does the user's work and builds itself: the few main agents,
the automated pipelines beneath them, and the budgets and plans they run under.
_Avoid_: software factory, agentic org, the system

**Foundation**:
The user's own answers to the root questions (why, role, charter, boundaries, day and week,
measures, trust, bootstrap, the cheap-agent tier), from which every plan is derived.
_Avoid_: spec, PRD, vision doc

**The plan**:
The Fable-led planning output (PLAN, ROADMAP, DECISIONS, domain designs). Evidence for the
foundation, never authority over it.
_Avoid_: the spec, the roadmap (when meaning the whole set)

**Next step**:
The one sanctioned item the work factory shows the user at any moment, with why it is worth
their time and tokens. Its constant presence is the first measure of the work factory working.
_Avoid_: todo, next task, suggestion

**Cheap agent**:
An agent running on a local model, or a cloud model measured under ~$0.002 per task, that executes a
given spec inside a deterministic harness. Quality comes from the harness, not the model.
_Avoid_: local LLM (when meaning the agent), worker, small model

**Harness**:
Everything around a cheap agent that makes its output trustworthy: the spec it receives, the
checks its output must pass, retries, escalation, and the record of what happened.
_Avoid_: wrapper, framework, pipeline (when meaning the checks)

**Cheap share**:
The fraction of the work factory's work done by cheap agents, counted by finished tasks (the 40% floor
is by count); the token share is shown beside it as a trend.
_Avoid_: automation rate, local percentage

**Ratchet**:
The deterministic loop that turns every escalated or failed cheap run into a better spec template,
gate or decomposition, so the cheap share only rises.
_Avoid_: feedback loop, self-improvement, flywheel

**Approval request**:
An agent's ask to perform one action of weight (send, use a secret, deploy, apply, merge, release). The user approves or
denies it; an approval covers that one action and nothing after it.
_Avoid_: permission, grant (when meaning a standing right), consent

**Injected secret**:
A credential put into a single approved call by a broker outside the agent. The agent names the secret; it never sees the value.
_Avoid_: shared secret, agent credential (when meaning the value)

**Ask**:
Anything the factory needs from the user: an approval request, a pick, a design call. Every ask carries its outcomes (yes, no,
ignored), its urgency and deadline, its size and reversibility, and the agent's recommendation with evidence.
_Avoid_: prompt, notification (when meaning the request itself), question

**Standing approval**:
A kind of ask the user has promoted so it no longer needs asking. The user grants it, can see it, and can revoke it.
_Avoid_: auto-approve, whitelist, trust (when meaning the grant)

**Emergency call**:
An action the factory takes alone because the consequence is big, the fix is fast, and the user is unavailable. It is reported
afterwards. Its bounds are set in ticket 21.
_Avoid_: auto-remediation, override

**Concierge**:
The one voice the user hears: it ranks next steps, writes ask cards, routes work, and convenes the board. It does not build.
_Avoid_: assistant, Mayor, main agent (when meaning this one)

**Advisory board**:
The domain stewards, convened only for medium or big plans. They advise; they never execute, never judge quality, and never
approve their own work.
_Avoid_: council, CEO agent, management

**Steward**:
A board member that owns one domain (infra/cluster, product/ATS, dots/desktop, company ops/ERP) through its domain file.
_Avoid_: expert agent, owner (when meaning the user)

**Domain file**:
A steward's knowledge, kept on disk in a private git repo: decisions, history, runbooks and open work for its domain. The only
source of truth; every search index is derived from it. Knowledge lives here, not in any agent's memory.
_Avoid_: memory, context (when meaning the stored record)

**Trust level**:
How much an action kind may do alone, in ATF's words: Intern (read-only), Junior (one approval per action), Senior (standing
approval), Principal (nightly unattended). An incident demotes an action kind to Junior at once.
_Avoid_: trust score, rank, ring

**Context pack**:
What an agent starts with for one task: assembled fresh from the domain files, the indexes and live sources, within a fixed token
budget per role, with sources cited. No agent carries context from one task to the next.
_Avoid_: prompt, memory, session context

