# OpenRouter Platform Mechanics Verification
Date: 2026-12-08

## Verification Task
Check 10 load-bearing claims about OpenRouter's integration with pi and Claude Code.

---

## Claims to Verify

| # | Claim | Source | Status | Verified |
|---|-------|--------|--------|----------|
| 1 | pi has built-in openrouter provider (OPENROUTER_API_KEY or /login) and models.json supports api openai-completions with compat.openRouterRouting sent as the OpenRouter provider field | pi providers.md, models-configuration.md | - | [ ] |
| 2 | pi uses OpenAI chat-completions function tools for OpenRouter (api openai-completions); built-in tools are read, bash, edit, write | pi --help (v0.85.1); models-configuration.md | - | [ ] |
| 3 | OpenRouter exposes Anthropic Messages-compatible endpoint at https://openrouter.ai/api with ANTHROPIC_BASE_URL, ANTHROPIC_AUTH_TOKEN=key, ANTHROPIC_API_KEY empty | claude-code-integration.md | - | [ ] |
| 4 | OpenRouter states Claude Code is optimized for Anthropic models and may not work correctly with other providers | claude-code-integration.md | - | [ ] |
| 5 | System prompt + tool descriptions: ~16,600 tokens Claude Code, ~7,000 OpenCode, <1,000 mini-SWE-agent | arxiv.org/abs/2610.04433 | - | [ ] |
| 6 | No harness leads consistently across 7 models; harness differences 2-5 pts (rerun noise); cost varies <10% to 3-4x by model-harness pairing | arxiv.org/abs/2610.04433 | - | [ ] |
| 7 | No public matched benchmark found for pi, Aider, OpenHands on cheap models; pi vs Claude Code must be measured locally | searches 2026-12-08 | - | [ ] |
| 8 | OpenRouter tool-call telemetry tracks InvalidJson/UnknownName/SchemaMismatch; provider variance in tool accuracy exceeds standard benchmarks; quantization alone shows no measurable harm, parsers are the usual cause | openrouter.io/blog/announcements/provider-variance-introducing-exacto/ | - | [ ] |
| 9 | Auto Exacto (2026-03-12) cut GLM-5 tool-call errors ~8% to ~1%, GLM-4.7 -80%, gpt-oss-120b -36%; adaptive routing applies by default to tool-calling requests; :floor or pinning opts out | openrouter.io/blog/announcements/auto-exacto/ | - | [ ] |
| 10 | OpenRouter require_parameters defaults false: unsupported params (incl tools as soft preference) can be silently ignored; set true to force tool-capable providers | openrouter.io/docs/guides/routing/provider-selection | - | [ ] |

---

## Check Results

Fetching docs...

