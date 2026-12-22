# Owner decisions, 2026-12-22

| # | Question | Decision by the owner | What it means for the design |
|---|---|---|---|
| D1 | A record the agent cannot see makes a fact doubtful | "that record must be allowed and given access to." | The agent gets read access to that record, for that task only, within the owner's own rights, and the grant is logged. No hidden doubt and no silent "normal" answer. Secret values are still never stored or served. |
| D2 | Emergency containment while facts are in doubt | No, re-check first | The report's FR-33 is rejected. Every change needs a fresh reading first, so re-reads needed for an incident go to the front of the queue. |
| D3 | How long accepted findings are kept | Forever | Accepted verdicts are never deleted. Raw logs behind them still follow their own schedule. |
| D4 | Size of the first version | 21 types, read-only | The 15 drafted types plus `run`, `agent_grant`, `decision`, `system_rule`, `source_profile`, `coverage`. |
| D5 | Limit on access to hidden records | Automatic, daily limit | 5 records per task per day (number confirmed 2026-12-23), then the agent must ask the owner. |
| D6 | Who prepares access | "the agent who decides what this agent should get access to should be better and give those accesses beforehand." | A planner prepares the task's read access before it starts. A program checks each item and writes the grants. D1 and D5 become the fallback. |
| D7 | Removing leaked secrets and personal data from kept findings | Secrets yes, personal ask | Secrets go at once. Personal data needs the owner's approval per case. Both leave a log line without content. |
| D8 | Security and personal copies on the owner's PC | Encrypted, cited rows only | Only the rows a finding relies on. |
| D9 | What counts as the owner's decision | Only ones the owner confirms | Agents may draft. Chat text is not a decision by itself. |
| D12 | May a ticket's text widen an agent's access | Yes, within my rights | Read access named only in a ticket's text is granted if the owner's rights cover it. It is quoted, logged and shown in the daily list. |
| D13 | How narrow security and personal access must be | Whole categories | The planner may grant all security or all personal records for a task, within the owner's rights, read-only. |
| D14 | A stop where D12 and D13 combine | Ask me | If ticket text alone asks for a whole security or personal category, the agent waits for the owner's yes. |
| D15 | Is the design approved | Approved, 2026-12-23 | The paper design stands. Tools research may start. Building still waits for the owner's "start". |
| D16 | Is everything approved | "everythi is approved and subject to performance, so we need tracking with weekly review of how this system is working so we can revisit and optimize and fix this later too." | All of D1 to D15 stand, on condition that they perform. A weekly review is part of the first version (`weekly-review.md`). |
| D17 | How are the other systems read and the work run | "nope, I want an orchestration, sheduling, and grok-bot like bots, and long running agents with schedules and automations, and workflows system." | One system runs named long-lived bots, schedules, triggers and workflows. Readers are steps inside it, not separate tools. Requirements: `bots-and-workflows.md`. |
| D18 | How do bots reach the owner | "I don't want to communicat with 100 agents everyday, I need a place for permissions, questions, or reviews or whatever. per one project, I only talk to one agent the rest is yours to design." | One lead agent per project, and one inbox for all projects. All other bots work behind the leads. Leads can't approve. |
| D19 | Which systems are left out | "remove hyprDX for today", "remove finances." | On-prem monitoring is on hold until its new design. Finance systems are out of scope. |
| D20 | How does this fit the factory | "for factory, I'm imagining something better and more fitting than herdr. one place for all my work. literally." and "have the factory built so we can later merge this into factory." | This design merges into the factory. The screen is the factory's native desktop app, not `herdr`. Ten differences are listed in `factory-handoff/`. |
| D21 | Portable | "I want everything to be portable. so containerized system." | Services and agent runs are containers. Data and keys stay out of images. Details and open tests in `containers.md`. |
| D22 | What silence may approve | Small, undoable actions only | Bigger requests expire as no. Access requests and doubtful facts always wait. |
| D23 | When company work starts | "Read/Write with me in approvals, it gains autonomy with trust" | Changes D4: writes are in scope, each approved by the owner. Reading is still built and tested first. `writes-and-trust.md`. |
| D24 | What runs in containers | "Everything, including the bench sandbox." | Told to the factory session. Bench runs before and after form two series. |
| D25 | May the service listen beyond this PC | Loopback only now | Told to the factory session. The API is authenticated from the start, so a phone can come later. |
| D26 | Stop reasons | Add `cancelled`, nine in total | Told to the factory session. Details: `owner_stop`, `access_ended`. |
| D27 | Where this work sits | Its own third plan, named `work-intelligence` | Told to the factory session. |

## Defaults the owner was told and has not objected to

| # | Default |
|---|---|
| D10 | Settling and delivery delays are measured per system, not guessed |
| D11 | A one-off answer in a report may be 26 h old, or 1 h for ticket status |
