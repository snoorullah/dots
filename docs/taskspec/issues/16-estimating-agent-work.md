Type: research
Status: resolved
Blocked by: 02
Map: [TaskSpec map](../map.md)

## Question

How can an agent Task's size, tokens, time and success odds be estimated before it runs? Prior work: task-difficulty predictors, time-horizon measurements of agents, token-budget estimation, the user's own model-bench and run records as a baseline.

## Resolution (2026-12-21)

Findings: [research/16-estimating-agent-work.md](../research/16-estimating-agent-work.md),
26 sources plus a read-only pass over the local ledger.

**The ledger holds 779 records, 480 with a gate outcome, and cannot yet fit an estimator.**
It records status, diff lines, turns, wall time, token counts, cost, model and lane. It is
missing spec feature vectors, a typed stop reason, a per-request token series, files read,
gate-authoring cost, stub results, and repeats. It also pools executors, so difficulty is
confounded with which model ran. Local signals are weak and same-direction only: diff-line
ceiling against pass rate -0.23, spec words against pass rate -0.15.

**Features worth using, strongest first:** executor identity (an input, not a spec feature),
output size, step count, context that must be read, gate features, specification weight,
under-specification, spec completeness. **Do not use:** human difficulty labels, story
points, LLM self-estimates, or a single Run's cost as a task property (the same task's
costliest Run is about twice its cheapest).

**The estimator is a reference-class lookup, not a model.** Extract a deterministic feature
vector; take the tier as a parameter; apply hard rules first (a lint finding, a gate that
fails its dry-run or passes on a stub, or a ceiling breach means `unfit`); then print
p10/p50/p90 from comparable past Runs with a support label: calibrated, thin, insufficient
data, or no estimate. `insufficient data` is a first-class output with a reason code, never a
guess.

Caveat: web claims come from abstracts and snippets, and the classical estimation sources are
cited from memory. The support thresholds are starting values for a hold-out check to set.
Feeds tickets 05 and 13.
