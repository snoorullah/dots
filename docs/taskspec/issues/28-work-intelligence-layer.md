Type: research
Status: closed, out of scope
Blocked by: 01
Map: [TaskSpec map](../map.md)

## Question

Every source of work is currently separate and inconsistent: the ERP, Linear, GitHub,
taskwarrior, `dots-task`, herdr projects, and the context that only exists in email and Slack.
Tasks, projects, goals and sprints live in several of them at once; planned, unplanned,
routine and urgent work are not distinguished; budgets are tracked somewhere else again.

Research how to integrate these into one intelligence and integration layer: which system
holds truth for which kind of record, how work arriving by email or chat becomes a Task, how
planned/unplanned/routine/urgent is modelled, how budgets attach, and which existing patterns
or products already do this (work-graph and work-OS models, bidirectional sync tools, event
sourcing over trackers, context-capture from mail and chat).

Feeds tickets 12 (one task system) and 18 (tracker unification), and decides where a Task's
tracker links live, which ticket 02 left open.

Open question for the user: this may be wider than this map's destination and deserve its own
map.

## Ruled out of scope (2026-12-21)

The user agreed this is its own effort. It is not a step on this map's route, so it is closed
here rather than resolved: a scope boundary, not a decision.

What stays in this map: ticket 12, the one task system, narrowed to how a **Task** record is
held across `dots-task`, the ERP and taskwarrior, because the destination names it.

What leaves: the intelligence and integration layer across Linear, GitHub, herdr projects,
email and Slack; planned vs unplanned vs routine vs urgent work; budgets; which system holds
truth for which record. Chart it as a fresh map (`/mattpocock-skills:wayfinder` with the loose
idea), not as a resumption of this one. The question text above is the starting material.
