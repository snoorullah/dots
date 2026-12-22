# How does the factory earn autonomy, and when may it act without asking?

Type: grilling
Status: resolved
Blocked by: 09, 12

## Question

Ticket 08: the user wants "basic human-level, context-aware intelligence": trivial asks never raised, preferences learned and
remembered so the same ask is not repeated, standing approvals the user grants as confidence grows, and emergency calls taken
alone (example: the cluster degrading, a fast fix, the user unavailable). Decide: what counts as trivial (who classifies, and
how a wrong class is caught); how a preference is recorded and shown (the user can see and revoke every standing approval);
how a kind of ask gets promoted (the factory proposes after N clean approvals, the user decides); what an emergency is
(which signals, how "unavailable" is known, which fixes are allowed: runbook-only, reversible, time-boxed) and what is reported
after; what may never become standing (candidates from 07: secret values leaving the broker, PII). Must stay inside 09's hard
limits.

## Resolution (2026-12-10, the user)

- **Trivial:** a deterministic rule table (action kind x repo x reversibility) marks what never reaches the user; anything the
  table does not match is asked. The user can see and edit the table; a wrong call becomes a new row.
- **Promotion:** after 5 clean approvals of the same kind in a row (none reversed), the factory proposes a standing approval. The
  user decides; it shows in the weekly review and can be revoked any time.
- **Emergency call:** allowed when an incident-level alert has gone unanswered for 10 minutes (or the user is in salah or away)
  and the fix is a written, reversible runbook step. The factory acts, then reports what it did and why.
- **Never standing:** messages to people (colleagues, CEO, clients); spend past a cap; production releases. Design approval was
  not picked, so it may become standing. Ticket 07's floor still holds: secret values and PII never enter at all.
- **User directive (2026-12-10):** adopt the Agentic Trust Framework's idea (Intern -> Junior -> Senior -> Principal, automatic demotion on an incident) if it fits the rule table and standing approvals. Fit check: ticket 24.
- **Added 2026-12-10 (the user, via ticket 24):** ATF's automatic demotion. An incident traced to a standing approval demotes that
  kind of ask at once to one approval per action; it must re-earn 5 clean approvals. The demotion shows in the weekly review.
  ATF's level names are the vocabulary: Intern = read-only, Junior = one approval per action, Senior = standing approval,
  Principal = nightly unattended.

