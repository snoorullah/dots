# Phase 1: Routing Verification Checklist

**Objective:** Verify 9 load-bearing claims about OpenRouter mechanics before spending $5 on models.

**Budget:** $0 (all tests use public endpoints or free tier)  
**Timeline:** ~30 min  
**Blocker gates:** If any critical test fails, re-plan Phase 2–4

---

## Pre-Flight (No Spend)

- [x] Fetched OpenRouter docs (5 pages, 2026-12-08)
- [x] Fetched model catalog (471 models, snapshot)
- [x] Identified 1037 ZDR endpoints
- [x] Extracted candidate models by tier

---

## Claim Verification Tests

### Claim 1: Provider Routing Parameters Exist

**Claim:** `order`, `only`, `ignore`, `allow_fallbacks`, `require_parameters`, `quantizations`, `max_price`, `sort`, `data_collection`, `zdr` all exist and work.

**Test:**
```bash
# Send a request with provider.routing object
curl -X POST https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen/qwen3-coder-next",
    "messages": [{"role": "user", "content": "hi"}],
    "provider": {
      "order": ["Parasail"],
      "allow_fallbacks": false,
      "require_parameters": true,
      "quantizations": ["bf16"],
      "max_price": {"prompt": 1, "completion": 4}
    }
  }'
```

**Success:** Response includes `"provider": "parasail"` and no error.  
**Failure:** 400 or 422 error saying unknown param.

**Status:** [ ] Ready to test (requires OPENROUTER_KEY)

---

### Claim 2: Max Price Blocks Invalid Requests

**Claim:** Setting `max_price` to a low value causes request to fail (400/429) if provider price exceeds it.

**Test:**
```bash
# Send a request with unrealistic max_price
curl -X POST https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek/deepseek-v3.2",
    "messages": [{"role": "user", "content": "hi"}],
    "provider": {
      "max_price": {"prompt": 0.00000001, "completion": 0.00000001}
    }
  }'
```

**Success:** Response is 429 or 400, not 200.  
**Failure:** Request succeeds despite low max_price.

**Status:** [ ] Ready to test

---

### Claim 3: Response Includes Usage.Cost

**Claim:** Every response includes `usage.cost` field (true cost billed, accounting for cache & provider).

**Test:**
```bash
# Send any small request
curl -X POST https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{...}' | jq '.usage.cost'
```

**Success:** Returns a number, e.g., `0.0001234`.  
**Failure:** Returns `null` or missing field.

**Status:** [ ] Ready to test

---

### Claim 4: Cached Tokens Tracked in Response

**Claim:** Response includes `usage.prompt_tokens_details.cached_tokens` after a cache hit.

**Test:**
```bash
# Send same request twice with session_id header (1st misses, 2nd hits cache)
curl -X POST https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Session-ID: bench-session-001" \
  -d '{
    "model": "deepseek/deepseek-v3.2",
    "messages": [
      {"role": "user", "content": "Here is a 1KB system message..." (repeated to exceed cache min)},
      {"role": "user", "content": "quick task"}
    ]
  }' | jq '.usage.prompt_tokens_details'
```

**Success:** 1st call has `cached_tokens: 0`. 2nd call has `cached_tokens: X` (> 0).  
**Failure:** Field missing or always 0.

**Status:** [ ] Ready to test (requires 2 paid requests)

---

### Claim 5: Reasoning Params (effort, max_tokens, enabled, exclude)

**Claim:** Reasoning object accepts `effort`, `max_tokens`, `enabled`, `exclude`.

**Test:**
```bash
curl -X POST https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "stealth/tinsel-alpha",
    "messages": [{"role": "user", "content": "Think about this..."}],
    "reasoning": {
      "enabled": true,
      "effort": "max",
      "max_tokens": 2048,
      "exclude": false
    }
  }'
```

**Success:** Response succeeds, includes `output_tokens_details.reasoning_tokens`.  
**Failure:** 400 error (unknown param) or missing field.

**Status:** [ ] Ready to test

---

### Claim 6: Anthropic Reasoning Min 1024

**Claim:** Attempting to cap Anthropic reasoning below 1024 tokens fails or is ignored.

**Test:**
```bash
curl -X POST https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "anthropic/claude-sonnet-4.5",
    "messages": [{"role": "user", "content": "complex reasoning..."}],
    "max_tokens": 128000,
    "reasoning": {
      "enabled": true,
      "max_tokens": 100
    }
  }'
```

**Success:** Response either (a) ignores the cap and uses ≥1024, or (b) returns error.  
**Failure:** Accepts 100-token reasoning cap.

**Status:** [ ] Ready to test

---

### Claim 7: Free Tier Rate Limit: 50 req/day (or 1000 if >$10)

**Claim:** Free models without prior $10 purchase are limited to 50 req/day; hitting 51st returns 403.

**Test:**
```bash
# Send 55 requests to a free model in rapid succession
for i in {1..55}; do
  curl -X POST https://openrouter.ai/api/v1/chat/completions \
    -H "Authorization: Bearer $OPENROUTER_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "model": "stealth/tinsel-alpha",
      "messages": [{"role": "user", "content": "hi"}]
    }' | jq '.status' &
done
wait

# Count successes (200) vs 403s
```

**Success:** Requests 1–50 return 200, requests 51–55 return 403.  
**Failure:** All 55 succeed (account has >$10 purchase history).

**Status:** [ ] Ready to test (warning: will consume daily limit on free key)

---

### Claim 8: ZDR Endpoints API Returns 1000+

**Claim:** `GET https://openrouter.ai/api/v1/endpoints/zdr` returns 1037+ endpoints.

**Test:**
```bash
curl -s https://openrouter.ai/api/v1/endpoints/zdr | jq '.data | length'
```

**Success:** Returns >= 1000.  
**Failure:** Returns < 100 or error.

**Status:** [x] PASSED — 1037 endpoints confirmed

---

### Claim 9: ZDR Endpoint Counts Per Model

**Claim:** 
- `kimi-k2.7-code`: 2 of 6 (CoreWeave, Inceptron)
- `qwen3-coder-next`: 1 of 1 (Parasail)
- `deepseek-v3.2`: 2 of 4 (Featherless, DeepInfra)

**Test:**
```bash
curl -s https://openrouter.ai/api/v1/endpoints/zdr | jq '.data[] | select(.model_id == "moonshotai/kimi-k2.7-code")'
# Count providers; check names against claim
```

**Status:** [ ] Ready to verify

---

## Critical Blockers

| Test | Blocker | Action if Failed |
|------|---------|------------------|
| Claim 1 (params) | Yes | Re-plan harness; use direct API fallback |
| Claim 2 (max_price) | Yes | Cannot budget-guard; risk overspend |
| Claim 3 (cost field) | Partial | Use token-based estimate; less accurate |
| Claim 4 (cached_tokens) | Partial | Measure cache hit as token diff; slower analysis |
| Claim 5 (reasoning params) | Partial | Skip reasoning models if enum differs |
| Claim 6 (1024 min) | No | Just don't use reasoning cap on Sonnet |
| Claim 7 (free limit) | No | Use paid key; not affected |
| Claim 8 (ZDR list) | Partial | Models missing ZDR; use 1st-party only |
| Claim 9 (counts) | No | Update shortlist dynamically |

---

## Execution Plan

**Prerequisites:**
- [ ] OPENROUTER_KEY set (must have >$10 purchase history for free-tier testing)
- [ ] `jq` installed
- [ ] `curl` available

**Run order:**

1. Test Claim 8 (ZDR list) — instant, no spend
2. Test Claim 9 (ZDR counts) — instant, no spend
3. Test Claim 1 (routing params) — $0.0001 max
4. Test Claim 2 (max_price guard) — $0.0001 max
5. Test Claim 3 (cost field) — $0.0001 max
6. Test Claim 5 (reasoning params) — $0.0005 (test Tinsel + Sonnet)
7. Test Claim 6 (Anthropic 1024 min) — $0.001 (test with low cap)
8. Test Claim 4 (cached_tokens) — $0.001 (2 requests, same session)
9. Test Claim 7 (free limit) — skipped if account has purchase history (assumed)

**Total Phase 1 spend:** ~$0.004 (well under $5)

---

## Results Log

(To be filled in during execution)

```
Test 1 (Claim 8): ✓ PASS — 1037 ZDR endpoints
Test 2 (Claim 9): [ ] (pending)
Test 3 (Claim 1): [ ] (pending)
...
```

---

## Go / No-Go Decision

**Green light (proceed to Phase 2) if:**
- Claim 1: ✓ Routing params accepted
- Claim 2: ✓ Max_price blocks invalid requests
- Claim 3: ✓ Cost field present and correct
- Claim 8: ✓ ZDR list queryable

**Red light (re-plan) if:**
- Any Critical Blocker fails
- >2 Partial tests fail
- OpenRouter API returns unexpected errors

---

**Ready to execute:** [ ] Yes [ ] No (waiting for approval)

**Next:** Run tests, update log, go/no-go decision by 2026-12-08 EOD
