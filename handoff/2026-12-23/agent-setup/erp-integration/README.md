# Frappe ERP agent integration (Claude Code)

Track agent work as Tasks in your own Frappe ERP (ERPNext + Helpdesk on one site).
An MCP server gives Claude the ERP tools. A skill tells it how to use them.
Hooks remind it and check it. A small CLI binds each session to a task.

---

## 1. What is in the box

| Path | Role |
|---|---|
| `skills/erp-tracking/SKILL.md` | How to create, assign, record, resolve tasks (templates T1 to T8) |
| `skills/task-discipline/SKILL.md` | Declare a task before working (`dots-task`) |
| `bin/erp-track-hook` | The main hook: reminders, ship detection, stop check, activity ledger |
| `bin/dots-task` | Local task CLI: declare, new, switch, list, current, none, promote, sync |
| `bin/dots-track-hook` | Records session and ticket per herdr pane (no-op outside herdr) |
| `bin/timetrack-ticket-hook` | Reports a named ticket to herdr pane metadata (no-op outside herdr) |
| `claude-hooks.json` | The `hooks` block to merge into `~/.claude/settings.json` |
| `mcp.example.json` | MCP server entry, named `erp` |
| `erp.env.example` | All config values, to copy to `~/.config/erp/erp.env` |

---

## 2. Hook lifecycle

| Event | Script and action | Effect |
|---|---|---|
| `SessionStart` | `erp-track-hook session` | Ledger line. In-scope repo: injects the tracking rule |
| | `dots-track-hook session`, `timetrack-ticket-hook session` | herdr only: label pane, clear stale ticket |
| `UserPromptSubmit` | `erp-track-hook prompt` | Ledger line only |
| | `dots-track-hook prompt`, `timetrack-ticket-hook prompt` | herdr only: remember a ticket id typed in the prompt |
| `PostToolUse` (`Bash` and `mcp__erp__(create/update/submit)_document`) | `erp-track-hook posttool` | ERP write: ledger TASK/HD ids. After `gh pr create/merge` or `git push` in scope: injects "record it now" |
| `SubagentStart` | `erp-track-hook subagent` | Same rule for subagents |
| `Stop`, `SubagentStop` | `erp-track-hook stop` | Blocks the turn once if you shipped after the last ERP write |
| `SessionEnd` | `erp-track-hook end` | Ledger line |

Turn-ending convention (passes the stop check):

> `ERP-tracked: HD NNNN, TASK-YYYY-NNNNN` or `ERP: n/a - <reason>`

Every path of every hook exits 0. A hook never breaks your session.
`ERP_TRACK_DISABLE=1` turns `erp-track-hook` off.

---

## 3. Frappe side to set up

1. **API user.** Create a user (for example `<agent-user-email>`). Tools: *User > API Access >
   Generate Keys*. Keep the key and the secret out of git.
2. **Role and permissions.** A custom role `Agent Tracker` with these on the doctypes below:

   | DocType | Needed |
   |---|---|
   | `Task` | read, write, create |
   | `Project` | read |
   | `HD Ticket` | read, write (status, resolution) |
   | `ToDo` | read, write, create (assignee fixes, T4) |
   | `Timesheet` | read, write, create (only if you log time) |
   | `User` | read (assignee lookup) |

   Do not grant delete, cancel or System Manager. The skill says never to delete or cancel.
3. **Doctypes used.** `Task` (subject, project, parent_task, status, priority, exp_start_date,
   exp_end_date, description), `Project`, `HD Ticket` (status, resolution_details, `_assign`),
   `ToDo` (allocated_to, reference_type, reference_name).
4. **Custom fields on HD Ticket** (Customize Form), only if you use the Task to Ticket mirror:
   `custom_reference_doctype` (Link to DocType) and `custom_reference_name` (Dynamic Link).
5. **Task to HD Ticket mirror (optional).** A Server Script on `Task` after insert that creates an
   HD Ticket with those two fields set. Without it, create tickets yourself or track in Tasks only.
   The skill's T2 to T4 are about tickets: skip them if you run without a mirror.
6. **Ticket statuses.** Built in: Open, Replied, Resolved, Closed. The templates also use
   `Work in Progress` and `Hold`: add them under Helpdesk settings, or edit the skill.
7. **Task naming series.** ERPNext default is `TASK-.YYYY.-.#####` (so `TASK-YYYY-NNNNN`).
   If you changed it, set `ERP_TASK_PREFIX`.
8. **MCP server.** The scripts expect an MCP server on the ERP that exposes document tools named
   `search_doctypes`, `get_schema`, `query_documents`, `get_document`, `create_document`,
   `update_document`, `submit_document` (and delete/cancel, which the skill forbids).
   If your server uses other tool names, set `ERP_WRITE_TOOLS` and the hook matcher in
   `claude-hooks.json`, and adjust the tool table in the skill. This repo does not ship the server.

---

## 4. Install on the home PC

1. **Scripts.**
   ```
   mkdir -p ~/.local/bin ~/.config/erp ~/.claude/skills
   install -m 755 bin/* ~/.local/bin/
   cp -r skills/* ~/.claude/skills/
   ```
2. **Config.**
   ```
   cp erp.env.example ~/.config/erp/erp.env
   chmod 600 ~/.config/erp/erp.env
   $EDITOR ~/.config/erp/erp.env
   ```
   Also export `ERP_API_KEY` and `ERP_API_SECRET` in your shell profile, so Claude Code can expand
   them in the MCP config.
3. **MCP server.** Merge `mcp.example.json` into `~/.claude.json` (user scope) or a project
   `.mcp.json`. Set the real URL. The server name stays `erp`, so tools are `mcp__erp__*`.
4. **Hooks.** Merge the `hooks` object of `claude-hooks.json` into `~/.claude/settings.json`.
   If you already have hooks on an event, append these entries to that event's array.
5. **Project map.** Edit section 2 of `~/.claude/skills/erp-tracking/SKILL.md` with your projects.
6. **Optional gate.** The skill mentions a PreToolUse hook that refuses edits until a task is
   declared. It is not shipped. Without it, `task-discipline` is a convention only.
7. **Optional sync.** `dots-task sync` pulls open ERP tasks into `dots-task list`.

`dots-task` is standalone Python 3 (no dependencies). State lives in `~/.local/state/dots-task/`.
A session is keyed by `CLAUDE_SESSION_ID`, else `HERDR_PANE_ID`, else the parent pid. If your
shell has none of these, set `CLAUDE_SESSION_ID` or accept per-parent-pid binding.

---

## 5. Test end to end

1. **Syntax.** `python3 -m py_compile ~/.local/bin/erp-track-hook ~/.local/bin/dots-task`
2. **Scope.** In a repo that matches `ERP_SCOPE_REGEX`:
   ```
   echo "{\"cwd\":\"$PWD\"}" | erp-track-hook session
   ```
   Expect JSON with `additionalContext` that starts `ERP TRACKING (mandatory)`.
   Outside scope it prints nothing.
3. **Local tasks.**
   ```
   dots-task new "test the hook" --project Test
   dots-task current
   ```
4. **MCP.** Start `claude` and run `/mcp`: `erp` should be connected. Ask it to list open Tasks
   with `query_documents`.
5. **Ledger.** Ask Claude to create a test Task. Then
   `tail -2 ~/.claude/ticket-desk/activity.jsonl` should show an `erp_write` line with the
   `TASK-...` id.
6. **Stop check.** In an in-scope repo make Claude run `git push` without any ERP write.
   The turn should be blocked once with "you shipped work ... after the last ERP update".
   Reply with `ERP: n/a - test` and it passes.
7. **Promote.** `dots-task promote local:1 TASK-YYYY-NNNNN` rewrites the ref and the session.

---

## 6. Notes

- Time tracking: `Timesheet` access is listed because many ERPNext setups log time, but none of the
  scripts write timesheets. `timetrack-ticket-hook` only publishes a ticket id to herdr metadata.
- Scope: `ERP_SCOPE_REGEX` is matched against `git remote -v`. Use `.` to track every repo.
  An empty value tracks none, and the hook only writes the ledger.
- Privacy: the ledger holds paths, repo names and ids, not prompts (only `dots-track-hook` keeps
  the first 120 characters of a prompt, in `~/.local/state/dots-track/`). Keep both out of git.
