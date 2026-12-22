Type: research
Status: open
Blocked by: 08
Map: [TaskSpec map](../map.md)

## Question

How do task trackers unify and sync, and what does our code do today? Read local code (dots-task, the ERP-tracking hook, taskwarrior config and hooks) and outside prior art (two-way sync tools, ERPNext Task and Helpdesk APIs, taskwarrior sync). Output: today's data flow, and the patterns that make one source of truth with mirrors.

## Note from ticket 02 (2026-12-21)

Scope settled 2026-12-21: the wide survey left this map with ticket 28. This ticket keeps the
narrow question only: syncing one Task record across dots-task, the ERP and taskwarrior.
