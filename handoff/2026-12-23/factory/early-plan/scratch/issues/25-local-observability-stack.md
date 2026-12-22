# Which local observability stack serves the factory and everything else this machine tracks?

Type: research
Status: resolved
Blocked by: none

## Question

The user (2026-12-11): research Arize Phoenix (tracing), DuckDB, VictoriaMetrics and TinyFlux for an on-this-PC observability
stack, "not just for the factory but for almost everything we're tracking". Inventory what is tracked today and where; judge each
tool's fit (local-only, RAM/disk on a 62 GB box that runs near full, nix packaging, licence, ingestion, query, retention,
Quickshell/CLI consumers); name serious alternatives; recommend an architecture and phases. Bound by 09 (local-only data never
synced upstream; reading by models allowed) and the public dots repo rule. Findings: research/28-local-observability.md.

## Resolution (2026-12-11, research)

- Recommendation: DuckDB first, VictoriaMetrics second; Phoenix and TinyFlux skipped.
- Phase 1 (no daemon, ~0 idle RAM): duckdb via home-manager; SQL in place over the JSONL stores (spend, runs, sessions, ops log)
  and the timetrack / ActivityWatch SQLite files; ~1-2 GB peak per query with memory_limit. Fits under the obs rollup already
  built in dots-overview (feat/cc-model-metrics) as its query layer, not a second CLI.
- Phase 2: VictoriaMetrics (Apache-2.0, nixpkgs 1.157.0) as one user unit + a small exporter (mem, GPU, ollama); Quickshell reads
  its HTTP JSON. Phase 3: OTel Collector, VictoriaLogs for journald, Parquet archive of old transcripts. Phase 4 only if a trace
  UI is wanted: Phoenix (Elastic-2.0, 84 PyPI deps, not in nixpkgs).
- TinyFlux rejected: CSV store, its own benchmark drops to 3 queries/s at 100K points; the ops log alone is 36K rows.
- Inventory: ~20 signals; biggest are Claude transcripts (3998 files, 5.7 GB), journald (~7.6 GB), model-bench runs (221 MB).
  Detail: research/28-local-observability.md
