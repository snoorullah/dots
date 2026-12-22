Type: task
Status: open
Blocked by: 01, 02, 14
Map: [TaskSpec map](../map.md)

## Question

Build the experiment suite: the 20 bench tasks, today's 7 failed specs rewritten as gated tasks (private, local only), and non-code tasks for ops, sales/marketing and personal admin. Split tune and held-out; record the split so the held-out set is never read while designing arms.

## Progress (2026-12-22)

53 of 60 built. 20 code tasks existed; 33 non-code tasks added (ops runbook, sales email,
personal admin, 11 each), all validated, all deterministic gates. Split recorded before any
arm: [experiments/suite/suite.toml](../experiments/suite/suite.toml) (27 tune, 23 held-out,
10 sealed). Details and limits: [experiments/suite/SUITE.md](../experiments/suite/SUITE.md).
Left: the 7 private rewritten failed specs (need the original specs and their repos), a code-gate mutation
check of the gates, and the A0 floor/ceiling calibration. Stays open until those are done.
