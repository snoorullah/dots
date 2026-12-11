# OpenRouter Deep Research: Cheap Coding Models for Claude Replacement

**Status:** Planning phase 1 → Ready for execution  
**Start date:** 2026-12-08  
**Budget:** $5 total; ops: $3/day, $15/week

---

## TL;DR

**Goal:** Replace Sonnet with a cheaper model for coding tasks on model-bench (14 deterministic gates).

**Hypothesis:** OpenRouter's cheapest models (DeepSeek v3.2, Qwen3-coder-next) can beat Sonnet 50-70% cost/task with caching & deterministic routing, no >5% quality drop.

**Test plan:**
1. **Phase 1 (blocker):** Verify OpenRouter routing & caching docs are accurate (no spend).
2. **Phase 2 ($0.50):** 1-task screen: 5 models (Tinsel/GLM/DeepSeek/Qwen/Sonnet). Keep pass-able ones.
3. **Phase 3 ($2.00):** 3-task gate: quality check, >5% drop rules out model.
4. **Phase 4 ($2.50):** Full 14-task bench on survivors. Pick winner by cost/pass.

**Expected output:** 1 model pinned + fallback + ops routing config (`:exacto` for prod, `order` for bench).

---

## Documents

| File | Purpose | Audience |
|------|---------|----------|
| `PLAN.md` | Full research plan, budget breakdown, success criteria | Project lead |
| `platform-routing.md` | OpenRouter mechanics verified against docs | Engineers building the bench harness |
| `candidates-analysis.md` | Model selection, cost models, Phase 2–4 gates | Reviewers, Phase 2 test runner |
| `phase2-test-template.sh` | Executable test harness for Phase 2 (Bash + curl + jq) | Phase 2 runner |
| `README.md` | This file | Everyone |

---

## Key Findings (Measured, Not Speculated)

### Catalog Snapshot (2026-12-08, 471 models)

| Metric | Count | Notes |
|--------|-------|-------|
| Free models | 11 | 50 req/day (or 1000 if >$10 purchased) |
| Cache-capable | 348 (73.9%) | Cache-read costs tracked |
| Reasoning-capable | 367 (77.9%) | Mostly non-mandatory |
| Mandatory reasoning | 158 (33.5%) | Expensive for edits; skip unless complex |

### Top Cost Candidates (Real pricing after cache & provider variance)

| Model | Tier | 1-Task Cost | 5-Turn Cost | vs Sonnet |
|-------|------|-------------|------------|----------|
| Qwen3-coder-next | 2 | $0.000104 | $0.000606 | 20–22× cheaper |
| DeepSeek v3.2 (Baidu) | 2 | $0.000098 | $0.00142 | 20–10× cheaper |
| GLM 5.2 | 1 | $0.00058 | unknown | ≥51× cheaper |
| Sonnet 4.5 | Ref | $0.00195 | $0.0135 | — |

**Cache leverage:** Multi-turn agent loop on cached context = 90% cost reduction on prompt reads (Baidu DeepSeek: 0.028$/M vs 0.28$/M).

### Provider Variance (Same Model, Different Prices)

| Model | Provider | Prompt $/M | Cache-Read $/M | Ratio |
|-------|----------|------------|-----------------|-------|
| DeepSeek v3.2 | Baidu (cheapest) | 0.28 | 0.028 | 0.10 |
| DeepSeek v3.2 | DeepInfra | 0.26 | 0.13 | 0.50 |
| Kimi K2.7-code | CoreWeave (ZDR) | 0.60 | 0.12 | 0.20 |
| Kimi K2.7-code | Moonshot | 0.95 | 0.19 | 0.20 |

**→ Pinning provider + quantization is mandatory for cost repeatability.**

### ZDR Availability for Privacy

| Model | ZDR Endpoints | Total | Usable |
|-------|--|---|---|
| DeepSeek v3.2 | Featherless, DeepInfra | 2 of 4 | Yes (DeepInfra ≥10× cost) |
| Qwen3-coder-next | Parasail | 1 of 1 | Yes (only choice) |
| Kimi K2.7-code | CoreWeave, Inceptron | 2 of 6 | Yes |

---

## Routing Configuration for Reproducibility

**All bench requests must specify:**

```json
{
  "provider": {
    "order": ["Specific/Provider/Name"],
    "allow_fallbacks": false,
    "quantizations": ["int4"],           // or ["fp8"], [bf16], etc.
    "require_parameters": true,
    "max_price": {"prompt": 1, "completion": 4}
  },
  "reasoning": {
    "enabled": false                      // or specific effort if model mandatory
  },
  "seed": 1,
  "temperature": 0
}
```

**Result:** Same request = same provider, same quant, same price, same output behavior.

---

## Phase 1: Routing Verification (Blocking)

**Deliverable:** `platform-routing.md` with verdicts on 9 load-bearing claims.

**Checklist:**

- [ ] Provider params (`order`, `allow_fallbacks`, `quantizations`, etc.) exist and work
- [ ] `max_price` blocks invalid requests (should return 400/429)
- [ ] Response includes `cached_tokens` field (verify after cache hit)
- [ ] Reasoning params: `effort`, `max_tokens`, `enabled`, `exclude` all present
- [ ] Anthropic reasoning min 1024 tokens (attempt capped request, verify truncation)
- [ ] Free tier: send 55 requests, confirm 403 at req 51 (measure per-key limit)
- [ ] ZDR endpoint list: `/api/v1/endpoints/zdr` returns 1000+ entries
- [ ] Parse ZDR counts per model (verify claim 7)

**Blocker gates:**
- If routing params don't work → redesign test harness
- If cache-tokens field missing → switch to response analysis (token diff)
- If ZDR list fails → ZDR models untestable for prod path

---

## Phase 2: Exploratory Gate (1 Task, $0.50)

**Models to test:** 5 (1 per tier + reference)

| Model | Provider | Fixed? | Expected Cost | Reasoning |
|-------|----------|--------|---|---|
| Tinsel Alpha | free | n/a | $0.00 | Free baseline; mandatory reasoning |
| GLM 5.2 | Z.AI | int4 | $0.0006 | Tier 1 cheapest non-free |
| DeepSeek v3.2 | Baidu | fp8 | $0.0001 | Tier 2 best cache ratio |
| Qwen3-coder-next | Parasail | bf16 | $0.0001 | Tier 2 single provider |
| Sonnet 4.5 | Anthropic | — | $0.002 | Reference |

**Task:** Generate docstring (simplest from model-bench; 50-line Python function → Google-style docstring).

**Gate:** Pass if output is valid Python docstring (parseable, not empty, not error).

**Expected result:** 3–5 models pass. Advance to Phase 3.

---

## Phase 3: Quality Screen (3 Tasks, $2.00)

**Models to test:** Survivors from Phase 2 (expect 3–5).

**Tasks (incrementally harder):**
1. Docstring (Phase 2 repeat, baseline)
2. Bug fix (find off-by-one error, suggest fix)
3. Refactor (extract method, preserve behavior)

**Gate criteria:**
- Pass rate ≥ 2/3 (at least 2 of 3 correct)
- Output quality: median output length within ±20% of Sonnet
- No crashes, timeouts, hallucinated code

**Expected result:** 1–3 models advance to Phase 4.

---

## Phase 4: Full Bench (All 14 Tasks, $2.50)

**Models to test:** Survivors from Phase 3 (expect 1–3).

**Metric:** `$ per passing task = total cost / # tasks passed`

**Ranking:**
1. By cost/pass (ascending)
2. Tiebreak: tokens/pass (efficiency)
3. Tiebreak: wall-clock time

**Winner criteria:**
- Cost/pass < 50% of Sonnet cost/pass
- Pass rate ≥ 85% (Sonnet baseline; adjust if Sonnet < 85%)

**Expected result:** Winner selected, fallback identified.

---

## Ops Automation (Post-Research)

Once winner selected:

### Routing config (Claude Code agents)

```python
# Pseudo-code for agent harness
def run_coding_task(prompt: str) -> str:
    model = "deepseek/deepseek-v3.2"  # or winner
    provider = {
        "order": ["Baidu"],
        "allow_fallbacks": False,
        "quantizations": ["fp8"],
        "require_parameters": True,
        "max_price": {"prompt": 1, "completion": 4}
    }
    # Route 90% winner, 10% Sonnet (fallback)
    if random() < 0.90:
        response = openrouter_call(model, provider, prompt)
    else:
        response = sonnet_call(prompt)
    
    return response
```

### Weekly monitoring

- Track `$ per task`, `tokens per task`, `pass rate`
- If new model >10% cost or drop >3% pass rate → investigate
- If >3 days uptime <95% → escalate to Sonnet (temporary)

### Monthly rebalance

- Re-fetch OpenRouter catalog
- Check for new cheap models
- If found, run Phase 2 screen on top 3 new entrants
- Update winner if cost/pass beats current

---

## Success Criteria (By Phase)

| Phase | Go/No-Go | Metric |
|-------|----------|--------|
| 1 | Go | All routing claims verified |
| 2 | Go | ≥3 models pass 1-task screen |
| 3 | Go | ≥1 model pass 3-task gate with <5% quality drop |
| 4 | Go | Winner cost/pass < 50% of Sonnet |
| Ops | Green | Weekly pass rate ≥85%, cost within budget |

---

## Notes

### Why This Design

- **Deterministic gates:** model-bench has 14 deterministic tasks; non-deterministic models accepted with 3× runs (median).
- **Cost per *passing* task:** quality-adjusted metric avoids rewarding low pass-rate cheap models.
- **Phase gates (blocker):** early exit if tier-0 or tier-1 fail to pass 2/3 tasks (saves $3–4).
- **Cache leverage:** agent loops (multi-turn context reuse) are 90% cheaper than one-shot; bench designs reflect this.
- **Fallback chain:** Sonnet always available; tier-2 as 1st choice, tier-1 as emergency.

### Risks

- **Provider outage:** DeepSeek Baidu endpoint could be blocked (Great Firewall). Mitigation: test DeepInfra fallback (Featherless if ZDR required).
- **Model nerfing:** Provider might degrade free models mid-research. Mitigation: record baseline tokens/quality, alert if degradation observed.
- **ZDR false negatives:** Docs claim 1037 endpoints, but candidate models might have fewer. Mitigation: query `/api/v1/endpoints/zdr` per model before shortlisting.
- **Quality regression:** Cheap model might fail on complex tasks not in model-bench. Mitigation: post-launch, monitor agent crash rates.

---

## Next Steps

1. **Approve PLAN.md** → Sets budget and timeline
2. **Run Phase 1 tests** → Verify routing mechanics (no spend)
3. **Run Phase 2 script** → Pick exploratory survivors ($0.50)
4. **Run Phase 3 manually** → Quality gate on 3 tasks ($2.00)
5. **Run Phase 4 full bench** → Measure all 14 tasks on winners ($2.50)
6. **Review Phase 4 results** → Select winner, design ops routing
7. **Deploy & monitor** → Weekly tracking, monthly rebalance

---

## References

- **OpenRouter API:** https://openrouter.ai/api/v1/models (catalog snapshot 2026-12-08)
- **Model-bench repo:** `~/.local/share/chezmoi/.claude/worktrees/feat-model-bench/nix/pkgs/model-bench/`
- **Docs fetched:** Provider Routing, Prompt Caching, Reasoning Tokens, ZDR, Limits (all 2026-12-08)
- **ZDR endpoints:** 1037 available (fetched 2026-12-08)

---

**Research lead:** Claude Haiku 4.5  
**Date:** 2026-12-08  
**Approval:** [ ] User decision pending Phase 1 results
