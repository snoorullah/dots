# How does the work factory build itself?

Type: grilling
Status: resolved
Blocked by: 14

## Question

What gets hand-built first (the smallest work factory that can take a job), its first jobs (the Phase 0 pain: notifications, dead buttons, wallpaper bug), how its work is verified, and the trust ladder by which it earns the right to run unattended.

## Resolution (2026-12-10, the user)

- **First build:** all of it, as thin slices: the foreman pipeline (reusing the model bench), the self-built approval broker and
  run records, plus the concierge, the advisory board with its domain files, the planner and the ops watcher. The order of the
  slices inside that build is for the plan re-derivation (the next effort).
- **First jobs:** every Phase 0 pain fix, one after the other: dead buttons, wrong numbers, notifications, the wallpaper bug.
- **Builder:** Claude by hand first (Opus 5 plans, Sonnet implements, in reviewed PRs); from then on every new part is a job the
  factory runs on itself.
- **Trust ladder:** 1) every job ends as a draft the user merges; 2) after 2 clean weeks, ticket 21's standing approvals start;
  3) then unattended nightly runs, dots only. Company work only after ticket 07's gate.
