# What harness makes cheap agents reliable?

Type: research
Status: resolved
Blocked by: none

## Question

What harness designs make low-cost and local agents produce trustworthy work: spec formats that leave nothing to decide, deterministic gates (tests, linters, type checks, golden files, diff-size limits), bounded retries, escalation to a stronger model, sandboxing, and the record of every run (observability, traceability). Survey real systems and repos (Aider architect/editor split, OpenHands, SWE-agent, pi, Claude Code headless and hooks, paperclip, software-factory repos, eval harnesses). Distil what is opinionated and deterministic enough for this user, and what to avoid.

## Answer

Quality comes from the harness: a schema-validated spec, a harness-run gate, and a hard stop budget.
1. Spec names files, gate argv, forbidden paths and limits; the gate must fail on the base commit before dispatch.
2. Gate is a script exit code, re-run by the harness in a clean worktree; tests and gate files are forbidden to the agent (METR reward hacking).
3. Scope enforced by diff and hooks, not prompts; budgets on turns, seconds, cost, plus a same-error loop detector.
4. Retry ladder: 2 cheap attempts, one escalation with spec plus failure logs, then `needs-human`.
5. Planner writes the spec, cheap model executes (Aider architect/editor); tiny tool surface (mini-swe-agent, pi `--tools`).
6. One worktree per run and one append-only run record per run (run id, tokens, cost, gate exits, outcome).
7. 11 rules, 12 anti-patterns, and the 40% cheap share is measurable from the run record.

Findings: research/02-harness-patterns.md
