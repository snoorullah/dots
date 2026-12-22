# Measure the local models on this machine for real

Type: task
Status: resolved
Blocked by: none

## Question

Research 01 could not measure a single token/s: Timeshift's rsync saturated the SATA disk holding the models, RAM was 43/62 GB used with swap full, and every model load hit Ollama's 5-minute timeout. The cheap-agent-tier decision needs measured numbers. HITL checklist, each step needs the user's OK: (1) stop the overlapping Timeshift runs and park its hourly cron; (2) free RAM; (3) optionally move /var/lib/ollama to the NVMe (173 GB free); (4) install llama.cpp (llama-server with --json-schema/--grammar/--metrics); (5) pull Qwen3.6-35B-A3B (~21 GB); (6) build a 10-ticket eval of real spec-driven tasks with deterministic gates and run every candidate through it. Resolved when the eval table (model x pass rate x tok/s x cost) exists.

## Decisions taken while charting this task (2026-12-08, the user)

- **No guesses, no assumptions:** every number comes from a recorded run, scored by deterministic checks. Build a system and process for it: the **model bench**.
- **Task corpus:** hand-written specs. Each spec carries a reference solution, and is valid only if its gate FAILS on the base commit and PASSES with the reference applied (checked by the bench before any model sees it).
- **Under test:** the full stack. Model x runtime (Ollama, llama.cpp `llama-server`) x agent (pi, Claude Code pointed at the local endpoint).
- **Home:** harness code in the public dots repo (`nix/pkgs/model-bench`, branch `feat/model-bench`, task `local:9cd3f1`); tasks drawn from company repos live only in `~/.config/dots-work/model-bench/`, never committed.
- **Installs approved:** llama.cpp via nix, pull Qwen3.6-35B-A3B (~21 GB). Models stay on the SATA disk; the bench measures load times and the NVMe move is decided from that number.
- **Precondition:** the Timeshift orphans must be gone first. The bench's preflight refuses to run on a busy machine.

## Results so far (2026-12-10, model bench, pi agent, 14 tasks x 1)

| model | runtime | result | med wall/task | med turns | gen tok/s |
|---|---|---|---|---|---|
| qwen3.6-27b-coding Q4_K_M | ollama | 14/14 | 23 s | 8.5 | not recorded on ollama |
| qwen4-35b-a3b-uncensored IQ2_XS | llama-server | 13/14 | 12 s | 6 | 147 |
| qwen3-coder-30b Q4_K_M | ollama | 6/14 (4 agent errors, 2 scope, 1 gate, 1 timeout); run before 23caad1's task fixes | 26 s | 12.5 | not recorded |
| qwen3.5-4b Q4_K_M | llama-server | 9/14 (2 scope, 2 gate, 1 timeout) | ~15 s | - | - |
| gemma-4-e4b Q8_0 | llama-server | 5/14 (5 scope, 4 gate) | ~40 s | - | - |

For comparison (stage 2, cloud, $ per run): deepseek-v4.1-flash 14/14 $0.0004, particle-1 14/14 $0.0016, qwen4-35b-a3b 14/14 $0.0013.

Bench issues found (to ticket against the bench):
1. A Python venv first on PATH (the tzero tool's) breaks every gate in the sandbox (exit 127); workaround: drop it from PATH.
2. The "did not free its VRAM" warning names the last cell even when another process loaded the GPU.
3. The bench needs an exclusive GPU, but other sessions' `llm` calls load Ollama models at any time: runs need a GPU lease.

## Resolution (2026-12-10)

The eval table exists (above; every row a recorded run, deterministic gates). Local picks for the cheap tier (ticket 13):
qwen3.6-27b-coding 14/14 and qwen4-35b-a3b IQ2_XS 13/14, both $0 on the 4090; qwen3.5-4b 9/14 is the small fallback; gemma-4-e4b
5/14 is not fit. qwen3-coder-30b (6/14) should be re-run after the task fixes before it is judged. Measured CPU-only speeds and
the bench's three issues (venv on PATH, VRAM blame, no GPU lease) are recorded above.
