# Novel open-source deep-research harnesses (2026)

All repo facts were read on 2026-12-22. Nothing was cloned, installed or run. "In code" below means I saw the file, function or config in the public repo. It does not mean I audited or executed it. Baseline for comparison: jordan-gibbs/hyperresearch, as described in the task.

## Which 2026 projects bring a new mechanism?

### Takeaway
Seven are worth reporting: mole, LongCat-DeepResearch, Optimist Deep Research, DAGent, AgentCPM-Report, Arbor and XScientist. Of these, mole is the closest like-for-like alternative to hyperresearch with a genuinely different control model (budget ledger plus quote-gated claim graph). None has independent quality evidence showing it beats hyperresearch.

### Cited Findings
Shortlist, in order of relevance to "local, open, bring your own models":

| Rank | Project | New idea | Fit |
|---|---|---|---|
| 1 | [lajosdeme/mole](https://github.com/lajosdeme/mole) | Code-enforced budget, quote-gated claims, contradiction graph | Report research; web search needs a paid-API key |
| 2 | [meituan-longcat/LongCat-DeepResearch](https://github.com/meituan-longcat/LongCat-DeepResearch) | Planner panel plus judge, then guarded patch revision | Report research; you write the backend |
| 3 | [gihanpanapitiya/optimist_research](https://github.com/gihanpanapitiya/optimist_research) | Explicit mutable research state, per-role models | Literature research; very young (0 stars) |
| 4 | [hanwenliu6825/DAGent](https://github.com/hanwenliu6825/DAGent) | Task DAG grown from reported confidence | Research code for a paper |
| 5 | [OpenBMB/AgentCPM (AgentCPM-Report)](https://github.com/OpenBMB/AgentCPM/tree/main/AgentCPM-Report) | Evolving outline driven by a state-machine router | Fully local 8B model |
| 6 | [RUC-NLPIR/Arbor](https://github.com/RUC-NLPIR/Arbor) | Hypothesis tree with held-out merge gate | Experiment optimisation, not report writing |
| 7 | [smileformylove/XScientist](https://github.com/smileformylove/XScientist) | Git-like evidence history, including failed branches | Autonomous study protocol |

Smaller or narrower finds:
- [yoloshii/gigaxity-deep-research](https://github.com/yoloshii/gigaxity-deep-research): MCP server with SearXNG and other sources fused by rank fusion (RRF), citation binding and a quality gate; MIT, 69 stars, 1 contributor, last commit 2026-12-22. A `local-inference` branch swaps OpenRouter for vLLM, SGLang or llama.cpp ([README](https://github.com/yoloshii/gigaxity-deep-research)).
- [liuqi6777/OpenSaC](https://github.com/liuqi6777/OpenSaC): "search as code" SDK, where the agent composes search, fetch, rerank and extract in Python; MIT, 5 stars, 1 contributor, last commit 2026-10-10 ([paper](https://arxiv.org/abs/2610.25779)). It is a library, not a report harness.
- [jkudish/librarium](https://github.com/jkudish/librarium): fans one question out to many search and deep-research APIs and saves each answer, citation and cost as a resumable run; MIT, 137 stars, 5 contributors, last commit 2026-12-16 ([README](https://github.com/jkudish/librarium)).

### Inferences
- The most useful ideas to borrow into hyperresearch are mole's pre-call budget reservation and LongCat's deterministic "did this edit lose a citation or number" guard.
- I found no serious 2026 harness built on a multi-model council for research with a usable licence and evidence of activity. karpathy/llm-council is from 2025 and has no licence.

### Gaps
- The search was not exhaustive. GitHub topic search was cut off once by a shared rate limit, and Hugging Face, Reddit and awesome-lists were barely covered.
- Test-time diffusion drafting: I found no 2026 implementation with an open-source licence (see the failures section).

## What exactly is each mechanism, and is it in the public code?

### Takeaway
The main mechanisms of mole, LongCat, DAGent, AgentCPM-Report and Arbor are visible in source files. XScientist's and several paper claims I only saw in the README or abstract.

### Cited Findings

**mole**
- Pipeline: planner splits the question into sub-questions; executors search, fetch and mine claims; a verifier pairs related claims, adjudicates them into a claim graph and re-reads a sample against sources; output is synthesised only from surviving claims — [README](https://github.com/lajosdeme/mole)
- Quote gate is in code: `FindQuote` tries an exact match, then a whitespace-insensitive one, returns the source's own text, and enforces a minimum length — [quote.go](https://github.com/lajosdeme/mole/blob/main/internal/actors/quote.go)
- Budget ledger and claim verification exist as code (`internal/budget/ledger.go`, `internal/verifier/`) — [repo](https://github.com/lajosdeme/mole/tree/main/internal)
- Contradictions spawn follow-up sub-questions; local CSV/JSON data is analysed with templated SQL so only aggregates leave the machine — [README](https://github.com/lajosdeme/mole)
- "Toolkit mode": your coding agent's model does the reasoning while mole supplies quote checking, pair retrieval, merging and SQL — [README](https://github.com/lajosdeme/mole)
- Self-reported numbers: 0% budget overshoot, 80% grounding rate, contradiction precision 51% (single judgement) or 70% (two agreeing) — vendor claim, [README](https://github.com/lajosdeme/mole)

**LongCat-DeepResearch**
- Multiple planners, then a judge merges, a critic finds gaps and a reviser emits an executable "ResearchSpec"; sections are researched in separate contexts; a global editor diagnoses and local editors patch sections without regenerating the report — [README](https://github.com/meituan-longcat/LongCat-DeepResearch)
- In code: `integrity.py` has deterministic regression guards that extract URLs, numbers, citation attributions and table structure and reject patches that lose them unless a delete was authorised — [integrity.py](https://github.com/meituan-longcat/LongCat-DeepResearch/blob/main/longcat_deepresearch/integrity.py)
- Only the harness is released. The training pipeline, datasets, rubrics and trajectories are not — [README](https://github.com/meituan-longcat/LongCat-DeepResearch)
- Claimed DeepResearchBench 55.25 vs ChatGPT-DeepResearch 54.95, using Meituan's own enhanced model; vendor claim, not isolating harness quality — [README](https://github.com/meituan-longcat/LongCat-DeepResearch), [report](https://arxiv.org/abs/2609.36071)

**Optimist Deep Research**
- Iterative evidence acquisition over an explicit mutable research state on LangGraph, with planner, query, screening, reader, snowballing, synthesis and critic nodes — [README](https://github.com/gihanpanapitiya/optimist_research), [nodes](https://github.com/gihanpanapitiya/optimist_research/tree/main/optimistresearch/nodes)
- Citations are document IDs: the prompt forbids inventing them and the reference builder warns on unknown IDs. I saw no verbatim quote check — [report.py](https://github.com/gihanpanapitiya/optimist_research/blob/main/optimistresearch/nodes/report.py)

**DAGent**
- The orchestrator grows a task DAG one batch at a time, conditioned on the confidence and uncertainties each node reports — [README](https://github.com/hanwenliu6825/DAGent)
- In code: `QueryDoc` carries `confidence` and `uncertainties`, alongside `TaskNode` and `TaskDAG` classes — [dagent.py](https://github.com/hanwenliu6825/DAGent/blob/main/agents/dagent.py)
- The paper also has a training method (DAGRPO) that needs a verl fork marked "coming soon" — [README](https://github.com/hanwenliu6825/DAGent)

**AgentCPM-Report**
- In code: a pipeline loop of up to 140 steps with a state router switching between initial plan, search and write; a separate prompt picks one outline section to expand (`extend-plan`) or does nothing — [pipeline YAML](https://github.com/OpenBMB/AgentCPM/blob/main/AgentCPM-Report/examples/AgentCPM-Report.yaml), [extend-plan prompt](https://github.com/OpenBMB/AgentCPM/blob/main/AgentCPM-Report/prompts/surveycpm_extend_plan.jinja)
- Comes with an 8B model (MiniCPM4.1 base), UltraRAG, vLLM and Milvus in docker-compose; llama.cpp variant for CPU; users upload and index local files — [README](https://github.com/OpenBMB/AgentCPM/blob/main/AgentCPM-Report/README.md)

**Arbor**
- A Coordinator keeps a persistent hypothesis ("Idea") tree; executors implement one idea each in a git worktree; gains merge only if they clear a margin on a held-out split — [README](https://github.com/RUC-NLPIR/Arbor)
- In code: tree with add, prune, pending-leaf and `is_improvement` operations — [idea_tree.py](https://github.com/RUC-NLPIR/Arbor/blob/main/src/coordinator/idea_tree.py)
- "Beats Claude Code and Codex by 2.5x" is a vendor claim about benchmark optimisation — [README](https://github.com/RUC-NLPIR/Arbor), [paper](https://arxiv.org/pdf/2606.11926)

**XScientist**
- Local-first, git-like protocol that keeps decisions, failed branches and evidence so a study can be inspected or continued — [paper abstract](https://arxiv.org/abs/2607.12301). Not traced into source files.

**Paper mechanisms with code, not promoted to the shortlist**
- DiffResearch: diffusion language models as the backbone; `dFast` reads intermediate denoising states to get search subqueries early; reports about 6x lower latency with similar quality. No licence file — [repo](https://github.com/CTLab-ITMO/DiffResearch), [paper](https://arxiv.org/abs/2610.28909). Note this is not test-time-diffusion drafting over the report.
- VeriGraph: evidence DAG for data-analytic agents; Apache-2.0, 11 stars, last commit 2026-06-15 — [repo](https://github.com/RUC-NLPIR/VeriGraph), [paper](https://arxiv.org/abs/2606.16603)

### Inferences
- LongCat's "targeted revision" resembles hyperresearch's patch-only edits. The new part is the planner panel and the deterministic no-loss guard.
- Arbor and XScientist answer a different job (research by experiment) from hyperresearch (research by reading).

### Gaps
- EviGraph (typed claim graph, [arXiv 2608.04738](https://arxiv.org/abs/2608.04738)): no code link seen.
- DeepRewind ([arXiv 2609.36344](https://arxiv.org/abs/2609.36344), repairing premature commitments): no own repo found in the PDF.
- A multimodal harness paper ([arXiv 2605.29861](https://arxiv.org/abs/2605.29861)) links SnowNation101/Ptah, which returned 404 on 2026-12-22.

## For each serious candidate: licence, local use, models, search, verification, store, interfaces, limits, activity

### Takeaway
mole has the best spread of operational features (MCP, hard budget, per-role models, exportable sessions). Optimist is the easiest to run fully on Ollama. None of the shortlist offers all of keyless web search, verbatim quote checking and a reusable markdown vault.

### Cited Findings

**Activity and licence** (stars, contributors and last commit from the GitHub API, 2026-12-22; licence from the LICENSE file)

| Repo | Licence | Stars | Contrib. | Created / last commit |
|---|---|---|---|---|
| [mole](https://github.com/lajosdeme/mole/blob/main/LICENSE) | Apache-2.0 | 324 | 3 | 2026-08-01 / 2026-11-08 |
| [LongCat](https://github.com/meituan-longcat/LongCat-DeepResearch/blob/main/LICENSE) | MIT | 34 | 2 | 2026-09-22 / 2026-12-17 |
| [optimist_research](https://github.com/gihanpanapitiya/optimist_research/blob/HEAD/LICENSE) | Apache-2.0 | 0 | 1 | 2026-10-16 / 2026-10-24 |
| [DAGent](https://github.com/hanwenliu6825/DAGent/blob/HEAD/LICENSE) | Apache-2.0 | 7 | 1 | 2026-05-07 / 2026-10-01 |
| [AgentCPM](https://github.com/OpenBMB/AgentCPM/blob/main/LICENSE) | Apache-2.0 | 837 | 9 | 2026-01-08 / 2026-10-22 |
| [Arbor](https://github.com/RUC-NLPIR/Arbor/blob/main/LICENSE) | Apache-2.0 | 1174 | 14 | 2026-05-31 / 2026-11-03 |
| [XScientist](https://github.com/smileformylove/XScientist/blob/main/LICENSE) | Apache-2.0 (README badge says "Apache-2.0 AND MIT" for the distribution) | 130 | 5 | 2026-04-23 / 2026-12-13 |

mole has a CLA for code contributions ([README](https://github.com/lajosdeme/mole)).

**mole**
- Single static Go binary with SQLite; any OpenAI-compatible endpoint including Ollama, llama.cpp, vLLM; `mole config set llm.provider openai-compatible` and `llm.base-url` — [README](https://github.com/lajosdeme/mole)
- OpenRouter, quoting the README: "This is also what makes an aggregator like OpenRouter work: point `base_url` and `model` at it, declare the rates for the models you use" — [README](https://github.com/lajosdeme/mole)
- Per role: `strong`, `cheap`, `verifier`, `report`, each with its own provider, key, base URL and model — [config.go](https://github.com/lajosdeme/mole/blob/main/internal/config/config.go)
- Web search is **Brave or Tavily only** (key needed; no SearXNG); academic search uses Crossref, OpenAlex, arXiv, PubMed — [config.go](https://github.com/lajosdeme/mole/blob/main/internal/config/config.go), [README](https://github.com/lajosdeme/mole)
- Verification: verbatim quote check, sample re-grounding, contradiction detection — [README](https://github.com/lajosdeme/mole). I saw no retraction check.
- Store: SQLite sessions; `mole export` to one JSON document; `mole ask` for follow-ups over stored claims — [README](https://github.com/lajosdeme/mole)
- Headless: CLI (`--json`), MCP via `mole serve` and `mole-mcp` — [README](https://github.com/lajosdeme/mole)
- Limits: required `--usd` or `--tokens`, plus `--timeout`, `--max-sources`, `--max-depth`, `--max-leads`, `--max-tool-calls`; localhost models are priced at zero but token-counted — [README](https://github.com/lajosdeme/mole)

**LongCat-DeepResearch**
- Python 3.10+, standard library only. You supply `llm`, `web_search`, `web_fetch` methods; no hosted backend bundled — [README](https://github.com/meituan-longcat/LongCat-DeepResearch)
- Models: `llm` takes OpenAI Chat Completions requests; model name set with `DR_MODEL`. Local or OpenRouter use is possible only through your adapter; no OpenRouter config line exists in the README — [README](https://github.com/meituan-longcat/LongCat-DeepResearch)
- Per-role models: none documented (one `DR_MODEL`) — [README](https://github.com/meituan-longcat/LongCat-DeepResearch). Token caps and tool-round limits per stage are in config — [config.py](https://github.com/meituan-longcat/LongCat-DeepResearch/blob/main/longcat_deepresearch/config.py)
- Store: intermediate artifacts and `report_final.md` per run directory; CLI scripts and Python API; no MCP documented — [README](https://github.com/meituan-longcat/LongCat-DeepResearch)
- The README itself warns reports "may contain unsupported claims, incorrect citations" — [README](https://github.com/meituan-longcat/LongCat-DeepResearch)

**Optimist Deep Research**
- Ollama fully local, with `ollama:<model>` per role in YAML (planner, intent, query, screener, reader and more); providers openai, anthropic, google, ollama — [README](https://github.com/gihanpanapitiya/optimist_research), [llm.py](https://github.com/gihanpanapitiya/optimist_research/blob/main/optimistresearch/llm.py)
- OpenRouter: **not documented**. No mention found in README or config — [README](https://github.com/gihanpanapitiya/optimist_research)
- Six literature sources; the README's source table marks Tavily web search as needing a key — [README](https://github.com/gihanpanapitiya/optimist_research)
- Store: on-disk corpus (`store/corpus.py`); CLI and MCP server (`optimistresearch-mcp`) — [README](https://github.com/gihanpanapitiya/optimist_research)
- Limits: document, search-operation, iteration and snowball budgets (e.g. `max_documents_read: 100`, `max_search_operations: 60`); no token or dollar cap seen — [config.py](https://github.com/gihanpanapitiya/optimist_research/blob/main/optimistresearch/config.py)

**DAGent**
- "Any OpenAI-compatible endpoint; the paper used OpenRouter": `export OPENAI_BASE_URL="https://openrouter.ai/api/v1"`; search needs a Serper key — [README](https://github.com/hanwenliu6825/DAGent)
- vLLM is used for the training setup — [README](https://github.com/hanwenliu6825/DAGent)

**AgentCPM-Report**
- Local vLLM (llama.cpp for CPU) with a local document index; claims fully offline operation — [README](https://github.com/OpenBMB/AgentCPM/blob/main/AgentCPM-Report/README.md)
- Code keeps a citation registry that assigns IDs to retrieved passages — [custom.py](https://github.com/OpenBMB/AgentCPM/blob/main/AgentCPM-Report/servers/custom/src/custom.py)
- OpenRouter and live web search: not confirmed for AgentCPM-Report.

**Arbor**
- LiteLLM backend: "DeepSeek, Gemini, Qwen, vLLM, Ollama ... Anything OpenAI-compatible. Set `base_url`" — [configuration.md](https://github.com/RUC-NLPIR/Arbor/blob/main/docs/configuration.md)
- The OpenAI-compatible client handles OpenRouter's `reasoning` field; I found no OpenRouter setup line — [openai_compat.py](https://github.com/RUC-NLPIR/Arbor/blob/main/src/core/llm/openai_compat.py)
- Keyless literature and web search (alphaXiv plus web); cycle and time budgets; CLI, dashboard, Claude Code/Codex skills — [README](https://github.com/RUC-NLPIR/Arbor), [configuration.md](https://github.com/RUC-NLPIR/Arbor/blob/main/docs/configuration.md)

**XScientist**
- `openai-compatible` provider "covers local Ollama and compatible services such as DeepSeek, Gemini, OpenRouter, and custom endpoints"; configure with `--base-url` — [README](https://github.com/smileformylove/XScientist)
- Search routes include YouTube, Brave, SearXNG and Semantic Scholar; content-addressed local store; token budgets on evidence context; machine claims stay "unverified" until checked — [README](https://github.com/smileformylove/XScientist)

### Inferences
- For "my own LLM mix through OpenRouter", mole is the strongest of the set: it documents OpenRouter and routes four roles independently. You must declare per-model rates to use `--usd`.
- For "nothing leaves the box", AgentCPM-Report or Optimist with Ollama are the candidates; Optimist's web layer still needs Tavily unless you disable or replace it.
- Adding SearXNG to mole looks like a contained change, since search is already behind a provider setting.

### Gaps
- Per-role model choice for Arbor, DAGent and XScientist: not verified.
- Independent evaluations: none found for any shortlisted project. The only outside signal I checked is a [Show HN for mole](https://news.ycombinator.com/item?id=49303046) (100 points, 14 comments, 2026-08-14); the comments read were not quality tests. Hacker News search returned no story for Arbor or LongCat on the queries tried.
- Whether Optimist's OpenAI provider honours `OPENAI_BASE_URL` for OpenRouter was not verified.

## Which popular-looking candidates fail the requirements, and why?

### Takeaway
The common failures are no licence, a non-open licence, a hard dependency on cloud models, or being a different kind of tool.

### Cited Findings
Stars and dates from the GitHub API, 2026-12-22.

| Project | Why it fails |
|---|---|
| [karpathy/llm-council](https://github.com/karpathy/llm-council) (27,854 stars) | No LICENSE; last commit 2025-11-22 |
| [karpathy/autoresearch](https://github.com/karpathy/autoresearch) (102,748 stars) | No LICENSE detected; ML training loop, not document research |
| [TIGER-AI-Lab/OpenResearcher](https://github.com/TIGER-AI-Lab/OpenResearcher) (1,304) | No LICENSE detected; a trajectory-synthesis pipeline for training |
| [VectorSpaceLab/general-agentic-memory](https://github.com/VectorSpaceLab/general-agentic-memory) (872) | No LICENSE detected; a memory system |
| [himovo/movo](https://github.com/himovo/movo) (884) | Custom "MOVO Community License", not an OSI licence |
| [fdb02983rhy/TTD-DR-Dify](https://github.com/fdb02983rhy/TTD-DR-Dify) (6) | Test-time diffusion on Dify, but licensed "MIT + NO CLAUDE License (MITNC-1.0)", a use restriction |
| [LunonAI/lunon-deep-research](https://github.com/LunonAI/lunon-deep-research) (84) | MIT, but the model stack is Claude Opus 4.8 and GPT-5.5 plus OpenRouter models, with Exa/Jina; no local path documented |
| [sheikhamir1/deep-research-agent](https://github.com/sheikhamir1/deep-research-agent) (0) | Claim ledger, but NVIDIA NIM specific with one model for every task; README says "Not offline" |
| [Chirag-agg/Research_Agent](https://github.com/Chirag-agg/Research_Agent) (1) | "Evidence graph", but setup lists cloud LLM keys (Gemini, OpenRouter, Together, Cerebras) and Firebase persistence |
| [dhe-cruzer69/Atlasx3](https://github.com/dhe-cruzer69/Atlasx3) (1) | README describes a claim graph; I found no source files (.py/.ts/.go/.rs) in the tree |
| [chiragborse1/deep-research-harness](https://github.com/chiragborse1/deep-research-harness) (0) | Apache-2.0 with a "veracity ledger" and durable state, but 2 commits, last 2026-09-29; unproven |
| [adrianpuiu/deep-research-harness](https://github.com/adrianpuiu/deep-research-harness) (0) | No LICENSE; search is Exa MCP |
| [Ignoramus0817/FS-Researcher](https://github.com/Ignoramus0817/FS-Researcher) (40) | No LICENSE; needs Serper and Jina; last commit 2026-04-21 |
| [CTLab-ITMO/DiffResearch](https://github.com/CTLab-ITMO/DiffResearch) (43) | No LICENSE file |
| [Pureeeee/MedResearch](https://github.com/Pureeeee/MedResearch) (0) | No LICENSE |
| [jkudish/librarium](https://github.com/jkudish/librarium) (137) | MIT and good provenance, but it calls paid research/search APIs; its summariser client supports only OpenAI, Gemini and Perplexity ([llm-client.ts](https://github.com/jkudish/librarium/blob/main/src/commands/llm-client.ts)) |
| [CYFARE/Mariana-Studio](https://github.com/CYFARE/Mariana-Studio) (63) | AGPL model-training and agent studio, not a deep-research harness |
| [MiroMindAI/MiroFlow](https://github.com/MiroMindAI/MiroFlow) (3,166) | Apache-2.0, but last commit 2026-01-30; no substantial 2026 update seen |

Not assessed in depth, though popular and in the neighbourhood: [EvoScientist](https://github.com/EvoScientist/EvoScientist) (Apache-2.0, 5,068 stars, 81 contributors, lists OpenRouter, Ollama and vLLM in its README; a general self-evolving AI-scientist agent), [AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw) (MIT, 15,107), [DeepScientist](https://github.com/ResearAI/DeepScientist) (Apache-2.0, 3,492), [AutoSci](https://github.com/PKU-DAIR/AutoSci) (MIT, 1,757), [Luxas](https://github.com/Muuuun/luxas) (MIT, 1,176), [Xcientist](https://github.com/OpenDFM/Xcientist) (MIT, 73), [Salesforce EDR](https://github.com/SalesforceAIResearch/enterprise-deep-research) (Apache-2.0, 1,227, created 2025).

### Inferences
- "Public repo" is often not "open source": several prominent 2026 research repos ship without any licence, so reuse rights are not granted.

### Gaps
- EvoScientist and the other autonomous-scientist frameworks could matter if the goal widens from report research to running experiments; they need their own pass.
