# What may cheap agents do, and how deterministic must the harness be?

Type: grilling
Status: resolved
Blocked by: 01, 02, 03, 17, 18

## Question

Given what runs locally and which harness patterns work: which kinds of work go to cheap agents, the bar their output must clear, when a task escalates to Claude, and what 'deterministic, opinionated, trackable, observable' means concretely for this user.

## Resolution (2026-12-10, the user)

- **Cheap tier:** local models plus cloud models measured under ~$0.002 per task (stage 2: deepseek-v4.1-flash $0.0004,
  glm-5.3-flash $0.0009, particle-1 $0.0016 per run, 12/14 before the two test-writing tasks were fixed). Company work goes only
  to ZDR endpoints (07); personal data to paid no-retention endpoints (09's open point).
- **Work kinds:** spec'd fixes with a gate (named files, a gate that fails on base, a bounded diff); tests written to a stated
  behaviour list; summaries, drafts and triage (log/diff summaries, PR and commit prose, ticket bookkeeping, inbox and alert
  triage), checked by a schema or a spot-check. Reviews were not picked: cheap agents give no review verdicts.
- **Escalation ladder:** two cheap tries on different models, then Claude Sonnet, then Claude Opus (Opus 5, never 5.5), then an
  ask to the user. Every step is recorded.
- **Bar:** the gate passes in a clean worktree and the diff stays in scope (deterministic); Claude reviews 1 in 5 diffs at random,
  and every diff on company repos.
- **Deterministic, concretely** (from research 02 and the bench): temperature 0 and a seed where the endpoint supports one, a
  pinned endpoint and quantisation, a spec naming files, gate, forbidden paths and limits (now including the diff-line budget:
  stage 2 showed a hidden limit fails models unfairly), and one append-only run record per run.
- **Still to fill:** ticket 17's local numbers (blocked by a model another process keeps loaded); they rank models inside the
  tier, they do not change these rules.
- **User directive (2026-12-10):** use BAML for structured output from cheap agents (typed functions, schema-aligned parsing). Fit check: ticket 24.
