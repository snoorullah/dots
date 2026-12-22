# L05 · otter-launcher + terminal popup menus: inventory

> TL;DR: 22 otter modules + 14 ghostty `dots.*` classes + ~30 binds still open terminal menus.
> Quickshell already covers about half. Four things block a clean delete (section 7).

All paths relative to `/home/snoorullah/.local/share/chezmoi`.
`H` = `home/private_dot_config/hypr/hyprland.lua.tmpl`. `OT` = `home/private_dot_config/otter-launcher`.
"otter menus" in the brief is NOT a typo: it is the real `otter-launcher` (Rust, fzf front-end).

---
## 1. The package

| Item | Fact | Cite |
|---|---|---|
| nix pkg | `otter-launcher` 0.7.5, `kuokuo123/otter-launcher` rev `8f41dd4`, buildRustPackage | `nix/pkgs/otter-launcher.nix:3-5` |
| overlay | `callPackage ./otter-launcher.nix` | `nix/pkgs/overlay.nix:7` |
| flake output | `packages.${system}` exposes it | `nix/flake.nix:49` |
| installed | in home packages | `nix/home.nix:64` |
| config | one TOML, banner-top Dracula, `default_module="ws"` | `OT/config.toml.tmpl:1-9` |
| assets | `OT/images/otter*.png`, `OT/git-profiles.conf` | dir listing |

---
## 2. Otter modules (config.toml.tmpl) and scripts

Modules marked **QS** have a Quickshell replacement that works today (section 4).

| Prefix | What | Backing script / cmd | Lines | Cite | QS twin |
|---|---|---|---|---|---|
| `c` | project context | `~/.local/bin/ctx '{}'` | n/a | `config.toml.tmpl:33-38` | no |
| `ws` | web search (DuckDuckGo) | `xdg-open` | n/a | `:40-46` | no |
| `sh` | shell in ghostty | `ghostty -e sh -c` | n/a | `:48-53` | `>` Commands (partial) |
| `wp` | wallpaper picker | ghostty `dots.wallpaper` + `~/.local/bin/wallpaper` | n/a | `:55-59` | **QS** `dots.wallpaper` |
| `bt` | bluetooth | ghostty `dots.bluetuith` + `bluetuith` | n/a | `:61-65` | partial (quick settings tile) |
| `app` | apps | `otter-app.sh` | 83 | `:67-70` | **QS** Apps provider |
| `win` | windows | `otter-win.sh` | 51 | `:72-75` | **QS** `w:` + winswitch |
| `run` | run any `$PATH` cmd | `otter-run.sh` | 22 | `:77-80` | **QS** `>` Commands (saved only) |
| `pw` | power | `otter-power.sh` | 59 | `:82-85` | **QS** session menu + logomenu |
| `md` | media (playerctl) | `otter-media.sh` | 43 | `:87-90` | **QS** `modules/media` popout |
| `ym` | YouTube Music (ytm-player) | `otter-ytm.sh` | 78 | `:92-95` | no |
| `pj` | projects under `~/work` | `otter-projects.sh` | 79 | `:97-100` | no |
| `tm` | tmux sessions | `otter-tmux.sh` | 74 | `:102-105` | no (herdr is the mux now) |
| `ob` | Obsidian hub | `otter-obsidian.sh` | 55 | `:107-110` | no |
| `zt` | Zen tab switcher (brotab) | `otter-tabs.sh` + `zen-utils.sh` | 20+136 | `:112-115` | no |
| `git` | git identity switch | `otter-git.sh` + `git-profiles.conf` | 49 | `:117-120` | no |
| `bm` | Zen bookmarks | `otter-bookmarks.sh` | 39 | `:122-125` | no |
| `sys` | systemd units | `otter-systemd.sh` | 67 | `:127-130` | no |
| `fb` | file navigator | `otter-files.sh` | 57 | `:132-135` | **QS** `f:` Files |
| `cl` | clipboard | ghostty `dots.clipse` + `clipse` | n/a | `:137-141` | **QS** `c:` Clipboard |
| `tw` | taskwarrior TUI | ghostty `dots.tasktui` + `tw-tui` | n/a | `:143-147` | no (Control Centre Time is the successor) |

Helpers, not modules: `otter-header.sh` (45), `otter-stats.sh` (16), `otter-banner.sh` (6),
`executable__otter-fzf.sh` (24, shared fzf style, `OT/scripts/executable__otter-fzf.sh:1-24`).
Total script lines: 1003 (`wc -l`).

---
## 3. Hyprland binds that open terminal menus

Bind lines in `H`. `OTTER` = `ghostty --class=dots.otter ... -e otter-launcher <mod>`.

| Bind | Opens | Line |
|---|---|---|
| `Super+Alt+Space` | OTTER `app` | `H:300` |
| `Super+Alt+Tab` | OTTER `win` | `H:302` |
| `Super+Shift+S` | OTTER `run` | `H:303` |
| `Super+Ctrl+S` | OTTER `sys` | `H:317` |
| `Super+/` | OTTER `ws` | `H:318` |
| `Super+P` | OTTER `pj` | `H:319` |
| `Super+G` | OTTER `git` | `H:320` |
| `Super+T` | OTTER `tm` | `H:321` |
| `Super+Shift+O` | OTTER `bm` | `H:322` |
| `Super+N` | OTTER `ob` | `H:323` |
| `Super+,` | OTTER `zt` | `H:324` |
| `Super+M` | OTTER `md` | `H:325` |
| `Super+Shift+M` | OTTER `ym` | `H:326` |
| `Super+Shift+E` | OTTER `pw` | `H:327` |
| `Super+D` | OTTER (no module, main panel) | `H:342` |
| `Super+A` | OTTER class running `adhd-block-pick.sh` (fzf focus-block picker) | `H:331` |
| `Super+Esc` | `dots.away` toggle, FALLBACK OTTER class running `timetrack-away-pick --declare` | `H:363` |
| `Super+Shift+F` | `dots.yazi` + `yazi-launch.sh` | `H:304` |
| `Super+Shift+B` | `dots.bluetuith` | `H:306` |
| `Super+Shift+W` | `dots.wallpaper` + `~/.local/bin/wallpaper` | `H:307` |
| `Super+Shift+/` | `dots.keyhelp` + `keybind-help.sh` | `H:328` |
| `Super+Shift+A` | `dots.capture` + `adhd-capture.sh` | `H:332` |
| `Super+Shift+Return` | `dots.tasktui` + `tw-tui` | `H:334` |
| `Super+Shift+;` | `dots.salahpick` + `adhd-salah-pick.sh` | `H:341` |
| login autostart | `dots.tasktui` on `special:tasks` | `H:288` |
| `Super+Alt+M` | `dots.mail` + `aerc` (own config, no popup file) | `H:423` |

Not terminal menus (already Quickshell, keep): `Super+Space` launcher `H:299`,
`Super+C` launcher `c:` `H:305`, `Super+Tab` workspaces `H:301`, `Super+Shift+N` cc inbox `H:343`,
`Alt+Tab` winswitch `H:427-429`, `Super+Alt+E` session `H:431`, `Super+Alt+W` wallpaper `H:432`,
`Super+Alt+L` logomenu `H:433`.

Binds that stay if you only delete otter: `Super+Shift+X` (status, no UI, `H:333`),
`Super+Shift+P` break `H:335`, `Super+Shift+U` timetrack `H:340`.

---
## 4. Popup classes and window rules

| Class | Source | Size | Cite |
|---|---|---|---|
| `dots.otter` | 21 uses, all otter + 3 fzf pickers | 400x300 | `H:171` |
| `dots.tmuxfzf` | ONLY `tmux/scripts/executable_fzf-float.sh:80` | 760x420 | `H:172` |
| `dots.wallpaper` | bind + `wp` module | 1100x620 | `H:177` |
| `dots.bluetuith` | bind + `bt` module | 720x520 | `H:173` |
| `dots.clipse` | `cl` module only (bind `Super+C` already moved to QS) | 720x520 | `H:174` |
| `dots.tasktui` | bind, autostart, `tw` | 1100x720 | `H:178` |
| `dots.yazi` | bind | 1300x820 | `H:179` |
| `dots.keyhelp` | bind | 820x760 | `H:175` |
| `dots.capture` | bind | 700x120 | `H:169` |
| `dots.salahpick` | bind | 560x320 | `H:170` |
| `dots.ops` | size rule only; bound from waybar custom/ops (`waybar/config.jsonc.tmpl:22`) | 1000x560 | `H:176` |
| `dots.block` | timetrack enforcement panel; `stay_focused` + `no_close_for` | 820x420 | `H:168`, `H:184-` |
| `dots.mail` | `Super+Alt+M`, NO size rule | none | `H:423` |
| `dots.excalidraw` | chrome `--app` desktop file, NO rule | none | `home/private_dot_local/private_share/private_applications/excalidraw.desktop:5` |

Family rules (one block, anchored `^(dots[.].*)$`): float, center, dim_around, opaque
(`H:133-163`, the four `hl.window_rule` lines). Size loop `H:166-181`.
Popup terminal config: `home/private_dot_config/ghostty/popup.tmpl`, `popup-bluetuith.tmpl`, `popup-tasktui.tmpl`.

`dots.tmuxfzf` openers (all via `fzf-float.sh`): `fzf-main-menu.sh`, `fzf-session-switch.sh`,
`fzf-window-switch.sh`, `mux-picker.sh`, `dots-mux/ssh-menu.sh`. Pass menu is `tmux.conf:120`.
tmux binds: `f W S C K` `tmux.conf:107-111`, `O` `:114-116`, `*` `:120`.

---
## 5. Quickshell-side menus: what WORKS

Spec docs: `docs/shell/specs/menus.md`, `launcher-modes.md`. Live in `shell.qml` (`:59-66`).

| Surface | IPC target (`ipc/Ipc.qml`) | Bind | State |
|---|---|---|---|
| Launcher (core + 14 providers) | `dots.launcher` `:68` | `Super+Space` `H:299` | Works. Prefixes `c:` `f:` `d:` `t:` `w:` `s:` `e:` `h:` `k:` `=` `>`; All + Apps have none |
| Window switcher | `dots.winswitch` `:98` | `Alt+Tab` `H:427-429` | Works; stubs listed in `menus.md:26` |
| Workspace switcher | `dots.workspaces` `:139` | `Super+Tab` `H:301` | Works (`modules/wsswitch`) |
| Wallpaper picker | `dots.wallpaper` `:108` | `Super+Alt+W` `H:432` | Built; see bug below |
| Logo menu | `dots.logomenu` `:114` | `Super+Alt+L` `H:433` | Works; GO/MODE/FIX/SESSION `menus.md:49-60` |
| Session menu | `dots.session` `:92` | `Super+Alt+E` `H:431` | Works |
| Away picker | `dots.away` `:86` | `Super+Esc` `H:363` | Works, terminal fallback |
| Capture card | `dots.capture` `:166` | `Super+Alt+N` `H:419` | Works |
| Scratchpad / restore / tiling | `:120 :126 :133` | `H:434-436` | Works |

Wallpaper bug from brief (same swatches everywhere): module is `modules/wallpaper`,
logic in `py/wp.py palette` (matugen `--dry-run`), spec `menus.md:33`. Not diagnosed here (out of scope).

Launcher stubs/gaps (`launcher-modes.md`):

| Item | Cite |
|---|---|
| Files "Send to agent" = toast stub | `launcher-modes.md:10` |
| Fonts Install / Copy SVG = stub | `:12` |
| Windows audio filter needs fixture data | `:13` |
| Hosts reachability not probed | `:16` |
| Kube undo / confirm card deferred | `:54-55` |
| Snippets preview + suggestion strip + store-error buttons | `:56-57` |
| Emoji "ask local model" not built | `:58` |
| Wallpaper: lock wallpaper has no consumer; `hyprlock` still `path = screenshot` | `menus.md:38,45` |
| Winswitch: browser tab lists, layout chooser, lock-armed signal | `menus.md:26` |
| Logo menu: Restart bar/notifications left out; no health detector | `menus.md:58-59` |

---
## 6. Replacement coverage map

| Otter module / popup | Replaced? | By | Gap to close before delete |
|---|---|---|---|
| `app` | yes | Apps provider | none |
| `win` | yes | `w:` + winswitch | none |
| `fb` | yes | `f:` | none |
| `cl` / `Super+C` | yes | `c:` (bind moved) | drop `cl` module |
| `wp` / `Super+Shift+W` | yes (bind) | wallpaper picker | fix palette bug; old bind still live |
| `pw` | yes | session menu | none |
| `md` | mostly | media popout | check parity |
| `run` | partial | `>` saved cmds only | no "any `$PATH` command" |
| `sh` | partial | `>` | no ad-hoc shell string (argv-only rule `launcher-modes.md:41`) |
| `bt` | partial | quick-settings tile | no device pairing UI |
| `ws` (default module, `Super+/`) | NO | none | web search provider |
| `c` project ctx | NO | none | `ctx` has no provider |
| `pj` projects | NO | none | candidate provider |
| `git` identity | NO | none | candidate provider |
| `sys` systemd | NO | none | candidate provider |
| `ob` obsidian | NO | none | candidate provider |
| `zt` / `bm` Zen | NO | none | tabs/bookmarks provider |
| `ym` ytm | NO | none | media provider |
| `tm` tmux | NO | none | herdr panes: `w:` already lists them |
| `tw` tasktui | NO | CC Time tab (partial) | decide fate |
| yazi, keyhelp, capture, salahpick, ops | NO | none | not otter, but "custom terminal menus" |
| `adhd-block-pick.sh` (`Super+A`) | NO | none | focus-block picker, timetrack-linked |
| tmux-fzf family (5 scripts + pass + ssh) | NO | none | tmux-only; herdr is the mux |

---
## 7. Delete blockers (check these first)

1. **timetrack imports the otter fzf style.** `nix/pkgs/timetrack/timetrack/login.py:62` hard-codes
   `~/.config/otter-launcher/scripts/_otter-fzf.sh`. Also `home/private_dot_local/private_bin/executable_timetrack-away-pick`.
   Deleting the dir breaks the login picker and the away fallback (`H:363`).
2. **14 otter scripts source `_otter-fzf.sh`** (every `otter-*.sh` module script; not banner/header/stats).
   They go together, but `tests/expected-targets.txt` also lists `_otter-fzf` and must be edited.
3. **Cheatsheet test.** `tests/keybinds.sh:57-80` fails if any bind lacks a row in `keybind-help.sh`
   (`:34-37` still says "LAUNCHERS (otter)"). Removing binds means removing rows, and the other way round.
   The row for `Super+Alt+Space` already contradicts reality ("apps (was Super + Space)").
4. **Super+D and Super+Esc** use `dots.otter` too: `Super+D` is the "main panel" with no QS twin
   decided; `Super+Esc` needs a non-fzf fallback when Quickshell is down.
5. `tests/moments-ui.sh:139` uses `dots.otter` as a fixture class (harmless, rename later).
6. `nix/home.nix:64`, `nix/pkgs/overlay.nix:7`, `nix/flake.nix:49`, `nix/pkgs/otter-launcher.nix`: four places to drop the package.
7. Stale chezmoi `.claude/worktrees/*` copies contain the same files; ignore them (read-only run).

---
## 8. Decisions for the user (not taken here)

| # | Decision | Recommend |
|---|---|---|
| D1 | "otter menus" = the real otter-launcher? | Yes. Confirmed by files. |
| D2 | Scope of "custom terminal menus": only `dots.otter` + fzf pickers, or also yazi/keyhelp/bluetuith/tasktui/clipse? | Otter + tmux-fzf + the 3 fzf pickers; keep yazi, bluetuith, tasktui (real TUIs, not menus) |
| D3 | `Super+D` replacement | Point at the QS launcher (`dots.launcher toggle ''`) |
| D4 | `ws` web search | Add a QS provider, or drop |
| D5 | timetrack picker style | Replace `_fzf()` with a QS question card (`dots.away` already exists) |
| D6 | tmux-fzf family | Delete with otter if herdr replaces tmux, else keep |

> Order of work: (1) QS pickers for `adhd-block-pick`, away fallback, timetrack `_fzf`; (2) new providers for
> `pj git sys ob zt bm ym ws c`; (3) drop binds + keybind-help rows together; (4) drop scripts, config, nix pkg.
