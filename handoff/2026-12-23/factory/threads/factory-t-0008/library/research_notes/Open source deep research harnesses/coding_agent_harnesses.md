# Coding-agent deep-research harnesses (competitors of jordan-gibbs/hyperresearch)

All facts observed 2026-12-22 (GitHub API, raw files, official docs) unless another date is shown. "Push" = `pushed_at`. Nothing was cloned, installed or run; "code shows" means the file was read (often only a head or grep extract), not executed. Star counts are as the GitHub API returned them; some (60k+) are very large and were not independently checked for authenticity.

## 1. Which skill packs, plugins, MCP servers or agent extensions do deep research, and under what licence?

### Takeaway
The closest open-licensed competitors with verification *in code* are `juanhuttemann/deep-research` (drsh: MIT, own binary + Agent Skill, OpenRouter/Ollama native), `fivetaku/insane-research` (MIT), `zoharbabin/web-researcher-mcp` (MIT, verification toolkit, not a pipeline) and, for academic work, ARIS (MIT). The most-starred academic pack (academic-research-skills) is CC BY-NC 4.0, so it is not open source.

### Cited Findings

Licence, maintenance (LICENSE file read unless noted):

| Project | Stars | Last push | Licence | Shape / hosts |
|---|---|---|---|---|
| [jordan-gibbs/hyperresearch](https://github.com/jordan-gibbs/hyperresearch) (baseline) | 5443 | 12-08 | MIT | skills + CLI; Claude Code, Codex |
| [juanhuttemann/deep-research](https://github.com/juanhuttemann/deep-research) | 8 | 12-22 | MIT | Go binary `drsh` + Agent Skill + Claude plugin |
| [Lincoln504/pi-research](https://github.com/Lincoln504/pi-research) | 66 | 12-12 | MIT | pi extension; also CLI/skill for Claude Code, Codex |
| [fivetaku/insane-research](https://github.com/fivetaku/insane-research) | 304 | 12-04 | MIT | Claude Code plugin |
| [199-biotechnologies/claude-deep-research-skill](https://github.com/199-biotechnologies/claude-deep-research-skill) | 1244 | 04-11 | **no LICENSE file** (README says "MIT - modify as needed") | Claude Code skill |
| [Weizhena/Deep-Research-skills](https://github.com/Weizhena/Deep-Research-skills) | 2746 | 08-23 | MIT | Claude Code, OpenCode, Codex |
| [wanshuiyin/ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | 21194 | 12-21 | MIT | skills for Claude Code, Codex, Cursor, others; own CLI |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) (ARS) | 61486 | 12-22 | **CC BY-NC 4.0** | Claude Code plugin |
| [Imbad0202/academic-research-skills-codex](https://github.com/Imbad0202/academic-research-skills-codex) | 16023 | 12-22 | **CC BY-NC 4.0** | Codex |
| [timpara/opencode-academic-research](https://github.com/timpara/opencode-academic-research) | 105 | 08-30 | **CC BY-NC 4.0** | OpenCode port of ARS (v3.13.0, well behind upstream) |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61361 | 12-21 | MIT | Agent Skills collection (lit review, lookup among many) |
| [zoharbabin/web-researcher-mcp](https://github.com/zoharbabin/web-researcher-mcp) | 108 | 12-21 | MIT | MCP server, any MCP client |
| [hanxiao/dataroom](https://github.com/hanxiao/dataroom) | 195 | 06-20 | MIT | pi + self-hosted Qwen harness (Docker) |
| [mojomanyana/pi-scout-research](https://github.com/mojomanyana/pi-scout-research) | 0 | 12-17 | MIT | pi skill/extension |
| [nicobailon/pi-web-access](https://github.com/nicobailon/pi-web-access) | 1934 | 12-21 | MIT | pi web search/fetch (building block, not a research pipeline) |
| [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) | 6235 | 12-22 | MIT | academic assistant config with citation-verification skill |
| [yy/scholar-kit](https://github.com/yy/scholar-kit) | 41 | 12-07 | MIT | academic skills; authors call them early-stage |
| [serenakeyitan/citation-check-skill](https://github.com/serenakeyitan/citation-check-skill) | 284 | 01-26 | MIT | citation-check skill (code not read) |
| [WILLOSCAR/research-units-pipeline-skills](https://github.com/WILLOSCAR/research-units-pipeline-skills) | 521 | 10-05 | **no licence** | skill pipeline |
| [lingzhi227/agent-research-skills](https://github.com/lingzhi227/agent-research-skills) | 506 | 02-27 | **no licence** | Claude Code skills |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | 15381 | 10-11 | MIT | ML-research engineering skills (not web deep research; from description only) |

- Licence texts: [ARS LICENSE](https://github.com/Imbad0202/academic-research-skills/blob/main/LICENSE) reads "Creative Commons Attribution-NonCommercial 4.0"; [hyperresearch LICENSE](https://github.com/jordan-gibbs/hyperresearch/blob/main/LICENSE).
- Releases: ARS v3.24.7 (12-22) ([releases](https://github.com/Imbad0202/academic-research-skills/releases)); ARIS v0.4.28 (09-28) ([releases](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/releases)); drsh v0.66.0 (12-22) ([releases](https://github.com/juanhuttemann/deep-research/releases)); hyperresearch v0.13.3 (11-16), head commit 12-08 ([commits](https://github.com/jordan-gibbs/hyperresearch/commits/main)).
- drsh is young (repo created 2026-09-25) with 8 stars and 0 open issues ([API](https://github.com/juanhuttemann/deep-research)); npm shows 7298 monthly downloads for its pi package `@juanhuttemann/pi-deep-research` ([npm](https://www.npmjs.com/package/@juanhuttemann/pi-deep-research)).
- hyperresearch has 551 forks and 25 open issues/PRs ([API](https://github.com/jordan-gibbs/hyperresearch)).
- Smaller items seen in discovery, not inspected: [`@tavily/opencode-plugin`](https://www.npmjs.com/package/@tavily/opencode-plugin) (vendor plugin, needs Tavily), [`@bandonker/opencode-deep-research`](https://www.npmjs.com/package/@bandonker/opencode-deep-research), [`opencode-research-pipeline`](https://github.com/avkutuzov/opencode-research-pipeline) (MIT, 0 stars, created 12-04, per-role models), [mavam/webfox](https://github.com/mavam/webfox) (MIT, 94 stars, multi-provider web/research CLI).

### Inferences
- For "fully open source", exclude ARS and its ports (non-commercial clause) and the unlicensed repos.
- Ranking as direct competitors (pipeline + verification + open licence): drsh, insane-research, pi-research, ARIS (academic/ML), 199-biotech (licence unclear, stale since April), Weizhena (structured collection, little verification).

### Gaps
- `gemini-cli-extensions/deep-research` returned 404; no maintained open Gemini CLI research extension was confirmed.
- No Goose-specific deep-research recipe or extension with meaningful adoption was found (GitHub search only; Goose's recipe catalogue was not browsed). Goose can load the generic skills.
- Discovery used GitHub search, npm search and no awesome-lists; search was rate-limited, so low-star projects may be missing.

## 2. Do they work with local models (Ollama, vLLM) and OpenRouter, from the project or the host? Per-role model choice?

### Takeaway
drsh and pi-research have their own model config and reach OpenRouter/local servers directly; drsh defaults to OpenRouter free models. Markdown skill packs inherit this from the host, and many hardcode `opus`/`sonnet` or `gpt-*` names that must be edited.

### Cited Findings

| Project | OpenRouter | Ollama / vLLM | Source of support | Per-role models |
|---|---|---|---|---|
| drsh | yes, default | yes (llama.cpp, vLLM, LM Studio, Ollama) | project | per-phase reasoning effort; per-phase *model* not found |
| pi-research | yes | yes ("API key or local model") | project + pi | research model + separate coordinator model |
| hyperresearch | via host only | via host only | host | yes, per agent |
| ARIS | reviewer seat via project MCP | reviewer via any OpenAI-compatible base URL | project (reviewer), host (executor) | yes (reviewer backends) |
| ARS | cross-model verifier via OpenAI-compatible URL | same | project (verifier only), host otherwise | main + cross-model |
| Weizhena | via host | via host | host | agent file pins `openai/gpt-5.4` for OpenCode |
| web-researcher-mcp | n/a (no model needed for tools) | n/a | host | `research_panel` uses multiple configured LLMs |
| dataroom | no (not seen) | llama.cpp self-hosted | project | single model |
| pi-scout-research | via pi | via pi | host | follows pi's selected model; optional `fast` model |
| insane-research, 199-biotech | host only | host only | host (Claude Code) | not established |

- drsh: "Free by default. OpenRouter's free models and public SearXNG search"; `drsh setup model` lists OpenRouter, OpenAI, Anthropic "and some thirty" others plus local servers ([README](https://github.com/juanhuttemann/deep-research/blob/main/README.md), vendor claim). Local guide gives base URLs for llama.cpp, vLLM, LM Studio, Ollama and advises ≥32,000 tokens context ([local-models.md](https://github.com/juanhuttemann/deep-research/blob/main/docs/local-models.md)). Default `openrouter/free` is capped at 20 requests/min and 50/day (1000 after a threshold), and picks a random free model per request ([configuration.md](https://github.com/juanhuttemann/deep-research/blob/main/docs/configuration.md)). Per-phase `DEEP_RESEARCH_REASONING_EFFORT_<PHASE>` ([same](https://github.com/juanhuttemann/deep-research/blob/main/docs/configuration.md)).
- pi-research: `PI_RESEARCH_MODEL=provider/model-id` (example `openrouter/anthropic/claude-sonnet-4-6`), `PI_RESEARCH_COORDINATOR_MODEL`; standalone CLI/skill requires explicit model ([CONFIGURATION.md](https://github.com/Lincoln504/pi-research/blob/main/docs/CONFIGURATION.md)). Needs "An LLM with a 100k+ context window (an API key or a local model)", Node ≥22.22.2, pi ≥0.99.0, ~1 GB stealth browser, and a residential IP ([README](https://github.com/Lincoln504/pi-research/blob/main/README.md)). The 100k requirement rules out small local context settings.
- ARIS: `mcp-servers/llm-chat/server.py` reads `LLM_BASE_URL`, `LLM_MODEL`, `LLM_API_KEY` (defaults to OpenAI) ([code](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/mcp-servers/llm-chat/server.py)); an [OpenRouter guide](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/docs/OPENROUTER_GUIDE.md) covers it as a *reviewer* backend, recommends keeping the default Codex reviewer for mandatory audit gates, and requires executor and reviewer from different model families. Default reviewer path is Codex CLI with a ChatGPT login ([README](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/README.md)).
- ARS: `ARS_CROSS_MODEL` + `ARS_OPENAI_COMPAT_BASE_URL` route the second-model verifier to "any /v1/chat/completions endpoint"; ids must not start with `gpt-`/`gemini-` ([cross_model_verification.md](https://github.com/Imbad0202/academic-research-skills/blob/main/shared/cross_model_verification.md)).
- Weizhena OpenCode agent frontmatter: `model: openai/gpt-5.4` ([file](https://github.com/Weizhena/Deep-Research-skills/blob/master/agents/web-search-opencode.md)); README says any model in OpenCode needs `OPENCODE_ENABLE_EXA=1` for web search ([README](https://github.com/Weizhena/Deep-Research-skills#readme)).
- dataroom: self-hosted Qwen3.6-35B-A3B on llama.cpp, NVIDIA Docker host, requires `JINA_API_KEY` ([README](https://github.com/hanxiao/dataroom/blob/main/README.md)).
- pi-web-access lists Ollama and self-hosted SearXNG among search providers; zero-config Exa MCP needs no key ([README](https://github.com/nicobailon/pi-web-access/blob/main/README.md), vendor claim).

### Inferences
- The best fit for "own choice of LLMs + OpenRouter" is drsh or pi-research; next is a skill pack run in OpenCode, pi or Goose.
- "Local" covers the model only: web search and fetching still leave the machine in every project here unless search is disabled.

### Gaps
- No project's quality on local or non-Anthropic/OpenAI models was independently benchmarked in what was read.
- drsh per-phase model selection: not found in the docs extract; unverified either way.

## 3. How does each verify citations and quotes: code or prompts?

### Takeaway
Code-enforced quote checks exist in drsh, hyperresearch and (weaker, keyword/line-range) insane-research. Most others check that a paper or URL *exists*, or leave support judgement to an LLM.

### Cited Findings
- **hyperresearch** — `run finish` runs `_check_quote_integrity` and `_check_retracted_citations` in-process and fails the gate ([runs.py](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/runs.py)). The quote check covers quoted spans of ≥5 words via an SQLite FTS phrase query over note bodies, porter-stemmed (so not byte-verbatim) ([lint.py](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/cli/lint.py)). Cite-check is three layers: parsing, mechanical triage, then an LLM cite-checker for the rest ([citecheck.py](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/citecheck.py)). Open bug [#219](https://github.com/jordan-gibbs/hyperresearch/issues/219) (12-02): the gate rejected nine verbatim quotes because plain-text/markdown was parsed as HTML; fix PR [#224](https://github.com/jordan-gibbs/hyperresearch/pull/224) open. A Claude Code stop-gate hook is still an open PR ([#163](https://github.com/jordan-gibbs/hyperresearch/pull/163)).
- **drsh** — code. A `supported` verdict must quote contiguous passages that `locate` finds, every one, in the cited pages' stored text; missing/multiple/unknown-ID verdicts become `insufficient` ([architecture.md](https://github.com/juanhuttemann/deep-research/blob/main/docs/architecture.md)). Summary-prose quotes not found in sources lose their quotation marks ([quotes.go](https://github.com/juanhuttemann/deep-research/blob/main/internal/ui/quotes.go)). Code comment reports removing 15 of 801 quotations on 53 runs, 10 not the source's words (vendor's own measurement). The entailment verdict itself is an LLM call. No retraction check found.
- **insane-research** — code. `validate_ledger.py` computes claim status from the source registry (the model may not write status); `verify_report.py` rejects citations of unverified claims; `verify_citations.py` requires all numbers and at least half of other key terms to appear in the cited snapshot line range, checks snapshot sha256, and caps the self-assigned grade ([verify_citations.py](https://github.com/fivetaku/insane-research/blob/main/skills/insane-research-main/scripts/verify_citations.py), [SKILL.md](https://github.com/fivetaku/insane-research/blob/main/skills/insane-research-main/SKILL.md); docs in Korean). The scripts are invoked by prompt instruction: the SKILL says orchestration is prompt, verification is code. No hook was seen in the grep.
- **199-biotechnologies** — `verify_citations.py` checks DOI resolution/URL/title similarity; SKILL.md and quality gates call it and `validate_report.py` ([SKILL.md](https://github.com/199-biotechnologies/claude-deep-research-skill/blob/main/SKILL.md), [quality-gates.md](https://github.com/199-biotechnologies/claude-deep-research-skill/blob/main/reference/quality-gates.md)). `verify_claim_support.py` is token/number/entity overlap with no LLM ([code](https://github.com/199-biotechnologies/claude-deep-research-skill/blob/main/scripts/verify_claim_support.py)) but no call to it appears in SKILL.md, methodology.md or quality-gates.md. Enforcement is prompt-level.
- **ARIS** — `verify_papers.py` checks paper existence via arXiv → CrossRef → Semantic Scholar ([code](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/tools/verify_papers.py)); `citation-audit` judges existence, metadata and context with a fresh reviewer model ([SKILL.md](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/skills/citation-audit/SKILL.md)); `cx_verify.py` is a fail-closed field-equality gate ([code](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/skills/citation-crosscheck/scripts/cx_verify.py)). Claim support = LLM; no verbatim quote gate found.
- **ARS** — code for existence and retraction: OpenAlex/Crossref/Semantic Scholar clients, [`retraction_status.py`](https://github.com/Imbad0202/academic-research-skills/blob/main/scripts/retraction_status.py), [`check_manuscript_retractions.py`](https://github.com/Imbad0202/academic-research-skills/blob/main/scripts/check_manuscript_retractions.py) (opt-in, advisory). Its own reducer says a fabricated citation with no DOI/arXiv id reduces to `unresolvable` and is not blocked ([citation_verification_summary.py](https://github.com/Imbad0202/academic-research-skills/blob/main/scripts/citation_verification_summary.py)). The claim-audit pipeline takes an injected LLM judge ([claim_audit_pipeline.py](https://github.com/Imbad0202/academic-research-skills/blob/main/scripts/claim_audit_pipeline.py)). The one PreToolUse hook is a write-scope guard, not a citation gate ([hooks.json](https://github.com/Imbad0202/academic-research-skills/blob/main/hooks/hooks.json), [run_guard.sh](https://github.com/Imbad0202/academic-research-skills/blob/main/hooks/run_guard.sh)). The Codex port says Claude hooks remain inactive ([README](https://github.com/Imbad0202/academic-research-skills-codex#readme)).
- **web-researcher-mcp** — code tools `verify_citation`, `audit_bibliography`, `verify_recommendation`: existence, match, retraction (Crossref incl. Retraction Watch), link liveness; deliberately returns evidence, not a verdict ([verify_citation.go](https://github.com/zoharbabin/web-researcher-mcp/blob/main/internal/tools/verify_citation.go), [claim.go](https://github.com/zoharbabin/web-researcher-mcp/blob/main/internal/content/claim.go), [retraction.go](https://github.com/zoharbabin/web-researcher-mcp/blob/main/internal/search/retraction.go)). Nothing forces the agent to call them.
- **pi-scout-research** — code requires exact quote + line range + sha256 from immutable source snapshots; free-form answers stay "unverified" ([worker-citations.mjs](https://github.com/mojomanyana/pi-scout-research/blob/main/extension/worker-citations.mjs), [README](https://github.com/mojomanyana/pi-scout-research/blob/main/README.md)). Small scope (one brief per question; optionally up to six given URLs), 0 stars.
- **pi-research** — `citation-utils.ts` renumbers and deduplicates URLs across researcher reports; no support/quote check found in file names or that module ([code](https://github.com/Lincoln504/pi-research/blob/main/src/utils/citation-utils.ts)).
- **Weizhena** — only script seen is `validate_json.py`, a field-coverage check, not citations ([code](https://github.com/Weizhena/Deep-Research-skills/blob/master/skills/research-en/research/validate_json.py)).
- **K-Dense** — ships `verify_citations.py` (literature-review) and BibTeX `validate_citations.py`; `research-lookup` targets the Parallel API ([skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills)).
- **claude-scholar** — `verify-citations.py`: BibTeX format, existence, metadata match, score ([code](https://github.com/Galaxy-Dawn/claude-scholar/blob/main/skills/citation-verification/scripts/verify-citations.py)).

### Inferences
- hyperresearch's combination (quote gate + retraction gate + LLM cite-check + critics) was not matched in full by any open-licensed project inspected. drsh is stricter on per-claim quote evidence; it lacks retraction checks.
- web-researcher-mcp is the natural add-on to give a host-agnostic skill pack retraction/existence checks.

### Gaps
- Verifier code was sampled, not audited; test suites were not read or run. K-Dense, claude-scholar and citation-check-skill scripts were barely read.

## 4. Markdown notes / reusable vault? Prompt-injection guards?

### Takeaway
Reusable stores: hyperresearch (vault), drsh (searchable run knowledge base), ARIS (research wiki), pi-research (LanceDB store). Injection guards are rare and prompt-level or architectural; hyperresearch's fenced source wrapper is the most explicit.

### Cited Findings
- hyperresearch fences fetched web bodies in `<untrusted-source>` with a data-only preamble, neutralises forged tags and escapes the URL ([untrusted.py](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/untrusted.py)); SSRF gate fixes in PRs [#161](https://github.com/jordan-gibbs/hyperresearch/pull/161), [#182](https://github.com/jordan-gibbs/hyperresearch/pull/182).
- drsh saves reports as .md, .pdf, .json; `drsh kb search`/`kb check` work offline with no model ([README](https://github.com/juanhuttemann/deep-research/blob/main/README.md), [SKILL.md](https://github.com/juanhuttemann/deep-research/blob/main/skills/deep-research/SKILL.md)). The only injection wording found by grep in four agent files was for image inspection ([agent.go](https://github.com/juanhuttemann/deep-research/blob/main/internal/agent/agent.go)).
- pi-research: research agent has no shell/write/edit tools ("Read-only by design") and saves to a local LanceDB or BM25 store ([README](https://github.com/Lincoln504/pi-research/blob/main/README.md)); the final hand-off to the host is prefixed with an UNTRUSTED notice, which the code comment calls prompt-level and not sanitising ([untrusted-notice.ts](https://github.com/Lincoln504/pi-research/blob/main/src/utils/untrusted-notice.ts)). Its "injection has nothing to act on" is a vendor claim: the report still reaches a host with shell access.
- ARS states that text from others and any page read during a run is untrusted ([deep-research/SKILL.md](https://github.com/Imbad0202/academic-research-skills/blob/main/deep-research/SKILL.md)); it lints data fences around *manuscripts* in reviewer prompts, a commit-time text check, not runtime ([check_reviewer_data_fences.py](https://github.com/Imbad0202/academic-research-skills/blob/main/scripts/check_reviewer_data_fences.py)).
- web-researcher-mcp: hidden-content sanitiser, untrusted trust marker on external-content tools, SSRF protection ([sanitize.go](https://github.com/zoharbabin/web-researcher-mcp/blob/main/internal/content/sanitize.go), [README](https://github.com/zoharbabin/web-researcher-mcp/blob/main/README.md)).
- ARIS: `research-wiki` is a persistent per-project knowledge base of papers, ideas, experiments, claims ([SKILL.md](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/skills/research-wiki/SKILL.md)).
- dataroom writes `topics/`, `sources/`, `data/`, `SUMMARY.md` with an embedding dedup index ([README](https://github.com/hanxiao/dataroom/blob/main/README.md)).
- A grep for injection/untrusted wording found nothing in the main SKILL/method files of 199-biotechnologies, Weizhena, or ARIS `research-lit`/`citation-audit`; insane-research's one hit was not a clear injection guard.

### Inferences
- With a weaker local model, prompt-only fences are likely to hold less well; prefer harnesses whose research agent has no shell.

### Gaps
- "Nothing found by grep" is not proof of absence. No injection testing was done. insane-research's and 199's output layouts were not examined in detail.

## 5. What does each need installed, and which paid APIs?

### Takeaway
drsh and pi-research can run with no paid API (subject to rate limits/blocking); hyperresearch's core needs none beyond the host's model.

### Cited Findings
- hyperresearch: Python ≥3.11,<3.15; Crawl4AI, PyMuPDF, httpx etc. ([pyproject](https://github.com/jordan-gibbs/hyperresearch/blob/main/pyproject.toml)); search providers like Exa, Tavily, Firecrawl are optional paid extras; embeddings default `none`, `voyage`/`openai` optional ([README](https://github.com/jordan-gibbs/hyperresearch/blob/main/README.md)).
- drsh: single binary (Go 1.27+ from source), a model, public or self-hosted SearXNG free; Exa/Tavily/Brave/hosted Firecrawl paid and optional ([README](https://github.com/juanhuttemann/deep-research/blob/main/README.md)).
- pi-research: DuckDuckGo via local stealth browser, "only cost is LLM tokens" ([README](https://github.com/Lincoln504/pi-research/blob/main/README.md), vendor claim).
- web-researcher-mcp: `uvx web-researcher-mcp` or Docker; DuckDuckGo with no key, other providers keyed ([README](https://github.com/zoharbabin/web-researcher-mcp/blob/main/README.md)).
- insane-research: Claude Code CLI; "No additional dependencies required for basic usage" ([README](https://github.com/fivetaku/insane-research/blob/main/README.md)).
- 199-biotechnologies: primary search is `search-cli` (brew) with API keys, fallback to host WebSearch ([SKILL.md](https://github.com/199-biotechnologies/claude-deep-research-skill/blob/main/SKILL.md)).
- dataroom: NVIDIA GPU + Docker + Jina API key ([README](https://github.com/hanxiao/dataroom/blob/main/README.md)).
- K-Dense research-lookup: Python 3.10+, `PARALLEL_API_KEY` or CLI login ([SKILL.md](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-lookup/SKILL.md)).
- ARS: Claude Code; Pandoc/tectonic optional ([README](https://github.com/Imbad0202/academic-research-skills#readme)).

### Inferences
- Skill packs relying on the host's built-in web search (Claude `WebSearch`, Codex web search) may lose it on a local or third-party model; budget for SearXNG or an MCP search server.

### Gaps
- Behaviour of each host's built-in web search on non-first-party models was not verified.

## 6. Which open-source host agents officially support OpenRouter and Ollama, and read Markdown skills?

### Takeaway
pi, OpenCode, Goose and Codex CLI are open source and can use both; pi, OpenCode and Goose also read `.agents/skills`. Claude Code is not a safe route: Anthropic does not support non-Claude models.

### Cited Findings

| Host | Licence / stars | OpenRouter | Ollama / local | Skills |
|---|---|---|---|---|
| pi | MIT / 128k | built in ([providers.md](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/providers.md)) | Ollama, LM Studio, vLLM, SGLang via `models.json` ([models.md](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/models.md)) | Agent Skills spec, `~/.agents/skills` ([skills.md](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md)) |
| OpenCode | MIT / 235k | yes ([providers](https://opencode.ai/docs/providers)) | Ollama section ([same](https://opencode.ai/docs/providers)) | `.opencode/`, `.claude/skills`, `.agents/skills` ([skills](https://opencode.ai/docs/skills)) |
| Goose | Apache-2.0 / 58k | yes ([providers](https://github.com/aaif-goose/goose/blob/main/documentation/docs/getting-started/providers.md)) | Ollama ([same](https://github.com/aaif-goose/goose/blob/main/documentation/docs/getting-started/providers.md)) | `.agents/skills` ([using-skills](https://github.com/aaif-goose/goose/blob/main/documentation/docs/guides/context-engineering/using-skills.md)) |
| Codex CLI | Apache-2.0 / 140k | via `model_providers` ([OpenRouter guide](https://openrouter.ai/docs/cookbook/coding-agents/codex-cli.md)) | `--oss`, Ollama/LM Studio ([config docs](https://developers.openai.com/codex/config-advanced), [Ollama guide](https://docs.ollama.com/integrations/codex.md)) | `.agents/skills` (as hyperresearch installs, [PR #149](https://github.com/jordan-gibbs/hyperresearch/pull/149)) |
| Gemini CLI | Apache-2.0 / 110k | not found in README | not found in README | not checked |

- OpenCode has an OpenRouter provider and local discovery for LM Studio and vLLM; auto-discovered vLLM models "start with tools disabled", which must be changed for agentic research ([providers](https://opencode.ai/docs/providers)).
- Codex removed `wire_api = "chat"`; providers must speak the Responses API ([source](https://github.com/openai/codex/blob/main/codex-rs/model-provider-info/src/lib.rs)).
- Ollama advises ≥64k context for Codex and Claude Code ([codex](https://docs.ollama.com/integrations/codex.md), [claude-code](https://docs.ollama.com/integrations/claude-code.md)).
- Claude Code: Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway" ([LLM gateway docs](https://code.claude.com/docs/en/llm-gateway)).
- OpenRouter: "Claude Code with OpenRouter is only guaranteed to work with the Anthropic first-party provider" ([guide](https://openrouter.ai/docs/cookbook/coding-agents/claude-code-integration.md)). Ollama offers `ollama launch claude` through its Anthropic-compatible API ([Ollama](https://docs.ollama.com/integrations/claude-code.md)). So it can work technically, unsupported by Anthropic.
- Also open and active, not doc-checked: [oh-my-pi](https://github.com/can1357/oh-my-pi) (MIT, 42k), [qwen-code](https://github.com/QwenLM/qwen-code) (Apache-2.0, 32k).

### Inferences
- A portable SKILL.md pack loads in pi/OpenCode/Goose, but packs that call Claude-specific tools (`Task`, `Skill`, `TodoWrite`, `${CLAUDE_PLUGIN_ROOT}`) need adaptation; hyperresearch's OpenCode PR exists precisely to translate these.

### Gaps
- Whether Gemini CLI has any official third-party model route was not established beyond its README.

## 7. Can hyperresearch be pointed at non-Anthropic models?

### Takeaway
Yes on Codex (inherits the session model, so Codex's OpenRouter/Ollama providers apply); no built-in provider setting of its own. OpenCode and OMP support are unmerged PRs, and no non-Claude setup has been benchmarked.

### Cited Findings
- Model roles are free strings in profile config: `ModelMap` accepts whatever Claude Code accepts in `model:` (alias or full id); defaults are `sonnet` for fetch/analysis roles, `opus` for drafting/critics ([profiles.py](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/profiles.py)).
- On Codex, `codex_models` defaults to none so subagents inherit the session model; `opus` roles map to high reasoning effort, others medium ([codex.py](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/codex.py), [README](https://github.com/jordan-gibbs/hyperresearch/blob/main/README.md)).
- README: on Claude Code it runs on Anthropic models; "The Codex port is new and has not been benchmarked yet" ([README](https://github.com/jordan-gibbs/hyperresearch/blob/main/README.md)).
- `config.py` has no LLM base-URL/provider key; its `provider` settings are for embeddings and web fetching ([config.py](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/config.py)).
- Issue search for openrouter/ollama/litellm in the repo returned 0 results ([search](https://github.com/jordan-gibbs/hyperresearch/issues?q=openrouter+OR+ollama+OR+litellm)).
- OpenCode adapter PR [#214](https://github.com/jordan-gibbs/hyperresearch/pull/214) is open (maintainer asked for project scope as default, 12-02); its subagents inherit the session model. OMP PRs [#166](https://github.com/jordan-gibbs/hyperresearch/pull/166), [#171](https://github.com/jordan-gibbs/hyperresearch/pull/171) open. Hermes request [#212](https://github.com/jordan-gibbs/hyperresearch/issues/212) open.
- Fork [Hoxiee/hyperresearch-omp](https://github.com/Hoxiee/hyperresearch-omp) (2 stars, last push 08-07) ports upstream v0.10.0 to OMP, one commit ahead, tool-lock only as instruction-level discipline. Eight other sampled forks were 0 commits ahead.

### Inferences
- Lowest-effort route to own models today: `hyperresearch install . --target codex` with Codex configured for OpenRouter. Second: the unmerged OpenCode adapter.
- Instruction-only tool locks and Claude-tuned prompts may degrade on small local models; the code gates (quote, retraction) still run regardless of model.

### Gaps
- Nobody was found reporting a full hyperresearch run on a local or OpenRouter non-Claude/OpenAI model. Only nine of 551 forks were checked for divergence.
