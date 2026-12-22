# Harness adapters (Hugging Face, 2026-11): fit check, 2026-12-10

Source the user pasted: a sponsored summary (daily.dev / Builder.io). Verified on Hugging Face:

| repo | licence | files | note |
|---|---|---|---|
| harness-hub/Qwen3.8-27B-pi-adapted | apache-2.0, base Qwen/Qwen3.8-27B | adapter_model.safetensors 0.64 GB, rank-32 LoRA | updated 2026-11-27, 5.8k downloads |
| harness-hub/Qwen3.8-27B-pi-adapted-GGUF | apache-2.0 | Qwen3.8-27B-pi-lora-F16.gguf 0.32 GB (sha256 a64f91844f19e67d...); merged Q8_0 28.6 GB (too big for 24 GB) | official llama.cpp LoRA file |
| harness-hub/Qwen3.8-27B-think-pi-adapted | apache-2.0 | 0.64 GB adapter | thinking variant, on par with base+thinking |

Claims (harness-hub's own runs): Terminal-Bench 2.1 pi thinking-off 39.5% -> 55.8% (86 tasks, +16 solved, 2 lost); SWE-bench Pro
hardest 51 tasks 39.2% -> 64.7%; tokens/task ~2.9K -> 1.5K. With thinking on, adapter ~ base (on par within noise). An
independent 10-task check found a smaller gain (7/10 vs 5/10). Pi's author attributes part of the gap to pi's auto-compaction.

Fit: our pi + llama-server stack already holds the base (~/models/gguf/Qwen3.8-27B-AD-Q4_K_M.gguf, Atomic's unedited quant).
Plan: llama-server --lora <F16 gguf> over our Q4_K_M base; A/B on the bench (14 tasks x 2, $0); compare pass, tokens, wall.
Unknowns: quality of a full-precision-trained LoRA over a Q4_K_M base; whether the AD quant's tensor names match the LoRA;
the pi version the adapter was trained on vs ours (0.85.1).
Sources: https://huggingface.co/blog/harness-adapters-at-scale , https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted ,
https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted-GGUF , https://www.mindstudio.ai/blog/qwen-3-8-27b-harness-adapter-benchmark

## Bench A/B result (2026-12-10, 14 tasks x 2, pi 0.85.1, llama-server v1.1.1, Q4_K_M base, $0)

Paired on the 11 tasks both arms ran (the base arm lost 6 runs on 3 tasks to GPU contention: refused, not failed):

| arm | pass | gen tokens/run median | mean | wall median | gen tok/s |
|---|---|---|---|---|---|
| Qwen3.8-27B Q4_K_M | 20/22 (91%) | 1,947 | 4,861 | 45 s | 47 |
| + pi LoRA F16 | 20/22 (91%) | 1,841 (-5%) | 3,201 (-34%) | 51 s (+13%) | 42 |

Read: no accuracy change on our suite (both near its ceiling); the LoRA trims the long tail of generated tokens (mean -34%,
median only -5%), not the claimed halving; it runs ~10% slower per token (adapter compute on a Q4 base). Over all 28 runs the LoRA
arm passed 12/14 tasks on both reps vs the base's 10/14 (base missing 3 tasks). Next, if wanted: rerun the base on the 3 refused
tasks, and test on the harder multi-file tasks (stage 2b) where the claimed accuracy gains would show.
