# Which work does the work factory run?

Type: grilling
Status: resolved
Blocked by: none

## Question

Personal and dots work, company work, or both, and in what order? Where does company work sit relative to the existing ERP rules, and what never enters the work factory at all?

## Resolution (2026-12-10, the user)

- **Scope:** both. Personal/dots work first, as the proving ground (public repo, no company data at risk).
- **Company gate:** company work joins once dots work meets ticket 06's 4-week marks (next step always shown, cheap share 40%+,
  zero dead controls, resume after a day away). The first company jobs are read-only: summaries, triage, drafts.
- **Tracking:** company work follows the existing ERP rule (one Task per PR pair, decision or fix, mirrored to HD). Whether the
  factory may write those records itself is ticket 09's question.
- **Never enters the factory:** secret values and customer/candidate PII.
- **Ask first, one action at a time** (not "never"): reading, writing or sending mail and messages; using secrets and credentials;
  deploying; k8s apply; merging PRs; releasing; "or anything" of that weight. An agent asks, the user approves or denies, and one
  approval covers one action.
- **Secrets are injected at use, never read:** after approval a broker puts the value into that one call (as the bench bridge
  does with the OpenRouter key). The value never reaches a model's context or a log. The user named Infisical's agent-credentials
  product as the kind of tool to consider: research ticket 20.

Bears on: 08 (what stays the user's: the approval list), 09 (hard limits), 12 (how an approval request may interrupt).

Revised by ticket 08 (2026-12-10): one approval per action is the default grant, not a fixed rule. Standing approvals the user
grants over time, trivial asks never raised, and emergency calls are ticket 21's question.

## Amendment: the company gate becomes a trust ladder (2026-12-23, the user)

Settled while merging a separate access-layer design into the factory, as conflict **C9** ("when does company
work join?"). The user answered in their own words: **"Read/Write with me in approvals, it gains autonomy
with trust."** Confirmed to this map directly on 2026-12-23. The resolution above stands as written and is
not deleted; this amendment replaces two of its clauses.

**What changes.**

| Clause above | Now |
|---|---|
| Company work joins once dots work meets ticket 06's 4-week marks | **No four-week gate.** Company work may join with the user in every approval |
| The first company jobs are read-only | **Read and write both, from the start**, with the user approving each action until its kind is trusted |

**What does not change.** Four conditions hold, and they are the whole of the amendment's safety:

1. **Fake-data safety tests come before any company data.** Unchanged, and it is now the only gate.
2. **Reading is built before writing**, so a write never ships before the read that verifies it.
3. **Silence never approves a company write of a kind that is not yet trusted.** This is the join with ticket
   08's "small asks go ahead if unanswered", which covers small undoable actions only, and with the user's
   2026-12-23 answer on silence: small and undoable only, with access requests and doubtful facts always
   waiting.
4. **Never enters the factory:** secret values and customer or candidate PII. Untouched.

**How autonomy is earned.** Per **action kind on one system**, never per bot and never per model, through
ticket 21's rule table and its five-clean-approvals promotion, with ticket 21's automatic demotion on any
incident. "Clean" is tightened here to: approved without edits, confirmed afterwards by a fresh reading, and
not undone.

**Added to ticket 21's never-standing list** by the same conversation: **access changes** and
**security-monitoring changes**. A standing approval able to widen access or blind the detection can hide its
own effects.

**Still open, and not ours to answer:** ticket 21's emergency call (acting alone after 10 unanswered minutes
on a reversible runbook step) cannot hold for a company system beside a rule that every change needs a fresh
re-check. It is treated as not applying to company systems until the user decides, and the question is asked
by the access-layer effort before the first write is built.
