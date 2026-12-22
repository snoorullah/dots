# 28 - Local observability stack (ticket 25)

Date 2026-12-11. Facts sourced; [V] = vendor claim; unknown = not found.
Host seen: 62 GB RAM, 32 GB used, 30 GB available; RTX 4090 busy (ollama llama-server).

---

## TL;DR

1. **Recommend DuckDB first.** Query the JSONL/SQLite stores in place. Zero daemons, ~0 idle RAM.
2. **Phase 2: VictoriaMetrics** (one Go binary) only if you want time-series graphs and alerts.
3. **Skip Phoenix for now.** Heavy Python dep tree, ELv2 licence, not in nixpkgs. Revisit at trace volume.
4. **Skip TinyFlux.** CSV store, slow past ~100K points, duplicates what DuckDB does.
5. Nothing needs to leave the machine. All four can run on 127.0.0.1.

---

## 1. Inventory (read-only; sizes measured 2026-12-11)

| Signal | Producer | Store | Format | Size | Readers |
|---|---|---|---|---|---|
| Model-bench runs | model-bench | `~/.local/state/model-bench/runs.jsonl` | JSONL, 631 rows | small | bench CLI |
| Bench spend ledger | model-bench | `.../model-bench/spend.jsonl` | JSONL, 7304 rows (usd, model, week, free) | small | cap checks (09/11) |
| Bench transcripts | model-bench | `.../model-bench/runs/*/` | JSONL per run | 221 MB (up to 8 MB each) | humans, ratchet (16) |
| Agent sessions | dots-overview | `~/.local/state/dots-overview/sessions.jsonl` | JSONL, 5001 rows | 2.3 MB | Control Centre |
| Notifications | dots-notifylog | `.../dots-overview/notifications.jsonl` | JSONL, 5055 rows | 0.7 MB | overview |
| Task log | dots-overview | `.../dots-overview/task-log.jsonl` | JSONL, 341 rows | 41 KB | overview |
| Agent token cache | dots-overview | `.../agent-metrics-cache/tokens.json` | JSON | 1.6 MB | overview |
| Rollups | dots-overview | `.../dots-overview/metrics.json`, `obs/YYYY-MM-DD.json` (8 days), `heatmap.json`, `mirror.json` | JSON snapshots | ~0.3 MB | Quickshell |
| Ops job log | dots-ops (14 timers) | `~/.local/state/dots-ops/log.jsonl` | JSONL, 36329 rows | 4.3 MB | dots-ops, overview |
| Ops job state | dots-ops | `.../dots-ops/state/*.json` | JSON | tiny | overview |
| Memory samples | mem-guard.service | `~/.local/state/mem-guard/sample.log` | text line per sample (avail, swap, psi, top procs) | 1.2 MB | mem-guard |
| Mem-guard events | mem-guard | `.../mem-guard/events.log` | text | 4 KB | human |
| Work time | timetrack (clockd, away, logind) | `~/.local/share/timetrack/work.db`, `private.db` | SQLite (+WAL) | work 0.3 MB, private 3.9 MB; folder 18 MB incl. backups | timetrack, overview |
| Window/AFK activity | aw-server + awatcher | `~/.local/share/activitywatch/aw-server-rust/sqlite.db` | SQLite | 8.4 MB; HTTP on 127.0.0.1:5600 | timetrack, ActivityWatch UI |
| Claude transcripts | claude CLI | `~/.claude/projects/*/*.jsonl` | JSONL | 3998 files, 5.7 GB, 484 touched in last day | recall, token cache |
| Pi sessions | pi | `~/.pi/agent/sessions/` | session files | 8 files, 0.5 MB | pi |
| Mail | dots-mail | `~/.local/share/dots-mail` | Maildir | 659 MB | dots-inbox |
| Wfh credit, ticket lanes | timetrack-adjacent | `~/.local/share/{wfh-credit,ticket-lanes}` | unknown | 16 MB, 9.8 MB | unknown |
| Journald | systemd | system + user journal | binary | 3.9 GB system, 3.7 GB user | `journalctl` |
| Ollama | ollama 0.40.4 | `127.0.0.1:11434` | HTTP API | n/a | pi, bench |

Write rates (rough, from rows over file history; not measured per second):
- ops log ~36K rows. Highest-frequency structured source.
- sessions ~5K rows; spend 7.3K rows over ~1 week of bench use.
- Claude transcripts grow ~GB/month. Biggest by far.

Not present: no Prometheus, node_exporter, DuckDB, VictoriaMetrics binary on PATH.
Open ports are only ollama, aw-server, ssh tunnel, claude MCP listeners.
Ollama `/metrics`: not checked as an endpoint; unknown whether it exists (I believe stock Ollama has none; llama-server has an opt-in `--metrics` flag, unverified here).

Producers in dots repo: `nix/pkgs/{timetrack,dots-overview,dots-inbox}` exist. `model-bench` is not under `nix/pkgs` (lives elsewhere; unknown where).

Gaps (not tracked as a store today): per-request LLM spans with latency, GPU/VRAM series, per-harness-run pass/fail time series, cheap-share by week (ticket 11/16 numbers).

---

## 2. Evaluation

| | Phoenix | DuckDB | VictoriaMetrics (+Logs) | TinyFlux |
|---|---|---|---|---|
| For | LLM traces UI, evals | Embedded SQL over files | Metrics TSDB, Prom-compatible | Tiny Python TSDB |
| Shape | Python server + UI | Library / CLI, no daemon | Go binaries, HTTP | Python lib, no deps |
| Local-only | Yes; "nothing is sent to Arize", air-gap OK | Yes | Yes | Yes |
| Licence | Elastic-2.0 (not OSI open source) | MIT (from memory, not re-verified) | Apache-2.0 | MIT |
| nixpkgs (system registry) | `arize-phoenix` absent | `duckdb` 1.5.5, `python3Packages.duckdb` 1.5.5 | `victoriametrics` 1.157.0, `victorialogs` 1.55.0 | `tinyflux` absent |
| Idle RAM | unknown (no figure found) | ~0 when not running; `memory_limit` default 80% RAM, settable | unknown idle; <1 KB/active series [V] (~1 GB per 1M series) | in-process; CSV mode |
| Disk | unknown per span; SQLite default | Parquet/JSONL as-is | ~0.4-0.8 B/point (3rd-party / VM Cloud docs), 0.25 (Percona case) | CSV text, large |
| Ingest | OTLP gRPC :4317, HTTP :6006; OpenInference | read files directly, ATTACH sqlite | Prom exposition/remote-write, Influx line, OTel metrics, JSON/CSV import | `insert()` from Python |
| Query | UI, GraphQL, Python client | SQL | MetricsQL (PromQL superset); LogsQL for logs | Python Query objects |
| Retention | unknown | you manage files | `-retentionPeriod` default 31d (VM), 7d (VictoriaLogs) | manual |
| Reader: QML | HTTP/GraphQL; heavy | shell out to `duckdb -json` or Python | plain HTTP `/api/v1/query` JSON | none; Python only |
| Maturity | v22.3.0 on PyPI, 84 deps, py>=3.11 | 1.5.x stable | 1.157.0, long-running OSS | v1.3.1 (2026-11-17), stable classifier |

### Phoenix
- Default store is SQLite under `~/.phoenix/` or `PHOENIX_WORKING_DIR`; Postgres 14+ for production.
- Ports: web+OTLP/HTTP 6006, OTLP/gRPC 4317.
- ELv2 forbids offering it as a hosted service. Fine for personal use.
- Dependency weight: 53 core deps incl. sqlalchemy, grpcio, pandas, strawberry-graphql (exact pin).
- Missing from nixpkgs: you would package a Python env yourself. Idle RAM unknown.
- Fit: only if you want a trace UI for Claude/pi/bench spans. Claude Code can emit OTLP itself (Claude Code docs, not fetched here; verify).
- Sources: https://arize.com/docs/phoenix/self-hosting , https://arize.com/docs/phoenix/self-hosting/architecture , https://pypi.org/pypi/arize-phoenix/json , https://raw.githubusercontent.com/Arize-ai/phoenix/main/LICENSE

### DuckDB
- `memory_limit` default 80% of RAM, `threads` = cores, spills to `<db>.tmp`. On this box set `SET memory_limit='2GB'; SET threads=2`.
- Reads globbed files, e.g. `'todos-*.json'`, with a `filename` column since 1.3.0.
- Can `ATTACH` SQLite files read-only (docs page not fetched this session; unverified here).
- Single-process writer: use it for queries, not as a shared live server.
- Sources: https://duckdb.org/2024/07/09/memory-management , https://duckdb.org/docs/2.0/data/json/overview.html

### VictoriaMetrics (+ VictoriaLogs)
- Single binary, Apache-2.0. Retention default 31 days. Self-metrics at `/metrics`.
- Claims: up to 7x less RAM than Prometheus/Thanos/Cortex at high cardinality [V]; VictoriaLogs up to 30x less RAM, 15x less disk than Elasticsearch/Loki [V].
- Our cardinality is tiny (dozens of series). Expect tens of MB RAM; no measurement made. Unknown.
- Gap: it stores numbers, not rich spans. Pair with DuckDB for JSON events.
- Sources: https://docs.victoriametrics.com/victoriametrics/single-server-victoriametrics/ , https://docs.victoriametrics.com/victorialogs/ , https://docs.victoriametrics.com/guides/understand-your-setup-size/

### TinyFlux
- "Time series version of TinyDB". CSV default, MemoryStorage optional. MIT. v1.3.1, 2026-11-17.
- Own benchmark: CSV writes >6,000/s; point lookups fall 37 to 3 QPS from 10K to 100K points. Advises partitioning above 100K.
- Our ops log alone is 36K rows. It would hit the limit within months.
- Sources: https://github.com/citrusvanilla/tinyflux , https://pypi.org/pypi/tinyflux/json

---

## 3. Alternatives

| Option | Verdict |
|---|---|
| **SQLite as-is** | Already used (timetrack, aw). Good for the app's own writes. No cross-store join; pair with DuckDB. |
| **Parquet files** | Good archive format for old transcripts/ops logs; DuckDB reads it natively. Use for retention. |
| **Langfuse (v3/v4)** | Needs Postgres + ClickHouse + Redis + blob; docs minimum ~13.5 GiB RAM total. No. |
| **OpenTelemetry Collector** | nixpkgs 0.166.0. Only needed once several producers emit OTLP. Phase 3. |
| **Prometheus** | nixpkgs 3.16.0. Works, but VM is lighter and a drop-in. Pick one. |
| **Grafana** | nixpkgs 13.3.1. Optional UI over VM/DuckDB. Costs RAM; run on demand, not as a service. |
| **ClickHouse-local** | nixpkgs 26.10.x. Powerful, big binary; DuckDB covers this scale. |
| **Loki** | nixpkgs shows 0.1.7, which looks wrong/unrelated; unknown. VictoriaLogs is simpler anyway. |

Sources for Langfuse: https://langfuse.com/self-hosting/configuration/scaling

---

## 4. Recommended architecture

```
 producers (unchanged)                    consumers
 ---------------------                    ---------
 model-bench  runs/spend.jsonl  ─┐
 dots-overview sessions/notif   ─┤
 dots-ops log.jsonl             ─┼─► DuckDB (on-demand, in place)
 timetrack work.db  (SQLite)    ─┤        │
 aw-server sqlite.db            ─┤        ├─► CLI report  (`obs report`, Python)
 claude transcripts (count/tok) ─┘        ├─► Control Centre JSON (one rollup file
                                          │     per day, like obs/YYYY-MM-DD.json)
 mem-guard samples, GPU, ollama ──► [phase 2] VictoriaMetrics :8428
   (tiny exporter script, Go/Py)            └─► Quickshell panel (HTTP JSON)
                                                 └─► optional Grafana (on demand)
 journald ──► (leave; `journalctl`) [phase 3: VictoriaLogs if wanted]
 LLM spans ──► [phase 3: OTLP -> Phoenix ONLY IF trace UI proves needed]
 old data ──► Parquet archive (DuckDB COPY), ratchet reads it

 all on 127.0.0.1; private data stays in ~/.local/state, never in dots repo
```

Rules:
- Raw stores stay the source of truth. Derived rollups are rebuildable.
- Public dots repo holds only code and queries; no data, no names.
- Per ticket 09 local models and Claude may read the rollups; nothing syncs upstream.
- Languages: Python/Go only. No TypeScript.

---

## 5. Phases and RAM

| Phase | What | RAM | Daemons |
|---|---|---|---|
| 1 | Add `duckdb` + python duckdb via home-manager. One `obs` CLI: SQL views over spend/runs/sessions/ops/timetrack. Nightly rollup JSON for Control Centre. Measures from ticket 11/16 (cheap share, spend vs cap, escalations) as views. | ~0 idle; 1-2 GB peak per query with `memory_limit` | 0 |
| 2 | `victoriametrics` as a user systemd unit; 30-line exporter pushes mem-guard, GPU, ollama, dots-ops job status. Quickshell panel reads HTTP JSON. | est. tens of MB; unknown until measured | 1 |
| 3 | OTel Collector or Claude Code OTLP, VictoriaLogs for journald, Parquet archive of >30d transcripts. | est. 100-200 MB; unknown | 1-2 |
| 4 (conditional) | Phoenix for trace UI if span volume/need justifies packaging it. | unknown; budget 1 GB | 1 |

Phase 1 cheapest, starts the ratchet loop (16): bench + spend + escalations queryable by SQL.

Caveat: each phase-2+ RAM figure is an estimate; measure with `systemctl --user status` after a trial.

---

## 6. Still unknown

1. Phoenix idle RAM and disk per million spans (no source found).
2. VictoriaMetrics idle RSS on this workload (no measurement; only vendor per-series numbers).
3. Whether `nixpkgs` pinned in `nix/flake.lock` matches the system registry versions above.
4. Whether `llama-server --metrics` is enabled; whether Ollama exposes `/metrics`.
5. Where `model-bench` source lives (not under `nix/pkgs`).
6. `wfh-credit` and `ticket-lanes` data formats.
7. DuckDB SQLite scanner behaviour on WAL files while timetrack writes (needs a test).
8. Whether `nixpkgs#loki` 0.1.7 is the real Grafana Loki.
9. Per-day growth of Claude transcripts (only totals measured).
10. `llm sum` was not used: nvidia-smi showed a compute app (llama-server).
