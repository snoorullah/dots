Type: research
Status: resolved
Blocked by: 08
Map: [TaskSpec map](../map.md)

## Question

How do task trackers unify and sync, and what does our code do today? Read local code (dots-task, the ERP-tracking hook, taskwarrior config and hooks) and outside prior art (two-way sync tools, ERPNext Task and Helpdesk APIs, taskwarrior sync). Output: today's data flow, and the patterns that make one source of truth with mirrors.

## Note from ticket 02 (2026-12-21)

Scope settled 2026-12-21: the wide survey left this map with ticket 28. This ticket keeps the
narrow question only: syncing one Task record across dots-task, the ERP and taskwarrior.

## Resolution (2026-12-22)

Detail: [research/18-tracker-unification.md](../research/18-tracker-unification.md).

1. **Today:** one store of record per record kind, joined only by a `ref` string. Flow is one way into taskwarrior (read-only mirror) plus an agent-driven ERP write; nothing writes back and nothing checks agreement. The note lists 12 gaps.
2. **Pattern:** one Task is owned whole by one store and projected read-only into the others. Company Tasks: the ERP owns identity and lifecycle status, the TaskSpec owns outcome, tests, boundary, parent and edges. Local Tasks: taskwarrior owns until promoted.
3. **Reconcile** by re-reading the owner and flagging drift. No background push, no CRDT, no last-writer-wins.
4. **Keys:** local `uuid` as an ERP custom field with find-before-create; `ref` for mirrors; a binding pair for promote, done as one ordered operation.
5. **Never sync:** session, pane, clock, tokens, secrets, TaskSpec bodies, Run records, free-text comments; deletions become tombstone states.
6. **Consequences:** ticket 12 means one owner per Task plus mirrors, not one database. Ticket 08: hierarchy and `blocks` edges MUST live in the TaskSpec; the ERP parent and taskwarrior `parentref` are projections. Settled by the user 2026-12-22: a local `done` on a bound company task is allowed and flagged `drift` until the owning tracker agrees (recorded in ticket 12).
