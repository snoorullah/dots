# Trial drsh first; nothing is proven better than hyperresearch

**Nothing found here is shown to be better than hyperresearch overall.**
No independent study ranks these harnesses.

**Recommendation: trial `drsh` first.** Neither tool is installed here today.
It passes all four gates, checks quotes in code,
and has a token cap and a Claude Code plugin.
It is also very young (8 stars, created September 2026).

**The catch:** it has no retraction check or critics that I could find.
Installing it needs your approval. Nothing was installed or run for this report.

Checked 2026-12-22.

---

## Ranked shortlist: five pass all four gates

Ranked on fit for your workflow and checks in code, not on report quality.

| # | Project | Why here | Main drawback | Maturity |
|---|---|---|---|---|
| 1 | [drsh](https://github.com/juanhuttemann/deep-research) | Quote-backed verdicts, token cap, keyless search | New; no retraction check found | 8 stars, v0.66.0 (12-22) |
| 2 | [mole](https://github.com/lajosdeme/mole) | Required budget, four model roles, quote gate | Web search needs a Brave or Tavily key | 324 stars, 3 contributors, last commit 11-08 |
| 3 | [Local Deep Research](https://github.com/LearningCircuit/local-deep-research) (LDR) | Strongest local and private setup | Claim checking is opt-in | 9,864 stars, v2.1.0 (12-20) |
| 4 | [GPT Researcher](https://github.com/assafelovic/gpt-researcher) | Mature; fast, smart and strategic models | Verification is model review only | 31,286 stars, v3.8.1 (12-16) |
| 5 | [DeerFlow](https://github.com/bytedance/deer-flow) | Token budget, injection-tag neutralising | General agent platform; no citation check found | 86,700 stars, v2.2.0 (11-04) |

### Gate results

"Local" means the harness and model run on your machine.
Web search still sends queries out.

| Project | Open licence | Local | Own LLMs | OpenRouter |
|---|---|---|---|---|
| drsh | Pass, MIT | Pass | Pass | Pass, default |
| mole | Pass, Apache-2.0 | Pass | Pass | Pass, documented |
| LDR | Pass, MIT | Pass | Pass | Pass, native |
| GPT Researcher | Pass, Apache-2.0 | Pass | Pass | Pass, native |
| DeerFlow | Pass, MIT | Pass | Pass | Pass, base URL |
| **hyperresearch** | Pass, MIT | Pass | **Conditional** | **Conditional** |

Sources: [drsh README](https://github.com/juanhuttemann/deep-research/blob/main/README.md),
[mole README](https://github.com/lajosdeme/mole),
[LDR OpenRouter settings](https://github.com/LearningCircuit/local-deep-research/blob/main/src/local_deep_research/defaults/llm_providers/openrouter_settings.json),
[GPT Researcher LLM docs](https://github.com/assafelovic/gpt-researcher/blob/main/docs/docs/gpt-researcher/llms/llms.md),
[DeerFlow config](https://github.com/bytedance/deer-flow/blob/main/config.example.yaml).

### hyperresearch passes only through another host

It has [no LLM provider setting of its own](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/config.py).

On Claude Code it runs Anthropic models.
Anthropic [does not support routing Claude Code to non-Claude models](https://code.claude.com/docs/en/llm-gateway).

The open route is `--target codex`, where
[subagents inherit the session model](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/codex.py)
and Codex [can use OpenRouter](https://openrouter.ai/docs/cookbook/coding-agents/codex-cli.md).
The port is [not benchmarked](https://github.com/jordan-gibbs/hyperresearch),
and I found no report of a full run on other models.
An [OpenCode adapter](https://github.com/jordan-gibbs/hyperresearch/pull/214) is still unmerged.

### Out of the ranking

| Project | Reason |
|---|---|
| [Onyx](https://github.com/onyx-dot-app/onyx/blob/main/LICENSE) | Open-core: `ee/` code is proprietary |
| [academic-research-skills](https://github.com/Imbad0202/academic-research-skills/blob/main/LICENSE) and ports | CC BY-NC 4.0, not open source |
| [199-biotechnologies skill](https://github.com/199-biotechnologies/claude-deep-research-skill) | No LICENSE file |
| [NVIDIA Deep Researcher](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent) | OpenRouter support not found |
| [LongCat](https://github.com/meituan-longcat/LongCat-DeepResearch) | You write the model backend; OpenRouter not shipped |
| [Optimist](https://github.com/gihanpanapitiya/optimist_research) | OpenRouter not documented |
| [AgentCPM-Report](https://github.com/OpenBMB/AgentCPM/tree/main/AgentCPM-Report) | OpenRouter not confirmed |
| [insane-research](https://github.com/fivetaku/insane-research) | Claude Code plugin; other models depend on an unsupported route |
| [open_deep_research](https://github.com/langchain-ai/open_deep_research) | Archived |
| [STORM](https://github.com/stanford-oval/storm) | No commit since September 2025; OpenRouter not stated |

**Pass or plausibly pass, but weaker fits:**

| Project | Why unranked |
|---|---|
| [pi-research](https://github.com/Lincoln504/pi-research) | Needs a 100k+ context model; tight on 24 GB |
| [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | Academic and ML focus; main model comes from the host |
| [Khoj](https://github.com/khoj-ai/khoj), [Vane](https://github.com/ItzCrazyKns/Vane) | Personal assistant and answer engine |
| [DAGent](https://github.com/hanwenliu6825/DAGent) | Paper research code; needs a Serper key |
| [gigaxity](https://github.com/yoloshii/gigaxity-deep-research) | Small, one contributor; local use is a separate branch |
| [Arbor](https://github.com/RUC-NLPIR/Arbor), [XScientist](https://github.com/smileformylove/XScientist) | Research by experiment, a different job |

---

## No candidate matches hyperresearch's full checklist

**Code** = the program enforces it.
**LLM** = a model judges it. **Prompt** = an instruction only.
**Not found** does not prove absence.

### hyperresearch against the top two

| Check | hyperresearch | drsh | mole |
|---|---|---|---|
| Citation verification | Code triage + LLM | Code quote match + LLM verdict | Code quote gate + LLM, sampled re-read |
| Verbatim quotes | Code, but word-stemmed | Code | Code, exact or whitespace-blind |
| Retraction check | Code | Not found | Not found |
| Source vault | Notes + SQLite | Searchable run store; `.md` reports | SQLite; JSON export |
| Critics | LLM, four critics | Not found | LLM compares claim pairs |
| Edit guards | Host tool lock on Claude Code | Not found | Not found |
| Injection defence | Code fence + prompt | Not found | Not found (SSRF guard only) |
| Token or cost limit | USD only; no token cap found | Code: tokens or USD, off by default | Code: tokens or USD, required |

### The other three

| Check | LDR | GPT Researcher | DeerFlow |
|---|---|---|---|
| Citation verification | Opt-in claim check | LLM review | Not found |
| Verbatim quotes | Not found | Not found | Not found |
| Retraction check | Not found | Not found | Not found |
| Source vault | Encrypted library; Markdown export | Not determined | Not found |
| Critics | Not found | LLM reviewer and reviser | Not found |
| Edit guards | Not found | Not found | Not found |
| Injection defence | Code egress limits; no text fence found | Not found (URL safety only) | Code tag escaping |
| Token or cost limit | Code, opt-in token ceiling | Cost reporting; no cap found | Code, off by default |

Three limits on hyperresearch's own column matter.

**Quotes:** the [check](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/cli/lint.py)
covers spans of five or more words and stems them,
so it is not byte-exact.
An [open bug](https://github.com/jordan-gibbs/hyperresearch/issues/219)
reports nine real quotes rejected.

**Edit guard:** the patcher is limited to
[`Read, Edit`](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/hooks.py).
The Codex wording reads as instruction only.

**Budget:** [code blocks the run](https://github.com/jordan-gibbs/hyperresearch/blob/main/src/hyperresearch/core/runs.py)
at a dollar ceiling, using spend the orchestrator reports.

Other sources for the tables:
[drsh architecture](https://github.com/juanhuttemann/deep-research/blob/main/docs/architecture.md),
[drsh spending caps](https://github.com/juanhuttemann/deep-research/blob/main/docs/configuration.md),
[mole quote code](https://github.com/lajosdeme/mole/blob/main/internal/actors/quote.go),
[LDR Auto Research](https://github.com/LearningCircuit/local-deep-research/blob/main/docs/auto-research.md),
[GPT Researcher fact review](https://github.com/assafelovic/gpt-researcher/blob/main/multi_agents/agents/fact_review.py),
[DeerFlow sanitiser](https://github.com/bytedance/deer-flow/blob/main/backend/packages/harness/deerflow/agents/middlewares/tool_result_sanitization_middleware.py).

---

## Token caps and Markdown notes favour drsh

| Your need | drsh | mole | LDR |
|---|---|---|---|
| Claude Code subagent calls it | Skill or plugin | CLI or MCP | MCP |
| Markdown notes | Writes `.md` | JSON export; convert it | Export |
| Local 24 GB model | llama.cpp, vLLM, Ollama | Any compatible endpoint | Ollama |
| Token budget | `--max-tokens` | `--tokens` | Per-wave ceiling |
| To approve | One binary | One binary + search key | Package or containers |

**drsh:** set the cap yourself; the default is none.
Give a local model [at least 32,000 tokens of context](https://github.com/juanhuttemann/deep-research/blob/main/docs/local-models.md).

Pin a model.
The default `openrouter/free`
[picks a random model per request and limits daily calls](https://github.com/juanhuttemann/deep-research/blob/main/docs/configuration.md).
Its default search uses public SearXNG instances run by strangers.
Point it at your own if queries are sensitive.

**mole:** its
[toolkit mode](https://github.com/lajosdeme/mole)
keeps the reasoning on your coding agent's model.
That spends Claude tokens, so use its normal mode for cheap drafts.

**Local models:** expect a quality drop.
In [Ai2's own test](https://arxiv.org/abs/2612.02821),
its 4B research model averaged 49.3 against 67.9 for the best closed model.
That model, [DR-Tulu2-4B](https://huggingface.co/bartowski/allenai_DR-Tulu2-4B-GGUF),
fits a 24 GB card easily.
It was not tested with any harness here.

**Suggested trial, after approval:**
one real research ticket whose notes we already have,
a pinned model, a fixed token cap.
Then open ten citations from the report and from our notes by hand.

---

## Six ideas you can borrow without installing anything

| Idea | From | Rule to copy |
|---|---|---|
| No-loss edit guard | [LongCat](https://github.com/meituan-longcat/LongCat-DeepResearch/blob/main/longcat_deepresearch/integrity.py) | Reject a patch that loses URLs, numbers, citations or table structure |
| Evidence or `insufficient` | [drsh](https://github.com/juanhuttemann/deep-research/blob/main/docs/architecture.md) | "Supported" needs passages actually found in the stored source |
| Code owns claim status | [insane-research](https://github.com/fivetaku/insane-research/blob/main/skills/insane-research-main/scripts/verify_citations.py) | The model can't mark a claim verified; numbers must appear in the cited lines |
| Fail closed | [NVIDIA](https://github.com/NVIDIA-AI-Blueprints/deep-researcher-agent/blob/develop/src/deep_researcher_agent/common/citation_verification.py) | Cite only URLs the tools returned; zero verified citations fails the report |
| Reserve budget first | [mole](https://github.com/lajosdeme/mole/tree/main/internal) | Reserve tokens before a call, settle after |
| Browser agent has no shell | [pi-research](https://github.com/Lincoln504/pi-research/blob/main/README.md) | The agent reading web pages gets no write or execute tools |

The first one is the best value for your notes.
It is a small script over before and after text.

The last one matters most with cheap models.
In one [2026 experiment](https://arxiv.org/abs/2611.20045),
a poisoned page with no instructions still steered the pick
in 16 to 28% of runs.
No tested defence stopped it reliably.

---

## What this evidence cannot tell you

**Quality is unranked.**
hyperresearch's 77.7 on the DRACO benchmark is
[its author's own run](https://hyperresearch.ai/benchmarks/draco):
10 of 100 tasks, hosted product.
It says nothing reliable about the open version on your models.

**Higher scores elsewhere don't transfer.**
NVIDIA's 55.95 and Onyx's 54.54 on
[DeepResearch Bench](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard)
are self-submitted and used other models.

**Nothing was run.**
Features come from code and docs.
Verifier scripts were only partly read; tests were not.

**Search was not exhaustive.**
Rate limits and thin coverage of lists and forums
mean small projects are probably missing.

**Passing a quote check is not being right.**
It shows the words exist, not that they support the claim.
On a [citation-support benchmark](https://arxiv.org/abs/2612.14537),
the best accuracy was 58.2%.

**Where the research notes disagree:**

| Point | Conflict |
|---|---|
| Closest rival | One set names mole, another rates drsh stricter on quotes; neither compared the two |
| Combined features | One says no shortlisted tool has keyless search, quote checks and a Markdown vault; drsh, outside that shortlist, has the first two and `.md` reports |
| [MiroFlow](https://github.com/MiroMindAI/MiroFlow) activity | Last activity given as 2026-07-06 and as 2026-01-30 |

One gap in the notes is now closed:
drsh's token cap, confirmed in its docs, not by running it.

---

## Conclusion

The useful split is not old against new tools.
It is between checks a program enforces and checks a model is asked to do.
hyperresearch already has more of the first kind than most rivals.

So the gain to chase is model freedom and a hard token cap.
`drsh` offers both today, at the price of maturity and retraction checks.
If the trial disappoints, try `mole` next,
or hyperresearch's Codex route with OpenRouter.
The no-loss edit guard is worth adding either way.
