# X07 Notification UX for Linux shells (external research)

**TL;DR**
Your server already tracks notifications and sets `actionsSupported: true`.
The panel just never renders actions, icons, groups or timeouts.
Build a dots-owned rules table (mako/Noctalia style) plus a separate "Waiting on you" store.

> Do not make DND one switch. Make it tiers: salah, blocked agent, VIP, critical.

---

## 1. Freedesktop spec: what a shell must honour

Sources: [protocol](http://specifications.freedesktop.org/notification/latest/protocol.html), [hints](http://specifications.freedesktop.org/notification/latest/hints.html)

| Field | Meaning | Shell duty |
|---|---|---|
| `actions` | flat list `[id, label, id, label...]` | render a button per pair |
| action `default` | NOT in spec, de facto convention | click on card body invokes it |
| `expire_timeout` | `-1` server decides, `0` never, else ms | map `-1` to per-urgency default |
| `replaces_id` | non-zero replaces atomically | update card in place, no new toast |
| `urgency` hint | byte 0 low, 1 normal, 2 critical | drives timeout, DND bypass, colour |
| `category` hint | e.g. `email.arrived`, `im.received` | grouping and routing key |
| `desktop-entry` | .desktop name | icon lookup, stable app key |
| `image-data` / `image-path` | avatar or preview | show beside the app icon |
| `resident` | keep after action invoked | do not remove on button click |
| `transient` | skip persistence | toast only, not in history |
| `action-icons` | action ids are icon names | optional, skip |
| `sound-name`, `suppress-sound` | audio | honour suppress under DND |
| `x-canonical-*`, `x-kde-*` | vendor | ignore |

Close reasons: `1` expired, `2` dismissed by user, `3` CloseNotification call, `4` undefined.
Apps use the reason to decide whether to re-notify, so call the right one.

Capabilities strings: `actions`, `body`, `body-markup`, `body-hyperlinks`, `body-images`, `icon-static`, `persistence`, `sound`, `action-icons`.
`ActivationToken` is sent before `ActionInvoked`, so a click can focus the sender window on Wayland.

---

## 2. What Quickshell exposes

Sources: [NotificationServer](https://quickshell.org/docs/v0.2.0/types/Quickshell.Services.Notifications/NotificationServer/), [Notification](https://quickshell.org/docs/v0.2.0/types/Quickshell.Services.Notifications/Notification/)
(Newer docs exist at v0.3.x; verify against the installed version.)

| API | Notes |
|---|---|
| `NotificationServer` flags | `actionsSupported`, `imageSupported`, `bodySupported`, `bodyMarkupSupported`, `bodyHyperlinksSupported`, `bodyImagesSupported`, `actionIconsSupported`, `persistenceSupported`, `inlineReplySupported`, `keepOnReload`, `extraHints` |
| signal `notification(n)` | set `n.tracked = true` or it is dropped |
| `trackedNotifications` | ObjectModel, bind a `ListView` to it |
| `Notification` read props | `id`, `appName`, `appIcon`, `desktopEntry`, `summary`, `body`, `image`, `urgency`, `expireTimeout` (seconds), `actions`, `hints`, `resident`, `transient`, `hasInlineReply`, `lastGeneration` |
| `n.actions[i]` | `NotificationAction` with `identifier`, `text`, and `invoke()` |
| `dismiss()` | closes, reports reason 2 (user) |
| `expire()` | closes, reports reason 1 (timeout) |
| `sendInlineReply(text)` | needs `inlineReplySupported: true` on the server |
| `closed(reason)` signal | cleanup |

Gaps to know:
1. Quickshell does NOT enforce timeouts. The shell runs its own `Timer` and calls `expire()`.
2. Quickshell does NOT group. Grouping is a QML-side `appName` or `desktopEntry` model.
3. DND, history and persistence are all shell work.
4. `keepOnReload: true` re-emits tracked items on reload; guard against double toasts using `lastGeneration`.

**Local state** (`modules/notif/NotifServer.qml`, 119 lines):
`actionsSupported`, `bodySupported`, `imageSupported` are on; `keepOnReload` is on; critical is special-cased at line 37.
Not set: `inlineReplySupported`, `bodyMarkupSupported`, `bodyHyperlinksSupported`.
So the "no action buttons" complaint is a UI gap, not a server gap.

---

## 3. How other shells do it

| Shell | Grouping | Categories | Timeouts | DND | Icons | Source |
|---|---|---|---|---|---|---|
| **GNOME 46+** | by app (prototype) | none yet, moving to portals | app/server | single toggle, critical shows | by `desktop-entry` | [blog](https://blogs.gnome.org/shell-dev/2024/04/23/notifications-46-and-beyond/) |
| **KDE Plasma** | by app | per-app and per-event settings | per-urgency | DND, critical shown by default (setting), auto on fullscreen | app icon plus `image` | [docs](https://docs.kde.org/stable_kf6/en/plasma-workspace/kcontrol/notifications/) |
| **SwayNC** | `notification-grouping`, key is app `name_id`, group close-all, group goes critical if any member is | regex rules on `category`, `app-name`, `desktop-entry`, `summary`, `body` | `timeout`, `timeout-low`, `timeout-critical` (0 = sticky) | DND widget | latest member's `desktop_app_info` | [man](https://raw.githubusercontent.com/ErikReider/SwayNotificationCenter/main/man/swaync.5.scd), [group src](https://raw.githubusercontent.com/ErikReider/SwayNotificationCenter/main/src/notificationGroup/notificationGroup.vala) |
| **mako** | `group-by` criteria list, `invisible` hides non-first | criteria incl. `category`, `urgency`, `actionable`, `grouped` | `default-timeout`, `ignore-timeout` | **modes**: named mode gates criteria sections | `app-icon` | [man](https://raw.githubusercontent.com/emersion/mako/master/doc/mako.5.scd) |
| **Noctalia** | none noted | per-sender filters | `override_duration`, `allow_permanent` | **`bypass_dnd` per filter** | `colorize_icons` | [docs](https://docs.noctalia.dev/noctalia/v5.6.0/services/notifications/) |
| **Caelestia** | `NotifGroup.qml` / `NotifDockList.qml` in sidebar (grouping lives in the UI, not the service) | none | spec only | `shouldShowPopup()` blocks on DND, sidebar open, fullscreen; IPC toggle | `appIcon` + `image` | [Notifs.qml](https://raw.githubusercontent.com/caelestia-dots/shell/main/services/Notifs.qml) |

Patterns worth noting:
1. **Persist active vs history separately.** Caelestia writes `notifs.json` debounced (1 s). Noctalia encrypts history, retention in hours.
2. **First-match-wins rule list**, with a regex over summary/body (SwayNC, Noctalia). Predictable and testable.
3. **Group key = `desktopEntry`, fall back to `appName`.** `appName` alone fragments (`notify-send` vs `LAUNCHER`).
4. **Toasts and history are two outputs** of one rule (`show_toast`, `save_history`, `play_sound`).
5. **Suppress while sidebar open** (Caelestia): you are already looking.
6. **Fullscreen auto-DND** (KDE, Caelestia).

---

## 4. DND tiers that let the right things through

Prior art:
- **Android channels**: importance per channel (urgent, high, medium, low, none); user owns it; per-channel DND bypass. [docs](https://developer.android.com/develop/ui/views/notifications/channels)
- **iOS Focus**: allow-lists of people and apps, Time Sensitive bypass, repeated-call bypass, silenced items still land in a summary. [Apple](https://support.apple.com/guide/iphone/set-up-a-focus-iph646a6e4b2/ios)
- **Noctalia** `bypass_dnd` per filter; **KDE** critical-through setting; **mako** modes.

**Proposed shape (decision for the user):**

| Tier | Trigger (mode) | Toast | Sound | History / queue |
|---|---|---|---|---|
| `open` | default | all | normal | all |
| `focus` | active time block | only `pass` rules | none except pass | all, silent |
| `salah` | inside prayer window | only `critical`+VIP | none | all, held until window ends |
| `dnd` | manual | only `critical` | none | all |

Pass-through classes (rule `pass: true`, evaluated first match):
1. **Blocked agent**: an agent that cannot proceed without you. Source: dots agent bus, not D-Bus text matching.
2. **VIP**: sender list (Slack DM from named people, mail from VIP list). Kept in private `work.conf`, never in the public repo.
3. **Critical urgency**: D-Bus `urgency=2`.
4. **Incident**: CI-alert channel with prod tag.

Rules:
- Gate on **mode × rule class**, not on app name alone.
- Held notifications become **one digest** at tier exit (iOS summary), not a burst of toasts.
- Repeat bypass: same VIP twice in N minutes escalates one tier (iOS repeated-call idea).
- Salah mode should have a **minimum floor**: nothing but `critical` and incident, even for VIP, unless user opts in.
- Always log why an item was held or passed (`rule=vip-dm tier=salah`) so it is debuggable.

---

## 5. "Waiting on you" queue: Snooze / Done semantics

Prior art: [Linear inbox](https://linear.app/docs/inbox) (snooze `H`, returns to inbox at the time; read/unread; delete), [GitHub inbox](https://docs.github.com/en/subscriptions-and-notifications/how-tos/viewing-and-triaging-notifications/managing-notifications-from-your-inbox) (Done kept 3 months, Save, filters by `reason:`).

**Key idea: a notification is an event; a queue item is a commitment.**
A toast may vanish. The queue row stays until a human or a source resolves it.

| Action | Meaning | State change |
|---|---|---|
| **Open** | go to source | none (item stays) |
| **Jump** | focus the herdr pane or window | none |
| **Snooze** | hide until a time or a condition | `snoozed_until`; reappears at top |
| **Done** | I handled it | terminal; kept in history for audit |
| **Dismiss** | not for me, drop | terminal; no audit weight |
| **Auto-resolve** | source cleared it (agent unblocked, ticket closed) | terminal, marked `by=source` |

Design points:
1. **Snooze presets that fit this user**: `10 m`, `after this block`, `after Asr`, `tomorrow 09:00`. Link to the salah schedule (same calendar as Time tab).
2. **Condition snooze**: "until agent X finishes" is better than a clock.
3. **Done is never silent for problems.** A problem row needs an explicit Done, or the source must resolve it.
4. **Re-open on new activity**: if a Done thread gets a new message, the row returns as "again" (GitHub behaviour; Linear similar). Make this explicit and per-source.
5. **Sort**: problems first, then oldest (already your rule). Cap visible count; show "+N more".
6. **Dedupe by key** `(source, thread_id)` with `replaces_id` semantics, so one thread equals one row.
7. **Stale decay**: rows older than a threshold show age and surface a "still needed?" prompt instead of auto-deleting.
8. **Each row exposes actions from the source**: reply (inline reply capability), approve, acknowledge. Actions that cannot run must be absent, not disabled, or must say why.
9. **Undo** for Done and Dismiss for ~10 s.
10. **Idempotent actions**: Done twice is a no-op. Needed because ERP and mail sync can race.

Separation:
- **Notification store** (toasts, 24-72 h history, transient).
- **Waiting store** (commitments; only rows with a required human action).
- A notification may create a waiting row via rule (`queue: true`); the row can outlive its toast.

---

## 6. Icons, grouping, categories: concrete recipe

1. **Icon resolution**: `n.image` (avatar) first, then `n.appIcon`, then `.desktop` icon via `desktopEntry`, then a letter tile. Show the app icon small when an image is present.
2. **Group key**: `desktopEntry || appName`, plus optional `category` prefix (`email`, `im`, `transfer`). For dots-owned senders, a `x-dots-source` hint (via `extraHints` / `hints`) gives agent, mail, chat, problem, erp.
3. **Group header**: icon, app, count, "clear group", expand/collapse; latest item decides title and time; any critical member colours the group (SwayNC).
4. **Collapsed preview**: 1 line per newest item, `+N` badge.
5. **Panel sections**: Waiting (queue), Now (toasts), Earlier (grouped history).
6. **Toast timeouts**: `low 4 s`, `normal 8 s`, `critical sticky`, `ignore app value above 15 s` (mako `ignore-timeout`). Pause timer on hover. Do not time out while an action is hovered.
7. **Dismiss**: `×` calls `dismiss()` (reason 2). Timer calls `expire()` (reason 1). Swipe or middle-click dismisses a group.
8. **Screenshot-type notifications** (notify-send with a path in body): detect `image-path`/file in body, show a thumbnail and Open/Copy actions.

---

## 7. What to steal for this user

| # | Steal | From | Why |
|---|---|---|---|
| 1 | Render `n.actions` as buttons; default action on card click | spec, SwayNC | the "no action buttons" complaint |
| 2 | Own timeout `Timer` per urgency, pause on hover, call `expire()` | SwayNC, mako | fixes "dont timeout" |
| 3 | `dismiss()` on ×, group "clear all" | SwayNC | fixes "can't dismiss" |
| 4 | Group by `desktopEntry` fallback `appName`; critical colours group | SwayNC | grouping |
| 5 | First-match rule table with `show_toast / save_history / play_sound / queue / pass` | Noctalia, SwayNC | one testable policy file |
| 6 | Mode x rule tiers, `pass` flag per rule | Noctalia `bypass_dnd`, mako modes | blocked agent, VIP, salah |
| 7 | Digest on tier exit | iOS | held items return as one summary |
| 8 | Queue = commitments, with Snooze, Done, auto-resolve by source | Linear, GitHub | "Waiting on you" |
| 9 | Condition snooze ("until agent X finishes", "after Asr") | Linear snooze plus your salah data | ADHD-friendly |
| 10 | Suppress popups when sidebar is open or fullscreen | Caelestia, KDE | less noise |
| 11 | Debounced JSON persistence (1 s) for the active list | Caelestia | survives shell reload |
| 12 | Reason string on every hold or pass | own | debuggable DND |
| 13 | `inlineReplySupported` plus `sendInlineReply` for chat replies | Quickshell | real replies without leaving shell (needs a decision, see below) |

Local-only fit:
- All of the above runs on the machine; notification text never leaves it.
- VIP names and channel names live in private `work.conf` only; rule files in the public repo carry classes, not names (`tests/lint.sh`).

---

## 8. What NOT to copy

1. **Flat spec-only behaviour** (Caelestia has no grouping; GNOME grouping is only a prototype).
2. **Noctalia encrypted history.** Overkill for a local file, adds key handling. Plain 0600 file under `~/.local/state` is enough unless the user asks.
3. **Android "channel cannot be changed after creation"**; this user wants to tune rules.
4. **iOS-style ML summaries.** No Claude tokens on notification handling; rules only.
5. **Per-app popularity of `Done = delete`.** Keep Done rows for audit; the user wants a count of what got handled.
6. **Disabled buttons** as a placeholder. Hide an action unless it works, or show the reason.
7. **A single global DND switch** and **KDE critical-always-through**: critical during salah may still be wrong; make it a tier setting.
8. **Auto-DND on fullscreen only.** Your triggers are time blocks and salah windows, not just fullscreen.
9. **Regex on summary/body as the primary routing key** for agents; use a structured `x-dots-source` hint or the agent bus. Regex only as fallback for third-party apps.
10. **Writing history to the ERP.** Violates the local-only rule for timetrack-adjacent data. Agent and ticket events can already live in the ERP; notification text should not.

---

## 9. Decisions needed from the user

| # | Decision | Recommended |
|---|---|---|
| D1 | Chat/mail inline reply from the shell lifts the never-send rule | allow only via explicit user send action, draft-then-confirm; keep agents unable to send |
| D2 | Tier names and defaults (`focus`, `salah`, `dnd`) | as section 4 |
| D3 | Does Salah tier let VIP through? | no by default, opt-in |
| D4 | Snooze presets list | `10 m`, `after block`, `after Asr`, `tomorrow` |
| D5 | History retention | 72 h for notifications; Waiting rows until resolved |
| D6 | Done on a problem row | require source-resolve or explicit Done |

---

## 10. Gaps in this research

1. Did not read Quickshell C++ for `NotificationAction.invoke()` signature (inferred from docs structure); confirm in the installed version.
2. GNOME DND/urgent behaviour: sources were blog level; no gnome-shell source read.
3. Caelestia timeout enforcement was not visible in `Notifs.qml` (likely in popup UI files).
4. GitHub Done re-surface behaviour is not documented in the fetched page; stated as "GitHub behaviour" from general knowledge, mark unverified.
5. Linear "Done"/snooze-on-condition not documented; condition snooze is our own idea.
