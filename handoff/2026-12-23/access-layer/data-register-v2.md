# Data register, version 2

Date: 2026-12-22. Status: draft for the owner's approval. Replaces `data-register.md` in full. No store or tool is chosen.
Companion files: `requirements-v2.md` (obligations and checks), `weekly-review.md` (how we check it works), `decisions.md` (D1 to D27; D15 is the approval, D17, D18, D19 and D20 are covered in `bots-and-workflows.md`, D21 and D24 in the container notes beside this file, D22 and D23 in the notes on writes and trust, D25, D26 and D27 in the factory agreement), `question-map.md` (27 ticket questions against this register).

**In short**

1. **38 record types, 21 of them in the first version, which is read-only (D4).** A fixed table picks the type, never a model.
2. **Records never change. Status is computed** on four separate axes: truth, freshness, doubt, retention.
3. **A hidden record that puts a fact in doubt is opened to the agent**, for that task, inside the owner's rights (section 7).
4. **Every change needs a fresh re-check first.** There is no emergency exception.
5. Every unconfirmed number is marked `assumption`. No rule here has been run.

---

## 1. Ground rules

### 1.1 Five kinds of record

| Kind | Means | Can it stop being true? |
|---|---|---|
| **event** | Something happened at a time | No. A newer version of the same event can replace its text |
| **state** | What a thing is, as read from its owner at a time | Yes. Every reading is a new record |
| **rule** | Something that decides or constrains over a period | Yes, when replaced, ended or withdrawn |
| **claim** | Someone or some model said so | The saying is permanent; its support changes |
| **derived** | Computed by a named rule from other records | Yes, whenever an input changes |

A **reading** is any state record, and any `evidence`, `source_check` or `coverage` record.
A **chain** is every record with the same `chain_key`. A **fact** is the newest record of a state or derived chain.

### 1.2 Stored fields, by group

A field marked `?` may be empty. Any other missing field means the record is refused.
In the rules below, a dotted name (group or type, then field) always names a field stored here or in 2.2.

| Group | On which records | Fields |
|---|---|---|
| common | all | `id`, `type`, `schema_version`, `chain_key`, `entity_keys`, `unresolved_keys`?, `source_system`, `source_locator`, `source_pin`, `source_check_id`?, `written_by`, `run_id`?, `grant_id`?, `asserted_by`, `corrects`?, `depends_on`?, `body_commitment`, `prev_hash`, `labels`, `recorded_at`, `time_basis` |
| read | read from a source | `read_started_at`, `observed_at`, `copied_at`?, `source_modified_at`?, `raw_id`? |
| event | events | `occurred_at`? |
| state | states | `valid_from`, `valid_to`? |
| rule | rules | `valid_from`, `valid_to`?, `ends_at`? |
| derived | derived facts | `valid_from`, `valid_to`?, `inputs_from` |

- **`id`** is a keyed hash of type, schema version and body. The key stays with the store. A plain hash would let someone guess a short removed body.
  Every other hash of content that stays after removal, such as `source_pin` of a local record, is keyed the same way.
- **`body_commitment`** is a salted hash of the body, written at insert. The hash chain covers it, not the body.
- **Records labelled `personal`:** `chain_key`, `entity_keys`, `unresolved_keys` and `source_locator` are kept in the envelope only as keyed hashes. The readable values are in the body, so they go when the body goes. Matching still works, because equal keys give equal hashes.
  - For a reading, the body includes `read_started_at`, so an unchanged re-read is a new record.
  - For an event, the body leaves out delivery fields (`observed_at`, `read_started_at`, `source_check_id`, `raw_id`, `recorded_at`), so a repeated delivery is the same record and stores nothing.
- **`chain_key`** is built from the fields in 2.1. It never contains a time or a version.
- **`source_system`** is `local` for records made here; their locator is the writer and their pin is the content hash.
- **`depends_on`** is a list of pairs: record id, and the attribute relied on (`*` means the whole value). It is required on derived facts, verdicts, and grants of class task_read and blocking_read.
- **`entity_keys`** must hold every key found in the record's own key fields (names ending in `_key` or `_keys`) plus the key of the thing described.
  A derived fact also holds the keys of its inputs.
- **`source_check_id`** is known when the read starts, so it can be written on every row of that read.

### 1.3 Time

| Field | Meaning |
|---|---|
| `occurred_at` | when it happened in the world |
| `valid_from`, `valid_to` | when it holds in the world. If the source gives no start, `valid_from` is the read start |
| `ends_at`, `review_by`, `due_at` | an end, review or due date the thing itself carries |
| `read_started_at` | when the read began, before the first request |
| `observed_at` | when the answer arrived |
| `copied_at` | if the source is itself a copy, when that copy was loaded |
| `source_modified_at` | the source's own change time |
| `inputs_from` | the earliest read start or event time among a derived fact's inputs |
| `recorded_at` | when it was stored here |
| `time_basis` | where the world time came from: source, read, program or unknown |

Every time carries a zone offset and is set by a program. A model-supplied time is kept only as `claim.claimed_time`.

Three computed times are used by the rules:

- **read time** = `read.copied_at` if present, otherwise `read.read_started_at`. A fresh read of an old copy is old.
- **event time** = `event.occurred_at` when `common.time_basis` is source or program; otherwise `read.observed_at`.
  If `event.occurred_at` is later than `common.recorded_at` plus 5 min (assumption), it is treated as unknown and an open item is raised.
  All versions of one alert share the event time of the first version stored.
  **For an alert, the event time is when the detector raised it, not when the activity happened.** The activity time goes in `alert.activity_to` and never decides doubt. Measured: most new alerts describe activity more than a day old.
- **stopped time** = when a record stopped being current: `common.recorded_at` of the record that replaced or retracted it; its own end field; `common.recorded_at` of the record that ended it; or `source_check.read_finished_at` of the lookup that proved it gone.

### 1.4 Entity keys (closed)

`person:<system>/<id>` · `account:<system>/<id>` · `group:<system>/<id>` · `device:<system>/<id>` · `app:<system>/<id>` ·
`resource:<system>/<id>` · `credential:<system>/<id>` · `ticket:<system>/<id>` · `task:<system>/<id>` · `job:<system>/<id>` ·
`register:<system>/<doctype>/<id>` · `rule:<system>/<id>` · `policy:<system>/<id>` · `doc:<system>/<id>` · `run:<system>/<id>` ·
`source:<system>/<operation>` · `grant:<id>` · `question:<slug>`

- Keys match only when equal. No fuzzy match.
- If `source_profile.key_reuse_class` is reusable, the adapter adds `@` and the value of the field named in `source_profile.incarnation_field`. A reissued identifier is then a different key.
- Two different keys are the same thing only through a current `decision` of kind alias naming both in `decision.target_keys`, and only for event times between its `rule.valid_from` and `rule.ends_at`.
- An adapter may create keys for its own source. A key it cannot resolve goes in `common.unresolved_keys` and raises an open item. It is never dropped.

### 1.5 Labels (closed, a set, not a ladder)

| Label | Covers | Note |
|---|---|---|
| `internal` | ordinary company work | base label |
| `security` | weaknesses, alerts, incident detail, control configuration | |
| `personal` | anything about a named person's behaviour, mail, sign-ins, devices | body can be removed alone |
| `restricted` | HR, payroll, finance | **not ingested** |
| `secret` | passwords, keys, tokens | **refused at the gate**, never stored or served |

A record made from others carries the union of their labels. An actor needs a grant for every label in the set.

### 1.6 Who may write

| Writer | What it may write |
|---|---|
| **Adapter** | readings, events read from a source, `raw_capture`, `source_check`, `coverage`, `evidence` |
| **Harness** (the program around an agent) | `run`, `agent_action`; later `terminal_log`, `web_log` |
| **Rule engine** (a program) | `derived_fact`; an `open_item` or its closing; an `agent_grant` of class task_read (7.6) or blocking_read (7.3), under a standing decision |
| **Agent** (a model), through the gate | `claim`, `verdict`, a proposed `open_item` |
| **Owner** (a person) | `decision`, `system_rule`, `source_profile`, every other `agent_grant`; later `approval`, `preference` |

### 1.7 The removal log

When a body is removed, its envelope (the common fields) stays, and one line is added to a chained removal log:
`removal_log.record_id`, `removal_log.removed_at`, `removal_log.cause_id` (a rule id or a decision id), `removal_log.body_commitment` (a salted hash; the salt is destroyed with the body).
The log is part of the store, like the hash chain itself. **It is not counted as a record type.**

---

## 2. The closed list of record types

First version = **yes** for exactly 21 types.

### 2.1 What each is, its authority and its chain key

| # | Type | Kind | First version | What it is | Authority | Chain key built from |
|---|---|---|---|---|---|---|
| 01 | `raw_capture` | event | yes | The payload exactly as received | the emitting system | `source_system`, `payload_hash` |
| 02 | `source_check` | event | yes | One request to a source: a full pass, a probe or a direct lookup | this system | `source_system`, `operation`, `check_kind`, `target_key` |
| 03 | `run` | event | yes | One execution with start, end and result: an agent session or an outside job | the harness, or the job's own system | `source_system`, `run_ref` |
| 04 | `alert` | event | yes | A detector fired | the detector | `source_system`, `detector`, `alert_ref` |
| 05 | `signin_event` | event | later | One sign-in attempt and its result | the identity system | `source_system`, `event_ref` |
| 06 | `access_event` | event | later | Someone read or moved data | the system that logged it | `source_system`, `event_ref` |
| 07 | `change_event` | event | yes | Someone changed configuration, rights, code or credentials | the source's audit record | `source_system`, `event_ref` |
| 08 | `terminal_log` | event | later | One shell command and its output | harness or host | `host`, `session_ref`, `sequence` |
| 09 | `web_log` | event | later | One HTTP request, from a server or an agent | the server, or the harness | `source_system`, `request_ref` |
| 10 | `agent_action` | event | yes | One tool call by an agent, and what it was served | harness | `run_id`, `sequence` |
| 11 | `message` | event | later | One message as sent | the messaging system | `source_system`, `message_ref` |
| 12 | `approval` | event | later | One person's yes or no on one action hash | the approver | `approval_ref` |
| 13 | `agent_grant` | rule | yes | What an actor may read or do, for which task, until when | the owner | `grant_ref` |
| 14 | `entitlement` | state | yes | A right held in an outside system | that system, read live | `source_system`, `principal_key`, `right`, `scope`, `mode` |
| 15 | `ticket` | state | yes | A helpdesk ticket as read | the helpdesk | `source_system`, `ticket_ref` |
| 16 | `task` | state | yes | A project task or local task | the company task system, or the local store for local ones | `source_system`, `task_ref` |
| 17 | `register_item` | state | later | A row of another register: incident, weakness, change request, risk, licence, review | the named register, or its upstream owner | `source_system`, `doctype`, `item_ref` |
| 18 | `decision` | rule | yes | A choice or act by the owner: answer, accept, retract, revoke, hold, release, purge, alias | the decider | `decision_kind`, `question_key`, `target_ids`, `target_keys` |
| 19 | `document` | state | later | One version of a page or file | where it lives | `source_system`, `doc_ref` |
| 20 | `enforced_rule` | state | later | A rule an outside system enforces | that system | `source_system`, `rule_ref` |
| 21 | `policy` | state | later | A company policy in words | the policy register and its approver | `source_system`, `policy_ref` |
| 22 | `system_rule` | rule | yes | One version of this register's own rules, tables, lists and numbers | the owner | `rule_set_ref` |
| 23 | `person` | state | later | A human: employment status, last working day, manager | the HR system (open, section 12) | `source_system`, `person_ref` |
| 24 | `account` | state | yes | One login identity in one system | that system | `source_system`, `account_ref` |
| 25 | `group` | state | later | A team, security group or role set | that system | `source_system`, `group_ref` |
| 26 | `device` | state | later | Endpoint, server, virtual machine, network box | by attribute (section 4) | `source_system`, `device_ref`, `attribute` |
| 27 | `application` | state | yes | An app registration, service or product | identity system for grants; service register for the rest | `source_system`, `app_ref` |
| 28 | `infra_resource` | state | later | One setting of a cloud or cluster object, domain or repository | the live system | `source_system`, `resource_ref`, `attribute` |
| 29 | `credential_meta` | state | later | Facts about a secret, never its value | the issuer | `source_system`, `credential_ref` |
| 30 | `relationship` | state | later | A typed link between two keys | fixed per link word | `source_system`, `from_key`, `word`, `to_key` |
| 31 | `claim` | claim | yes | A statement someone or some model made, with the exact quote | none; `asserted_by` is recorded | `quoted_record_id`, `span_start`, `span_end`, `asserted_by` |
| 32 | `evidence` | event | yes | One reading taken to answer a question | this system's adapter | `source_system`, `query_hash` |
| 33 | `derived_fact` | derived | yes | One attribute value computed by a named rule | the rule engine | `subject_key`, `attribute`, `rule_id` |
| 34 | `verdict` | claim | yes | A judgement on a question, with cited records | none until the owner accepts it | `question_key` |
| 35 | `open_item` | state | yes | A gap, question, assumption or request | the owner | `item_ref` |
| 36 | `preference` | rule | later | A standing instruction of the owner | the owner | `preference_ref` |
| 37 | `source_profile` | rule | yes | What is known about one source operation: delays, limits, paging, key reuse | the owner | `source_system`, `operation` |
| 38 | `coverage` | event | yes | What one read did and did not see, or a gap learned later | this system's adapter | `source_system`, `operation` |

**Three proposed types were considered and not added:**

| Proposed type | Decision | How its job is done with the 21 types |
|---|---|---|
| `alert_episode` | not needed | A computed group of `alert` records with the same `alert.dedup_key`. Repeated deliveries store nothing (1.2) |
| `gap_notice` | not needed | A `coverage` record with `coverage.coverage_kind` = gap |
| `purge_event` | not needed | A `decision` of kind purge, plus the removal log (1.7) |

Free notes, summaries and "memory" lines are not a type. In the first version they can enter only as claims quoting a stored record.

### 2.2 Fields of each type, beyond the common group

| Type | Groups | Own fields |
|---|---|---|
| `raw_capture` | read, event | `payload_ref`?, `payload_hash`, `content_type` |
| `source_check` | event | `operation`, `check_kind`, `target_key`?, `target_result`?, `ok`, `error_class`?, `row_count`, `schema_hash`, `read_started_at`, `read_finished_at` |
| `run` | event | `run_ref`, `run_kind`, `job_key`?, `task_key`?, `started_at`, `ended_at`?, `stop_reason`?, `result`, `worker_name`, `cost`? |
| `alert` | read, event | `detector`, `alert_ref`, `category`, `severity`, `detector_rule_ref`, `source_status`, `linked_keys`?, `activity_to`?, `dedup_key` |
| `signin_event` | read, event | `event_ref`, `account_key`, `result`, `client_address`, `app_key`?, `failure_reason`? |
| `access_event` | read, event | `event_ref`, `actor_key`, `object_key`, `action`, `amount`? |
| `change_event` | read, event | `event_ref`, `actor_key`, `object_key`, `principal_key`?, `action_class`, `before_hash`?, `after_hash`? |
| `terminal_log` | event | `host`, `session_ref`, `sequence`, `actor_key`, `action_id`?, `command_hash`, `exit_code`, `output_ref`?, `scrub_result` |
| `web_log` | event | `request_ref`, `side`, `method`, `host`, `path_hash`, `status_code`, `observed_at`, `read_started_at`? |
| `agent_action` | event | `sequence`, `task_key`, `tool`, `input_hash`, `result_hash`, `effect`, `outcome`, `approval_id`?, `objects_written`?, `records_served`?, `rule_set_version` |
| `message` | read, event | `message_ref`, `version`, `sender_key`, `recipient_keys`, `thread_key`?, `body_ref`, `deleted_at_source` |
| `approval` | event | `approval_ref`, `approver_key`, `action_hash`, `answer`, `ends_at` |
| `agent_grant` | rule | `grant_ref`, `grant_class`, `holder_keys`, `task_key`?, `label_set`, `allowed_sources`, `allowed_actions`, `record_ids`?, `parent_grant_id`?, `for_fact_id`?, `scope_keys`?, `prepared_by_run`?, `text_claim_id`?, `authorized_by` |
| `entitlement` | read, state | `principal_key`, `right`, `scope`, `mode`, `ends_at`? |
| `ticket` | read, state | `ticket_ref`, `status`, `work_class`, `team`, `priority`, `assignee_keys`?, `due_at`?, `linked_keys`?, `body_ref` |
| `task` | read, state | `task_ref`, `status`, `work_class`, `parent_key`?, `mirror_key`?, `due_at`?, `linked_keys`?, `body_ref` |
| `register_item` | read, state | `doctype`, `item_ref`, `status`, `owner_key`?, `upstream_system`?, `ends_at`? |
| `decision` | rule | `decision_kind`, `question_key`?, `answer`?, `scope`?, `target_ids`?, `target_keys`?, `cause_ids`?, `applies_to`?, `reason_code`?, `decider_key`, `review_by`?, `check_on`?, `recorded_where` |
| `document` | read, state | `doc_ref`, `path`, `title`, `body_ref`, `derived_text`, `intended_config` |
| `enforced_rule` | read, state | `rule_ref`, `state`, `scope`, `exclusions_hash`, `owner_key`?, `policy_key`? |
| `policy` | read, state | `policy_ref`, `version`, `status`, `approver_key`?, `effective_from`?, `review_by`? |
| `system_rule` | rule | `rule_set_ref`, `rule_set_version`, `change_class`, `approver_key`, `content_ref`, `content_hash` |
| `person` | read, state | `person_ref`, `status`, `last_working_day`?, `manager_key`? |
| `account` | read, state | `account_ref`, `enabled`, `account_kind`, `last_sign_in`?, `owner_key`? |
| `group` | read, state | `group_ref`, `group_kind`, `owner_keys`? |
| `device` | read, state | `device_ref`, `attribute`, `value`, `holder_key`? |
| `application` | read, state | `app_ref`, `grants`, `status`, `owner_keys`? |
| `infra_resource` | read, state | `resource_ref`, `attribute`, `value`, `declared_in`? |
| `credential_meta` | read, state | `credential_ref`, `holder_key`?, `used_by_key`?, `created_at`, `ends_at`?, `last_used`? |
| `relationship` | read, state | `from_key`, `word`, `to_key` |
| `claim` | | `claim_role`, `quoted_record_id`, `quoted_span`, `span_start`, `span_end`, `subject_key`?, `attribute`?, `value`?, `claimed_time`? |
| `evidence` | read, event | `question_key`, `subject_key`?, `attribute`, `query_hash`, `result_hash`, `result_value`?, `result_ref`?, `is_absence`, `event_class`?, `window_from`?, `window_to`? |
| `derived_fact` | derived | `subject_key`, `attribute`, `value`, `rule_id`, `rule_version` |
| `verdict` | | `question_key`, `answer`, `answered_as_of` |
| `open_item` | state | `item_ref`, `item_kind`, `item_state`, `text`, `falsifier`?, `closing_condition`, `waits_on`?, `target_ids`?, `owner_key` |
| `preference` | rule | `preference_ref`, `text`, `scope`, `until_event`?, `review_by`? |
| `source_profile` | rule | `operation`, `read_right_keys`, `max_lag`, `settling_time`, `max_delivery_delay`, `residual_access_time`?, `source_retention`, `can_prove_complete`, `not_found_is_proof`, `probe_keys`, `approved_schema_hash`, `key_reuse_class`, `incarnation_field`?, `copy_mode`, `is_copy`, `default_labels`, `status_values` |
| `coverage` | event | `operation`, `coverage_kind`, `read_started_at`, `last_page_reached`, `partial_signals`?, `scope_fingerprint`, `classes_queried`, `complete_from`, `complete_through`, `keys_seen`, `probe_passed`, `refused_count`, `producers_missing`?, `known_gaps`? |

**Closed values**

| Field | Values |
|---|---|
| `source_check.check_kind` | pass, probe, lookup |
| `source_check.target_result` | found, not found, no permission, error |
| `run.run_kind` · `run.result` | agent, job · running, ok, failed, stopped, unknown |
| `alert.category` | identity, app_permission, endpoint, network, data_movement, feed_silence, job_failure, expiry, integrity, uncategorised |
| `change_event.action_class` | right, membership, config, credential, code, deploy |
| `agent_action.effect` · `agent_action.outcome` | read, write · done, refused, failed |
| `agent_grant.grant_class` | owner_root, adapter_read, task_read, blocking_read |
| `ticket.work_class`, `task.work_class` | incident, normal (mapped from the source's own type field) |
| `decision.decision_kind` | answer, accept, retract, revoke, hold, release, purge, alias |
| `decision.applies_to` | past, now (required for accept) |
| `verdict.answer` | yes, no, cannot tell |
| `open_item.item_kind` | gap, question, assumption, access request, secret found, unresolved key, check failed |
| `open_item.item_state` | proposed, open, resolved, accepted |
| `open_item.closing_condition` | falsifier stopped, waited-on record arrived, source passed, owner decides |
| `source_profile.copy_mode` | full, cited rows |
| `coverage.coverage_kind` | read, gap |
| `claim.claim_role` | assertion, assumption, hypothesis |

`coverage.keys_seen` is a list of pairs: chain key, and the pin seen (empty if the source gives none).
`evidence.event_class` and `coverage.classes_queried` use type names from 2.1.
`source_profile.status_values` maps each status word of the source to open or closed.
`agent_action.records_served` is a list of: record id, status shown, grant id used.
A run is stored when it starts and again when it ends; the second record replaces the first.
`alert.dedup_key` is a hash of detector, detector rule, entity keys and category.

### 2.3 How the type is chosen: by source, never by a model

The mapping table is part of `system_rule`. A source object with no row is not ingested and raises one open item.

| Source object | Type | First version |
|---|---|---|
| helpdesk ticket · project task · local task | `ticket` · `task` · `task` | yes |
| mirrored security alert, vendor event, monitoring trigger | `alert` | yes |
| directory user, service principal | `account` | yes |
| role assignment, portal seat, role eligibility | `entitlement` | yes |
| app registration, engineering service | `application` | yes |
| directory audit entry, repository audit entry, commit, deploy, asset change | `change_event` | yes |
| scheduled job, build or backup run | `run` | yes |
| an agent's tool call | `agent_action` | yes |
| a query made to answer one question, about any source the owner may read | `evidence` | yes |
| ticket comment, chat, mail | `message` | later |
| incident, weakness, change request, risk, review, licence rows | `register_item` | later |
| sign-in policy, detection rule · written policy | `enforced_rule` · `policy` | later |
| wiki page, repository file | `document` | later |
| directory group, helpdesk team | `group` | later |
| asset row, and any virtual machine | `device` | later |
| cloud or cluster object that is not a machine | `infra_resource` | later |
| vendor key, app credential | `credential_meta` | later |
| sign-in row · mail, file or repository access row | `signin_event` · `access_event` | later |
| a dashboard built from other sources | not ingested | never |

A question about a "later" source can still be answered in the first version through `evidence`.

---

## 3. Status and expiry

### 3.1 Four axes, never mixed

| Axis | Values | Plain meaning |
|---|---|---|
| truth | current · superseded · ended · retracted | "no longer true" lives here |
| freshness | fresh · unchecked | "not checked recently" |
| doubt | clear · in_doubt · accepted | something may have overturned it; "accepted" = the owner accepted every known cause |
| retention | held · due · deleted | "due" = should be removed, not yet confirmed |

All four are shown. If several truth rules fire, the order is retracted, ended, superseded, current.
If any cause is not accepted, doubt is in_doubt.

**"Unknown" is an answer, not a status.** It is given when no record exists, or when "none" is asked outside a complete view.

### 3.2 The closed set of rules

Each is a test on stored fields, the current rule set and the clock. No model is asked.
An empty optional field means the rule does not fire, unless stated.

| Kind | Fires when | Sets |
|---|---|---|
| `E0 never` | never | nothing |
| `E1 max_age` | the clock minus the read time is more than the age limit in section 4 (the shortest one, if the record holds several attributes). For a derived fact, `derived.inputs_from` is used | unchecked |
| `E2 replaced` | the chain (`common.chain_key`) holds a later record, by the order in 3.3 | superseded |
| `E3 ended_by` | a named later record exists (named per type in 3.6) | ended |
| `E4 source_changed` | the newest `coverage` of the same source and operation lists this `common.chain_key` in `coverage.keys_seen` with a pin different from `common.source_pin` | unchecked |
| `E5 dependency` | an input in `common.depends_on` fails the test in 3.4 | unchecked, in_doubt or accepted |
| `E6 end_time` | the clock has reached the named end field | ended |
| `E7 invalidated` | a stored record matches a row of section 5 and passes that row's time test | the row's result |
| `E8 not_seen` | all four conditions in 3.5 hold | ended |
| `E9 source_unusable` | any condition below holds for the record's source | unchecked |
| `R retention` | the clock minus the start time is more than the period, and no hold covers the record | due, then deleted |

**E9 fires if any of these is true** for the record's `common.source_system` and operation:

1. There is no current `source_profile`.
2. The newest `source_check` of kind pass has `source_check.ok` = false.
3. The newest pass with `source_check.ok` = true started longer ago than `source_profile.max_lag`. A missing check therefore counts as a failure.
4. The newest pass has a `source_check.schema_hash` different from `source_profile.approved_schema_hash`. It stops only when the owner approves a new profile version.
5. `source_profile.is_copy` is true and `read.copied_at` is empty: the age is unknown.

The operation comes from the record's own `source_check`, found through `common.source_check_id`.
E9 applies to readings only. For `evidence`, only 1, 4 and 5 are tested, because a one-off query has no regular pass.

**R in detail.** A hold is a current `decision` of kind hold whose `decision.target_ids` holds the record id, or whose `decision.target_keys` shares a key with `common.entity_keys`.
A record is **due** when the test fires and **deleted** only when `removal_log.record_id` names it. A purge sets due at once.

### 3.3 Which record is later (used by E2)

| Case | Later record |
|---|---|
| Both have `read.source_modified_at` and they differ | the greater one |
| Same `read.source_modified_at`, same content | the later `read.read_started_at`: a confirmation |
| Same `read.source_modified_at`, different content | neither: both in_doubt, each named as the other's cause. The next reading that agrees with the later one settles it |
| Either has no `read.source_modified_at` | the later `read.read_started_at` |
| Records made here (no read group) | the later `common.recorded_at`; equal times: the greater `common.id` |

- **Verdict:** an unaccepted verdict never replaces an accepted one. An accepted verdict is replaced only by a later accepted one.
- **Decision:** a `release` replaces the `hold` with the same targets. For the chain key, hold and release count as one kind.
- **Coverage:** a gap record never counts as the newest read of its chain.

### 3.4 The dependency test (used by E5)

For each pair in `common.depends_on`, take the cited record **D** and the newest record **N** of its chain.

| First matching case | Result for the dependent |
|---|---|
| D is retracted, or `removal_log.cause_id` for D is a purge decision | in_doubt |
| D was removed on schedule | unchecked |
| N has a different value for the attribute relied on | in_doubt |
| N is ended or in_doubt | in_doubt |
| N is accepted | accepted (reports only) |
| N is unchecked | unchecked |
| otherwise | holds |

- **An unchanged re-read therefore never disturbs what rests on the older reading.**
- The test follows inputs of inputs. It cannot loop: ids are content hashes, and a rule set whose rules feed each other in a circle is refused.
- One failing input is enough. Independent support sets are not stored, so they are not used.
- **Accepted verdicts about the past.** When the accept decision has `decision.applies_to` = past, N is always D, freshness is ignored, and only causes whose event time is not after `verdict.answered_as_of` count. A later change in the world does not reopen an old finding.
- `verdict.answered_as_of` is set by the program: the latest read start or event time among the cited records.

### 3.5 Proof that something is gone (used by E8)

All must hold for a state record with chain key K:

1. The two (assumption) newest `coverage` records of kind read for its source and operation started after its `read.read_started_at`, are complete (first paragraph of 3.7), and do not list K in `coverage.keys_seen`.
2. They have the same `coverage.scope_fingerprint` as each other and as the read that produced the record.
3. A later `source_check` of kind lookup for that object has `source_check.target_result` = not found.
4. `source_profile.not_found_is_proof` is true.

If 1 holds but 3 or 4 does not, the record stays current, reads unchecked, and an open item says "not visible".

### 3.6 Rules per type

Age limits come from section 4. Periods `13 mo`, `180 d`, `90 d` and `30 d` are all assumption values.
"event time" and "stopped time" are defined in 1.3.

| Type | Truth ends by | Goes unchecked by | Doubt by | Retention and its start time |
|---|---|---|---|---|
| `raw_capture` | `E0` | none | none | `R(180 d)` assumption, from `recorded_at`; earlier if a parsed record is purged |
| `source_check` | `E2` | none | none | `R(13 mo)` assumption, from `recorded_at` |
| `run` | `E2` | none | none | `R(13 mo)` assumption, from event time |
| `alert` | `E2` | none | none | `R(13 mo)` assumption, from event time |
| `signin_event` | `E0` | none | none | `R(180 d)` assumption, from event time |
| `access_event` | `E0` | none | none | `R(180 d)` assumption, from event time |
| `change_event` | `E0` | none | none | `R(13 mo)` assumption, from event time |
| `terminal_log` | `E0` | none | none | `R(90 d)` assumption, from event time |
| `web_log` | `E0` | none | none | `R(180 d)` assumption, from event time |
| `agent_action` | `E0` | none | `E7` | `R(13 mo)` assumption, from event time |
| `message` | `E2` | none | none | `R(13 mo)` assumption, from event time |
| `approval` | `E3(agent_action.approval_id)`; `E6(ends_at)` | none | none | never deleted |
| `agent_grant` | `E3(decision.target_ids)`; `E3(task.status)`; `E6(ends_at)` | none | `E5` | never deleted |
| `entitlement` | `E2`; `E6(ends_at)`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `ticket` | `E2`; `E8` | `E1`; `E4`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `task` | `E2`; `E8` | `E1`; `E4`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `register_item` | `E2`; `E6(ends_at)`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `decision` | `E2`; `E3(decision.target_ids)`; `E6(review_by)`; `E6(ends_at)` | none | none | never deleted |
| `document` | `E2`; `E8` | `E1`; `E4`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `enforced_rule` | `E2`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `policy` | `E2`; `E8` | `E1`; `E4`; `E9` | `E7` | never deleted |
| `system_rule` | `E2` | none | none | never deleted |
| `person` | `E2`; `E6(last_working_day)`; `E8` | `E1`; `E9` | `E7` | `R(30 d)` assumption, from stopped time |
| `account` | `E2`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `group` | `E2`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `device` | `E2`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `application` | `E2`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `infra_resource` | `E2`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `credential_meta` | `E2`; `E6(ends_at)`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `relationship` | `E2`; `E8` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from stopped time |
| `claim` | `E0` | none | none (support: 6.2) | `R(13 mo)` assumption, from `recorded_at` |
| `evidence` | `E2` | `E1`; `E9` | `E7` | `R(13 mo)` assumption, from `recorded_at` |
| `derived_fact` | `E2` | `E1`; `E5` | `E5`; `E7` | `R(13 mo)` assumption, from stopped time |
| `verdict` | `E2` | `E5` | `E5`; `E7` | accepted: never deleted (D3). Unaccepted: `R(13 mo)` assumption, from `recorded_at` |
| `open_item` | `E2` | none | none | never deleted |
| `preference` | `E2`; `E3(decision.target_ids)`; `E6(review_by)` | none | none | never deleted |
| `source_profile` | `E2` | none | none | never deleted |
| `coverage` | `E2` | `E9` | `E7` | `R(13 mo)` assumption, from `recorded_at` |

- **Retraction** applies to every type: a `decision` of kind retract naming the record in `decision.target_ids`. Retracting an accept decision undoes the acceptance.
- **`E3` for a grant:** a revoke decision names it in `decision.target_ids`; or the newest `task` with the grant's `agent_grant.task_key` has a `task.status` that `source_profile.status_values` maps to closed.
- **`E5` for a grant:** task_read and blocking_read grants rest on the owner's `entitlement` records and are refused while those are unchecked or in doubt.
  An adapter_read or owner_root grant never rests on them. Otherwise a stale right could block the very read that refreshes it.
- **`E3` for a decision:** a revoke decision names it.
- **`E1` on evidence** is skipped when `evidence.window_to` is set and the read started at least `source_profile.max_delivery_delay` after it. A finished window does not age.
- **An alert the source calls resolved** is only a new version of the alert. It clears no doubt.
- **Urgent removal (D7).** Only the owner places a hold. A leaked secret is removed at once, even from an accepted verdict or a record on hold; `removal_log.cause_id` names the standing decision.
  Personal data in an accepted verdict or on hold is removed only by an owner's purge decision for that case.
- **Copies on the owner's machine (D8).** A source whose default labels include `security` or `personal` uses cited rows only, and those rows are encrypted.
- **Raw copies.** If `source_profile.copy_mode` is cited rows, `raw_capture` keeps only the hash, and the rows an answer rests on are kept in `evidence.result_ref`.
  Purging a parsed record also purges the raw page named in its `read.raw_id`.
- **D3 and support.** Raw logs and evidence behind an accepted verdict follow their own schedule. The verdict then shows "support removed on schedule", with the ids and commitments that remain.

### 3.7 When is a read complete?

A `coverage` record of kind read is complete when all hold:
`coverage.last_page_reached` and `coverage.probe_passed` are true; `coverage.partial_signals` and `coverage.producers_missing` are empty; `coverage.refused_count` is 0; and `source_profile.can_prove_complete` is true.

**"None" and counts.** They may be served as statements about the world only if:

1. the coverage found through `common.source_check_id` is complete;
2. (window) `evidence.event_class` is in `coverage.classes_queried`, and the window from `evidence.window_from` to `evidence.window_to` lies between `coverage.complete_from` and `coverage.complete_through`. The adapter never sets the first earlier than the read start minus `source_profile.source_retention`;
3. the read started at least `source_profile.max_delivery_delay` after `evidence.window_to`;
4. no entry of `coverage.known_gaps`, in any coverage record of that source, overlaps the window.

Conditions 2 to 4 apply only when a window is set.
If a condition fails, the answer is "unknown", with "visible count N" if there is one. The query is repeated when condition 3 becomes true.

### 3.8 What happens when a rule fires

| Result | Normal answers | Questions about the past | In a report | For a change | The program does |
|---|---|---|---|---|---|
| superseded, ended | hidden | shown | no | no | nothing |
| retracted | hidden | shown, marked | no | no | dependents follow 3.4 |
| unchecked | shown, marked | shown | only with the mark | no | queues a re-read (8.2) |
| in_doubt | shown, marked, with every cause (section 7) | shown | no | no | queues a re-read; one notice per run that was served it |
| accepted | shown, marked | shown | with the mark | no | nothing |
| due | as before | shown | as before | no | removes the body and logs it |
| deleted | hidden | envelope only | no | no | dependents follow 3.4 |

### 3.9 What every answer carries

- For each fact: the four statuses with their causes, `common.source_system` and `common.source_locator`, the read time, and whether the read was complete (3.7).
- For the answer as a whole, empty or not: **"limited by your grant"** if any type asked about can carry a label (`source_profile.default_labels`) that is missing from `agent_grant.label_set`.
  This is computed from the grant and the source profiles only, so it never reveals that a particular record exists.

---

## 4. Attributes: authority and age limit

This list is closed and part of `system_rule`. An attribute not listed cannot be used in a derived fact, a triple or evidence.
"Inputs" means the value has no age limit of its own and follows its inputs (E5).

| Attribute | Stored in | Authority | Never authority | Age limit | First version |
|---|---|---|---|---|---|
| `right_held` | `entitlement.right` | the identity system, read live | a ticket, a mirror table | 26 h assumption | yes |
| `right_mode` | `entitlement.mode` | the privileged-access record | the role mirror | 26 h assumption | yes |
| `account_enabled` | `account.enabled` | that system | a ticket | 26 h assumption | yes |
| `account_owner` | `account.owner_key` | that system | a ticket | 26 h assumption | yes |
| `app_grants` | `application.grants` | the identity system | a ticket | 26 h assumption | yes |
| `app_owners` | `application.owner_keys` | the identity system | a ticket | 26 h assumption | yes |
| `app_status` | `application.status` | the service register | a ticket | 26 h assumption | yes |
| `ticket_status` | `ticket.status` | the helpdesk | a dashboard, a chat | 1 h assumption | yes |
| `ticket_text` | `ticket.body_ref` | the helpdesk | a copy | 1 h assumption | yes |
| `task_status` | `task.status` | the company task system | a dashboard, a chat | 1 h assumption | yes |
| `keys_present` | `coverage.keys_seen` | the source | a count | follows E9 | yes |
| `feed_last_row` | `evidence.result_value` | the newest row time in the feed's own table | a health field | 1 h assumption | yes |
| `feed_oldest_row` | `evidence.result_value` | the oldest row time in the feed's own table | a retention setting | 26 h assumption | yes |
| `record_count` | `evidence.result_value` | the source, complete view | a partial view | 26 h assumption | yes |
| `event_absence` | `evidence.is_absence` | the source, complete view | a partial view | 26 h assumption | yes |
| `data_access` | `evidence.result_value` | the system that logged it | a claim | 26 h assumption | yes |
| `signin_history` | `evidence.result_value` | the identity system | a claim | 26 h assumption | yes |
| `linked_record` | `evidence.result_value` | the system that holds the link | a claim | 26 h assumption | yes |
| `live_config` | `evidence.result_value` | the live system | the repository | 26 h assumption | yes |
| `intended_config` | `evidence.result_value` | the repository at the released commit | the live system | 26 h assumption | yes |
| `credential_end` | `evidence.result_value` | the issuer | a hand-typed date | 26 h assumption | yes |
| `device_state` | `evidence.result_value` | device management or endpoint security | a ticket | 26 h assumption | yes |
| `effective_access_ended` | `derived_fact.value` | rule engine | "right removed" alone | inputs | yes |
| `high_grant_count` | `derived_fact.value` | rule engine | a ticket | inputs | yes |
| `open_count` | `derived_fact.value` | rule engine | a partial view | inputs | yes |
| `job_healthy` | `derived_fact.value` | rule engine, from `run.result` | a health field | 1 h assumption | yes |
| `backup_exists` | `derived_fact.value` | rule engine, from `run.result` | a schedule | 26 h assumption | yes |
| `release_contains` | `derived_fact.value` | rule engine | a green build | inputs | yes |
| `can_sign_in_as` | `derived_fact.value` | rule engine | a ticket | inputs | yes |
| `config_drift` | `derived_fact.value` | rule engine | either side alone | inputs | yes |
| `item_status` | `register_item.status` | the named register | a mirror | 26 h assumption | later |
| `rule_state` | `enforced_rule.state` | that system | a document | 26 h assumption | later |
| `policy_status` | `policy.status` | the policy register | a draft | 26 h assumption | later |
| `document_text` | `document.body_ref` | where it lives | a copy | 26 h assumption | later |
| `employment` | `person.status` | the HR system | the directory | 26 h assumption | later |
| `device_attribute` | `device.value` | by attribute class | a ticket | 26 h assumption | later |
| `resource_setting` | `infra_resource.value` | the live system | the repository | 26 h assumption | later |
| `credential_record_end` | `credential_meta.ends_at` | the issuer | a hand-typed date | 26 h assumption | later |
| `group_owner` | `group.owner_keys` | that system | a ticket | 26 h assumption | later |
| `link` | `relationship.word` | fixed per link word | a claim | 26 h assumption | later |

- **Right held is not access ended.** `effective_access_ended` is true only after the right's stopped time plus `source_profile.residual_access_time`. If that field is empty, the answer is "unknown".
- **Live and intended configuration** are two attributes on purpose. A difference is `config_drift`, not a conflict.
- **Two sources, one attribute.** If the table names the authority, only its value is served. If it does not, row I18 applies.

---

## 5. Which new records put which old ones in doubt

**Time tests**

- **T1:** the target's read time is earlier than the incoming record's event time plus `source_profile.settling_time` of the target's source.
  A read that began before the change, or too soon after it, stays in doubt.
- **T0:** no time test.
- **TD:** the incoming event time is later than `derived.inputs_from` of the target, and the incoming record is not in the target's `common.depends_on`.
  A job rule must therefore cite every run and job alert it considered, failed ones included.
- **TW:** the incoming event time lies between `evidence.window_from` and `evidence.window_to`, and its `common.recorded_at` is later than the evidence's.

"Shares a key" means a key in the incoming field equals one in the target's `common.entity_keys`, directly or through an alias (1.4).
A row only reaches readings and `evidence`. Derived facts and verdicts follow through E5, unless a row names them.

| Row | First version | Incoming record | Target | How they match | Time test | Result |
|---|---|---|---|---|---|---|
| I0 | yes | `alert.category` = uncategorised | every state reading and `evidence` | `common.entity_keys` shares a key | T1 | in_doubt, and one open item |
| I1 | yes | `alert.category` = identity | `account`, `entitlement`, `evidence` | `common.entity_keys` shares a key | T1 | in_doubt |
| I2 | yes | `alert.category` = app_permission | `application`, `entitlement`, `evidence` | `common.entity_keys` shares a key | T1 | in_doubt |
| I3 | yes | `alert.category` = endpoint or network | `evidence` | `common.entity_keys` shares a key | T1 | in_doubt |
| I4 | yes | `alert.category` = data_movement | `evidence` with `evidence.attribute` = data_access | `common.entity_keys` shares a key | T1 | in_doubt |
| I5 | yes | `alert.category` = feed_silence | `evidence`, `coverage` | the alert's source key names their `common.source_system` | T1 | in_doubt |
| I6 | yes | `alert.category` = job_failure | `evidence` | `common.entity_keys` shares a key | T1 | in_doubt |
| I7 | yes | `alert.category` = integrity | `agent_action`, `verdict` | the alert's run key names their `common.run_id` | T0 | in_doubt |
| I8 | yes | `change_event.action_class` = right or membership | `entitlement`, `application`, `evidence` | `change_event.principal_key` or `change_event.object_key` shares a key | T1 | in_doubt |
| I9 | yes | `change_event.action_class` = config | `application`, `account`, `evidence` | `change_event.object_key` shares a key | T1 | in_doubt |
| I10 | yes | `change_event.action_class` = credential | `application`, `evidence` | `change_event.object_key` shares a key | T1 | in_doubt |
| I11 | yes | `change_event.action_class` = code or deploy | `evidence` with `evidence.attribute` = live_config or intended_config | `change_event.object_key` shares a key | T1 | in_doubt |
| I13 | yes | a `ticket` or `task` whose `ticket.status` or `task.status` differs from the record it replaces | its mirror | `task.mirror_key` names the other record's key | T1 | in_doubt |
| I17 | later | `agent_action.effect` = write | every state reading and `evidence` | `agent_action.objects_written` shares a key | T1 | in_doubt |
| I18 | yes | a reading from a second source with a different value for one attribute, no authority named | both readings | same key in `common.entity_keys`, same attribute | T0 | in_doubt |
| I23 | yes | a stored event whose type matches `evidence.event_class` | `evidence` with `evidence.is_absence` = true | shares a key, or the evidence has no `evidence.subject_key` | TW | in_doubt |
| I24 | yes | `alert.category` = expiry | `entitlement`, `evidence` | `common.entity_keys` shares a key | T1 | in_doubt |
| I25 | yes | `coverage.coverage_kind` = gap | `evidence`, `coverage` | same `common.source_system`; `coverage.known_gaps` overlaps `evidence.window_from` to `evidence.window_to`, or the target's `coverage.complete_from` to `coverage.complete_through` | T0 | in_doubt |
| I30 | yes | `run.result` = failed, stopped or unknown; or `alert.category` = job_failure | `derived_fact` with `derived_fact.attribute` = job_healthy or backup_exists | `run.job_key`, or the alert's `common.entity_keys`, shares a key | TD | in_doubt |
| I26 | later | `alert.category` = endpoint or network | `device`, `infra_resource` | `common.entity_keys` shares a key | T1 | in_doubt |
| I27 | later | `signin_event.result` = success, and `account.enabled` = false | `account` | `signin_event.account_key` shares a key | T1 | in_doubt |
| I28 | later | `person.status` or `person.last_working_day` differs from the record it replaces | `account`, `entitlement`, `relationship`, `credential_meta` | `common.entity_keys` shares a key | T1 | in_doubt |
| I29 | later | `change_event.action_class` = config or credential | `enforced_rule`, `infra_resource`, `credential_meta` | `change_event.object_key` shares a key | T1 | in_doubt |

**Moved out of this table** because other rules now cover them exactly:

| Old row | Now covered by |
|---|---|
| I5 (failed check), I21 (changed layout) | E9: unchecked |
| I12 | I27 |
| I14 (new decision) | E2 for the decision; E5 for what cites it; the waiting open item closes |
| I15 (new document version), I16 | E2 and claim support (6.2); I28 |
| I19 (retraction), I20 (removal) | 3.4, first two cases |
| I22 (the owner's right ends) | E5 on `agent_grant` |

- **After a failed job** the rule runs again on the new `run`, so the fact becomes clear with its new value.
- **Repeated alerts.** The same delivery stores nothing. A new `alert.alert_ref` with the same `alert.dedup_key` and the same event time as an earlier one causes no new doubt. A new event time is a new event.
  If the detector gives no event time, each new `alert.alert_ref` counts as new. That is safe but costs a re-read.
- **An alert with `common.unresolved_keys`** also raises an open item: "reach not evaluated".
- **Not invalidating, on purpose:** a ticket closing, a claim, an unaccepted verdict. Words do not put readings in doubt.

---

## 6. State machines

### 6.1 A fact

| From | To | Caused by | Who |
|---|---|---|---|
| (nothing) | current | a reading that passes the gate, or a rule output | adapter; rule engine |
| current | unchecked | E1, E4, E5, E9 | clock; adapter |
| unchecked | fresh | a newer reading; or the source passes again and the age limit still holds | adapter |
| any | in_doubt | E7, E5, a conflict in 3.3 | the arriving record |
| in_doubt | superseded | a newer reading. The new one is clear only if it passes the time test | adapter |
| in_doubt | accepted | a current `decision` of kind accept that names the record in `decision.target_ids` and **every** cause in `decision.cause_ids` | **owner only**, for reports only |
| accepted | in_doubt | a cause not named in the decision | the arriving record |
| current | superseded, ended | E2; E3, E6, E8 | adapter; clock |
| any | retracted | a `decision` of kind retract | **owner only** |
| any | due, then deleted | R or a purge decision; then the removal log | program |

Forbidden: any move to clear, accepted or retracted caused by a model.

### 6.2 A claim's support

| From | To | Caused by |
|---|---|---|
| (nothing) | unverified | the claim passes the gate |
| unverified | supported | a usable fact has the same `claim.subject_key`, `claim.attribute` and `claim.value` |
| unverified | contradicted | a usable fact has a different value |
| supported, contradicted | unverified | that fact stops being usable, or the chain of `claim.quoted_record_id` has a newer version without the quoted text |
| any | settled yes, settled no | an accepted `verdict` that cites the claim |

A claim without a subject, attribute and value can be settled only by the owner.

### 6.3 What a fact may be used for

| Use | All of these must hold |
|---|---|
| show, with marks | not deleted; the grant covers every label; no open "secret found" item names it in `open_item.target_ids` |
| report or plan as current | newest of its chain; current; fresh; clear or accepted; for "none" and counts, 3.7 |
| change a real system (**not in the first version**) | current, fresh and **clear**; plus a new reading from the authority whose `read.read_started_at` is at most 5 min (assumption) old; the approval if needed; every required earlier event stored |

There is no exception for emergencies (D2). If the source cannot be re-read, the system refuses the change, and the owner acts outside it.

---

## 7. When a hidden record puts a fact in doubt (D1)

**Rule:** the agent is given the blocking record itself, for that task, inside the owner's own rights. It never gets a silent normal answer.

### 7.1 How the program finds the blocking records

It runs when an agent opens or cites one fact F under a grant G. In lists, a doubtful fact is only marked "in doubt, open it to see why".

1. Compute the status of F. If doubt is clear, answer normally.
2. Collect the causes: for F and every record reached through `common.depends_on`,
   the ids of the section 5 records that matched, the newer record with a different value (3.4), the conflicting record (3.3), and the retract or purge decision.
3. Drop causes accepted by a current accept decision, and all but the newest of alerts with the same `alert.dedup_key`.
4. A cause is **hidden** if its `common.labels` are not all in `agent_grant.label_set` of G, or its `common.source_system` is not in `agent_grant.allowed_sources`,
   or `agent_grant.scope_keys` or `agent_grant.record_ids` is set and does not reach it.
5. If none is hidden, serve F with its causes.

F's own inputs are never hidden from a reader of F, because F carries the union of their labels.

### 7.2 Do the owner's rights cover it?

For each hidden record H, all must hold:

| Test | Reads |
|---|---|
| The owner's root grant is current | `agent_grant.grant_class` = owner_root |
| It covers every label of H | `agent_grant.label_set`, `common.labels` |
| The owner holds each right needed for H's source now | each of `source_profile.read_right_keys` equals the `common.chain_key` of an `entitlement` that is current, fresh and clear, with `entitlement.principal_key` in the root grant's `agent_grant.holder_keys`, re-read at most 5 min (assumption) ago |
| H's body is held, and no open "secret found" item names it | `removal_log.record_id`, `open_item.target_ids` |
| The standing decision that allows this is current | `agent_grant.authorized_by` names it |

If the right was not re-read recently enough, the program re-reads it first, ahead of the queue in 8.2. If that read fails, the answer is no (7.5).
A record made here has `common.source_system` = local and skips the third test.

### 7.3 If yes: the grant

The rule engine writes one `agent_grant` **before** anything is served. If the write fails, nothing is served.

| Field | Value |
|---|---|
| `agent_grant.grant_class` | blocking_read |
| `agent_grant.holder_keys` | the run that asked |
| `agent_grant.task_key` | the task of G |
| `agent_grant.record_ids` | exactly the hidden blocking records of F, nothing else |
| `agent_grant.label_set` | the labels of those records |
| `agent_grant.allowed_sources` | none: it opens stored records, not a source |
| `agent_grant.allowed_actions` | read |
| `agent_grant.parent_grant_id` | G |
| `agent_grant.for_fact_id` | F |
| `agent_grant.authorized_by` | the id of the owner's standing decision (D1) |
| `common.depends_on` | G, the root grant and the entitlements used |
| `rule.ends_at` | the same as G |

The answer then holds F, its marks, and the blocking records in full. The `agent_action` lists them in `agent_action.records_served`.

- **F stays in doubt.** Seeing the cause does not clear it.
- **One step only.** A blocking_read grant can never be the parent of another. If H is itself doubtful for a hidden reason, the owner is asked.
- **What the agent writes afterwards** carries the labels of every record served to its run under such a grant (gate check G7).
- The owner's daily list shows how many such grants were made, per task.
- **Limit (D5):** at most 5 records per task per day arrive this way. The next one takes the path in 7.5, even if the owner's rights cover it.
  The program counts the `agent_grant.record_ids` of the stored blocking_read grants with that `agent_grant.task_key`. Restarting the agent does not reset it.

### 7.4 When the grant ends

At the earliest of: `rule.ends_at`; G ending or being revoked; the task closing; the owner losing one of the rights; the owner revoking it or the standing decision.
The first and third are E6 and E3. The others are E5, and a grant that is not clear and fresh is refused at once.

### 7.5 If no: ask the owner

1. The program writes one `open_item` of kind access request per hidden record and task, with the record id in `open_item.target_ids`. The owner sees which record and which test failed.
2. The agent receives F marked in doubt, with this text: **"A record you cannot read puts this in doubt. The owner has been asked."** It also gets the open item's id, but not the record's type, labels, source or content.
3. F cannot be used in a report. The agent stops that line of work and waits.
4. The item closes when the test passes (the grant is then made), when the doubt clears, or when the owner accepts the cause.

The same path applies when the blocking object is known only by its identifier because no one here can read it at the source.

### 7.6 Access is prepared before the task starts (D6)

Sections 7.1 to 7.5 are the fallback. The normal case is that the working agent already has what it needs.

Three separate parts, so no model grants access by itself:

| Part | Does | Must not |
|---|---|---|
| **Program, first pass** | takes the keys in `ticket.linked_keys` and `task.linked_keys`, follows `common.depends_on`, and runs 7.1 on every fact it reaches. Result: the types, sources, labels and entity keys needed, and every record already causing doubt | show record content to the planner |
| **Planner** (a stronger model, its own run) | adds what the program cannot see: which systems this kind of work needs. One line and one reason per item | do the task, hold the grant, write a grant, or read hidden records |
| **Program, second pass** | checks each item, writes the grants, and only then lets the working agent start | widen an item |

**An item is granted without asking when all hold:**

1. It is a read. Nothing else is ever granted this way.
2. The owner's rights cover it now (the tests in 7.2).
3. It is reached from a linked key, or it is on the access checklist for that `ticket.work_class` and team, which is a `system_rule` the owner approved.
   Something named only in the ticket's own text also counts (D12). The planner quotes the exact words, and the grant is marked as coming from ticket text in the owner's daily list.
4. It names its labels and sources. A whole category, `security` and `personal` included, is allowed (D13), with one stop (D14): if ticket text is the only reason for a whole `security` or `personal` category, the owner is asked first. The planner may still narrow it with `agent_grant.scope_keys` or `agent_grant.record_ids`.

The grant is of class task_read, with `agent_grant.prepared_by_run` = the planner's run and `agent_grant.authorized_by` = the standing decision (D6).
A grant that rests on ticket text has `agent_grant.text_claim_id` = the `claim` holding the quote.
A new record inside the granted categories is readable at once, so it does not use up the limit in 7.3.

**Everything else goes to the owner in one batch, before the task starts.** The task can start without it if the owner says so.

**How the planner gets better:** each blocking_read grant during a task is a planning miss, and each prepared item never served is excess.
Both are counted per kind of work. A repeated miss or excess becomes a proposed checklist change, which only the owner can approve.

---

## 8. Upkeep

### 8.1 Checks a program runs

| Check | Rule | Every | Fails when | On failure |
|---|---|---|---|---|
| Source alive | newest pass per `source_check.operation` | source cycle | E9 fires | records read unchecked; one open item per source |
| View complete | look up every key in `source_profile.probe_keys` | each pass | any is not found or not permitted | `coverage.probe_passed` = false |
| Gone at source | E8 | each pass | "not visible" | one open item per source |
| Rebuild | recompute derived facts; compare hashes | 7 d (assumption) | any difference | one open item; derived facts not served |
| Sample against live | re-read 50 (assumption) random facts per type | 7 d (assumption) | more than 2 percent (assumption) differ | one open item; owner decides |
| Planted event | store a marked test `alert` on a test key | 7 d (assumption) | the mark is missing on the next read | one open item, first in the daily list |
| Row check | list facts that changed with no section 5 row firing | 30 d (assumption) | any | one open item per event kind |

Each check is stored as a `run` with its own `run.job_key`. If the newest one is older than its interval, or `run.result` is not ok, an open item of kind check failed is raised.

### 8.2 The re-read queue

One re-read per chain per cycle. If more than 20 (assumption) chains of one source wait, one full pass replaces them. For a source that E9 marks unusable, only one retry per cycle is queued.

| Order | What |
|---|---|
| 1 | anything that shares a key with, or was asked for by a run on, an open `ticket` or `task` with `ticket.work_class` or `task.work_class` = incident (D2) |
| 2 | `entitlement` and `account` |
| 3 | facts in doubt that a running agent was served (`agent_action.records_served`) |
| 4 | facts cited by an unaccepted `verdict` or named in `open_item.waits_on` |
| 5 | everything else, oldest `read.read_started_at` first |

A doubtful fact is read **at once, and again** when the settling time has passed. Only the second read can clear it.
A run gets one notice per chain, however many causes arrive.

### 8.3 The due list

It holds one line per chain for `ends_at`, `review_by`, `check_on`, `due_at` and `last_working_day` inside the warning window: 7 d (assumption); 30 d (assumption) for credentials and licences.
Only current records count, so a replaced or ended record leaves the list by itself.
If the daily list is over its limit, the overflow is shown as a count with a link. It is never dropped silently.

### 8.4 Open items

**Decisions (D9):** an agent may draft a decision only as a proposed `open_item` of kind question. It counts when the owner confirms it in a place agents cannot write to, which stores the `decision`. Chat text and answers picked in chat are claims until then.
A decision by someone else, such as a manager, is stored the same way: the owner confirms it, `decision.decider_key` names who decided, and `decision.recorded_where` names where they said it.

**Weekly review (D16):** a program computes the measures in `weekly-review.md` from stored records and opens one item per measure past its trigger. Decisions listed there carry a `decision.check_on`. When it passes, an item is raised and the rule keeps working. `decision.review_by` is different: it ends the decision.

Every item has an `open_item.closing_condition`. The program closes it when the condition is met; "owner decides" closes only by a `decision`.
An item of kind secret found closes only when a `change_event` of class credential names the key in `open_item.waits_on`, or the owner decides. A purge alone does not close it.

---

## 9. Where a model may act

### 9.1 A model may propose

| Proposal | Stored as |
|---|---|
| a statement with its exact quote, and optionally subject, attribute and value | `claim` |
| "these two concern the same thing", "this may be the cause" | `claim`, role hypothesis |
| a judgement citing record ids | `verdict`, unaccepted |
| a gap, question or assumption | `open_item`, state proposed |
| an extra label | accepted only if it adds `security` or `personal` |

A model must not: choose a type; set a time, source, coverage or status; write a reading, evidence, derived fact or grant;
decide between sources; remove a label; join two keys; approve, accept, retract, hold, purge or close anything; turn a claim into a fact.

### 9.2 The gate: checks before anything is stored

In this order. The first failure refuses the record and logs the reason, never the refused value.

| # | Check | Applies to |
|---|---|---|
| G1 | `common.type` is in the register and the writer in `common.written_by` may write it (1.6) | all |
| G2 | the fields equal the type's schema | all |
| G3 | every id in `common.depends_on`, `claim.quoted_record_id` and `decision.target_ids` exists and is not deleted; for a model, it was also served to its run (`agent_action.records_served`) | all |
| G4 | `claim.quoted_span` is exactly the text from `claim.span_start` to `claim.span_end` of the quoted record | claims |
| G5 | a key proposed by a model already exists on a stored record; otherwise it moves to `common.unresolved_keys` and an open item is raised | model proposals |
| G6 | no text matches the secret patterns. On a match, one open item of kind secret found is raised, without the value | all |
| G7 | `common.labels` = labels of all cited records, plus those of every `security` or `personal` record served to the run, plus an allowed extra. `restricted` and `secret` are always refused | all |
| G8 | all times are set by a program and carry a zone; an event of unknown time has an empty `event.occurred_at` and `common.time_basis` = unknown | all |
| G9 | adapter: `common.grant_id` is present, and `common.source_check_id` on everything except the `source_check` itself. Agent: `common.run_id` and `common.grant_id`. The grant is current | adapter, agent |
| G10 | a derived fact or a verdict that says "none", "no" or a count, and rests on `evidence` or `coverage`, passes 3.7 | rule engine, agent |
| G11 | `common.id` already exists: nothing is stored, and that is not an error | all |
| G12 | a verdict cites at least one reading, event or derived fact, not only claims | verdicts |
| G13 | a model's `open_item.item_state` is proposed | open items |
| G14 | one `common.chain_key` of an `E0` type arrives with two different bodies: both are kept and an open item is raised | events |
| G15 | a task_read grant allows only read, names its labels and sources, and names a current standing decision | rule engine |

A row refused while an adapter reads adds one to `coverage.refused_count`, so the read is not complete.
In the first version, any request with `agent_action.effect` = write is refused and logged with `agent_action.outcome` = refused.

---

## 10. Three worked examples, replayed by hand

Settling time is 15 min and delivery delay is 0 in all three (both assumption).

### 10.1 A count read through a partial view (first version)

1. An adapter counts incident rows with account Q. It writes a `source_check` (pass, ok), `evidence` EV1 (attribute `record_count`, value 67) and `coverage` CV1.
2. The probe looks up incident N, a key in `source_profile.probe_keys`. The answer is "no permission", so CV1 has `probe_passed` = false.
3. EV1 is not complete (3.7). It is served as "visible count 67, total unknown".
4. The rule for `open_count` needs a complete view. It does not run.
5. An agent proposes "no incidents since November". **G10 refuses it.** It proposes an open item instead, and that passes.
6. "Is there a ticket for alert A?" The stored alert has incident N in `alert.linked_keys`.
   Answer: "incident N is linked, as read at that time; its content is not readable". No "open a new ticket" task results.
7. Later a `change_event` of class right gives Q the role. **I8** puts Q's `entitlement` in doubt. It is read at once and again after 15 min, and is then clear.
   The adapter's own grant does not rest on that record, so the re-read is not blocked.
8. The next pass has a different scope and `probe_passed` = true. EV2 replaces EV1, `open_count` is computed, and the open item closes (source passed).

*Fixed from version 1:* the link was a `relationship`, which is not in the first version. The view flag was changed after storing.

### 10.2 A new alert overturns what was known (first version)

1. Ticket text says "the file permission was removed from App A". Stored as `claim` C1: attribute `high_grant_count`, value 0. Support: unverified.
2. 09:00. `application` S1 is read: no such grant. The rule writes `derived_fact` F1 = 0, resting on S1 for `app_grants`. C1 becomes supported.
3. 09:05. Run X, on an `internal` task, is served F1. F1 and S1 are assumed to carry only `internal` here.
4. 10:41. An `alert` A arrives, category app_permission, key App A, labels `security`, event time 10:38.
5. **I2, T1:** S1 began at 09:00, before 10:53. S1 is in doubt, F1 follows (E5), and C1 falls back to unverified. Run X gets one notice.
6. **Section 7:** run X opens F1. The cause is A, and X's grant lacks `security`, so A is hidden. The owner's root grant and rights cover it.
   A blocking_read grant for exactly A is written. X receives F1, "in doubt", and alert A in full.
7. 10:42. The first re-read S2 shows one more grant. S2 replaces S1, and F2 = 1 replaces F1. S2 began before 10:53, so S2 and F2 are **still in doubt**.
8. The audit record is read: `change_event` CE1, class right, event time 10:38. **I8** gives the same limit, 10:53, so the doubt does not grow longer.
   Run X opens F2. CE1 is now a hidden cause too, so a second grant for exactly CE1 is written.
9. 10:53. The second re-read S3 shows the same grants. S3 is clear. F2 rests on S2; the newest record of that chain is S3, with the same value, so **F2 holds** and is clear. C1 is contradicted.
10. The agent proposes verdict V1, "known vendor integration, harmless", citing S3, CE1 and A. Its labels include `security`.
11. The owner accepts it with a `decision`: kind accept, target V1, applies to past. V1 is kept forever.
12. Next night S4 shows the same grants. Nothing changes. A month later the app loses the grant. V1 still stands, because it is about the past.
13. The task closes, and run X's two extra grants end.

*If the owner's right to read alerts had ended:* step 6 gives the text of 7.5 and an access request. F1 stays unusable.

*Fixed from version 1:* the audit record stored after the re-read put the new reading in doubt again. An unchanged nightly reading would have put V1 in doubt.
Run X could cite the audit record without ever having been allowed to read it.

### 10.3 A right that ends, a gated step, and a stale mirror

**The right that ends (first version)**

1. `entitlement` EN1: the owner, role Ro, mode eligible, ends on day D. Grant GR1 for this sprint rests on EN1.
2. From D minus 7 d (assumption), EN1 is on the due list.
3. On day D, E6 ends EN1. E5 puts GR1 in doubt, so every request under GR1 is refused, and so is every blocking_read grant resting on EN1.

**The stale mirror (first version)**

4. "Is App B's secret expired?" `evidence` EV3, attribute `credential_end`, comes from a copy loaded 128 days ago.
   Its `copied_at` says so, so E1 makes it unchecked, although it was read a minute ago. A report may say "expired, unchecked since August", never "expired" alone.
5. A query to the issuer, EV4, returns two end dates: one passed, one ahead. The rule for `can_sign_in_as` gives true. The old statement was right about one secret and wrong about the app.

**The gated step (later, needs writing)**

6. An agent asks for "set F on", which needs the event "notice sent" and the owner's approval. In the first version this is refused, because it is a write.
7. Later: "notice sent" in a ticket is only a claim. The gate needs a `message` record. Without it, refused.
8. With the message stored, F is read again and is off. `approval` AP1 is bound to the action's hash. The action runs and stores `approval_id` = AP1, which ends AP1 (E3). A second use is refused.
9. The action has F in `objects_written`. **I17** puts the earlier reading in doubt. The re-read after the settling time shows F on.

*Fixed from version 1:* the approval was marked used by editing it. The secret and the setting used types that are not in the first version.
The age of the copy itself was stored nowhere except on register rows.

---

## 11. Volumes seen

Counts from the handover files, read on 2026-12-22 and not re-checked. They size the system and drive no rule.

| Type | Count |
|---|---|
| `alert` | 4,136 in total, 1,127 in the last month |
| `ticket` · `task` | 599 visible, 341 open · about 1,040 ids issued |
| `account` · `entitlement` | 200, 142 enabled · 46 role rows, 1,088 seat rows, about 30 eligibilities |
| `application` | 77 registrations, 28 services |
| `run` | 53 agent session files; job runs unknown |
| sign-in, access and web logs | unknown |

---

## 12. Open points

| # | Point | Blocks the first version? |
|---|---|---|
| 1 | Answered by D5 and D6: automatic within a daily limit, and prepared beforehand | closed |
| 2 | Default D10: delivery delay is measured for twelve sources (`measured-delays.md`). Settling time is not | yes: a source without values reads unchecked |
| 3 | Default D11: 26 h (assumption); 1 h (assumption) for ticket and feed status | closed unless the owner objects |
| 4 | Who keeps the alias list for people, accounts and devices | no: unlinked things stay separate and raise open items |
| 5 | Answered by D7 | closed |
| 6 | What mismatch rate in the sample check makes a source untrusted | no |
| 7 | Answered by D8; the periods are in 3.6 | closed |
| 8 | Answered by D9. D1 to D9 themselves must be confirmed once as `decision` records when the first version starts | closed |
| 9 | Whether a policy past its review date still applies, and whether a draft binds an agent | no |
| 10 | Whether a re-check inside the settling time is enough for a change that only removes rights | no, but before writing starts |
| 11 | Which old memory and instruction lines are still in force; whether past agent sessions are loaded | no: start from today |
| 12 | Where employment status may come from | no |
| 13 | Whether shell output is stored, or only hashes | no |

---

## 13. What this register does not prove

- No rule was run. The examples are paper walks, and the check script reads names, not meaning.
- Source times, completeness and "not found" answers are inputs. A source that lies, or an attacker who sets an early event time, can hide a change.
- Section 5 is hand-written. Nothing proves no row is missing; the row check (8.1) only finds gaps afterwards.
- In the first version, late sign-in and access rows are not stored. They are noticed only when the query is repeated.
- Labels protect what is written into this store. They do not stop an agent from repeating a blocking record somewhere else, such as in a ticket or a chat.
- An agent could open many doubtful facts to collect restricted-view records. The limit in 7.3 slows this per task and the daily count shows it; many tasks together could still collect a lot.
- The planner can be wrong. Ticket text may widen read access (D12), so whoever writes a ticket can steer what an agent reads, within the owner's rights. A whole `security` or `personal` category asked for by ticket text alone needs the owner's yes (D14). Smaller requests from ticket text do not, so several of them could still add up; the daily list shows them afterwards.
- An agent that has read a blocking record cannot forget it. Ending the grant stops new reads only.
- A quote check proves the words exist, not that they are true.
