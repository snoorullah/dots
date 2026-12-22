# Impact, risk and priority models: prior art for the TaskSpec validator

Research note for ticket 17. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-21. Anything not re-verified this session is marked "unverified".
Web claims marked "(checked)" were confirmed against search results and abstracts this session;
no paper body was read in full. Everything else is from memory of the named source and is
marked "(memory)". Cost and size evidence is cited from research 16, not repeated.

---

## TL;DR

1. **No published model survives the five fixed constraints as is.** All of them add or multiply ordinal scores. That is the defect to avoid, not copy.
2. **Ordinal arithmetic verdict: forbid it.** Multiplying or adding authored 1-to-N scores produces a number with no meaning. Allowed: compare, min, max, dominance, and a declared lookup table. Arithmetic only on counted or dated quantities (size, unblocked size, days).
3. **Do not output a total order from the scores.** Output a tier from a lookup table, then order inside the tier by quantities that are real (deadline, unblocked size, own size). Report ties as ties.
4. **Priority and the dependency graph are different axes.** Impact flows down parenthood as a ceiling. Priority flows up `blocks` edges as a max. The unblocked share is a sort key and a display, never a term in a formula.
5. **Risk does not raise rank.** Risk sets the token allowance and caps how much high-risk work runs at once (the error-budget idea). A dangerous Task is not more worth doing.
6. **Refuse over defaulting.** Missing grounded impact, missing risk, or unknown "parent fails without this child" yields "unprioritised", never a middle value.
7. **Evidence that any framework improves outcomes is thin.** Nothing found is a controlled study. Treat the whole function as a hypothesis to measure against the ledger.

---

## How to read the tables

- "Inputs" are what the author or data source must supply.
- "Combines by" is the arithmetic the model really does.
- "Scale defect" is whether it treats ordinal data as numbers.
- "Borrow" is one line for TaskSpec.

---

## 1. Models surveyed

| Model | Inputs | Combines by | Scale defect | Hierarchy roll-up | Borrow |
|---|---|---|---|---|---|
| Cost of delay and WSJF [12][13] | Cost of delay (value lost per unit time of delay) and job duration. Reinertsen: dollars per week. SAFe version: relative Fibonacci scores for user-business value, time criticality, risk reduction or opportunity enablement, summed, divided by relative size [12] | Ratio: weight over duration | Reinertsen's form is ratio scale. The SAFe form sums ordinal relative scores, then divides by an ordinal size (memory). | None defined. SAFe applies it per backlog level, no inheritance (memory) | The ratio rule is sound only when both terms are real quantities (see 3.2). Keep the three drivers separate; do not sum them. |
| WSJF critiques [12][13] | Same | Same | Relative scoring is re-baselined whenever a new item enters, so scores only compare within one batch (memory). The "cost of delay" is a score, not money, so it is not cost of delay [13] (unverified). Duration is the weakest input; see research 16 | None | Estimation inputs for time are the problem; TaskSpec has no authored duration. |
| Urgency profiles [13][28] | Shape of delay cost over time: expedite, fixed date, standard, intangible | Classification, not arithmetic | None; it is categorical | None | Classes of service are a proven way to avoid a single urgency number. A fixed date is a date, as constraint 1 says. |
| RICE [14] | Reach, Impact (0.25 to 3 scale), Confidence (percent), Effort | Reach x Impact x Confidence / Effort | Impact is a 5-level ordinal multiplied into a count (memory). Confidence multiplies a guess by a guess. | None | Reach is observable and countable. Keep reach-like inputs when ticket 31 grounds impact; drop the product. |
| ICE [14] | Impact, Confidence, Ease, each 1 to 10 | Product or average | All three ordinal and unanchored (memory) | None | Nothing to borrow except as a warning: no anchors, no reliability. |
| FMEA risk priority number [2][8] | Severity, occurrence, detection, each 1 to 10 | Product S x O x D | Textbook defect: the product takes only a small fraction of the 1000 possible values, and different risk profiles tie [8] (memory). The 2019 AIAG-VDA handbook replaced RPN with Action Priority lookup tables returning High, Medium or Low [2] (checked) | Rolls up by taking worst items per component | The lookup-table replacement is the precedent for our tiering. Severity weighted most. |
| Risk matrices [1][7] | Likelihood and consequence categories | Table lookup | Cox shows range compression (very different quantitative risks share a cell) and can rank worse than random when likelihood and consequence are negatively correlated [1] (checked). Hubbard and Evans find ordinal scoring adds error [7] (memory) | None | Lookup tables are fine only if the cell boundaries are declared and defended. |
| Expected value, decision analysis [25][7] | Probability, value, cost, in real units | Expectation, value of information | None, if inputs are real ratio quantities | Additive across independent items | The right model when impact is money or users. We cannot supply calibrated probabilities (research 16). Use as the eventual target for calibration, not v1. |
| Multi-criteria methods (MAUT, AHP) [25] | Weights and utilities per criterion | Weighted sum | Preferential independence is assumed; AHP has documented rank reversal when alternatives are added (memory) | Native: weights nest | Do not use weights. Their "extra" precision is invented. |
| Kano [15] | Per-feature questionnaire: functional and dysfunctional answers | Classification: must-be, one-dimensional, attractive, indifferent, reverse | None; categorical | None | Wrong domain: it classifies customer reaction to features, needs users to ask. No fit for agent work. |
| MoSCoW [16] | A person assigns Must, Should, Could, Won't | Categorical | None, but known failure: "Must" inflation. DSDM guidance caps Must at about 60 percent of effort (memory) | Per timebox | The cap on the top tier is worth copying. |
| OKR scoring [17] | Key results scored 0.0 to 1.0, 0.7 treated as good | Averaging | A subjective 0-to-1 grade is averaged (memory) | Objectives roll up to company objectives, often by alignment not arithmetic | Alignment as a link is fine; averaged grades are not. It measures achievement, not what to do next. |
| CVSS [3][4][5] | Base metrics (attack vector, complexity, impact on three properties...) | Lookup-weighted formula | Ordinal metric choices run through a formula with fixed weights; Howland argues the formula lacks justification and the output is not a measure of risk [3] (title checked, argument memory). NIST found the v3 equation fits maintainers' opinion to a mean distance of 0.13 points [5] (checked), which shows it was fitted to opinion | None | A 0-to-10 number invites false precision. See SSVC. |
| SSVC [6] | Exploitation status, technical impact, automatable, mission prevalence, public well-being impact | Decision tree to Track, Track*, Attend, Act [6] (checked) | None; categorical in, category out | Per stakeholder tree | The strongest precedent: a published decision table, four outputs, no score. |
| SRE error budget [18] | An availability target; budget is one minus the target | Burn rate against the budget | None; real ratio data | Per service | Risk appetite expressed as a quantity that caps change, not as a rank key. |
| Portfolio and bandit allocation [19][27] | Rewards observed over time; stage-gate scores | Gittins or Thompson sampling; scoring models | Bandits assume observable rewards; scoring models repeat the ordinal problem | Budget split across projects | The bandit idea fits allowance tuning once the ledger has outcomes. Not v1. |
| Critical path and critical chain [20] | Task durations, dependencies | Longest path; slack | None, if durations are real | Native over the graph | Rank by what is blocked, not by opinion. Needs durations we do not have (research 16). Use graph structure only. |
| Smith's rule and Sidney decomposition [10][11] | Weights and processing times, plus precedence | Order by weight over time; with precedence, by best "initial set" ratio | None if weights are real | Native over precedence | The formal basis of WSJF, and the exact bridge to the unblocked share (section 3.3). |

---

## 2. Findings that shape the design

### 2.1 Ordinal scales and arithmetic

1. Stevens' scale types allow only order statistics (median, percentile, rank correlation) on ordinal data [9].
2. Strict reading is contested. Critics say Stevens' rules are too rigid for practice [26] (memory). Equal-weight sums of rough ratings often predict as well as fitted models [22] (memory).
3. The sharper practical harm is not philosophical. It is destroyed information: products tie unlike things (RPN [8]), cells hide order-of-magnitude differences (range compression [1]), and the ranking can invert the true order [1].
4. Adding or multiplying produces a number that looks continuous and is not. Readers then compare 12 against 9 as if the gap meant something.
5. One exception is real: if each level is defined as an order of magnitude (level 3 means about 10 times level 2), then the level is a logarithm, and adding levels multiplies magnitudes. That requires ticket 31 to define anchors that way, and it holds only for one score at a time. Not assumed here.

### 2.2 Why a total order is the wrong output

1. Inputs are two ordered levels and one date. With k levels per score there are only k x k x (date classes) distinct cells. Any scheme with more than that many distinct ranks is inventing the difference.
2. SSVC [6] and AIAG Action Priority [2] both moved from scores to a few named outcomes. Both are the successors of numeric forerunners.
3. A Pareto frontier [25] is the honest partial order, but with coarse ordinal inputs almost everything is tied or incomparable, so the first frontier layer is large and the layers do not help a queue.
4. A dispatcher still needs one next item. So: tiers for meaning, a fixed list of sort keys for the queue, and ties shown as ties (section 4).

### 2.3 Reliability and effect on outcomes

1. Judgement noise is large and measurable. Independent raters often disagree where they believe they would agree [21] (memory). The remedy proposed there is structured, independent ratings of separate dimensions before any aggregation [21] (memory). That fits two separate authored scores plus a date.
2. CVSS: a user study of 196 raters found several base metrics (attack vector, user interaction, scope) not consistently assessed on the same vulnerabilities [4] (checked). An earlier expert-agreement study exists [29] (cited by later work; findings unverified here).
3. No inter-rater study found in this pass for WSJF, RICE, ICE, MoSCoW or FMEA rating (unverified; absence of evidence).
4. Outcomes: portfolio studies link scoring-model use to better performance, but they are correlational and rely on self-report [27] (memory). Cox argues risk matrices can be worse than random [1] (checked). No controlled trial of any framework against none was found. Reinertsen's claim that the ordering matters more than precision is argument, not measurement (unverified).
5. Consequence: the design must make its own measurement possible (section 6).

---

## 3. How the pieces combine

### 3.1 Impact down the hierarchy

```
required(child, parent) = true iff the parent's tests cannot pass without the child's output
ceiling(child)  = impact_eff(parent)   if required
                = floor level          if not required
impact_eff(child) = min(authored(child), ceiling(child))
```

1. "Multiplied by whether the parent fails without the child" is satisfied as a selection, not a product. Multiplying by 0 or 1 is selection and is valid on any scale. A fractional factor would create a value not on the scale, so it is not allowed.
2. `required` is derived from the parent's tests and the dependency edges, not authored. If the graph cannot say, `required` is unknown and `impact_eff` is not computed.
3. Authored above ceiling is a validation error, not a silent clamp. A clamp hides a disagreement the author should resolve.
4. Alternatives (either child A or child B satisfies the parent) make neither individually required. Model the pair as one `any-of` group that is required. Open item; not decided here.

### 3.2 Priority up the graph

```
impact_ord(T)   = max( impact_eff(T), max over D in dependents(T) of impact_ord(D) )
deadline_eff(T) = min( deadline(T),  min over D in dependents(T) of deadline_eff(D) )
```

1. A blocker of an important Task is at least as important for ordering. This is priority inheritance, the fix for priority inversion in real-time scheduling [23]. Deadlines inherit the same way, as in earliest-deadline-first scheduling [24].
2. `max` and `min` are valid on ordinal levels and on dates. No arithmetic is introduced.
3. This is not the downward ceiling. Parenthood limits what a child may claim; `blocks` raises what a blocker deserves. Different edges, different direction, different operator.
4. The validator must always print the reason: "tier 2, inherited from T9 (blocks it)".

### 3.3 The unblocked share

1. The unblocked share from research 08 reads `blocks` edges and sizes, both real. It is safe to sort on.
2. Shares are not comparable across ancestors. 50% of a small Goal can be less work gated than 10% of a large one. For ordering across subtrees use the absolute unblocked size (in size units). Show the share only inside one ancestor.
3. Smith's rule [10] says order by weight over time. Sidney decomposition [11] handles precedence: a Task is ranked by the best ratio among the sets it must be part of, so a small low-weight blocker takes the ratio of the valuable work behind it. With ordinal weights we cannot compute ratios, so we approximate it in two parts: `impact_ord` carries the weight upward (3.2) and the unblocked size is a tie-break among equal tiers.
4. Caveat: the general problem of ordering with precedence is hard (Lawler, NP-hard) [11] (memory). The recommended rule is a heuristic, and is labelled as one.

### 3.4 Risk

1. Risk is local and does not inherit (constraint 4). It also does not raise rank here.
2. Risk sets the allowance and a limit on in-flight work: no more than a configured number of high-risk Tasks open at once. This is the error-budget idea [18]: an appetite that throttles change, with the order chosen separately.
3. An alternative a user may prefer: within a tier, schedule high-risk Tasks first so surprises surface early. Listed as a switch, off by default. It is the one place where risk would touch rank.

### 3.5 Deadline

1. A date. It becomes a class by comparing against a horizon: overdue or imminent, near, later or none.
2. Horizons should come from remaining chain length when durations exist. Research 16 says wall time is weakly predictable, so v1 uses horizons set in configuration, in days, and says so.
3. No urgency score. The class is a pure function of the date.

---

## 4. Recommended priority function

### 4.1 Pipeline

```
1. validate inputs        (refuse on gaps, section 5)
2. impact_eff             (3.1)
3. impact_ord, deadline_eff   (3.2)
4. deadline_class         (3.5)
5. tier = TABLE[impact_ord][deadline_class]      declared, versioned
6. allowance_class = ALLOW[impact_eff][risk][deadline_class]   declared, versioned
7. queue order within tier by keys:
     a. deadline_eff earliest first (none last)
     b. unblocked size, largest first
     c. own size, smallest first
     d. stable id, and flag "tie-broken by id"
```

### 4.2 Example tier table (k = 4 impact levels, 3 deadline classes)

Boundaries and level names are ticket 31's. This shows the shape only.

| impact_ord | later or none | near | overdue or imminent |
|---|---|---|---|
| 4 | P1 | P1 | P0 |
| 3 | P2 | P1 | P0 |
| 2 | P3 | P2 | P1 |
| 1 | P4 | P3 | P2 |

1. P0 is the expedite class and has a hard cap on how many may exist, copying the MoSCoW cap [16] and the Kanban expedite limit [28].
2. The table is policy. It is versioned and changed by the same gated process as the vocabulary (research 20).
3. The allowance table is a second lookup returning a class (for example S, M, L), mapped to a multiple of the research 16 estimate, or to a fixed ceiling when there is no estimate. Price never enters it.

### 4.3 What the function returns

1. A tier, an allowance class, and a position in the queue.
2. For every Task, the basis: which inputs, which inherited, which defaulted (none are), and the sort key that decided its position.
3. Never a number called "priority score".

### 4.4 Ranked options

| Rank | Option | Why |
|---|---|---|
| 1 | **Lookup-table tiers, then lexicographic keys, risk as allowance and cap** (section 4.1) | Meets all five constraints. No ordinal arithmetic. Precedent in SSVC [6] and Action Priority [2]. Graph effects use max, min and sort only. |
| 2 | Same, with risk-first within a tier switched on | Useful when learning matters more than throughput. Keeps constraint 4. Adds a second reading of "risk". |
| 3 | WSJF-style ratio with impact levels anchored as orders of magnitude (2.1 point 5) | Gives a real ratio if ticket 31 can supply logarithmic anchors. Needs calibrated sizes and durations we lack. Revisit once the ledger holds outcomes. |
| 4 | Weighted sum or product of impact, risk, urgency | Rejected. Breaks the ordinal verdict, invents precision, and contradicts constraint 1. |

---

## 5. What the function must refuse

| Missing or bad input | Output |
|---|---|
| Impact has no grounded metric (ticket 31 undefined) | `impact: unscored`. No tier. The Task sits in an "unprioritised" list, never in the middle. |
| `required` cannot be derived | No `impact_eff`. Show authored impact only, marked uncapped. |
| Authored impact above ceiling | Validation error naming the parent. |
| Risk absent | No allowance. Risk is local, so it cannot be borrowed from the parent. |
| Deadline absent | Valid. Treated as none, and `deadline_eff` may still come from dependents. |
| Deadline in the past with no explanation | Class overdue. Not an error. |
| Cycle in `blocks` | Fail (research 08). |
| Score authored without a rater and a date | Reject. Provenance is required so stale scores can be flagged. |
| Duration needed (slack, horizon from chain length) | Print "no data". Fall back to configured horizons, labelled. |
| Cost basis missing | Allowance falls back to a fixed ceiling, labelled, per research 16 support labels. |

---

## 6. Failure modes

1. **Inflation.** Authors raise impact to jump the queue. Counter: the ceiling, the grounded metric, a cap on P0 and P1, and a published share of Tasks per tier.
2. **Inflated ancestor.** The ceiling only passes along a bad score. Counter: audit the top of the hierarchy hardest.
3. **Bad `blocks` edges.** Max-propagation turns a wrong edge into a wrong promotion. Counter: always print the inheriting Task.
4. **Starvation.** Low tiers wait forever. Counter: the deadline class promotes across tiers; report the age of the oldest waiting item.
5. **Ties.** Four levels produce many ties. They are shown, not hidden.
6. **Table drift.** The tier table silently encodes taste. Counter: version it, and review it against outcomes.
7. **Size as time.** Key 7c assumes smaller means faster, which research 16 shows is weak. It is last and labelled.
8. **No outcome feedback.** Without measurement the function cannot be improved. Counter: log tier, allowance class and outcome (tokens used, retries, whether the work was reopened) per Run, so tier agreement with later reality can be checked.

---

## 7. Open items for ticket 09

1. Number of impact levels, anchors and units: ticket 31.
2. Deadline class horizons and the P0 cap.
3. Whether a not-required child gets the floor level or a one-step-down ceiling.
4. `any-of` groups for redundant children (3.1 point 4).
5. Who may override a tier, and whether an override is recorded as a separate field with a reason.

---

## 8. Reproducibility notes

1. Searches run 2026-12-21: Cox 2008, AIAG-VDA Action Priority, Howland CVSS, CVSS inter-rater studies, SSVC. Snippet level only.
2. Sources marked memory were not re-opened: Reinertsen, RICE, ICE, Kano, MoSCoW, OKR, Smith, Sidney, Lawler, Gittins, Dawes, Noise, critical chain critiques, Velleman and Wilkinson.
3. Where a claim says "unverified", treat it as a lead, not a finding.

---

## Sources

1. https://ideas.repec.org/a/wly/riskan/v28y2008i2p497-512.html (Cox, What's Wrong with Risk Matrices, Risk Analysis 28(2), 2008)
2. https://aiag.org/FMEA (AIAG-VDA FMEA Handbook 2019, Action Priority)
3. https://www.sciencegate.app/document/10.1145/3491263 (Howland, CVSS: Ubiquitous and Broken, DOI 10.1145/3491263)
4. https://arxiv.org/abs/2308.15259 (CVSS scoring inconsistencies, user study)
5. https://csrc.nist.gov/pubs/ir/8409/final (NIST IR 8409, CVSS v3 equation against expert opinion)
6. https://cisa.gov/ssvc and https://certcc.github.io/SSVC/ssvc_overview (SSVC)
7. Hubbard and Evans, Problems with scoring methods and ordinal scales in risk assessment, IBM Journal of R&D, 2010 (memory)
8. Bowles, An assessment of RPN prioritization in a FMECA, 2003 (memory)
9. Stevens, On the theory of scales of measurement, Science, 1946
10. Smith, Various optimizers for single-stage production, Naval Research Logistics Quarterly, 1956
11. Sidney, Decomposition algorithms for single-machine sequencing with precedence relations, Operations Research, 1975; Lawler, Sequencing jobs to minimize total weighted completion time subject to precedence constraints, 1978 (memory)
12. Reinertsen, The Principles of Product Development Flow, 2009; SAFe WSJF article, https://framework.scaledagile.com/wsjf (memory)
13. Arnold and Yuce, Black Swan Farming using Cost of Delay, 2013 (memory)
14. Intercom RICE prioritization write-up; Sean Ellis on ICE (memory)
15. Kano et al., Attractive quality and must-be quality, 1984 (memory)
16. DSDM Agile Project Framework, MoSCoW prioritisation (memory)
17. Doerr, Measure What Matters, 2018; Google re:Work OKR guide (memory)
18. Google, Site Reliability Engineering (2016) chapter 3, and The Site Reliability Workbook, chapter on alerting on SLOs (memory)
19. Gittins, Bandit processes and dynamic allocation indices, 1979 (memory)
20. Kelley and Walker, 1959; Goldratt, Critical Chain, 1997; Raz, Barnes and Dvir, A critical look at critical chain project management, 2003 (memory)
21. Kahneman, Sibony and Sunstein, Noise, 2021 (memory)
22. Dawes, The robust beauty of improper linear models, 1979 (memory)
23. Sha, Rajkumar and Lehoczky, Priority inheritance protocols, 1990 (memory)
24. Liu and Layland, Scheduling algorithms for multiprogramming in a hard real-time environment, 1973 (memory)
25. Keeney and Raiffa, Decisions with Multiple Objectives, 1976; Belton and Gear on AHP rank reversal, 1983 (memory)
26. Velleman and Wilkinson, Nominal, ordinal, interval and ratio typologies are misleading, 1993 (memory)
27. Cooper, Edgett and Kleinschmidt, portfolio management for new products, 1999 onward (memory)
28. Anderson, Kanban, 2010, classes of service (memory)
29. Holm and Afridi, An expert-based investigation of the Common Vulnerability Scoring System, Computers and Security, 2015 (existence confirmed as cited by later work; findings unverified)
