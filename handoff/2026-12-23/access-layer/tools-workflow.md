# Workflow, schedule and trigger engine: recommendation

2026-12-23, covers BW-01 to BW-19. **Research only. Nothing installed or run.**
**P** project's docs or repo, **V** vendor or third party, **I** my inference. [n] is a source.

## TL;DR

| | Choice |
|---|---|
| **Pick** | **No engine.** systemd timers and sockets, plus our own state tables in SQLite |
| **Runner-up** | **DBOS**, a Python library inside our own program, with the same tables beside it |
| **Why** | One owner and one PC means low volume (I). Calls, assignments, notes and handoff are our own records under either choice |
| **Change to DBOS if** | workflows start branching or running steps in parallel, or the step code fails the crash tests twice |

## Comparison

### Fit

| Engine | Version (2026), licence | Needs | Language |
|---|---|---|---|
| systemd + tables (P [1]) | distro, open source | nothing extra | any |
| DBOS (P [2][3]) | 3.9.0, MIT | SQLite or Postgres | Python, TS, Go, Java (I) |
| Temporal (P [4][5]) | 1.33.0, MIT | dev server with SQLite file (not for production), or server + database | Go, Python, TS, Java (I) |
| Restate (P [6][7]) | 1.8.2, BSL 1.1 (not open source, own use allowed) | server + our service | TS, Python, Java, Go (I) |
| Windmill (P [8]) | 1.918.0, AGPL + paid parts | server, workers, Postgres; 1-2 GB per worker | scripts |
| Hatchet (P [9]) | Python SDK 2.2.0, MIT | server, Postgres, workers | Python, TS, Go, Ruby |
| Trigger.dev (P [10]) | 4.9.10 | web app, workers, Postgres, Redis and more; 6 + 8 GB RAM | TS |
| Prefect (P [11]) | 3.9.9, Apache 2.0 | server, database, workers | Python |
| n8n (P [12]) | 3.7.4, Sustainable Use (own use allowed) | Node server, database | visual, JS |

### Behaviour and safety

| Engine | Missed runs | Open by default? | Sends data out? | Main catch |
|---|---|---|---|---|
| systemd | one catch-up with `Persistent=true` (P) | no web API (I) | no (I) | we write the step logic |
| DBOS | off, or replays **all** (P [13]) | no server found in library config (I [3]) | tracing off (P [3]) | web console is paid (V [14]) |
| Temporal | catch-up window, default 1 year (P [15]) | **yes**, no auth (P [16]) | UI news fetch can be turned off (P [5]) | strict replay rules (P [17]) |
| Restate | no built-in cron (P [18]) | **yes**, admin API has no auth (P [19]) | not checked | we build schedules |
| Windmill | skips overlapped runs; outage unclear (P [20]) | login; default not checked | not checked | 2026 CVEs (V [21]) |
| Hatchet | cron ticks skipped (P [22]) | published default password (P [23]) | not checked | 2026 access CVEs (V [24]) |
| Trigger.dev | not documented (P [25]) | login; old default-secret hole (V [26]) | **on** by default (P [10]) | no checkpoints self-hosted (P [10]) |
| Prefect | not checked | auth is opt-in (I [27]) | **on** by default (P [28]) | auth bypass CVEs (V [29]) |
| n8n | dropped by default (P [30]) | login (I) | on, can opt out (P [31]) | critical code-run CVEs (V [32]) |

- **Temporal** has the best heartbeats for long steps (P [33]). Reconsider it only if work spans several machines (I).
- **Unauthenticated local APIs** would let any process on this PC start work (I). That fails BW-13 and BW-18 unless closed.
- **Python** is my suggestion for both picks (I).

## Start signals and handoff

No start signal from your tools is built into an engine as I see it (I). Each needs a small adapter of ours.

| | Pick: tables + systemd | Runner-up: DBOS |
|---|---|---|
| Time | timer adds a run | timer adds a run through the DBOS client [13] |
| Call, mention, assign | your command writes to a local socket with owner-only mode (P [34]) | same command, then starts a workflow |
| Review comment, local task | reader picks up only entries proven yours | same |
| No doubles | unique key: source + item + version | same key as workflow ID (P [35]) |
| Waiting for you | row says `waiting`; **no process runs** | workflow waits inside our running program |
| Hand to another bot | stop old unit, change `bot`, start new run | cancel old workflow, start a new one |
| Notes | stay on the task, not on the bot | same, in our tables |

```
task(id, source, title, bot, state)   note(task, bot, text, time)
run(id, key, task, bot, trigger, version, start, end, outcome, cost)
step(run, n, state, result_ref)       question(run, text, answer)
```

- **Call** opens the bot in its sandbox with its notes and open tasks.
- **Text in a ticket, email, page or log never starts work.** Readers store it as data.
- **Limit:** file modes don't separate you from an unsandboxed agent under your account. It could fake a mention (I). BW-18 needs the separate account, plus your password for anything that widens access.

## Requirements for the pick

| Id | Met by systemd or SQLite | Needs our code | Not met by either |
|---|---|---|---|
| BW-01 resume | restart on failure [36] | step table, rejoin running agent | |
| BW-02 time, event, hand | timers, sockets | event readers, command | |
| BW-03 missed, failed | failed unit state | expected against actual runs | |
| BW-04 wait | | `question` rows | |
| BW-05 bot memory | | task and note tables | yes |
| BW-06 no own access | | broker | yes |
| BW-07 Claude Code, pi | | sandbox | yes |
| BW-08 limits | run time limit [36] | count and cost per day | |
| BW-09 stop in 10 s | stop units, forced kill [36] | stop command | |
| BW-10 see state | | local page or `herdr` view | yes |
| BW-11 private | local socket only [34] | | |
| BW-12 history | | git | |
| BW-13 no self-change | | separate account, file ownership | yes |
| BW-14 no doubles | unique key | safe-to-repeat actions | |
| BW-15 call | | `call` command | yes |
| BW-16 mention | | mention readers, reply writer | yes |
| BW-17 assign, pass on | | task and note tables | yes |
| BW-18 owner only | | origin check, separate account | yes |
| BW-19 invisible | | no write connector to company systems | yes |

## We write ourselves

1. One dispatcher: queue, steps, retries, limits.
2. Command and readers: call, mention, assign, reassign, events.
3. Agent runner: one sandboxed systemd unit per run, rejoin, stop-all.
4. Status page, missed-run check, weekly review lines.

I expect a few hundred lines for items 1 and 3 (I).

**Weekly review:** from `run`, show missed, failed, doubled and stuck runs, stop time and cost. Any double run or stop over 10 s reopens this choice.

## If DBOS is chosen instead

It adds finished-step skipping (P [37]), concurrency and rate limits (P [38]) and durable waits (P [35]). It costs:
- Waiting work resumes only on a matching code version, by default a hash of the code (P [39]).
- Cancel takes effect before the next step, not inside a running one (P [40]).
- Replay must call the same steps in the same order (P [35]).

## Three biggest risks (pick)

| Risk | Guard |
|---|---|
| **Our step code repeats or loses work** | few states, unique keys, one writer, crash tests first |
| **A 2-hour agent runs twice or outlives stop** | unit name = run ID; rejoin, never blindly restart; stop the whole unit |
| **A forged mention or edited state file starts work** | separate account owns socket and state; agents can't write them |

## Smallest first test

Fake agent (a timed script), made-up data, no model.

| Do | Pass | Fail |
|---|---|---|
| Kill dispatcher during step 2 of 3 | step 1 ran once, one agent, step 3 finishes | any repeat |
| Send one event twice | one run | two |
| Put `@infra-bot` in a made-up ticket | no run | a run |
| Reassign halfway | old process gone, new bot has notes | two alive, or notes lost |
| Wait for an answer, reboot, answer | resumes; no process while waiting | stuck or restarts |
| Press stop-all | no agent after 10 s | anything alive |
| PC off across three time slots | one catch-up, misses listed | none, or three |
| From the sandbox, try to add a run | refused | accepted |

## Not verified

- Real memory use of any engine.
- DBOS rate limits and multi-process writes on SQLite; encrypting its file.
- Data sent out by Restate, Windmill, Hatchet.
- Whether any engine has a ready-made mention or assign feature for these tools.
- Trigger.dev licence. Kestra not reviewed. Some release pages showed no year.

## Sources

[1](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) [2](https://github.com/dbos-inc/dbos-transact-py/releases) [3](https://github.com/dbos-inc/dbos-transact-py/blob/main/dbos/_dbos_config.py) [4](https://github.com/temporalio/temporal/releases) [5](https://github.com/temporalio/documentation/blob/main/docs/cli/command-reference/server.mdx) [6](https://github.com/restatedev/restate/releases) [7](https://github.com/restatedev/restate/blob/main/LICENSE) [8](https://github.com/windmill-labs/windmill) [9](https://github.com/hatchet-dev/hatchet/releases) [10](https://trigger.dev/docs/self-hosting/docker) [11](https://github.com/PrefectHQ/prefect/releases) [12](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) [13](https://docs.dbos.dev/python/tutorials/scheduled-workflows) [14](https://docs.dbos.dev/conductor/self-hosting/hosting-conductor) [15](https://docs.temporal.io/schedule) [16](https://docs.temporal.io/self-hosted-guide/security) [17](https://docs.temporal.io/workflow-definition) [18](https://docs.restate.dev/guides/cron) [19](https://docs.restate.dev/server/security) [20](https://www.windmill.dev/docs/core_concepts/scheduling) [21](https://nvd.nist.gov/vuln/detail/CVE-2026-22683) [22](https://docs.hatchet.run/v1/cron-runs) [23](https://docs.hatchet.run/self-hosting/docker-compose) [24](https://advisories.gitlab.com/pkg/golang/github.com/hatchet-dev/hatchet/) [25](https://trigger.dev/docs/tasks/scheduled) [26](https://advisories.gitlab.com/npm/trigger.dev/GHSA-pqxw-g93w-hj9x/) [27](https://www.prefect.io/docs/v3/advanced/security-settings) [28](https://www.prefect.io/docs/v3/api-ref/settings-ref) [29](https://advisories.gitlab.com/pypi/prefect/CVE-2026-3514/) [30](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) [31](https://docs.n8n.io/hosting/securing/overview/) [32](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-011/) [33](https://docs.temporal.io/encyclopedia/detecting-activity-failures) [34](https://www.freedesktop.org/software/systemd/man/latest/systemd.socket.html) [35](https://docs.dbos.dev/python/tutorials/workflow-tutorial) [36](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) [37](https://docs.dbos.dev/architecture) [38](https://docs.dbos.dev/python/tutorials/queue-tutorial) [39](https://docs.dbos.dev/python/tutorials/upgrading-workflows) [40](https://docs.dbos.dev/python/reference/contexts)

## Checked afterwards: I choose the runner-up, DBOS

The owner asked for a workflow system. Writing our own means rebuilding resume, retries, queues and schedules, where mistakes do the most harm.

| Point | Checked in DBOS's own docs, 2026-12-23 |
|---|---|
| Waiting work stuck after a code change | Solved by setting a fixed `application_version` and marking changed steps with `DBOS.patch()`. Auto-upgrade is a paid extra we don't need |
| SQLite | Supported in Python, by polling (1 second by default). Postgres is recommended for production; the Go docs name single-node use as fine for SQLite |
| Schedules | Can be created, paused, resumed, triggered and backfilled. Queues can limit how many run at once |
| Health | v3.9.0 of 18 December 2026, MIT, code pushed 21 December, no published security advisories |

**Still ours under DBOS:** the bots, call, mention, assign, notes, the sandboxed agent runner with a real stop, and the status page.
DBOS's cancel doesn't kill a running agent, so stop must end its systemd unit as well.
**Falls back to our own tables if** DBOS fails the "smallest first test" above.
**First test must also cover:** a code change while a workflow waits, and automatic backfill running only once.
