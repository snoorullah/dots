# Weekly review: is this system working?

**Purpose:** find out what to fix, loosen, tighten or remove. Every approved rule stands only as long as it performs.
**Size:** one page, about 10 minutes. A program builds it from stored records. No model writes the numbers.
**Starts:** the first week the first version is in use. Until then there is nothing to measure.

All targets and triggers below are my starting numbers. We correct them after four weeks of real use.

## 1. What is measured

| # | Question | Measure | Target | Revisit when | Read from |
|---|---|---|---|---|---|
| W1 | Is it right? | Wrong facts among 20 random ones, re-read live | 0 | any wrong fact | `agent_action`, `evidence` |
| W2 | Did it warn us? | Wrong facts that were shown without a doubt mark | 0 | any | `agent_action`, `evidence` |
| W3 | Is it useful? | Share of questions answered, not "unknown" | 80% | under 60% | `verdict`, `open_item` |
| W4 | Does the planner prepare well? | Hidden records hit per task | under 1 | over 2 for one kind of work | `agent_grant` |
| W5 | Does it give too much? | Prepared access never used | under 30% | over 50% | `agent_grant`, `agent_action` |
| W6 | Is ticket text widening access? | Grants resting on ticket text, and your refusals | your refusals: 0 | any refusal | `agent_grant`, `open_item` |
| W7 | Is it a burden on you? | Questions per day, and your waiting items | under 5 a day | over 10 a day | `open_item` |
| W8 | Are your approvals real? | Share you approve without change | no target | over 95% for four weeks: automate it or drop the question | `open_item`, `decision` |
| W9 | Is it fast? | Slowest 5% of lookups, and planning time per task | 5 s and 2 min | double the target | `agent_action`, `run` |
| W10 | What does it cost? | Model cost per finished task | set after four weeks | up by half in one week | `run` |
| W11 | Are the sources healthy? | Hours each source was unchecked, and rows later than its wait | 0 late rows | any late row, or 4 h unchecked | `source_check`, `coverage` |
| W12 | Is it safe? | Calls without a record, secrets found, broken log checks | 0 | any: same day, not at the review | `agent_action`, `open_item` |

W1 and W2 can't be left to the system alone, so you check 3 of the 20 yourself.

## 2. The page you get

1. **One line:** fine, needs a look, or stop using it for some kind of work.
2. **What changed since last week,** only the measures that crossed a trigger.
3. **At most three proposed fixes,** each with its evidence and what it could make worse.
4. **What happened to last week's fixes:** better, worse or no difference.
5. **What could not be measured.** A missing number is shown as missing, never as zero.

You answer each proposal: do it, not now, or drop the rule. Your answer is stored as a decision.

## 3. Rules most likely to need changing

| Decision | Watch | First check |
|---|---|---|
| D2 No emergency exception | time lost to re-reads during incidents | after the first real incident |
| D5 Five hidden records per task per day | W4, W7 | 4 weeks |
| D6 Planner prepares access | W4, W5, W9 | 4 weeks |
| D11 Age limits of 26 h and 1 h | W1, W3 | 4 weeks |
| D12 Ticket text may widen access | W6 | 2 weeks |
| D13 Whole categories allowed | W5, W6 | 2 weeks |
| Waiting times in `measured-delays.md` | W11 | every month, measured again |

Each gets a review date in its record. If the date passes with no review, it goes to the top of your list. The rule keeps working meanwhile.

## 4. When to stop

- **A wrong fact shown as certain:** that kind of fact is served as "unknown" until the cause is fixed.
- **W12 above zero:** agents lose access until you have looked.
- **Two weeks with no use:** we ask whether to simplify it or switch it off.
