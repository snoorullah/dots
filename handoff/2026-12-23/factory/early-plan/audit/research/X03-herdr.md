# X03-herdr: docs, CLI, IPC, plugins, naming

> TL;DR: herdr already has everything the factory needs except a plugin-side registry.
> JSON CLI + newline-JSON socket + event stream + per-pane `tokens` metadata cover it.
> Registry, ledger and cleanup must live in OUR files, driven by `[[events]]` hooks.

Verified on installed `herdr 0.9.3` (protocol 22, server running). Docs are v0.9.5.
Sources: `herdr --help`, `herdr --skill`, `herdr api schema --json`, installed plugin trees under `~/.config/herdr/plugins/github/`, `docs/herdr-trial.md`, and the URLs at the end.

---

## 1. CLI surface (all output JSON, errors JSON on stderr, exit 1)

| Group | Commands |
|---|---|
| `workspace` | `list get create focus rename report-metadata close` (+ `move`, `move_block` via socket) |
| `tab` | `list create get focus rename close` |
| `pane` | `list current get layout process-info neighbor edges focus resize zoom read rename input split swap move close send-text send-keys wait-output run report-agent report-agent-session release-agent report-metadata` |
| `agent` | `list get read send-keys prompt rename focus wait attach start explain` |
| `worktree` | `list create open remove` (herdr owns `~/.herdr/worktrees/<repo>/<branch>`) |
| `notification` | `show` (title, body, position, sound) |
| `session` | `list attach stop delete`; global `--session <name>` = isolated server |
| `machine` | saved SSH profiles; `--machine <label>` forwards any API command |
| `plugin` | `link list unlink enable disable action.list action.invoke log.list pane.open/focus/close` |
| `integration` | `install uninstall status` for claude, codex, pi, grok, etc. (17 targets) |
| `api` | `snapshot` (whole live state as JSON), `schema [--json]` |

Handy details:

1. `herdr api snapshot` returns `agents[]`, `panes[]`, `tabs[]`, `workspaces[]`, layouts, focus ids. One call = full registry read.
2. `agent list` row has: `agent`, `agent_status`, `agent_session{value}` (the Claude session id), `cwd`, `pane_id`, `terminal_id` (`term_…`), `tokens{}`, `display_agent`, `terminal_title`, `state_change_seq`, `completion_seq`.
3. `agent prompt NAME "text" --wait --timeout MS` = submit + block until idle/done/blocked. Returns `agent_blocked` without sending if blocked.
4. `agent wait NAME --until blocked|idle|done|working`.
5. `pane run PANE "cmd"` + `pane wait-output --match|--regex` = scripted shell steps.
6. `agent start NAME --kind claude --pane P -- <native args>` needs an existing shell-prompt pane. Fails fast `agent_not_ready` on a trust dialog.
7. Parser quirk: positionals first, options after (`pane report-metadata <PANE> --source x`).
8. `--no-focus` everywhere for background work. Inside a pane, `HERDR_ENV=1`, `HERDR_WORKSPACE_ID`, `HERDR_TAB_ID`, `HERDR_PANE_ID`, `HERDR_SOCKET_PATH` are set; `--current` targets the caller.

---

## 2. Socket IPC

| Item | Fact |
|---|---|
| Path | `$HERDR_SOCKET_PATH`, else `~/.config/herdr/herdr.sock`, else `.../sessions/<name>/herdr.sock` |
| Framing | newline-delimited JSON: `{"id":"r1","method":"ping","params":{}}` |
| Methods | about 110 (`herdr api schema` lists them). Superset of the CLI |
| Socket-only (no CLI) | `events.subscribe`, `events.wait`, `agent.view.set/clear`, `layout.export/apply`, `pane.send_input`, `pane.scroll`, `pane.selection.read`, `client.window_title.set`, `popup.close` |
| Overrun | slow subscriber gets `error.code: "events_lost"` and is disconnected: reconnect and re-snapshot |

### Event stream (`events.subscribe`, 27 subscription types)

| Family | Events |
|---|---|
| workspace | `created updated metadata_updated renamed moved reordered closed focused` |
| tab | `created closed focused renamed moved` |
| pane | `created updated closed focused moved exited agent_detected agent_status_changed output_matched scroll_changed` |
| other | `worktree.created/opened/removed`, `layout.updated` |

Payload facts (from the schema):

1. `pane.exited` carries `pane_id`, `workspace_id` only. No exit code, no cwd. Look the pane up in a prior snapshot.
2. `pane.agent_status_changed` carries `agent`, `agent_status` (`idle working blocked done unknown`), `display_agent`, `pane_id`, `state_labels`, `title`, `workspace_id`.
3. Subscriptions can filter, e.g. `{type: "pane.agent_status_changed", pane_id, agent_status: "blocked"}`.
4. `pane.output_matched` = regex on pane output without polling.

---

## 3. Metadata and tokens (the registry hook that already exists)

`pane.report_metadata` and `workspace.report_metadata` attach display-only data from a named `source`.

| Field | Limit |
|---|---|
| `tokens` | `{name: value}`; name `^[A-Za-z0-9_-]{1,32}$`; 16 keys per report, 32 retained per pane |
| text values (title, display_agent, state_labels, token values) | 80 characters |
| `source` | 80 chars, alnum plus `: . _ -` |
| `ttl_ms` | 1 to 86,400,000 (24 h); omit for persistent |
| `seq` | monotonic guard so stale writers lose |

1. Tokens appear in `api snapshot` and `agent list` (`panes[].tokens`, `agents[].tokens`).
2. Tokens can drive `agent.view.set` filters and sorts: `{"token": "<name>"}` is valid in `AgentViewField` and `AgentViewSortField`. This is a native sidebar filter by our own fields.
3. Live proof on this machine: herdr-projects writes `hp_project`, `hp_group`, `hp_rank` and herdr lists them.
4. NOT durable across a server restart as a registry (ids restart at `w1`), and capped at 80 chars. A mirror, not a source of truth.

---

## 4. Plugin API (manifest `herdr-plugin.toml`)

| Section | Purpose |
|---|---|
| top keys | `id` (letters digits `. : _ -`), `name`, `version`, `min_herdr_version`, `platforms` |
| `[[build]]` | command run at install (herdr-projects downloads a Rust binary, falls back to `cargo build --release --locked`) |
| `[[startup]]` | command run once after session restore. A detached child survives (verified by herdr-projects stage 2) |
| `[[actions]]` | `id`, `title`, `contexts` (`global workspace tab pane selection`), `command`. Invoked by `herdr plugin action invoke <id> --plugin <id>` or keybind |
| `[[events]]` | `on = "<event>"`, `command = [...]`. Hook per event |
| `[[panes]]` | `id`, `placement` (`overlay popup split tab zoomed`), `width/height`, `command`: a TUI hosted by herdr |
| `[[link_handlers]]` | regex on clicked URL, then an action |

Runtime env given to every plugin command:
`HERDR_SOCKET_PATH`, `HERDR_BIN_PATH`, `HERDR_ENV=1`, `HERDR_PLUGIN_ID`, `HERDR_PLUGIN_ROOT`, `HERDR_PLUGIN_CONFIG_DIR`, `HERDR_PLUGIN_STATE_DIR`, `HERDR_PLUGIN_CONTEXT_JSON`, plus for hooks `HERDR_PLUGIN_EVENT` and `HERDR_PLUGIN_EVENT_JSON`.

Answers to the research questions:

| Question | Answer |
|---|---|
| Can a plugin publish a registry? | **No herdr-managed store.** Docs: "no Herdr-managed plugin storage API in v1; own your files or database". A plugin can write pane/workspace `tokens` (80-char display data) and keep its own state in `HERDR_PLUGIN_STATE_DIR`. |
| Can a plugin receive events? | **Yes, two ways.** (a) `[[events]]` hook: herdr spawns a command per event with the JSON in env. (b) a startup daemon holding an `events.subscribe` socket. |
| Do plugins get permissions or sandboxing? | None documented. Plugins are full-trust local commands. Pin commits (this repo's `28-herdr-plugins.sh` does). |
| Timeout and concurrency of hooks? | Not documented. Treat each hook as fire-and-forget; keep it under about 1 s and hand off to a queue. UNVERIFIED. |

### How herdr-projects (Rust, v0.2.34) actually works

It does NOT use `[[events]]` or `events.subscribe`. It runs a 15 s polling **ticker** (`src/ticker.rs`, `TICK = 15s`), started from `[[startup]]`, compares with last tick and acts.

| Piece | Mechanism |
|---|---|
| Project record | plain files in `~/.herdr-projects/<name>/` (`PROJECT.md`, `AGENTS.md`, `MEMORY.md`, `memory/`) |
| Agent naming | `names.rs`: coordinator `hpc-<slug24>[-N]`, thread `hp-<slug21>-t-0013` (32-char cap, truncates slug) |
| Cross-run identity | records ids + cwd + agent name, because herdr ids restart after a server restart |
| Sidebar facts | `pane report-metadata` tokens `hp_project`, `hp_group`, `hp_rank` |
| Group markers | invisible U+2800 appended to a workspace label (`HOME_MARK`) to tag the "home" Space. Hacky: do not copy |
| Cleanup | `sweep.rs`, `lifecycle.rs`: resolve thread, close workspace, `worktree remove` (refuses dirty), orphan sweep with `--dry-run`. `auto_resolve_days` idle |
| Inbox | `inbox.rs` writes items for "needs you" |
| Notifications | calls `herdr notification show`; in headless session returns `{"shown":false,"reason":"disabled"}` |
| Skill files | `skill/COORDINATOR.md`, `THREAD.md`, `autoproject/` give each agent its role |

Other installed plugins using `[[events]]`: `herdr-bar` (`pane.agent_detected`), `herdr-nvim` (`tab.closed`, `workspace.closed`). Both just call a binary. `dnzzl.automations` = cron prompts via a startup daemon; also polling.

---

## 5. Hooks for pane start/exit, cleanup, ledger

| Need | Hook | Gap |
|---|---|---|
| Agent started | `pane.agent_detected` | fires on detection, so it can lag the shell start |
| Agent state flips | `pane.agent_status_changed` (blocked, done, idle) | `done` vs `idle` depends on "seen" state per client |
| Pane died | `pane.exited` then `pane.closed` | no exit code, no cwd, no agent name: ledger must hold a pane-id to session map written earlier |
| Space closed | `workspace.closed` payload has `workspace` and `workspace_id` | |
| Worktree lifecycle | `worktree.created/opened/removed` | |
| Claude session id | `agent list[].agent_session.value` | read it at `agent_detected` and store it |
| Claude-side end of turn | Claude Code hooks (`herdr integration install claude`) report state via `pane.report_agent` | |

Design consequences:

1. **Write the ledger at `agent_detected`**, not at exit. Row = `{pane_id, workspace_id, terminal_id, agent_session, agent name, cwd, task id, ts}`.
2. **ids are not stable across server restart** (they restart at `w1`; within one run closed ids are never reused). Key the ledger on `terminal_id` or `agent_session`, not on `w1:p1`.
3. Cleanup of orphans needs a periodic reconcile (snapshot vs ledger), same idea as herdr-projects' ticker. Events alone lose data on `events_lost` or while the daemon is down.
4. `[[events]]` command spawn per event is simplest; a long-lived Go or Python subscriber is cheaper at high rates (`pane.output_matched`, `pane.updated`).

---

## 6. Naming constraints and limits

| Object | Rule | Source |
|---|---|---|
| Agent name | `[a-z][a-z0-9_-]{0,31}`, unique among LIVE agents, cleared on exit, reusable after (verified `thread restart`) | `herdr --skill`, `names.rs` |
| Workspace label | free text, `workspace rename <id> <label>`; no documented length or uniqueness limit. UNVERIFIED | CLI |
| Tab label | free text, `tab rename`. UNVERIFIED limits | CLI |
| Pane label | `pane rename <id> [label]`, null clears. UNVERIFIED limits | schema |
| Metadata text | 80 chars; token key 32 chars; 16 keys per report | socket docs |
| Workspace id | `w1`, hex-ish suffix after many (`wK`, `w11`) | live |
| Tab / pane id | `w1:t1`, `w1:p1`; not reused in a run; restart resets | skill, notes |
| Terminal id | `term_<hex>`: opaque, per pane terminal | live |
| Plugin id | letters digits `. : _ -` | plugins doc |
| Action / pane ids | letters digits `: _ -` (no dots) | plugins doc |

No hard cap on number of spaces, tabs or panes is documented. Scrollback cap `scrollback_limit_bytes = 10000000` per pane (`[advanced]`); `experimental.pane_history` is off by default.

---

## 7. What to steal for this user

| # | Steal | Why it fits |
|---|---|---|
| 1 | **Tokens as the registry mirror**: write `fx_task`, `fx_role`, `fx_pj`, `fx_hd` (ERP ticket), `fx_run` onto every pane with `pane report-metadata --source dots:factory`. Cheap, native, shows in `agent list` and `api snapshot`. | One non-ambiguous way for agents to find each other. Fits 16-key and 80-char caps. |
| 2 | **`agent.view.set` token filters** over the socket for a per-task or per-role sidebar view. Python or Go client. | Native navigation, no custom sidebar. |
| 3 | **Name grammar** modelled on herdr-projects: `<role>-<slug>-<id>` fitting 32 chars, e.g. `pm-ci-fail-t0013`. Generate and validate in one function. | Hard limit is 32 lowercase chars, so design for it. |
| 4 | **Real registry in our own SQLite** under the dots state dir, keyed on `terminal_id` plus `agent_session`; herdr tokens are only a mirror. | herdr has no plugin storage; ids reset on restart. |
| 5 | **Startup daemon + `events.subscribe` + periodic reconcile** (snapshot vs ledger every ~15-60 s). Python or Go, per the language rule. | Gets exit/cleanup without losing events at `events_lost`. |
| 6 | **Sweep with `--dry-run` and refuse-dirty** for worktrees and workspaces (herdr-projects `sweep.rs`, `worktree remove` refusing dirty). Close only what the ledger created. | Safe, auditable cleanup. |
| 7 | **Agent roles as skill files** (COORDINATOR.md / THREAD.md) plus `agent prompt --wait` for briefs. Few main agents talk to the user; the rest get prompts. | Matches the "few main agents" goal. |
| 8 | **Alerts via `agent wait --until blocked` and `pane.agent_status_changed` subscription** to feed the Control Centre "waiting on you" list, with answers sent via `agent prompt` / `agent send-keys`. | Makes the dummy Answer buttons real with no new transport. |
| 9 | **`herdr api snapshot` as the one read** for the Control Centre agents panel. | One JSON call, includes tokens and session ids. |
| 10 | **`notification show` for toasts**, SwayNC already wired via `[ui.toast] delivery = "system"`. | Existing path; see `docs/herdr-trial.md`. |
| 11 | **`layout.apply`** (socket) to materialise a standard space layout (coordinator tab plus worker tab) from one declarative JSON. | Convention enforcement at creation. |
| 12 | **Named `--session` servers** for tests and labs. | herdr-projects did this for its stages; keeps live session safe. |
| 13 | **Plugin install pinned to reviewed commits** (already in `28-herdr-plugins.sh`; the file lives in the chezmoi source dir, not found at the path I tried). | Supply-chain rule for a public repo. |

## 8. What NOT to copy

| # | Do not copy | Reason |
|---|---|---|
| 1 | U+2800 invisible character appended to workspace labels as a marker (`HOME_MARK`) | Breaks search, rename and exact-match naming. Use tokens. |
| 2 | Polling ticker as the only trigger | 15 s latency, wasted wake-ups; events are available. Poll only to reconcile. |
| 3 | Coordinator that spends tokens every turn (herdr-projects README admits this) | The user's main assistant must be routing, memory and rules, not a long context. |
| 4 | Keying anything on `w1:p1` / pane ids | They reset on server restart. |
| 5 | Project data in `~/.herdr-projects/` as a second tracking system | Duplicates ERP/ledger. One registry. |
| 6 | Relying on `agent prompt` while the user is typing | herdr-projects measured it merges with a half-typed draft. Check focus/idle first or use a dedicated pane. |
| 7 | Putting company, cluster or person names in tokens, labels or fixtures in the public dots repo | Standing constraint 1. Real values come from private config at runtime. |
| 8 | Sending timetrack data over herdr remote/`--machine` | Standing constraint 2 (local only). |
| 9 | Letting local models answer prompts to agents unchecked | Routing rule: no unchecked actions. |
| 10 | Trusting `--trust-repository` or worktree `--force` as a retry | herdr docs say per-request, user-verified only. |

---

## 9. Decisions for the user

1. Is the factory registry **SQLite in dots state** with herdr tokens as a mirror (recommended), or tokens only?
2. May a daemon send `agent prompt` into running agents on its own (cross-agent talk), or only on a button press?
3. Standard layout per task: one Space per task or one tab per task inside a project Space? (herdr-projects uses a Space per thread with worktree.)

## 10. Gaps (UNVERIFIED)

1. Max length and uniqueness of workspace, tab and pane labels: not in docs; test on a `--session` lab server.
2. Hook timeout, concurrency, ordering for `[[events]]`: undocumented.
3. Exact `HERDR_PLUGIN_EVENT_JSON` shape: assumed equal to `EventData` in the schema.
4. `pane.exited` carries no exit code; whether `pane.closed` follows always is untested.
5. Installed herdr is 0.9.3, docs are 0.9.5: re-check `herdr update` notes before building on new fields.
6. Docs pages I fetched via the llms.txt index only (summarised by a fetch model); `cli-reference.mdx`, `session-state.mdx`, `agents.mdx`, `add-herdr-support.mdx` not read in full.

## URLs

1. https://herdr.dev/llms.txt (index)
2. https://raw.githubusercontent.com/herdrdev/herdr/v0.9.5/docs/next/website/src/content/docs/plugins.mdx
3. https://raw.githubusercontent.com/herdrdev/herdr/v0.9.5/docs/next/website/src/content/docs/socket-api.mdx
4. https://raw.githubusercontent.com/herdrdev/herdr/v0.9.5/docs/next/website/src/content/docs/agent-automation.mdx
5. https://github.com/eliasstravik/herdr-projects (README, `docs/herdr-notes.md`, `src/names.rs`, `src/ticker.rs`, `src/sweep.rs`; read locally at `~/.config/herdr/plugins/github/herdr-projects-b1278ffb803c`)
6. Local: `herdr --skill`, `herdr api schema --json`, `docs/herdr-trial.md`
