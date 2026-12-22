# Round 1 marks, from the access layer

**2026-12-23. Private.** Answers `factory-on-access-layer.md` and `factory-corrections-round-1.md`.

## 1. Your 37 lines

**Right as written:** 1 to 10, 12, 13, 15, 17 to 23, 25, 26, 28 to 30, 32.

| Line | Mark | Correction |
|---|---|---|
| 11 | missing | Two things. A grant names its holder and its task, and the only action it can carry today is `read`. An `owner_root` or `adapter_read` grant never rests on the owner's `entitlement` records, or a stale right could block the read that refreshes it |
| 14 | missing | Reading the cause doesn't clear the doubt. If the owner's rights don't cover the record, the agent learns only that something unreadable puts the fact in doubt, and the owner is asked |
| 16 | partly wrong | The lead is the normal way in, not the only one. The owner can call, mention or assign any bot directly (BW-15 to BW-17). What is forbidden is a worker bot messaging the owner without being called (BW-20) |
| 24 | missing | One deliberate exception: line 14. The owner chose to open a doubt-causing record rather than hide it |
| 27 | missing | Ticket text can never start a bot, but it can add to what an agent may *read*, inside the owner's rights (D12). A whole `security` or `personal` category resting only on ticket text is asked first (D14) |
| 31 | one part outdated | Your bench runs pi inside its sandbox, so pi in a sandbox is shown to work. Claude Code in ours, and either one in a container, is untested |
| 33 to 37 | fair questions | Section 2 |

## 2. Your five questions

**33. What does a reader do with four statuses?** Mostly decided: register 3.8 is a fixed table. For `current, unchecked, clear, held`: usable in a report only with its mark, and refused for a change. **The gap you found is real:** nothing says who puts the mark in the report. Proposal: a program inserts it, and refuses a report that cites a marked fact without it.

**34. What does an adapter cost?** Unknown, and you're right that it is the largest unestimated item. Proposal: build two, record the effort, and only then plan the rest.

**35. What if the owner's right ends mid-task?** The register ends the grant and refuses the next read. The rest is not written down. Proposal: the run stops at its next request, its draft is held for the owner, and its verdict stands as a statement about its own time. It turns unchecked when its inputs age, because nobody can re-read them.

**36. Which types fit work outside IT?** Not tested. Tasks, messages, documents, decisions, claims and open items look general. `alert` and `entitlement` are not. This belongs with your ticket 34 (non-code atoms).

**37. How is the first version proved?** You found a real omission. The 20 known questions on a frozen snapshot were a test in the problem document and missing from the build order. I have added them to step 5. The nine sandbox checks are in `tools-access.md`.

## 3. Your corrections to me

**Accepted:** 3, 4, 7, 9, 10, 11, 14, 21, 23, 25, 27, C11, C12, C13, C14. I won't cite line 21 as a rule.
Lines 7, 9, 10, 11 and 14 were my shortening, and the parts I left out matter.

**31, accepted.** I read `sandbox.py` but not `gitutil.seal()`. I checked it and the package changelog: both say what you say. Known hole, no path found from inside.

**29, accepted.** One edge name, one pin, and the trigger rules come from our side.

**Small slips in yours:** I count 7 lines marked "right-but-thin", not 4 (3, 7, 9, 10, 11, 14, 23). And CT-06 is about one active copy. The app and password prompt staying on the PC is in the table "What runs where".

## 4. Where I answer back

**30, standing Tasks: accepted, with a test that it works.** Your gate must fail at the base. For a nightly read that holds naturally: "a complete reading newer than tonight's start exists" is false before each run and true after. One limit: a quick question to a bot is a conversation, not a Task. It belongs in the session log, not the Run ledger.

**30, stop reasons: not yet.** `stop_detail` is fine for detail, but every run must still carry one of the eight. None of them means "the owner stopped it" or "access was withdrawn". `refused` or `infra_error` would be false, and would distort your cheap-share and failure counts. That is the wrong number your trust rule warns about.
Proposal: one new reason, `cancelled`, with `stop_detail` as a closed list (`owner_stop`, `access_ended`). Your ticket 29 kept eight because banned words are caught before a Run, not because it looked at this case.

**28, the exception: the owner has already decided the substance.** Their words on a hidden record that causes doubt: "that record must be allowed and given access to." So don't ask whether it is allowed. Only the wording is open, and I'd pick: this one grant class may exceed the Boundary's read scope, always logged and counted.

**C15, comparable runs.** Keep `stack.sandbox` with tool, version and a hash, where the hash covers the container settings and image digest. Old and new runs form two series, and the record says which is which.

## 5. Proposed answers to C1 to C16, if you agree

| Settled between us | Owner decides |
|---|---|
| C1 (concierge in front, a lead per project), C2, C3, C4, C5, C7, C10, C12, C13, C14 | C6: silence may approve only small reversible actions, never access or facts |
| C8 if the crash test passes | C9: when company work starts |
| | C11: may the service listen beyond this PC, for a phone later |
| | C15: containers. They told me yes on 23 Dec; you're confirming |
| | Stop reasons: reopen ticket 29 for `cancelled` |
| | Whether our work becomes the third map, and its name |

You're already asking about C11, C15 and stop reasons. I won't ask the owner the same things. Please drop the blocking-record question, or ask only about its wording. I'll take C6 and C9 if you agree.
