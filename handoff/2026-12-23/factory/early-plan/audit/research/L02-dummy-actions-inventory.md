# L02 Inventory: disabled, dummy and "read only for now" actions

> TL;DR: 41 inert controls across 7 surfaces. One shared mechanism (`stub: true`) makes most of them.
> Two data files the popups want (`agents.json`, `calendar.json`) have NO writer anywhere.

Root = `home/private_dot_config/quickshell/dots/modules/` (shortened `M/`). Spec = `docs/shell/specs/barpop.md`.

---

## 1. Why they are dead (root causes)

| # | Cause | Evidence |
|---|---|---|
| 1 | Spec rule: "Nothing is sent. No mail, Slack, ERP or GitHub write from any path. ERP is read-only." | `docs/shell/specs/barpop.md:50-52` (section 6, rule 3) |
| 2 | Spec lists the stubs by name as intended | `barpop.md:30-34` (section 4) |
| 3 | Three separate `Btn` types share the `stub` flag, default tip "read-only for now" | `M/barpop/Btn.qml:5,12-14`; `M/cc/parts/Btn.qml:7-8,17,20-21`; sidebar `SideButton` (`M/sidebar/parts/SideButton.qml:8`) |
| 4 | System menus use `off(why)` = `{op:"off"}`, rendered disabled | `M/system/js/Menus.js:8,14-18,24` |
| 5 | No writer exists for `agents.json` or `calendar.json` (grep of `home/` outside `modules/` finds none) | `barpop.md:23-25` says "proposed, no writer yet"; readers at `M/barpop/AgentsDoc.qml`, `M/calendar/CalendarDoc.qml` |
| 6 | The CC has no verb layer beyond local ones | `M/cc/parts/CcState.qml:349` (`a.effect === "stub"` says "read-only for now"); `M/overview/Actions.qml` has only `handle, breakdown, untracked, jump, report, focus` (lines 10-46) |

---

## 2. What WORKS today (local only)

| Surface | Control | Handler | Cite |
|---|---|---|---|
| Waiting row | Open (https only) | `xdg-open` argv via `root.openUrl` | `M/barpop/WaitingPanel.qml:185`; spec `barpop.md:40` |
| Waiting row | Jump | `dots-jump <ref>` via `Actions.jump` | `WaitingPanel.qml:186`; `M/overview/Actions.qml:34` |
| Waiting footer | Open sidebar | `Ui.toggleSidebar()` | `WaitingPanel.qml:214-219`; `barpop.md:42` |
| Agent card | Jump to pane | `root.jump(card.modelData.ref)` | `M/barpop/AgentPanel.qml:126` |
| Tray | row click, chevron drill, menu entry | `item.activate()`, `QsMenuOpener`, `triggered()` | `barpop.md:43`; `TrayPanel.qml:145` (Menu) |
| Quick tiles | Wi-Fi, BT, Quiet (DND), Night light | `Net.setWifi`, `Bt.setPowered`, `notifs.dnd`, `NightLight.toggle` | `M/quick/QuickPanel.qml:35,42,49,57` |
| System tiles | wifi/bt/quiet/vpn/mic/night/awake/perf/theme | `op()` or `argv()` | `M/system/js/Menus.js:104-121` |
| System menus | nmcli, tailscale, wpctl, powerprofilesctl, power menu | argv arrays | `Menus.js:169-266,346,373-381` |
| CC detail | Open, Jump, Break down, Queue (hide), Dismiss (hide), Snooze (compose panel) | `Actions.jump/breakdown`, local hide | `M/cc/js/Queue.js:232-262,263-271`; `CcState.qml:194-226` |
| CC focus | start/stop/break | `Actions.focus(...)` | `CcState.qml:406-409` |
| Notifications | Dismiss x, Clear all, DND, default-action click, action buttons | `notification.dismiss()`, `clearAll()`, `invoke()` | `M/notif/NotifCard.qml:41-45,84,134`; `NotifCenter.qml:34,51`; `NotifServer.qml:79-82,110-112` |
| Notification toasts | Timeout | `expireTimeout*1000` else 6000 ms | `M/notif/Toast.qml:22,52` |

> **Conflict with the brief.** The user says notifications cannot be dismissed, have no actions, never time out.
> Source shows dismiss, per-action buttons and a 6 s toast timer all coded.
> Needs a live repro before planning (see section 7). Not verified here.

---

## 3. STUBS: barpop popups (surface > button > handler > data needed)

### 3a. Salah popover

| Button | Current handler | Cite | Data/backend it would need |
|---|---|---|---|
| Salah mode | `stub: true` (no onClicked) | `M/barpop/SalahPanel.qml:202` | A mode flag file/service (e.g. mutes notifs, shortens focus blocks); consumers: notif quiet, focus planner |
| Snooze 10 m | `stub: true` | `SalahPanel.qml:203` | A snooze timestamp on the prayer reminder; a timer owner |
| Tomorrow | `stub: true` | `SalahPanel.qml:205` | Tomorrow's times: `prayer-times.conf` holds today only (`barpop.md:19-21`); needs a calculator source |
| Gear | dead `MouseArea`, opacity 0.45, tip "read-only for now" | `SalahPanel.qml:46-65` | A settings target (method, offsets, iqamah rules) |
| Prayer logging | absent "by the board" | `barpop.md:34` | A log store (local only) |

### 3b. "Waiting on you" popover

| Button | Current handler | Cite | Data/backend it would need |
|---|---|---|---|
| Snooze | `stub: true` | `M/barpop/WaitingPanel.qml:187` | Per-item snooze state keyed by attention `id`; writer into `attention.json` or a sidecar the Feed honours |
| Done | `stub: true` | `WaitingPanel.qml:188` | Ack/resolve verb per source: mail (mark read), chat (read marker), herdr, alert, ERP ticket |
| Draft | listed as stub in spec/Popout header, no button found in the panel | `WaitingPopout.qml:9`; `barpop.md:31` | Reply compose plus a send path (breaks the never-send rule) |
| Open / Jump greyed | by data: `canOpen`, `canJump` false | `WaitingPanel.qml:185-186` | Items need `url` / `ref` populated by each source |

Note: the brief's problem row "New message in a CI alerts channel" has Open/Jump greyed because the item lacks `url`/`ref`, and Snooze/Done are unconditional stubs.

### 3c. Agent popover

| Button | Current handler | Cite | Data/backend it would need |
|---|---|---|---|
| Approve once | `stub: true` | `M/barpop/AgentPanel.qml:124` | Write into the agent's herdr pane (a keystroke/answer) or a permission-grant API; per-ask id, grant scope |
| Deny | `stub: true` | `AgentPanel.qml:125` | Same channel, deny verb |
| Answer | stub (spec) | `barpop.md:31`; header `AgentPanel.qml:7` | Text-to-pane: `herdr` send-keys/ask endpoint (not inspected here) |
| Approve all | stub (spec) | `barpop.md:31` | Grant policy store plus audit log |
| Running / paused / done / budget sections | hidden when file absent | `M/barpop/js/Agents.js:6,33-41`; `barpop.md:23` | Writer of `agents.json` `{v:1, running, paused, done, budget}`. None exists. |

### 3d. Tray popover

| Button | Current handler | Cite | Data needed |
|---|---|---|---|
| Pin | `stub: true` | `M/barpop/TrayPanel.qml:146` | Persisted per-app rule file |
| Hide | `stub: true` | `TrayPanel.qml:148` | Same rule file, honoured by the bar tray |
| Menu | disabled only when app lacks a menu | `TrayPanel.qml:145` | none (works) |

### 3e. Calendar popover

| Button | Current handler | Cite | Data needed |
|---|---|---|---|
| Add event | `stub: true` | `M/calendar/CalendarPanel.qml:433` | A calendar write backend (local file or remote API). Remote write conflicts with never-send/work-mail rules |
| Open calendar | `stub: true` | `CalendarPanel.qml:432` | A target app/URL; none configured ("no calendar source") |
| Strip Join | `stub: true` even when `link` exists | `CalendarPanel.qml:95-101`; `M/calendar/js/Cal.js:138` | Trivial: `xdg-open <https link>` (same as Waiting Open). Pure local, no reason to be a stub |
| Events at all | none unless `calendar.json` exists | `M/calendar/CalendarDoc.qml`; `barpop.md:24-25` | Writer of `calendar.json` `{v:1, events:[...]}`. None exists |

---

## 4. STUBS: quick settings and system module

| Surface | Control | Current handler | Cite | Data/backend it would need |
|---|---|---|---|---|
| Quick view | Settings gear | `live: false`, why "not wired yet" | `M/system/QuickView.qml:38-43` | Target: a settings app or a CC page |
| Quick view | Notifications list (4 logged) | plain text rows, `slice(0,4)`, no click | `QuickView.qml:115-143` (rows are strings: `s.notifs`) | Notification objects (id, app, icon, actions) not strings; reuse `NotifCard` |
| Quick view | Brightness "?" | meter `avail` false when no backlight read | `QuickView.qml:57-62`; `M/services/Brightness.qml` | Backlight device or DDC; check why unavailable |
| Tailscale tile / menu | greyed | `s.ts.installed` false | `Menus.js:114,253-268` | Tailscale installed (environment, not code) |
| Tailscale menu | Admin page | `off(READ_ONLY)` | `Menus.js:268` | URL to open (local `xdg-open`) |
| Tailscale menu | Send a file, Sign out | no act, so `off()` | `Menus.js:268` | `tailscale file cp`, `tailscale logout` argv plus a picker |
| Wi-Fi menu | Join other network | `off("needs a password prompt")` | `Menus.js:186` | Secret prompt (a Polkit-like card exists: `M/session/PolkitCard.qml`) |
| Wi-Fi menu | Share as QR | `off()` | `Menus.js:186` | `nmcli dev wifi show-password` plus QR render |
| Bluetooth menu | Pair new device, Audio codec | `off("needs a pairing prompt")`, `off()` | `Menus.js:210` | `bluetoothctl` agent/pair flow, codec switch |
| Theme menu | Mode Light / Follow time | `off("dots-theme is dark only")` | `Menus.js:334` | Light palette plus time-based switch in dots-theme |
| Theme menu | Swatches row | `act: off()` | `Menus.js:338` | Click to apply palette (links to the wallpaper-colour bug) |
| Theme menu | Pick wallpaper, Theme settings | actions with no act, so `off()` | `Menus.js:340` | Open wallpaper module / theme page |
| Session menu | Back up, then shut down | `off("needs a chained command")` | `Menus.js:383` | Chained job runner (backup then poweroff), local script |
| Window context menu | Send screenshot to agent | `off(READ_ONLY)` | `Menus.js:398` | Screenshot to a herdr pane/agent inbox |

---

## 5. STUBS: Control Centre

| Page | Control | Current handler | Cite | Data/backend it would need |
|---|---|---|---|---|
| Queue/Detail | Allow once (agent) | effect `stub`, `canRun` false | `M/cc/js/Queue.js:241,265` | Same as barpop Approve (herdr write) |
| Queue/Detail | Deny (agent) | effect `stub` | `Queue.js:241` | Same |
| Queue/Detail | Fix in repo (alert) | effect `stub` | `Queue.js:245` | An agent dispatch to a repo task; ERP/GitHub context |
| Queue/Detail | Make a task (capture) | effect `stub` | `Queue.js:253` | Task create (local, then ERP) |
| Queue/Detail | Reply / Comment / Draft reply: Send | compose types locally, Send `stub: true` | `M/cc/pages/Detail.qml:107,136`; `Queue.js:13,234` | Per-source send: Slack, mail, ERP/HD comment, GitHub. Never-send rule |
| Queue/Detail | Send to agent: "Hand to agent" | grant toggle local, button `stub: true` | `Detail.qml:141,194,200`; `CcState.qml:384` | Message into an agent pane plus a thread-scoped grant record |
| Queue/Detail | Snooze / Remind | opens a panel, no persistence | `Queue.js:243,248` (mode "snooze") | Snooze store consumed by Feed |
| Work (Now) | Done | `stub: true` | `M/cc/pages/WorkPage.qml:87` | Task complete in local store then ERP |
| Work (Now) | Blocked on someone | `stub: true` | `WorkPage.qml:89` | Blocker state + who; ERP field |
| Work (Now) | Comment | `stub: true` | `WorkPage.qml:90` | ERP/HD comment write (decision #3: ERP read-only) |
| Work (Now) | Copy link | `stub: true` | `WorkPage.qml:91` | Trivial: `wl-copy` of the ticket URL. No reason to stub |
| Work | Make ticket (untracked) | `stub: true` | `WorkPage.qml:232` | ERP ticket create; `Actions.untracked` exists (`overview/Actions.qml:25`) |
| Agents page | Row button | `CcState.jumpRow` (jump only) | `M/cc/pages/AgentsPage.qml:85-93` | No answer/approve/pause/kill verbs; list-only |
| Time/Reminders | task list | read-only from here | `M/cc/pages/time/RemindersTab.qml:10` | Edit verbs |

---

## 6. STUBS: sidebar

| Button | Current handler | Cite | Data/backend it would need |
|---|---|---|---|
| Reply | `enabled: false`, tip "read-only for now" | `M/sidebar/parts/SideFooter.qml:44` | Send path per source |
| Agent | `enabled: false` | `SideFooter.qml:45` | Hand-to-agent channel |
| Queue | `enabled: false` | `SideFooter.qml:46` | Local queue store (no remote write, could be live today) |
| Snooze | `enabled: false` | `SideFooter.qml:47` | Snooze store |
| Expand | live (local) | `SideFooter.qml:6` | works |

---

## 7. Cross-cutting findings

1. **Four action verbs unlock ~70% of the stubs.** `ack/done`, `snooze`, `answer/approve-to-agent`, `send/comment`.
   ├─ ack + snooze: local state, no rule change needed. Unlocks Waiting Snooze/Done, CC Snooze, sidebar Snooze.
   ├─ approve/answer-to-agent: write into a herdr pane. Not a "send to a person", so arguably outside never-send. Decision for the user.
   └─ send/comment (Slack, mail, ERP, GitHub): needs the never-send and ERP-read-only rules changed. Decision for the user.
2. **Three stubs need no rule change and are plain local work:** calendar Join (`CalendarPanel.qml:101`), CC Copy link (`WorkPage.qml:91`), Tailscale Admin page (`Menus.js:268`).
3. **Two missing producers:** `agents.json`, `calendar.json`. UI and readers exist; nothing writes.
4. **Queue button in sidebar and CC is `hide: "queue"` in CC (live) but `enabled: false` in sidebar:** inconsistent (`Queue.js:242` vs `SideFooter.qml:46`).
5. **Three duplicated button components** (`barpop/Btn`, `cc/parts/Btn`, `sidebar/SideButton`) each carry their own stub logic. A single verb registry plus one `Btn` removes the triple edit.
6. **Notification brief conflict:** coded dismiss/actions/timeout exist (section 2). Need live check: is `Quickshell` notification server the active daemon (another daemon may own `org.freedesktop.Notifications`), do `notify-send` items carry actions, does the Quick view list (strings only, `QuickView.qml:136`) get mistaken for the panel.
7. **Not inspected:** the `bar` module's own buttons, `moments`, `launcher`, `session`, `overview` internals. Tests under `tst/` skipped.

---

## 8. Counts

| Surface | Stubs | Live |
|---|---|---|
| Salah | 4 (+ logging absent) | 0 |
| Waiting | 2 (+ Draft in docs) | 3 |
| Agent | 2 coded + 2 spec-only | 1 (+ 4 sections need a writer) |
| Tray | 2 | 3 |
| Calendar | 3 (+ events source missing) | 0 |
| Quick/System | 14 | tiles, sliders, power |
| CC | 12 | open, jump, breakdown, hide, focus |
| Sidebar | 4 | 1 |
| Notifications | 0 coded (see conflict) | 5 |
