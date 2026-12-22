# D01 — Attention and notifications

> Every alert has three fates, one keypress each: **dismiss**, **snooze until a condition**, **done**.
> Nothing nags twice except a blocked agent, a repeat VIP, or a row a source re-opened —
> and a re-opened row says why.

PLAN ONLY. Nothing here is built. `[D-n]` rows are decisions for the user (§14).
Builds on `domains/00-conventions.md`. Vocabulary: herdr's `workspace / tab / pane`.
Rev 2 — rewritten after review. What changed and what was rejected: §18.

---

## 1. The outcome, in ADHD terms

| Promise | Mechanism |
|---|---|
| A notification is never a chore | per-urgency timeout; `×` works; group clear; 72 h retention |
| I never scan a wall | grouped by app, collapsed, icons, relative time |
| One keypress decides | `x` dismiss · `s` snooze · `d` done, on a **selected row in the centre**. Toasts bind no keys |
| Snooze means *a condition*, not a guess | `10 m` · `tomorrow` now; `after this block` · `after <prayer>` · `until <agent> finishes` once their data exists (§8.2) |
| Quiet is not a cliff | the bell carries `counts.held`; clicking it opens the centre filtered to held, each with its `why`. **No digest notification** |
| Only four things break through | blocked agent · critical · incident · salah adhan |
| Nothing lies | a disabled row says *why*; a stale source shows a hollow `?`, not a zero |
| Clear never loses a promise | `Clear` skips criticals and held items, never touches commitments, and leaves a "N kept" footer |

Body anchors (water / stand / eyes) are **not in v1**. Parking list, §17.

---

## 2. Today, with citations

Root: `home/private_dot_config/quickshell/dots/`, `N/` = `modules/notif/`.

| Fact | Cite |
|---|---|
| Quickshell owns `org.freedesktop.Notifications`; probe guards the handover | `N/NotifServer.qml:91-102`, `:16` |
| **Live now: 24 in the centre, 0 toasts on screen** | `quickshell ipc … call dots.notif stored` → `24`; `… count` → `0` |
| The whole policy is 5 lines | `N/NotifServer.qml:35-40` |
| Toast hides itself; nothing calls `expire()` or `dismiss()` on timeout → the centre grows forever | `N/Toast.qml:75-80`, `:27`; **CERTAIN** |
| **`expireTimeout` is treated as SECONDS today** (`expireTimeout > 0 ? ×1000 : 6000`) | `N/Toast.qml:22`; **CERTAIN** |
| `expire_timeout` `0` and `-1` both become 6000 ms | `N/Toast.qml:22` |
| Only `Critical` urgency is ever read | `NotifServer.qml:37`, `Toast.qml:21` |
| `appIcon` / `image` / `hints` / `category` / `transient` never read | grep of `N/` empty; server advertises `imageSupported` `:112` |
| **Centre `Repeater.model` is a JS snapshot array** | `N/NotifCenter.qml:88` `values.slice().reverse()` |
| **`values.length` does not re-notify on insert/remove** — hence the `tally` workaround | `NotifServer.qml:71-75` comment, `:85-89` |
| **`NotificationServer.extraHints` is a writable string list on this build** | `quickshell-0.3.1/…/quickshell-service-notifications.qmltypes:386-394` |
| `Notification.hints` is a `QVariantMap` | same file, `:184-191` |
| **`N/NotifServer.qml:91` has a `Process {`** (the busctl probe; it is what sets `held`) | verified by grep |
| **`N/NotifCard.qml:43` calls `Quickshell.execDetached`** | verified by grep |
| Quick-settings "N logged" rows are **strings**, no `×`, no click | `modules/system/QuickView.qml:127-143`; `SystemPanel.qml:52-57` |
| Held count is hard-coded `0` | `SystemPanel.qml:88` |
| Quiet menu labels today: `Off / Quiet / Focus / Silent`; VIP / prod / agent / salah toggles display-only | `modules/system/js/Menus.js:215-228` |
| Waiting rows: Snooze / Done `stub: true`; Open/Jump disabled by missing `url`/`ref` | `modules/barpop/WaitingPanel.qml:185-188` |
| Salah `Salah mode` / `Snooze 10 m` / `Tomorrow` `stub: true` | `modules/barpop/SalahPanel.qml:202-205` |
| `attention.json` mail rows are counts only: `ref/url/jump/actor = None` | `dots_overview/attention.py:112-119` |
| **`attention.py:101` mints `blocker:{pane}`** — a herdr coordinate, not a key | `attention.py:101`; conventions §3.2 "never a key" |
| `attention.schema.json` has `v: const 1`, no `dismissed`, `snoozedUntil`, `actions[]` | schema `:7-12`; `services/Attention.qml:26` |
| `test_contracts.py:40-45` asserts `v: 2` is **rejected** by the schema | `nix/pkgs/dots-overview/tests/test_contracts.py:40-45`, run by `tests/track.sh:317` (serial lane) |
| `doctor.py:38` reports `fail` for any state file with `v != 1` | `dots_overview/doctor.py:38` |
| Claude click target is one shared file, last write wins | `dots-mux/executable_claude-focus.sh:12-39` |
| `claude-focus.sh` focuses **workspace + tab only**, takes no arguments | `claude-focus.sh:43-45` |
| `claude-notify.sh` records `HERDR_WS` + `HERDR_TAB`, **never a pane id** | `claude-notify.sh:72-77` |
| Claude notification is `--urgency=normal`, one action `default=Focus` | `claude-notify.sh:84-88` |
| **`herdr 0.9.3` has no focus-a-pane-by-id verb** — `herdr pane focus` requires `--direction` | `herdr pane focus --help` |
| `dots-notif-open` is a 2-arg script | `private_bin/executable_dots-notif-open:1-16` |
| **`notifications.jsonl` is live**: 694 k, mtime today 10:11 | `~/.local/state/dots-overview/notifications.jsonl`; closes old §16 item 3 |
| swaync is the **default** shell's notification daemon | `executable_dots-shell:10`, `:48`; `tests/shell.sh:95` "default shell is waybar" |
| swaync is load-bearing in 8 places | §12 "swaync surface" table |
| No notif scene suite exists; only `tests/shell.sh:253-272`, gated `ALL_SHELL=1` | `tests/all.sh:35` |
| `tests/lint.sh` name rule covers exactly **4 scripts** | `tests/lint.sh:13-16` |
| **6 files already contain dotted quads** under `quickshell/` and `docs/` | §12 "the six" |
| cc QML may not use `Process`/network; bar may not exec | `tests/cc-ui.sh:93`; `tests/bar-ui.sh:102` |

---

## 3. The dismiss cause is known. Confirm it in 20 minutes, then fix it.

| # | Hypothesis | Status |
|---|---|---|
| H1 | Centre `Repeater` model is a stale JS copy | **CERTAIN by construction** — `NotifCenter.qml:88` binds to `values.slice().reverse()`, and `NotifServer.qml:71-73` documents that `values.length` is not re-notified on insert/remove. Within one open session a `dismiss()` updates the store and leaves the row on screen. That is the reported symptom |
| H3 | Quick-settings log rows are strings with no `×` | **CERTAIN** — `QuickView.qml:136` renders text; no close exists |
| H4 | "Alerts" are attention rows; Snooze/Done are stubs | **CERTAIN** — `WaitingPanel.qml:187-188` |
| H2 | 20 px `×` loses to the full-card `MouseArea` | **unproven**; `body` is declared before `Column`, so z-order favours `×`. Cheap to fix either way |

### 3.1 Confirmation spike — 20 minutes, inside PR `N1`

Not a PR of its own. Run it, paste the verdict into `N1`'s body, land the fix in the same PR.

| Step | Action | Read |
|---|---|---|
| P1 | open the centre, count visible rows `R0` vs `stored` `S0` | `R0 < S0` before any click → H1 confirmed |
| P2 | click `×` on the second row, re-read `stored` → `S1` | `S1 = S0-1` **and** the row stays → H1 confirmed |
| P3 | hover the `×` box without clicking | no hover circle (`NotifCard.qml:88`) → H2 |
| P4 | press `Clear` | `stored` → 0 and rows vanish → `dismiss()` itself is fine |
| P5 | `sed -n 22p N/Toast.qml` and one `notify-send -t 5000` | **state the `expireTimeout` unit in the PR body.** One-line read; §6.1 depends on it |
| P6 | `NotificationServer.extraHints: ["x-dots-source", …]`, then `notify-send --hint=string:x-dots-source:agent` and dump `n.hints` over `dots.notif` (`ipc/Ipc.qml:180`) | **hint passthrough.** A failure changes the §6.3 group key and the §4.1 `source` derivation, so `N4`–`N10` cannot start without this answer |

### 3.2 Pre-committed fix (lands in `N1`, no redesign)

| Cause | Fix |
|---|---|
| H1 | `Repeater.model` ← the `Instantiator`-backed revision counter (`NotifServer.qml:85-89` `tally` pattern), or bind the `ObjectModel` directly and reverse in the delegate. **One line of model plumbing** |
| H2 | `×` becomes a 32 px hit box with `z: 1`; the card body's `acceptedButtons` excludes the close rect |
| server-side | if `dismiss()` truly no-ops on this build, fall back to `CloseNotification` by id; log `closed(reason)` |
| H3 | Quick view rows become `NotifRow` — `N9` |
| H4 | the commitment store — `N7` |

> `N1` ends with one user-visible result in its body: **`×` now removes the card.**

---

## 4. Data shapes first

### 4.1 Notification event (QML-side wrapper, not persisted)

```
{ id, arrivedAt, groupKey, iconSrc, iconKind: image|appicon|desktop|letter,
  urgency: low|normal|critical, ttlMs, sticky, source, agentId, askId, pane,
  decision: { showToast, saveHistory, playSound, queue, pass, reason, tier } }
```

`source` ∈ `agent mail chat problem erp plan other`.

**The server must declare the hints or they never arrive.** `N/NotifServer.qml` gains:

```qml
NotificationServer { extraHints: ["x-dots-source","x-dots-agent","x-dots-pane",
                                  "x-dots-run","x-dots-ask","x-dots-blocked"] }
```

**Hint trust rule.** Any local D-Bus client can claim any hint, so hints are honoured only when:

| Claimed `source` | Honoured when | Else |
|---|---|---|
| `agent` | `x-dots-agent` resolves to a node in `agents.json` | `source=other`, `why=untrusted-hint` |
| `plan`, `problem` | the sender's `desktopEntry` is a dots-owned entry | same |
| anything else | always (it only affects grouping) | — |

`x-dots-blocked` is **never trusted as a value.** Blocked comes from `agents.json`
`nodes[].status == "blocked"`, looked up by the already-trusted `x-dots-agent` id.
`x-dots-ask` is a lookup key only (§9.1), never an authorisation.

Untrusted-hint rows are in the `notif-policy.sh` golden table, so neither reader can drift.

**`ttlMs` is normalised once, here.** The wrapper converts `Notification.expireTimeout`
(unit confirmed in `P5`) to milliseconds at this boundary. Everything downstream — the clamp,
the per-urgency default, the tests — works in ms only.

### 4.2 Compiled policy data — `~/.local/state/dots-notif/policy.json` (0600)

```
{ "v":1, "ts":…, "mode":"off|quiet|focus|salah", "modeUntil":…,
  "classes": { "vip":["<resolved ids>"], "incident":["<resolved>"] },
  "rules":[ <the §4.3 table, exported verbatim> ],
  "tiers": { "salah": {"floor":["critical","incident","salah_adhan"]}, … } }
```

Written by `dots-notif compile`. It is **export, not authoring**: there is no input file for the
user to edit. Names live in it at runtime only — state, never the repo.

**The blocked set is not in here.** `Policy.js` reads `agents.json` live, the way QML already
watches `attention.json` / `now.json` (`NotifServer.qml:49-64`). The compile → path-unit → reload
path takes longer than D04's ≤ 2 s blocked flip and `claude-notify.sh` fires at the same instant,
so a compiled blocked set would hold the one class that most needs to break through. Static rules
compile; live status is read live. `[D-14]`

Belt and braces: on every `policy.json` reload, `NotifServer` re-evaluates held items and promotes
the ones that now pass. Stage-5 check `held-promoted-on-reload`.

### 4.3 The policy table — hardcoded, 7 rows, one Python module

No `rules.toml`. No `summary_re`. No authoring surface, no `app` / `desktop_entry` / `class`
matchers for the user to tune. On a single-user machine the real policy is this:

| # | When | toast | hist | sound | queue | pass | ttl | group | `why` |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `source=agent` + blocked (live) | 1 | 1 | `request` | 1 | 1 | sticky | `agent` | `agent-blocked` |
| 2 | `urgency=critical` | 1 | 1 | `alert` | 0 | 1 | sticky | app | `critical` |
| 3 | `class=incident` | 1 | 1 | `alert` | 1 | 1 | 8 s | app | `incident` |
| 4 | `source=plan` + `category=salah` | 1 | 1 | `adhan` | 0 | 1 | sticky | `salah` | `salah-adhan` |
| 5 | `class=vip` | 1 | 1 | `message` | 1 | 0 | 8 s | app | `vip` |
| 6 | `source=plan` | 1 | 1 | none | 0 | `focus` only | 8 s | `plan` | `plan-warning` |
| 7 | catch-all | 1 | 1 | per urgency | 0 | 0 | per urgency | app | `default` |

**First match wins.** `why` is mandatory on every row — it is the string a held item shows.
Lives in `dots_overview/notif/policy.py`, exported as data to `policy.json` for `Policy.js`.

Private names stay out of the repo: `NOTIF_VIP=` and `NOTIF_INCIDENT=` in the hand-copied
`~/.config/dots-work/work.conf` (Constraint 1). `[D-11]`

> A user-authored rules file is promoted to a decision only after the user has asked to change
> this table **twice**. Parking list, §17.

### 4.4 Commitment store — `~/.local/state/dots-overview/commitments.db`

SQLite, WAL, `busy_timeout=5000`, `BEGIN IMMEDIATE` on every write (`dbs.py`, `local:b2690e`).

```sql
commitments(
  id TEXT PRIMARY KEY,   -- STABLE key, never a display id:
                         --   blocker  -> "blocker:<agent_id>:<work_id>"  from agents.json nodes[]
                         --   task|erp -> "<kind>:" || ids.resolve(ref)
                         --   mail     -> "mail:<state>"   (already stable)
  attn_id TEXT,          -- the volatile attention/display id. NON-UNIQUE, informational only
  kind, source, ref, url, actor, agentId, notifId,
  state TEXT CHECK(state IN ('open','snoozed','done','dropped')) DEFAULT 'open',
  snoozed_until INTEGER, condition_type TEXT, condition_ref TEXT,
  opened_at INTEGER, done_at INTEGER, dropped_at INTEGER,
  resolved_by TEXT,                        -- 'user' | 'source'
  again_count INTEGER DEFAULT 0,           -- capped at 3, then the row becomes a problem
  undo_until INTEGER)
events(ts, id, verb, actor)                -- audit; append-only
```

**Every read and every write passes `ref` through `ids.resolve` first** (conventions §1.2).
Display coordinates are never the key: herdr pane and workspace ids reset to `w1`/`p1` on server
restart (conventions §3.2), so `blocker:{pane}` would make a new agent's blocker inherit a dead
agent's `done` row and be silently suppressed — the exact failure `[D-10]` exists to prevent.
`attention.py:101` keeps minting its display id; the overlay joins on the stable key.

Required test vectors (`tests/track.sh`, Python):
1. herdr server restart: `pane` `w1:p1` → `w2:p3`, same `(agent_id, work_id)` → **same row**.
2. `local:a1b2c3` promoted to `TASK-0000-00000`: both resolve to **one row**, snooze survives.
3. a *different* agent on the recycled pane → **a new row**, not the old `done`.

Only `dots-overview` opens the db. QML never reads it: `attention.py build()` **overlays** it onto
`attention.json`, so the shell keeps exactly one reader (`services/Attention.qml`).

`drop` is **CLI-only** — no UI control. Dropped rows are kept 7 days and listable
(`dots-overview attention list --state dropped`), so a mistake is recoverable past the undo window.

### 4.5 `attention.schema.json` — additive, **`v` stays `1`**

The new fields are additive and `additionalProperties: true` at both levels, so a version bump
buys nothing and costs two green gates. **No bump.**

| Change | Why |
|---|---|
| `v` **unchanged at `const 1`** | `test_contracts.py:40-45` asserts `v: 2` is rejected, and `doctor.py:38` fails any file with `v != 1`. Both stay green |
| item gains `state`, `snoozedUntil`, `condition{type,ref}`, `actions[]`, `vip`, `heldReason`, `agentId`, `notifId`, `askId`, `resolvedBy`, `again`, `localOnly` | Snooze/Done/undo, break-through, agent linkage, the §8.3 caption |
| `counts` gains `held`, `snoozed`, `doneToday` | kills the hard-coded `held: 0` (`SystemPanel.qml:88`) |
| `kind` enum | **unchanged** — no `anchor` (anchors are parked, §17) |

---

## 5. Where state lives, and what runs when

Four persisted files. One line each on why it is not one of the others:

| State | Path | Writer | Reader | Why separate |
|---|---|---|---|---|
| mode + policy export | `~/.local/state/dots-notif/policy.json` | `dots-notif compile` | `N/js/Policy.js` | the only file QML reads synchronously on every `Notify` |
| DND flag | `Quickshell.statePath("dnd")` (unchanged) | centre / Quiet menu | `NotifServer.qml:22-28` | exists today; renaming it is a migration for nothing |
| centre metadata | `~/.local/state/dots-shell/notif-centre.json`, 0600, atomic, 1 s debounce | centre | centre on reload | ids + dismissed set + collapse + lastSeen. **Never text** |
| commitments | `commitments.db` | `dots-overview attention …` | `attention.py` → `attention.json` | a promise outlives every notification; needs transactions |
| notification **text** | `notifications.jsonl` (exists, 0600, 5000-line ring) | `notifylog.py` | centre "Earlier" | already live (694 k, mtime today). Duplicating it would widen the privacy surface for nothing |

| Trigger | Runs |
|---|---|
| `Notify` arrives | `Policy.js` first-match → toast / history / sound / queue, with `why` |
| toast ttl ends | toast hides; `expire()` **only** if `history=0` (transient) |
| `×` | `dismiss()` (reason 2) |
| retention 72 h, or cap 100 | `expire()` (reason 1), oldest first |
| `agents.json` changes | **`Policy.js` re-reads it live** (§4.2); no compile, no path unit |
| policy source changes | systemd **path** unit → `dots-notif compile` → reload → re-evaluate held |
| mode change | `dots-notif mode <off\|quiet\|focus\|salah>` → compile. **No digest emission** |
| 60 s overview tick | `attention.py` re-evaluates snooze conditions, source auto-resolve, `again` |

**No new daemon.** One CLI, one path unit, zero timers. `[D-1]`

---

## 6. Centre, cards, grouping

### 6.1 Expiry — units stated

> **`Notification.expireTimeout` is seconds on this build** (`Toast.qml:22` multiplies by 1000).
> `P5` confirms it in one line. The §4.1 wrapper normalises to **ms once**, at the boundary.

| Urgency | Toast ttl | Centre |
|---|---|---|
| low | 4 000 ms | 72 h |
| normal | 8 000 ms | 72 h |
| critical | sticky (no timer) | until dismissed |

Handling of the **normalised ms** value, replacing `Toast.qml:22`:

| Raw | Meaning | Normalised | Result |
|---|---|---|---|
| `5` | 5 s | `5000` | clamped to `[1500, 15000]` → `5000` |
| `0` | sticky | `0` | sticky toast, normal retention |
| `-1` | app has no opinion | `-1` | the per-urgency default above |

Hover pauses; a hovered action button also pauses.
`N2` asserts the **exact** value: `expireTimeout = 5` → `ttlMs = 5000`, not `1500` and not `15000`.

### 6.2 Cards

| Element | Rule |
|---|---|
| icon | `n.image` → `n.appIcon` → `DesktopEntries.byId(n.desktopEntry).icon` → letter tile. App icon small when an image is present |
| timestamp | relative, from the wrapper's `arrivedAt` (`Notification` carries no ts) |
| urgency | low = dim app line · normal = default · critical = `StatusMark` (shape, not colour — `Toast.qml:102-110`) |
| actions | the app's `n.actions`, plus the synthetic actions in **§9.1** |
| screenshot rows | a file path in the body → thumbnail + `Open` / `Copy` |
| sound | `["dots-sound", cls]`, `cls` ∈ `message request alert adhan none`, from the rule. One call site: `N/NotifActions.qml` |

### 6.3 Grouping, and exactly what `Clear` does

Group key: `x-dots-source` (when trusted, §4.1) → else `desktopEntry` → else `appName`, lowercased.
Header: icon · app · count · newest time · collapse chevron · **Clear group**.
Any critical member marks the group. Collapsed shows the newest line and `+N`.
Sections, top to bottom: **Waiting** (commitments) · **Now** · **Earlier** (grouped history).

**Clear semantics.** This is where the user panics, so it is specified, not implied:

| Rule | Behaviour |
|---|---|
| Scope | clears only the **currently visible / filtered** set, never the whole store |
| Criticals | **never cleared.** They need a per-item or per-group clear |
| Held items | **never cleared.** Their `heldReason` is the only record of why the user never saw them |
| Commitments | **never touched.** Clearing a notification never orphans or drops its linked commitment |
| Undo | 60 s, reusing `undo_until` — the same window `Done` gets (§8.4) |
| Footer | after a clear: one line, `N kept (M critical, K waiting)` |

Stage-5 behaviour check `clear-skips-held`: clear with one critical, one held and one commitment
present → **all three survive**, the footer count is exact, and the undo chip restores the cleared set.

### 6.3a The look is a picker — `[D-15]`

Sections, group headers, icon tiles and card density are a **design change** on a surface the
user called ugly. They do not ship as a default. `N1`'s harness (`Scene.qml`, `mknotifs.py`)
renders the §6.2/§6.3 layout twice from one fixture set — `A` dense list, `B` card tiles — into
`tests/scenes/notif/*.png`; the user picks from the two PNGs in one `AskUserQuestion`; `N3`
builds only the pick. `N1` and `N2` carry no look and do not wait. Spacing, type and colour
tokens stay the shell's existing `Theme` — the pick is layout only.

### 6.4 One shared row component

`N/NotifRow.qml` — compact, signals only, **no exec**. Used by the centre, the toast and Quick
settings, so "4 logged" becomes real rows with icon, time, `×` and actions. All exec lives in
`N/NotifActions.qml` (argv arrays only), from `N3` onward. Quick settings routes clicks through
`Ui`, so `modules/system` gains no exec.

---

## 7. Tiers — one name each, one manual control

Tier words are the **menu words the user already reads** (`Menus.js:217`): `off / quiet / focus /
salah`. The same four strings are used in the table below, the menu labels, `policy.json.mode`,
the `dots-notif mode <m>` argument and every held-reason string. `dnd` is retired as a word.
The state **file** `Quickshell.statePath("dnd")` keeps its name (renaming it is a migration for
nothing) and is the one documented exception to the stage-3 grep.

| Tier | Entered by | Manual? | Toast | Sound | History |
|---|---|---|---|---|---|
| `off` | default | — | all | per rule | all |
| `focus` | a running block (`now.json.block`) | **no**, automatic | `pass` rules only | pass only | all, silent |
| `salah` | inside a prayer window (§7.2) | **no**, automatic | floor: `critical` + `incident` + `salah_adhan` | adhan only | all, held |
| `quiet` | the user | **yes** | `critical` only | none | all, held |

Precedence `salah > quiet > focus > off` — "one at a time; salah wins" (`docs/shell/spec.md:199`).

Pass classes, fixed, first match: `agent_blocked` · `critical` · `incident` · `salah_adhan`.
`vip` does **not** pass (`[D-5]`). There are no per-class toggles in v1.

| Class | Source of truth | **Not** |
|---|---|---|
| `agent_blocked` | `agents.json` `nodes[].status == "blocked"`, keyed by the trusted `x-dots-agent` | `appName == "Claude Code"` (`NotifServer.qml:39`); not the `x-dots-blocked` hint value |
| `incident` | `sources_ops` class + prod tag | a regex on the body |
| `salah_adhan` | `source=plan` + `category=salah` from a dots-owned sender | any app saying "prayer" |

**No digest notification.** Held items surface through the bell: its badge is `counts.held`, and
clicking it opens the centre filtered to held, each row carrying its `why`. Same information,
zero interruption at the worst possible moment (task re-entry), one fewer emission path and one
fewer timing owner.

**Amplification caps** — all three in the `notif-policy.sh` golden table:

| Cap | Value |
|---|---|
| repeat escalation | at most **one tier step per item per mode-session** |
| `again` | at most **3**, then the row becomes a problem needing an explicit Done |
| toast rate | at most **one toast per `groupKey` per 60 s** |

### 7.1 Salah window — who produces it `[D-12]`

The `salah` tier is the highest-precedence tier and has **no producer today**. D03 §3.4 enumerates
what `now.json` gains (`tasks[]`, `agents[]`, `block`, `focus`) — no salah window, no mode.
D03 §9.4 says "D03 only sets `warn`". So nobody emits, and nobody owns the field.

Recommended: **D01 reads salah times itself** from `timetrack/salah.py` + the offsets in
`work.conf` — already the data source for the `after <prayer>` snooze preset (§8.2). No `now.json`
dependency, no cross-domain hold. `dots-notif compile` writes the window into `policy.json`.
The alternative (D03 adds `salahWindow{startsAt,endsAt,prayer,mode}` and names a `notify-send`
caller) is a decision, not an assumption: `[D-12]`. `N6` depends on whichever is chosen.

### 7.2 Quiet menu (`Menus.js:213-229`) — one control, not a dashboard

`[D-7]` admits "four is already one more than the user can hold", and only one tier is actually
manual. So the menu offers one real choice:

| Row | After |
|---|---|
| **Quiet** on / off | **real** — the one manual control. Writes the mode |
| **For** `1h` / `until off` | **real** — writes `modeUntil`. Two durations, not five |
| Mode `Focus` / `Salah` | **shown as automatic state, unselectable** — set by `now.json.block` and the prayer window |
| Mode `Silent` | **removed** — never was a tier |
| VIP · Production alerts · Agent waiting · Salah reminders toggles | **removed.** Pass classes are fixed (§7). Re-add a toggle only when the user reports a specific class breaking through wrongly |
| SCHEDULE "Weekdays — Edit" | **hidden** until a settings page exists |
| "Held notifications (N)" | **real** — opens the centre filtered to held; N from `counts.held` |
| "Quiet settings" | **removed** |

---

## 8. Attention vs notifications

**Two stores, linked by id.** A notification is an *event*; a commitment is a *promise*. `[D-2]`

| | Notification | Commitment |
|---|---|---|
| Born | D-Bus `Notify` | a rule with `queue=1`, or a source (`attention.py`) |
| Lives | 72 h | until resolved |
| Dies | `expire()` / `dismiss()` | `done`, `dropped`, or source auto-resolve |
| Link | — | `notifId` ↔ the event |

### 8.1 Write CLI

```
dots-overview attention list [--json] [--state open|snoozed|done|dropped]
dots-overview attention ack   <id>                       # same as done
dots-overview attention done  <id>
dots-overview attention drop  <id>                       # CLI only, no UI control
dots-overview attention snooze <id> --for 10m
                                    --tomorrow
                                    --after-block | --after <prayer>   # N8b
                                    --until-agent <agt_id>             # N8b
dots-overview attention undo  <id>                       # within 60 s
```

Idempotent (`done` twice is a no-op; ERP and mail sync race). Each verb ends with
`cmd_fast(args, ("attention",))` so the row moves **now** — the pattern `cmd_untracked` already
uses (`cli.py:190`). Registered beside the other verbs at `cli.py:206`.

### 8.2 Snooze presets, and which ones are honestly possible

Two ship in `N8a`. Three need another domain and ship in `N8b`. **Rev 3 ruling (master plan
`DECISIONS §7`):** the three unavailable presets are **hidden, not greyed** — the global
hide-not-grey rule (`D02 [D-6]`, `[P0-3]`) wins over rev 2's disabled-with-reason. The snooze
menu shows `10 m` · `tomorrow` and **one muted footer line** `3 more after the day plan lands`,
the same pattern D02 §9 uses for hidden quick-settings rows. Open/Jump keep their §8.4
disabled-with-reason because they are *per-item* (a row with no link), which the rule allows.

| Preset | PR | Resolves from | Blocked by |
|---|---|---|---|
| `10 m` | `N8a` | clock | — |
| `tomorrow 09:00` | `N8a` | clock + work-start in `work.conf` | — |
| `after this block` | `N8b` | `now.json.block.endsAt` | **D03** §3.4 ships `block` |
| `after <prayer>` | `N8b` | `timetrack/salah.py` + offsets in `work.conf` | **`[D-12]`** (§7.1) |
| `until <agent> finishes` | `N8b` | `agents.json` `nodes[].status` leaves `working` | **D05** `A1` ships `agents.json` v2 |

Once `N8b` lands, a preset whose *item* cannot use it (no agent on this row) is disabled with
`no agent on this row`; a preset whose *source* is missing (prayer times unconfigured) stays
hidden and the footer line counts it. Conditions re-evaluate on the 60 s overview tick. No
watcher process.

### 8.3 Auto-resolve, and the local-only truth `[D-13]`

| Source | Resolved when | `resolvedBy` |
|---|---|---|
| herdr `blocker` | agent status leaves waiting | `source` |
| mail | inbox count drops / `touchpoints` state `replied\|done` | `source` |
| ops `alert` | `alert_state` → resolved | `source` |
| task / erp | ticket Resolved or Closed | `source` |
| `dm`, `capture` | **never** — explicit Done | `user` |

A problem row needs an explicit Done or a source resolve; it is never silently aged out.
`[conventions D-10]` / `[X07 D6]`

**`Done` on a `kind in (erp, task, mail)` row writes nothing to the ticket or the inbox.**
`[D-3]` keeps this domain local-only, which is right — but a row reading "done" while the ERP
ticket stays open is the system lying, and the brief asks for full ERP integration, which makes it
likelier to be misread. So:

- the row renders a caption: **`local only — ticket unchanged`** (`localOnly: true` in the item);
- the 60 s tick returns the row as `again` if the source is still open after 24 h;
- `again_count` caps at 3 (§7), then the row becomes a problem needing an explicit Done.

Whether that caption is enough, or ERP write-through should be owned by **D07**, is `[D-13]`.

### 8.4 Waiting popover, sidebar, and the keys

| Control | After |
|---|---|
| `Open` / `Jump` | unchanged mechanism; stay disabled **with their reason tip** when `url`/`ref` is absent (`WaitingPanel.qml:185-186`) |
| `Snooze` | real — the preset list from §8.2, unavailable ones disabled with their reason |
| `Done` | real — plus a **60 s** `undo` chip |
| `Done`, recent | the Waiting section header also offers undo on the most recent `done`, so recovery does not depend on catching a timer |
| mail rows | still count-only until **D02**'s inbox read decision; the item shape already has the slots |
| sidebar `Queue` / `Snooze` | real (`SideFooter.qml:46-47`) — **after D02's PR-1** collapses the four-button component (`D02:735-737`) |
| Quick view "N logged" | `NotifRow` with actions (§6.4) |

**Keys, scoped.** A toast that appears while the user is typing must not be able to take a
keypress and fire a row's default action:

| Surface | Keys |
|---|---|
| **toast** | **none.** Never takes keyboard focus, binds no keys |
| centre | `j`/`k` select · `x` dismiss · `s` snooze · `d` done · `u` undo · `o` open · `a`/`n` open D02's ask surface |
| Waiting popover | the same, on an explicitly selected row |

`Enter` is bound to **nothing**. Anything that execs gets its own distinct key — `o`, `a`, `n`,
matching D02 — never a bare default. Stage-5 check: a focused toast + `Enter` → **zero exec**.

The undo window is **60 s**, not 10: an ADHD user who hits `d` on the wrong row notices at the
next glance, not inside ten seconds, and a 10 s chip competes for attention while it counts down.

---

## 9. Claude Code notifications

`dots-mux/executable_claude-notify.sh:84-86` gains hints. Actions stay **synthetic and open-only**.

| Change | Detail |
|---|---|
| hints | `x-dots-source=agent`, `x-dots-agent=<agt_…>`, `x-dots-pane=<pane>`, `x-dots-run=<run_…>`, `x-dots-ask=<ask_…>` when the agent is waiting on an ask, `desktop-entry=claude-code`. **`x-dots-blocked` is dropped** — blocked is read from `agents.json`, not claimed by the sender (§4.1) |
| urgency | **stays `normal`.** Promoting to critical would break every other app's DND contract |
| actions | §9.1 only. **No `Approve` / `Deny` ever executes from the notification layer** |
| click target | three concrete file changes, §9.2 |
| re-nudge | keyed on `source=agent` **and** `agents.json` status `blocked`, not `appName === "Claude Code"` (`moments/js/Moments.js:8-9`) |

### 9.1 Synthetic actions by source — the table §6.2 refers to

Every entry is **open-only**: it navigates, and it never sends and never execs an agent verb.
The one exception is a local store write on the user's own commitment rows.

| `source` | Synthetic actions | Kind |
|---|---|---|
| `agent`, no `x-dots-ask` | `Focus`, `Open centre` | open-only |
| `agent` + `x-dots-ask` that **resolves to a live `nodes[].asks[].ask_id`** in `agents.json` | `Review ask` → **opens D02's CC surface for that `ask_id`** | open-only |
| `agent` + an `x-dots-ask` that does not resolve | `Focus` only. No ask control is rendered | open-only |
| `mail` | `Open inbox`; `Reply` → opens **D02's compose**, pre-filled; the human presses Send `[D-6]` | open-only |
| `chat` | `Open thread`; `Reply` → D02's compose, never sends `[D-6]` | open-only |
| `erp`, `task` | `Open ticket`; `Done (local)` with the `local only — ticket unchanged` caption (§8.3) | local store write |
| `problem` | `Open`, `Jump`, `Snooze`, `Done` | local store write |
| `plan` | `Open day` | open-only |
| `other` | the app's own `n.actions` only | app's own |

> **No `Approve` / `Deny` button exists in D01.** D02's verbs require an `ask_id`
> (`dots-act grant --agent $name --ask $askid`, `D02:121-122`), render Allow/Deny only when `asks`
> is present (`scene act-hidden`, `D02:608`), and sit behind echo-the-exact-option + read-back +
> a second press (`D02 §6.2`). A one-press approval of an unseen command (`D02`'s own example row
> is `wants Bash: kubectl apply -f .`) from a toast is exactly what that design exists to prevent.
> D01 can only **open the surface**. `[D-12a]`

Stage-5 checks: **zero exec** on an agent notification lacking a resolving `x-dots-ask`; the
`Review ask` action's argv is exactly `["dots-cc", "open", "ask", "<ask_id>"]` and nothing else.

### 9.2 Per-agent click target — what actually has to change

Not "per-agent click target" as one line. Three files, plus one thing herdr cannot do:

| File | Change |
|---|---|
| `claude-notify.sh:72-77` | also record `HERDR_PANE_ID` into the per-agent state file (it records `HERDR_WS` + `HERDR_TAB` only today) |
| `claude-focus.sh:43-45` | accept `--pane <id>`; resolve it with `herdr pane get <id>` to its tab, then `herdr workspace focus` + `herdr tab focus` |
| `dots-notif-open` | accept a third argument (pane id) and pass it through; it is a 2-arg script today |
| state file | per-agent, keyed by `agt_…`, replacing the single last-write-wins `~/.cache/dots/claude-notify-target`, which stays as a fallback for one release |

> **`herdr 0.9.3` cannot focus a pane by id.** `herdr pane focus` takes `--direction
> <left|right|up|down>`; `--pane` names the *starting* pane, not the target. Verified against the
> installed CLI. So v1 lands on the pane's **tab**, which is what `claude-focus.sh` already does —
> the gain is that it lands on the *right* agent's tab instead of the last one to notify. The pane
> id is recorded now so the jump sharpens for free if herdr adds the verb. Stated, not assumed.

---

## 10. Failure and degraded modes

> Policy failure always fails **open**: show the toast. A gate that can silence the user is a gate
> the user rips out.

| Failure | Behaviour |
|---|---|
| `policy.json` missing or unparseable | `Policy.js` falls back to today's 5-line `lets()` (`NotifServer.qml:35-40`); one log line; everything still toasts |
| `policy.json` stale | still used; a dim "rules not compiled" line in the centre footer |
| `agents.json` missing | `agent_blocked` never matches → agent toasts follow the normal rules; **never** silenced |
| an `x-dots-*` hint cannot be verified | `source=other`, `why=untrusted-hint`; it still toasts |
| `commitments.db` locked | `attention.py` builds without the overlay; rows render stateless; the CLI retries 5 s then exits 1 with a message |
| `attention.json` stale > 180 s | hollow `?`, as today (`Attention.qml:21`) |
| prayer conf missing | `after <prayer>` preset **disabled with its reason**; `salah` tier never entered |
| another daemon owns the bus | `held` → the bell shows `?`, as today (`NotifServer.qml:98-100`) |
| `dots-sound` missing | silent, no error toast |
| Kill switch | `DOTS_NOTIF=off` → compile writes a pass-everything table (the `DOTS_TASK_GATE` pattern) |

---

## 11. swaync stays `[D-4]`

**Flipped from rev 1.** swaync does not need to coexist with Quickshell — it is the notification
daemon of the **other** shell mode, and that mode is the **default**
(`executable_dots-shell:10`, `:48`; `tests/shell.sh:95` "default shell is waybar").
Retiring it leaves the waybar fallback with no notifications at all.

The swaync surface, all of it green today, all of it untouched by this plan:

| # | Gate / consumer | Cite |
|---|---|---|
| 1 | "use quickshell stops … swaync"; swaync stopped **before** quickshell claims the bus | `tests/shell.sh:98-108` |
| 2 | theme emits `swaync.css` | `tests/theme.sh:133` |
| 3 | theme emits `swaync/dots-theme.css` | `tests/theme.sh:360` |
| 4 | `R-swaync-exec` lint rule | `tests/lint.sh:111-116` |
| 5 | three rendered targets | `tests/expected-targets.txt:37,38,144` |
| 6 | matugen template | `matugen/templates/swaync.css` |
| 7 | **`dots-ops perf-mode` toggles DND** via `swaync-client -dn/-df` | `executable_dots-ops:212-214` |
| 8 | **`dots-sound` is gated on `swaync-client -D`** | `executable_dots-sound:6` |
| 9 | waybar's notification module | `waybar/config.jsonc.tmpl:42-45` |

`N11` is therefore one line in `docs/shell/specs/notif.md` plus one line in `dots-shell`'s header
comment: *swaync is frozen as the waybar-only fallback; the Quickshell path does not replace it.*
0.2 agent h, not 0.5. If retirement is ever wanted it is a separate, re-sized PR that must also
replace rows 7, 8 and 9 — it is not a 0.5 h change.

---

## 12. How it is tested, locally

**New `tests/notif-ui.sh`.** Auto-picked up by `all.sh:30`. It renders **15 offscreen scenes**, so
it joins the serial **`-ui` lane by its name** (`all.sh:78-80`) — that lane exists precisely
because offscreen scene suites flake under CPU contention — **not** the chezmoi-render serial list
at `all.sh:73`. It queues behind the existing `*-ui` suites, so it carries a budget:
**≤ 15 scenes, ≤ 10 s each, ≤ 150 s wall clock.** `cc-ui.sh` runs 162 scenes at a 60 s timeout
each; D01 must not grow like that.

| Stage | Content |
|---|---|
| 1 | `qmltestrunner modules/notif/tst`: `tst_policy.qml`, `tst_group.qml`, `tst_expiry.qml` |
| 2 | `qmllint` on every `modules/notif/*.qml` |
| 3 | statics, §12.2 |
| 4 | scenes from `tst/mknotifs.py`, **per PR**, §12.1 |
| 5 | behaviour checks, **per PR**, §12.1 |

### 12.1 Scenes and checks are owned by the PR that makes them possible

Rev 1 priced a 12-scene suite into `N1`. Four of those scenes cannot exist at `N1`
(`centre-grouped` and `centre-collapsed` need `N4`'s grouping, `held-reason` needs `N6`'s tiers,
`quick-rows` needs `N3`'s `NotifRow`). So each PR ships its own:

| PR | Scenes | Stage-5 checks |
|---|---|---|
| `N1` | `centre-flat` | **the dismiss regression lock**: `×` → visible rows drop by 1 **and** a `dismiss` is recorded; `Clear` → rows vanish and `stored` is 0 |
| `N2` | `card-ttl` | ttl fires → `expire` recorded and the row **stays**; per-urgency ttl exact; `expireTimeout = 5` → `ttlMs = 5000` |
| `N3` | `card-icon-image`, `card-icon-appicon`, `card-icon-letter`, `card-critical`, `card-actions` | `dots-sound` argv exact; `execDetached` only in `NotifActions.qml` |
| `N4` | `centre-grouped`, `centre-collapsed`, `clear-skips-held` | clear-group → N dismisses; `clear-skips-held` (§6.3) |
| `N6` | `held-reason`, `bell-count` | zero exec on a held notification; `held-promoted-on-reload`; escalation + `again` + toast-rate caps |
| `N8a` | — | focused toast + `Enter` → **zero exec**; a disabled preset renders its reason |
| `N9` | `quick-rows` | `modules/system` execs nothing |
| `N10` | `card-agent-ask`, `card-agent-no-ask` | **zero exec** on an agent notification without a resolving `x-dots-ask`; `Review ask` argv exact |

`N1` ships the harness itself — `Scene.qml`, `check.py`, `mknotifs.py` — plus stages 2 and 3 and
its one scene. Size prior: `modules/system/tst` is 477 lines of QML plus a 209-line
`tests/system-ui.sh`, for 5 scenes.

### 12.2 Stage-3 statics — corrected against the files that exist

Rev 1 copied two rules from `tests/cc-ui.sh:92-93` without checking that `modules/notif` is not
`modules/cc`. **Both are false today and would turn `tests/all.sh` red the moment `N1` landed:**

| Rule | Corrected form |
|---|---|
| no `Process {` | **allowed only in `NotifServer.qml`**, and only as the busctl bus-ownership probe. The rule grep-pins the command string (`NotifServer.qml:91-102`); it is load-bearing — it is what sets `held` |
| `execDetached` only in `NotifActions.qml` | **allowed as an argv literal in `NotifCard.qml:43` until `N3`.** `N3` moves it to `NotifActions.qml` **and tightens this rule in its own PR.** It is an `N3` deliverable, not an `N1` one |
| no `SplitParser` / `StdioCollector` / network | unchanged, true today |
| no hex · no PUA · no font names · icons registered · spec ≤ 60 lines | unchanged |
| **tier words** | grep: `dnd` appears nowhere in `modules/notif/`, `Menus.js` quiet rows, `policy.py` or the spec except the one documented `statePath("dnd")` line (§7) |

### 12.3 The new lint rule, scoped — and the six files it must not break

Rev 1 proposed "no dotted quad across `home/private_dot_config/quickshell/` and `docs/`".
**Six files already contain dotted quads.** That rule turns `tests/all.sh` red on merge, in a repo
whose memory rule is that tests run locally and gate every commit:

| # | File |
|---|---|
| 1 | `docs/overview-tracking.md` |
| 2 | `docs/dots-ops.md` |
| 3 | `docs/superpowers/plans/2026-10-07-dots-ops.md` |
| 4 | `home/private_dot_config/quickshell/dots/modules/system/tst/tst_menus.qml` |
| 5 | `home/private_dot_config/quickshell/dots/modules/system/tst/tst_parse.qml` |
| 6 | `home/private_dot_config/quickshell/dots/modules/system/tst/fixtures/system.json` |

**D01's rule is scoped to what D01 owns**, named path by path, not by prose:

```
modules/notif/**
nix/pkgs/dots-overview/dots_overview/notif/**
docs/shell/specs/notif.md
tests/notif-ui.sh
tests/notif-policy.sh
```

Two consequences, both stated so they are not discovered at merge time:

1. **`conventions [D-10]`** — the shared rule whose scope is `quickshell/` + `docs/`
   (`00-conventions.md:544`) — must either be re-scoped the same way or carry a cleanup of the six
   files above. That is the **conventions owner's** call, raised here, not assumed. D01 does not
   depend on it.
2. **Constraint 1 gap closed by subtraction.** Rev 1 added a repo file
   `home/private_dot_config/dots-notif/rules.toml` with a `summary_re` regex over notification
   summaries — the single most likely place a company, host or person name gets pasted, and
   unlinted by `tests/lint.sh:13-16` (which covers exactly four scripts). **That file is deleted
   from the plan** (§4.3). No new public file invites private names, so no new name rule is needed
   and `expected-targets.txt` gains no authoring surface.

### 12.4 Existing gates

| Existing gate | Effect |
|---|---|
| `tests/cc-ui.sh:93` (no `Process`/network in cc) | **unchanged** — nothing in D01 adds exec to cc |
| `tests/cc-ui.sh:300-301` + `tst/check.py:518-522` (`act-stub` execs nothing) | **turns red when CC Done/Snooze go live** → replaced by an exact-argv assertion. That edit belongs to **D02**; D01 only supplies the store |
| `tests/bar-ui.sh:102` (bar never execs) | **unchanged** — the bell routes through `Ui`; `property var notifs` kept (`:108`) |
| `tests/barpop-ui.sh:86-88` | **unchanged** — Waiting rows emit signals; the new `attention` exec lives in `modules/overview/Actions.qml`, which `overview-ui.sh:110` already allows |
| `nix/pkgs/dots-overview/tests/test_contracts.py:40-45` (`v: 2` rejected) | **unchanged** — §4.5 keeps `v: 1`. This gate runs inside `tests/track.sh:317`, in `all.sh`'s **serial** lane |
| `dots_overview/doctor.py:38` (`v != 1` → `fail`) | **unchanged** — same reason. No per-file version map needed |
| `tests/shell.sh` · `theme.sh` · `lint.sh:111-116` · `expected-targets.txt:37,38,144` · matugen · `dots-ops:212-214` · `dots-sound:6` · `waybar/config.jsonc.tmpl:42-45` | **all unchanged** — `[D-4]` freezes swaync (§11) |
| `tests/expected-targets.txt` | new lines: `x … dots-notif`, the path unit. **No `rules.toml`** |
| `docs/shell/specs/notif.md` | new spec, own file, ≤ 60 lines |

**New `tests/notif-policy.sh`** — Python golden table over `policy.decide()`:
4 modes × 7 rules × 3 urgencies, trimmed to the **~12 rows that are reachable and distinct**, not
a 216-row cross-product. Asserts exact `(toast, history, sound, queue, pass, why)`, including the
untrusted-hint rows and the three §7 caps. Then it feeds the **same fixture** through `Policy.js`
and asserts identical rows — one fixture, two readers, so the QML matcher cannot drift from the
Python table.

Fixtures are generic: `TASK-0000-00000`, `proj-a`, `agt_0123abcd`, `vip-a@example.invalid`.

---

## 13. PR breakdown

| # | PR | Scope | Depends | Agent h | Tokens k | Human min |
|---|---|---|---|---|---|---|
| `N1` | **`×` now removes the card** | the §3.1 20-min spike (verdict in the body) · the one-line `Repeater` model fix · 32 px `×` hit box · `extraHints` declared · harness (`Scene.qml`, `check.py`, `mknotifs.py`) · `centre-flat` · the dismiss + clear regression lock · stages 2-3 · `docs/shell/specs/notif.md` | — | 1.5 | 55 | 20 |
| `N2` | Expiry + retention | normalise `expireTimeout` to ms at the wrapper · per-urgency ttl · honour `0` / `-1` · `expire()` vs `dismiss()` · 72 h · cap 100 · debounced 0600 metadata · exact `= 5` assertion | `N1` | 1.5 | 55 | 10 |
| `N3` | Cards | icons (4-step) · relative time · urgency styling · `NotifRow` · `NotifActions` exec seam (**moves `execDetached`, tightens the §12.2 rule**) · `dots-sound` call site · 5 scenes | `N2` | 2.0 | 75 | 10 |
| `N4` | Grouping + Clear | group key · header · collapse · per-group clear · **§6.3 Clear semantics + 60 s undo + footer** · critical marks the group · Waiting/Now/Earlier · 3 scenes | `N3` | 2.5 | 85 | 10 |
| `N5` | Policy table | `dots-notif` (Python) · the **hardcoded 7-row table** · `compile` → `policy.json` export · `js/Policy.js` first-match · `tests/notif-policy.sh` (~12 rows, one fixture, two readers) | `N2` | 2.0 | 70 | 15 |
| `N6` | Tiers | 4 tiers, menu words · fixed pass classes · **blocked read live from `agents.json`** · `why` on every hold · `counts.held` · **bell count + click-to-held-filter** · Quiet = on/off + 2 durations · held-promoted-on-reload · the three caps · 2 scenes | `N5`, `[D-12]` | 2.5 | 90 | 15 |
| `N7` | Commitment store | `commitments.db` · **stable keys through `ids.resolve`** + the 3 test vectors · `attention ack\|snooze\|done\|drop\|undo` · schema additive at `v: 1` · auto-resolve per source · `again` cap · `drop` 7-day retention + `list --state dropped` | **`N1`** | 3.0 | 105 | 20 |
| `N8a` | Waiting rows live | `10 m` + `tomorrow` presets · Done + **60 s** undo · header undo · sidebar Queue/Snooze · scoped keys (`Enter` → zero exec) · **the three unavailable presets disabled with their reason** | `N7`, **`D02` PR-1** | 1.5 | 55 | 10 |
| `N8b` | Condition presets | `after this block` · `after <prayer>` · `until <agent> finishes` · 60 s tick eval | `N8a`, `D03`, `D05 A1`, `[D-12]` | 1.0 | 40 | 10 |
| `N9` | Quick settings log | "N logged" → `NotifRow` with actions; held count replaces `SystemPanel.qml:88` | `N3`, `N6` | 1.0 | 35 | 5 |
| `N10` | Claude Code wiring | hints + the §4.1 trust rule · the **§9.1 synthetic-action table** · ask-bound `Review ask` that only **opens** D02 · §9.2's three file changes · re-nudge on `agents.json` blocked · 2 scenes | `N6`, `D02` PR-3 | 1.5 | 55 | 10 |
| `N11` | swaync frozen | two doc lines per §11 | — | 0.2 | 10 | 5 |
| | **Total** | | | **20.2** | **730** | **140** |

Rev 1 was 13 PRs / 25.0 h / 775 k / 160 min. The drop comes from deleting the rules-engine
authoring surface, the digest, the body anchors and the swaync retirement, and from merging the
spike into the fix.

### 13.1 Budget and the slice to approve first

| Line | Value |
|---|---|
| D01 total | **730 k fresh tokens**, 20.2 agent h, 140 human min, for 1 of 11 domains |
| **Minimum useful slice** | `N1 + N2 + N3 + N9` = **6.0 h / 220 k / 45 min** — dismiss works, cards have icons and timeouts, and the quick-settings list becomes real rows. It closes the complaint that opened the brief. Everything else can be deferred one approval at a time |
| vs the weekly ceiling | **unit mismatch, flagged not hidden.** `D12 §4.3` prices the program at `1,159,000k` with a `250,000k`/wk ceiling `[P-2]`, counting **total tokens including cache reads** (`D12:136`). The domain docs, D01 included, count **fresh** tokens. At D12's own ratio D01 is ≈ **29 % of one week's ceiling**, and the slice above ≈ 9 %. The two columns must be reconciled in one place — raised to **D12**, §16 |

### 13.2 Stop rule

Each PR records **actual tokens against its estimate** in its body. A run that reaches
**1.5× its PR estimate halts for the user's approval** rather than spending on. Wired to D06's
throttle and daily/weekly limit mechanism by reference — not restated here.

---

## 14. Decisions table

Recommended option first. Nothing is applied without approval.
Foreign decision ids are prefixed at every use site; bare `[D-n]` is always D01's own.

| # | Decision | Options | Recommend |
|---|---|---|---|
| `[D-1]` (`L03 D1`) | Where policy logic runs | **Python exports a table → QML runs a ~40-line first-match loop** · exec `dots-notif decide` per notification · resident daemon | exported table: zero latency, no `Process` in QML, one fixture tests both sides |
| `[D-2]` (`L03 D2`) | One queue or two | **two stores linked by `notifId`** · merge into one | two: an event expires, a promise does not |
| `[D-3]` (`L03 D3`) | Attention write path | **`dots-overview attention …` writes a local `commitments.db`; no mail / Slack / ERP write in this domain** · keep read-only · full write-through now | local-only lifts the "read-only here" line (`Attention.qml:7`) without touching never-send. See `[D-13]` for what the user is then told |
| `[D-4]` (`L03 D4`) | swaync | **freeze as the waybar-only fallback, unchanged** · retire it | **flipped in rev 2.** It is the default shell's daemon; retiring it breaks 9 live gates and consumers (§11) and leaves the fallback with no notifications |
| `[D-5]` (`X07 D3`) | Does salah let VIP through? | **no — floor is `critical` + `incident` + `salah_adhan`** · VIP passes | a prayer window with a VIP exception is not a prayer window |
| `[D-6]` (`X07 D1`) | Inline reply from a notification | **no — `Reply` opens D02's compose, the human presses Send** · `sendInlineReply` from the toast | keeps the never-send decision in one domain |
| `[D-7]` (`X07 D2`) | Tier names and the manual surface | **four tiers, menu words `off/quiet/focus/salah`; exactly one manual control (Quiet on/off, `1h` / `until off`); pass classes fixed** · four mode buttons + five durations + four class toggles | only `quiet` is manual; the rest come from `now.json` and the prayer window. Re-add a toggle when a class actually breaks through wrongly |
| `[D-8]` (`X07 D4`) | Snooze presets | **2 ship in `N8a` (`10 m`, `tomorrow`); 3 ship in `N8b`; until then they are HIDDEN behind one muted footer line (`DECISIONS §7` ruling, rev 3)** · ~~render disabled-with-reason~~ (rev 2, overruled: contradicted `[P0-3]`/`D02 [D-6]`) | one global rule for the whole shell. Per-item disabled-with-reason (Open/Jump on a row with no link) is still allowed; source-missing controls hide |
| `[D-15]` **new, rev 3** | **The centre's look is a picker, not a default** (memory `design-changes-need-approval`; the brief says "ugly as shit") | **`N1` ships the harness first and renders two variants of the §6.2/§6.3 layout as scene PNGs (`centre-flat`, `card-critical`, `centre-grouped` mock) — `A` dense list rows · `B` card rows with icon tile — you pick one before `N3` merges; `N3` and `N4` build the pick** · approve §6.2/§6.3 as written, no PNGs · you sketch, we build | the §6 layout was arriving as a stated default. `N1`/`N2` are not blocked (dismiss and expiry have no look); only `N3` waits on the pick. Cost of the two PNG variants: inside `N1`'s harness work, +0.3 h |
| `[D-9]` (`X07 D5`) | Retention | **notifications 72 h / cap 100; commitments until resolved; `dropped` kept 7 days** | matches the existing 5000-line text ring |
| `[D-10]` (`X07 D6`) | Done on a problem row | **explicit Done or a source resolve; never aged out** | a silently-dropped problem is how trust dies |
| `[D-11]` (`L03 D5`) | VIP and salah names | **`work.conf` only; the repo carries classes and no regex** | with `rules.toml` deleted there is no public file to leak into |
| `[D-12]` **new** | Who produces the salah window | **D01 reads `timetrack/salah.py` + `work.conf` offsets itself** · D03 adds `salahWindow{startsAt,endsAt,prayer,mode}` to `now.json` §3.4 and names the `notify-send` caller | D01 already needs that data for the `after <prayer>` preset. No cross-domain hold on the highest-precedence tier |
| `[D-12a]` **new** | Agent approvals from a notification | **`Review ask` opens D02's surface for a resolved `ask_id`; D01 never execs an agent verb** · render Approve/Deny on the toast | D02's two-press + read-back design exists to stop a one-press approval of an unseen command |
| `[D-13]` **new** | What a local `Done` on an ERP/mail row says | **caption `local only — ticket unchanged`, plus re-surface as `again` after 24 h if the source is still open** · silent local done · ERP write-through, owned by **D07** | the row must not read "done" while the ticket is open. Write-through is D07's blast radius, not D01's |
| `[D-14]` **new** | Where the blocked set is read | **`Policy.js` reads `agents.json` live; only static rules compile** · compile the blocked set into `policy.json` | the compile → path-unit → reload path loses the race against D04's ≤ 2 s blocked flip, and holds the one class that most needs to break through |

---

## 15. Interfaces

| Domain | D01 gives | D01 needs |
|---|---|---|
| **D02** cc live actions | `commitments.db` + the `attention` verbs (CC Done/Snooze write here); the §9.1 open-only synthetic-action contract | **`D02` PR-1 must land first** — it collapses the four-button `SideFooter.qml` component that `N8a`'s `Queue`/`Snooze` bind to (`D02:735-737`); the `act-stub` test replacement; the inbox item-level read decision for mail rows; the CC ask surface that `Review ask` opens |
| **D03** day / week plan | renders T-10 / T-2 warnings as a `focus`-pass tier (rule 6) | `now.json.block.endsAt` for the `after this block` preset (`N8b`). **Not** the salah window — `[D-12]` recommends D01 reads prayer times itself |
| **D04** agent org / herdr | — | blocked status within seconds; `x-dots-pane` on every agent notification. Note: `herdr 0.9.3` has no focus-a-pane-by-id verb (§9.2) |
| **D05** agents panel | `counts.held`; the `agent_blocked` pass class | `agents.json` **v2** with `nodes[].status` and `nodes[].asks[].ask_id` (`D05 §2.5`, `A1`). The file name is `agents.json` — D05 rev 2 reverted the `factory.json` rename (`D05:84`), so D01, D02, D04 and D12 agree already. `Policy.js` reads `nodes[]` where `status == "blocked"` |
| **D06** token economy | per-PR actual-vs-estimate rows (§13.2) | the throttle / daily + weekly limit mechanism to wire the stop rule to |
| **D07** trackers / ERP | the `[D-13]` decision, if write-through is chosen | nothing in v1 |
| **conventions** | nothing new | `agt_<8hex>` ids in hints; `ids.resolve` for every commitment key; **`[D-10]`'s lint scope** re-scoped or the six §12.3 files cleaned — conventions owner's call, D01 does not depend on it |
| **timetrack `budget.py`** (`research/L10 §2`: max 2 blocking prompts/h, 8/day, `prompt_log`) | nothing — D01 shows toasts and centre cards, **never a blocking panel**; `prompt_log` is untouched, so the four tiers neither spend nor need that budget | nothing. D03 §9.9 classifies its own surfaces against the same budget; `salah`/`away` panels stay exempt as today |

---

## 16. Open and unverified

Closed since rev 1:

| Was open | Now |
|---|---|
| Is `notifications.jsonl` current? | **yes** — 694 k, mtime today 10:11. "Earlier" can read it |
| Does `ObjectModel.valuesChanged` fire per insert/remove? | **no** — `NotifServer.qml:71-73` says so in its own comment; H1 is CERTAIN (§3) |
| Does `notify-send --hint` reach `n.hints`? | **mechanism found**: `NotificationServer.extraHints` is a writable string list on this build (typeinfo `:386-394`) and non-standard hint names must be declared there. Declared in §4.1; confirmed by `P6` inside `N1`, before `N4` needs it |
| Is the feed `agents.json` or `factory.json`? | **`agents.json`** — `D05:84` reverted the rename |
| Does `herdr pane focus <id>` exist? | **no** — `0.9.3` focuses a *neighbour* by `--direction`. §9.2 lands on the tab and says so |

Still open:

1. Does `dismiss()` on the installed Quickshell emit `closed(2)` and leave `trackedNotifications`?
   Decided by `N1 / P2`; the `CloseNotification`-by-id fallback is pre-committed (§3.2).
2. The exact unit of `Notification.expireTimeout` on this build. `Toast.qml:22` implies seconds;
   `N1 / P5` states it in the PR body before `N2` clamps anything.
3. **Token-unit reconciliation.** D12 §4.2-4.3 counts total tokens including cache reads; every
   domain doc counts fresh tokens. The two differ by ~100×, so no one can read a domain's cost
   against the weekly ceiling. **Raised to D12** — D01 states both (§13.1) rather than guessing.
4. `conventions [D-10]`'s lint scope vs the six files in §12.3. Conventions owner's call.

---

## 17. Parking list — pulled in on the user's word, not before

| Item | Why it is parked | Cost when pulled |
|---|---|---|
| **Body anchors** (water / stand / eyes) | Nowhere in the brief. A systemd timer, per-anchor Quiet rows, an `ANCHORS=` key, suppression across three tiers and a `history=0` special case through the policy table — for the feature most likely to be muted in week one. Default **off**, no Quiet-menu rows until asked | 1.0 h / 35 k, plus the `anchor` kind in the schema and 3 policy rows |
| **A user-authored rules file** | The policy is 7 rows on a single-user machine (§4.3). A config surface the user must author and tune, plus a second implementation that can drift | promote after the user has asked to change the table **twice** |
| **Per-class Quiet toggles** | `[D-7]`: four switches to express one real choice | add one toggle when one class actually breaks through wrongly |
| **swaync retirement** | §11: 9 live gates and consumers, including `dots-ops perf-mode`'s DND toggle and `dots-sound`'s gate | a separate, re-sized PR — not 0.5 h |
| **`meeting` / `winding down` tiers** | `[D-7]`: four is already one more than the user can hold | one row in the §7 table each |

---

## 18. Review notes

Every blocker and major from the review is fixed above. Where it landed:

| Finding | Fixed in |
|---|---|
| First two PRs ship nothing visible | §3.1, §13 — `N0`+`N1` merged; `N1` ends "`×` now removes the card" |
| Rules engine / `rules.toml` / 216-row table | §4.3, §12.3, §12.4 — hardcoded 7 rows, file deleted, ~12 golden rows |
| Lint rule turns `all.sh` red | §12.3 — scoped to 5 D01 paths; the six existing files named |
| Digest fires at the worst moment | §1, §7 — deleted; the bell carries `counts.held` and filters on click |
| `N11` body anchors are gold-plating | §17 — parked, default off, no Quiet rows |
| Four tiers, five durations, four toggles | §7, §7.2, `[D-7]` — one manual control, two durations, fixed pass classes |
| `N8` can merge with 2 of 5 buttons absent | §8.2, §13 — split `N8a`/`N8b`; unavailable presets disabled **with their reason** |
| `Clear` semantics unspecified | §6.3 — scoped, skips held + critical, never touches commitments, 60 s undo, footer, `clear-skips-held` check |
| `expireTimeout` unit mismatch | §2, §6.1, `P5` — stated as seconds, normalised to ms once, exact `= 5` assertion |
| Agent `Approve`/`Deny` with no ask binding | §9.1, `[D-12a]` — no Approve/Deny in D01; `Review ask` opens D02 for a resolved `ask_id` |
| `Enter` on a toast can approve | §8.4 — toasts take no focus and bind no keys; `Enter` bound to nothing; `o`/`a`/`n` for exec |
| `summary_re` in a public repo file | §12.3 — the file is gone |
| Hint spoofing | §4.1 — trust rule; `x-dots-blocked` never trusted; untrusted rows in the golden table |
| Local `Done` on an ERP row lies | §8.3, `[D-13]` — caption + 24 h re-surface, raised as a decision |
| `Clear` is an unconfirmed bulk delete | §6.3 — same answer |
| §6.2 points at §10 (body anchors) | §9.1 — the synthetic-action table exists; the cross-reference is fixed |
| `Process {` / `execDetached` rules are false today | §12.2 — scoped to `NotifServer.qml` and `NotifCard.qml`; the tightening is an `N3` deliverable |
| Commitment keys are volatile | §4.4 — stable `(agent_id, work_id)` / `ids.resolve(ref)` keys, volatile id demoted to `attn_id`, 3 test vectors |
| Schema bump breaks two gates | §4.5, §12.4 — `v` stays `1`; both gates stay green |
| `extraHints` never mentioned | §2, §4.1, `P6` — declared, and verified in `N1` before `N4` needs it |
| `salah` tier has no producer | §7.1, `[D-12]` — D01 reads prayer times itself, or D03 owns it; a decision, not an assumption |
| Retiring swaync breaks 7+ gates | §11, `[D-4]` — flipped to freeze; 9 consumers named; `N11` re-sized to 0.2 h |
| `agents.json` vs `factory.json` | §15, §16 — stale finding: `D05:84` already reverted the rename. The actionable half is done: the exact path is `nodes[].status == "blocked"` |
| `agent_blocked` races its own data | §4.2, `[D-14]` — read live from `agents.json`; held items re-evaluated on reload |
| `N7` wrongly gated on `N5` | §13 — `N7` depends on `N1`; `N5`/`N6` run in parallel |
| 12-scene suite priced into `N1` | §12.1 — per-PR scene table, 15 scenes total |
| `N8` missing `D02` PR-1 | §8.4, §13, §15 — added to `Depends` and to the D02 interface row |
| H1 marked unproven | §3 — promoted to CERTAIN with both citations; `N1` is a 20-min confirmation |
| Per-agent click target hides 3 file changes | §9.2 — all three named, plus the herdr limitation |
| `-ui` lane reasoning wrong | §12 — corrected to `all.sh:78-80`, with a ≤ 150 s budget |
| Tier names drift from menu labels | §7, §12.2 — menu words everywhere, enforced by a stage-3 grep |
| No spend stop rule | §13.2 — 1.5× halt, wired to D06 by reference |
| Re-notify amplification uncapped | §7 — three caps, all in the golden table |
| `drop` has no UI or retention | §4.4 — CLI-only, 7-day retention, `list --state dropped` |
| Decision-id collision on `[D-10]` | throughout — foreign ids prefixed (`conventions [D-10]`, `L03 D1`, `X07 D3`) |
| 10 s undo too short | §6.3, §8.4 — 60 s, plus undo from the Waiting header |
| 775 k never checked against the budget | §13.1 — share, minimum useful slice, and the unit mismatch flagged rather than hidden |
| Four stores unjustified | §5 — one line each; `notifications.jsonl` confirmed live, so §16 item 3 is closed |
| Headline promise contradicts itself | line 4 — rewritten to the truth; a re-opened row must say why |

**Rejected, with the reason:**

| Minor | Why not |
|---|---|
| "Drop the **Earlier** section from v1 to remove one reader" | `notifications.jsonl` is already live, already 0600, already a 5000-line ring with a body allow-list, and `notifylog.py` already writes it. Reading an existing file is a `Repeater`, not a store. The alternative — the centre holding its own text copy — is what would widen the privacy surface. Kept, with the one-line justification the finding asked for (§5) |
