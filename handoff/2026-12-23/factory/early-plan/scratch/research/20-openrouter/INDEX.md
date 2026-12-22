# OpenRouter Deep Research - Complete Index

**Research Date:** 2026-12-08  
**Total Budget:** $5 (phases 1-4)  
**Status:** ✓ Planning complete, ready for execution

---

## Core Research Documents (Ready to Use)

### Executive & Planning

| File | Size | Purpose |
|------|------|---------|
| `README.md` | 9.8K | 5-page overview, key findings, next steps, approval checklist |
| `PLAN.md` | 5.3K | Detailed 4-phase breakdown, budget per phase, success criteria |
| `EXECUTION-SUMMARY.txt` | 12K | Full workflow, findings summary, user questions, risk/mitigation |
| `INDEX.md` | this | Complete file index & navigation |

### Platform Verification

| File | Size | Purpose |
|------|------|---------|
| `platform-routing.md` | 11K | OpenRouter mechanics verified: routing, caching, reasoning, ZDR, limits |
| `PHASE1-CHECKLIST.md` | 8.6K | 9 blocking claim tests, go/no-go gates, execution order |

### Model Selection & Testing

| File | Size | Purpose |
|------|------|---------|
| `candidates-analysis.md` | 7.1K | Model tiers by cost, 1-task vs 5-turn cost models, phase gates |
| `phase2-test-template.sh` | 3.4K | Executable bash harness: tests 5 models on 1 docstring task |

---

## Data & Analysis Files

### Catalog Data

| File | Size | Purpose |
|------|------|---------|
| `or-models.json` | [snapshot] | Full OpenRouter catalog (471 models) from /api/v1/models |
| `model-count.txt` | 4B | 471 total models |
| `cache-capable.txt` | 4B | 348 models with input_cache_read pricing |
| `reasoning-capable.txt` | 4B | 367 models with reasoning support |
| `mandatory-reasoning.txt` | 4B | 158 models with mandatory reasoning |

### Candidate Shortlists

| File | Size | Purpose |
|------|------|---------|
| `candidates.csv` | 2.3K | Top ~50 models by price, filtering coding-focused |
| `candidates.json` | 9.7K | Detailed candidate metadata (context, pricing, reasoning) |
| `coding-candidates.jsonl` | 4.7K | 200 coding-relevant candidates from catalog |

### Evidence Files (Detailed Model Analysis)

Each model has detailed evidence documentation:

| Model | File | Size |
|-------|------|------|
| DeepSeek V3.2 | `evidence-deepseek-v3.md` | 10K |
| DeepSeek V4 | `evidence-deepseek-v4.md` | 16K |
| Qwen3-coder | `evidence-qwen3-coder.md` | 13K |
| Qwen3 | `evidence-qwen3.md` | 12K |
| Kimi K2.7 | `evidence-kimi.md` | 15K |
| GLM | `evidence-glm.md` | 12K |
| Flint | `evidence-flint.md` | 10K |
| Gemma | `evidence-gemma.md` | 10K |
| Mistral | `evidence-mistral.md` | 5.4K |
| Minimax | `evidence-minimax.md` | 11K |
| Nemotron | `evidence-nemotron.md` | 10K |
| Particle | `evidence-particle.md` | 9.1K |

### Platform Documentation

| File | Size | Purpose |
|------|------|---------|
| `platform-routing.md` | 11K | Routing, caching matrix, reasoning billing, ZDR, limits |
| `platform-limits.md` | 11K | Free tier, guardrails, budget resets, per-key limits |
| `platform-agents.md` | 20K | Agent patterns, tool support, structured output, reasoning effort |

### Methodology & Design

| File | Size | Purpose |
|------|------|---------|
| `harness-design.md` | 20K | Bench harness design: test framework, gates, metrics |
| `methodology.md` | 20K | Research approach, gates, TDD, evidence-driven design |
| `catalog.md` | 22K | Catalog analysis: model distribution, pricing analysis |

### HTML Documentation (Fetched 2026-12-08)

| File | Size | Source |
|------|------|--------|
| `provider-routing-doc.html` | 733K | https://openrouter.ai/docs/guides/routing/provider-selection |
| `caching-doc.html` | 571K | https://openrouter.ai/docs/guides/best-practices/prompt-caching |
| `reasoning-doc.html` | 1.5M | https://openrouter.ai/docs/guides/best-practices/reasoning-tokens |
| `zdr-doc.html` | 362K | https://openrouter.ai/docs/guides/features/zdr |
| `limits-doc.html` | 0B | https://openrouter.ai/docs/api-reference/limits (empty) |
| `keys-doc.html` | 0B | https://openrouter.ai/docs/keys (attempted fallback) |

### Summary & Status Files

| File | Size | Purpose |
|------|------|---------|
| `RESEARCH_SUMMARY.txt` | 7.5K | Early research summary |
| `VERIFICATION-COMPLETE.txt` | 2.4K | Verification status report |
| `verify_claims.md` | 2.4K | Claims verification checklist |

---

## Key Findings (Quick Reference)

### Cost Comparison (Real pricing after provider variance + cache)

**1-Task Edit** (200 prompt, 100 completion, no cache):
- Qwen3-coder-next: $0.000104 (**20× cheaper** than Sonnet)
- DeepSeek v3.2: $0.000098 (**20× cheaper** than Sonnet)
- Sonnet 4.5: $0.00195 (reference)

**5-Turn Agent Loop** (500 prompt, 100 completion/turn, 50% cache):
- DeepSeek v3.2: $0.00142 (**10× cheaper** than Sonnet)
- Qwen3-coder-next: $0.000606 (**22× cheaper** than Sonnet)
- Sonnet 4.5: $0.0135 (reference)

### Provider Variance (Same Model, Different Endpoints)

DeepSeek V3.2 pricing by provider:
- **Baidu (cheapest)**: $0.28 prompt, $0.028 cache-read (0.10 ratio)
- **DeepInfra**: $0.26 prompt, $0.13 cache-read (0.50 ratio)
- **SiliconFlow**: $0.259 prompt, $0.14 cache-read (0.54 ratio)

→ **Pinning provider + quantization mandatory for reproducibility**

### ZDR Coverage (For Privacy-Sensitive Work)

| Model | ZDR Endpoints | Total | Usable |
|-------|--|---|---|
| DeepSeek v3.2 | Featherless, DeepInfra | 2 of 4 | Yes |
| Qwen3-coder-next | Parasail | 1 of 1 | Yes (only choice) |
| Kimi K2.7-code | CoreWeave, Inceptron | 2 of 6 | Yes |

---

## Research Phases & Budget

| Phase | Duration | Budget | Purpose | Status |
|-------|----------|--------|---------|--------|
| 1 | 30 min | $0 | Verify 9 routing claims (blockers) | Ready |
| 2 | 5 min | $0.50 | 1-task exploratory screen (5 models) | Ready |
| 3 | 15 min | $2.00 | 3-task quality gate on survivors | Ready |
| 4 | 20 min | $2.50 | Full 14-task bench on winners | Ready |
| **Total** | **~1 hr** | **$5** | Research complete & decision | Ready |

---

## How to Use This Research

### For Decision-Makers (Start Here)

1. Read `README.md` (5 min)
   - Overview of findings
   - 4-phase breakdown
   - Approval checklist

2. Review `EXECUTION-SUMMARY.txt` (10 min)
   - Key findings
   - Budget breakdown
   - Next steps & user questions

3. **Decision required:**
   - Approve $5 research budget?
   - Approve ops limits ($3/day, $15/week)?
   - Any models/providers to exclude?

### For Engineers (Phase 1)

1. Read `platform-routing.md` (15 min)
   - Understand OpenRouter mechanics
   - Routing reproducibility requirements

2. Run `PHASE1-CHECKLIST.md` tests (30 min)
   - 9 blocking claim verifications
   - Go/no-go gate decision

3. If Go: Proceed to Phase 2

### For Phase 2 Test Runner

1. Read `candidates-analysis.md` (10 min)
   - Model tiers
   - Cost models
   - Phase 2 task & gate

2. Run `phase2-test-template.sh` (5 min)
   - Execute tests on 5 models
   - Identify survivors
   - Budget guard ($0.50)

3. Report results, pick survivors for Phase 3

### For Phase 3–4 Analyst

1. Read `harness-design.md` & `methodology.md` (20 min)
   - Testing gates
   - Quality metrics
   - Scoring methodology

2. Design Phase 3 harness (3 tasks on survivors)
3. Run Phase 4 full bench (all 14 tasks)
4. Select winner based on cost/pass + quality

---

## Critical Go/No-Go Gates

**Phase 1 Blockers** (must pass to proceed):
- [ ] Routing params work (order, allow_fallbacks, quantizations)
- [ ] Max_price guard blocks invalid requests
- [ ] Cost field present in response
- [ ] ZDR endpoint list queryable (1037 endpoints)

**Phase 2 Gate** (must have ≥3 survivors):
- [ ] ≥3 models pass 1-task docstring screen

**Phase 3 Gate** (must have ≥1 survivor):
- [ ] ≥1 model passes 3-task screen (2/3 correct)
- [ ] No >5% quality drop vs Sonnet

**Phase 4 Gate** (success criteria):
- [ ] Winner cost/pass < 50% of Sonnet
- [ ] Winner pass rate ≥ 85%

---

## Risk Mitigation

| Risk | Mitigation |
|------|-----------|
| Provider outage (DeepSeek Baidu) | Have DeepInfra fallback (2 of 4 ZDR endpoints) |
| Model nerfing (quality degradation) | Record baseline; alert if degradation |
| ZDR mismatch | Query /api/v1/endpoints/zdr per candidate |
| Budget overrun | Hard budget guards per phase; stop if exceeded |
| Quality regression on complex tasks | Monitor crash rates post-launch; revert if >2% |

---

## Post-Research (Once Winner Selected)

1. **Routing config:** 90% winner, 10% Sonnet fallback
2. **Ops limits:** $3/day, $15/week guardrails
3. **Weekly monitoring:** tokens/task, cost/task, pass rate
4. **Monthly rebalance:** check for new cheap models on catalog

---

## Questions & Contact

For user decisions, see `EXECUTION-SUMMARY.txt` → "QUESTIONS FOR USER" section.

---

**Location:** `/home/snoorullah/.local/share/chezmoi/.scratch/agentic-factory/research/20-openrouter/`

**Total files:** 44  
**Total research size:** 464MB (mostly HTML docs + JSON snapshots)  
**Research lines of Markdown:** ~4,800 LOC

**Status:** ✓ Ready for execution. Awaiting user approval.
