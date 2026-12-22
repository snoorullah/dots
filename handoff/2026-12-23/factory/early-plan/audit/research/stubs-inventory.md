# Stubs inventory: every dummy, disabled or read-only action

> **TL;DR** Every write-to-the-outside action is a stub. Local-only effects work.
> One mechanism (a `stub` flag) disables ~45 buttons. No backend exists for any of them.

Paths below are relative to `home/private_dot_config/quickshell/dots/` (call it `Q/`).
Rule of the codebase: "its real action would send or write remotely, which nothing here ever does" (`Q/modules/barpop/Btn.qml:5-6`).

---

## 1. The mechanism (why it is everywhere)

| Component | Where | Effect |
|---|---|---|
| CC `Btn.stub` | `modules/cc/parts/Btn.qml:7-21` | disabled, tip "read-only for now" |
| barpop `Btn.stub` | `modules/barpop/Btn.qml:5,14` | same |
| `MButton.usable:false` | `modules/moments/MButton.qml:6,18-19` | same |
| `SideButton enabled:false` | `modules/sidebar/parts/SideFooter.qml:14,44-47` | same |
| `off()` act | `modules/system/js/Menus.js:14-18` | `{op:"off"}` renders disabled, "not wired yet" |
| `effect:"stub"` | `modules/cc/js/Queue.js:232-266` | `canRun()` returns false, status "X is read-only for now" (`CcState.qml:349`) |

---

## 2. Stubs, by surface

### 2.1 Control Centre: Queue / Inbox detail (the "actions are dummies" core)

| What user sees (file:line) | Should do | Backend needed |
|---|---|---|
| **Allow once** / **Deny** on agent item (`cc/js/Queue.js:241`) | answer the agent's permission prompt | herdr pane send-keys or agent-permission API |
| **Fix in repo** on alert (`Queue.js:245`) | dispatch a fixer agent | agent spawn pipeline |
| **Make a task** on capture (`Queue.js:253`) | create ERP Task | ERP write (CC is ERP read-only today) |
| **Send** / **Post comment** / **Save draft** (`cc/pages/Detail.qml:136`, label `:22`) | Slack reply / ERP+HD comment / mail draft | Slack write, ERP write, mail compose |
| **Hand to agent** (`Detail.qml:200`) | send item + context to an agent | herdr send / router agent |
| Reply, Send to agent, Comment, Draft reply open a compose box, typing is local, send disabled (`Queue.js:234-235`, `Detail.qml:107,141`) | same as above | same |
| Grant toggle "may reply once" (`CcState.qml:384`) is local state only | a real scoped permission | permission broker |
| Mail items "read-only here (replying is a stub)" (`Queue.js:13`) | reply/draft | mail-send (never-send rule) |

### 2.2 Control Centre: Tasks page (`cc/pages/WorkPage.qml`)

| Button (line) | Should do | Backend |
|---|---|---|
| **Done** `:87` | mark task done, stop clock | ERP write + `dots-task` |
| **Blocked on someone** `:89` | set blocked + who | ERP write |
| **Comment** `:90` | HD ticket comment | ERP write |
| **Copy link** `:91` | `wl-copy` ticket URL (local, trivially wireable) | none |
| **Make ticket** `:232` (for untracked time) | create ERP Task from untracked bucket | ERP write; `Actions.untracked` exists (`overview/Actions.qml:24-31`) but is not bound here |

### 2.3 Bar popovers

| Surface | Stubbed controls (file:line) | What user sees | Should do |
|---|---|---|---|
| Waiting on you | **Snooze**, **Done** `barpop/WaitingPanel.qml:187-188` | greyed (screenshot 2) | snooze/ack the item, persisted |
| Agent popup | **Approve once**, **Deny** `barpop/AgentPanel.qml:124-125` | greyed | answer agent. Header: "nothing here approves, denies or answers anything" (`barpop/js/Agents.js:6`) |
| Salah | **Salah mode**, **Snooze 10 m**, **Tomorrow** `barpop/SalahPanel.qml:202-205`; gear tip `:65` | greyed (screenshot 1) | toggle salah mode (wallpaper/focus hold), snooze adhan nudge, show tomorrow |
| Clock/calendar | **Open calendar**, **Add event** `calendar/CalendarPanel.qml:432-433`; strip button `:101` | greyed, "no calendar source" (`calendar/js/Cal.js:153`) | open/create events | calendar backend (none; only prayers on timeline) |
| Tray | **Pin**, **Hide** `barpop/TrayPanel.qml:146,148` | two blank-label icon buttons greyed | pin/hide tray item | local tray prefs file |
| Tray | **Menu** greyed only when app has no menu (`:145`) | works when `hasMenu` | n/a |

### 2.4 Sidebar (`modules/sidebar/parts/SideFooter.qml:44-47`)

| Button | State |
|---|---|
| Reply, Agent, Queue, Snooze | `enabled:false`, tip "read-only for now". Only **Expand** works (`:48`). Even local Queue/Snooze (which CC does session-locally) are dead here. |

### 2.5 Quick settings / system panel (`modules/system/`)

| Control (file:line) | State | Should do |
|---|---|---|
| Gear button `QuickView.qml:38-42` | `live:false`, "not wired yet" | open a settings page (none exists) |
| Brightness slider shows "?" | `Brightness.available` false, `services/Brightness.qml:11,31-33`; slider gated `Menus.js:346` pattern | needs a backlight/ddc backend on this host |
| Tailscale tile greyed | `ts.installed` false: `Menus.js:114,253-267` | all argv-wired, only absent binary |
| Join other network `Menus.js:186` | off "needs a password prompt" | nmcli connect + secret prompt |
| Share as QR `Menus.js:186` | off | qrencode + display |
| Pair new device `Menus.js:210` | off "needs a pairing prompt" | bluetoothctl pair flow |
| Audio codec `Menus.js:210` | off | pactl/wpctl codec switch |
| Tailscale Admin page `Menus.js:268` | off READ_ONLY | `xdg-open` (local) |
| Tailscale Send a file / Sign out `Menus.js:268` | no act, so `off()` | `tailscale file cp` / `logout` |
| Theme Mode Light / Follow time `Menus.js:334` | off "dots-theme is dark only" | light scheme in matugen/Theme |
| Theme swatches `Menus.js:338` | off | n/a (display) |
| Disconnect VPN when none active `Menus.js:235` | off "pick a connection below" | n/a |
| "Needs a chained command" item `Menus.js:383` | off | shell chaining (session menu) |
| **Send screenshot to agent** `Menus.js:398` | off READ_ONLY | herdr send with file path |
| "Notifications, N logged" list `QuickView.qml:115-140` | plain text, last 4 summaries, no click, no dismiss (`SystemPanel.qml:53-60` passes strings only) | actionable rows |

### 2.6 Scratch / quick capture / moments

| Control (file:line) | State | Should do |
|---|---|---|
| Scratch **Turn into task** `windows/js/Scratch.js:17` | stub | ERP task create |
| Scratch **Send to agent** `Scratch.js:18` | stub | herdr send |
| Scratch tabs Terminal, Snippet, Math, Ask `Scratch.js:9-12`, "Not built yet." `windows/ScratchPanel.qml:89-90` | `built:false` | four mini-tools |
| Capture **Tab agent**, **Ctrl+R remind** `moments/CaptureCard.qml:75-76,99-100,126` | keys swallowed, hints dimmed | route idea to agent / set reminder |
| Handed card **See what was sent** `moments/HandedCard.qml:87` | `usable:false` | read the sent message back |
| Nudge Jump disabled with no ref `moments/NudgeCard.qml:8` | by design | n/a |

### 2.7 Session-only fake persistence (looks done, is not)

These "work" but vanish on restart and never reach the source system.

| Action | Where | Reality |
|---|---|---|
| Snooze / Queue / Dismiss / Done | `cc/parts/CcState.qml:14,39,154-167,234`; copy `Queue.js:259-262` says "Hidden for this session" | in-memory map; source item still pending |
| Reminders **s** hide / **d** handled | `cc/pages/time/RemindersTab.qml:10`, `CcState.qml:247` | session only; task list "read-only from here" |
| Break down & start | `overview/Actions.qml:14-19` | real (`dots-overview breakdown`) but status text is optimistic (`Queue.js:263-264`) |

---

## 3. What WORKS today (all local, argv-only)

| Feature | file:line | Backend |
|---|---|---|
| Open / Jump to source or pane | `overview/Actions.qml:34-39`, `CcState.qml:214-228` | `dots-jump`, `xdg-open` |
| Break down & start | `Actions.qml:14-19` | `dots-overview breakdown` |
| Focus start / stop / break | `Actions.qml:46-52`, `CcState.qml:~417-424` | `dots-overview focus` (fixed 25 min: `nix/pkgs/dots-overview/dots_overview/nowstate.py:15`) |
| Untracked promote/ignore (action exists) | `Actions.qml:24-31` | `dots-overview untracked` (UI binding unconfirmed) |
| Report | `Actions.qml:41-43` | `dots-overview report` |
| Wi-Fi, Bluetooth, DND, night light, volume, brightness (when available), mic mute | `Menus.js:108-116`, `SystemPanel.qml:105-137` | services + `wpctl` |
| Tailscale (when installed), VPN down, SSH to peer, copy IP | `Menus.js:235,253-267` | `tailscale`, `nmcli`, `ghostty`, `wl-copy` |
| Wallpaper apply / shuffle / fav / folder / undo | `wallpaper/WallCtl.qml:91-103,135-142` | `py/wp.py` |
| Notification dismiss x, action buttons, Clear, DND | `notif/NotifCard.qml:41-45,84,134`, `NotifServer.qml:80-83`, `NotifCenter.qml:25,43` | Quickshell NotificationServer |
| Session menu | `session/SessionMenu.qml:9` | `loginctl`/`systemctl` |
| Tray Open / Menu | `barpop/TrayPanel.qml:144-145` | SystemTray |
| Scratch Save to notes, Pin; Capture Enter-queue | `Scratch.js:19-20`, `CaptureCard.qml:98` | local files |
| Time tab data (read only), agent metrics | `cc/pages/time/*.qml` | `metrics.json` |

---

## 4. Items the user named that are NOT button stubs

### 4.1 Notifications (screens 4-6)

Code has dismiss and actions, yet user reports they fail. **Needs a live repro** before blaming code.

| Claim | Evidence |
|---|---|
| x dismiss exists | `notif/NotifCard.qml:84` calls `notification.dismiss()` |
| Action buttons render only if sender gives actions | `NotifCard.qml:22,41-45,134`. `notify-send` rows have none, so none show |
| **No app icon / image** | `NotifCard.qml` renders `appName` text only (`:73`); no `appIcon`/`image` use anywhere in `notif/` (grep empty), though server advertises `imageSupported` (`NotifServer.qml:112`) |
| **No grouping / categories** | no `group`/`category` code in `notif/`; list is flat newest-first (`NotifCenter.qml:81`) |
| Panel never expires | tracked list holds until dismiss (`NotifCenter.qml:81`); only toasts time out |
| Toast timeout | `Toast.qml:22` (6 s default), `:75-79`. Critical never times out, hover pauses |
| Toast hide != dismiss | `Toast.qml:77` sets `alive=false`, notification stays tracked |
| Quick settings log is dumb text | `QuickView.qml:127-140` |

### 4.2 Detour logic (`moments/js/Moments.js`)

| Finding | Line |
|---|---|
| Detour = clock `away`, or focus off "home" 120 s | `Moments.js:84,129-146` |
| "Home" = terminal or profiles `Agents`/`Dev` only | `:85,86` |
| **No concept of "all agents running, nothing blocked"**. Detour assumes you must be at the task | `detour()` has no agent-state input |
| Bar shows one task | `bar/Bar.qml:101` `Model.taskText(Feed.task)`; `Feed.task = nowDoc.task` single (`overview/Feed.qml:56`); `BarModel.js:174-178` |

### 4.3 Wallpaper identical-colour bug (screen 7): root cause found

| Fact | Line |
|---|---|
| Tile swatch: only **surface** and **text** come from the wallpaper; accent, warn, fail are live `Theme.color.*` | `wallpaper/parts/WallTile.qml:69-73` |
| Preview swatches: same split, `src:"theme"` for accent/warn/fail | `wallpaper/js/Wall.js:116-122`, `WallPanel.qml:259` |
| `wp.py palette` returns no primary/accent at all (only surface, text, ratio, tags) | `wallpaper/py/wp.py:201-203` |
| Tile data drops everything but surface/text | `Wall.js:85` |

So 3 of 5 chips are the same on every wallpaper by construction. If surface/text also look identical, suspect the palette cache key `path:mtime` (`wp.py:177-182`) or matugen `--dry-run` output (`wp.py:187-190`); not reproduced here.

### 4.4 Focus timer
Fixed 25 min default, no task/goal/salah awareness: `nowstate.py:15` (outside Q/). Quickshell only sends start/stop/break (`Actions.qml:46-52`). No block model in any QML.

---

## 5. Missing entirely (no stub, nothing)

| Missing | Evidence |
|---|---|
| Real Agents panel in CC | `cc/pages/AgentsPage.qml:85-96` only a Jump button; Approve/Deny absent; `agents.json` is optional (`barpop/AgentsDoc.qml:5`) |
| Agent-to-agent comms, hierarchy view | no code in `Q/` |
| Token spend, budget, throttle UI | only retro metrics in `cc/pages/time/AgentsTab.qml:11-12`; no projection/limits |
| Time-blocks, goals, Salah-aware zones | `ZonesTab.qml` is read-only report |
| Summon-anywhere assistant | none (`QuickCapture` is queue-only) |
| Calendar source | `Cal.js:153` |
| Inbox send path (Slack/mail) | stub per 2.1 |

---

## 6. Backend needs, rolled up

| Need | Unblocks (count of stubs) |
|---|---|
| **A. herdr send/answer API** (keys, text, permission) | Allow/Deny x2 (CC, bar), Hand to agent, Send to agent x5 kinds, Scratch agent, Capture Tab, screenshot-to-agent: ~12 |
| **B. ERP write** (task create/update/comment, done/blocked) | Make a task, Make ticket, Done, Blocked, Comment x2, Scratch task, Post comment: ~8 |
| **C. Slack write** | Reply, Send for msg items: 2 |
| **D. Mail compose (draft only)** | Draft reply, Save draft: 2 |
| **E. Persistent attention state** (snooze/ack/done store the feed honours) | Snooze/Done x4 surfaces, sidebar x4, Reminders: ~10 |
| **F. Salah controller** | Salah mode, Snooze, Tomorrow: 3 |
| **G. Calendar source** | Open calendar, Add event, strip button: 3 |
| **H. Local-only quick wins** (no new backend) | Copy link, Admin page, Tray pin/hide, Scratch tabs, Light mode: ~7 |

---

## 7. Decisions this forces (for the user, not me)

1. **ERP read-only rule** (`CcState.qml:12-16` header): lift to scoped writes (A/B).
2. **Never-send rule** for mail/Slack: reply buttons need it relaxed, or keep draft-only for mail and allow Slack.
3. **timetrack local-only**: Done/Make ticket must not push timetrack data to ERP.
4. **Public repo**: no company channel names in fixtures when wiring.
