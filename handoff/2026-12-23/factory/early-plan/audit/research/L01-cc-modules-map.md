# L01: Control Centre QML map

Root: `home/private_dot_config/quickshell/dots/` (call it `$Q`). All paths below are under `$Q` unless absolute.

> TL;DR: CC is a read-only viewer over 8 JSON files. Real writes today: 5 argv execs (`jump`, `breakdown`, `focus`, `report`, `untracked`). Everything that talks back (reply, allow, deny, comment, done) is a disabled stub.

---

## 1. Shape of the module

| Piece | File | Role |
|---|---|---|
| Window | `modules/cc/ControlCentre.qml:11-42` | Full-screen layer-shell, `Ui.cc` LazyLoader, exclusive keyboard |
| View | `modules/cc/CcView.qml:13-254` | Header, nav, page switch, footer, one key handler |
| State | `modules/cc/parts/CcState.qml` (458 lines) | Singleton: filter, selection, hidden set, status, key apply |
| Pure logic | `modules/cc/js/Queue.js`, `Keys.js`, `Metrics.js`, `AgentMetrics.js` | No I/O, tested by `modules/cc/tst/tst_*.qml` |
| Writes | `modules/overview/Actions.qml` (NOT in `cc/js`) | The only exec surface |

Note: there is no `Actions` file in `cc/js`. The `Actions` singleton lives in `modules/overview/Actions.qml:8`.
Action *names* live in `cc/js/Queue.js:235-262` (labels) and `cc/js/Keys.js:32-41` (keys).

---

## 2. Nav tabs (top level)

`CcView.qml:94-100`; page mounts at `CcView.qml:187-190`.

| Tab id | Label | Page file | Works today |
|---|---|---|---|
| `queue` | Queue | `pages/QueuePage.qml` (+ `Detail.qml`, `QueueRow.qml`) | Read + local hide; no outbound |
| `inbox` | Inbox | same page, Agent items filtered out (`CcView.qml:22`, `docs/shell/specs/cc.md:20`) | same |
| `agents` | Agents | `pages/AgentsPage.qml` | List + jump to pane; no control |
| `work` | Tasks | `pages/WorkPage.qml` | List + breakdown; Done/Comment stub |
| `time` | Time | `pages/TimePage.qml` | 10 sub-tabs, see 4 |

Nav extras:
- **Saved views** hard-coded 4: VIPs, Overdue, Snoozed, Infra only (`CcView.qml:123`). Spec says VIP flag and Infra filter are *approximated* (`docs/shell/specs/cc.md:60`).
- **Sources list** from `Feed.sources` (`CcState.qml:105`), display only.
- Header "NOW" shows ONE task: `Feed.task` (`CcView.qml:49`). Matches the user's "status bar shows 1 task" complaint, but this is the CC header, not the bar.

---

## 3. Queue and Inbox detail: Action table

Source: `cc/js/Queue.js:235-262` (`BY_KIND`), `canRun` at `:264-270`. Common tail added by `actionsFor` (`:258-260`): `Break down & start`, `Jump`.

Effect legend: `stub` = rendered, disabled (`Btn.qml:7-21`, tooltip "read-only for now"). `mode` = opens a local panel. `hide` = session-only hide.

| Kind | Action (key) | Effect | Backend? |
|---|---|---|---|
| agent | Allow once (`a`) | `stub` remote | **NONE** |
| agent | Deny (`d`) | `stub` remote | **NONE** |
| agent | Open pane (`o`) | `jump` | REAL: `dots-jump` |
| agent | Snooze (`s`) | `mode` snooze | Local only, memory (`CcState.hidden`) |
| msg (Slack DM) | Reply (`r`) | `mode` reply, Send is stub | Panel types; **no send** |
| msg | Send to agent (`g`) | `mode` agent, Hand is stub | Panel; **no hand-off** |
| msg | Queue (`q`) | `hide` | Session-only |
| msg | Open (`o`) | `open` | REAL: `xdg-open` url |
| alert | See analysis (`v`) | `open` | REAL: `xdg-open` |
| alert | Fix in repo (`f`) | `stub` | **NONE** |
| pr | Open review (`o`) | `open` | REAL |
| pr | Send to agent (`g`) | `mode` | stub send |
| ticket (ERP) | Comment (`c`) | `mode` reply, Send "Post comment" stub | **No ERP write** |
| ticket | Remind (`s`) | `mode` snooze | Local only |
| ticket | Open (`o`) | `open` | REAL |
| mail | Draft reply (`r`) | `mode` reply, button "Save draft" stub | **No draft, no send** |
| capture (untracked) | Make a task (`t`) | `stub` | **NONE** here |
| capture | Dismiss (`x`) | `hide` dismiss | Session-only |
| all | Break down & start (`b`) | `breakdown` | REAL: `dots-overview breakdown <ref> --start` (local llm, `cli.py:223`) |
| all | Jump (`j`) | `jump` | REAL: `dots-jump <ref>` |

Evidence the panels are stubs:
- Reply Send: `pages/Detail.qml:136` `stub: true`; label by kind `:22`.
- Hand to agent: `pages/Detail.qml:200` `stub: true`.
- Key path: Ctrl+Enter says "Sending stays off. Nothing is sent from a key press." `CcState.qml:421`; footer says "Ctrl+Enter send (off)" `:288`.
- Failed run message: `a.label + " is read-only for now."` `CcState.qml:349`.
- Hide is memory only: `CcState.qml:152-162` writes `root.hidden`, "nothing is stored" (`docs/shell/specs/cc.md:44`). Reopen CC and Snoozed/Done items return. **This is why the user "cannot dismiss, reject, acknowledge".**
- Snooze options fixed: 30 min, after this task, tonight, tomorrow (`CcState.qml:258`) but they only hide until CC closes.

---

## 4. Time page sub-tabs (the SUBS list)

`SUBS` = `cc/js/Metrics.js:11-12`. Mirrored by `CcState.subLabels` (`CcState.qml:261-262`) and `Keys.SUBTABS` (asserted equal in `tst/tst_metrics.qml:392`).

Order today (10): `today, week, days, heatmap, zones, progress, report, screen, reminders, agents`.

| Sub-tab | File | Data source | Works / stub |
|---|---|---|---|
| Today | inline `TimePage.qml:194-385` | `activity.json`, `mirror.json` | Works. Focus Start/Stop/Break REAL (`:344-346` -> `dots-overview focus`). Focus is a plain start/stop timer, no blocks, no Salah |
| Week | `time/WeekTab.qml`, `WeekChart.qml` | `metrics.json` | Read-only |
| Days | `time/DaysTab.qml` | `metrics.json` | Read-only |
| Heatmap | `time/HeatTab.qml` | `metrics.json`, legacy `heatmap.json` fallback (`TimePage.qml:~405`) | Read-only |
| Focus zones | `time/ZonesTab.qml` | `metrics.json` `zones` | Read-only; no Salah awareness found in QML |
| Progress | `time/ProgressTab.qml` | `metrics.json` | Read-only |
| Report | `time/ReportTab.qml` | `metrics.json` | Copy + save local; "Run daily report" REAL (`ReportTab.qml:138`, `Actions.report`) |
| Screen and health | `time/ScreenTab.qml` | `metrics.json` | Read-only |
| Reminders | `time/RemindersTab.qml` | `metrics.json` | Done/Snooze hide for this session only, "task list is unchanged" (`TimePage.qml:103-112`) |
| Agents | `time/AgentsTab.qml` (372 lines) | `agent-metrics.json` | Read-only numbers + jump to live pane |

Stale doc: `docs/shell/specs/cc.md:59` still says Days, Zones, Progress, Screen, Reminders have "no data source yet". That is out of date: those tabs exist and read `metrics.json` (`TimePage.qml:5-8` header comment). Doc fix, not a code gap.

### How the Time > Agents tab is wired (migration target)

1. `CcState.qml:50-69`: `FileView` on `Feed.dir + "/agent-metrics.json"` and `/away.json` -> `agentMetrics` (`AM.parse`), `awayModel`. Comment: "Read here so the Agents page and Time > Agents share one reader" (`:34-35`).
2. `TimePage.qml:437-446` mounts `AgentsTab` with `parsed: CcState.agentMetrics`, `titles: CcState.refTitles`, `liveRows: CcState.agents`, signals `pick`, `periodPicked`, `jumpAsked`.
3. Rows -> live pane: `AgentsTab.liveFor` (`AgentsTab.qml:36-43`) matches `row.key` to `CcState.agents[].name`, needs `item.raw` and `item.jump`.
4. Jump: `TimePage.agentJump` (`:~118`) -> `CcState.jumpRow` (`CcState.qml:207-212`) -> `Actions.jump` -> `dots-jump`.
5. Keys: `K.PAGE_ACTIONS["time/agents"]` = only `o` (`Keys.js:50`). No other action.
6. Reverse link: AgentsPage button "Time, Agents" calls `CcState.openTimeAgents()` (`AgentsPage.qml:163`, `CcState.qml:200-204`).
7. Content: runs, prompts, active time, wait-on-you time, tokens by kind, est. cost (list price, "est."), tables by agent/ticket/model, 30-day series, subagent share (`AgentsTab.qml:8-13`). `docs/contracts/agent-metrics.schema.json` and `tokens.schema.json` define the files.

Migration seam: all state is already in `CcState` (`agentMetrics`, `awayModel`, `agents`, `agentsShown`). Moving AgentsTab into the Agents page means re-parenting one component and removing `agents` from `SUBS` + `subLabels` + `Keys.SUBTABS` + `PAGE_ACTIONS["time/agents"]` + tests.

---

## 5. Agents page and Tasks page

### Agents page (`pages/AgentsPage.qml`)
- Columns STATE / FOR / AGENT / WORKING ON / LAST (`:~48`). Rows from `CcState.agentsShown` built by `Q.agentRows` (`Queue.js:322`) from attention items, `now.json` agent, `activity.json` byAgent, per-session docs (`CcState.qml:107-117`).
- Only action per row: `Open` -> `CcState.jumpRow` (`:93`). Keys: `o` open, `t` time (`Keys.js:46`).
- Summary cards: today card (`AM.todayCard`) and away/gap card (`away.json`).
- **Missing**: allow/deny, send prompt, stop/pause, spawn, hierarchy, ownership, budget. No agent id/metadata beyond name and ref.

### Tasks page (`pages/WorkPage.qml`), views Today / Board / All (`CcState.qml:259`)
| Control | Line | State |
|---|---|---|
| Done | `:87` | `stub` |
| Break down with agent | `:88` | REAL (`Actions.breakdown`) |
| Blocked on someone | `:89` | `stub` |
| Comment | `:90` | `stub` |
| Copy link | `:91` | `stub` |
| Make ticket (unticketed work) | `:232` | `stub` (backend exists: `Actions.untracked`, below, but UI not wired) |
| "Waiting on others" card | `:185` | text: "No data source yet" |
| "Your captures" card | `:202` | text: "No data source yet" |

---

## 6. Actions singleton: every exec

`modules/overview/Actions.qml` (51 lines). Every write is `Quickshell.execDetached` with an argv array (`:5-7`).

| Function | Line | Exec | Called from | Backend |
|---|---|---|---|---|
| `breakdown(item)` | `:17-22` | `dots-overview breakdown <ref> --start` | `CcState.run`, `WorkPage:88`, key `b` | Real: `nix/pkgs/dots-overview/dots_overview/breakdown.py` (local llm) |
| `untracked(action,item)` | `:25-32` | `dots-overview untracked promote|ignore <day> <project>` | **No CC caller found** (grep of `modules/cc`) | Real in CLI `cli.py:~238`; unused by CC UI |
| `jump(item)` | `:34-39` | `dots-jump <ref>` | `CcState.openUrl/run/jumpRow/openTask` | Real: `home/private_dot_local/private_bin/executable_dots-jump`, `jump.py` |
| `report()` | `:41-43` | `dots-overview report` | `ReportTab:138`, `TimePage:125` | Real |
| `focus(start|stop|break)` | `:46-50` | `dots-overview focus <action>` | `TimePage:344-346`, `CcState:406-409`, IPC | Real, persists timer state only (`cli.py:~233`) |

Other exec in CC: `xdg-open` and `hyprctl dispatch` (focus browser) in `CcState.qml:187-191,170-173`.

Gaps by name (no `Actions.*` exists): `allow`, `deny`, `reply`, `comment`, `sendToAgent`, `markDone`, `dismiss` (persistent), `acknowledge`, `snooze` (persistent), `makeTask`, `fixInRepo`, `startBlock`.

---

## 7. Data inputs (all files, all read-only)

| File | Reader | Used by |
|---|---|---|
| `now.json`, `activity.json`, `attention.json`, `heatmap.json`, `mirror.json`, `meta.json` | `modules/overview/Feed.qml:140-145` (six `Doc`s) | Queue, Inbox, Agents, Tasks, header |
| `agent-metrics.json`, `away.json` | `CcState.qml:50-69` | Agents page, Time > Agents |
| `metrics.json` | `TimePage.qml:30-45` | 8 Time sub-tabs |
| session docs | `CcState.setSession` (`:119`) | Agents rows |
| `close.json` (contract only, PR3) | not read in main tree | in-flight, see 9 |

Dir: `Feed.dir` = `$DOTS_OVERVIEW_STATE_DIR` or `~/.local/state/dots-overview` (`Feed.qml:16-17`). Producer: `nix/pkgs/dots-overview/dots_overview/` (`cli.py` commands: fast, metrics, ingest, local, attention, sync, detect, report, breakdown, jump, focus, untracked, notifylog, task...).
Sources behind attention: `sources_erp.py`, `sources_gh.py`, `sources_notify.py`, `sources_ops.py`. ERP is a **source** only; no write path (`sources_erp.py` is a reader).
Slack/mail: ingested as `msg`/`mail` kinds in attention; no reply channel in CC.

---

## 8. IPC surface (`qs -c dots ipc call <target> <fn>`)

Defined in `ipc/Ipc.qml` unless noted. CC-relevant first.

| Target | Functions | Line |
|---|---|---|
| `dots.cc` | `toggle(tab)` (queue, inbox, agents, work, time; empty = last) | `Ipc.qml:144-153` |
| `dots.overview` | `toggle()`, `panel(page)`, `focus(action)` | `modules/overview/OverviewHost.qml:69-74` |
| `dots.sidebar` | `toggle()` | `Ipc.qml:155-163` |
| `dots.notif` | `toggle()`, `dnd()`, `count()`, `stored()` (test hooks) | `:179-188` |
| `dots.ret` | `back()` | `:171-177` |
| `dots.bar` | `reload`, `lamp`, `calendar`, `media`, `caffeine`, `ctx` | `:34-48` |
| `dots.quick`, `dots.system` | `toggle()` (same popout) | `:50-60` |
| `dots.launcher` | `toggle(prefix)`, `query(text)` | `:67-83` |
| `dots.away`, `dots.session`, `dots.winswitch`, `dots.wallpaper`, `dots.logomenu`, `dots.scratchpad`, `dots.restore`, `dots.tiling`, `dots.workspaces`, `dots.capture`, `dots.osd` | toggle/next/prev/etc. | `:85-203` |

CC IPC gaps:
- `dots.cc` only toggles. No `subtab`, no `select`, no `act`, no `state` query, no `ask` (summon assistant). So an external agent or the assistant keybind cannot drive or read CC.
- No agent-facing IPC at all: no `dots.agent.*`, no capture/idea intake, no `dots.notif dismiss/act`.
- Keybinds found: `Super+Shift+N` -> inbox, `Alt+I` -> queue (`home/private_dot_config/hypr/hyprland.lua.tmpl:343,411`). Other openers: bar `Bar.qml:133-134`, logo menu `LogoCtl.qml:84`, sidebar `Sidebar.qml:50`, agent popout `AgentPopout.qml:28`.

---

## 9. In flight (do not plan against)

- **PR3 Close sub-tab**: worktree `.claude/worktrees/feat-close-tab` exists (confirmed by `ls`, not entered). Brief: adds `cc/js/Close.js`, `pages/time/CloseTab.qml`, a SUBS entry after Report, `Actions.closeAnswer/closeRefresh`. Not in main tree: grep of `modules/cc` finds no `Close` sub-tab. Contract already in main: `docs/contracts/close-json.md`, `close.schema.json` (writer `timetrack close --refresh`, `close-json.md:8-12`).
  - Effect on this map: SUBS becomes 11 entries; `Keys.SUBTABS`, `subLabels`, `tst_metrics.qml:392` all change. First `Actions.*` that writes **answers back** to timetrack (local).
- PR4 (login gap ask) not started.
- Other worktrees present (not examined): `feat-alert-to-pr`, `feat-close-registry`, `feat-untracked-promote`, `feat-work-journal`. `feat-untracked-promote` likely wires `Actions.untracked` into UI: **verify before planning "Make a task"**.

---

## 10. Works vs stub, one screen

| Works today | Stub or missing |
|---|---|
| Read 8 JSON feeds, stale mark | Allow once / Deny |
| Jump to herdr pane or URL | Reply, Comment, Draft, Send to agent, Hand to agent |
| Break down + start (local llm) | Done, Blocked, Copy link, Make ticket/task, Fix in repo |
| Focus start/stop/break (25 min timer only) | Time-blocks, goals, Salah-aware zones |
| Run daily report | Persistent dismiss/ack/snooze |
| Time metrics, tokens, est. cost (read) | Token budgets, throttling, projections, alerts |
| Keyboard model, help overlay, tests | CC IPC beyond `toggle` |
| Session-only hide + Undo | Hierarchy / org view, agent control, ids, inter-agent comms |

## 11. Constraint touchpoints (for planners)

- Spec says "Nothing is ever sent" (`docs/shell/specs/cc.md:48`) and `CcState.qml:15` says "writes are local argv execs". Un-stubbing any remote action changes both: needs user decision.
- Stub rule is encoded in data (`remote: true`, `Queue.js:233-234`). Flipping `effect` from `stub` to a real effect plus `Actions.*` is the minimal seam; `canRun` (`:264`) and `Btn.stub` (`Detail.qml:100`) already follow it.
- Test harness: `modules/cc/tst/check.py` plus `tst_*.qml`; fixtures under `tst/fixtures/`. Any new Action needs a fixture scene.
