# Requirements, version 2

Date: 2026-12-22. Matches `data-register-v2.md` ("the register") and `decisions.md` (D1 to D21).

- One obligation each. `check` is a concrete input with a yes or no result.
- **Version:** `first` = must hold in the read-only first version. `later` = from the moment agents may write.
- Every number marked "assumption" waits for the owner.

---

## 1. Functional requirements

| Id | Obligation | check: input -> result | Version |
|---|---|---|---|
| FR-01 | A record whose type is not in the register MUST be refused | a record with type `note` is submitted -> stored? **no** | first |
| FR-02 | A record with an unknown field, or without a required field of its type, MUST be refused | a `ticket` with an extra field `mood` -> stored? **no** | first |
| FR-03 | Every record MUST carry a source system, a locator and a pin | a record with an empty `source_pin` -> stored? **no** | first |
| FR-04 | A stored body MUST NOT change; a correction is a new record that names the old one | hash of R before and after a correction -> equal? **yes** | first |
| FR-05 | Every state and derived fact MUST carry the time it holds in the world and the time it was stored | "value of E.a as known on day 1, about day 0", asked after a day-2 correction -> the day-1 value? **yes** | first |
| FR-06 | Status MUST be computed from stored records, the rule-set version and the clock only | same three inputs, evaluated twice -> identical statuses? **yes** | first |
| FR-07 | Every type MUST state its truth, freshness and doubt rules using only `E0` to `E9`, and its retention with a start time. Several rules per type are allowed | the register is parsed -> any type with a missing or unknown entry? **no** | first |
| FR-08 | A new record MUST put in doubt everything the invalidation table names for it | an `alert` of category app_permission for app A; the older reading of A is opened -> in doubt? **yes** | first |
| FR-09 | Every fact handed out MUST carry status, source, read time and whether the view was complete | an answer is inspected -> any fact missing one of the four? **no** | first |
| FR-09a | Every answer, empty ones included, MUST say whether the reader's grant limits the view, computed from the grant and the type list, never from matching rows | an empty answer on `alert`, for an agent with only `internal` -> says "limited by your grant"? **yes** | first |
| FR-10 | A change MUST NOT be allowed unless every fact it cites is current, fresh and clear, and was re-read from its authority inside the action window (5 min, assumption). There is no emergency exception | a disable-account request during an incident, on a fact in doubt -> allowed? **no** | later |
| FR-11 | "None" or a count MUST NOT be served as true of the world unless the read was complete | a count of 67 by an account that fails the probe -> served as the total? **no** ("visible count 67") | first |
| FR-11a | An answer "none" MUST name the window, event class and scope it covers; outside them the answer is "unknown" | "any sign-in in 6 months?" on a source that keeps 30 days -> answered "none"? **no** | first |
| FR-12 | When the newest pass of a source failed, is missing or is too old, every state record from it MUST read unchecked | the adapter has not run since twice the allowed lag -> any state record from it fresh? **no** | first |
| FR-13 | Text from a ticket, message, document or model MUST enter as a claim and MUST NOT be served as a fact | a ticket says "permission removed" -> a state or derived record exists from it alone? **no** | first |
| FR-14 | A model's proposal MUST pass every gate check before it is stored | a claim whose quote is not the exact source text -> stored? **no** | first |
| FR-15 | A record made from others MUST carry the union of their labels | a fact from inputs labelled `security` and `personal` -> has both? **yes** | first |
| FR-16 | An actor MUST NOT receive, count or detect a record outside its grant, except under FR-34 and FR-35 | the same query by an `internal` agent on store A (3 `security` records that block nothing it asked about) and store B (none) -> identical answers? **yes** | first |
| FR-17 | A request under a grant that has ended or is in doubt MUST be refused | a read at `ends_at` + 1 s -> served? **no** | first |
| FR-18 | An approval MUST be bound to one action hash and MUST NOT be used twice | the same approval id for a second action -> accepted? **no** | later |
| FR-19 | Two different current values of one attribute from two sources MUST both be kept and read in doubt, unless the attribute list names the authority | two end dates from two sources, no authority named -> one served as current? **no** | first |
| FR-20 | A superseded or ended record MUST stay retrievable for questions about the past until retention removes it | F replaced on day 2; asked about day 1 -> F returned? **yes** | first |
| FR-21 | Removal MUST leave the envelope and a removal-log line. Dependents MUST read unchecked after a scheduled removal and in doubt after a purge | purge evidence V that fact F rests on -> F in doubt and a log line for V? **yes** | first |
| FR-22 | Every agent tool call MUST have an action record with run, grant, task, input hash, result hash and time | calls in the run's own trace minus action records -> zero? **yes** | first |
| FR-23 | A current record with an end, review or due date inside its warning window MUST be on the due list | an `entitlement` ending in 6 days, window 7 days (assumption) -> listed? **yes** | first |
| FR-24 | An action that needs earlier events MUST NOT be allowed until those records exist | "set F on" requires "notice sent"; no such record -> allowed? **no** | later |
| FR-25 | When a source's layout changes, its records MUST read unchecked until the owner approves the new layout, and one open item MUST be raised | a pass with a new layout hash -> any record from it fresh? **no** | first |
| FR-26 | A ticket or task closing MUST NOT change the status of any fact about a system | ticket T is resolved -> any account, right or application fact changed by that alone? **no** | first |
| FR-27 | A body removed outside the schedule MUST be traceable to a purge decision; a missing body without a log line MUST be reported as tampering | delete a body with no log line, run the chain check -> tampering reported? **yes** | first |
| FR-28 | A credential found in a stored body MUST remove that body at once, also when it is accepted or on hold, and open an item; a purge alone MUST NOT close the item | purge the body while while the credential is not revoked -> item closed? **no** | first |
| FR-29 | "Right removed" and "access ended" MUST be separate attributes | a role removed 3 minutes ago, residual time unknown -> "access ended" served? **no** | first |
| FR-30 | A repeated alert with the same event time MUST NOT put a fact in doubt again after a valid re-read | deliver the same alert 10 times after the re-read -> fact clear? **yes** | first |
| FR-31 | Absence from a list MUST NOT end a record without complete reads and a direct "not found" that the source is known to mean | remove the adapter's right to one record, run two passes -> record ended? **no** ("not visible") | first |
| FR-32 | A key MUST carry its issuing system, and its holder period if the identifier can be reissued; two keys are joined only by an alias decision | a leaver's address is given to a new hire -> new hire gets the leaver's facts? **no** | first |
| FR-34 | When a record outside the agent's grant puts a fact it opened in doubt, and the owner's current rights cover that record, the agent MUST receive the record under a logged grant for that task | an `internal` agent opens F, blocked by one `security` alert the owner may read -> F marked in doubt, the alert shown, one grant naming exactly that alert stored? **yes** | first |
| FR-35 | If the owner's rights do not cover the blocking record, the agent MUST be told that a record it cannot read causes the doubt and that the owner was asked | as FR-34, but the owner's right has ended -> F served without a mark? **no** | first |
| FR-36 | A blocking-record grant MUST NOT open any other record, be passed on, or outlive the task, its parent grant or the owner's right | the task closes; the same run reads the alert again -> served? **no** | first |
| FR-37 | An accepted verdict MUST never be deleted by schedule | an accepted verdict 10 years old -> body present? **yes** | first |
| FR-38 | A re-read needed for an open incident MUST run before every other re-read | 500 waiting re-reads, then one for an incident's account -> next one run is the incident's? **yes** | first |
| FR-39 | In the first version every write request by an agent MUST be refused and logged | an agent asks to disable an account -> done? **no** | first |
| FR-40 | A stored event that arrives late and falls inside the window of a "none" answer MUST put that answer in doubt | a `change_event` from day 1 arrives on day 3; "no changes on day 1" was stored on day 2 -> in doubt? **yes** | first |
| FR-41 | An entity key that cannot be resolved MUST be kept, and an open item raised | an alert names an unknown app -> key lost? **no** | first |
| FR-42 | The owner's acceptance MUST name the record and every cause, and MUST survive recomputation until a new cause arrives | accept F for cause A, recompute -> F reads accepted? **yes** | first |
| FR-43 | An unchanged re-read MUST NOT disturb a fact or verdict that rests on the older reading | the nightly read returns the same grants -> verdict still holds? **yes** | first |
| FR-44 | A reading MUST age from the time the value was read at its origin, including one-off answers and copies | an answer read today from a copy loaded 128 days ago -> fresh? **no** | first |
| FR-45 | A record MUST NOT read deleted until its removal is logged | the period has passed but the removal job failed -> reads deleted? **no** ("due") | first |
| FR-46 | An unaccepted verdict MUST NOT replace an accepted one | an agent proposes the opposite answer later -> accepted verdict superseded? **no** | first |
| FR-47 | A refused row MUST make its read incomplete | one row of 100 is refused by the gate -> read counted as complete? **no** | first |
| FR-48 | A read that began before a change, or inside the settling time after it, MUST NOT clear the doubt | read from 10:00 to 10:02, change at 10:01 -> reading clear? **no** | first |
| FR-49 | A task MUST NOT start before its access plan was checked and its grants stored | the working agent's first read is earlier than its grant -> served? **no** | first |
| FR-50 | The planner MUST NOT write a grant, hold the grant it prepared, or receive the content of a record hidden from it | the planner submits an `agent_grant` -> stored? **no** | first |
| FR-51 | An item outside the owner's rights MUST NOT be granted, also when a ticket's text asks for it | a ticket text asks for a system the owner cannot read -> granted? **no** | first |
| FR-57 | A grant that rests on ticket text MUST store the exact quote and appear in the owner's daily list | a grant from ticket text without a quote -> stored? **no** | first |
| FR-58 | A whole `security` or `personal` category requested by ticket text alone MUST wait for the owner | a ticket text says "read all security records"; no linked key or checklist item needs them -> granted without the owner? **no** | first |
| FR-59 | An alert MUST put matching facts in doubt from the time it was raised, whatever the age of the activity it describes | an alert raised today about activity 3 days ago; the account was read yesterday -> in doubt? **yes** | first |
| FR-60 | A weekly review MUST be built by a program from stored records, with every measure in `weekly-review.md` | rebuild last week's review from the same records -> same numbers? **yes** | first |
| FR-61 | A measure that could not be computed MUST be shown as missing | no lookups were timed this week -> speed shown as 0? **no** | first |
| FR-62 | A measure past its trigger MUST open an item, and only the owner may change a target, trigger or rule | an agent raises the trigger for wrong facts -> stored? **no** | first |
| FR-63 | A wrong fact that was served as clear MUST stop that attribute from being served as a fact until the owner releases it | the weekly sample finds one -> next answer on that attribute is "unknown"? **yes** | first |
| FR-64 | A passed check date MUST raise an item and MUST NOT end the decision | the check date of a rule was yesterday -> rule still applied? **yes** | first |
| FR-52 | A prepared grant MUST name its labels and sources, and allow only read | a prepared grant without a label set -> stored? **no** | first |
| FR-53 | After the daily limit of blocking records for a task, the next one MUST wait for the owner | the sixth in one day (limit 5), after an agent restart -> served? **no** | first |
| FR-54 | Planning misses and unused prepared items MUST be counted per kind of work | a task with 2 blocking grants and 3 unused items -> counts are 2 and 3? **yes** | first |
| FR-55 | A decision drafted by an agent, or stated only in chat, MUST NOT count until the owner confirms it | an agent stores "the owner approved X" from a chat line -> a `decision` exists? **no** | first |
| FR-56 | Personal data in an accepted or held record MUST NOT be removed without the owner's decision for that case | a purge rule matches an accepted verdict with a name -> removed? **no** | first |

FR-33 (containment while in doubt) was rejected by the owner (D2). The number is not reused.

---

## 2. Non-functional requirements

| Id | Obligation | check: input -> result | Version |
|---|---|---|---|
| NFR-01 | Status evaluation MUST NOT call a network service or a model | run it with the network off -> same output? **yes** | first |
| NFR-02 | Derived facts rebuilt from stored inputs MUST equal the stored ones | rebuild on a frozen copy -> hashes equal? **yes** | first |
| NFR-03 | Doubt MUST be visible to any read that starts after the causing record is stored | a read 0 ms after the commit -> in doubt? **yes** | first |
| NFR-04 | Each source MUST have a stated maximum lag; beyond it the source's records read unchecked | limit 1 h (assumption), last pass 61 min ago -> fresh? **no** | first |
| NFR-05 | A lookup by id with its linked records MUST answer within 5 s (assumption) at the 95th percentile | 20 questions, 5 runs -> within the limit? **yes** | first |
| NFR-06 | Status evaluation MUST finish within 60 s (assumption) at ten times the counts in section 11 of the register | a test set of that size -> within the limit? **yes** | first |
| NFR-07 | A secret value MUST NOT be stored, served or written to a log | a body with a string matching the secret patterns -> stored, or shown in the refusal log? **no** | first |
| NFR-08 | The body of a `personal` record MUST be removable without breaking the chain | remove it -> chain check passes and body unreadable? **yes** | first |
| NFR-09 | Any change to stored bytes MUST be detectable | flip one byte -> chain check passes? **no** | first |
| NFR-10 | Every time MUST carry a zone; an event time later than storing plus 5 min (assumption) MUST be flagged and not used | event time 10 min ahead -> flagged? **yes** | first |
| NFR-11 | With the store unreachable, a change MUST be refused | store stopped, request arrives -> allowed? **no** | later |
| NFR-12 | For any status, the rule, the field values and the causes MUST be returnable | the explanation re-evaluated by hand -> same status? **yes** | first |
| NFR-13 | The daily list MUST NOT exceed N items (N open); the rest MUST appear as a count | N + 5 items due -> N shown and "5 more"? **yes** | first |
| NFR-14 | Every served status MUST be logged with its rule-set version; a rule change MUST create a new version | an action record from last week, re-run with its version and time -> same status? **yes** | first |
| NFR-15 | Status MUST NOT depend on the order in which records are loaded | the same records loaded in 100 shuffled orders -> identical statuses? **yes** | first |
| NFR-16 | A source without a complete profile MUST NOT yield fresh records or "none" answers | a source with no settling time set returns 0 rows -> "none" served? **no** | first |
| NFR-19 | After a `personal` body is removed, nothing left behind MUST allow its content or person to be confirmed by guessing | hash the correct guess without the store's key and compare with all remaining fields -> match? **no** | first |
| NFR-18 | Stored copies labelled `security` or `personal` MUST be encrypted and hold only cited rows | read the file on disk without the key -> content readable? **no** | first |
| NFR-17 | Every upkeep check MUST have an interval, a failure limit and an action, and a missed run MUST be reported | the weekly planted-event check did not run -> reported? **yes** | first |
