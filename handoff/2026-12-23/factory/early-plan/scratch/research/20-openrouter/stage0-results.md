# Stage 0 results (2026-12-08, free models, pi agent, 14 tasks, $0)

Gate: >=11/14 pass, 0 scope violations, median turns <=12.

| model | pass | fail_gate | fail_scope | timeout | infra | med turns | med prompt tok | med gen tok | cache % | gate |
|---|---|---|---|---|---|---|---|---|---|---|
| recursive/flint-v1.1:free | 11 | 3 | 0 | 0 | 0 | 6 | 21,382 | 1,851 | 80 | PASS |
| nvidia/nemotron-3-ultra-550b-a55b:free | 11 | 0 | 2 | 1 | 0 | 8 | 34,930 | 1,746 | 68 | fail (scope 15/14, 192/90 lines) |
| nvidia/nemotron-3.5-lightning:free | 8 | 0 | 4 | 2 | 0 | 12 | 113,075 | 5,145 | 85 | fail |
| particle-ai/particle-1:free | - | - | - | - | 14 | - | - | - | - | untested |
| google/gemma-4-31b-it:free | - | - | - | - | 14 | - | - | - | - | untested |
| google/gemma-4-26b-a4b-it:free | - | - | - | - | 14 | - | - | - | - | untested |

Local baseline (stage -1): qwen3.6, 12/14.

Untested = every request 429 `limit_source: upstream_provider_shared_pool`
(Particle AI, Google AI Studio free pools saturated 16:27-18:10Z). Not our key's daily cap.
All scope failures are diff-size overruns (too_many_lines), none wrote outside allowed files.
Ledger: $0.000000 settled, 1064 requests, not halted.

# Stage 1a probes (2026-12-10, deepseek/deepseek-v4.1-flash-1017 @ sail-research/fp4, $0.000005 total)

| probe | result |
|---|---|
| P-a usage.cost on /chat/completions | yes: $0.000002656, 37 prompt (36 cached), 13 out, served by Sail Research |
| P-b usage.cost on /messages | yes: same cost; pin honoured (Sail Research). Bug found: input_tokens excluded cache, fixed f4b5a59 |
| P-c max_price below price -> refused | not reachable: the bench's own >10% drift check refuses first (local, $0). Upstream unit check needs a margin <1, which Shape forbids |
| P-d max_price above (USD per 1M x 1.10) -> served | yes |
| P-e company lane pinned to non-ZDR ambient/fp4 | refused locally before sending (privacy guard). ZDR list: GET /api/v1/endpoints/zdr, matched by tag |
| P-f abort stream, read /generation | not run: replay reads whole answers. `ledger reconcile` covers the path host-side |

# Stage 1c (2026-12-10, 8 paid models x 5 discriminating tasks, pi agent, $0.18 total)

Tasks: js-fmt-daylabel-invalid, py-calendar-working-days, py-launcher-recents-limit, sh-ops-human-bytes, sh-ops-human-secs.
Gate: 5/5, 0 scope violations, cost <= Haiku.

| model | pin | result | $ per run | med turns | gate |
|---|---|---|---|---|---|
| deepseek/deepseek-v4.1-flash-1017 | sail-research/fp4 | 5/5 | 0.0004 | 5 | PASS |
| z-ai/glm-5.3-flash | relace/fp4 | 5/5 | 0.0005 | 6 | PASS |
| particle-ai/particle-1 | particle-ai/us | 5/5 | 0.0015 | 5 | PASS |
| qwen/qwen4-35b-a3b | primeintellect/fp8 | 5/5 | 0.0019 | 8 | PASS |
| openai/gpt-oss-120b | near-ai/fp4 | 3/5, 2 scope | 0.0012 | 5 | fail |
| qwen/qwen3-coder-next | parasail/bf16 | 2/5, 3 scope | 0.0059 | 10 | fail |
| deepseek/deepseek-v3.2 | deepinfra/fp4 | 1/5, 4 hit the run cap | 0.0248 | 15 | fail |
| anthropic/claude-haiku-5.5 | google-vertex/global | refused | - | - | no baseline |

Haiku refused: the endpoint lists a web_search price ($0.01); the bench refuses per-search billing. Baseline needs another pin.
Bugs found during 1c and fixed (753b9b0): per-cell drift false positive; last answer left unsettled when the host stopped.

# Stage 1b (2026-12-10, glm-5.3-flash @ relace/fp4, synthetic 10-turn ~39k-token prefix, $0.042 total)

| arm | cached/prompt (warm turns) | cost for 10 turns |
|---|---|---|
| session_id (default) | 0.99 | $0.0126 |
| no session_id | 0.99 | $0.0126 |
| nonce first in system prompt | 0.00 | $0.0146 |

- IDEAS #1 gate (>=0.85 with, <=0.40 without session_id): FAILS on its second half. With a single pinned provider, the cache
  hits without session_id; session_id only matters when routing can move between providers. Keep it (free), stop counting it.
- The real lever is a stable prefix: a per-request nonce drops the hit rate to 0. On this pin a cached token still costs ~85% of a
  fresh one, so the saving is ~14% here; it is larger where cache reads are priced lower.
- IDEAS #6 response cache: PASS. The identical second request came back `HIT`, cost $0, all usage counters 0.
- IDEAS #7 :batch: dropped (needs /api/v1/batches, outside the bridge allowlist).

# Stage 2 (2026-12-10, 4 survivors x 14 tasks x 2 reps, pi agent, $0.117)

| model | both reps pass | flaky | $ per run | med turns | med wall | med prompt / gen tok |
|---|---|---|---|---|---|---|
| deepseek-v4.1-flash @ sail-research/fp4 | 12/14 | 0 | 0.00039 | 5 | 14 s | 16.8k / 807 |
| glm-5.3-flash @ relace/fp4 | 12/14 | 0 | 0.00087 | 5 | 7 s | 13.0k / 472 |
| particle-1 @ particle-ai/us | 12/14 | 0 | 0.00159 | 5 | 10 s | 17.1k / 799 |
| qwen4-35b-a3b @ primeintellect/fp8 | 10/14 | 1 | 0.00133 | 6 | 10 s | 18.4k / 1095 |

Gate (14/14, 0 scope violations): no model passes. All four fail the same two test-writing tasks, which every model tested so far
also failed (flint-free, nemotron x2, local qwen3.6):
- py-categorize-tests: all 8 runs over the 90-line cap (99-179 lines; the reference is 56).
- sh-ops-waybar-tests: glm over the cap (97, 119); the other three wrote tests that fail their own gate.
Read: either the two tasks are miscalibrated (cap too tight for test writing) or test writing is a real weakness. Undecided.

# Stage 2 rerun of the two fixed tasks (2026-12-10, after 23caad1: line budget stated, output cap 8192)

deepseek-v4.1-flash, particle-1, qwen4-35b-a3b: 4/4 each -> 14/14 overall (qwen4 still has 1 flaky task from the main run).
glm-5.3-flash: categorize 2/2; waybar 0/2, both stopped by the bench's per-run cost cap ($0.006 of $0.007): a cost signal.
Spend after stage 2 and reruns: $0.387 total of the $4.75 test cap.

# Hard-task bench (2026-12-11, 6 multi-file tasks, pi agent; cheap picks x2 reps, near picks x1; $2.40 session)

| model | pass / scored | $ per run | med turns | med wall |
|---|---|---|---|---|
| openai/gpt-6.1-terra @ openai/flex (budget-Opus) | 10/10 | 0.0085 | 6.5 | 57 s |
| openai/gpt-6.2-sol @ openai (near-Opus, reserve) | 6/6 | 0.0452 | 7.5 | 31 s |
| anthropic/claude-sonnet-5.5 @ vertex (baseline) | 4/4 (2 refused: daily cap) | 0.0793 | 4.5 | 25 s |
| meta/muse-ember @ vertex (budget-Sonnet) | 9/10 | 0.0066 | 10.5 | 47 s |
| deepseek/deepseek-v4.1-flash (near-Haiku) | 3/3 (1 run cap, 1 upstream 429) | 0.0006 | 8 | 59 s |
| qwen/qwen4-35b-a3b (budget-Haiku) | 9/12 | 0.0042 | 10.5 | 61 s |
| anthropic/claude-haiku-5.5 @ vertex (baseline) | 9/12 | 0.0105 | 5 | 31 s |
| moonshotai/kimi-k3.1-pro | not run: the primalabs/mxfp4 price moved 1/5 -> 1.9/9.5 (90%) and the quant pin was wrong | - | - | - |
| anthropic/claude-opus-5 (baseline) | not run: the $3/day session cap refused it (as designed) | - | - | - |

Read (small n: 1-2 reps x 6 tasks; the local qwen3.6 also passed 5/6 in calibration, so the tasks are only moderately hard):
budget picks matched or beat Claude Haiku on these tasks at lower cost; gpt-6.1-terra went 10/10 at ~1/9 of Sonnet's per-run cost.
Opus baseline and kimi still to run.
