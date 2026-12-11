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
