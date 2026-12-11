# What may the work factory never do, and what are its hard limits?

Type: grilling
Status: resolved
Blocked by: 04, 07, 20

## Question

Company versus personal data, the public repo (including the existing leak, DECISIONS [P0-7]), local-only data, never-send, ERP writes, and token and money limits (daily, weekly, throttling). Which limits are hard stops and which are warnings?

## Resolution (2026-12-10, the user)

- **Money:** hard stops at every cap, with warnings at 70/85/95%. The bench ledger's caps ($3/day, $15/week for OpenRouter) are the
  model; Claude's own cap is ticket 11's number. Raising any cap is an ask (ticket 08: spend past a cap stays the user's).
- **ERP writes:** an allow-list only (comment, status, link on tasks the factory owns), each write an ask. A write kind may become a
  standing approval through ticket 21. Everything else in the ERP stays read-only; the HR module stays off limits.
- **Public repo ([P0-7]):** accept the history, strip company/host/person names and emails from HEAD, and a lint blocks any new one.
  No history rewrite, the repo stays public.
- **Local-only data** (timetrack, mail, activity, salah geo): local models, cloud models and Claude may all READ it (the user,
  correcting the first answer). This reverses the old "nothing leaves the machine" rule for reading; it is still never synced or
  written to the ERP or any upstream. Ticket 07 still holds: secret values and customer/candidate PII never enter, and company
  data goes only to ZDR endpoints. Open point for 21/14: free endpoints may keep and train on prompts, so the factory should send
  personal data only to paid no-retention endpoints unless the user says otherwise.
- **Approval broker:** from ticket 20's shortlist (Infisical Agent Vault + own hook server, or a self-built PreToolUse broker);
  the pick is ticket 14's, since it shapes who holds the gate.
- **Hard stops vs warnings:** hard: money caps, secret values, PII, ticket 07's ask-first list (until a standing approval),
  writes outside the ERP allow-list, new public-repo leaks. Warnings: everything else.
