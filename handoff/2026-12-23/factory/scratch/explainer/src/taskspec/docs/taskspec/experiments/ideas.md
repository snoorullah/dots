# Idea pool

Ideas that may become arms. Nothing here is believed until an arm beats the baseline under
[PLAN.md](PLAN.md). Each idea names its source and the ticket it touches.

## Live arms

A0-A8 are in [PLAN.md](PLAN.md) section 3.

## Candidate arms from the spec-taxonomy proposal (2026-12-17)

Source: `docs/work-factory/proposals/2026-12-17-spec-taxonomy-proposal.md`, an untested sketch
handed over from the decommission session for adversarial review.

| Arm | Change | Why it is worth an arm |
|---|---|---|
| A9 | Required spec sections derived from a declared `change_type` (new / fix / refactor / config / removal / owner-action) | Mechanical, cheap to validate, and it attacks under-specification without charging every task the full section set |
| A10 | The gate is authored before the work by an agent that never sees the implementation | Red-green made structural. Directly testable: does a blind-authored gate catch more than a self-authored one? |
| A11 | Authority narrows down the hierarchy: a child's readable paths, writable paths and tools are intersected with its parent's | Maps onto `allowed_paths` / `forbidden_paths`, which bench tasks already carry, so it costs little to try |

## Already answered, no arm needed

| Proposal item | Where it already sits |
|---|---|
| Lexicon closure: an undefined noun fails compilation | Ticket 07; confirmed prior art (research 20, item 6) |
| Banned unbounded verbs (`check`, `ensure`, `properly`) | Research 20, items 1 and 6; INCOSE R7 |
| Literal expectations: exact exit code and output predicate | Ticket 04 |
| No code in specs | Problem statement, property 7 |
| Oracle must fail before the work starts | Already shipped: `model-bench validate` proves the gate fails on base and passes with the reference |
| Gate packet, enumerated options, signature, expiry | Earlier factory map: approval broker and asks |
| Authoring cost is unmeasured | PLAN.md already measures authoring tokens and minutes per spec; it runs after tickets 01-03 |

## Where the proposal looks wrong

1. **It bundles about eight untested claims as one design.** Fourteen kinds, inheritance, role
   isolation and seven rules all arrived together in one sitting. Under PLAN.md each is one arm.
2. **"Authoring cost vs execution cost" is the wrong comparison.** The measure that decides it is
   cost per *successful* task, retries and escalation included. A spec that costs more to write
   still wins if it turns a task that never passes into one that usually does. The winner bar
   already says this: +10 points held-out, cost per pass at most 20% worse.
3. **Fourteen kinds contradicts the map's starting position**, which is one base spec plus
   subtypes that add or narrow (tickets 02 and 10). The proposal's own doubt 7.1 agrees.
4. **Inheritance machinery is unproven.** Hold the map's position (flat, with explicit repetition)
   until A11 or a later arm shows that inheritance pays for its complexity.
