# Local models for spec-driven work (ticket 01)

Date: 2026-12-08. Evidence tags: **[M]** measured here, **[S]** sourced (URL), **[G]** guess.

---

## TL;DR

1. **Best quality that fits fully on GPU:** `qwen3.6:27b-coding` (dense 27B, already installed). SWE-bench Verified 77.2 **[S]**.
2. **Best speed/quality:** Qwen3.6-35B-A3B (MoE, ~21 GB Q4). SWE-bench Verified 73.4 **[S]**. Not installed.
3. **Fastest already installed:** `qwen3-coder:30b`. Fine for boilerplate, summaries, mechanical edits.
4. **I could not measure tokens/s.** Disk `sda` was saturated by a Timeshift backup; Ollama's 5-minute load timeout fired on every model **[M]**.
5. **Real bottleneck is not the GPU.** RAM is 43 of 62 GB used, swap full, models sit on the SATA SSD.

> Fix the box (RAM pressure, models on NVMe, backup window) before trusting any speed number.

---

## 1. Machine (measured, read-only) **[M]**

| Item | Value |
|---|---|
| GPU | RTX 4090 24 GB, driver `595.99.02`, CUDA 13.2, free (526 MiB used by desktop) |
| CPU | AMD Ryzen 9 5900X, 12C/24T, AVX2, no AVX-512 |
| RAM | 62 GB total, ~43 GB used, ~18 GB available, 16 GB zram swap 100% full |
| Disks | `nvme0n1` 1 TB (root `/`), `sda` 1 TB SATA SSD (`/var/lib/ollama` + Timeshift) |
| Model store | `/var/lib/ollama/models` on `sda2` (SATA, not NVMe) |
| Ollama | server `0.40.4`, client `0.35.1` (version mismatch warning) |
| llama.cpp / vLLM / ExLlamaV2 / KTransformers | none installed (`llama-server` absent) |
| `llm` | `~/.local/bin/llm`, python wrapper over Ollama `/api/generate`, default `qwen3-coder:30b`, reason `qwen3.6:27b-coding`, `think:false`, ctx 32768 |
| `pi` | `0.85.1`, `~/.pi/agent/models.json`: provider `ollama`, OpenAI-completions, `qwen3-coder:30b` (64k), `qwen3.5:27b` (32k) |

Installed Ollama models:

| Model | Disk | Layers on GPU | Notes |
|---|---|---|---|
| `qwen3.6:27b-coding` | 17 GB | 66/66, 15.4 GB VRAM | dense; not listed in pi `models.json` |
| `qwen3-coder:30b` | 18 GB | 49/49, 17.5 GB VRAM | MoE 30B-A3B, Q4_K_M, tools capability |
| `qwen3.5:27b` | 17 GB | n/a | superseded |
| `qwen2.5:7b-instruct-q6_K` | 6.3 GB | n/a | router/classifier size |

---

## 2. Why tokens/s was not measured **[M]**

| Evidence | Reading |
|---|---|
| `sda` util 98%, await ~370 ms | disk saturated |
| `rsync ... timeshift` x6 running, writing to `sda1` | backup shares the disk with the models |
| `dd` raw read of a model blob: 23 MB/s | 17 GB takes > 10 min |
| `/proc/pressure/io` some avg300 ~50% | heavy IO stall |
| 4 load attempts, 4 x `500` after ~5m06s | Ollama load timeout, even the 6 GB model |
| `wdavdaemon`, `product-b-aat`, `tracker-miner` all hot | more IO and CPU noise |

No GPU contention. I did not stop or fight the backup. Re-run later: `python3 bench.py <model>` style, one short coding prompt, `/api/generate`, read `eval_count/eval_duration`.

Pre-existing user notes in `~/.claude/CLAUDE.md` (not re-verified): `qwen3-coder:30b` ~190 tok/s, `qwen3.6:27b-coding` ~120 tok/s, `qwen3.5:27b` ~43 tok/s.
**Doubt:** a dense 27B at 15 GB cannot reach 120 tok/s on a 1 TB/s card without speculative decoding. Expect ~35-45 **[G]**.

---

## 3. Candidates (all Apache 2.0 unless noted)

| # | Model | Type | Quant that fits | Fits where | Speed on a 4090 | Context | SWE-bench Verified | Terminal-Bench 2.0 | Other |
|---|---|---|---|---|---|---|---|---|---|
| A | Qwen3.6-27B (`qwen3.6:27b-coding`) | dense 27B | Q4_K_M ~16-17 GB | all GPU, ~7 GB left for KV | ~35-45 **[G]**; 28 tok/s MTP on DGX Spark **[S]** | 262k native | **77.2** **[S]** | **59.3** **[S]** | LiveCodeBench v6 83.9 **[S]** |
| B | Qwen3.6-35B-A3B | MoE 35B/3B | Q4_K_M ~21 GB, UD-Q4_K_XL 22.1 GB | all GPU but ~16k ctx; more ctx via `--n-cpu-moe` | 78 (Ollama), 120+ (llama.cpp) **[S]** | 262k native | **73.4** **[S]** | not in card | thinking by default |
| C | Qwen3-Coder-30B-A3B (`qwen3-coder:30b`) | MoE 30.5B/3.3B | Q4_K_M 17.5 GB | all GPU, room for ~64k KV | ~190 on a 3090 **[S]** | 262k | no vendor figure; ~64% in secondary posts **[S, weak]** | n/a | non-thinking; often appends prose after code |
| D | Devstral Small 2 24B | dense | Q4 ~12-14 GB | all GPU | 25-35 **[S, est]** | 256k | **68.0** **[S]** | 22.5 **[S]** | vision; Mistral |
| E | Qwen3-Coder-Next 80B-A3B | MoE 80B/3B | Q4 ~46 GB | needs `--n-cpu-moe`; **RAM 46 GB: no room today** | 48 on a 3090 at 4k **[S]**; 7.7 in an early issue **[S]** | 262k | **70.6** **[S]** | 36.2 **[S]** | EvalPlus 86.6, LCB 58.9; non-thinking |
| F | `gpt-oss-120b` | MoE ~117B | MXFP4 ~60 GB | CPU-offload heavy | 1.6 (3090), 9.6 (5090) **[S]** | 128k | ~62 range, not verified | n/a | too slow here |
| G | Qwen4-35B-A3B | MoE | UD-IQ4_NL 21.6 GB | all GPU | 198-239 on a 5090 **[S, one blog]** | n/a | no card checked | n/a | blog's own 18-task suite 99.9/100; **unverified, follow up** |
| H | `qwen2.5:7b-instruct-q6_K` | dense 7B | 6.3 GB | all GPU | ~100+ **[G]** | 32k | n/a | n/a | routing, classification only |

Notes:
- Benchmarks are vendor-reported, harness-specific. Treat as ordering, not promise **[S]**.
- Qwen team says Qwen3.6 default is thinking mode; the card has a switch for direct answers **[S]**.
- Qwen3.6-27B has third-party reports of ~12% tool-call JSON errors and long-context drift; llama.cpp was the most reliable runtime for it **[S, weak]**. Below ~Q3 tool calling degrades.
- Coder-30B scored 61% HumanEval raw but 86.6% once output was cut at the first closing code fence. Cause: trailing explanation. Fix is a stop sequence, not a bigger model **[S]**.

---

## 4. Runtimes

| Runtime | Here? | Good for | Cost |
|---|---|---|---|
| Ollama `0.40.4` | installed | zero-setup, OpenAI + Anthropic endpoints | slower than llama.cpp (78 vs 120+ on B) **[S]**, 5-min load timeout, no MoE expert pinning control |
| llama.cpp `llama-server` | not installed | `--n-cpu-moe N`, `--cpu-moe`, `-ot`, `--jinja`, `--json-schema`, `--grammar`, `--metrics`, `--slots`, `-np`, `/v1/messages` | needs a build or Nix package; you asked for no installs |
| vLLM | no | high-throughput, GPU-only | weights must fit in VRAM; dense A/D only, FP8/AWQ |
| KTransformers `0.6.x` | no | CPU/GPU hybrid MoE | Linux, AMX kernels help Intel; 5900X has no AMX **[G]** |
| ExLlamaV2/V3 | no | fast dense EXL quants | no proper MoE offload |
| SSD streaming | no | models bigger than RAM | 3-5 tok/s class (Qwen3.5-397B 4.4 tok/s on a Mac) **[S]**; useless for an agent loop |

Tiers by where weights live:

| Tier | Example | Verdict for this job |
|---|---|---|
| Full GPU (<= 22 GB) | A, B, C, D | **use**; interactive speed |
| GPU + RAM experts | E at Q4 (~46 GB) | works only if RAM is freed; decode bound by RAM bandwidth (DDR4, 2 channels, ~50 GB/s **[G]**) |
| CPU + RAM only | any | 5-15 tok/s on 3B-active MoE **[G]**; overnight batch only |
| SSD streamed | 397B-class | experiments, not a worker |

Rule of thumb: `--n-cpu-moe N` keeps experts of the first N layers on CPU; start high, lower N until VRAM is full **[S]**.

---

## 5. Integration, concrete shapes

**pi** (`~/.pi/agent/models.json`, existing pattern **[M]**, API types per pi docs **[S]**):

```json
{ "providers": { "llamacpp": {
    "baseUrl": "http://127.0.0.1:8080/v1",
    "api": "openai-completions",
    "apiKey": "none",
    "compat": { "supportsDeveloperRole": false, "supportsReasoningEffort": false },
    "models": [ { "id": "qwen3.6-27b", "contextWindow": 65536 } ] } } }
```

Alternative: `"api": "anthropic-messages"` against llama-server `/v1/messages`.
Gap today: `qwen3.6:27b-coding` is not in pi's model list.

**Claude Code** (Ollama doc **[S]**):

```
ANTHROPIC_BASE_URL=http://localhost:11434
ANTHROPIC_AUTH_TOKEN=ollama
ANTHROPIC_API_KEY=""
claude --model qwen3.6:27b-coding        # or: ollama launch claude
```

| Path | Works | Limits |
|---|---|---|
| Ollama `/v1/messages` | messages, streaming, tools, thinking | no `count_tokens`, no prompt caching, no forced `tool_choice` **[S]** |
| llama-server `/v1/messages` | Anthropic-compatible, tools via `--jinja` **[S]** | same class of gaps **[G]** |
| `claude-code-router` (port 3456) | route by task kind, fallback models **[S, thin docs]** | extra moving part |
| LiteLLM | OpenAI-to-Anthropic shim **[G]**, not verified here | extra moving part |

Claude Code's own system prompt is large; give it 64k+ context **[S]**, which pushes B and E out of pure-VRAM comfort.

**Determinism hooks that only local runtimes offer** **[S]**:
- `--json-schema` / `--grammar`: output cannot be malformed.
- Fixed `--seed`, temperature 0-0.2 for edit tasks.
- `--metrics` + `--slots`: per-request tokens/s and cache hits for observability.
- Vendor sampling advice: A/B temp 1.0 style (Coder-Next: temp 1.0, top_p 0.95, top_k 40); Coder-30B: 0.7 / 0.8 / 20.

---

## 6. Ranking: "given a precise spec, produce a correct diff that passes deterministic checks"

| Rank | Model | Why | Evidence |
|---|---|---|---|
| 1 | **A** Qwen3.6-27B dense | top SWE-bench and Terminal-Bench of anything that fits; installed | quality **[S]**, speed **[G]** |
| 2 | **B** Qwen3.6-35B-A3B | 3-4 points lower, 2-3x faster | **[S]**, needs download |
| 3 | **E** Qwen3-Coder-Next | strong at 3B active, but 46 GB and RAM is full | **[S]**, blocked by RAM |
| 4 | **D** Devstral Small 2 | solid SWE, small, different vendor for diversity | **[S]** |
| 5 | **C** Qwen3-Coder-30B-A3B | fastest installed, weaker agent loop, prose-after-code quirk | **[S]** |

Honorable: G (Qwen4-35B-A3B) if a model card confirms; H for routing.

---

## 7. Recommended split (one model per task shape)

| Task shape | Model | Check that gates it | Tag |
|---|---|---|---|
| Diff edits from a precise spec | A (or B once pulled) | tests + linter + `git apply --check` | **[G]** fit |
| Test writing | A | tests must fail before, pass after | **[G]** |
| Boilerplate / YAML / Helm / scaffolds | C | `helm template`, `yamllint` | **[G]** |
| Summarise logs, diffs, PR bodies | C | reviewer reads cited lines only | **[G]** |
| Route / classify / tag | H | JSON-schema constrained, 3 labels | **[G]** |
| Hard cases, cross-file design | Claude (Sonnet/Opus) | escalate after 1 failed gate | policy |

40% share: plausible **[G]** if "pre-decided" means spec + acceptance test exist. Most of it comes from C-type work (boilerplate, summaries, mechanical rewrites), not from A-type diffs. A is where the user's goal is won or lost, so measure A first on 10 real past tickets.

---

## 8. Caveats and next steps

1. **No speed numbers measured.** Re-run after the Timeshift run ends, or schedule backups away from working hours.
2. **RAM is the real limiter.** 43 GB used by browsers/agents. Models E/F/B-with-long-context need ~20 GB more free.
3. **Move `/var/lib/ollama` to `nvme0n1`** (separate ticket; needs your OK): 17 GB load drops from minutes to seconds **[G]**.
4. **Install llama.cpp** (needs your OK) to unlock `--n-cpu-moe`, grammars, metrics, `/v1/messages`.
5. **Pull B** `qwen3.6:35b-a3b` (needs your OK, ~21 GB) and compare to A on the same 10 tickets.
6. **Vendor benchmarks are not your benchmark.** Build a 10-ticket eval with deterministic gates; that is the real ranking.
7. `claude-code-router` and LiteLLM config details were not verified against primary docs.

---

## Sources

- Qwen3-Coder-Next card: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Qwen3-Coder-Next report: https://arxiv.org/html/2603.00729v1
- Qwen3.6-27B card: https://huggingface.co/Qwen/Qwen3.6-27B
- Qwen3.6-35B-A3B card: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Qwen3-Coder-30B-A3B card: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Devstral Small 2 card: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Qwen3.6-27B vs 397B: https://the-decoder.com/qwen3-6-27b-beats-much-larger-predecessor-on-most-coding-benchmarks/
- Qwen3.6-35B-A3B on 4090: https://dev.to/jovan_chan_9500711396d4e6/qwen-36-35b-a3b-for-local-ai-in-2026-the-24gb-vram-line-that-gets-you-120-toks-3l89
- Coder-30B vs Coder-Next on 3090: https://insiderllm.com/guides/qwen-coder-measured-rtx-3090-3060/
- MTP speed of Qwen3.6-27B: https://forums.developer.nvidia.com/t/mtp-llama-cpp-a-look-at-qwen3-6-27b/370298
- Qwen4-35B-A3B blog (5090): https://akitaonrails.com/en/2026/12/04/llm-open-source-benchmark-qwen-4-35b-the-new-champion/
- Hardware comparison table: https://www.digitalapplied.com/blog/best-open-weight-coding-models-self-host-hardware-match-2026
- llama-server README: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- MoE offload guide: https://huggingface.co/blog/Doctor-Shotgun/llamacpp-moe-offload-guide
- gpt-oss-120b offload: https://www.hardware-corner.net/guides/gpt-oss-offloading-moe-layers/
- SSD streaming overview: https://insiderllm.com/guides/ssd-streaming-moe-engines/
- KTransformers: https://github.com/kvcache-ai/ktransformers
- Ollama + Claude Code: https://docs.ollama.com/integrations/claude-code
- Ollama Anthropic API: https://docs.ollama.com/api/anthropic-compatibility
- pi custom models: https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/docs/models.md
- claude-code-router: https://github.com/musistudio/claude-code-router
- Tool-calling field reports: https://codersera.com/blog/qwen-3-6-as-local-claude-code-replacement-2026/
