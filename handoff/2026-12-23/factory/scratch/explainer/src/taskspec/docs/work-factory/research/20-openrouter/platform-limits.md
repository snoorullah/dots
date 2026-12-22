# OpenRouter platform: spend control and accounting
Date: 2026-12-08. Method: public docs fetched now (`.md` variants), no key, $0.
Tags: [M] measured now, [S] stated in docs, [U] unverified/inferred.
Docs base: `https://openrouter.ai/docs/`

TL;DR
- Per-key hard $ cap with daily/weekly/monthly reset: yes. [S]
- Resets are UTC calendar windows, not rolling. [S]
- `usage.cost` is in every response. No opt-in flag. [S]
- Free `:free`: 20 rpm; 50/day under $10 bought, 1000/day at >= $10. [S]
- Cap hit mid-run: current request finishes; the next one fails. Code is 402 or 403 (docs conflict). [S/U]

---

1. Per-key limits

| Question | Answer | Tag | Source |
|---|---|---|---|
| Hard $ limit per key | `limit` (credits, USD); null = unlimited | [S] | `api-reference/limits.md` |
| Reset period | `limit_reset`: `daily`/`weekly`/`monthly`/null | [S] | `guides/overview/auth/provisioning-api-keys.md` |
| Window boundary | UTC; day 00:00, week Mon 00:00, month 1st 00:00 | [S] | `api-reference/limits.md` |
| Set via API | `POST /api/v1/keys`, `PATCH /api/v1/keys/{hash}` with `limit`, `limit_reset` | [S] | provisioning-api-keys.md |
| Auth for that | Management key (not a normal inference key) | [S] | provisioning-api-keys.md |
| Disable a key | `PATCH ... {disabled:true}` | [S] | provisioning-api-keys.md |
| Short-lived key | `expires_at` on create | [S] | `api-reference/limits.md` |
| Set via dashboard | Likely yes (keys page); docs fetched only describe API | [U] | n/a |
| BYOK in limit | `include_byok_in_limit`, default false | [S] | provisioning-api-keys.md |
| Extra layer | Guardrail budget: `limit_usd` + `reset_interval`; lower limit wins | [S] | `guides/features/guardrails.md` |
| Guardrail UI | Workspace > Guardrails page in dashboard | [S] | guardrails.md |
| Mgmt-key write cap | 10,000 req/day (key create/patch/delete) | [S] | limits.md |

Fit for $3/day + $15/week:
1. Key A: `limit=3`, `limit_reset=daily`.
2. A daily key cannot also cap weekly. One key = one `limit`/`limit_reset`.
3. For the weekly $15, add a guardrail or workspace budget with weekly interval. [S] (guardrails.md, limits.md budget section)
4. Stacked caps: first spent one blocks, checked in order guardrail, workspace, key limit. [S]
5. Needs a management key or org-admin dashboard access. Whether a personal (non-org) account has Guardrails: [U].
6. Fallback if no weekly cap: factory script reads `usage_weekly` and refuses to dispatch. [S] fields exist.

> Safe design: a daily-reset key at $3 plus an external weekly check on `usage_weekly`.

---

2. `GET /api/v1/key`

Source: `api-reference/limits.md` [S]. Not called now (needs key).

| Field | Meaning |
|---|---|
| `limit`, `limit_reset`, `limit_remaining` | key cap, period, left |
| `usage` | all-time credits |
| `usage_daily` / `_weekly` / `_monthly` | current UTC day / Mon-week / month |
| `byok_usage`, `byok_usage_daily/weekly/monthly` | external BYOK spend |
| `budgets[]` | every enforced budget: `scope`, `limit_usd`, `spend_usd`, `remaining_usd`, `reset_interval`, `resets_at` |
| `effective_budget` | the budget that blocks first |
| `is_free_tier` | true if never bought credits |
| `free_model_daily_requests` | `{used, limit, remaining}` per UTC day |
| `include_byok_in_limit`, `expires_at`, `label`, `is_management_key` | misc |

- Per-IP burst limit applies to `GET /api/v1/key` and `/credits`. Back off on 429. [S]
- Not reported: per-minute free limit, key-management limit. [S]
- Account-wide balance: `GET /api/v1/credits` (referenced only). [S]

---

3. Per-request cost

| Item | Answer | Tag | Source |
|---|---|---|---|
| Inline cost | `usage.cost` (credits) in every response | [S] | `guides/guides/usage-accounting.md` |
| Opt-in needed | No. `usage:{include:true}` is deprecated, no effect | [S] | usage-accounting.md |
| Streaming | In terminal event (final chunk / `response.completed`) | [S] | usage-accounting.md |
| Also in usage | token counts (native tokenizer), reasoning tokens, cached tokens | [S] | usage-accounting.md |
| `cost_details` | `upstream_inference_cost` + in/out split | [S] | usage-accounting.md |
| `upstream_inference_cost` | BYOK only; 0/null otherwise | [S] | usage-accounting.md |
| Multi-turn router runs | `cost` = sum of all turns and tools | [S] | usage-accounting.md |
| Lookup later | `GET /api/v1/generation?id=gen-...` returns `total_cost`, `latency`, tokens | [S] | `api/api-reference/generations/...` |
| How fast final | Not stated in docs. 404 "Resource not found" is documented | [U] | same |

Design rules:
1. Log `usage.cost` per run from the response. No second call needed. [S]
2. Use `/generation` only for audit or failed streams. Retry on 404 with backoff; the lag is unknown, measure when a key exists. [U]
3. Free-model cost reads 0. Still log tokens.

---

4. Free-model limits and data

| Item | Value | Tag | Source |
|---|---|---|---|
| Free variant id | `:free` suffix | [S] | `guides/routing/model-variants/free.md` |
| Per minute | 20 req/min (all tiers) | [S] | limits.md |
| Per day, < $10 credits bought | 50 | [S] | limits.md, `faq.md` |
| Per day, >= $10 bought | 1000 | [S] | limits.md, faq.md |
| Threshold detail | Higher tier starts at ~9 credits bought (rounding/fees) | [S] | limits.md |
| Tier basis | All-time credits purchased | [S] | limits.md |
| More keys help? | No; limits are global per account | [S] | limits.md |
| Reset | UTC day | [S] | limits.md |
| Negative balance | 402 even on free models | [S] | limits.md |
| Free in `models` fallback array | Falls back to PAID model and bills it | [S] | free.md |
| Free models now in catalog | 11 of 471 | [M] | `or-models.json` (2026-12-08) |

Free list [M]: `google/gemma-4-26b-a4b-it:free`, `google/gemma-4-31b-it:free`, `liquid/lfm-3-1.7b:free`, `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `nvidia/nemotron-3.5-lightning:free`, `nvidia/nemotron-3.5-super-vl:free`, `particle-ai/particle-1:free`, `recursive/flint-v1.1:free`, `~recursive/flint-latest:free`, `scaledown/toolcall:free`.

Implication: you have $34 credits, so you are already above $10 bought. Expect 1000/day, 20/min. [S, confirm via `free_model_daily_requests.limit`]
1000/day is small for agent loops: one agent run is dozens of requests.

Logging / training:
1. OpenRouter stores no prompts unless you opt in (input/output logging, or "use of inputs/outputs" for a 1% discount). Both off by default. [S] (`guides/privacy/data-collection.md`)
2. Metadata (token counts, latency) always stored. [S] same
3. Provider-side training is set per provider; account has SEPARATE opt-out toggles for paid and free models. [S] (`guides/privacy/logging.md`)
4. With training opt-out on, OpenRouter will not route to providers that train. [S] same
5. Whether each specific `:free` endpoint logs/trains: public `/endpoints` response has no policy field. [M] (checked `gemma-4-31b-it:free`, `nemotron-3-ultra-550b-a55b:free`: no `data_policy` key)
6. Per-endpoint policy: [U]. Check Settings > Privacy and the model page before sending proprietary code.
7. Free models routed via Google AI Studio / Nvidia hosts: provider policy applies. [U]

> Rule: send only non-sensitive code to `:free` until the privacy toggles are verified in the account.

---

5. Key limit hit mid-run

| Fact | Tag | Source |
|---|---|---|
| Limits are checked before the request reaches a provider | [S] | limits.md (budget 403 "before it reaches a provider") |
| In-flight request finishes and is billed when done | [S] | limits.md ("charged when it finishes") |
| Next request is rejected | [S] | limits.md |
| Key-limit code | docs conflict: table says 402; budget section says `limit_source: openrouter_key_limit` on 403 | [S] conflict |
| Distinguish by | `error.metadata.limit_source` | [S] |
| Guardrail / workspace budget | 403, `openrouter_guardrail_budget` / `openrouter_workspace_budget`; has `resets_at`, no Retry-After | [S] |
| Balance too low | 402, `openrouter_credits` | [S] |
| In-flight budget | 402, `openrouter_in_flight_budget`, has `Retry-After`; retry | [S] |
| Free-tier rate limit | 429 with `X-RateLimit-*` | [S] |
| Mid-stream error | HTTP 200 already sent; error as SSE event, `finish_reason:"error"` | [S] (errors-and-debugging.md) |
| Can one request overshoot the cap? | Yes, by up to one request's cost (cap checked at start) | [U] inferred |

Harness rules:
1. Treat 402 and 403 both as hard stop when `limit_source` is `openrouter_key_limit` / `*_budget`. Do not retry.
2. Retry only on 429, 503, and 402 with `openrouter_in_flight_budget`. Honor `Retry-After`.
3. On `openrouter_key_limit`, mark run `budget-stopped`, not `failed`. Keep it out of the pass-rate denominator.
4. Parse SSE `error` chunks; do not trust HTTP 200.
5. Set the per-request `max_tokens`. In-flight estimate uses it; unset uses a fixed cap. [S]
6. Test, once a key exists: spend a $0.05-limit key to zero and record the real status code. Costs ~$0.05.

---

6. Open items for the build

| # | Item | Cost | Why |
|---|---|---|---|
| 1 | Real status code at key-limit | ~$0.05 | docs conflict 402 vs 403 |
| 2 | `/generation` lag after completion | ~$0.01 | docs silent |
| 3 | Dashboard path for key limit, weekly guardrail on personal account | $0 | docs only show API |
| 4 | Privacy toggles state (paid vs free training) | $0 | gates sending code to `:free` |
| 5 | `free_model_daily_requests.limit` reads 1000 | $0 | confirms tier |

Sources (all fetched 2026-12-08, docs are live and undated):
1. `https://openrouter.ai/docs/api-reference/limits.md`
2. `https://openrouter.ai/docs/guides/overview/auth/provisioning-api-keys.md`
3. `https://openrouter.ai/docs/guides/guides/usage-accounting.md`
4. `https://openrouter.ai/docs/api/api-reference/generations/get-request-&-usage-metadata-for-a-generation.md`
5. `https://openrouter.ai/docs/guides/features/guardrails.md`
6. `https://openrouter.ai/docs/api_reference/errors-and-debugging.md`
7. `https://openrouter.ai/docs/guides/routing/model-variants/free.md`
8. `https://openrouter.ai/docs/guides/privacy/data-collection.md`
9. `https://openrouter.ai/docs/guides/privacy/logging.md`
10. `https://openrouter.ai/docs/faq.md`
11. `https://openrouter.ai/api/v1/models/{id}/endpoints` (public, 2 free models)

---

## Check

Adversarial Verifier run: 2026-12-08 18:30 UTC

| Claim | Status | Evidence |
|---|---|---|
| Per-key hard $ cap with daily/weekly/monthly reset | CONFIRMED [S] | provisioning-api-keys.md: `limit`, `limit_reset` (daily/weekly/monthly/null) via `POST /api/v1/keys` and `PATCH /api/v1/keys/{hash}` |
| UTC calendar periods (not rolling) | CONFIRMED [S] | limits.md: "daily at 00:00 UTC", "weekly on Monday 00:00 UTC", "monthly on 1st" |
| One key = one limit/reset; stack via guardrail/workspace | CONFIRMED [S] | guardrails.md, limits.md: Stacking requires separate budget layer. Personal account support [U]. |
| GET /api/v1/key returns all fields | CONFIRMED [S] | limits.md TypeScript types: all 6 field groups present (limit*, usage*, budgets, effective_budget, is_free_tier, free_model_daily_requests) |
| usage.cost in every response; no opt-in | CONFIRMED [S] | usage-accounting.md: "automatically returns... with every response"; `usage:{include:true}` deprecated with no effect |
| Free :free limits (20 req/min, 50/day <$10, 1000/day ≥$10) | CONFIRMED [S] | limits.md table § 1: Exact thresholds; all-time credits; boundary at ~9 credits |
| :free in fallback array → paid + billed | CONFIRMED [S] | free.md: "fallback to a paid model incurs charges" |
| No prompts stored unless opted in | CONFIRMED [S] | data-collection.md: "retains only when you opt in"; both toggles off by default; CSAM exception |
| Provider training per-endpoint; separate paid/free toggles | CONFIRMED [S] | logging.md: "each provider has own policies"; "separate toggles for paid and free" |
| Guardrails/workspace budgets on personal accounts | UNVERIFIED [U] | Docs reference "organizations" and "org admin"; no explicit personal account coverage. Risk: setup fails. Fallback: external check on `usage_weekly`. |

Summary: 9 CONFIRMED, 1 UNVERIFIED. No refutations. All mechanics as designed.

**Design rule**: Daily key cap ($3, reset=daily) + external check on `usage_weekly` field (manual stop if ≥$15) = safe pattern for personal account without Guardrails.
