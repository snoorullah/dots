# Who are the few main agents, and what may each do alone?

Type: grilling
Status: resolved
Blocked by: 05, 07, 08, 09, 13, 21

## Question

The work factory's org chart: the few main agents the user talks to, what each owns, what each may do without asking, who answers to whom, how they reach the user, and where cheap agents and pipelines sit beneath them.

## Resolution (2026-12-10, the user)

The user asked for a combination of Board, Mayor and Pipeline ("an advisory board that has understanding of context, projects
and history ... divided between the agents who hold knowledge in those areas, planned then approved by me"). Adopted with four
guardrails the user accepted:

```
YOU <-- one voice: ranked next steps + ask cards
 |
CONCIERGE -- cheap-model router; convenes the board for plans
 |
ADVISORY BOARD (on demand: medium/big work only)
 |- infra/cluster steward   -+
 |- product/ATS steward     -| each = a role + a domain file
 |- dots/desktop steward    -| (decisions, history, runbooks,
 |- company-ops/ERP steward -+  open work)
 |  briefs -> one synthesis (Opus 5 for big plans, Sonnet otherwise) -> YOUR APPROVAL (ask card)
 v
PIPELINE: planner spec -> cheap run -> gate+scope -> ladder -> merge gate   (foreman)
 |
run records -> domain files + nightly ratchet        OPS WATCHER: cluster, budgets, incidents
```

- **Revised 2026-12-10:** the domain files become part of the knowledge layer, ticket 23.
- **Guardrails:** knowledge lives in domain files, not in agent memory; the board is convened only for medium/big plans (small
  work goes straight to the pipeline via ticket 21's rule table); the board advises and never judges quality (gates, scope and the
  bench do) and never executes or approves its own work; the user hears one voice, the concierge.
- **Board mode:** each relevant steward writes a short brief from its domain file; one agent merges them (Opus 5 for big plans,
  Sonnet otherwise). No debate rounds.
- **Stewards:** infra/cluster; product/ATS; dots/desktop (including the factory itself); company ops/ERP.
- **Working agents:** planner (approved plan -> specs and the day's typed blocks), foreman (cheap runs, ladder, merge gate,
  nightly ratchet), ops watcher (cluster and budgets, incidents, emergency calls within 21's bounds).
- **Concierge model:** a cheap-model router (the plan's "local 7b" shape, now local or cheap cloud per 13); it escalates to
  Sonnet when an ask or ranking needs judgment.
- **Approval broker:** self-built: a PreToolUse hook on every agent blocks sends, secret use, deploys, applies, merges and
  releases; the ask goes to the concierge's ask card and a desktop banner; an injector runs the approved call with the secret
  (OpenBao or Bitwarden). Open: pi's pre-tool hook equivalent (ticket 20's unknowns).
- **User directive (2026-12-10):** use Microsoft agent-governance-toolkit. It may replace or sit under the self-built broker (its policy engine has no human-approval flow of its own). Fit check: ticket 24.
- **Revised 2026-12-10 (the user, via ticket 24):** the approval broker is a self-built broker on top of Microsoft's agent
  governance toolkit (pinned version). AGT decides allow / deny / ask for every action; our broker adds the ask card, the desktop
  banner, secret injection and the pi side.

