---
name: erp-tracking
description: Track agent work in the self-hosted Frappe ERP (ERPNext + Helpdesk) as small Tasks, optionally mirrored to HD tickets, linked to the local dots-task. Use when starting work, after opening or merging a PR, after a deploy, when an owner step or decision appears, and when an erp-track-hook message fires. Has copy-ready templates.
---

# ERP tracking

Work in in-scope repos (`ERP_SCOPE_REGEX` in `~/.config/erp/erp.env`) is tracked in the ERP
(the `erp` MCP server, tools `mcp__erp__*`), one small item per ticket.
The `erp-track-hook` reminds at session start and after `gh pr create|merge` / `git push`,
and blocks the turn's end once if you shipped work after the last ERP write.

Placeholders below: `<PROJ>` is a Project name (default `ERP_DEFAULT_PROJECT`), `<owner>` is the
assignee (`ERP_ASSIGNEE`), `HD` is `ERP_TICKET_PREFIX`, `TASK` is `ERP_TASK_PREFIX`.

## 1. How the ERP works (adapt to your site)

The templates assume the common Frappe setup. If your site differs, keep the idea and drop the step.

1. A project **Task** may auto-mirror to an **HD Ticket** (Helpdesk) through a small server script or
   automation you set up (README, "Frappe side"). Mirror fields: `custom_reference_doctype`="Task",
   `custom_reference_name`=the task. No mirror: skip T2/T3/T4 on tickets and use Task status only.
2. With a mirror, **the ticket is what people track**. Closing it completes the task.
3. A mirror may assign by round-robin. Fix the assignee (T4).
4. A mirror may open the ticket as **Open** even for a Completed task. Resolve it yourself (T3).
5. HD Ticket statuses: `Open`, `Replied`, `Resolved`, `Closed` are built in; add `Work in Progress`,
   `Hold` etc. in Helpdesk settings if you want them.
6. Ticket numbers are bare (`NNNN`); write them as `HD NNNN`. Tasks are `TASK-YYYY-NNNNN`.

## 2. Which project

Keep a short map of your own, one line per area, and put it here. Example shape:

| Work | Project |
|---|---|
| Homelab infra (hosts, storage, backups) | `<PROJ-infra>` |
| Network, DNS, firewall | `<PROJ-network>` |
| Apps and services you self-host | `<PROJ-apps>` |
| Everything else | `ERP_DEFAULT_PROJECT` |

Unsure: query open projects (`Project`, `status=Open`) and pick by `project_name`.
Umbrella tasks (long-lived parents) go in `parent_task` of each child.

## 3. The process (every piece of work)

1. **Find before you create.** `query_documents` on `Task` with `subject like %<keyword>%` and
   the project. Also check the umbrella's children. Never duplicate; reference.
2. **Bind the local task.** `dots-task list --grep <word>`. If the ERP task is listed
   (`TASK-YYYY-NNNNN`), `dots-task declare` it. If you made a `local:` task, after T1 run
   `dots-task promote local:<id> TASK-YYYY-NNNNN`. Run `dots-task sync` to pull ERP tasks.
3. **Create** the Task (T1), **fix the assignee** (T4), set the ticket `Work in Progress` (T2).
4. **Ship**: PR body names the ticket (`HD NNNN` / `TASK-YYYY-NNNNN`).
5. **Record** each PR and deploy on the task (T5) as it happens.
6. **Finish**: resolve the ticket with links (T3). Waiting on someone: T6. Needs a human step: T7.
7. End your turn with `ERP-tracked: HD NNNN, ...` or `ERP: n/a - <reason>`.

**Granularity:** one ticket per PR pair, owner step, decision, incident or follow-up.
Not one per commit; not one umbrella for a week.

## 4. Templates (copy, fill the `<...>`, never leave a placeholder)

**T1 - create a task** (`create_document`, doctype `Task`)
```json
{"project": "<PROJ>", "parent_task": "<optional umbrella TASK-YYYY-NNNNN>",
 "subject": "<Imperative, <=90 chars, ids in it: Fix X in Y (repo#1234)>",
 "status": "Open", "priority": "Medium",
 "exp_start_date": "<YYYY-MM-DD>", "exp_end_date": "<YYYY-MM-DD>",
 "description": "<p><b>What:</b> <one sentence></p><p><b>Why:</b> <evidence: error, run id, metric></p><p><b>Done when:</b> <checkable condition></p><p><b>Links:</b> <PRs, runbook, related HD/TASK ids></p>"}
```
Rules: `status` Open / Working / Completed only. Priority Low / Medium / High / Urgent.
No secrets, no personal data. Done items: create as `Completed`, then T3.

**T2 - start** (`update_document`, `HD Ticket`, name `<NNNN>`): `{"status": "Work in Progress"}`

**T3 - resolve** (`update_document`, `HD Ticket`):
```json
{"status": "Resolved",
 "resolution_details": "<p><b>Done:</b> <what changed>. <b>PRs:</b> <repo#n, ...>. <b>Live:</b> <URL or command check, verified YYYY-MM-DD>.</p>"}
```

**T4 - fix the assignee** (always, right after T1 or after finding a mirrored ticket):
1. `query_documents` `ToDo`, filters `{"reference_type": "HD Ticket", "reference_name": "<NNNN>", "status": "Open"}`.
2. Wrong person: `update_document` `ToDo` `<name>` `{"allocated_to": "<owner email>"}`.
   None: `create_document` `ToDo` `{"allocated_to": "<email>", "reference_type": "HD Ticket", "reference_name": "<NNNN>", "description": "<subject>", "priority": "Medium", "status": "Open"}`.
3. Check: `query_documents` `HD Ticket` `{"name": <NNNN>}` field `_assign` shows only the owner.
Default owner: `ERP_ASSIGNEE`. Assign others only when the user said so.

**T5 - record progress** (`update_document`, `Task`): append to `description`, never overwrite:
`<p><b>YYYY-MM-DD:</b> <PR repo#n opened/merged; deployed to dev; result></p>`

**T6 - waiting**: ticket `{"status": "Hold"}` plus T5 note naming who/what it waits on.

**T7 - owner step** (a human must act): T1 with subject `Owner step: <exact action>`, description
holding the exact commands in `<pre>`, then T4 to that person.

**T8 - decision**: T1 with subject `Decide: <question>`; description lists options, a
recommendation, and after the answer: `<p><b>Decided YYYY-MM-DD by <role>:</b> <choice></p>`, then T3.

## 5. Tool usage guide

| Need | Tool | Notes |
|---|---|---|
| Find tasks/tickets | `query_documents` | filters dict; `like` with `%`; ask only for the fields you need |
| One record in full | `get_document` | |
| Field names | `get_schema` | before a doctype you have not used |
| Create | `create_document` | returns the name; then find the mirrored ticket by `custom_reference_name` |
| Change | `update_document` | partial fields only |
| Never | `delete_document`, `cancel_document`, raw SQL or script tools | ask the user |

Aggregates: `fields` take plain names; SQL strings like `count(name)` may be rejected.
Mirror lag: if the ticket is not there yet, query again a few seconds later.

## 6. Mistakes to avoid

1. Umbrella-only tracking: small items are what the user wants.
2. Leaving a wrong auto-assigned owner in place.
3. Completed task with an Open ticket.
4. Duplicating a task that exists in another project: reference its id instead.
5. Forgetting the link: every resolved ticket names its PRs and where to check it live.
6. Bare ids in prose: write `HD NNNN`, `TASK-YYYY-NNNNN (short label)`.

## 7. Activity ledger

`erp-track-hook` logs every ERP write (TASK/HD ids and status), `gh pr create|merge`, and push,
plus session/subagent start/stop, to `~/.claude/ticket-desk/activity.jsonl` (rotated at 2 MB).
`ERP_TRACK_LEDGER=0` turns it off. Declare the task first (`dots-task declare <ref>`): that is how
an agent is tied to a ticket. Any dashboard can read the JSONL; nothing extra to call.
