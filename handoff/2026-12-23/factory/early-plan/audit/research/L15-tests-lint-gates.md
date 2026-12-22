# L15: test and lint gates every change must pass

**TL;DR**
- One gate: `tests/all.sh`, run by lefthook on `pre-push` only. No CI.
- ~65 suites. 3 rules in `cc-ui.sh` block the user's asks (never-send, no `Process`, stub-stays-stub).
- A new module needs: a `tests/<name>-ui.sh`, `tests/lint.sh` rules, and a spec under 60 lines.

Paths relative to `/home/snoorullah/.local/share/chezmoi`.

---

## 1. Gate chain (what actually runs)

| Layer | What | Cite |
|---|---|---|
| lefthook | `pre-push` only, one command: `bash tests/all.sh` | `lefthook.yml:4-8` |
| No pre-commit | nothing runs on commit; no `.github/` dir | `lefthook.yml:4`, `tests/all.sh:2` |
| Install | per clone: `lefthook install` | `lefthook.yml:3` |
| Bypass | `LEFTHOOK=0 git push` or `--no-verify` | `lefthook.yml:3` |
| Aggregator | `tests/all.sh` = "what tests pass means in a PR" | `tests/all.sh:2-4` |

> A change that is never pushed is never gated. Agents that commit locally skip every check.

---

## 2. `tests/all.sh` composition

| Fact | Cite |
|---|---|
| Default set = every `tests/*.sh` minus skip list, plus `in-home` and `ops` | `all.sh:30-34` |
| Skip list: `qs-harness render in-home all shell distro-matrix overlap` | `all.sh:29` |
| Opt-in: `ALL_SHELL=1` (private Hyprland), `ALL_DISTRO=1` (docker x5) | `all.sh:35-36` |
| `overlap.sh` only by hand after a switch (needs `nix build`) | `all.sh:12`, `overlap.sh:5` |
| `ALL_JOBS` default 6 parallel | `all.sh:26,82` |
| Three lanes: serial / `*-ui`+`term`+`lock` / parallel pool | `all.sh:73-82` |
| Serial list (chezmoi-render collisions): `lint orgmanaged placement in-home theme fonts extra-tools-dryrun taskgate track` | `all.sh:73` |
| One retry for `*-ui`, `term`, `lock`; logged as `NOTE ... passed on retry` | `all.sh:61-65` |
| `ops` = `bats --tap tests/ops`; any `# skip` fails | `all.sh:47-50` |
| `fonts` degrades to package check if fonts not in fontconfig | `all.sh:51-54` |
| Cleans nix-gl-host copies (~3.9 GB each) under `/tmp` on exit | `all.sh:18-25` |
| Exit 1 if any suite fails; table of `SUITE RESULT TIME` | `all.sh:85-98` |
| Named suites: `tests/all.sh icons lint` | `all.sh:31` |

**Gotcha: a new `tests/foo.sh` is auto-included.** No registration step. But it must go in the
`serial` string at `all.sh:73` if it renders through chezmoi, or it collides.
A new `*-ui.sh` is auto-routed to the UI lane by name (`all.sh:78`).

**Gotcha: scene suites SKIP with exit 0 when no quickshell** (`cc-ui.sh:39-40`, `bar-ui.sh:9`).
A box without quickshell reports green.

---

## 3. `tests/lint.sh` rules (public repo)

Renders two targets (`data-nvidia-tmux.toml`, `data-nixos-tmux.toml`) then greps the output
(`lint.sh:4,28`). It lints the RENDERED tree, not `home/` source.

| Rule | Checks | Cite |
|---|---|---|
| forbidden paths | `/home/devsupreme`, `/snap/`, `mako`, `rofi`, `kitty`, `oh-my-zsh`... | `lint.sh:5-6,29` |
| ghostty | needs `keybind = clear` | `lint.sh:7` |
| PATH | nvidia keeps `/usr/sbin`; nixos has `/run/current-system/sw/bin`, `/run/wrappers/bin` | `lint.sh:9-11,30-33` |
| company names (3 scripts only) | `pi-fleet-monitor`, `project-agent-browser`, `pi-watch` must not name `work-org product-a product-b work-org product-c VPS-B qwen36 litellm/`; must read `pi-fleet/config.sh` | `lint.sh:13-17` |
| `--no-sandbox` | not a default in `project-agent-browser` | `lint.sh:18` |
| kube tunnel | no `*kube-tunnel*` / `*k8s-tunnel*` target rendered | `lint.sh:20-22` |
| `ssh-menu.sh` | names no company or host | `lint.sh:24-26` |
| R-pub private IP | whole render: no `10.x`, `192.168`, `172.16-31` | `lint.sh:35-39` |
| R-glyph | no Nerd Font PUA glyphs or `\U000f...` / `\xef\x..` escapes | `lint.sh:47-61` |
| R-deadman | `timetrack-deadman` imports no python, never calls `timetrack` | `lint.sh:69-78` |
| R-escape | `timetrack-panel` prints 3 escape routes + requires reaper timer | `lint.sh:81-87` |
| R-grab | `stay_focused` only on `dots.block` | `lint.sh:91-95` |
| R-noclose | `no_close_for` ms == panel `MAX_SECONDS`*1000 | `lint.sh:103-109` |
| R-swaync-exec | swaync `exec` has no `$` or `~` | `lint.sh:114-118` |
| R28 | no `/etc/profiles/per-user` | `lint.sh:121` |

**Gap: lint.sh's company-name rule covers 4 files, not the quickshell tree.**
The wide company-name rule is re-implemented per scene suite (section 4). Home-manager Nix
(`nix/`) and `docs/` are not linted by `lint.sh` at all. A new module's public hygiene is only
as good as the rule its own `*-ui.sh` copies.
Salary is named in the standing constraints but `lint.sh` has no rule for it (grep: none).

---

## 4. Scene suites (offscreen Quickshell)

All share one shape: `qmltestrunner` units, `qmllint`, static greps, PNG scenes, probe assertions.
Qt offscreen, no compositor (`cc-ui.sh:2-3,42`). `qs-harness.sh` is the OTHER kind: a private
headless Hyprland, sourced by tests that need a compositor (`qs-harness.sh:1-21`).

### 4.1 `tests/cc-ui.sh` (Control Centre, 317 lines)

| Stage | What | Cite |
|---|---|---|
| 1 | `qmltestrunner -input modules/cc/tst` must report ` 0 failed` | `cc-ui.sh:45-47` |
| 2 | `qmllint` on every `modules/cc/*.qml` against generated qmldir | `cc-ui.sh:59-85` |
| 3 | static rules (table below) | `cc-ui.sh:89-112` |
| 4 | ~150 `scene` runs, then 14 `check` calls (`tst/check.py`) | `cc-ui.sh:136-293` |
| 5 | action argv checks, metacharacter inertness | `cc-ui.sh:295-310` |
| end | any `ERROR`/`TypeError`/binding loop in a scene log fails | `cc-ui.sh:314` |

**Stage 3 static rules, and which ones the user's asks collide with:**

| Rule | Cite | Blocks |
|---|---|---|
| no PUA codepoints | `:89` | nothing |
| no hex colours, no font names (use `Theme.*`) | `:90-91` | nothing |
| `execDetached` only in `parts/CcState.qml`, argv array | `:92` | OK, but all new actions must funnel through that ONE file |
| **no `"sh"/"bash"/"zsh"`, `Process {`, `SplitParser`, `StdioCollector`, `XMLHttpRequest`, `WebSocket`** in cc QML. Message: "nothing is ever sent" | `:93` | **working reply, ERP read/write, agent chat, live data from QML** |
| no `Quickshell.exec(` / `Qt.openUrlExternally` | `:94` | nothing |
| no `work-org work-org product-a product-c` or any dotted quad in `modules/cc`, `specs/cc.md`, `cc-ui.sh` | `:95` | OK; an ERP panel must not name the company |
| every icon in `js/Queue.js` registered in `parts/CcIcons.qml` | `:96-107` | new icons need both |
| `js/Queue.js` carries MIT header | `:108-110` | new `js/*.js` only if added to the `for f in Queue` list |
| **`docs/shell/specs/cc.md` max 60 lines** (now 46) | `:111-112` | spec growth budget: 14 lines |

**Stage 5 stub assertion (blocks "dummy actions must work"):**
`scene act-stub` presses `Allow once`, `Deny`, `Reply`+send, `Make a task`, then
`check_argv_stub` asserts `execs == []` and status unchanged: "read-only stubs exec nothing"
(`cc-ui.sh:300-301`, `modules/cc/tst/check.py:518-522`). Making those actions real turns this test red.
Also `keys-stub` (`cc-ui.sh:243`) presses `a` on a stub row.

**Stage 5 stubs of exec:** `dots-overview dots-jump xdg-open hyprctl` replaced by logging
stubs (`cc-ui.sh:116-119`). Any NEW binary an action calls is not stubbed: it would run for real
in the test, or fail. Add it to the loop at `:116`.

**Fixtures:** `modules/cc/tst/fixtures/*` built by `mkfixtures.py`, `mkagents.py`, `mkmetrics.py`.
Scene envs (`TAB=`, `TIMETAB=`, `STEPS=keys:..`, `WIN_W`, `WIN_H`) drive `tst/Scene.qml`.
Unit files: `tst_queue.qml`, `tst_keys.qml`, `tst_agents.qml`, `tst_metrics.qml`.

### 4.2 `tests/bar-ui.sh` (Bar, 147 lines)

| Stage | Cite |
|---|---|
| 1 qmltestrunner `js/BarModel`, `js/Eq` | `bar-ui.sh:47` |
| 2 qmllint | `bar-ui.sh:91` |
| 3 static: no hex, no PUA, **no exec/shell/Process in the bar** ("it only toggles Ui and focuses a workspace"), no fonts, `Bar.qml` must call `Ui.toggle`/`toggleCc`, keeps `property var notifs`, public clean | `bar-ui.sh:98-108` |
| 4 scenes: 8 board states, bare, narrow, equalizer clock, ten click targets | `bar-ui.sh:10,121,141` |

**Blocks:** the "status bar shows many tasks" ask is fine if data comes via model/state files.
Any bar click that EXECs breaks `bar-ui.sh:102`; route through `Ui` as today.

### 4.3 Other scene suites (same pattern, own rules)

| Suite | Rule that matters | Cite |
|---|---|---|
| `overview-ui.sh` | `execDetached` only in `Actions.qml`, argv; no shell/Process | `overview-ui.sh:110-111` |
| `barpop-ui.sh` | argv-array exec only; no shell/Process | `barpop-ui.sh:86-87` |
| `moments-ui.sh`, `session-ui.sh`, `launcher-ui.sh`, `menus-ui.sh`, `sidebar-ui.sh`, `system-ui.sh`, `windows-ui.sh`, `wsswitch-ui.sh` | each names company/IP in its own grep | grep hit list, `-ui.sh` files |

**Inconsistency:** `modules/session` legitimately uses `Process {` (`PolkitPrompt.qml:27`,
`AwayPicker.qml:43`, `SessionMenu.qml:35`). So the "no Process" rule is per-module, not global.
A new Agents module can set its own rule, but needs a decision (see section 8).

---

## 5. Data-layer gates the plan collides with

| Suite | Rule | Cite | Collides with |
|---|---|---|---|
| `locality.sh` | timetrack pkg may talk only to loopback aw-server + herdr unix socket; static URL + client-lib + AF_UNIX scan, plus runtime `socket.connect` audit hook | `locality.sh:1-25` | any timetrack to ERP integration (tokens/time per ticket) |
| `inbox-phase0.sh` | sender spoofing, alert muting, auth; loopback listener proves user context never leaves | `inbox-phase0.sh:3-7` | working mail reply |
| `inbox-ledger.sh`, `inbox-prep.sh`, `inbox-triage.sh` | triage + prep (prep names work-org/work-org in its grep) | grep | same |
| `taskgate.sh` | `dots-task-hook` PreToolUse gate, Stop check, installer idempotent | `taskgate.sh:5-6` | agent governance rules |
| `binding.sh` | ticket binding tiers/confidence per clock_event | `binding.sh:1-3` | per-ticket token/time attribution |
| `deadman.sh`, `lock.sh`, `session.sh` | blocking-panel safety | `lint.sh:63-109` | any new modal |

**Note:** the "no send" rule lives in TWO places: tests (`cc-ui.sh:93`, `locality.sh`,
`inbox-phase0.sh`) and `docs/shell/plan.md`. Plan says "send gate" is a Go daemon (`plan.md:18,27`)
whose "gate test refuses every outbound call" is the phase-0 done-condition (`plan.md:27`).
Grep found NO suite named for a send gate: that test is unbuilt or lives inside `inbox-*`.
Mark: **UNVERIFIED, no `tests/*gate*` file other than `taskgate.sh`.**

---

## 6. Placement and render gates (every new rendered file)

| Gate | Behaviour | Cite |
|---|---|---|
| `placement.sh` | renders each `tests/data-*.toml` (5 files) and checks `tests/expected-targets.txt` | `placement.sh:5-20` |
| `expected-targets.txt` | 162 lines: `<f|x> <all|tmux|herdr|personal> <path>`; `x` = must be executable; `personal` must be ABSENT when `orgManaged = true` | `placement.sh:9-19`; `expected-targets.txt:1-20` |
| `expected-commands.txt` | 105 lines of binaries (Hyprland, herdr, jq, python3...). Only grep consumer is `placement.sh`'s dir; no other reference found | `grep -rln` hit: `tests/placement.sh` only |
| `orgmanaged.sh` | org machines must not get personal targets | `all.sh:73` (serial) |
| `in-home.sh` | PATH contract; runs waybar scripts with hostile `task` first; JSON valid | `in-home.sh:2-13,38-41` |
| `overlap.sh` | home-manager vs chezmoi file collision; manual only | `overlap.sh:5-7` |
| Quickshell tree | lives at `home/private_dot_config/quickshell/dots/` (modules: bar barpop calendar cc common launcher logomenu media moments notif osd overview quick session sidebar system theme wallpaper windows winswitch wsswitch) | `ls` |

**Verify before relying:** `expected-commands.txt` has no confirmed reader in this scan
(`grep -rln` only matched `placement.sh`, which names `expected-targets.txt`, not commands).
Possibly dead data.

---

## 7. What a new module must add to stay green

Checklist for an agent-panel / ERP / factory module:

| # | Add | Why |
|---|---|---|
| 1 | `tests/<name>-ui.sh` copied from `cc-ui.sh` shape | auto-picked up; `-ui` name routes it to the UI lane (`all.sh:78`) |
| 2 | `modules/<name>/tst/` with `Scene.qml`, `check.py`, fixtures | pattern of `cc-ui.sh:15-17` |
| 3 | its own static-rule block: hex, PUA, fonts, argv exec, company/IP grep | `lint.sh` will not catch QML (section 3 gap) |
| 4 | `docs/shell/specs/<name>.md` (cc spec capped at 60 lines) | `cc-ui.sh:111` |
| 5 | new `tests/*.sh` that renders via chezmoi: add to `serial` at `all.sh:73` | else flaky collisions |
| 6 | new rendered file: line in `tests/expected-targets.txt` | `placement.sh:20` |
| 7 | new Go/Python daemon: its own unit suite; if it opens a socket, extend `locality.sh` allow-list | `locality.sh:1-8` |
| 8 | new binary an action runs: add a stub in the loop at `cc-ui.sh:116` | else real exec in test |
| 9 | new icons: register in `parts/CcIcons.qml` | `cc-ui.sh:96-107` |
| 10 | private values (host, company, IP) only in hand-copied files, read at runtime | `lint.sh:12,19`; `plan.md:11` |
| 11 | run `bash tests/all.sh <names>` locally; never wait on CI | memory `dots-tests-run-locally` |

---

## 8. Rules that must change for the user's asks (decisions for the user)

| # | Ask | Test that goes red | Proposed change (needs approval) |
|---|---|---|---|
| D1 | working Slack/mail reply, agent answer | `cc-ui.sh:93` (no Process/network); `cc-ui.sh:300-301` + `check.py:518` (stubs exec nothing) | Route every outbound through ONE argv call in `CcState.qml` to a Go send-gate binary (`plan.md:18`). Keep `:93` (QML stays network-free). Replace `act-stub` with a stub-binary assert: argv exact, nothing else. |
| D2 | full ERP integration | `cc-ui.sh:93`; `locality.sh` if timetrack data flows | ERP via a Go/Python daemon writing a state file; QML reads files only. Keep timetrack local: ERP gets agent/ticket data only, never timetrack rows. |
| D3 | token/time per ticket (human + agent) | `locality.sh`, `binding.sh` | Human time stays in timetrack. Agent tokens live in a separate store. Join in the panel at read time, never write human time out. |
| D4 | Agents panel replacing ERP mod + Artifact | `bar-ui.sh:102` if bar gets execs; `overview-ui.sh:110` | New `modules/agents` with its own `-ui.sh`, or extend `cc`. Decide module vs tab. |
| D5 | spec size | `cc-ui.sh:111` (60 lines) | Keep cap, split into `specs/cc-*.md` (pattern exists: `cc-keys.md`, `cc-time-kpis.md`). |
| D6 | gates run on commit/agent worktrees | `lefthook.yml:4` pre-push only | Add `pre-commit` running `tests/lint.sh` plus the touched `*-ui.sh` (decision). |
| D7 | salary/company in public files | no lint rule for salary | Add a `lint.sh` rule for the QML tree and `docs/`. |

---

## 9. Works vs stub vs missing

| State | Item |
|---|---|
| **Works** | `all.sh` runner, lanes, retry, glhost cleanup (`all.sh:18-98`) |
| **Works** | `lint.sh` rules in section 3, incl. glyph, IP, deadman, grab |
| **Works** | `cc-ui.sh` / `bar-ui.sh` stages 1-5, ~150 scenes, 14 checks |
| **Works** | `placement.sh` with `expected-targets.txt` |
| **Works** | `locality.sh` static + runtime socket audit |
| **Stub by design** | CC actions `Allow once`, `Deny`, `Reply`, `Make a task` asserted to do nothing (`check.py:518-522`) |
| **Opt-in only** | `shell.sh` (`ALL_SHELL=1`), `distro-matrix.sh` (`ALL_DISTRO=1`), `overlap.sh` (manual) |
| **Silent skip** | `cc-ui.sh`, `bar-ui.sh` exit 0 with no quickshell (`cc-ui.sh:39-40`) |
| **Missing** | pre-commit hook; any CI; salary lint; QML-wide company lint in `lint.sh` |
| **Missing / unverified** | a dedicated send-gate test (`plan.md:27`); a reader of `expected-commands.txt` |
| **Missing** | tests for agent hierarchy, cross-agent messaging, herdr governance, token projections: no suite exists |
