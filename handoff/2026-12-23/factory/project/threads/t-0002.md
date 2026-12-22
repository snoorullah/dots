## Report

Two tickets resolved and published to `wayfinder/taskspec`.

**Ticket 09, impact / risk / priority** — `1d13c12`. Four rounds, fifteen questions.
Four impact levels with a floor nobody authors; risk derived from reversibility x blast
class, local, never raising rank; research 17's tier table with imminent <=3d and near
<=14d; hard caps of 3 open P0 and 2 high-risk in flight; mandatory work in its own lane
outside the P0 cap; a 36-cell allowance table keyed on `impact_eff` so inheritance buys
rank and not budget; overrides by the principal only, expiring at 30 days. Derived values
are computed, never stored. Opened `issues/33-threshold-config.md` for the J1-J3 numbers.

**Ticket 10, subtypes** — `e8f4aa7`. Four rounds, thirteen questions.
Two axes: `type` for the rung (ticket 30), `subtype` for the kind of work. Four verbs
(add, require, forbid, narrow), never widen. Required, exactly one, local and never
inherited, with a counted `generic`. One family level, leaves only on items. Its own
append-only registry under the Register's gate. One renderer, one output shape, so no
experiment arm is confounded by wording. An unknown subtype or registry version is refused.

One change outside the ticket, at your direction: approved words now carry a `scope`
(`global`, a family id, or a leaf id), so a subtype can have its own terms while the
Register stays the single gate. Recorded as an amendment on ticket 07.

Ships the `code` family, `code-feature`, `code-fix` and `generic`. The `ops`, `sales` and
`admin` family ids are reserved empty: their atoms go to `issues/34-non-code-atoms.md`,
derived from your real non-code corpus, because ticket 01 forbids deriving them by analogy
to code.

GLOSSARY gained Impact, Risk, Tier, Allowance, Mandatory, WorkItem, Subtype, Family.
Both diffs grepped for names, hosts, emails and IPs before committing: clean.

Next in the lane: ticket 05 (size and estimates), then 11 (authoring and approval).
Stopping here as instructed.

## Next

Continue to ticket 05, size and estimates
Set the J1 to J3 numbers now (ticket 33)
Run the non-code atom research (ticket 34) before the lane moves on
Review tickets 09 and 10 before continuing
