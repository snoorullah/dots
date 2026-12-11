# Which knowledge, memory and context systems can back the factory?

Type: research
Status: resolved
Blocked by: none

## Question

The user (2026-12-10): context and knowledge are the central piece. Wanted: graph-RAG-like retrieval, a memory layer, full
knowledge, context and memory management, limits on context length, and NO agent that depends on running context (every agent
starts empty; its context is assembled per task). Survey the options and patterns: graph RAG and memory systems (e.g. Microsoft
GraphRAG, LightRAG, Graphiti/Zep, Cognee, Mem0, Letta/MemGPT, LangMem, Neo4j-based stacks, plain-markdown + embeddings), how each
ingests (git, ERP, tickets, chat transcripts, run records, docs), how agents query it (MCP, CLI, API), local-first vs cloud, what
it costs to run here (RTX 4090, 62 GB RAM), licence, maturity, and how memory is kept correct (provenance, decay, conflict,
review). Also: context-assembly patterns (per-task context packs, token budgets per model, summarise-vs-retrieve) and how other
agent systems avoid long-running sessions. Bound by tickets 07/09: no secret values or PII in the store; company data only to
ZDR endpoints; the dots repo is public. Findings: `research/24-knowledge-layer.md`.

## Resolution (2026-12-10, research)

- **Start-empty agents with per-task context packs are the documented norm** (Claude Code subagents, Anthropic's progress-file
  pattern, Gas Town, Paperclip). Context limits are ours to enforce: the API only errors when the window is full.
- **Heavy graph RAG is costly to index and mostly unneeded** for a few domain corpora; a 2026 paper finds vector RAG close to the
  best graph methods at a fraction of the cost. GraphRAG is in maintenance mode.
- **Graphiti** is the only graph option with bi-temporal facts, invalidation and source lineage; its reference MCP server has no
  auth, and small local models often fail its extraction schema.
- **Shortlist for ticket 23:** (A) files-first: domain files in a private git repo with validity frontmatter, `qmd` for local
  BM25 + vector + rerank over MCP/CLI, our own pack builder filling a token budget, run records, and a secret/PII scan on every
  write; no LLM at ingest, small build. (B) A plus a Graphiti + FalkorDB sidecar for "facts valid now", rebuildable from the
  files; medium build, needs an extraction model and an auth wrapper.
- **Still unknown:** hardware use on this machine; local-model extraction quality; qmd retrieval quality on our corpus (needs an
  eval set); prompt injection when memory re-enters packs. Detail: research/24-knowledge-layer.md
