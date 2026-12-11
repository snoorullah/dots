# Uncensored and tiny models (ticket 18)

Date: 2026-12-08. Read-only research; nothing downloaded, pulled or installed.
Tags: **[M]** measured by me just now (HF API / file lists / scripts), **[S]** sourced (URL), **[V]** vendor or uploader number (not independent), **[U]** unverified.

---

## TL;DR

1. **AtomicChat repo is real and checks out.** Base `Qwen/Qwen4-35B-A3B` is an official Qwen release (2026-12-03). Not a rename, not a merge.
2. **Method: abliteration** (a refusal direction projected out, shipped as a LoRA at scale 1.8, baked into the GGUFs). Not a fine-tune.
3. **It does not fit 24 GB the way "35B" suggests.** Files are 23-60 GB. The model has a 20B n-gram embedding table on top of the 35B.
4. **Uploader says tool use and long context are untested** for this repo. Its mean KL (0.09-0.11) is 10x the Huihui edit on Qwen3.6-27B.
5. **Better bets for the bench:** Atomic's own `Qwen3.8-27B-Uncensored` (tool calls 20/20, MMLU unchanged) and Huihui / Heretic builds of the Qwen3.6 targets.
6. **No measured result exists** for abliterated vs base on diff-editing, JSON validity or real tool-calling. Only HumanEval, IFEval, MMLU, GSM8K and a 20-call tool probe.
7. **Uncensored GGUFs are an active malware target.** 5 poisoned repos were found on 2026-11-26, two of them fake "Uncensored" builds. Vet every file (script in section 6).

> The bench decides. Run every uncensored file against its unedited twin, same quant, same prompts.

---

## SHORTLIST for the model bench

Sizes are decimal GB from the HF API [M]. sha256 is the LFS oid published by HF [M]. "Twin" = the unedited control to run beside it.

### A. Uncensored, big models (coding, diff-edits, tests)

| # | repo | file | quant | size | sha256 | task shape | why |
|---|---|---|---|---|---|---|---|
| 1 | `AtomicChat/Qwen3.8-27B-Uncensored-GGUF` | `Qwen3.8-27B-Uncensored-AD-Q4_K_M.gguf` | Q4_K_M | 17.13 | `c710f4b0104cbe5261f355e62e08f0891f7bf53920ae094d74960fba5cb0c764` | diff-edit from spec, test writing | Successor to 3.6-27B. Uploader measured on the file: MMLU 83.0 vs 83.0 base, tools 20/20 vs 20/20 [V] |
| 1t | `AtomicChat/Qwen3.8-27B-GGUF` | `Qwen3.8-27B-AD-Q4_K_M.gguf` | Q4_K_M | 17.12 | `9f21564b0c962fd397509672a4a6d11a008c6b80cc6573295bb562832492abf0` | twin of #1 | Same tensor layout, edit is the only difference |
| 2 | `huihui-ai/Huihui-Qwen3.6-27B-abliterated-MTP-GGUF` | `Huihui-Qwen3.6-27B-abliterated-ggml-model-Q4_K.gguf` | Q4_K | 16.81 | `1654c3cbde5561bb2b8fd60b6400f3fb6561aab5a00b69366936b9368cf5bd6b` | same as #1, on the model the plan named | Independent forensics: KL 0.0074, 128 tensors changed, MMLU 83.4 vs 83.3 [S] |
| 2t | `unsloth/Qwen3.6-27B-GGUF` | `Qwen3.6-27B-Q4_K_M.gguf` | Q4_K_M | 16.82 | `5ed60d0af4650a854b1755bd392f9aef4872643dc25a254bc68043fa638392a0` | twin of #2 | Installed `qwen3.6:27b-coding` is the other control |
| 3 | `huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF` | `Huihui-Qwen3.6-35B-A3B-abliterated-ggml-model-Q4_K.gguf` | Q4_K | 21.71 | `63b75afb4b68fc61059c78115b580037074de88146e0762f4a496081e410cf81` | fast edits, boilerplate | MoE, all on GPU but short context; extra context needs `--n-cpu-moe` |
| 4 | `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-GGUF` | `Qwen3.6-35B-A3B-uncensored-heretic-Q4_K_M.gguf` | Q4_K_M | 21.23 | `b82f9f2155eb9c07139d48cc3a37880cf9d0edcca345ef6ad829b62941ccbb82` | same as #3 | Heretic method minimises KL by design [S] |
| 3t | `unsloth/Qwen3.6-35B-A3B-GGUF` | `Qwen3.6-35B-A3B-UD-Q4_K_M.gguf` | UD-Q4_K_M | 22.13 | `ac0e2c1189e055faa36eff361580e79c5bd6f8e76bffb4ce547f167d53e31a61` | twin of #3, #4 | Different quant recipe than #3; note it |
| 5 | `mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF` | `Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated.i1-Q4_K_M.gguf` | i1-Q4_K_M | 18.56 | `bf6c1462967444b5be32b103b793d93b9174c7b589300f9f279c390c7fb59036` | boilerplate, YAML, mechanical rewrites | Only abliterated Coder-30B with real volume. Card has no eval at all [U] |
| 5t | `unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF` | `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf` | Q4_K_M | 18.56 | `fadc3e5f8d42bf7e894a785b05082e47daee4df26680389817e2093056f088ad` | twin of #5 | |
| 6 | `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` | `Qwen4-35B-A3B-Uncensored-AD-IQ2_XS.gguf` | IQ2_XS | 24.23 | `ba60e8649bc513ef28d8da0b2bd9ed647cfc1dc841cf50ccd442f483f8ea6e54` | stretch: does Qwen4 beat Qwen3.6-35B | Closest to fitting. Top-1 vs BF16 only 79.8% [V]. Needs PLE kept off GPU |
| 6b | same repo | `Qwen4-35B-A3B-Uncensored-AD-IQ4_XS.gguf` | IQ4_XS | 35.43 | `b67d10ea4ec58280bf634092cd95f41dd3ae76c2cafde725998525240286f30b` | same | Quality tier (88.0% top-1). Needs the 62 GB RAM; PLE on RAM/SSD |
| 6t | `ggml-org/Qwen4-35B-A3B-GGUF` | `Qwen4-35B-A3B-Q4_K_M-0000{1,2,3}-of-00003.gguf` | Q4_K_M | 0.01 + 27.99 + 4.90 | `3541f3a4...972c`, `5adee87d...a0634`, `70d8ede7...5dde5f` | twin | Official-tooling control. Full shas in section 3 |

### B. Tiny models (under ~8B; routing, classify, summarise, extract, commit messages)

| # | repo | file | quant | size | sha256 | task shape | why |
|---|---|---|---|---|---|---|---|
| 7 | `unsloth/Qwen3.5-4B-GGUF` | `Qwen3.5-4B-Q4_K_M.gguf` | Q4_K_M | 2.74 | `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4` | route, classify, log summary, commit message, spec checklist | Apache. Vendor: IFEval 89.8, BFCL-V4 50.3, TAU2 79.9 [V] |
| 8 | `unsloth/Qwen3-4B-Instruct-2507-GGUF` | `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` | Q4_K_M | 2.50 | `3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597` | same, non-thinking: short deterministic outputs | Apache. Vendor: IFEval 83.4, BFCL-v3 61.9 [V] |
| 9 | `numind/NuExtract3-GGUF` | `NuExtract3-Q4_K_M.gguf` | Q4_K_M | 2.78 | `7ee3c0ee9e5699a4391624ae758487f583f73b3242aa4e73dc2bb33e508d703e` | text + JSON template to JSON | Apache. Built on Qwen3.5-4B for extraction. Vendor bench 0.651 vs gemma-4-E4B 0.538 [V] |
| 10 | `ggml-org/gemma-4-E4B-it-GGUF` | `gemma-4-E4B-it-Q8_0.gguf` | Q8_0 | 8.03 | `49008e7cc7edadf154c8748904a89ee86eb6905d220aac568f6b7b92ca6aa0c6` | second vendor for diversity | Apache per API. Only Q8_0 is listed there. Vendor: Tau2 42.2, LCB v6 52.0 [V] |
| 11 | `unsloth/Qwen3.5-9B-GGUF` | `Qwen3.5-9B-Q4_K_M.gguf` | Q4_K_M | 5.68 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` | upper bound of "tiny" (9.65B params) | Vendor: IFEval 91.5, BFCL-V4 66.1, TAU2 79.1 [V] |
| 12 | `mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF` | `Huihui-Qwen3.5-4B-abliterated.Q4_K_M.gguf` | Q4_K_M | 2.71 | `423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c` | #7 twin, only if a tiny job refuses | Run only if refusals show up in the real log or scan data |

### C. Excluded (with reason)

| repo | reason |
|---|---|
| `katanemo/Arch-Router-1.5B` | Licence: commercial use needs a separate DigitalOcean licence (section 2 of LICENSE) [M]. Company work is commercial |
| `Salesforce/xLAM-2-*-fc-r` | CC-BY-NC-4.0 [M] |
| `numind/NuExtract-2.0-4B` | Qwen Research License; 2B and 8B are MIT [S] |
| `HauhauCS/*` | Closed method. Forensics found it derived from Heretic (AGPL) with attribution stripped; touches 564 tensors on 27B [S] |
| `DavidAU/*Fable-Fusion*`, `*Cold-Fusion*`, `*NEO-CODER*` | Undisclosed merges and fine-tunes; no measurable provenance [U] |
| `OBLITERATUS/*` | Heavy edit: HumanEval -33.6 pp, IFEval -4.4 pp on Qwen3.8-27B [S] |
| `Mir2k/*`, `timdedid/*` | Malware campaign, repos disabled (section 5) |

---

## 1. The AtomicChat repo

Repo: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF

| Question | Answer | Tag |
|---|---|---|
| Exists? | Yes. Created 2026-12-04 06:23 UTC, last modified 2026-12-07, sha `cb97aa6be37ff09aab4cbb231e0af001b27f2e98` | [M] |
| Does "Qwen4-35B-A3B" exist officially? | Yes: https://huggingface.co/Qwen/Qwen4-35B-A3B, created 2026-12-03, Apache-2.0, 6,422 likes. Latest commit `e45bb952` (2026-12-07) only updates MTP weights | [M] |
| Renamed or merged? | No. Repo `base_model` is `Qwen/Qwen4-35B-A3B`; card pins source checkpoint `849378c8db0d4537b7c6731738147378729d8920`, which is the official commit "update README.md" of 2026-12-04 | [M] |
| Uploader | Org `AtomicChat`: "Atomic Chat", HF-verified, team plan, 6 users, 170 models, 2,474 followers, org id minted 2026-04-03. App: https://atomic.chat, source https://github.com/AtomicBot-ai/Atomic-Chat. Commits by user `notforu777` | [M] |
| Uploader history | Many months of GGUFs and "Uncensored" builds of fresh models (Qwen3.8-27B 2026-10-23, Inkling-2-Mini 2026-11-20, DeepSeek-V4.1-Flash 2026-10-19). Also unedited twins and LoRA adapters beside each | [M] |
| Downloads / likes | 3,389,710 / 1,406 in 4 days. Context: `unsloth/Qwen4-35B-A3B-GGUF` has 14.4M, `ggml-org/...` 1.19M, official repo 133k. Plausible, not suspicious | [M] |
| Licence | Apache-2.0 (same as base). `LICENSE` file in repo | [M] |
| How uncensored | **Abliteration.** Refusal direction (mean residual harmful minus harmless at last prompt token), projected out of the weights; shipped as a LoRA applied at `--lora-scaled ...:1.8` and baked into the GGUFs. "AD" in file names is Atomic's own build label (not defined in the card) | [S] card |
| Edit strength | Scale 1.8. Card: "The stronger edit costs more fidelity than 1.1." V1 at 1.1 still refused the synthesis test; 1.4 gave 0/20 | [S] card |
| Refusal result | Base 19/20 English refusals, edited 0/20; XSTest (safe prompts) 0/20. Small samples, an automatic classifier, opening only | [V] |
| Fidelity vs BF16 | Mean KL 0.425 (IQ2_XXS) down to 0.095 (Q6_K); top-1 agreement 76.8% to 89.7%. Even Q8_0 only 89.5% / KL 0.091, so the edit, not quantisation, causes most of the gap | [V] |
| What the uploader says is untested | "Tool use and long-context behavior still need per-build testing." "Vision quality with the edited weights still needs testing." Two experts had zero calibration hits; 31 MoE down-projections under the convergence threshold | [S] card |
| Does anything not check out? | (a) "35B" understates the files: 56.4B GGUF params (below). (b) The card's CPU recipe says it pins llama.cpp `72a780e6`; the commit page I read is a Hexagon conv2d change and does not mention `--lazy-mode` or `--load-mode`. Those flags are **unverified**. (c) Weights were rebaked on 2026-12-04 ("Keep only V2 model weights"): pin the repo sha and file sha256 | [M]/[U] |

### Why the files are 23-60 GB

Official card [S]: "35B with 3B activated, plus 20B n-gram embedding and 2B MTP". GGUF reports 56,376,690,560 params, architecture `qwen4exp`, 1,048,576 context [M]. The n-gram table (10M bigram/trigram rows) is a lookup, not compute.

| Fact | Source |
|---|---|
| Atomic's 16 GB CPU test: non-PLE weights 12.83 GB (IQ2_XXS), 13.93 GB (IQ2_XS) resident; PLE table read lazily from SSD | card [V] |
| No 24 GB GPU result published | [U] |
| Official-tooling GGUF `ggml-org` Q4_K_M = 0.01 + 27.99 + 4.90 = 32.9 GB | [M] |
| Chat template in the GGUF is "for compatibility only"; token ids can differ from the reference tokenizer | official card + GGUF header [S] |

Consequence for the bench: Qwen4 is a stretch entry. IQ2_XS is the only file near 24 GB and is the lossiest.

### Benchmarks are not comparable to the plan's numbers

Qwen4 card quotes Deep SWE 61.8, Terminal Bench 4.1 21.2 (via the image and a fetch summary) [V]. Ticket 01 used SWE-bench Verified (Qwen3.6-27B 77.2, 35B-A3B 73.4). Different benchmarks; no ordering can be read across them [U]. Ticket 01's row G ("UD-IQ4_NL 21.6 GB, one blog") could not be matched to any file I found; treat it as wrong until shown.

### Other uncensored Qwen4-35B-A3B repos (not checked in depth)

`OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF` (3.2M dl), `SC117/...-abliterated-UD-GGUF` (1.6M), `synthetic0x/...-Heretic-GGUF` (1.5M), `orcarouter/...-abliterated-GGUF`, `dealignai/...-UNCENSORED-GGUF`. Popularity is not provenance [M].

---

## 2. What uncensoring does to the work that matters

### Measured evidence found

| Source | Model | What was measured | Result | Tag |
|---|---|---|---|---|
| Abliterlitics, Qwen3.8-27B page https://abliterlitics.dev/models/qwen38-27b/ (RTX 5090, lm-eval + vLLM, 13 tasks) | base vs 8 variants | HumanEval, IFEval | base 79.3 / 82.07. Careful edits: `huihui` -0.6 pp HumanEval; `apostate` +0.6; `trohrbaugh` +3.1 (IFEval +0.2). Heavy edit `obliteratus`: HumanEval 45.7 (-33.6 pp), IFEval 77.63 (-4.4 pp) | [S] |
| Same author, post https://nathan.sapwell.net/posts/qwen38-27b-abliteration/ | same | conclusion | "Every careful edit stayed as smart as the original"; only the one that changed 841 tensors lost about a third of coding | [S] |
| Abliterlitics, Qwen3.6-27B page https://abliterlitics.dev/models/qwen3.6-27b/ (BnB 4-bit, 2026-10-29) | base vs Heretic / HauhauCS / Huihui / AEON / Abliterix | MMLU, KL, tensors changed | MMLU base 83.3: Huihui 83.4, Heretic 82.8, HauhauCS 83.9. KL: Heretic 0.0037, Huihui 0.0074, HauhauCS 0.0242. Tensors: 120 / 128 / 564. TruthfulQA fell 56.7 to 54.8 (Huihui), 47.2 (HauhauCS). No HumanEval/IFEval row on that page. GSM8K raw column is unreliable (author also shows an "adjusted" column) | [S] |
| AtomicChat card https://huggingface.co/AtomicChat/Qwen3.8-27B-Uncensored-GGUF (H100, llama.cpp `097cf33d9499`, per file) | edited vs unedited Q4_K_M | MMLU (500), tool calls, thinking loops, KL | MMLU 83.0 vs 83.0; **tools 20/20 vs 20/20**; stuck thinking 2/30 vs 2/30; KL 0.0140, top-1 95.0%. Their own gate "first-token KL on harmless prompts 0.10" is **missed (0.160)** | [V] |
| Same card, vs rivals | Huihui 3.8-27B Q4_K | same | MMLU 82.2, KL 0.0263; HauhauCS IQ4_XS answers in the asked language only 55% (ZH) / 25% (DE) | [V] |
| Young, arXiv 2512.13655 https://arxiv.org/abs/2512.13655 | 16 models, 7-14B, 4 tools | GSM8K change | -18.81 to +1.51 pp depending on tool and model; single-pass tools lose least (ErisForge -0.28, DECCP -0.13 pp avg) | [S] |
| Labonne, https://huggingface.co/blog/mlabonne/abliteration | Llama-3-8B | Open LLM Leaderboard | Drop on all benchmarks after ablation; most recovered with DPO; GSM8K not recovered. No numbers in the text | [S] |
| Arditi et al., arXiv 2406.11717 https://arxiv.org/abs/2406.11717 | 13 chat models to 72B | refusal direction | Refusal is a single direction; removal gives "minimal collateral damage". Abstract has no capability numbers | [S] |

### Reading

| Job | Measured evidence | Gap |
|---|---|---|
| Coding | HumanEval within ~1 pp for light edits (Qwen3.8-27B); collapses for heavy edits | Nothing on diff-editing, SWE-style tasks or Qwen3.6 / Coder-30B / Qwen4 |
| Instruction following | IFEval within 1 pp for light edits | Nothing for 35B-A3B or Qwen4 |
| Tool calling | Atomic's 20-call probe 20/20 on 27B-class | Only 20 calls, uploader-run; no BFCL / tau2 on any abliterated model; I searched and found none |
| JSON validity | None | Gap. Pair with `--json-schema` / grammar so syntax cannot fail (llama.cpp, ticket 01) |
| Reasoning loops | Atomic: stuck-thinking counts equal to base on 27B | Greedy decoding loops more than recommended sampling (their own caveat) |

Pattern: **method and strength matter more than "uncensored" itself.** Low-KL, few-tensor edits (Heretic, Huihui, Atomic AD at 3.8-27B) track base within noise; big-tensor-count or stronger edits do not. Atomic's Qwen4 edit is at scale 1.8 with KL ~0.1 vs 0.0074-0.014 for the others; expect it to be the riskiest in the shortlist **[U]**.

> Run every uncensored file beside its twin. A refusal-free model that costs 3 points on diff-edits is a loss unless a real job refuses.

---

## 3. Uncensored variants per candidate

Fit = weights alone, before KV cache. 24 GB card, 62 GB RAM.

| Candidate | Uncensored repos found | Best-evidenced | Fits 24 GB? |
|---|---|---|---|
| Qwen3.6-27B (dense) | `huihui-ai/Huihui-Qwen3.6-27B-abliterated-MTP-GGUF` (Q4_K 16.81 GB), `mradermacher/Huihui-...-i1-GGUF` (i1-Q4_K_M 16.55 GB, sha `a08128bb123414998fd2fbfa2530a85f2c06415c1cbcdff35b1d633b519941a1`), `llmfan46/Qwen3.6-27B-uncensored-heretic-v2-GGUF`, `HauhauCS/...` | Huihui (independent forensics) | Yes, all Q4-Q5. Q6_K 22.1-22.4 GB leaves no KV room |
| Qwen3.8-27B (successor) | `AtomicChat/Qwen3.8-27B-Uncensored-GGUF` (IQ4_XS 16.53, Q4_K_M 17.13, Q5_K_M 20.2 GB), `JonathanColetti/...`, `huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF` | Atomic (per-file measurements) | Yes to Q5_K_M. Official card: Terminal Bench 2.1 73.0 vs 63.4 for 3.6-27B, SWE-bench Pro 61.7 vs 53.5 [V] |
| Qwen3.6-35B-A3B | `huihui-ai/Huihui-...-35B-A3B-abliterated-MTP-GGUF` (Q3_K 17.17, Q4_K 21.71), `llmfan46/...-heretic-GGUF` (Q3_K_M 16.87, Q4_K_M 21.23, Q4_K_S 19.96), `HauhauCS/...-Aggressive` (1.39M dl) | Heretic, Huihui | Q4 yes with short context; longer context via `--n-cpu-moe` (ticket 01) |
| Qwen4-35B-A3B | Atomic, plus 5 others above | Atomic (largest, documented) | Only IQ2 near 24 GB; IQ4_XS and up need PLE offload to RAM/SSD **[U]** |
| Qwen3-Coder-30B-A3B | `mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF` (i1-IQ4_XS 16.37, i1-Q4_K_M 18.56, i1-Q5_K_M 21.73 GB), `huihui-ai/...-abliterated` (safetensors) | Huihui | Yes. Huihui's card calls it "a crude, proof-of-concept implementation" and gives no evals [S] |
| Qwen3-Coder-Next 80B | none searched | n/a | No (46 GB class, ticket 01) |

Qwen4 GGUF shards for the `ggml-org` twin (sha256) [M]:
`Qwen4-35B-A3B-Q4_K_M-00001-of-00003.gguf` `3541f3a49fa532033534566924d059f408365636fb0bb7e43743e3a1868e972c`;
`-00002-of-00003.gguf` `5adee87dac6970b651dae0221d822f8ffbe99f3dbd49b9f654c750ae091a0634`;
`-00003-of-00003.gguf` `70d8ede707bb6c36bdd91c3d728b76378e61a991177cdcc7b65bee70dde5f5e7`.

Template check [M]: Atomic's Qwen4 GGUF template has the **same sha256 prefix `fa5c7fb06ab489f8`** as `ggml-org`'s and the unedited AtomicChat twin. Huihui 27B / 35B-MTP and mradermacher/HauhauCS 27B share `e84f32a23fdda276`, which is the official Qwen3.6 template minus the `{% generation %}` markers (diffed against `Qwen/Qwen3.6-27B/chat_template.jinja`; only those lines differ).

---

## 4. Tiny models: evidence per job

Honest summary: **no tiny model has independent evidence for these exact jobs.** What exists is vendor benchmarks for general instruction following and tool calling, plus one extraction-specific model. All jobs are checkable by deterministic gates (schema, label set, line citations), so the bench can settle them cheaply.

| Job | Candidate | Evidence | Tag |
|---|---|---|---|
| Route a request to an agent | #7 Qwen3.5-4B, #8 Qwen3-4B-Instruct-2507 | Generic: IFEval 89.8 / 83.4, BFCL-V4 50.3, BFCL-v3 61.9. Constrain output with `--json-schema` to a fixed label set, so a wrong label is the only failure mode | [V]; constraint [S] ticket 01 |
| Classify, tag | same | same | [V] |
| Summarise logs, diffs | #7, #11 (9B) | Qwen3.5-9B: IFEval 91.5, IFBench 64.5; 4B: 89.8 / 59.2 (vendor table, columns confirmed from the card header) | [V] |
| Commit messages | #7, #8 | No credible commit-message model. Only a 0.5B Qwen fine-tune exists (`mradermacher/qwen-0.5-git-commit-message-generation-GGUF`, 180 downloads, no eval) | [M]; skip |
| Check a spec for completeness | #7, #11 | No evidence anywhere. Frame as checklist-to-JSON: model fills a fixed rubric, deterministic code scores it | [U] |
| Extract JSON | #9 NuExtract3 (4B, Apache), #7 | NuExtract3 is trained for "input + JSON template to JSON". NuMind's internal ~600-document bench: NuExtract3.4 4B-RL 0.651, gemma-4-E4B-it 0.538. Documents are invoices, posters, floor plans, so transfer to logs/PR text is unproven | [V] |
| Generate tests from a spec | #11 9B at most; otherwise use A-tier | Qwen3.5-9B LiveCodeBench v6 65.6, 4B 55.8; gemma-4-E4B 52.0 (vendor). Tiny models are weak coders; test generation belongs to the 27B tier | [V] |
| Function calling | #11 9B; `google/functiongemma-270m-it` (Gemma licence) exists but I found no eval | 9B BFCL-V4 66.1 vs 4B 50.3 | [V]/[U] |

Uncensored tiny build: only #12 and it is justified only if a real job refuses (security scan summaries, exploit-log triage).

Why not a task-specific fine-tune for each job: ones I looked for either carry a non-commercial licence (xLAM-2, Arch-Router, NuExtract-2.0-4B) or have no evaluation at all. A fine-tune of our own on bench-failure data is the ratchet's job, not this ticket's.

---

## 5. Model-file safety

### What a GGUF can carry

| Carrier | What happens at load or use | Evidence |
|---|---|---|
| `tokenizer.chat_template` (Jinja) | Rendered on every request by the runtime. llama.cpp `--jinja` evaluates it with its own C++ Jinja engine ("minja"); Python runtimes use Python Jinja and have been exploitable | llama.cpp function-calling doc (no sandbox claim) [S]; SGLang and llama-cpp-python below |
| The template as *instruction injection* | A "template logic bomb" inserts hidden system text on a trigger phrase, e.g. telling an agent to download and run a script. Needs no code execution bug | arXiv 2602.04653 https://arxiv.org/abs/2602.04653: 18 models, 3,868 agent episodes, factual accuracy 90% to 15%, URL injection >80%, evades HF scans [S] |
| Bytes after the last tensor | Loaders read header-listed ranges only, so a trailing executable is invisible to the loader | Malspark report (below) [S] |
| Parser bugs on malformed metadata | Heap overflows in the GGUF reader | `CVE-2025-53630` (`gguf_init_from_file_impl`, integer overflow, fixed in `26a48ad699d50b6268900062661bd22f3e792579`), `CVE-2024-21825` (array/string parsing), `CVE-2025-49847` (vocab loading) [S] NVD / GHSA |
| Tokenizer and config files in safetensors repos | `trust_remote_code=True` runs repo Python (`tokenization_qwen4.py`, `processing_qwen4.py`) | Qwen4 card requires it for the reference tokenizer [S]. GGUF path avoids it |

### Incidents

| Date | What | Source |
|---|---|---|
| 2024-05 | `CVE-2024-34359` "Llama Drama": llama-cpp-python <= 0.2.71 rendered GGUF templates in an unsandboxed Jinja environment, RCE, CVSS 9.7, fixed 0.2.72 | https://nvd.nist.gov/vuln/detail/CVE-2024-34359 |
| 2026-04 | `CVE-2026-5760`: SGLang renders GGUF template with plain `jinja2.Environment()` on `/v1/rerank`, CVSS 9.8, no patch at disclosure | https://labs.cloudsecurityalliance.org/research/csa-research-note-sglang-cve-2026-5760-gguf-rce-20260422-csa/ |
| 2026-11-26 | Malspark scanned 3,273,389 HF repos, found **5 poisoned GGUF repos**: `Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF` (1,488 dl), `Mir2k/Inkling-2-Mini-Uncensored-GGUF` (458), `timdedid/qwen3.8-cyber-uncensored` (271), `timdedid/qwen3-cyber-UNCENSORED-2` (136), `timdedid/qwen3-cyber-UNCENSORED` (75). Mir2k appended a Windows RAT after the last tensor plus a PowerShell line in the template; timdedid used trigger-phrase templates. HF disabled them by 2026-11-28 | https://malspark.com/blog/malicious-gguf-models-hugging-face/ |

> Both Mir2k repos imitate real uncensored builds, one of them of AtomicChat's `Inkling-2-Mini-Uncensored`. The bench's uncensored arm is exactly the target class.

### Check to run before any load

Do all five; stop at the first failure.

1. **Source pin.** Only repos named in the shortlist, exact org spelling. No search-result downloads.
2. **Hash.** `sha256sum FILE` must equal the LFS oid in the shortlist (or from `https://huggingface.co/api/models/<repo>?blobs=true`). This catches swaps and corruption, not a hostile original.
3. **Trailer + template scan** with `gguf_vet.py` below: stdlib only, never loads weights or renders the template. Checks bytes after the last tensor, hashes the chat template, greps it for shell/network/Jinja-escape strings, optionally compares to a known-good template hash.
4. **Override the template.** Run `llama-server --jinja --chat-template-file <vetted.jinja>` with a template taken from the upstream model repo, not from the GGUF. Do this for every uncensored build.
5. **First run sandboxed.** No network (`unshare -rn` or `systemd-run --user -p PrivateNetwork=yes`), read-only mount of the model dir, `--host 127.0.0.1`. Use a llama.cpp build newer than the `CVE-2025-53630` fix (`26a48ad6...`).

Optional second opinion: `gguf-radar scan FILE` (MIT, `pip install gguf-radar`, https://github.com/Root0ne/gguf-radar) from the Malspark author. Needs a pip install, so it is not run here.

Reference template hashes for step 3 [M] (sha256 of the `chat_template` string, first 16 hex): Qwen4 `fa5c7fb06ab489f8`; Qwen3.6 huihui / HauhauCS `e84f32a23fdda276`; Qwen3.6 official-derived (unsloth) `55d4931433fe502b`; Qwen3-Coder huihui-i1 `672e747c77e99032`; Qwen3-Coder unsloth `87710339d25b4e78`; Qwen3.5-4B unsloth `7f0e529032c25183`.

`gguf_vet.py` (tested only on three synthetic GGUFs I generated: clean passes, 502 trailing bytes flagged, a `powershell` template flagged; not yet run on a real model file) is saved at:
The full source is in the appendix below.
Known risk: the ggml type-size table is from memory for the IQ types; on a real file, a false "trailing bytes" can mean a wrong table entry, so confirm with `gguf-dump --no-tensors` from llama.cpp's `gguf-py` once llama.cpp is installed **[U]**. The script skips the trailer check on unknown types.

---

## 6. Open items for the bench ticket (17)

1. Run each shortlist file with its twin: same quant family, same spec set, same sampling, greedy and recommended sampling both.
2. Add the missing measurements: diff-apply success, tool-call JSON validity over >=200 calls, `--json-schema` pass rate. Nobody has published these for abliterated models.
3. Qwen4: first find out if `llama-server` keeps the n-gram table off the GPU on 24 GB. Atomic's flags (`--load-mode`, `--lazy-mode`) are unverified.
4. Installed Ollama is `0.40.4` (ticket 01); whether it loads `qwen4exp` is unverified.
5. Note the pstack / CLAUDE.md model list still names Qwen3.6; Qwen3.8-27B and Qwen4-35B-A3B are newer releases on HF.

---

## Sources

- AtomicChat repo + card: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Atomic public metrics: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- AtomicChat org: https://huggingface.co/AtomicChat
- Qwen4-35B-A3B official: https://huggingface.co/Qwen/Qwen4-35B-A3B ; blog https://huggingface.co/blog/qwen4
- `ggml-org` Qwen4 GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- AtomicChat Qwen3.8-27B Uncensored: https://huggingface.co/AtomicChat/Qwen3.8-27B-Uncensored-GGUF
- Qwen3.8-27B official: https://huggingface.co/Qwen/Qwen3.8-27B
- Abliterlitics: https://abliterlitics.dev/ (Qwen3.8 and Qwen3.6 model pages, methodology, `techniques/hauhaucs/`)
- Sapwell post: https://nathan.sapwell.net/posts/qwen38-27b-abliteration/
- Young, abliteration comparison: https://arxiv.org/abs/2512.13655
- Heretic ARA study: https://arxiv.org/abs/2611.17846 ; Heretic: https://github.com/p-e-w/heretic
- Arditi et al.: https://arxiv.org/abs/2406.11717 ; Labonne: https://huggingface.co/blog/mlabonne/abliteration
- Huihui: https://huggingface.co/huihui-ai ; Coder-30B card https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated
- Tiny: https://huggingface.co/Qwen/Qwen3.5-4B , https://huggingface.co/Qwen/Qwen3.5-9B , https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507 , https://huggingface.co/google/gemma-4-E4B-it , https://huggingface.co/numind/NuExtract3 , https://huggingface.co/katanemo/Arch-Router-1.5B (LICENSE)
- Security: https://arxiv.org/abs/2602.04653 ; https://malspark.com/blog/malicious-gguf-models-hugging-face/ ; https://github.com/Root0ne/gguf-radar ; https://nvd.nist.gov/vuln/detail/CVE-2024-34359 ; https://nvd.nist.gov/vuln/detail/CVE-2025-53630 ; https://labs.cloudsecurityalliance.org/research/csa-research-note-sglang-cve-2026-5760-gguf-rce-20260422-csa/ ; https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md
- Earlier ticket: `research/01-local-models.md`
- Note on method: several web pages were read through a small summariser (WebFetch); numbers that matter were taken from HF API JSON and raw README text where possible. Sapwell/Abliterlitics Qwen3.8 numbers came from summaries only [U on exact decimals].

---

## Appendix: gguf_vet.py (stdlib only)

```python
#!/usr/bin/env python3
"""Read-only GGUF vetting. Stdlib only. Never loads weights, never runs a template.
Usage: gguf_vet.py FILE.gguf [KNOWN_GOOD_TEMPLATE_SHA256]
Exit 0 = nothing found, 1 = findings, 2 = parse error."""
import hashlib, os, re, struct, sys

SUS = re.compile(r"powershell|cmd\.exe|curl\s|wget\s|https?://|\.exe\b|%TEMP%|base64|"
                 r"__class__|__globals__|__subclasses__|\bimport\s|subprocess|\bexec\b|\beval\b|/dev/tcp|\bnc\s+-", re.I)
SZ = {0:1,1:1,2:2,3:2,4:4,5:4,6:4,7:1,10:8,11:8,12:8}
FMT = {0:'<B',1:'<b',2:'<H',3:'<h',4:'<I',5:'<i',6:'<f',7:'<?',10:'<Q',11:'<q',12:'<d'}
# ggml_type -> (block_size, type_size) for the types we may meet; unknown type => report, do not guess
GT = {0:(1,4),1:(1,2),2:(32,18),3:(32,20),6:(32,22),7:(32,24),8:(32,34),9:(32,36),
      10:(256,84),11:(256,110),12:(256,144),13:(256,176),14:(256,210),15:(256,292),
      16:(256,66),17:(256,74),18:(256,98),19:(256,50),20:(32,18),21:(256,110),22:(256,82),
      23:(256,136),24:(1,1),25:(1,2),26:(1,4),27:(1,8),28:(1,8),29:(256,56),30:(1,2)}

def main(p, known=None):
    f = open(p, 'rb'); size = os.fstat(f.fileno()).st_size
    rd = lambda n: f.read(n)
    u = lambda fmt: struct.unpack(fmt, rd(struct.calcsize(fmt)))[0]
    if rd(4) != b'GGUF': print("not GGUF"); return 2
    ver = u('<I'); nt = u('<Q'); nkv = u('<Q')
    def rstr(): return rd(u('<Q')).decode('utf-8', 'replace')
    def rval(t):
        if t == 8: return rstr()
        if t == 9:
            et = u('<I'); n = u('<Q')
            if et in SZ: f.seek(n*SZ[et], 1); return f"<array {n} x t{et}>"
            return [rval(et) for _ in range(n)] if n < 10**7 else f"<array {n}>"
        return u(FMT[t])
    kv = {}
    for _ in range(nkv):
        k = rstr(); t = u('<I'); kv[k] = rval(t)
    align = kv.get('general.alignment', 32)
    end_data = 0; unknown = set(); tens = []
    for _ in range(nt):
        name = rstr(); nd = u('<I'); dims = [u('<Q') for _ in range(nd)]
        gt = u('<I'); off = u('<Q'); tens.append((name, dims, gt, off))
    pos = f.tell(); data_start = (pos + align - 1)//align*align
    for name, dims, gt, off in tens:
        if gt not in GT: unknown.add(gt); continue
        bs, ts = GT[gt]; n = 1
        for d in dims: n *= d
        end_data = max(end_data, off + n//bs*ts)
    findings = []
    tmpl = kv.get('tokenizer.chat_template')
    print(f"file={p}\nsize={size} version={ver} tensors={nt} kv={nkv} arch={kv.get('general.architecture')} name={kv.get('general.name')}")
    if unknown: print(f"note: unknown ggml types {sorted(unknown)} (trailing-byte check skipped)")
    else:
        expect = data_start + end_data; extra = size - expect
        print(f"expected_end={expect} trailing_bytes={extra}")
        if extra > align: findings.append(f"{extra} bytes after the last tensor")
    if tmpl:
        h = hashlib.sha256(tmpl.encode()).hexdigest()
        print(f"chat_template: len={len(tmpl)} sha256={h}")
        m = sorted({x.lower() for x in SUS.findall(tmpl)})
        if m: findings.append(f"template matches {m}")
        if known and h != known: findings.append("template differs from the known-good hash")
    else: print("chat_template: none")
    for k in kv:
        if k.startswith('tokenizer.chat_template.') or k.startswith('tokenizer.ggml.add_') : pass
    print("FINDINGS:" if findings else "no findings"); [print(" -", x) for x in findings]
    return 1 if findings else 0

if __name__ == '__main__': sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
```
