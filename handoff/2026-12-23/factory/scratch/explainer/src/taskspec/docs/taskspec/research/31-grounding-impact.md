# Grounding impact: what can carry an impact score without an author's opinion

Research note for ticket 31. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-21. Anything not verified is marked "unverified".
Works inside the five constraints settled in ticket 09. How scores combine is ticket 17 and is not covered here.

---

## TL;DR

1. **Impact cannot be fully grounded.** Every field that scores "value" in the surveyed practice bottoms out in someone's judgement [1][2][8][11].
2. **Rules beat raw gut.** Fixed rules cut run-to-run noise, even when the rule is wrong [11][12]. Anchoring each level to a checkable fact is how clinical scales reach high agreement [9].
3. **Six metrics are observable here.** Recurring spend, time recovered, exposure count, incident evidence, external obligations, and derived unblocking.
4. **Reversibility is real but it is risk.** It describes the cost of doing the task wrong, so it goes to ticket 09's risk score, not impact.
5. **The irreducible judgement is small.** One weight per root Goal, a few named constants, and one threshold table. All three are dated and reviewed.
6. **Some work has no grounding.** Personal and infrastructure work with no money, no dependents and no date gets `grounding: none` and a fixed appetite, not an invented number.

---

## 1. What the other fields do

| Field | What is observable | Where it still bottoms out in judgement | Lesson for TaskSpec |
|---|---|---|---|
| Cost of delay [1][2] | Dates, the shape of lateness cost (fixed date, steep, flat) | The currency value of that cost | Record the *shape* as a category; do not invent the amount |
| WSJF in SAFe [3] | Nothing: value, time criticality and risk reduction are relative Fibonacci guesses divided by a size guess | All of it | Relative scoring is vibes with arithmetic. Reject |
| RICE and ICE [4][5] | Reach can be a count from analytics | Impact is a 5-step guess; Confidence is a guess about the guess; ICE has no anchors at all | No controlled failure study found (unverified); the critique is practitioner reports. Reject free-scale value and any confidence factor |
| CVSS [6][7][8] | Technical attributes of a flaw | Base score is a formula over ordinal labels; the spec itself says it measures severity, not risk [6] | A case-control study found patching by high CVSS no better than random [7]. Observed exploitation data (KEV, EPSS) predicts better [9] |
| FMEA RPN [10] | Nothing; severity, occurrence, detection are 1-10 ratings multiplied | Ratings | Different risk profiles collide on one number (S10 O6 D2 and S2 O6 D10 both give 120). The 2019 handbook replaced RPN with a lookup table that weights severity most [10] |
| Risk matrices [11] | Nothing beyond ordinal bins | Bin edges | Can rank worse than random in constructed cases [11] |
| Clinical triage and severity scales [12][13] | Vital signs, resource counts, "needs admission" | Residual category edges | Agreement is high when levels are tied to checkable facts: ESI meta-analysis pooled reliability about 0.79, "substantial" (mixed coefficient types) [12] |
| QALY, DALY, VSL [14][15] | Population surveys fix the value set, with endpoints anchored at 0 and 1 | The conversion constant itself | One public, versioned constant used everywhere. Disputed, but consistent |
| Actuarial and FAIR [16] | Loss frequency from history, loss magnitude from claims | Priors where history is thin | Frequency times magnitude only where there is data. Calibrate estimators and score forecasts afterwards [16][17] |
| SRE error budgets [18] | Downtime minutes, request success rate | The SLO number | One chosen number, then everything downstream is measured. This is the model for the smallest judgement surface |
| Human scoring reliability [11][19][20] | n/a | n/a | Insurer audit: underwriters priced identical cases a median 55% apart; executives expected 10% [19]. Simple fixed-weight rules often match or beat expert holistic judgement [20] |

Notes on weak spots:

- No published inter-rater figure was found for RICE, ICE or WSJF value scores. Do not assume one.
- A CVSS inter-rater study exists in the literature but its figure was not checked here (unverified).
- The Howland critique of CVSS (ordinal labels fed into arithmetic) was not located in this pass (unverified); [8] is cited for the spec's own disclaimer only.

---

## 2. Shortlist: metrics observable and stable in one person plus agents

Each metric must name its source, its refresh rule, and how it is verified.

| # | Metric | What it measures | Number comes from | Refresh | Verified by |
|---|---|---|---|---|---|
| M1 | Recurring spend at stake | Currency per month removed, avoided or put at risk | Invoices, billing exports, cloud billing APIs, contract documents | Each billing cycle | Matches a statement line; a task claiming a saving cites the line item |
| M2 | Time recovered | Occurrences per period times minutes saved per occurrence | Occurrences from scheduler, CI or git logs; minutes from timing one manual run and one automated run | When usage changes, and once after completion | Post-completion remeasure; realised over predicted ratio is recorded |
| M3 | Exposure count | Number of things that stop or degrade if this fails: services, users, accounts, jobs, data stores | Inventory, service catalog, dependency manifests, cluster state | On any topology change, plus a monthly sweep | A graph query that anyone can re-run and diff |
| M4 | Incident evidence | Observed failures in the area: count, minutes down, near misses; for security, presence on a known-exploited list | Monitoring, incident log, public exploitation feeds [9] | Continuous source, read monthly | Timestamps in the log; feed entry id |
| M5 | External obligation | A dated or clause-backed constraint set by someone else: expiry, end-of-support, renewal, filing, contract term | The external document or vendor notice, linked | When the source document changes | A link and quote. Existence is binary and checkable; magnitude is recorded only if the document states one |
| M6 | Derived unblocking | Sum of the grounded impact of tasks that cannot start without this one | Computed from the dependency graph over M1 to M5 of the dependents | On every graph or score change | Recomputed by a script; never typed by a human |

Rules for using them:

1. **Impact is a tier, not a sum.** Each metric maps to a tier through the threshold table in section 4; the task takes the highest tier it can cite. Max, not sum, avoids false precision and double-counting. Ticket 17 decides how that tier joins risk and the deadline.
2. **No citation, no tier.** A tier with no named metric and source is not recorded. The task is marked `grounding: none` (section 5).
3. **M5 carries the deadline's consequence, not the date.** The date is its own field (settled). M5 records what happens at the date and who says so. The cost-of-delay "fixed date" shape [1] fits: nothing before, a step at the date.
4. **M6 is derived and computed, never estimated.** It is only as grounded as the dependents' own metrics. A graph of ungrounded tasks gives ungrounded unblocking; centrality alone is not value.
5. **Measured twice.** M2 and M1 savings are claims at planning time and measurements after. The gap is the calibration signal in section 6.

### Routed elsewhere

- **Reversibility** (backup exists, restore last tested, rollback path, one-way door) is observable and stable. It answers "how bad is it if this change goes wrong", which is risk. Send to ticket 09 and 17 as a risk input. Keeping it out of impact keeps the settled rule that risk is local and impact inherits.
- **Failure visibility** (would an alert fire) has the same split: detection is a risk input; observed past incidents are M4.

---

## 3. Reject

| Candidate | Reason |
|---|---|
| Revenue attributed to a task | The counterfactual (revenue without the task) is never observed. Attribution is an author's story. Use M1 only where a bill or contract line exists |
| "Business value" or "impact" as a free score (WSJF, RICE, ICE) [3][4][5] | The exact thing the design forbids |
| Confidence factor | An opinion about an opinion; adds a knob, removes nothing [4] |
| Raw "people affected" | A count with no severity attached. For personal work it is always one. Use M3, which counts what breaks, not heads |
| Estimated cost of delay in currency per week [1] | Right in theory, but the number is authored unless a source document states it. M5 covers the cases with a source |
| Estimated unblocking | A human guess at who depends on this. Use M6 computed |
| Graph centrality alone | Measures structure, not worth |
| Severity and urgency as separate fields | Settled in ticket 09. CVSS and FMEA show the bloat and collisions [6][10] |
| Survey metrics (NPS, satisfaction) | No sample at this scale; not stable |
| Effort, story points, token spend as a proxy for value | Already ruled out; effort measures effort |
| Agent-assigned impact scores | No evidence found that a model's value score is valid (unverified). It would launder an opinion into something that looks measured. Agents may fetch M1 to M5 evidence; they may not author the tier |
| Money planned per task | Settled: money is recorded after, never planned |
| Multiplying ordinal levels into one number [10][11] | Collisions and false precision |

---

## 4. What cannot be grounded, and the smallest surface for it

### 4.1 The statement

> **Why a root Goal matters to its owner at all cannot be derived from any observation. It stays a judgement, authored by the principal only, once per root Goal.**

Three small items hold all the residual judgement. Everything else is cited or computed.

| Item | What it is | Shape | Who authors | Review |
|---|---|---|---|---|
| J1 Root weight | How much one root Goal matters | One of 3 anchored levels: must-have, want, nice-to-have, each with a written one-line test. One field per root Goal, with a one-sentence reason | Principal only. Never an agent | Every quarter, and on any edit |
| J2 Constants | Few named numbers: value of an hour, tolerable downtime, the conversion of count to tier | A single versioned file | Principal | Every quarter; flagged when older than its interval |
| J3 Threshold table | Which metric value gives which tier, for M1 to M5 | A single versioned table | Principal, once, then rarely | Yearly, or when the rank check in 6.1 fails |

Why this is the smallest surface:

1. **Three levels, not ten.** Reliability falls and noise rises as scales get finer than raters can tell apart (unverified for this exact case; consistent with [19]).
2. **A rule applied uniformly turns noise into bias.** Noise is scatter between judges or between days; bias is a consistent tilt. A fixed table has no scatter, and its tilt can be seen and corrected [19][20].
3. **The surface does not grow with the task count.** Ten thousand tasks still sit under a handful of root weights and one table.
4. **The SLO pattern.** Pick one number deliberately, then measure everything against it [18].

### 4.2 Detecting drift

| # | Check | What it catches | Trigger |
|---|---|---|---|
| D1 | **Blind rank check.** Monthly, the principal ranks about 10 random open tasks without seeing the computed order. Compare with the computed order (rank correlation) | The rule no longer matches what the principal actually values, or the weights moved | Low agreement for two months running; the disagreeing pairs are listed |
| D2 | **Test-retest on root weights.** Re-score each root Goal blind after 30 days and compare to the stored level | Weights that change with mood | Any root level that flips |
| D3 | **Edit log of J1 to J3.** Count edits per quarter | A vibe being retuned to justify a choice | More than a small fixed number of edits per quarter |
| D4 | **Predicted versus realised.** For M1 and M2, store the claim, then the post-completion measurement. Track the ratio by author, human or agent | Optimistic claimants. This is forecast calibration [16][17] | Median ratio far from 1, or one author consistently off |
| D5 | **Effort versus weight.** Share of token and human effort by tier of root weight | Low-weight goals eating the effort | Low tier above its allowance |
| D6 | **Stale constants.** Age of every J2 and J3 entry against its review interval | Silent rot | Past interval |
| D7 | **Citation rot.** Re-resolve each cited source link and re-run each M3 query | A tier resting on something that no longer exists | Link dead or query result changed |

---

## 5. The hardest case: personal and infrastructure work with no revenue

Honest answer: for much of it, **impact cannot be grounded in value**. What can be grounded is exposure and obligation.

What still has numbers:

- **M1:** recurring bills are real for any hosted thing.
- **M2:** toil is countable for any chore that recurs; runs and time are in logs.
- **M3:** what else breaks if this breaks, from the inventory.
- **M4:** past outages and data-loss near misses, and known-exploited flags for security work.
- **M5:** certificate expiry, end-of-support dates, renewal dates, all external and linkable.
- **M6:** what this unblocks, computed.

What has none: a tidy-up, a learning project, a nicer setup, a dormant experiment. None of M1 to M6 apply and none should be invented.

What to do instead, in order:

1. **Mark it `grounding: none`.** An explicit state is better than a made-up number. The tier equals the parent ceiling times criticality (settled rule 3) and nothing more.
2. **Give it a fixed appetite, not an estimate of worth.** The principal sets the maximum tokens or hours it may use, then ships or drops it. This follows the appetite idea from Shape Up [21]: fix the budget when the value cannot be priced.
3. **Keep the allowance low by default.** Allowance follows impact, risk and deadline (settled rule 5). With no grounded impact, only risk and the deadline can raise it.
4. **Promote on evidence, not feeling.** The task leaves `grounding: none` only when an M1 to M5 fact appears: the bill, the log, the date, the incident.
5. **Report the share.** The portion of total effort sitting in `grounding: none` is a number worth watching. Rising means the system is steering by feel.

Infrastructure is easier than it looks. Most "infra for its own sake" work has M3 (dependents), M4 (incidents) or M5 (expiry, end-of-support), so it grounds as exposure, not as value.

---

## 6. Open items for other tickets

- Ticket 17: how the impact tier, risk and deadline combine. Reversibility and detection arrive as risk inputs.
- Ticket 09: the exact field list. Suggested: `impact_tier`, `impact_basis` (metric id and citation), `grounding` (cited or none), `deadline`, `appetite` for ungrounded work.
- Threshold values in J3 are unset and are the principal's call; this note does not propose numbers.
- Whether the realised measurement in D4 can be automated per metric is untested.

---

## Sources

1. Reinertsen, *The Principles of Product Development Flow* (2009): cost of delay and delay-cost shapes. Book, not re-read in this pass.
2. Arnold, "Black Swan Farming" cost-of-delay profiles (fixed-date, standard, expedite, intangible). Practitioner material, not re-read in this pass (unverified).
3. SAFe WSJF documentation: relative scoring of user-business value, time criticality and risk reduction or opportunity enablement over job size. Not re-read in this pass.
4. Intercom, RICE prioritisation (Reach, Impact, Confidence, Effort), practitioner article. Not re-read in this pass.
5. Ellis, ICE scoring (Impact, Confidence, Ease), practitioner usage. Not re-read in this pass (unverified).
6. FIRST, CVSS v3.1 specification: states that CVSS measures severity, not risk. Not re-read in this pass.
7. Allodi and Massacci, "Comparing Vulnerability Severity and Exploits Using Case-Control Studies", ACM TISSEC 2014 (preprint arXiv:1301.1275). Reported finding: patching by high CVSS score performs no better than random. Checked via search summary.
8. Howland, "CVSS: Ubiquitous and Broken", ACM Digital Threats. Not located in this pass (unverified).
9. FIRST, Exploit Prediction Scoring System (EPSS) and CISA Known Exploited Vulnerabilities catalog: observed-exploitation data used in place of severity opinion. Not re-read in this pass.
10. AIAG and VDA FMEA Handbook (2019), Action Priority replacing RPN. Reasons checked via secondary summaries; RPN collision example (S10 O6 D2 and S2 O6 D10 both 120) from the same summaries.
11. Cox, "What's Wrong with Risk Matrices?", Risk Analysis 2008. Not re-read in this pass.
12. Meta-analysis of Emergency Severity Index reliability, 19 studies, pooled coefficient 0.791 (CI 0.787 to 0.795), "substantial", mixed coefficient types: https://pmc.ncbi.nlm.nih.gov/articles/PMC4318610. Checked via search summary; full text not read.
13. CTCAE and similar anchored clinical grading: levels defined by observable clinical events. General knowledge, not re-read in this pass (unverified).
14. EQ-5D, time trade-off and standard gamble value sets; QALY critique literature. Not re-read in this pass.
15. Regulatory value-of-statistical-life practice (public, versioned per-agency constants). Not re-read in this pass.
16. Freund and Jones, *Measuring and Managing Information Risk* (FAIR); Hubbard, *How to Measure Anything*: calibrated estimation and Monte Carlo loss. Not re-read in this pass.
17. Brier score and forecast calibration, standard method. Not re-read in this pass.
18. Beyer et al., *Site Reliability Engineering* (Google), SLOs and error budgets. Not re-read in this pass.
19. Kahneman, Sibony, Sunstein, *Noise* (2021); insurer noise audit, median 55% difference vs 10% expected: https://www.strategy-business.com/article/How-noisy-is-your-company. Checked via search summary; one interview rounds it to about 50%.
20. Dawes, "The Robust Beauty of Improper Linear Models in Decision Making" (1979), and Meehl (1954): simple fixed-weight rules rival expert holistic judgement. Not re-read in this pass.
21. Singer, *Shape Up* (2019), "appetite" in place of estimates. Not re-read in this pass.
