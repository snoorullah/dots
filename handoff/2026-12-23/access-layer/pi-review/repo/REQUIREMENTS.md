# Requirements

## 4. Rules for the requirement lists

- One obligation each, `MUST` or `MUST NOT`.
- `check:` is a concrete input and a yes/no result.
- "Store" means whatever holds the records. No product is implied.
- Numbers marked `(provisional)` wait on a decision in section 8.

---

## 5. Functional requirements

| Id | Obligation | check: input -> result |
|---|---|---|
| FR-01 | A record whose `type` is not in the register MUST be refused | a record with `type: note` is submitted -> stored? **no** |
| FR-02 | A record with an unknown field, or missing a required field of its type, MUST be refused | a `ticket` record with an extra key `mood` -> stored? **no** |
| FR-03 | Every record MUST carry a source reference: system, locator, and a pin (version, change time or content hash) | a record with `source.pin` empty -> stored? **no** |
| FR-04 | A stored record body MUST NOT change. A correction is a new record that names the old one | hash of record R before and after a correction to it -> equal? **yes** |
| FR-05 | Every state and derived-fact record MUST carry both the time it holds in the world and the time it was recorded | query "value of E.a as known on day 1, about day 0" after a day-2 correction -> returns the day-1 value? **yes** |
| FR-06 | The status of a record MUST be computed from stored fields, the rule-set version and the clock only | same records, same rule set, same clock value, evaluated twice -> identical status list? **yes** |
| FR-07 | Every type MUST state how it ends and how it goes stale using only kinds from the closed set | the register is parsed -> any type with no entry, or an entry naming a kind outside `E0` to `E8` and `R`? **no** |
| FR-08 | An incoming event MUST put in doubt every fact the invalidation table names for its type and key | an `alert` keyed to device D is stored; fact F with D in `depends_on` is read next -> status `in_doubt`? **yes** |
| FR-09 | Every fact handed to an actor MUST carry status, source, time read, and whether the view was complete | an answer payload is inspected -> any fact missing one of the four? **no** |
| FR-10 | A state-changing action MUST NOT be allowed on a fact that is not `current` and re-read from its authority inside the action's window | an action request citing a fact with status `unchecked` -> allowed? **no** |
| FR-11 | "None" or a count MUST NOT be stored as a fact about the world unless the reading is marked view-complete | a count of 67 read by an account that fails the known-id probe -> stored as `total = 67`? **no** (stored as `visible_count = 67`, `view_complete = false`) |
| FR-12 | When the latest check of a source failed or is older than that source's window, every state record from that source MUST read `unchecked` | the newest `source_check` for source S has `ok = false` -> any state record from S with freshness `fresh`? **no** |
| FR-13 | Text taken from a ticket, message, document or model MUST enter as a `claim` and MUST NOT be served as a fact | a ticket sentence "permission removed" is ingested -> a `derived_fact` or state record exists from it alone? **no** |
| FR-14 | A model-proposed record MUST pass every gate in `data-register.md` section 8 before it is stored | a proposed claim whose quoted span is not an exact substring of the pinned source text -> stored? **no** |
| FR-15 | Every record MUST carry a label set; a derived record MUST carry the union of its inputs' labels | a fact derived from inputs labelled `{security}` and `{personal}` -> label set equals `{security, personal}`? **yes** |
| FR-16 | An actor MUST NOT receive, count, or detect a record carrying a label outside its grant | the same query from a `{internal}` agent against store A (3 `restricted` matches) and store B (none) -> responses byte-identical? **yes** |
| FR-17 | A request under a grant whose end time has passed MUST be refused | a read under grant G at `expires_at + 1 s` -> served? **no** |
| FR-18 | An approval MUST be bound to one action hash and MUST NOT be used twice | the same approval id presented for a second action -> accepted? **no** |
| FR-19 | Two differing current values for one entity attribute from different sources MUST both be kept, joined by a `contradicts` edge, and read `in_doubt` unless the authority table names one source for that attribute | licence L with end dates from sources S1 and S2, no authority row -> one value served as current? **no** |
| FR-20 | A superseded or ended record MUST stay retrievable by an as-of query until retention removes it | fact F superseded on day 2; as-of query for day 1 -> returns F? **yes** |
| FR-21 | Retention removal MUST leave a tombstone (id, type, removal time, rule id, content hash) and MUST mark dependents `in_doubt` | evidence V removed; fact F depends on V -> F status `in_doubt` and tombstone for V exists? **yes** |
| FR-22 | Every tool call by an agent MUST have an action record with run, grant, task, input hash, result hash and time | tool calls in the run's own trace minus action records for that run -> zero? **yes** |
| FR-23 | A record with an end or due time inside its type's warning window MUST appear on the due list | a `credential_meta` with `expires_at = now + 6 d`, window 7 d -> listed? **yes** |
| FR-24 | An action that names required earlier events MUST NOT be allowed until those event records exist | request "set flag F" with `requires: [notice_sent]`, no such event stored -> allowed? **no** |
| FR-25 | When a source's field set for a mirrored type differs from the stored one, records of that type MUST read `unchecked` and one open item MUST be raised | a `source_check` whose schema hash differs from the previous one -> records of that type `fresh`? **no** |
| FR-26 | A ticket or task reaching a closed state MUST NOT change the status of any fact | ticket T moves to Resolved -> any fact's status changed by that event alone? **no** |

---

## 6. Non-functional requirements

| Id | Obligation | check: input -> result |
|---|---|---|
| NFR-01 | Status evaluation MUST NOT call a network service or a model | evaluation run with network off and no model endpoint -> completes with the same output as with network on? **yes** |
| NFR-02 | Derived facts rebuilt from the stored events and readings MUST equal the stored derived facts | rebuild on a frozen copy -> hash of rebuilt set equals hash of stored set? **yes** |
| NFR-03 | The in-doubt mark MUST be visible to any read that starts after the invalidating event is stored | read issued 0 ms after the event's commit -> status `in_doubt`? **yes** |
| NFR-04 | Each source MUST have a stated maximum ingest lag; beyond it the source reads `unchecked` | source S, lag limit 1 h (provisional), last check 61 min ago -> S `fresh`? **no** |
| NFR-05 | An id lookup with its linked records MUST answer within 5 s at the 95th percentile (provisional) on the 20-question set | 20 questions x 5 runs timed -> 95th percentile <= 5 s? **yes** |
| NFR-06 | Status evaluation MUST finish inside 60 s (provisional) at ten times today's known row counts | fixture of 10x the counts in `data-register.md` section 4 -> under 60 s? **yes** |
| NFR-07 | A secret value MUST NOT be stored in any record | a record body holding a string that matches the secret patterns -> stored? **no** |
| NFR-08 | The body of a `personal` record MUST be removable without breaking the record chain | body of record P removed -> chain check passes and P's body unreadable? **yes** |
| NFR-09 | Any change to stored bytes MUST be detectable | one byte of record R flipped -> chain check passes? **no** |
| NFR-10 | Every time field MUST carry a zone offset; a source time later than receipt time plus 5 min MUST be flagged | a record with `occurred_at = recorded_at + 10 min` -> flagged? **yes** |
| NFR-11 | With the store unreachable, a state-changing action MUST be refused | store stopped; action request arrives -> allowed? **no** |
| NFR-12 | For any status, the rule id and the field values that produced it MUST be returnable | `explain(F)` output re-evaluated by hand -> same status? **yes** |
| NFR-13 | The daily attention list MUST NOT exceed N items (N in OI-02) | count of list items on a replay day -> <= N? **yes** |
| NFR-14 | Every evaluation MUST record its rule-set version; a rule change MUST create a new version | an evaluation from last week re-run with its recorded version -> same output? **yes** |

