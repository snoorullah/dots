# Knowledge note: value, priority, size and cost in TaskSpec

Area: how the factory decides what a piece of work is worth, what order to do it in, how big it is, and how much it may spend.
Source root (all paths below are relative to it): `docs/taskspec/` inside the TaskSpec snapshot.
Marking: statements are from the sources unless tagged [inference].
Status caveat: ticket 09 is resolved except the threshold numbers; ticket 33 (the numbers) is still open; ticket 05 (size ceilings) is still open.

---

## 1. Plain-language summary

The factory hands work to AI agents. Before any agent runs, it needs answers to four questions:

1. **How much does this matter?** (impact)
2. **How dangerous is it to do?** (risk)
3. **What order should things go in, and who gets to cut the line?** (priority)
4. **How much may we let an agent spend, and how big can a job be?** (allowance and size)

The design answers with one stance: **do not let anyone type a number that sounds precise but is really a feeling.**

- Impact must point at a checkable fact (a bill, a log, an expiry date), or the work is labelled "ungrounded".
- Scores are never added or multiplied. They are looked up in declared tables.
- Risk never raises rank. It only decides how careful (how many tokens) the run gets.
- Cost is counted in tokens, not money. Money is recorded after the fact.
- The output is a tier (P0 to P4) plus a queue position, never a "priority score".
- Where evidence is thin, the system says "insufficient data" rather than guess.

Everyday picture: a hospital triage desk. Nurses do not compute a score by multiplying feelings. They check vital signs, match a chart, and assign a colour. The queue inside a colour is ordered by plain facts. A rare "life-threatening" lane has a hard cap. That is this design.

---

## 2. Concepts

### 2.1 Impact

- **Plain**: how much the work matters.
- **Definition**: one of four levels. 4 must-have, 3 want, 2 nice-to-have, 1 floor. Level 1 is never authored; the rules assign it when nothing grounds the work. The principal's authored scale has only three levels (J1). Each score records `impact_basis`: metric id, citation, rater, date. Missing any of the four and it is rejected.
- **Why**: opinion-based value scores are noise with arithmetic on top. Impact was moved upstream of size and share because effort share "measures effort and calls it progress".
- **Analogy**: a hospital severity grade tied to a checkable event (needs admission), not "feels serious".
- **Sources**: `issues/09-impact-risk-priority.md`, `research/31-grounding-impact.md`.

### 2.2 Grounding and the six grounds (M1 to M6)

- **Plain**: grounding means impact points at something you can look up.
- **Definition**: impact is the highest tier the Task can cite, as a max and never a sum. No citation means no tier.

| Ground | What | Number comes from |
|---|---|---|
| M1 | recurring spend at stake | invoices, billing exports, contract lines |
| M2 | time recovered (occurrences x minutes saved) | scheduler, CI, git logs, one timed run |
| M3 | exposure count (what stops if this fails) | inventory and dependency graph |
| M4 | incident evidence | incident log; known-exploited feeds for security work |
| M5 | external obligation (expiry, end-of-support, renewal, clause) | the linked outside document |
| M6 | derived unblocking | computed from the graph over dependents' M1 to M5; never typed |

- **Why**: every value-scoring field the research surveyed bottoms out in someone's judgement; anchoring levels to checkable facts is how clinical scales reach high agreement (reported pooled reliability about 0.79 for a triage index).
- **Analogy**: a loan officer wants the pay slip, not "I earn a lot".
- **Verification**: each ground has a refresh rule (per billing cycle, on topology change, etc.) and a way to check (a statement line, a re-runnable graph query, a link plus quote).
- **Sources**: `research/31-grounding-impact.md` sections 2 and 3; `issues/31-grounding-impact.md`.

### 2.3 Rejected grounds

Revenue attributed to a task (the counterfactual is never seen); free-scale value scores; confidence multipliers; raw "people affected" (always 1 for personal work); estimated cost of delay in currency; graph centrality alone; separate severity and urgency fields; satisfaction surveys; effort or token spend as a proxy for value; money planned per task; multiplying ordinal levels; **agent-authored impact tiers**. The last is notable: an agent may fetch evidence, but may not author the tier, because it would launder an opinion into something that looks measured. Source: `research/31-grounding-impact.md` section 3.

### 2.4 The irreducible judgement: J1, J2, J3

- **Plain**: one thing cannot be measured, namely why a top-level goal matters to its owner. So that judgement is fenced into three small items.
- **Definition**:

| Item | What | Who | Review |
|---|---|---|---|
| J1 | 3-level weight per root Goal (must-have, want, nice-to-have), each with a one-line test and a one-sentence reason | principal only | quarterly, and on any edit |
| J2 | few named constants (value of an hour, tolerable downtime, count-to-tier conversion) | principal | quarterly; flagged when stale |
| J3 | threshold table: metric value to impact level, rows M1 to M5, four levels | principal, once | yearly, or when the blind rank check fails |

- **Why**: the surface does not grow with task count. Ten thousand tasks sit under a handful of weights and one table. The pattern is borrowed from reliability engineering: choose one number deliberately, then measure everything against it.
- **Analogy**: a company's one written risk appetite that every project is then measured against.
- **Status**: the J3 numbers are deliberately unset, to be chosen "deliberately, not under the momentum of a design conversation". Ticket 33 is open. Until they exist the validator cannot score anything.
- **Sources**: `research/31-grounding-impact.md` section 4; `issues/09-impact-risk-priority.md` section 11; `issues/33-threshold-config.md`.

### 2.5 Impact ceiling (downward inheritance)

- **Plain**: a child task cannot claim to be worth more than the parent that needs it.
- **Definition**:
  ```
  required(child,parent) = parent's tests cannot pass without child's output
  ceiling = impact_eff(parent) if required, else level 1
  impact_eff(child) = min(authored(child), ceiling)
  ```
  "Multiplied by whether the parent fails without it" is implemented as a selection (0 or 1), which is valid on ordinal scales. Authoring above the ceiling is a validation error naming the parent, never a silent clamp.
- **Why**: if impact is inherited unchanged, everything under an important project is important and the score sorts nothing.
- **Exceptions**: a child that cites its own M1 to M5 fact is not clamped (a bill or an incident is a fact about the child). `any-of` groups: when either child A or B satisfies the parent, neither is individually required, so they form one group that is required and carries the ceiling; accepting one closes the others as `supersedes`.
- **Analogy**: a department head cannot grant a team a bigger budget than the department has. [inference: also like a ceiling fan limit, but the budget analogy is closer.]
- **Sources**: `issues/09-...` sections 3; `research/17-priority-models.md` 3.1.

### 2.6 Risk (derived, local, never raises rank)

- **Plain**: how bad it is if this change goes wrong.
- **Definition**: never typed. A lookup over two observable inputs, reversibility (`one-way-door`, `restorable-untested`, `restorable-tested`) and blast class (`contained`, `local`, `wide`).

| reversibility \ blast | contained | local | wide |
|---|---|---|---|
| one-way-door | medium | high | high |
| restorable-untested | low | medium | high |
| restorable-tested | low | low | medium |

  A tested restore caps even wide blast at medium. Risk does not inherit either way.
- **Why**: reversibility is observable, but it measures the cost of being wrong, so it belongs to risk and not to impact. Keeping it out of impact keeps "impact inherits, risk is local" intact.
- **Analogy**: a climbing route grade. A high-risk pitch is not a better summit; it just gets a rope, a second belayer and more time.
- **Sources**: `issues/09-...` section 2; `research/31-...` "Routed elsewhere"; `research/17-...` 3.4.

### 2.7 Deadline and deadline class

- **Plain**: a date, not a score. Severity is folded into impact; urgency is the deadline.
- **Definition**: classes from configured horizons in days: overdue or imminent (due now or within 3 days), near (within 14), later or none. The horizons are printed with the class. A missing deadline is valid. Effective deadline is the earliest over a Task and everything it blocks.
- **Why**: CVSS and WSJF "bloated" by carrying severity and urgency as extra fields until nobody trusted the numbers. Horizons are configured because wall time is only weakly predictable (research 16).
- **Analogy**: a flight departure time. You do not score it; you check how close it is.
- **Sources**: `issues/09-...` sections settled-1 and 4; `research/17-...` 3.5.

### 2.8 Priority tiers P0 to P4 and the queue

- **Definition**: `impact_ord` (impact propagated up `blocks` edges by max) against `deadline_class` gives the tier:

| impact_ord | later or none | near | overdue or imminent |
|---|---|---|---|
| 4 | P1 | P1 | P0 |
| 3 | P2 | P1 | P0 |
| 2 | P3 | P2 | P1 |
| 1 | P4 | P3 | P2 |

  Within a tier, sort by: earliest effective deadline (none last), largest unblocked size, smallest own size, then stable id (flagged "tie broken by id"). Ties are shown as ties.
- **Priority inheritance**: a small blocker of an important Task is ordered as important. This is the real-time scheduling fix for priority inversion. The validator must print why ("tier 2, inherited from T9 which it blocks").
- **Caps**: at most 3 open P0 items (a fourth is refused); at most 2 high-risk Tasks in flight (a third is refused). Hard refusals, because "a warning that is always on is a warning nobody reads".
- **Why**: inputs are two ordered levels and a date class, so only a few distinct cells exist; any finer ranking invents differences.
- **Analogy**: airport boarding groups, then seat order inside a group. The "emergency" lane has a hard seat count.
- **Sources**: `issues/09-...` sections 4 and 5; `research/17-...` sections 3 and 4.

### 2.9 No ordinal arithmetic

- **Plain**: do not add or multiply 1-to-5 ratings.
- **Definition**: allowed on scores: compare, min, max, dominance, declared lookup tables. Arithmetic only on counted or dated things: size, unblocked size, days. The old "times criticality" factor survives only as a 0-or-1 selection.
- **Why**: products and sums of ordinal ratings tie unlike things, compress ranges and can invert true order. Known defects in FMEA's risk priority number (two different risk profiles can both give 120), RICE, ICE, CVSS over ordinal choices, and risk matrices (which can rank worse than random in constructed cases). The 2019 FMEA handbook replaced the number with Action Priority lookup tables; SSVC outputs one of four named actions with no score.
- **Caveat the sources admit**: strict reading of measurement scales is contested, and equal-weight sums often predict fine. The harm argued is practical (destroyed information), not philosophical.
- **Analogy**: multiplying shoe size by a star rating. The number exists; it means nothing.
- **Sources**: `research/17-priority-models.md` sections 1, 2.1, 2.2; `issues/17-priority-models.md`.

### 2.10 Allowance (risk buys care, not rank)

- **Plain**: how many tokens this work is worth spending.
- **Definition**: a class S, M, L, XL looked up from `impact_eff`, risk, and deadline class. All 36 cells are declared and versioned. A step rule ("high risk moves up one class") would be ordinal arithmetic and is forbidden. Classes are multiples of the reference-class estimate: S 1x, M 1.5x, L 2.5x, XL 4x. With no estimate, each class maps to a fixed token ceiling, and the output says which path it took. It uses `impact_eff` and not `impact_ord`, so one wrong `blocks` edge cannot draw an XL budget: inheritance buys rank, not budget.
  - Example corners: impact 1, low risk is S in every deadline class; impact 4, high risk is XL in every class.
- **Ungrounded work bypasses the table**: it takes the fixed appetite the principal set.
- **Why**: separating "how soon" from "how much to spend" stops "high impact" silently meaning "expensive", and keeps the common case: work that matters and a cheap model can still do.
- **Analogy**: a surgeon is not first in the queue because the operation is risky; risk buys a bigger team and more theatre time.
- **Sources**: `issues/09-...` section 7; `issues/08-hierarchy-and-dependencies.md` (cost section); `research/17-...` 3.4 and 4.2.

### 2.11 Tokens, not money

- **Definition**: three separate things. **Price** is a property of the executor tier (cheap model to the top model is roughly 100x; cached to uncached roughly 10x), pure accounting. **Allowance** is how many tokens the work deserves, a decision. **Money** is recorded after a Run, never planned per Task. Price never enters the allowance table.
- **Why**: folding price into importance conflates "matters" with "costs a lot".
- **Analogy**: a fuel allowance in litres, not pounds. The price per litre changes weekly; your trip does not.
- **Sources**: `issues/08-hierarchy-and-dependencies.md` size section; `issues/09-...` settled-5.

### 2.12 Size: weight and cost

- **Definition**: `size_weight = behaviours + MUST clauses + literal groups + definitions`, exact because the vocabulary is closed. `size_cost = size_weight x tokens_per_unit(tier)`, learned per tier from the ledger, defaulting to 1 with no data. Two ceilings by decision: output size (diff lines, files) and specification weight (counted clauses). Ticket 05 must set the numbers and also estimate gate-authoring cost (writing the test is done on the expensive tier).
- **Why two ceilings**: size as originally defined measures output, not spec weight. One failed spec was two files with about 25 rules and would pass any diff-line ceiling. A 2-function spec passed a cheap model for about $0.007; a 10-function spec failed on the same model the same day.
- **Honesty rules**: print the basis ("calibrated" or "no data"); print the denominator's coverage ("19% of G as specified; G is 60% decomposed"); never blend cost with elapsed time (a small task on the critical path delays more than a big one off it).
- **Sources**: `issues/05-size-and-estimates.md`, `issues/08-...`, `research/16-...` 7.3.

### 2.13 Estimation as reference-class lookup

- **Plain**: guess nothing; look at similar past runs.
- **Definition**: extract a deterministic feature vector (output, weight, context, gate, lint, human needs); take the executor tier as an explicit parameter; apply hard rules first (any lint finding, a gate that fails its dry run or passes on a stub, or a ceiling breach means `unfit`); then print p10/p50/p90 from comparable past Runs with a support label.

| Comparable Runs | Label |
|---|---|
| 15 or more, inside observed range | calibrated |
| 5 to 14, or edge of range | thin (no cost point) |
| 1 to 4, or outside range | insufficient data (print only ceiling-derived bounds) |
| 0 | no estimate |

  The numbers 15 and 5 are starting values to be set by a hold-out check. An estimator version must cover at least 80% of outcomes on held-out data or ship as "uncalibrated".
- **Why**: nobody predicts agent cost well; run-to-run noise on one task is about as large as the spread between tasks (costliest run about 2x the cheapest). Executor identity is the strongest predictor. Human difficulty labels, story points and model self-estimates (overconfident) are the weakest. Success is more predictable than cost (reported AUC about 0.79 to 0.86).
- **Local data**: the ledger holds 779 records, 480 with a gate outcome, only small tasks (up to 90 diff lines), pooled across executors, missing spec features, typed stop reasons and gate-authoring cost. So it cannot yet fit an estimator.
- **Analogy**: estimating a house move by looking at the last ten similar moves, and saying "I have only seen two" when that is true.
- **Sources**: `issues/16-estimating-agent-work.md`, `research/16-estimating-agent-work.md`.

### 2.14 Effort share is not progress

- **Definition**: computed, never authored. `effort share = size(task) / size(ancestor subtree)`; `unblocked share` is the size of everything transitively blocked by it over the same denominator. Effort share may be displayed as effort, never as progress and never as priority. Unblocked share reads real `blocks` edges, so it lacks the defect, but it is only a sort key and display, and shares are not comparable across ancestors (use absolute unblocked size across subtrees).
- **Worked numbers**: goal total 16; T1=3, T2=5, T3=8 (blocked by T2). T1 is 19% effort; T2 is 31% effort and gates a further 50%; T3 is 50%.
- **Why**: a 3-point Task can be the whole point of a Goal. [inference: this is why ticket 09 jumped upstream of ticket 05.]
- **Analogy**: laying the last brick is 0.1% of the bricks but 100% of "the wall stands".
- **Sources**: `issues/08-hierarchy-and-dependencies.md`, `issues/09-...` preamble, `map.md`.

### 2.15 Mandatory flag

- **Definition**: `mandatory: true` marks work owed to an outside party (contract, regulation, safety, legal), with a citation to its obligation ground (M5). A mandatory item is never dropped by the appetite rule and never clamped by a parent's ceiling. It sits in its own queue, ordered by its own tier, drained ahead of non-mandatory work of any tier, and does not consume a P0 slot, so obligation load is reported separately. "No ranking formula may trade a mandatory item away."
- **Why**: obligation is a constraint, not a degree of importance. Folding it into the tier scale would either crowd out the expedite lane or let a formula trade it off. (Origin: a harvest from a related design effort, user-approved 2026-12-22.)
- **Analogy**: paying tax. It is not "high priority"; it is a separate lane you cannot skip.
- **Sources**: `issues/09-...` settled-6 and section 6.

### 2.16 Appetite and `grounding: none`

- **Definition**: tidy-ups, learning projects, nicer setups have no grounding. They are marked `grounding: none`, take only parent ceiling times criticality, and get a fixed appetite (tokens or hours) set by the principal: ship inside it or drop it. Allowance stays low by default. They leave the state only when an M1 to M5 fact appears. The share of effort in `grounding: none` is reported as a drift signal.
- **Why**: an explicit "unknown" beats an invented number. Idea borrowed from Shape Up's appetite. Much infrastructure does ground after all, as exposure (M3), incidents (M4) or expiry (M5).
- **Analogy**: a hobby budget: a fixed amount per month, no business case required.
- **Sources**: `research/31-...` section 5; `issues/09-...` section 7.

### 2.17 Refusals and the unprioritised list

The function refuses to output a tier or allowance when: impact has no grounded metric (state `impact: unscored`, list `unprioritised`, never a middle value, never the end of the queue); "required" cannot be derived (no `impact_eff`); risk is missing (no allowance, since risk cannot be borrowed); a score lacks rater and date; `blocks` has a cycle; authored impact exceeds the ceiling. A missing deadline is valid. Source: `research/17-...` section 5, adopted whole by `issues/09-...` section 8.

### 2.18 Tier override

Principal only, and never by editing impact or risk. `tier_override` carries tier, reason, date; the computed tier stays visible beside it. It lapses after 30 days and the item shows in a review list. Nothing reverts silently. Override count per quarter is a drift check. Source: `issues/09-...` section 9.

### 2.19 Stored versus computed

Stored (authored or cited): `impact_tier`, `impact_basis`, `grounding`, `risk_basis`, `deadline`, `mandatory` with citation, `appetite`, `tier_override`. Computed fresh every run, never written back: `impact_eff`, `impact_ord`, `deadline_eff`, `deadline_class`, `risk`, `tier`, `allowance_class`, queue position. Why: "a stale tier that looks authoritative is worse than no tier." Source: `issues/09-...` section 10.

### 2.20 Drift checks

Seven proposed (D1 to D7): monthly blind rank of about 10 random tasks against the computed order; 30-day test-retest of root weights; edit counts on J1 to J3; predicted-versus-realised ratios per author; effort share by root-weight tier; stale constants; citation rot. Source: `research/31-...` 4.2.

---

## 3. Key decisions and rejected alternatives

| Decision | Rationale | Rejected |
|---|---|---|
| Two authored scores plus one date | avoids severity/urgency bloat | separate severity and urgency fields |
| Impact grounded in cited facts, max not sum | no false precision, no double count | free-scale value, confidence factor |
| Impact inherits down as a ceiling | keeps score sorting | unchanged inheritance |
| Risk derived by table, local | observable, no opinion | authored risk; risk inheritance |
| Priority flows up `blocks` by max/min | blocker of important work is important | WSJF ratio (needs real durations and values); summing drivers |
| Tier from lookup table, queue by sort keys | honest resolution of the inputs | weighted score/product (explicitly ranked last) |
| Risk sets allowance and caps in-flight work | error-budget idea | risk raising rank (kept only as an off-by-default switch in research 17) |
| Not-required child gets the floor | stops inflated children | one-step-down ceiling (an open item in research 17, closed in ticket 09) |
| Obligation as a flag and its own lane | never traded away | a mandatory tier |
| Tokens for allowance | price is a tier property | money planning |
| Reference-class estimator | no authored or model-judged numbers | regression model; author estimates; story points |
| Agents fetch evidence only | stops laundering opinion | agent-authored tiers |

---

## 4. Philosophical underpinnings

1. **Honesty over precision.** "Insufficient data", "unscored", "tie broken by id" are first-class outputs. A validator that always answers "will be wrong with confidence".
2. **Judgement is allowed, but fenced and small.** Name the irreducible opinion, give it to one person, date it, review it.
3. **Facts beat feelings; rules beat gut.** Even a mediocre fixed rule reduces noise compared with fresh judgement (insurer audit: identical cases priced a median 55% apart).
4. **Separate axes stay separate.** Worth, danger, date, size, price: each its own field, never blended.
5. **Derived beats authored.** Anything that can be computed is never typed, and never stored.
6. **Refuse rather than default.** A middle value is a lie about the unknown.
7. **Make the system measurable.** No controlled study shows any prioritisation framework improves outcomes, so the function is a hypothesis; tier, allowance class and outcome are logged to test it.
8. **Hard limits over warnings.**

---

## 5. Open questions and tensions

1. **The numbers do not exist yet.** Ticket 33 is open: J3 thresholds, horizons (3 and 14 days), caps (3 and 2) as config or design, file location and version pinning, stale-constant surfacing. Until then nothing can be scored. `issues/33-threshold-config.md`, `map.md` ("Not yet specified").
2. **Size ceilings unset.** Ticket 05 is open and blocked on 02 and 16; it is still phrased around "money" in its question text, while ticket 08 settled tokens-not-money. Mild wording inconsistency. `issues/05-size-and-estimates.md` vs `issues/08-...`.
3. **Estimator is unfit to fit.** The ledger lacks spec feature vectors, typed stop reasons, per-request series, gate-authoring cost, repeats. `research/16-...` 6.3 and 6.4.
4. **Size as time.** Sort key "smallest own size first" assumes small means fast, which research 16 shows is weak. Labelled last and flagged. `research/17-...` failure mode 7.
5. **Ordinal arithmetic is contested.** Research 17 admits critics say the strict rule is too rigid. The ban rests on practical harm. `research/17-...` 2.1.
6. **Evidence quality.** Much is marked "memory" or "unverified" or read from abstracts only; no inter-rater figures for RICE, ICE or WSJF. Do not quote the figures as settled.
7. **Dependence on correct `blocks` edges.** Max propagation turns a wrong edge into a wrong promotion. Mitigated by always printing the inheriting task and by using `impact_eff` for allowance. `research/17-...` failure mode 3.
8. **Hierarchy inflation.** The ceiling only passes along a bad ancestor score, so the top is audited hardest, but J1 is by definition judgement. Same file, failure mode 2.
9. **Tension: mandatory lane versus P0 cap.** A mandatory item bypasses P0 slots and clamps, so obligation load could grow unbounded; it is "reported" but not capped. [inference] `issues/09-...` section 6.
10. **Starvation.** Low tiers can wait forever; the deadline class is the only promotion path, plus an "age of oldest waiting" report. `research/17-...` failure mode 4.
11. **Support labels** (15 and 5) are starting values, explicitly not argued.
12. **Stale text.** Research 17 lists "who may override" and "not-required child floor vs one step down" as open; ticket 09 later resolves both. Read ticket 09 as authoritative.

---

## 6. Visual ideas

1. **Triage board**: a grid with impact levels down the side and deadline classes across. A user drags a task between cells and watches its tier (P0 to P4) change. A tooltip prints the inheriting task and horizon.
2. **Ceiling cascade**: a tree of goal, project, task. Drag the root's weight from 3 to 2 and watch child ceilings drop. Toggle "required" on a child: it flashes to the floor, unless it holds a cited fact, in which case a badge shows "own evidence, unclamped".
3. **Ordinal arithmetic trap**: two cards (severity 10, occurrence 6, detection 2) and (2, 6, 10). Multiply: both 120. Switch to table lookup and watch them separate.
4. **Six grounds picker**: a task card with six document icons (invoice, log, graph query, incident, expiry notice, derived). Tier is the tallest cited; remove all citations and the card greys into "unscored, unprioritised".
5. **Allowance dial**: sliders for impact, risk, deadline; a 4x3 table highlights one cell and shows a bar of S/M/L/XL as multiples of a baseline. A separate "price" slider that visibly does nothing.
6. **Risk table plus rope**: reversibility by blast grid; a "restore tested" toggle pulls the wide column down to medium.
7. **Effort versus unblocked bar**: the 16-point example drawn as proportional blocks; T2 small but with a long arrow of dependents behind it. Label "effort, not progress".
8. **Reference-class dot cloud**: past runs as dots; the spec lands somewhere; the label changes calibrated, thin, insufficient data as dots thin out or the spec leaves the cloud.
9. **Lanes**: a road with an expedite lane (3 seats), a mandatory lane (separate counter) and the P1 to P4 lanes.
10. **Appetite jar**: a fixed jar of tokens for ungrounded work that empties; ship or drop.

---

## 7. Worked-example material

### 7.1 Non-software: a small bakery

Root goal: "bakery stays open" (J1: must-have). Candidate jobs:

1. Renew the food-safety licence, expires in 10 days. M5 with a linked certificate, so `mandatory: true`. It goes in the mandatory lane regardless of tier and does not use a P0 slot.
2. Fix the failing oven. It blocks the whole day's baking; M3 (everything baked) and M4 (two breakdowns logged). Impact 4, deadline near, so P1. It is one-way if parts are custom ordered: risk medium to high, so a bigger allowance (more care), not a higher rank.
3. Cheaper flour supplier: M1 from the invoice line. Impact 3 or 2 depending on J3; later; P2 or P3.
4. Repaint the sign: nothing to cite, `grounding: none`. Fixed appetite: one Saturday, ship or drop.
5. A shelf the oven repair needs moved first: not important in itself, but it `blocks` job 2, so it inherits P1 ordering while keeping a small allowance.
6. Authored impact of 4 on a task under a parent at 2: validation error naming the parent.

### 7.2 Software: a certificate and a cleanup

Root goal: "service stays reachable" (must-have).

1. Rotate an expiring certificate (expiry in 6 days, linked notice): M5, mandatory, overdue-or-imminent. Risk: one-way is unlikely; restore tested, blast wide, so medium. Allowance from the table: impact 4, medium risk, imminent: XL.
2. Migrate a job the nightly report depends on (M3: 4 dependents, M4: 2 incidents): impact 3, near, so P1. Restore untested, blast local, so medium risk.
3. Rename internal variables for taste: `grounding: none`, fixed appetite of a few thousand tokens; never touches the allowance table.
4. A "refactor the config loader" task a teammate claims is "very important": no M1 to M5 citation, so `impact: unscored`, listed unprioritised, not given a middle slot.
5. Someone tries to open a fourth P0: refused until one closes. A third high-risk task dispatched at once: refused.
6. Estimation: the spec has 24 counted units while past passes on the cheap tier stopped at about 10: the validator prints "weight 24, unmeasured band on this tier, advise split", not an extrapolated cost; or `insufficient data` with ceiling-derived upper bounds.
