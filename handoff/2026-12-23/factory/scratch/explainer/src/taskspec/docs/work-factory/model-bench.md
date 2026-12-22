# model-bench: measure model x runtime x agent, with no guessing

A harness that runs hand-written task specs through a full agent stack.
It scores each run with the task's own gate and records everything.
Every number it prints comes from a recorded run.

> Harness version for all results below: bench commit `862277e`
> (branch `feat-or-1b-tooling`), `pi` 0.85.1, `claude` 2.1.289,
> llama.cpp 1.1.1 (tag commit `731c0117`).
> Language: Python. Tests: `bash tests/model-bench.sh`.

---

## 1. What it measures and why

The question: can a cheap model do a bounded task, inside this harness, reliably and cheaply?

Three rules make the answer trustworthy:

1. **A task is valid only if its gate fails on the base commit and passes with the reference patch.**
   `model-bench validate` proves both before any model sees the task.
   A task whose gate needs network, or only passes outside the sandbox, is invalid.
2. **The harness decides, not the agent.**
   The agent never computes the diff and never runs the gate that counts.
3. **A value that was not measured is absent.**
   The record validator rejects null anywhere. Never 0, never estimated.

---

## 2. The cell model

```
cell = model x runtime x agent      (minus [[exclude]] entries)

model    qwen3.6-27b-coding, glm-5.3-flash, ...      id, quant, names per runtime
runtime  ollama | llama-server | openrouter          starts the model, times the load
agent    pi | claude-code                            the tool that edits files
```

- `matrix.toml` lists models, runtimes, agents and excludes.
- The bench owns the lifecycle: start the runtime, time the load, run tasks, unload.
- Between cells it waits until VRAM is back within tolerance.
  If not, the next runs are recorded `refused`. Nothing runs on a half-freed GPU.
- A model with `twin_of` (an uncensored or abliterated file) is listed next to its unedited control.

---

## 3. A run, step by step

```
preflight --> start runtime --> per run:
   fresh clone at base --> agent in sandbox (limits enforced)
   --> harness diff --> scope check
   --> clean 2nd clone + gate (sandboxed, no network)
   --> record (runs.jsonl)
```

Outcomes:

| Outcome | Meaning |
|---|---|
| `pass` | gate passed, diff in scope |
| `fail_gate` | gate failed |
| `fail_scope` | diff left allowed paths or broke a limit |
| `timeout` | wall clock or turn cap (see `outcome.limit`) |
| `agent_error` | agent crashed or produced nothing usable |
| `infra_error` | harness fault (also: tampered `.git`) |
| `refused` | preflight, vet or cap refused it |

Pass rate = pass / (pass + fail_gate + fail_scope + timeout + agent_error).
`refused` and `infra_error` say nothing about the model.
They are counted beside the rate, not in it.

---

## 4. The sandbox

Every agent runs inside `/usr/bin/bwrap` (bubblewrap). There is no flag to turn it off.

| Property | How |
|---|---|
| Writes only the run clone | whole filesystem read-only; the clone is the one writable bind |
| Hidden roots | `/home`, `/run`, `/root` and other non-system dirs are empty tmpfs |
| No secrets | cleared environment; fresh `HOME` |
| No network but the model | empty network namespace; a unix socket and a bridge reach the model only |
| Read-only `.git` | the agent cannot edit config or hooks |
| Dies with the harness | `--die-with-parent`; kills go to the exact process group |

**The gate** runs in the same profile, with no network at all.
It gets its own clean clone as the only writable bind.

**The bridge** forwards only allow-listed method + path pairs.
Anything else gets a 403 and is logged to `bridge.jsonl`.
Request bodies are never logged.

**The agent's checkout is hostile.** After the run the harness:

1. Uses its own sealed copy of `.git`, made before the agent started.
2. Refuses the run (`infra_error`, `tampered`) if `.git` changed.
3. Diffs with a hardened environment (no hooks, fsmonitor, textconv, external diff).
4. Treats symlinks, gitlinks and nested `.git` as scope violations.

Known gaps (stated in the README):

- World-readable system paths (`/etc`, `/usr`, `/nix`, ...) stay readable.
- The agent can send any body to an allowed route.
- This is namespaces, not a VM. A kernel or bubblewrap escape defeats it.

---

## 5. Scope checks

Scope is enforced on the final diff, never by the prompt.

A task declares `allowed_paths`, `forbidden_paths` and `max_diff_lines`.
The gate's own files (overlay files and any path a gate argv names) are always forbidden.

| Violation | Example |
|---|---|
| out of allowed paths | agent edits a file not listed |
| forbidden path | agent edits the test or gate file |
| `too_many_lines` | diff exceeds `max_diff_lines` |
| `symlink`, `gitlink`, `nested_git` | rejected before the gate |

---

## 6. Preflight

A refusal is recorded. Nothing is run.
`decide()` is a pure function: readings in, verdict out.
A reading that cannot be taken refuses (strict mode).

| Check | Default |
|---|---|
| model disk busy | at most 30% util |
| RAM | model size x 1.15 + 2 GiB headroom |
| load average | 0.5 per logical CPU |
| foreign GPU use | at most 512 MiB |
| model load time | under 120 s at the measured read speed |
| sandbox smoke test | must work |
| key, pin, price, caps (remote cells) | must all hold |

Local GGUF files get `model-bench vet` before load:
sha256 pin, no bytes after the last tensor, header sanity, chat-template scan.
(Born from five poisoned "uncensored" GGUF repos found on 2026-11-26.)

---

## 7. The OpenRouter runtime and its ledger

The agent never sees the key, a price or the balance.
Only the bridge host talks upstream, and it does it through the ledger.

```
request --> shaper (pin, caps, deny list) --> RESERVE (fsync) --> upstream
                                                         |
                                  usage tee reads answer --> SETTLE
```

**Write-ahead ledger** (`spend.jsonl`, append-only, one lock for every dispatcher):

1. **Reserve** the worst case before sending: `max_tokens` x completion price + input estimate, with a 10% margin.
2. **Settle** with the cost the answer reports.
3. **Void** if the request never left the machine.
4. A cut-off or cost-less request stays charged at its reservation until `ledger reconcile` reads the real charge.

**Caps** (public numbers from `matrix.toml`):

| Cap | Value |
|---|---|
| whole test | $4.75 (key limit $5 as backstop) |
| one work session | $3.00 |
| one ISO week | $15.00 |
| per run | 3x the unpadded profile, at least $0.005; $0 for `:free` ids |
| requests per run | 30, retries included |
| tokens per request | 8192 (shaper clamps) |

**Guards:**

- A 402, or a 403 naming a limit, halts every dispatcher. Only `ledger clear-halt --why TEXT` restarts.
- Price drift over 10% against `price_per_m` refuses the cell.
- After each cell, key usage is compared to what the ledger saw. Unseen spend halts the bench.
- A paid cell needs a key limit of at most total + $0.25.
- Per-request and per-image billing endpoints are refused.
- A per-search price (`web_search`) is allowed and noted in the stack (`web_search_priced`).
  It can never be billed: the shaper denies every way to ask for a search.
- Private tasks never run on a public-lane cell. Free endpoints may keep prompts.
- Company lane refuses endpoints not on the zero-data-retention list.
- The shaper rejects `n`/`best_of` above 1, non-function tools, file/image/audio parts, fallbacks and plugins.
- Search is denied at every door: `plugins`, `web_search_options`, `web_search`, `search_parameters`,
  any tool not `function`/`custom` (`openrouter:web_search`, `web_search_preview`, ...), a non-function `tool_choice`, `:online`.
- An answer whose usage reports a search (`server_tool_use_details` or `server_tool_use` `.web_search_requests`,
  or a search line in `cost_details`) halts the ledger, naming the request. It is still settled at its real cost.

---

## 8. The usage tee

The bridge host already sees every response byte.
The tee reads usage line by line as the stream passes. It never buffers in front of the agent.

- One line per request goes to `usage.jsonl`.
- A request without its cost makes the run's cost absent.
  A cost summed over a partial set would be a lie.
- It records cache status (HIT, MISS) and cached vs prompt tokens.

---

## 9. Replay

`model-bench replay --bodies DIR --max-usd N` sends recorded request bodies to one remote cell.

- Bodies come from a local run captured with `--capture-bodies`.
- Replay refuses unless the capture is marked `public`.
- Same preflight and ledger as a run. Each request is reserved first.
- Stops at the first failed request. `--max-usd` is required.
- Opt-in switches: `--session-id none`, `--bust-cache`, `--response-cache`, `--repeat N`.
- `synth-bodies` writes a deterministic pi-shaped body series for cache experiments.
  Use a distinct `--seed` per arm or one arm warms the next.

---

## 10. Run records

One JSON object per run, schema-versioned, appended to `runs.jsonl`.
Artifacts live in `runs/<run_id>/`.

| Where | Path |
|---|---|
| run records | `~/.local/state/model-bench/runs.jsonl` |
| spend ledger | `~/.local/state/model-bench/spend.jsonl` |
| public tasks | `tasks/<id>/` in the repo |
| private tasks | `~/.config/dots-work/model-bench/tasks/` only, never committed |

The record keeps the stack: sandbox hash, vet result, runtime and GPU details, agent version.
`model-bench report` prints one table. Every number carries its run ids.

---

## 11. Commands

```
model-bench preflight [--matrix F] [--cells GLOB...]
model-bench validate <task-id> | --all
model-bench vet <file.gguf> [--sha256 H] [--json]
model-bench run [--matrix F] [--tasks a,b] [--cells GLOB...] [--repeat 3] [--session ID]
model-bench replay --bodies DIR --max-usd N [--cells GLOB] [--limit N]
model-bench ledger show | clear-halt --why TEXT | reconcile
model-bench report [--json] [--runs F]
model-bench delegate --repo DIR (--prompt TEXT | --prompt-file F) [--tier auto|local|cloud | --cell GLOB] [--lane company|public] [--gate CMD]
```

`delegate` is the bench's machinery pointed at one ad-hoc task, for real work. See [delegate.md](delegate.md).

---

## 12. Add a task

1. Make `tasks/<id>/task.toml`.
2. Write `reference.patch`: the known-good fix.
3. Add `overlay/` if the failing check ships with the task.
4. Run `model-bench validate <id>`.
5. It must show: gate fails on base, passes with reference, reference in scope.

Fields: `id title repo base spec allowed_paths forbidden_paths gate max_diff_lines timeout_s max_turns tags`.

```toml
id = "py-example"
repo = "<path or name>"
base = "<full commit sha>"
spec = "State the change, the files, the check to run, and the line budget."
allowed_paths = ["src/module.py"]
forbidden_paths = ["tests/**", "check_*"]
gate = [["python3", "check_example.py"]]   # list of argv lists, all must exit 0
max_diff_lines = 12
timeout_s = 900
max_turns = 30
tags = ["python", "new-function"]
```

Lessons from the suite:

- **State every limit in the spec.** A hidden diff-line cap failed models unfairly in stage 2.
  Stating it fixed the two test-writing tasks.
- Keep the gate off the agent's write list.

---

## 13. Add a cell

1. Add a `[[model]]` block: id, quant, `names` per runtime.
2. For a local GGUF, pin its `sha256`. No pin = vet fails.
3. For OpenRouter, add `endpoint_tag`, `price_per_m`, `lane`.
   Re-read the endpoint pin from the public API before each stage.
4. Run `preflight --cells <glob>`.
5. Run `run --cells <glob> --repeat 2`.

New agent: add `[[agent]]` with its launch argv and turn-counting mode.
Check the bridge denials for routes it needs. Add routes to `ALLOW` with evidence.

The shipped matrix holds free cells only (a test guards that).
Paid cells live in a local copy of the matrix.

---

## 14. Measured results

Suite: 14 tasks (Python, JS, shell, Nix, JSON).
All local runs cost $0. Cloud costs are from the ledger.

### 14.1 Local models, 14 tasks, pi agent (measured, 2026-12-10)

pi 0.85.1, one run per task.

| Model | Runtime | Result | Median wall/task | Median turns | Gen tok/s |
|---|---|---|---|---|---|
| qwen3.6-27b-coding Q4_K_M | ollama | 14/14 | 23 s | 8.5 | not recorded |
| qwen4-35b-a3b-uncensored IQ2_XS | llama-server | 13/14 | 12 s | 6 | 147 |
| qwen3.5-4b Q4_K_M | llama-server | 9/14 (2 scope, 2 gate, 1 timeout) | about 15 s | - | - |
| qwen3-coder-30b Q4_K_M | ollama | 6/14 (before task fixes `23caad1`) | 26 s | 12.5 | not recorded |
| gemma-4-e4b Q8_0 | llama-server | 5/14 (5 scope, 4 gate) | about 40 s | - | - |

Read: `qwen3-coder-30b` ran before the two test-writing tasks were fixed. Re-run before judging it.

### 14.2 Stage 0: free cloud models (measured, 2026-12-08)

pi, 14 tasks, $0. Gate: at least 11/14, 0 scope violations, median turns at most 12.

| Model | Pass | Fail gate | Scope | Timeout | Gate result |
|---|---|---|---|---|---|
| flint-v1.1 (free) | 11 | 3 | 0 | 0 | PASS |
| nemotron-3-ultra-550b (free) | 11 | 0 | 2 | 1 | fail (scope) |
| nemotron-3.5-lightning (free) | 8 | 0 | 4 | 2 | fail |
| particle-1, gemma-4-31b, gemma-4-26b (free) | untested | | | | every request 429 from a saturated shared pool |

All scope failures were diff-size overruns. None wrote outside allowed files.
Ledger: $0 settled, 1064 requests, not halted. Local baseline then: qwen3.6, 12/14.

### 14.3 Stage 1c: eight paid models, 5 discriminating tasks (measured, 2026-12-10)

pi, total $0.18. Gate: 5/5, 0 scope violations, cost at most a small frontier model.

| Model | Pin | Result | $ per run | Median turns |
|---|---|---|---|---|
| deepseek-v4.1-flash | sail-research/fp4 | 5/5 | 0.0004 | 5 |
| glm-5.3-flash | relace/fp4 | 5/5 | 0.0005 | 6 |
| particle-1 | particle-ai/us | 5/5 | 0.0015 | 5 |
| qwen4-35b-a3b | primeintellect/fp8 | 5/5 | 0.0019 | 8 |
| gpt-oss-120b | near-ai/fp4 | 3/5 (2 scope) | 0.0012 | 5 |
| qwen3-coder-next | parasail/bf16 | 2/5 (3 scope) | 0.0059 | 10 |
| deepseek-v3.2 | deepinfra/fp4 | 1/5 (4 hit run cap) | 0.0248 | 15 |
| claude-haiku-5.5 | google-vertex/global | refused (per-search billing) | - | - |

Haiku has no baseline: the bench refuses per-search billing.

### 14.4 Stage 2: four survivors, 14 tasks x 2 reps (measured, 2026-12-10)

pi, total $0.117. Gate 14/14, 0 scope: no model passed.

| Model | Both reps pass | Flaky | $ per run | Median turns | Median wall |
|---|---|---|---|---|---|
| deepseek-v4.1-flash | 12/14 | 0 | 0.00039 | 5 | 14 s |
| glm-5.3-flash | 12/14 | 0 | 0.00087 | 5 | 7 s |
| particle-1 | 12/14 | 0 | 0.00159 | 5 | 10 s |
| qwen4-35b-a3b | 10/14 | 1 | 0.00133 | 6 | 10 s |

All four failed the same two test-writing tasks (`py-categorize-tests`, `sh-ops-waybar-tests`).
Every earlier model failed them too.

**Rerun after `23caad1`** (line budget stated, output cap 8192; measured, 2026-12-10):

- deepseek-v4.1-flash, particle-1, qwen4-35b-a3b: 4/4 on the two tasks, so 14/14 overall.
  qwen4 kept one flaky task from the main run.
- glm-5.3-flash: categorize 2/2. waybar 0/2, both stopped by the per-run cost cap ($0.006 of $0.007).
- Spend after stage 2 and reruns: $0.387 of the $4.75 test cap.

### 14.5 Stage 1b: cache experiment (measured, 2026-12-10)

glm-5.3-flash at relace/fp4. Synthetic 10-turn run, about 39k-token prefix. Total $0.042.

| Arm | Cached/prompt (warm turns) | Cost for 10 turns |
|---|---|---|
| `session_id` (default) | 0.99 | $0.0126 |
| no `session_id` | 0.99 | $0.0126 |
| nonce first in system prompt | 0.00 | $0.0146 |

- With one pinned provider the cache hits without `session_id`.
- The real lever is a stable prefix. A per-request nonce drops the hit rate to 0.
- Here a cached token costs about 85% of a fresh one, so the saving is about 14%.
- Response cache: the identical second request returned `HIT` at $0.
- `:batch` dropped: it needs endpoints outside the bridge allow-list.

### 14.6 Stage 1a probes (measured, 2026-12-10, $0.000005 total)

| Probe | Result |
|---|---|
| usage cost on `/chat/completions` | yes |
| usage cost on `/messages` | yes; pin honoured. A cache-token bug was found and fixed |
| `max_price` above price (x1.10) | served |
| company lane pinned to a non-ZDR endpoint | refused locally before sending |
| `max_price` below price | not reachable: the local drift check refuses first |
| abort a stream, read `/generation` | not run |

### 14.7 pi-LoRA A/B (measured, 2026-12-10)

Qwen3.8-27B Q4_K_M base, with and without a rank-32 LoRA adapter published for pi.
pi 0.85.1, llama-server v1.1.1, 14 tasks x 2, $0.
Paired on the 11 tasks both arms ran. The base arm lost 6 runs on 3 tasks to GPU contention (refused, not failed).

| Arm | Pass | Gen tokens/run median | Mean | Wall median | Gen tok/s |
|---|---|---|---|---|---|
| base | 20/22 (91%) | 1,947 | 4,861 | 45 s | 47 |
| base + pi LoRA (F16) | 20/22 (91%) | 1,841 (-5%) | 3,201 (-34%) | 51 s (+13%) | 42 |

- No accuracy change on this suite. Both arms sit near its ceiling.
- The LoRA trims the long tail of generated tokens (mean -34%, median -5%).
  The vendor claim of halved tokens is not reproduced.
- About 10% slower per token.
- Next, if wanted: rerun the base on the 3 refused tasks. Try harder multi-file tasks.

Vendor claims (not measured here): large gains on Terminal-Bench and SWE-bench Pro with thinking off.

### 14.8 Not measured

- Local model speeds from the first research round were sourced or guessed, not measured. They are superseded by 14.1.
- Cost per 1k pages for extraction pipelines in the research notes is derived (speeds scaled), not measured.
- Test-writing weakness vs miscalibrated tasks: the rerun suggests the missing budget statement was the cause.

---

## 15. Known bench issues

1. A Python venv first on `PATH` breaks every gate in the sandbox (exit 127). Drop it from `PATH`.
2. The "did not free its VRAM" warning can name the wrong cell when another process loaded the GPU.
3. The bench needs an exclusive GPU. A GPU lease is planned.
4. Fixed in stage 1c (`753b9b0`): a per-cell drift false positive, and a last answer left unsettled when the host stopped.
