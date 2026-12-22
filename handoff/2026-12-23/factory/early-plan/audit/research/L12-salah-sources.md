# L12: Salah time sources and consumers

Read-only map. Paths relative to the dots repo root unless absolute. Checked 2026-12-04.

---

## 0. TL;DR

1. **Times are computed offline, daily, and WORK.** `adhanpy` -> `prayer-times.conf` -> 4 consumers.
2. **The one data contract is `~/.config/adhd/prayer-times.conf`.** Each row has iqamah, adhan, offset, end.
3. **A timeblock planner can read it today.** No new source needed.
4. **Missing for a planner:** a typed API, a wudu/travel buffer, Friday Jumuah iqamah, tomorrow's times.
5. **Popover buttons are stubs by design** (`Salah mode`, `Snooze 10 m`, `Tomorrow`, gear).
6. **Real snooze and salah-mode live elsewhere** (`timetrack salah enforce`, `away declare salah`). They are not wired to the buttons.

> The planner should consume `prayer-times.conf` rows (adhan, iqamah, ends), not re-derive prayer times.

---

## 1. Data flow

```
adhanpy (nix pkg)
  └─ adhd-prayer-times.sh   (00:05 daily + boot+2m)
       reads  iqamah.conf   (user-edited offsets)
       writes prayer-times.conf   <- THE contract
            ├─ SalahSource.qml / Salah.js   -> popover + Waiting chip
            ├─ timetrack salah.py + away.py -> enforcement, qaza, gap hints
            ├─ adhd-salah-schedule.sh       -> transient nudge timers
            ├─ adhd-focus.sh / waybar-salah.sh -> "-> Dhuhr 13:30"
            └─ dots-lock-info               -> lock screen "next prayer"
```

---

## 2. Source of the times (WORKS)

| Item | Fact | Cite |
|---|---|---|
| Library | `adhanpy` 1.0.5 from PyPI, hash-pinned, `pythonImportsCheck` | `nix/pkgs/adhanpy.nix:3-7` |
| Wired in | overlay callPackage | `nix/pkgs/overlay.nix:40` |
| Installed | imports from the nix python env (checked live) | n/a (runtime) |
| Location | lat/lon constants for one city, TZ `Asia/Kolkata` | `home/private_dot_local/private_bin/executable_adhd-prayer-times.sh:12-14` |
| Method | `KARACHI` (Univ. of Islamic Sciences), madhab `HANAFI` | same file `:15-16` |
| Network | none: "computed locally... no location sent" | same file `:4-5` |
| Output | `prayer-times.conf`, one row per prayer | same file `:73-82` |
| Refresh | timer `00:05` daily, `OnBootSec=2min`, `Persistent=true` | `home/private_dot_config/systemd/private_user/adhd-prayer-times.timer:4-6` |
| Bootstrap | `run_once` generates it if empty | `home/.chezmoiscripts/run_once_after_22-userdata.sh.tmpl:6` |

**"Calculated on this machine"** is a hard-coded caption: `home/private_dot_config/quickshell/dots/modules/barpop/SalahPanel.qml:34`.
It is true: nothing is fetched.

### Row format (live file today)

```
Fajr 05:45    # adhan 05:15 · adhan+30m · ends 06:32
Dhuhr 13:30   # adhan 12:07 · absolute  · ends 16:05
```

- First time = **iqamah**. Comment carries **adhan**, **how derived**, **ends**.
- `ends`: Fajr=sunrise, Dhuhr=Asr adhan, Asr=Maghrib, Maghrib=Isha, Isha=next Fajr (`...prayer-times.sh:42-46`).
- Live file: `~/.config/adhd/prayer-times.conf` (header says 2026-12-04, fresh).

### Offsets (`iqamah.conf`)

| Prayer | Setting | Meaning | Cite |
|---|---|---|---|
| Fajr | `+30` | adhan + 30 min | `home/private_dot_config/adhd/create_iqamah.conf:8` |
| Dhuhr | `13:30` | absolute | `:9` |
| Asr | `17:15` | absolute | `:10` |
| Maghrib | `+5` | adhan + 5 min | `:11` |
| Isha | `+15` | adhan + 15 min | `:12` |

1. Parser accepts `HH:MM` or `+N`/`N` (`...prayer-times.sh:61-71`). Missing entry -> iqamah = adhan.
2. `create_` prefix: chezmoi seeds once, never overwrites (`create_iqamah.conf:6-7`).
3. User edits it "~monthly from the masjid timetable" (`:7`). Nothing automates that.
4. **Public-repo risk:** the seeded file names a masjid and locality (`create_iqamah.conf:1`). The generator names the city and holds exact lat/lon (`...prayer-times.sh:4,12-13`). `tests/lint.sh` greps only company/host patterns, so it does not catch these. Decision for the user.

---

## 3. Consumers

### 3a. Quickshell popover (WORKS read-only; actions are stubs)

| Piece | Fact | Cite |
|---|---|---|
| Reader | `FileView` on the conf, `watchChanges`, reload on change | `barpop/SalahSource.qml:22-28` |
| Path | `DOTS_PRAYER_CONF` env, else `~/.config/adhd/prayer-times.conf` | `SalahSource.qml:12-13` |
| Tick | 30 s timer re-evaluates "next" | `SalahSource.qml:30-35` |
| Parse | regex per row, pulls `adhan`, `ends`; Isha end +1440 | `barpop/js/Salah.js:34-59` |
| Window | NOW = adhan until max(iqamah, adhan)+15 min | `Salah.js:61,76-79` |
| Hero | NOW / NEXT / TOMORROW with countdown and bar | `Salah.js:98-118` |
| Stale | file date != today -> "cached", dimmed | `Salah.js:73`, `SalahPanel.qml:40,135` |
| Jumuah | Friday relabels Dhuhr to "Jumuah" only; times unchanged | `Salah.js:74,87` |
| Exposed to others | `minutesToNext` (adhan-based, <=30 min feeds Waiting hint) | `SalahSource.qml:19-20`, `WaitingPopout.qml:24` |

Gaps found in the model:

1. **Hero counts to the adhan, not the iqamah.** `Salah.js:111,114`. A planner needs iqamah (`rows[i].iqamah`).
2. **Row output drops iqamah/ends.** `build()` emits only `name,time,iq,past,focus` (`Salah.js:91-92`). Only `parsed.rows` has them.
3. **Jumuah is cosmetic.** Screenshot showed `Jumuah 12:07` = the Dhuhr adhan. Iqamah stays `13:30` (`create_iqamah.conf:9`). No Friday override anywhere.
4. **Tomorrow is not calculated.** After Isha it shows tomorrow's Fajr using **today's** clock times (`Salah.js:104-109`). Salah.py does the same (`salah.py:155-157`).
5. **Spec drift:** `docs/shell/specs/barpop.md:29` says row time = adhan; the conf comment and code use iqamah as first column.

### 3b. The disabled buttons (STUBS, by decision)

| Button | State | Cite |
|---|---|---|
| `Salah mode` | `stub: true` | `SalahPanel.qml:202` |
| `Snooze 10 m` | `stub: true` | `SalahPanel.qml:203` |
| `Tomorrow` | `stub: true` | `SalahPanel.qml:205` |
| Gear | opacity 0.45, tooltip "read-only for now", no action | `SalahPanel.qml:45-67` |

Spec says so on purpose: "Salah mode, Snooze, Tomorrow, settings gear (salah). No prayer logging, by the board." (`docs/shell/specs/barpop.md:41`). Global rule: "Nothing is sent... ERP is read-only" (`:56`).

**What they were "meant" to do** is not written down. The spec names them and stops. The closest real mechanisms:

| Button | Closest real thing | Cite |
|---|---|---|
| `Salah mode` | `timetrack away declare salah`: writes `away-intent.json` `{key:"salah"}`; label becomes "Salah · Asr"; counts as a declaration for 15 min | `away.py:129-137`, `salah.py:236-242` |
| `Snooze` | Only inside the nudge: one 5-min snooze, then asks again | `salah.py:270-272,327-330` |
| `Tomorrow` | No equivalent. Probably "show tomorrow's times"; needs a real tomorrow calc | n/a |

Note: the button says 10 min; the nudge snoozes 5 min (`salah.py:272`). They disagree.

### 3c. Timers and nudges (WORK)

| Piece | Fact | Cite |
|---|---|---|
| Daily scheduler | `adhd-salah-schedule.timer` 00:12 daily + 45 s after boot, `Persistent` | `home/private_dot_config/systemd/private_user/adhd-salah-schedule.timer:5-7` |
| What it does | reads conf, arms one `systemd-run --user` timer per future **iqamah**, dated unit name | `executable_adhd-salah-schedule.sh:8-20` |
| Skips | iqamah already past (base-10 HHMM compare) | `:12` |
| Accuracy | `AccuracySec=30s`, `RemainAfterElapse=no` | `:17-18` |
| Nudge | `exec timetrack salah enforce <Prayer>`; plain `notify-send` fallback | `executable_adhd-salah-nudge.sh:9-13` |
| Live check | 4 transient timers armed for today (Dhuhr 13:30, Asr 17:15, Maghrib 17:46, Isha 19:12) | `systemctl --user list-timers` |

Caveat: timers use conf time only, so a mid-day edit to `iqamah.conf` is not picked up until the next 00:12 run or reboot.

### 3d. timetrack `salah.py` (WORKS, 549 lines, tested)

Enforcement ladder per prayer, at iqamah:

```
checks (in order): panic -> already logged -> declared -> not in session
                   -> spaced (40 min) -> paused -> ENFORCE
ENFORCE: ask 240 s (snooze once +240 s) -> armed warning 60 s -> lock -> wait for unlock
```

| Rule | Value | Cite |
|---|---|---|
| Ask / snooze wait | `ASK_S = 240` | `salah.py:48` |
| Armed warning | `ARMED_S = 60` | `salah.py:49` |
| Declaration counts if within | 15 min (`LOCK_BEFORE`) | `salah.py:50,242` |
| Min gap between locks | 40 min (`SPACING`) | `salah.py:51,315-318` |
| Cap when no `ends` | 90 min | `salah.py:52` |
| Veto by long command | `terraform kubectl helm ssh psql argocd` in foreground | `salah.py:61,87-116` |
| Strike | unlock < 120 s after lock while present | `salah.py:56,380-381` |
| Pause | 3 strikes / 7 days -> 7 days no locking | `salah.py:58,384-391` |
| Qaza buttons | `qaza_per_day` default 2, from `habits.toml` | `salah.py:247`, `config.py:173-178` |
| Auto-qaza | in-session, unmarked at `ends` -> qaza, `status_by='auto'` | `salah.py:397-422` |
| Away | iqamah outside a session -> `away`, silent, never qaza | `salah.py:11-16,309-310` |
| On return | back inside an open prayer -> "Have you prayed X?" every >= 20 min | `salah.py:427-484` |
| Log | `timetrack salah log <prayer> <status>`: jamaah/alone/qaza/missed | `salah.py:47,489-507` |
| Storage | `salah_log`, `salah_pause` in `private.db` (local) | `migrate.py:478-505` |
| Seams | `_now,_sleep,_lock,_locked,_foreground,_presence,_session` replaced in tests | `salah.py:33-35`, `tests/salah.sh:47-71` |

Reads the conf itself: `_schedule()` parses first column as iqamah, `ends` from comment (`salah.py:152-184`). **No import of adhanpy**; no calculation here.

`tests/salah.sh` (285 lines) covers 15 scenarios: panic, logged, declared, away, spaced, paused, go, snooze, qaza, budget, veto, strikes, log, sweep, return (`tests/salah.sh:90-285`, headings at `# 1.`...`# 15.`).

### 3e. Other readers

| Reader | Use | Cite |
|---|---|---|
| `away.py` `salah_hint` | tag a gap as "Salah · X" if iqamah within -10/+30 min of the gap | `away.py:35,92-109` |
| `adhd-focus.sh` | `next_prayer` = first conf time after now; "-> Dhuhr 13:30" | `executable_adhd-focus.sh:18-31` |
| `waybar-salah.sh` | shows runway + today's `salah.log` lines | `executable_waybar-salah.sh:4-8` |
| `adhd-salah-pick.sh` | `Super+Shift+;` fzf picker; writes legacy `salah.log` then mirrors to timetrack | `executable_adhd-salah-pick.sh:36-38` |
| `dots-lock-info` | lock-screen next prayer from conf | `docs/shell/specs/lock.md:32` |
| Waiting popover | "prayer in N min" hint when <= 30 min | `WaitingPopout.qml:24` |

Bug candidates (not fixed here):

1. `adhd-focus.sh:28` and `adhd-salah-pick.sh` compare **iqamah** times; after the last prayer they print `Fajr (tmrw)` with no time.
2. Legacy `salah.log` last entry is `2026-11-16`; the picker may no longer be in use (`~/.local/share/adhd/salah.log`). `timetrack salah status` shows today's Fajr as `qaza (auto)`, reason `incident` (live output).
3. `salah.py` uses `notify.ask` with buttons (`salah.py:269-277`). `adhd-salah-nudge.sh:4-7` records that the old notifier hung on `--wait --action`. Unverified whether the current notification daemon honours it.

---

## 4. Snooze and "salah mode": how they are meant to work

Reconstructed from code; no single doc states it.

1. **Salah mode** = tell the system "I'm praying" so it stops asking.
   `away declare salah` writes the intent file (`away.py:137`); `_declared()` makes the nudge exit with `declared` if set within 15 min (`salah.py:242,306`). The lock path also calls it (`salah.py:363`).
2. **Snooze** = one 5-min delay of the iqamah question (`salah.py:327-330`). Not available twice.
3. **Escape hatches** are separate: qaza buttons (2/day), `PANIC` file (`config.py` `panic()`, `salah.py:299`), long-command veto.
4. The popover's stubs would need a **write path**. That conflicts with "read-only, by the board" (`barpop.md:41`) and needs a user decision.

---

## 5. What a timeblock planner needs

| Need | Available today? | Source |
|---|---|---|
| Next prayer name | Yes | `Salah.js:80-83`, conf rows |
| Adhan time | Yes (comment) | conf `# adhan HH:MM` |
| **Iqamah time** | Yes (first column) | conf; `salah.py:166-173` |
| Window end (`ends`) | Yes | conf `ends HH:MM`; `salah.py:149,174-181` |
| Minutes to next | Adhan-based only | `SalahSource.qml:19-20` |
| Iqamah-based countdown | No | add |
| **Buffer** (wudu, walk, prep) | **No** | none exists |
| Friday Jumuah iqamah | No | `create_iqamah.conf` has no weekday syntax |
| Tomorrow / future-day times | No (reuses today's clock) | `salah.py:155-157`, `Salah.js:104` |
| Already prayed? | Yes | `salah_log` via `timetrack salah status` |
| Rule "focus <= time to next" | No | user's example: Asr in 1h -> block <= 1h |

### Buffer constants already in the system (reuse, do not invent)

| Constant | Value | Cite |
|---|---|---|
| Lead before iqamah that counts as prayer time | 10 min | `away.py:35` (`SALAH_BEFORE`) |
| Time after iqamah that counts | 30 min | `away.py:35` (`SALAH_AFTER`) |
| Popover "soon" (amber) | <= 15 min to adhan | `Salah.js:115` |
| Popover NOW window | adhan to iqamah+15 | `Salah.js:61` |
| Lock lands at | iqamah + about 5 min (ask 240 s + warn 60 s) | `salah.py:48-49` |
| Spacing between locks | 40 min | `salah.py:51` |

### Suggested planner rule (proposal, for the user to approve)

```
block_end   <= iqamah - lead          (lead = wudu + walk; new setting, default 15 min)
block_start >= iqamah + after         (after = 20-30 min; matches away.py SALAH_AFTER)
gap         =  [iqamah - lead, iqamah + after]  reserved, never planned
```

Maghrib and Asr can be close (live: Asr iqamah 17:15, Maghrib iqamah 17:46, 31 min apart). The 40 min `SPACING` means the Maghrib lock is suppressed after an Asr lock. The planner should treat that pair as one reserved span.

---

## 6. Works / stub / missing

| Status | Item |
|---|---|
| WORKS | Offline calc with `adhanpy`, daily regeneration, boot catch-up |
| WORKS | Iqamah offsets from `iqamah.conf` (absolute and `+N`) |
| WORKS | Popover read-only display, NOW/NEXT/TOMORROW, stale "cached" |
| WORKS | Transient per-iqamah nudge timers (4 armed today) |
| WORKS | `salah.py` ladder, log, sweep, return-ask (tested, 15 scenarios) |
| STUB | `Salah mode`, `Snooze 10 m`, `Tomorrow`, gear (`SalahPanel.qml:45-67,202-205`) |
| STUB | Prayer logging from the shell ("by the board", `barpop.md:41`) |
| MISSING | Typed API / JSON for planner (only a text conf) |
| MISSING | Wudu/travel buffer setting; `habits.toml` does not exist yet (`~/.config/timetrack/`) |
| MISSING | Friday Jumuah iqamah; real tomorrow/week calculation |
| MISSING | Automated update of iqamah offsets (manual monthly) |
| DRIFT | Snooze 10 m (button) vs 5 min (code); spec says row = adhan |
| RISK | Masjid name + lat/lon in a public repo |

---

## 7. Decisions for the user

1. **Planner input:** read the conf directly, or add `timetrack salah next --json` (adhan, iqamah, ends, buffer)? *Recommend the JSON command; local only, honours timetrack's no-egress rule.*
2. **Buffer default:** 15 min before iqamah, 25 min after? Where does it live: `habits.toml` `[salah]`?
3. **Un-stub the buttons?** Salah mode and Snooze need a write path, against "read-only by the board". Approve per button.
4. **Jumuah:** add a Friday iqamah line to `iqamah.conf` syntax?
5. **Public repo:** move lat/lon, city and masjid name to hand-copied private config (like `work.conf`) and add a lint rule?
6. **Future days:** compute week-ahead adhan times from `adhanpy` so the weekly planner can lay out blocks around prayers.
