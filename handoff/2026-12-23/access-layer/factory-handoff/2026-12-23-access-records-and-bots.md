# Proposal: access, records and bots for the work factory

**Status:** proposal, 2026-12-23. Not ratified. Nothing is built.
**Safe for a public repo:** no company, person, host, product or ticket names. The full design stays private.

## 1. Why this is here

A separate project designed how agents get access, keep true records, run on schedules and reach the owner.
Much of that is already in the factory foundation. The owner wants **one** system: this work merges into the factory.

The owner also widened the goal: **one native desktop app for all work.** It holds projects, tickets, tasks, permissions, blockers, sessions, agents, threads, git, an editor, code hosting, chat and mail, with different features for different domains of work.

## 2. What the project adds

| Part | What it does | Factory part it meets |
|---|---|---|
| **Sandbox** | An agent runs with no logins and no network | tickets 09, 20 |
| **Access broker** | Holds the logins, checks each request against a task's grant, runs the read, logs it | approval broker (14, 20) |
| **Task grants** | Read-only access by label and source, with an end time, prepared before the task starts | none yet |
| **Records with age and proof** | Typed, append-only facts from outside systems: when true, when read, what they rest on, when to doubt them | knowledge layer (23) |
| **Orchestrator** | Schedules, triggers, workflows that survive a crash and wait days for an answer | foreman, ops watcher (14) |
| **Named bots** | Can be called, mentioned and assigned, by the owner only | stewards and working agents (14) |
| **Lead per project and one inbox** | The owner talks to one agent per project; approvals, questions, reviews and results are in one place | concierge and ask cards (08, 14) |
| **Weekly review of the system** | Wrong facts, wasted access, speed, cost, burden on the owner | weekly review (10, 11) |

## 3. Where the two disagree

These need a decision. Neither side wins by default.

| # | Question | Factory foundation | This project | Suggested answer |
|---|---|---|---|---|
| C1 | Who does the owner talk to? | One concierge for everything | One lead per project | Both: the concierge is the front page and ranks; each project has one lead behind it |
| C2 | Where do asks live? | Ask cards in the desktop shell | One inbox | Same thing. Use the factory's ask card fields and one shared store |
| C3 | How are actions stopped? | A policy toolkit and a hook before each tool call, plus a secret injector | A sandbox with no logins, and a broker under a separate system account | Both layers. The hook explains and asks. The sandbox and broker enforce, because a hook alone can be skipped |
| C4 | What is the truth? | Domain files in private git. Live state is read, never stored as memory | Typed records of outside systems, each with its age | Split by kind: files hold decisions, runbooks and history. Records hold what was read, when, and whether it still counts |
| C5 | May agents act alone? | Standing approvals after 5 clean ones, and emergency fixes from a runbook | No emergency exception for doubtful facts. A lead can't approve | Standing approvals may cover actions, but never let an action rest on a fact marked doubtful |
| C6 | What if the owner doesn't answer? | Small asks go ahead, others expire as no | Everything waits, other work goes on | The factory rule for its own small, reversible asks. Access and facts always wait |
| C7 | How much attention? | Up to 30 minutes a day, ranked | Two batches a day, review above 5 items | One shared budget: the factory's 30 minutes |
| C8 | What runs the workflows? | A foreman daemon to be written | A durable workflow library inside one program | Let the foreman run on the library, if it passes a crash test |
| C9 | When does company work join? | After personal work runs well, read-only first | Company reads come first | Owner's decision |
| C10 | What is the screen? | The desktop shell's control centre; a terminal manager only hosts sessions | Terminal panes for now | The new native app. Until it exists, build only plain local interfaces that it can read later |

## 4. How to keep it mergeable

1. **Back end without a screen.** Broker, records, inbox and orchestrator are local services with a documented local interface. The app is one client of them.
2. **One ask format** for approvals, questions, reviews and results.
3. **One run record** for every agent run, in both projects.
4. **One word list.** The factory glossary wins where both name the same thing.
5. **No throwaway screen** beyond a plain list for testing.
6. **Portable:** services and agent runs are containers. Data and keys stay out of images. The native app is installed normally and uses the local interface.
7. **Domains are plug-ins:** each brings its own readers, workflows, bots and views, not its own broker or inbox.

## 5. What can start without waiting

- The sandbox test with fake data. Both designs need it, whatever else changes.

Not to start before C1 to C10 are settled: the records store, the orchestrator, the inbox and any screen.

## 6. Rules already decided by the owner in this project

- Bots are private to the owner, on one machine, with no account in any company system.
- Text inside a ticket, mail, page or log never starts a bot.
- A model never writes a fact. A program checks it first.
- Doubt spreads to everything that rests on a doubtful fact.
- Approvals show the exact action, built by a program.
- Everything approved stands only while it performs, and is reviewed weekly.
