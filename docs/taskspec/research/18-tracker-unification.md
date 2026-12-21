# Tracker unification: one Task across dots-task, the ERP and taskwarrior

Research note for ticket 18 (narrowed scope). Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-22. Anything not verified is marked "unverified".
Method: local code read on 2026-12-22 (`task.py`, `tw.py`, `sync.py`, `ingest.py`, `detect.py`,
`gate.py`, `sources_erp.py`, `cli.py`, `docs/overview-tracking.md`, the taskwarrior config keys,
the hook list, the ERP-tracking skill and its Stop hook). Outside sources fetched on 2026-12-22;
several pages returned partial text, so those claims are marked "partial".
Out of scope: Linear, GitHub, Slack, email layers (own map).

---

## TL;DR

1. **Today there is one store of record per record kind, not one for a Task.** Local tasks are
   born in taskwarrior; ERP Tasks are born in the ERP. They are joined by a `ref` string and nothing else.
2. **Flow is one-way into taskwarrior** (read-only mirror) plus **an agent-driven write into the ERP**.
   Nothing writes taskwarrior state back to the ERP, and nothing checks the two agree.
3. **Recommendation: whole-record ownership by the ERP for company Tasks, by taskwarrior for local
   ones, with a promote step that moves ownership once.** Mirrors are read-only projections
   re-read for drift. No two-way field merge.
4. **Never sync** run state, session coordinates, clock state and TaskSpec bodies.

---

## A. Today's data flow in our code

### A.1 The three stores and who writes

| Store | What lives there | Writers today | Key |
|---|---|---|---|
| dots-task state dir | per-session `declared/<sess>.json`, `live/`, `task-log.jsonl` | `dots-task` CLI, gate hooks | session id |
| taskwarrior | tasks plus UDAs `ref src srcstate url agent sess pane wspace parentref srcsync` | `dots-task new/declare/promote`, `sync.py`, `detect.py`, `ingest.py` | `uuid`; `ref` is the join |
| the ERP | Task, HD Ticket, ToDo documents | humans, and the agent via an MCP write tool; the ERP itself (Task to Ticket auto-mirror) | doc `name` (`TASK-YYYY-NNNNN`, bare ticket number) |

### A.2 Data-flow diagram

```
                          (manual, per PR/owner step)
  agent + skill ───MCP create/update (T1..T8)──────────────► ERP Task ──(ERP-internal auto mirror)──► ERP HD Ticket
     │  ▲                                                       │  ▲            (opens "Open" even if Task done;
     │  │ erp-track-hook (Stop): blocks ONCE if a PR/push       │  │             round-robin assignee; fixed by hand)
     │  │ had no ERP write; ledger activity.jsonl               │  │
     │  │ (string match on tool name, not on state)             │  │
     ▼  │                                                       │  │
  dots-task new ──► local task  ref=local:<6hex>   src=claude   │  │ read-only GET / claude -p (off by default)
  dots-task declare ► (UDAs sess pane agent, start clock)       ▼  │
        │                                              sync.py  fetch ──► ensure(): create mirror task if
        │  dots-task promote local:<id> TASK-...                          `ref.is:<REF>` returns none
        └──► rename ref in place (manual, once)                           (idempotent on ref; tags mirror,work,attn)
                                                              │
   detect.py: READ source status ──► `task done` locally ◄────┘   srcstate=<kind>:<state>, srcsync=<ts>
   close_gone(): item absent from open list ─► done locally ("gone"); <50% of list = bad read, closes nothing
   ingest.py: copies session coords (agent pane wspace) onto the task carrying the session or ticket
```

### A.3 Direction, trigger and key per edge

| Edge | Direction | Trigger | Key | Auto/manual |
|---|---|---|---|---|
| ERP Task/Ticket to taskwarrior mirror | ERP to local | `dots-overview sync` (hourly job; ERP off by default) | `ref` UDA | auto when enabled |
| ERP status to local completion | ERP to local | `detect.run` (token mode) or `close_gone` (mcp mode) | `ref`, `srcstate` kind | auto when enabled |
| local task to ERP Task | local to ERP | agent reads skill, calls MCP create/update | none stored at creation; `promote` writes it after | manual by the agent |
| `local:` ref to ERP id | local only | `dots-task promote` | renames `ref` in place | manual, once |
| ERP Task to ERP Ticket | inside the ERP | ERP automation | `custom_reference_*` fields | auto, ERP-side |
| session to task | local | `declare`, then `ingest.run` | `sess` UDA, `ref` | auto |
| local completion to ERP | none | none | none | **absent** |

### A.4 Drift risks and gaps (found in the code)

| # | Gap | Evidence | Effect |
|---|---|---|---|
| 1 | **Two writers of ERP state, neither reconciles.** Agent writes; sync only reads. | `sources_erp.py`: "no POST, PUT or DELETE anywhere" | A Task finished locally stays open in the ERP until a human or agent closes it |
| 2 | **No write-back of local state.** `task done` on a promoted task changes nothing upstream | `detect.py` marks done locally only | Local "done" and ERP "Open" coexist silently |
| 3 | **ID binding is a free-text rename.** `promote` checks the new ref is valid and free, not that the ERP record exists or matches | `cmd_promote` | A typo creates a ref bound to nothing; sync then mirrors the real item as a second task |
| 4 | **Creation order races.** Agent files the ERP Task first; the next sync creates a mirror before `promote` runs | `ensure()` keys on `ref` only | Two local tasks for one ERP Task until `ingest._adopt_ticket` merges them (only when a session names the ticket) |
| 5 | **Completion detection is one-way and heuristic.** mcp mode treats "absent from the open list" as done | `close_gone` | A reassigned, filtered or paginated item reads as done; a 50% floor guards only mass loss |
| 6 | **Status vocab is flattened.** `srcstate` stores `kind:state` text; closed sets are hard-coded per doctype | `DOCTYPES`, `CLOSED` | Ticket states `Hold`, `Waiting for approval` all read as "open"; no mapping table to local states |
| 7 | **Three-level ERP chain.** Task closes only via its Ticket; the Ticket mirrors as Open even for a Completed Task | skill section 1 | `detect` on kind `task` and on kind `hd` can disagree for one unit of work |
| 8 | **Title and fields are not synced after create.** `ensure()` writes title once; the ERP title can change | `ensure()` returns early on a hit | Mirror title goes stale; only `srcstate` and `srcsync` refresh |
| 9 | **Enforcement is by tool name.** The Stop hook looks for `create_document`/`update_document` calls, not for a matching record | `ERP_WRITE` regex | A write to the wrong Task satisfies the hook |
| 10 | **Delete is a tombstone in one store only.** Taskwarrior deleted tasks are filtered by `by_ref`; the ERP cancel path has no local reflection | `tw.by_ref` | A cancelled ERP Task closes locally as "done", not "cancelled" (only `kind:gone`) |
| 11 | **Taskwarrior hooks do not touch the ERP.** The only on-modify hook is the time tracker | `~/.task/hooks` | No outbox, no event on local change |
| 12 | **`ref` uniqueness is enforced in code only.** `by_ref` raises on more than one live match | `tw.by_ref` | A UDA is not a unique index; direct `task` use can create a duplicate that breaks every later sync call |

Already sound: idempotent create on `ref`; read failures never read as done ("stale", not "done");
argv-only calls with validated attributes; the ERP mirror task never carries session coordinates
except through `ingest`.

---

## B. Outside prior art

### B.1 Taskwarrior

| Fact | Source |
|---|---|
| TaskChampion replicas change state only through `Create(uuid)`, `Delete(uuid)`, `Update(uuid, property, value, timestamp)`; create-on-existing, delete-on-missing and update-on-missing are no-ops | [1] |
| One branch-free version chain on the server; server accepts a version only if its parent is the latest; a stale replica rebases (operational transformation) its operations and retries | [1] |
| Update timestamps are "additional metadata used to resolve conflicts"; the exact per-property rule is left to source comments (unverified) | [1] |
| Hooks `on-add` and `on-modify` run before the save; on-modify receives original then modified JSON; a non-zero exit aborts the change; completion and deletion are modifications of `status` | [2] |
| `task export` gives JSON per task including UDAs; UDAs are typed strings/dates/durations defined in config | [3] (partial: export format not fetched in full) |

Reading: taskwarrior's own sync is replica-to-replica over one store type. It does not model a
foreign system. Its idempotent per-property operations and `uuid` identity are the useful parts.

### B.2 Two-way and one-way sync tools

| Tool | Direction | Conflict approach | ID mapping | Source |
|---|---|---|---|---|
| bugwarrior | one-way, remote to taskwarrior; "remote sources are the authoritative source of truth"; nothing pushed back | none needed | not stated on the pages fetched (unverified; UDAs per service suspected) | [4] |
| syncall | two-way, manual or scheduled push-pull of adds, edits, deletes | one of four chosen strategies: most recent, least recent, always first side, always second side | side-specific `id_key()`, `last_modification_key()`; mapping storage not described on pages fetched (unverified) | [5][6] |

Lesson from syncall: its default conflict rule is last-writer-wins by modification time, chosen
per run, and a re-run with a different saved name duplicates everything [6]. Both are the
failure modes our code avoids by keying on `ref`.

### B.3 Frappe / ERPNext

| Fact | Source |
|---|---|
| REST resource API: `GET/PUT /api/resource/:doctype/:name`, `filters` as `[field, op, value]` triples (AND), `or_filters` (OR), `fields`, `order_by`, `limit_start`/`limit_page_length`; PUT sends only changed fields | [7] |
| Default list order is `modified` descending; `modified` appears in payloads; filtering on it directly was not shown on the page, but it is an ordinary field in `filters` (unverified here) | [7] |
| Webhooks fire on document events (page names `on_update` only), POST with templated JSON, optional condition, HMAC-SHA256 signature header; retry behaviour not documented on that page (unverified) | [8] |
| Helpdesk API and webhook pages not reached (the page fetched covered installation only) | [9] (unverified) |
| No ETag or `If-Match` support found on the REST page; whether the server rejects a stale PUT is unverified | [7] |

Reading: a pull by `modified > last_sync` filter plus a stored per-record snapshot is the
available drift read. A webhook is a nudge, not a ledger, since retry is undocumented.

### B.4 General sync patterns

| Pattern | What it gives | What it costs | Source |
|---|---|---|---|
| Idempotency key | Retrying a create or update does not repeat it; server stores first result; reused key with different parameters is an error; keys expire (24 h in Stripe v1) | Client must generate and persist the key; the ERP's API has no such header (unverified), so the key must be a field on the record | [10] |
| Transactional outbox | Local change and the "tell the other store" message commit atomically; a relay delivers at-least-once | Duplicates possible, so the receiver must dedupe by message id | [11] |
| Conditional write (`If-Match` + 412) | A write applies only if the record still matches the version the writer read; prevents lost updates | Needs the server to expose a validator; Frappe's REST page shows none, so `modified` must be compared client-side before PUT (a read-then-write window remains) | [12] (partial: only 412 text read) |
| Three-way merge with common ancestor | Telling "I changed it" from "they changed it": one-side changes apply, both-side differing changes conflict | Needs a stored last-synced snapshot per record | [13] |
| CRDT (JSON datatype) | Concurrent edits to fields converge with no lost updates, without a central server | Metadata per field, and automatic merge can produce values no one chose; overkill when one side owns each field | [14] |
| Operational transform with server-ordered versions | Rebase on conflict | Needs a version log on the server; the ERP has none we can use | [1] |

Unison (archive of last synced state; leaves two-sided changes unresolved) was not fetched; it is
the same shape as the three-way row and is not relied on (not fetched).

---

## C. Patterns that give one source of truth with mirrors

| Pattern | Idea | Fit for one small Task across three stores | Our code today |
|---|---|---|---|
| **Whole-record ownership** | One store owns a record; the others hold read-only projections | Strong: lowest conflict surface, no merge logic | **Yes, for ERP-born items** (mirror is read-only) |
| **Field ownership** | Each field has one writer; stores merge field by field | Good where both sides must write (title local, status ERP) | Partly: `ingest` writes only session coords on a ref-attached task |
| **Read-only projection** | Mirror created by `ensure`, refreshed by re-read, never edited | Strong for taskwarrior view of the ERP | **Yes** (`+mirror`, `srcstate`, `srcsync`) |
| **Stable cross-store ID binding table** | Own the join: `(local uuid, ERP name, ticket id)` as a record, written once at creation | Missing piece; `ref` is a mutable string | **No** (`promote` renames in place) |
| **State-machine mapping table** | Explicit map from each store's statuses to one canonical set | Needed: three vocabularies exist | **Partial** (`CLOSED` sets; no open-state map) |
| **Drift detection by re-reading** | Periodic read of the owner, compare to the mirror, report differences | Cheap, matches our slow cycle | **Yes** for ERP to local; **no** for local to ERP |
| **Tombstones** | A deletion is a record with its own state, not an absence | Needed so "cancelled" is not read as "done" or "gone" | **No** (`gone` is inferred from absence) |
| **Conflict policy** | On two-sided change: owner wins, last-writer-wins, or surface to a human | Owner wins for fields; surface for status disagreement | **None defined** |
| Last-writer-wins by time | Latest `modified` wins | Silent loss; clocks differ across stores | Not used |
| CRDT / OT | Automatic convergence | Not worth the metadata for one record with an owner | Not used |

---

## D. Recommendation and trade-offs

### D.1 Who owns what (one Task, three stores)

| Slice of the Task | Owner | Others hold |
|---|---|---|
| Identity: a Task id | The ERP for company work; taskwarrior `uuid` for local work; bound once by the binding record | Mirrors keep the owner's id as `ref` |
| Title, outcome, TaskSpec body, boundary, tests, parent, dependency edges | **The TaskSpec in the repo** (ticket 01/08): a spec is a document, not a tracker field | ERP and taskwarrior carry title and a link only |
| Lifecycle status (open, in progress, blocked, done, cancelled) | The owner of the record (ERP for company work) | Read-only `srcstate` mirror, mapped through one table |
| Local runtime: clock, session, pane, agent, workspace | Taskwarrior and the dots-task state dir | **Never** upstream |
| Evidence of completion (PR, deploy, links) | The ERP Task (one comment or field per event) | Local task holds a `url` |

Trade-off: the ERP owning company status means a local `done` is only a claim until confirmed upstream (a write by
the agent through the existing MCP path), not inferred. The user decided on 2026-12-22 to allow the local `done` and flag `drift` until the ERP agrees. That keeps one writer per field but adds a
step the agent can forget; the Stop hook already catches that class.

### D.2 Direction

1. **ERP to taskwarrior: keep as is.** Pull, idempotent on `ref`, read-only, off by default.
2. **taskwarrior to ERP: add a promotion, not a sync.** A local Task becomes an ERP Task once, by a
   single operation that writes the ERP record, then writes the binding, then renames `ref`
   (outbox order: intent first, effect second, id last). After that the local copy is a mirror.
3. **Status change on a bound task goes to the owner first**, then comes back through the next read.
   Local `task done` on a bound company task is blocked or warned, not mirrored.
4. No webhooks needed for a single-user flow; the hourly read is the reconcile loop.

### D.3 Conflict handling

| Situation | Rule |
|---|---|
| Both sides changed a field | The field's owner wins; the other side's value is overwritten on the next read |
| Local says done, ERP says open (or the reverse) | **Surface, do not merge**: a `drift` tag and a line in the brief; a human or the agent resolves at the owner |
| ERP item gone from the list | A tombstone state `gone-unverified`; confirm with a per-item read before closing |
| Two local tasks for one ERP id | The binding record decides; the later one is completed as a duplicate (the `duplicates` edge of ticket 08) |
| Read failed | Keep `stale`; never close |

Trade-off: no automatic merge means some disagreements wait for a human. For one record with
three small stores this is cheaper than a three-way merge with stored snapshots; the snapshot
(`srcstate` plus `srcsync`) is kept so the three-way view stays possible later.

### D.3.1 Idempotency keys

| Operation | Key | Where it is stored |
|---|---|---|
| Create an ERP Task from a local one | the local `uuid` | a field on the ERP record (custom field), checked by query before create ("find before you create") |
| Mirror create in taskwarrior | `ref` (exists) | UDA; add a uniqueness check on the whole store, not on the call |
| Status write | `(ref, target status, source `modified`)` | the ledger; a retry with the same triple is a no-op |
| Promote | `(local uuid, ERP name)` | the binding record; repeating it with the same pair is a no-op, with a different pair is an error (the Stripe rule [10]) |

Trade-off: the ERP API has no idempotency header (unverified), so the key is a stored field plus a
pre-create query; that leaves a short race window, acceptable for one writer.

### D.4 Must never be synced

| Item | Why |
|---|---|
| Session id, pane, workspace, agent, clock start/stop, token usage | Local runtime; meaningless or unsafe elsewhere; would make the ERP a second session store |
| Secrets, key files, tokens, any credential | No sync path has a reason to carry them |
| TaskSpec bodies and boundary lists, both ways | The spec is the contract in the repo; copies drift |
| Run and attempt records | A Run is not a Task (ticket 01); one Task has many Runs |
| Deletions as deletions | Sync a tombstone state, never a delete call across stores |
| Free-text comments both ways | No owner; ordering and dedupe cost more than they return |
| Internal-only data from a company ERP into a public repo or docs | Visibility boundary, outside the sync's remit |

### D.5 Smallest change set that closes the gaps

| Gap (A.4) | Change |
|---|---|
| 2, 3, 4 | A binding record and one `promote` that checks the ERP record exists before renaming |
| 5, 10 | Tombstone states `cancelled` and `gone-unverified`; per-item read before closing |
| 6 | One status-mapping table (three vocabularies to one set) |
| 8 | Refresh title on read only if the mirror is untouched locally |
| 12 | A periodic duplicate-`ref` check reported by `doctor` |

---

## Verdict

**One Task, owned whole by one store, projected into the others.**
Company Tasks: the ERP owns identity and lifecycle status; the TaskSpec in the repo owns the
contract; taskwarrior is a read-only projection plus the local runtime. Local Tasks: taskwarrior
owns until promoted. Promotion is a single ordered operation that writes a binding record, not a
rename. Reconcile by re-reading the owner; surface disagreement instead of merging. Never sync
runtime state, secrets, spec bodies, Runs or deletions.
Our code already uses whole-record ownership with read-only projections and idempotent mirror
creation on `ref`. It lacks a binding record, a status-mapping table, tombstones and any
local-to-ERP edge beyond the agent's manual write.

## Consequences for tickets 12 (one task system) and 08

| Ticket | Consequence |
|---|---|
| 12 | "One task system" means one **owner per Task** plus mirrors, not one database. The ERP-tracking rule (one ERP Task per unit of company work) becomes: a company TaskSpec's Task has an ERP binding at promotion. A `dots-task` record stays valid un-spec'd and local until promoted. |
| 12 | The sync direction is fixed: owner to mirrors by pull. Local-to-owner flows only through promotion and explicit status writes, never a background push. |
| 12 | Settled by the user 2026-12-22: a local `done` on a bound company task is allowed and flagged `drift` until the ERP agrees. |
| 08 | A cross-store binding record is the natural carrier for the `duplicates` and `supersedes` edges (two records, one unit of work). |
| 08 | `parentref` today is a free string in taskwarrior; the hierarchy and `blocks` edges MUST live in the TaskSpec, with ERP `parent_task` and taskwarrior `parentref` as projections only. |
| 08 | The ERP has its own parent chain (umbrella Tasks per project); the canonical hierarchy does not adopt it, it maps to it at binding time. |

---

## Sources

Fetched 2026-12-22 unless marked.

1. https://gothenburgbitfactory.org/taskchampion/sync-model.html (and the sync introduction page; subchapters on server protocol and encryption not read)
2. https://taskwarrior.org/docs/hooks/
3. https://taskwarrior.org/docs/ (UDA and export docs, not fetched in full; unverified)
4. https://bugwarrior.readthedocs.io/en/latest/faq.html (index page also read)
5. https://github.com/bergercookie/syncall (README, partial)
6. https://raw.githubusercontent.com/bergercookie/syncall/master/syncall/sync_side.py and `docs/combinations.md`
7. https://docs.frappe.io/framework/user/en/api/rest
8. https://docs.frappe.io/framework/user/en/guides/integration/webhooks
9. https://docs.frappe.io/helpdesk/introduction (installation only; ticket API not reached)
10. https://docs.stripe.com/api/idempotent_requests
11. https://microservices.io/patterns/data/transactional-outbox.html
12. https://www.rfc-editor.org/rfc/rfc9110.html (only the 412 definition was reached; sections 8.8 and 13.1.1 not read)
13. https://git-scm.com/docs/git-merge-base
14. Kleppmann and Beresford, A Conflict-Free Replicated JSON Datatype, https://arxiv.org/abs/1608.03960 (abstract only)
15. Unison manual (not fetched; one URL returned 404 and another a redirect)
