# Chapter definition of done

What a DPSE chapter must contain before it counts as specified. Ticket:
[06](issues/06-chapter-definition-of-done.md). Register: [REGISTER.md](REGISTER.md).
Map: [map.md](map.md).

This exists because the private source delivered requirements with no checker and tests with
no inputs. Every rule below is aimed at that one failure; anything that did not aim at it was
cut.

---

## 1. The exit bar

| Status | Meaning |
|---|---|
| `planned` | No text exists |
| `drafted` | Text exists; nothing below is guaranteed |
| `reviewed` | Everything in sections 2 to 5 holds |
| `final` | Every named check has a running checker and fixtures, and a traceability entry |

**The series is complete when every chapter is `reviewed`.** The destination is "each chapter
specified", and `reviewed` is what specified means here. `final` stays defined, and it is a
later, separate effort: at roughly ten normative statements a chapter, `final` is around 700
checkers, which is a bigger project than the one registered. No chapter is held back from
`reviewed` for want of a running checker.

---

## 2. Normative statements

1. A normative statement MUST use `MUST` or `MUST NOT`. No other obligation verb exists
   (TaskSpec ticket 29 settled this: SHOULD becomes a MUST with an observable unless-clause or
   is deleted; MAY is data, not a verb).
2. Every normative statement MUST carry an inline id: `[DPSE-V1.C04-R007]`.
3. Every normative statement MUST carry a **named check** on the line below it, in the form
   `check: <input> -> <verdict>`, where:
   - the **input** is a concrete artifact: a named file, field, record or value, not a
     situation;
   - the **verdict** is binary and computable from that input alone.
4. The words **judgement**, **reviewer confirms**, **appropriate**, **reasonable** and
   **reads well** MUST NOT appear in a check. A check that needs a person to weigh something
   is not a check.
5. Every normative statement MUST carry one inline **fixture** of one to three lines: a
   smallest passing case or a smallest failing case, written out, not described.
6. A statement whose check cannot be written in that form MUST be demoted to rationale in the
   same sitting. It stops being normative, loses its id, and keeps no obligation verb.

Rules 3 to 5 are the whole point of this document. A MUST with no input and no verdict is
what the source produced, and it is what the chapter must not ship.

---

## 3. Requirement ids

- **Form:** `DPSE-V<volume>.C<nn>-R<nnn>`, zero-padded, allocated in order within a chapter.
- **Chapter-scoped.** The volume and chapter part is frozen at allocation. A chapter that
  moves keeps its ids; they are not renumbered to match its new place.
- **Append-only, never reused.** A withdrawn requirement is marked superseded where it stands.
  A retired number is never issued again, so an external citation can never silently point at
  a different rule.
- **Ids live in the chapter text**, not in a hand-kept ledger. A script extracts them on
  demand and fails on: a duplicate id, a reused id, a normative statement with no id, a
  normative statement with no check line, a check containing a banned word, a normative
  statement with no fixture.

That script is the series' first real checker, and it is what makes `reviewed` mechanical
rather than a claim. It does not exist yet; writing it is the first implementation task.

---

## 4. Chapter skeleton

Five headings, this order, every chapter. A checker tests that they exist.

| # | Heading | Holds |
|---|---|---|
| 1 | Purpose and scope | What the chapter settles, what it excludes, and its rationale and theory in prose. Where the chapter has no contracts or no algorithms, one line here says so |
| 2 | Objects and relations the chapter owns | The typed objects and relations introduced here, with their fields. Contracts and schemas live here when the chapter has them |
| 3 | Normative statements | The MUSTs: id, statement, check, fixture (section 2). Algorithms and procedures live here when the chapter has them |
| 4 | Failure and edge cases | What happens when an input is missing, contradictory, stale or out of the chapter's extent |
| 5 | Worked examples | Section 5 of this document |

**"None, and why" is required for headings 2 and 4 only.** Those are the two that real
chapters skip by accident, so an empty one must say so explicitly. The others may simply be
short. Open questions and limitations go in a free-form tail list, which is optional.

---

## 5. Worked examples

The five kinds of work, fixed:

1. software and product change
2. IT and security operations
3. research and analysis
4. commercial work (sales, marketing, accounts)
5. personal admin

Rules:

1. A chapter MUST have at least two worked examples.
2. Together they MUST span at least two of the five kinds.
3. **The first worked example MUST NOT be software.** This is the rule that keeps software
   from becoming the default, and it has no exemption.
4. A chapter listed as **structural** in section 6 may have one worked example instead of two.
   Rule 3 still binds it.

---

## 6. Structural chapters

A structural chapter is one whose subject is the series' own machinery rather than any kind of
work: requirement language, id grammar, wire formats. Forcing a commercial-work example into
one produces a fake example, which is worse than none.

**The exemption may be claimed only by being listed here, and this list is capped at ten.**
If an eleventh chapter needs it, the rule is revisited rather than quietly widened.

| Chapter | Why it is structural |
|---|---|
| _(none yet; added as chapters are written)_ | |

---

## 7. What this does not require

Stated so it is not re-litigated per chapter:

- A running checker, to reach `reviewed` (section 1).
- A hand-maintained requirement ledger (section 3).
- Three kinds of work per chapter, or any example count per normative statement (section 5).
- The source's eight levels as eight headings (section 4).
