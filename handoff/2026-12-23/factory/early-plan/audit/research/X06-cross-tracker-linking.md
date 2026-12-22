# X06 Cross-tracker linking (ERP, Linear, GitHub)

**TL;DR**
- One canonical id per piece of work: the ERP `TASK-2026-NNNNN`. Everything else carries it.
- Links are written by a small Python `dots-link` tool, idempotent, never by an LLM.
- Archive = a Jinja template filled from facts. Local model only polishes 2 lines.

Fetch status: Frappe, GitHub keyword, Linear attachment docs read. Linear branch/PR grammar page did not render (marked `UNVERIFIED`).

---

## 1. Frappe / ERPNext / Helpdesk

| Need | Endpoint / fact | Source |
|---|---|---|
| CRUD any doctype | `/api/resource/:doctype[/:name]`, POST/GET/PUT/DELETE | docs.frappe.io/framework/user/en/api/rest |
| Partial update | PUT takes only changed fields | same |
| Auth | `Authorization: token key:secret` | same |
| Filter | `filters=[["f","like","%x%"]]`, `fields`, `limit_page_length` | same |
| Remote methods | `/api/method/dotted.path` (whitelisted only) | same |
| Idempotency | None documented. POST twice = two docs. | same |

Webhooks (Frappe core):
1. Trigger is a doc event (`on_update`, etc.) plus optional condition expression.
2. Signature header `X-Frappe-Webhook-Signature` = base64 HMAC-SHA256 of payload.
3. Retries: `5m, 30m, 2h, 5h, 10h, 10h`, logged in `Webhook Request Log`. Timeout default 5 s.
4. Payload is form fields or Jinja JSON.
   > Source: docs.frappe.io/framework/user/en/guides/integration/webhooks and `frappe/integrations/doctype/webhook/webhook.py` (raw GitHub).

Helpdesk `HD Ticket` (source `helpdesk/doctype/hd_ticket/hd_ticket.json`):
- Has `status` (Link to `HD Ticket Status`), `ticket_type`, `agent_group`, `merged_with`, `ticket_split_from`.
- **No native external-id field.** This site adds `custom_reference_doctype` / `custom_reference_name` (per `erp-tracking` skill) to point at the Task.
- Comment = generic Frappe `Comment` doc: `comment_type=Comment`, `reference_doctype=HD Ticket`, `reference_name=<n>`.

Where an external ref can live on the ERP side:

| Option | Cost | Verdict |
|---|---|---|
| Comment on HD Ticket with a fixed first line `dots-link v1` | zero schema change | **Use.** Matches rule: notes go in HD comments, never Task description |
| Custom Field `custom_gh_url` / `custom_linear_id` on Task | needs ERP admin change | Decision for user (later) |
| ERPNext `Task.description` | clobbered by parallel agents | **Forbidden** (memory `erp-notes-in-hd-comments`) |

### Safe write allow-list (proposal, for the ERP wrapper, not the raw MCP)

| Action | Doctype | Allowed fields | Guard |
|---|---|---|---|
| Add comment | `Comment` on `HD Ticket` | `content` only | content must start `dots-link v1` or `dots-archive v1`; dedupe by marker + URL |
| Set status | `HD Ticket` | `status` to a value in the 8 known | no downgrade from Resolved/Closed |
| Resolve | `HD Ticket` | `status`, `resolution_details` | needs link list non-empty |
| Create | `Task` | T1 template fields | only after a find-first query |
| Never | any | `delete`, `cancel`, `run_sql`, `run_python`, Task `description` edit | hard deny in wrapper |

Reads are free (query/get). Webhook inbound is optional: poll is simpler (see section 5).

---

## 2. Linear

| Fact | Detail |
|---|---|
| API | GraphQL at `api.linear.app/graphql` (personal key or OAuth) |
| Link primitive | `attachmentCreate` (issueId, url, title, subtitle, iconUrl, metadata) |
| **Idempotent** | "Attachment URL is used as an idempotent value ... with the same issue id". Re-post same URL = update, not duplicate |
| Metadata | free key/values; render via `title`, `messages`, `attributes` |
| Webhooks | exist for attachments/issues (docs mention; detail not fetched) |
| MCP | `https://mcp.linear.app/mcp` (listed by Linear docs) |
| Issue id | `TEAM-123` (docs example `ENG-123`) |
| PR auto-link | by branch name, PR title, magic words containing the issue id. `UNVERIFIED` exact grammar |

Source: linear.app/developers/attachments, linear.app/docs/github-integration (partial).

Fit: attachment-by-URL is the cleanest cross-link anywhere. Put the ERP Task URL as an attachment on the Linear issue, and the Linear URL in the HD comment.

---

## 3. GitHub

| Fact | Detail | Source |
|---|---|---|
| Closing keywords | `close(s/d) fix(es/ed) resolve(s/d)` in PR body or commit | docs.github.com ... linking-a-pull-request-to-an-issue |
| Only on default branch | keywords ignored unless PR targets default branch | same |
| Limits | 10 issues per PR, 10 PRs per issue | same |
| Manual link | needs write access; same repo (branch link may cross repos) | same |
| GraphQL | `PullRequest.closingIssuesReferences` ("issues that may be closed by this PR"), filters `userLinkedOnly`, `excludeUserLinked` | docs.github.com/en/graphql/reference/pulls |
| REST | `gh pr view --json closingIssuesReferences,url,mergedAt` | gh CLI (local) |

Important: keywords close **GitHub issues**, not ERP tasks. For ERP, a PR body line `TASK-2026-NNNNN` or `HD NNNN` is plain text. Nothing resolves it automatically. Our tool must parse it.

Link storage on GitHub side: text only (PR body footer, branch name). No custom fields on PRs. (GitHub Projects v2 has custom fields for issues/PRs; not researched.)

---

## 4. One id across systems (naming grammar)

Pattern used by Linear/Jira/GitHub bots: the id is **embedded in text artifacts** (branch, PR title, commit footer), and a bot reads it. No central link table needed to resolve.

| Artifact | Grammar for this user | Parsed by |
|---|---|---|
| Branch | `feat/TASK-0000-00000-short-slug` | regex `TASK-\d{4}-\d{5}` |
| PR title | `TASK-0000-00000: imperative summary` | same |
| PR body footer | `Tracks: TASK-0000-00000, HD-nnnn` | same, plus `HD \d+` |
| Commit footer | `Task: TASK-0000-00000` | same |
| Linear issue | attachment URL to ERP Task, title prefix `TASK-0000-00000` | attachmentCreate |
| herdr space / pane | name `T00899-slug` (short form) | agent-registry lookup |
| Local dots-task | `dots-task declare/promote` already binds `local:<id>` | existing |

Short form for names with length limits: `T00899`. Rule: **always lowercase-free, always one regex**, defined once in a Python module `ids.py` and shared by hook, linker, archiver.

### Link table (small, local, derived)

Single SQLite table `links(task_id, system, ref, url, first_seen, last_seen, kind)` with `UNIQUE(task_id, system, ref)`.
- It is a **cache**, rebuilt from scans (PR bodies via `gh`, HD comments, Linear attachments). Truth stays in the trackers.
- Lives in `~/.local/share/` (private). Public repo holds only the schema and tests with fake ids like `TASK-0000-00000`.

---

## 5. Sync pattern (poll, not push)

```
dots-link scan  ->  gh pr list/view (JSON)
                ->  ERP query (Comments on HD Ticket)   [read]
                ->  Linear GraphQL attachments          [read]
                ->  upsert links table
dots-link push  ->  for each missing edge, write ONE marker comment / attachment
```

1. Poll on events the user already triggers (PR open/merge hook, task done), plus a 10-min timer. No inbound webhook server, no public endpoint, no egress surprise.
2. Frappe webhooks only if needed later: they need a reachable URL, which a laptop lacks. Defer.
3. Idempotency by marker: HD comment first line `dots-link v1 <system> <ref>`; query before write. Linear gets it free via URL. GitHub: edit the PR body footer in place via a delimited block, or skip and only read.
4. Conflict rule: ERP status wins; GitHub merge state and Linear state are read-only inputs to it.

---

## 6. Zero-token archive

Goal: after a task completes, write an archive with all links, no Claude tokens.

Deterministic part (no model):
1. Collect facts: task id, subject, dates, HD number, PRs (title, url, merged_at, files changed count), Linear url, commits count, time spent (timetrack local), tokens spent (local ledger), decisions (HD comments tagged `Decided`).
2. Render with a Jinja template to Markdown:

```
# {{task_id}} {{subject}}
Closed {{date}} | Human {{h_time}} | Agent {{a_time}} | Tokens {{tok}}
## Links
| system | ref | url |
## What changed   (PR titles, one line each)
## Decisions      (verbatim HD comment lines)
## Summary        (2 lines, local model, see below)
```

Model part (optional, free): `llm "<facts block> Write 2 plain lines: what changed and why."` using `qwen3-coder:30b`.
- Deterministic check: output <= 400 chars, contains no id absent from the facts block, no URL not in facts. Fail = fall back to the first PR title. Never blocks the archive.
- A 27-30B local model is plenty for 2 lines from structured facts. Without the model, the template alone is already a valid archive.

Where it lives: archive Markdown in a private local dir (`~/archive/tasks/YYYY/TASK-...md`), plus ONE HD comment `dots-archive v1` with the same link table (that is a normal ERP write, not timetrack data).

TIMETRACK RULE: the `Human time` row is timetrack data. It stays in the **local** archive file only. The HD comment must omit it. Token and agent time are a different ledger; whether they may reach ERP is a user decision.

---

## 7. Decisions for the user (not made silently)

| # | Decision | Recommend |
|---|---|---|
| 1 | Add custom fields to ERP Task for `gh_url`, `linear_id`? | No. Use marker comments first |
| 2 | Allow `dots-link` ERP writes (comments, status) from an agent? | Yes, via wrapper allow-list only |
| 3 | Does Linear get written (attachments)? | Yes if Linear is actually used; read-only first |
| 4 | Archive human time/tokens: local file only, or also HD comment? | Local only (timetrack rule) |
| 5 | Branch/PR title grammar enforced by lefthook / hook? | Yes, warn first, block later |

---

## What to steal for this user

1. **Linear attachment-by-URL idempotency**: key every cross-link on (task, url). Same idea for HD comment markers.
2. **Id embedded in text artifacts** (branch, PR title, footer): one regex resolves everything, no central registry needed.
3. **GitHub `closingIssuesReferences`** to read PR to issue edges for free.
4. **Frappe `Webhook Request Log` retry schedule** as the model for our own retry list (5m, 30m, 2h...).
5. **Derived link cache** rebuilt from scans, so a lost DB costs nothing.
6. **Template-first archive**; the model is garnish behind a deterministic check.

## What NOT to copy

1. Closing keywords for ERP tasks: GitHub will not honor them, and `Fixes TASK-...` gives false confidence.
2. Writing the link into ERP `Task.description` (clobber hazard, user rule).
3. Inbound webhooks to a laptop (needs public endpoint, breaks local-first stance).
4. Bi-directional status sync between three trackers: causes flip-flop. ERP wins, others are read.
5. Full two-way mirror tools (Jira/Linear/GitHub syncers): heavy, and they would leak private ids into the public dots repo if misconfigured.
6. Letting any LLM compose the link list. Links come from scans only.

## Gaps

- Linear branch/PR/magic-word grammar: page did not render. Verify before enforcing grammar.
- GitHub Projects v2 custom fields not researched.
- Frappe `Comment` write permissions for the agent's ERP role not tested (writes forbidden this run).
- Linear webhooks and rate limits not read.
