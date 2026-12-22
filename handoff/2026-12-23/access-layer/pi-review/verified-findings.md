# Verified findings on the draft register

136 findings checked against the full register: 23 real, 49 partly real, 11 real but already repaired by `research-report.md`, 53 false. Reasons: `verdicts.json`. "Report" means `research-report.md`. An asterisk marks findings it already repairs.

## Real problems, in priority order

**1. New events often cannot find the records they should put in doubt.**
- Example: an agent changes a server. The action record does not store which object it changed, so the server's old reading stays "current".
- Repair: give each invalidation row its own match field and status. Match retractions, removals and ended rights on `depends_on`, failed feeds on source, bad runs on run. Add `objects_written` to `agent_action`, and `job_key` and `result` to `run`. List the entity keys each type must carry. Unmatched events open an item.
- Findings: field-auditor-gate-03, -05, -06; simulator-one-02; invalidation-breaker-03, -04, -07, -09, -10. In report: partly.

**2. Replacing a record is badly defined, and an unchanged re-read damages what rests on it.**
- Example: a person accepts a verdict citing tonight's reading. Tomorrow's identical reading replaces it, so the verdict falls into doubt. (My own finding; no reviewer reported it.)
- Repair: store a `chain_key` without time or version, and one order field per type (`recorded_at` for internal records). A dependency still holds if the newest reading in its chain has the same value and is usable. Define which fields the content hash covers: include the read time for readings, exclude delivery time for events.
- Findings: field-auditor-expiry-04; simulator-one-01, -08; events-reconciler-07; claims-reconciler-01. In report: no.

**3. The operator's acts cannot be stored properly.**
- Example: you accept a doubtful fact. The next status calculation doubts it again, because the decision cannot name the fact or the event.
- Repair: add `kind` (answer, accept, retract, hold, release), `target_ids` and `cause_ids` to `decision`. The doubt rule skips accepted causes, for reports only. Replace `used_by` and `accepted_by`, which are filled in later although records never change, with `approval_id` on `agent_action` and the accept decision.
- Findings: invalidation-breaker-02; field-auditor-expiry-02, -03; field-auditor-gate-09; expiry-breaker-08; retention-critic-02; consistency-auditor-12. In report: only that acceptance names exact events.

**4. "None found" and "gone" can be concluded wrongly.**
- Example: a sign-in row arrives two days late. The earlier verdict "no sign-ins" stays settled.
- Repair: store the keys seen in each full read. Store the time window and event class on `evidence`. Add a row: a late event inside that window reopens the verdict. A refused record or a missing check makes the read incomplete. Apply the complete-view test to every count.
- Findings: field-auditor-expiry-01; simulator-one-05; claims-reconciler-03; events-reconciler-01, -04*, -05*, -09; consistency-auditor-07, -11, -14; type-critic-04. In report: mostly. Missing: keys seen, refused records, late rows.

**5. The doubt rule compares the wrong times.**
- Example: a read runs from 10:00 to 10:02 and the setting changes at 10:01. The old value counts as newer than the change.
- Repair: store `read_started_at`. Doubt a reading if it started before the event's activity time plus the source's settling time. If activity time is unknown, use the observed time.
- Findings: invalidation-breaker-01, -05*; simulator-one-04*. In report: mostly. Missing: read start time.

**6. A one-off reading never goes stale.**
- Example: a 128-day-old count still supports a "fresh" fact.
- Repair: store `attribute` and `max_age` on `evidence`, and apply the normal age rule.
- Findings: field-auditor-expiry-08. In report: no; see conflict 3.

**7. Deletion has unclear start points and can claim success too early.**
- Example: the removal job fails, yet the record reads "deleted" because the clock passed. The last reading of a vanished account is never deleted.
- Repair: name one start time per type. Cover ended records as well as replaced ones. Use "due for deletion" until the tombstone exists. Delete raw copies with their parsed records. List cited rows on `evidence`.
- Findings: field-auditor-expiry-06, -10; simulator-one-10; simulator-two-03; type-critic-02; retention-critic-03, -04, -05*, -06. In report: only unscheduled removal.

**8. Names can join two things, split one, or be dropped.**
- Example: the gate drops unknown keys, so an alert about a brand-new app loses its app key.
- Repair: use the report's key rule (issuer, reuse class, holder period, dated alias). Let adapters create their own source's keys; keep unresolved keys visible. Give documents a "gone at source" rule.
- Findings: identity-critic-01*, -02*, -03, -04*, -05*, -06*, -07, -08, -09, -10; expiry-breaker-06; claims-reconciler-07; type-critic-07. In report: mostly. Missing: adapter-created keys, moved documents.

**9. There is no closed list of attributes.**
- Example: "backup exists" is an English phrase, so a program cannot match it.
- Repair: list every attribute with its authority, age limit and invalidating events. Store the attribute name on every state and derived fact.
- Findings: simulator-one-06; invalidation-breaker-08; field-auditor-expiry-09; field-auditor-gate-04, -08. In report: no.

**10. Checks and re-reads have no order, schedule or failure action.**
- Example: one alert puts many re-reads ahead of an access check.
- Repair: one re-read per source or key per cycle, access first; one notice per run per key. Schedule every check, with a limit and an action. Replaced records leave the due list. Every open item needs a closing condition.
- Findings: operator-advocate-01, -04, -05, -07, -08, -10. In report: only repeat alerts.

**11. Small corrections.**
- Add an optional run id; use `ends_at` everywhere; define "change notice"; allow "last working day" as an end field and "time unknown" on events; refuse model-proposed `restricted` or `secret` labels; open an item when a secret is refused; flag verdicts citing no reading; link shell logs to actions; record the rule version served; close the alert source-status list; key server logs that lack request ids.
- Findings: field-auditor-expiry-05, -11, -12; field-auditor-gate-02; simulator-one-07*; events-reconciler-06, -08, -10; claims-reconciler-10; type-critic-03, -10; attacker-02, -08; consistency-auditor-05.

## Conflicts with the research report

1. **One ending rule per type.** Under the report's table approvals never end, permanent rights can only end on a date they lack, and new decisions no longer replace old ones. `FR-07` does not ask for one rule. Keep the register's lists.
2. **Equal source revisions become "ambiguous".** An unchanged re-read could then never confirm a value, against the report's own alert step 9. Same revision and content should count as confirmation.
3. **Evidence has no age limit** in the report's table.
4. **Retention.** The report drops "replaced readings only" and deletes accepted verdicts after 13 months; the register keeps them.
5. **One status order** would hide the four separate statuses. Use it only within the truth status.
6. **Silent feed.** The report says "unknown"; `FR-12` says "unchecked".
7. **Dependencies.** The report says both "any" doubtful input and "every" support set. Use "any".
8. **First slice.** Both omit `run`, `agent_grant`, `decision` and `system_rule`, which the slice's rules use.

## Decisions only the owner can make

1. Are accepted verdicts kept for ever or for 13 months?
2. Does a policy past its review date stop applying, or only appear on the due list?
3. Who maintains the alias list for people, accounts and devices?
4. Who may place a hold, and does an urgent removal override it?
5. How old may a one-off reading be and still support a report?
6. What mismatch rate in the sample check makes a source untrusted?
