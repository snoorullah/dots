# L03 Notifications stack (read-only map)

Paths are relative to `/home/snoorullah/.local/share/chezmoi/home/private_dot_config/quickshell/dots/`
unless absolute. `N/` = `modules/notif/`.

> TL;DR: the daemon is real and covers the basics. Toasts time out, but the
> notification never leaves the centre. Nothing groups, icons, or tiers.
> Salah and VIP break-through exist only as UI text, not as code.

---

## 1. What is live right now

| Fact | Evidence |
|---|---|
| Quickshell owns `org.freedesktop.Notifications` | `busctl --user status` returns `PID=420337`, a `quickshell -p .../dots -n` process |
| Active shell is `quickshell` (not waybar+swaync) | `~/.local/state/dots-shell/active` = `quickshell`; `executable_dots-shell:28-33` |
| `swaync-client` processes linger (stale waybar-era leftovers) | `pgrep`: `swaync-client -df`, `-dn`; no `swaync` daemon matched |
| `attention.json` is live: waiting 4, failed 2, total 43 | `~/.local/state/dots-overview/attention.json` |

`dots-shell` exists to avoid the bus fight: `executable_dots-shell:10-13`, `:68-73`.

---

## 2. NotifServer: freedesktop spec coverage

File `N/NotifServer.qml` (119 lines).

| Spec feature | State | Evidence |
|---|---|---|
| Owns bus name, no fight with swaync | WORKS | probe `:91-102`; `held` flag `:16`; LazyLoader `:104-107` |
| `actions` + `ActionInvoked` | WORKS | `actionsSupported: true` `:110`; buttons `NotifCard.qml:20-26,118-148` |
| `default` action (click body) | WORKS | `NotifCard.qml:37-46` |
| `body` + markup | WORKS | `bodySupported: true` `:111`; `<img>` stripped `NotifCard.qml:33-35` |
| `image-data` / `image-path` hint | ADVERTISED, NEVER SHOWN | `imageSupported: true` `:112`; no `.image` read anywhere in `modules/` |
| `app_icon` | MISSING | `appIcon` exists in the Quickshell API but no QML reads it (grep of `modules/`, `services/`) |
| `expire_timeout` | HALF | read only by Toast `Toast.qml:22`; `-1` and `0` both become 6000 ms; `0` ("never") is not honoured |
| `urgency` | PARTIAL | only `Critical` is checked: `NotifServer.qml:37`, `Toast.qml:21`; Low and Normal are treated the same |
| `category` / `desktop-entry` / other `hints` | MOSTLY MISSING | `desktopEntry` used only for click-to-focus `NotifCard.qml:40`; `hints` never read, so no grouping or categories |
| `transient` / `resident` | MISSING | never read |
| `replaces_id` | WORKS | tested `tests/shell.sh:267-269`; Toast re-shows on summary/body change `Toast.qml:34-38` |
| `CloseNotification` from app | WORKS | tested `tests/shell.sh:270-272` |
| Inline reply | MISSING | `inlineReplySupported` not set; `hasInlineReply` unused. swaync config also off: `config.json.tmpl:25` |
| `bodyImagesSupported` | OFF (default) | not set `:108-117` |
| `extraHints` / persistence capability | MISSING | not set |
| Sound on receive | MISSING under Quickshell | only the swaync config runs `dots-sound message` (`config.json.tmpl:42-45`); no QML calls it |
| Notification log persisted across restart | MISSING | only `dnd` persists (`:18-28`); `keepOnReload: true` `:109` keeps objects over a config reload only |

Server API available but unused (from `quickshell-service-notifications.qmltypes`):
`expire()`, `dismiss()`, `sendInlineReply()`, `hints`, `image`, `appIcon`, `resident`, `transient`.
Only `dismiss()` is called anywhere in `N/`.

---

## 3. Why timeout and dismiss "fail"

### 3.1 Timeout (cause found, certain)

1. `Toast.qml:75-80`: the `life` timer ends with `toast.alive = false`.
2. That only hides the popup (`shown` `:27`).
3. Nothing calls `expire()` or `dismiss()`, so the notification stays in `trackedNotifications`.
4. `NotifServer.qml` has no TTL or cap on the list. The centre grows forever.
5. Critical toasts never time out (`:78`), by design.
6. Hovering pauses the timer (`:78`); that is fine.

> The toast times out. The notification does not. So the centre looks like it "never times out".

### 3.2 Dismiss (cause NOT proven by reading)

Static reading finds the wiring correct:

- `x` calls `notification.dismiss()` at `NotifCard.qml:84`.
- Clear all loops `dismiss()` at `NotifServer.qml:79-83`.
- `ObjectModel.values` has `notify: valuesChanged` in the Quickshell typeinfo, so the Repeater
  `NotifCenter.qml:88` should refresh.
- Clicking a card with no `default` action also dismisses it (`NotifCard.qml:45`).

Candidates to test live (none proven):

| # | Hypothesis | Where to check |
|---|---|---|
| 1 | The centre's `model:` is a JS copy (`values.slice().reverse()`, `NotifCenter.qml:88`). If a stale or destroyed object is kept, the row stays | `NotifCenter.qml:86-89` |
| 2 | The 20x20 `x` hit area is too small and loses to the full-card `MouseArea` | `NotifCard.qml:50-55,76-84` |
| 3 | The Waiting and Quick panel log rows are plain text with no `x` at all, so "can't dismiss" is true there | `modules/system/QuickView.qml:117-140` |
| 4 | Attention items ("alerts") are not notifications: no dismiss exists, see 5 | `modules/barpop/WaitingPanel.qml:187-188` |

Note: `NotifServer.qml:73-75` says `model.values.length` was not re-notified, which conflicts with
the typeinfo. The `tally` Instantiator is a workaround for that. If hypothesis 1 holds, the same
workaround is needed for the Repeater.

Test hook: `quickshell ipc -p ~/.config/quickshell/dots call dots.notif stored|count`
(`ipc/Ipc.qml:187,185`). Both returned empty output when I ran them, so the IPC path itself needs a check.

---

## 4. Panel surfaces

| Surface | File | State |
|---|---|---|
| Toast stack, top right | `N/ToastStack.qml:16-75` | WORKS: fixed-size layer, input mask, hand layout `:22-31`, namespace `qs-notif` `:54` |
| One toast | `N/Toast.qml` | WORKS: 380 wide, fade in, hover pause, critical mark `:102-110` |
| Re-nudge of "Claude Code" toasts | `Toast.qml:46-62`, `moments/js/Moments.js:8-9,23-36` | WORKS: back after 10 min, then every 30, while still tracked. Keyed on `appName === "Claude Code"` only |
| Card | `N/NotifCard.qml` | app name text, summary, body, action chips, `x`. NO icon, NO image, NO timestamp, NO urgency styling |
| Centre popout | `N/NotifCenter.qml` | flat newest-first list, max 520 px `:75`, DND chip `:30-46`, Clear `:47-63`. NO grouping, NO categories, NO per-app collapse, NO filter, NO "mark read" |
| Bell chip | `modules/bar/items/Bell.qml`; `Bar.qml:121-122` | dot when `count > 0 \|\| held`; slashed bell when `quiet` |
| Quick panel toggle | `modules/quick/QuickPanel.qml:44-50` | DND toggle only |
| System panel log | `modules/system/SystemPanel.qml:52-60`, `QuickView.qml:117-140` | newest 4 summaries as plain text; no actions, no icons |
| IPC | `ipc/Ipc.qml:179-188` | `toggle`, `dnd`, `count`, `stored` |

`shell.qml:34-48` wires one `NotifServer` into Bar, ToastStack, NotifCenter, QuickPanel, SystemPanel.

The centre and the "Waiting on you" popout are two separate systems:

| | Notification centre | Waiting / Attention |
|---|---|---|
| Source | D-Bus `Notify` | `attention.json` written by the tracking side |
| Reader | `NotifServer` | `services/Attention.qml:9-57` |
| Used for | bell dot, toasts, centre | overview pill counts only (`waiting`, `failed`) `:15-16,28-29` |
| Dismiss | `dismiss()` | none: `Snooze`, `Done` are `stub: true` `WaitingPanel.qml:187-188` |

---

## 5. DND tiers and "break through focus"

### 5.1 What the code does (the whole policy, `NotifServer.qml:29-40`)

```
lets(n):
  critical          -> toast   (always)
  dnd               -> none
  focus running     -> only appName == "Claude Code"
  otherwise         -> toast
```

| Tier | Real? | Evidence |
|---|---|---|
| Off | yes | |
| DND (manual, persists via `Quickshell.statePath("dnd")`) | yes | `:18-28`, `Ipc.qml:183`, Bell, QuickPanel |
| Focus quiet (a running block in `now.json`) | yes | `:31,49-71`; clock ticks every 30 s |
| Critical bypasses both | yes | `:37` |
| Any "Claude Code" notification bypasses focus (not DND) | yes, crude | `:39`; no check that the agent is actually blocked |

Both tiers only suppress the TOAST. Everything still lands in the centre (`NotifServer.qml:29-30`).
There is no held-count, so the `held: 0` in `SystemPanel.qml:88` is hard-coded.

### 5.2 The "break through" list

| Class | In code? | Notes |
|---|---|---|
| Blocked agent | PARTIAL | only via `appName == "Claude Code"` (`:39`); in DND it is still silenced; no real blocked-state check |
| VIP | NO | UI toggle only: `Menus.js:222`, `toggle("VIP mail and DMs","",false)` with no handler. The bar has a `vip` kind `BarModel.js:19,22` but it feeds the bar, not the notification gate |
| Critical alert | PARTIAL | `urgency == Critical` passes DND; `attention.json` alert items are `urgency: critical` (25 critical in live inbox counts) but they never reach `lets()` |
| Salah | NO | `Menus.js:225` says "always on, cannot be turned off here" but nothing in `NotifServer` reads salah. The popover `Salah mode` / `Snooze 10 m` buttons are `stub: true` `barpop/SalahPanel.qml:202-204` |

### 5.3 Quiet menu is mostly a mock

`modules/system/js/Menus.js:215-229`:

| Row | State |
|---|---|
| Mode: Off / Quiet | WORKS (both map to `dnd`) `:217-219` |
| Mode: Focus / Silent | DISABLED (`off()`) |
| For: 30m ... Until off | DISPLAY ONLY, no handler |
| STILL REACHES YOU: VIP, Production alerts, Agent waiting (after 5 min), Salah | DISPLAY ONLY toggles |
| SCHEDULE: Weekdays "Edit" | DISPLAY ONLY |
| Held notifications / Quiet settings | DISPLAY ONLY |

The tile subtitle "VIPs still reach you" (`Menus.js:87`) is therefore untrue today.
Spec says "One at a time; salah wins" (`docs/shell/spec.md:199`) with modes focus, meeting,
salah, heavy work, winding down, off duty. None exists as notification policy.

---

## 6. swaync fallback

Status: kept as the `waybar` shell's daemon. Dormant now. Cannot run beside Quickshell.

`home/private_dot_config/swaync/config.json.tmpl` (78 lines) has what Quickshell lacks:

| swaync feature | Line | Quickshell equivalent |
|---|---|---|
| grouping | `:23` `notification-grouping: true` | none |
| icons 48 px, body image | `:20-21,24` | none |
| timeouts by urgency 6 / 4 / 0 (critical stays) | `:27-29` | one 6000 ms default, `0` ignored |
| relative timestamps | `:26` | none |
| `hide-on-action` | `:34` | partly: card closes on open |
| `dots-sound message` on receive | `:42-45` | none |
| `claude-focus` on action for app "Claude Code" | `:37-41` | via `dots-notif-open` instead |
| widgets: title, dnd, mpris, buttons-grid, notifications | `:48-54` | centre has title, DND, list only |
| Clear all | `:56-60` | `Clear` chip |
| Lock, Suspend buttons | `:68-72` | none |

`style.css.tmpl` is 400 lines, themed through matugen: `matugen/config.toml.tmpl:17-19`
writes `~/.config/swaync/dots-theme.css`. Hyprland blur rules for swaync:
`hypr/hyprland.lua.tmpl:242-243`. Waybar bell: `waybar/config.jsonc.tmpl:41-45`.

Planning note: the swaync config is the closest existing spec for the missing features.

---

## 7. `dots-notif-open`

`home/private_dot_local/private_bin/executable_dots-notif-open` (37 lines), args `<app-name> [desktop-entry]`.

| Step | Line |
|---|---|
| Called from | `NotifCard.qml:43` via `Quickshell.execDetached`, on card click, after the app's `default` action is picked up |
| `app == "Claude Code"` -> run `~/.config/dots-mux/claude-focus.sh` | `:12-16` |
| else: `hyprctl clients -j`, match class to desktop entry, then app name, newest by `focusHistoryID` | `:25-33` |
| focus via Lua dispatcher, fall back to `focuswindow` | `:35-36` |

`claude-focus.sh` (`dots-mux/executable_claude-focus.sh:12-39`) reads ONE file,
`~/.cache/dots/claude-notify-target`, last write wins. With several agents, a click jumps to
the most recent one, not the one that notified.

Claude Code path end to end:

1. Hook `dots-mux/executable_claude-notify.sh` runs inside herdr/tmux (`:18-21`).
2. It calls `herdr notification show` (`:63`) AND `notify-send --urgency=normal --expire-time=10000 --action=default=Focus` (`:84-86`).
3. Quickshell shows it; click -> `default` action + `dots-notif-open`.
4. Urgency is always `normal`, so Claude notifications can never be Critical.
5. No actions beyond `default`: no Approve / Deny / Reply. All "answer the agent" features (L02/L07) have no path here.
6. The title is `Claude Code · <project>` with `<i>herdr <workspace:tab></i>` in the body (`:80-82`), no agent id or pane id.

---

## 8. attention.json contract

`docs/contracts/attention.schema.json` (201 lines), consumed by `services/Attention.qml`.

| Item | Detail |
|---|---|
| Version | `v: 1` const; anything else = stale (`Attention.qml:26,21`) |
| Staleness | older than 180 s = hollow "?" `:21` |
| Item kinds | `blocker, review, alert, dm, task, erp, mail` (schema `:21-30`) |
| Urgency enum | `passive, active, time, critical` (schema `:53-60`) |
| Item fields | `id, ref, src, url, waiting, ageSec, actor, jump{pane,workspace,sess}, canBreakdown, startedAt` |
| Sources health | `ok, stale, error, unavailable, off` (schema `:162-170`) |
| Used by Quickshell as | only `counts.waiting` and `counts.failed` (`Attention.qml:28-29`); items are read by the Waiting popout through other code |
| Missing | no `dismissed`/`snoozedUntil` field, no `actions[]`, no `vip` flag, no `salah` class, no write-back channel (the file is "read-only here", `Attention.qml:7`) |

Any Done / Snooze / Reply feature needs a write path plus a schema bump (`v: 2` or additive fields; the schema allows `additionalProperties: true`).

---

## 9. WORKS vs STUB vs MISSING (summary)

| Works today | Stub or disabled | Missing |
|---|---|---|
| Owns the bus, `held` probe | Waiting: `Snooze`, `Done` `stub: true` `WaitingPanel.qml:187-188` | App icons and images |
| Toasts: fade, hover pause, replace in place | Salah: `Salah mode`, `Snooze 10 m`, `Tomorrow` `SalahPanel.qml:202-204` | Grouping, categories, filters |
| Action buttons from the app | Quiet: Focus and Silent modes `Menus.js:218-220` | Centre-side expiry / history cap / persistence |
| Click-to-source (`dots-notif-open`) | Quiet: For / VIP / Prod alerts / Salah / Schedule rows | Real urgency tiers and timeouts |
| `x` and Clear call `dismiss()` (live outcome disputed) | Quick-panel log: plain text, no actions | Salah and VIP gate in `lets()` |
| DND persists; focus quiets toasts | | Sound, inline reply, timestamps |
| Critical bypasses DND and focus | | Agent Approve / Deny / Reply actions |
| Claude Code toast re-nudge 10 / 30 min | | Held-count while quiet |
| | | Per-agent click target (one shared state file) |

---

## 10. Decisions this raises (for the user, not for agents)

1. **Policy home.** `lets()` is 6 lines in QML. A tiered policy (blocked agent, VIP, critical,
   salah, per-mode) belongs in a Python or Go module that QML only asks. This follows the
   logic-in-Python/Go rule. User approval needed.
2. **Notifications vs attention.** Two stores today. Merge into one queue, or keep both and link by id?
3. **Write path.** Done/Snooze/Reply need an attention write channel. That changes the
   "read-only here" rule. This is the never-send / read-only decision from the brief.
4. **Swaync.** Keep as the waybar fallback only, or retire it (it cannot coexist, and the
   user wants menus removed)? It is the only place grouping and sound exist today.
5. **Public repo.** VIP names and salah offsets must come from private config
   (`~/.config/dots-work/work.conf`), never code or fixtures. `tests/lint.sh` enforces this.
