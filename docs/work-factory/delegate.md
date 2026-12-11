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

Measured: both cells passed 14 of 14 bench tasks.
Cloud costs about $0.0004 a run.
Local costs nothing.

The default tier is `auto`: local when the GPU is free, else cloud.

---

## 3. Commands

Before the first cloud run (and before any `auto` run, which may need it):

```
export MODEL_BENCH_OPENROUTER_KEY_FILE=<path of the key file>
```

Only the bridge host reads that file.
Never `cat` it, never pass it to the agent.

Commit the work the agent needs first.
It sees `--base` (default `HEAD`), not your uncommitted edits.

| Case | Command |
|---|---|
| default: local if free, else cloud | `model-bench delegate --repo . --prompt-file spec.md --gate "pytest -q"` |
| local only | `model-bench delegate --repo . --tier local --prompt-file spec.md --gate "pytest -q"` |
| cloud only, company repo | `model-bench delegate --repo . --tier cloud --prompt-file spec.md --gate "pytest -q"` |
| cloud only, public repo | `model-bench delegate --repo . --tier cloud --lane public --prompt-file spec.md --gate "pytest -q"` |

`--tier auto` and `--lane company` are the defaults.
On a public repo add `--lane public`, whatever the tier.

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
| `--tier` | `auto` | `auto`: see section 6; `cloud`: `deepseek-v4.1-flash/openrouter/pi`; `local`: `qwen3.6-27b-coding/ollama/pi` |
| `--model LOCAL_ID` | `qwen3.6-27b-coding` | the local model to run, and to find a twin for |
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

## 6. Auto routing

`--tier auto` picks local only if its preflight would pass right now:

1. no foreign GPU process over the threshold
2. Ollama is not serving another model (`/api/ps`)
3. enough free VRAM and RAM for the model
4. disk, load and sandbox are fine

Otherwise it runs the cloud twin of the model you asked for, same lane rules.

`--model LOCAL_ID` names the local model (default `qwen3.6-27b-coding`).
The twin comes from the `[twins]` table in the matrix:

| Local model | Cloud twin |
|---|---|
| `qwen3.6-27b-coding` | `qwen3.6-27b-cloud` |
| `qwen4-35b-a3b-uncensored` | `qwen4-35b-a3b` |
| `qwen3-coder-30b` | `qwen3-coder-30b-cloud` |
| `qwen3.8-27b` | `qwen3.8-27b-cloud` |
| `qwen3.5-4b` | `qwen3.5-9b-cloud` (no 4B on OpenRouter) |
| anything else | `deepseek-v4.1-flash` |

A twin missing from the matrix falls back to `deepseek-v4.1-flash`.
The reason goes in `route_reason`.
The shipped matrix has an empty `[twins]`; the real map is in the private matrix.
Quote ids that hold a dot: `"qwen3.5-4b" = "qwen3.5-9b-cloud"`.
`--tier cloud` uses a twin only when you pass `--model`.

If the local run is refused or fails for an infra reason
(GPU taken mid-run, load timeout), it retries **once** on the cloud.
Both attempts are recorded.
The second carries `retry_of: <local run id>`.

The decision shows in the summary and the record:

```
route     cloud: local preflight fails now: foreign GPU process pid 2658976 ...
```

Record fields: `requested_model`, `routed` (`local` or `cloud`), `route_reason`.
An explicit `--tier` or `--cell` never falls back.

---

## 7. Lanes

| Lane | Prompts may go to | Use for |
|---|---|---|
| `company` (default) | zero-data-retention endpoints only | any private repo |
| `public` (opt in) | any pinned endpoint | public repos only |

`company` forces `zdr` and `data_collection: deny`, with no fallback.
It overrides a cell that the matrix declares public.

The lane is your promise about the repo.
The bench cannot tell a public repo from a private one.

---

## 8. Caps

Cloud runs go through the same spend ledger as every bench run.

1. Each request is reserved at its worst case before it is sent.
2. It is settled from the real usage.
3. A run is refused when it would pass the run, session, week or total cap.
4. A run stops at 30 requests, retries included.

The caps come from `[budget]` in the matrix.
`--max-usd` can only set the run's own cap.

`model-bench ledger show` prints the totals.

---

## 9. What it refuses

Each refusal prints its reason and records `refused`.

- no working sandbox
- `$MODEL_BENCH_OPENROUTER_KEY_FILE` unset, or a key file the sandbox could see
- company lane and the pin is not on the zero-data-retention list
- company lane and a free model
- a live price more than 10% off the matrix price
- a halted ledger, or any cap that the run would pass
- an explicit local tier while the GPU, RAM, disk or CPU is busy (`auto` goes to the cloud instead)
- a prompt over 100 000 bytes
- a diff with a symlink, a gitlink or a nested `.git`
- more than one cell for `--cell`
- a reserve model (`reserve = "claude-weekly-90"` on the model in the matrix) unless Claude's weekly limit is
  at least 90% spent: pass `--claude-limit-reached`, or the newest `~/.local/state/dots-overview/obs/YYYY-MM-DD.json`
  must read `claude.weekly_fraction >= 0.90` (absent counts as below). Recorded as `reserve_override: flag|reading|none`.
  `run` and `replay` are not gated: measuring a reserve model is allowed.

After a ledger halt only a human clears it:
`model-bench ledger clear-halt --why TEXT`.

---

## 10. Where things land

| What | Where |
|---|---|
| diff, transcript, gate logs | `~/.local/state/model-bench/runs/<run_id>/` |
| run record | `~/.local/state/model-bench/runs.jsonl`, `kind: delegate` |
| spend | `~/.local/state/model-bench/spend.jsonl` |

The record holds the prompt's sha256, never the prompt.
`model-bench report` leaves delegate runs out.
