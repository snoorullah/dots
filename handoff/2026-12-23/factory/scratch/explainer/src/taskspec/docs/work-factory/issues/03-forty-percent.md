# How much of the real work could a spec'd cheap agent do?

Type: research
Status: resolved
Blocked by: none

## Question

Test the user's target that at least 40% of tasks go to cheap agents. Classify (a) the last four weeks of Claude Code sessions in ~/.claude/projects (by task shape, not content; no company data in the output), and (b) the plan's 110 PRs in ROADMAP.md, into: fully specifiable for a cheap agent / specifiable after a stronger model writes the spec / needs judgment. Also give the measured token baseline of those four weeks (total and by project), so the measures and boundaries tickets work from numbers, not guesses.

## Answer

40% is realistic by task count, not by tokens.
- Sessions (28 days, 66 sampled): 42% cheap-ready (27 of 28 are one security-review template), 33% after a spec, 24% judgment.
- Tokens: those cheap-ready sessions are 2.5% of output; 16 judgment sessions hold 89%. Ceiling with specs is about 11%.
- Baseline: 9.2B tokens in 28 days (8.8B cache reads, 38.6M output); W47 is 4x W48. Company work is about 70%.
- Plan PRs: 37 of 110 (34%) cheap-ready, 34 (31%) after a spec, 39 (35%) judgment. By hours: 21% / 33% / 46%.
- Raise it by choosing the metric first, standardising the brief, scripting coordinator bookkeeping, using Haiku, and adding deterministic gates.

Findings: research/03-forty-percent.md
