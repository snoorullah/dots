Type: grilling
Status: resolved
Blocked by: 17, 31
Map: [TaskSpec map](../map.md)

## Question

How are impact, risk and priority defined, measured and combined, for a Task and for every level above it? Which inputs count (unblocking, cost, reversibility, deadline, the user's goals)? How does a score roll up the hierarchy? How is priority calculated from impact and risk, and who may override it?

## Settled with the user before the research (2026-12-21)

This ticket moved upstream. Effort share turned out to measure effort and call it progress,
so what work is worth has to be defined before sizing and share mean anything.

1. **Two authored scores and one date.** Impact and risk are scored; the deadline is a date,
   not a score. Severity and urgency are not separate fields: severity overlaps impact, and
   urgency is the deadline. CVSS and WSJF both bloated this way until nobody trusted the
   numbers.
2. **Impact must be grounded in observable, stable metrics**, not opinion. Which metrics is
   ticket 31's research. Until that lands, impact stays undefined rather than guessed.
3. **Impact inherits downward as a ceiling, not a value**, multiplied by whether the parent
   actually fails without this child. Unchanged inheritance makes everything under an
   important project important, and the score stops sorting anything.
4. **Risk does not inherit.** It is local: a dangerous Task can sit in a safe project and a
   safe Task in a dangerous one.
5. **Impact, risk and the deadline set the token allowance**, not the token price. Price is a
   property of the executor tier.
6. **Obligation is a flag, not a tier** (DPSE harvest, user 2026-12-22). Work owed to an outside
   party (contract, regulation, safety, legal) carries `mandatory: true` with a citation to its
   obligation ground (ticket 31, M5). A mandatory item is never dropped by the appetite rule and
   is never clamped by a parent's impact ceiling (rule 3); its tier still orders it among other
   mandatory work. No ranking formula may trade a mandatory item away.

## Resolution (2026-12-22)

Research 17 settled the shape (lookup tiers, no ordinal arithmetic, risk as allowance).
Research 31 settled what impact may rest on (six grounds, max never sum). This ticket fills
in the numbers and the remaining open items.

### 1. Impact: four levels, level 1 is the floor

| Level | Meaning | Source |
|---|---|---|
| 4 | must-have | root weight J1, or a cited M1-M5 fact at that threshold |
| 3 | want | same |
| 2 | nice-to-have | same |
| 1 | **floor** | ungrounded work, and not-required children (section 3) |

The principal's authored scale stays at three levels (J1). Level 1 is never authored: it is
what the rules assign when nothing grounds the work. `impact_basis` names the metric id, the
citation, the rater and the date; without all four the score is rejected (section 8).

### 2. Risk: derived, never authored

Risk is a lookup over two observable inputs. Nobody types a risk level.

- **Reversibility**: `one-way-door`, `restorable-untested`, `restorable-tested`.
- **Blast class**: `contained` (the Asset only), `local` (named dependents, all under the
  principal's control), `wide` (anything shared, external, or outside the principal's
  control). The M3 graph query supplies the evidence and the count; the class is what the
  table reads.

| reversibility \ blast | contained | local | wide |
|---|---|---|---|
| one-way-door | medium | high | high |
| restorable-untested | low | medium | high |
| restorable-tested | low | low | medium |

A tested restore caps even wide blast at medium. An untested restore over wide blast is high.
Risk stays local: it does not inherit in either direction, and it never raises rank.

### 3. The impact ceiling, and children the parent does not need

```
required(child, parent) = true iff the parent's tests cannot pass without the child's output
ceiling(child)  = impact_eff(parent)   if required
                = level 1 (floor)      if not required
impact_eff(child) = min(authored(child), ceiling(child))
```

**The floor does not apply to a child that cites its own M1-M5 fact.** A bill, an incident, a
dated obligation is a fact about the child, not a share of the parent's worth, so hierarchy
does not clamp it. This mirrors the mandatory rule (settled item 6): a cited fact is never
clamped by a parent's ceiling. A not-required child with `grounding: none` drops to level 1.

Authored above the ceiling is a validation error naming the parent, never a silent clamp.

**`any-of` groups.** Where either child A or child B satisfies the parent, neither is
individually required and both would wrongly drop to the floor. They are declared as one
`any-of` group: the group is required and carries the ceiling, its members take the group's
ceiling, and when one member is accepted the others close as `supersedes`.

### 4. Priority up the graph, and the tier table

`impact_ord` and `deadline_eff` propagate up `blocks` edges by max and min, as research 17
section 3.2 sets out. Deadline classes come from configured horizons, in days:

| Class | Horizon |
|---|---|
| overdue or imminent | due now, or within 3 days |
| near | within 14 days |
| later or none | beyond that, or no date |

Both horizons live in the versioned config and the class is always printed with the horizon
that produced it.

| impact_ord | later or none | near | overdue or imminent |
|---|---|---|---|
| 4 | P1 | P1 | P0 |
| 3 | P2 | P1 | P0 |
| 2 | P3 | P2 | P1 |
| 1 | P4 | P3 | P2 |

Queue order inside a tier, in order: `deadline_eff` earliest first (none last), unblocked
size largest first, own size smallest first, then stable id with the tie flagged as broken by
id. Ties are shown as ties.

### 5. Caps

- **At most 3 open P0 items.** Creating a fourth is refused until one closes.
- **At most 2 high-risk Tasks in flight.** Dispatching a third is refused.

Hard refusals, not warnings: a warning that is always on is a warning nobody reads.

### 6. Mandatory work has its own lane

A `mandatory: true` item (settled item 6, with a citation to its obligation ground, M5) sits
in one queue ordered by its own tier, drained ahead of non-mandatory work of any tier. It does
**not** consume a P0 slot; it carries its own reported count, so obligation load stays visible
instead of eating the expedite lane. It is never dropped by the appetite rule and never
clamped by a parent's ceiling.

### 7. Allowance: risk buys care, not rank

The allowance is a class, looked up from `impact_eff`, risk and deadline class. All 36 cells
are declared and versioned; a step rule ("high risk moves it up one class") would be ordinal
arithmetic and is forbidden.

**`impact_eff`, not `impact_ord`.** Inheritance up `blocks` edges buys rank, not budget: a
small blocker is dispatched early because something important waits on it, and is still a
small job. One wrong `blocks` edge must not draw an XL allowance.

| impact 1 (floor) | later or none | near | overdue or imminent |
|---|---|---|---|
| low risk | S | S | S |
| medium risk | S | S | M |
| high risk | M | M | M |

| impact 2 | later or none | near | overdue or imminent |
|---|---|---|---|
| low risk | S | M | M |
| medium risk | M | M | L |
| high risk | M | L | L |

| impact 3 | later or none | near | overdue or imminent |
|---|---|---|---|
| low risk | M | M | L |
| medium risk | M | L | L |
| high risk | L | L | XL |

| impact 4 | later or none | near | overdue or imminent |
|---|---|---|---|
| low risk | L | L | XL |
| medium risk | L | XL | XL |
| high risk | XL | XL | XL |

Classes are multiples of the reference-class estimate from research 16: S = 1x, M = 1.5x,
L = 2.5x, XL = 4x. Where there is no estimate (support label `insufficient data` or
`no estimate`), each class maps to a fixed token ceiling instead, and the output is labelled
with which path it took. Tokens throughout; price is a property of the executor tier and
never enters this table.

**Ungrounded work bypasses the table.** `grounding: none` work takes the fixed appetite the
principal set for it, ships or is dropped, and never draws an allowance from these cells.

### 8. What the function refuses

Research 17 section 5 is adopted as published, all nine rows. In particular: no grounded
metric gives `impact: unscored` and a place in a separate **unprioritised** list, never a
middle value and never a slot at the end of the queue; missing risk means no allowance, since
risk is local and cannot be borrowed from the parent; a score without a rater and a date is
rejected; a cycle in `blocks` fails validation.

### 9. Overriding a tier

The principal only, and never by editing impact or risk. A `tier_override` field carries the
overriding tier, a reason and a date; the computed tier stays visible beside it. An override
stands 30 days, then stops applying and the item appears in a review list naming the expired
override and its reason. Nothing reverts silently. Override count per quarter is a drift
check (research 31, D3).

### 10. The record

Stored, because authored or cited:

`impact_tier`, `impact_basis` (metric id, citation, rater, date), `grounding` (`cited` or
`none`), `risk_basis` (reversibility, blast class, evidence), `deadline`, `mandatory` with its
obligation citation, `appetite` (only when `grounding: none`), `tier_override`.

Computed fresh on every run, never written back:

`impact_eff`, `impact_ord`, `deadline_eff`, `deadline_class`, `risk`, `tier`,
`allowance_class`, queue position.

A stored derived value goes stale the moment the graph or a table moves, and a stale tier that
looks authoritative is worse than no tier.

### 11. J3, the threshold table

J3 turns a metric's value into an impact level: one row per metric M1 to M5, four levels. It
exists, it is versioned, it is edited by the principal alone, it is reviewed yearly or when
the blind rank check (research 31, D1) fails, and the validator reads it from a single file.

**Its numbers are not set here.** They are the principal's call and are made deliberately, not
under the momentum of a design conversation: ticket 33.
