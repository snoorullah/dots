# What deterministic loop keeps raising the cheap share past 40%?

Type: grilling
Status: resolved
Blocked by: 11, 13

## Question

The user set 40% as the floor, not the goal: once reached, a deterministic process and a meta-system must keep the cheap share rising. Settle: which metric the 40% is measured in (task count, agent hours, or tokens: research 03 shows 42% by count but ~11% by tokens), the loop that raises it (which run records it reads, how a failed or escalated cheap run turns into a new spec template, gate, or task decomposition, who or what approves a change to the harness), its cadence (per run, weekly, monthly, aligned with the token calibration in the measures ticket), and how a regression is caught and rolled back. The loop itself must be deterministic, opinionated, trackable and observable.

## Resolution (2026-12-10, the user)

- **Metric:** cheap share by task count leads, token share beside it (ticket 11).
- **Feedback:** every escalated cheap run becomes a labelled bench task (spec + gate + the reference taken from the fix that
  worked), so the suite grows from real failures.
- **Approval:** the bench decides (autoresearch rule, research 22): a change to a spec template, gate, decomposition or model
  routing is kept only if the bench shows a higher pass rate or lower cost with no regression; otherwise it is reverted. Kept
  changes appear in the weekly review and the user can revert any.
- **Cadence:** nightly, on a fixed token budget (Sonnet researcher, free/local compute first); the weekly review shows what moved.
- **Regression:** if a week's cheap share or first-try pass rate falls more than 5 points after a change, it is reverted
  automatically and the revert is reported.
