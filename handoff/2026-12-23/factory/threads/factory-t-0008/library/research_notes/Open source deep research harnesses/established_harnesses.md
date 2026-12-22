# Established open-source deep-research harnesses

All facts observed **2026-12-22** unless another date is given. Stars, push dates and releases come from the GitHub API. Nothing was installed or run; every "works" statement is from docs or source. "Not found" means a README, file-tree and targeted config/code check, not a full audit.

Baseline: `jordan-gibbs/hyperresearch` has 5,443 stars, MIT, release v0.13.3 (2026-11-16), last push 2026-12-08. Its repo description now also advertises a "Hosted API + MCP: hyperresearch.ai". [API](https://api.github.com/repos/jordan-gibbs/hyperresearch). Its features were taken from the assignment, not re-verified here.

## Cross-project comparison (which are better than hyperresearch)

### Takeaway
None of the projects checked was found to have the full hyperresearch verification set (verbatim quote check, retraction check, patch-only critics). Several beat it on model freedom, local operation and headless service use: Local Deep Research (local/private), NVIDIA's Deep Researcher Agent, formerly AI-Q (benchmark and deterministic citation check), GPT Researcher (mature library, cost data, role models), DeerFlow and Onyx (platforms).

### Cited Findings

| Project | Licence | Stars | Latest release / last commit | OpenRouter | Ollama / vLLM | Keyless search | Headless |
|---|---|---|---|---|---|---|---|
| Local Deep Research | MIT | 9,864 | v2.1.0 12-20 / 12-22 | native provider | yes / OpenAI-compat | SearXNG | REST, Python, MCP |
| GPT Researcher | Apache-2.0 | 31,286 | v3.8.1 12-16 / 12-19 | native `openrouter:` | yes / OpenAI-compat | SearXNG, DuckDuckGo | CLI, Python, MCP (separate repo) |
| DeerFlow | MIT | 86,700 | v2.2.0 11-04 / 12-22 | base URL | native Ollama, vLLM | DuckDuckGo default, SearXNG | HTTP API, Python client, TUI |
| Onyx | MIT + proprietary `ee/` | 33,893 | v5.2.9 12-17 / 12-22 | native | yes / yes | SearXNG | MCP server, CLI skill |
| NVIDIA Deep Researcher Agent | Apache-2.0 | 965 | v2.2.1 08-22 / 10-09 | not found | self-hosted NIM; OpenAI-compat "experimental" | DuckDuckGo news profile only | CLI, REST, MCP |
| Khoj | AGPL-3.0 | 38,516 | 2.0.0 12-20 / 12-20 | base URL | yes / yes | SearXNG | server API |
| Vane (ex-Perplexica) | MIT | 38,632 | v1.12.2 04-10 / 12-01 | base URL only | Ollama yes / OpenAI-compat | SearXNG bundled | REST search API |
| STORM | MIT | 32,080 | v1.1.0 2025-01 / 2025-09-30 | via LiteLLM | yes / yes | SearXNG, DuckDuckGo | Python |
| open_deep_research | MIT, **archived** | 12,668 | none / 2026-08-10 | workaround (issue) | workaround (issue) | not found | LangGraph API |
| dzhng/deep-research | MIT | 19,998 | none / 2026-04-11 | base URL | OpenAI-compat | none (Firecrawl) | CLI, small HTTP API |
| smolagents example | Apache-2.0 | 30,944 | v1.26.1 12-16 / 12-21 | base URL / LiteLLM | yes / yes | not in example | CLI script |
| Jina node-DeepResearch | Apache-2.0 | 5,265 | v1.4.0 2025-02 / 11-13 | not found (base URL env exists) | OpenAI-compat | not found | CLI, OpenAI-style server |

Sources for each row are in the project sections below.

**Independent-ish benchmark: DeepResearch Bench leaderboard CSV** (maintained by the benchmark authors; entries are submitted by the projects' makers; space last modified 2026-12-17) — [leaderboard.csv](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard/blob/main/data/leaderboard.csv)

| Entry | Overall |
|---|---|
| nvidia-aiq-nemotron-gpt52-updated | 55.95 |
| onyx | 54.54 |
| gemini-2.5-pro-deepresearch (proprietary, reference) | 49.71 |
| langchain-open-deep-research-gpt-5 | 49.33 (citation accuracy 34.74) |
| openai-deepresearch (proprietary, reference) | 46.45 |
| langchain-open-deep-research (GPT-4.1) | 43.44 |
| nvidia-aiq-research-assistant (older) | 40.52 |
| tongyi-deepresearch-30B-A3B | 40.46 |

- No GPT Researcher, DeerFlow, Local Deep Research, Khoj, STORM or hyperresearch row appears anywhere in that CSV. — [leaderboard.csv](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard/blob/main/data/leaderboard.csv)
- Conflict: the ICLR 2026 paper gives "LangChain ODR (GPT-5)" 50.60, citation accuracy 32.94. The CSV gives those exact numbers to `gensee-search-gpt-5` and 49.33 to the LangChain GPT-5 entry. The paper's GPT-4.1 figure (43.44) matches. — [ICLR paper Table 1](https://proceedings.iclr.cc/paper_files/paper/2026/file/465f22be10e07b301c6ed58f0472f704-Paper-Conference.pdf)
- The benchmark switched its official judge from Gemini-2.5-Pro to GPT-5.5 in 2026 and announced separate leaderboards during migration. — [DRB README](https://github.com/Ayanami0730/deep_research_bench/blob/main/README.md)

### Inferences
- "Better" depends on the axis. For a Claude Code subagent caller, the MCP or CLI ones (LDR, GPT Researcher, NVIDIA, Onyx) are the practical picks. None replaces hyperresearch's in-harness pipeline one for one.
- The CSV's values for older rows equal the Gemini-judged paper values, so the CSV may be the legacy-judge board or a mix. Do not compare small gaps.

### Gaps
- Which judge produced each CSV row is not stated in the file.
- No head-to-head study of these harnesses against hyperresearch was found.

## 1. LearningCircuit/local-deep-research (LDR)

### Takeaway
The strongest local-first, private option: MIT, OpenRouter and Ollama providers, SearXNG, encrypted source library, egress control, MCP. It now has a resumable "Auto Research" mode that verifies claims against cited passages.

### Cited Findings
- Licence MIT (© 2025 LearningCircuit). — [LICENSE](https://github.com/LearningCircuit/local-deep-research/blob/main/LICENSE)
- 9,864 stars; v2.1.0 released 2026-12-20; commit 2026-12-22. — [API](https://api.github.com/repos/LearningCircuit/local-deep-research)
- Runs with Ollama (or any OpenAI-compatible endpoint) plus SearXNG, both Docker containers; 10+ search engines including arXiv, PubMed, private documents. — [README](https://github.com/LearningCircuit/local-deep-research/blob/main/README.md)
- OpenRouter is a native provider with its own `llm.openrouter.api_key` setting. — [openrouter_settings.json](https://github.com/LearningCircuit/local-deep-research/blob/main/src/local_deep_research/defaults/llm_providers/openrouter_settings.json)
- Architecture: selectable strategies; a LangGraph agent strategy where the LLM picks engines and when to synthesize; a research → download sources → library → index/embed → search-own-docs loop. — [README](https://github.com/LearningCircuit/local-deep-research/blob/main/README.md)
- Auto Research: long-running resumable waves (gather, download, analyze, rewrite changed sections, verify). Claims are checked only against passages from their cited external sources; missing evidence leaves them unverified. It is a setting (`verify_new_claims`), and the run continues until stopped and "can use a very large number of tokens". — [auto-research.md](https://github.com/LearningCircuit/local-deep-research/blob/main/docs/auto-research.md), [verification.py](https://github.com/LearningCircuit/local-deep-research/blob/main/src/local_deep_research/auto_research/verification.py)
- Token controls: per-wave token and claim ceilings, now opt-in (0 = no limit); spent tokens are checkpointed; analytics dashboard tracks cost and usage. — [auto-research.md](https://github.com/LearningCircuit/local-deep-research/blob/main/docs/auto-research.md), [README](https://github.com/LearningCircuit/local-deep-research/blob/main/README.md)
- Source quality: journal reputation scoring over 212K+ sources with predatory-journal detection (OpenAlex, DOAJ, Stop Predatory Journals). — [README](https://github.com/LearningCircuit/local-deep-research/blob/main/README.md)
- Persistence: per-user SQLCipher (AES-256) database; source text and metadata in the Library; export to PDF or Markdown. — [README](https://github.com/LearningCircuit/local-deep-research/blob/main/README.md)
- Security: egress scopes (Adaptive, Public only, Private only, Strict), SSRF checks; the docs call it a guard rail against misconfiguration and prompt-injected fetches, not a hard boundary. The agent `fetch_content` tool enforces the policy on injection-induced URL fetches. — [README](https://github.com/LearningCircuit/local-deep-research/blob/main/README.md), [SECURITY.md](https://github.com/LearningCircuit/local-deep-research/blob/main/SECURITY.md)
- Headless: authenticated REST API, Python API, and an STDIO-only MCP server (`ldr-mcp`, `pip install "local-deep-research[mcp]"`) with 8 tools and a documented Claude Code `.mcp.json` config. — [mcp-server.md](https://github.com/LearningCircuit/local-deep-research/blob/main/docs/mcp-server.md)
- **Project's own benchmarks:** Qwen3.6-27B (Ollama) 95.7% SimpleQA (287/300), 77.0% xbench-DeepSearch (77/100); Qwen3.5-9B 91.0% / 59.0%; gpt-oss-20B 85.3%. Search was Serper (cloud). They note small samples, LLM-grader noise and contamination risk. — [README](https://github.com/LearningCircuit/local-deep-research/blob/main/README.md), [dataset](https://huggingface.co/datasets/local-deep-research/ldr-benchmarks)
- The same README gives different sample sizes in its headline (~95%, n=500) and its table (287/300). — [README](https://github.com/LearningCircuit/local-deep-research/blob/main/README.md)

### Inferences
- The benchmark numbers measure short-answer retrieval, not long-report quality.
- "Fully local" with those scores is not shown, since the headline runs used cloud search.

### Gaps
- Verbatim quote check and retraction check: not found.
- A content fence for untrusted text in prompts (as opposed to URL/egress control): not found.
- Per-role model assignment: not confirmed.

## 2. assafelovic/gpt-researcher

### Takeaway
Mature, actively released, Apache-2.0, with per-role models, documented OpenRouter and Ollama configs, cost tracking and published cost figures. Verification is LLM review, not deterministic citation checking.

### Cited Findings
- Apache-2.0; 31,286 stars; v3.8.1 2026-12-16; commit 2026-12-19. — [LICENSE](https://github.com/assafelovic/gpt-researcher/blob/main/LICENSE), [API](https://api.github.com/repos/assafelovic/gpt-researcher)
- Role models: `FAST_LLM`, `SMART_LLM`, `STRATEGIC_LLM`. Defaults are OpenAI models, `EMBEDDING=openai:text-embedding-3-small`, `RETRIEVER=tavily`, `CURATE_SOURCES=False`. — [default.py](https://github.com/assafelovic/gpt-researcher/blob/main/gpt_researcher/config/variables/default.py)
- OpenRouter: `OPENROUTER_API_KEY`, `OPENAI_BASE_URL=https://openrouter.ai/api/v1`, `FAST_LLM=openrouter:<model>`; docs say use another embedding provider (their example uses Google) because "openrouter doesn't support embedding models". — [llms.md](https://github.com/assafelovic/gpt-researcher/blob/main/docs/docs/gpt-researcher/llms/llms.md)
- Ollama: `OLLAMA_BASE_URL`, `FAST_LLM=ollama:…`, `EMBEDDING=ollama:nomic-embed-text`; LiteLLM via `litellm:`; custom OpenAI-compatible endpoints via `OPENAI_BASE_URL`. — [llms.md](https://github.com/assafelovic/gpt-researcher/blob/main/docs/docs/gpt-researcher/llms/llms.md), [README](https://github.com/assafelovic/gpt-researcher/blob/main/README.md)
- Keyless search: DuckDuckGo and self-hosted SearX are free. — [costs.md](https://github.com/assafelovic/gpt-researcher/blob/main/docs/docs/gpt-researcher/gptr/costs.md)
- Architecture: planner/researcher report types including a recursive "deep" mode (default breadth 3, depth 2); a `multi_agents` LangGraph flow with reviewer, reviser, fact-check revision loop and plan review; an optional LLM source curator. — [costs.md](https://github.com/assafelovic/gpt-researcher/blob/main/docs/docs/gpt-researcher/gptr/costs.md), [fact_review.py](https://github.com/assafelovic/gpt-researcher/blob/main/multi_agents/agents/fact_review.py), [curator.py](https://github.com/assafelovic/gpt-researcher/blob/main/gpt_researcher/skills/curator.py)
- Context filter "Jev": the project claims 73% of kept passages relevant vs 46% for embeddings on 28 tasks (self-measured). Without a `TYPESAFE_API_KEY` a free keyword filter is used. — [README](https://github.com/assafelovic/gpt-researcher/blob/main/README.md), [costs.md](https://github.com/assafelovic/gpt-researcher/blob/main/docs/docs/gpt-researcher/gptr/costs.md)
- Security: SSRF and local-file-read protection on untrusted URLs. — [url_security.py](https://github.com/assafelovic/gpt-researcher/blob/main/gpt_researcher/utils/url_security.py)
- Headless: `cli.py <query> --report_type …`, Python package, MCP server in a separate repo ([gptr-mcp](https://github.com/assafelovic/gptr-mcp)); also an MCP client (`RETRIEVER=tavily,mcp`). — [README](https://github.com/assafelovic/gpt-researcher/blob/main/README.md), [cli.py](https://github.com/assafelovic/gpt-researcher/blob/main/cli.py)
- Cost reporting: `get_costs()` / `get_step_costs()`. Measured by the project on 2026-11-22/23 with default models: standard report $0.08 (~1 min, 12–19 sources); detailed $0.34; deep $1.30 (7–12 min, 124–146 sources), LLM cost only, search extra. — [costs.md](https://github.com/assafelovic/gpt-researcher/blob/main/docs/docs/gpt-researcher/gptr/costs.md)

### Inferences
- A fully local setup is possible (Ollama LLM and embeddings + SearXNG), but defaults are cloud.

### Gaps
- Prompt-injection defence for fetched content: not found (code search for "untrusted" surfaced SSRF code only; the "prompt injection" search errored).
- Deterministic citation or quote verification: not found.
- Hard spend/token budget: not found. Reusable on-disk source store format: not determined (a vector-store module exists).

## 3. bytedance/deer-flow (DeerFlow 2.x)

### Takeaway
No longer mainly a research tool: a general "super agent harness" where deep research is a skill. Strong model freedom, injection-tag neutralisation and token budgets; no research-specific citation verification found.

### Cited Findings
- MIT; 86,700 stars; v2.2.0 2026-11-04; commit 2026-12-22. — [LICENSE](https://github.com/bytedance/deer-flow/blob/main/LICENSE), [API](https://api.github.com/repos/bytedance/deer-flow)
- "DeerFlow 2.0 is no longer a framework you wire together. It's a super agent harness"; LangGraph/LangChain with filesystem, memory, skills, sandbox, sub-agents. — [README](https://github.com/bytedance/deer-flow/blob/main/README.md)
- Works with any OpenAI-compatible LLM. — [README](https://github.com/bytedance/deer-flow/blob/main/README.md)
- OpenRouter: `use: langchain_openai:ChatOpenAI`, `base_url: https://openrouter.ai/api/v1`. Ollama: `use: langchain_ollama:ChatOllama` (docs warn not to use the OpenAI-compatible endpoint for Ollama). Sub-agents can set their own `model:`. — [config.example.yaml](https://github.com/bytedance/deer-flow/blob/main/config.example.yaml)
- Search: DuckDuckGo is the active `web_search` entry; SearXNG, Serper, Brave, Tavily, Exa, Firecrawl and others are commented alternatives. — [config.example.yaml](https://github.com/bytedance/deer-flow/blob/main/config.example.yaml)
- Research method is a `deep-research` SKILL.md (scaled investigation); there is also a `systematic-literature-review` skill with arXiv search. — [SKILL.md](https://github.com/bytedance/deer-flow/blob/main/skills/public/deep-research/SKILL.md)
- Injection defence: `ToolResultSanitizationMiddleware` escapes framework/injection tags in fetched web, browser and MCP results; its own docstring says it "narrows that gap" (structural neutralisation only). — [middleware](https://github.com/bytedance/deer-flow/blob/main/backend/packages/harness/deerflow/agents/middlewares/tool_result_sanitization_middleware.py)
- Token use: `token_usage.enabled: true`; per-run `token_budget` (max total/input/output, warn 80%, hard stop), disabled by default. — [config.example.yaml](https://github.com/bytedance/deer-flow/blob/main/config.example.yaml)
- Headless: Gateway REST API, embedded `DeerFlowClient` Python client, TUI, and a `claude-to-deerflow` skill for calling a running instance from Claude. — [client.py](https://github.com/bytedance/deer-flow/blob/main/backend/packages/harness/deerflow/client.py), [skill](https://github.com/bytedance/deer-flow/blob/main/skills/public/claude-to-deerflow/SKILL.md)
- Security notice: can execute commands and write files; meant for a trusted local environment; runtime tool approval is off by default. — [README](https://github.com/bytedance/deer-flow/blob/main/README.md)

### Inferences
- Better than hyperresearch as a general agent platform, not evidently as a research verifier.

### Gaps
- Citation checker, quote check, critic step for research reports: not found. Reusable source store: not found (it has a workspace filesystem and memory). Published research benchmark: not found.

## 4. onyx-dot-app/onyx

### Takeaway
A self-hosted team chat/RAG platform with a deep-research skill and a high DeepResearch Bench entry (54.54). Open-core: `ee/` directories are proprietary.

### Cited Findings
- Licence: MIT Expat outside `ee/` directories; `ee/` is under the Onyx Enterprise License, production use requires a paid subscription. CE "covers all of the core features for RAG, AI Chat, Agents, and Actions". — [LICENSE](https://github.com/onyx-dot-app/onyx/blob/main/LICENSE), [backend/ee/LICENSE](https://github.com/onyx-dot-app/onyx/blob/main/backend/ee/LICENSE), [README](https://github.com/onyx-dot-app/onyx/blob/main/README.md)
- 33,893 stars; v5.2.9 2026-12-17; commit 2026-12-22. — [API](https://api.github.com/repos/onyx-dot-app/onyx)
- Providers include `openrouter`, `ollama_chat`, `litellm_proxy`, `openai_compatible`; README names Ollama, LiteLLM, vLLM. — [constants](https://github.com/onyx-dot-app/onyx/blob/main/backend/onyx/llm/constants.py), [README](https://github.com/onyx-dot-app/onyx/blob/main/README.md)
- Web search supports Serper, Google PSE, Brave, SearXNG and others. — [README](https://github.com/onyx-dot-app/onyx/blob/main/README.md)
- Deep research is now a built-in skill: clarify → plan (≤6 steps) → up to 3 parallel researcher agents, max 8 runs → cited report; researchers (max 9 turns) search internal docs and web and flag conflicting or untrustworthy statements. An admin can switch it off. — [run/SKILL.md](https://github.com/onyx-dot-app/onyx/blob/main/backend/onyx/skills/builtin/deep-research/skills/run/SKILL.md), [researcher.md](https://github.com/onyx-dot-app/onyx/blob/main/backend/onyx/skills/builtin/deep-research/agents/researcher.md), [built_in.py](https://github.com/onyx-dot-app/onyx/blob/main/backend/onyx/skills/built_in.py)
- Headless: an MCP server for Claude Code, Codex or any MCP client, giving access to company context with the user's access controls. — [README](https://github.com/onyx-dot-app/onyx/blob/main/README.md)
- DeepResearch Bench: `onyx` 54.54 overall (self-submitted, judged by the benchmark's pipeline; model used not stated in CSV). — [leaderboard.csv](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard/blob/main/data/leaderboard.csv)

### Inferences
- The benchmark entry may predate the skill-based rewrite, so the score may not describe the current code.
- Its distinctive value is research over connected internal documents plus web.

### Gaps
- Deterministic citation verification, injection defence, research cost cap: not found (not searched in depth). Whether the MCP server can start a deep-research run: not confirmed.

## 5. NVIDIA-AI-Blueprints/deep-researcher-agent (formerly AI-Q)

### Takeaway
The clearest deterministic citation check found, and the highest score among the projects reviewed here on DeepResearch Bench, Apache-2.0, with CLI, REST and MCP. Bring-your-own-model is possible but outside what NVIDIA validates, and defaults lean on hosted NVIDIA and Tavily APIs.

### Cited Findings
- Now named "NVIDIA Deep Researcher Agent Blueprint"; repo `NVIDIA-AI-Blueprints/deep-researcher-agent` (queried as `/aiq`, which redirects). Apache-2.0; 965 stars; v2.2.1 2026-08-22; commit 2026-10-09. — [API](https://api.github.com/repos/NVIDIA-AI-Blueprints/deep-researcher-agent), [LICENSE](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/LICENSE)
- Built on NeMo Agent Toolkit and LangChain Deep Agents: orchestration node (intent, shallow vs deep), planner, concurrent researchers, dedicated writer; follow-up and delta research on a finished report. — [README](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/README.md)
- Default models are Nemotron on `integrate.api.nvidia.com`; a frontier profile uses GPT; downloadable NIMs can be self-hosted; YAML assigns a model per agent role. — [swapping-models.md](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/docs/source/customization/swapping-models.md)
- "OpenAI-compatible transport alone does not establish workflow compatibility… should be treated as experimental" for other BYO models. — [swapping-models.md](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/docs/source/customization/swapping-models.md)
- Deterministic citation verification: a SourceRegistry captures URLs from tool results, `verify_citations()` validates cited sources against it; a report with no verified citations raises `CitationIntegrityError` (fails closed). — [citation_verification.py](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/src/deep_researcher_agent/common/citation_verification.py)
- Optional NeMo Guardrails middleware at selected boundaries (opt-in). — [README](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/README.md), [guardrails.md](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/docs/source/customization/guardrails.md)
- Search: Tavily by default; paper search needs Serper/SerpAPI/SearchAPI; one profile uses DuckDuckGo news; knowledge layer with LlamaIndex/ChromaDB, OpenSearch, Azure AI Search. — [README](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/README.md)
- Headless: `nat run … --input`, async REST jobs, MCP server at `localhost:9001/mcp` (`submit_query`, `poll_query`, `get_final_report`; needs Postgres, `NVIDIA_API_KEY`, `TAVILY_API_KEY`; no authentication), and portable agent skills for coding harnesses. — [README](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/README.md)
- Persistence: SQL or S3-compatible artifact storage; cost/tokenomics reports from traces. — [README](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/README.md)
- DeepResearch Bench: `nvidia-aiq-nemotron-gpt52-updated` 55.95 (NVIDIA-submitted, uses GPT-5.2; exact reproduction needs a specific `drb1` branch). — [leaderboard.csv](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard/blob/main/data/leaderboard.csv), [README](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/README.md)

### Inferences
- The citation check verifies source identity, not that the source supports the sentence.
- The headline score does not transfer to a local open-model setup.

### Gaps
- OpenRouter, Ollama, vLLM, SearXNG: not found (code search returned no `openrouter` or `searxng` hits). Hard token budget: not found.

## 6. LangChain open_deep_research

### Takeaway
**Archived on GitHub.** A clean, small, four-role LangGraph reference with published benchmark runs; not a choice for new adoption.

### Cited Findings
- `archived: true`; MIT; 12,668 stars; last commit 2026-08-10; no releases. — [API](https://api.github.com/repos/langchain-ai/open_deep_research)
- Four configurable models (summarization, research, compression, final report) via `init_chat_model`; models need structured output and tool calling. OpenRouter and Ollama are via linked issue comments. — [README](https://github.com/langchain-ai/open_deep_research/blob/main/README.md)
- Search options in code: Tavily (default), OpenAI native, Anthropic native, none; plus MCP. No SearXNG option. — [configuration.py](https://github.com/langchain-ai/open_deep_research/blob/main/src/open_deep_research/configuration.py)
- Project's own Deep Research Bench runs: GPT-4.1 RACE 0.4309 ($45.98, 58M tokens per 100 tasks); GPT-5 0.4943; Claude Sonnet 4 0.4401 ($187.09). README warns a full run costs ~$20–100. — [README](https://github.com/langchain-ai/open_deep_research/blob/main/README.md)

### Gaps
- Citation verification, critics, injection defence, source store: not found. No reason for archiving found.

## 7. STORM / Co-STORM (stanford-oval/storm)

### Takeaway
Distinctive method (perspective-guided question asking; collaborative discourse) for Wikipedia-style cited articles, but dormant for over a year.

### Cited Findings
- MIT; 32,080 stars; v1.1.0 2025-01-23; last commit 2025-09-30. — [API](https://api.github.com/repos/stanford-oval/storm)
- STORM: perspective discovery → simulated writer/expert conversations → outline → cited article. Co-STORM adds LLM experts, a moderator-style turn policy and human participation. — [README](https://github.com/stanford-oval/storm/blob/main/README.md)
- All LiteLLM language and embedding models; per-stage models (`set_conv_simulator_lm`, `set_question_asker_lm`, `set_outline_gen_lm`, `set_article_gen_lm`, `set_article_polish_lm`). — [README](https://github.com/stanford-oval/storm/blob/main/README.md)
- Retrievers include SearXNG, DuckDuckGo and a VectorRM for own documents; there is an Ollama + SearXNG example; `VLLMClient` and `OllamaClient` exist. — [example](https://github.com/stanford-oval/storm/blob/main/examples/storm_examples/run_storm_wiki_ollama_with_searxng.py), [lm.py](https://github.com/stanford-oval/storm/blob/main/knowledge_storm/lm.py)
- Authors say output is not publication-ready and needs significant edits. — [README](https://github.com/stanford-oval/storm/blob/main/README.md)
- Papers: [STORM](https://arxiv.org/abs/2402.14207), [Co-STORM](https://arxiv.org/abs/2408.15232).

### Inferences
- OpenRouter should work through LiteLLM's `openrouter/` prefix; not stated in the repo docs checked.

### Gaps
- Citation verification, injection defence, cost cap, MCP/CLI product: not found.

## 8. Khoj (khoj-ai/khoj)

### Takeaway
A self-hosted personal "second brain" with a bounded research mode; fully local capable; AGPL.

### Cited Findings
- AGPL-3.0; 38,516 stars; release 2.0.0 and commit 2026-12-20. — [LICENSE](https://github.com/khoj-ai/khoj/blob/master/LICENSE), [API](https://api.github.com/repos/khoj-ai/khoj)
- Ollama, LM Studio, vLLM, any OpenAI-compatible API; custom agents, MCP servers as tools, research loops over notes and web. — [README](https://github.com/khoj-ai/khoj/blob/master/README.md)
- OpenRouter via OpenAI-compatible "Api Base Url" in the admin panel. — [use-openai-proxy.md](https://github.com/khoj-ai/khoj/blob/master/documentation/docs/advanced/use-openai-proxy.md)
- Compose file ships pgvector, SearXNG, a code sandbox and a computer container; Serper and Firecrawl are optional. — [docker-compose.yml](https://github.com/khoj-ai/khoj/blob/master/docker-compose.yml)
- Research loop defaults to `max_iterations: int = 5`. — [research.py](https://github.com/khoj-ai/khoj/blob/master/src/khoj/routers/research.py)

### Gaps
- Citation verification, critics, injection defence, token budget, benchmark for research quality: not found. MCP server mode (vs client): not found.

## 9. Vane (formerly Perplexica, ItzCrazyKns)

### Takeaway
An answering engine with a "Quality" research mode, not a long-report harness. Easiest keyless local setup (bundled SearXNG).

### Cited Findings
- `ItzCrazyKns/Perplexica` now resolves to `ItzCrazyKns/Vane`. MIT; 38,632 stars; v1.12.2 2026-04-10; commit 2026-12-01. — [API](https://api.github.com/repos/ItzCrazyKns/Vane)
- Speed, Balanced and Quality modes; web, discussions, academic sources; file upload; history stored locally; bundled SearXNG. — [README](https://github.com/ItzCrazyKns/Vane/blob/master/README.md)
- Providers in source: Anthropic, Gemini, Groq, Lemonade, LM Studio, Ollama, OpenAI (configurable Base URL), local transformers. No OpenRouter provider. — [providers](https://github.com/ItzCrazyKns/Vane/tree/master/src/lib/models/providers)
- `POST /api/search` takes a chat and an embedding model per request. — [SEARCH.md](https://github.com/ItzCrazyKns/Vane/blob/master/docs/API/SEARCH.md)
- Flow: classify → research and widgets in parallel → cited answer. — [architecture](https://github.com/ItzCrazyKns/Vane/blob/master/docs/architecture/README.md)

### Gaps
- Verification, injection defence, cost limits, MCP, benchmark: not found.

## 10. dzhng/deep-research

### Takeaway
A minimal recursive breadth/depth reference implementation; no commits since April 2026; needs Firecrawl.

### Cited Findings
- MIT; 19,998 stars; last commit 2026-04-11; no releases. — [API](https://api.github.com/repos/dzhng/deep-research)
- SERP queries → learnings + directions → recurse → Markdown report (`report.md`/`answer.md`). — [README](https://github.com/dzhng/deep-research/blob/main/README.md)
- Needs `FIRECRAWL_KEY` (self-host via `FIRECRAWL_BASE_URL`); `OPENAI_ENDPOINT` + `CUSTOM_MODEL` for OpenRouter or local; single model for all steps. — [README](https://github.com/dzhng/deep-research/blob/main/README.md), [providers.ts](https://github.com/dzhng/deep-research/blob/main/src/ai/providers.ts)
- CLI plus `POST /api/research`. — [api.ts](https://github.com/dzhng/deep-research/blob/main/src/api.ts)

### Gaps
- Verification, injection defence, store, cost limits, benchmark: not found.

## 11. Hugging Face Open Deep Research (smolagents example)

### Takeaway
An example directory inside a maintained library, built to score on GAIA (browse-and-answer), not to write reports.

### Cited Findings
- smolagents: Apache-2.0, 30,944 stars, v1.26.1 2026-12-16. — [API](https://api.github.com/repos/huggingface/smolagents)
- Code-writing manager agent plus a text web-browser search agent and file inspector; search needs SerpApi or Serper. Claims 55% pass@1 on GAIA validation vs 67% for OpenAI Deep Research (self-measured). — [example README](https://github.com/huggingface/smolagents/blob/main/examples/open_deep_research/README.md), [run.py](https://github.com/huggingface/smolagents/blob/main/examples/open_deep_research/run.py)
- `run.py --model-id` goes through `LiteLLMModel`; library documents OpenRouter via `api_base`, plus Ollama and MCP tools. — [README](https://github.com/huggingface/smolagents/blob/main/README.md)

### Gaps
- Citations/verification, source store, budgets: not found. Date of the GAIA result not checked.

## 12. Jina node-DeepResearch

### Takeaway
A token-budgeted search–read–reason loop for hard questions with citations; tied by default to Jina's hosted Reader/search.

### Cited Findings
- Apache-2.0; 5,265 stars; v1.4.0 2025-02-12; commit 2026-11-13. — [API](https://api.github.com/repos/jina-ai/node-DeepResearch)
- Defaults: `llm_provider: gemini`, `search_provider: jina`; providers in config are gemini and openai, with per-tool temperature/maxTokens. Brave and Serper keys exist. — [config.json](https://github.com/jina-ai/node-DeepResearch/blob/main/config.json)
- Local LLM via `OPENAI_BASE_URL` (Ollama, LM Studio); README uses Jina Reader for search and reading. — [README](https://github.com/jina-ai/node-DeepResearch/blob/main/README.md)
- Token budget: default 1,000,000, CLI `--token-budget`; 85% for the regular phase. — [agent.ts](https://github.com/jina-ai/node-DeepResearch/blob/main/src/agent.ts), [cli.ts](https://github.com/jina-ai/node-DeepResearch/blob/main/src/cli.ts)
- Has an evaluator tool, footnote citations and an OpenAI-compatible server. — [README](https://github.com/jina-ai/node-DeepResearch/blob/main/README.md), [src/tools](https://github.com/jina-ai/node-DeepResearch/tree/main/src/tools)

### Gaps
- OpenRouter mention, SearXNG, source store, injection defence: not found.

## 13. Other candidates seen (metadata only, not reviewed)

### Takeaway
A few others worth a second pass; only metadata (and for MiroFlow a README grep) was checked.

### Cited Findings
- `Alibaba-NLP/DeepResearch` (Tongyi): Apache-2.0, 20,227 stars, last push 2026-02-27; mainly a 30B model plus agent; 40.46 on DeepResearch Bench. — [API](https://api.github.com/repos/Alibaba-NLP/DeepResearch), [leaderboard.csv](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard/blob/main/data/leaderboard.csv)
- `MiroMindAI/MiroFlow`: Apache-2.0, 3,166 stars, last push 2026-07-06; uses OpenRouter keys; vendor claims top results on GAIA, HLE, xBench and others. — [README](https://github.com/MiroMindAI/MiroFlow/blob/main/README.md)
- `MODSetter/SurfSense`: Apache-2.0, 17,547 stars, pushed 2026-12-22; described as an air-gapped NotebookLM alternative. — [API](https://api.github.com/repos/MODSetter/SurfSense)
- `qx-labs/agents-deep-research`: Apache-2.0, 800 stars, last push 2025-12-27. — [API](https://api.github.com/repos/qx-labs/agents-deep-research)

### Gaps
- None of these four were assessed for models, verification, persistence or headless use.
