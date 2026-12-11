# Autoresearch loops on model-bench (decided 2026-12-08, not built)

Pattern: karpathy/autoresearch (2026-03-07). A researcher edits ONE file, a fixed-budget bench run scores it,
keep the commit if the metric improves, else revert. Feeds wayfinder ticket 16 (the Ratchet) as evidence; it does not ratify it.

## User decisions

| Question | Answer |
|---|---|
| What it tunes | All three, as three separate loops (one editable file each) |
| Researcher | Sonnet, token-capped |
| When | After the OpenRouter runtime lands (build steps 1-9 + ledger) |
| Extra compute | Kaggle free GPUs: research 21 says not as a primary worker (bwrap likely blocked, AUP bans "server farming", ban risk on the one account) |

## Loops

| Loop | Editable file | Metric | Status |
|---|---|---|---|
| L1 prompt + spec template | the cheap agent's task prompt / spec template | pass rate on the tune split, then $ and tokens per pass | ready after runtime |
| L2 runtime settings | per-cell runtime knobs (sampling, ctx, reasoning cap, turn cap) | same | ready after runtime |
| L3 decomposition | spec splitter | same, on multi-file tasks | blocked: 0 of 14 tasks are multi-file |

## Rules (draft)

1. Split tasks: tune set and held-out set; a kept change must not lower held-out pass rate.
2. Fixed budget per experiment: one pass over the tune set, $ cap from the ledger, wall-clock cap.
3. Sonnet researcher cap: tokens per experiment and per night (numbers TBD at build).
4. Every experiment is a commit on a loop branch plus a run record; reverts are commits too.
5. Overfitting guard: the suite must keep growing (PLAN-v2: 20 tasks, 59 for a "<=5%" claim).

## Kaggle (user decision 2026-12-08): use it unsandboxed for the 4B and MoE tiers

Accepted risk: no bwrap inside the notebook; AUP "server farming" clause; one account.
Constraints that keep it safe:
1. Nothing secret enters the notebook: no OpenRouter key, no git credentials. Only the public dots repo, public GGUFs and the task specs.
2. llama-server and the agent run inside the same notebook; no tunnel, no inbound or outbound server.
3. Runs are marked `sandbox: none` in the run record and reported apart from sandboxed runs.
4. Started via `kaggle kernels push`, results pulled via `kaggle kernels output`. The Kaggle API token stays on this machine (0600), never in the notebook.
5. Only after the OpenRouter runtime lands, like the loops.
