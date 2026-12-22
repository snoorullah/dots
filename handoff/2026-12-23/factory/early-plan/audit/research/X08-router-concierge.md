# X08 Router / concierge agent (external research)

Task `X08-router-concierge`. Plan only. Sonnet worker, Fable-led run.

---

## TL;DR

1. The concierge is **not an LLM with memory**. It is a thin script.
2. Script = deterministic rules first, one small-model call only for the unclear remainder.
3. Rules + memory live in files and a db, loaded fresh per summon. No transcript, ever.
4. Capture is 10 seconds: speak or type, 0-3 chips, confirm, done.
5. Scheduling is **not done at capture**. Capture lands in an inbox; a planner places it later.

> Best pattern: stateless router + files (OpenClaw "Text > Brain") + hand-off by id to specialists that already own the context.

---

## 1. Dispatch patterns compared

| Pattern | How it routes | Context to worker | Fit for concierge |
|---|---|---|---|
| Claude Agent SDK subagents | Parent LLM picks by `description`; `Agent` tool | Fresh window; only the prompt string passes | Good for the *specialists*, not the router |
| LangGraph `create_supervisor` | LLM calls generated `transfer_to_<agent>` tools | `output_mode` `full_history` or `last_message` | Same idea; heavier; Python-only dep |
| LangGraph "Router" pattern | One classify call, then fan out | Stateless: one routing call per request | **Closest match.** Cheap, explicit |
| MCP gateway / "code mode" | 2-3 meta tools: search, execute | Schemas loaded on demand | Use for *tool* sprawl, not agent routing |
| OpenClaw heartbeat/cron | Timer wakes a small checklist job | Bounded context per job | Use for the later "schedule it" phase |

### Facts that matter (read from source/docs)

- SDK subagents: "context window starts fresh... only content you pass from parent to subagent is the Agent tool's prompt string." Source: <https://code.claude.com/docs/en/agent-sdk/subagents.md>
- `AgentDefinition` has `model` (`haiku`/`sonnet`/`opus`/`inherit`), `tools`, `maxTurns`, `omitClaudeMd`, `effort`, `memory`. Same page.
- `omitClaudeMd` drops user/project CLAUDE.md from a subagent's context. That is a free token cut for a router. Same page. *(TS SDK only; Python `AgentDefinition` lacks it.)*
- Spend guard exists: `max_budget_usd` / `maxBudgetUsd` ends the query with `error_max_budget_usd`. Same page.
- Depth cap: `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, concurrency cap `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`. Same page.
- Opus 5 delegates eagerly. A router must not run on it. Same page.
- LangGraph supervisor: tools named `transfer_to_{agent_name}`; `output_mode="last_message"` trims worker output back to the final message. Source: <https://github.com/langchain-ai/langgraph-supervisor-py/blob/main/langgraph_supervisor/supervisor.py>
- LangChain comparison: Router is "stateless, each request requires an LLM routing call"; Subagents 4 model calls one-shot, Router 3, Handoffs 3. Source: <https://docs.langchain.com/oss/python/multi-agent>
- MCP lazy loading: Cloudflare "code mode" cut 52 tools / 9,400 tokens to about 600 tokens with 2 meta tools. Source: <https://dev.to/focused_dot_io/stop-eager-loading-mcp-tools-into-the-context-window-3mjl>

---

## 2. Tiny token budget per summon

### The recipe

```
summon
 ├─ 1. rules engine (no LLM)        regex / keywords / tags / chip choice
 │     └─ hit? → route, done, 0 tokens
 ├─ 2. one small-model call         only if rules miss
 │     input = rules digest + memory digest + the utterance
 │     output = strict JSON {route, tags, questions[0..3]}
 └─ 3. hand off BY ID               specialist reads its own state
```

### Budget table (target, to be measured)

| Part | Tokens | How kept small |
|---|---|---|
| Rules digest | 300-600 | Compiled table, not prose |
| Memory digest | 200-400 | Last N inbox titles + project index, one line each |
| Utterance | 20-200 | Raw capture |
| Output | under 100 | JSON schema, no explanation |
| **Total per summon** | **about 1k** | No history carried |

### Cheapness levers

| Lever | Detail | Source |
|---|---|---|
| Local model first | `llm` / `qwen3-coder:30b` already on the 4090, classifier-grade; `qwen2.5:7b-instruct-q6_K` is installed and unused | `research/L13-local-llm-tooling.md` |
| Haiku fallback | Only when local confidence is low | user routing rules |
| Prompt caching | Static rules prefix cached; read price 0.05x on Sonnet 5.5 (0.1x standard); 5 min TTL default, 1 h at 2x write | <https://platform.claude.com/docs/en/build-with-claude/prompt-caching> |
| Cache floor | Min cacheable prefix is 512 tokens on Haiku 5.5 / Sonnet 5.5 (4,096 on Haiku 4.5, 1,024 on Sonnet 5). A 400-token rules digest may sit **below** the floor; pad or skip caching | same page |
| Cache breakers | Changing tool defs, effort or thinking invalidates the cache. Freeze them | same page |
| No tools in the router | Router emits JSON; the script acts. No tool schema tokens | design |
| Session isolation | Fresh `query()` per summon; never `resume` | SDK page |

Caveat: a summon is infrequent (minutes apart at best), so the 5-minute cache will usually be cold. Caching helps bursts only. **Local model with zero cost beats caching for this workload.**

---

## 3. Memory + rules store (what OpenClaw taught)

OpenClaw-style setups agree on one rule: **"Text > Brain"**, write it to a file. Sources: <https://dev.to/rentierdigital/the-complete-openclaw-architecture-that-actually-scales-memory-cron-jobs-dashboard-and-the-5d5>, <https://gist.github.com/dazeb/369c984887053c4b2ec722302f6e0251>

| OpenClaw piece | What it is | Equivalent for concierge |
|---|---|---|
| `soul/` | Identity, behaviour, tool refs | `rules.toml` (routes, never-do list) |
| `user/` | Static prefs, timezone | existing private work config (hand-copied) |
| `daily/` | Living brief, rotated at 7 days | Inbox + today plan (read-only to router) |
| `projects/` | Active project context | Index only: id, title, owner agent |
| index file | Table of contents read first | `registry` (one line per project/agent) |
| `weekly-compaction` | Cron consolidates memory | Deterministic archive job, no LLM |
| `heartbeat` (30 min) | Small checklist job | Planner tick, see section 5 |

Lessons:

1. Index file first, bodies on demand. The router reads only the index.
2. Compaction by cron, not by the model. Their stated problem: silent LLM compaction loses data; they moved briefs to a database. Same article.
3. Cheap model for chores. That setup went Kimi/MiniMax at about 15 USD per month. Same article. *(Third-party blog, treat numbers as anecdote.)*
4. OpenClaw heartbeat/cron docs describe `activeHours` and per-job bounded context: <https://docs.openclaw.ai/gateway/heartbeat>

### Rules file shape (sketch, no private names)

```
[[route]]  match = "idea|later|someday"  to = "planner"   needs = ["project?", "size?"]
[[route]]  match = "reply|answer"        to = "inbox"     needs = ["which?"]
[[route]]  match = "bug|broken"          to = "triage"
[fallback] to = "ask-chips"            # never guess silently
[never]    send_mail = true  spend_over_budget = true
```

---

## 4. Capture UX from a keybind

### Flow

```
keybind (press)
 ├─ popup opens, mic ARMED, text box focused   ← 0 clicks
 ├─ speak OR type        (release / Enter = done)
 ├─ rules + small model → proposed card
 │     [ project chip ] [ size chip ] [ when: next week / today / someday ]
 ├─ 0-3 questions, each a chip row, skippable
 └─ one confirm line: "Add to <project> for next week?  [Enter] ok  [Esc] inbox"
```

### Rules for the UX

| Rule | Why |
|---|---|
| Capture before classify | Under 10 seconds or people stop capturing (GTD sources) |
| Max 3 questions, chips not typing | ADHD: choosing beats composing |
| `Esc` always means "just inbox it" | No lost thought, ever |
| Show the budget answer in the confirm line | "fits next week" or "over budget, parked" |
| Never block on an answer | Unanswered questions persist as an "unclarified" tag |
| Echo the transcript before submit | STT errors are caught visually |

GTD/ADHD sources: <https://commons-os.github.io/patterns/gtd-capture-system/>, <https://dev.to/richardlemon/the-two-minute-rule-i-stole-from-gtd-and-actually-kept-it>. Core claims: zero friction capture, one clarify question ("next physical action?"), zero organization at capture. *(Blog-level sources.)*

### Voice on Linux/Wayland

| Piece | Finding | Source |
|---|---|---|
| Press/release | Hyprland `bind` starts, `bindr` stops; toggle mode if release unavailable | <https://raw.githubusercontent.com/peteonrails/voxtype/main/README.md> |
| Engine | whisper.cpp; `base.en` about 142 MB, ~7x realtime on CPU, ~8% WER; `large-v3-turbo` 1.6 GB, ~4% WER | same |
| GPU | CUDA or Vulkan build; RTX 4090 makes large models near-instant | same |
| Output | `wtype`, clipboard, or pipe to a command | same |
| Other tools | `hyprwhspr`, `whisrs`, `TalkType` do the same job | <https://github.com/twidi/hyprwhspr> |

Local check on this machine: `whisper-cli`, `whisper-cpp`, `voxtype` are **not installed**. STT would be new. Note the Hyprland memory file: legacy dispatch is rejected in 0.56, so the bind must use the Lua API.

STT must stay local. Audio never leaves the machine (fits the "no egress" ethos).

---

## 5. Idea capture to later scheduling

What personal-assistant projects do:

| Stage | OpenClaw-style | Note |
|---|---|---|
| Capture | Append to daily note / inbox file | No decisions |
| Clarify | Cron job runs a small prompt over the inbox | Batch, not per item |
| Schedule | Morning brief cron proposes priorities | Human confirms |
| Review | Weekly compaction cron | Deterministic where possible |

Cron job types supported: one-shot, interval, cron expression with timezone. Source: <https://dev.to/zacvibecodez/openclaw-automation-and-scheduler-system-the-complete-1e67>

### Mapping for this user

```
capture ──► inbox row (id, text, tags, source, status=raw)
              │
              ▼  planner agent (project/ticket-level only)
         "fits next week?"  ← reads budget + calendar + prayer-aware free time
              ├─ yes → proposed slot, status=proposed
              └─ no  → parked with reason, resurfaces at weekly review
```

The concierge **only writes the inbox row and asks the planner**. The planner owns placement. Matches the brief: "it asks it to add it maybe in the next week if there's budget."

---

## 6. Hand-off contract (concierge to specialist)

| Field | Purpose |
|---|---|
| `capture_id` | Stable id; same id in ERP comment, herdr pane label, inbox row |
| `intent` | `idea` / `answer` / `question` / `note` |
| `route_to` | Registry name of the specialist |
| `payload` | The raw utterance, untouched |
| `tags` | From chips |
| `reply_to` | Where the answer goes back (popup or notification) |

Specialist returns **one line + ids**, never a transcript (`last_message` semantics).

Delivery options, cheapest first: write row to the inbox db; `herdr agent prompt <name>` for a live agent; ERP read for facts. `herdr agent` has `list/get/read/send-keys/prompt/rename/focus` (`research/L13-local-llm-tooling.md`).

---

## 7. What to steal for this user

| # | Steal | From |
|---|---|---|
| 1 | Rules-first router, LLM only on miss, JSON out | LangChain Router pattern |
| 2 | `last_message` return: specialists reply in one line | langgraph-supervisor `output_mode` |
| 3 | Fresh isolated context per summon, hand off by id | SDK subagent context rules |
| 4 | `omitClaudeMd` plus no tools plus `maxTurns: 1` plus `max_budget_usd` | SDK `AgentDefinition` |
| 5 | Index-first memory, files over model memory | OpenClaw "Text > Brain" |
| 6 | Cron/heartbeat does the later work, with `activeHours` | OpenClaw heartbeat docs |
| 7 | Deterministic compaction and archive, no LLM | OpenClaw weekly compaction |
| 8 | Press/release keybind plus local whisper plus echo transcript | voxtype / hyprwhspr |
| 9 | Chips, max 3 questions, `Esc` = inbox | GTD zero-friction capture |
| 10 | Local model as default router; Haiku only on low confidence | user routing rules + `L13` |
| 11 | Lazy tool discovery if the concierge ever needs tools | MCP code-mode gateways |

---

## 8. What NOT to copy

| Do not | Reason |
|---|---|
| Always-on LLM session "kept warm" | Defeats the low-context goal; caches go cold in 5 min anyway |
| Supervisor that sees full worker history | Token cost grows per hop; use `last_message` |
| Router on Opus 5 | Eager delegation; wrong tier. Never Opus 5.5 either |
| OpenClaw's cloud/n8n/Supabase glue | Egress; timetrack is local-only |
| Heartbeat every 30 min calling an LLM | Burns tokens when idle. Use a deterministic tick, LLM only when the diff is non-empty |
| Auto-scheduling without confirm | Design changes and plans need user approval |
| Concierge that can act (send mail, write ERP) | Brief: "it itself can't do anything". Also never-send rule |
| Multi-level nested supervisors | Depth cost, hard to debug; keep one router + flat specialists |
| Long questionnaires at capture | Capture friction kills use |
| Prose memory files the model rewrites | Silent loss; make memory structured and compacted by code |

---

## 9. Decisions for the user (rules that would change)

| # | Decision | Recommended |
|---|---|---|
| D1 | Router engine: local `qwen3-coder:30b` first, Haiku fallback | Yes |
| D2 | Add local STT (whisper.cpp, Vulkan/CUDA) | Yes, local only |
| D3 | Concierge may write to the **inbox only**; no ERP/mail/Slack writes | Yes |
| D4 | Does the inbox row mirror to ERP? | Needs a call: timetrack data is local-only, but ideas are not timetrack data. Keep a **separate** store; mirror only on confirm |
| D5 | Replace the existing launcher/menu keybinds with the one summon bind | Per brief; list in `L05` |

---

## 10. Gaps

1. No measured token counts; budget table is a target.
2. Did not read the OpenClaw core source; used docs and blog posts (some are third-party and anecdotal).
3. Did not check how the existing Quickshell popup stack could host chips (other agents cover it).
4. Prompt-cache figures come from the live docs page; model names there (`Sonnet 5.5`) were taken as written.
5. Did not benchmark `qwen3-coder:30b` routing accuracy. Needs a 30-utterance test set and a deterministic scorer.
