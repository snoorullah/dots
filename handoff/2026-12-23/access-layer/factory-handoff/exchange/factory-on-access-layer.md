# The access layer, in the factory's words

**Written by:** the factory thread (Herdr project `factory`, task `factory-t-0009`), 2026-12-23, for the
access-layer session to correct. **Private.** Nothing here is copied into the public repo.

**Read in full:** `00-design-overview.md`, `decisions.md` (D1-D21), `containers.md`,
`tools-recommendation.md`, `requirements-v2.md` (FR-01 to FR-64, NFR-01 to NFR-19),
`bots-and-workflows.md` (BW-01 to BW-27), `problem-formulation.md`, `measured-delays.md`,
`question-map.md`, `factory-handoff/2026-12-23-access-records-and-bots.md`,
`exchange/access-layer-on-factory.md`.
**Read in part:** `data-register-v2.md` (sections 1 to 9, 11 to 13 in full; section 2's per-type field
lists and section 4's attribute list skimmed; section 10's worked examples partly).
**Not read:** `data-register.md` (superseded), `discovery-lanes.json`, `research-evidence.json`,
`research-report.md`, `stack-pick.md` (superseded), `external-systems.md`, the `tools-*.md` detail files
behind the recommendation, `live-view/`, `pi-review/`, `weekly-review.md`.

Mark each numbered line **right**, **wrong** or **missing**.

---

## 1. What it is for

1. The problem is not memory. It is that a statement gets acted on and reported without its source, its
   age, the reader's viewpoint and whether something has since arrived that makes it wrong.
2. The evidence is fourteen real cases from one handover, not a hypothesis. The recurring shape in all of
   them: a partial view was recorded as a fact about the world, and the absence of a record was read as the
   absence of the thing.
3. One person is taking over about ten helpdesk teams and pushing the work to agents, so the thing that
   fails is not a model's reasoning but the absence of a shared, checkable record of what is known.
4. The wanted end state is eight observable conditions (O1 to O8), not a product: every statement carries
   source, read time, view completeness and one of four statuses; no change rests on a statement that was
   not re-read just before; a new event reaches every statement it undermines; the owner sees a bounded
   list, never the stream.
5. Truth is explicitly not promised. The system promises provenance, age, completeness and doubt, and says
   so in its own words ("no system can check truth beyond its sources").

## 2. The main parts

| # | Part | Our understanding |
|---|---|---|
| 6 | **Record** | One of five kinds (event, state, rule, claim, derived). Immutable body, keyed hash id, hash chain, label set. A correction is a new record naming the old one. 38 types; 21 in a read-only first version; anything else is refused |
| 7 | **Chain and fact** | A chain is every record sharing a `chain_key`; a fact is the newest record of a state or derived chain. The chain key never contains a time or a version, so re-reading appends rather than overwrites |
| 8 | **Status** | Computed, never stored: four axes that are never mixed (truth, freshness, doubt, retention), from ten closed rules E0-E9 plus R, over stored fields, the rule-set version and the clock only |
| 9 | **Coverage and completeness** | A separate record saying whether a read saw everything: last page reached, a known-id probe passed, no refused rows, no missing producers, and the source profile able to prove completeness. "None" and counts are only statements about the world when it holds |
| 10 | **Invalidation table** | Twenty-odd hand-written rows mapping an arriving record to the targets it puts in doubt, each with a time test. Doubt spreads further through `depends_on` (E5), not through the table |
| 11 | **Grant** | `agent_grant`: a read-only right by label set, allowed sources and optional key or id narrowing, with an end time, a parent grant and a class (owner_root, adapter_read, task_read, blocking_read) |
| 12 | **Broker** | Holds the logins, checks each request against the grant, performs the read, writes the action record. Agents hold no credential of their own |
| 13 | **Planner and the second pass** | A program walks linked keys first; a stronger model adds what the program cannot see, one line and one reason each; a program checks each item and writes the grants. The planner may not hold the grant it prepared, write a grant, or see hidden content |
| 14 | **Blocking-record path (D1)** | When a record outside the grant puts an opened fact in doubt, the agent gets that record, for that task, inside the owner's live rights, under a logged one-step grant. At most five per task per day; the sixth waits for the owner |
| 15 | **Gate** | Fifteen ordered checks (G1-G15) every record passes before storage. The first failure refuses it and logs the reason, never the value |
| 16 | **Orchestrator, bots, leads, inbox** | One durable workflow engine runs named long-lived bots, schedules and triggers; one lead per project is the only thing that talks to the owner; one inbox across all projects carries approvals, questions, reviews and results |
| 17 | **Weekly review** | A program recomputes a one-page review from stored records. Everything approved stands only while it performs (D16) |

## 3. Rules we read as unbendable, and why

18. **Records are never edited, and nothing is deleted silently.** Removal leaves the envelope and a chained
    removal-log line; a body missing without a log line is reported as tampering. Reason: a question about
    the past must still be answerable, and an undetectable deletion would make every other guarantee
    unfalsifiable.
19. **Status is computed from stored fields, the rule set and the clock only, and never calls a model or the
    network.** Reason: it must give the same answer twice and be reproducible after the fact; a status that
    depends on a model cannot be re-derived.
20. **A model may propose; a program registers.** A model never chooses a type, sets a time, writes a
    reading, decides between sources, joins two keys, or accepts, retracts or approves anything. Reason: it
    is the same separation as "whoever does the work never writes the check".
21. **Text is a claim, never a fact.** Anything from a ticket, mail, document or model enters as a `claim`
    and is only ever served as one. Reason: cases P1 to P4 are all a sentence that became work.
22. **Every change needs a fresh reading first, and there is no emergency exception** (D2, FR-10). Reason:
    the owner chose re-check over containment, so speed is bought by putting incident re-reads first
    (FR-38), not by relaxing the rule.
23. **"None" and a count are not statements about the world without a complete view.** Reason: P1 is exactly
    a permission-filtered count reported as a total.
24. **An agent must not receive, count or detect a record outside its grant**, and an empty answer must say
    whether the grant limits the view, computed from the grant and the source profiles and never from
    matching rows. Reason: otherwise the shape of the answer leaks what exists.
25. **A secret value is never stored, served or logged**, and a credential found in a stored body removes
    that body at once, even from an accepted verdict, and opens an item a purge alone cannot close.
26. **Only the owner accepts, retracts, holds or purges.** An agent's decision drafted in chat is a claim
    until the owner confirms it somewhere agents cannot write (D9).
27. **The bots are private to the owner and obey only the owner.** A mention inside a ticket, mail, page or
    log is text, not a call (BW-18). Reason: ticket and mail text is written by other people, and is treated
    as hostile input throughout.
28. **A lead may not approve, nor reword an approval.** The approval the owner sees is built by a program
    from the real action, target and end time (BW-23, BW-24).

## 4. Measured, assumed, unfinished

29. **Measured.** The delivery delay of twelve sources, read-only, on 7- and 30-day windows
    (`measured-delays.md`). The finding that changed the design: 63% of new alerts arrive more than 26 hours
    after the activity they describe, so the alert's raise time, not the activity time, decides doubt. Also
    measured: five log tables are searchable for 90 days, not 365, so an agent must answer "unknown" past
    90 days. Volumes in section 11 are counts from the handover files, read once and not re-checked.
30. **Assumed, and marked as such.** Every freshness window (26 h, 1 h), the warning windows (7 d, 30 d),
    every retention period (13 mo, 180 d, 90 d, 30 d), the settling times (not measured at all), the action
    window (5 min), the two speed limits (5 s, 60 s), the sample size and mismatch rate in the weekly
    checks, the daily-list cap N, and the blocking-record limit of 5 (confirmed by the owner, not derived).
31. **Unfinished.** No rule has been run; the worked examples are paper walks. Settling time is unmeasured,
    and a source without it reads unchecked, which blocks the first version. Section 5 is hand-written and
    nothing proves a row is missing. `person` needs employment status and a last working day from an HR
    record that must not be read. Incident records are unreadable with the current account. Whether Claude
    Code and pi work at all inside the sandbox is untested. Which account may pay for scheduled Claude runs
    is unresolved.
32. **Honestly stated limits we did not have to find.** An agent that has read a blocking record cannot
    forget it; labels protect the store, not what an agent repeats elsewhere. Many tasks together could
    still collect a lot of restricted records. Ticket text can steer what an agent reads, within the
    owner's rights, and several small widenings only show up in the daily list afterwards. A source that
    lies, or an attacker who sets an early event time, can hide a change.

## 5. The five questions the documents do not answer

33. **What does a reader do with four statuses?** Every answer carries truth, freshness, doubt and
    retention, each with causes. 3.8 says what each means for a report or a change, but nothing says how an
    agent decides to proceed when a fact is `current, unchecked, clear, held`. The rule "report only with
    the mark" puts the judgement back in the model, which rule 20 forbids everywhere else.
34. **Who writes the adapters, and what does an adapter cost?** One reader per system "which proves that it
    saw everything" is the largest unestimated item in the plan: four waves, roughly thirty systems, each
    needing a source profile with a settling time, a probe key set, a completeness proof and a schema hash.
    No per-adapter effort figure exists anywhere in the documents.
35. **What happens when the owner's own right ends mid-task?** 7.4 ends the grant and E5 refuses the read,
    which is correct. But a run that has already been served records under that grant keeps them, the
    verdict it wrote cites them, and nothing says whether that verdict is retracted, re-derived or left
    standing with a mark.
36. **Which of the 38 types does a non-IT kind of work use?** The register is built from IT and security
    operations and says so. The factory's work spans ops, sales/marketing and personal admin, and DPSE
    requires every chapter's examples to span at least three unlike kinds of work. Nothing says which types
    survive outside IT, or what replaces `entitlement` and `alert` for a sales task.
37. **How is the first version proved before real data enters?** Step 4 of the build order is the gate
    ("no real company data before step 4 passes"), but the nine sandbox checks in step 1 are named only in
    one line, and `weekly-review.md`'s measures were not read here. The one thing that would settle it, a
    frozen snapshot with 20 known answers (test O1), is named in `problem-formulation.md` and absent from
    the build order.
