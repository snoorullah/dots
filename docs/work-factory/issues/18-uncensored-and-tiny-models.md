# Can uncensored and tiny fine-tuned models do any of our work?

Type: research
Status: resolved
Blocked by: none

## Question

The user wants the uncensored versions of the candidate models, and asks whether https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF and other tiny fine-tuned models can do any of the work. Establish from primary sources: whether that repo and its base model exist as claimed (provenance, uploader history, licence, what 'uncensored' was done by: abliteration, fine-tune, merge), the measured or published effect of uncensoring on coding, tool calling and instruction following, which uncensored variants exist for each candidate (qwen3.6 27B, Qwen3.6/Qwen4 35B-A3B MoE, qwen3-coder 30B), and which tiny models (under ~8B, including task-specific fine-tunes) are credible for narrow jobs in this system: routing, classification, summarising, commit messages, spec checking, JSON extraction. Also: what a GGUF can carry that runs at load (chat templates are Jinja in metadata), and how to check one before use. Output: a shortlist of model files to put through the model bench (exact repo, file, quant, size, sha256 if published), each with the task shape it is a candidate for. Nothing is downloaded; the bench decides, not benchmarks.

## Answer

- `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` checks out: base `Qwen/Qwen4-35B-A3B` is an official Qwen release (2026-12-03), Apache-2.0; AtomicChat is a verified org; method is abliteration (LoRA at scale 1.8, baked into GGUFs).
- It does not fit 24 GB like a "35B": 56.4B GGUF params (20B n-gram table), files 23-60 GB. Uploader says tool use and long context are untested; its KL (~0.1) is far above other edits.
- Measured effect of uncensoring: light edits stay within ~1 pp of base on HumanEval/IFEval/MMLU (Qwen3.8-27B, Qwen3.6-27B); heavy edits lose up to 34 pp. Nothing measured for diff-editing, JSON validity or real tool-calling.
- Shortlist: `AtomicChat/Qwen3.8-27B-Uncensored-GGUF` Q4_K_M, Huihui Qwen3.6-27B and 35B-A3B Q4_K, Heretic 35B-A3B, Huihui Coder-30B, tiny `Qwen3.5-4B`, `Qwen3-4B-Instruct-2507`, `NuExtract3`; each with its unedited twin.
- Safety: 5 poisoned GGUF repos found 2026-11-26 (two faked "Uncensored" builds). Five-step pre-load check and a stdlib `gguf_vet.py` are in the findings.

Findings: research/18-uncensored-and-tiny-models.md
