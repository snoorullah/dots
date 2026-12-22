Type: grilling
Status: resolved
Map: [TaskSpec map](../map.md)

## Question

How are TaskSpec ideas tested scientifically, and what makes an idea win? The loop from idea to hypothesis to experiment to result to the next ideas: arms, suite, measures, statistics, budget, when it starts and how unattended it runs.

## Answer

Method as in [experiments/PLAN.md](../experiments/PLAN.md), with these decisions (user, 2026-12-14):

- **Winner:** held-out gate pass rate at least +10 points over the free-text baseline, confidence
  interval above zero, cost per pass at most 20% worse, and it replicates on a second model tier.
- **Budget:** up to $5 OpenRouter per round, local GPU unlimited; Claude only designs and judges.
- **Start:** after tickets 01-03 (what a Task is, what it states, what deterministic means).
- **Autonomy:** nightly and unattended inside the caps; the user reviews a morning report and can
  revert any kept change.
