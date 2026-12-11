# Spec: agent metrics and away history

Two local, read-only producers. Python computes; the UI only draws.
Nothing leaves the machine. No prompt text, message content, cwd or path is ever stored.

---

## 1. `agent-metrics.json`

| Item | Value |
|---|---|
| Path | `~/.local/state/dots-overview/agent-metrics.json` (`0600`, atomic) |
| Writer | `dots_overview/agent_metrics.py` (`python3 -m dots_overview.agent_metrics`) |
| Version | `"v": 1`, plus `ts`, `today`, `costIsEstimate: true` |
| Day | A work session's `attendance_day` when the time falls in one, else local date |

Sources (read-only):

1. Transcripts `~/.claude/projects/*/<session>.jsonl` and `<session>/subagents/*.jsonl`
   → `message.usage`, `message.model`, `message.id`, timestamp only.
2. Session ledger `sessions.jsonl` → agent name, ticket, prompt/stop times.
3. `work.db` `work_session` → day mapping (optional).
4. `herdr agent list` → `live` counts (optional, 3 s timeout).

Top level: `days` (last 30, oldest first), `periods.{today,week,month}`, `prices`, `live`.

Each `days[]` and period carries: `runs`, `prompts`, `activeMin`, `waitingMin`,
`tokens{in,out,cacheWrite,cacheRead,total,msgs}`, `costUsd`, `subagentShare`.
Periods add `prev` (the equal span before), `delta` (cur minus prev), `unpricedTokens`,
and `byAgent`, `byTicket`, `byModel` (top 25 by tokens).

Definitions:

| Metric | Rule |
|---|---|
| runs | sessions with a prompt or tokens in the span |
| activeMin | prompt → next stop; capped 3 h; an open prompt runs to now |
| waitingMin | stop → next prompt; capped 60 min. An approximation of "waiting on you" |
| subagentShare | subagent-transcript tokens ÷ all tokens |
| week / month | last 7 / 30 days incl. today; prev = the 7 / 30 before |

Cost is an **estimate**: the `PRICES` table at the top of the module, USD per million
tokens (input, output, cache write, cache read). Edit it there. A model with no row keeps
its tokens, adds to `unpricedTokens`, and has `costUsd: null`. A total with unpriced
tokens is a floor.

Incremental: `agent-metrics-cache/tokens.json` holds, per transcript, the byte offset read
and per-day per-model sums. Later runs read only appended bytes. A shrunk file is re-read.
A message written more than once (streaming) is counted once, the last write winning.

### 1a. The `models` block (additive, data only)

`agent-metrics.json` also carries `models` (writer `dots_overview/model_metrics.py`). The Offload card on the Agents page (`parts/OffloadCard.qml`, `js/Offload.js`) draws it; without `models` the card says so.

| Key | Content |
|---|---|
| `local.byModel[]`, `local.totals` | per model: `today`/`week`/`all` each `{requests, prompt, cached, out, wallSec}` |
| `openrouter.byModel[]`, `.totals` | same plus `usd`, `usdReserved`, `free`; dollars come from the bench ledger |
| `openrouter.budget` | `caps`, `settledTotal/Week/Session`, `reserved`, `halted`, `headroom{total,week,session}` |
| `savings` | `today`/`week`/`all` `{runs, promptTokens, outTokens, claudeTokenEquiv, claudeUsd, actualUsd, savedUsd}`, `byLane`, `excluded`; `isEstimate: true` |
| `lanes.today/week` | fresh tokens and USD for `claude`, `local`, `openrouter` |
| `queue` | `claudeSessions[]` (agent, state, sinceTs), `inflight[]` (bench/delegate runs), `herdr`, `ollama{loaded, gpuUtilPct}` |
| `sources`, `notes` | which source was readable; what cannot be counted |

Sources, all read-only and local: pi sessions `~/.pi/agent/sessions`, `model-bench/runs.jsonl` and `spend.jsonl`,
the matrix `[budget]` caps, Ollama `/api/ps` on loopback.

Savings: each offloaded run (a `kind: delegate` run that passed, or a pi session turn) is priced at the Claude tier in
`dots_overview/data/offload_prices.json` (default Sonnet, $2 in / $10 out per MTok; cached prompt at the cache-read
rate) minus its actual cost. Override with `~/.config/dots-overview/offload-prices.json`. Bench runs and failed runs are excluded.

Cannot be counted: direct `llm` CLI calls (no log), Ollama tokens outside pi and the bench (no persistent log),
workflow runs (no record), an Ollama queue length (not exposed), electricity (local cost is 0).

## 1b. Observability: `dots-overview obs`

| Command | Does |
|---|---|
| `obs rollup` | writes `~/.local/state/dots-overview/obs/YYYY-MM-DD.json` (today, plus missing days of the last 14; a closed day is never rewritten) and appends failed delegate runs to `obs/candidates.jsonl` |
| `obs report [--week] [--write]` | KPIs with week-on-week deltas and FLAGS; `--write` saves `obs/report-latest.md` |
| `obs candidates` | the failed delegate runs waiting to become bench tasks |

Rollup `v1`: `routes.{claude,local,openrouter}` (tasks, tokens, usd, pass rate where a gate exists, median wall per task,
per-model rows), `cheapShare.{tasks,tokens}`, `claude.{freshTokens,weekFreshToDate,weekCap}`, `savings`, `bench`,
`candidates.added`, `escalations` (null: nothing records escalations yet). Claude fresh = input + output + cache write.
Flag rules (thresholds, wording, next action) are data in `dots_overview/data/obs_rules.json`.
`claude.weekly_fraction` = fresh tokens this ISO week to date divided by `claude.weekCap`. The cap is a PROXY: Anthropic's own
weekly limit cannot be read from here. It is `claudeWeeklyCapFresh` in `data/obs_rules.json` (120M); override it in
`~/.config/dots-overview/obs-rules.json`, e.g. `{"claudeWeeklyCapFresh": 100000000}`. `model-bench delegate` reads the
newest rollup's `weekly_fraction` (>= 0.90 unlocks its two reserve models). `obs report --write` also writes
`obs/report-latest.json`, which the Offload card reads for its flags.
Units: `dots-overview-obs.service` and `.timer` (nightly 23:55 and once after login), shipped disabled like the others.

---

## 2. `away.json`

| Item | Value |
|---|---|
| Path | `~/.local/state/dots-overview/away.json` (`0600`, atomic) |
| Writer | `dots_overview/away_history.py` |
| Span | last 7 days; gaps under 60 s dropped |
| Sources | `work.db` (`deduction`, `clock_event` away kinds) and `private.db` (`away_label`), both `mode=ro` |

Each gap: `startTs`, `endTs`, `minutes`, `day`, `category`, `label`, `answered`, `source`.

- `category` comes from the overlapping deduction (`salah`, `lunch`, `washroom`, ...), else the label key.
- `answered` is true for a `declared` or `asked` label, or a confirmed deduction.
  An `auto` label or an unconfirmed deduction is unanswered.
- Totals: `count`, `answered`, `unanswered`, `totalMin`, `byCategory`.

---

## 3. Wiring

One line each in the `dots-overview` fast cycle (see `cli.py`), same pattern as `heatmap`:
call `agent_metrics.run()` and `away_history.run()`. Both write their own file.
