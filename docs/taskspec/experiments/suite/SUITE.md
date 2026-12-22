# Experiment suite (ticket 23)

Status: 53 of 60 tasks built and validated. The 7 private slots are reserved, not written.
Split: [suite.toml](suite.toml), written before any arm. Method: [../PLAN.md](../PLAN.md).

## TL;DR

Sixty tasks, in three tiers, chosen by hash before anyone designs an arm. Fifty-three are
public and validated with `model-bench validate`. Seven are the rewritten failed specs, private
and local only, and still to write.

## 1. Composition

| Stratum | Tasks | Where | Gate |
|---|---|---|---|
| code, python | 8 | `nix/pkgs/model-bench/tasks/py-*` | repo checker, deterministic |
| code, shell | 5 | `tasks/sh-*` | same |
| code, javascript | 5 | `tasks/js-*` | same |
| code, other (json, nix) | 2 | `tasks/json-*`, `tasks/nix-*` | same |
| non-code: ops runbook | 11 | `tasks/nc-ops-*` | structure, order, exact commands, line limit |
| non-code: sales email | 11 | `tasks/nc-sales-*` | subject, word band, named facts, one question, banned phrases |
| non-code: personal admin | 11 | `tasks/nc-admin-*` | exact CSV (bills, renewals, appointments) |
| rewritten failed specs | 7 | `~/.config/dots-work/model-bench/tasks/` | private, to write |

Non-code tasks are produced by [tools/gen_noncode.py](tools/gen_noncode.py) from a fixed seed:
same facts file, same checker shape, different data and constraints. Every non-code gate is
deterministic. No judge model is used anywhere in the suite today.

## 2. Tiers

| Tier | Tasks | Who may read it |
|---|---|---|
| tune | 27 | arm design, failure analysis |
| heldout | 23 | the decision; every look counted (3 looks, then the task moves to tune) |
| sealed | 10 | opened once per adopted arm, by hand |

Rules, enforced by the harness ([../HARNESS.md](../HARNESS.md) section 6):

1. The tier comes from `suite.toml`, never from a flag.
2. Assignment is `sha256(salt + id)` rank inside each stratum, pattern tune, heldout, tune, heldout,
   sealed. It does not depend on what a task looks like.
3. The suite only grows. New tasks enter through a new suite version, never by editing v1.
4. Held-out and sealed task text must not be read while designing an arm. (This sitting built
   the non-code tasks and so has seen them; the arms are not designed yet. Arm design starts
   from a fresh session that reads only the tune tier.)

## 3. Known limits

1. **Families, not 33 independent tasks.** Each non-code family shares one checker shape. Task
   difficulty varies through data and constraints, not through new kinds of work. Subgroup
   results are exploratory only (HARNESS section 6).
2. **Gates are lightly mutation-tested.** `validate` proves red at base and green on the reference.
   Four mutants of each reference (drop the last line, swap two middle lines, duplicate a line,
   upper-case everything) were run against the 33 non-code gates. Every admin gate caught all four.
   Survivors: duplicating a line in an ops runbook, and swapping two lines of a sales email.
   Both are mostly equivalent changes (a repeated blank line, reordered prose), not weak checks.
   The 20 code gates were not mutation-tested. Do a stronger pass before round 1.
3. **Floor and ceiling are unmeasured for the 33 new tasks.** The A/A step must run A0 on every task
   and mark any at floor or ceiling. Tasks that stay saturated become regression canaries, and
   the suite grows to replace them.
4. **The 7 private tasks are missing.** They need the original specs (kept in the bench's
   delegate run records), the repos they ran against, and a gate for each. Until they exist
   the suite is 53 tasks and the MDE in the cards must use 53, not 60.
5. **Regression to the mean.** The 7 are a selected sample (`selected = true`). A0 always runs on
   them in the same round.

## 4. Existing evidence for the 20 code tasks

Local cell `qwen3.6-27b-coding/ollama/pi`, from the bench's `runs.jsonl` (earlier sessions, not
this one). Useful only as a first read of floor and ceiling; the A/A run replaces it.

| Pass rate | Tasks |
|---|---|
| 0 of 3 or 4 (floor so far) | `py-inbox-one-stale-window`, `py-bench-glob-semantics` |
| 1 of 3 or 4 | `py-categorize-tests`, `sh-ops-waybar-tests`, `sh-ops-snooze-duration`, `py-overview-ticket-cap`, `js-waiting-review-category` |
| 2 of 3 or 4 | the other 13 |
| none at ceiling | |

## 5. Rebuild

```
python3 tools/gen_noncode.py <tasks-dir> <base-sha>     # 33 non-code tasks
python3 tools/make_split.py  <tasks-dir> suite.toml     # tiers
MODEL_BENCH_PUBLIC_TASKS=<tasks-dir> model-bench validate --all
```

Base is a commit that exists in the repository the bench resolves as `dots`.
