# D02 — Control Centre live actions

> Every button either does something, or it is **not drawn at all**.
> Grey = "not for this item". Absent = "not built / not installed", with one footer line per panel.

PLAN ONLY. Nothing here is built. `[D-n]` = decision for the user (§16).
`[X-n]` = a change D02 needs in a **sibling** domain's spec (§18) — D02 cannot make it alone.
Builds on `domains/00-conventions.md`. Paths relative to `/home/snoorullah/.local/share/chezmoi`;
`Q/` = `home/private_dot_config/quickshell/dots/`.

**Revision 2** (reviewed, 3 reviewers, 11 blockers + 19 majors). §19 lists what I rejected.

---

## 0. The outcome, in ADHD terms

| Promise | Mechanism | True from |
|---|---|---|
| No dead button ever again | one verb table; no `argv` ⇒ **not rendered**, reason in one panel footer | PR-1a |
| 9 controls actually work on the first merge | the free wins ship **with** the refactor, not after it | PR-1a |
| One inbox, not two | Decisions are a **chip** in D01's "Waiting on you" list. One snooze store, one zero | PR-4 |
| I never retype what is on screen | `y` copies any row; compose text goes by file, never retyped | PR-1a |
| "Done" actually means done | `ack` reaches the source system; `u` undoes it for 10 s | PR-2 |
| I can deny an agent without hunting its pane | **Deny only** in v1 — the fail-safe direction. Allow = `jump` | PR-7 |
| Nothing is sent behind my back | a press token + `SO_PEERCRED` + a focus check. Not a `created_by` string | PR-5 |

---

## 1. Today, with citations

### 1.1 The counts

| Surface | Inert controls | Live |
|---|---|---|
| CC Queue / Detail | 12 | 5 |
| CC Tasks (`WorkPage`) | 5 | 1 |
| CC Agents page | 0 verbs (list only) | jump |
| Salah popover | 4 | 0 |
| Waiting popover | 2 | 3 |
| Agent popover | 2 coded + 2 spec | 1 |
| Tray popover | 2 | 3 |
| Calendar popover | 3 (→ **D03 owns these**, §7) | 0 |
| Quick / system (`off()`) | 39 `off(` calls, ~14 user-visible | tiles, sliders, power |
| Sidebar footer | 4 | 1 |
| Scratch panel (`Scratch.js:17-18`) | 2 | 2 |

Source inventory: `research/L02-dummy-actions-inventory.md` §3-§6 (surface > button > handler >
data needed). D02 re-verified every row against the tree for this plan and agrees with it; the
counts above are D02's own recount. A later agent should start from L02, not re-grep.

### 1.2 The five mechanisms that make them inert

| # | Mechanism | Cite |
|---|---|---|
| 1 | `stub` flag, tip "read-only for now" | `Q/modules/cc/parts/Btn.qml:19-21`; `Q/modules/barpop/Btn.qml:5,14` |
| 2 | `enabled: false` + `tip: f.readOnly` | `Q/modules/sidebar/parts/SideFooter.qml:14,44-47` |
| 3 | `off(why)` → `{op:"off"}` | `Q/modules/system/js/Menus.js:15,19,25` (39 call sites, counted) |
| 4 | `effect: "stub"` → `canRun` false | `Q/modules/cc/js/Queue.js:240-257,265` |
| 5 | Session-only hide, nothing stored | `Q/modules/cc/parts/CcState.qml:14-16,152-162` |

### 1.3 What already writes

Exactly 5 argv execs, all in `Q/modules/overview/Actions.qml`: `breakdown` `untracked` `jump`
`report` `focus`. Plus `xdg-open` and `hyprctl` in `CcState.qml:170-191`.
`dots.cc` IPC is `toggle(tab)` only (`Q/ipc/Ipc.qml:144-153`).

### 1.4 Live facts verified on this machine (these shape the plan)

| # | Finding | Evidence |
|---|---|---|
| 1 | `docs/shell/specs/cc.md` is at **60 of 60 lines**. Zero budget | `wc -l` = 60; cap `cc-ui.sh:111` is `-le 60` |
| 2 | **"Fix in repo" already has a backend** — and it **starts a Claude agent** | `feat-alert-to-pr`: `alertrun.py:205` `agent_argv()` feeds `herdr agent start --kind claude` |
| 3 | "Make a task" has a backend too | `feat-untracked-promote`: `dots-overview untracked promote <day> <project>` |
| 4 | **`herdr agent prompt` is REJECTED on a blocked agent** (`agent_blocked`) | `agent prompt --help`. A Claude permission prompt *is* `blocked` ⇒ Allow/Deny cannot use `prompt` |
| 5 | `agent prompt --help` says the **server** requires working-or-blocked within 5000 ms, else `agent_prompt_stalled` | so a 5000 ms caller timeout races it — §6.3 uses 8000 |
| 6 | Brightness `?`: **no backlight device at all**. `/sys/class/backlight/` empty, external DP/HDMI on `card1` | `ls` empty; `Q/services/Brightness.qml:24,31-33` |
| 7 | `ddcutil` not installed; `brightnessctl` is. `tailscale` not installed | `command -v` |
| 8 | `~/Mail` is mounted now; `touchpoints.db` reachable | `mountpoint -q` |
| 9 | **`permissions.deny` has no send entry; `permissions.ask` is empty.** Live send tools today: `slack_send_message`, `slack_schedule_message`, `slack_add_list_comment`, `slack_update_canvas`, and the whole Gmail MCP (`send_message`/`reply`/`forward`) | `~/.claude/settings.json`, parsed |
| 10 | `dots-inbox` has `done` / `drop` / `draft` / `reply-act`; **no `snooze`** | `ledger.py:440-456` |
| 11 | `dots_inbox/db.py:1` — *"touchpoints.db … The only module that opens it."* | verbatim |
| 12 | `ledger.py` already owns a reply path: `reply_act:263`, `run_open:250`, `draft:295`, `write_draft:327`, all gated by `config.panic():66` | grep |
| 13 | `herdr agent list` returns **no** prompt text and **no** option list — only `agent_status`, tokens, ids | live call |
| 14 | **No Go code in the repo.** `find -name '*.go'` (excl. worktrees) = empty; `nix/pkgs/` has no `buildGoModule` | `find`, `ls nix/pkgs` |
| 15 | `read-only for now` appears at **11 sites** in `Q/`, not 3 | grep, §14.0 |
| 16 | `Keys.js:33` binds `d`=deny **and** `a`=allow; `Keys.js:50` binds `d`=done. `y` and `u` are free | grep |
| 17 | `tests/barpop-ui.sh:263-265` **positively asserts the calendar stubs are visible** | `need(... "footer stubs")`, `need(... "Join stub")` |
| 18 | `tests/all.sh:73-78`: `*-ui`, `term`, `lock` get a one-at-a-time lane — they "flake under CPU contention" | source |

> #4 is the biggest constraint here. Answering an agent's permission prompt is screen-scraping,
> not an API. That is why v1 only ever sends the **deny** key. §6, `[D-2]`.

---

## 2. Data shapes first

### 2.1 The verb registry — one generated artefact, two readers

**`docs/shell/verbs.json` is the single source of truth, checked in.**
`Q/modules/common/Verbs.js` and `dots-act` both load it (or are both generated from it).
A pure test asserts the QML-visible table and the `dots-act` table are **byte-identical on
`id`, `gate`, `argv[0]`** — a verb downgraded `human`→`local` in one file fails the suite.

```js
// V(id, label, key, icon, spec)
{ id:    "ack",
  label: "Done",
  key:   "d",                   // per-kind; must not shadow a GLOBAL key (§2.5)
  icon:  "check",               // must exist in parts/CcIcons.qml
  argv:  ["dots-overview","attention","done","$id"],   // $id $ref $url $name $day
                                // $project $textFile $choice — substituted by the caller
  store: "commitments.db",      // the one store this verb writes
  gate:  "local",               // none | local | agent | human | spend
  rule:  "",                    // standing rule touched, "" when none
  off:   "",                    // non-empty ⇒ NOT RENDERED, reason goes to the panel footer
  needs: ["id"] }               // item fields required, else greyed with `why`
```

**The `off`/`argv` invariant, mechanical not aspirational:**

> `check_verb_table` fails when a verb has **both** an empty `argv` and an empty `off`.
> A verb whose binary does not exist yet therefore **must** carry a non-empty `off`
> from the PR that introduces it. There is no window in which a button renders and no-ops.

**The table is extensible, not closed.** A sibling domain that adds a CC control adds its verb
row **in the same PR**, in its own file, ids namespaced:

```
docs/shell/verbs.json            core (D02)             ids: ack, deny, reply-slack, …
docs/shell/verbs.d/d05.json      Agents page (D05)      ids: d05.pause, d05.wake, d05.kill
docs/shell/verbs.d/d03.json      calendar (D03)         ids: d03.cal-join, d03.cal-open, d03.cal-add
docs/shell/verbs.d/d06.json      budget (D06)           ids: d06.budget-release, d06.budget-hold
docs/shell/verbs.d/d07.json      trackers (D07)         ids: d07.resolve-hd
```

Merged at import. `check_verb_table` validates **the merged set**, not D02's 30.
A new lint rule: **a `Btn` with no `verb` property fails the lint.** That is what makes
"every button works" checkable instead of promised. `[X-3]`

### 2.2 `gate` — the safety column, five values

| `gate` | Meaning | Over `dots.cc act`? | Needs press proof | Credential |
|---|---|---|---|---|
| `none` | pure UI: copy, open, jump | yes | no | none |
| `local` | writes a local store only | yes | no | none |
| `agent` | writes into a herdr pane | **no** | yes | none |
| `human` | leaves the machine, or answers for me | **no** | yes | gate daemon only |
| `spend` | **can start a model run** | **no** | yes | + D06 budget check |

`spend` exists because of §1.4 #2: `fix-in-repo` runs `dots-overview alert-task`, which starts a
real Claude agent on text derived from a stranger's mail. Classified `local`, it was an
unauthenticated local API for unbounded token spend.

**`spend` rules:** refused over IPC exactly like `human`; requires the §4.2 press proof;
consults D06 for remaining daily/weekly budget and refuses with the remaining figure when
throttled; **at most 1 concurrent alert run**, asserted in a test.

### 2.3 The 30 core verbs

| verb | label | argv | store written | rule | gate | stub binary |
|---|---|---|---|---|---|---|
| `ack` | Done | `dots-overview attention done $id` | D01's store → source | — | local | `dots-overview` |
| `snooze` | Snooze | `dots-overview attention snooze $id --for $choice` | same + `snoozed_until` | L14 D6 | local | `dots-overview` |
| `undo` | Undo | `dots-overview attention undo $id` | same | — | local | `dots-overview` |
| `drop` | Dismiss | `dots-overview attention drop $id` | same | — | local | `dots-overview` |
| `answer` | Answer | `dots-act answer --agent $name --text-file $f` | `mailbox`; `agent prompt` | agent channel | agent | `dots-act` `herdr` |
| `deny` | Deny | `dots-act deny --agent $name` | `grants.json`; `send-keys` | agent channel | agent | `dots-act` `herdr` |
| `reply-slack` | Send | `dots-act reply --id $id --text-file $f` | `send.db` grant+event; `item` | **L14 D2/D4** | human | `dots-act` `dots-send` |
| `draft-mail` | Save draft, open Outlook | `dots-act draft --id $id --text-file $f --open` | via `ledger.write_draft` | L14 D3 | human | `dots-inbox` `xdg-open` |
| `comment-hd` | Post comment | `dots-act comment --ref $ref --text-file $f` | HD Ticket Comment, via D07 | **L08 D3** | human | `dots-erp` |
| `work-status` | Done / Blocked on someone | `dots-act work-status --ref $ref --to done\|blocked` | HD `status`, via D07's allow-list (PR-10) | **L08 D3** | human | `dots-erp` |
| `make-ticket` | Make ticket | `dots-act make-ticket --ref $ref --text-file $f` | `Task` from T1 after find-first, via D07 (PR-10) | **L08 D3** | human | `dots-erp` |
| `make-task` | Make a task | `dots-overview untracked promote $day $project` | taskwarrior | — | local | `dots-overview` |
| `capture-task` | Turn into task | `dots-act capture-task --id $id` | taskwarrior | — | local | `dots-act` |
| `fix-in-repo` | Fix in repo | `dots-overview alert-task $name $project $prep $repo $test` | alert run dir | — | **spend** | `dots-overview` |
| `fix-review` | Review the patch | `dots-overview alert-review $ref` | `review.txt` | — | **spend** | `dots-overview` |
| `fix-push` | Push, draft PR | `dots-overview alert-push $ref` | git remote + draft PR | — | human | `dots-overview` |
| `copy-link` | Copy link | `wl-copy $url` | clipboard | — | none | `wl-copy` |
| `copy-item` | Copy | `dots-act copy --id $id --as text\|md` | clipboard | — | none | `dots-act` |
| `open` | Open | `xdg-open $url` | — | — | none | `xdg-open` |
| `jump` | Jump | `dots-jump $ref` | — | — | none | `dots-jump` |
| `salah-mode` | Salah mode | `timetrack away declare salah` | `away-intent.json` | L12 D3 | local | `timetrack` |
| `salah-snooze` | Snooze 5 m | `timetrack salah snooze` | salah ask state | L12 D3 | local | `timetrack` |
| `edit-iqamah` | Edit iqamah offsets | `xdg-open ~/.config/adhd/iqamah.conf` | — | — | none | `xdg-open` |
| `shot-to-agent` | Send screenshot | `dots-act shot --agent $name --region` | shots dir + `mailbox` | agent channel | agent | `grim` `dots-act` |
| `tray-pin` | Pin | `dots-act tray pin --app $id` | `~/.config/dots/tray.json` | — | local | `dots-act` |
| `tray-hide` | Hide | `dots-act tray hide --app $id` | same | — | local | `dots-act` |
| `wifi-qr` | Share as QR | `dots-act wifi-qr --ssid $s` | — | — | local | `dots-act` `qrencode` |
| `wifi-join` | Join other network | `dots-act wifi-join --ssid $s --secret-file $p` | NetworkManager | — | local | `dots-act` `nmcli` |
| `pick-wallpaper` | Pick wallpaper | `dots-act wallpaper open` | — | — | none | `dots-act` |
| `decide` | (Decision answer) | `dots-act decide --id $did --choice $n` | `approvals` + `mailbox` | — | human | `dots-act` |

**Not verbs, deliberately:**

| | Why |
|---|---|
| `approve-once` | deferred to `[D-7]`, after `deny` has run for weeks. §6.1 |
| `salah-tomorrow` | a view toggle over D03 data. No `days[1]` ⇒ not rendered |
| calendar Join / Open / Add | **D03 owns them** (`D03-7`). D02 supplies the `Btn` and the hide rule only. `[X-5]` |

### 2.4 Text never travels in argv

```
$XDG_RUNTIME_DIR/dots-act/<uuid>.txt     mode 0600, written by the QML FileView
dots-act <verb> --text-file <path>       dots-act reads, then unlink()s
```

- `/proc/*/cmdline` is world-readable; the `cc-ui.sh:92` argv-array rule stays trivially true;
  the shell-metacharacter inertness test (`cc-ui.sh:309`) stays meaningful.
- **Unlink in a `finally` on every exit path**, including refusals and crashes.
- At `dots-act` startup, prune `dots-act/*.txt` older than 10 minutes. Both asserted.

### 2.5 The one keymap table (lives in `cc-verbs.md`)

`check_verb_table` loads the **global** set and **every** per-kind / per-page set and asserts
they are **disjoint**. Today three bindings of `d` coexist (§1.4 #16) and nothing catches it.

| Scope | Keys |
|---|---|
| **Global** | `y` copy-item · `u` undo · `Esc` close |
| agent row | `a` answer · `n` deny · `o` open pane · `s` snooze · `d` done |
| msg / mail | `r` reply · `g` send to agent · `q` queue · `s` snooze · `o` open · `d` done |
| alert | `v` analysis · `f` fix in repo · `q` queue · `s` snooze · `d` done |
| pr | `o` open review · `g` agent · `q` queue · `s` snooze · `d` done |
| ticket | `c` comment · `g` agent · `q` queue · `s` remind · `o` open · `d` done |
| capture | `t` task · `g` agent · `x` dismiss · `d` done |
| **decision row** | `1..4` pick an option · `Enter` = the recommended one · `w` why · `o` jump to asker |

Three rebinds, all in `[D-6]`:

1. `d` = **Done** everywhere (matches D01 §8.4 and `Keys.js:50`). Muscle memory wins.
2. `n` = Deny, taking `d`'s old agent-row meaning. `n` reads as "no" and frees `d`.
3. `a` = **Answer**, not Allow — because Allow is not built (§6.1). This also settles the
   `a` clash with `D05:247`. `[X-4]`

No `y`/`n` aliases on decision rows: `y` is the global copy key and must not be shadowed.

### 2.6 The one store D02 owns

```sql
-- ~/.local/state/dots-send/send.db   (owned by dots-send, the Go gate)
grant(grant_id     TEXT PRIMARY KEY,
      item_id      TEXT NOT NULL,     -- touchpoints item.id
      source       TEXT NOT NULL CHECK (source IN ('slack')),
      channel      TEXT NOT NULL,
      thread_ts    TEXT NOT NULL,
      created_unix INTEGER NOT NULL,
      created_by   TEXT NOT NULL,     -- a LABEL for the audit trail, never a check (§4.2)
      expires_unix INTEGER NOT NULL,  -- created + 600
      used_unix    INTEGER,
      state        TEXT NOT NULL DEFAULT 'open'
                   CHECK (state IN ('open','used','cancelled')));
event(ts_unix INTEGER, kind TEXT, grant_id TEXT, item_id TEXT, detail TEXT);
      -- kind: granted | sent | refused | cancelled
```

Three states, not five. `expired` is `expires_unix < now` (a timestamp compare, not a row
update that needs a sweeper); `revoked` was `cancelled` by another name. No `person` column —
there is no writer for one (§4.4).

```
~/.local/state/dots-act/grants.json     agent deny records (one per ask, audit only)
~/.config/dots/tray.json                {v:1, pinned:[appId], hidden:[appId]}
```

**Ack / snooze / undo / drop are not D02's store.** D01 owns them and ships the CLI:
`dots-overview attention ack|done|drop|snooze|undo <id>`, idempotent, each ending in a
`cmd_fast` so the row moves immediately. D02 binds straight to it and never opens D01's db.
(Note the verb is **`drop`**, not `dismiss` — `D01:286`.)
D01 also claims the sidebar `Queue`/`Snooze`; `Reply`/`Agent` stay D02's.

---

## 3. One `Btn`, one table, no `off()`

### 3.1 All six stub surfaces (the earlier draft listed four)

| # | Today | After |
|---|---|---|
| 1 | `cc/parts/Btn.qml` `stub` flag | `Btn { verb: "ack"; item: sel }` — reads the merged table |
| 2 | `barpop/Btn.qml` `stub` flag | same component, re-exported from `modules/common` |
| 3 | `sidebar/parts/SideButton` `enabled:false` | same |
| 4 | `moments/MButton.usable` + `CaptureCard.qml:126` body text | same |
| 5 | **`windows/js/Scratch.js:17-18`** — "Turn into task", "Send to agent" | these ARE `capture-task` and `shot-to-agent`. On the table |
| 6 | **`calendar/CalendarPanel.qml:101,432-433`** | `Btn` + hide rule from D02; the verbs from D03 `[X-5]` |
| — | `Menus.js off(why)` 39 sites | `Verbs.off(id)`; see §9 for what the user sees |

`ScratchPanel.qml:104`, `RestorePrompt.qml:69` and `TilingAssistant.qml:101` pass `stub:` as a
legitimate *per-item* disabled flag ("pick at least one part"). Those become `needs:`/`why`,
not `off:` — they are grey-for-this-item, which is correct behaviour.

`Btn` gains three bindings and loses `stub`:

```qml
readonly property var res: Verbs.can(b.verb, b.item)   // {ok, why}
visible: Verbs.off(b.verb) === ""
enabled: res.ok
tip:     res.ok ? "" : res.why                          // "no link on this item", never "read-only"
```

### 3.2 `Queue.js`: `effect` → `verb`

```js
// before: A("Allow once","a","check","stub",{primary:true,remote:true})
// after:  A("Answer","a","answer",{primary:true})
function A(label, key, verb, o) { ... effect: Verbs.effectOf(verb) ... }
```

- `Verbs.effectOf(verb)` returns `"act"` for everything the gate runs; keeps
  `open` / `jump` / `mode` / `hide` for the local effects that already exist.
- `canRun(action,item)` becomes a one-liner over `Verbs.can(action.verb,item).ok`.
  The `if (action.effect === "stub") return false` branch at `Queue.js:265` is deleted.
- `CcState.failed(a)` loses its stub arm (`CcState.qml:349`) and prints `Verbs.can(...).why`.
- `remote: true` is deleted; `gate` replaces it and means more.

`mode` survives: Reply / Comment / Send-to-agent still open a compose panel, typing is still
local. Only the Send inside now resolves to a real verb.

---

## 4. The send gate

### 4.1 Two binaries, one seam

```
QML  ──execDetached(argv)──►  dots-act   (Python)  ──unix socket──►  dots-send  (Go)
                                 │                                      │
                                 ├─ local stores (tray.json, grants.json)└─ Slack HTTPS
                                 ├─ herdr  (prompt / send-keys / read)      ONLY
                                 ├─ timetrack, dots-overview, dots-inbox
                                 └─ D07's ERP wrapper
```

| Why this split | |
|---|---|
| QML stays network-free | one argv call; `cc-ui.sh:93` survives untouched |
| One verb table | both sides load `verbs.json`; QML cannot invent a verb |
| One credential | `dots-send` is the only process that can reach the internet. `locality.sh` asserts `dots-act` has **no** network call at all |
| Auditable | ~600 lines of stdlib Go, no third-party HTTP wrapper |

### 4.2 The human press, made unforgeable

The previous draft rested on `created_by = 'cc-ui'` — a string `dots-act` asserted **about
itself**. Any agent in a herdr pane has a tty and could run `dots-act reply` directly.
`00-conventions.md` offers no auth primitive (grepped: no peer-cred, no token, no focus check).

Four parts, all required before PR-6 ships a token:

| # | Check | Where |
|---|---|---|
| 1 | **Press token.** The Quickshell **systemd user unit** writes a 32-byte random token to `$XDG_RUNTIME_DIR/dots-shell/press.tok`, mode 0600, once per boot, before the shell starts. Agent panes cannot read it (different `XDG_RUNTIME_DIR` subdir mode, and it is never in the env of a `herdr` pane) | unit |
| 2 | **`SO_PEERCRED`** uid on the unix socket must equal the owner's uid | `dots-send` |
| 3 | **Focus + recency.** `hyprctl activewindow -j` must report a CC or popover surface, and its last-input timestamp must be inside **5 s** | `dots-send` |
| 4 | `created_by` is demoted to an **audit label**. The `CHECK` constraint is dropped; it was never a security claim | schema |

`gate` in (`agent`,`human`,`spend`) requires 1+2+3. A verb run without the token is refused with
`event(refused, detail='no press proof')`.

`tests/send-gate.sh` case: **`dots-act reply` run from a plain tty with no token is refused,
and an `event(refused)` row exists.** That is the test the old plan could not have passed.

### 4.3 Where the Slack token lives

Named explicitly, because the dots repo is public and anything through chezmoi or
home-manager lands world-readable in the nix store:

```
~/.config/dots-work/send.conf     mode 0600, owned by the user, HAND-COPIED
                                  read ONCE at dots-send startup, then dropped
```

Never in the chezmoi tree. Never a nix-rendered file. Never an env var in a unit file.

- `lint.sh` rule: a Slack-token-shaped literal (`xox[baprs]-`) anywhere in the repo fails.
- `expected-targets.txt` / locality assertion: `send.conf` is **not** a chezmoi-managed path.

### 4.4 Person vs channel scope — the honest answer

The brief asks for "one grant per person+thread". **The data does not exist.**
`item.counterpart` for Slack is a *channel id* (`dots_inbox/db.py` + `slack.py:99-105`), and the
read-only checker is forbidden from calling `users.info`.

So the grant key is **`(channel, thread_ts)`**, full stop. No `person` column, no migration
story, no `[D-1]` sub-clause — when a writer for a person field appears, that domain adds the
column then. Designing the migration for a field nobody writes was gold-plating.

### 4.5 Grant lifecycle, and a **passive** undo

The 20 s countdown was itself an attention tax: press Send, then stay and watch a timer.

```
user presses Send  (token + peercred + focus proven, §4.2)
  └─► dots-act reply --id 142 --text-file /run/.../a.txt
        ├─ resolve item 142 → (channel, thread_ts)      [mount-guarded, §5]
        ├─ dots-send: grant(...), expires=+600s, event(granted)
        ├─ hold HOLD_S = 3 s (env DOTS_SEND_HOLD_S, default 3)
        └─ at T+3s, ONE transaction:
              BEGIN IMMEDIATE;
              UPDATE grant SET state='used', used_unix=? WHERE grant_id=? AND state='open'
                AND expires_unix > ?;              -- 0 rows ⇒ refuse
              POST chat.postMessage(channel, thread_ts, text)
              event(sent | refused)
              COMMIT;
        └─ on success: dots-inbox record-sent --item 142 --grant <id>   (§4.7)
```

After the post, the item carries a **persistent row**, not a countdown:

```
  sent 1 m ago · open thread · copy
```

Nothing to watch, nothing to race. The CC renders that row **from `event` rows**, never from
optimistic UI, so what you see is what the gate actually did.

Edge cases, specified rather than left open:

| Event inside the hold | Behaviour |
|---|---|
| Popover or CC closes | **does NOT cancel.** The press was the consent |
| Session locks | does not cancel |
| Suspend / resume | **cancels.** `event(cancelled, detail='suspended')` |
| `dots-send` killed or restarted | **cancels.** On start, every `open` grant past its hold window is `cancelled`, **never sent** |
| User presses Undo | `state='cancelled'`, `event(cancelled)`, nothing posted |

`dots-send` refuses, with `event(refused)` and a reason string back to the CC, when: channel or
thread_ts differs from the grant; the grant is used, cancelled or past `expires_unix`;
no press proof; the text is empty or > 4000 chars; no `thread_ts` (**a new top-level post is
never allowed — replies only**).

> **Undo is a delayed send, not a retract.** `chat.delete` needs a wider scope and leaves a
> tombstone. Holding is strictly safer and matches `mail-feature-map.md:14`.

### 4.6 Revoking the agents' own send — mail included

§1.4 #9: today `permissions.deny` has **no** send entry at all, and five more send-capable
tools are live besides Slack's main one, Gmail among them. "Mail stays draft + Outlook" was
false the day it was written.

Ordered plan — the deny lands **after** the inventory, never before:

1. **Inventory every connected MCP server's send / post / schedule tool**, not just Slack:
   `dots-inbox waiting --all --json` filtered to `direction='them'` grouped by `session` and
   `task_ref`, plus a grep of `~/.claude/settings.json` **and every skill** for any tool whose
   name matches `send|post|schedule|reply|forward|email|message`.
2. Show the user that list. Each entry either moves to `dots-act reply` or is accepted as
   breakage.
3. Add a **deny list** (not one matcher), for **all** sessions including background ones:

```
mcp__plugin_slack_slack__slack_send_message
mcp__plugin_slack_slack__slack_schedule_message
mcp__claude_ai_Gmail__send_message
mcp__claude_ai_Gmail__reply
mcp__claude_ai_Gmail__forward
```
   Message: *"Sends go through the CC. Ask the user, or write a draft."*
4. `slack_send_message_draft` stays allowed (writes a draft, does not post).
   `slack_add_list_comment` / `slack_update_canvas` go to **`permissions.ask`**, not deny —
   they post, but to surfaces the never-send rule never covered.
5. Keep the PostToolUse recorder: it still catches a send through any path missed.
6. **New test**, `tests/send-deny.sh`: reads `~/.claude/settings.json` and **fails when any
   known send-capable tool name is absent from `permissions.deny` or `permissions.ask`.**
   A newly connected MCP server cannot silently reopen the hole.

Kill switches, both directions (the old plan had only the outbound one):

| Switch | Effect |
|---|---|
| `DOTS_SEND=off` / `~/.config/dots-work/send-off` | `dots-send` refuses everything; CC greys `reply-slack` with that reason |
| **`DOTS_ACT_AGENT=off` / `~/.config/dots-work/agent-off`** | `dots-act` refuses `answer`, `deny`, `shot-to-agent`; CC greys them with that reason. One switch to stop the CC touching panes during an incident |
| `config.panic()` (already exists, `config.py:66`) | first-class refusal for `reply-slack` and `draft-mail` |

### 4.7 One module still opens the store

`dots_inbox/db.py:1` says it is the only module that opens `touchpoints.db`. The old draft had
`dots-act` writing the `them` item itself, breaking that invariant.

- New writer **inside the package**: `dots-inbox record-sent --item <id> --grant <id>`.
  `dots-act` calls it. One opener, still.
- `draft-mail` reuses **`ledger.write_draft(...)`** (`ledger.py:327`) rather than creating a
  second drafting path. `ledger.reply_act`/`run_open` already exist and are the model.

---

## 5. Item-level inbox detail reaching the CC

Today the CC sees **nine integers** (`inbox.json`, `brief.py:37-58`) and two generic rows
(`attention.py:112-119`, `ref/url/jump/actor` all `None`). It can never say who or which thread.

### 5.1 The reader

New `dots-inbox items --json [--limit 50]` — a *reader*, in the package that already owns the
only handle on the encrypted store.

| Rule | Why |
|---|---|
| Runs only while `~/Mail` is a mountpoint; else exits 0 with `{"v":1,"locked":true,"items":[]}` | L14 D1; `db.py:72-73` already `SystemExit`s on a locked store |
| Emits **no body text, no subject for `people` mail** | detail must not leave the store |
| Writes nothing | conventions §6 rule 1 |
| Called by `attention.py`, which merges into `attention.json` as real rows | one feed |

### 5.2 The row contract

```json
{"id":"inbox:142","kind":"mail|msg","who":"<display, from private config>",
 "thread":"<opaque hash, 16 hex>","purpose":"<=15 words, already in item.purpose",
 "age_h":31,"state":"open|replied","canReply":true,"canAck":true,
 "ref":"TASK-0000-00000|null","url":null}
```

- `who`: a Slack channel id or a mail address is **never** rendered raw. Mapped through
  `~/.config/dots-work/work.conf` → a display name; unmapped → `"a colleague"` / `"a channel"`.
  Keeps the public repo and the fixtures clean (constraint 1).
- `thread` is **16 hex, not 8**. 32 bits collides inside a year of threads, and a collision
  here posts a reply into the wrong conversation — the exact failure the gate exists to stop.
- **Resolution refuses rather than picks.** `dots-act` selects by hash prefix and exits
  non-zero with `ambiguous thread` when more than one item matches. `send-gate.sh` covers two
  items colliding on the prefix.
- `purpose` is already computed by a local model (`slack.py:100`). Free, no Claude tokens.

### 5.3 What the rows show

| Surface | Columns |
|---|---|
| Waiting popover | `who` · `purpose` · `age` · chips (§11) |
| CC Inbox row | `who` · `purpose` · `thread` · `age` · `state` · `ref` when bound |
| CC detail | the four above, plus the compose panel and the sent row |

---

## 6. Answering an agent

Three different things, three mechanisms. Conflating them is how this breaks.

| Ask | Agent state | Mechanism | v1 |
|---|---|---|---|
| **Answer** a question | `idle` | `herdr agent prompt <name> <text> --wait --until working --timeout 8000` | **ships** |
| **Deny** a permission prompt | `blocked` | fresh `read --source detection` → hash → `send-keys <digit>` | **ships** |
| **Allow** a permission prompt | `blocked` | — | **not built.** `jump` to the pane |
| **Hand an item over** | any | `mailbox` row (conventions §7 transport a) + optional `prompt` | ships |

### 6.1 Why v1 is deny-only

`herdr agent prompt` **rejects a blocked agent with `agent_blocked` before any input is sent**
(§1.4 #4). A Claude permission dialog is exactly that state. So the only path is keystrokes,
and keystrokes are screen-scraping whose parse stability is **unverified** (§17.1, §17.2).

The failure mode of picking the wrong option is **silently approving a destructive Bash**.
The payoff of the Allow direction is saving a walk to a pane.

> So the automation is **one-directional**: the CC may send the **deny** key, which is
> reversible and fails safe. Allow requires `jump`. `approve-once` becomes `[D-7]`, its own
> decision after deny has run for weeks — the same discipline the old draft applied to
> approve-all. This also keeps the standing rule that local/automated paths never get
> unchecked act-authority.

### 6.2 The deny ladder — echo and send against the **same** read

The old ladder read the pane, echoed, waited for a press, then sent — with no re-read in
between. A repaint in that window lands the digit on a different dialog or on a shell, and the
audit row records the option the user *saw*, not the one that was answered.

```
1. read     herdr agent read <name> --source detection --format text --lines 40
2. parse    find the numbered option list; require >= 2 and <= 6 options
3. echo     the CC shows the EXACT option text it will pick, and the key
            ── hash H1 = sha256(detection text)
4. confirm  the human presses again (one extra press, not a second dialog)
5. RE-READ  herdr agent read <name> --source detection  ── hash H2
            H2 != H1, or agent_status no longer `blocked`
              => ABORT: "the pane changed, open it".  Never send.
6. send     herdr agent send-keys <name> <digit>     -- the DIGIT ONLY, never `enter`
7. verify   re-read after 400 ms; agent_status must have left `blocked`
8. audit    grants.json row + one event row: ask id, option text, digit, H1, H2, verdict
```

Refuse and say why — never guess — when: the read is empty; the option list does not parse;
the expected option text is absent; more than 6 options; the pane is focused (the user is
already there); the agent is a `main` agent (conventions §2.3); or the status did not change
at step 7 (then: "it did not take, open the pane").

- Cooldown: one send-keys per pane per 30 s (conventions §7.2).
- Hard preconditions on PR-7: **§17.1 probe passes on a real blocked pane**, and **§17.2 key
  names are verified on a lab `--session` server.** Not during the PR — before it is written.

### 6.3 Answer (text) details

- Target resolution: the item carries an `agent` name; `dots-act` resolves it through
  `dots-reg find --name` (conventions §6), falling back to `herdr agent list`.
- Checks before sending: status is `idle`, pane is **not** focused, 30 s cooldown, not a
  `main` agent. Same guards as conventions §7.2 transport (b).
- **Caller timeout 8000 ms, above the server's own 5000 ms window** (§1.4 #5), so the caller
  does not race the server into a false failure. `agent_prompt_stalled` has its own §13 row.
- Always writes the `mailbox` row **first**, then prompts. If the prompt fails, the message is
  still delivered the durable way and the CC says "left in its inbox, it was busy".

---

## 7. Data D02 consumes but does not write

D02 is a **consumer**. It never writes the factory feed or `calendar.json`.

| File | Writer | Fields each popover needs |
|---|---|---|
| **`factory.json`** (`~/.local/state/dots-factory/state/factory.json`) | **D05 §2.1** | `{v:1, running:[{name,role,work_id,status,pane,last_message}], paused:[], done:[], budget:{...}}` |
| `calendar.json` | **D03** | `{v:1, events:[{id,start,end,title,link,source}]}` — and **D03 owns the Join/Open/Add verb rows** `[X-5]` |
| `salah-next.json` | **D03** | `{v:1, days:[{date, rows:[{name,adhan,iqamah,ends}]}]}` — `days[1]` is what makes `Tomorrow` renderable |
| `attention.json` (+ inbox rows + decision rows) | dots-overview + §5 + §11 | §5.2, §11.2 |
| D01's commitment store | **D01** | written only via `dots-overview attention <verb> <id>`; D02 never opens the file |
| `approvals` / `mailbox` | registry (conventions §3) | §11 |

**The name was wrong in three places.** `D05:70-72` renames this file `factory.json`
("the file 00-conventions.md §6 r4 calls agents.json; renamed"); `D01:172` still calls it
`agents.json`. One name. `[X-1]`

**`asks[]` has no producer and is dropped from the feed.** Verified: `D05 §2.2`'s envelope has
no `asks` key, conventions §3.2 has no asks table, and `herdr agent list` returns no prompt
text or option list at all (§1.4 #13). The only source is `agent read --source detection`,
which §6.2 scopes to press time.

> So the §7 contract trigger is **`status == blocked`**, not "the item has `asks`".
> `Deny` renders on an agent row when and only when that agent's `status` is `blocked`;
> `dots-act` reads the detection text at press time, for the selected row only. No daemon
> scrapes panes on a tick, and no field has to be invented in someone else's feed.

> The contract rule stays: **a popover renders a verb only when its data file carries the
> field (or state) the verb needs.** No field, no button. That is how "every button works"
> stays true while D03 and D05 are still being built.

---

## 8. Salah buttons

Per-button, for approval (`[D-5]`, from L12 D3):

| Button | Becomes | Backing | Verdict |
|---|---|---|---|
| Salah mode | real | `timetrack away declare salah` (`away.py:129-137`) — exists, local, no egress | **ship** |
| Snooze 10 m | **relabelled "Snooze 5 m"**, real | the one real snooze is 5 min (`salah.py:270-272`). New CLI `timetrack salah snooze` exposes what the enforce ladder already does | **ship, with the honest label** |
| Tomorrow | **not rendered** until D03 ships `salah-next.json` `days[1]` | today both `Salah.js:104-109` and `salah.py:155-157` reuse *today's* clock times — a wrong answer, not a missing one | **hide + reason** |
| Gear | `edit-iqamah` → `xdg-open ~/.config/adhd/iqamah.conf` | zero new backend; the user already edits it monthly (`create_iqamah.conf:7`) | **ship** |

`SalahPanel.qml:65` renders the literal `"read-only for now"` as a caption — one of the 11
sites in §14.0.

Not in scope: prayer logging from the shell ("by the board", `barpop.md:41`) stays off.

---

## 9. Quick settings: hidden means **silent**

The previous draft replaced 8 greyed buttons with 8 apology captions — the same clutter, now
as prose you cannot even click, in the panel you open to change the volume.

> **Hidden rows render NOTHING.** One muted **footer line per panel** collapses all of it:
> *"3 rows hidden — no backlight, no Tailscale, light mode not built"*.
> The full per-row reasons live in `cc-verbs.md`, where they can be read once.
> **One exception:** brightness keeps an inline caption, because that is the control the user
> will otherwise hunt for.

| Row | Root cause (verified) | Decision |
|---|---|---|
| Brightness `?` | **No backlight device.** `/sys/class/backlight/` empty; external DP/HDMI on `card1` → `available:false` | **Hide the slider + keep one inline caption** "external monitor — no backlight". The DDC route (`ddcutil` + `i2c-dev` + `i2c` group) is a nix change, ~200 ms/write, hangs some monitors: offer it, do not assume it |
| Tailscale tile + its 4 menu rows | not on PATH | **Hide the group, silently.** Footer counts it |
| Wi-Fi "Join other network" | needs a secret prompt | **Build it** (`wifi-join`). `modules/session/PolkitCard.qml` pattern. Secret to a 0600 file in `$XDG_RUNTIME_DIR`, `nmcli con add/up`, unlink. **Never in argv** |
| Wi-Fi "Share as QR" | `off()` | **Build it** (`wifi-qr`). `nmcli dev wifi show-password` + `qrencode` |
| Theme "Mode Light" / "Follow time" | `dots-theme is dark only` | **Hide, silently.** A light palette is a design change needing approval (`design-changes-need-approval`) |
| Theme swatches row | display only | **Hide the act.** Clicking a swatch belongs to the wallpaper-palette domain (D11) |
| Theme "Pick wallpaper" / "Theme settings" | no act | **Wire** (`pick-wallpaper`; theme page exists) |
| Bluetooth "Pair new device" / "Audio codec" | needs a pairing agent | **Hide, silently.** `bluetoothctl` pairing is a whole interactive flow |
| Session "Back up, then shut down" | needs chaining | **Hide, silently.** A chained-job runner is not a quick-settings feature |
| "Send screenshot to agent" | `off(READ_ONLY)` | **Build it** — §10 |
| Notifications list (4 logged) | plain strings (`QuickView.qml:127-140`) | **D01 owns the panel.** D02 only stops passing strings: `SystemPanel.qml:53-60` passes the objects so D01's card can mount |
| Settings gear (`live:false`) | no settings page; settings are files | **`[P0-15]`** — (a) delete, approved in the §16.1 table · (b) `open-config` verb opening `habits.toml`/`work.conf` in `$EDITOR` (+0.3 h) · (c) a settings page (new domain). Rev 2's "hide, silently / not planned" was a silent deletion, which the brief's "dead button" complaint forbids |
| "Disconnect VPN" with none active | correct as is | leave |

Net: of ~14 user-visible `off()` rows, **5 become real**, **8 disappear behind one footer
line**, 1 is already correct.

---

## 10. Screenshot-to-agent and copy-anything

| Verb | argv | Target pick | Where the file goes |
|---|---|---|---|
| `shot-to-agent` | `dots-act shot --agent $name --region` | `dots-reg find --role impl --project <current>`; a 3-row picker, most-recently-active first; a `main` agent is never a default | `~/.local/state/dots-act/shots/<run_id>.png`, 0600, pruned at 50. `grim -g "$(slurp)"` for a region |
| `copy-item` | `dots-act copy --id $id --as text\|md` | — | clipboard via `wl-copy`; `md` gives one line per field, ready to paste into a ticket |

`shot-to-agent` sends a **path plus one line**, never the image bytes: `mailbox` row
`intent: fyi`, payload `"screenshot: <path> — <item title>"`, then the §6.3 prompt path if the
agent is idle. Keeps the 2 KB payload cap (conventions §7.1).

`copy-item` is on **every** row in the CC, both popovers, the sidebar and the Scratch panel —
bound to `y` once, globally. "No re-typing anything seen on screen" is one keybind, not
20 buttons.

---

## 11. Decisions: a **chip**, not a second inbox

D01 already owns the attention list ("Waiting on you") with its own ack / snooze / drop / undo
CLI and its own store. A separate CC Decisions section with its own `d` key, its own `j/k`, its
own snooze semantics and its own store would be **two inboxes with two notions of done** —
the canonical ADHD failure, and a direct contradiction of §0's "one place to answer everything".

> So there is **no Decisions section and no `d` entry point.** `approvals` becomes **one more
> source** of D01's single list. The chips become:
> **All · Mail · Chat · Agent · Problem · Decision**
> Snooze routes through `dots-overview attention snooze`. One snooze store. One inbox zero.
> Checking the one list means you are clear.

### 11.1 Sources

| Source | Domain | `approvals.kind` |
|---|---|---|
| agent permission ask | D04/D05 | `agent_permission` |
| budget override / throttle release | D06 | `budget_override` |
| merge / push (incl. `fix-push`) | D04/D05 | `merge` |
| new role / autonomy grant | D04 | `new_role` |
| ERP HR write | D04/D07 | `hr_write` |
| ERP or tracker write awaiting sign-off | D07 | `erp_write` |
| tracker drift suggestion ("resolve `HD-nnnn`?") | D07 | `suggestion` |
| concierge question | D08 | `question` |
| design change | this plan's own rule | `design_change` |

**The enum contradicts D04 today.** `D04:548-566` declares a closed enum of four with
"exactly two buttons each"; D08 leaves open whether a `cap_` id can be a subject at all.
Two specs defining one answer surface differently is unbuildable. `[X-2]`:

- the enum moves to **`00-conventions.md §3.2`** as the one definition, the nine kinds above;
- the option-count rule is stated **once**: **2–4 options, recommended first**, so D04's
  "exactly two" becomes a *minimum*, not a contradiction;
- D08 #6 is answered: `approvals.work_id` holds a **canonical work id**, so a `cap_` subject
  needs a **`subject_kind`** column rather than being smuggled into `work_id`.

D02 adds **no new store** — it adds a reader and a keyboard.

### 11.2 Row shape, inside D01's list

```
 1  PROBLEM   CI alerts channel, 3 unread                     12m  [r] reply  [d] done
 2  DECISION  token spend 14% over last week's average          2m  [1] release  [2] hold  [w] why
 3  DECISION  impl-t00001-x wants Bash: `kubectl apply -f .`    6m  [1] deny  [o] open pane
 4  DECISION  light theme palette                                1h  [1] approve  [2] no  [s] later
 5  FACT      budget override active, 42 min left                5m  [Enter] got it
```

- Carried by D01's schema v2 `actions[]` (`D01:152-161`), which already exists for this purpose.
  `[X-1]` asks D01 to specify each entry as `{key,label,choice,recommended}`.
- Options are a **closed list, recommended first** — AskUserQuestion semantics, and the
  semantics the user's memory requires for every question.
- `1..4` picks an option; `Enter` takes the recommended one; `w` shows the asker's one-line
  reason; `o` jumps to the asker; `s` snoozes **through D01's CLI**.
- **An informational row type** (`kind: fact`, no options, `Enter`/`Esc` dismisses) exists so
  `D06:426`'s override — "a fact, not a question" — has somewhere to land. `[X-1]`
- A row never auto-answers. A snoozed row returns at D01's preset, not a separate 2 h rule.

### 11.3 Return path

```
dots-act decide --id <approval_id> --choice <n>
  ├─ BEGIN IMMEDIATE on registry.db
  │    UPDATE approvals SET state='decided', decided_by='user', decided_ts=?, note=? WHERE state='open'
  │    INSERT mailbox(to=<requested_by>, intent='answer', reply_to=<ask msg_id>, payload=<option>)
  └─ COMMIT
```

The asking agent reads it with `dots-reg inbox --mine` (conventions §6). No broadcast, no
polling the UI. If the asker is gone, the row still closes and the answer sits in the mailbox —
decisions are not lost because an agent died.

`gate: human` — a decision row is the **one** thing that may not be driven over IPC. An agent
that could answer its own approval request is not an approval request.

---

## 12. CC IPC growth — shipped where it has a caller

The old plan built four calls at once, two of them for consumers that did not exist.

| Call | Ships in | Who uses it | Guard |
|---|---|---|---|
| `toggle(tab)` | exists | — | unchanged |
| `select(tab, id)` | **PR-1a** | a keybind, later the concierge | none needed, it only navigates |
| `act(verb, id)` | **PR-2** (D01's `N10` needs it) | agents and pipelines doing **local bookkeeping**: `ack` `snooze` `undo` `drop` `jump` `copy-link` `copy-item` `open` `make-task` | **refuses every verb whose `gate` is `human`, `agent` or `spend`** → `{ok:false, reason:"needs a human press"}` + `event(refused)` |
| `state(what)` | the **first** consuming domain's PR | D06 alerts, the concierge's routing | closed field list, §12.1 |
| `ask(json)` | the **first** consuming domain's PR | D04, D06, D07, D08 | writes `approvals` only; payload ≤ 2 KB; `options` 2–4 |

**`fix-in-repo` and `fix-review` are NOT in the `act` allow-list.** They are `gate: spend`
(§2.2): they start model runs, and an unauthenticated local API that starts model runs on text
derived from a stranger's mail is the worst thing in this domain.

### 12.1 `state` is a closed field list

Anyone on this machine can call `qs ipc`. Putting `who` (a mapped display name) or `purpose`
(a model summary of a message body) into `state` would make mail-store-derived content readable
by every agent on the box while `~/Mail` is mounted — defeating the mount guard and
`[D-3]`'s "detail never leaves the store".

```json
{"v":1,"tab":"queue","selected_id":"inbox:142",
 "counts":{"waiting":3,"problems":1,"decisions":2,"agents_blocked":1,"held":0},
 "decision_kinds":["budget_override","agent_permission"],
 "degraded":["mail_locked"]}
```

**No `who`, no `purpose`, no `thread`, no item titles — ever.** Ids, counts, kinds and flags
only. A test asserts the `state` JSON schema **is exactly that closed set**, so adding a field
later fails the suite instead of leaking.

---

## 13. Failure and degraded modes

Reads fail open. Sends fail closed. That asymmetry is the whole policy.

| Failure | Behaviour |
|---|---|
| `dots-send` down | `reply-slack` greys, tip "send gate down". `dots-act` exits 3, queues nothing. **Never spools an unsent message** |
| `dots-send` restarted mid-hold | every `open` grant past its hold window is `cancelled`, never sent. CC shows "not sent — the gate restarted" |
| suspend/resume inside the hold | same: cancelled, from `event` rows |
| `DOTS_SEND=off` / `send-off` file | tip "sending is switched off" |
| **`DOTS_ACT_AGENT=off` / `agent-off`** | `answer` / `deny` / `shot-to-agent` grey, tip "agent actions are switched off" |
| **`config.panic()` true** | `reply-slack` and `draft-mail` refuse, tip "inbox is in panic mode" |
| no press token (§4.2) | every `agent`/`human`/`spend` verb refuses with `event(refused)`, tip "the shell did not start with its press token" |
| `~/Mail` unmounted | **only `inbox:*` rows** fall back to counts: `ack`/`reply-slack`/`draft-mail` hidden **on those rows**, caption "mail store locked". `ack` stays live on agent, problem, budget and decision rows — an unrelated mount failure must not remove the main clearing verb from every row |
| herdr not reachable | `answer` / `deny` / `jump` grey, tip "herdr not reachable". Everything else works |
| herdr up, agent `working` | `answer` greys, tip "it is working — this will wait in its inbox"; the mailbox row is still written |
| **`agent_prompt_stalled`** | the mailbox row already landed (§6.3): tip "left in its inbox, it did not wake in time" |
| pane changed between echo and send (§6.2 step 5) | abort, tip "the pane changed, open it". Never sends |
| D06 says no budget, `spend` verb pressed | refuses with the remaining figure: "0 of 420 k left today" |
| registry db missing | decision rows absent from the list, one footer line "decisions unavailable"; everything else works |
| D07 wrapper absent or ERP writes off | `comment-hd` hidden, footer "ERP writes are off" |
| `dots-act` missing from PATH | every gated verb greys with "actions binary missing". The CC still reads and shows everything |
| `ddcutil`/`tailscale` absent | rows hidden silently, counted in the panel footer (§9) |
| a verb's binary exits non-zero | one status line with the binary's own stderr first line, ≤ 120 chars. No silent failure, no toast storm |

---

## 14. Tests, locally, no CI

### 14.0 PR-1a step one is the grep, not the citation list

```
grep -rn "read-only for now" Q/
```

11 sites today, not the 3 the first draft named:

| File:line | Shape |
|---|---|
| `modules/cc/parts/Btn.qml:20` | tip |
| `modules/cc/parts/CcState.qml:349` | message arm |
| `modules/barpop/Btn.qml:5,14` | comment + tip default |
| `modules/barpop/SalahPanel.qml:65` | **rendered caption** |
| `modules/moments/MButton.qml:18` | tip default |
| `modules/moments/CaptureCard.qml:126` | **rendered card body text** |
| `modules/sidebar/parts/SideButton.qml:8` | comment |
| `modules/sidebar/parts/SideFooter.qml:14` | `readOnly` constant |
| `modules/system/js/Menus.js:15` | `READ_ONLY` constant |
| `modules/windows/js/Scratch.js:15,17,18` | comment + **two action tips** |
| `modules/cc/tst/check.py:215` | **asserts `tip == "read-only for now"`** |
| `modules/sidebar/tst/check.py:64` | **asserts the same on 4 buttons** |
| `modules/system/tst/tst_menus.qml:132` | **asserts `shot.act.why == "read-only for now"`** |

The last four are **positive assertions** — the lint rule cannot pass until they are rewritten.
Lint rule 3 is therefore **scoped per directory** and widened as each PR lands; the final
widening to all of `Q/` is named in PR-11.

### 14.1 Assertions that must be rewritten, not deleted

| Old | New |
|---|---|
| `cc-ui.sh:300-301` + `check.py:518-522` `scene act-stub` / `check_argv_stub` | `scene act-verbs` + `check_argv_verbs`: the exec list equals the merged verb table rendered against the fixture item, **argv-exact, in order, nothing extra** |
| `check.py:215` ("Send is a disabled stub with the read-only tooltip") | Send is **not rendered** until PR-6; then it renders with `reply-slack` argv |
| `sidebar/tst/check.py:64` (4 buttons disabled + read-only tip) | `Reply`/`Agent` carry verbs; `Queue`/`Snooze` are D01's |
| `system/tst/tst_menus.qml:132` (`why == "read-only for now"`) | `why` is the verb's `off` reason, and the row is **not visible** |
| `scene keys-stub` (`cc-ui.sh:243`) | `scene keys-verbs`: `a` on an agent row produces exactly the `answer` argv; `n` produces `deny` |
| **`barpop-ui.sh:263-265`** — positively asserts `openCal`, `addEvent`, `stripBtn` **visible** | they are **not visible** until D03 ships `calendar.json` + its verb rows. Rewrite in PR-1a |
| `windows/tst/tst_windows.qml:187-189` (`actions[0].stub == true`) | `capture-task` / `shot-to-agent` carry verbs with `off` until PR-2/PR-9 |
| — | `scene act-hidden`: an agent row whose `status != blocked` renders **no** Deny button, and **one** panel footer line |
| — | `scene act-hidden-mixed`: a mixed list under an **unmounted** store — `ack` hidden on `inbox:*` rows, **live** on agent/problem rows |
| — | `check_verb_table` (pure, no scene) — §14.2 |

### 14.2 `check_verb_table` — the gate that keeps this honest

Pure, no scene. Fails when **any** of these is false:

1. every id in the **merged** table has a unique key **within its kind**;
2. **no GLOBAL key shadows any per-kind or per-page key** (loads `Keys.js` `ACTIONS`,
   `ACTIONS_COMMON` and `PAGE_ACTIONS` and asserts disjointness);
3. every icon is listed in `CcIcons.qml`;
4. every `gate` is in `{none,local,agent,human,spend}`;
5. every `argv[0]` is present in the stub loop;
6. **no verb has both an empty `argv` and an empty `off`** (§2.1);
7. the QML-visible table and the `dots-act` table are **byte-identical on `id`, `gate`,
   `argv[0]`** (§2.1);
8. no `Btn` in `Q/` lacks a `verb` property;
9. `DOTS_SEND_HOLD_S`'s **default is 3** (asserted here, so `send-gate.sh` may override it).

> Add a verb whose binary is not stubbed, or shadow a key, or ship an empty-argv button, and
> the suite fails.

### 14.3 The stub loop at `cc-ui.sh:116`

```
for c in dots-overview dots-jump xdg-open hyprctl \
         dots-act dots-send dots-inbox dots-erp timetrack \
         wl-copy grim slurp qrencode nmcli herdr; do
```

### 14.4 New suites, and their lane

`tests/all.sh:73-78` already isolates wall-clock suites one-at-a-time. A daemon-on-a-socket
suite belongs there, not in the parallel pool.

| Suite | Lane | Asserts |
|---|---|---|
| `tests/send-gate.sh` (new; satisfies `plan.md:27`) | **the `ui`/serial lane** (daemon + socket), with `DOTS_SEND_HOLD_S=0.2` so it runs in seconds | fake Slack endpoint. (1) no grant → refused + `event(refused)`; (2) grant for channel A, post to channel B → refused; (3) same grant twice → second refused; (4) past `expires_unix` → refused; (5) Undo inside the hold → nothing posted, `event(cancelled)`; (6) no `thread_ts` → refused; (7) **no press token, plain tty → refused**; (8) **two items colliding on the thread-hash prefix → `ambiguous thread`, exit non-zero**; (9) **daemon restart mid-hold → `cancelled`, nothing posted**; (10) static scan: `dots-send` has exactly one outbound host, `dots-act` has **no** network call |
| `tests/act-verbs.sh` (new) | parallel pool | `dots-act` argv surface: every verb accepted, unknown verb exits 2, `--text-file` read then unlinked **on the refusal path too**, stale `*.txt` pruned at startup, `gate: human/agent/spend` refused without press proof, `DOTS_ACT_AGENT=off` refuses the three agent verbs, **concurrent alert runs capped at 1** |
| `tests/send-deny.sh` (new) | parallel pool | `~/.claude/settings.json` lists every known send-capable tool in `deny` or `ask` (§4.6 step 6) |
| `locality.sh` (extend) | serial (as today) | `dots-send` → one host:443; `dots-act` → unix sockets + local binaries only; no timetrack import in either; **`send.conf` is not a chezmoi-managed path** |
| `lint.sh` (extend) | serial (as today) | (1) conventions `[D-10]` company/host/person/IP rule across `Q/` and `docs/`; (2) salary-shaped literal nowhere in the render; (3) **`read-only for now` nowhere in the directories migrated so far** (§14.0); (4) **no `xox[baprs]-` literal anywhere in the repo** |
| `expected-targets.txt` | — | `x` lines for `dots-act`, `dots-send` (+ its systemd user unit), and `dots-inbox items` is not a new file |

### 14.5 Spec files — and the 60-line cap itself

`docs/shell/specs/cc.md` is at **60 of 60 lines**. The first draft sharded one domain's spec
across four files and added a loop to police the cap. That is working around the constraint
instead of questioning it — so the cap is `[D-8]`.

If the cap is **raised to 120** (recommended):

| File | Content |
|---|---|
| `cc.md` | pages, nav, data inputs |
| `cc-verbs.md` | the verb table, `gate` semantics, the **one keymap table**, the hide rule, the full per-row hidden reasons |

If the cap **stays 60**: `cc-verbs.md` splits further and `cc-ui.sh` gets a loop asserting the
cap over a glob, not a hard-coded filename.

### 14.6 Fixtures stay generic

Fixture `verbs/`: items `TASK-0000-00000`, `gh:org-a/repo-a#7`, channel `C0A`, person
"a colleague", agent `impl-t00001-x`. No company, no real channel, no real address — the
`lint.sh` rule above enforces it.

### 14.7 Sequencing

1. **After PR3** (the Close sub-tab, `feat/cc-close-tab`): it touches `SUBS`, `Keys.SUBTABS`,
   `subLabels` and `tst_metrics.qml:392`. PR-1a touches `Queue.js` and every `Btn`.
   Rebase, do not race. D05's `A4` also rebases on PR3.
2. **Check `feat-untracked-promote` and `feat-alert-to-pr` before PR-2.** Both carry the
   backend (§1.4 #2, #3). D02 wires buttons to their CLIs; it re-implements neither.
3. Run `bash tests/all.sh lint cc-ui barpop-ui system-ui sidebar-ui windows-ui send-gate
   act-verbs send-deny` locally. Never wait on CI — there is none.
4. Watch out: `cc-ui.sh:39-40` exits 0 with no quickshell. A green run on a headless box
   proves nothing. The user runs it on this machine.

---

## 15. PR breakdown

### 15.1 One cheap measurement gates the back half

PRs 5, 6, 7, 9 and 10 cost **~740 k tokens and 135 human minutes** to send Slack, deny
permission prompts, send screenshots and post HD comments. Nothing in the old plan proposed
finding out whether the user does any of that often enough to justify it — ironic in a program
with a whole domain for token projections.

> **PR-3 ships a local counter** (no Claude tokens, no egress): each time the user opens an
> inbox or agent row and then leaves the CC to answer elsewhere, increment. After two weeks:
> **fewer than ~3/week ⇒ do not build the send gate.** This is the gating line on `[D-1]`.

This condition is its **own visible row** in `DECISIONS.md` (`[P3-1b]`), not a clause inside
the never-send decision: the user asked for working Slack replies in plain words, so the counter
*informs* the call and the user *makes* it. Three outcomes are written down there: build, build
anyway below the threshold, or drop PR-5/6 and keep drafts.

### 15.2 The PRs

| # | PR | Scope | Depends on |
|---|---|---|---|
| **1a** | **Verb registry + one Btn + spec split + the first 9 live controls** | `verbs.json` + `common/Verbs.js`; collapse 4 button components; all 6 stub surfaces (§3.1); `Queue.js` `effect`→`verb`; hide-not-grey; **the four `built:false` Scratch tabs removed (§16.1)**; the keymap table + 3 rebinds; `dots.cc select`; a **minimal `dots-act`** (verb validation + `copy`, `tray`, `wallpaper`); the §14.0 grep and all 11 sites; rewrite `cc-ui`, `barpop-ui`, `sidebar-ui`, `windows-ui`, `system-ui` assertions; `tst_verbs.qml` + `check_verb_table`. **Live on merge: `copy-item`+`y`, `copy-link`, `open`, `jump`, `undo`, `tray-pin`, `tray-hide`, `edit-iqamah`, `pick-wallpaper`** | PR3 merged, `[D-6]`, `[D-8]` |
| **1b** | **`Menus.js` + quick settings** | the 39 `off(` sites → `Verbs.off`; silent-hide + one footer line per panel; brightness inline caption; `wifi-qr` and `wifi-join` built | 1a, `[D-5]` |
| 2 | **`dots-act` proper + the local verb set** | `ack`/`snooze`/`undo`/`drop` bound to D01's CLI; `capture-task`; `make-task`/`fix-in-repo`/`fix-review` bound to the two merged worktrees; **`gate: spend` + the D06 budget check + the concurrency cap**; `dots.cc act` with the gate refusal; `tests/act-verbs.sh`; stub loop | 1a, D01 `N7`, both worktrees merged |
| 3 | **Inbox detail to the CC** | `dots-inbox items --json` mount-guarded, 16-hex thread + ambiguity refusal; `attention.py` emits item rows; Waiting/Inbox columns; `ack` closes `item.state`; **the §15.1 counter** | 2, `[D-3]` |
| 4 | **Decision rows in D01's one list** | `approvals` reader; the Decision chip; `actions[]` rendering + `1..4`/`Enter`/`w`/`o`; `fact` rows; `dots-act decide` + the `mailbox` return path; `cc-verbs.md` decision section | 2, D01 `N7`+`N8`, registry db, `[X-2]` |
| 5 | **`dots-send` gate (refuses everything)** | **first Go in the repo:** stdlib-only ⇒ `buildGoModule` with `vendorHash = null` (which is also the audit argument), `nix/pkgs/dots-send/`, `expected-targets.txt` row, **systemd user unit + socket path + restart policy + the press-token writer**; `send.db` (3 states); grant lifecycle; `event` audit; both kill switches; `tests/send-gate.sh`; `locality.sh` allow-list; the §4.6 inventory + deny list + `tests/send-deny.sh`. **No token yet** | 2, `[D-1]`, §15.1 |
| 6 | **Slack reply from the CC** | `send.conf` (hand-copied, 0600); `reply-slack`; the 3 s hold + the persistent sent row; `dots-inbox record-sent`; `draft-mail` via `ledger.write_draft`; refusal reasons in the UI | 3, 5, `[D-1]` |
| 7 | **Answer an agent + the deny ladder** | `answer` via `agent prompt` (8000 ms); `deny` via fresh read → hash → digit → read-back; `grants.json`; cooldowns; `DOTS_ACT_AGENT=off`; audit rows with both hashes | 2, D05 `factory.json`, `[D-2]`, **§17.1 + §17.2 probes passed** |
| 8 | **Salah honesty pass** | `salah-mode`, `salah-snooze` (+ `timetrack salah snooze` CLI), `Tomorrow` hidden, `SalahPanel.qml:65` caption removed | 1b, 2, `[D-5]` |
| 9 | **Screenshot-to-agent** | `grim`/`slurp`, shots dir + prune, registry target picker, mailbox payload; `Scratch.js`'s "Send to agent" goes live; **`show-sent`** (`gate: local`): `HandedCard`'s "See what was sent" reads the `mailbox` row by `msg_id` and renders it read-only — the first producer of that row is this PR | 2, 7 |
| 10 | **HD comment via D07 + the four `WorkPage` row verbs** | `comment-hd`, HD Ticket Comment only, never a Task description, HR excluded, dry-run flag; **`work-status` (`Done` / `Blocked on someone` → HD `status` inside D07's 8-value allow-list, never down from Resolved) and `make-ticket` (`Task` create from T1 after find-first, via `dots-erp`)** — restores the 4 of 5 `WorkPage` buttons §16.1 hides on day one | 2, D07 `P4` wrapper, `[D-4]` |
| 11 | **Lint widening + final sweep** | lint rule 3 widened to all of `Q/`; the panel-footer copy reviewed once; `cc-verbs.md` final | all |

`dots.cc state` and `dots.cc ask` are **not** D02 PRs. They ship in the first domain's PR that
consumes them (D06 for `state`, whichever of D04/D06/D07/D08 lands first for `ask`), so the API
is shaped by a real caller instead of redesigned once one appears.

### 15.3 Estimates

Sonnet implements. **Opus 5** reviews 5, 6, 7 and 10 — the hard-to-reverse ones. Never Opus 5.5.
Local models (`qwen3-coder:30b`) draft the spec prose, the fixture generators and the panel
footer strings; `tests/*` gates them before any of it counts.

| # | agent h | tokens k | human min |
|---|---|---|---|
| 1a | 5.5 | 210 | 25 |
| 1b | 3.5 | 130 | 20 |
| 2 | 3.0 | 110 | 15 |
| 3 | 3.5 | 130 | 20 |
| 4 | 3.0 | 110 | 20 |
| 5 | 8.0 | 300 | 40 |
| 6 | 3.5 | 140 | 30 |
| 7 | 4.0 | 160 | 35 |
| 8 | 1.5 | 50 | 10 |
| 9 | 1.5 | 60 | 10 |
| 10 | 2.0 | 80 | 20 |
| 11 | 1.0 | 35 | 10 |
| **total** | **40.0** | **1515** | **255** |

Two lines, because §15.1 may stop the plan at PR-4:

| Scope | agent h | tokens k | human min |
|---|---|---|---|
| **PRs 1a–4, 11** (every dummy in the CC answered, no outbound send) | **19.5** | **725** | **110** |
| + PRs 5–10, if the counter justifies them | 40.0 | 1515 | 255 |

Up from 35.5 h / 1390 k. What moved: PR-1 split and re-measured (`Queue.js` 392 L,
`CcState.qml` 458 L, `Menus.js` 411 L with 39 `off(` sites, `check.py` 725 L, `cc-ui.sh` 317 L,
6 button surfaces, 5 assertion-suite rewrites); `dots-send` raised 5.0 → 8.0 for the first Go
derivation, the systemd unit and the press token; the old PR-9 (IPC) deleted; calendar moved to
D03; `approve-once` deferred out.

Human minutes are review + one live watch of PRs 6 and 7, not implementation.

---

## 16. Decisions for the user

Recommended option first. Nothing is applied without approval.

| # | Decision | Options | Recommend |
|---|---|---|---|
| `[D-1]` | **Never-send change scope** (L14 D2/D4/D5) | **(a) Slack replies only; grant keyed `(channel, thread_ts)`; `dots-send` the sole sender behind a press token + peercred + focus check; a PreToolUse DENY LIST covering Slack send/schedule AND the Gmail send/reply/forward tools, after the inventory; a 3 s hold then a persistent sent row; mail stays draft + Outlook — enforced, not just stated; and PRs 5–10 do not start until the §15.1 counter shows ≥ 3 leave-the-CC answers/week** · (b) Slack but no deny list · (c) keep never-send, drafts only everywhere | (a). The deny list is the point: with one matcher and five other live send tools, "nothing is sent behind my back" was simply false |
| `[D-2]` | **How the CC answers an agent** | **(a) `prompt` for text into an idle pane; DENY ONLY for a blocked permission prompt, via a fresh read + hash + the digit key + read-back; Allow requires `jump`; `approve-once` is a separate later decision** · (b) text answers only, permission prompts stay in the terminal · (c) neither | (a). Deny is reversible and fails safe; a mis-picked Allow silently approves a destructive command. The probes in §17.1/§17.2 are hard preconditions either way |
| `[D-3]` | **Item-level inbox detail reaching the CC** (L14 D1) | **(a) `dots-inbox items --json`, mount-guarded, no body text, names mapped through private config, 16-hex thread hash, detail never in `dots.cc state`** · (b) counts only, as today · (c) a full mirror outside the store | (a). Without it the Waiting popover can never say who or which thread, and Done/Reply have nothing to act on |
| `[D-4]` | **ERP writes from the CC** (L08 D3) | **(a) HD Ticket Comments only, via D07's one wrapper, never a Task description, HR excluded, dry-run flag, ships last** · (b) comments + status changes · (c) stay read-only | (a). Matches `erp-notes-in-hd-comments` and keeps the blast radius to one doctype |
| `[D-5]` | **Salah buttons + the hidden quick-settings rows** | **(a) Salah mode real; Snooze relabelled 5 m to match the code; Tomorrow hidden until D03 computes it; gear opens `iqamah.conf`; the 8 unbuildable rows render NOTHING with one muted footer line per panel (brightness keeps an inline caption)** · (b) un-stub all four salah buttons now and fake Tomorrow from today's times · (c) leave everything greyed | (a). A button showing today's times for tomorrow is worse than no button; and 8 apology captions are the same clutter as 8 greyed buttons |
| `[D-6]` | **The interaction redesign + the day-one removal list** (memory: `design-changes-need-approval`) | **(a) approve: hide-not-grey as the global rule; `y` global copy; `u` global undo; the 3 rebinds (`d`=Done everywhere, `n`=Deny, `a`=Answer); Decisions as a CHIP in D01's list rather than a second section; "Snooze 10 m" → "Snooze 5 m"; AND the §16.1 table of every control that disappears on day one** · (b) same, but keep greyed-with-reason instead of hiding · (c) no removals until every backing domain has shipped | (a). But **PR-1a and PR-1b do not start until this is answered** — day one of this plan, buttons disappear across the CC, both popovers, the sidebar footer, Scratch and Tasks, and mass disappearance reads as regression unless it was approved |
| `[D-7]` | **`approve-once` (Allow from the CC)** | **(a) not now. Revisit after `deny` has run for a few weeks with a clean audit log** · (b) build it in PR-7 with the same ladder · (c) never | (a). Same discipline the plan already applies to approve-all: the failure mode is approving a destructive Bash you never read |
| `[D-8]` | **The 60-line spec cap** | **(a) raise it to 120, so one domain's spec is one or two files** · (b) keep 60 and shard `cc-verbs.md` further · (c) retire the cap | (a). Sharding one spec across four files plus a loop to police the cap is working around the rule, not meeting it |

### 16.1 What disappears on day one — the `[D-6]` table

Nothing in this column is removed until the user approves this table.

| Surface | Control | Why it goes | Restored by |
|---|---|---|---|
| CC Queue detail | `Allow once` | not built; Allow needs `jump` | `[D-7]`, if ever |
| CC Queue detail | `Send` (reply compose) | no send gate yet | D02 PR-6 |
| CC Queue detail | `Comment` (ticket) | no ERP wrapper yet | D02 PR-10 |
| CC Tasks (`WorkPage`) | `Done`, `Blocked on someone`, `Comment`, `Make ticket` (`WorkPage.qml:87-90,232`; `Copy link` `:91` stays, live in PR-1a) | all four are ERP writes ⇒ wait for `[D-4]` + D07 `P4` | **D02 PR-10** (`work-status`, `comment-hd`, `make-ticket`), Phase 4 — **not D03/D05**; rev 2 cited them wrongly, neither file mentions `WorkPage` |
| Salah popover | `Tomorrow` | `salah-next.json` has no `days[1]` | D03 |
| Calendar popover | `Join`, `Open calendar`, `Add event` | no `calendar.json`; **D03 owns these** | D03 `D03-7` |
| Agent popover | `Allow once` | as above | `[D-7]` |
| Sidebar footer | `Reply`, `Agent` | no send gate / no target feed | D02 PR-6, PR-7 |
| Quick settings | brightness slider | no backlight device (inline caption kept) | a DDC decision, not D02 |
| Quick settings | Tailscale tile + 4 rows | not installed | installing it |
| Quick settings | Mode Light / Follow time | dark-only theme; a design change | a light-palette decision |
| Quick settings | Bluetooth pair / codec | needs a pairing flow | not planned |
| Quick settings | Back up then shut down | needs a chained-job runner | not planned |
| Quick settings | settings gear (`QuickView.qml:38-42`, `live:false`) | no settings page exists; the system's settings are files (`habits.toml`, `work.conf`, `iqamah.conf`) | **`[P0-15]`** (master plan): (a) approved deletion in PR-1b · (b) `open-config` verb → `habits.toml` in `$EDITOR`, +0.3 h · (c) a settings page = a new domain, unestimated |
| Scratch panel | `Turn into task`, `Send to agent` | no `dots-act` yet | D02 PR-2, PR-9 |
| Scratch panel | **tabs `Terminal` · `Snippet` · `Math` · `Ask`** (`Scratch.js:6-9` `built:false`, `ScratchPanel.qml:89-90` "Not built yet.") | four mini-tools no domain designs; `Ask` duplicates the concierge | **PR-1a removes the four tab entries** (rev 3, critic gap). `Ask` → D08's `Super+Alt+N` panel is the replacement; the other three return only on their own beyond-brief proposal (D12 §8.1 template). `Note` tab stays |
| Moments `HandedCard` | **`See what was sent`** (`HandedCard.qml:87`, `usable:false`) | no producer of a sent-message row; D03-6 only instantiates the card | **hidden by D03-6 on instantiation; PR-9 adds `show-sent`** — reads the `mailbox` row (`registry.db`, conv §3) for the card's `msg_id` and renders it in the card body, read-only. The row exists once PR-9 (`shot-to-agent`) or D08 `W1` (hand-off) writes it |

---

## 17. Open and unverified

1. **Whether a Claude permission dialog's option list parses stably** from
   `agent read --source detection`. **A hard precondition on PR-7** — test on a real blocked
   pane before the PR is written. If it does not parse stably, `[D-2]` option (b) is the answer
   and PR-7 ships `answer` only.
2. **`herdr agent send-keys` key names beyond `esc` are undocumented** (`--help` shows only
   that one). Verify the digit keys on a `--session` lab server. Also a hard precondition on
   PR-7. §6.2 never sends `enter`, so only the digits matter.
3. The narrow-scope Slack token does not exist yet; `chat:write` on one workspace is the
   intended scope. The `slack:create-slack-app` skill exists but has not been run.
4. **Whether `dots-overview alert-review` invokes a model.** It is classified `gate: spend`
   defensively. If it turns out to be pure text assembly, downgrade it to `local` in PR-2 —
   never the other way round silently.
5. `tests/expected-commands.txt` has no confirmed reader (L15 §6). Do not add rows expecting
   them to be checked.
6. `feat-close-registry` and `feat-work-journal` worktrees were not examined. Check them
   before PR-4 touches the registry.
7. D01's schema v2 (`state`, `snoozedUntil`, `condition`, `actions[]`) must land before PR-2
   binds `ack`/`snooze` and before PR-4 renders decision rows. PR-1a and PR-1b do not depend on it.
8. D01 and D02 both touch `SideFooter.qml` and the Salah popover. **D02's PR-1a goes first** —
   it is the component collapse D01's buttons then bind to.
9. Hyprland's last-input timestamp (§4.2 check 3): `hyprctl activewindow -j` carries the focused
   surface, but the recency figure's exact source is unconfirmed on 0.56. If it is not
   available, check 3 degrades to focus-only and that is stated in `cc-send-gate` prose — it
   does not silently disappear.

---

## 18. Cross-domain contract changes D02 requires

D02 cannot make these alone. Each needs the owning domain's spec edited in the same program.

| # | Change | Owner | Why D02 needs it |
|---|---|---|---|
| `[X-1]` | **One name for the factory feed: `factory.json`.** `D01:172` still says `agents.json`; `D05:70-72` renamed it; conventions §6 r4 uses the old name. Also: D01's `actions[]` entries specified as `{key,label,choice,recommended}`, plus a `kind: fact` row type with no options | D01, D05, conventions | three names for one file is unbuildable; decision rows live in D01's list (§11) |
| `[X-2]` | **`approvals.kind` moves to `00-conventions.md §3.2`** as the one definition: the nine kinds in §11.1. The option-count rule stated once: **2–4, recommended first** (D04's "exactly two" becomes a minimum). Add a **`subject_kind`** column so D08's `cap_` ids have somewhere to live | conventions, D04, D07, D08 | `D04:548-566` and D02 §11.1 currently define the same answer surface differently |
| `[X-3]` | **`Verbs.js` is extensible and any domain adding a CC control adds its verb row in the same PR** (§2.1), ids namespaced | D03, D05, D06, D07 + D12 to enforce | `D05:238-251`, `D06:426,472`, `D03:624`, `D07:127` all add CC buttons today with no verb row; `gate` stops being a boundary if they bypass it |
| `[X-4]` | **`a` = Answer, `n` = Deny, `d` = Done.** Reconciles `D05:247` (`a`=answer) with `Keys.js:33` (`a`=allow, `d`=deny) and `D01` §8.4 (`d`=done). Also settle `j`: `Keys.js` has `j`=jump-to-source, `D05 §3.6` has `j k`=move rows — recommend `j k` move and `J` jump | D05, D01 | three live meanings for `d` and two for `a`/`j` today |
| `[X-5]` | **D03 owns the calendar verb rows** (`d03.cal-join`, `d03.cal-open`, `d03.cal-add`) and `calendar.json`. D02 supplies the `Btn` and the hide rule only. D02 also rewrites `barpop-ui.sh:263-265`, which asserts those stubs visible | D03 | D02 PR-2 and `D03-7` both claimed `Join` |
| `[X-6]` | **D06 exposes a remaining-budget query** `dots-spend remaining --json` that `gate: spend` verbs consult before launching, and returns the figure for the refusal message | D06 | `fix-in-repo` starts a Claude agent; without this, §2.2's `spend` gate has nothing to ask |

---

## 19. Review notes

What I did **not** take, and one place two reviewers disagreed.

| Item | Why |
|---|---|
| **Minor: "ship `select` with PR-2, defer `act` into consuming domains"** — I kept `act` in D02's PR-2 instead of deferring it. `D01:N10` ("synthetic Approve/Deny/Reply → D02 verbs") is a real, already-planned caller, and `act` is where the `gate` refusal is *tested*; deferring it would ship the gate with no enforcement test. `state` and `ask` are deferred exactly as asked, and PR-9 is deleted. |
| **Blocker: "fold PR-2 into PR-1"** vs **major: "split PR-1 into 1a/1b"** — these conflict. I did both halves: the **free wins ship inside PR-1a** (9 controls live on first merge, so the first PR is felt), and the heavy `Menus.js`/quick-settings work becomes **PR-1b**. Calendar `Join` is **not** among them, because the integration reviewer is right that D03 owns it (`[X-5]`). |
| **Blocker: "make Decisions a chip, or raise `[D-6]` one-list-vs-two"** — no decision needed: D01's schema v2 already adds `actions[]` to every item (`D01:152-161`), so the row shape **can** carry a closed option list. Adopted the chip outright; the contract detail is `[X-1]`. |
| **"`created_by` CHECK as a label"** — I went further and **dropped the constraint**, rather than keeping it with a comment. A `CHECK` that reads like enforcement in a schema is a trap for the next reader. |
| **Reviewers' totals estimate (~43–45 h)** — I landed at **40.0 h**. The difference is not optimism: PR-9 is deleted (−2 h), calendar moved to D03 (−0.5 h), and `approve-once` deferred out of PR-7. The arithmetic is shown in §15.3. |
