# L10: timetrack and dots-overview, daemons, DBs, contracts

Read-only map. Paths are relative to `/home/snoorullah/.local/share/chezmoi` unless absolute.
Live facts checked 2026-12-04 ~09:40 IST.

> **Headline:** timetrack already stores human vs agent minutes per ticket
> (`clock_event` runs) and `dots-overview` already stores tokens per ticket.
> Nothing joins the two. Every ERP path is read-only. No calendar writer exists.

---

## 1. TL;DR

1. **Working today:** clockd, presence, salah enforcement, focus log, term attribution, vault, close engine, overview fast cycle, agent token metrics.
2. **Not wired:** ERP mirror (`erp` state `off`), calendar events, focus timer beyond 25 min, any ERP write.
3. **Two sources of "minutes per ticket"** exist; `ticket_minutes` table is empty (0 rows).
4. **Local-only wall** is enforced by tests, not by convention.

---

## 2. timetrack daemons (package `nix/pkgs/timetrack/timetrack/`)

| piece | file | role | status |
|---|---|---|---|
| `clockd` | `clockd.py:73,499` | herdr socket to `clock_event` rows, `Restart=always`, `WatchdogSec=120` | WORKS, active |
| presence | `presence.py:50-111` | `human_active` = AW not-afk or hotkey or window; unknown reads as NOT present | WORKS |
| salah | `salah.py:1-35,284` | ask, armed warning, lock; strikes; `sweep` auto-qaza | WORKS |
| budget | `budget.py:17-18` | max 2 blocking prompts/h, 8/day; salah and away exempt | WORKS |
| `calendar_` | `calendar_.py:15-27` | NOT a calendar: seeds `day_class` (working/weekend/holiday) for payroll target | WORKS, misnamed |
| focuslog | `focuslog.py` | herdr pane focus to `focus_span` | WORKS (5139 rows) |
| termclass | `termclass.py:1-40` | joins span to ticket: session, token, branch, repo, llm, title | WORKS (5129 segments) |
| away | `away.py:1-20` | on-return picker, lock-with-reason | WORKS, active |
| login | `login.py:1-14` | missing-day ask, 12:00 habit, weekly target toast | WORKS |
| health | `health.py:1-12` | dose + h1/h3/h6/wrap check-ins | WORKS |
| hotkey | `hotkey.py:1-20` | manual work interval, overlap-guarded | WORKS |
| attest | `attest.py:1-20` | spool drain into `attest` rows | WORKS |
| vault | `vault.py:1-12` | Obsidian timesheet two-way sync | WORKS, `.path` unit active |
| close / closing | `close.py:1-12`, `closing.py` | month-close blocker list; never freezes | WORKS; PR3 tab in flight |
| deadman | `timetrack-deadman.timer` | reaps wedged blocking panel every 30 s | WORKS |
| `timetrack-logind` | `logind/timetrack-logind.py` | lock/suspend capture | WORKS, active |

### clockd design notes

- Blocks on socket, stamps time on read (`clockd.py:6-11`).
- Daemon is a cache; numbers recomputed from `clock_event` (`clockd.py:1-5`).
- Quiet close at 150 min, back-dated (`clockd.py:46-52`).
- Race recoveries R1..R10 documented `clockd.py:12-25`.
- Focus logging wrapped so it cannot take the clock down (R10, `clockd.py:117-129`).

### Salah scheduling (relevant to timeblocks)

| fact | cite |
|---|---|
| Schedule parsed from `~/.config/adhd/prayer-times.conf`, iqamah plus `ends HH:MM` | `salah.py:152-185` |
| Live conf: Dhuhr 13:30 (ends 16:05), Asr 17:15 (ends 17:41), Maghrib 17:46, Isha 19:12 | `~/.config/adhd/prayer-times.conf` |
| Regenerated daily 00:05 offline (adhanpy, Hanafi/Karachi) | `adhd-prayer-times.timer`, `nix/pkgs/adhanpy.nix` |
| Nudge timers re-armed daily 00:12, one transient timer per prayer | `adhd-salah-schedule.timer`, live `list-timers` |
| Locks only inside a work session; away prayers never auto-qaza | `salah.py:11-20` |
| 3 escaped locks in 7 days pauses locking a week | `salah.py:28-33`, `salah_pause` table |
| `adhd-focus.sh` is a Flowtime count-up, nudge at 90 min, next-prayer aware | `home/private_dot_local/private_bin/executable_adhd-focus.sh:1-40` |
| The overview focus timer is separate and fixed at 25 min | `nowstate.py:14-15,23-30` |

> Two focus systems coexist: `adhd-focus.sh` (prayer-aware, bash, taskwarrior) and
> `dots-overview focus` (25 min, persists `focus.json`). The shell reads the second.

---

## 3. Databases

Both in `~/.local/share/timetrack/`. Single connection module `dbs.py:1-49`.
`assert_single_database` blocks ATTACH (`dbs.py:42-49`), so the split holds.

### 3a. `work.db` (user_version 6, "payroll file")

| table / view | purpose | live rows | cite |
|---|---|---|---|
| `clock_event` | append-only ledger; kinds `session_open/close`, `run_start/stop`, `grace_*`, `ticket_bind`, `deduction_*`, `attest` | 853 (144 carry a ticket) | `migrate.py:20-47` |
| `work_session` | login-to-logout day; owns `attendance_day` | 68 | `migrate.py:52-63` |
| `deduction` | breaks: salah, lunch, washroom, misc, call_personal | 140 | `migrate.py:66-78` |
| `ticket_minutes` | per ticket per day: `minutes`, `human_minutes`, `agent_minutes` | **0 (empty)** | `migrate.py:82-93` |
| `day_class` | target denominator per day | 92 | `migrate.py:95-107` |
| `monthly_submission` | frozen month, immutable, digest-pinned | 1 | `migrate.py:109-121` |
| `day_edit`, `day_edit_log` | Obsidian overrides, per field | n/a | `migrate.py:646-677` |
| views | `v_run_interval`, `v_day_span`, `v_day_deduction`, `v_day_worked` | n/a | `migrate.py:301-340,680-770` |
| gone | `egress_field` dropped: "nothing leaves this machine" | n/a | `migrate.py:324-335` |

`work_session` gives the "day = login to logout" rule (memory: day-is-a-session).
`clock_event.actor` is `human|agent|system` (`migrate.py:41`), so human vs agent is a column.
`actor_ref` is opaque `slot:N`, never a pane title (`migrate.py:28-30`).

### 3b. `private.db` (user_version 9)

| table | purpose | live rows | cite |
|---|---|---|---|
| `focus_span` | one row per uninterrupted pane focus; has `agent_session`, `ticket_token`, `cwd`, labels | 5139 | `migrate.py:414-430` |
| `term_segment` | derived per-day segments, `labelled_by` rung, verdict work/delegated/unproductive | 5129 | `migrate.py:431-450` |
| `term_day` | per day, ref, project, agent_name, verdict, seconds | 309 | `migrate.py:451-461` |
| `term_label_cache` | local-LLM label cache | n/a | `migrate.py:462-467` |
| `web_domain_day`, `web_ticket_day`, `web_visit`, `web_label_cache` | browser time, domain and ticket id only | 40 (ticket_day) | `migrate.py:341-410` |
| `salah_log` | one row per prayer per day; enforcement and status enums | 186 | `migrate.py:478-498` |
| `salah_pause` | strike pauses | n/a | `migrate.py:499-503` |
| `med_dose`, `health_checkpoint` | health | n/a | `migrate.py:504-520` |
| `login_log`, `prompt_log` | login habit, D21 prompt budget | 33 (prompt_log) | `migrate.py:521-540` |
| `away_label`, `untracked_claim`, `logout`, `day_note`, `carry_forward` | break labels, promotion queue | 60 (away_label) | `migrate.py:566-590,363,183-195` |

Rule: pane titles, cwds, prompts and health never reach `work.db` (`migrate.py:405-413`, `docs/overview-tracking.md:~175`).

### 3c. Other local state (not DBs)

| file | writer | content |
|---|---|---|
| `~/.local/share/timetrack/clock.json` | clockd | what the daemon believes (`clockd.py:44`) |
| `.../close.json` | `timetrack close --refresh` | month blockers; schema in `docs/contracts/close.schema.json` |
| `.../events/logind.jsonl` | timetrack-logind | lock/suspend |
| `~/.local/state/dots-overview/sessions.jsonl` | `dots-track-hook` | Claude session, pane, ticket (read by termclass, `config.py:SESSIONS_JSONL`) |
| `.../focus.json` | `dots-overview focus` | focus timer state (`nowstate.py:14`) |
| `.../erp-mcp-spend.json` | `sources_erp.reserve_mcp` | ERP model-run cap: 8 runs, $0.30 a day (`sources_erp.py:127-146`) |

---

## 4. systemd units

Units in `home/private_dot_config/systemd/private_user/`. Enable logic in
`.chezmoiscripts/run_onchange_after_24-systemd.sh.tmpl:50-80`.

| unit | schedule | live state | notes |
|---|---|---|---|
| `timetrack-clockd.service` | always, `WatchdogSec=120` | active | gated by `.timetrack` chezmoi flag and binary present |
| `timetrack-logind.service` | always | active | same gate |
| `timetrack-away.service` | always | active | after deadman |
| `timetrack-deadman.timer` | every 30 s | active | must start before any panel |
| `timetrack-vault.path` | on Timesheet change | active | runs `timetrack vault sync` |
| `dots-ops-timetrack-live.timer` | every 5 min | active | AW refresh of today |
| `dots-ops-timetrack-capture.timer` | hourly | active | not behind `.timetrack` (`24-systemd:54-57`) |
| `dots-overview-fast.timer` | 60 s | active | runs ingest, local, attention, metrics (`dots-overview-fast.service`) |
| `dots-overview-report.timer` | 23:50 daily, Persistent | active | daily brief |
| `dots-ops-overview-sync.timer` | hourly, Persistent | active | GitHub + ERP + detect; see 6 |
| `adhd-prayer-times.timer` | 00:05 daily | active | offline adhanpy |
| `adhd-salah-schedule.timer` | 00:12 daily | active | arms 4 transient nudge timers |
| `dots-notifylog.service` | always | enabled | feeds attention |

Removed: `timetrack-rollup.timer`, `timetrack-sync.timer` disabled on apply (`24-systemd:78`).

---

## 5. JSON contracts (`docs/contracts/`)

| file | writer | reader | note |
|---|---|---|---|
| `now.schema.json` | `dots-overview ingest/focus` | bar | task, agent, focus, clock. **Single `task`** (live: one task) |
| `activity.schema.json` | `dots-overview local` | Time tab | byRef/byProject/byApp/byAgent in seconds |
| `attention.schema.json` | `dots-overview attention` | Waiting panel | items, counts, per-source health |
| `heatmap.schema.json` | `dots-overview local` | overview | 119 days |
| `mirror.schema.json` | `dots-overview sync` | overview | refs, urls, open/closed |
| `meta.schema.json` | all | doctor | writer, timing, errors |
| `metrics.schema.json` | `dots-overview metrics` | Time tab | days, periods, improve, zones, screen, health, reminders |
| `agent-metrics.schema.json` | `dots-overview` (`agent_metrics.py`) | agents view | tokens, cost, per day/agent/ticket/model |
| `away.schema.json` | timetrack away | shell | gap state |
| `close.schema.json` + `close-json.md` | `timetrack close --refresh` | Close sub-tab | "Egress: none" (`close-json.md:9`) |
| `tokens.schema.json` | dots-theme | shell | colour tokens, NOT token spend |
| `qml-api.md` | n/a | shell | QML contract v1 |

`calendar.json` (v1) is read by `calendar/CalendarDoc.qml:11` and `calendar/js/Cal.js:6`
but **nothing in repo writes it** (grep found only readers and specs). Live file absent.

Files are `v:1`, atomic, mode 0600, dir 0700 (`docs/overview-tracking.md:~20`).
Live state dir: `~/.local/state/dots-overview/`.

---

## 6. What `dots-overview` mirrors

Package `nix/pkgs/dots-overview/dots_overview/`, 6185 lines, pure stdlib (`default.nix:1-12`).

```
GitHub (gh search, read only)  ──┐
ERP (token GET or `claude -p`)  ─┼─> sync.py:ensure()  ─> Taskwarrior task (ref UDA, +mirror)
                                 │                       └─> mirror.json
detect.py  ── reads source ──> `task done` locally only (sync.py:close_gone)
```

| fact | cite |
|---|---|
| Idempotency key is `ref`; second run creates nothing | `sync.py:1-5,14-27` |
| Tags `+mirror`, `+work`, `+attn` (review, mention, hd, todo, task) | `sync.py:12,19-22` |
| ERP doctypes mirrored: `ToDo`, `HD Ticket`, `Task` | `sources_erp.py:31-35` |
| ERP has "no POST, PUT or DELETE anywhere" | `sources_erp.py:11-12` |
| mcp mode: `claude -p`, model `haiku`, deny-list required, 8 runs / $0.30 a day cap | `sources_erp.py:127-146,167-181` |
| GitHub: no write verbs, tests grep for them; max 6 searches a cycle | `sources_gh.py:1-9,19-22` |
| Closing is local only; list shrunk under 50% closes nothing | `sync.py:62-85` |
| Hourly job adds `--erp-mcp` only every 14400 s | `home/private_dot_local/lib/dots-ops/jobs/overview-sync.sh:13-21` |

### Live state

| item | value |
|---|---|
| `ERP_MODE` | `mcp` (`~/.config/dots-work/work.conf`) |
| ERP source state | `off`: "mcp mode needs the explicit --erp-mcp flag" (`sync-status.json`) |
| GitHub source state | `ok` |
| mirror.json | 871 refs: 668 erp, 203 gh (ERP refs are stale from earlier runs) |
| attention | 43 total, 4 waiting, 2 failed, 1 ops job failing |

> ERP mirror last ran on a 4 h gate; the live file shows it `off` right now. Mirror
> data is only as fresh as the last `--erp-mcp` run.

### Task discipline layer (also dots-overview)

`dots-task declare|new|switch|none|promote` binds a Claude session to one task (`docs/overview-tracking.md` section 5b; `task.py` 372 lines, `gate.py` 300 lines). Gate denies Edit/Write/Bash with no declaration. `Stop` hook asks the local Ollama model (loopback, 3 s).
`dots-overview breakdown <ref> --start` splits a ticket and dispatches an agent into a herdr workspace `Hangar` (`breakdown.py`, `launch.py`; doc section 5c).

---

## 7. Where human minutes per ticket already exist

| # | location | what it gives | caveat |
|---|---|---|---|
| 1 | `metrics.json` `days[].tickets[]` `{ticket, humanMin, agentOnlyMin}` | per day, top 8 | `metrics.py:325-332,38-40`; built from `clock_event` runs (`metrics_src.py:run_events`); top 8 only |
| 2 | `metrics.json` `periods.*` top tickets | week/month sums, top 6 | `metrics.py:453-461` |
| 3 | `activity.json` `byRef` `{ref, sec, title, ticket}` | attention seconds per ref, today/week/month/quarter | `activity.py:56-64`; merges clock and attention with `max` (doc 6b.6) |
| 4 | `private.db term_day` | seconds per ref, project, agent, verdict | `migrate.py:451-461`; human = no `agent_name` and verdict `work` (`termclass.py:534`) |
| 5 | `private.db web_ticket_day` | browser seconds per ticket id | subset of presence, never adds minutes |
| 6 | `work.db ticket_minutes` | designed split table | **empty**; only a fallback (`metrics.py:296-301,332-333`) |

Tokens per ticket: `agent-metrics.json` `periods.{today,week,month}.byTicket[]`,
each with `tokens{in,out,cacheWrite,cacheRead,total}`, `costUsd`, `activeMin`, `waitingMin`
(`agent_metrics.py:431-452`). Also `byAgent`, `byModel`, `prev`, `delta`.
Live: 2026-12-03 `tokens.total` 1,010,271,534, `costUsd` 606.62 (list-price estimate,
`costIsEstimate: true`, `agent_metrics.py:15-17`). Keys include `local:<hex>` refs.

> **Gap:** `byTicket` keys are Taskwarrior refs (`local:058721`); `humanMin` keys are
> `clock_event.ticket` (tokens from `ticket_bind`). Same ref space only after promotion
> to an ERP/HD id. No code joins `agent-metrics` to `metrics` per ticket.

Per-ticket budget, estimate or projection fields: **none** in any schema.

---

## 8. Local-only boundary

| rule | enforced by |
|---|---|
| timetrack opens no non-loopback URL, no network client, only AF_UNIX sockets, no curl/ssh in its scripts | `tests/locality.sh:1-30` (static plus runtime audit hook) |
| two physical DBs, no ATTACH | `dbs.py:1-49` |
| no egress table, no sync | `migrate.py:324-335` |
| public repo: no company names, secrets in `~/.config/timetrack/*.toml` | `config.py:1-7`, `tests/lint.sh` |
| dots-overview reads timetrack DBs `mode=ro` | `metrics.py` header, `metrics_src.py` |
| Ollama only on `127.0.0.1:11434` | `docs/overview-tracking.md` 5b |

**Already crossing the line today (by design):**
`dots-overview` ERP mcp mode spawns `claude -p` with ERP read tools. It reads ERP, it sends
no timetrack data. `agent_metrics.py` reads Claude transcripts locally (usage fields only).

---

## 9. Works vs stub vs missing

| area | state | evidence |
|---|---|---|
| Live clock, presence, salah, break asks | WORKS | units active; tables populated |
| Human/agent split | WORKS via `clock_event`; `ticket_minutes` unused | 0 rows |
| Token and cost per ticket/agent/model | WORKS (estimates) | `agent-metrics.json` live |
| Estimates, budgets, throttle, daily/weekly limits | MISSING | no field in schemas; only ERP-run cap exists (`sources_erp.py:127`) |
| Prediction tuning loop | MISSING | nothing found |
| ERP mirror | PARTIAL: read-only, stale, `off` now | `sync-status.json` |
| ERP write (task, comment, time) | MISSING by design | `sources_erp.py:11-12`; `docs/overview-tracking.md:5` |
| Linear | MISSING | no module, no UDA |
| Calendar events | MISSING writer; reader stubbed | `CalendarPanel.qml:101,432-433` `stub: true` |
| Focus time blocks with goals and salah cap | MISSING | `focus_block` fixed 25/5 (`nowstate.py:14-15`); `adhd-focus.sh` is prayer-aware but not wired to shell |
| Salah mode / Snooze 10 m / Tomorrow buttons | STUB | `barpop/SalahPanel.qml:202-205` |
| Waiting actions Snooze/Done | STUB | `barpop/WaitingPanel.qml:187-188` |
| Agent approve/deny | STUB | `barpop/AgentPanel.qml:124-125` |
| Multiple concurrent tasks in `now.json` | MISSING | schema has one `task`; live shows one |
| Task archive and link summary on completion | MISSING | `report.py` is a daily brief only |
| Day-gap ask at login (PR4) | NOT STARTED | brief |
| Close sub-tab (PR3) | IN FLIGHT | `.claude/worktrees/feat-close-tab`, untouched here |

---

## 10. Decisions this forces (for the user, not me)

1. **Join key.** Promote `local:` refs to ERP ids before tokens and minutes can be summed per ticket. Or add a ref-alias table. Pick one.
2. **Where budgets live.** `private.db` (local, consistent with the wall) vs a new `dots-overview` JSON. Recommend `private.db` for estimates and limits, since token cost is not payroll.
3. **ERP write path.** Today none. Writing time to ERP crosses constraint 2 (timetrack local only). Recommend: ERP gets only task status, token totals and PR links from `dots-overview`, never timetrack minutes. User decides if minutes may go.
4. **Calendar source.** Needs a writer for `calendar.json`; salah-aware blocks can be computed locally from `prayer-times.conf` with no new egress.
5. **One focus engine.** Retire either `adhd-focus.sh` or `nowstate.focus_cmd`; the timeblock model should own `focus.json`.
6. **`calendar_.py` rename** would avoid confusion with a real calendar.

---

## 11. Not found / unchecked

- `/home/snoorullah/.claude/plans/deep-spinning-pearl.md` does not exist; only `.pre-ingest` and `.pre-nosync` copies. Not read.
- `ticket_minutes` writer: none found in repo (empty live). Possibly dead schema.
- Quickshell Control Centre code was only grepped for stubs, not mapped (other task).
