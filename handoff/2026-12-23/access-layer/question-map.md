# Can version 2 answer the real ticket questions?

Date: 2026-12-22. Source: the 27 questions in `problem-formulation.md`. A paper test: nothing was run.

**Result:** every question has a record type and a freshness rule. First version: 18 answered, 7 partly, 2 not yet.

| # | Question | Record types | Freshness rule | First version | Limit or fix |
|---|---|---|---|---|---|
| Q1 | Who holds which privileged roles, permanent or time-limited? | `entitlement` | `right_held`, `right_mode`: 26 h | yes |  |
| Q2 | Which access of mine is active or eligible, until when? | `entitlement` | re-read now; ends at `ends_at` | yes |  |
| Q3 | Does app X still hold permission P? | `application` | `app_grants`: re-read now | yes | Permissions given inside a mail system are not in this list; they need their own reading |
| Q4 | Which accounts, seats and licences of a leaver exist? | `account`, `coverage` | `account_enabled`: 26 h, complete read | part | Licences and last working day need `register_item` and `person` |
| Q5 | Which apps, groups and resources have no owner? | `application`, `coverage` | `app_owners`: 26 h, complete read | part | Groups and resources need `group` and `infra_resource` |
| Q6 | Who can read record type T in system S? | `entitlement`, `source_check` | re-read now, plus a probe | yes |  |
| Q7 | Which devices are non-compliant or exposed? | `evidence` | `device_state`: 26 h | yes | One-off readings, no history per device |
| Q8 | Does live configuration match the repo or document? | `evidence`, `derived_fact` | `live_config`, `intended_config`, `config_drift`: re-read now | yes |  |
| Q9 | Is setting F on now? | `evidence` | `live_config`: re-read now | yes |  |
| Q10 | What changed with no ticket? | `change_event`, `evidence` | `linked_record`: 26 h, complete read | part | Can only say "no ticket link found"; many changes never name their ticket |
| Q11 | What ends or falls due in N days? | `entitlement`, `ticket`, `evidence` | due list; `credential_end`: 26 h; `ticket_status`: 1 h | part | Licences, domains and reviews need `register_item` |
| Q12 | Which of two recorded dates is right? | `register_item` | the named authority wins; re-read now | later | The real case is a licence date, which the first version does not hold |
| Q13 | Is feed F delivering, and when was the last row? | `evidence` | `feed_last_row`: 1 h | yes |  |
| Q14 | Would safety control C fire? | `alert`, `evidence` | planted test event; `live_config`: 26 h | part | Shows a test alert arrived; planting the test is a change, so a person does it |
| Q15 | Did job J run and end well? | `run`, `derived_fact` | `job_healthy`: 1 h | yes | The limit was 26 h; corrected |
| Q16 | Is this silence real or my view partial? | `coverage`, `source_check` | complete read plus a probe, now | yes |  |
| Q17 | Is what ticket T says was done true now? | `claim`, then the attribute's own type | re-read now | yes | Only for attributes on the closed list |
| Q18 | What supports this claim, and how old is it? | `evidence`, `verdict` | follows its inputs | yes |  |
| Q19 | Was this handover statement right? | `claim`, `verdict` | re-read now | yes |  |
| Q20 | Which claims are still unchecked? | `claim` | support state in 6.2 | yes |  |
| Q21 | What changed on E between two times, by whom? | `change_event`, `coverage` | past events do not expire; window must be covered | yes | Only as far back as the source keeps its audit records |
| Q22 | What did we know, and tell the CEO, on date D? | `verdict`, `derived_fact` | as known on D | part | What was sent needs `message` |
| Q23 | What happened in incident I, in order? | `alert`, `change_event`, `evidence` | past events do not expire | part | Sign-ins only as one-off readings; messages come later |
| Q24 | Does evidence for period P still exist at the source? | `evidence` | `feed_oldest_row`: 26 h | yes | There was no attribute for this; added |
| Q25 | Who decided X, and is it still in force? | `decision` | until replaced, revoked or past review | yes | Decisions by others were not covered; now the owner confirms them, naming who decided |
| Q26 | Is action A allowed now? | `approval`, `decision` | one use, ends at `ends_at` | later | The first version refuses every change |
| Q27 | Which decisions wait on whom, since when? | `open_item`, `ticket` | `ticket_status`: 1 h | yes | "Since when" starts from the first reading we stored |

**Fixed because of this test:** the age limit for job health (Q15), a missing attribute for the oldest row in a feed (Q24), and decisions made by someone other than the owner (Q25).

**Most useful type to add next:** `register_item`. It completes most of Q11 and makes Q12 possible.
