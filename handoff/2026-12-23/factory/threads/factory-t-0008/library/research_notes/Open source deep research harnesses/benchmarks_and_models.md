# Benchmarks and models

All facts checked 2026-12-22 unless another date is given. Scores from different benchmarks, judges or setups are not comparable.

## What do the main deep-research benchmarks measure, who runs them, and which open-source systems appear?

### Takeaway
DeepResearch Bench (DRB) and DRB II grade long reports with an LLM judge; BrowseComp grades short factual answers; DRACO is a vendor-authored report rubric with no open-source entries. Top DRB scores sit within a few points of each other and come from team-submitted reports, mostly from closed or unlabelled systems.

### Cited Findings
- DRB: 100 PhD-level tasks in 22 fields (50 Chinese, 50 English), with RACE (report quality) and FACT (citation) metrics. On 2026-05-11 the official judge moved from Gemini-2.5-Pro to GPT-5.5 (FACT: GPT-5.4-mini); only the GPT-5.5 board is maintained after 2026-06-01. Reported agreement with humans: GPT-5.5 71.82, Gemini-3.1-Pro 70.58, Claude Opus 4.7 70.11; human inter-annotator 68.78%. — [DRB repo](https://github.com/Ayanami0730/deep_research_bench)
- DRB GPT-5.5 board (updated 2026-12-17, 21 systems; submitter reports, maintainer-evaluated): TerseMind 56.82, Cellcog Max 56.72, EvoCrew (deepseek-v4.1-flash) 56.32, Beane Harness 56.14, ... gemini-2.5-pro-DR 49.98, openai-deepresearch 47.84, perplexity-Research 43.05. — [leaderboard](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard)
- DRB Gemini-2.5 board (historical, 29 shown): Qianfan 58.03, ... nvidia-aiq (Nemotron 3 + GPT-5.2) 55.95, TrajectoryKit (gpt-oss + GPT-5.4) 54.92, Onyx Deep Research 54.54, LangChain Open Deep Research with GPT-5 50.60 and 49.33 (two entries), gemini DR 49.71, openai DR 46.45. — [same leaderboard](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard)
- Older rows in the repo CSV (Gemini-2.5 era): dr-tulu 45.49, LangChain ODR default 43.44, tongyi-deepresearch-30B 40.46. — [leaderboard.csv](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard/raw/main/data/leaderboard.csv)
- DRB II (released 2026-02-06): 9,430 binary expert rubrics; 130 scored tasks (2 of 132 temporarily excluded); judge moved from Gemini-2.5-Pro to GPT-5.5 (3-way accuracy 91.19%, kappa 0.799). — [DRB II repo](https://github.com/imlrz/DeepResearch-Bench-II), [arXiv 2601.08536](https://arxiv.org/abs/2601.08536)
- DRB II GPT-5.5 board (rubric pass rate): Infini-AI 68.85, TerseMind 68.77, ... GPT-o3 DR 43.12, Perplexity Research 33.57. All 14 entries are labelled closed-source. — [leaderboard](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard)
- DRB II Gemini-2.5 board (historical, 19 entries), the open-source-labelled ones: nvidia-aiq (Nemotron 3 + Opus 4.6) 54.50, Hermes Agent 51.88, Tongyi Deep Research 29.89. — [leaderboard](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard)
- DRACO (2026-02-12, authored by Perplexity and Harvard): 100 tasks, 10 domains, drawn from hard Perplexity user queries (difficulty proxied by negative feedback); about 39 weighted binary criteria per task; normalized score; 5 grading runs; primary judge Gemini-3-Pro; English, single-turn. Perplexity ranks its own product first. — [arXiv 2602.11685](https://arxiv.org/abs/2602.11685), [dataset](https://hf.co/datasets/perplexity-ai/draco)
- DRACO paper results (vendor-run, Gemini-3-Pro judge, n=100): Perplexity DR (Opus 4.6) 70.5, Perplexity (Opus 4.5) 67.2, Gemini DR 59.0, OpenAI o3 DR 52.1, o4-mini DR 41.9, Opus 4.6 with search+code 59.8. No open-source harness or open-weight model is evaluated. — [arXiv 2602.11685](https://arxiv.org/abs/2602.11685)
- DRACO judge sensitivity (Gemini-3-Pro / GPT-5.2 / Sonnet-4.5): PPLX-4.6 70.5/50.4/75.5; Gemini DR 59.0/37.8/61.4; o3 DR 52.1/31.7/49.4. Rank is stable; absolute scores move about 20 points. — [arXiv 2602.11685](https://arxiv.org/abs/2602.11685)
- Other vendor DRACO claims (self-reported, unverified): Valyu Heavy 72.7%, Leni 71.6%. — [Valyu](https://raw.githubusercontent.com/valyuAI/valyu-benchmarks/main/draco/outputs/full/README.md), [Leni write-up](https://dupple.com/blog/leni-draco-benchmark)
- BrowseComp: 1,266 short-answer, hard-to-find fact questions, scored for accuracy. — [arXiv 2504.12516](https://arxiv.org/abs/2504.12516)
- Other 2026 benchmarks seen: DeepWeb-Bench ([2605.21482](https://arxiv.org/abs/2605.21482)), DeepSearchQA ([2601.20975](https://arxiv.org/abs/2601.20975)), DRBench Pro ([2611.34852](https://arxiv.org/abs/2611.34852)).

### Inferences
- A 1–2 point DRB gap is too small to call one harness better: judges, underlying models and submitters all differ.
- BrowseComp measures search persistence, not report quality.

### Gaps
- The DRB I boards as extracted do not mark which systems are open-source.
- No official BrowseComp leaderboard was checked.

## How solid is hyperresearch's claim of 77.7 on DRACO over 10 tasks?

### Takeaway
It is self-reported, covers 10 of 100 tasks, is for the hosted product, and uses a different judge from the paper's headline numbers. It does not establish how the open-source version ranks.

### Cited Findings
- Repo: MIT, created 2026-04-09, pushed 2026-12-08, 5,443 stars. README says "Its hosted version, Hyperresearch Deep, is #1 on the DRACO deep research benchmark at 77.7 (10 tasks)". It says Finance, Academic and Law reports were produced by the current Deep writer from research each task's run had collected. — [repo](https://github.com/jordan-gibbs/hyperresearch)
- README: the benchmarked pipeline is the Claude Code one, on Anthropic models; the Codex port is not benchmarked. — [repo](https://github.com/jordan-gibbs/hyperresearch)
- Vendor benchmark page (Oct 2026, updated 2026-11-02): one task per domain (selection method not stated); an extra medicine task is excluded; judge GPT-5.2 (Gemini-3-Pro no longer available); two gradings of one report can differ by up to about 9 points; Valyu, Parallel and You.com graded once; some rivals scored on 8 of 10 tasks; competitor exports lacking source links lose citation points. The page says it is the author's own measurement and not comparable with full-set numbers. — [hyperresearch.ai](https://hyperresearch.ai/benchmarks/draco)
- Reported (self-run, n=10, GPT-5.2): Hyperresearch Deep 77.7, Claude Research 73.0, Parallel Ultra 61.5, You.com 60.1 (n=8), Perplexity DR 57.8 (n=8), Valyu Heavy 57.2 (n=8), ChatGPT DR 55.2, Gemini DR 54.7. — [same page](https://hyperresearch.ai/benchmarks/draco)
- Per task, the medicine result is 72.2 versus Claude Research 37.1. — [same page](https://hyperresearch.ai/benchmarks/draco)
- A repo chart script also lists 57.77 on DRB as a "V8.3 stratified pilot mean across 9 queries; full 100-query sweep pending" (2026-04-29). It is not on the DRB leaderboard. — [script](https://github.com/jordan-gibbs/hyperresearch/blob/main/assets/_generate_benchmark.py)

### Inferences
- The one medicine task accounts for about 3.5 of the 4.7-point margin over Claude Research ((72.2−37.1)/10).
- "Same pipeline" for hosted and open-source is the vendor's statement only.

### Gaps
- No independent evaluation of hyperresearch, hosted or open-source, was found.
- The benchmark page was read through a summarising fetch tool; verify quotes before republishing.

## Which open-weight models are built or tuned for deep research?

### Takeaway
Several permissively licensed models exist, and 4B–35B ones fit a 24 GB GPU when quantised, but none of the specialised ones checked is listed on OpenRouter. On OpenRouter the cheap route is a general open-weight model inside an open harness.

### Cited Findings
- OpenRouter model list (2026-12-22) has no Tongyi DeepResearch, MiroThinker, DR Tulu, QUEST or Marco entry; the only deep-research model matched is closed `perplexity/sonar-deep-research` ($2/$8 per M). — [OpenRouter models API](https://openrouter.ai/api/v1/models)
- General open-weight options there ($/M input/output): qwen/qwen4-35b-a3b 0.02/0.15; openai/gpt-oss-20b 0.03/0.13; nemotron-3.5-lightning 0.025/0.10; gpt-oss-120b 0.09/0.36; qwen3.5-35b-a3b 0.065/0.75; deepseek-v4.1-flash 0.13/0.59; qwen3.5-397b-a17b 0.45/3.00; z-ai/glm-5.3 0.077/1.554; moonshotai/kimi-k3 0.192/15.9. — [OpenRouter models API](https://openrouter.ai/api/v1/models)
- **Tongyi-DeepResearch-30B-A3B** (2025-09-16): Apache-2.0, 30.5B total; GGUF Q4_K_M 18.6 GB, Q5 21.7, Q6 25.1, Q8 32.5. — [model card](https://huggingface.co/Alibaba-NLP/Tongyi-DeepResearch-30B-A3B), [GGUF](https://huggingface.co/bartowski/Alibaba-NLP_Tongyi-DeepResearch-30B-A3B-GGUF)
  - Harness open (Apache-2.0, last push 2026-02-27). — [repo](https://github.com/Alibaba-NLP/DeepResearch)
- **MiroThinker-1.7 (235B) and 1.7-mini (30.5B)** (2026-03): Apache-2.0, 256K context. mini GGUF Q4_K_M 18.6 GB, Q5 21.7. Self-reported for MiroThinker-1.7: BrowseComp 74.0, GAIA-Val-165 82.7, HLE 42.9. BrowseComp tasks often need over 200 tool calls. The 235B does not fit 24 GB. — [repo](https://github.com/MiroMindAI/MiroThinker) (Apache-2.0, pushed 2026-11-30), [mini GGUF](https://huggingface.co/mradermacher/MiroThinker-1.7-mini-GGUF), [paper](https://arxiv.org/abs/2603.15726)
  - The mini card's metadata lists the 235B Qwen3 as its base model, which looks wrong for a 30B.
- **DR-Tulu2-4B** (Ai2, about 2026-12-01): Apache-2.0, base Qwen3.5-4B, trained at 128K context and 150 tool calls; GGUF Q4_K_M 2.7 GB, Q8 4.5 GB. — [GGUF](https://huggingface.co/bartowski/allenai_DR-Tulu2-4B-GGUF), [harness](https://github.com/allenai/dr-tulu2) (Apache-2.0), [paper](https://arxiv.org/abs/2612.02821)
- Ai2's own table (author-run, all baselines run by Ai2; 10-benchmark average): GPT-6.1-sol 67.9, GPT-5 52.0, Qwen3.5-397B 50.2, **DR-Tulu2-4B 49.3**, Nemotron3 Super 40.8, Tongyi-DR 34.9 (39.6 with summariser), Qwen3.5-4B base 30.8. BrowseComp column: 80.8, 55.1, 46.8, 44.6, 26.5, 34.8, 23.9. Baselines ran without their own context management. — [arXiv 2612.02821](https://arxiv.org/abs/2612.02821)
- **QUEST** (OSU/Amazon), 2B–35B; QUEST-35B (base Qwen3.5-35B-A3B) Apache-2.0; code MIT (pushed 2026-10-25). Self-reported: BrowseComp 64.6 (discard-all context strategy), DRB 48.2, GAIA 80.8, HLE 37.2. Evaluated with external GPT-5-mini for page summaries and context condensing. Community GGUFs exist. — [paper](https://arxiv.org/abs/2605.24218), [repo](https://github.com/OSU-NLP-Group/QUEST)
- QUEST's human evaluation (100 DRB tasks, 4 annotators, average rank, lower is better): OpenAI DR 1.83, Gemini DR 2.09, QUEST 2.29, Tongyi 3.79. — [paper](https://arxiv.org/abs/2605.24218)
- **ScaleAI Nemotron-3.5-Lightning-30B-A3B-DeepResearch** (2026-11-23): licence OpenMDW-1.1, 131K context; GGUF Q4_K_M 24.5 GB. Self-reported (3-run average): BrowseComp 46.4, GAIA 80.6, HLE 37.2, DeepSearchQA 76.0. — [model card](https://huggingface.co/ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch), [code](https://github.com/scaleapi/nemotron-post-training-deep-research)
- **Marco-DeepResearch-8B** (Alibaba, 2026-05-08): Apache-2.0, base Qwen3-8B; Q4_K_M 5.0 GB, Q8 8.7 GB. — [GGUF](https://huggingface.co/ATH-MaaS/Marco-DeepResearch-8B-GGUF), [code](https://github.com/ATH-MaaS/Marco-DeepResearch) (Apache-2.0)
- Also seen, not investigated: AREX ([2607.21461](https://arxiv.org/abs/2607.21461)), OpenResearcher ([2603.20278](https://arxiv.org/abs/2603.20278)).

### Inferences
- On 24 GB: DR-Tulu2-4B and Marco-8B fit at Q8; Tongyi and MiroThinker-mini fit at Q4_K_M with about 5 GB left for KV cache, so long contexts will be tight; the Nemotron Q4_K_M (24.5 GB) does not fit fully on the GPU.
- Expect local models well below frontier on search-heavy tasks: in the one same-scaffold table, 4B–35B models trail GPT-6.1-sol by roughly 19 points or more on average.

### Gaps
- File sizes only; VRAM use at long context was not measured.
- QUEST GGUF sizes and Marco scores were not checked.
- No independent reproduction of any model's self-reported scores was found.

## How much does the harness matter compared with the model?

### Takeaway
Both matter, and the size of the harness effect depends on the model and task. No independent study found holds one model fixed and compares the popular open-source deep-research harnesses.

### Cited Findings
- DRACO (vendor-run): Perplexity's harness versus the same base model with search+code: 70.5 vs 59.8 (Opus 4.6), 67.2 vs 46.7 (Opus 4.5). — [arXiv 2602.11685](https://arxiv.org/abs/2602.11685)
- DRB Gemini-2.5 board: LangChain ODR scores 43.44 by default and 49.33–50.60 with GPT-5. — [leaderboard](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard)
- Independent academic study (Aug 2026, 20 DRB examples, judge gpt-5-mini), three open-source systems with different models: global citation recall AI-Q 58.7%, MS-Agent 28.5%, TrajectoryKit 7.1%; 95% of TrajectoryKit's final-report errors were hallucinations (AI-Q about 31%, MS-Agent about 11%). Authors say error type follows model capability more than architecture. — [arXiv 2608.24306](https://arxiv.org/abs/2608.24306)
  - In the same study, small harness changes to AI-Q raised citation recall 64.5→69.7 and precision 87.6→94.1 with RACE flat (52.6→52.4; 50 English tasks).
- Adding a summariser (a harness choice) raised baseline averages by 2.0–11.7 points. — [DR Tulu 2](https://arxiv.org/abs/2612.02821)
- QUEST-35B BrowseComp is 64.6 in its authors' setup and 29.5 in Ai2's setup without context management. — [QUEST](https://arxiv.org/abs/2605.24218), [DR Tulu 2](https://arxiv.org/abs/2612.02821)
- Not deep research: five local harnesses on 18 artifact tasks with 0.75B–4.7B models (Nov 2026; authors wrote the winning harness): score spread between harnesses 0.56–0.82 on a 0–1 scale. — [arXiv 2611.21407](https://arxiv.org/abs/2611.21407)
- Not deep research: one-setting-at-a-time harness changes on 11 models (Amazon, Dec 2026): effects differ by model in 18 of 19 changes; model rankings mostly shift only between near-tied models. — [arXiv 2612.06911](https://arxiv.org/abs/2612.06911)

### Inferences
- A "better harness" claim is only meaningful with model, search backend, budget and judge held fixed.
- A good report-quality score can hide a high hallucination rate (TrajectoryKit's RACE is close to MS-Agent's on the leaderboard).

### Gaps
- No controlled comparison of LangChain ODR, GPT-Researcher, Onyx, hyperresearch and similar on one model was found.

## What do studies find about citation accuracy and fabricated references, and which verification tools work on their own?

### Takeaway
Fabricated and unsupported citations are common, including in commercial deep-research agents. Tools exist for link existence and for claim-versus-source support, but support checking is still too weak to run unsupervised.

### Cited Findings
- Independent study (Apr 2026; 53,090 DRB URLs and 168,021 ExpertQA URLs): 3–13% of cited URLs hallucinated, 5–18% non-resolving. gemini-2.5-pro DR 13.3% hallucinated, OpenAI DR 3.5%; deep-research agents 10.7% vs 4.8% for search-augmented LLMs. Only commercial systems tested. — [arXiv 2604.03173](https://arxiv.org/abs/2604.03173)
  - Its `urlhealth` tool (MIT, pip) used in an agent loop cut non-resolving citations (GPT-5.1 16.0%→0.6%, Claude 4.9%→0.8%; 435 questions); gpt-5-nano failed to act on the results.
- DRB FACT citation accuracy (Gemini-2.5-era board): gemini DR 78.30, openai DR 75.01, LangChain ODR with GPT-5 34.74 and 32.94. — [leaderboard](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard)
- DRACO best factual-accuracy axis 67.9% and citation-quality axis 64.6% (vendor-run). — [arXiv 2602.11685](https://arxiv.org/abs/2602.11685)
- Claim-versus-cited-source benchmark (Dec 2026): on real scientific citation claims the best accuracy was 58.2% and best Macro-F1 48.5%; with Gemma-4 31B locally, agentic retrieval beat plain RAG; gpt-oss-120b failed to return a verdict on about 11% of claims in agentic mode. — [arXiv 2612.14537](https://arxiv.org/abs/2612.14537)
- [refchecker](https://github.com/markrussinovich/refchecker): MIT, pushed 2026-12-19, 603 stars; finds fabricated or mismatched academic references.
- [LettuceDetect](https://github.com/KRLabsOrg/LettuceDetect): MIT, pushed 2026-12-22, 626 stars; span-level grounding checks with small local models; pip install.
- [MiniCheck](https://github.com/Liyan06/MiniCheck): Apache-2.0, last push 2025-08-27; claim-versus-document checking.
- [Amazon RefChecker](https://github.com/amazon-science/RefChecker): Apache-2.0, last push 2025-05-16; claim-triplet checking.
- Older: [FActScore](https://github.com/shmsw25/FActScore) (MIT), [SAFE](https://github.com/google-deepmind/long-form-factuality) (licence not detected), [ALCE](https://github.com/princeton-nlp/ALCE) (MIT).
- hyperresearch ships its own cite-checker and quote-integrity, retracted-citation and numeric-consistency gates, built around its vault. — [repo](https://github.com/jordan-gibbs/hyperresearch)

### Inferences
- For Markdown notes: run a URL check first, then feed (fetched source, claim sentence) pairs to LettuceDetect or MiniCheck through a small adapter, and hand-check what gets flagged.
- refchecker and urlhealth check existence, not whether the source supports the claim.

### Gaps
- None of these tools was run; none was confirmed to read Markdown notes directly.
- The `urlhealth` repository URL was not checked.

## What is known about prompt-injection attacks on deep-research agents, and which defences work?

### Takeaway
Poisoned web pages can steer what these agents retrieve, cite and recommend, sometimes without any injected instruction. No tested defence is reliable; limit what the agent can reach and do.

### Cited Findings
- Systematization (2026-11-15) of 34 studies: 26.5% cover the planning stage; 14.7% propose defences; 57.1% of defence evaluations use prompt or surface detection, both bypassed; adaptive evaluation is rare. — [arXiv 2611.20045](https://arxiv.org/abs/2611.20045)
- From the same review: a roughly 13-word edit to a user-generated page was retrieved in 57–76% and cited in 38–51% of runs on STORM, Co-STORM and OmniThink (WARP); one injected site reached up to 90.5% attack success (SafeSearch). — [arXiv 2611.20045](https://arxiv.org/abs/2611.20045)
- Its own experiment (3,520 sandboxed runs on the authors' agent; Qwen3.8-Flash, DeepSeek-V4.1-Flash, Kimi-K3): "agenda seeding" (an invented metric, no instructions) got the target picked first in 16.0% (dense) and 28.0% (sparse) of runs. — [arXiv 2611.20045](https://arxiv.org/abs/2611.20045)
- Defences there (target-pick 20.0% undefended): injection detection 20.0; root-query anchoring 20.0; verification prompting 8.8 (clean accuracy falls 100→86.2); provenance tagging 15.0 with no clean cost, but bypassed by a two-site bait (18.8→17.5, p=0.5). — [arXiv 2611.20045](https://arxiv.org/abs/2611.20045)
- Google DeepMind (2026-11-09; 100 synthetic tool-use scenarios, general agents, adaptive attacker, 320 queries): attack resistance Kimi K3 1.0%, GLM-5.3 1.0%, DeepSeek-V4.1-Flash 1.0%, Gemini 4 Argon 66%. Vendor study of its own and rival models. It cites system-level designs CaMeL and FIDES but does not evaluate them. — [arXiv 2611.11861](https://arxiv.org/abs/2611.11861)

### Inferences
- With cheap open-weight models, treat every fetched page as hostile: no shell, secrets or private files in the agent that browses, and restricted outbound access.
- Provenance tags help a reader judge sources but do not stop coordinated fake sources.

### Gaps
- No end-to-end poisoning evaluation of the popular open-source harnesses as shipped with local models was found (beyond STORM-family results above).
- The underlying WARP and SafeSearch papers were not read directly.
