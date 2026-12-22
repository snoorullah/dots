# Tools: one recommendation

Date: 2026-12-23. Combines `tools-access.md`, `tools-store.md`, `tools-intake.md`, `tools-workflow.md` and `tools-bots.md`. Replaces `stack-pick.md`.
**Research only. Nothing has been installed, built or run.**

> **Pick: a sandbox, a small database and our own program between them. Few outside tools.**

## 1. The parts

```mermaid
flowchart TB
  subgraph BOX[Sandbox: no logins, no network]
    AG[Leads and bots: Claude Code or pi]
  end
  subgraph CORE[Our program]
    BR[Broker: checks the grant, runs the read]
    ST[Encrypted record store]
    RD[Orchestrator: workflows, schedules, readers]
  end
  subgraph YOU[Only you]
    CO[Inbox: approvals, questions, reviews]
    WK[Weekly page]
  end
  subgraph SYS[External systems, read by our program only]
    W1[Wave 1: ERP, Sentinel, Entra, Azure and Arc, GitHub, cluster]
    W2[Wave 2: Sophos, Zabbix, Cloudflare, GLPI, Slack admin, Linear, Proxmox, Forgejo]
    W3[Wave 3: PIM, Intune, Defender and Purview settings]
    W4[Wave 4: databases, HR, switches, iDRAC, domain controllers, vendor portals]
  end
  AG -->|asks| BR
  BR -->|answers| AG
  BR --> ST
  BR -->|allowed reads| SYS
  RD -->|scheduled| SYS
  RD --> ST
  ST --> WK
  CO --> ST
```

| Job | Use | Instead of | Why |
|---|---|---|---|
| Keep agents away from your logins | one container per run (D21, `containers.md`); `bwrap` 0.12 or newer as fallback | `nono` | `nono` lists two serious holes with no released fix, and can't end access per task |
| Decide each request | our broker | an MCP gateway | gateways don't see shell commands |
| Store records | SQLite, encrypted, one file per label set | `loreweave` | `loreweave` lets a model write facts directly |
| Read the first systems | `az`, `gh`, `kubectl`, ERP web API | extra connectors | already here, and Sentinel also brings events from Defender, Purview, Intune, Mimecast and others |
| Run bots, schedules and workflows | DBOS, a Python library inside our program: `bots-and-workflows.md` | separate readers and timers, or a workflow server | it carries on after a crash and can wait days for you, with no extra server |
| Talk to you | one lead agent per project | many agents asking you | you never deal with the bots behind it |
| Everything that needs you | one inbox for all projects: approvals, questions, reviews, results | messages in many panes | short, joined and in batches |
| High-impact approvals | the inbox, plus your password | the review pane | any agent under your account can fake a pane answer |

**All systems and their services:** `external-systems.md`, with what is readable today and the order.

## 2. What we write ourselves

1. The broker, with a fixed list of allowed reads, grants and the action log.
2. The store: strict record types, two times, doubt, labels, removal.
3. One reader per system, which proves that it saw everything.
4. The bot launcher, the project leads, the inbox and the weekly page.

This is more of our own code than the first plan had. No tool reviewed covers labels, doubt and per-task grants.

## 3. Problems found

| Problem | Answer |
|---|---|
| The `bwrap` on this PC (0.9.0) has a known hole, and Ubuntu withdrew the fix | A separate newer copy, only for this. **It needs one root step:** a nix copy of 0.12.0 fails on this PC (`setting up uid map: Permission denied`, tested 23 Dec) until it gets its own AppArmor profile |
| Your Entra and group PIM roles can't be read with the current login | Start with Azure roles, and Entra changes from the logs. A full list needs a new app and admin approval, so later |
| Agents started outside the sandbox keep your full access, today's sessions included | The broker limits only agents started through it. Move work over one kind at a time |
| A read can still expose a secret | Allow exact commands, never "all reads" |
| What an agent reads goes to its model provider | Same as today for Claude. Other models get no company data |
| Whether Claude Code and pi work fully inside this sandbox is unknown | Test it before writing anything else |

## 4. Build order

Each step stops if its test fails.

| Step | Build | Passes when | Needs you |
|---|---|---|---|
| 1 | Sandbox and a pretend broker, with fake data | nine checks pass: no logins, no network, access ends on time, the log can't be edited, a planted link does nothing | nothing |
| 2 | Claude Code and pi inside it | both work, and a broken check blocks the call | maybe a separate model login |
| 3 | The store, with made-up records | hidden records can't be detected, and a removed record is gone | nothing |
| 4 | Orchestrator with fake bots, inbox and separate system account | work survives a crash, five equal questions become one item, stop works in 10 seconds, and a faked approval fails | your password, and the announcement before admin changes |
| 5 | Wave 1 readers, starting with ERP and Azure, read-only | counts match the live systems, and 20 of 20 ticket questions with known answers come out right on a frozen snapshot | logins for the separate account |
| 6 | One project lead with one real ticket, end to end | you talk only to the lead, and get claim, evidence, age and verdict | your review |
| 7 | Weekly page | same records give the same numbers | 10 minutes a week |
| 8 | First writes, one kind of action at a time | everything in `writes-and-trust.md` exists, an edited action needs a new approval, and an undo works | your approval for each write |

**No real company data enters before step 4 passes.**
