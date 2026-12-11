# Knowledge layer: systems and patterns (ticket 22)

Researched 2026-12-10. Facts carry a URL.
`[V]` = vendor claim, not independently checked.
`unknown` = not found in a source.
Repo stats read from the GitHub API on 2026-12-10.

---

## TL;DR

1. **Heavy graph-RAG is costly to index and mostly not needed** for a few domain files.
2. **Plain markdown + local hybrid search** (BM25 + vectors) fits the charter best.
3. **Graphiti** is the one graph option with real temporal validity and provenance.
4. Context packs and "start empty" agents are the **documented norm** (Anthropic, Claude Code, Gas Town, Paperclip).
5. Limits are enforced by **you**: the API only errors when full.

---

## 1. Comparison table

| System | Stores | Local-first | Query | Licence | Last push / stars |
|---|---|---|---|---|---|
| GraphRAG | LLM-built entity graph + reports | files, yes | CLI, Python | MIT | 2026-12-10 / 37.0k |
| LightRAG | graph + vector + KV | yes (defaults are files) | REST, WebUI, MCP, CLI | MIT | 2026-12-10 / 41.1k |
| Graphiti | bi-temporal graph | yes (FalkorDB/Neo4j) | MCP, REST | Apache-2.0 | 2026-12-09 / 33.4k |
| Zep (CE) | graph | CE deprecated | n/a | Apache-2.0 | cloud only now |
| Cognee | graph + vector + relational | yes, CPU ok | CLI, REST, MCP, SDK | Apache-2.0 | 2026-12-10 / 33.9k |
| Mem0 | vectors + BM25 + entity links | yes (Docker) | CLI, SDK, REST, MCP | Apache-2.0 | 2026-12-09 / 70.3k |
| Letta | git-backed md files (MemFS) | yes | CLI, server, SDK | Apache-2.0 | letta 2026-10-18; letta-code 2026-12-10 |
| LangMem | LangGraph store (Postgres) | needs DB | Python only | MIT | 2026-12-08 / 1.8k |
| Hindsight | Postgres + pgvector, 4 parallel retrievals | yes | REST, MCP, CLI | MIT | 2026-12-10 / 69.0k |
| Basic Memory | markdown files + SQLite | yes | MCP | AGPL-3.0 | 2026-12-09 / 4.9k |
| qmd | markdown index, SQLite | yes, offline | CLI, SDK, MCP | MIT | 2026-12-05 / 32.0k |
| claude-mem | SQLite FTS5 + Chroma | yes | MCP | Apache-2.0 | 2026-12-10 / 122k |
| Neo4j llm-graph-builder | Neo4j graph | needs Neo4j | FastAPI, UI | Apache-2.0 | 2026-12-10 / 5.3k |
| Beads | Dolt SQL, dependency graph | yes | CLI | MIT | stars: unknown (API fetch failed) |

Releases (latest seen):

| System | Release |
|---|---|
| GraphRAG | v3.3.0, 2026-10-08 |
| LightRAG | v1.5.9rc2, 2026-12-09 |
| Graphiti | mcp-v1.1.5, 2026-11-24 |
| Cognee | v1.6.12, 2026-12-04 |
| Mem0 | v2.2.1, 2026-09-25 |
| Letta | 0.16.8, 2026-05-14 |
| Hindsight | v1.3.1, 2026-12-02 |
| Basic Memory | v1.1.0, 2026-12-06 |
| claude-mem | v17.3.2, 2026-12-09 |

Source for all rows: GitHub API `https://api.github.com/repos/<owner>/<repo>` and `/releases`.

---

## 2. Per-system notes

### GraphRAG (Microsoft)

- **Status:** "largely in maintenance mode"; no new features.
  `https://github.com/microsoft/graphrag`
- **Cost:** README warns indexing "can be an expensive operation".
  Same URL.
- **Index cost figures:** one write-up puts original GraphRAG at ~$1,544 per
  1M tokens vs ~$1.45 for vector RAG `[V]` (Microsoft LazyGraphRAG benchmark,
  as relayed by a search summary; primary page not read).
  `https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/graphrag-costs-explained-what-you-need-to-know/4207978`
- **Independent:** a 2026 paper says VectorRAG beats standard GraphRAG and is
  "almost as good" as SOTA graph methods "for a fraction of the cost".
  `https://arxiv.org/abs/2603.29875`
- **Provenance, decay, conflict, deletion, local models:** unknown from sources read.
- **Fit:** poor. Batch indexer, no memory semantics.

### LightRAG

- **Storage:** NetworkX / Neo4j / Memgraph (graph); NanoVectorDB / Milvus /
  Qdrant / Postgres (vector). Defaults are in-memory with file persistence,
  "suitable only for testing".
- **Query:** local, global, hybrid, naive, mix. REST API, WebUI, MCP, CLI.
- **Models:** Ollama and any OpenAI-compatible endpoint. Claims good quality
  "even when paired with a 30B open-source LLM" `[V]`.
- **Ops:** incremental insert, selective delete, citation support.
- **Cost, third-party:** LightRAG indexing used fewer tokens than GraphRAG
  and HippoRAG2 (about 0.6-0.8M input vs 1.1-1.7M). Source: search summary of
  an academic comparison; exact paper not verified.
- **Source:** `https://github.com/HKUDS/LightRAG`
- **Fit:** the practical graph-RAG for a local box. Still needs an LLM pass per chunk.

### Graphiti (Zep)

- **Stores:** temporal knowledge graph on Neo4j, FalkorDB, Amazon Neptune, or
  embedded Relate.
- **Correctness (best of the set):**
  - bi-temporal facts with validity windows;
  - old facts are "invalidated, not deleted";
  - every fact traces to source episodes ("full lineage").
- **Ingest:** text and JSON episodes. Concurrent ingestion supported.
- **Query:** MCP server (`add_memory`, `search_nodes`, `search_memory_facts`,
  `delete_episode`, `get_status`) and FastAPI REST. `group_id` isolates namespaces.
- **Models:** needs structured output. Ollama works via OpenAI-compatible
  endpoint with `structured_output_mode: "json_object"`. Docs warn small local
  models "frequently emit JSON that doesn't match".
- **Security:** MCP server is "a reference implementation" with no auth and no
  prompt-injection protection.
- **Sources:** `https://github.com/getzep/graphiti`,
  `https://raw.githubusercontent.com/getzep/graphiti/main/mcp_server/README.md`
- **Zep CE:** deprecated; Zep now focuses open source on Graphiti.
  `https://help.getzep.com/ce-deprecation-notice` (search result; page itself returned 404 when fetched).
- **Hardware needs:** unknown (not stated).

### Cognee

- **Stores:** graph + vector + relational. Since v1.6.0 the whole layer can
  run on one Postgres with pgvector.
- **Ingest:** documents, code, conversations, DB records, ticket exports;
  connectors for Slack, Asana, Granola. Imports from Mem0, Letta, Zep, Graphiti.
- **Query:** `cognee-cli remember/recall/forget`, REST `/api/v1`, MCP (port 8001), SDKs.
  Claude Code and Codex plugins.
- **Models:** any provider incl. Ollama. Works with no LLM key using local
  GLiNER extraction and a local embedding model on CPU.
- **Correctness:** `forget` for deletion, dedup, `improve` distils session lessons.
  Temporal validity: **not documented** in the page read.
- **Source:** `https://github.com/topoteretes/cognee`
- **Fit:** broadest ingest. Young and fast-moving (v1.6.12).

### Mem0

- **Stores:** vector + BM25 + entity links; scopes user / session / agent.
- **v3 change:** "ADD-only extraction": no UPDATE or DELETE overwrite.
  Memories accumulate. Conflict handling is therefore retrieval-time, not write-time.
- **Defaults:** OpenAI `gpt-5-mini`, `text-embedding-3-small`; customizable.
- **Query:** CLI, Python/npm SDK, REST, MCP/skills for Claude Code and others.
- **Claims:** LoCoMo 92.5, LongMemEval 94.4 `[V]`.
- **Source:** `https://github.com/mem0ai/mem0`
- **Fit:** personal-chat memory. Weak on audit and provenance.

### Letta (MemGPT lineage)

- **Now:** main repo points to `letta-code`; V1 server code is in an `archive`
  branch. `https://github.com/letta-ai/letta`
- **MemFS:** memory is **git-backed markdown files** with YAML frontmatter.
  "Every memory edit is committed." Root files load into the system prompt each
  turn. Subdirectories with `MEMORY.md` stay out of context until opened.
  A "dreaming" subagent edits via git worktrees without blocking.
  No built-in semantic index; optional QMD mod.
  `https://docs.letta.com/concepts/memfs`
- **Fit:** closest in shape to the charter's "domain files". The idea is
  reusable without adopting the runtime.

### LangMem

- Background memory manager over LangGraph store. Postgres for production.
- Python API only. No MCP or CLI found in docs read.
- Stars 1.8k, last push 2026-12-08, no GitHub releases.
- `https://github.com/langchain-ai/langmem`
- **Fit:** only if on LangGraph. We are not.

### Hindsight

- **Stores:** Postgres + pgvector (or embedded pg0). Memory banks per
  user/agent/project.
- **Recall:** four parallel strategies (vector, BM25, graph, temporal),
  merged by rank fusion and a cross-encoder rerank.
- **Correctness:** beliefs are "strengthened, weakened or extended", not
  silently replaced. Supporting quotes and proof counts kept.
  Optional per-bank scan for **45 PII/secret patterns** on retain.
- **Interface:** REST + MCP per bank (`http://localhost:8888/mcp/{bank_id}/`).
- **Models:** 25+ providers incl. Ollama and llama.cpp; optional small
  self-hosted models (0.8B, 114M, 384-d embed).
- **Claims:** state-of-the-art LongMemEval, "independently reproduced" `[V]`.
- **Source:** `https://github.com/hindsightai/hindsight`
- **Fit:** strongest memory-correctness features that also run local. 6 weeks old at 69k stars (created 2025-10-30): treat maturity as unproven.

### Basic Memory

- Markdown files + local SQLite index. Humans and agents edit the same files.
- MCP tools: write/read/edit/move/delete, search (hybrid), graph traversal via
  wikilinks, schema validation. Local FastEmbed embeddings.
- **Licence AGPL-3.0**: matters only if we modify and expose it as a service.
- `https://github.com/basicmachines-co/basic-memory`

### qmd

- Local markdown search: BM25 + vectors + LLM rerank. Models are GGUF:
  embeddinggemma-300M (~300 MB), qwen3-reranker-0.6b (~640 MB),
  query expansion 1.7B (~1.1 GB). About 2 GB disk. Offline after download.
- CLI, SDK, MCP server. Needs Node >= 22 or Bun.
- `https://github.com/tobi/qmd`
- **Fit:** the retrieval half of "plain markdown + embeddings". Fits a 4090 many times over.

### claude-mem

- Captures Claude Code hook events (tool calls, prompts, responses) into
  SQLite FTS5 + Chroma. `<private>` tags are stripped before storage.
- **Progressive disclosure:** `search` (~50-100 tokens) -> `timeline` ->
  `get_observations` (~500-1,000 tokens).
- Compression ("observer") uses Anthropic, OpenRouter, or Gemini.
  Opt-in cloud sync; **telemetry on by default**.
- `https://github.com/thedotmack/claude-mem`
- **Fit:** pattern worth copying. Product sends transcripts to a model provider
  and has default telemetry: conflicts with ticket 07/09 unless reconfigured.

### Neo4j llm-graph-builder

- "Experimental Neo4j Labs project, not part of supported product lineup."
  Needs Neo4j >= 5.23 + APOC. No MCP found.
  `https://github.com/neo4j-labs/llm-graph-builder`
- **Fit:** skip.

### Beads (Gas Town's store)

- Dependency-aware issue graph on **Dolt** (version-controlled SQL).
  Closed tasks are summarized ("semantic memory decay"). 29.5k stars
  per its README (API stats fetch failed).
- `https://github.com/steveyegge/beads`
- **Fit:** shows the run-record pattern, not a knowledge store.

### How others ingest (what each can read)

| Source | Systems with a documented path |
|---|---|
| Git repos / code | Cognee (code), Aider repo map (pattern) |
| Tickets / ERP | Cognee (ticket exports, Asana); others: custom script |
| Chat / agent transcripts | claude-mem (hooks), Mem0, Cognee (Slack, Granola) |
| Run records | Graphiti (JSON episodes), Beads, Gas Town `.events.jsonl` |
| Markdown docs | LightRAG, qmd, Basic Memory, Letta MemFS |

---

## 3. Patterns

### 3.1 Start empty, assemble per task

- **Claude Code subagents** start with a fresh window: own system prompt,
  the task message, CLAUDE.md files, git status, preloaded skills. No
  conversation history, no auto-memory. Results return as one summary.
  Nesting is capped at 3 layers. Per-agent `model`, and optional file memory
  (first 200 lines or 25 KB of `MEMORY.md`).
  `https://code.claude.com/docs/en/sub-agents`
- **Anthropic guidance:** subagents with clean contexts "return only a
  condensed, distilled summary (often 1,000-2,000 tokens)". Prefer
  just-in-time retrieval via lightweight identifiers.
  `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`
- **Anthropic long-running pattern:** an initializer session writes
  a progress log, a JSON feature list (all "failing"), `init.sh`, and a git repo.
  Each later session orients by `pwd`, git log, progress file, feature list.
  `https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents`
- **Gas Town:** "persistent identity but ephemeral sessions"; work state in
  git worktrees ("hooks"); `seance` queries predecessor sessions from
  `.events.jsonl`; issues in Beads/Dolt.
  `https://github.com/gastownhall/gastown`
- **Paperclip:** heartbeat-woken agents, tickets, "atomic task checkout with
  execution locks", Postgres wakeup queue, budgets with "warning thresholds
  and hard stops" per agent/project/model. Context flows "from the task up
  through the project and company goals".
  `https://github.com/paperclipai/paperclip`
- **OpenHands:** `LLMSummarizingCondenser` fires at `max_size` events, keeps
  `keep_first` events and recent ones, summarizes the middle. This is
  summarise-in-session, the opposite of start-empty.
  `https://docs.openhands.dev/sdk/guides/context-condenser`
- **Letta:** memory is git files; only root files are always in context.

### 3.2 Retrieve vs summarise

| Approach | Good for | Cost / risk | Evidence |
|---|---|---|---|
| Retrieve (just-in-time) | facts, runbooks, decisions | needs an index and good chunking | Anthropic post above |
| Summarise (compaction) | one long live session | lossy; "context rot" still applies | Anthropic context-windows doc |
| Notes in files (memory tool) | state across sessions | agent can write junk; cap size, expire | Anthropic memory-tool doc |
| Graph retrieval | multi-hop synthesis | heavy index cost | arXiv 2603.29875; one summary says multi-hop 90% vs 60% (unverified) |

- Anthropic: "As token count grows, accuracy and recall degrade ... context
  rot."
  `https://platform.claude.com/docs/en/build-with-claude/context-windows`
- Memory tool is client-side, ZDR-eligible (excludes Covered Models), you
  own storage; docs say add your own sensitive-data stripping and path checks.
  `https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool`

### 3.3 Context packs with token budgets

- **Aider repo map** is the clearest budgeted pack in the wild: graph-ranked
  files, `--map-tokens` default 1k, grows when few files are in chat.
  `https://aider.chat/docs/repomap.html`
- **Progressive disclosure** (claude-mem): index first, details by ID.
- **Pack = fixed header + ranked chunks until budget.** No source gives a
  standard format. Treat this as our design, not a documented standard.

### 3.4 How context limits are enforced per model

- **Anthropic API:** input over window returns 400 `invalid_request_error`
  ("prompt is too long"). On Claude 4.5+, input + `max_tokens` over the window
  is accepted and generation stops with `stop_reason: "model_context_window_exceeded"`.
  Token counting API exists for pre-checks.
- **Window sizes:** 1M for Opus 5.5/5, Sonnet 5.5/5, Haiku 5.5, Fable/Mythos
  5.x; 200k for other Claude models. Haiku 5.5 costs more above 100k prompt tokens.
  Same doc as 3.2.
- **Server-side compaction** (beta, Claude 4.6+) and **context editing**
  (tool-result clearing). Same doc.
- **Task budgets** (beta) give an explicit budget on supported models.
  `https://platform.claude.com/docs/en/build-with-claude/task-budgets` (linked, not read).
- **Providers do not enforce a budget for you.** The API only errors at the
  hard limit. A per-task cap (e.g. 30k tokens) must be enforced by our
  harness: count, trim, refuse.
- **LiteLLM:** `get_max_tokens()`, `model_cost` registry (community JSON of
  per-model limits), `token_counter()`, `register_model()` for local models.
  `https://docs.litellm.ai/docs/completion/token_usage`
  Its `context_window_fallbacks` was not confirmed on that page.
- **Local models (Ollama etc.):** limit enforcement: unknown (not researched).

---

## 4. Shortlist: two architectures

### A. Files-first (recommended start)

**Components**
1. Domain files in a private git repo (one folder per steward).
   Markdown + YAML frontmatter: `source`, `date`, `valid_from`, `valid_to`, `status`.
2. `qmd` as the local index and MCP/CLI search (BM25 + vectors + rerank).
3. A small **pack builder** (our code, Python or Go): takes task spec,
   queries qmd, fills a token budget, writes a pack file.
4. Run-record store: JSONL per run, committed or in SQLite.
5. Nightly ratchet writes proposed edits to domain files as a git branch.
6. Secret/PII scan on every write (patterns; Hindsight's 45-pattern idea).

**How a context pack is built**
```
task spec
 ├─ header: charter excerpt + steward domain "index" file   (fixed, ~2-3k)
 ├─ qmd query (steward's folder + task keywords)  -> top-N chunks
 ├─ last N run records for the same task kind (IDs + one-line outcomes)
 └─ trim to model budget (LiteLLM limits, our own cap) -> pack.md
agent starts empty, reads pack.md, may call qmd for more
```

**Correctness:** git history = provenance and deletion; PR/diff review =
human review; `valid_to` + status handle supersession (manual or ratchet).

**Cost / effort (estimate, not measured)**
- Compute: qmd models ~2 GB; trivial on the 4090 or CPU.
- Build: small. Pack builder + write rules + scanner.
- LLM use: none at ingest.
- Risk: no automatic conflict detection; relies on discipline and review.

### B. Files + Graphiti sidecar (add only if A shows gaps)

**Components**
1. Everything in A (files remain the source of truth).
2. Graphiti + FalkorDB in Docker, fed episodes from run records, ticket
   exports and domain-file diffs. `group_id` per steward.
3. Local extraction model via OpenAI-compatible endpoint (Ollama),
   or a cheap ZDR cloud model for company data.
4. Pack builder adds a "current facts" section from `search_memory_facts`
   with validity filters.

**How a context pack is built**
```
A's pack
 + facts valid now for the task's entities (edges + source episode IDs)
 + "changed since" list for the last N days
trim to budget
```

**Correctness:** bi-temporal edges (invalidated, not deleted), episode
lineage, `delete_episode`. The graph is a derived index: rebuildable from the files.

**Cost / effort (estimate, not measured)**
- Build: medium. Docker, extraction prompts, a rebuild job, an auth wrapper
  (reference MCP has no auth).
- LLM use: one or more LLM calls per episode. Local small models may fail
  schema; test needed.
- Risk: extraction errors enter the graph; facts must carry source IDs back to files.

**Alternates considered**

| Option | Why not first |
|---|---|
| LightRAG | graph index cost with weak temporal/validity story |
| Hindsight | best memory semantics, but young; a candidate to bench against B |
| Cognee | broad ingest, but temporal validity not documented |
| Mem0 | ADD-only; weak provenance |
| GraphRAG | maintenance mode, expensive |
| Letta runtime | keep the MemFS idea, not the runtime |

---

## 5. Still unknown

1. Graphiti, Cognee, Hindsight, LightRAG **hardware use** on a 4090 / 62 GB: no published numbers found.
2. **Quality of local 7B-30B extraction** (qwen3-coder 30b, qwen3.6 27b) for Graphiti-style JSON: untested.
3. **ZDR status of the extraction endpoint** we would use for company data: not checked here (ticket 07/09 call).
4. Whether Cognee, Graphiti or Hindsight can **ingest our ERP/HD tickets** without custom code: only Cognee mentions ticket exports.
5. **Hindsight maturity**: stars are high but the repo is ~6 weeks old; real production users not found.
6. Independent numbers for **LazyGraphRAG** and LightRAG indexing costs: only secondary summaries read.
7. **Local-model context limit enforcement** (Ollama `num_ctx`, vLLM `max_model_len`): not researched.
8. **Letta "context repositories" and "dreaming"** docs: only the MemFS page was read.
9. Whether `qmd` retrieval quality is enough on our corpus: needs a small eval set.
10. Prompt-injection risk when memory text re-enters packs: Graphiti's own docs flag it; no standard mitigation found.
11. **Beads stars/licence** via API failed; figures come from its README fetch.

---

## Sources (index)

- `https://github.com/microsoft/graphrag`
- `https://github.com/HKUDS/LightRAG`
- `https://github.com/getzep/graphiti`
- `https://raw.githubusercontent.com/getzep/graphiti/main/mcp_server/README.md`
- `https://github.com/topoteretes/cognee`
- `https://github.com/mem0ai/mem0`
- `https://github.com/letta-ai/letta`
- `https://docs.letta.com/concepts/memfs`
- `https://github.com/langchain-ai/langmem`
- `https://github.com/hindsightai/hindsight`
- `https://github.com/basicmachines-co/basic-memory`
- `https://github.com/tobi/qmd`
- `https://github.com/thedotmack/claude-mem`
- `https://github.com/neo4j-labs/llm-graph-builder`
- `https://github.com/steveyegge/beads`
- `https://github.com/gastownhall/gastown`
- `https://github.com/paperclipai/paperclip`
- `https://docs.openhands.dev/sdk/guides/context-condenser`
- `https://code.claude.com/docs/en/sub-agents`
- `https://platform.claude.com/docs/en/build-with-claude/context-windows`
- `https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool`
- `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`
- `https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents`
- `https://aider.chat/docs/repomap.html`
- `https://docs.litellm.ai/docs/completion/token_usage`
- `https://arxiv.org/abs/2603.29875`
- `https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/graphrag-costs-explained-what-you-need-to-know/4207978`
- `https://help.getzep.com/ce-deprecation-notice`
