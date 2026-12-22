## Report

**Ticket 23 (suite): 53 of 60 built. Ticket 22 (harness): design only, no code.**
Neither is resolved, so nothing was pushed to `wayfinder/taskspec`. Work is on branch `hp/factory/t-0003-experiment-harness-and-suite-tickets-22` (2 commits).

Your answers this sitting:

| Question | Answer |
|---|---|
| Harness language | wait for ticket 32 (so no harness code written) |
| Location | factory part of dots (used `nix/pkgs/model-bench/tasks`, `docs/taskspec/experiments`) |
| Suite size | all 60 now |
| Arm rendering | interim facts file per task + arm renderers (in the design, not coded) |

**Done**

1. `docs/taskspec/experiments/HARNESS.md`: language-neutral contract. File boundary, arms rendered from facts, A0 byte-for-byte, placebo arm P0, frozen card with MDE, statistics (task is the unit, sign-flip permutation, BCa over tasks, Holm), A/A first, tiers with a look counter, A0 interleaved each round.
2. 33 non-code tasks (`nc-ops-*`, `nc-sales-*`, `nc-admin-*`, 11 each): all pass `model-bench validate`, deterministic gates, no judge model. Generator: `experiments/suite/tools/gen_noncode.py`.
3. Split recorded before any arm: `experiments/suite/suite.toml` (27 tune, 23 held-out, 10 sealed; 7 slots reserved for private tasks).
4. `experiments/suite/SUITE.md`: composition, tiers, limits. Tickets 22 and 23 carry a Progress note.
5. Light mutation check on the 33 gates: no real weak spots found (22 survivors are equivalent mutants).

**Not done, and why**

1. **7 private rewritten failed specs.** The original specs live in private delegate run records and company repos. Writing gated tasks needs your say on which repos and bases. Not touched, to keep company material out of the public repo.
2. **No executor runs.** No A0 calibration, no A/A, no dry round. Floor/ceiling of the 33 new tasks is unknown.
3. **Harness code.** Blocked on ticket 32.
4. **Code gates (20 existing) not mutation-tested.**
5. I wrote the non-code tasks, so I have seen the held-out and sealed ones. Arm design must start in a fresh session that reads only the tune tier.
6. Bases: non-code tasks use `9360c7a3…` (a commit the bench's `dots` repo holds). The worktree commit `365eb8b` is not in that repo.

## A0 cloud run (in progress)

Started 2026-12-22 as a detached process: 52 tasks x 5 repeats x 4 cells (`deepseek-v4.1-flash`, `glm-5.3-flash`, `qwen4-35b-a3b`, `particle-1`).
First attempt refused: `json-attention-schema` (an existing code task) now fails `validate` inside the sandbox though its gate passes outside. Excluded from this run; needs a look.
Isolated state: `~/.local/state/model-bench-exp-a0/` (own `runs.jsonl`, `spend.jsonl`). Cap $4.75 on the new key. Pins updated in a scratch matrix only.
Speed: about 1.5 runs a minute at the start, so the full 1,040 runs may take many hours. Spend so far under $0.01.
Check: `MODEL_BENCH_STATE=~/.local/state/model-bench-exp-a0 model-bench ledger show --ledger-path ~/.local/state/model-bench-exp-a0/spend.jsonl`

## Next

Wait for the A0 run, then compute floor and ceiling per task
Look into why json-attention-schema fails validate in the sandbox
Write the 7 anonymised private-task rewrites from the run transcripts
Start harness code in Python behind the ticket 32 interfaces
