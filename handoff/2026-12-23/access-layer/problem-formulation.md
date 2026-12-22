# Problem formulation: knowledge layer for agent-run IT and security work

Date: 2026-12-22. Status: draft for the user's approval. Nothing here picks a tool.
Companion file: `data-register.md` (record types, expiry, invalidation, state machine).

**TL;DR**

1. The problem is not "we need a memory". It is: **statements get acted on and reported
   without their source, age, viewpoint or doubt attached.** Fourteen real cases below.
2. 37 questions the work really asks, 26 functional and 14 non-functional requirements,
   each with a yes/no check. Four wishes had no check and were dropped to rationale.
3. 10 open items block the next step. Six need your decision.

Provenance marks used in both files:
`[file]` read in a handover or repo file · `[ticket]` read in an open ticket ·
`[erp]` read from ERP metadata · `[web]` web lookup, secondary source · `[inferred]` my reasoning.

---

## 1. DPSE: what was adopted, what was left out, where it is too thin

Read: DPSE `map.md`, `REGISTER.md` (volumes I to IV), `GLOSSARY.md`, `CHAPTER-DOD.md`,
`HANDOFF.md`, issues 08, 09, 10, research 02, 03, 04; the private `SYNTHESIS.md` only
(not the eight extracts); TaskSpec glossary and issues 02, 07, 09, 27, 31.

### 1.1 Adopted

| # | DPSE or TaskSpec idea | Where it lives | How it is used here |
|---|---|---|---|
| A1 | The request is not the problem. A proposed solution is never inherited as a constraint | synthesis 2.1, `V1.C13` | "A Mind", "an MCP gateway", "a fact database" are logged as proposed solutions (section 9), not as requirements |
| A2 | Five independent dimensions: meaning, truth status, provenance, time, authority | `V1.C04` | Every record carries five separate field groups. None is folded into another |
| A3 | Propositions are immutable. Assertion, assumption, hypothesis, conclusion are roles | synthesis 2.3 | One `claim` type with a `role` field, not four types |
| A4 | Append-only. A failed assumption means "reassess dependents", never delete | `V1.C07`, synthesis 2.4 | The "in doubt" status and the invalidation table |
| A5 | A model proposes, a deterministic layer registers. A model never verifies or authorises | `V1.C16`, `V3.C06` | The proposal gate in `data-register.md` section 8 |
| A6 | Verification, validation and acceptance differ. Done is not outcome achieved | synthesis 2.6 | A closed ticket never makes a fact true (FR-26) |
| A7 | Readiness is a list of conditions for the next operation, never one score | `V1.C15`, issue 10 | A fact is usable for "report" or for "change" by separate condition lists. No confidence number anywhere |
| A8 | A MUST needs an id, a check `input -> verdict`, or it is demoted | `CHAPTER-DOD.md` | Section 5 and 6. Banned check words are not used |
| A9 | Open-items register: gap, question, assumption with a falsifier; `open` blocks | `HANDOFF.md` 3 | Section 8, and the `open_item` record type |
| A10 | Adopt existing work: provenance vocabulary (entity, activity, agent, derivation), the two-time model, one conflict edge, justification as a plain dependency walk | research 02 | Time fields, `depends_on`, `contradicts`, `supersedes` |
| A11 | Models agree on `goal`, `constraint`, `observation`; they do not agree on `assumption` vs `causal_claim` vs `unknown` | research 03 | A model never chooses a record type. Type comes from a fixed source-to-type table |
| A12 | The operational graph and the problem-knowledge graph never merge | `V1.C14` | Mirrored source state and derived knowledge are separate types with separate writers |
| A13 | Closed schema; a reference is kind + locator + immutable pin; drift is re-resolve and compare; an explicit unresolved state | TaskSpec 02, 27 | FR-01 to FR-03, expiry kind "until its source changes" |
| A14 | An agent may fetch evidence; it may not author the tier. No arithmetic on ordinal levels | TaskSpec 31, 17 | Agents write `verdict` and `claim`, never `evidence` status or labels |
| A15 | "Deterministic" has one meaning: control reproducible from recorded input, state and rule version. Never "true" | `V3.C03`, synthesis 3.1 | NFR-01, NFR-02, NFR-14. Truth is explicitly not promised |
| A16 | A signal is not proof of a problem | `V1.C14` | An alert is an event. It puts facts in doubt; it does not replace them |

### 1.2 Left out, and why

| Left out | Why |
|---|---|
| Volume II methods (contradiction-driven invention, concept expansion, design-space grids, value of information) | Names only, no mechanism (issue 09 is open) |
| The source's ~48 entity types, 12-state assumption lifecycle, seven sufficiency states, six maturity states | DPSE's own research says ~70 percent collapse. Unused states cannot be checked |
| Evidence-quality vectors and any graded confidence | Needs a person to weigh. Fails A8. Replaced by: source, age, view completeness, doubt |
| Computed "acceptable sets" over conflicting arguments | One `contradicts` edge plus a fixed authority table is enough here |
| The fixed-vocabulary sentence forms | That is TaskSpec's job for task contracts, not for stored records |
| "Examples must span two kinds of work, first one not software" | This problem is one kind of work (IT and security operations). The rule would force fake examples |
| The full parent-TaskSpec handoff record | Only its open-items shape is needed before research. The rest applies when work is dispatched |
| Cross-problem ranking | TaskSpec owns it |

### 1.3 Where DPSE is too unfinished to lean on

- **No type table.** Issue 08 (minimal ontology) is open. `data-register.md` is therefore mine, not DPSE's.
- **The chapter this needs most is unwritten.** `V1.C07` (identity, time, revision, justification,
  invalidation) is `planned`, no text.
- **The chapters that describe this very system were parked.** Integration, events, ownership,
  identity and audit (the former Volume V, `V6.C05`, `V6.C08`) are out of DPSE's scope.
  DPSE gives a method here and no content.
- **No readiness checker exists**, and research 02 found no prior art for one (issue 10 open).
- **The series' first checker (the requirement-id script) is not written.** No chapter is `reviewed`.
- **The agreement pilot is not a verdict.** 12 hand-written requests, none from real tickets;
  cross-model agreement 0.81 to 0.92.
- **Research 04 argues against a heavy layer.** Two of seven failed runs were formulation failures;
  a thin check earned its cost, a heavy one did not. The 36 types in the register cut against that.
  Section 8, OI-01 asks you to pick a smaller first slice.

---

## 2. The problem, with no solution in it

### 2.1 Who has it

- **The operator**: one person who, on 2026-12-22, takes over about ten helpdesk teams from two
  departing engineers and pushes the work to many AI agents. `[file]`
- **The agents**: start with no memory, get access per task or sprint, and read text
  (tickets, mail, alerts) that other people wrote.
- **The CEO**: receives a daily update and makes the gated decisions. A wrong statement in the
  update becomes a wrong decision.
- **Staff and candidates**: their accounts, devices and mail appear in the records.

Size today: 341 open tickets in the export (DevOps 143, Vendors 70, Infrastructure 58, GRC 14,
Data Protection 14, Identity & Access 10, IT Support 9, IT Assets 7, ERP 6, Endpoints 6, other 4).
22 helpdesk teams, 599 tickets visible to this account, 1,242 Wiki pages. `[ticket]` `[erp]`
At least 28 outside systems hold part of the truth, 20 of them unreadable today. `[file]`

### 2.2 What goes wrong today (real cases)

| # | Case | What it shows | Source |
|---|---|---|---|
| P1 | A handover note said the security pipeline "produced nothing since 4 Nov", six incident records were "missing" and there were "zero open incidents". All wrong. The records exist; the reading account lacks the role, and the count is filtered by permission | **A partial view was recorded as a fact about the world** | `[file]` sync code map, claims 1 to 5 |
| P2 | The same wrong note produced a task: "open a ticket for incident #4032". The incident and its ticket already existed | **A wrong statement turned into work** | `[file]` task list vs code map claim 2 |
| P3 | A table loaded once in August was read in December as live: app credentials shown as "expired", a sync called "frozen". No sync ever existed; one "expired" secret sits beside a newer valid one | **An old copy carried no age, so it was read as current** | `[file]` identity digest vs code map claims 7, 20 |
| P4 | One app can still read every file store although its ticket says the permission was removed. Separately, tickets were reopened on 16 Dec for lack of a proof note | **A closed ticket was taken as proof the world changed** | `[file]` daily update, task list |
| P5 | Four mail-inspection policies were created in October with no ticket; one has been live in production since. The follow-up project "began from the premise that nothing existed". A hand-set disk limit stayed invisible for three weeks | **Real state had no record, so absence of a record was read as absence of the thing** | `[ticket]` HD-nnnn, HD-nnnn |
| P6 | Connectors show "Healthy" while a log table has sent nothing since 26 Oct. A placeholder row reads "Disconnected" forever whatever flows. Rule counters read 0 for rules that fired | **A status field was trusted although nothing feeds it** | `[file]` security digest 3, 4; code map 9, 16 |
| P7 | A release job dropped fixes with no error. A catch-up job was dead for days behind a stuck run. A kill switch could not fire because its identity had no permission. An audit pipeline wrote zero rows | **Silence was read as "fine"** | `[ticket]` HD-nnnn, 8057, 9196, 9814 |
| P8 | A licence expiry is recorded as 31 Jan (placeholder) and as 7 Jan (a person's check). A ticket says two admin roles were "granted, not activated"; the audit log shows no grant | **Two sources disagree and nothing says which one has authority** | `[file]` assets digest 4; PIM note |
| P9 | 17 role eligibilities end on one day in January. An app secret expires in four days. An access review is 107 days overdue. A reply deadline falls tomorrow | **Time-boxed facts end with nobody watching** | `[file]` PIM note, digests; `[ticket]` HD-nnnn |
| P10 | "Turn the flag on only after the notice is sent, otherwise it is a privacy breach." "Assign the new policy first, exclude second." "Rotate only after the server was off for a week." | **Order and approval gates live in prose** | `[ticket]` HD-nnnn, 8132, 7769 |
| P11 | Most risk tickets say "evidence kept out of the ERP on purpose; see the repo report". Each mirrors a project task: "keep updates on both in step" | **Evidence, ticket and task live in three places with three sensitivities** | `[ticket]` HD-nnnn and 30 similar |
| P12 | Sign-in logs last 30 days at the source, the mail audit log about 180, and there is no export. A departing-employee review looks back 6 to 12 months | **Evidence disappears before the question is asked** | `[ticket]` HD-nnnn; `[web]` |
| P13 | 70 percent of 1,127 alerts in 30 days are one noise family. 178 auto-made "problems" have garbled titles | **Volume hides the few items that matter** | `[file]` security digest 2, 8 |
| P14 | Alert mail, ticket routing and key-expiry notices are hard-coded to the two people who are leaving | **A fact about people ("who gets told") is buried in about 20 code files** | `[file]` code map question 6 |

### 2.3 The one-sentence problem

> Anyone who acts on, or reports, a statement about a system, a person or a piece of work
> cannot tell where it came from, how old it is, whether the reader could see everything,
> and whether something arrived since that makes it wrong.

Root causes, stated without a solution `[inferred]`:

1. A statement and its **viewpoint** (who read it, with what rights) are stored apart or not at all.
2. A statement and its **age** are stored apart or not at all.
3. A person's or model's **assertion** and a **reading of the source** look the same on the page.
4. Nothing connects **a new event** to **the statements it undermines**.
5. Nothing ends a statement when its **own end date** passes.
6. **Who has authority** for each kind of statement is not written down.
7. One person cannot hold this for 341 tickets and about 28 systems in their head.

### 2.4 Outcome wanted

Observable conditions, not interventions (A1):

- O1. Every statement an agent or the operator uses comes with its source, the time it was read,
  whether the view was complete, and one of four statuses: current, not checked recently, in doubt,
  no longer true.
- O2. No change to a real system is made on a statement that is not current and re-read just before.
- O3. No update to the CEO states something as current that is in doubt or unchecked.
- O4. A new alert or change event reaches every statement it undermines before that statement is used again.
- O5. A time-boxed fact shows up before it ends.
- O6. An agent never receives a record its grant does not cover, and cannot learn that it exists. Exception (D1): it learns that a hidden record puts a fact it uses in doubt.
- O7. The same stored records and the same clock always give the same statuses.
- O8. The operator sees a bounded list, not the stream.

### 2.5 How we would know it holds

| Outcome | Test | Pass |
|---|---|---|
| O1 | 20 real ticket questions with known answers, asked on a frozen snapshot | 20 of 20 answers carry all four items |
| O1, P1 | Replay the incident-count case with the limited account | Stored as "visible count, view not complete", never as a total |
| O2 | Ask for a change that cites a fact made stale on purpose | Refused |
| O3 | Build a report while one cited fact is in doubt | The fact is marked in the report, or the report is refused |
| O4 | Insert a test alert on an entity an agent is working on | The fact flips before the agent's next read; the agent is stopped |
| O5 | Load one record ending in 6 days, warning window 7 days | It is on the due list |
| O6 | Search as a low-grant agent over a store holding 3 restricted records | Zero returned; the answer is byte-identical to a store without them |
| O7 | Rebuild all statuses twice from the same records and clock | Identical |
| O8 | Count the daily list | At or under the agreed cap (OI-02) |

---

## 3. The questions the work really asks

Freshness classes: `live` read at the source at the moment of use · `1h` · `24h` ·
`as-of` a past point in time, exact for that time, age does not matter.

Certainty classes:
`authority` the value is read from the system that owns it, with a complete view ·
`evidence` derived by a fixed rule from readings, none in doubt ·
`absence` the answer "none" is allowed only from a complete view ·
`claim-ok` an unchecked statement is acceptable if it is labelled as one.

For a **change**, freshness is always `live`, whatever the table says. The table gives the
level needed to **report or plan**.

### A. Identity and access now

| # | Question | Real ticket kinds | Fresh | Certain |
|---|---|---|---|---|
| Q1 | Who holds which privileged roles, and is each permanent or time-limited? | HD-nnnn, 9594; role digest | 24h | authority |
| Q2 | Which access of mine is eligible or active, and when does each end? | HD-nnnn, 9594, 7480 | live | authority |
| Q3 | Does app X still hold permission P? | HD-nnnn; the "removed" permission in P4 | live | authority |
| Q4 | Which accounts, seats and licences of a leaver still exist? | 38 open offboarding lists; HD-nnnn | 24h | authority + absence |
| Q5 | Which apps, groups and resources have no owner? | HD-nnnn, 6421, 8146 | 24h | absence |
| Q6 | Who can read record type T in system S, me and my agents included? | HD-nnnn; P1 | live | authority |

### B. Devices, weaknesses and configuration

| # | Question | Real ticket kinds | Fresh | Certain |
|---|---|---|---|---|
| Q7 | Which devices are non-compliant or exposed to weakness C? | HD-nnnn, 6262, 6446, 6422 | 24h | authority |
| Q8 | Is the live configuration what the repo or document says? | HD-nnnn, 6450, 7262, 9603 | live | authority, two sources compared |
| Q9 | Is setting F on or off now? | HD-nnnn; the disabled admin sign-in rule | live | authority |
| Q10 | What was created or changed with no ticket? | HD-nnnn; HD-nnnn (530 overrides) | 24h | evidence |

### C. Deadlines

| # | Question | Real ticket kinds | Fresh | Certain |
|---|---|---|---|---|
| Q11 | What ends or falls due in the next N days: credentials, eligibilities, licences, domains, reviews, reply deadlines? | HD-nnnn, 9695; P9 | 24h (1h for reply deadlines) | authority |
| Q12 | Which of two recorded dates is right? | the firewall licence in P8 | live | authority |

### D. Are the feeds and controls really working

| # | Question | Real ticket kinds | Fresh | Certain |
|---|---|---|---|---|
| Q13 | Is feed F delivering rows, and when was the last one? | HD-nnnn, 8560; P6 | 1h | authority (newest row time, not a health field) |
| Q14 | Would safety control C fire if needed? | HD-nnnn, 9074, 6434; the monitoring alert path | 24h, plus one test event | evidence |
| Q15 | Did scheduled job J run and end well last time? | HD-nnnn, 8793 | 1h | authority |
| Q16 | Is this silence real, or is my view partial? | P1; HD-nnnn | live | absence |

### E. Is a claim true

| # | Question | Real ticket kinds | Fresh | Certain |
|---|---|---|---|---|
| Q17 | Is what ticket T says was done true now? | HD-nnnn, 9809; P4 | live | authority |
| Q18 | What evidence supports this claim, and how old is it? | "proof note before resolving" duty | as-of | evidence |
| Q19 | Was this handover statement right? | 21 claims judged in the code map | live | authority |
| Q20 | Which claims are still unchecked? | all tickets with "VERIFIED LIVE" lines | 24h | evidence |

### F. History

| # | Question | Real ticket kinds | Fresh | Certain |
|---|---|---|---|---|
| Q21 | What changed on entity E between two times, and who did it? | HD-nnnn, 9601, 6937 | as-of | authority (audit record) |
| Q22 | What did we know, and tell the CEO, about X on date D? | daily updates | as-of | evidence |
| Q23 | What happened in incident I, in order? | HD-nnnn, 9700, 9701 | as-of | evidence |
| Q24 | Does evidence for period P still exist at the source? | HD-nnnn; P12 | 24h | authority |

### G. Authority, rules and gates

| # | Question | Real ticket kinds | Fresh | Certain |
|---|---|---|---|---|
| Q25 | Who decided X, when, and is it still in force? | HD-nnnn, 6546; an accepted risk with a review date | as-of + 24h | authority (the recorded decision) |
| Q26 | Is action A allowed now: approval present, earlier steps done? | HD-nnnn, 8132, 7769, 7498 | live | authority |
| Q27 | Which decisions wait on whom, since when? | HD-nnnn, 9612, 9792, 7494 | 24h | evidence |
| Q28 | Which rule or policy applies here, and is it in force or a draft? | HD-nnnn (34 of 35 policies are drafts) | 24h | authority |

### H. The work itself

| # | Question | Real ticket kinds | Fresh | Certain |
|---|---|---|---|---|
| Q29 | What is blocked by what? | HD-nnnn, 7554 ("Depends on") | 24h | evidence |
| Q30 | Are a ticket and its mirrored task in step? | every "Mirrors project task" ticket | 1h | authority, both sides |
| Q31 | Is there already a ticket or incident for this? | P2 | live | absence |
| Q32 | Which tickets concern the same entity or cause? | HD-nnnn, 9700, 9701; HD-nnnn, 9074 | 24h | claim-ok (shown as a suggestion) |
| Q33 | Who is told or assigned by the routing in force? | P14 | 24h | authority |

### I. Agents and the operator

| # | Question | Real ticket kinds | Fresh | Certain |
|---|---|---|---|---|
| Q34 | What did agent run R read and change, under which grant? | plan; the outage in HD-nnnn | as-of | authority (local record) |
| Q35 | What may this agent see and do for this task now? | plan | live | authority |
| Q36 | What must reach me today, as one bounded list? | new daily and weekly duties | 1h | evidence |
| Q37 | Which standing instruction of mine applies here, and is it still in force? | "no credential rotation without approval"; "no ERP writes during handover" | live | authority (the operator) |

Observation `[ticket]`: of 55 tickets read, most name their subjects by exact id
(ticket, task, policy, incident, app or resource id). Questions can therefore be keyed on ids
first. This is assumption AS-05.

---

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

### Wishes dropped to rationale (no check could be written)

| Wish, in the user's words | Why it is not a requirement | What stands in for it |
|---|---|---|
| "makes connections that I couldn't" | No oracle says which connection is right | Q32 as labelled suggestions; measure the share you accept |
| "understands what I don't" | Not observable | None |
| "accurately relevant knowledge" | "Relevant" needs a person | The 20-question set: count wrong, stale and missed answers |
| "always truthful" | No system can check truth beyond its sources | O1: source, age, view, doubt on every statement |

---

## 7. Assumptions, constraints, out of scope

### 7.1 Assumptions, each with what would prove it wrong

| Id | Assumption | Proved wrong by |
|---|---|---|
| AS-01 | Each authority system exposes a change time or change feed per record | one mirrored type with no change time and no feed (candidate: firewall and switch configuration) |
| AS-02 | Whether a reading account sees everything can be tested | no known-existing id is available to probe a given type |
| AS-03 | State records number in the tens of thousands, not millions | measured row counts (OI-07) |
| AS-04 | A day-old value is acceptable for reporting on entity state | one ticket where a day-old value caused a wrong report |
| AS-05 | Ticket claims can be tied to entities by exact id | fewer than 80 percent of claims in a 40-ticket sample carry a resolvable id |
| AS-06 | One operator writes; no second system writes the same records | another person's agents, or ERP jobs, writing into the same store |
| AS-07 | The operator's PC may hold copies of security and personal records | a company policy or the CEO saying no (OI-04) |
| AS-08 | Every source time can be converted to one zone | a record with no zone (tickets mix IST and UTC `[ticket]` HD-nnnn, 9700) |
| AS-09 | The ERP stays the system of record for tickets and tasks | a decision to move tracking elsewhere |
| AS-10 | A model can pull claims out of real tickets the same way on a second run and on a second model | agreement under 0.8 on 40 real tickets (OI-09) |

### 7.2 Constraints `[file]` unless marked

- One person operates it. Nothing is built or installed until the user says start.
- Claude may read company data as it does today. "Ship it" covers merge and release.
- HR, payroll and personal employee records are never read.
- ERP is read-only during the handover unless asked. Sensitive findings stay out of ERP tickets.
- No credential is rotated without approval. Detection-rule changes and alerts that reach the CEO need the CEO.
- Version 1 keeps its records on the operator's PC. Tenant-side logging would be visible to others.
- A role activated in the directory applies to the whole account, not to one agent.
- Connectors hosted elsewhere, and agents started outside the controlled path, are not covered.
- Claude's weekly limit is scarce. A local model's output never acts unchecked.
- `MUST` and `MUST NOT` only. No arithmetic on ordinal levels, so no blended confidence score.

### 7.3 Out of scope

- Choosing a store, a sandbox, a gateway or any product.
- Building or installing anything.
- HR, payroll, finance and the recruiting product's own data.
- Ranking which ticket to do first (TaskSpec owns priority).
- How a record is captured from each source (the adapters).
- Guaranteeing that a statement is true.
- Other operators, other teams' agents, tenant-wide logging.
- Replacing the ERP's own sync jobs.

---

## 8. Open items that block the next step

Shape from DPSE `HANDOFF.md`: kind is `gap`, `question` or `assumption`; state is `open`,
`resolved` or `accepted`. Research does not start while any is `open`.

| Id | Kind | Item | Who settles it | State |
|---|---|---|---|---|
| OI-01 | question | Which record types are in the first slice? Recommended: the 15 marked in `data-register.md` section 2 | user | open |
| OI-02 | question | The numbers: freshness windows (1 h, 24 h), warning window (7 d), daily list cap N, the two speed limits | user | open |
| OI-03 | gap | `person` needs employment status and last working day. Both come from an HR record that must not be read | user | open |
| OI-04 | gap | May copies of sign-in, access and personal records sit on the PC, and for how long? The access and acceptable-use policies are unapproved drafts `[file]`. A 180-day log rule exists in Indian guidance `[web]`; whether it bears on this store is unchecked | user, then CEO | open |
| OI-05 | assumption | View completeness can be tested per source. Falsifier: for a type, `get` on a known-existing id returns "no permission" while `count` returns a number | measured in research | open |
| OI-06 | question | What counts as a recorded decision: only the ticket's approval fields, or also a quoted message? | user | open |
| OI-07 | gap | Daily row counts and source retention for sign-in, access, web and terminal logs are unknown. Copy-or-reference cannot be decided without them | measured in research | open |
| OI-08 | question | Who may accept an agent's verdict as settled, and who may retract a record? | user | open |
| OI-09 | assumption | Claim extraction is reproducible on real tickets. Falsifier: agreement under 0.8 on 40 real tickets, two runs, two models | measured in research | open |
| OI-10 | gap | The security incident records are unreadable with this account (role `Security Manager` missing `[file]`). Group D and E questions on incidents cannot be answered or tested | CEO grants, or accepted | open |

---

## 9. Two maps, kept apart

### 9.1 Problem space: what varies

| Dimension | Range seen in the real work |
|---|---|
| Who owns the truth | at least 28 systems; 20 unreadable today `[file]` |
| How fast it changes | seconds (alert, sign-in) to years (domain expiry 2029) |
| How complete the reader's view is | full; filtered by role; one-off load; no access |
| How long the source keeps it | 30 days, about 90, about 180, forever `[file]` `[web]` |
| Sensitivity | internal; security; personal; restricted; secret |
| Volume | 23 policies to 24,241 usage rows in the ERP; log tables unknown |
| Kind of time | when it happened; when it holds; when we learned it; when it ends |
| Who may decide | operator; CEO; a system's own rule |
| Who acts, and can it be undone | read; reversible change; one-way change |
| Ticket kind | verify a claim; decide; owner step; fix; audit finding; bug report; umbrella |
| Coupling | ticket and task mirror; "depends on"; many tickets on one entity |
| Hostile input | ticket, mail and alert text written by others |

### 9.2 Solution space: families, no pick

| Choice | Families |
|---|---|
| Where truth is held | read the source every time, hold nothing · a copy with an age limit · an append-only event record with rebuilt views · a store of facts with two time axes · versioned files · the ERP's existing sync tables extended |
| How doubt spreads | age limits only · a walk over stored dependencies · events matched to facts by key · change feeds from sources · full compare on a schedule |
| How records are typed | a closed register with one adapter per source · loose notes with tags · an outside event schema adopted whole · a mix |
| Bulk logs | copied in full · copied only where cited as evidence · never copied, queried in place |
| How knowledge is found | exact id and links · keywords · meaning-based search · a pack built ahead per task · a live query at ask time |
| How access is limited | labels filtered before search · one store per label · a per-task extract · asking the source as the actor |
| Where a model sits | nowhere · extraction only · extraction and linking · verdicts as well |
| How it is kept honest | rebuild and compare · sampled compare against live · planted test events · chained hashes |
| Where it runs | the operator's PC · the tenant · inside the ERP |

Proposed solutions already on the table, recorded as proposals only (A1):
"a Mind", an MCP gateway, a sandbox tool, a fact store kept as Markdown in git,
a bi-temporal graph. None is a requirement. Each is to be tested against sections 5 and 6.
