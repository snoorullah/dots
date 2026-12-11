# How does the factory hold knowledge and build each agent's context?

Type: grilling
Status: resolved
Blocked by: 22, 24 (both resolved)

## Question

Decide the knowledge layer behind ticket 14's stewards and every agent: what is stored (decisions, history, runbooks, open work,
run records, code maps, people and org), in what shape (graph, documents, both), who writes to it and how a wrong fact is
corrected; how a task's context is assembled (the context pack: what goes in, the token limit per model and per role, what is
retrieved vs summarised); how "no running context" is enforced (agents start empty, sessions are short, state lives in the store);
what memory means for the user's preferences (ticket 21's standing approvals and learned preferences); and which system from
research 22 runs it.

## Inputs added 2026-12-10

- **User directive:** code-review-graph is to be used (blast-radius file selection for code context packs).
- Candidate from the user: mempalace (tiered L0-L3 loading, verbatim storage, temporal triples). Fit check: ticket 24.

## Partial resolution (2026-12-10, the user; architecture still open)

- **Writes:** agents and run records propose edits as git branches; a secret/PII scan and a schema check gate them; the nightly
  ratchet merges; every change shows in the weekly review and can be reverted. A wrong fact is fixed by a reverting commit.
- **Pack size, fixed per role:** cheap agents 16k tokens, Sonnet 40k, Opus 80k, concierge 8k. The pack builder trims to fit and
  logs what it dropped; agents may query for more within the same cap.
- **No running context:** one task, one session, the concierge included. Every session ends with its task (turn cap per role);
  all state lives in the store and run records; resuming = a fresh session and a new pack.
- **Architecture (the user: "layered"):**

```
DOMAIN FILES (private git) -- the only truth; edits via checked proposals
   | indexed by (rebuildable, never hand-edited)
   |- qmd        search over files + run records            day 1
   |- mempalace  verbatim sessions/threads, L0-L3 tiers      day 1, benchmarked vs qmd on our own recall eval
   '- Graphiti   facts-valid-now graph                        only when the eval shows "what is true now" misses
PACK BUILDER -- reads the indexes + code-review-graph for code, fixed budget per role, cites sources
LIVE SOURCES -- kubectl / ERP / git read at pack time, never stored as memory
```

  Why layered: files hold decisions but forget conversations (mempalace adds verbatim recall and tiered loading); files go stale
  silently on changing facts (Graphiti adds validity and provenance). Every index is derived and rebuildable, so none becomes a
  second truth (ticket 12's wrong-numbers breaker); live state is read from its source, not remembered.

