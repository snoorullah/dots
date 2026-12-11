# Binding Rules for the Work Factory

Research task: collect every standing rule that constrains what agents may do, with source, scope, type (hard/preference), and compliance requirement.

---

## Rules Table

| Rule | Scope | Source | Type | Compliance Requirement |
|------|-------|--------|------|------------------------|
| Long reply abandoned; break text under ~12 words, vary texture (numbered/bulleted/bold), never bare identifiers, TL;DR first | all agents | CLAUDE.md:4–73 | preference | Format all replies, PR bodies, ticket text, commits per hierarchy. Never cite `TASK-00561`; use `an ERP task (SHA-pin Actions)`. Use AskUserQuestion for every question to user. |
| Never use `claude-opus-5-5` model; when Opus needed use `claude-opus-5` explicitly | model routing | CLAUDE.md:89 | hard | Every agent() call sets `model` from tiers. Opus 5 only for risky/architectural work. Never pass forks to delegated work; use typed agent with `model` set. |
| Tier 1 (Haiku): read-only objective tasks; Tier 2 (Sonnet): implementation; Tier 3 (Opus 5): high cost/risky decisions | model routing | CLAUDE.md:102–112 | hard | Implementers default Sonnet; verifiers Haiku unless judgment needed; risky reviews Opus 5. Local models for >200-line output summary. Never let local model output reach commit/cluster unchecked. |
| ERP tracking for all company work (the company repos, cluster, vendor account) | company work | CLAUDE.md:121–129 | hard | One Task per PR pair/owner step/decision. Follow `erp-tracking` skill templates T1–T8. Bind local task with `dots-task declare/promote`. End turns with `ERP-tracked: HD NNNN` or `ERP: n/a - <reason>`. |
| `snoorullah/dots` is PUBLIC: no company names, cluster IPs, secrets, private repos in rendered output | dots | dots-public-repo-rule.md:8–32 | hard | Private things (secrets, kubeconfig, keys, company env) live outside repo; consumers discover. lint.sh enforces it. Exception: git identity (`the work address`). |
| Rendered dots output must pass lint: no forbidden path patterns, company/project IDs, private IPs, private-use Unicode glyphs | dots | tests/lint.sh:5–121 | hard | Every render must pass: no `/home/devsupreme`, `/snap/`, company names in scripts, private IPs (10./192.168/172.16+), Nerd Font glyphs except Powerline/custom font. |
| Timetrack: LOCAL-ONLY, no egress, no ERP writes ever | timetrack | timetrack-rebuild-plan.md:24 | hard | Local reads of AW/herdr/transcripts allowed. Clock gated on ticket progress, not presence. No prompt budget. Meetings offline. Never sync data upstream; monthly export via manual channel only. |
| Mail/Slack: never send for user; no SMTP AUTH; company names in unmanaged `~/.config/` only | mail | work-mail-inbox.md:13–14 | hard | Agents: read-only + draft scope. No send tools. Build from tree with every branch; never deploy mail-only (silent rollback risk). |
| I execute cluster actions (kubectl writes, merges, reboots); only Proxmox/release script out of reach | all agents | i-execute-not-hand-over.md:9–27 | hard | Do work directly. For genuine out-of-reach: report plainly once. Never print commands and wait. Still get design approval for genuine changes (design-changes-need-approval). |
| Every question to user via AskUserQuestion tool, recommended first, never text | all agents | questions-via-askuserquestion.md:11–19 | hard | Grilling/wayfinder rounds use AskUserQuestion (up to 4 per call). No text questions. |
| Design changes (shell/canvas/docs) research-only; none applied without user approval, item by item | design changes | design-changes-need-approval.md:11–16 | hard | Agents read-only on canvas/scratchpad/design/docs/~/powerhouse/design. Show recommendations as list for user to approve. User comments on artifacts still allowed. |
| User never types skill commands; I validate, critique, verdict, pick and run skill | all agents | intake-talk-validate-decide.md:20–23 | hard | Treat idea dumps as intake. One idea per table (verdict: approve/deny/iterate). Then I write goal, done-check, pick skill (the company flow skill, /poteto-mode, mattpocock), and start. |
| Control Centre Sending: user may hand Slack DMs to agent (one reply, per thread/person, click to grant) | Control Centre only | control-centre-decisions.md:11 | hard | Built rule; holds only inside Control Centre once deployed. Outside it, never-send still stands everywhere. |
| Control Centre ERP: user may triage/queue/comment/remind/update or send to agent; HR needs per-action permission, never blanket | Control Centre only | control-centre-decisions.md:12 | hard | Built rule; holds only inside Control Centre. Outside it, ERP stays read-only for agents (timetrack-rebuild-plan.md). HR extra-gated. |
| timetrack-deadman must import nothing; no Python calls, no timetrack CLI | timetrack | tests/lint.sh:63–77 | hard | Layer 2 dead-man's switch must stay IMPORT-FREE (wedge safety). Comments documenting the rule are allowed; code must not call Python or timetrack CLI. |
| timetrack-panel must print escape routes (timetrack/PANIC, hyprctl reload, systemctl stop) and require timetrack-deadman.timer before drawing | timetrack | tests/lint.sh:79–87 | hard | Layer 4 must state how to exit. RuntimeMaxSec and no_close_for milliseconds must match (checked mechanically). |
| `dots.block` is ONLY window allowed `stay_focused` in Hyprland | shell | tests/lint.sh:88–95 | hard | Any other window with `stay_focused` blocks grim/slurp (screenshots impossible). Rule has drifted back; enforce it. |
| swaync exec must use absolute paths, never `$`, `~`, or relative paths | shell | tests/lint.sh:111–118 | hard | SwayNC runs exec WITHOUT shell; expands fail silently. Failure breaks notification click-to-focus (Claude agent touchpoint failure). |
| Everything uses `~/.nix-profile` (home-manager.useUserPackages = false) | dots | tests/lint.sh:120–121 | hard | No `/etc/profiles/per-user` anywhere, even on NixOS. |
| pstack role model overrides: feature/bug/perf→Sonnet, strongest judgment→Opus, arena runners pool→opus/sonnet/haiku, default effort session | pstack | pstack-models.md:7–21 | hard | Every pstack skill respects these overrides. `model: 'claude-opus-5'` explicitly in Workflow scripts (never `opus` alias there). |

---

## Conflicts

### 1. **ERP Integration vs Local-Only Rule** (New vs Existing)

**Conflict:** 00-brief.md line 19 asks for "full ERP integration"; timetrack-rebuild-plan.md line 24 mandates "LOCAL-ONLY, no egress, no ERP writes ever."

**Type:** Mutual exclusion unless scoped

**Resolution path:** Confirm whether "fully integrated" means:
- Read-only reads from ERP to populate dashboards/projections (allowed)?
- Writes back to ERP for token tracking / task updates (forbidden)?
- If write-back needed, timetrack-rebuild-plan must be revisited per user, not unilaterally changed.

---

### 2. **Token Tracking + Expense Throttling vs Local-Only**

**Conflict:** 00-brief.md line 21 wants token expenditure tracked, projected, alerting, and throttling (daily/weekly limits); timetrack-rebuild-plan.md line 24 forbids all egress.

**Type:** Mutual exclusion unless architecture changed

**Resolution path:** Token data can be:
- Computed locally, stored locally, displayed in Control Centre (allowed, inline with local-only)?
- Or synced to ERP/external system for cross-org analysis (forbidden, violates local-only)?

If data must leave the machine for integration with org-wide token budgets, timetrack-rebuild-plan must be revisited.

---

### 3. **ERP Claude Mod Elimination + Control Centre Sending Exception** (New vs Planned)

**Conflict:** 00-brief.md line 20 wants "eliminate ERP claude mod, replace with full Agents panel"; control-centre-decisions.md line 11–12 defines sending/ERP write rules specific to the Control Centre *once built*. Current ERP mod still exists as a touchpoint.

**Type:** Sequencing; not a logic conflict

**Resolution path:** Planned Control Centre build includes Agents panel (brief aligns with plan). ERP mod is interim; it will be replaced by Control Centre. No conflict; track as separate PRs: ERP mod → Control Centre Agents panel → deprecate mod.

---

### 4. **Always-Running Assistant vs Intake-Talk-Validate-Decide**

**Conflict:** 00-brief.md line 25 wants "always-running main Claude Assistant ready at fingertips, routing queries"; intake-talk-validate-decide.md says "user never types skill commands; I validate, critique, verdict, pick and run."

**Type:** Ambiguous integration; not necessarily conflicting

**Resolution path:** These can coexist if:
- Standing assistant is a **retrieval router** (finds agents, gathers context, routes queries to me or other agents)?
- It does not make decisions or run work itself; I still validate/verdict/execute.
- Or: it is **a persistent memory/context store** that feeds my decisions (allowed)?

Needs clarification: does "ready at fingertips" mean standing in-process or on-demand spawned agent?

---

### 5. **80–90% Weekly Pre-Planning vs Ticket-Gated Timetrack**

**Conflict:** 00-brief.md line 27 wants "80–90% of weekly time pre-laid out as structured blocks"; timetrack-rebuild-plan.md line 40 says "clock is gated on ticket progress, not presence."

**Type:** Different time-tracking models

**Resolution path:** These are compatible if:
- Weekly planning blocks in Control Centre calendar reserve time by task/goal (front-end structure)?
- Timetrack clock still runs only when a work ticket advances (back-end gating)?
- Both feed the monthly export and dashboards?

Or they conflict if:
- Pre-planned blocks must time-lock and prevent other work (overrides ticket-gating)?

Clarify: does pre-planning *replace* ticket-gating or *sit alongside* it?

---

### 6. **New Asks: Naming/Conventions + Existing dots Linting**

**Conflict:** 00-brief.md line 29 wants "agents/tools/spaces have same names across everywhere, uniquely identifiable IDs, searchable"; dots-public-repo-rule.md and lint.sh enforce NO company/cluster/private names in rendered output.

**Type:** Partial; linting is narrower

**Resolution path:** No conflict if:
- Naming convention is applied *inside Control Centre* and local configs only (allowed)?
- Rendered dots scripts remain discovery-based (no hardcoded IDs)?

If the naming scheme requires publishing agent IDs, session IDs, or herdr space names into rendered scripts, it violates dots-public-repo-rule.md.

---

## Summary

**Hard rules (inviolable):** model routing (Sonnet/Opus/Haiku tiers), ERP tracking (company work only), dots public repo (no secrets/names rendered), timetrack local-only (no egress), mail never-send, design approval required, intake validation required, accessibility (AskUserQuestion always), dead-man's-switch safety (layer 2 import-free), Hyprland safety (dots.block only window with stay_focused).

**Conflicts requiring user clarification:**
1. ERP integration scope (read-only reads vs writes)?
2. Token tracking architecture (local vs egress)?
3. Standing assistant role (retrieval router vs persistent memory vs something else)?
4. Weekly pre-planning model (overrides ticket-gating or sits alongside)?
5. Naming convention publication scope (Control Centre only or in rendered scripts)?

**Non-conflicts (resolved by plan):**
- ERP mod → Control Centre Agents panel (sequencing, not logic).
