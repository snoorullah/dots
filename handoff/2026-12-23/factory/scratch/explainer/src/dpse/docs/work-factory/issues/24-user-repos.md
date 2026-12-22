# Which of the user's chosen repos fit the factory, and where?

Type: research
Status: resolved
Blocked by: none

## Question

The user pasted eleven repo notes (research/25-user-repos/user-notes.md) and asked to use them where possible, map them onto the
factory, and use Microsoft's agent-governance-toolkit. User directives: code-review-graph is to be used; BAML too; ATF's idea is to
be adopted if it fits; AGT is to be used. For each repo: verify its state today (2026-12-10: licence, last release, activity,
maturity, the note's claims), then map it to a factory component and the ticket that owns it: approval broker and policy (14, 20,
21), earned autonomy (21: ATF levels vs the rule table, 5 clean approvals, standing approvals), knowledge and context (22/23:
mempalace, code-review-graph), cheap-agent harness and structured output (13: BAML), sandbox (bench bwrap today; E2B), pipeline
runtime (14: dapr-agents), observability views (fog: mission-control), browser work (dev-browser), steward persona definitions
(14: agency-agents). Say per repo: adopt / adopt the idea only / reject, with the conflict if any against decided tickets (07 never
-in, 09 hard limits, 12 trust, 13 bar, 14 shape, 21 autonomy) and the machine (one RTX 4090 box, k8s cluster for company work).
Findings: research/25-user-repos/mapping.md.

## Resolution (2026-12-10, research; both pending points approved by the user)

| repo | verdict | where |
|---|---|---|
| Microsoft agent-governance-toolkit | **adopt** (directive) as the decision engine UNDER our broker: it has `require_approval`, a digest-bound fail-closed approval webhook, and a Claude Code PreToolUse plugin; it has no ask card, no secret injection, no pi adapter. Pin an exact version (PyPI 4.1.0; a v5.0.0 tag exists unreleased) | 14, 20, 21 |
| BAML | **adopt** (directive): pin stable v0 (`baml-py` 0.226.x), not the new 0.28 agent-language line; concierge routing, triage and summary calls, on top of llama.cpp json_schema. Unknown: temperature/seed pass-through | 13, 14 |
| code-review-graph | **adopt** (directive): planner file picking and context packs, advisory only (13's gate stays deterministic). Today's README: ~6.65x median vs a grep baseline | 23 |
| Agentic Trust Framework | **adopt the idea** (directive): a v0.9.1 spec, no code. Levels map Intern = read-only, Junior = one approval per action, Senior = standing approval, Principal = nightly unattended. Adds automatic demotion on an incident, which 21 lacks | 21 |
| mempalace | idea only; optional 23 benchmark against qmd (96.6% R@5 is retrieval recall; several launch claims retracted) | 23 |
| mission-control | reject as a runtime (alpha, overlaps 11/12/21); panel checklist only | fog: observation |
| oxdeai | idea only (single-use action binding; AGT already digest-binds) | 14 |
| E2B | reject for now (bwrap suffices; Docker-subnet hazard; KVM unknown) | bench |
| dev-browser | adopt narrowly, inside bwrap with its own profile, behind AGT policy (note is stale: v1.0 dropped QuickJS) | unowned |
| dapr-agents | reject for the personal factory; revisit for company k8s | 14 |
| agency-agents | idea only: steward role-file layout | 14 |

Await the user: (1) ATF automatic demotion added to 21; (2) ticket 14's broker reworded "self-built broker over AGT's policy
engine". Detail: research/25-user-repos/mapping.md
