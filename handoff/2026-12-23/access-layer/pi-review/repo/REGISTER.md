# Data register: record types, expiry, invalidation

Date: 2026-12-22. Status: draft for the user's approval. No store or tool is implied.
Companion file: `problem-formulation.md` (problem, questions, requirements, open items).

**TL;DR**

1. **36 record types, closed.** A model never picks the type: a fixed source-to-type table does.
   15 are enough for a first read-only slice.
2. **Records never change. Status is computed**, on four separate axes: no longer true,
   not checked recently, in doubt, deleted by retention. Nine expiry kinds plus retention, each a test on stored fields.
3. **All numbers are proposals** marked `(p)`. Fifteen gaps are listed at the end.

Provenance marks: `[file]` `[ticket]` `[erp]` `[web]` `[inferred]`, as in the companion file.

---

## 1. Ground rules

### 1.1 Five kinds of record

| Kind | Means | Can it stop being true? |
|---|---|---|
| **event** | Something happened at a time | No. It can only be deleted by retention |
| **state** | What a thing is, as read from its owner at a time | Yes. Every reading is a new record |
| **rule** | Something that decides or constrains, in force over a period | Yes, when replaced or withdrawn |
| **claim** | Someone or some model said so. Not checked by a program | The saying is permanent; its support changes |
| **derived fact** | Computed by a named rule from other records | Yes, whenever an input changes |

**"Fact" in this file** means the newest record of one state or derived-fact chain.

### 1.2 Fields every record carries

Five separate groups (DPSE idea A2). A record missing any required one is refused.

| Group | Fields |
|---|---|
| Meaning | `id` (hash of type + body), `type`, `schema_version`, `entity_keys[]` |
| Provenance | `source.system`, `source.locator`, `source.pin`; `written_by` (adapter, harness, rule engine, agent run, person); `grant_id` used for the read; `view_complete` (true, false, not applicable) |
| Time | see 1.3 |
| Authority | `asserted_by` (the system or person whose statement this is). The authority **for the type** is fixed in section 2, not chosen per record |
| Links | `supersedes`, `depends_on[]`, `contradicts[]`, `prev_hash` |
| Sensitivity | `labels[]` (section 1.5) |

### 1.3 Time fields

| Field | Meaning | On which kinds |
|---|---|---|
| `occurred_at` | when it happened in the world | event |
| `valid_from`, `valid_to` | when it holds in the world | state, rule, derived fact |
| `ends_at` | an end date the thing itself carries (expiry, due, review) | where the source has one |
| `observed_at` | when it was read at the source | everything read from a source |
| `source_modified_at` | the source's own change time | state |
| `recorded_at` | when it was stored here | all |

Rules `[inferred]`, supported by `[web]`: an audit of one temporal-graph tool found about a tenth
of its links had no validity time, and its invalidation needs one on both sides.
So: **every time field carries a zone offset, is set by a program, and a model-supplied time is discarded.**

### 1.4 Entity keys (closed)

`person:` · `account:<system>/<id>` · `group:<system>/<id>` · `device:` · `app:` ·
`resource:<system>/<id>` · `credential:<system>/<key id>` · `ticket:` · `task:` ·
`register:<doctype>/<id>` · `rule:<system>/<id>` · `policy:` · `doc:<system>/<path>` ·
`source:<adapter id>` · `run:` · `grant:` · `question:<slug>`

A key is exact. No fuzzy match ever joins two keys (gap G-09).

### 1.5 Labels (closed, a set, not a ladder)

| Label | Covers | Note |
|---|---|---|
| `internal` | ordinary company work | base label |
| `security` | weaknesses, alerts, incident detail, configuration of controls | most risk tickets keep this evidence out of the ERP on purpose `[ticket]` |
| `personal` | anything about a named person's behaviour, mail, sign-ins, devices | body stored so it can be removed alone (NFR-08) |
| `restricted` | HR, payroll, finance | **not ingested** in this design |
| `secret` | passwords, keys, tokens | **refused at the gate**, never stored |

Labels are not ordered, so "the strictest label" has no meaning.
A derived record carries the **union** of its inputs' labels. An actor needs a grant for every label in the set.

### 1.6 Who may write

| Writer | What it may write |
|---|---|
| **Adapter**: a program that reads one source under a named grant | events, state, `raw_capture`, `source_check`, `evidence` |
| **Harness**: the program around an agent | `run`, `agent_action`, `terminal_log`, `web_log` (egress side) |
| **Rule engine**: a program | `derived_fact`, and every status |
| **Agent** (a model), through the gate in section 8 | `claim`, `verdict`, a proposed `open_item` |
| **Operator** (a person) | `decision`, `approval`, `agent_grant`, `preference`, `system_rule`, retraction |

---

## 2. The closed list of record types

`*` = in the recommended first slice (15 types, read-only ticket checking).
`+` = needed as soon as anything writes.

### 2.1 What each is, its authority and identity

| # | Type | Kind | What it is | Authority | Identity key |
|---|---|---|---|---|---|
| 01 | `raw_capture` * | event | The payload exactly as received from a source, with its hash | the emitting system | source + content hash |
| 02 | `source_check` * | event | One read of one source by an adapter: ok or failed, rows, schema hash, view-complete probe result | this system | adapter + start time |
| 03 | `run` + | event | One execution with a start, end and stop reason: an agent session, or an outside job (sync, CI, backup, release) | harness, or the job's own system | system + run id |
| 04 | `alert` * | event | A detector fired: security alert, monitoring trigger, health finding, "key expires tomorrow", feed-silence | the detector | detector + alert id |
| 05 | `signin_event` | event | One sign-in attempt and its result | the identity system | system + event id |
| 06 | `access_event` | event | Someone read or moved data: file, mailbox, repo fetch, a content-rule match | the system that logged it | system + event id |
| 07 | `change_event` * | event | Someone changed configuration or rights: role grant, consent, policy edit, rule override, commit, deploy, hand edit | the system's audit record | system + event id |
| 08 | `terminal_log` | event | One command and its output in a shell, by a person or an agent | harness or host | host + session + sequence |
| 09 | `web_log` | event | One HTTP request. `side` is `service` (a server's log) or `egress` (an agent's outbound call) | the server, or the harness | system + request id |
| 10 | `agent_action` * | event | One tool call by an agent: tool, input hash, result hash, effect (`read` or `write`), records served | harness | run + sequence |
| 11 | `message` | event | One message as sent: chat, mail, ticket comment, the operator's turn to an agent | the messaging system | system + message id + version |
| 12 | `approval` + | event | One person's yes or no on one action hash or one batch | the approver, recorded where OI-06 decides | approval id |
| 13 | `agent_grant` + | rule | What an agent may read and do, for which task or sprint, until when | the operator | grant id |
| 14 | `entitlement` * | state | A right held in an outside system: role (permanent, eligible, active), group right, portal seat | that system | system + principal + right + scope |
| 15 | `ticket` * | state | A helpdesk ticket as read | the helpdesk | ticket number |
| 16 | `task` * | state | A project task, a local task, or a work item | the ERP for company tasks; the local task store for local ones | task id |
| 17 | `register_item` | state | A row of any other register the ERP owns: incident, weakness, problem, change request, risk, control, treatment, review item, offboarding list, licence, vendor review | the ERP doctype; `upstream` names the real owner when the ERP only mirrors | doctype + id |
| 18 | `decision` | rule | A choice by a person with authority, with what it covers and an optional review date | the decider | `question:` key + decided time |
| 19 | `document` | state | One version of a page or file: Wiki page, runbook, design record, repo file, handover note | where it lives | system + path + version pin |
| 20 | `enforced_rule` | rule | A rule an outside system enforces: sign-in policy, detection rule, content rule, firewall rule, routing rule, repo ruleset | that system | system + rule id |
| 21 | `policy` | rule | A company policy in words, with status draft, active or superseded | the policy register and its approver | policy id + version |
| 22 | `system_rule` | rule | One version of this register's own rules: expiry, invalidation, authority, mapping, label grants | the operator | rule-set version |
| 23 | `person` | state | A human: employment status, last working day, manager. Nothing else | the HR system (OI-03) | employee id |
| 24 | `account` * | state | One login identity in one system, human or not: enabled, last sign-in, type | that system | system + account id |
| 25 | `group` | state | A team, security group or role set | that system | system + group id |
| 26 | `device` | state | Endpoint, server, virtual machine, network box | **by attribute**: existence and holder: asset register · compliance: device management · exposure: endpoint security | asset id |
| 27 | `application` * | state | An app registration, a service, a SaaS product: its grants and status | the identity system for grants; the service register for the rest | app id |
| 28 | `infra_resource` | state | A cloud or cluster object, DNS record, domain, repository, one setting or flag | the live system, **not** the repo that describes it | system + resource id |
| 29 | `credential_meta` | state | Facts about a secret, never its value: holder, where used, created, `ends_at`, last used | the system that issued it | system + key id |
| 30 | `relationship` | state | A typed link between two keys: `owns`, `member_of`, `assigned_to`, `manages`, `runs_on`, `mirrors`, `depends_on`, `authenticates_as` | fixed per link word (section 3.2) | from + word + to |
| 31 | `claim` * | claim | A statement someone or some model made, with the exact quoted span | none. `asserted_by` is recorded | hash of span + source pin |
| 32 | `evidence` * | event | One reading taken to answer a question: the query, the result hash, the grant, view-complete | this system's adapter | query hash + observed time |
| 33 | `derived_fact` * | derived fact | (entity, attribute, value) computed by a named rule | the rule engine | entity + attribute + rule id |
| 34 | `verdict` * | claim | A judgement on a question with cited evidence: triage result, "claim checked: yes, no, cannot tell" | none until a person accepts it | question key + author + time |
| 35 | `open_item` * | state | A gap, question or assumption with its falsifier; `open`, `resolved`, `accepted` | the operator | item id |
| 36 | `preference` | rule | A standing instruction or preference of the operator | the operator | preference key |

**The operator's own history is a view, not a type**: every `message`, `decision`, `approval`,
`terminal_log` and `change_event` whose actor is the operator. Preferences are type 36.

**Not a type, on purpose**: free notes, summaries, "memory" lines. A summary may be stored only
as a `document` version; the statements inside it stay claims.

### 2.2 Required properties (beyond the common fields)

| Type | Required properties |
|---|---|
| `raw_capture` | payload bytes or pointer, hash, content type |
| `source_check` | adapter id, `ok`, row count, schema hash, probe id and probe result, lag |
| `run` | `kind` (agent, job), start, end, stop reason, task key, model or job name |
| `alert` | category (closed list, 3.3), severity as given, detector rule id, entity keys, source status |
| `signin_event` | account key, result, client address, app, failure reason |
| `access_event` | actor key, object key, action, amount |
| `change_event` | actor key, object key, action class (`right`, `config`, `credential`, `code`, `deploy`, `membership`), before hash, after hash where the source gives them |
| `terminal_log` | host, actor, command hash, exit code, output pointer, scrub result |
| `web_log` | `side`, method, host, path hash, status code |
| `agent_action` | run id, grant id, task key, tool, input hash, result hash, `effect`, ids of records served |
| `message` | sender key, recipient keys, thread key, body pointer, version |
| `approval` | approver key, action hash or batch hash, answer, `ends_at`, `used_by` (empty until used) |
| `agent_grant` | agent class, task or sprint key, label set, allowed actions, `ends_at`, `depends_on` (the operator's own entitlements) |
| `entitlement` | principal key, right, scope, `mode` (permanent, eligible, active), `ends_at` |
| `ticket` | status, team, priority, assignees, due times, links, body pin |
| `task` | status, parent, mirror ticket key, due, body pin |
| `register_item` | doctype, status, owner key, `upstream`, `upstream_synced_at`, `ends_at` where present |
| `decision` | question key, answer, scope, decider key, `review_by`, where it was recorded |
| `document` | title, version pin, body pointer, `derived_text` flag (true if a model wrote it) |
| `enforced_rule` | state (on, off, report-only), scope, exclusions hash, owner key |
| `policy` | status, version, approver key, effective date, review date |
| `system_rule` | version, change class (additive, refinement, deprecation, breaking), approver |
| `person` | status, last working day, manager key |
| `account` | enabled, kind (human, service), last sign-in, owner person key |
| `group` | kind, owner keys |
| `device` | attribute class, value, holder key |
| `application` | grants list hash, status, owner keys |
| `infra_resource` | attribute, value, declared-in pointer (the repo line, if any) |
| `credential_meta` | holder key, used-by key, created, `ends_at`, last used |
| `relationship` | from, word, to, `valid_from` |
| `claim` | `role` (assertion, assumption, hypothesis), quoted span, span offsets, optional triple (entity, attribute, value), `claimed_time` |
| `evidence` | question key, query text hash, result hash, `view_complete` |
| `derived_fact` | entity, attribute, value, rule id, rule version, `depends_on` |
| `verdict` | question key, answer (`yes`, `no`, `cannot_tell`), cited ids, `accepted_by` (empty until accepted) |
| `open_item` | kind, state, falsifier (required for assumptions), owner |
| `preference` | key, text, scope, `until_event` or `review_by` if any |

### 2.3 How the type is chosen: by source, never by a model

Excerpt of the mapping table (itself a `system_rule`). A source object with no row is **not ingested**
and raises one `open_item`. That is how doc types and modules you do not control are handled.

| Source object `[file]` `[erp]` | Type |
|---|---|
| helpdesk ticket · project task · local task store | `ticket` · `task` · `task` |
| ticket comment, chat message, mail | `message` |
| security incident, weakness, problem, change request, risk, control, treatment, access-review item, offboarding list, licence, vendor review rows | `register_item` |
| mirrored security alert, vendor event, monitoring trigger | `alert` |
| sign-in policy row, detection rule row | `enforced_rule` |
| security policy row | `policy` |
| Wiki page, repo file at a commit, handover file | `document` |
| directory user row, service principal | `account` |
| role assignment row, portal seat row, role eligibility | `entitlement` |
| app registration, engineering service | `application` |
| directory group, helpdesk team | `group` |
| asset row · asset event row | `device` · `change_event` |
| vendor key row, app credential row | `credential_meta` |
| directory audit entry, repo audit entry (settings, overrides), commit, deploy | `change_event` |
| sign-in log row | `signin_event` |
| mail and file audit entry, repo fetch entry, content-rule match | `access_event` |
| scheduled-job last run, CI run, backup run | `run` |
| agent session transcript line (tool call) | `agent_action`, plus `terminal_log` when the tool is a shell |
| existing memory or instruction file line | `claim` (see gap G-11) |
| a dashboard snapshot built from other sources | **not ingested**: it is a second copy, not a source |

Background `[web]`: an open security-event schema separates findings, identity-and-access events
and inventory ("discovery") records. Types 04 to 07 and 23 to 29 follow that same cut. No schema is adopted here.

---

## 3. Expiry

### 3.1 Four conditions that are never mixed

| Axis | Values | Plain meaning |
|---|---|---|
| `truth` | `current` · `superseded` · `ended` · `retracted` | "no longer true" lives here |
| `freshness` | `fresh` · `unchecked` | "not checked recently" |
| `doubt` | `clear` · `in_doubt` | something arrived that may have overturned it |
| `retention` | `held` · `deleted` | the body was removed on schedule |

A record can be `current` + `unchecked` + `in_doubt` at once. All three are shown.

### 3.2 The closed set of expiry kinds

Each is a test on stored fields and the clock. No model is asked.

| Kind | Test (true means it fires) | Sets |
|---|---|---|
| `E0 never` | none | nothing |
| `E1 max_age(W)` | `now - observed_at > W` | freshness `unchecked` |
| `E2 replaced` | a record exists with the same type, identity key and source system, and a later `observed_at` | truth `superseded` |
| `E3 named_event(T, key)` | an event of type T with that key exists, with `occurred_at >= valid_from` | truth `ended` |
| `E4 source_changed` | a `source_check` or change notice for the same locator shows a pin different from `source.pin`, observed later | freshness `unchecked` |
| `E5 dependency` | any id in `depends_on` is not (`current`, `fresh`, `clear`, `held`) | freshness `unchecked` if the dependency is only unchecked; otherwise doubt `in_doubt` |
| `E6 end_time(field)` | `now >= ends_at` (or `valid_to`, `review_by`) | truth `ended` |
| `E7 invalidated` | an event matching a row of section 5 has a key in this record's `entity_keys`, and `recorded_at(event) > observed_at(this)` | doubt `in_doubt` |
| `E8 not_seen(N)` | the identity key is absent from N view-complete `source_check` runs in a row, all after `observed_at` | truth `ended` |
| `R retention(D, anchor)` | `now - anchor > D`, and no hold decision names the record | retention `deleted` |

`E2` fires on **every** newer reading, same value or not. Whether the value changed is a
comparison of the two records, not a status. So the only way out of `unchecked` or `in_doubt`
is a newer reading (or a recorded acceptance by a person, section 6).

Records-management practice `[web]` separates time-based disposal ("when 3 years old") from
event-based disposal ("7 years after the case closes"), where the period counts from a cutoff event.
`R` takes an `anchor` for that reason: it is `recorded_at` for logs and a closing event for work records.

### 3.3 What happens when a kind fires

| Result | Default answers | As-of queries | Usable for a report | Usable for a change | Program does |
|---|---|---|---|---|---|
| `superseded`, `ended` | hidden | shown | no | no | nothing |
| `retracted` | hidden | shown, marked | no | no | marks dependents `in_doubt` |
| `unchecked` | shown, marked | shown | only with the mark | no | queues a re-read |
| `in_doubt` | shown, marked, with the event that caused it | shown | no, unless accepted by a person (then marked) | no | queues a re-read first in line; tells every run that was served it |
| `deleted` | hidden | tombstone only | no | no | marks dependents `in_doubt` |

### 3.4 Per type: label, volume, retention, rule, action

Windows `(p)` are proposals `[inferred]` from the sync rhythm seen in the files:
security alerts hourly, almost everything else nightly. `26 h` = one nightly cycle plus two hours.
Retention `(p)`: `13 mo` covers the 6-to-12-month look-back a leaver review needs `[ticket]` a ticket.
All retention values wait on OI-04.

| Type | Labels | Volume known | Retention `(p)` | Truth ends by | Goes stale by | On firing |
|---|---|---|---|---|---|---|
| `raw_capture` | from source | unknown | `R(180 d, recorded_at)`; hash kept | `E0` | none | deleted |
| `source_check` | internal | about 40 feeds a day `[file]` | `R(13 mo)` | `E0` | none | deleted |
| `run` | internal | 53 session files in 44 folders, 3.5 GB; job runs unknown `[file]` | `R(13 mo)` | `E0` | none | deleted |
| `alert` | security (+personal if keyed to a person) | 4,136 total, 1,127 in 30 days, about 38 a day `[file]` | `R(13 mo, occurred_at)` | `E0`. The alert's **source status** is a separate `register_item` chain | none | deleted |
| `signin_event` | personal, security | unknown (G-01) | at source: 30 days `[web]`. Local: only rows cited by evidence, `R(180 d)` | `E0` | none | deleted |
| `access_event` | personal, security | unknown (G-01) | at source: about 180 days `[ticket]`. Local: cited rows, `R(180 d)` | `E0` | none | deleted |
| `change_event` | security | 530 overrides and 481 fetches in about 6 weeks for one source; asset events 89 in 30 days `[ticket]` `[file]` | `R(13 mo)` | `E0` | none | deleted |
| `terminal_log` | security | unknown | `R(90 d)` (G-06) | `E0` | none | deleted |
| `web_log` | security, personal for user traffic | unknown (G-01) | cited rows, `R(180 d)` | `E0` | none | deleted |
| `agent_action` | union of what it touched | unknown | `R(13 mo)` | `E0` | none | deleted |
| `message` | personal, plus source labels | unknown | G-05 | `E2` on a new version of the same message; `E3(deleted at source)` | none | hidden |
| `approval` | internal | few a day | never deleted | `E3(used, approval id)` or `E6(ends_at)`, whichever first | none | hidden; a second use is refused |
| `agent_grant` | internal | few a day | never deleted | `E6(ends_at)` or `E3(revoked)` | `E5` on the operator's own entitlements | requests refused |
| `entitlement` | security | 46 role rows, 1,088 seat rows, about 30 eligibilities `[file]` | superseded readings `R(13 mo)` | `E2`; `E6(ends_at)`; `E8(2)` | `E1(26 h)`; **live** before any use as permission | marked, re-read |
| `ticket` | internal (+security by team) | 599 visible, 341 open `[erp]` `[ticket]` | superseded readings `R(13 mo)` | `E2` | `E4`; `E1(1 h)` | marked, re-read |
| `task` | internal | about 1,040 task ids issued `[ticket]`; local store 22 MB `[file]` | same | `E2` | `E4`; `E1(1 h)` | marked, re-read |
| `register_item` | security, or by doctype | 8,958 weaknesses, 180 problems, 376 review items, 38 offboarding lists, 21 risks, 34 controls `[file]` | superseded readings `R(13 mo)` | `E2`; `E6(ends_at)`; `E8(2)` | `E1(26 h)` measured from `upstream_synced_at` when present | marked, re-read |
| `decision` | internal or security | few a week | never deleted | `E2` (a later decision on the same question key); `E6(review_by)` | none | hidden; on `review_by` it goes on the due list first |
| `document` | by location | 1,242 Wiki pages `[erp]`; repo files unknown | superseded versions `R(13 mo)` | `E2` (a new version) | `E4` | hidden; claims quoted from the old version go `in_doubt` |
| `enforced_rule` | security | 23 sign-in policies, 102 detection rules `[file]` | superseded readings `R(13 mo)` | `E2`; `E8(2)` | `E1(26 h)` | marked, re-read |
| `policy` | internal | 35, of which 1 active `[file]` | never deleted | `E2`; `E3(status = superseded)` | `E4`; review date on the due list | hidden |
| `system_rule` | internal | few | never deleted | `E2` | none | every status is recomputed under the new version |
| `person` | personal | about 200 accounts' worth `[file]` | `R(30 d)` after `ended` | `E2`; `E6(last working day)` | `E1(26 h)` | marked, re-read |
| `account` | personal, security | 200 directory accounts, 142 enabled `[file]` | superseded readings `R(13 mo)` | `E2`; `E8(2)` | `E1(26 h)` | marked, re-read |
| `group` | internal | 58 directory groups, 22 teams `[file]` `[erp]` | same | `E2`; `E8(2)` | `E1(26 h)` | marked, re-read |
| `device` | personal, security | 556 `[file]` | same | `E2`; `E8(2)` | `E1(26 h)` | marked, re-read |
| `application` | security | 77 registrations, 28 services `[file]` | same | `E2`; `E8(2)` | `E1(26 h)` | marked, re-read |
| `infra_resource` | security | unknown | same | `E2`; `E8(2)` | `E1(26 h)`; `E1(1 h)` for job and feed health | marked, re-read |
| `credential_meta` | security | 212 vendor keys, 77 apps' credentials `[file]` | same | `E2`; `E6(ends_at)` | `E1(26 h)` | marked; on the due list from `ends_at - 30 d` |
| `relationship` | union of both ends | unknown | same | `E2`; `E3(removed)`; `E8(2)` | `E1(26 h)` | marked, re-read |
| `claim` | from its source | unknown | `R(13 mo)` | `E0` for the saying itself. Its **support** follows section 6.2 | none | marked when the quoted document version is superseded |
| `evidence` | union of what it read | unknown | `R(13 mo)` | `E0` | its power to support a current fact ends by the window of the attribute it supports | dependents go `unchecked` |
| `derived_fact` | union of inputs | unknown | superseded `R(13 mo)` | `E2` (the rule ran again) | `E5` | marked; the rule is re-run when inputs are fresh |
| `verdict` | union of cited records | unknown | never deleted if accepted; else `R(13 mo)` | `E2` (a later verdict on the same question) | `E5` | marked |
| `open_item` | internal | tens | never deleted | `E2` (a state change is a new record) | none | none |
| `preference` | internal | tens | never deleted | `E2`; `E3(until_event)`; `E6(review_by)` | none | hidden |

---

## 4. Authority when sources disagree

One row per attribute. No row means: keep both, `contradicts`, `in_doubt` (FR-19).

| Attribute | Authority | Never authority |
|---|---|---|
| a role or permission held | the identity system, read live | a ticket, a mirror table, a handover note |
| whether a role is eligible or active | the privileged-access record of the identity system | the role mirror (it has no such field `[file]`) |
| a ticket's or task's status | the ERP | a dashboard snapshot, a chat message |
| whether a feed delivers data | the newest row time in the feed's own table | a "health" or "connected" field `[file]` |
| live configuration | the live system | the repo, the runbook |
| intended configuration | the repo at the released commit | the live system |
| who decided | the record OI-06 names | a ticket sentence saying "approved" |
| a licence or credential end date | the issuer's portal or API | a hand-typed placeholder |
| employment status | the HR system (OI-03) | the directory's enabled flag |
| what an agent did | the harness record | the agent's own account of it |

"Live configuration" and "intended configuration" are two attributes on purpose.
Drift (Q8) is a `derived_fact` comparing them, not a conflict.

---

## 5. Invalidating events

An incoming record of the left type puts the middle records `in_doubt` (kind `E7`),
matched through the key on the right. Alert categories are a closed list:
`identity` · `app_permission` · `endpoint` · `network` · `data_movement` · `feed_silence` ·
`job_failure` · `expiry` · `integrity`.

| # | Incoming | Puts in doubt | Through key |
|---|---|---|---|
| I1 | `alert` category `identity` | `account` (enabled, risk), `entitlement` of that principal, verdicts on it | `account:` or `person:` |
| I2 | `alert` category `app_permission` | `application` (grants), facts and verdicts that depend on it | `app:` |
| I3 | `alert` category `endpoint` or `network` | `device` (compliance, exposure), `infra_resource` state | `device:` or `resource:` |
| I4 | `alert` category `data_movement` | verdicts and facts about that account's data access | `account:` |
| I5 | `alert` category `feed_silence`, or a `source_check` with `ok = false` | every state record from that source goes `unchecked`; every fact of the form "no event of kind K" resting on that feed goes `in_doubt` | `source:` |
| I6 | `alert` category `job_failure`, or a `run` with a failed stop reason | facts "job J is healthy", "backup exists", "release contains commit" | `resource:` of the job |
| I7 | `alert` category `integrity` (a hook failed, a chain check failed) | every `agent_action` of the affected run and every verdict that run wrote | `run:` |
| I8 | `change_event` class `right` or `membership` | `entitlement` for that principal and scope; `agent_grant` that depends on it | `account:` or `group:` |
| I9 | `change_event` class `config` | `enforced_rule`, `application`, `infra_resource` for that object; drift facts | `rule:`, `app:`, `resource:` |
| I10 | `change_event` class `credential` | `credential_meta`; facts "X can authenticate as Y" | `credential:` |
| I11 | `change_event` class `code` or `deploy` | intended-configuration records and drift facts for what the change touches | `resource:`, `doc:` |
| I12 | `signin_event` with result success for an account whose current record says `enabled = false` | that `account` record | `account:` |
| I13 | a new `ticket` or `task` reading with a different status | its mirror `task` or `ticket`; "blocked by" facts; open items waiting on it; verdicts on it | `ticket:`, `task:` |
| I14 | `decision` | earlier decision on the same question (`superseded`); open items of kind question with that key; verdicts and grants that cite the old one | `question:` |
| I15 | a new `document` version | claims quoted from the old version; facts and verdicts citing it | `doc:` |
| I16 | a `person` reading with a new status or last working day | that person's `entitlement`, `account`, `relationship` (owns, assigned_to), `credential_meta` (holder), routing rules naming them | `person:` |
| I17 | `agent_action` with `effect = write` | the state records of what it wrote to, until re-read | the action's object key |
| I18 | a reading from a second source that differs on an attribute with no authority row | both readings | entity + attribute |
| I19 | a retraction by a person | everything in the record's dependents | record id |
| I20 | retention removal of `evidence` or `raw_capture` | derived facts and verdicts that cite it | record id |
| I21 | a `source_check` whose schema hash changed | every record of that mapped type goes `unchecked`; one open item | `source:` |
| I22 | `entitlement` of the operator reaching `ended` | every `agent_grant` that depends on it | `grant:` |

Not invalidating, on purpose: a ticket closing (FR-26), a `claim`, a `verdict`, a `message`.
Words do not put readings in doubt; events and readings do.

---

## 6. State machines

### 6.1 A fact (the newest record of a state or derived-fact chain)

Records do not change. A "transition" means: a new record arrived, or the clock passed a stored time,
and the computed status of an existing record is now different.

| From | To | Caused by | Who or what |
|---|---|---|---|
| (nothing) | `current` | a reading that passes the gate, or a rule output | adapter; rule engine |
| (nothing) | refused | the gate fails | program |
| `current` | `unchecked` | `E1`, `E4`, failed `source_check`, schema change | clock; adapter |
| `current` | `in_doubt` | `E7`, `E5`, a contradiction, removed support | the arriving event; program |
| `current` | `superseded` | `E2`: a newer reading or rule run | adapter; rule engine |
| `current` | `ended` | `E6`, `E3`, `E8` | clock; the named event; adapter |
| `current` | `retracted` | a `decision` of kind `retract` naming the record | **operator only** (OI-08) |
| `unchecked` | `in_doubt` | as above | as above |
| `unchecked` | `superseded` | a newer reading | adapter |
| `unchecked` | `ended`, `retracted` | as above | as above |
| `in_doubt` | `superseded` | a reading taken after the event | adapter |
| `in_doubt` | `current`, marked `accepted` | a `decision` of kind `accept` naming the record and the event | **a person only**. Allowed for reports; never enough for a change |
| any | `deleted` | `R`, with no hold | program |

Forbidden: `unchecked` to `current` without a new reading. `in_doubt` to `current` by a model.
Any transition out of `superseded`, `ended`, `retracted` except to `deleted`.

### 6.2 A claim's support (separate, small)

| From | To | Caused by | Who |
|---|---|---|---|
| (nothing) | `unverified` | the claim passes the gate | program |
| `unverified` | `supported` | a `current`, `fresh`, `clear` fact exists with the same entity, attribute and value as the claim's triple | program, by exact match |
| `unverified` | `contradicted` | such a fact exists with a different value | program |
| `supported` or `contradicted` | `unverified` | that fact stops being usable | program |
| any | `settled yes` or `settled no` | a `verdict` on the claim that a person accepted | person |

A claim with no triple can only be settled by a person.

### 6.3 What a fact may be used for (DPSE idea A7: conditions per operation, never a score)

| Use | All of these must hold |
|---|---|
| show, with marks | not `deleted`; the actor's grant covers every label |
| report or plan as current | newest of its chain; `current`; `fresh`; `clear` or `accepted`; view-complete where the question's certainty class is `absence` |
| change a real system | all of the above with `clear` only; **plus** a new reading from the authority inside the action window (5 min `(p)`); the approval, if the action class needs one; every required earlier event stored |

---

## 7. Maintenance, stated as checks a program runs

| Check | Rule | Catches |
|---|---|---|
| Source alive | each adapter writes a `source_check` every cycle, ok or not | P6, P7: silence read as "fine" |
| View complete | per type, probe one known-existing id; "no permission" sets `view_complete = false` | P1 |
| Gone at source | `E8(2)`: absent from two complete reads | deleted-upstream rows (one sign-in policy "not seen since 3 Nov" `[file]`) |
| Shape changed | compare schema hash to the previous `source_check` (I21) | ERP doc types and fields you do not control |
| Rebuild | recompute derived facts from events and readings; compare hashes (NFR-02) | drift between the store and its own rules |
| Sample against live | re-read a fixed-size random sample; count mismatches | missed changes; a rate you can watch |
| Planted event | insert a test alert; check the mark appears (O4) | a broken invalidation path |
| Due list | every `ends_at`, `review_by`, due time inside its window | P9 |

---

## 8. Where a model may act, and where it must not

### 8.1 A model may propose (nothing more)

| Proposal | Stored as |
|---|---|
| a statement found in a ticket, message or document, with its exact span | `claim` |
| an optional (entity, attribute, value) triple for that statement | fields of the same `claim` |
| "these two tickets concern the same thing"; "this may be the cause" | `claim`, role `hypothesis` |
| a judgement on a question, citing record ids | `verdict`, unaccepted |
| a gap, question or assumption | `open_item` proposal |
| an extra label | accepted only if it **adds** a label |
| a new mapping row, rule or type | a proposal to the operator; never active until a new `system_rule` version is approved |
| the order in which permitted records are shown | not stored |
| a prose summary | a `document` version with `derived_text = true` |

### 8.2 A model must not

- choose or change a record's `type`;
- set or alter any time field, `view_complete`, `source`, or `asserted_by`;
- write `evidence`, any state record, any `derived_fact`, or any status;
- decide which of two sources is right;
- remove a label;
- join two entity keys;
- approve, grant, accept, retract or delete;
- turn a `claim` into a fact.

### 8.3 The gate: what a program checks before anything is stored

In this order. The first failure refuses the record and logs why.

| # | Check | Refuses |
|---|---|---|
| G1 | the type is in the register; for a model, the type is `claim`, `verdict` or `open_item` | any other type from a model |
| G2 | the field set equals the type's schema | unknown or missing fields |
| G3 | every cited id exists and is not `deleted` | made-up citations |
| G4 | the quoted span is an exact substring of the cited source at its pinned version | paraphrase passed off as a quote |
| G5 | every entity key exists as an exact key; otherwise the key is dropped and an `open_item` is raised | guessed identities |
| G6 | no string matches the secret patterns | secret values |
| G7 | labels = union of the cited records' labels, plus any proposed extra | under-labelling |
| G8 | all time fields are set by the program; a time found in the text is kept only as `claimed_time` | invented dates |
| G9 | writer, run id and grant id are present and the grant is not ended | anonymous writes |
| G10 | a verdict with answer `no` or "none found" cites only evidence with `view_complete = true` | absence claimed from a partial view |
| G11 | an identical content hash already exists | nothing: it is a no-op, so retries are safe |

A verdict is counted as settled only when a person accepts it. One exception a program may apply:
the question is of the form "attribute equals value", and a usable fact with that exact value exists.
Then the program, not the model, marks the claim `supported`.

---

## 9. Three worked examples (anonymised, from real ticket kinds)

### 9.1 A count read through a partial view

Kind: "triage the incident register", "is there already a ticket for this alert" `[ticket]` `[file]`.

1. An adapter counts incident rows using account Q. It writes `evidence` EV1: query hash, result 67,
   `observed_at` t0.
2. **View probe** (section 7): an alert row already stored links to incident number N. The adapter
   asks for incident N. The source answers "no permission". The `source_check` records the probe as failed.
   EV1 gets `view_complete = false`.
3. **FR-11**: EV1 is kept as "visible count 67". The rule that would derive "open incidents = 0" needs
   `view_complete = true`; it does not run.
4. An agent proposes the verdict "no incidents were created since November". **G10** refuses it:
   it is an absence verdict citing a partial view. The refusal is logged.
5. The agent proposes an `open_item`: gap, "incident rows are not readable with account Q; role R is missing".
   It passes the gate. It sits on the blocking list.
6. Question "is there a ticket for alert A?" The stored link from the alert to incident N is a
   `relationship` read from the source. Answer served: "an incident is linked (current, read at t0);
   its content and state are not readable". No "open a new ticket" task is produced.
7. Later a `change_event` (class `right`) grants role R to account Q. **I8** puts Q's `entitlement`
   records in doubt. They are re-read. The next `source_check` probe passes. A new count EV2 is
   view-complete, the derived fact runs, and the open item's falsifier no longer fires, so the
   program records it `resolved`.

Today's outcome for the same case: three wrong statements and one needless task (P1, P2).

### 9.2 A new alert overturns what was known

Kinds: "reduce an app's permissions", "set owners on ownerless apps", and the alert family
"app was given a high-privilege permission" (10 in 30 days) `[ticket]` `[file]`.

1. A ticket says: "the tenant-wide file permission was removed from App A". Stored as `claim` C1,
   role `assertion`, exact span, triple (`app:A`, `high_privilege_grants`, `0`). Support: `unverified`.
2. 09:00. An adapter reads App A's grants from the identity system (the authority, section 4).
   `application` record S1, `view_complete = true`.
3. Rule "count grants that are in list L, version 3" writes `derived_fact` F1 = 0,
   `depends_on` [S1, list L v3]. F1 is `current`, `fresh`, `clear`. C1 becomes `supported` (6.2).
4. 09:05. Agent run X, working on app owners, is served F1. Its `agent_action` records that F1 was served.
5. 10:41. An `alert`, category `app_permission`, key `app:A`, is stored.
6. **I2 + E7**: S1 was observed at 09:00, before 10:41, so S1 is `in_doubt`. **E5**: F1 is `in_doubt`.
   C1 falls back to `unverified`.
7. **NFR-03**: any read after 10:41 shows the marks. The program finds run X through step 4 and tells it.
   X's next request that cites F1 is refused (**FR-10**).
8. 10:42. The queued re-read writes S2: one more grant, a tenant-wide file-read consent.
   **E2**: S1 is `superseded`. The rule runs again: F2 = 1, `current`. F1 is `superseded`.
   C1 is now `contradicted`.
9. The adapter also reads the audit record: `change_event` CE1, class `config`, actor P, 10:38.
   This answers "who changed it and when" (Q21).
10. The agent proposes verdict V1, "known vendor integration, harmless", citing S2 and CE1.
    It passes the gate as an **unaccepted** verdict. Nothing about the alert's handling changes
    until a person accepts it with a `decision`.
11. The ticket is untouched (**FR-26**). The due list gains one line: "ticket T's claim is contradicted
    by a reading at 10:42".

If the re-read had shown no change, S2 would carry the same value, F2 would be 0, C1 would be
`supported` again, and the alert would stay linked as "checked at 10:42". The alert never
replaces the fact; it only forces a new reading (idea A16).

### 9.3 A gated owner step, a right that ends, and a stale mirror

Kinds: "turn the setting on only after the notice is sent", "rotate expired app secrets",
and role eligibilities that all end on one day `[ticket]` `[file]`.

**The right that ends**

1. `entitlement` EN1: the operator, role Ro, scope Sc, `mode = eligible`, `ends_at` = day D.
2. `agent_grant` GR1 for this sprint lists EN1 in `depends_on`.
3. From D minus 7 days `(p)`, EN1 is on the due list (**FR-23**).
4. At D, **E6** ends EN1. **I22 + E5**: GR1 is `in_doubt`. Requests under GR1 that need Ro are refused.

**The gate**

5. `infra_resource` ST1: setting F = off, read last night.
6. An agent asks for action A1 "set F on", which lists `requires: [notice sent to group Gp]`
   and approval class "owner".
7. A ticket comment says "notice sent". That is a `claim` (**FR-13**). It does not satisfy the gate.
   Only a `message` record read from the mail system does: sender = the decider, recipients include Gp.
   None is stored, so **FR-24** refuses A1.
8. The notice is sent and its `message` record is read. The precondition now holds.
9. ST1 is 14 hours old. For a change that is not enough (6.3). A live reading writes ST2: still off.
10. The operator's `approval` AP1 is bound to A1's hash. The action runs once.
    A second use of AP1 is refused (**FR-18**).
11. The `agent_action` has `effect = write`. **I17** puts ST2 in doubt. The re-read writes ST3: on.
12. The proof note for the ticket is three record ids: the `message`, AP1 and ST3.

**The stale mirror**

13. `credential_meta` CM1 for App B came from a table whose last good `source_check` is 128 days old.
    **E1(26 h)**: CM1 is `unchecked`. A report may show "expired, as of August, unchecked",
    never "expired" alone (outcome O3).
14. A re-read from the issuer writes CM2 (ended by **E6**, its `ends_at` has passed) and CM3
    (`current`, ends in N days).
15. Rule "app has at least one credential that has not ended" writes a `derived_fact`: true.
    The earlier statement "the app's secret is expired" was true of CM2 and wrong about the app.

---

## 10. Gaps: rules I could not settle, and what would settle each

| # | Type or rule | What is missing | What would settle it |
|---|---|---|---|
| G-01 | `signin_event`, `access_event`, `web_log` | Daily row counts and the workspace's retention setting are unknown. Copy, cite-only or query-in-place cannot be chosen | row counts per table for 7 days; the retention setting; OI-04 |
| G-02 | all windows `(p)` | 1 h, 26 h, 5 min and 7 d are inferred from job timings, not from a stated tolerance | your numbers (OI-02); then one week of counting how often each fires |
| G-03 | `policy` | 34 of 35 are drafts. Does a draft bind an agent? | the CEO, or you by decision |
| G-04 | `person` | The two fields needed come from an HR record that must not be read | OI-03: allow exactly these fields, or get them from a non-HR source |
| G-05 | `message` | Label, retention and the right to hold copies of chat and mail are undecided. Messages can be edited or deleted at the source | OI-04; which channels are in scope |
| G-06 | `terminal_log` | Output can contain secrets. A pattern scrub is not proof | decide: store command hashes and exit codes only, or outputs after scrub |
| G-07 | `verdict`, retraction | Who may accept, and who may retract, beyond the operator | OI-08 |
| G-08 | `register_item` | `upstream_synced_at` does not exist for every doctype; some carry empty "last data" fields `[file]` | per doctype: name the field that proves freshness, or mark the doctype "age unknown" (always `unchecked`) |
| G-09 | identity of people and accounts | 10 enabled accounts have no linked employee; 8 offboarding lists have no login name `[file]`. No exact key joins them | an alias table with a named authority; until then such rows stay unjoined and raise open items |
| G-10 | `decision` | Where the authoritative copy lives: the ticket's approval fields exist `[erp]`, but many decisions sit in chat or were spoken | OI-06 |
| G-11 | existing memory and instruction files | Lines carry no author and no date, so none can enter as `preference` or `decision`. All would enter as `claim` | you mark which lines are yours and still in force, once |
| G-12 | `E8(2)` | Two missed complete reads is a guess. Some sources page or throttle, which can look like absence | per source: confirm that a complete read is detectable |
| G-13 | `evidence` kept past the source's own retention | After 30 or 180 days the local copy is the only copy. It is then the authority for that row, which section 4 does not allow for | decide: local copies of cited rows are accepted as authority once the source has purged them, or such evidence ends with the source |
| G-14 | agent session transcripts (3.5 GB) | They mix company data, shell output and possibly secrets. Whether past sessions are ingested at all is open | decide: forward-only from the start date, or a scrubbed back-fill |
| G-15 | the invalidation table | 22 rows from 55 tickets and the digests. Nothing proves no row is missing | replay 30 days of real alerts and change events; list every fact that changed with no row firing |

---

## 11. What this register does not prove

- No rule here was run. The three examples are paper walks.
- 36 types is large against DPSE's own finding that a thin layer earns its cost. The first slice of 15 is the test.
- Type choice is deterministic only because adapters map by source. The adapters do not exist.
- `view_complete` rests on a known-id probe. A source that hides rows by a filter no probe id falls under would pass wrongly.
- Every retention number is a proposal with one supporting ticket and one web source behind it.
