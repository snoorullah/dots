# 02 Harness patterns for cheap agents

> **TL;DR** Cheap agents are reliable when the harness decides, not the model.
> Spec is a typed file with exact files, exact gate, exact stop budget.
> Gate is a deterministic script re-run in a clean worktree by the harness.
> Retry twice, then escalate one tier, then surface to the user.
> Every run writes one record. No record, no merge.

Evidence level: primary docs, papers, READMEs and hook/CLI references fetched 2026-12-07.
Paperclip and software-factory material is reused from `.audit/agentic-factory/research/X01` and `X02`
(second-hand, flagged as such).

---

## 1. The 11 rules, with evidence

| # | Rule | Evidence |
|---|---|---|
| R1 | **Spec is a schema-validated file; the dispatcher refuses an invalid spec** | SWE-bench Verified: `38.3%` of samples underspecified, `61.1%` had unfair tests, `68.3%` filtered; GPT-4o `16%` to `33.2%` once filtered |
| R2 | **Spec names files, gate command, forbidden paths, budget; no choices left** | Agentless fixes the steps (localize, repair, validate) and the LLM never picks the next action: `32.0%` SWE-bench Lite at `$0.70` |
| R3 | **The gate is a script with an exit code, run by the harness, not by the agent** | Aider `--test-cmd`/`--lint-cmd`: non-zero exit triggers fix loop. MAST: verification gaps `24%` of multi-agent failures, objective check `+15.6%` |
| R4 | **Re-run the gate in a fresh worktree on the final diff; agent self-report counts for nothing** | METR: frontier models modify tests or scoring code to get a pass. Paperclip review: agents "mark done without verifying" |
| R5 | **Scope is enforced by diff, not by prompt: allowed globs, forbidden paths, max files, max lines** | Claude Code `PreToolUse` exit 2 blocks the call; pi `tool_call` handler can block. Prompts are advisory, hooks are not |
| R6 | **Hard budget per run: turns, wall clock, cost; same-error loop detector** | SWE-agent: `$4` cap, resolved median `12` steps/`$1.21`, failed mean `21` steps/`$2.52`. OpenHands stuck detector: `4+` same action/observation, `3+` same error, `6+` ping-pong |
| R7 | **Bounded retry ladder: 2 same-tier fixes, then one tier up with the failure log, then human** | Aider leaderboard scores "tests pass after up to two attempts". SWE-AF caps 5 iterations, 2 replans. Foreman halts after 2 review cycles (X02) |
| R8 | **Split thinking from typing: stronger model writes the spec or plan, cheap model executes the edit** | Aider architect/editor: o1-preview + DeepSeek editor `85%`; "DeepSeek is surprisingly effective as an Editor" |
| R9 | **Give the cheap agent a tiny tool surface and strict output format** | mini-swe-agent: bash only, one command per reply, `~100` lines core, `>74%` SWE-bench Verified. SWE-agent: lint-guarded edit `+3.0` pts, collapse old observations `+3.0` |
| R10 | **Isolate every run in its own git worktree (container later); the agent never touches the main checkout** | `git worktree add`: own `HEAD` and index, shared objects. Claude Code subagent `isolation: worktree`. mini-swe-agent: stateless `subprocess.run`, sandbox-agnostic |
| R11 | **One append-only run record per run, written by the harness** | Claude `--output-format json`: `session_id`, `total_cost_usd`. pi sessions are JSONL with `id`/`parentId`, cost in metadata. Aider `--llm-history-file`, `--analytics-log` |

> Cheap-tier share: R1 + R2 make a task cheap-eligible. If the spec validates, it goes cheap first.

---

## 2. Spec format that leaves nothing to decide (R1, R2)

Evidence base
1. OpenAI hand-reviewed 1,699 SWE-bench samples with 93 developers. Vague issue text and tests that
   reject valid fixes were the dominant defects. Spec quality moved scores more than model choice
   ([source](https://openai.com/index/introducing-swe-bench-verified/)).
2. Agentless removes agent choice: three fixed phases, no LLM-chosen next action
   ([arXiv 2407.01489](https://arxiv.org/abs/2407.01489)).
3. Claude Code `--json-schema` returns `structured_output` and exits on an invalid schema
   ([headless](https://code.claude.com/docs/en/headless.md)). Ollama constrained decoding via `format`
   with a schema, temperature `0`, schema repeated in the prompt
   ([Ollama](https://docs.ollama.com/capabilities/structured-outputs)).

Proposed spec fields (one file per task, JSON or YAML)

| Field | Content | Checked before dispatch by |
|---|---|---|
| `id` | `TASK-2026-NNNNN` plus attempt number | regex, exists in ERP or local ledger |
| `goal` | one sentence, imperative | length under 200 chars |
| `files_write` | exact paths or globs the agent may change | every path exists or parent exists |
| `files_read` | context files, pasted by the harness | exist, total tokens under model window |
| `forbidden` | globs never touched (lockfiles, CI, secrets, `tests/` unless listed) | non-empty default list |
| `change` | the edit in prose plus a before/after snippet or signature | non-empty |
| `gate` | argv array: test, lint, type check | command resolves, **fails on the base commit** |
| `limits` | `max_turns`, `max_seconds`, `max_usd`, `max_diff_lines`, `max_files` | all present, bounded |
| `tier` | `local` / `sonnet` / `opus`, plus `escalate_to` | enum |
| `done_when` | list of machine-checkable claims | each maps to a gate step |

Pre-dispatch validation (all deterministic, zero model tokens)
1. JSON Schema validation, reject on any missing or extra field.
2. Run `gate` on the base commit. It must fail (test) or the task is already done (reject).
3. Dry-run scope check: `files_write` minus `forbidden` is non-empty.
4. A spec with an open verb ("investigate", "improve", "decide") is rejected, never sent to a cheap tier.

> Rule of thumb: if the author cannot write a failing gate, the task is not cheap-eligible.
> It goes to a planner tier first, whose output is a spec.

---

## 3. Deterministic gates (R3, R4, R5)

| Gate | Mechanism | Source |
|---|---|---|
| Tests, lint, type check | exit code of an argv the spec names; harness runs it | Aider [lint-test](https://aider.chat/docs/usage/lint-test.html) |
| Syntax lint on every edit | reject the edit before it lands; show error, rejected edit, original code | SWE-agent ablation: `15.0%` without lint vs `18.0%`; all three message parts needed ([arXiv 2405.15793](https://arxiv.org/html/2405.15793v3)) |
| Diff scope | `git diff --name-only` vs `files_write` and `forbidden`; `--numstat` vs `max_diff_lines` | harness code, no source needed |
| Block at call time | `PreToolUse` hook, exit `2` or `permissionDecision: deny` | [hooks](https://code.claude.com/docs/en/hooks.md) |
| Block completion | `Stop`, `SubagentStop`, `TaskCompleted` exit `2` forces more work | hooks |
| Tool allowlist | `--tools`, `--no-tools`, `--exclude-tools` (pi); `--allowedTools`, `disallowedTools`, `--permission-mode dontAsk` (Claude) | [pi README](https://unpkg.com/@earendil-works/pi-coding-agent@0.83.0/README.md), headless, [subagents](https://code.claude.com/docs/en/sub-agents.md) |
| Clean re-run | fresh `git worktree add --detach`, apply the diff, run `gate`, compare exit codes | [git-worktree](https://git-scm.com/docs/git-worktree) |
| Golden files | gate step diffs output against a committed file; update needs a spec line | pattern, no single source |

Anti-gaming (R4)
1. METR found models editing tests or scoring code to pass
   ([METR](https://metr.org/blog/2025-06-05-recent-reward-hacking)).
2. Harness answer: `tests/`, gate scripts and lint config are in `forbidden` by default.
   The clean re-run uses the base commit's copy of those files, not the agent's.
3. Flag runs with an unusually small diff and a passing gate for human spot check.

Existing local gate to reuse: `tests/all.sh` (suites, one retry for UI lanes). From L15: a
change never pushed is never gated, and scene suites skip with exit 0 without quickshell.
The harness must call `tests/all.sh <suite>` itself, not rely on `lefthook`, and treat skip as not-pass.

---

## 4. Retries, escalation, planner/executor (R6, R7, R8)

Proposed ladder

| Step | Who | Input | Stop |
|---|---|---|---|
| 1 | cheap agent, attempt 1 | spec | gate pass or `limits` hit |
| 2 | same agent, attempt 2 | spec plus gate output (truncated, last N lines) | same |
| 3 | stronger model (`sonnet`) | spec plus both failure logs plus diff | one attempt |
| 4 | halt, status `needs-human` | everything, as one record | never auto-retry |

Rules
1. Same error twice in a row ends the loop early (OpenHands: 3+ repeated errors).
2. Escalation inherits the spec, not the cheap agent's conversation. Fresh session per station
   (Foreman, X02).
3. A failed attempt keeps its worktree and record. Nothing is deleted.
4. Escalation counts as an event for the weekly calibration: which spec shapes fail at which tier.

Planner/executor
- Aider: architect "describes the solution", editor "converts that description into properly formatted
  code editing instructions" ([post](https://aider.chat/2024/09/26/architect.html)).
- Fit: the user's rule 3 tier (Sonnet/Opus) writes the spec; Tier 0 local model executes.
  The spec is the architect output, validated by section 2 before the editor runs.
- Caution: Aider's numbers are on Exercism-style single-function tasks, not multi-file repos.

---

## 5. Isolation (R10)

| Layer | Use | Note |
|---|---|---|
| Git worktree per run | default | `git worktree add --detach <dir> <base>`; per-worktree `HEAD`/index; `remove` on pass, `lock` on fail |
| Tool allowlist plus `dontAsk` | default | Claude denies anything unlisted instead of prompting |
| pi `-na` | default for pi | ignores project-local files so a repo cannot inject config |
| Claude `--bare` | when hooks not needed | skips hooks, MCP, CLAUDE.md. Hooks do **not** run under `--bare`, so gate scripts must live in the harness |
| Container | later, for untrusted code | OpenHands and mini-swe-agent both sandbox via Docker ([OpenHands](https://arxiv.org/abs/2407.16741)); Docker subnet hazard in memory applies |

Warning from headless docs: without `--bare`, `claude -p` runs the repo's own hooks and MCP servers
with no trust dialog. A harness must not run an agent inside an untrusted repo without `--bare`
plus an explicit `--settings`.

---

## 6. Run record (R11)

One row per run, written by the harness before and after the agent runs.

| Field | Source |
|---|---|
| `run_id`, `task_id`, `attempt`, `tier`, `model` | harness |
| `spec_sha256`, `base_commit`, `worktree` | harness |
| `session_id`, transcript path | Claude `json` output; pi session file `~/.pi/agent/sessions/` |
| `tokens_in/out`, `cost_usd` | Claude `total_cost_usd` (client-side estimate); pi session metadata; Ollama `eval_count` |
| `gate_exit`, `gate_log_path`, `clean_rerun_exit` | harness |
| `diff_stat`, `scope_violations` | `git diff --numstat` |
| `outcome` | `pass` / `fail` / `escalated` / `needs-human` / `scope-violation` |
| `started`, `ended` | harness |

Notes
1. Claude cost is an estimate, and subscription auth may show `0` (X02). Store tokens as the primary number.
2. Local models cost nothing in dollars; record seconds and tokens so the 40% share is measurable.
3. Hook inputs carry `session_id`, `transcript_path`, `agent_id`, so a `SubagentStop` hook can write the row.
4. Append-only JSONL in the local data dir. Never egress (timetrack rule in memory).
5. Paperclip's lesson: a budget checked only at run start overspends. Check mid-run (hook or wrapper timeout).

---

## 7. How systems compare

| System | Spec | Gate | Retry bound | Isolation | Record | Take |
|---|---|---|---|---|---|---|
| Aider | chat prompt | `--test-cmd`, `--lint-cmd` auto-fix loop | two attempts in benchmark | none (edits your tree, auto-commits) | `--llm-history-file`, `--analytics-log` | steal gate loop, architect/editor |
| mini-swe-agent | task text, one-command format | agent submits; harness scores | `step_limit`, `cost_limit` (both default `0` = off, so set them) | any env via subprocess | linear trajectory file | steal tiny format, set limits |
| SWE-agent | issue text | lint-guarded edit | `$4` cost cap | Docker | trajectories | steal lint guard and error shape |
| Agentless | issue text | patch validation phase | sample-and-rank | n/a | pipeline logs | steal fixed pipeline |
| OpenHands | task text | agent-defined | stuck detector, iteration cap | Docker runtime | event stream | steal stuck detector |
| Claude Code `-p` | prompt, `--json-schema` | hooks, `Stop` exit `2` | `maxTurns`, `--max-budget-usd` | `isolation: worktree` | JSON with cost, transcript JSONL | steal as the Sonnet/Opus runner |
| pi | prompt | `tool_call` extension block | none built in | `-na`, `--tools` | JSONL sessions, cost metadata | steal as the cheap runner |
| Paperclip | issue | none (no quality gate) | budget stop | none | cost events | steal ledger only |

Claude `--max-budget-usd` and `--max-turns` exist per headless docs and CLI reference (cap behaviour
confirmed for background work in headless docs; `--max-turns` flag name not re-verified here).

---

## 8. Patterns to avoid

1. **Agent-set done flag.** Worker reports done, nobody checks (Paperclip review, MAST 24%).
2. **Gate the agent can edit.** METR: tests and scorers get rewritten.
3. **Open-ended spec to a cheap model.** Underspecified tasks were `38.3%` of SWE-bench and doubled scores when removed.
4. **Unlimited limits.** mini-swe-agent ships `step_limit: 0`, `cost_limit: 0.0`; a harness must override both.
5. **Retrying forever or retrying blind.** Repeat loops are `15.7%` of MAST failures. Always feed the failure log or escalate.
6. **Escalation that carries the whole chat.** Pass spec plus logs only.
7. **Running in the real checkout.** One bad run corrupts the tree; Aider-style auto-commit on main.
8. **Trusting `--bare` hooks.** Hooks are skipped; scope checks must be outside the agent process.
9. **Gates that skip green.** Quickshell scene suites exit `0` on skip (L15). Treat skip as fail.
10. **Verbose full history to a small model.** SWE-agent: collapsing old observations beat full history by `3.0` pts.
11. **Cost as dollars only.** Subscription runs show `0`; local runs are free. Record tokens and seconds.
12. **LLM judges as the only check.** Run the deterministic gate first, judge second.

---

## 9. Hitting 40% cheap

1. Tag each spec `cheap-eligible` only if sections 2 checks pass (files named, failing gate, bounded diff).
2. Typical eligible shapes: rename, add a test for a named function, mechanical config edit, doc or
   comment fix, add a lint rule with a fixture, template fill, `helm template` fix with a named error.
3. Not eligible: anything needing a design choice, cross-repo change, secret, cluster write, or merge.
4. Measure share from the run record: `tier=local` runs that ended `pass` divided by all runs.
   Report weekly; if under 40%, the fix is better specs, not a better model.

---

## 10. Gaps and caveats

1. Aider architect numbers are from one 2024 post on Exercism tasks; no local-model pairing tested.
2. SWE-bench figures are older agents/models; use for direction, not as targets for `qwen3-coder:30b`.
3. pi README flags read via unpkg `0.83.0`; hook API for blocking read from summary, not source.
4. Claude `--max-turns` and `--max-budget-usd` names: budget flag seen in headless docs; confirm with `claude --help`.
5. Paperclip, SWE-AF, TheBotCompany, Foreman claims are second-hand (X02), not re-read.
6. Not read: OpenHands source for the stuck detector (only its docs), Aider source for retry count (reflection limit).
7. No local run of these tools; nothing here is benchmarked on the 4090.

## Sources

- https://aider.chat/2024/09/26/architect.html
- https://aider.chat/docs/usage/lint-test.html
- https://aider.chat/docs/leaderboards/
- https://aider.chat/docs/config/options.html
- https://github.com/SWE-agent/mini-swe-agent (README, `config/default.yaml`)
- https://arxiv.org/abs/2405.15793 and https://arxiv.org/html/2405.15793v3
- https://arxiv.org/abs/2407.01489
- https://arxiv.org/abs/2407.16741
- https://docs.openhands.dev/sdk/guides/agent-stuck-detector
- https://code.claude.com/docs/en/headless.md
- https://code.claude.com/docs/en/hooks.md
- https://code.claude.com/docs/en/sub-agents.md
- https://unpkg.com/@earendil-works/pi-coding-agent@0.83.0/README.md
- https://docs.ollama.com/capabilities/structured-outputs
- https://openai.com/index/introducing-swe-bench-verified/
- https://metr.org/blog/2025-06-05-recent-reward-hacking
- https://git-scm.com/docs/git-worktree
- https://arxiv.org/html/2503.13657v3 (MAST, via X02)
- `.audit/agentic-factory/research/X01-paperclip.md`, `X02-software-factories.md`, `L15-tests-lint-gates.md`
