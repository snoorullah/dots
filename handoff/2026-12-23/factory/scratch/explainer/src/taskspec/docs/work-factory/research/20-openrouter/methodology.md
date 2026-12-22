# Methodology — evidence standard for "quality within 5% of the Sonnet baseline"

Written 2026-12-08. Team: Methodology (lead). $0 spent; no API key touched.
Evidence tags: `[M]` measured here now, `[V]` vendor/benchmark number, `[S]` stated in docs, `[U]` inferred.

> Headline: **the claim "within 5% of Sonnet" cannot be made on today's suite.** 14 tasks
> quantise pass rate at 7.1 points, and no token, cost or Sonnet-baseline number exists yet.
> Everything below is the cheapest path to a suite that *can* carry that claim.

---

## 1. What the existing evidence actually contains

Source: `/home/snoorullah/.local/state/model-bench/runs.jsonl`, 49 records, read 2026-12-08 `[M]`.

| Fact | Value | Tag |
|---|---|---|
| Runs recorded | 49 | `[M]` |
| Distinct tasks exercised | **2** of 14 (`py-intervals-total`, `sh-ops-human-secs`) | `[M]` |
| Outcomes | pass 22, fail_scope 11, refused 9, infra_error 4, agent_error 3 | `[M]` |
| Runs with `generated_tokens` | **1** of 49 | `[M]` |
| Runs with any cost field | 0 (no cost field exists in the record schema) | `[M]` |
| Sonnet / any hosted-model runs | **0** | `[M]` |
| Private task dir `~/.config/dots-work/model-bench/tasks/` | does not exist | `[M]` |

Per-cell pass rate on the 2 exercised tasks (pass / non-refused attempts) `[M]`:

| cell | pass | attempts | turns (pass runs) | wall_s |
|---|---|---|---|---|
| `qwen3.6-27b-coding/ollama/pi` | 5 | 5 | 7–11 | 17.6–23.3 |
| `qwen3.6-27b-coding/ollama/claude-code` | 5 | 5 | 4–7 | 8.8–24.9 |
| `qwen3-coder-30b/ollama/pi` | 4 | 11 | 16–21 | 21.5–69.6 |
| `qwen3-coder-30b/ollama/claude-code` | 2 | 5 | 4–6 | 6.9–10.1 |
| `qwen3.5-27b/ollama/pi` | 3 | 5 | 8–9 | 27.8–38.4 |
| `qwen3.5-27b/ollama/claude-code` | 2 | 5 | 6–7 | 29.1–32.1 |
| `qwen3.5-4b/llama-server/pi` | 1 | 1 | 7 | 7.7 |

### 1.1 The only measured token record

`qwen3.5-4b/llama-server/pi`, `py-intervals-total`, pass, 7 turns `[M]`:

```
prompt_tokens 2679   generated_tokens 1305   ttft_s 0.111   wall_s 7.726
tokens_source "llama-server /metrics counters, delta over the agent run"
```

**Do not use 2,679 as an input-token estimate.** Three reasons:

1. `KINDS = {"ollama","llama-server"}` only, and token metrics are read from
   llama-server `/metrics` / Ollama `eval_count`
   (`model_bench/runtime.py:336,446,462`) `[M]`. 48 of 49 runs are Ollama cells, which
   recorded none — so there is no token series at all, by design ("a value the bench could
   not measure is absent", README) `[M]`.
2. `llamacpp:prompt_tokens_total` does not count a cached prefix, so 383 prompt tokens per
   turn for an agent carrying read/bash/edit/write tool schemas is a **lower bound, not a
   measurement of what a hosted provider would bill** `[U]`.
3. OpenRouter bills uncached input in full. A budget built on this number underestimates.

> **Stage 1's first deliverable is a trustworthy token count, not a pass rate.**

---

## 2. Statistics: what 14 tasks can and cannot detect

Design: non-inferiority. H0: candidate pass rate ≤ baseline − δ. δ = 5 points of pass rate.

### 2.1 The quantisation wall

14 tasks → one task = **7.14 points**. The margin is 5 points. A 14-task suite run once
cannot express a 5-point difference at all; the nearest representable differences are 0 and
7.1. Repeats fix the *variance*, not the resolution of the per-task pass fraction, because
the 14 tasks are the population of task shapes we care about.

| suite size | 1 task worth of pass rate |
|---|---|
| 14 | 7.1 pt |
| 20 | 5.0 pt — bare minimum to *represent* δ |
| 40 | 2.5 pt |
| 60 | 1.7 pt |

### 2.2 How many clean runs a "≤5% worse" claim needs

Assume the baseline sits at ceiling (§4 argues it does). Then the claim reduces to
"candidate failure rate ≤ 5%". One-sided 95% Clopper-Pearson upper bound on the failure
rate, computed here `[M]`:

| n runs | k=0 fails | k=1 | k=2 | k=3 |
|---|---|---|---|---|
| 14 | 19.3% | 29.7% | 38.5% | 46.6% |
| 28 | 10.1% | 15.9% | 20.8% | 25.4% |
| 42 | 6.9% | 10.8% | 14.2% | 17.4% |
| 56 | 5.2% | 8.2% | 10.8% | 13.3% |
| **70** | **4.2%** | 6.6% | 8.7% | 10.7% |
| 140 | 2.1% | 3.3% | 4.4% | 5.4% |

Minimum n for a ≤5% upper bound with **zero** failures: **59 runs** `[M]`.

Consequences, stated plainly:

- 14 tasks × 5 repeats = 70 runs clears the bar — **only if all 70 pass.**
- **One** failure in 70 puts the bound at 6.6% and the "within 5%" claim dies.
- 14 tasks × 1 repeat can never support it (19.3% bound at best).
- The 14 tasks are not independent: one repo, 4 shapes, 3 of 14 are the same
  `sh-ops-*` file family. Effective independent units < 14, so the table above is
  **optimistic** `[U]`.

### 2.3 Paired per-task comparison

Preferred secondary read: McNemar on the 14 (or 20+) task pairs, candidate vs baseline at
equal repeat count, scoring a task as pass if ≥3 of 5 repeats pass. With 14 pairs, a
significant result needs ~6 discordant pairs — i.e. a 43-point gap. **McNemar on 14 pairs
is a detector for catastrophe, not for 5 points.** Report it as a guardrail; do not call it
a non-inferiority test.

### 2.4 What to report instead of a p-value

Report, per candidate, per task shape: passing runs / attempted runs, the Clopper-Pearson
95% interval, and the per-task repeat pattern (`5/5`, `3/5`, `0/5`). A model that is
`5/5` on 12 tasks and `0/5` on 2 is not "86% as good"; it has two holes, and the holes are
the decision.

---

## 3. Secondary quality signals (already recorded or one field away)

The gate is binary and generous — it passes any diff that makes the check script exit 0.
These are the signals that separate "passed" from "would ship":

| Signal | Where it comes from | Why it matters | Tag |
|---|---|---|---|
| `scope_violations` | `outcome.scope_violations`, recorded | **11 of 49 runs failed scope** — the dominant failure mode today, not wrong logic | `[M]` |
| `diff_lines` vs `reference.patch` | `outcome.diff_lines` recorded; reference line count is in the repo | measured spread is brutal: 3–85 lines on a task whose reference fits in 12 | `[M]` |
| `turns` | `metrics.turns`, recorded | 4 vs 26 turns on the same task = 6x the token bill for the same pass | `[M]` |
| retry variance | repeats | `qwen3-coder-30b/pi` went pass, pass, fail_scope, fail_scope, agent_error on one task | `[M]` |
| blind diff review | new: strip model id, Opus 5 ranks diffs against the reference on a 3-point rubric | catches "passes the gate, wrong abstraction" | `[U]` |

Composite gate for promotion, in priority order:

1. gate pass (binary, hard)
2. zero scope violations across all repeats (hard — a model that edits the test file is disqualified, not discounted)
3. `diff_lines ≤ max_diff_lines` (already enforced) **and** `≤ 2x reference.patch` lines (new, soft)
4. median turns ≤ 1.5x the Sonnet baseline's median turns (soft, cost proxy)
5. blind diff review ≥ "acceptable" on every task it passed (soft, sampled)

---

## 4. The Sonnet baseline, without spending OpenRouter money

### 4.1 Why the obvious route is blocked

`matrix.toml` runs Claude Code as `claude --bare ... --model {model_name}` with
`ANTHROPIC_BASE_URL = "{endpoint}"`, `ANTHROPIC_API_KEY = "bench-local"`, and the matrix
comment records that `--bare` "accepts only `ANTHROPIC_API_KEY` for auth" (no keychain)
`[M]`. The sandbox has an empty net namespace; the only route out is the bridge unix socket,
whose host half speaks **plain HTTP to `127.0.0.1:PORT`** (`model_bench/bridge.py` header)
`[M]`. So:

- the subscription OAuth token cannot reach a `--bare` agent;
- dropping `--bare` to get subscription auth re-admits hooks, plugins and `CLAUDE.md`, which
  makes the baseline incomparable to every candidate run — **do not do this**;
- mounting the subscription credential into the sandbox is both a secret-in-sandbox hole and
  a ToS question. Out of scope here.

### 4.2 The recommended baseline: the reference patch is the ceiling

Every task ships a `reference.patch` that `model-bench validate` proves fails on base and
passes the gate `[M]`. So the achievable pass rate is **100% by construction**, and the
reference's line count is the diff-size yardstick. Define:

- **Primary baseline = the reference ceiling (pass rate 1.00, diff = reference lines).**
- A candidate must then clear `failure rate ≤ 5%` (§2.2), which is *stricter* than beating
  Sonnet, because Sonnet is at or below the ceiling.

This costs $0 and removes the Sonnet-measurement problem from the critical path entirely.

### 4.3 Calibration: confirm Sonnet is at ceiling, cheaply

The ceiling substitution is only honest if Sonnet really is near 1.00 on these shapes. Buy
that one fact with a small, bounded OpenRouter spend, on the *same* bridge path as every
candidate, so the comparison is apples to apples:

- `anthropic/claude-sonnet-5` on OpenRouter: **$2.00 / $10.00 per M tokens** (in/out)
  `[M]`, catalog snapshot `/tmp/.../or-models.json`, fetched 2026-12-08 from
  `https://openrouter.ai/api/v1/models`.
- Calibration subset: 5 tasks (one per shape) × 3 repeats = 15 runs.
- Cost at the §5 planning profile: **$2.25** — see §5. That is 45% of the $5 budget for one
  fact. **Recommendation: run it with the `pi` agent only** (§5 shows the agent choice moves
  cost ~20x), which brings it to ~$0.28.

Caveats to record with the baseline, whichever route is taken `[U]`:

- OpenRouter routes `anthropic/*` through Anthropic's API, but routing, system-prompt
  injection and caching behaviour are not identical to Claude Code on the subscription;
  a Sonnet number measured here is "Sonnet via OpenRouter via this harness", not
  "Claude Code as the user experiences it".
- Baseline and candidates must share: agent id, agent flags, sampling (`temperature 0`,
  `seed 42`), task hash, base commit, sandbox profile hash. The record already carries all
  five — enforce equality at report time, do not assume it.

---

## 5. Budget arithmetic

Per-suite cost = `runs × (in_tokens × $in/M + out_tokens × $out/M)`, 70 runs = 14 × 5.

Token profiles. Only `P-pi` is measured, and it is a lower bound (§1.1); the `P-cc-*`
columns are planning bands for a Claude-Code-shaped agent resending tool schemas each turn
`[U]`.

Price tiers from the catalog snapshot, 2026-12-08 `[M]`
(`https://openrouter.ai/api/v1/models`):

| tier | $/M in | $/M out | example ids |
|---|---|---|---|
| free | 0 | 0 | `google/gemma-4-31b-it:free`, `nvidia/nemotron-3.5-lightning:free` |
| cheap | 0.03 | 0.13 | `openai/gpt-oss-20b`, `qwen/qwen3.7-flash` |
| nano | 0.10 | 0.40 | `openai/gpt-5-nano`, `google/gemini-2.5-flash-lite` |
| mid | 0.30 | 1.00 | `qwen/qwen3-coder`, `mistralai/codestral-2508` |
| plus | 1.00 | 5.00 | `openai/gpt-6.1-terra` class |
| sonnet | 2.00 | 10.00 | `anthropic/claude-sonnet-5` |

USD for **one candidate's 70-run suite** `[M]` (arithmetic on the above):

| tier | P-pi 2.7k/1.3k | P-cc-low 30k/2k | P-cc-plan 60k/3k | P-cc-high 120k/5k |
|---|---|---|---|---|
| free | 0.000 | 0.000 | 0.000 | 0.000 |
| cheap | 0.018 | 0.081 | 0.153 | 0.298 |
| nano | 0.055 | 0.266 | 0.504 | 0.980 |
| mid | 0.148 | 0.770 | 1.470 | 2.870 |
| plus | 0.644 | 2.800 | 5.250 | 10.150 |
| sonnet | 1.289 | 5.600 | 10.500 | 20.300 |

Reading of the table:

1. **The agent, not the model, is the budget.** Same model, `pi` vs a Claude-Code-shaped
   context = 10–20x. Run the screening stages on `pi`.
2. $5 buys, on `pi`: ~30 full suites at `mid`, or ~90 at `nano`. The budget is not the
   constraint — **the suite's 14 tasks are.**
3. $5 does **not** buy a Claude-Code-shaped Sonnet baseline ($10.50 at plan profile). Do not
   plan one.
4. Failures cost full tokens. A model that burns 26 turns and then fails scope costs ~4x a
   clean pass. Budget 1.5x the table.

Free-tier throughput, `[S]`
`https://openrouter.ai/docs/api_reference/limits` (read 2026-12-08): `:free` models are
capped at **20 requests/minute and 1000 requests/day** for accounts with ≥$10 all-time
credits purchased (the $34 balance qualifies; under $10 it is 50/day).

- Measured turns/run: 4–26, median ~7 `[M]`. ≥1 request per turn.
- 70-run suite ≈ 500–700 requests. **Stage 0 therefore fits roughly one free candidate per
  day**, and 20 rpm caps throughput at ~3 runs/min. Plan Stage 0 as a multi-day queue, not a
  batch.

---

## 6. Staged plan with numeric gates

Each stage has an entry gate, a spend ceiling and an exit gate. **No stage starts until the
previous stage's exit gate is met on recorded runs.** Spend is $0 until Stage 1.

### Stage −1 — harness prerequisites ($0, no API calls)

Not optional: the harness cannot run an OpenRouter model today.

| # | Prerequisite | Evidence it is missing |
|---|---|---|
| 1 | a remote runtime kind | `KINDS = {"ollama": Ollama, "llama-server": LlamaServer}`, `runtime.py:471` `[M]` |
| 2 | TLS egress on the bridge host half | it speaks plain HTTP to `127.0.0.1:PORT`, `bridge.py` header `[M]` |
| 3 | per-run token + cost capture from the response body | bridge logs method+path only, "request bodies are never logged", README `[M]`; no cost field in the record `[M]` |
| 4 | preflight that is meaningful for a remote model | today it reads VRAM, RAM, model-disk util — all irrelevant remotely `[M]` |
| 5 | a hard spend ceiling enforced by the harness, which refuses a run that would exceed it | nothing like it exists `[M]` |

Exit gate: `model-bench validate --all` green on 14 tasks, and a dry-run cell against a
local stub records non-null `prompt_tokens`, `generated_tokens` and `cost_usd`.

### Stage 0 — free models, $0

- Candidates: every `:free` id in the catalog that advertises tool calling (15 free-priced
  entries in the 2026-12-08 snapshot `[M]`; the subset with tool support is for the
  Catalog team to name).
- Run: 14 tasks × 1 repeat on `pi`. ~200 requests/candidate/day → 3–4 candidates/day inside
  the 1000/day cap.
- Purpose: a **kill filter**, not a measurement. 19.3% is the best bound 14 runs can give.
- **Exit gate to Stage 1:** ≥ 11/14 tasks pass **and** 0 scope violations **and** median
  turns ≤ 12. Anything else is dropped and not retried.
- Spend: $0. Record `cost_usd = 0`.

### Stage 1 — paid smoke, ceiling $1.00

- Candidates: Stage 0 survivors plus paid ids the Catalog team ranks in `cheap`/`nano`/`mid`.
- Run: 5 tasks (one per shape: python new-function, shell new-function, js/qml bug-fix,
  python write-test, nix eval-only) × 3 repeats = 15 runs on `pi`.
- First deliverable is the **measured token profile** per candidate — this replaces the
  `P-cc-*` guesses and re-prices every later stage.
- Cost: ≤ $0.05/candidate at `nano` on the measured profile; budget $1.00 covers ~20
  candidates even at 4x the measured tokens.
- **Exit gate to Stage 2:** 15/15 pass, 0 scope violations, and measured
  `$ per passing run` ≤ 1/20th of the Sonnet calibration figure.
- Also in Stage 1: the Sonnet calibration subset, `pi` agent, ~$0.28 (§4.3). Ceiling $0.50.

### Stage 2 — full suite, ceiling $3.00

- Candidates: at most the top 3 from Stage 1.
- Run: full suite × 5 repeats = 70 runs on `pi`, then **the single best candidate repeated
  on the `claude-code` agent** to measure the real factory context cost.
- **Exit gate (the "within 5%" claim):** 70/70 pass → 95% upper bound on failure rate 4.2%
  `[M]`. One failure → claim not made; report `6.6%` and either grow the suite (§7) or
  reject.
- Promotion also requires the §3 composite: 0 scope violations, diff ≤ 2x reference,
  median turns ≤ 1.5x baseline, blind review acceptable on a 5-task sample.

### Budget unlock rule

Request more than $5 only on a written Stage 2 record showing, for at least one candidate:
70/70 pass, 0 scope violations, and measured $ per passing task ≤ 1/20 of the Sonnet
figure. The ask then buys suite growth (§7), not more candidates.

### Kill rules

Stop and report, do not iterate, when any of these is recorded:

1. Any scope violation by a candidate in any stage → that candidate is out. It wrote outside
   `allowed_paths`; in the factory that is a bad commit.
2. Cumulative spend reaches 80% of the stage ceiling → stage halts.
3. Two candidates in a row fail Stage 1 for the same reason (e.g. tool-call malformation)
   → stop and fix the harness, the candidates are not the variable.
4. A candidate's measured `$ per passing run` exceeds 1/5 of the Sonnet figure → it is not
   worth the quality risk; drop it.
5. Any candidate requires loosening a gate, a `max_diff_lines`, or `forbidden_paths` to pass
   → stop. Moving the gate to fit the model voids the whole comparison.

### Ops limits once in production

$3/day, $15/week as the user set. Enforce in the harness (Stage −1 item 5) and against
`GET /api/v1/key` usage, not by reading the dashboard. Raise only on a recorded week where
the factory's measured $ per merged change beat the previous week's.

---

## 7. How the task suite must grow before "within 5%" is claimable

Today: 14 tasks, 2 ever run, 4 shapes, one repo, 0 private tasks `[M]`.

| # | Requirement | Why |
|---|---|---|
| 1 | **≥ 20 tasks** before any "within 5%" sentence is written | below 20, one task > 5 points (§2.1). Hard floor. |
| 2 | **40 tasks** target | 1 task = 2.5 pt, so a single flake does not kill a claim |
| 3 | ≥ 4 tasks per shape | per-shape pass rates are what routing decisions need; 1–3 tasks per shape gives none |
| 4 | tasks from ≥ 2 repos | all 14 sit on one `dots` base commit; shape diversity is confounded with repo familiarity |
| 5 | every new task passes `validate` | fails on base, passes with reference, reference in scope — already enforced |
| 6 | all 14 existing tasks exercised at least once locally first | 12 have never run; an unexercised task is an untested gate, and a gate bug reads as a model failure |

Shapes the factory actually spends Claude on, in priority order for new tasks:

| Priority | Shape | Have | Want | Note |
|---|---|---|---|---|
| 1 | diff-edit from a written spec (bug-fix in existing code) | 3 | 10 | the single most common factory job |
| 2 | test writing against existing behaviour | 2 | 8 | `py-categorize-tests`, `sh-ops-waybar-tests` are the only two; both allow 90 diff lines, so the scope signal is weak |
| 3 | shell / ops scripts | 4 | 8 | already the weakest area measured: 3 of 4 cells failed scope on `sh-ops-human-secs` `[M]` |
| 4 | nix (eval-only and build) | 1 | 6 | `nix-adhanpy-meta` only; nix is where a cheap model is most likely to hallucinate attrs |
| 5 | QML / JS (Quickshell surface) | 3 | 6 | tagged `qml-js`; the desktop shell work lives here |
| 6 | multi-file change (2–3 files, one spec) | **0** | 4 | every current task is single-file. The factory's real work is not. **Biggest gap.** |
| 7 | refactor with no behaviour change | 1 | 4 | `py-launcher-math-plural`; the shape where gates pass and quality still drops |

> Until shape 6 exists, a passing suite says a model can edit one file. It says nothing
> about whether it can be a factory worker.

---

## 8. Open questions for the other teams

1. **Catalog team:** which catalog ids advertise tool/function calling, and which of the 15
   `:free` entries do? Stage 0 is empty without that list. Note the 7 `~`-prefixed and
   `:batch`/`:tee` variants in the snapshot — `:batch` halves price but its latency makes it
   unusable for an interactive agent; exclude from candidate lists, keep for a later
   offline-review role.
2. **Harness team:** Stage −1 items 1–5, and specifically whether the bridge should terminate
   TLS on the host side (keeps the key out of the sandbox) — the only design that keeps the
   existing "no secrets inside" property.
3. **Anyone:** is a Sonnet baseline via OpenRouter acceptable as the calibration reference,
   given §4.1 blocks the subscription route? If not, the reference ceiling (§4.2) is the
   only baseline, and the word "Sonnet" should leave the claim entirely — it becomes
   "within 5% of the reference solution".
