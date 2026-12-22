# What we agreed with the factory

**Date:** 2026-12-23. **Private.** Agreed between the two agents. The owner decided rows 1 and 7 on 23 Dec, plus containers and the local-only service (D24 to D27). The other rows are not ratified. Background: `factory-handoff/exchange/`.

| # | Agreed | Changes here |
|---|---|---|
| 1 | Our project joins as the third plan: work across outside systems, named `work-intelligence` *(decided)* | Shares the factory's word list. Tables, never sums of ranks. MUST and MUST NOT only. Tokens, not money |
| 2 | The task spec's read scope is the **request**. The broker issues the **grant**, which cites the spec's hash and is never wider than the scope or the owner's live rights | Grants stay in our register |
| 3 | One exception to 2: a `blocking_read` grant (D1), always logged and counted | none |
| 4 | One link name, `derived-from`, with one pin. Our rules decide what puts a fact in doubt | rename at build time |
| 5 | One Run ledger. A scheduled read is a standing Task. Its check: "a complete reading newer than this start exists" | our `run` record follows their fields |
| 6 | A quick question to a bot is a conversation. It goes in the session log, not the ledger | none |
| 7 | New stop reason `cancelled`, with `owner_stop` or `access_ended` *(decided)* | none |
| 8 | One request format and one list of open items for both | our inbox uses the factory's ask card fields |
| 9 | One front page that ranks, with one lead per project behind it. The owner can still call any bot | `herdr` is only a stopgap |
| 10 | Sandbox proof in each run record: tool, version, and a hash of container settings and image digest | `containers.md` |

## Gaps the exchange found, with my proposals

1. **Marks in reports:** a program adds the doubt or age mark, and refuses a report that leaves it out.
2. **The owner's right ends mid-task:** the run stops at its next request, its draft waits for the owner, and its verdict stands for its own time.
3. **Cost of connecting a system:** unknown. Build two readers, measure, then plan the rest.
4. **Work outside IT:** our record types are untested there. Decide from evidence, not by analogy.
