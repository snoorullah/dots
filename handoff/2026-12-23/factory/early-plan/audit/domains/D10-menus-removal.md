# D10 · Remove otter + the custom terminal menus, and what replaces them

> Phase A deletes. Phase B builds only what evidence says you use.
> PR1 frees 5 keys and takes otter's panel background with it. No plumbing-first.

PLAN ONLY. Nothing here is built. Builds on `domains/00-conventions.md`.
Paths relative to `/home/snoorullah/.local/share/chezmoi`.
`H` = `home/private_dot_config/hypr/hyprland.lua.tmpl` · `OT` = `home/private_dot_config/otter-launcher`
`W` = `home/private_dot_config/waybar/config.jsonc.tmpl` · `BIN` = `home/private_dot_local/private_bin`
`QS` = `home/private_dot_config/quickshell/dots`

Revised 2026-12-04 after three reviews. Every number below was re-checked against the tree.

---

## 0. The outcome (ADHD terms)

| Promise | Number you can check | Mechanism |
|---|---|---|
| Terminal menus on a keybind | **20 → 3** | the 3 are named in §9, each kept on purpose |
| Keys that stop meaning otter | **11 deleted, 4 repointed, 2 reassigned** | §5.1 lists all 17 |
| You feel it in PR1 | **5 keys + 1 login window** | `Super+Alt+Space` `Super+Alt+Tab` `Super+Shift+E` `Super+T` `Super+Shift+W`, and `H:288` stops opening tasktui at login |
| The cheatsheet is true | `tests/keybinds.sh` checks **both directions** | §5.4; today it only checks one, so 15 stale rows would pass |
| Nothing breaks mid-way | every additive rule lands **before** its repoint | §6; the old plan added window rules two PRs *after* the repoint |
| Your real name leaves the public repo in PR1 | 1 file, 1 lint rule | §1.5 — it is in the repo **today** |

What you lose on purpose: 21 otter modules, 1003 lines of fzf shell, the `dots.otter`
window class, 4 nix references, and the second launcher grammar.

What the old draft promised and this one does not: "nothing else opens a list." Seven list
openers survive (§9). The promise is now a count, not a slogan.

---

## 1. Final inventory — every menu, its bind, its replacement

### 1.1 otter modules (`OT/config.toml.tmpl`, scripts in `OT/scripts/`)

**Replacement exists today** — these go in Phase A, PR1:

| Prefix | Bind | Replacement that is already live | Verified |
|---|---|---|---|
| `app` | `Super+Alt+Space` `H:300` | QS `Apps` provider | `providers/Apps.qml` |
| `win` | `Super+Alt+Tab` `H:302` | QS `w:` Windows + `Alt+Tab` winswitch | `providers/Windows.qml` |
| `fb` | — | QS `f:` Files | `providers/Files.qml` |
| `cl` | — | QS `c:` Clipboard (`Super+C` `H:305`) | `providers/Clipboard.qml` |
| `pw` | `Super+Shift+E` `H:327` | QS session menu `Super+Alt+E` `H:431` | `IpcHandler target: "dots.session"` |
| `wp` | `Super+Shift+W` `H:307` | QS wallpaper card `Super+Alt+W` `H:432` | `IpcHandler target: "dots.wallpaper"` |
| `tm` | `Super+T` `H:321` | `w:` already lists **herdr panes** | `dots-launch-windows` |
| `c` | — | retired, not replaced (§2.2) | `ctx` spawns tmux; herdr is the mux |
| `sh` | — | folded into the `>` ad-hoc row (PR5) | — |

> The wallpaper **card** is live; only its palette is buggy (D11). So `Super+Shift+W` is a
> Phase A delete, not a Phase B one. The fzf picker file survives for `--restore` (§1.6).

**Replacement must be built** — Phase B, and only where §1.4 found evidence:

| Prefix | Bind | What it does | Decision | Why |
|---|---|---|---|---|
| `pj` | `Super+P` `H:319`, `W:20` | `~/work` projects | **build `p:`** | 79 dirs under `~/work`, 13 herdr workspaces already labelled per project |
| `zt` | `Super+,` `H:324`, herdr `prefix+b` | Zen tabs (brotab) | **build `z:` group 1** | `brotab` installed, `places.sqlite` written 20 min ago |
| `bm` | `Super+Shift+O` `H:322` | Zen bookmarks | **build `z:` group 2** | same file |
| `ob` | `Super+N` `H:323` | Obsidian hub | **build `o:`** | 289 `*.md` under `~/powerhouse` |
| `md` | `Super+M` `H:325` | playerctl | **build `m:`** | `playerctl` installed, `services/Mpris.qml` live |
| `ym` | `Super+Shift+M` `H:326` | YouTube Music | **drop entirely** | `ytm` is **not installed** on this box |
| `run` | `Super+Shift+S` `H:303` | any `$PATH` command | `>` gains an ad-hoc row (§3.4) | argv-only rule |
| `git` | `Super+G` `H:320` | git identity | **do not build** `g:` | §1.4 |
| `sys` | `Super+Ctrl+S` `H:317` | systemd units | **do not build** `u:` | §1.4 |
| `ws` | `Super+/` `H:318` | DuckDuckGo | **do not build** `?` | §1.4; the key goes to the cheatsheet |
| `tw` | — | taskwarrior TUI | Control Centre → Time | `dots.tasktui` TUI stays; only the `H:288` autostart goes |
| `bt` | — | bluetuith | D02 quick settings (pairing) | D02 must ship pairing first |
| main panel | `Super+D` `H:342` | otter itself | launcher now, D08 concierge later | §5.2 |

### 1.2 fzf pickers that are not otter but are menus

| Thing | Bind | Verdict | Owner |
|---|---|---|---|
| `keybind-help.sh` (fzf cheatsheet) | `Super+Shift+/` `H:328` | **replaced** — `ROWS` → TSV, QS card on `Super+/` | this domain, §4.5, `[D10-4]` |
| `adhd-salah-pick.sh` (4-item fzf) | `Super+Shift+;` `H:341` | **replaced** — QS card | this domain, §4.3 |
| `adhd-capture.sh` (one-line prompt) | `Super+Shift+A` `H:332` | kept until D08 confirms the sink | §4.4 |
| `timetrack-away-pick` (fzf) | `Super+Esc` fallback `H:363` | **kept as the fallback**, restyled off `OT/` | §4.1 |
| `login.py:62` `_fzf()` | login flow | QS card first, `dots-pick` second | §4.2 |
| `adhd-block-pick.sh` (fzf over tasks) | `Super+A` `H:331` | **kept on fzf** — D03 says so | `[D10-6]`, §1.3 |
| `~/.local/bin/wallpaper` (fzf + chafa) | `Super+Shift+W` `H:307` | **bind deleted PR1**; file kept for `--restore` | §1.6 |

### 1.3 `Super+A` has no owner — reconciled

`D03-day-week-plan.md:172` states the `Super+A` picker "**keeps its fzf UI**, calls
`timetrack plan block start --ref <id>`". The old D10 draft reassigned the same key to a QS
`dots.plan pick` that no domain builds, and listed `adhd-block-pick.sh` under "Goes" while no
PR deleted it. Both documents cannot be right.

**Resolution, as `[D10-6]`:** D10 defers to D03. `Super+A` keeps its fzf UI and its cheatsheet
row is left alone. D10's only change is in PR1: move the script off `_otter-fzf.sh` onto the
inlined styling, so it survives the `OT/` delete. It leaves the §2.1 "Goes" column.

### 1.4 Evidence for the six proposed providers — and why three are cut

The second review asked for a ten-minute usage count from zsh history. **That source does not
exist**: `~/.zsh_history` is 9 lines, 297 bytes, last written 2026-10-15 — the home wipe
(memory `home-wipe-2026-10-15`). No atuin, no bash or fish history, and otter keeps no use log.

So the evidence is *data presence plus tool presence*, checked 2026-12-04:

| Prefix | Evidence found | Verdict |
|---|---|---|
| `p:` Projects | `~/work` = **79 dirs**; `herdr workspace list` = 13 workspaces, 7 already labelled per repo; `W:20` is a live waybar click | **build** |
| `z:` Zen | `brotab` present; `places.sqlite` **10 MB** with a **2.6 MB `-wal`** modified 20 min before this check | **build** |
| `o:` Obsidian | `obsidian` present; **289** `*.md` under `~/powerhouse`, with `backlog/`, `know/`, `work/` | **build** |
| `m:` Media | `playerctl` present; `services/Mpris.qml` is the live driver | **build** |
| `?` Web | no data to read; one row per engine; the browser address bar is the same keystroke count | **cut** |
| `g:` Git | 3 profiles in the conf, no usage signal, and `git config --global user.email <x>` in any pane is the same work | **cut** |
| `u:` Units | no usage signal, and it is the only proposed provider with a destructive verb (§3.6) | **cut** |

**The rule for the three cut** (same rule `[D10-2]` applies to `Super+Shift+A`): the key is
deleted now; the provider is built only if you ask for it within two weeks. Each is ~2 agent
hours. Cutting them unspends **~6.5 agent hours and ~175k tokens**, and dissolves three
findings outright — the `u:` destructive-verb pair and the `g:` banned-email writer.

> `[D10-7]`: approve the three cuts. Recommendation: **yes**. Reversible, one PR each.

### 1.5 Constraint 1 is violated today — PR1 fixes it

`OT/git-profiles.conf:4-6` contains your real name and two company email addresses
(`…@work.example`, `…@work-orgtech.com`), and it is a **rendered target**
(`tests/expected-targets.txt:12`). The company grep in `tests/lint.sh:13-17` only walks three
`pi-fleet` files, so nothing catches it. The old draft left the file in the repo until PR8 and
said the lint list "gains nothing".

PR1, same commit:

1. Delete `OT/git-profiles.conf` and `expected-targets.txt:12`.
2. Create `~/.config/dots-git/profiles.conf` by hand (never rendered, no `expected-targets` row).
3. New `tests/lint.sh` rule, modelled on the existing `pi-fleet` loop at `:13-17`:
   - every **rendered target** and every **repo source under `home/`** is matched against the
     existing pattern `work-org|work-org|product-a|product-b|product-c|VPS-B` — not just three files;
   - any path named `*git-profiles*` or `dots-git/profiles.conf` in the render fails.

> `[D10-8]`: the two addresses are in **git history**. Scrubbing history rewrites every commit
> hash and breaks every clone. Recommendation: **do not scrub**; the repo's own `docs/install.md`
> already treats hand-copied files as the boundary, and the addresses are work addresses on a
> public profile. Your call, and it must be your call — never silent.

### 1.6 Four references the delete would break

| # | Reference | Why it matters | Fix lands in |
|---|---|---|---|
| 1 | `ghostty/popup.tmpl:10` → `OT/images/otter-bg.png` | **every** popup terminal (yazi, keyhelp, wallpaper, capture, salahpick, clipse) reads this image. Note `expected-targets.txt:13` lists only `images/otter.png` — `otter-bg.png` and `otter-full.png` were **never** listed, so `placement.sh` would not have caught it | PR1 |
| 2 | `W:18`, `W:20`, `W:21` open `--class=dots.otter` | removing the class rule leaves three unsized floating terminals. `W:18` → `adhd-focus.sh status` and `W:21` → `k9s` are a status page and a TUI; only **`W:20` → `otter-launcher pj` is a menu** and it is the only one that regresses (§5.6) | PR7 additive, PR9 delete |
| 3 | `tests/expected-commands.txt:11` lists `otter-launcher` | one line. (`tests/lint.sh:54`, `docs/shell/specs/launcher.md:3,55`, `swaync/style.css.tmpl:299,348`, `create_dot_taskrc:71`, `codepoints.tsv:2` are comment-only) | PR8 |
| 4 | `~/.local/bin/wallpaper --restore` at **`H:265`**, run at every login | the third review called this bin "unreferenced" and asked for its delete. **It is referenced.** Deleting it means no wallpaper at login. The fzf picker inside it is D11's to replace; the `--restore` path stays | — (reject, §12) |

### 1.7 Two dangling IPC targets found while checking this — `[D10-4]` gets cheaper

`modules/logomenu/js/Menu.js` already advertises the **post-removal** key map:

| `Menu.js` | Label | Calls | Handler exists? |
|---|---|---|---|
| `:22` | Cheatsheet, combo `Super+/` | `dots.keys toggle` | **no** |
| `:21` | Notes, combo `Super+N` | `dots.notes toggle` | **no** |

`ipc/Ipc.qml` declares 20 `IpcHandler` targets; `dots.keys` and `dots.notes` are not among
them. Both logomenu buttons are **silently broken today**. That means:

- `Super+/` is meant to be the cheatsheet (your own menu says so), not DuckDuckGo. Cutting
  `?` frees exactly the right key, and `[D10-4]` fixes a live bug instead of adding a surface.
- `Super+N` is meant to be notes; `o:` Obsidian **is** notes, so repointing `Menu.js:21` at
  `dots.launcher toggle o:` fixes the second button with the same line.
- A deterministic rule can catch this class of bug for good — §8, `R-ipc`.

---

## 2. Scope: what counts as "a menu"

### 2.1 Three categories, one rule

> A **menu** is a list you pick from to reach somewhere else. A **TUI** is where the work happens.
> Menus go. TUIs stay. Status pages stay.

| Goes | Stays (TUI / document / status) |
|---|---|
| 21 otter modules + `dots.otter` | `dots.yazi` (yazi, `Super+Shift+F`) — a file manager |
| `adhd-salah-pick.sh` fzf UI | `dots.tasktui` (`tw-tui`, `Super+Shift+Return`) — the task TUI |
| `keybind-help.sh` fzf UI (`ROWS` becomes shared data) | `dots.mail` (`aerc`, `Super+Alt+M`) — a mail client |
| `~/.local/bin/wallpaper`'s **bind** (file kept, §1.6) | `dots.ops` (`dots-ops status`) — a status page, no choices |
| `otter-launcher zt` in herdr `prefix+b` | `dots.bluetuith` — until D02 ships pairing |
| `dots.clipse` + `dots.wallpaper` size rules | `dots.block` — the enforcement panel, untouchable |
| — | `adhd-block-pick.sh` — **D03 keeps its fzf** (§1.3) |
| — | `adhd-capture.sh` — until D08 confirms the sink (§4.4) |
| — | `timetrack-away-pick` — the Quickshell-down path, restyled |

### 2.2 Per-item reasoning for the contested ones

1. **`ctx` (`c`) — retired, not replaced.** `BIN/executable_ctx:36-41` spawns **tmux**; the live
   mux is herdr. The replacement is `p:`, which opens a herdr workspace + tab under the
   `00-conventions.md §2.2` label grammar. `W:23` `custom/ctx` keeps cycling the label.
2. **`tm` — nothing to build.** `w:` already lists herdr panes. The key just goes.
3. **`bt` — keep the TUI, drop the otter entry.** Pairing needs a UI D02 owns.
4. **`tw` — keep the TUI, drop the login autostart.** `H:288` opens tasktui on `special:tasks`
   at every login; the Control Centre Time page is the daily driver (PR3 of the close-tab work
   is adding to it). Folded into `[D10-1]`.
5. **`keybind-help.sh` — it is the test's data source** (`tests/keybinds.sh:11-13`). That is
   exactly why the rows move to a TSV both readers share. Decided, not deferred: §4.5.
6. **`pass-menu.sh` / `ssh-menu.sh` — stay terminal on purpose.** They read `pass` and talk to
   `ssh-agent`. A passphrase prompt in Quickshell is a surface that must never log, cache or
   screenshot, and the QML tree is barred from `Process` in most modules (`cc-ui.sh:93`).

---

## 3. The design — launcher providers

### 3.1 No new mechanism, and the checklist was wrong in two places

`docs/shell/specs/launcher-contract.md` + `launcher-modes.md`. One provider = one QML file
(presentation only) + one Python helper (all logic, JSON on stdout).

Corrected wiring checklist — **three** `Launcher.qml` edits, not one:

```
QS/modules/launcher/providers/<Name>.qml      Provider subclass, ~45 lines
BIN/executable_dots-launch-<mode>             argv: query <text> | act <verb> <arg>
QS/modules/launcher/providers/qmldir          one line
QS/modules/launcher/Launcher.qml:29           All { sources: [...] }   <-- WAS MISSING
QS/modules/launcher/Launcher.qml:30-42        the instance
QS/modules/launcher/Launcher.qml:44           the `providers:` array (chip order)
docs/shell/specs/launcher-modes.md §1         one table row
tests/*                                       see §8 -- made data-driven in PR3
QS/.../providers/tst/test_helpers.py          cases added here, NOT a new test_<m>.py
QS/.../providers/tst/mkcases.py               MODES list + one fixture builder
```

Two corrections to the old draft:

- **`All { sources: [...] }` at `Launcher.qml:29` was omitted.** A provider with `inAll: true`
  that is not in `sources` contributes nothing to All. `p:` `o:` `z:` would have silently
  never appeared there.
- **There is no `test_<mode>.py` per mode.** The tree has one shared `test_helpers.py`
  (699 lines) plus `mkcases.py` (272). New cases land in those two files.

Helper output, unchanged (`Provider.qml:21-23`):

```json
{"rows": [{"key":"p-repo-a","title":"repo-a","sub":"go · ~/work/repo-a",
           "icon":"folder","score":0.8,"group":"Projects",
           "chips":[{"t":"git","tone":"muted"}],
           "preview":{"head":"repo-a","body":"last commit 2d ago"},
           "actions":[{"label":"Open pane","primary":true,"verb":"open","arg":"repo-a"},
                      {"label":"Editor","verb":"edit","arg":"repo-a"}]}],
 "hint": "Nothing under ~/work yet"}
```

`act` returns `{"close": true, "toast": "Opened repo-a"}`. No new row fields.

### 3.2 The four new providers

| Prefix | Provider | Helper | Data source (read) | `act` verbs → argv |
|---|---|---|---|---|
| `p:` | `Projects` | `dots-launch-projects` | dirs under `$DOTS_PROJECTS_DIR` (default `~/work`, 79 today); marker files for the kind (`go.mod`, `Cargo.toml`, `package.json`, `pyproject.toml`, `pom.xml`, `Gemfile`, `.git`) — detection ported from `OT/scripts/otter-projects.sh:22-30` | `open` → the herdr sequence in §3.3 · `edit` → `["code",<dir>]` · `files` → `["xdg-open",<dir>]` |
| `o:` | `Obsidian` | `dots-launch-obsidian` | `$POWERHOUSE` (default `~/powerhouse`): `*.md` titles + `backlog/`, daily-note path | `open` → `["xdg-open","obsidian://open?vault=…&file=…"]` · `daily` · `new` |
| `z:` | `Zen` | `dots-launch-zen` | group **Tabs**: `bt list` (brotab) · group **Bookmarks**: Zen `places.sqlite` via the WAL-safe path in §3.5, `type=1` rows — query ported from `otter-bookmarks.sh` | `switch` → `["bt","activate",<id>]` · `close` → `["bt","close",<id>]` · `copy` → `["wl-copy",<url>]` · `open` → `["xdg-open",<url>]` |
| `m:` | `Media` | **none** — reads `services/Mpris.qml` | the live Mpris service (not `modules/media`, which is only `CoverArt.qml` + `MediaPopout.qml`) | `playerctl` verbs via `Provider.run` |

`ytm` is **not installed**, so the second media group is dropped from the design entirely
rather than shipped empty.

Because `m:` has no helper it belongs with the other five helperless providers in
`tests/launcher-ui.sh` (`All Apps Commands Math Clipboard`), **not** in
`tests/launcher-modes.sh`'s `MODES`. The third review placed it in `MODES`; that is where the
helper-backed modes live. Corrected in §8.

### 3.3 `p:`'s `open` — the real herdr sequence

`herdr tab create --workspace <WORKSPACE_ID>` takes an **opaque id**: `herdr workspace list`
returns `wK`, `w1`, `w1A`, `w11`. It is not a slug, and there is no implicit create —
`herdr workspace create` is a separate verb. The old draft passed a slug. Required sequence:

```
1. herdr workspace list                       -> JSON, match `label` against 00-conventions §2.2
2. absent?  herdr workspace create --label <label>
3. herdr tab create --workspace <workspace_id> --cwd <dir> --label <label> --focus
4. read the pane id from that call's response
```

Tests: a fixture of a real `workspace list` payload (ids `wK`, `w1A`, labels with trailing
`U+2800`, `worktree` blocks) plus a `test_helpers.py` case asserting the helper **never passes
a label where an id is expected**.

Step 4 is unverified — creating a tab is forbidden during planning. The helper must therefore
handle both: use the pane id from the create response if present, else `herdr tab get <tab_id>`
and take its active pane. **A pane id never comes from state, config or argv** (§3.4).

### 3.4 `run` and `sh`: the ad-hoc row, one reused pane

The rule is `launcher-modes.md §4.1`: **argv only, no shell string anywhere.** The launcher
never builds a command; it hands your text to a shell you can see:

```
>  kubectl get pods -A            ← typed, matches no saved command
   ┌─ Run in the run pane: kubectl get pods -A      [Enter]
   └─ Save as a command                             [Ctrl+S]
```

Two fixes to the old draft:

**One pane, not one per invocation.** The old `adhoc` verb called `herdr tab create --label run`
every time; ten throwaway commands left ten identical `run` tabs and `w:` listed them all. The
verb is now a **singleton lookup**:

```
adhoc "<text>"
 ├─ herdr tab list            -> a tab labelled `run` in the current workspace?
 │    yes -> reuse its pane id
 │    no  -> herdr tab create --label run --focus, read the pane id from the response
 └─ herdr pane send-text <pane_id> "<text>"      # typed, NOT submitted
```

**The pane id comes from one place only.** `act` uses only the id resolved in this same call
and aborts with a toast if it is absent. It must never read a pane id from state, config or
argv — otherwise typed text lands at a live shell prompt. `herdr pane send-text` sends text
only; `herdr pane run` is the one that adds Enter and **is never used here**.

Assertions in `tests/launcher-ui.sh`: `send-text` only ever appears paired with a `tab list`
or `tab create` in the same argv log, and the `adhoc` verb emits a lookup **before** a create.

`[D10-3]`: auto-submit or not. Recommend **not** — the look-before-it-runs beat is the point.

### 3.5 Zen `places.sqlite` — the WAL problem, measured

The old draft said both "read-only copy" and `file:…?immutable=1`. Those contradict:
`immutable=1` is defined only for a file that cannot change, and a bare copy without `-wal`
and `-shm` loses every write still in the log. On this box, right now:

```
places.sqlite       10 MB
places.sqlite-wal  2.6 MB   modified 20 minutes before this check
```

2.6 MB of pending writes. A bare copy reads stale data, and `immutable=1` on a live profile is
undefined behaviour, so §9's old "a running browser never blocks it" was wrong.

Chosen path — one line, no copy of the main db:

```
sqlite3 "file:<profile>/places.sqlite?mode=ro" "VACUUM INTO '<scratch>/places.ro.sqlite'"
```

`VACUUM INTO` takes a read transaction, so it sees the WAL and emits a consistent snapshot.

| Rule | Detail |
|---|---|
| Where | a `0700` dir under `$XDG_RUNTIME_DIR` |
| Lifetime | `unlink` the file **immediately after opening the fd**, not on a trap |
| Retention | process lifetime only. Stated here so it is testable |
| Fixture | a profile with a **non-empty WAL**; the test fails the bare-copy path |

### 3.6 Properties, chips and the All list

| Provider | `inAll` | `allLimit` | `sensitive` | chip |
|---|---|---|---|---|
| `p:` Projects | yes | 2 | no | yes |
| `o:` Obsidian | yes | 2 | **yes** (note titles) | yes |
| `z:` Zen | yes | 2 | **yes** (tab titles, URLs) | yes |
| `m:` Media | no | — | no | yes |

Provider count: **13 today → 17**. (The old draft said 19 and then 20; the tree has All, Apps,
Clipboard, Commands, Dictionary, Emoji, Files, Fonts, Hosts, Kube, Math, Snippets, Windows.)

`Provider.qml` still gains the additive `property bool chip: true` — three lines — because 16
chips may overflow the row. Nothing sets it false yet; §10 item 2 keeps the measurement open.

**`u:` and `g:` are not built** (§1.4). Had they been, both would have needed guards that no
longer have to exist:

- `u:` would have offered `start`/`stop`/`restart` on one Enter over an unfiltered unit list,
  with no confirm. Stopping quickshell, the timetrack daemon or the herdr server mid-write is
  data loss, and fast keystrokes on a fuzzy-matched row is the ADHD failure mode exactly.
- `g:` would have written `user.name`/`user.email` globally in one `act`, able to silently
  restore the banned address (memory `personal-email-purged`).

If you ask for either later, these are the conditions of the build, written down now:

| Provider | Non-negotiable |
|---|---|
| `u:` | `logs` is the only `primary: true` action (a herdr pane running `journalctl -f`); `copy unit name` second. Writes need a **second keystroke** on a confirm row. A deny-list — timetrack, herdr, quickshell, pipewire — renders display-only with the reason shown. Each row carries `scope` (`user`\|`system`); argv is built from it, and system rows are read-only (`journalctl -u`) unless you approve a polkit path |
| `g:` | any email matching `product-c` renders as a **disabled row with the reason**, never actionable; a `test_helpers.py` case over a fixture containing a banned address asserts **zero** `git` argv is emitted |
| both | `tests/launcher-ui.sh` asserts **no provider emits a mutating argv as a `primary: true` action** — this rule lands in PR5 regardless, so it is in place before any such provider could exist |

### 3.7 Where state lives

| State | Path | Writer |
|---|---|---|
| saved commands | `~/.config/dots-launcher/commands.json` | existing, unchanged |
| command uses (ranking) | `~/.local/state/dots-launcher/recents.json` | existing |
| git identities | `~/.config/dots-git/profiles.conf` | **hand-copied** (real names, §1.5) |
| projects dir | `$DOTS_PROJECTS_DIR`, else `~/work` | env / `~/.config/dots-work/work.conf` |
| Zen places | `VACUUM INTO` snapshot, unlinked on open (§3.5) | helper, per query |
| cheatsheet rows | `docs/shell/keybinds.tsv` | **committed data**, read by the test and the card (§4.5) |

No new daemon. No new database. Helpers are one-shot processes of **150–350 lines** — the old
draft claimed "under 150"; the existing comparables are `dots-launch-hosts` 331,
`dots-launch-kube` 354, `dots-launch-windows` 382, `dots-launch-snippets` 366.

---

## 4. The terminal pickers that are not launcher modes

### 4.1 `_otter-fzf.sh` must die; `dots-pick` is fzf-only

`_otter-fzf.sh` has exactly **two** consumers outside `OT/` (verified 2026-12-04):
`BIN/executable_timetrack-away-pick:10` and `nix/pkgs/timetrack/timetrack/login.py:62`.
Plus `adhd-block-pick.sh`, which §1.3 keeps. All three are the Quickshell-down path.

New file, `BIN/executable_dots-pick` (~30 lines, bash):

```
dots-pick --title "<t>" --item "key<TAB>label" --item ...   -> prints the key, or exits 1
  fzf present -> fzf, styling inlined here (no sourcing, no otter path)
  fzf absent  -> one line on stderr, exit 1. No numbered prompt.
```

**The numbered-`read` fallback is dropped.** The old draft added a codepath plus two test
cases for a scenario needing fzf missing *and* Quickshell down at once. Checked: `fzf` is in
`tests/expected-commands.txt:14` (asserted present) and is nix-managed in a flake you control,
and `tests/lint.sh:78-87` (R-escape) asserts escape routes on `timetrack-panel` — it does
**not** demand a dependency-free escape for the login record. `login.py`'s third branch
(§4.2) already handles "no answer, nothing defaulted", which is the correct outcome. This
drops ~20 lines and removes the "a bare `read` stalls forever on a login path" hazard rather
than bounding it with `read -t`.

### 4.2 `login.py` — QS card first, `dots-pick` second

`login.py:341` asks "late login — why?" through `_fzf(REASONS, …)`. New order:

```
on_login()
 ├─ qs -c dots ipc call dots.ask open '{"id":"login-late","rows":[…]}'
 │     answered -> written through the same code path as today
 ├─ qs absent / ipc fails (exit != 0 within 1.5 s)
 │     -> timetrack-panel <id> "late login" -- dots-pick --title "late login — why?" --item …
 └─ panel refused (no deadman, PANIC file)  ->  no answer, exit 2, nothing defaulted
```

The third branch is not new (`timetrack-panel:6-9`). **Nothing here touches `locality.sh`**:
the QS call is a local unix IPC, `dots-pick` opens no socket, and no timetrack row leaves the
machine (Constraint 2).

**`dots.ask` is owned by D10**, not deferred. §1.7 found `dots.keys` and `dots.notes` dangling
because nobody owned them; `dots.ask` was heading the same way — a grep of `domains/*.md` finds
it only in this file. D10 ships `QS/modules/ask/AskCard.qml` + the `dots.ask` `IpcHandler` in
PR6 as a generic question card, and D01/D08 reuse it. If PR6 slips, the QS branch is simply
absent and `dots-pick` is the only path — which is why PR1 stands alone.

### 4.3 `adhd-salah-pick.sh` → a QS card, owned here

Four-item picker (`jamaah / alone / qaza / missed`); the target prayer is computed in bash from
`~/.config/adhd/prayer-times.conf`. Split it:

| Part | After |
|---|---|
| target-prayer logic + log append (`:10-37`) | stays, exposed as `--target` (prints the prayer) and `--log <prayer> <status>` |
| the fzf UI | gone. `QS/modules/salah/SalahPicker.qml` (the `AwayPicker.qml` shape) |
| `Super+Shift+;` | `qs -c dots ipc call dots.salah pick`, with the §4.6 wrapped fallback |
| `dots.salahpick` class + `H:170` size rule | deleted in PR9 |

**`dots.salah` is owned by D10.** There is no "salah/timeblock domain" — a grep finds
`dots.salah` only in this file. Owning it here is what makes PR6's 4.0 h / 100k real rather
than a budget for someone else's surface. D01 and D03 reuse the card.

### 4.4 `adhd-capture.sh` is a duplicate with a different sink

`Super+Shift+A` (terminal, appends to `$POWERHOUSE/backlog/backlog.md`, understands `!`, `t:`,
`#tags`) vs `Super+Alt+N` `H:419` (QS card, `dots.capture`, runs `task add +capture`). Two
keys, two backlogs.

Recommendation, folded into `[D10-1]`: eventually delete `Super+Shift+A`; the QS card's helper
gains the `!` / `t:` / `#tags` grammar **and** the vault append, so one key writes both sinks.
The grammar belongs to D08. **Until D08 confirms the sink the bind stays** — it is one line,
and a lost idea is the one failure mode this key exists to prevent.

### 4.5 `[D10-4]` decided: the cheatsheet becomes shared data

The old draft deferred this, which made the headline false: `Super+Shift+/` would still spawn
`ghostty --class=dots.keyhelp` running an fzf cheatsheet (`H:328`) after all 11 PRs. Your words
were "don't want to have their keybinds even." Decided, and priced:

| Option | What ships | agent h | tok k | your min |
|---|---|---|---|---|
| **A (recommended)** | `ROWS` → `docs/shell/keybinds.tsv`; `tests/keybinds.sh` diffs the TSV **both ways**; QS card on **`Super+/`** wired to the already-advertised `dots.keys` target (§1.7); `keybind-help.sh` shrinks to a `column -t` printer, no fzf; `Super+Shift+/` deleted | 3.0 | 75 | 15 |
| B | the TSV + both-way test + `column -t` only. No card. `Super+Shift+/` survives on `column -t` — a pager, not a menu | 1.5 | 35 | 10 |
| C | defer. The §0 headline is then rewritten to admit one fzf terminal menu survives by choice | 0 | 0 | 5 |

Why A: it fixes the dangling `dots.keys` button, uses the key your own logomenu already
advertises, and the TSV is needed by the both-way test regardless (§5.4). It lands as PR2,
beside the test change, not bundled into the big bind commit.

### 4.6 Every fallback keeps its terminal — the bug that would have shipped

The old §5.3 snippet was:

```lua
hl.bind(mod .. " + Escape", hl.dsp.exec_cmd(
  "sh -c 'qs -c dots ipc call dots.away toggle || exec $HOME/.local/bin/timetrack-away-pick --declare'"))
```

A Hyprland `exec_cmd` has **no tty**. `dots-pick` would have nowhere to draw, so the
Quickshell-down path — the one thing §9 promises survives — would silently do nothing. Today's
`H:363` gets this right: it wraps the fallback in `ghostty --class=dots.otter … -e …`.

So: **keep the ghostty wrapper in every fallback bind**, and add a `dots.pick` class with a
size rule in the `H:166-181` loop in **PR1** (not PR9), at `560 320` — the shape
`dots.salahpick` already uses. Real form:

```lua
hl.bind(mod .. " + Escape", hl.dsp.exec_cmd(
  "sh -c 'qs -c dots ipc call dots.away toggle || exec ghostty --class=dots.pick " ..
  "--gtk-single-instance=false --config-file={{ .chezmoi.homeDir }}/.config/ghostty/popup " ..
  "-e {{ .chezmoi.homeDir }}/.local/bin/timetrack-away-pick --declare'"))
```

The §4.3 salah fallback takes the same shape. New lint row (§8, `R-tty`): **no `dots-pick` or
TUI bind is exec'd without a terminal wrapper.**

---

## 5. Keybind map after removal

### 5.1 The 17 bind changes, counted once

**Deleted — 11 keys:**

| Key | Was | Phase |
|---|---|---|
| `Super+Alt+Space` `H:300` | otter `app` | A, PR1 |
| `Super+Alt+Tab` `H:302` | otter `win` | A, PR1 |
| `Super+Shift+E` `H:327` | otter `pw` | A, PR1 |
| `Super+T` `H:321` | otter `tm` | A, PR1 |
| `Super+Shift+W` `H:307` | wallpaper fzf | A, PR1 |
| `Super+Shift+/` `H:328` | keyhelp fzf | A, PR2 |
| `Super+Shift+S` `H:303` | otter `run` | B, PR7 |
| `Super+Shift+M` `H:326` | otter `ym` (`ytm` not installed) | B, PR7 |
| `Super+G` `H:320` | otter `git` (`g:` cut) | B, PR7 |
| `Super+Ctrl+S` `H:317` | otter `sys` (`u:` cut) | B, PR7 |
| `Super+Shift+O` `H:322` | otter `bm` (folded into `z:`) | B, PR7 |

**Repointed — 4 keys keep their meaning, zero relearning:**

| Key | Was | Becomes |
|---|---|---|
| `Super+P` `H:319` | otter `pj` | `qs -c dots ipc call dots.launcher toggle p:` |
| `Super+M` `H:325` | otter `md` | `… dots.launcher toggle m:` |
| `Super+N` `H:323` | otter `ob` | `… dots.launcher toggle o:` (also fixes `Menu.js:21`) |
| `Super+,` `H:324` | otter `zt` | `… dots.launcher toggle z:` |

**Reassigned — 2:**

| Key | Was | Becomes |
|---|---|---|
| `Super+D` `H:342` | otter main panel | `… dots.launcher toggle` now; D08 concierge later (§5.3) |
| `Super+/` `H:318` | otter `ws` DuckDuckGo | `… dots.keys toggle` — the cheatsheet card (§4.5, §1.7) |

**Also removed:** the `H:288` tasktui login autostart.

### 5.2 `[D10-2]` reversed: direct binds are the default

The old draft bound **nothing** to the freed keys and made every destination a recalled
two-character prefix. That is backwards here. Before: 15 single chords in muscle memory, one
key = one list. A dedicated key is free recall; a grammar is effortful recall, which is the
expensive mode for you.

The 4 repointed keys above are the flip. They are not new learning at all — `Super+P` still
means projects, `Super+M` still means media, `Super+N` still means notes, `Super+,` still
means tabs. Only the window that opens changes. Precedent: `Super+C` → clipboard at `H:305`,
one line, already accepted.

The grammar stays as the **discovery** path (`Super+Space`, then a prefix), not the only path.
The 11 deleted keys stay unbound; each is one reversible line if you miss it.

> `[D10-2]`: approve 4 direct repoints (`P` `M` `N` `,`). Recommendation: **yes**.
> Each is one line in the same commit, reversible, and asks you to relearn nothing.

### 5.3 No bind on a promise

PR7 is the serial choke point and three of its targets are owned elsewhere. The old draft
noted them as "proposals" and shipped the binds anyway — a key that does nothing reads as a
broken desktop. §1.7 shows this failure already exists twice in the tree.

**Every bind in PR7 resolves to a target that exists at merge time.** Interim targets are
written as the real bind, not as a note:

| Key | Interim bind (ships in PR7) | Switches to | When |
|---|---|---|---|
| `Super+D` | `qs -c dots ipc call dots.launcher toggle` | `dots.concierge toggle` | D08 PR6 lands; one line |
| `Super+A` | **unchanged** — `adhd-block-pick.sh` fzf | D03's call, not D10's | §1.3, `[D10-6]` |
| `Super+Shift+;` | `dots.salah pick` — **owned here**, ships in PR6 | — | §4.3 |
| login question | `dots.ask` — **owned here**, ships in PR6 | — | §4.2 |

Enforced by the new `R-ipc` lint row (§8), which would have caught `dots.keys` and
`dots.notes`.

### 5.4 The cheatsheet test is one-directional today — PR2 fixes it

§8 of the old draft called `tests/keybinds.sh` "the single gate". It is not. Reading
`:57-80`: the script walks `hl.bind(...)` lines and checks each has a row. **It never walks the
other way.** Delete 15 binds, leave 15 stale rows, and it still prints `keybinds ok`. Worse,
`on_sheet`'s substring match (`:51-52`) means a leftover row can accidentally cover an
unrelated bind later.

PR2 adds the reverse check, over the new TSV:

| Direction | Rule |
|---|---|
| bind → row | unchanged (`:57-80`) |
| **row → bind** | every row whose first field parses as a key list must match some `hl.bind` |
| allow-list | the summary rows (`Super + 1 … 0`, `Super + Shift + 1 … 0`, the profile row, `Super + Scroll`), submap entries, and the new `PREFIXES` section |

The §5.5 trap is real and the mitigation works (verified against the parser): a prefix row
written as `Super + Space  then z:` would *also* register as coverage for `Super+Space`.
**Write prefix rows with no `Super +` in them** — two leading spaces, the prefix, two spaces,
the label. With the reverse check in place this is load-bearing, not cosmetic.

### 5.5 Cheatsheet rows (now `docs/shell/keybinds.tsv`)

| Edit | Detail |
|---|---|
| header `LAUNCHERS  (otter)` → `LAUNCHER` | `keybind-help.sh:34` region, now a TSV section |
| delete the 11 rows for deleted keys | `:35-66` region |
| rewrite 4 repointed rows | `Super + P` → `Launcher — projects (p:)`, same for `M` `N` `,` |
| fix the lie | `Super + Alt + Space  otter-launcher — apps (was Super + Space)` goes entirely |
| **fix a second lie** | the `Super + /` row reads "Workspaces menu" today and points at DuckDuckGo. It becomes `Cheatsheet` |
| rewrite the `Super + Space` row | add the 4 new modes to its provider list |
| add | `Super + D  Launcher (main assistant once D08 lands)` |
| add a **PREFIXES** section | `p:` projects · `o:` obsidian · `z:` zen tabs & bookmarks · `m:` media · `>` commands & ad-hoc (no `Super +` in these rows) |

### 5.6 `W:20` — the one waybar click that regresses

`W:20` `custom/project` opens `otter-launcher pj` in a ghostty popup, and waybar **is** the
shell when Quickshell is down (memory `desktop-shell-and-tracking`). A bare repoint to
`qs ipc call` makes that click dead in exactly the state waybar exists for.

`W:18` (`adhd-focus.sh status`, a status page) and `W:21` (`k9s`, a TUI) keep terminals and
just need new classes.

| Click | After |
|---|---|
| `W:18` salah | `ghostty --class=dots.status … -e adhd-focus.sh status` |
| `W:20` project | `ghostty --class=dots.pick … -e sh -c 'dots-launch-projects query "" \| dots-pick-from-json'` — reuses PR1's `dots-pick` and the `dots.pick` class |
| `W:21` kube | `ghostty --class=dots.k9s … -e k9s` |

Listed in the §9 degraded-modes table so the choice is visible.

### 5.7 herdr `[[keys.command]]`

| Key | Edit |
|---|---|
| `prefix+b` `:177-182` | `type = "popup"` + `command = "otter-launcher zt"` → `type = "shell"`, `command = "qs -c dots ipc call dots.launcher toggle z:"`; drop `width`/`height` |
| `prefix+shift+t`, `prefix+ctrl+a` `:241-249` | removed with `herdr-tsk` (§7) |
| `prefix+shift+c` | **unchanged** — dropped from this plan (§7) |
| everything else | unchanged |

Validate with `herdr config check`, reload with `herdr server reload-config`
(`docs/herdr-trial.md:24-25`). No space, window or pane is created during planning.

---

## 6. Ordered plan — Phase A deletes, Phase B builds

Each step is green on its own. Tests named are `bash tests/all.sh <names>`, run locally
(memory `dots-tests-run-locally`); never CI (Constraint 7).

### Phase A — delete now (2 PRs, ~6 agent h)

| # | Step | What you feel | Tests |
|---|---|---|---|
| 1 | **Unhook + scrub + 5 keys.** Move `OT/images/otter-bg.png` → `.config/ghostty/images/popup-bg.png`, repoint `popup.tmpl:10`. Add `BIN/dots-pick` **and the `dots.pick` class rule** (§4.6). Repoint `timetrack-away-pick:10`, `login.py:62`, `adhd-block-pick.sh` off `_otter-fzf.sh`. **Delete `OT/git-profiles.conf` + `expected-targets.txt:12`**, add the §1.5 lint rule, hand-copy `~/.config/dots-git/profiles.conf`. Delete 5 binds + their rows + the `H:288` autostart, and the 9 covered module blocks from `config.toml.tmpl` with their 6 scripts | 5 keys free · otter's panel is 9 rows shorter · login opens one window fewer · your name is out of the public repo | `placement lint locality session keybinds moments-ui` |
| 2 | **Cheatsheet becomes data** (§4.5 option A). `ROWS` → `docs/shell/keybinds.tsv`; `tests/keybinds.sh` gains the **reverse** check (§5.4); QS card on `dots.keys`, bound to `Super+/`; `keybind-help.sh` → `column -t`; `Super+Shift+/` deleted | the last fzf cheatsheet is gone; `Super+/` does what your own logomenu already claims | `keybinds lint placement menus-ui` |

> After Phase A: **6 keys deleted, 1 reassigned, 1 autostart gone, 1 constraint violation
> closed.** Nothing in Phase B is required for this to be worth having.

### Phase B — build only the four with evidence (9 PRs)

| # | Step | Why this order | Tests |
|---|---|---|---|
| 3 | **Test harness → data-driven**, then `p:` Projects. Derive `MODES` and the helper list from `providers/qmldir` once (§8) | the first provider pays for the harness; providers 15-17 then cost one line each instead of thirteen | `launcher-modes launcher-ui lint placement` |
| 4 | **`z:` Zen** (WAL-safe, §3.5) **+ `o:` Obsidian** | the keys they replace are still live, so a bad provider costs nothing | `launcher-modes launcher-ui` |
| 5 | **`m:` Media + the `>` ad-hoc row** (§3.4, singleton pane). Also the `primary: true` mutating-argv assertion (§3.6) | replaces `md` + `run` + `sh` | `launcher-ui launcher-modes` |
| 6 | **QS cards** — `dots.salah` (§4.3), `dots.ask` (§4.2), `dots.away` fallback → `dots-pick` with its ghostty wrapper | the last two fzf UIs with no twin, both owned here | `session menus-ui lock lint` |
| 7 | **Binds + cheatsheet, one commit** (§5). Deletes 5, repoints 4, reassigns `Super+D`. **Additive window rules land here**: `dots.status`, `dots.k9s`, `dots.concierge`. Repoint `W:18,20,21` (§5.6) and herdr `prefix+b` | every replacement now exists; `R-ipc` proves every target resolves | **`keybinds`** first, then `lint placement in-home` |
| 8 | **Delete `OT/` entirely** — `config.toml.tmpl`, remaining scripts, `images/`. Drop the remaining `expected-targets` lines, `otter-launcher` from `expected-commands.txt:11`, `.chezmoiignore:35` | no bind, no waybar entry, no herdr key, no helper refers to it | `placement lint all` |
| 9 | **Window-rule deletions only.** `H:171` `dots.otter`, `H:172` `dots.tmuxfzf`, `H:174` `dots.clipse`, `H:177` `dots.wallpaper`, `H:170` `dots.salahpick`. Rename the fixture class in `tests/moments-ui.sh:139` and `modules/moments/tst/tst_moments.qml` off `dots.otter` | classes must outlive their last opener | `moments-ui shell (ALL_SHELL=1) lint` |
| 10 | **Drop the nix package.** `nix/home.nix:64`, `nix/pkgs/overlay.nix:7`, `nix/flake.nix:49`, delete `nix/pkgs/otter-launcher.nix`; 4 comment-only edits. **The agent runs `home-manager switch` and `overlap.sh`** after your go/no-go | the binary is unreferenced by now | `tests/all.sh`, then the switch |
| 11 | **herdr `herdr-tsk` retire** (§7) | independent of everything above | `placement lint`, `herdr config check` |

**Step 9 contains only deletions.** The old draft repointed `W:18,20,21` in step 7 and added
`dots.status`/`dots.k9s` in step 9 — between those two PRs the kept waybar popups would have
opened as unsized floating terminals, the exact breakage §1.6 ref 2 warns about. Additive
rules now land in step 7 (and `dots.pick` in step 1).

Rollback at any step is `git revert` of one commit; PRs 1-6 are additive apart from the
deletes in PR1-2, which are each one `H` line plus one TSV row.

---

## 7. `herdr-bar` and `herdr-tsk` — `[D10-5]` split into one yes/no

The old `[D10-5]` bundled three unrelated asks. Two were already settled by facts this document
states, which turned two no-brainers into a stalled decision. Split:

| Item | Status |
|---|---|
| tmux-fzf family (5 scripts + `tmux.conf:107-120`, `dots.tmuxfzf` rule `H:172`) | **no decision needed.** Absent on this box — `home/.chezmoiignore:21-34` drops them when `multiplexer != "tmux"`. They delete with the tmux target. Noted, moving on |
| `prefix+shift+c` folded into `prefix+f` | **dropped from this plan.** Cosmetic, inside the mux, and not a menu you complained about |
| `herdr-tsk` (`prefix+shift+t` board, `prefix+ctrl+a` capture) | **retire.** A *third* task store. `00-conventions.md §1.3` says work ids are minted in exactly one place each; `herdr-tsk` mints its own and nothing resolves them. Its two keys free up (e.g. `prefix+ctrl+a` → `dots-reg inbox`) |

`herdr-bar` (`prefix+f`) **stays**: it jumps *inside* the mux with no compositor round-trip
while your hands are already on `prefix`. Different context, not a duplicate.

Plugin pins live in `home/.chezmoiscripts/run_onchange_after_28-herdr-plugins.sh.tmpl:9-24`,
so retiring is one line there plus the two `[[keys.command]]` blocks.

> `[D10-5]`: retire `herdr-tsk`? Recommendation: **yes** (conventions rule). One yes/no.

---

## 8. How it is tested locally

| Suite | What it must assert after this domain |
|---|---|
| `tests/keybinds.sh` | **both directions** (§5.4): every bind has a TSV row **and** every key-shaped row has a bind, with an allow-list for summary and `PREFIXES` rows. Run first in PR7. Without the reverse check PR7 needs a manual row-by-row diff |
| `tests/launcher-modes.sh` | **made data-driven in PR3**: derive `MODES` and the helper list from `providers/qmldir`. The real edit sites today are ten, not five — `MODES:26`, brace lists `:37 :41 :42`, the `for` at `:43`, two hardcoded python name lists at `:51` and `:56`, the helper loop at `:58-59`, and the allow-list at `:330`. `MODES` goes **8 → 11** (`p: o: z:`; `m:` has no helper, §3.2) |
| `tests/launcher-modes.sh:330` | **the allow-list does not change.** It is the proof that nothing real was executed. Each new helper resolves its binary from an env override that the scene points at a shim — `fake-playerctl`, `fake-bt`, `fake-sqlite3` — following the `fake-kubectl` precedent on that same line. The assertion stays `argv[0] in (wl-copy, xdg-open, herdr, hyprctl, ssh-keygen) or argv[0].startswith("fake-")`. A `test_helpers.py` case asserts `act` resolves to the shim, never to `/usr/bin/<tool>` |
| `tests/launcher-ui.sh` | `m:` joins the five helperless providers at `:78`, `:89` and the python glob at `:112` (the old draft cited `:66`, a glob needing no edit, and `:93-102`, which is not the static block). Plus: no provider emits a mutating argv as `primary: true`; `send-text` only ever pairs with a `tab list`/`tab create` in the same argv log; no new helper reads `$HOME` or `$POWERHOUSE` under test |
| **fixtures** | every `p:` / `o:` / `z:` scene and `test_helpers.py` case is built from **synthetic** fixtures via `providers/tst/mkcases.py`. `z:` and `o:` are the two `sensitive` providers and `launcher-modes.sh` emits scene shots (`shots:` at the tail) — a real-`$HOME` fixture would put note titles, tab titles and URLs into a committed artefact |
| `tests/placement.sh` | `expected-targets.txt`: **+5** lines (3 helpers, `dots-pick`, `popup-bg.png`), **−22** otter lines, **−1** for `git-profiles.conf` in PR1. `dots-git/profiles.conf` gets **no** line — it must not render |
| `tests/lint.sh` | three new rows: `R-name` (§1.5, every rendered target and `home/` source against the company pattern; `*git-profiles*` banned) · `R-tty` (§4.6, no `dots-pick`/TUI bind exec'd without a terminal wrapper) · `R-ipc` (§5.3, every `ipc call dots.X` in `hyprland.lua` **and** every `{type:"ipc", target:"dots.X"}` in the QS JS resolves to an `IpcHandler`). `R-ipc` would have caught `dots.keys` and `dots.notes` (§1.7). Plus: every `background-image` / `config-file` path in the rendered ghostty configs must exist in the render — nothing checks this today, which is why `otter-bg.png` was never in `expected-targets` |
| `tests/session.sh`, `tests/lock.sh` | the away fallback still locks when `dots-pick` is cancelled. The "no fzf" case is gone with the `read` fallback (§4.1) |
| `tests/moments-ui.sh` | fixture class renamed off `dots.otter` (`:139`) and the popup-neutral case still produces no detour chip |
| `tests/all.sh` | picks new suites up automatically (`:29-33`). **Correction:** `launcher-modes` is **not** in the UI lane today — `:78` routes only `*-ui`, `term` and `lock` there, so it renders scenes inside the parallel pool. PR3 adds it to the UI lane in the same commit as the harness change |

Local-model budget (Constraint 6): the three helpers are mechanical ports of existing bash.
Draft each with `pi --provider ollama --model qwen3-coder:30b` in a worktree, then the Sonnet
implementer rewrites against the contract; `tests/launcher-modes.sh` is the deterministic
check. No `llm` output reaches a commit unchecked.

---

## 9. Degraded modes

| Failure | Behaviour |
|---|---|
| **Quickshell down** | waybar is the shell. The **seven** surviving list openers: `Super+Esc` → `timetrack-away-pick` → `dots-pick` (in a `dots.pick` ghostty) · the login picker · `Super+A` block picker (fzf, D03's) · `Super+Shift+F` yazi · `Super+Shift+Return` tasktui · `Super+Alt+M` aerc · `prefix+f` herdr-bar inside the mux. Plus D08's `dots.concierge` ghostty popup on `Super+D` once it lands (`D08:407`) |
| **Terminal menus with a keybind** | **3** under `[D10-1]`: `Super+A` (D03's fzf until `D03-10`) · `Super+Shift+W`'s successor once D11 replaces the picker · `Super+Esc`'s fallback. Each kept on purpose, each named. **`[D10-1b]` (rev 3) offers zero**: see §10 for the cost and what breaks when Quickshell is down |
| **`fzf` missing** | `dots-pick` prints one line and exits 1. `login.py`'s third branch records nothing rather than defaulting (§4.1). `fzf` is asserted present by `expected-commands.txt:14` |
| **`timetrack-panel` refuses** (no deadman, `PANIC` file) | no picker is drawn, no answer recorded (`timetrack-panel:6-9`). Unchanged |
| **A helper is missing or crashes** | its provider shows one error row; every other mode still works (`launcher-contract.md §2.3`) |
| **`bt` / `brotab` absent** | that `z:` group is empty, no error row |
| **Zen `places.sqlite` has pending WAL** | `VACUUM INTO` takes a read transaction and sees the WAL (§3.5). A running browser does not block it; a **locked** db makes the helper emit one error row |
| **herdr socket down** | `p:` `open` and the `>` ad-hoc row report "no pane" as a toast; `edit` / `files` / `copy` still work |
| **`W:20` project click, Quickshell down** | opens `dots-pick` over `dots-launch-projects` in a `dots.pick` ghostty (§5.6) — not a dead `qs ipc call` |

---

## 10. Decisions

### Resolved from L05

| L05 | Question | Resolved |
|---|---|---|
| D1 | is "otter menus" the real `otter-launcher`? | **Yes.** `nix/pkgs/otter-launcher.nix:3-5`, 0.7.5. Not a typo |
| D2 | scope of "custom terminal menus" | §2. Menus go, TUIs and status pages stay → `[D10-1]` |
| D3 | `Super+D` replacement | launcher now, D08 concierge later, as a **real bind** (§5.3) |
| D4 | `ws` web search | **cut** (§1.4). The key becomes the cheatsheet (§1.7) |
| D5 | timetrack picker style | QS card + `dots-pick`, fzf-only, ghostty-wrapped (§4.1-4.2, §4.6) |
| D6 | tmux-fzf family | absent on this box; deletes with the tmux target. No decision (§7) |

### For you — eight, each one yes/no

| Id | Decision | Recommendation |
|---|---|---|
| `[D10-1]` | Menus go, TUIs stay (§2). Includes dropping the `H:288` tasktui autostart and, later, the `Super+Shift+A` capture duplicate. Leaves **3** terminal menus on a keybind (§9) | **yes** |
| `[D10-1b]` **new, rev 3** | **Zero terminal menus on a keybind** — the brief says "don't want to have their keybinds even", and `[D10-1]` keeps three. (1) `Super+A`: pull `D03-10` (QS block picker, `dots.plan` IPC, fzf deleted; 0.4 h / 10k / 5 min) from Phase 2 into Phase 0 lane D after `D03-4`. (2) `Super+Shift+W`: already deleted in PR1; its QS successor is `D11-1` (Phase 0) — nothing extra. (3) `Super+Esc` fallback: delete the `H:363` ghostty `timetrack-away-pick` fallback bind and the `dots.pick` class rule in PR1 (−0.3 h); the QS `dots.away` path is the only bind | **(a) no — keep `[D10-1]`'s three** (recommended): the `Super+Esc` fallback is the one bind that still records an away reason when Quickshell is down, and `timetrack-panel`'s deadman (`:6-9`) depends on *some* picker existing; `D03-10` moving earlier is fine on its own. · **(b) yes, all three** (net +0.1 h in Phase 0, −0.4 h in Phase 2; when Quickshell is down you reach `timetrack-away-pick` by typing it in a terminal, no key) · (c) only (1)+(2): two gone, the fallback kept — zero *otter* menus, one *fallback* menu, which is the honest reading of "their keybinds" |
| `[D10-2]` | 4 direct repoints (`Super+P` `M` `N` `,`) rather than prefix-only (§5.2) | **yes** — zero relearning, one line each |
| `[D10-3]` | `>` ad-hoc row: auto-submit? | **no** — look before it runs |
| `[D10-4]` | Cheatsheet: option **A** (TSV + QS card, 3.0 h / 75k / 15 min) · B (TSV + `column -t`, 1.5 h / 35k / 10 min) · C defer and rewrite the §0 headline | **A** |
| `[D10-5]` | Retire `herdr-tsk` (§7) | **yes** |
| `[D10-6]` | `Super+A`: D10 defers to D03's fzf picker (§1.3) | **yes** — D03 already decided |
| `[D10-7]` | Cut `g:` `u:` `?` for lack of evidence; build on request within two weeks (§1.4) | **yes** — saves ~6.5 h / ~175k |
| `[D10-8]` | Scrub the two company addresses from **git history**? (§1.5) | **no** — rewrites every hash; the file leaves the repo in PR1 either way |

### Open and unverified

1. **`herdr tab create`'s response shape.** Whether it returns a pane id is unverified —
   creating a tab is forbidden during planning. §3.3 specifies both paths.
2. **Chip-row width at 17 providers** has not been measured. `chip: false` (§3.6) is the
   mitigation; one scene PNG confirms.
3. **`tests/expected-commands.txt` has no confirmed reader** (L15 s6) — edit it anyway, one line.
4. **`dots.notes` is dangling** (§1.7). PR7 repoints `Menu.js:21` at `o:`, which fixes it, but
   whoever owns a notes surface should know the target was never built.
5. **D12 disagrees with this plan by 14x** — see §11.

---

## 11. PR breakdown

Ordered. Each row is one PR, green on its own, revertable alone.
`agent h` = Sonnet implementer wall-clock · `tok` = thousands, implementer + verifier
`abort` = the implementer stops and reports at this spend, no exceptions
`you` = minutes of review + approve. **The agent runs every switch and script** (memory
`i-execute-not-hand-over`); only PVE power and the release script are out of reach.

| # | PR | Scope | Dep | agent h | tok k | abort k | you |
|---|---|---|---|---|---|---|---|
| 1 | **Unhook + scrub + 5 keys** | `BIN/dots-pick`, `dots.pick` class rule, `popup.tmpl:10` + `ghostty/images/popup-bg.png`, 3 consumers off `_otter-fzf.sh`, **delete `git-profiles.conf` + its target line**, `R-name` lint, 9 module blocks + 6 scripts, 5 binds + rows, `H:288` | — | 3.0 | 65 | 100 | 15 |
| 2 | **Cheatsheet → data** (`[D10-4]` A) | `docs/shell/keybinds.tsv`, reverse check in `keybinds.sh`, `dots.keys` card + `IpcHandler`, `Super+/` bind, `keybind-help.sh` → `column -t`, `Super+Shift+/` deleted | 1 | 3.0 | 75 | 115 | 15 |
| 3 | **Harness data-driven + `p:` Projects** | `MODES` from `qmldir`, `launcher-modes` into the UI lane, 1 QML + 1 helper + `test_helpers.py` cases + `mkcases.py` fixture + `workspace list` fixture, 3 `Launcher.qml` edits | 1 | 4.0 | 110 | 165 | 15 |
| 4 | **`z:` Zen + `o:` Obsidian** | 2 QML + 2 helpers, `VACUUM INTO` path + non-empty-WAL fixture, synthetic fixtures only, `fake-bt`/`fake-sqlite3` shims | 3 | 4.5 | 120 | 180 | 15 |
| 5 | **`m:` Media + `>` ad-hoc row** | `Media.qml` (no helper), `launcher_cmds.py adhoc` singleton pane, `fake-playerctl`, mutating-argv-not-primary assertion, `send-text`-pairs-with-create assertion | 3 | 3.0 | 70 | 105 | 10 |
| 6 | **QS cards** | `modules/salah/SalahPicker.qml` + `dots.salah`, `modules/ask/AskCard.qml` + `dots.ask`, `adhd-salah-pick --target/--log` split, `Super+Esc` fallback → `dots-pick` **with the ghostty wrapper**, `R-tty` lint | 1 | 4.0 | 100 | 150 | 15 |
| 7 | **Binds + cheatsheet, one commit** | 5 deletes, 4 repoints, `Super+D`, TSV rows, **additive** `dots.status`/`dots.k9s`/`dots.concierge` rules, `W:18,20,21`, herdr `prefix+b`, `Menu.js:21`, `R-ipc` lint | 2,3,4,5,6 | 2.5 | 70 | 105 | 20 |
| 8 | **Delete `OT/`** | `config.toml.tmpl` + remaining scripts + assets, `expected-targets` lines, `expected-commands:11`, `.chezmoiignore:35` | 7 | 2.0 | 45 | 70 | 10 |
| 9 | **Window-rule deletions** | `H:170,171,172,174,177` out; fixture class rename in `moments-ui.sh:139` + `tst_moments.qml` | 8 | 1.5 | 35 | 55 | 10 |
| 10 | **Drop the nix package** | `home.nix:64`, `overlay.nix:7`, `flake.nix:49`, delete `otter-launcher.nix`, 4 comment edits; **agent runs the switch + `overlap.sh`** | 9 | 1.5 | 35 | 55 | 10 |
| 11 | **herdr `herdr-tsk`** | plugin pin + 2 `[[keys.command]]` blocks | 7 | 1.5 | 35 | 55 | 10 |

**Totals: 30.5 agent hours · ~760k tokens · 145 of your minutes.**

Against the reviewed draft (33.5 h / 750k / 155 min): cutting `g:` `u:` `?` and the `ytm`
group saved ~6.5 h and ~175k. That paid for the cheatsheet PR (+3.0 h / 75k), the data-driven
harness, the real herdr sequence, the WAL-safe Zen path, owning `dots.salah` and `dots.ask`,
and four new lint rows. Tokens are flat; what changed is that PR1 now delivers something and
nothing ships on a promise.

**Throttling** (Constraint 6, brief's "throttling and limits"): each row carries an abort
threshold at 1.5x its estimate. **At most two agents run concurrently.** Parallel-safe pairs:
(3,6), then (4,5). 7 is the choke point and is serial. 8-11 are strictly sequential.

> **`[D10-9]` — D12 reconciliation.** `D12-program-governance.md:302-308` carries this domain
> as `M1`/`M2`/`M3` = **53k tokens, 155 agent minutes, 50 of your minutes**. This document says
> 760k tokens, 1830 agent minutes, 145 of yours — a **14x** gap, and the two "155"s collide in
> a way that reads like a unit slip rather than a disagreement. Both cannot drive scheduling.
> Recommendation: **these 11 rows are the authority** (they are line-cited); replace D12's
> M1-M3 row with them as part of the program's PR0. This changes the program's token
> projection, so it is your call.

Not in this plan, by design: the wallpaper palette bug (D11), the block picker (D03, §1.3), the
concierge (D08), bluetooth pairing (D02), the capture grammar (D08). This domain frees the
keys, deletes the corpses, and builds four providers the data says you will open.

---

## 12. Review notes — minors rejected, with the reason

| Minor | Verdict |
|---|---|
| "Add the `BIN/executable_wallpaper` delete + its `expected-targets` line to PR9; D11:257 agrees nothing depends on it" | **Rejected — the claim is false.** `H:265` runs `~/.local/bin/wallpaper --restore` at every login. Deleting the file means no wallpaper after login. Only the **bind** (`Super+Shift+W`) goes, in PR1; the fzf picker inside the file is D11's to replace, and `--restore` stays. `dots.wallpaper` and `dots.clipse` class removals **were** accepted into PR9 (§6 step 9) |
| "Use `read -t <n>` bounded under the `timetrack-panel` deadman so the numbered prompt cannot hang" | **Moot, not rejected.** The numbered `read` fallback is deleted entirely (§4.1), so there is no prompt to bound. Verified the stated precondition: `lint.sh:78-87` R-escape asserts escape routes on `timetrack-panel` but does **not** demand a dependency-free escape, and `fzf` is asserted present at `expected-commands.txt:14` |
| "Make `MODES` 15 by including `Media`" | **Corrected, not rejected.** `m:` has no helper, and `MODES` is the helper-backed list (8 modes = the 8 `dots-launch-*` binaries). `m:` belongs with the five helperless providers in `launcher-ui.sh` `:78`/`:89`/`:112`, where the no-`Process` / no-shell-string / no-hex greps already run. `MODES` goes 8 → 11. The §3.3 provider count is **17** (13 today + 4), not 19 or 20 |
| "`launcher-modes` stays in the UI lane by name" | **The original claim was wrong and is deleted.** `all.sh:78` routes only `*-ui`, `term` and `lock` to that lane, so `launcher-modes` renders scenes inside the parallel pool today. PR3 adds it to the lane list deliberately |
| "The six providers are built with zero evidence" | **Accepted, with a correction to the method.** The proposed zsh-history count is impossible: `~/.zsh_history` is 9 lines from 2026-10-15 (the home wipe), and there is no atuin. Evidence is data-and-tool presence instead (§1.4), and it cut **three** providers plus the `ytm` group — one more than the review predicted |
| "§0 should read 'keys that open a list: 15 → 5'" | **Accepted with a different, checkable number.** "Keys that open a list" counts TUIs and status pages, which §2.1 deliberately keeps. The honest invariant is **terminal menus on a keybind: 20 → 3**, and §9 names the three |
