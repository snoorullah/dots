Type: grilling
Status: open
Blocked by: 17, 31
Map: [TaskSpec map](../map.md)

## Question

How are impact, risk and priority defined, measured and combined, for a Task and for every level above it? Which inputs count (unblocking, cost, reversibility, deadline, the user's goals)? How does a score roll up the hierarchy? How is priority calculated from impact and risk, and who may override it?

## Settled with the user before the research (2026-12-21)

This ticket moved upstream. Effort share turned out to measure effort and call it progress,
so what work is worth has to be defined before sizing and share mean anything.

1. **Two authored scores and one date.** Impact and risk are scored; the deadline is a date,
   not a score. Severity and urgency are not separate fields: severity overlaps impact, and
   urgency is the deadline. CVSS and WSJF both bloated this way until nobody trusted the
   numbers.
2. **Impact must be grounded in observable, stable metrics**, not opinion. Which metrics is
   ticket 31's research. Until that lands, impact stays undefined rather than guessed.
3. **Impact inherits downward as a ceiling, not a value**, multiplied by whether the parent
   actually fails without this child. Unchanged inheritance makes everything under an
   important project important, and the score stops sorting anything.
4. **Risk does not inherit.** It is local: a dangerous Task can sit in a safe project and a
   safe Task in a dangerous one.
5. **Impact, risk and the deadline set the token allowance**, not the token price. Price is a
   property of the executor tier.
6. **Obligation is a flag, not a tier** (DPSE harvest, user 2026-12-22). Work owed to an outside
   party (contract, regulation, safety, legal) carries `mandatory: true` with a citation to its
   obligation ground (ticket 31, M5). A mandatory item is never dropped by the appetite rule and
   is never clamped by a parent's impact ceiling (rule 3); its tier still orders it among other
   mandatory work. No ranking formula may trade a mandatory item away.
