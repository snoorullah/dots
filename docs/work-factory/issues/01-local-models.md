# Which local models can do spec-driven work on this machine?

Type: research
Status: resolved
Blocked by: none

## Question

Which models and runtimes run on THIS machine (measure it first: RTX 4090 24 GB, CPU, RAM, NVMe), entirely on the GPU, with llama.cpp partial offload, on CPU+RAM, or streaming from SSD? For each serious candidate: the quant that fits, tokens/s on this hardware (measured for already-installed Ollama models, sourced for the rest), context length, tool-calling reliability, and quality on spec-driven coding and edit tasks (SWE-bench-style, Aider polyglot, LiveCodeBench, or better). Which integrate with pi and with Claude Code (OpenAI- or Anthropic-compatible endpoints, proxies), and how? Rank them for the job 'given a precise spec, produce a correct diff that passes deterministic checks'. No downloads or installs without asking; read-only measurement of installed models is fine.

## Answer

- Machine: RTX 4090 24 GB, Ryzen 9 5900X, 62 GB RAM (43 used, swap full), models on a SATA SSD (`sda`). No llama.cpp/vLLM installed.
- Best fit: `qwen3.6:27b-coding` (installed, dense, SWE-bench Verified 77.2, Terminal-Bench 2.0 59.3, sourced). Runner-up Qwen3.6-35B-A3B (73.4, ~120 tok/s sourced, needs a pull).
- Fastest installed: `qwen3-coder:30b`: boilerplate, summaries, mechanical edits. `qwen2.5:7b` for routing.
- Tokens/s NOT measured: a Timeshift rsync saturated `sda`, Ollama's 5-min load timeout hit all 4 models.
- Real limits are RAM pressure and slow model disk, not the GPU. Qwen3-Coder-Next (46 GB Q4) is blocked by RAM today.
- Integration: pi via OpenAI-completions or anthropic-messages; Claude Code via `ANTHROPIC_BASE_URL` to Ollama or llama-server `/v1/messages`. Determinism needs llama.cpp (`--json-schema`, `--grammar`, `--metrics`).
- Next: free RAM, move models to NVMe, then measure; build a 10-ticket eval with deterministic gates.

Findings: research/01-local-models.md
