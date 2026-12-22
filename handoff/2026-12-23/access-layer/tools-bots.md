# Bots on one PC

2026-12-23. Research only. **[P]** primary, **[V]** vendor claim, **[I]** my inference.

## TL;DR

> **Pick: our own small runner.** systemd user units, SQLite, one `bwrap` per run of `claude -p` or `pi -p`. `herdr` shows it. [I]

- **Runner-up:** `herdr-projects`, already installed. Good screen, weak rules.
- **No candidate meets BW-06, BW-13 and BW-16 as shipped.** [I]
- **Use an API key for bots** (section 4).

A bot = a folder (job, rules, memory, limits) it can only read, plus rows in our store.
No process stays up. [I]

## 1. Grok Bot

Always-on named agents with a cloud computer [V][g1].

| Feature | Verdict [I] |
|---|---|
| Per bot: rules, preferences, dated work log; a few shared facts about you [P][g2] | **Copy** |
| Routine states owner, time zone, input, output, approval line, missing source; has a Test run; example says report failure, not old data [P][g3] | **Copy** |
| Triggers: schedule, chat, code, tickets, mail, webhook, polled page [P][g4] | **Copy** polling. Webhooks break BW-11 |
| Approval card shows inputs; unattended ones expire in 30 min [P][g5] | **Copy** card. We wait days (BW-04) |
| 50 routines per bot, 5 min minimum, 300 runs/hour; excess fails [P][g4] | **Copy** caps, much lower |
| All bots share one computer and logins; "not a security boundary" [P][g6] | **Avoid** (BW-06) |
| Bot moves its own report-only routines to event triggers, then tells you [P][g7] | **Avoid** (BW-13) |
| "Always allow" saves a new rule [P][g5] | **Avoid** (BW-13) |
| Bots in Slack, and with their own email [P][g4] | **Avoid** (BW-19) |

## 2. Candidates

"Box" = fits our sandbox, no login inside. Untested.

| Name, version, licence, upkeep | Identity, memory, restart | Time and events | Claude / pi |
|---|---|---|---|
| Own runner [I] | Folder and store; resume from last step | Timers; polling | Yes / yes, untested |
| `herdr-projects` 0.2.34, MIT, commit 09-28 [P][hp] | Project folder, `MEMORY.md`; thread restart | Interval, daily, PR events. No coordinator: skipped | Yes / yes |
| Claude Code 2.1.356, active [P][cs][ca] | Named subagents with memory [P][su]; reboot stops sessions | `/loop`, 30-day expiry; cloud routines | Yes / no |
| Agent SDK, [P][sdk] | Resumable sessions | None built in [I] | Yes / no |
| OpenClaw 2026.12.18, MIT, near daily [P][oc] | Agents, Markdown memory, gateway | Cron, heartbeat, scripts [P][oca] | Both, via ACP [P][ocp] |
| Hermes 1.0.x, MIT, very active [P][hr] | Profiles, capped memory [P][hd] | Cron, webhooks, catch-up [P][hc] | Claude [P][hcc]; pi unverified |
| OpenHands Agent Canvas 1.27.0 seen, MIT [P][oh] | Server keeps history | Schedules; events need public URL [P][oha] | Both [P][ohp] |
| 5dive 0.171.3, MIT, several releases daily [P][fd] | Linux user per agent, systemd, SQLite | Cron, webhooks, heartbeat | Both |
| Dreamshift 0.6.0-beta.1, MIT, new [P][ds] | Long-running bots [V] | Scheduled chats [V] | Claude; pi not listed |
| Podiom 0.1.514, MIT [P][pd] | Named agents, durable history | Schedules, goals | Claude; no pi |

| Name | Box | Bot changes own schedule, skills, access? | Limits, stop | Data sent out; advisories |
|---|---|---|---|---|
| Own runner [I] | Designed for it | No: read-only | Ours | Model only |
| `herdr-projects` [P][hp] | No: agents keep logins [I] | **Yes** for prompt routines; commands need your approval. Guards "soft" | Thread cap; pause; `thread stop` | None found in source; not checked |
| Claude Code | `claude` yes [I] | **Yes** (`CronCreate`); `CLAUDE_CODE_DISABLE_CRON=1` stops it [P][cs] | `--max-budget-usd`; `claude daemon stop --any` | Telemetry can be off [I]; not checked |
| OpenClaw | No: sandbox off by default [P][ocs] | Owner chats can create jobs [P][ocp] | `/stop`; background services continue [P][ocx] | Telemetry not checked; **hundreds** of advisories [P][ocv] |
| Hermes | No [I] | **Yes** skills and jobs; job-from-job off by default [P][hc] | Turns unlimited by default [P][hg] | Not checked; several High [P][hv] |
| OpenHands | Docker is its route [P][oh] | Drafts, asks first [P][oha] | Not found | Consent-gated analytics, one install event before [P][oht]; one High [P][ohv] |
| 5dive | No: needs root | Likely: CLI adds recurring tasks [I] | Max task time | "No telemetry" [V]; not checked |
| Dreamshift | No: real logins, bypass mode [P][ds] | Not verified | Budgets [V] | "No telemetry" [V]; not checked |
| Podiom | No: goals run full access [P][pd] | Yes, agents create work [P][pd] | Not found | Not checked |

No "factory" design in `herdr-projects` docs. [P]

### Call, mention, assign

| Name | Call (15) | Mention (16) | Assign (17) | Only you, unseen (18, 19) [I] |
|---|---|---|---|---|
| Own runner | Build | Build | Build | Partly, see 3 |
| `herdr-projects` | Project coordinator | No | Task owner, delegate [P][hp] | Local; guard is instructions |
| Claude Code | `claude --agent name` [P][su] | `@agent-name`, inside a session only [P][su] | No queue | Local; subagent gets session's access |
| OpenClaw, Hermes | Chat or local UI | Chat channels; no local review or task route found | Task boards in parts | Company chat account would break 19 |
| OpenHands | Web UI | Slack, GitHub templates [P][ohf] | Conversations | Those templates break 19 |
| 5dive | `agent ask` [P][fd] | Phone chat | `task --assignee` [P][fd] | Local users; phone chat leaves PC |
| Dreamshift, Podiom | Chat by name | Not verified | Tasks, bots | Network access for phone apps |

## 3. How a mention wakes a bot [I]

One runner reads three sources. It starts a bot only when a line **begins** with `@name`.

| Source | Wake | Reply |
|---|---|---|
| `mdreview` comment | systemd path unit on `.mdreview/threads.jsonl`, then `mdreview pending` | `mdreview reply` by the runner |
| Local task | Poll `task export` each minute | Task annotation by the runner |
| Terminal chat | Claude prompt-submit hook enqueues; pi extension (unverified) | Answer file, shown in that pane |
| Call | `bot call name` opens a boxed session in `herdr` | In the pane |
| Assign | `bot assign name task` | State and notes on the task row |

- Do not use `mdreview watch`: it allows **one watcher per folder** [P, local run]. Your session may hold it.
- A live session must skip comments that start with `@name`, or two answer.
- Comment or task id plus text hash is the once-only key (BW-14).
- Reassign moves the task row; notes stay with the task, not the bot.
- Never scan tickets, logs, pages, bot replies, quotes or code blocks.
- **Limit:** unboxed agents under your account can write all three sources, or type into a pane. Proof of "you" needs a confirm step or a second account.

## 4. Claude terms

- Consumer Terms (08 Oct 2025) ban access by "bot, script, or otherwise", **except** with an API key or where explicitly permitted [P][ct].
- `claude -p` and Agent SDK still draw from plan limits (07 Oct 2026) [P][sup].
- Plan limits assume "ordinary, individual usage". Developers building products "should use API key authentication", and may not intermediate Claude.ai tokens [P][lc].
- **Reading:** your own light scheduled runs look allowed; always-on is grey. A broker holding your subscription token is risky. [I]
- **So:** API key in the broker. Max and Team plans include some API credit [P][sup].
- **pi:** its docs say subscription use bills as extra usage [P][pi]; the support page says third-party apps draw on plan limits. They disagree.

## 5. Requirements, for the pick [I]

| BW | Tool gives | We write | Gap |
|---|---|---|---|
| 01 | systemd restart | Step log | |
| 02 | Timers, manual start | Event pollers | Polled, not instant |
| 03 | `Persistent=true` | Missed-run check | No alert while PC is off |
| 04 | | Waiting state, no process | |
| 05 | | Bot folder, open-work list | |
| 06 | `bwrap` 0.12+ | Broker | Sessions outside keep access |
| 07 | `claude`, `pi` | Launcher | **Unproven** |
| 08 | `RuntimeMaxSec`, budget flag | Run and cost counters | |
| 09 | `systemctl stop` | `stop all` | |
| 10 | `herdr` | Status page | |
| 11 | Unix sockets | | |
| 12 | git | | |
| 13 | Read-only mounts | Proposal queue | Needs second Linux user |
| 14 | SQLite unique key | Event ids | |
| 15 | `herdr` pane | `bot call` | |
| 16 | `mdreview`, Taskwarrior, hooks | Mention reader | pi chat unverified |
| 17 | | Assign, state, hand-over | |
| 18 | Box cannot write sources | Owner-source rules | **Not met** against unboxed agents |
| 19 | No accounts needed | Nothing outward | Holds while bots only read |

**We write:** everything in column three, plus the broker (already planned).

## 6. Three risks [I]

1. **Faked call.** Another agent writes `@infra-bot`. Keep bots read-only; confirm step before any write.
2. **We keep an orchestrator.** Keep it tiny. If workflows branch, review a durable workflow engine (not reviewed here).
3. **The box may not work** with login, hooks or `pi`. Test before building.

## 7. First test

One fake bot, made-up data, a small API key cap.

| Try | Pass |
|---|---|
| Timer runs `claude -p`, then `pi -p`, in `bwrap` | Both answer; no home folder or key inside |
| `@fake-bot` comment in `mdreview` | One reply in that thread, even if the unit fires twice |
| Same words inside a quoted ticket | Nothing starts |
| Bot writes its schedule file | Refused; a proposal appears |
| Stop a long run | All processes gone within 10 s |
| Stop the timer past a due time, restart | One catch-up run, shown late |

**Pass = all six.** Fail on row 1: stop and rethink.

## Not verified

- Telemetry and advisories where marked; newest OpenHands release.
- Anything inside `bwrap`; `mdreview` comment format; pi chat mentions.
- Dreamshift and Podiom mentions; Claude Desktop schedules on Linux.

[g1]: https://grok.com/news/introducing-grok-bot
[g2]: https://docs.grok.com/grok-bot/how-grok-bot-works
[g3]: https://docs.grok.com/grok-bot/skills-routines-and-automations
[g4]: https://docs.grok.com/grok-bot/routine-triggers
[g5]: https://docs.grok.com/grok-bot/approvals-security-and-privacy
[g6]: https://docs.grok.com/grok-bot/faq
[g7]: https://docs.grok.com/grok-bot/initiative
[g8]: https://docs.grok.com/grok-bot/security/approvals-and-auto-review
[hp]: https://github.com/eliasstravik/herdr-projects/blob/main/docs/operations.md
[cs]: https://code.claude.com/docs/en/scheduled-tasks
[ca]: https://code.claude.com/docs/en/agent-view
[su]: https://code.claude.com/docs/en/sub-agents
[sdk]: https://code.claude.com/docs/en/agent-sdk/overview
[oc]: https://github.com/openclaw/openclaw/releases
[oca]: https://docs.openclaw.ai/cli/cron
[ocp]: https://docs.openclaw.ai/tools/acp-agents-setup
[ocs]: https://docs.openclaw.ai/gateway/sandboxing
[ocx]: https://docs.openclaw.ai/tools/slash-commands
[ocv]: https://github.com/openclaw/openclaw/security/advisories
[hr]: https://github.com/NousResearch/hermes-agent
[hd]: https://hermesagent.com/docs/llms-full.txt
[hc]: https://hermesagent.com/docs/user-guide/features/cron
[hcc]: https://hermesagent.com/docs/user-guide/skills/bundled/autonomous-ai-agents/autonomous-ai-agents-claude-code
[hg]: https://hermesagent.com/docs/user-guide/configuration
[hv]: https://github.com/NousResearch/hermes-agent/security/advisories
[oh]: https://docs.openhands.dev/openhands/usage/agent-canvas/setup
[ohf]: https://docs.openhands.dev/openhands/usage/agent-canvas/first-time-setup
[oha]: https://docs.openhands.dev/openhands/usage/automations/overview
[ohp]: https://docs.openhands.dev/openhands/usage/agent-canvas/acp-agents
[oht]: https://github.com/OpenHands/OpenHands/blob/main/.agents/skills/telemetry-analytics/references/guide.md
[ohv]: https://github.com/OpenHands/OpenHands/security/advisories
[fd]: https://github.com/5dive-ai/5dive
[ds]: https://github.com/dreamshiftdev/dreamshift
[pd]: https://github.com/Podiom/Podiom
[ct]: https://www.anthropic.com/legal/consumer-terms
[sup]: https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan
[lc]: https://code.claude.com/docs/en/legal-and-compliance
[pi]: https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/providers.md
