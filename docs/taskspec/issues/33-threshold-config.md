Type: grilling
Status: open
Blocked by: 09
Map: [TaskSpec map](../map.md)

## Question

What are the actual numbers in the J1, J2 and J3 configuration, and where does the file live?

[Ticket 09](09-impact-risk-priority.md) settled that three small items hold all the residual
judgement in the scoring system, and that the validator reads them from one versioned file.
It deliberately set none of their values.

| Item | What it is | Who authors | Review |
|---|---|---|---|
| J1 | Root weight per root Goal: must-have, want, nice-to-have, each with a written one-line test and a one-sentence reason | principal only, never an agent | quarterly, and on any edit |
| J2 | Named constants: value of an hour, tolerable downtime, count-to-tier conversion | principal | quarterly; flagged when older than its interval |
| J3 | Threshold table: which value of M1 to M5 gives which of the four impact levels | principal, once, then rarely | yearly, or when the blind rank check fails |

To settle:

1. The threshold values themselves, one row per metric M1 to M5 against four levels.
2. The deadline horizons (ticket 09 starts them at 3 and 14 days) and whether they belong in
   the same file.
3. The P0 cap and the high-risk in-flight cap (ticket 09 starts them at 3 and 2): config, or
   fixed in the design.
4. Where the file lives, its format, and how the validator pins the version a TaskSpec was
   scored against.
5. The review cadence enforcement: how a stale constant is surfaced (research 31, D6).

The grounds themselves are settled: [What can impact be grounded in?](31-grounding-impact.md).
