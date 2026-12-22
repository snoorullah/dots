# L09 Focus, detour, moments, bar task text (today's logic)

Task `L09-focus-detour-moments`. Read-only map. Paths relative to the repo root unless absolute.
Abbrevs: `QS` = `home/private_dot_config/quickshell/dots`, `OV` = `nix/pkgs/dots-overview/dots_overview`, `TT` = `nix/pkgs/timetrack/timetrack`.

> **TL;DR** There are TWO unrelated focus timers, and neither knows salah or goals.
> The detour rule never looks at agent state, so "all agents working" still nags you.
> The bar shows ONE task: the latest-started Taskwarrior task.

---

## 1. What WORKS today

| Piece | Behaviour | Cite |
|---|---|---|
| Detour (focus-off) | Focus left home profiles for >=120 s => chip "Detour 4m · back to X" | `QS/modules/moments/js/Moments.js:85,129-143` |
| Detour (away clock) | `clock.state=="away"` + task declared => detour from `sinceTs` | `Moments.js:135`, `OV/local_tt.py:527-529` |
| Return | Hyprland workspace focus, then `dots-jump <ref>`; bound to `Super+Alt+B` | `Moments.js:175-180`, `QS/ipc/Ipc.qml:172-176`, `MomentState.qml:72-80` |
| Stale guard | now.json older than 180 s => no detour | `Moments.js:12,133` |
| Re-nudge | waiting toast (`Claude Code`) returns at 10 min, then every 30 | `Moments.js:8-9,25-35`, `QS/modules/notif/Toast.qml:24,54-56` |
| Quick capture | `task add +capture -- <text>` | `Moments.js:16-21`, `QS/shell.qml:70` |
| Overview focus timer | `dots-overview focus start/stop/break`, countdown on bar | `OV/nowstate.py:23-54`, `QS/modules/overview/Actions.qml:46-49`, `Bar.qml:119` |
| Pane focus log | herdr pane focus spans into `private.db` | `TT/focuslog.py:92-220` |
| Tests | detour and focusStep fixtures | `QS/modules/moments/tst/tst_moments.qml:61-75,166-181` |

---

## 2. State diagram: detour (as coded)

Inputs: `now.json` (`doc`), one Hyprland focus sample, a 15 s timer.
No agent status, no calendar, no salah.

```
sample f = {cls, profile(ws), ws}                 Moments.js:94-100
 ├─ cls=="" or "dots.*" or no profile  -> NEUTRAL  (state unchanged)
 ├─ cls is a terminal (ghostty/kitty/..) -> TERMINAL
 │     home=profile, homeWs=ws, offSince=0        Moments.js:116-121
 └─ any other app -> OTHER
       onHome(profile, home)?  (Agents|Dev count as one home)   Moments.js:102-106
       ├─ yes -> offSince=0
       └─ no  -> offSince = now (once)            Moments.js:122-123

new task key (uuid|ref) => focusState reset        Moments.js:113

detour(doc, now, fs)                               Moments.js:129-143
 ├─ no task or no clock            -> none
 ├─ doc.ts older than 180 s        -> none
 ├─ clock "away" + sinceTs         -> ACTIVE, sec = now - sinceTs
 ├─ clock "in" + offSince>0 + off >= 120 s -> ACTIVE, sec = off
 └─ else                           -> none

ACTIVE -> bar chip text "Detour <age> · back to <ticket|title>"
       -> click / Super+Alt+B -> back()            MomentState.qml:72
       -> back to terminal (offSince=0) -> chip hides
```

Where it is wired:

| Surface | Wired? | Cite |
|---|---|---|
| Bar chip (`TaskText` detour pill) | yes | `Bar.qml:102`, `BarView.qml:80`, `bar/items/TaskText.qml:33-72` |
| `Super+Alt+B` (`dots.ret back`) | yes | `Ipc.qml:172-176` |
| `ReturnChip.qml` as its own shell item | NO, only the board mock and tests use it | no instance outside `moments/` (grep) |
| `ReturnPanel`, `HandedCard`, `NudgeCard/Note` | board mocks, not in shell | `shell.qml` instances: only `QuickCapture` (line 70) |

---

## 3. Why the detour logic is wrong for the user's case

User: all agents running, none blocking, nothing to do, must go elsewhere.

1. `detour()` has **no agent input**. It only asks "where is focus". Leaving the terminal for 2 min while every agent is `working` still draws an amber "Detour".
   `Moments.js:129-143`
2. The 120 s constant is the only tunable. `DETOUR_SEC = 120` at `Moments.js:85`.
3. Timetrack already knows agent state, but `MomentState` never reads it.
   `working -> ADVANCING`, `blocked -> GRACE (90 s)`, `idle|done -> INACTIVE`
   `TT/clock_state.py:11-14,32,36-41`
4. Roll-up: `RUNNING` if any agent advancing or human active; `AMBER` if none advancing and one in grace.
   `TT/clock_state.py:20-24`
5. "Blocking agent" is detected in TWO places that do not share code:

| Detector | Rule | Cite |
|---|---|---|
| herdr status | `blocked` or `waiting`; or `done/idle` with "needs you" in the status line | `OV/herdr.py:66-71` |
| attention feed | `waiting` = somebody blocked on me; `herdr` items `waiting: True` | `OV/attention.py:6,102` |
| timetrack clock | `agent_status == "blocked"` starts 90 s grace (+ debounce `GRACE_DEBOUNCE`) | `TT/clockd.py:320-324`, `TT/clock_state.py:32` |
| Control Centre | `it.waiting` -> tone `wait` -> "Waiting on you" | `QS/modules/cc/js/Queue.js:132,329` |

   None of these feed the detour. There is no "free time while agents run" state.

> Gap: a missing state `WAITING_ON_AGENTS` (all working, none blocked) that suppresses the chip and offers a choice. Needs user decision.

---

## 4. Focus timer: two disjoint systems

### 4a. Overview timer (the one on the bar), fixed 25 min

```
idle --start--> running(target=25*60) --elapsed>=target--> break(5*60) --elapsed>=target--> idle
        ^ focus_cmd                    focus_block() rolls states on every read
```

| Fact | Cite |
|---|---|
| The 25-min constant: `DEFAULT_MIN = 25`, `BREAK_MIN = 5` | `OV/nowstate.py:15-16` |
| `start` uses `int(minutes or DEFAULT_MIN) * 60` | `OV/nowstate.py:27` |
| Callers never pass minutes: `execDetached(["dots-overview","focus",action])` | `QS/modules/overview/Actions.qml:48` |
| CLI has `--minutes` and `--zone`, unused by QML | `OV/cli.py:162,235` |
| State file `focus.json`: `{state,zone,startedAt,targetSec}` | `OV/nowstate.py:27-34`; live: `idle`, `zone:null` |
| Roll-over happens only when something READS (fast cycle ~60 s) | `OV/nowstate.py:38-50`, `OV/cli.py:158-160` |
| Bar chip: countdown `MM:SS`, only while `running` | `bar/js/BarModel.js:127-136`, `bar/items/FocusChip.qml:8-30` |
| Start/Stop/Break buttons in CC Time/Today | `QS/modules/cc/pages/TimePage.qml:339-346`, `cc/js/Keys.js:48` |
| `zone` = task project; used only for stats | `nowstate.py:148`, `OV/metrics_src.py:242-245` |

No goal, no task binding, no salah check, no extension. `FocusChip` is a plain chip: there is NO `FocusRing.qml` (file absent).

### 4b. `adhd-focus.sh` (Flowtime count-up), separate

| Fact | Cite |
|---|---|
| Count-up, "never force-stop", nudge only past 90 min | `home/private_dot_local/private_bin/executable_adhd-focus.sh:4-5,57` |
| State is `~/.cache/focus` = `"<epoch> <taskid>"` (file absent now) | `adhd-focus.sh:16,39` |
| `start` runs `task start <id>`; `stop` runs `task stop` | `adhd-focus.sh:37,43` |
| Next salah: first row in `prayer-times.conf` later than now, else `Fajr (tmrw)` (no time) | `adhd-focus.sh:19-33` |
| Salah is shown only as text: notify-send and `status` output. NOT a limit on the block | `adhd-focus.sh:40,49` |
| `nudge` subcommand exists; nothing found that calls it | grep `adhd-focus` callers |
| Callers: `Super+A` picker, `Shift+X` status, waybar salah chip | `hypr/hyprland.lua.tmpl:331,333`, `waybar-salah.sh:2-4` |
| `adhd-block-pick.sh`: fzf over pending Taskwarrior tasks (+today first); no match = add `+today` task; stops running block, then `start <id>` | `executable_adhd-block-pick.sh:9-36` |
| Prayer file: `Name HH:MM` iqamah lines + comments incl. `ends HH:MM` | `~/.config/adhd/prayer-times.conf` (generated daily by `adhd-prayer-times.sh:18`) |

> The Super+A picker drives 4b. The bar countdown and CC buttons drive 4a. Starting one does not touch the other. `focus.json` stays `idle` while a Super+A block runs, so the bar shows no timer.

Salah data exists and could bound a block: `Asr 17:15 # adhan 16:05 · absolute · ends 17:41`. Nothing consumes the `ends` column for focus.

---

## 5. Bar task text: one title

```
build(tasks, live, clock)                          OV/nowstate.py:123-148
  started = tasks with start_ts
  sort by start_ts; t = started[-1]               nowstate.py:128-130   <- LATEST ONLY
  task = {uuid,id,desc,ref,project,tags,startedAt,agent,pane,workspace,sess,ticket}
  agent = live agent whose sess == t.sess, else the FOCUSED agent       nowstate.py:133-136
  now.json {task, agent, focus, clock}            (singular `task`)
```

| Fact | Cite |
|---|---|
| Bar text = `Model.taskText(Feed.task)` = `"<ticket> <plain title>"` | `Bar.qml:101`, `bar/js/BarModel.js:174-178` |
| Clipped to 170 px, hidden under 48 | `TaskText.qml:23-26`, `BarView.qml:74-78` |
| Ticket from ref, then HD in title, then `~/.claude/ticket-desk/snapshot.json` pair map | `nowstate.py:63-120` |
| `now.json` has exactly one `task` key (live file shows one task) | `~/.local/state/dots-overview/now.json` |
| Other started tasks exist only as `tasks` inputs and are dropped | `nowstate.py:128-130` |

Gap: concurrent tasks (one per agent pane) are invisible on the bar. `agent` (the other pane's session) is also singular.

---

## 6. `focuslog.py` (what it is and is not)

| Is | Cite |
|---|---|
| Log of which herdr PANE had focus, one `focus_span` row per (pane, context) stretch | `focuslog.py:1-23,92-110` |
| Closes span on gap, suspend, human away; back-dated to last alive | `focuslog.py:130-185` |
| Context = pane, tab, workspace, terminal, agent session, ticket token, cwd, labels | `focuslog.py:35-36,75-89` |
| Writes private.db only (labels name the employer) | `focuslog.py:22` |

| Is NOT | Note |
|---|---|
| A timer or block planner | no durations, goals or salah |
| Read by the detour logic | `MomentState` uses Hyprland focus, not herdr panes |
| Feeding the bar | feeds `termclass` (zone stats) |

Opportunity: herdr pane focus is a better "home" signal than Hyprland class, and the data already exists locally.

---

## 7. Stubs, disabled, missing

| Item | Status | Cite |
|---|---|---|
| `Tab agent`, `Ctrl+R remind` in capture | dimmed, "read-only for now", do nothing | `docs/shell/specs/moments.md:21-22`, `CaptureCard.qml` |
| Capture agent enrichment | stub, nothing sets `enrichment` | `moments.md:24-25` |
| `HandedCard` + "See what was sent" | read-only, no writer | `moments.md:60-66`; `HandedCard.qml` (92 lines) |
| `NudgeCard` Jump there / Dismiss | board mock; only jumps if ref | `moments.md:34-38`; not in `shell.qml` |
| +XP badge | not built | `moments.md:52,75` |
| `ReturnChip`, `ReturnPanel`, `RenudgePanel` | exist, not instantiated in shell | grep: only `Ipc.qml`, `Toast.qml`, `shell.qml` reference moments |
| Spec drift: spec says detour = `clock.state=="away"` only and key `Super+B` | code also has focus-off rule and `Super+Alt+B` | `moments.md:35-43` vs `Moments.js:85-87` |
| CC focus panel | send disabled `Ctrl+Enter send (off)` | `QS/modules/cc/parts/CcState.qml:289` |
| Timeblocks, goals per block, salah-bounded zones | missing | none found |
| Variable block length from UI | missing (`--minutes` exists in CLI only) | `Actions.qml:48` vs `cli.py:235` |
| Link between `adhd-focus.sh` and `focus.json` | missing | different files |
| Agent-aware detour | missing | section 3 |
| Multi-task bar | missing | section 5 |
| `adhd-focus.sh nudge` caller | none found | grep |

---

## 8. Decisions for the user (agents recommend, user approves)

1. **Detour definition.** Recommend: suppress when every agent is `working` and none `blocked`; show a "waiting on agents" state instead; keep the chip only when something is blocked or idle-needs-you. Data source: herdr status via `OV/herdr.py:66`.
2. **Which focus engine survives.** Recommend ONE: `focus.json` owned by `dots-overview` (Python, `nowstate.py`), `adhd-focus.sh` becomes a thin caller. Retire the 25-min default.
3. **Time-block model.** Recommend a block = `{task, goal, start, end, salah_bound}`; end = min(requested, next salah adhan minus buffer). Read the generated prayer file (public-safe, no names); keep timetrack local-only.
4. **Bar task text.** Recommend N chips (one per active agent task) with a "+N" overflow and the focused one first; needs a `tasks[]` array in `now.json` (additive, `v` stays 1).
5. **Repo rule check.** Any fixtures must stay generic (public repo); the prayer file and ticket map are private, discovered at runtime.

Open questions: should a running Flowtime block pause the detour clock? Should block end ring a salah-aware nudge (reuse `adhd-salah-nudge.sh`)?
