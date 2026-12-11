# Small models for sales and marketing pipelines (ticket 19)

Date: 2026-12-08. Read-only; nothing downloaded, pulled or installed.
Tags: **[M]** measured by me just now (HF API, GitHub API, Vast API, raw page HTML), **[S]** sourced (URL), **[V]** vendor or uploader number, **[D]** derived by arithmetic from sourced numbers, **[A]** my assumption (stated), **[U]** unverified.

---

## TL;DR

1. **Extraction:** `numind/NuExtract3-GGUF` Q4_K_M (2.78 GB, Apache) is the best-fit specialist. Pair it with llama.cpp `json_schema`.
   Its vendor benchmark is on documents and images, not scraped HTML. **No independent HTML-to-JSON number exists** [U].
2. **Three popular scraping models are non-commercial:** Schematron (its `LICENSE` file is CC-BY-NC-SA, despite the Llama tag), ReaderLM-v2, and NuExtract-2.0-4B. Every Jina model is CC-BY-NC.
3. **Enrichment and matching:** deterministic first (`rapidfuzz`, `Splink`, `phonenumbers`, `tldextract`, `cleanco`). Embeddings second (`Qwen3-Embedding-0.6B`, `bge-m3`, `embeddinggemma-2`, all permissive). An LLM only for the leftovers.
4. **Lead scoring:** no credible public fine-tune exists. Use rules, plus a small classifier on embeddings, plus a 4B-9B LLM with an enum grammar for the grey zone.
5. **Cold email:** no credible public sales-copy fine-tune. The one I found was trained on 8 emails and is marked private. Best bets are general models: Qwen3.6-27B, gemma-4-26B-A4B, gemma-4-12b.
6. **Cost per 1,000 leads [D, A]:** page extraction is about `$0.05` on the 4090 (electricity only), `$0.35` on Vast, `$0.66` on RunPod. Claude Haiku 5.5 is `$1.04`, Sonnet 5.5 is `$20.80`.
7. **Inference is not the cost.** The data source, the scraping, and compliance are.

> The bench decides. No tok/s was measured on this machine; every cost row is a formula to be re-run with bench numbers.

---

## SHORTLIST for the model bench

Sizes are decimal GB from the HF API [M]. sha256 is the LFS oid published by HF [M]. "ctl" = control to run beside the candidate.

### Job 1. Extraction from scraped pages (text or HTML to JSON)

| # | repo | file | quant | size | sha256 | licence | why |
|---|---|---|---|---|---|---|---|
| 1 | `numind/NuExtract3-GGUF` | `NuExtract3-Q4_K_M.gguf` | Q4_K_M | 2.78 | `7ee3c0ee9e5699a4391624ae758487f583f73b3242aa4e73dc2bb33e508d703e` | Apache-2.0 | Template in, JSON out. Built on Qwen3.5-4B. Vendor: 0.651 vs gemma-4-E4B 0.538 on NuMind's document set [V] |
| 1b | same | `NuExtract3-Q8_0.gguf` | Q8_0 | 4.61 | `e01f77b8c5acf716cffc94bc5caae6e139a179e07c8e829bf0f571a10fe13c95` | Apache-2.0 | Quant control for #1 |
| 2 | `unsloth/Qwen3.5-4B-GGUF` | `Qwen3.5-4B-Q4_K_M.gguf` | Q4_K_M | 2.74 | `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4` | Apache-2.0 | General twin of #1. Run with thinking off + `json_schema` |
| 3 | `unsloth/Qwen3.5-9B-GGUF` | `Qwen3.5-9B-Q4_K_M.gguf` | Q4_K_M | 5.68 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` | Apache-2.0 | Size step up. Checks whether 4B is enough |
| 4 | `unsloth/gemma-4-12b-it-GGUF` | `gemma-4-12b-it-Q4_K_M.gguf` | Q4_K_M | 7.12 | `0a270ec9fe6b34f4a0d33992b6135117b484ebc4766ab76b51d4ae8c457e4c42` | Apache-2.0 | Second vendor family, for diversity |
| 5 | `mistralai/Ministral-3-8B-Instruct-2512-GGUF` | `Ministral-3-8B-Instruct-2512-Q4_K_M.gguf` | Q4_K_M | 5.20 | `33e7a72cf5e6e2cfc2f2847075acc013d68bba023e35310cef86b5cf8fdca761` | Apache-2.0 | Third vendor family, official GGUF |
| 6 | `numind/NuExtract-2.0-8B-GGUF` | `NuExtract-2.0-8B-Q4_K_M.gguf` | Q4_K_M | 4.68 | `c6dbbf754e4896b428c3448b46e995dd4e47b19cbb7919825d73a9c4122748db` | MIT (card table) | Older generation, Qwen2.5-VL-7B base. Control for "did v3 improve?" |
| 7 | `numind/NuExtract-2.0-2B-GGUF` | `NuExtract-2.0-2B-Q4_K_M.gguf` | Q4_K_M | 0.99 | `4725ac4d8437b8657005de6c5fb2de8dea186e654e9331a092f1c1146bc9582e` | MIT (card table) | Floor test: how small can it go? The card says the 2B is the commercial-safe small one |
| 8 | `osmosis-ai/Osmosis-Structure-0.6B` | `jsonsft-0.6b.Q4_K_M.gguf` | Q4_K_M | 0.40 | `97dca22c1b92665f96fe020567f2e8646ebfb749ebc04b8e39602791e760ba51` | Apache-2.0 | Optional. A 0.6B "formatter" trained under structured output. Card only shows math benchmarks, so low priority [V] |

Deterministic baseline for Job 1 (must be in the bench, not a model):

| tool | licence [M, GitHub API] | use |
|---|---|---|
| `adbar/trafilatura` | Apache-2.0 | HTML to clean text / main content |
| `scrapinghub/extruct` | BSD-3-Clause | JSON-LD, microdata, OpenGraph: free structured company data |
| `daviddrysdale/python-phonenumbers` | Apache-2.0 | phone parse and validate |
| `JoshData/python-email-validator` | Unlicense | email syntax and domain check |
| regex over `mailto:` / `tel:` | n/a | contact links, no model needed |

### Job 2. Enrichment and entity matching

| # | repo | file | quant | size | sha256 | licence | why |
|---|---|---|---|---|---|---|---|
| 1 | `Qwen/Qwen3-Embedding-0.6B-GGUF` | `Qwen3-Embedding-0.6B-Q8_0.gguf` | Q8_0 | 0.64 | `06507c7b42688469c4e7298b0a1e16deff06caf291cf0a5b278c308249c3e439` | Apache-2.0 | 1024-d, instruction-aware, 32K context, 100+ languages [S] |
| 2 | `ggml-org/embeddinggemma-2-GGUF` | `embeddinggemma-2-Q8_0.gguf` | Q8_0 | 0.31 | `2188ac1deca4b77dffefd603c2776a9d76d9d74ec01841392982ebb840b09135` | Apache-2.0 | 768-d, MRL to 128, 8K context, MTEB multilingual v2 mean 61.36 [V]. Card is multimodal; the text file is what we need |
| 3 | `ggml-org/bge-m3-Q8_0-GGUF` | `bge-m3-q8_0.gguf` | Q8_0 | 0.63 | `aa473d51f451a22f0fcf39ba3330c14bed38a385712b1113440f69df4047a173` | MIT | Long-standing multilingual baseline |
| 4 | `nomic-ai/nomic-embed-text-v2-moe-GGUF` | `nomic-embed-text-v2-moe.Q8_0.gguf` | Q8_0 | 0.51 | `06e7a7e594a26985523c18383aba4aad39fe6e14f08ffc6ab5b554e1ccdc3cff` | Apache-2.0 | Fourth family; MoE, small |
| 5 | LLM for the leftovers | same files as Job 1 #2 and #3 | Q4_K_M | 2.74 / 5.68 | see Job 1 | Apache-2.0 | Title normalisation, firmographic labels, with an enum grammar |

Deterministic baseline (beats any model on exact-key tasks):

| tool | licence [M] | use |
|---|---|---|
| `rapidfuzz/RapidFuzz` | MIT | name and domain fuzzy match |
| `moj-analytical-services/splink` | MIT | probabilistic record linkage, explainable weights |
| `dedupeio/dedupe` | MIT | active-learning dedup (last push 2025-07) |
| `john-kurkowski/tldextract` | BSD-3-Clause | domain from URL, public suffix list |
| `psolin/cleanco` | MIT | strip "Inc/GmbH/Ltd" from company names |
| `datamade/probablepeople` | MIT | person vs company name parse (last push 2025-05) |
| `openvenues/libpostal` | MIT | address normalisation |
| `derek73/python-nameparser` | NOASSERTION in API | person name parts. Read its LICENSE before use [U] |

### Job 3. Lead scoring and ICP classification

| # | candidate | file / form | size | licence | why |
|---|---|---|---|---|---|
| 1 | Rules + gradient boosting or logistic regression on features | scikit-learn style, no model file | KB | n/a | Explainable and auditable. Needs labelled outcomes |
| 2 | Job 2 embeddings + logistic regression | Qwen3-Embedding-0.6B Q8_0 (sha in Job 2) | 0.64 GB | Apache-2.0 | Few-shot ICP classifier with no generation at all |
| 3 | `unsloth/Qwen3.5-4B-GGUF` Q4_K_M with enum grammar | sha in Job 1 #2 | 2.74 GB | Apache-2.0 | Grey-zone labels. Output is one of N strings, so JSON validity cannot fail |
| 4 | `unsloth/Qwen3.5-9B-GGUF` Q4_K_M with enum grammar | sha in Job 1 #3 | 5.68 GB | Apache-2.0 | Size control for #3 |

No public fine-tune qualifies [M]. Found and rejected: `thaidv96/lead-reliability-scoring` (mBERT, 2022, no data described), `ranjith0909/qwen3_5-9b-oppora-leadscoring-merged` (empty card, no eval).

### Job 4. Cold-email drafting and personalisation

| # | repo | file | quant | size | sha256 | licence | why |
|---|---|---|---|---|---|---|---|
| 1 | `unsloth/Qwen3.6-27B-GGUF` | `Qwen3.6-27B-Q4_K_M.gguf` | Q4_K_M | 16.82 | `5ed60d0af4650a854b1755bd392f9aef4872643dc25a254bc68043fa638392a0` | Apache-2.0 | Largest that fits 24 GB with room for context. Same file as ticket 18 twin |
| 2 | `unsloth/gemma-4-26B-A4B-it-GGUF` | `gemma-4-26B-A4B-it-UD-Q4_K_M.gguf` | UD-Q4_K_M | 16.95 | `f2c28b3dc4776931ac6f879e11f203dec637ea0f14267a86ec8f6165f63f293f` | Apache-2.0 | MoE, 4B active: faster than #1 per token |
| 3 | `unsloth/gemma-4-12b-it-GGUF` | `gemma-4-12b-it-Q4_K_M.gguf` | Q4_K_M | 7.12 | `0a270ec9fe6b34f4a0d33992b6135117b484ebc4766ab76b51d4ae8c457e4c42` | Apache-2.0 | Mid-size, leaves VRAM for parallel slots |
| 4 | `mistralai/Ministral-3-14B-Instruct-2512-GGUF` | `Ministral-3-14B-Instruct-2512-Q4_K_M.gguf` | Q4_K_M | 8.24 | `824e0f3373e69b84f2cae46fdcb9bd1ebc6ab3bfc7acc125d818b7b8178cc613` | Apache-2.0 | Different family and writing style |
| 5 | `unsloth/Qwen3.5-9B-GGUF` | `Qwen3.5-9B-Q4_K_M.gguf` | Q4_K_M | 5.68 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` | Apache-2.0 | Small floor: does a 9B pass the deterministic checks? |

Frontier control (not a local file): Claude Haiku 5.5 and Sonnet 5.5, prices in the COST table.

### Excluded (with reason)

| repo | licence | reason |
|---|---|---|
| `inference-net/Schematron-3B`, `-8B` (and every GGUF of them) | `LICENSE` file: CC-BY-NC-SA-4.0 [M]. HF metadata says `llama3.2` for 3B and nothing for 8B | The built-for-scraping model, but non-commercial by its own LICENSE file. Vendor: 4.64 (8B) and 4.41 (3B) LLM-judge score vs GPT-4.1 4.74 [V] |
| `jinaai/ReaderLM-v2` and `reader-lm-*` | CC-BY-NC-4.0 [M] | HTML to markdown/JSON, 1.5B. Vendor: HTML-to-JSON F1 0.81 [V]. Non-commercial |
| `numind/NuExtract-2.0-4B` | Qwen Research License (card table) [S]; HF tag says MIT | The tag and the card contradict. The card names the 4B's base (Qwen2.5-VL-3B) as non-commercial. Treat as excluded |
| all `jinaai/jina-embeddings-v5-*`, `jina-reranker-*`, `jina-colbert-v2` | CC-BY-NC-4.0 [M] | Non-commercial |
| `NECOUDBFM/Jellyfish-7B/8B/13B` | CC-BY-NC-SA-4.0 [S] | Data-preprocessing LLM (entity matching, imputation); non-commercial |
| `onethreedlee/qwen3.5-4b-coldemail-pilot` | Apache-2.0 | Trained on 8 private emails; card says dev loss rose and only 1 of 4 outputs was sendable; "intended to remain private" [V] |
| `potbelly/email_sales_mistral` | Apache-2.0 | Empty card, 2024, no data or eval |

---

## COST per 1,000 leads

### Assumptions (all [A]; replace with bench-measured token counts)

| job | input tokens | output tokens | shape |
|---|---|---|---|
| A. extract one page | 6,000 | 400 | cleaned text of one contact or about page |
| B. normalise one record | 300 | 60 | title, company, domain |
| C. ICP score | 800 | 50 | enum answer plus short reason |
| D. cold email | 1,200 | 150 | facts block plus instruction |

| input | value | tag |
|---|---|---|
| Speed anchor | RTX 4090, Llama-2 7B Q4_0 (3.56 GiB file), llama.cpp build `2241453`: pp512 `11,992.70` t/s, tg128 `186.21` t/s (no FA); with FA `14,770.63` / `188.96` | [S] https://github.com/ggml-org/llama.cpp/discussions/15013 |
| 4B Q4 | pp 12,000, tg 186 (the 7B numbers as a floor; a 4B is not slower) | [D] |
| 9-12B Q4 | pp 6,000, tg 93 (decode scaled by file size: 186 x 3.56 / 7.12) | [D] |
| 27B dense Q4 | pp 3,000, tg 39 (186 x 3.56 / 16.8) | [D] |
| Power | 450 W whole card, `$0.15`/kWh | [A] (450 W is the 4090 board power as I recall it; I could not fetch the NVIDIA page) [U] |
| GPU utilisation | 100%, one request at a time, thinking off | [A] |
| API tokens | x1.3 for the newer Claude tokenizer, per the pricing page note | [S] |

Time per lead = input / pp + output / tg. The 27B figure matches ticket 01's doubt that 120 tok/s is too high for a dense 27B.

### Rental prices (GPU-hour)

| provider | GPU | price | date | source |
|---|---|---|---|---|
| RunPod secure | RTX 4090 24 GB | `$0.89`/h | 2026-12-08 | https://www.runpod.io/pricing [M, raw HTML] |
| RunPod secure | RTX A5000 24 GB | `$0.27`/h | 2026-12-08 | same [M] |
| RunPod serverless | 4090 "PRO" | `$1.34`/h | 2026-12-08 | same [M] |
| RunPod community | RTX 4090 | `$0.34`/h appeared only in a fetch summary, not in the raw HTML | | [U] |
| Vast.ai on-demand, verified, 1 GPU | RTX 4090 | min `$0.331`, median `$0.482` (61 offers) | 2026-12-07 23:21 UTC | https://console.vast.ai/api/v0/bundles/ [M] |
| Vast.ai interruptible (bid min) | RTX 4090 | min `$0.187`, median `$0.344` (52 offers) | same | same [M] |
| Vast.ai on-demand | RTX 3090 / RTX 5090 / L40S | median `$0.234` / `$0.777` / `$0.773` | same | same [M] |
| Vast.ai on-demand | A100 SXM4 / H100 SXM | median `$0.869` / `$3.154` | same | same [M] |
| Lambda | HGX A100 80 GB / H100 / B200, per GPU | `$3.19` / `$4.59` / `$7.69` | 2026-12-08 | https://lambda.com/pricing [M]. Sold as 8-GPU systems: wrong shape for this work |

### Claude API (per million tokens)

| model | input | output | batch (-50%) | source |
|---|---|---|---|---|
| Claude Haiku 5.5 | `$0.10` (prompts up to 100K) | `$0.50` | `$0.05` / `$0.25` | https://platform.claude.com/docs/en/about-claude/pricing [M, 2026-12-08] |
| Claude Sonnet 5.5 | `$2` | `$10` | `$1` / `$5` | same [M] |

### Result [D, A]: dollars per 1,000 leads

Rented columns use the Vast median on-demand 4090 (`$0.482`/h) and RunPod secure 4090 (`$0.89`/h). "Local" is electricity only: no hardware depreciation.

| job | model class | s/lead | GPU-h per 1k | local 4090 | Vast 4090 | RunPod 4090 | Haiku 5.5 | Sonnet 5.5 |
|---|---|---|---|---|---|---|---|---|
| A extract | 4B | 2.65 | 0.74 | `$0.05` | `$0.35` | `$0.66` | `$1.04` | `$20.80` |
| A extract | 9-12B | 5.30 | 1.47 | `$0.10` | `$0.71` | `$1.31` | | |
| A extract | 27B | 12.26 | 3.40 | `$0.23` | `$1.64` | `$3.03` | | |
| B normalise | 4B | 0.35 | 0.10 | `$0.007` | `$0.05` | `$0.09` | `$0.08` | `$1.56` |
| B normalise | 9-12B | 0.70 | 0.19 | `$0.013` | `$0.09` | `$0.17` | | |
| C ICP score | 4B | 0.34 | 0.09 | `$0.006` | `$0.04` | `$0.08` | `$0.14` | `$2.73` |
| C ICP score | 9-12B | 0.67 | 0.19 | `$0.013` | `$0.09` | `$0.17` | | |
| D email | 9-12B | 1.81 | 0.50 | `$0.034` | `$0.24` | `$0.45` | `$0.25` | `$5.07` |
| D email | 27B | 4.25 | 1.18 | `$0.080` | `$0.57` | `$1.05` | | |

How to read it:

1. **Local beats rented by about 7-13x** on electricity alone, before the card's purchase cost.
2. **Haiku 5.5 is the honest competitor** to a local 4B-9B at `$0.08-$1.04` per 1,000 leads, with no GPU to run. Its batch price halves that.
3. **Sonnet 5.5 is 20x Haiku** for page extraction. Use it only where the bench shows Haiku and local both fail.
4. **Thinking mode changes everything.** NuMind's table shows Qwen3.5-4B averaging 27,177 thinking tokens and Qwen3.5-9B 22,409 on its set [V]. At those lengths the 4B extract row is about 150 s per lead. Run non-thinking.
5. **Batching** (vLLM, llama.cpp parallel slots) raises tokens per GPU-hour a lot. Not modelled here. The bench should record it.

---

## EVIDENCE

### 1. Extraction

| Claim | Source | Tag |
|---|---|---|
| NuExtract3 is a 4B vision-language model: input (text/images) + JSON template + optional instructions gives JSON. Base `Qwen/Qwen3.5-4B`, Apache-2.0, updated 2026-08-20 | https://huggingface.co/numind/NuExtract3 and `/raw/main/README.md` of `numind/NuExtract3-GGUF` | [M] |
| Its benchmark: about 600 documents (invoices, posters, floor plans), vLLM, temperature 0.25. NuExtract3.4_4B-RL 0.651; gemma-4-E4B-it 0.538; Qwen3.5-9B 0.479; Qwen3.5-4B 0.417. Failed outputs (not JSON-parsable): 27 vs 170-229 for Qwen3.5. NuMind promises to open-source the benchmark | https://huggingface.co/numind/NuExtract3-GGUF | [V] |
| The documents are images and forms, not scraped web pages. No HTML-to-JSON number for NuExtract3 exists | same card | [M] |
| Recommended sampling: non-thinking temperature 0.2; thinking 0.6. Ollama's default of 0.7 is unsuited to extraction | https://huggingface.co/numind/NuExtract3 and https://huggingface.co/numind/NuExtract-2.0-4B | [S] |
| Schematron: HTML plus JSON schema in, JSON out; 3B and 8B; 128K context; LLM-judge (Gemini 2.5 Pro) 4.64 / 4.41 vs GPT-4.1 4.74. Its own repo `LICENSE` is CC-BY-NC-SA-4.0 for both sizes | https://huggingface.co/inference-net/Schematron-8B (card + `LICENSE`) | [V] numbers, [M] licence |
| ReaderLM-v2: 1.5B, HTML to markdown or JSON, 512K tokens; HTML-to-JSON F1 0.81, pass-rate 0.98; licence cc-by-nc-4.0 | https://huggingface.co/jinaai/ReaderLM-v2 | [V] numbers, [M] licence |
| NuExtract-2.0 table: 2B (Qwen2-VL base) MIT, 4B (Qwen2.5-VL-3B base) Qwen Research License, 8B (Qwen2.5-VL-7B base) MIT. The 2B exists because the 3B base is non-commercial. HF tags on the GGUF repos say MIT for all three | https://huggingface.co/numind/NuExtract-2.0-4B | [S] card, [M] tags |
| **Constrained decoding (llama.cpp):** `json_schema` request field, or `response_format` on `/chat/completions`; GBNF grammars via `--grammar`. The schema is not shown to the model, so describe it in the prompt | https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md and `tools/server/README.md` | [M] |
| llama.cpp schema limits: `string` formats lack `uri` and `email`; `patternProperties`, `uniqueItems`, `not`, `if/then/else` unsupported; patterns must start `^` and end `$`; nested `$ref` broken; unsupported features are skipped silently | same grammars README | [M] |
| Ollama takes a JSON schema in `format` | https://github.com/ollama/ollama/blob/main/docs/api.md | [M] |
| Outlines Apache-2.0, XGrammar Apache-2.0, llguidance MIT | GitHub API | [M] |
| JSONSchemaBench compares Guidance, Outlines, llama.cpp, XGrammar, OpenAI, Gemini on 10K real schemas for efficiency, coverage and quality | https://arxiv.org/abs/2501.10868 | [S] abstract |
| Strict format constraints can degrade reasoning tasks | https://arxiv.org/abs/2408.02442 | [S] abstract |

Reading: a grammar makes the JSON syntactically valid every time. It does not make the values right. The bench still needs per-field checks: email regex, phone parse, domain resolves, value appears verbatim in the page.

### 2. Enrichment and entity matching

| Claim | Source | Tag |
|---|---|---|
| AnyMatch: a small LM fine-tuned for zero-shot entity matching; second-best F1 overall, within 4.4% of GPT-4 MatchGPT; 3,899x lower inference cost per 1,000 tokens. Nine datasets, 13 baselines. The repo `Jantory/anymatch` has no licence and no released weights that I could find | https://arxiv.org/abs/2409.04073 ; GitHub API | [S] abstract, [U] weights |
| Peeters, Steiner, Bizer: the best LLMs need no or few examples to match PLMs fine-tuned on thousands; LLM matchers generalise better to unseen entities | https://arxiv.org/abs/2310.11244 | [S] abstract |
| Jellyfish 7B/8B/13B: instruction-tuned for data preprocessing; CC-BY-NC-SA-4.0 | https://arxiv.org/abs/2312.01678 ; HF API | [S], [M] |
| Ditto (matching with pretrained LMs) is Apache-2.0, last push 2024-04 | GitHub API `megagonlabs/ditto` | [M] |
| Qwen3-Embedding-0.6B: 0.6B, 32K, 1024-d, MRL 32-1024, 100+ languages | https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF | [S] |
| embeddinggemma-2: 740M total with 270M text backbone, 8,192 tokens, 768-d, MRL 128/256/512, Apache-2.0; MTEB multilingual v2 mean 61.36 | https://huggingface.co/google/embeddinggemma-2 | [V] |

Where a deterministic method wins (design rule, not a measured claim):

| Task | Use | Why no model |
|---|---|---|
| Domain from URL or email | `tldextract` | Public-suffix list is exact |
| Company legal suffix | `cleanco` | Rule table |
| Phone and email validity | `phonenumbers`, `email-validator`, MX lookup | Standards-based |
| Same-company dedup with a shared domain | key on registered domain | Exact |
| Fuzzy names with no shared key | `rapidfuzz` + `Splink`, embeddings for the tail | Auditable weights |
| Title to seniority and function | keyword table first, LLM for misses | Cheap, and the table is the audit trail |

**No benchmark found that measures any of these on sales data** [U]. The bench has to build a labelled set.

### 3. Lead scoring

No peer-reviewed or vendor-neutral benchmark for ICP classification with small LLMs was found [U]. The bench needs the user's own labelled outcomes. Constrained enum output removes format failures; calibration still has to be measured.

### 4. Cold email

| Claim | Source | Tag |
|---|---|---|
| The only sales-email fine-tune with a real card used 8 emails, rank-16 LoRA on Qwen3.5-4B, 3 epochs; dev loss rose 1.7347 to 1.8492; 1 of 4 adapted outputs was sendable unchanged; "Do not use for automatic sending" | https://huggingface.co/onethreedlee/qwen3.5-4b-coldemail-pilot | [V] |
| No independent benchmark of small-model sales copy was found | searches on HF and arXiv 2026-12-08 | [U] |

**The honest gap versus a frontier model:** unmeasured. Small models tend to invent a shared experience or a fact about the recipient (the pilot card says so for its own model). The bench can score that deterministically:

1. every named fact in the email must appear in the supplied facts block;
2. length under N words, one question, no banned phrases;
3. no claim of a prior meeting or relationship;
4. required opt-out and sender-address lines present (CAN-SPAM, below).

A human or judge model only ranks what passes those four.

### 5. Licences

| Licence | Models |
|---|---|
| Commercial OK (Apache-2.0) | NuExtract3, Qwen3.5-4B/9B, Qwen3.6-27B, gemma-4 (card links the Gemma 4 licence as Apache 2.0), Ministral-3, Qwen3-Embedding, embeddinggemma-2, nomic-embed v2, Osmosis-Structure |
| Commercial OK (MIT) | NuExtract-2.0-2B/8B (card), bge-m3 |
| **Non-commercial** | Schematron (CC-BY-NC-SA file), ReaderLM-v2, all Jina embedding/reranker models, Jellyfish, NuExtract-2.0-4B (Qwen Research), xLAM (ticket 18) |
| Ambiguous: read the file | Anything where HF tag and `LICENSE` disagree (Schematron). Re-check each repo's `LICENSE` at the pinned commit before the bench result becomes a decision |

Sources: HF API `license:` tags and repo `LICENSE` files [M], model cards [S].

### 6. Compliance that bears on design

| Topic | Fact | Source | Design consequence |
|---|---|---|---|
| robots.txt | "not a form of access authorization" (RFC 9309 s1.3); crawlers are "requested to honor" the rules | https://www.rfc-editor.org/rfc/rfc9309.html | Obey it anyway; log the fetch decision per URL |
| Site terms | LinkedIn User Agreement s8.2 forbids using "software, devices, scripts, robots ... to scrape or copy the Services, including profiles", and bots to "add or download contacts" | https://www.linkedin.com/legal/user-agreement | Do not scrape LinkedIn; use a licensed API or data vendor |
| US scraping law | hiQ v. LinkedIn (9th Cir., 2022-04-18): scraping public profiles did not violate the CFAA "without authorization". That ruling is about the CFAA, not contract | https://law.justia.com/cases/federal/appellate-courts/ca9/17-16783/17-16783-2022-04-18.html (via search results) | Public pages are lower CFAA risk; ToS and contract risk remain [U on the later outcome] |
| CAN-SPAM | B2B email is covered ("The law makes no exception for business-to-business email"). Seven rules: no false headers, no deceptive subjects, identify as an ad, physical address, opt-out method, honour opt-outs, honour them within 10 business days. Penalty up to `$53,088` per email | https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business | Every drafted email carries address and opt-out; keep a suppression list |
| GDPR | Art 6(1)(f) legitimate interest; recital 47: direct marketing "may be regarded as carried out for a legitimate interest". Art 14: data not collected from the person needs an information notice, at the latest within one month (14(3)). Art 21: right to object to direct marketing at any time and free of charge | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679 (via fetch summary) | Store source URL and collection date per record. Build the notice and objection path before sending. Suppress on objection |
| ePrivacy / PECR (EU, UK) | Rules on unsolicited email to businesses differ by country | not fetched | [U] Check per target country before EU or UK outreach |
| India DPDP Act 2023 | Applies to digital personal data processed in India, and abroad when offering goods or services to people in India (s3(a),(b)). Does not apply to personal data the person made public, or data public under a legal duty (s3(c)(ii)). Lawful grounds are consent or "certain legitimate uses" (s4, s7); s7 has no general marketing ground. Penalty schedule runs up to `Rs 250 crore` | https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf [M, read locally with `pdftotext`] | Treat consent as the ground for Indian recipients. Self-published data is outside the Act |
| DPDP Rules 2025 | Notified 2025-11-14. Rules 1, 2 and 17-21 in force on publication; Rule 4 after one year; Rules 3, 5-16, 22, 23 after 18 months (about mid-May 2027) | search results: yourstory, legal500, mondaq [secondary]; the PIB PDF is image-only and could not be read | [U] Confirm dates in the Gazette text |
| Model-side | Extraction pipelines see personal data. Keep them local: a local model sends nothing to a third party | design | Local 4090 or a rented box you control; an API call is a transfer |

---

## Method notes and gaps

1. No file was downloaded. sha256 values are the LFS oids HF publishes [M]. Pin the repo commit with each.
2. The Qwen3.5 / Qwen3.6 / gemma-4 sha values match ticket 18 where the same file appears.
3. `NuExtract3` GGUF files are multimodal; the text path needs only the main GGUF. The `mmproj-NuExtract3-BF16.gguf` (0.68 GB, `9a506ce43544691f4f56f1533768f43e1887ef69b8cd74b2e7a46c4d9a155a01`) is for images.
4. Not covered because no source was reached: a US or EU view of CASL/PECR, Google and Yahoo bulk-sender rules, email deliverability. Out of scope for model choice.
5. Biggest gap: **no public number for HTML-to-contact-JSON on real company pages.** Build the bench set from 200 saved pages with hand-labelled fields; score exact match per field.
