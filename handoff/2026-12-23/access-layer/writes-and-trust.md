# Writes and trust

**Date:** 2026-12-23. **Private.** Nothing here is built.

**Decided by the owner (D23):** "Read/Write with me in approvals, it gains autonomy with trust".
**Decided by the owner (D22):** without an answer, only small, undoable actions go ahead. Access requests and doubtful facts always wait.

This is a design decision. It doesn't allow any company write today, and the ERP stays read-only until the owner says otherwise.

## How the two decisions fit together (proposed)

| Situation | No answer means |
|---|---|
| Personal work, small and undoable | goes ahead as recommended |
| Company write, kind not yet trusted | it waits, then expires as no |
| Company write, kind already trusted, small and undoable | goes ahead, and is listed |
| Anything bigger, any access request, any doubtful fact | it waits, or expires as no |

## How trust grows (proposed)

1. Trust belongs to one kind of action on one system, such as "add a comment on an ERP ticket". It never belongs to a bot or a model.
2. After 5 clean approvals in a row, the program asks the owner whether that kind may go ahead alone. The number comes from the factory's rule. Only the owner can say yes.
3. Clean means approved without edits, checked afterwards by a new reading, and not undone.
4. One wrong or undone action ends the trust for that kind, and it returns to asking.
5. The weekly page lists every trusted kind, how often it ran, and what went wrong.
6. These always ask, whatever the record: messages to people, production releases the owner didn't ask to ship, access changes, Sentinel changes, spend above the cap, and anything that can't be undone.

## What must exist before the first write

- The `approval` record type, now marked "later" in the register. A write that needs an earlier notice also needs `message`.
- The requirements marked "later" for writes: FR-10, FR-18, FR-24, NFR-11.
- Rule I17, which puts facts in doubt after our own write.
- A way to undo each allowed kind, tested first.
- The agent that reads tickets or mail still can't write. It drafts, and the broker runs only the exact action the owner approved.

## How a trusted kind is recorded (proposed)

No new record type is needed.

| Part | Where it lives |
|---|---|
| Table of action kind, system and whether it can be undone. Anything not in it is asked | `system_rule` |
| The owner's yes to one trusted kind | `decision`, with a new kind "standing approval" |
| Ending it, by the owner or after a wrong action | a revoke `decision` by the owner, or an incident record that puts it in doubt at once |
| One action | cites either its own `approval` or the standing `decision`, never neither |

`approval` stays one person's yes to one action (FR-18). A program never writes one on the owner's behalf.

**Names, shared with the factory:** Intern (read-only), Junior (one approval per action), Senior (standing approval), Principal (runs unattended at night). They describe a kind of action on one system, not a bot. After a wrong action the kind drops to Junior and must earn 5 clean approvals again.

**Register changes needed before build step 8:** the new `decision` kind, a field on `agent_action` for the standing decision, and a rule in section 5 for the drop to Junior.

**Open, for the owner before build step 8:** the factory lets an agent act alone in an emergency, if an alert goes unanswered for 10 minutes and the fix is a written step that can be undone. Until the owner decides, this doesn't apply to company systems. D2 still holds either way: re-check first.
