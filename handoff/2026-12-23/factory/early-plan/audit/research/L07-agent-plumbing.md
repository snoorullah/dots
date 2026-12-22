# L07 Agent plumbing map

> TL;DR: Identity today = Claude `session_id` + herdr pane id + a hashed star name. No role, parent, model, token or workspace-name field exists anywhere. Hooks work and fail open.

Paths: `home/private_dot_local/private_bin/` = bin; `nix/pkgs/dots-overview/dots_overview/` = dots-overview pkg. Line cites below are file:line.
D09 is not defined in the brief; "identity needs" = brief para "uniquely identifiable id and some metadata" (brief line ~37).

---

## 1. Data files (all WORK today)

| File | Writer | Holds | Cite |
|---|---|---|---|
| `~/.claude/ticket-desk/activity.jsonl` (the ledger) | `erp-track-hook` | 1 JSON line per event, O_APPEND, 0600, rotates at 2 MB to `.1` | `executable_erp-track-hook:60-61,88-119` |
| `~/.claude/ticket-desk/snapshot.json` | ticket-desk build (not in this scope) | `inProgress[].also` pairs TASK<->HD ids | `executable_agent-claims:57-66` |
| `~/.claude/ticket-desk/takeover.txt` | user by hand | "`<id> <session id>`" release lines | `executable_agent-claims:31,150-157` |
| `~/.local/state/dots-overview/declared/<sess>.json` | `dots-task declare/new/switch/none` | uuid, ref, title, project, pane, ts; or `exempt`+reason | `nix/pkgs/dots-overview/dots_overview/task.py:50-68,185-211` |
| `.../live/<sess>.json` | gate on every session/prompt hook | sess, cwd, pane, ts | `nix/pkgs/dots-overview/dots_overview/task.py:71-72`, `gate.py:180` |
| `.../sessions/<sess>.json` + `sessions.jsonl` | `dots-track-hook` | v,ts,action,sess,agent,pane,tab,workspace,cwd,ticket,prompt_head,transcript | `executable_dots-track-hook:137-160` |
| `.../turn/<sess>.json`, `verdicts/` | gate | last prompt (600 chars), hash, auto flag; Stop verdict cache | `gate.py:195-197,249-263` |
| `.../task-log.jsonl` | `dots-task` | kind (declare/new/switch/promote), sess, ref, project | `task.py:75-90` |
| `.../agent-metrics.json` | `nix/pkgs/dots-overview/dots_overview/agent_metrics.py` | per day/agent/ticket/model tokens + list-price USD, from transcripts | `agent_metrics.py:1-24` |
| `~/.config/dots-work/work.conf` | hand-copied | private specifics (example in repo) | `ls home/private_dot_config/dots-work/` |

Live samples (this session): declared file carries `ref local:0ca662`, pane `w4:p1`; sessions file carries `agent Aldebaran`, `tab w4:t1`, `workspace w4`.
Ledger today: 5153 lines. Events: subagent_stop 1555, prompt 1116, stop 879, subagent_start 840, erp_write 413, session_start 127, push 93, pr 66, session_end 64.

### 1a. Ledger record schema (`erp-track-hook:94-106`)

| Field | Meaning | Always? |
|---|---|---|
| `ts` | ISO local time | yes |
| `ev` | event name (list above) | yes |
| `sid` | Claude `session_id` | yes (may be "") |
| `aid`, `atype` | subagent id, type (`main` if none) | yes |
| `cwd` | working dir | yes |
| `repo` | org/repo of origin | only session_start, subagent_start, pr (`:101`) |
| `pane` | `HERDR_PANE_ID` env | yes (may be "") |
| `task` | output of `dots-task current` (local:/gh:/TASK-) | only session_start, subagent_start, erp_write, pr, push (`:104-105`) |
| `tool,doctype,name,tasks,hds,status` | ERP write detail | erp_write only (`:225`) |
| `pr,action` | PR ref | pr only |

Empty values are dropped (`:106`). Not recorded: model, tokens, agent name, workspace/tab, parent, role, goal.

### 1b. Claim record (agent-claims has NO file; it is derived)

A "claim" is computed on each call by replaying the last 5000 ledger lines (`executable_agent-claims:99-100`).
Per session it builds `{sid, pane, task, last, ended, holds{id:ts}, closed, title}` (`:111-112`).

| Rule | Value | Cite |
|---|---|---|
| Live | last event < 6 h and no `session_end` | `:32,135` (env `AGENT_CLAIMS_LIVE_H`) |
| Hold | ERP write on the ticket < 3 h ago, OR task title names it | `:33,137-140` (env `AGENT_CLAIMS_HOLD_H`) |
| Release | session ends, switches task (`:121-122`), quiet, or write sets Resolved/Closed/Completed/Cancelled (`:36,126-128`) |
| Alias | HD<->TASK via snapshot `also` | `:57-66,163` |
| Take-over | line in `takeover.txt` | `:150-157` |

---

## 2. Session id source

| Where | Source | Cite |
|---|---|---|
| Hooks | `session_id` in stdin JSON | `executable_agent-claims:179`, `gate.py:137`, `dots-track-hook:65` |
| CLI (`dots-task`) | env `DOTS_SESSION_ID`, `CLAUDE_CODE_SESSION_ID`, `CLAUDE_SESSION_ID` in that order | `task.py:32,120-127` |
| Fallback | newest live/sessions record by `HERDR_PANE_ID`, then by cwd prefix (24 h max) | `task.py:128-138` |
| Subagents | hook carries the PARENT's `session_id`; `agent_id` tells them apart | `gate.py:140-141`, `erp-track-hook:98` |
| Agent name | `sha256(session id)[0]` into 256 words (stars/flowers/rivers); no registry; 1-in-256 collide | `names.py:1-44` |

Gap: `agent-claims check` reads only `CLAUDE_SESSION_ID` (`:231`), not the other two env names.

---

## 3. Hook order in `~/.claude/settings.json` (all WORK)

Installer: `home/.chezmoiscripts/run_onchange_after_30-claude-hooks.sh.tmpl`. Numbers = timeout seconds.

| Event | Order (matcher) |
|---|---|
| SessionStart | 1 herdr-agent-state.sh (10) 2 timetrack-ticket-hook (5) 3 dots-track-hook (5) 4 dots-task-hook (5) 5 erp-track-hook (5) 6 agent-claims hook (5) |
| UserPromptSubmit | timetrack-ticket-hook, dots-track-hook, dots-task-hook, erp-track-hook, agent-claims (all 5) |
| PreToolUse | `Edit\|Write\|MultiEdit\|NotebookEdit\|Bash` dots-task-hook pretool (5); `Bash\|mcp__work-org-erp__(create\|update)_document` agent-claims pretool (5) |
| PostToolUse | slack_send_message dots-inbox-slack-hook (10); `Bash\|erp create/update/submit` erp-track-hook posttool (5) |
| Stop | dots-track-hook (5), dots-task-hook (6), erp-track-hook (10) |
| SubagentStart | erp-track-hook (5), agent-claims (5) |
| SubagentStop | erp-track-hook (10) |
| SessionEnd | dots-track-hook (5), erp-track-hook (5) |
| Notification | dots-mux/claude-notify.sh |

Notes:
1. Ordering matters once: `dots-task-hook` (task) runs before `erp-track-hook` (ledger), so the ledger's `task` field reads the fresh declaration.
2. `dots-track-hook` and `dots-task-hook` are NOT on SubagentStart/Stop; subagents ride the parent's declaration.
3. `agent-claims` is NOT on Stop/SessionEnd; release is inferred from the ledger.
4. `herdr-agent-state.sh` is managed by herdr ("do not edit", header lines 1-6) and handles SessionStart only.

---

## 4. Binding: `local:<id>` vs `TASK-2026-NNNNN`

`dots-task` is a 13-line sh wrapper that execs `dots-overview task` (`executable_dots-task:12-13`).
Tasks live in taskwarrior (UDAs: ref, project, sess, pane, wspace, agent, parentref); not a separate DB.

| Step | Behaviour | Cite |
|---|---|---|
| `new` | ref = `local:` + 6 hex; needs `--project` or `--parent` | `task.py:214-233` |
| `declare` | stops other tasks held by the session; sets sess/pane/wspace/agent on the task; writes declared file; sets herdr token `ticket=<ref>` | `task.py:185-211` |
| `promote local:x TASK-...` | only `local:` refs; relabels | `task.py:318-326` |
| ERP ids | no ERP call in `dots-task`. `TASK-` is just another ref string; the hook regex accepts `^(local:|gh:|TASK-)` | `executable_erp-track-hook:83` |
| Ticket in prompt | `dots-track-hook` takes the first `ABC-123(-45)` in a user prompt as sticky `ticket` | `dots-track-hook:49,119-135` |

Two parallel notions of "which ticket": the declared task (gate) and the prompt-scraped `ticket` (sessions.jsonl). They can differ.

---

## 5. Task gate and kill switches

| What | Behaviour | Cite |
|---|---|---|
| Gate | DENY on Edit/Write/MultiEdit/NotebookEdit/Bash with no declaration | `gate.py:29,132-147` |
| Bash allowlist | single plain command only: `dots-task`, ls/cat/grep/pwd/rg, git status/log/diff, `task` reads | `gate.py:98-121` |
| Exit | `dots-task none "<reason>"` writes `exempt` (logged) | `task.py:287-294` |
| Kill: env | `DOTS_TASK_GATE` in off/0/false/no | `gate.py:42,51-53` |
| Kill: file | `~/.config/dots-work/task-gate-off` (absent today) | `gate.py:54` |
| Headless | `CLAUDE_CODE_ENTRYPOINT` starts with `sdk` skips everything | `gate.py:65` |
| Fail open | any exception, bad JSON, timeout = no output, exit 0 | `gate.py:10-13,296-297`; `executable_dots-task-hook:19` (4.6 s timeout) |
| Stop check | local Ollama `qwen3-coder:30b` on 127.0.0.1 asks same/related/different; blocks once per prompt; 3 s cap | `gate.py:31-33,211-271` |
| Other kill switches | `AGENT_CLAIMS=off` (`agent-claims:176`), `ERP_TRACK_DISABLE=1` (`erp-track-hook:198`), `ERP_TRACK_LEDGER=0` (`:90`) | |

Stop-check has a local-only model call: fits constraint 6. The prompt (600 chars) is stored in `turn/`; local only.

---

## 6. What an agent already publishes

| Channel | Published | Cite |
|---|---|---|
| herdr pane metadata (display only) | `--display-agent <star name>` (source `dots-track`), `--token ticket=<ref>` (source `dots-task`, TTL 4 h) | `dots-track-hook:164`, `task.py:155-162` |
| herdr itself | `agent_session`, `agent_status`, tab_id, workspace_id, cwd, tokens.hp_sub, tokens.ticket via `api snapshot` | `herdr.py:24-44` |
| Context injection | gate: current task text; claims: other agents' holds; erp: ERP rule | `gate.py:152-161`, `agent-claims:189-192`, `erp-track-hook:49-57` |
| Ledger | section 1a | |
| Metrics | tokens/cost/model per agent NAME and ticket, derived later from transcripts, not by the agent | `agent_metrics.py:1-24` |

---

## 7. WORKS vs STUB / MISSING

| Item | Status |
|---|---|
| Ledger append, rotate, 5153 lines live | WORKS |
| Claims: list/check/hook/pretool deny, takeover file | WORKS (held `HD-nnnn` shown in this very run's hook output) |
| Task gate, allowlist, kill switches, Stop LLM check | WORKS |
| Herdr pane label + ticket token | WORKS (display only) |
| Token/cost per agent and ticket | WORKS but offline from transcripts, keyed by star name, list-price estimate (`costIsEstimate:true`) |
| Agent registry as a store | MISSING: no file; "registry" = derived from ledger + sessions + herdr snapshot |
| Messaging between agents | MISSING: nothing in these scripts sends or reads messages (claims only injects text) |
| Claim lease/lock | MISSING: advisory, derived, 3 h hold window; race between two near-simultaneous writes |
| Claims for non-ERP work (local:, gh:) | PARTIAL: only via title ids (`agent-claims:138`) |
| ERP link of timetrack data | by design NOT present (constraint 2) |

---

## 8. Gaps vs identity needs (unique id + searchable metadata)

| Need | Today | Gap |
|---|---|---|
| Unique stable id | session uuid (hooks) ; star name (256 words) | name collides 1/256 (`names.py:8`); name not in the ledger; subagent id `aid` not tied to a name |
| Role / kind (main, worker, pipeline) | `atype` only: main or harness subagent type | no role, no owner, no "which main agent I report to" |
| Parent / child | `sid` + `aid` | no parent session link for a spawned workflow or separate `claude` pane |
| Model | not recorded | needed for routing/limits; only in transcripts |
| Token budget / spend | transcripts, daily | not in the ledger; no per-task estimate field |
| Herdr coordinates | pane only in ledger; tab+workspace only in sessions.jsonl | no workspace/tab NAME; convention for names does not exist; stale pane ids after recycle |
| Goal / purpose | declared task title; `prompt_head` 120 chars | no structured goal or capability tags |
| Lookup API | `agent-claims list --json`, `dots-jump <agent>` | no single "find agent by name/role/ticket/pane" command |
| Headless/`claude -p` runs | skipped by gate and track hook (`gate.py:65`, `dots-track-hook:35`) | invisible in the registry unless erp-track-hook ledger (it still logs, no sdk filter) |
| Three stores to join | ledger (ticket-desk), sessions (overview), herdr snapshot | no common key besides session id; ledger lacks name, sessions lacks erp writes |
| Per-agent `aid` hook coverage | dots-track-hook drops subagents (`:62-63`) | workflow subagents appear only in the ledger |

---

## 9. Decisions to put to the user

1. Keep the ledger at `~/.claude/ticket-desk/` (outside dots, private) or move under `~/.local/state/dots-overview/`? Constraint 1 and timetrack local-only both point to the second for new fields.
2. Add fields to ledger rows (`name`, `workspace`, `tab`, `role`, `model`, `parent`)? Recommend yes: additive, old readers ignore unknown keys.
3. Replace derived claims with a lease file (TTL, explicit release)? Recommend yes before many automated agents run; the 3 h hold window is a heuristic.
4. Widen the name space (256 words) or add a short suffix from the pane id to remove collisions.
5. Should headless/pipeline agents bind to a task through `DOTS_TASK_DECLARE` (already read at `gate.py:183-189`, uuid only) instead of the `sdk` bypass?
