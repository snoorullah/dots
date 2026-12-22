---
name: task-discipline
description: Declare the task before editing files or running commands. Use at the start of every session, and whenever the user's request changes to different work. Covers dots-task list, declare, new, switch and none.
---

# Task discipline

Every session works on a declared task. Reading, searching and `dots-task` itself are always allowed.
(Optional: a PreToolUse gate hook can refuse edits and shell commands until one is declared.
The bundle does not ship it; this skill is the convention either way.)

1. **Pick** an existing task: `dots-task list` (add `--grep word` or `--project p`).
2. **Declare** it: `dots-task declare <ref>`.
3. **No match?** Create a local task: `dots-task new "<short title>" --project <p>`.
   Add `--parent <ref>` when it is a step of a bigger ticket.
4. **Different work later?** `dots-task switch <ref>`, or `dots-task new ...`.
   If unsure whether the user wants it logged, ask: "log this as a ticket?"
5. **Trivial and not work** (a quick question, no files touched):
   `dots-task none "<reason>"`. It is logged, so use it honestly.

Rules:

- Titles say what, in a few words. No secrets, no customer data.
- Personal work: new tasks are LOCAL only. Never file a GitHub issue or ERP ticket for it.
  The user promotes local tasks later (`dots-task promote <local-ref> <ref>`).
- Work in repos that match `ERP_SCOPE_REGEX` (see `~/.config/erp/erp.env`) is the exception:
  it MUST be tracked in the ERP. Follow the `erp-tracking` skill: find or create the ERP Task,
  then `dots-task declare TASK-YYYY-NNNNN`, or `dots-task promote local:<id> TASK-YYYY-NNNNN`
  for a local task you already made. `dots-task sync` pulls open ERP tasks into the list.
- `dots-task current` shows what this session declared.
- If a Stop hook says the turn looks like different work, do what it says:
  switch, create, or ask the user. Do not argue with it twice.
