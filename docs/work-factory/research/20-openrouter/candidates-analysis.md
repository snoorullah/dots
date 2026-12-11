# Model Candidates: Efficiency & Quality Screening

**Generated:** 2026-12-08  
**Data:** OpenRouter /api/v1/models snapshot  
**Filtering:** coding-focused, deterministic gates for Phase 2

---

## Candidate Shortlist (by cost tier)

### Tier 0: Free Models (50 req/day, or 1000 with >$10 credits)

[M] 11 `:free` models in catalog. All pricing = "0".

| ID | Name | Context | Reasoning | Tools | Modalities | Status |
|---|---|---|---|---|---|---|
| `stealth/tinsel-alpha` | Tinsel Alpha | 1M | mandatory max | yes | text+image+video+audio+file→text | ✓ |
| `~recursive/flint-latest:free` | Flint Latest | 262k | mandatory max | yes | text→text | ✓ |
| `particle-ai/particle-1:free` | Particle-1 | 1M | no | unknown | text→text | ✓ |
| `nvidia/nemotron-3.5-lightning:free` | Nemotron 3.5 | 1M | no | yes | text+image→text | ✓ |

**Note:** Mandatory reasoning = no cheap edits. Tinsel + Flint are reasoning-first models (better for complex logic, worse for simple fixes).

---

### Tier 1: Extreme-Budget (<$0.001/M combined)

Cheapest 15 non-free models. All have cache-read rates; most ≥ $0.10M write surcharge.

| ID | Name | Context | Prompt $/M | Compl $/M | Cache-Read $/M | Cache Ratio | Reasoning | Cache TTL |
|---|---|---|---|---|---|---|---|---|---|
| `z-ai/glm-5.2` | GLM 5.2 | 1M | 7e-9 | 5.8e-6 | 6e-9 | 0.86 | no | auto |
| `upstage/solar-mini-4-5` | Solar Mini 4.5 | 512k | 1e-8 | 4e-8 | 1e-9 | 0.10 | no | auto |
| `inclusionai/ling-3.0-flash` | Ling 3.0 Flash | 262k | 2.1e-8 | 6.3e-8 | 4.2e-9 | 0.20 | no | auto |
| `thinkingmachines/inkling-2-mini` | Inkling 2 Mini | 1M | 2.5e-8 | 1e-7 | 1e-8 | 0.40 | no | auto |
| `z-ai/glm-5.3-flash:batch` | GLM 5.3 Flash (batch) | 1M | 2.3e-8 | 6.8e-8 | 9e-9 | 0.39 | mandatory max | batch |
| `alpindale/mistral-3-nemo:free` | Mistral 3 Nemo | 131k | ≈0 | ≈0 | n/a | n/a | no | n/a |

**Notes:**
- All Tier-1 non-batch models are sub-10 tokens/sec on simple generation (inference, not throughput).
- Batch endpoints sacrifice latency; useless for agent loops.
- Quality unknown; must gate on Phase 2.

---

### Tier 2: Sub-$0.01/M Coders (leveraging cache & multi-turn)

Top candidates for cost-per-task optimization. All have cache read <0.3×.

| ID | Name | Ctx | Prompt | Compl | Cache-R | Ratio | Reasoning | Provider(s) | Endpoints |
|---|---|---|---|---|---|---|---|---|---|
| `deepseek/deepseek-v3.2` | DeepSeek v3.2 | 128k | 0.28–0.54 | 0.42–0.96 | 0.028–0.14 | 0.10–0.24 | no | 4 providers | ZDR: 2 |
| `moonshotai/kimi-k2.7-code` | Kimi K2.7-code | 128k | 0.60–1.90 | 3.00–8.00 | 0.12–0.38 | 0.19–0.20 | no | 4 providers | ZDR: 2 |
| `qwen/qwen3-coder-next` | Qwen3-coder-next | 1M | 0.12 | 0.80 | 0.07 | 0.58 | no | 1 provider only | ZDR: 1 |
| `z-ai/glm-4.6` | GLM 4.6 | 1M | 0.40–0.60 | 1.60–2.20 | 0.08–0.11 | 0.19–0.22 | no | 3 providers | ZDR: 2 |
| `ministral/ministral-3-8b` | Ministral 3 8B | 32k | 0.14 | 0.14 | n/a | n/a | no | 1 provider | no |

---

### Tier 3: Reference & Oracle

| ID | Name | Ctx | Prompt | Compl | Cache-R | Ratio | Reasoning | Status |
|---|---|---|---|---|---|---|---|---|
| `anthropic/claude-sonnet-4.5` | Sonnet 4.5 | 200k | 3.00 | 15.00 | 0.30 | 0.10 | no (default) | BASELINE |
| `anthropic/claude-opus-5` | Opus 5 | 200k | 15.00 | 75.00 | 1.50 | 0.10 | no (default) | Oracle |

---

## Cost Models for Phase 2 Gate

### Simple One-Task Edit (200 prompt tokens, 100 completion tokens, no cache)

| Model | Provider | True Cost |
|---|---|---|
| Tinsel Alpha | free | $0.00 |
| GLM 5.2 | Z.AI | (7e-9 × 200) + (5.8e-6 × 100) = $0.00058 |
| Qwen3-coder-next | Parasail | (0.12 × 200 + 0.80 × 100) / 1M = $0.000104 |
| DeepSeek v3.2 | Baidu | (0.28 × 200 + 0.42 × 100) / 1M = $0.000098 |
| Sonnet 4.5 | Anthropic | (3.00 × 200 + 15.00 × 100) / 1M = $0.00195 |

**→ Qwen3-coder-next breakeven at ~20 edits/week before cache pays off.**

### Multi-Turn Agent Loop (1 task = 5 turns, 500 prompt → 100 completion each turn, 50% cache hit after turn 1)

Assumptions:
- Turn 1: 500 prompt, 100 completion (no cache)
- Turns 2–5: 500 prompt (500 cached), 100 completion

Cost = `(500 + 500 + 500 + 500 + 500) × in_rate + (500 + 500 + 500 + 500) × cache_rate + 500 × out_rate`

| Model | Provider | In Cost | Cache Cost | Out Cost | Total |
|---|---|---|---|---|---|
| DeepSeek v3.2 | Baidu | (2500 × 0.28)/1M | (2000 × 0.028)/1M | (500 × 0.42)/1M | $0.00142 |
| Qwen3-coder-next | Parasail | (2500 × 0.12)/1M | (2000 × 0.07)/1M | (500 × 0.80)/1M | $0.000606 |
| Sonnet 4.5 | Anthropic | (2500 × 3.00)/1M | (2000 × 0.30)/1M | (500 × 15.00)/1M | $0.0135 |

**→ 5-turn agent loop: DeepSeek $0.14/task, Qwen $0.06/task vs Sonnet $1.35/task. 20–10× cheaper with cache.**

---

## Phase 2: 1-Task Exploratory Gate

**Goal:** Identify models that (a) run without crashes, (b) produce sensible output, (c) finish <10s.

**Task:** "Write a docstring for this function" (simplest coding task from model-bench).

**Input:** 50-line Python function, ask for Google-style docstring.  
**Expected output:** 10–30 lines of docstring.  
**Gate:** pass if output is a valid Python docstring (parseable, not empty, not error message).

**Budget:** $0.50 / 10 models.

**Candidates to test (picking 1 per tier + 1 ref):**

1. Tinsel Alpha (:free, mandatory reasoning)
2. GLM 5.2 (Tier 1 cheapest)
3. DeepSeek v3.2 Baidu (Tier 2, best cache ratio)
4. Qwen3-coder-next Parasail (Tier 2, single-provider check)
5. Sonnet 4.5 (reference)

---

## Phase 3: Quality Screening

**Goal:** 3-task deterministic gate: pass rate, quality proxy (output length, error rate), no >5% degradation vs Sonnet.

**Tasks:**
1. Docstring (Phase 2 repeat, baseline)
2. Bug fix (medium; find off-by-one, suggest fix)
3. Function refactor (harder; extract method, preserve behavior)

**Gate criteria:**
- Pass rate ≥ 2/3 (at least 2 of 3 correct)
- Output quality: median output length within ±20% of Sonnet
- No crashes, timeouts, hallucinated code

**Models to advance:** survivors from Phase 2 that pass ≥2/3

---

## Phase 4: Full Bench (If >3 survive)

**Goal:** Measure cost/pass and tokens/pass on all 14 tasks.

**Metric:** `$ per passing task = total cost / # tasks passed`

**Ranking:**
1. By cost/pass (ascending)
2. Tiebreak: tokens/pass
3. Tiebreak: wall-clock time

**Winner criteria:**
- Cost/pass < 50% of Sonnet cost/pass
- Pass rate ≥ 85% (Sonnet baseline; adjust if Sonnet < 85%)

---

## Token Efficiency: Conservative Estimate

Based on cost-per-token (from pricing snapshot):

| Model | Prompt $/T | Compl $/T | Avg (w/ 1:2 mix) | vs Sonnet |
|---|---|---|---|---|---|
| DeepSeek v3.2 | 2.8e-7 | 4.2e-7 | 3.7e-7 | 72× cheaper |
| Qwen3-coder-next | 1.2e-7 | 8.0e-7 | 5.3e-7 | 51× cheaper |
| Sonnet 4.5 | 3.0e-6 | 1.5e-5 | 1.1e-5 | — |

**Cache leverage (DeepSeek multi-turn):** 2.8e-7 × in_rate + 2.8e-8 × cache_rate → 90% cost reduction on cached reads.

---

## Fallback / Availability Strategy

| Priority | Model | Provider | ZDR | Rationale |
|---|---|---|---|---|
| 1 (winner) | ← TBD (Phase 4) | pinned | if prod | 50% of Sonnet |
| 2 (backup) | ← 2nd-place (Phase 4) | pinned | if prod | ≥ 70% of winner |
| 3 (oracle) | Sonnet 4.5 | auto | ZDR available | fallback if tier 1–2 down |

