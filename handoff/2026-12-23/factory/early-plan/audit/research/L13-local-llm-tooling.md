# L13 Local LLM tooling and deterministic check points

> **TL;DR** Local tier works today for one-shot text and four in-repo classifiers. It is never wired to archive, estimates or routing. Zero-token archive summaries are buildable now.

Paths below are relative to `~` unless marked `repo:` (= `~/.local/share/chezmoi`, `nix/pkgs/` shortened to `pkgs/`).

---

## 1. What WORKS today

| Piece | State | Cite |
|---|---|---|
| `llm "<p>"` default `qwen3-coder:30b` | works | `.local/bin/llm:11`, `:31-38` |
| `llm sum "<q>"` (stdin appended, 25-line system prompt) | works | `.local/bin/llm:13-14`, `:21-27` |
| `llm -r` -> `qwen3.6:27b-coding` | works | `.local/bin/llm:12`, `:19-20` |
| `llm -m <model>` | works | `.local/bin/llm:17-18` |
| Env knobs `LLM_MODEL`, `LLM_REASON_MODEL`, `LLM_CTX` (32768) | works | `.local/bin/llm:7`, `:32` |
| Ollama models present | 4 models | `ollama list` (below) |
| `pi` harness, Ollama provider | works | `.pi/agent/models.json` |
| herdr accepts `pi` as an agent kind | works | `.config/herdr/config.toml:494-500` |
| GPU | RTX 4090, 24 GB, 685 MiB used, no model resident | `nvidia-smi`, `/api/ps` empty |

`ollama list`

| Model | Size | Role per CLAUDE.md |
|---|---|---|
| `qwen3-coder:30b` | 18 GB | default, drafts, classifiers |
| `qwen3.6:27b-coding` | 17 GB | `llm -r` reasoning |
| `qwen3.5:27b` | 17 GB | fallback only |
| `qwen2.5:7b-instruct-q6_K` | 6.3 GB | unused anywhere I found |

Both 27-30B models cannot sit in 24 GB together (`powerhouse/design/triage-agent-plan.md:85`). Expect a cold-load swap when a job alternates them.

---

## 2. `llm` internals (what a plan must know)

1. **Transport:** raw `POST /api/generate`, `stream:false`, `think:false`, temperature 0.2 (`.local/bin/llm:31-36`).
2. **Timeout:** 900 s (`:38`). No retry. Failure exits non-zero with `llm: <model> failed` (`:40`).
3. **No JSON mode, no schema, no token count output.** Ollama returns `eval_count`; `llm` discards it (`:38`).
4. **No ledger.** Local calls leave no record of tokens or time.
5. **No input cap.** `llm sum` truncates silently at `num_ctx` 32768 (`:32`).
6. **Stale docstring:** says `-m qwen3.5:27b` is "reasoning model" (`:6`) but `-r` now resolves to qwen3.6 (`:12`).
7. **Not in the repo.** `llm` and `pi` live in `~/.local/bin`, untracked by chezmoi. I found no `llm` source under `repo:`.

`pi`: `.local/bin/pi:1-3` is a 3-line node shim into a bundled `chunks/` build. Config at `.pi/agent/models.json`:

| Model | In `pi` config | Note |
|---|---|---|
| `qwen3-coder:30b` | yes, ctx 65536 | the one playbooks use |
| `qwen3.5:27b` | yes, ctx 32768 | |
| `qwen3.6:27b-coding` | **missing** | cannot be used from `pi` today |

Launch form used everywhere: `pi -p -na --provider ollama --model qwen3-coder:30b "<task>"` (`.agents/playbooks/work-org-feature.md:12`), or in a pane `herdr agent start <name> --kind pi --pane <id> -- --provider ollama --model qwen3-coder:30b` (`.agents/playbooks/work-org-lane-fanout.md:17`, `work-org-herdr-thread.md:15`). `herdr agent` has `list/get/read/send-keys/prompt/rename/focus` (`herdr agent --help`).

---

## 3. Existing in-repo Ollama callers (all loopback, all fail soft)

| Caller | Model | Job | Check point (deterministic) | Cite |
|---|---|---|---|---|
| Task gate Stop hook | `qwen3-coder:30b` | "does this turn match the declared task" | 3 s timeout, `num_predict:30`, fail = no opinion, verdict cache, never blocks twice, kill switch `task-gate-off` | `repo:pkgs/dots-overview/dots_overview/gate.py:31-33`, `:221`, `:233-262`, `:51-54` |
| Mail classify | `qwen3-coder:30b` | 6-class label | enum parse, `AGENT_OFF`, rules and floors decide first | `repo:pkgs/dots-inbox/dots_inbox/triage.py:200-225` |
| Mail ledger | same | JSON extract from messages | any failure returns `None`; tests replace the seam | `repo:pkgs/dots-inbox/dots_inbox/ledger.py:54-68` |
| Timetrack web classify | `qwen3-coder:30b` (config override) | category, work flag, task id | ids checked against open TASK list, category checked against `CATS`, secrets redacted, `--no-llm` flag | `repo:pkgs/timetrack/timetrack/webclass.py:176-206`, `:22-24`; `timetrack/config.py:129` |
| Timetrack terminal classify | same | same, terminals | same pattern | `repo:pkgs/timetrack/timetrack/termclass.py:331`, `:398-464` |

Pattern worth reusing: **model proposes, code validates against a closed set, anything else is dropped.** Every caller above follows it.

Gap: five separate hand-rolled Ollama clients, five copies of the model name. No shared module, no shared ledger.

---

## 4. Local tier in hooks and playbooks

| Where | Use | Cite |
|---|---|---|
| `~/.claude/settings.json` hooks | **no `llm` call**. Only `dots-task-hook` (session/prompt/stop/pretool); its Stop uses Ollama via gate.py | `.claude/settings.json:124,171,209,250` |
| `work-org-bug-fix` | `llm sum` over 200 lines, `llm -r` as hint, `pi` scaffolds | `.agents/playbooks/work-org-bug-fix.md:11` |
| `work-org-feature` | `pi` for boilerplate, `llm -r` for bug hint | `.agents/playbooks/work-org-feature.md:12` |
| `work-org-opening-a-pr` | `git diff \| llm` drafts commit and PR body | `.agents/playbooks/work-org-opening-a-pr.md:12` |
| `work-org-investigation` | `llm sum` over 200 lines | `.agents/playbooks/work-org-investigation.md:10` |
| `work-org-lane-fanout` | `pi` pane for mechanical slices; `llm sum` per round | `.agents/playbooks/work-org-lane-fanout.md:17,21` |
| `work-org-herdr-thread` | `pi` pane, watchable | `.agents/playbooks/work-org-herdr-thread.md:15` |
| `work-org-flow` skill | summarises the above | `.config/dots-work/work-org-flow/SKILL.md:55-62`, `:99` |

**All of this is advisory prose.** Nothing enforces "over 200 lines goes through `llm sum`". The only enforced rule is "never unchecked", and that is also prose (`work-org-feature.md:12`).

---

## 5. Triage-agent plan and the $1/day cap

Plan: `powerhouse/design/triage-agent-plan.md` (private, written 2026-10-30, Phase 0 approved `:4`). Owner decision: extra usage on, `$1/day` code cap (`:6`).

| Plan element | Cite | Built? |
|---|---|---|
| Rules then state machine then LLM (`3 of 3,047 mails reach the model`) | `plan:15` | Partly: rules and floors exist in `triage.py` |
| `AGENT_OFF` kill switch, local model included | `plan:59` | **Built:** `repo:pkgs/dots-inbox/dots_inbox/config.py:29`, honoured at `triage.py:201`, `ledger.py:58` |
| `claude -p` single spawn point, no transcript, no CLAUDE.md | `plan:54` | **Built:** `repo:pkgs/dots-inbox/dots_inbox/llmrun.py:1-20`, `:66` |
| Spend ledger checked before each run | `plan:56` | **Built:** table `llm_run` `llmrun.py:38-40`; `guarded()` `:193` |
| Caps: haiku 200 runs/day, sonnet 6 | `plan:56` | **Built:** `llmrun.py:28` |
| **`$1/day`** | `plan:6` | **Built:** `USD_CAP = 1.00` `llmrun.py:29`, enforced `:160-162` |
| Per-kind sub-budgets | not in plan | Built: `slack 0.25, prep 0.75, erp 0.10` `llmrun.py:30` |
| Real cost replaces estimate | `llmrun.py:19` | Built `:182-189` |
| Local classifier, shadow first (`~20/day`) | `plan:68` | **Stub / missing.** Triage calls qwen directly (`triage.py:203`); no logistic regression, no embeddings, no shadow table |
| `signal` table, one queue | `plan:35` | **Missing.** Not in `dots_inbox/` listing (no `signal` module) |
| `model.db`, weekly proposal, gold set, G1-G5 gates | `plan:77-93` | **Missing** |
| Fine-tune | `plan:93` | Not started, gated on G5 |

Live now: `dots-inbox-slack.timer` (5 min, haiku) and `dots-inbox-prep.timer` (sonnet prep) both enabled (`systemctl --user list-timers`; `slack.py:238,300`, `prep.py:6`).
`KIND_USD["erp"] = 0.10` is reserved but no `erp` caller exists (`grep` of `dots_inbox/*.py` finds only the constant).

**Ledger scope limit:** it covers only `dots-inbox` spawns. Interactive sessions, workflow agents and the Control Centre are not in it. It is the only existing cost record I found. It stores USD, **not tokens** (`llmrun.py:38-40`).

---

## 6. Candidates for zero-Claude-token jobs

User asked for archive summaries with no Claude tokens (`00-brief.md`). Check point column is the part that makes each safe.

| # | Job | Model | Input | Deterministic check | Ready? |
|---|---|---|---|---|---|
| 1 | **Task-close archive summary** | `qwen3-coder:30b` | HD comments, PR titles, commit subjects (all structured) | Template fixed by code. Model fills only a 3-line "what/outcome" field. Every URL and id comes from data, never the model. Reject if output contains a URL or id not in input | **Yes**, `llm sum` is enough to prototype |
| 2 | Estimate vs actual (tokens, hours) | **none** | timetrack, ledger | Pure arithmetic. LLM adds nothing | Do in Python |
| 3 | Estimate seed for a new ticket | `llm -r` | similar closed tickets | Median of N nearest by tag, model only picks neighbours; clamp to range | Needs token data first (gap 3) |
| 4 | Routing: which main agent owns a question | `qwen3-coder:30b`, `format:json` | question + agent registry | Output must be an id in the registry, else fall back to rules, else ask user. Same shape as `webclass.py:200-204` | Yes, copy the pattern |
| 5 | Weekly/monthly digest text | `qwen3-coder:30b` | aggregates only | Numbers injected by code; model words only. Triage plan already says "code computes, LLM only words" (`plan:79`) | Yes |
| 6 | Long-log and diff summarisation | `llm sum` | CI, kubectl, argo | Raw lines re-read before deciding (CLAUDE.md Tier 0) | Works now |
| 7 | Commit and PR body drafts | `llm` | `git diff` | `tests/lint.sh`, PR template, human read | Works now |
| 8 | Stop-hook task-match steering | qwen | prompt + task | Already live (`gate.py:233`) | Done |
| 9 | Triage classify, then small classifier | LR then qwen | mail | Gates G1-G5 (`plan:87-93`) | Phase-gated |
| 10 | Idea intake: 1-3 clarifying questions | `llm -r` | spoken idea | Max 3 questions enforced by code; output is a draft only | Quality unproven |

Tier rule (CLAUDE.md): never give a local model anything it can act on unchecked: no push, merge, kubectl write, GitHub or ERP write, no secrets, no go/no-go. Jobs 1, 3, 4, 10 therefore must end in a **staged draft** that code or a human commits.

---

## 7. Gaps and decisions for the plan

| # | Gap | Why it matters |
|---|---|---|
| 1 | No shared local-LLM module. Five Ollama clients, model name copied five times | Cannot meter, cap or swap models in one place |
| 2 | Local calls are unmetered (no tokens, no seconds) | Brief wants tokens and time per task; `eval_count`/`total_duration` from Ollama are free and dropped by `llm:38` |
| 3 | `llm_run` table stores USD only, only for `dots-inbox`, in the encrypted mail store | Not a general token ledger. Also mail store location conflicts with a cross-agent ledger |
| 4 | `llm` and `pi` are unmanaged files in `~/.local/bin`, not in chezmoi | Not reproducible, not testable, not in `tests/all.sh` |
| 5 | `pi` config lacks `qwen3.6:27b-coding` | Playbooks name only qwen3-coder for `pi`; reasoning cannot run in a herdr pane |
| 6 | GPU contention: 24 GB holds one 27-30B model | A Stop hook (3 s budget, `gate.py:33`) can time out behind a long `llm -r`. Needs a queue or `keep_alive` policy (`gate.py:221` uses 10m) |
| 7 | `qwen2.5:7b-instruct-q6_K` unused | Good fit for routing (job 4) and fits beside a big model; unproven |
| 8 | "Over 200 lines" rule is prose only | Could be a hook or wrapper that auto-pipes |
| 9 | Triage `signal` queue and local classifier not built | Routing jobs may reuse the planned queue; decide whether this plan depends on it |
| 10 | Spend cap is `$1/day` total, mostly spent by `prep` (0.75) | Any new Claude-backed agent from this factory will share or break it. Decision for the user |

### Decisions for the user (agents recommend, user approves)

1. Create one shared `dots-llm` Python module (client, JSON mode, metering, closed-set validation) and migrate the five callers. **Recommend yes.**
2. Put local-model usage (tokens in/out, seconds, model, task id) in a general ledger. Must stay local (timetrack is local-only). **Recommend yes.**
3. Raise or split the `$1/day` cap once factory agents exist. **Needs a number from you.**
4. Bring `llm` and `pi` under chezmoi and add the missing `pi` model entry. **Recommend yes.**
5. Task-close archive is local-model only, staged for review, never auto-written to ERP. This touches the "ERP read-only" rule and the "local-only" rule for any timetrack numbers in it. **Needs explicit approval.**

Dots repo is public: the module and fixtures must carry no company, host or person names. Private model overrides go in `~/.config/dots-work/work.conf` style files, as `timetrack/config.py:129` already does.

---

## 8. Not verified

- Whether `ollama` runs as a service or on demand (`/api/ps` answered, so it is up now).
- Real throughput claims (190 and 120 tok/s) in CLAUDE.md. Not re-measured.
- `pi` internals past the shim; `pi` extensions in `.pi/agent/extensions`, not read.
- `powerhouse/agents/Agent Metrics.md` is a Dataview page; its data source (`.ops/ui/pw.js`) was not traced.
