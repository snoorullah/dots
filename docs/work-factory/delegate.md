# model-bench delegate: hand a coding task to a cheap model

> Claude writes the spec and reviews the diff.
> A cheap model types.

---

## 1. What it is

`model-bench delegate` runs the `pi` agent on one task you describe in words.

1. Fresh clone of your repo at `--base`.
2. The agent works in the bench sandbox:
   - hidden `$HOME`
   - only the clone is writable
   - the bridge is the only network
3. You get `diff.patch` and a summary.

It never applies, merges or pushes anything.

There is no `task.toml` and no reference.
So there is **no validity check**: you review the diff.

---

## 2. When a Claude session should use it

Use it for:

- a fix with named files and a check command
- tests for a stated list of behaviours
- renames, mechanical edits, boilerplate

Do not use it for:

- architecture, security, secrets, RBAC
- anything irreversible
- a task you cannot state in one prompt

Measured: both default cells passed 14 of 14 bench tasks.
Cloud costs about $0.0004 a run.
Local costs nothing.

---

## 3. Commands

Before the first cloud run:

```
export MODEL_BENCH_OPENROUTER_KEY_FILE=<path of the key file>
```

Only the bridge host reads that file.
Never `cat` it, never pass it to the agent.

Commit the work the agent needs first.
It sees `--base` (default `HEAD`), not your uncommitted edits.

| Case | Command |
|---|---|
| local task | `model-bench delegate --repo . --tier local --prompt-file spec.md --gate "pytest -q"` |
| cloud, company repo | `model-bench delegate --repo . --prompt-file spec.md --gate "pytest -q"` |
| cloud, public repo | `model-bench delegate --repo . --lane public --prompt-file spec.md --gate "pytest -q"` |

Cloud is the default tier.
`--lane company` is the default lane.

Write the spec as: files to touch, the behaviour, the check command.

---

## 4. Review and apply

The last two lines of the output:

```
diff.patch /abs/path/runs/<run_id>/diff.patch
apply     git -C /abs/repo apply /abs/path/runs/<run_id>/diff.patch
```

1. Read `diff.patch`. Every changed path is listed in the summary.
2. Run your own check.
3. Only then run the `apply` line.

The transcript is beside the patch: `runs/<run_id>/transcript.jsonl`.

Exit codes:

| Code | Meaning |
|---|---|
| 0 | agent finished, diff is non-empty, gate (if any) passed |
| 1 | agent failed, changed nothing, timed out, or the gate failed |
| 2 | bad usage: repo, base, prompt, cell |
| 3 | refused before running, reason printed |
| 4 | the ledger halted |

A failed gate keeps the diff.
No `apply` line is printed for it.

---

## 5. Options

| Option | Default | What |
|---|---|---|
| `--repo DIR` | required | git repo to clone |
| `--base REF` | `HEAD` | commit the clone is made at |
| `--tier` | `cloud` | `cloud`: `deepseek-v4.1-flash/openrouter/pi`; `local`: `qwen3.6-27b-coding/ollama/pi` |
| `--cell GLOB` | none | one exact cell instead of a tier |
| `--lane` | `company` | see below |
| `--matrix PATH` | private paid matrix, else shipped | where cells come from |
| `--max-turns N` | 25 | harness kills the agent past it |
| `--timeout S` | 900 | agent, and each gate command |
| `--max-usd N` | from the matrix | this run's own spend cap |
| `--gate CMD` | none | repeatable, split like a shell |
| `--session ID` | `$MODEL_BENCH_SESSION` | which work session the spend counts against |

`--gate` runs in the gate sandbox: a clean clone, your diff applied, no network.

Paid cells are not in the shipped `matrix.toml`.
They live in `~/.config/model-bench/matrix-paid.toml`.
That file is the default matrix when it exists.

---

## 6. Lanes

| Lane | Prompts may go to | Use for |
|---|---|---|
| `company` (default) | zero-data-retention endpoints only | any private repo |
| `public` (opt in) | any pinned endpoint | public repos only |

`company` forces `zdr` and `data_collection: deny`, with no fallback.
It overrides a cell that the matrix declares public.

The lane is your promise about the repo.
The bench cannot tell a public repo from a private one.

---

## 7. Caps

Cloud runs go through the same spend ledger as every bench run.

1. Each request is reserved at its worst case before it is sent.
2. It is settled from the real usage.
3. A run is refused when it would pass the run, session, week or total cap.
4. A run stops at 30 requests, retries included.

The caps come from `[budget]` in the matrix.
`--max-usd` can only set the run's own cap.

`model-bench ledger show` prints the totals.

---

## 8. What it refuses

Each refusal prints its reason and records `refused`.

- no working sandbox
- `$MODEL_BENCH_OPENROUTER_KEY_FILE` unset, or a key file the sandbox could see
- company lane and the pin is not on the zero-data-retention list
- company lane and a free model
- a live price more than 10% off the matrix price
- a halted ledger, or any cap that the run would pass
- a local cell while the GPU, RAM, disk or CPU is busy
- a prompt over 100 000 bytes
- a diff with a symlink, a gitlink or a nested `.git`
- more than one cell for `--cell`

After a ledger halt only a human clears it:
`model-bench ledger clear-halt --why TEXT`.

---

## 9. Where things land

| What | Where |
|---|---|
| diff, transcript, gate logs | `~/.local/state/model-bench/runs/<run_id>/` |
| run record | `~/.local/state/model-bench/runs.jsonl`, `kind: delegate` |
| spend | `~/.local/state/model-bench/spend.jsonl` |

The record holds the prompt's sha256, never the prompt.
`model-bench report` leaves delegate runs out.
