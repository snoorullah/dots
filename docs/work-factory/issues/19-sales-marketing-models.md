# Which small models can run sales and marketing pipelines?

Type: research
Status: resolved
Blocked by: none

## Question

Personal research (local task). Which small open models, run locally (RTX 4090 24 GB) or cheaply on rented GPUs, and which fine-tunes, are credible for sales and marketing pipelines: web/lead scraping extraction (HTML or text to structured fields), contact and company enrichment (normalising names, titles, domains, firmographics, dedup and entity matching), lead scoring and classification against an ICP, and cold-email drafting and personalisation. Cost per 1k leads locally vs on rented GPUs (current prices from primary sources). Licences that allow commercial use. Compliance constraints that bear on model choice (scraping terms, GDPR/CAN-SPAM for outreach). Output: a shortlist the model bench can test on real sales tasks, with exact repos, files, quants, sizes and sha256 where published.

## Answer

- **Extraction:** `numind/NuExtract3-GGUF` Q4_K_M (2.78 GB, Apache) plus llama.cpp `json_schema`; controls Qwen3.5-4B/9B, gemma-4-12b, Ministral-3-8B. Its vendor benchmark is documents, not HTML; no independent HTML-to-JSON number exists.
- **Non-commercial, excluded:** Schematron (LICENSE file is CC-BY-NC-SA despite the Llama tag), ReaderLM-v2, NuExtract-2.0-4B, every Jina model, Jellyfish.
- **Enrichment/matching:** deterministic first (`rapidfuzz`, `Splink`, `tldextract`, `cleanco`, `phonenumbers`), then permissive embeddings (Qwen3-Embedding-0.6B, bge-m3, embeddinggemma-2); an LLM only for leftovers.
- **Scoring and email:** no credible public fine-tune for either (best found: 8 training emails, marked private). Use rules + embedding classifier + enum-grammar LLM; email from Qwen3.6-27B / gemma-4-26B-A4B with deterministic fact-grounding checks.
- **Cost per 1k leads (derived, assumptions stated):** page extraction ~$0.05 local electricity, $0.35 Vast 4090, $0.66 RunPod 4090, $1.04 Haiku 5.5, $20.80 Sonnet 5.5. Thinking mode would multiply local cost; run non-thinking.
- **Compliance:** CAN-SPAM covers B2B; GDPR Art 14/21 and India DPDP (consent-led) shape the design; do not scrape LinkedIn.

Findings: research/19-sales-marketing-models.md
