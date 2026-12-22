# L06 herdr as installed

**TL;DR**
`herdr 0.9.3` has a full CLI and socket API; the plumbing exists.
**No convention governs names** (live labels are ad hoc), and nothing cleans up.
Three separate agent-naming schemes coexist and none is the lookup key.

Paths: `C` = `~/.local/share/chezmoi`, `H` = `~/.config/herdr`, `P` = `H/plugins/github/herdr-projects-b1278ffb803c`.

---

## 1. Vocabulary (the brief says "spaces/windows/panes")

| User word | herdr word | id shape (live) |
|---|---|---|
| space | `workspace` | `wK`, `w1D` |
| window | `tab` | `w1D:t2` |
| pane | `pane` | `w1D:p2` |
| agent | pane with detected agent | `agent list` row, keyed by `pane_id` |

Sources: `herdr workspace|tab|pane list` (live, 2026-12-04). Config title format `{workspace} · {tab} · {pane}` at `C/home/private_dot_config/herdr/config.toml.tmpl:385`.

---

## 2. CLI surface (live `--help`)

| Group | Verbs |
|---|---|
| `workspace` | list create get focus rename report-metadata close |
| `tab` | list create get focus rename close |
| `pane` | list current get layout process-info neighbor edges focus resize zoom read rename input split swap move close send-text send-keys wait-output run report-agent report-agent-session release-agent report-metadata |
| `agent` | list get read send-keys prompt rename focus wait attach start explain |
| `worktree` | list create open remove |
| `notification` | show (only) |
| `api` | `snapshot`, `schema` |
| `session` | list attach stop delete |
| `integration` | install uninstall status |
| other | `server reload-config`, `config check`, `plugin ...`, `--machine/--remote` |

Agent kinds for `agent start`: 24 (pi, claude, codex, gemini, grok, ...).

**How an agent lands in a pane today**
1. `herdr tab create --workspace W --label L --cwd D --env K=V --focus` (or `workspace create`)
2. `herdr agent start <name> --kind claude --pane P --timeout 60000`
3. `herdr agent prompt P "<text>"`

- Pane must be at an interactive shell prompt; retry loop needed (`C/nix/pkgs/dots-overview/dots_overview/launch.py:109-125`).
- Name rule: `[a-z][a-z0-9_-]{0,31}`, unique among live agents (`P/src/names.rs:1-3`).
- `--env` is how `DOTS_TASK_DECLARE` reaches the session (`launch.py:~101`).

---

## 3. Socket API (what clockd uses)

NDJSON over `H/herdr.sock`. `params` required even if empty (`herdr_proto.py:7-9`).

| Fact | Cite |
|---|---|
| Subscribe objects `{"type": "pane.created"}`; events arrive with underscores | `herdr_proto.py:11,43-45` |
| 26 global event types (pane/tab/workspace/worktree/layout) | `herdr_proto.py:48-57` |
| `pane.agent_status_changed` needs a concrete `pane_id`; no "watch all agents" | `herdr_proto.py:13-17,60` |
| Events carry NO timestamp; stamp on read | `herdr_proto.py:37-38` |
| States: working idle blocked done unknown | `herdr_proto.py:73` |
| Methods used: `session.snapshot agent.list agent.explain pane.list events.subscribe ping` | `herdr_proto.py:63-68` |

**WORKS:** clockd consumes this (`clockd.py:116-153`). **Gap:** no one else subscribes; dots-overview polls `api snapshot` (`dots_overview/herdr.py:23-45`).

`herdr api schema` printed non-JSON in my probe, so the full method list is unverified.

---

## 4. Config (`config.toml.tmpl`, 532 lines, `multiplexer = "herdr"` in `~/.config/chezmoi/chezmoi.toml:7`)

| Area | Setting | Line |
|---|---|---|
| Prefix | `ctrl+space` | 63 |
| Theme | dracula + custom palette | 23, 513-532 |
| Toasts | `delivery = "herdr"` (not `system`, to avoid duplicate with claude-notify) | 437 |
| Sound | enabled | 460 |
| Sidebar agent rows | `[["state_icon","machine","workspace","tab"],["agent","$ticket"]]` | 428 |
| Tab bar right | `task-status.sh` 15 s, `git-status.sh` 10 s, clock | 367-371 |
| Window title | workspace · tab · pane | 385 |
| Experimental | `kitty_graphics = true`, `pane_history = false` | 480, 484 |

### Custom key bindings (`[[keys.command]]`)

| Key | Type | Target | Line |
|---|---|---|---|
| `prefix+*` | popup | `dots-mux/pass-menu.sh` | 160 |
| `prefix+ctrl+s` | popup | `dots-mux/ssh-menu.sh` | 165 |
| `prefix+shift+k` | popup | `dots-mux/herdr-keys.sh` | 170 |
| `prefix+b` | popup | **`otter-launcher zt`** | 177-182 |
| `prefix+f`, `prefix+shift+c` | plugin | `herdr-bar.open` | 186-194 |
| `prefix+a` | plugin | `herdr-projects.open-popup` | 226 |
| `prefix+shift+a` | shell | automations board | 231 |
| `prefix+shift+t` / `prefix+ctrl+a` | plugin | `herdr-tsk` board / quick-capture | 241-249 |
| `prefix+shift+o` | plugin | `herdr-spreader.apply` | 251 |
| lazygit, gitty, dagr, nvim, theme-picker, browsers | plugin | various | 196-259 |

> The "otter menus" the user wants deleted are real: `otter-launcher` (pkg in `C/nix/home.nix:64`) bound at `config.toml.tmpl:177-182`. The `*-menu.sh` popups are the "custom terminal menus".

Ops notes (from `C/docs/herdr-trial.md`):
- Validate `herdr config check`; reload `herdr server reload-config` (line 24-25).
- chezmoi owns config + plugin pins; runtime state is unmanaged and in `.chezmoiignore` (lines 30-35).
- Trial decision table (criteria 1-8) has **no results filled in** (lines 7-18), yet herdr is the live multiplexer.

---

## 5. Plugins (13 installed, all enabled; pinned in `C/home/.chezmoiscripts/run_onchange_after_28-herdr-plugins.sh.tmpl:9-24`)

| Plugin | Role | Factory relevance |
|---|---|---|
| `herdr-projects` 0.2.34 | coordinator + worker threads + overview + ticker | **core, see 6** |
| `herdr-bar` | fuzzy jump (`prefix+f`) | overlaps the "menus to remove" question |
| `dnzzl.automations` | scheduled agent prompts | **idle**, no schedules (`...tmpl:16` comment) |
| `herdr-tsk` | task board / capture | overlaps `dots-task` + ERP |
| `herdr-spreader` | saved layouts | candidate for governed layouts |
| `herdr-theme-picker`, `herdr-dagr`, `herdr-lazygit`, `gitty`, `herdr-nvim`, 2 browsers | tools | none |
| `pairfob` | phone pairing | **unbound, unused** (`...tmpl:20`) |

Verified live: `herdr plugin list` shows 13 enabled.

---

## 6. herdr-projects (the existing "factory" substrate)

Manifest `P/herdr-plugin.toml`; CLI `herdr-projects` (`~/.local/bin/herdr-projects`).

| Concept | Detail | Cite |
|---|---|---|
| Project | folder `~/.herdr-projects/<slug>/` with `PROJECT.md AGENTS.md MEMORY.md TASKS.md uploads/ threads/ library/` | `P/README.md:122` |
| Coordinator | one agent per project, name `hpc-<slug<=24>` (`-N` for extras) | `P/src/names.rs:16-23` |
| Thread | worker agent, name `hp-<slug<=21>-t-NNNN`, own git worktree + pane | `names.rs:26-28` |
| Profiles | `sonnet`, `opus5` in `~/.config/herdr-projects/config.toml:1-9`; builtins pi/claude/grok | live |
| Progress | `herdr-projects report --percent --activity` per pane | `work-org-herdr-thread.md:14` |
| Intake | `herdr-projects coordinator prompt <slug> --text-file -` | `work-org-herdr-thread.md:18` |
| Lifecycle | `pause resume archive delete rename sweep thread resolve` | `herdr-projects --help` |
| Safety | per-project `thread_profiles`; `start_threads` confirm unless `auto` | `README.md:110`, config:`[safety...]` |
| Ticker | background; `doctor` says running | live |

Pane tokens it writes: `hp_group`, `hp_project`, `hp_rank`, `hp_sub` (seen in `agent list`).

**WORKS today:** 4 projects (`ci-capacity-and-pr-speed` archived, `ci-failures`, `preview-env`, `ticket-lanes`); threads in worktrees under `~/.herdr/worktrees/<repo>/hp-<slug>-t-NNNN-<title>`.
**Gaps (live `doctor`):**
- update available (`3.2.33` vs `0.2.34`)
- 11 resolved thread folders not swept across 3 projects
- an archived project still has leftovers

---

## 7. Hook: `~/.claude/hooks/herdr-agent-state.sh` (100 lines, herdr-managed v10)

- Only handles SessionStart; sends `pane.report_agent_session` with `agent_session_id` + `transcript_path` (lines 53-86).
- Exits unless `HERDR_ENV=1`, `HERDR_SOCKET_PATH`, `HERDR_PANE_ID` set (20-22). Skips subagents (56-58).
- It does **not** report working/blocked state. State comes from herdr's own regex detection of terminal output (`herdr_proto.py:75-81`, "unverified: title while blocked").
- File says "overwritten on update; add custom hooks beside it" (3-4).

Result: `agent_session.value` = Claude session uuid on each `agent list` row. **This is the join key** between herdr pane and transcript/ledger.

---

## 8. Existing naming in the wild (live, read-only)

13 workspaces, 25 tabs, 15 agents on 2026-12-04.

| Layer | Pattern seen | Governed by |
|---|---|---|
| Workspace label | project display name (`Ticket lanes`), repo name, thread title `"<area>: TASK-2026-NNNNN <title...>"` (truncated ~90 chars), bare words (`DotWork`, `argo`, `e2`), trailing U+2800 on project ones | herdr-projects for project/thread ones; the rest ad hoc |
| Tab label | `coordinator`, `1`, `2`, `scratch`, free text, ticket title, `Hangar` tab = ref | mixed; default numeric labels left in place |
| Agent `name` (herdr) | only set on `hpc-*`/`hp-*` agents; **absent on 8 of 15** | herdr-projects only |
| `display_agent` | star/flower/river word from session hash (`Aldebaran`, `Nile`) or `t-NNNN · title` | `dots_overview/names.py:1-9` (256 words, 1/256 collision) |
| Pane token `ticket` | `local:0ca662`, `local:fb1b65` (only 3 of 15 agents have one) | `dots-task`, `task.py:156-161`, ttl 4 h (`task.py:34`) |
| Pane tokens `hp_*` | project/rank/group | herdr-projects |

So: **three name systems** (herdr `name`, star-name, `hp_*`/`ticket` tokens), no id that all agents carry, no ERP id in the pane except via `$ticket`.

Dispatch workspace: `Hangar`, one tab per ticket, label = ref sanitized to 32 chars (`launch.py:3-4,99`). Overridable by `DISPATCH_WS` in `work.conf`. Not present in the live list, so it has not been used this boot.

---

## 9. Who reads herdr in this repo

| Consumer | Mode | Cite |
|---|---|---|
| `timetrack/clockd.py` | socket subscribe, local only | `clockd.py:116,142,153` |
| `timetrack/binding.py` | reads pane tokens `ticket=` (tier 1, conf 1.0) | `binding.py:3,44-64` |
| `dots-overview` | polls `api snapshot`, `pane get`; focus only | `herdr.py:1-5,23` |
| `dots-overview/launch.py` | writes: creates tab, starts agent, prompts | `launch.py:85-125` |
| `dots-overview/attention.py` | agent waiting -> attention item | `attention.py:95-102` |
| `dots-overview/agent_metrics.py` | `agent list` status counts | `agent_metrics.py:495-497` |
| `dots-mux/claude-focus.sh` | notification click -> workspace+tab focus (pane focus only directional) | `herdr-trial.md:41-46` |

`herdr.waiting()` treats `blocked`/`waiting`, or `done|idle` plus `hp_sub` containing "needs you" (`herdr.py:64-70`).

---

## 10. Works / stub / missing

| Status | Item |
|---|---|
| **Works** | CLI + socket API; tab+agent start+prompt (`launch.py`); `$ticket` token; clockd subscription; projects coordinator/threads/worktrees; session-id join via hook; `report-metadata` tokens with ttl |
| **Stub / idle** | `dnzzl.automations` (no schedules); `pairfob` (unbound); trial scorecard (empty); `herdr notification show` (unused) |
| **Missing** | naming convention for workspace/tab/pane; unique agent id on every pane; ERP id as a token; cleanup/GC of stale tabs (`scratch`, `1`, `2`) and worktrees; one subscriber/bus for other tools; agent-to-agent message path other than `herdr agent prompt` and Claude `SendMessage` |
| **Constraint** | herdr focus on a specific pane is only directional (`herdr-trial.md:43-45`) |

## 11. Decisions this implies (for the user)

1. **Name grammar**: pick one scheme for workspace/tab/agent name, e.g. `<project>/<ticket>/<role>`. Agents recommend, user approves.
2. **Canonical agent id**: use Claude `agent_session.value` + herdr `name`, publish as pane tokens (`report-metadata --token`), searchable by `agent list`.
3. **Replace or keep herdr-projects** as the hierarchy engine (it already has coordinator/thread/profile/safety/sweep). Keeping avoids a rebuild.
4. **Remove** `otter-launcher` + `*-menu.sh` bindings (lines 160-182) and decide on `herdr-bar` and `herdr-tsk`.
5. **Event bus**: one daemon subscribing to herdr events for the Control Centre, instead of each tool polling.
6. **Public-repo rule**: live labels contain ticket and company text; any convention or fixtures must be generic.
