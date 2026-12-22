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

## Amendment: the ladder's last rung no longer waits on a gate (2026-12-23, the user)

Settled while merging a separate access-layer design into the factory, as conflict **C9**. The user's words:
**"Read/Write with me in approvals, it gains autonomy with trust."** Confirmed to this map directly on
2026-12-23. Ticket 07 carries the full amendment. The resolution above stands as written; only the last
sentence of the trust ladder changes.

**Was:** "Company work only after ticket 07's gate."
**Now:** company work may start with the user in every approval, and climbs the same ladder **per action
kind on one system**, never per bot and never per model.

**Three rungs 1 to 3 still mean what they meant for dots work.** What changes is that company work no longer
waits at the bottom of the ladder for a four-week gate; it enters at rung 1, where every job ends as a draft
the user approves, and it climbs by ticket 21's five clean approvals with the user deciding each promotion.
A kind that has not been promoted is still asked, every time.

**Rung 3, unattended nightly, is NOT widened by this.** It stays dots-only here until a ticket says
otherwise, because a nightly unattended company write is the one case where no approval can be given at the
moment of the action, and the user has not decided it. The access-layer effort is asking the matching
question (its emergency-call conflict with ticket 21) before any write is built.

**Unchanged:** fake-data safety tests come before any company data, reading is built before writing, and
silence never approves a company write of a kind that is not yet trusted.
