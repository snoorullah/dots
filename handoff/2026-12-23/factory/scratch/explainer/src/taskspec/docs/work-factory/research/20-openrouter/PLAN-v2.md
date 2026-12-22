# PLAN v2: OpenRouter cost reduction, one $5 budget

Date 2026-12-08. Replaces `PLAN.md` §4–§9. Leaves `PLAN.md` and `IDEAS.md` as they are.
Tags: `[M]` measured now · `[V]` vendor/benchmark · `[S]` docs · `[U]` inferred.
Prices are per 1M tokens, from the public `/api/v1/models` and `/endpoints` re-read today `[M]`.

**TL;DR**
1. $0 comes first: context-ownership check, record pre-checks, harness build, then free models. Paid spend starts at Stage 1a.
2. All stages together project to **$3.86**. The ledger stops at $4.75, and the key's own `limit=5` stops at $5 `[M]`.
3. 14 tasks support kill decisions only. Claiming "≤5% failures" needs **≥59 distinct tasks** with 0 failures.

---

## 1. Corrections to the critic

| # | Critic said | Verdict |
|---|---|---|
| A1 | "no OpenRouter-side cap" | **Wrong.** The bench key has `limit=5` and no reset `[M]`. The user read this today with `GET /api/v1/key` |
| — | "cited files missing" | **Wrong.** They all exist `[M]`, see below |
| A1 (what still holds) | | One in-flight request can still go over the cap `[S]`. Other keys on the account are not capped by this key. So the ledger stops at $4.75 |

Files that exist in `research/20-openrouter/` `[M]`:
- `catalog.md`, `harness-design.md`, `methodology.md`
- `platform-limits.md`, `platform-routing.md`, `platform-agents.md`
- `evidence-{deepseek-v3,deepseek-v4,flint,gemma,glm,kimi,minimax,mistral,nemotron,particle,qwen3-coder,qwen3}.md`

In model-bench `[M]`:
- Code: `bridge.py`, `runtime.py`, `record.py`, `sandbox.py`, `matrix.toml`, `tests/fake_server.py`
- Run history: `runs.jsonl` with 49 records, and 36 `transcript.jsonl` files

Adopted from the critic: A2–A7, B1–B5, C1–C3, D, E1, F5, G1–G5, H1, H4, H5.
Deferred to the ops phase: H2 (uptime), H3 (expiry watcher). Out of scope for $5: E2–E5.

---

## 2. Step 0, $0: who owns the context window

> The IDEAS risk: if pi or Claude Code control the prompt, IDEAS #1, #6 and #7 are out of our hands. This step settles it before any spend.

What reading the code already shows `[M]` (pi 0.85.1, `dist/bundle/chunks`):
- **Compaction.** pi compacts on its own (`compaction.enabled`, `reserveTokens`, `keepRecentTokens`).
- **Cache markers.** pi can add `cache_control` to the system prompt, the last tool and the last message.
- **Session header.** pi sends `x-session-id` only when `sendSessionAffinityHeaders` is on. Its default is `false`. The OpenRouter format applies only when the `baseUrl` is OpenRouter.
- **Through our bridge** (`provider bench`, `127.0.0.1`), pi sends **no session header**. The bridge must inject `session_id` `[S]`.

Dynamic check (C0): pi and `claude --bare` × 3 local tasks on Ollama `qwen3-coder:30b`, through build step 1.

| Measure | Decision |
|---|---|
| share of request *i* bytes repeated unchanged as the prefix of *i+1* | ≥95% → the bridge's `session_id` controls caching → keep IDEAS #1 |
| changing content in the system prompt (date, cwd, ids) | present → drop IDEAS #1 from Stage 1b (saves $0.03) |
| pi compaction events in 30 turns | any → turn off compaction per run and record it |
| `cache_control` and headers sent | recorded. This sets the Haiku cache price used in the projections |
| request body size per turn | first **local** multi-turn profile (F5, part 1) |

IDEAS pre-checks: run on the 36 transcripts now, then again on Stage 0.

| # | Check | Kill rule |
|---|---|---|
| P1 | % of tokens spent before the first `edit`/`write` | <15% → kill IDEAS #16 (context pack) |
| P2 | % of output tokens inside `edit`/`write` arguments | <25% → fast-apply stays rejected |
| P3 | % of input coming from tool results over 200 lines | <20% → kill IDEAS #3 (compressor), Stage 4 is cancelled |

Also at $0:
- **Run all 14 tasks locally once.** 12 have never run `[M]`.
- **Desk checks by the user:**
  - Auto-top-up is off.
  - `byok_usage` is 0.
  - Note the paid and free training/privacy toggles.
  - The $15 checkout fee line reads `$0.83` (IDEAS #2).

---

## 3. Build list, in order, test-first

All tests run against `tests/fake_openrouter.py`, with no network. T1–T39 are the tests in `harness-design.md` §10.

| # | Step | Tests to write first | Unblocks |
|---|---|---|---|
| 1 | `bridge.py host --capture-bodies DIR`, **local kinds only** | `test_capture_bodies_one_file_per_request`, `test_capture_refused_for_openrouter_kind` | §2 C0, P1–P3 |
| 2 | OpenRouter host mode: path map, Bearer injection, deny `/key` `/keys` `/credits` `/generation` | T1–T9 | the key exists only in the host process |
| 3 | Key-leak hardening (§7) | K1–K6 | — |
| 4 | Matrix + remote preflight + `lane` (§7) | T36–T39, P1–P4 | — |
| 5 | Shaper: pin, `max_tokens` clamp, `max_price`, `session_id`, suffix denylist | T10–T15, `test_shaper_clamps_max_tokens`, `test_shaper_sets_max_price_from_pin`, `test_shaper_injects_session_id_per_run`, `test_shaper_denies_plugins_online_nitro_floor_exacto`, `test_free_cell_forces_max_price_zero` | A6, A7 |
| 6 | Usage tee → record (reasoning, cached and cache-write tokens) | T16–T22, `test_record_counts_reasoning_and_cache_write_tokens` | F5 |
| 7 | **Ledger with write-ahead reservation** (§5) | T23–T26, T28–T31, L1–L8 | **← the line. No real key before this passes** |
| 8 | Error classes | T32–T35, `test_402_and_403_with_limit_source_both_hard_stop` | — |
| 9 | `model-bench replay`: sends recorded bodies through the bridge and ledger | `test_replay_goes_through_ledger` | Stage 1b. A `curl` call with the key is never allowed |

T27 (UTC windows) is replaced by L7 and L8.

---

## 4. Stages, one $5

Planning profile before anything is measured `[U]`, pi, per run:
- **Requests:** 8 per run (median measured turns ≈7 `[M]`)
- **Input:** 40k cumulative, no cache hits assumed
- **Output:** 4k, plus 8k on models with reasoning on
- **Padding:** ×1.5 for failures
- **Run cap:** 3× the unpadded figure, at least $0.005. The bridge enforces it (§5)

| stage | models | tasks × reps | runs | projected | ceiling | exit gate |
|---|---|---|---|---|---|---|
| **−1** | local only | 14 × 1 | 14 | $0 | $0 | §3 steps 1–8 pass; a stub cell records `cost_usd` |
| **0** | 7 `:free` ids (`PLAN.md` §2a), re-fetched each day | 14 × 1, plus a variance probe 3 × 5 on `flint` | 113 | $0 | **$0** (`max_price` 0) | ≥11/14 pass, 0 scope violations, median turns ≤12 |
| **1a** | `deepseek-v4.1-flash-1017` @ `sail-research/fp4` | ≤12 requests | — | $0.01 | $0.05 | probes P-a…P-f all recorded |
| **1b** | same, plus `glm-5.3-flash` @ `relace/fp4` | IDEAS #1, #6, #7 replays | ~95 req | $0.05 | $0.06 | IDEAS gates (below) |
| **1c** | 8 paid (table below) | 5 × 1, plus 6 tool probes each | ≤56 | $0.50 | $0.60 | per model: 5/5, 0 scope violations, cost ≤ Haiku |
| **2** | ≤3 survivors | 14 × 2 | ≤84 | ≤$1.20 | $1.25 | 14/14 tasks, 0 scope violations, composite |
| **3** | 1 winner on `claude-code` | 5 × 1 | 5 | $0.27 | $0.30 | cost number only |
| **4** | `v4.1-flash-1017`, compressor arms A/B | 14 × 2 | 28 | $0.07 | $0.10 | IDEAS #3 gate |
| **2b** | survivors, **new tasks only** | ≤26 new × 1 | ≤78 | ≤$1.12 | $1.50 | opens only once the suite has ≥20 tasks |
| **Σ** | | | | **$3.22** | **$3.86** | ledger stop $4.75; $0.89 left unallocated |

Stage 1c models: endpoint, price `[M]`, padded projection per run, and run cap.

| id | pin | $ in/out | proj/run | cap/run |
|---|---|---|---|---|
| `z-ai/glm-5.3-flash` | `relace/fp4` | 0.04/0.078 | $0.0038 | $0.0075 |
| `deepseek/deepseek-v4.1-flash-1017` | `sail-research/fp4` | 0.02/0.20 | $0.0024 | $0.005 |
| `openai/gpt-oss-120b` | `near-ai/fp4` | 0.03/0.15 | $0.0045 | $0.009 |
| `qwen/qwen4-35b-a3b` **new** | `primeintellect/fp8` | 0.06/0.36 | $0.0058 | $0.012 |
| `particle-ai/particle-1` | `particle-ai/us` | 0.07/0.50 | $0.013 | $0.026 |
| `deepseek/deepseek-v3.2` | `deepinfra/fp4` | 0.26/0.38 | $0.018 | $0.036 |
| `qwen/qwen3-coder-next` | `parasail/bf16` | 0.12/0.80 | $0.012 | $0.024 |
| `anthropic/claude-haiku-5.5` | `google-vertex/global`, no seed | 0.10/0.50 | $0.009 | $0.018 |

Cut by the A5 rule (projection over ceiling → drop, never raise):
- **`kimi-k2.7-code`:** $0.06 per run at $3 out → $1.68 for Stage 2.
- **`minimax-m4`:** see §9.
- **Sonnet calibration:** $0.30 per run padded, and 3 runs calibrate nothing. See decision 1.

Reasoning: `reasoning.max_tokens` 2048 where `supports_max_tokens`. Per request, `max_tokens` is clamped to 4096.

Gates and probes:
- **1a probes:**
  - **P-a/P-b:** `usage.cost` arrives on `/chat/completions` and on `/messages`.
  - **P-c/P-d:** `max_price` set below the price → refused at $0; set above → served. This confirms the units.
  - **P-e:** a pin with `zdr:true` to a non-ZDR endpoint → hard error, no fallback.
  - **P-f:** abort the stream after the first chunk, then read the charge from `/generation`. This measures A3.
  - **Dropped:** the key-limit status code. Measuring it needs a management key; 402 and 403 are both treated as a hard stop.
- **1b, IDEAS gates:**
  - **#1:** pass if cached/prompt ≥0.85 with `session_id` and ≤0.40 without it.
  - **#6:** pass if the second identical request shows `HIT` and costs $0.
  - **#7:** `:batch` is ≥15% below sync and its median is <30 min. If `:batch` needs a path outside the allowlist → drop it; the allowlist is not widened.
- **Free pre-checks, Stage 0:**
  - **#5 decider AUROC** on 14 tasks: a kill test only (<0.70 → kill). n=14 cannot prove a pass.
  - **#4 cascade math:** $0 arithmetic on local p₁, Stage 2 p₂ and the Haiku×20 cost.
- **Flake policy (C3):** a failed task gets one rerun. Pass on rerun → recorded as a flake. 2 flakes or any hard fail → out.
- **Composite (D), numeric. The baseline is Haiku 5.5 on the same tasks:**
  - 0 scope violations
  - `diff_lines` ≤ 2× `reference.patch` on ≥90% of passes
  - median turns ≤ 1.5× Haiku
  - `wall_s` ≤ 3× Haiku (H1)
  - Blind review rubric, scored 0/1/2: mean ≥1.0 and no 0, on 5 tasks. Done in the user's Claude session; its tokens count in §8.
- **Stage 0 → paid:**
  - The F5 profile, part 2, is billed `prompt_tokens` per request on free models: p50/p90 cumulative input per run.
  - The p90 re-prices 1c before 1c starts. If a padded projection breaks a ceiling → cut the most expensive model first.

Kill rules, numbered:
1. Any scope violation → the model is out.
2. Spent plus open reservations reach 80% of a ceiling → the stage halts.
3. Two models fail for the same reason → stop and fix the harness.
4. Measured $/passing run > Haiku 5.5's → out. This is the one cost threshold: it equals 1/20 of Sonnet at equal tokens `[U]`.
5. Output tokens > 3× the profile → re-project. Cut if a ceiling breaks.
6. Any request to loosen a gate → the programme stops.
7. `providers_served` ≠ the pin → `infra_error`.
8. The key-leak grep hits → everything halts and the user rotates the key.
9. Ledger vs key drift > 10% or > $0.05 → halt.
10. Price drift > 10% on a pinned endpoint at stage start → re-project and cut.

Budget unlock (more than $5): only on a written Stage 2 record where one model passes 14/14, has 0 scope violations and costs ≤ Haiku. The extra money buys suite growth.

---

## 5. Spend safety (A2–A7)

| Hole | Mechanism | Tests |
|---|---|---|
| A2 crash between send and append | `spend.jsonl` lines `reserve` → `settle`/`void`. Reserve = `ceil(body_bytes/3)·max(p_in, p_cache_write) + max_tokens·p_out`. `spent = settled + open reserves` | L1 `test_reserve_written_before_send`, L2 `test_crash_keeps_reservation_charged` |
| A3 aborted or cut-off stream | no `usage` → the reservation stays as the charge until host-side `/generation?id=` settles it | L3 `test_aborted_stream_charged_at_reservation`, L5 `test_generation_reconcile_settles` |
| A4 agent-internal retries | every HTTP request gets its own reservation; cap 30 requests per run; the run $ cap is checked with the next reservation included | L4 `test_request_cap_counts_agent_retries` |
| A6 top-up, BYOK, plugins | desk check (§2); shaper denies `plugins`, `:online`, `:nitro`, `:floor`, `:exacto`, `models[]`; cache-write price used in reservations | shaper tests in §3 step 5 |
| A6/A7 price drift | per-request `max_price` = pinned price ×1.10; re-fetch `/endpoints` at each stage start; >10% → refuse | L6 `test_price_drift_refuses_stage` |
| reconcile | at stage start and end: ledger sum vs Δ all-time `usage` from `/api/v1/key` | T31 |

---

## 6. Statistics, honestly (C1, C2)

**Repeat policy:**
- Settings: `temperature 0`, plus `seed` where the endpoint lists it.
- **Effective n = distinct tasks.** Repeats only detect flakes and provider nondeterminism.
- The Stage 0 variance probe measures how often T=0 repeats give different diffs.
- Effect: `PLAN.md`'s "70 runs → 4.2%" is withdrawn.

One-sided 95% Clopper-Pearson upper bound on the failure rate, n = tasks `[M]`:

| tasks | 0 failures | 1 failure |
|---|---|---|
| 5 (Stage 1c) | 45.1% | — |
| 14 (Stage 2) | 19.3% | 29.7% |
| 20 | 13.9% | 21.6% |
| 40 | 7.2% | 11.3% |
| **59** | **4.95%** | 7.8% |
| **94** | 3.1% | **4.95%** |

What each stage can say:

| Stage | Can say | Cannot say |
|---|---|---|
| 0 | "fails ≥4 of 14 → dropped"; the token profile | anything about quality; not reusable as evidence |
| 1c | "broken on our harness", cost per run | ranking |
| 2 | per-task holes; "0/14 failures, bound 19.3%" | "≤5%", "within 5% of Sonnet" |
| 2b at 40 tasks | bound 7.2% | ≤5% |

Suite growth required:
- **≥20 tasks**, including **4 multi-file** (0 today `[M]`), before 2b.
- **≥59** before any "≤5%" sentence.
- Tasks from **≥2 repos**.

The word "Sonnet" leaves all quality claims unless decision 1 is reversed.

---

## 7. Key leaks and privacy, enforced in the bridge

The sandbox runs `bwrap --clearenv` with `/home` behind a tmpfs `[M]` (`sandbox.py`). The key file must therefore live under a hidden root.

| Test | Asserts |
|---|---|
| K1 `test_key_file_invisible_inside_sandbox` | `cat $KEY` inside bwrap → ENOENT. Preflight refuses a key path outside the hidden roots or inside any bind |
| K2 `test_key_env_name_stripped_from_children` | `MODEL_BENCH_OPENROUTER_KEY_FILE` is absent from the agent and gate environments |
| K3 `test_upstream_error_body_redacted` | an upstream 4xx that echoes `Authorization` → `[redacted]` in `bridge.jsonl` and in the body the agent sees |
| K4 `test_host_greps_artifacts_for_key_on_exit` | **every real run:** the host greps the run dir, `runs.jsonl`, `spend.jsonl` and `runtime.log` for the raw and base64 key → `infra_error: key_leak`, matrix halts |
| K5 `test_refuses_management_key` | `/api/v1/key` shows `is_management_key:true` → refuse. The management key stays in the user's dashboard only |
| K6 | the leak tests are added to `tests/all.sh`, which runs locally on every change |

| Test | Privacy rule (G1–G5) |
|---|---|
| P1 `test_matrix_requires_lane` | every cell declares `lane = "public"` or `"company"`. No default |
| P2 `test_company_lane_forces_zdr_and_deny` | the shaper forces `zdr:true`, `data_collection:"deny"`, `allow_fallbacks:false`. The agent cannot override them |
| P3 `test_company_lane_refuses_free_and_non_zdr_pin` | preflight refuses `:free` ids and any pin absent from `/endpoints/zdr` |
| P4 `test_company_lane_hard_fails_no_fallback` | no endpoint matches → `refused: privacy`. Never retried, never re-routed |

This programme runs the `public` lane only. Task fixtures pass the `dots` public-repo lint before reaching `:free`.

---

## 8. The "less Claude" metric (D)

| Metric | Source, $0 | Gate to keep the cheap lane `[U]` |
|---|---|---|
| Claude tokens per merged change | Claude Code transcripts `~/.claude/projects/**` usage × merged PRs (`gh`) | −30% vs a baseline week |
| Claude API-equivalent $ per merged change | same, × list price | −30% |
| escalation rate | cascade log: share of tasks escalated to the Claude tier | ≤40% |
| review overhead | Claude tokens spent on cheap-tier diffs | smaller than the saving |
| quality guard | reverts or fix-ups within 7 days per merged change | not up |

Measure the baseline week before the ops phase starts.

---

## 9. Shortlist changes (E1, checked today `[M]`)

| id | Public catalog | Verdict |
|---|---|---|
| `qwen/qwen4-35b-a3b` | exists; 11 endpoints; `primeintellect/fp8` $0.06/$0.36 (flex $0.03/$0.18); 9 of 11 on the ZDR list; optional reasoning | **added to 1c.** No coding evidence in our files `[U]` |
| `qwen/qwen4-max` | $1.425/$4.275, Alibaba only, not ZDR | out: price |
| `minimax/minimax-m4` | exists; **one** endpoint (Minimax, quant unknown); $0.80/$3.10; not on the ZDR list; mandatory reasoning | **out of $5**, budget unlock only |

Prices of the other pins match `PLAN.md` today `[M]`. Model-level list prices differ from endpoint prices, so always use the endpoint price.

---

## 10. Ops: $3/day, $15/week

| Layer | Mechanism |
|---|---|
| ops key | a **separate** key from the $5 bench key: `limit=3`, `limit_reset=daily`, so OpenRouter enforces a UTC backstop `[S]` |
| weekly | Guardrail if a personal account has it `[U]`. Regardless, the dispatcher refuses when `usage_weekly` ≥ $15 |
| ledger | the same flocked `spend.jsonl` for every dispatcher (fixes the H4 race), with write-ahead reservations |

Days follow work sessions, not UTC (H5):
- **Tagging.** Each ledger line carries `ts_utc` and `work_session`, from the local timetrack store (login → logout) `[U interface]`.
- **Day cap.** $3 per work session (ledger) **and** $3 per UTC day (key). The effective cap is whichever binds first.
- **Midnight.** A session crossing UTC midnight is still capped at $3 by the ledger. Two sessions in one UTC day share the key's $3.
- **Week cap.** $15 is the sum of sessions starting in the local ISO week, and also `usage_weekly` (Monday 00:00 UTC). Either one blocks.
- **Reconcile.** At session start and end, compare against Δ of all-time `usage`. That counter has no window, so it cannot disagree with either window.

> Raising rule: raise only after a recorded week where Claude $ per merged change beat the previous week, with pass rate not down. Raise at most 2× at a time.

---

## 11. Open decisions, recommended answer first

| # | Decision | Recommend | Why |
|---|---|---|---|
| 1 | Run a Sonnet calibration? | **No.** Quality baseline = reference patch. Cost baseline = Haiku 5.5 measured × 20 (Sonnet 5.5 is exactly 20× Haiku on in and out `[M]`; cache read is only 10×; equal token use `[U]`) | 2–3 runs cost $0.60–0.90 and bound nothing (3/3 → 63%) |
| 2 | Repeat policy | **T=0 + seed; n = tasks**; repeats only for flakes | honest; it removes the false 4.2% claim |
| 3 | What does "day" mean for caps? | **The work session** in the ledger, with the UTC key limit as backstop | matches your rule; the key still catches ledger bugs |
| 4 | Kimi K2.7-code, MiniMax M4 | **Out of this $5**; budget unlock only | each projects over its stage ceiling |
| 5 | When to grow the suite | **To 20 tasks (4 multi-file) before 2b**; 59 before any ≤5% sentence | n = tasks is the only lever left |
| 6 | Who holds the management key, and where | **Your dashboard only.** Never on the bench path; you mint the ops key by hand | K5; a management key can mint uncapped keys |

## Approved 2026-12-08

All six open decisions taken at the recommended answers. Phase 2 (harness build, $0) started.

## Added 2026-12-08: decision-model bench (user approved, ~$0.10 from the $0.89 unallocated)

Deciders (output_modalities=decisions, 48 models) answer typed questions (yes / pick / score + probability) over a `state`.
Factory jobs: router (local / cheap API / Claude), cheap-eligible check (R1-R11), scope check, inbox triage, escalation.

| Model | $ per M input | ctx |
|---|---|---|
| `liquid/d1.3-ultra` | 0.042 | 65K |
| `liquid/d1.2` | 0.020 | 65K |
| `baseten/mammoth-1` | 0.10 | 16K |
| `typesafe/jev-1.14` | 0.042 | 262K |
| `perplexity/pplx-decider-v1.3:free` | 0 | 262K |
| `perplexity/pplx-decider-flash-v1.3:free` | 0 | 262K |
| baseline: local `qwen3.5-4b` (llama-server json_schema) | 0 | - |

Plan: 50 labelled cases from our own data (start: research/03 session labels, cheap-ready vs judgment), public content only.
Score: accuracy, calibration (Brier), $ per 1k decisions. Ceiling $0.15. Built after stage 0.
Open [U]: the request shape (chat route vs a decisions API); the bridge allowlist and shaper need it. Do not install okooo5km/jev (third-party code would hold the key); copy its yes/pick/score interface.
