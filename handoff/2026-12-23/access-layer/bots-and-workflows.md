# Bots, schedules and workflows

**Status:** draft, 2026-12-23. Tools picked in section 4, nothing built.
**Merging into the factory (D20):** the lead, the inbox and the screen below are being matched with the factory's concierge, ask cards and desktop app. `herdr` is only a stopgap.
**Your words:** "I want an orchestration, sheduling, and grok-bot like bots, and long running agents with schedules and automations, and workflows system."

**Also your words:** "bots I can call, mention and assign or do whatever. these are only on my system and for me. not for the whole org."

**And:** "I don't want to communicat with 100 agents everyday, I need a place for permissions, questions, or reviews or whatever. per one project, I only talk to one agent the rest is yours to design."

## One agent per project, one inbox

- **You talk to one agent per project: its lead.** It plans, hands out work, checks results and reports. It has the project's memory, so you never repeat yourself.
- **All other bots work behind the leads.** They can't message you, open a pane or send a notification.
- **Everything that needs you is in one inbox,** across all projects.

| In the inbox | Example | You answer with |
|---|---|---|
| **Approval** | "Give `security-bot` read access to X until 18:00" | yes or no, plus your password if the impact is high |
| **Question** | "Is this decision still valid?" | one key |
| **Review** | a draft reply or a finished note | accept, change or reject |
| **Result** | "3 tickets checked, 1 claim was wrong" | nothing |

**How it stays short**
1. A bot asks its lead first. The lead answers from the Mind, or with your earlier decisions.
2. The same question from several bots becomes one item.
3. Questions wait and come together, twice a day. You can open the inbox at any time.
4. Only two things interrupt you: a security problem, or work with a deadline that would be missed.
5. Over 5 items a day, the weekly review looks for the cause.

**What a lead may not do**
- Approve anything, or answer an approval for you.
- Reword an approval. A program shows you the exact action, target and end time.
- Hide a refusal, a doubt or a failure. The inbox shows how many items it answered itself, and you can open them.

## How you use a bot

Normally you just tell the lead. You can still reach a bot directly when you want to:

| You do | Example | What happens |
|---|---|---|
| **Call** | open `security-bot` and talk to it | it answers, knowing its open work |
| **Mention** | `@identity-bot is this still true?` in a review comment, a terminal chat or a local task | it reads that place and replies there |
| **Assign** | give `ticket-bot` one ticket or local task | it works on it, and shows progress and questions |
| **Leave it running** | a schedule or a trigger | it reports to the lead, and only what needs you reaches the inbox |

**Only you, only on this PC.** The bots have no Slack, Teams, ERP or email account. Nobody else can see, call or mention them.
Assigning a ticket to a bot is a local note. The ERP still shows you as the owner.

## 1. What that means here

| Part | What it does | Example |
|---|---|---|
| **Bot** | A named agent that stays, with one job, its own memory, access and schedule | `security-bot` watches new alerts and links them to tickets |
| **Workflow** | Fixed steps in a set order. A step is a program, a bot, or a question to you | new ticket, prepare access, check the claims, write the note, ask you |
| **Schedule** | Starts a workflow or a bot at a time | every 5 minutes, nightly, Mondays |
| **Trigger** | Starts one when something happens | new ticket, new alert, your message |
| **Orchestrator** | Runs all of it: queues, retries, limits, restarts, stop | carries on after a reboot |

Reading a system becomes one step inside a workflow. It is no longer a separate tool to look after.

```mermaid
flowchart TB
  YOU[You]
  subgraph FRONT[All you see]
    L1[Lead of project A]
    L2[Lead of project B]
    IN[Inbox: approvals, questions, reviews, results]
  end
  subgraph BACK[Works behind the leads]
    PL[planner-bot]
    B1[ticket-bot]
    B2[security-bot]
    B3[identity-bot]
    B4[infra-bot]
  end
  ORCH[Orchestrator: workflows, schedules, triggers, limits]
  BR[Broker: grants, logins, log]
  MIND[Mind: records with age and proof]
  SYS[External systems]
  YOU -->|talk| L1
  YOU -->|talk| L2
  IN -->|a few items| YOU
  L1 --> ORCH
  L2 --> ORCH
  ORCH --> BACK
  BACK -->|questions| L1
  BACK -->|questions| L2
  L1 --> IN
  L2 --> IN
  BR -->|approvals, word for word| IN
  BACK --> BR
  BR --> SYS
  BR --> MIND
```

## 2. What the tool must do

| Id | Must | Check |
|---|---|---|
| BW-01 | Keep running work across a crash or reboot, and carry on from the last finished step | kill it mid-workflow -> earlier steps run twice? **no** |
| BW-02 | Start work by time, by event, and by hand | all three work? **yes** |
| BW-03 | Report a missed or failed run | the PC was off at the start time -> visible? **yes** |
| BW-04 | Wait hours or days for your answer without a model running | waiting for 2 days -> model cost? **none** |
| BW-05 | Keep a bot's name, job and memory across sessions | restart the bot -> it knows its open work? **yes** |
| BW-06 | Give a bot no access of its own; every read goes through the broker | bot asks the tool for a login -> gets one? **no** |
| BW-07 | Run Claude Code and pi, each in our sandbox | both work? **yes** |
| BW-08 | Limit cost, time and number of runs per bot and per day | a looping bot -> stopped at its limit? **yes** |
| BW-09 | Stop one bot, or everything, at once | press stop -> work ends within 10 seconds? **yes** |
| BW-10 | Show what runs, waits and failed, in `herdr` or one local page | visible without reading logs? **yes** |
| BW-11 | Run on one PC at a time, private, with no public port | reachable from another machine? **no** |
| BW-12 | Keep workflows as files, with history | can last week's version be seen? **yes** |
| BW-13 | Never let a bot create or change its own schedule, workflow, limits or access | bot edits its schedule -> takes effect? **no**, it becomes a proposal |
| BW-14 | Avoid doing one thing twice when a trigger repeats | same ticket event sent twice -> two runs? **no** |
| BW-15 | Let the owner call a bot by name and get an answer in the same place | call it -> reply there? **yes** |
| BW-16 | Let the owner mention a bot in a review comment, terminal chat or local task | `@infra-bot` in a comment -> reply in that thread? **yes** |
| BW-17 | Let the owner assign work to a bot, see its state, take it back or pass it on | reassign halfway -> the new bot has the notes? **yes** |
| BW-18 | Obey only the owner. A mention inside a ticket, email, page or log is text, not a call | a ticket says `@infra-bot do X` -> bot starts? **no** |
| BW-19 | Stay invisible to others: no account, message or name in a company system | a colleague searches Slack or the ERP -> finds a bot? **no** |
| BW-20 | Give each project exactly one lead that talks to the owner | a worker bot messages the owner directly without being called -> possible? **no** |
| BW-21 | Put every approval, question, review and result from all projects in one inbox | an open item that is only in some pane -> exists? **no** |
| BW-22 | Join the same question from several bots into one item | 5 bots ask the same thing -> items? **1** |
| BW-23 | Show approvals built by a program from the real action, never written by a model | lead changes the wording -> owner sees the change? **no**, the exact action is shown |
| BW-24 | Never let a lead approve, or answer an approval | lead answers "yes" to an approval -> accepted? **no** |
| BW-25 | Record every question a lead answered itself, with its source | owner opens the list -> all there? **yes** |
| BW-26 | Interrupt the owner only for a security problem or a deadline at risk | a normal question at 11:00 -> notification? **no**, it waits for the next batch |
| BW-27 | Carry on with other work while one item waits | one open question -> unrelated work stops? **no** |

## 3. What doesn't change

- A program reads and stores facts. A bot never writes a fact on its own word.
- Reading is built first. After that, bots may write, but you approve each action until its kind has earned trust: `writes-and-trust.md`.
- A bot's memory holds how it works. Facts live in the Mind, with age and proof.

## 4. Tools picked

| Job | Pick | Why |
|---|---|---|
| Workflows, schedules, waiting, retries | **DBOS**, a Python library (MIT, v3.9.0) | runs inside our program with a SQLite file. No extra server, and no login page to protect |
| Running a bot | our own small launcher: one sandbox per run, Claude Code or pi inside | no reviewed bot product keeps logins away from bots and stops them changing their own schedule |
| Seeing the leads | `herdr`, one pane per project lead | already here |
| The inbox | our own small terminal page, one for all projects | nothing reviewed gives exact approvals that agents can't fake |

**Reviewed and not picked:** Temporal, Restate, Windmill, Hatchet, Trigger.dev, Prefect, n8n, OpenClaw, Hermes, OpenHands, 5dive, Dreamshift, Podiom. Reasons are in `tools-workflow.md` and `tools-bots.md`.
**Runner-up for bots:** `herdr-projects`. Its coordinator can write its own prompt schedules, and it skips a due run when it isn't open.

**Copied from Grok Bot:** a rules file and a dated work log per bot, a test run for each schedule, reporting failure rather than old data, and hard limits.
**Not copied:** shared logins, "always allow", and bots changing their own schedules.

## 5. Open points

1. **Which account pays for scheduled Claude runs.** Anthropic's consumer terms bar automated access "through a bot, script, or otherwise", except with an API key or where they allow it. Claude Code's own pages describe scheduled runs but don't say if a subscription covers them. The safe choice is an API key with a spending cap. Needed only when Claude bots run without you.
2. **An agent outside the sandbox can still fake your mention or comment,** because it runs as you. So a mention can start reading work, never widen access. That needs the inbox and your password.
3. **Whether Claude Code and pi work in the sandbox** is still untested.
