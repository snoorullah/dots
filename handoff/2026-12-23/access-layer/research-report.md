# Knowledge layer: problem and data, checked against research

Inputs read: `/home/snoorullah/Documents/agent-access-layer-2026-12-22/problem-formulation.md` and `.../data-register.md`. Nothing was installed, run or cloned. No product is picked.

---

## 1. The answer in five lines

1. The register is right about the **shape**: five record kinds, immutable records, status computed on four axes, type chosen by source and not by a model. Keep that.
2. It is wrong about **three primitives**: an exact key is not an identity, `view_complete` is not coverage, and a 5-minute live read is not proof that access stopped.
3. "No longer true", "not checked recently", "in doubt" and "deleted by retention" must stay four separate fields; add a fifth value **`unknown`** everywhere, or missing data reads as healthy.
4. Determinism ends at **field correctness**, not at rule execution: the rules run reproducibly on inputs (times, keys, coverage, dependency edges) that no program can verify.
5. Six decisions block the first slice. The costliest is `FR-16` against `FR-09`: a hidden record that makes a visible fact wrong cannot be both invisible and honest.

---

## 2. The closed list of record types

**Every record carries** (unchanged from the register, section 1.2): `id` = hash(type+body), `type`, `schema_version`, `entity_keys[]`; `source.system` / `.locator` / `.pin`; `written_by`; `grant_id`; `asserted_by`; `supersedes`, `depends_on[]`, `contradicts[]`, `prev_hash`; `labels[]`.

**Privacy labels** (closed set, unordered): `internal`, `security`, `personal`, `restricted` (not ingested), `secret` (refused at the gate). A derived record takes the **union** of its inputs' labels.

First slice (15 types, read-only), with the register's authority and identity key:

| Type | Kind | Authority | Identity key | Key extra properties | Time fields |
|---|---|---|---|---|---|
| `raw_capture` | event | emitting system | source + content hash | payload/pointer, hash | observed, recorded |
| `source_check` | event | this system | adapter + start | ok, rows, schema hash, probe result, lag | observed, recorded |
| `alert` | event | the detector | detector + alert id | category (closed list), severity, rule id, entity keys | occurred, observed, recorded |
| `change_event` | event | the source's audit record | system + event id | actor, object, action class, before/after hash | occurred, observed, recorded |
| `agent_action` | event | harness | run + sequence | tool, input/result hash, effect, records served | occurred, recorded |
| `evidence` | event | this system's adapter | query hash + observed | question key, query hash, result hash | observed, recorded |
| `entitlement` | state | the identity system, read live | system+principal+right+scope | mode (permanent/eligible/active) | valid_from/to, ends_at, observed, source_modified, recorded |
| `account` | state | that system | system + account id | enabled, kind, last sign-in, owner | same |
| `application` | state | identity system (grants) | app id | grants hash, status, owners | same |
| `ticket` | state | the helpdesk | ticket number | status, team, assignees, due, body pin | same |
| `task` | state | ERP (or local store) | task id | status, parent, mirror key, due | same |
| `open_item` | state | the operator | item id | kind, state, falsifier, owner | valid_from/to, recorded |
| `claim` | claim | none (`asserted_by` recorded) | hash(span)+source pin | role, quoted span, offsets, optional triple, `claimed_time` | observed, recorded |
| `verdict` | claim | none until accepted | question + author + time | answer, cited ids, `accepted_by` | observed, recorded |
| `derived_fact` | derived | the rule engine | entity+attribute+rule id | entity, attribute, value, rule id+version, `depends_on` | valid_from/to, recorded |

Remaining 21, unchanged in kind and authority: `run`, `signin_event`, `access_event`, `terminal_log`, `web_log`, `message`, `approval` (events); `agent_grant`, `decision`, `enforced_rule`, `policy`, `system_rule`, `preference` (rules); `register_item`, `document`, `person`, `group`, `device`, `infra_resource`, `credential_meta`, `relationship` (states).

**Five types to add** (inference, from research; all five are the repair for a documented failure):

| Type | Kind | Why |
|---|---|---|
| `source_profile` | rule | Per (source, operation): retention history, documented lag, paging mode, partial-result flags, completeness capability, resolve semantics. Unset = `unverifiable`. |
| `coverage` | event | Per read: `complete_from`, `complete_through`, event classes queried, expected producers, scope fingerprint, terminal page reached, known gaps. Replaces the `view_complete` boolean. |
| `alert_episode` | state | Dedup key = hash(detector, rule, resource, qualifier). Holds condition state, workflow state, occurrence count, activity window. Stops re-sends re-dooming facts. |
| `gap_notice` | event | A source-declared or late-learned loss (log-loss notice, disabled logging, throttled table). Reopens past absence verdicts. |
| `purge_event` | event | Unscheduled removal: reason code (secret spill, erasure request, mis-send, detector hit), scope, method, chained so a missing body verifies. |

---

## 3. The closed set of expiry kinds, as exact conditions

Keep `E0`–`E8` and `R` as written, with four repairs:

| Kind | Exact condition (repaired) | Axis it sets |
|---|---|---|
| `E0 never` | — | nothing |
| `E1 max_age(W)` | `now - observed_at > W` | freshness → `unchecked` |
| `E2 replaced` | same type, identity key, source; **greater source revision** (`source_modified_at`, else sequence); ties and absent revisions → `ambiguous`, never latest-arrival-wins | truth → `superseded` |
| `E3 named_event(T,key)` | event of type T with that key, `occurred_at >= valid_from` | truth → `ended` |
| `E4 source_changed` | later `source_check` shows a pin ≠ `source.pin` | freshness → `unchecked` |
| `E5 dependency` | any `depends_on` id not (current, fresh, clear, held); **transitive, visited-set, no hop cap** | `unchecked` or `in_doubt` |
| `E6 end_time(f)` | `now - eps >= ends_at`; `now + eps < ends_at` is current; between = `unchecked` | truth → `ended` |
| `E7 invalidated` | matching event (section 5) shares an `entity_key` **or is reachable over declared edges**, and the event's **activity time** (else observed) is not before the reading | doubt → `in_doubt` |
| `E8 not_seen(N)` | absent from N `coverage`-complete reads with an unchanged scope fingerprint **and** a direct `get` returning authoritative not-found | truth → `ended`; otherwise `not_visible` |
| `R retention(D,anchor)` | `now - anchor > D`, no hold; anchor is the **original event time**, never a re-scan | retention → `deleted` |

**One primary kind per type** (this is the fix for `FR-07`, which cannot be run as written because section 3.4 lists several rules per type). Freshness and retention are separate axes and do not count as the primary rule.

| Type family | Primary truth rule | Freshness | Retention |
|---|---|---|---|
| All events (`raw_capture`…`approval`) | `E0` | none | `R` |
| `entitlement`, `credential_meta` | `E6(ends_at)` | `E1(26 h)` + live before use | `R(13 mo)` |
| `account`, `group`, `device`, `application`, `infra_resource`, `relationship`, `enforced_rule` | `E2` | `E1(26 h)` | `R(13 mo)` |
| `ticket`, `task`, `register_item`, `document` | `E2` | `E4`, `E1(1 h)` | `R(13 mo)` |
| `person` | `E6(last working day)` | `E1(26 h)` | `R(30 d after ended)` |
| `decision`, `policy`, `preference`, `agent_grant`, `system_rule` | `E6(review_by/ends_at)` | none | never |
| `derived_fact`, `verdict` | `E2` | `E5` | `R(13 mo)` |
| `claim` | `E0` (the saying); support is separate | none | `R(13 mo)` |
| `open_item` | `E2` | none | never |

**Status precedence**, missing from the register and required for determinism: `retracted` > `deleted` > `ended` > `superseded` > `in_doubt` > `unchecked` > `current`. Add `unknown` as a terminal read-time value whenever coverage or clock offset is unmeasured.

---

## 4. What happens when a new alert contradicts current knowledge

1. **Ingest.** Store the alert and its `coverage`. Do not change any state record yet.
2. **Episode.** Compute the dedup key. A re-send with the same material hash increments `occurrence_count` and nothing else — this is what stops the 70%-noise family from permanently dooming facts.
3. **New episode or material change** (severity above the episode maximum, a new entity, a condition-state transition) continues.
4. **Seed.** Resolve entity keys to entities at the alert's **activity time**, not query time. An unresolved or ambiguous key opens a visible "blast radius not evaluated" item; it never silently resolves to nothing.
5. **Spread.** Walk declared `depends_on` and topology edges transitively with a visited set. A derived fact goes `in_doubt` only when every independent support set has a doubtful member.
6. **Mark, do not delete.** Affected facts get `doubt = in_doubt` with the causing episode id. Value, history and `truth` are untouched. Events and past observations are never doubted by this path; only their source's integrity can be disputed, by a separate record.
7. **Block.** Any pending change action citing those facts is refused (`FR-10`). Runs already served them are told (`NFR-03`).
8. **Re-read.** Queue a fresh read from the authority. A reading **taken** (not fetched) after the alert's activity time and after the source's settle time clears the doubt for that episode only. A resolve from the detector never clears it.
9. **If the value is unchanged**: same value, new `observed_at`, doubt cleared, episode kept linked as "checked at T".
10. **If the detector or feed went silent instead**: the fact becomes `unknown`, never `cleared`.

---

## 5. Requirements, as deltas with yes/no checks

The register's 26 FR and 14 NFR stand. These are additions or rewrites.

| Id | Obligation | check |
|---|---|---|
| FR-09a | Every answer, empty ones included, MUST carry `actor_view` (`complete` / `label_limited`), computed from the grant and a static type→label map, never from matching rows | empty result on a type that may be labelled `security`, read by `{internal}` → envelope says `label_limited`? **yes** |
| FR-11a | An absence verdict MUST name the covered window, classes and scope; outside them the answer is `unknown` | 6-month sign-in question on a 30-day source → answer "none in 6 months"? **no** |
| FR-27 | A record removed outside the retention schedule MUST leave a chained `purge_event`; a missing body without one is tamper | purge record 2 of 3, run chain verify → passes? **yes**; delete a body with no purge event → tamper? **yes** |
| FR-28 | A credential found in a stored body MUST open a revoke action; a purge MUST NOT close it | purge with `secret_status = active` → case closed? **no** |
| FR-29 | `held_right` and `effective_access` MUST be separate attributes; `effective_access` takes `residual_until` or `unbounded` | role removed 3 min ago, directory clean → "access stopped" served? **no** |
| FR-30 | A re-sent unchanged alert MUST NOT re-doubt a fact re-read since the episode opened | deliver the same alert 10 times after a re-read → fact usable? **yes** |
| FR-31 | Absence from a list MUST NOT end a record without a direct authoritative not-found | revoke the adapter's read on one record, run a full pass → record `ended`? **no** (expect `not_visible`) |
| FR-32 | An entity key MUST carry issuer scope, reuse class and incarnation; reusable keys resolve only through a dated alias | leaver's address reissued to a new hire → new hire inherits the leaver's facts? **no** |
| FR-33 | A containment action (disable, revoke, isolate) from a closed list MAY run on a doubtful fact with a named approval and a time box | fact `in_doubt`, operator approves disable, grant unexpired → allowed? **yes**; same grant used to add a right → allowed? **no** |
| NFR-15 | Status MUST be a pure function of (records, rule version, authority table version, `as_of`) | same log, shuffled arrival order, same `as_of`, 100 runs → identical state digest? **yes** |
| NFR-16 | Each source MUST have a `source_profile`; unset values make its records `unverifiable`, not fresh | source with null retention returns 0 rows → absence verdict served? **no** |

---

## 6. Where determinism stops

**A model may propose only**: a `claim` with an exact span, an optional triple, a hypothesis link, an unaccepted `verdict`, an `open_item`, an added label, a prose summary as a `document` with `derived_text = true`. Section 8.2's prohibitions are correct and should not be relaxed.

**A program must check**: type membership, schema, cited ids exist, the span is an exact substring of the pinned source, keys are exact, secret patterns, label union, all time fields program-set, writer and grant present, absence verdicts cite only complete coverage, duplicate content hash is a no-op.

**The error that remains** (inference, unavoidable):
- A span check proves the words exist, not that the source may assert the fact. Log, ticket and web text is attacker-writable; it must never assert configuration, permission or instruction facts.
- Source-supplied times, completeness and identity are inputs the program cannot verify. Determinism is over those inputs, not over the world.
- Dependency edges and alert→fact rules are hand-written. Nothing proves none is missing (register gap G-15).
- Model extraction accuracy on these tickets is unmeasured. Post-hoc extraction of dependency edges scored ~37% and ~62% edge F1 in two preprints; write-time attribution over given premises did far better. So edges must be recorded by the deriving step, never reconstructed later.

---

## 7. Rules broken, their repair, and disagreements

| Rule in the files | Problem | Repair |
|---|---|---|
| `FR-16` byte-identical vs `FR-09`/`O1` marked views | A label-filtered answer cannot be both identical and honest. Section 6.3 resolves it silently toward `FR-16`, which recreates case P1 | Add `actor_view` computed from grant and schema only. One declared exception: a hidden invalidating event may set `in_doubt` with cause `withheld` and nothing else. Alternative: limited grants never see that fact type as current |
| `FR-04`/`NFR-09` vs `NFR-08` | No state exists for unscheduled purge | States `quarantined` / `restricted` / `purged`; chain a salted body commitment, destroy the salt, keep the envelope; purge ledger stored outside the backup set |
| `FR-10` 5-minute window on identity "read live" | Published propagation exceeds it: CAE critical events up to 15 min, Azure role changes up to 10 min, tokens 60–90 min (2 h without Conditional Access, up to 28 h with CAE), group or policy changes up to 1 day, managed identities ~24 h | Keep 5 min as reading age; add per-source settle time; split `held_right` from `effective_access`; "revoke recorded" ≠ "revoke complete" |
| `FR-10` + `I22` + `E5` during an incident | Containment is blocked by the alert that demands it; no break-glass exists | `FR-33` containment class: rights-reducing only, named approval, time box, after-review |
| `E7` with no dedup | Re-sending detectors leave facts permanently unusable | `alert_episode`; fire on new episode or material change only |
| `FR-07` "exactly one primary rule" | Section 3.4 gives several per type; "primary" is undefined, so the check cannot run | The table in section 3 above: one truth rule, plus separate freshness and retention axes |
| Section 7 "source alive" | A per-adapter check misses one silent producer in a table that still receives rows (P6, P7) | Coverage per (source, class, producer) with heartbeats; a feed heartbeat proves transport only |
| `E8(2)` | Two misses also mean permission filtering, paging, retention or a resolved alert | Complete coverage + unchanged scope fingerprint + direct get; else `not_visible` |
| `G-13` local copy outlives the source | Section 4 forbids a local copy as authority; after 30 or 180 days it is the only copy | Copy raw at **ingest** for citable kinds, store `source_expires_at`, and mark such evidence "source purged, local copy only" — not promoted to authority |
| Section 1.4 "a key is exact" | Email, UPN, hostname, Proxmox VMID, ERPNext Employee ID and Kubernetes names are reusable; Entra `oid` survives a guest holder change | `FR-32`: issuer scope, reuse class, incarnation, holder epoch, validity interval |

**Disagreements between sources.** Microsoft's own pages conflict on P2 risky sign-in retention (90 days on the reference page, 30 on the export page) — use the shorter. Vendors disagree on whether an alert resolve means the condition cleared: RFC 8632 separates system clearance from operator closure; Prometheus/Alertmanager resolve on missing data; Microsoft security "Resolved" is workflow handling. Follow RFC 8632's split, which is the only one that keeps both facts.

---

## 8. Unknowns and what you must decide

| # | Decision | Recommendation |
|---|---|---|
| 1 | `FR-16` vs honesty: disclose one doubt bit, or hide the fact type from limited grants? | **Disclose one bit** (`in_doubt`, cause `withheld`, no id, label, category or time) and reword `FR-16` to exempt exactly that. Use `none` mode for `security` labels keyed to a person under investigation |
| 2 | Containment on doubtful facts (`FR-33`) | **Allow it**, closed verb list, rights-reducing only, one-hour grant, after-review inside 24 h. Credential rotation and re-enable stay person-only |
| 3 | `OI-04` retention floors and copies on the PC | Model floor **and** ceiling with an authority type per clause. Known floors: CERT-In 180 days for ICT logs (applies to bodies corporate, not individuals), India DPDP Rule 8(3) one year from 13 May 2027. Set `R(13 mo)` only where a floor is confirmed; default elsewhere to the shortest published figure |
| 4 | First slice size (`OI-01`) | **15 types, read-only**, plus `source_profile` and `coverage`, which the other 13 depend on. Defer `terminal_log`, `web_log`, `signin_event`, `access_event` until row counts exist (`OI-07`) |
| 5 | `OI-02` numbers: settle time, lateness allowance, warning window, list cap | Ship with the inferred values marked as assumptions **shown beside every absence verdict**, then measure for one week. No published figure exists for Entra directory replication, so 15 min is a guess |
| 6 | `OI-08` who accepts a verdict or retracts a record | **Operator only**, bound to the exact causing event ids; a new cause reopens it. With one person, record that acceptance is a self-review |

---

## 9. Sources, by section

Citations below carry the verdict of the round-2 source-check and challenge passes (each item was opened and graded there). **I did not re-open them in this pass**; treat each as "primary source, verified in round 2, not re-verified here". No company, person, tenant or host name was sent anywhere.

- **§2–3 record shape, times, late arrival**: OpenTelemetry logs data model (Timestamp vs ObservedTimestamp); CloudEvents spec (required `id`, `source`; optional, substitutable `time`); Elastic ECS event fields; OCSF Detection Finding; RFC 5424 (nil fields, `timeQuality`); Azure Monitor data-ingestion-time (TimeGenerated replaced when >2 days old); Sentinel ingestion-delay.
- **§3 expiry**: SQL:2011 bi-temporal (Kulkarni & Michels); RFC 8767 and RFC 9111 (TTL means re-consult); RFC 2308 (negative TTL); RFC 5280 (validity, `certificateHold` reversible); RFC 4120 (clock skew); Kubernetes client-go leader election (locally observed times); NARA 36 CFR 1226 (age- vs event-based disposal).
- **§4 alerts**: RFC 8632 (alarm key = resource + type + qualifier; `is-cleared` separate from operator state); Prometheus alerts API and alerting rules (`resolve_timeout`, `keep_firing_for`); Alertmanager configuration (dedup, inhibition, `repeat_interval`); Grafana stale alert instances (`MissingSeries`); Azure Monitor alerts overview (stateless alerts never resolve); Graph `securityAlert` (mutable status); Sentinel incident metrics (new row per update).
- **§5–6 determinism, model limits**: Doyle TMS (IJCAI 1979); Gupta/Mumick/Subrahmanian IVM (counting, DRed); Build Systems à la Carte (over-marking is safe, under-marking is not); Bazel Skyframe (unregistered reads break incremental results); SLSA v1.x verification summary; STIX 2.1 §3.6 (creator-only versioning, permanent revocation); OWASP RAG security cheat sheet (enforce access at retrieval).
- **§7 effective access, purge, keys**: Entra continuous access evaluation (15 min / 1 day / 28 h); Entra "revoke user access"; Azure RBAC troubleshooting (10 min, hours at MG scope); Exchange application RBAC (30 min–2 h cache); managed-identity best practices (~24 h token cache); Entra report retention (7/30 days, not retroactive; P2 risky sign-ins conflict); Proxmox pveum and vzdump (VMID reuse, guest `uid` from 9.3); Kubernetes names/UIDs; GitHub REST troubleshooting (404 for private resources); EDPB blockchain guidelines v2.0 (keyed hashes are personal data); NIST SP 800-88r2 §3.2.2 (cryptographic erase preconditions); NIST SP 800-53r5 IR-9; GitHub "removing sensitive data" (revoke first).
- **§8 retention floors**: CERT-In directions of 28 April 2022, clause (iv); India DPDP Rules 2025, Rules 6(1)(e) and 8(3), with the 18-month commencement computed as 13 May 2027 (no notified amendment found).
- **Measured by others, small or synthetic, used only as warning signals**: AfterDeleteBench (55–75% of deleted secrets recoverable from verbatim summaries); LinEra (22 of 35 leaks under per-object key destruction); agent-memory revocation study (9 of 9 situations returned revoked facts); DUNE and StateGraph dependency-edge F1 (~37% and ~62%).
- **Not checked at all**: Purview unified audit log schema, Defender XDR hunting tables, PowerShell and Windows event records, ISO 15489, ITIL incident practice, the firewall/switch/VPN/EDR behaviour named in `AS-01`, and the ERP's running Frappe version (`G-11`, `FR-32` depend on it).

**Word count: ~2,380.** ERP: n/a — read-only research, no repo or cluster change.
