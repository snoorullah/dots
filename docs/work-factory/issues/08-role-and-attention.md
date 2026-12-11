# What stays yours, and how much attention will you give it?

Type: grilling
Status: resolved
Blocked by: 06

## Question

Which acts stay the user's alone (merge, send, spend, company decisions, design approval), what the user never wants to touch again, and how many minutes a day and a week the user will really give the system. The plan assumed 195 min/week: confirm or replace it.

## Resolution (2026-12-10, the user)

- **Stays the user's alone** (on top of ticket 07's approval list): design approval; spend past a cap; company priorities and
  anything said to people (colleagues, CEO, clients); choosing the next step.
- **Never touched again:** ticket bookkeeping (ERP/local tasks, HD comments, links); PR babysitting (CI, rebases, review bots,
  flaky re-runs); PR/commit/changelog prose; triage of alerts, mail and Slack before the user sees them.
- **Daily attention:** up to 30 minutes on the factory's asks. When a day's asks would take longer, the factory ranks them by
  urgency x size, shows what fits, and holds the rest with a count and what holding them costs.
- **Build time:** 300 min/week on building the factory itself (the plan assumed 195).
- **Every ask carries** (the user's words: "the system must have all the context ... encoded in how the approvals are asked"):
  what happens on yes, on no, and if ignored; urgency and deadline with the reason; size (small/medium/big) and reversibility
  (minutes / with effort / never; big = irreversible or touches money, people or company data); the agent's recommendation, the
  one-line why, its cost, and a link to the full context.
- **Next step:** offered as a ranked list; the user picks.
- **Unanswered at deadline:** size decides. Small asks proceed on the recommendation; the rest expire as "no".
- **Earned autonomy** (the user, verbatim in part: "my preferences should be understood and recorded in memory so I'm not asked
  every fucking time"): trivial things are never asked; the user can promote a kind of ask to standing approval as confidence
  grows, and the factory remembers preferences; in an emergency with a big consequence and a fast fix while the user is
  unavailable (example: the cluster degrading), the factory takes the call. This revises ticket 07's "one approval = one action"
  into the default, not the ceiling. The mechanism and its bounds: ticket 21.
