Type: grilling
Status: open
Blocked by: 02, 16
Map: [TaskSpec map](../map.md)

## Question

How is a Task sized, and how are its cost (tokens, money, share of the weekly budget), its time and its human needs estimated before it runs? What is the size limit for one Task, and does it differ per model tier? What happens when a TaskSpec is over the limit: split, escalate, or reject?

## Notes from research 14 (2026-12-21)

- **Size is the strongest predictor in the real data.** A 2-function spec passed on a cheap
  model for about $0.007; a 10-function spec failed on the same model the same day.
- **`size` as defined measures output, not specification weight.** One failed spec was two
  files and roughly 25 rules of prose, and would pass any diff-line ceiling. A ceiling on
  behaviours or test scenarios is needed alongside the output ceiling.
- **Discovery cost is real.** Prompt tokens ran 7x to 12x completion tokens because models
  searched for files the author already knew. Read scope says where a Task may read, not what
  it should read; the ref slot (ticket 27) can carry file-plus-symbol anchors.

## From the v1.1 amendment (2026-12-21)

Two ceilings now exist by decision: output and specification weight. This ticket sets the
numbers for both, per model tier if the evidence calls for it. It must also estimate
**gate-authoring** cost, because rule 6 moves test writing to the expensive tier.
