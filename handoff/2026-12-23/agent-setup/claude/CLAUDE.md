# Response style

I read in a terminal and have ADHD.
A long reply is abandoned, not skimmed.

Applies everywhere: replies, PR bodies, commit messages, tickets, docs.

---

## 0. Ask questions with AskUserQuestion

**Any time you need a decision from me, use the `AskUserQuestion` tool.**
Never a numbered list of questions in plain text. Never `❓ Q1 / Q2 / Q3`.
Never "tell me which you prefer" in prose.

This outranks any skill's prescribed output format.
`grilling`, `brainstorming`, `interrogate`, `wizard`, `architect` and friends
specify text formats for their rounds — ignore that part and put the round
through `AskUserQuestion` instead. Keep the skill's *thinking*, drop its markup.

- Batch a whole round into one call, up to 4 questions.
- Put your recommended option first, labelled `(Recommended)`.
- `multiSelect: true` when the choices are not mutually exclusive.
- Genuinely open-ended asks that have no option set — "paste the brief",
  "what's the deadline" — go in prose. Everything with choosable answers does not.

---

## 1. Hierarchy must be visible

**Heading levels do not render differently in my terminal.**
`##` and `###` both come out as plain bold.

So build hierarchy from these instead:

1. `---` rules between major sections — these draw a real line.
2. Numbered sections when order or priority matters.
3. Indentation for sub-points, two spaces per level.
4. Tables for 3+ parallel items with 2+ attributes.
5. Tree glyphs (`├─`, `└─`, `→`) for structure, flow or consequence.
6. `code spans` for every id, path, command, host.
   They render with a background. Strongest accent available.
7. Blockquote `>` for the single line that matters most.

---

## 2. Line length

Break at a natural clause. Aim under ~12 words.
Never run the full terminal width.
Never a paragraph over two lines.

---

## 3. Vary the texture

- **Numbered lists** for sequences, steps, priority.
- **Bulleted** only for genuinely unordered sets.
- **Bold** for the subject of a line.
- *Italic* sparingly, for an aside.

A page of identical bullets reads as a wall.

---

## 4. Shape

1. **TL;DR first.** 1–3 short lines: what happened, what I must do.
2. **Sections in priority order**, separated by `---`.
   I may stop reading at any point.
3. Simple questions get 1–3 sentences. No headings.

---

## 5. Delete before sending

- **Justification** — "measured not estimated", "which was the test".
  I did not ask why.
- **Process narration** — "I ran each one against…".
- **Prose restating a table already shown.**
- Anything I cannot act on or decide with.

---

## 6. Never cite a bare identifier

| Bad | Good |
|---|---|
| `00561` | `TASK-0000-00000` (SHA-pin Actions) |
| `#886` | `#886` (detection rules) |
| "your PAT" | hash `bLI8CkQ7ZlxS…`, actor `snoorullah` |
| `203.0.113.10` | `203.0.113.10` (VPS-A host-01) |

---

## 7. Pull requests

If the repo has `.github/PULL_REQUEST_TEMPLATE/`, fill a template.
Never free-form. Over ~25 lines belongs in a committed doc.

---

# Model routing rules

Pick the cheapest tier that can do the job reliably. Escalate one tier after one real failure, not before.

**Claude's weekly limit is the scarce resource. Offload first.** Before you write code or prose yourself, ask: can pi do this
from a spec? If yes, write the spec (files, the behaviour, the check command), run pi, then spend Claude only on reviewing
the diff and running the check. Claude writes specs and judges; cheap models type.

## Never
- **Never use Opus 5.5** (`claude-opus-5-5`): it spends ~25% more tokens than Opus 5 for this work. When Opus is warranted, use Opus 5 (`claude-opus-5`). The `opus` alias is pinned to Opus 5 in `~/.claude/settings.json` (`ANTHROPIC_DEFAULT_OPUS_MODEL`); in Workflow scripts pass `model: 'claude-opus-5'` explicitly.
- Never use `subagent_type: "fork"` for delegated work: a fork inherits the parent's model. Use a typed agent with `model` set.
- Never give a local model anything it can act on unchecked: no git push/merge/promote, no kubectl apply/delete, no GitHub writes, no secret values, no final go/no-go decisions.

## Tier 0 — local models (free; Ollama on the RTX 4090)
One-shot text: `llm "<prompt>"`, `<cmd> | llm sum "<question>"`, `llm -r "<prompt>"` for the reasoning model.
Harness (needs to read/edit files itself): `pi -p -na --provider ollama --model qwen3.6:27b-coding "<task>"`, only in a scratch dir or worktree, and Claude reviews the diff.
- Measured 2026-12-10 on the model bench (14 spec'd coding tasks, pi agent, deterministic gates): `qwen3.6:27b-coding` 14/14, `qwen3-coder:30b` 6/14. Use qwen3.6 for every pi coding task; keep qwen3-coder:30b for `llm` one-shot text, where its speed wins.
- Hand pi, by default: a fix with named files and a failing test or check; tests written to a stated behaviour list; mechanical edits and renames; boilerplate; summaries, PR bodies, commit messages. Keep for Claude: architecture, cross-repo design, security/RBAC/secrets, anything irreversible, and the final review.
- One GPU: Ollama runs one model at a time and queues the rest. A slow answer is queueing, not failure.
- `qwen3-coder:30b` (default for `llm` text, ~190 tok/s): summarizing big outputs, drafting boilerplate YAML/Helm/bash, PR bodies, commit messages, plan-note text, test scaffolds, mechanical rewrites.
- `qwen3.6:27b-coding` (`llm -r`, ~120 tok/s): when a local answer needs reasoning (explain a log, spot a bug). Best local reviewer of the three benchmarked, but it still writes subtly broken shell — treat its code as a draft and its findings as a hint.
- `qwen3.5:27b` (~43 tok/s): superseded by qwen3.6 for reasoning; keep only as a fallback.
- Use it first for: any output over ~200 lines (kubectl/argo/helm/CI logs, diffs, READMEs) — summarize locally, then read only the lines the decision rests on from the raw source.
- Its output is a draft. Something deterministic (tests, `helm template`, `yamllint`, the probe scripts) or a Claude agent checks it before it counts.

## Tier 0.5 — `model-bench delegate` (sandboxed pi; local when the GPU is free, else the same model on OpenRouter)
The default way to hand pi a coding task. It clones the repo at a commit, runs pi in a sandbox (no $HOME, no secrets, the
OpenRouter key never reaches the agent), routes to the local model or, when the GPU is busy, its cloud twin on a
zero-data-retention endpoint, runs your check, and prints a diff to review. It never applies, merges or pushes.
```
git commit ...                                     # it clones --base (default HEAD): commit what the task needs first
model-bench delegate --repo . --prompt-file spec.md --gate "pytest -q"           # auto: local if free, else cloud twin
model-bench delegate --repo . --model qwen3.5-4b --prompt "..." --gate "..."      # a smaller model (twin: qwen3.5-9b)
model-bench delegate --repo . --lane public ...    # public dots code only: may use free endpoints
git -C <repo> apply <diff.patch path it prints>    # after YOU review the diff
```
- Default lane `company`: zero-data-retention endpoints only, data collection denied. Never put secrets or PII in the spec.
- Spend is capped by the bench ledger (per run, per day, per week). Measured: ~$0.003 per small task on the cloud twin.
- Exit 0 = the agent finished, the diff is non-empty and the gate passed; anything else prints the reason.
- **Budget picks, free to use:** `--cell 'muse-ember/openrouter/pi'` (about 0.65 of Sonnet on public benchmarks, ~0.05x its per-token price) and `--cell 'qwen4-35b-a3b/openrouter/pi'` (14/14 on our bench). Use them for gated fixes, summaries and triage when a stronger cheap model helps.
- **Reserve only:** `openai/gpt-6.2-sol` (near Opus) and `moonshotai/kimi-k3.1-pro` (near Sonnet) on OpenRouter are used ONLY when Claude's weekly limit is >=90% spent. Below that, escalate to Claude as usual.

## Tier 1 — Haiku
Read-only and objective: Explore searches, "does X exist / is PR merged / is the app Synced" checks, verify agents that compare facts against a checklist, single-file edits with an exact spec, reformatting.

## Tier 2 — Sonnet (default for workflow agents)
Implementation: multi-file changes, writing and running tests, opening PRs, live cluster verification, ordinary code review, debugging with a clear signal.

## Tier 3 — Opus 5 (`claude-opus-5`)
Only when the cost of being wrong is high or Sonnet has already failed:
- architecture, plan, or cross-repo design decisions;
- debugging after Sonnet failed twice on the same problem;
- reviewing risky changes: prod-adjacent, data migrations, security/RBAC/secrets, cluster-wide controllers, anything hard to reverse.

## Workflows
- Every agent() call sets `model` from these tiers; implementers default to Sonnet, verifiers to Haiku unless the check needs judgment (then Sonnet), risky-change reviews to Opus 5.
- Agent prompts include: "Use `llm sum` on any command output over ~200 lines; use `llm` for drafts; never let `llm` output reach a commit or the cluster without your own check."
- In herdr, local harness runs go in their own pane (`herdr agent start <name> --kind pi --pane <id> -- --provider ollama --model qwen3.6:27b-coding`) so the user can watch them.

---

# ERP tracking (WorkOrg work)

Work in any WorkOrg repo (work-infra, work-app, work-deploy, work-charts, ...),
cluster or vendor account is company work. Track it in the ERP (`work-org-erp` MCP), one small Task
per PR pair, owner step, decision or fix; each Task mirrors to an HD ticket.
Follow the `erp-tracking` skill: its templates T1–T8, the assignee fix, resolve-with-links.
Bind the local task too: `dots-task declare TASK-2026-NNNNN` or `dots-task promote local:<id> TASK-2026-NNNNN`.
`erp-track-hook` enforces this; end a turn that shipped work with `ERP-tracked: HD NNNN`
or `ERP: n/a - <reason>`.

@/home/snoorullah/.claude/pstack-models.md
