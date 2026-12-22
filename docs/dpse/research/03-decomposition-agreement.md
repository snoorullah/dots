# Research 03: can a model decompose a request into typed units reproducibly?

Status: pilot done, not a verdict. Ticket: [03](../issues/03-decomposition-agreement.md).
Method rules: [TaskSpec experiment PLAN](../../taskspec/experiments/PLAN.md) (look policy, MDE).

## TL;DR

- **Same model, rerun:** very stable. Span-matching F1 0.98-1.00, type agreement 0.96-0.99
  (Krippendorff alpha 0.95-0.99) on 12 requests across 8 kinds of work.
- **Different models:** clearly less stable. F1 0.80-0.92, type alpha 0.81-0.92.
  This is the number that matters for a pipeline that may swap decomposers.
- **Reliable types:** `goal`, `constraint`, `observation`, `non_goal`.
- **Unstable types:** `causal_claim`, `assumption` (they overlap by definition), `unknown`,
  and `proposed_solution` (too rare to tell).
- **Caveat:** the rare types have 1-4 distinct units each. The pilot cannot rank them. It can
  only flag the `assumption` / `causal_claim` boundary as a definition problem.

---

## 1. Prior art: how span+label agreement is measured

| Approach | What it gives | Source |
|---|---|---|
| Krippendorff's alpha, nominal | Chance-corrected agreement on labels, any number of coders, missing data allowed | Krippendorff 2004, *Content Analysis* (textbook); summarised in Artstein and Poesio 2008 |
| Alpha for unitizing (alpha-U) | Agreement when coders also choose where units begin and end in a continuum | Krippendorff 1995, *Sociological Methodology* 25, "On the reliability of unitizing contiguous data"; Krippendorff, Mathet, Bouvry, Widlöcher 2016, *Quality & Quantity* 50, "On the reliability of unitizing textual continua: further developments" |
| Gamma | Aligns units and measures agreement in one step, so boundary shifts, splits and merges cost something | Mathet, Widlöcher, Métivier 2015, *Computational Linguistics* 41(3), "The unified and holistic method gamma for inter-annotator agreement measure and alignment" |
| Exact-match span F1 | Two spans match only if both boundaries are equal; labels must also match | CoNLL-2003 shared task, Tjong Kim Sang and De Meulder 2003 |
| Overlap or IoU thresholds | Looser match; the threshold is a free choice and must be reported | common practice; no single normative source found |
| Self-consistency | Rerun one model at non-zero temperature and take agreement across runs as a reliability signal | Wang et al. 2023, "Self-consistency improves chain of thought reasoning", arXiv 2203.11171 (a voting method for answers, not a unit-agreement statistic) |

How this pilot uses them:

- **Not implemented:** the full alpha-U and gamma. Both need interval-overlap machinery.
- **Implemented as stand-ins:** (a) one-to-one span matching by character-overlap IoU, at 0.5
  and 0.8, reported as F1; (b) alpha computed per character, with "no unit" as a category, as a
  cheap proxy for unitizing agreement; (c) nominal alpha over the types of matched span pairs.
- **Open for a full run:** compute gamma with its published reference implementation. That
  means a download, so it is out of scope here.

Citations checked against Crossref metadata: Artstein and Poesio, Krippendorff 1995,
Krippendorff et al. 2016, Mathet et al., CoNLL-2003. Wang et al. checked against the arXiv
listing. Not checked: Krippendorff 2004's chapter and page numbers.

---

## 2. Type set for the pilot (reduced)

The source taxonomy (turn 3 of the private extract) has roughly a dozen unit types. The pilot
uses eight.

| Pilot type | Folds in | Reason |
|---|---|---|
| `goal` | goal, objective | Not separable on a short request; the split is about level, which is TaskSpec's job |
| `constraint` | constraint | Kept |
| `observation` | observation, measurement | A measurement is an observation with a number; the number is a property, not a type |
| `assumption` | assumption, hypothesis | Hypothesis is an assumption under test; the test is status, not type |
| `proposed_solution` | proposed solution | Kept: the source's own rule is never to inherit it as a constraint silently |
| `causal_claim` | causal claim | Kept on purpose, to measure its overlap with `assumption` |
| `unknown` | unknown, open question | Kept |
| `non_goal` | non-goal | Kept; cheap and distinctive |
| (dropped) | preference | Needs a value judgement; overlaps soft `constraint`. Test separately |

Eight types is a pilot choice. Whether the reduced set is also the right ontology waits on
research 02 (prior-art mapping).

---

## 3. Protocol

1. **Requests.** 12 short natural-language requests, written by hand, synthetic (section 4).
2. **Prompt.** One fixed prompt ([prompt.txt](03-data/prompt.txt)). It asks for a JSON array of
   `{text_span, type}`. A span must be copied verbatim. It defines each of the eight types in one line.
3. **Runner.** The `llm` CLI against local Ollama. No paid endpoint. Script:
   [run_pilot.py](03-data/run_pilot.py).
4. **Models and runs.**

| Model | Temperature | Runs per request | Via |
|---|---|---|---|
| `qwen3-coder:30b` (CLI default) | 0.2 (hard-coded in the CLI) | 10 | stock `llm` |
| `qwen2.5:7b-instruct` | 0.2 | 5 | stock `llm -m` |
| `qwen3.6:27b-coding` | 0.2 | 5 | stock `llm -m` |
| `qwen3-coder:30b` | 0 | 3 | patched copy of the CLI |
| `qwen3-coder:30b` | 1.0 | 5 | patched copy of the CLI |

   The stock `llm` CLI has no temperature option; it fixes 0.2. The "default temperature" runs
   are therefore at 0.2. The 0 and 1.0 runs use [llm_temp.py](03-data/llm_temp.py), a copy of the
   CLI with one line changed to read `LLM_TEMP`. Everything else is identical.
5. **Alignment.** Each span is located in the request by exact match (then a case-insensitive
   fallback). Unlocatable spans are dropped and counted. Unknown types are dropped and counted.
6. **Matching.** For each pair of runs on one request, one-to-one greedy matching by IoU, at 0.5
   (main) and 0.8 (strict).
7. **Statistics.** [analyze.py](03-data/analyze.py), Python stdlib only.
   - (a) Which spans become units: pairwise span F1; character-level alpha on "in a unit or not".
   - (b) Type of matched spans: raw agreement, nominal alpha, and per type
     "when one run says T for a matched span, how often does the other say T?".
   - Intervals are bootstrap 95% over the 12 requests, never over runs (PLAN rule 3).

Raw output: [raw_*.jsonl](03-data/). Summary numbers: [results.json](03-data/results.json),
[analysis_output.txt](03-data/analysis_output.txt). Parse failures: 0 of 336 calls.
Unlocatable spans: 17 of 1,948 units (about 1%, all qwen3-coder).

---

## 4. The 12 requests

All synthetic. Full text in [requests.json](03-data/requests.json).

| Id | Kind | Request (opening) |
|---|---|---|
| Q01 | software | Mobile app crashes on launch for some Android users since last release; suspects a new library |
| Q02 | software | Add CSV export to a reports page; streaming vs in-memory unknown |
| Q03 | IT ops | Office Wi-Fi drops every afternoon; suspects microwave or old access point |
| Q04 | IT ops | Move shared file server to cloud storage before a lease ends; data volume unknown |
| Q05 | security | Contractor laptop stolen with a saved VPN profile; revoke access, check logins |
| Q06 | security | Pen test found password-reset account enumeration; fix before audit; rate-limit or reword? |
| Q07 | research | Does spaced repetition beat massed practice for adult vocabulary retention; three weeks, no budget |
| Q08 | marketing | Newsletter open rate fell from 38 to 24 percent; suspects subject lines or spam filters |
| Q09 | sales | Three big prospects stalled at contract; plan to restart; no discount below floor |
| Q10 | accounts | Reconcile supplier ledger to bank; difference of about 1,100; suspects duplicate payment |
| Q11 | personal admin | Moving abroad in August; passport expiry unchecked; checklist, no early-termination fees |
| Q12 | personal admin | Family reunion for thirty in July; central location; per-household cap; step-free access |

---

## 5. Results

### 5.1 Same model, rerun (95% bootstrap interval over 12 requests)

| Model, temperature | Units per run | Span F1 (IoU 0.5) | Span F1 (IoU 0.8) | Char alpha, in a unit | Type raw agree | Type alpha |
|---|---|---|---|---|---|---|
| qwen3-coder:30b, 0.2 | 6.0 | 1.00 | 1.00 | 0.98 | 0.98 [0.97, 1.00] | 0.98 [0.95, 1.00] |
| qwen3-coder:30b, 0 | 6.0 | 1.00 | 1.00 | 1.00 | 0.97 [0.94, 1.00] | 0.96 [0.93, 1.00] |
| qwen3-coder:30b, 1.0 | 6.0 | 1.00 [0.99, 1.00] | 0.99 [0.96, 1.00] | 1.00 | 0.96 [0.94, 0.99] | 0.95 [0.92, 0.98] |
| qwen2.5:7b, 0.2 | 4.8 | 1.00 | 1.00 | 0.96 | 0.99 [0.97, 1.00] | 0.99 [0.96, 1.00] |
| qwen3.6:27b, 0.2 | 6.1 | 0.98 [0.97, 1.00] | 0.95 [0.90, 1.00] | 0.95 | 0.99 [0.98, 1.00] | 0.99 [0.98, 1.00] |

Reading it:

- Which spans become units is close to deterministic, even at temperature 1.0. The requests
  are short and clause-shaped, so there is little room to cut differently.
- Type agreement drops a little as temperature rises (alpha 0.98 to 0.95) and the drop is
  concentrated in the rare types.
- A model can be perfectly self-consistent and still wrong: `qwen2.5:7b` never emitted
  `causal_claim` in 60 runs, and gave the same answer every time.

### 5.2 Different models (qwen3-coder:30b as reference, temperature 0.2)

| Other model | Span F1 (IoU 0.5) | Type raw agree | Type alpha |
|---|---|---|---|
| qwen3.6:27b | 0.92 | 0.94 | 0.92 |
| qwen2.5:7b | 0.80 | 0.85 | 0.81 |

Between-model agreement is the useful stress test here, because same-model reruns are close
to a ceiling.

### 5.3 Per type

"Cond. agree" = when one run labels a matched span T, how often the other run does too.
Distinct units = units in one reference run across all 12 requests, and in how many requests
(qwen3-coder:30b). That is the real sample size; the pair counts are inflated by reruns.

| Type | Distinct units (requests) | Cond. agree, same model, 0.2 | Same model, 1.0 | Cross-model vs 3.6 | Cross-model vs 7b | Verdict |
|---|---|---|---|---|---|---|
| `goal` | 21 (11) | 1.00 | 0.99 | 0.95 | 0.90 | reliable |
| `constraint` | 18 (12) | 1.00 | 1.00 | 0.97 | 0.93 | reliable |
| `observation` | 17 (12) | 0.99 | 0.97 | 0.93 | 0.85 | reliable |
| `non_goal` | 1 (1) | 1.00 | 1.00 | 1.00 | 1.00 | untestable (1 unit) |
| `assumption` | 7 (6) | 0.94 | 0.91 | 0.93 | 0.72 | borderline; confounded with `causal_claim` |
| `unknown` | 3 (3) | 0.97 | 0.87 | 0.85 | 0.59 | unstable; confused with `observation` |
| `proposed_solution` | 3 (3) | 0.92 | 0.89 | 0.93 | 0.93 | too few to rank |
| `causal_claim` | 2 (2) | 0.86 | 0.79 | 0.69 | 0.00 (never used) | unstable |

Cross-model columns are the 30b-vs-3.6 and 30b-vs-7b pairs from `results.json` (conditional
agreement per type, matched spans only).

Largest disagreements:

1. `assumption` vs `causal_claim`: "I think X is the cause" is both, by the definitions given.
   Seen within one model and across models. **This is a definition overlap, not model noise.**
2. `assumption` vs `proposed_solution`: "let's just copy everything over" is read as both.
3. `observation` vs `unknown`: "nobody is sure how much data is in use" is a fact about
   ignorance. It flips between the two.
4. `constraint` vs `goal` across models (the 7b model reads "by Friday" as a goal).

By kind of work, the lowest same-model F1 is 0.90 (sales, qwen3.6); every other cell is 0.97 or
higher. With 1-2 requests per kind, that is a null result, not evidence of uniformity.

---

## 6. Verdict (provisional)

| Claim | Status |
|---|---|
| A fixed prompt on a local model decomposes short requests into spans reproducibly | Supported on 12 requests |
| `goal`, `constraint`, `observation` are reliable types | Supported, within and across models |
| Rare types (`causal_claim`, `unknown`, `proposed_solution`, `non_goal`) are reliable or unreliable | Not decided: 1-4 units each |
| `assumption` and `causal_claim` are separate types | Not supported as defined; merge or sharpen the definitions |
| The decomposer can be swapped without changing the output | No: F1 drops to 0.80-0.92 |
| Agreement means correct | No. There is no gold standard; a model can be stable and wrong |

Ontology implications (feeds the "minimal ontology" item on the map):

1. Treat `goal`, `constraint`, `observation` as the stable core.
2. Redefine `causal_claim` as a relation between units rather than a unit type, or fold it
   into `assumption` with a `causal` flag.
3. Keep `unknown` but define it as "a stated gap in knowledge", and say how it differs from a
   fact about ignorance.

---

## 7. Power and caveats (pilot, not a verdict)

- **Effective sample size is the number of requests and distinct units, not runs.** Ten
  reruns of one model on one request are nearly one sample. Bootstrap intervals resample the
  12 requests, as PLAN rule 3 requires. Even so, 12 is small, and every request is one writer's
  phrasing.
- **MDE.** Same-model results sit near the ceiling, so the pilot can see only large drops from
  it. The cross-model gap (0.80 vs 0.92) is the right order of effect, but intervals for
  model pairs were not computed here, and no MDE was computed from an observed SD. Per-type contrasts
  with fewer than 5 distinct units have no usable power at all. Following PLAN section
  "Required changes" (about 60 tasks to reach a 10-point detectable effect), a full
  experiment needs the type counts below, not more reruns.
- **Temperature.** The stock CLI is fixed at 0.2, which makes rerun agreement optimistic.
  The 0 and 1.0 runs were added via a patched copy and are labelled as such.
- **The prompt is a single fixed prompt.** Prompt wording was not varied. Different definitions
  of the types would change the numbers, especially for `assumption` and `causal_claim`.
- **Requests are cue-rich.** I wrote them with explicit markers ("I think", "must", "don't
  care about"), which makes the pilot easier than real, messy input.
- **Models are one family.** All five configurations are Qwen models and share training
  lineage; cross-model disagreement is probably an underestimate.
- **No gold standard, no human annotators.** This measures reproducibility, not validity.
- **One writer, one reviewer.** I wrote the requests and the type definitions, then analysed
  the results, so the pilot can flatter its own design.
- **Not run:** the GPU was free, so no queueing issues. Total wall time about 15 minutes.

---

## 8. What a full experiment should look like

1. **Size.** At least 60 requests, with at least 8 per kind of work, some of them real
   (scrubbed) rather than hand-written. Enough that each type has 30 or more distinct units.
   Where a type is rare, select requests that contain it, instead of hoping.
2. **Gold labels.** Two or three human annotators label a held-out subset, so model agreement
   can be compared to human agreement (alpha) and to a gold label.
3. **Models.** At least three families (not only Qwen), at temperature 0 and at a sampling
   temperature of 0.7-1.0, five or more runs each.
4. **Prompt arms.** A0 as here; A1 with type definitions plus one example per type; A2 with a
   merged `assumption`/`causal_claim`; A3 with the `unknown` redefinition. One change per arm,
   tuned on a tune split and checked on a sealed held-out split (PLAN look policy).
5. **Statistics.** Gamma and alpha-U from a reference implementation, in addition to the
   stand-ins here. Bootstrap over requests. Report intervals and the minimum detectable effect on the
   card. Holm correction across arms.
6. **Placebo and A/A.** A rewrite of the prompt that changes wording but not the mechanism, to
   measure how much agreement moves from wording alone.
7. **Stopping rule for types.** A type is "reliable" when its lower interval bound for
   cross-model conditional agreement is at least 0.85 on at least 30 distinct units. Choose the
   threshold before the run.

## Files

- [03-data/requests.json](03-data/requests.json), [prompt.txt](03-data/prompt.txt)
- [03-data/run_pilot.py](03-data/run_pilot.py), [llm_temp.py](03-data/llm_temp.py), [analyze.py](03-data/analyze.py)
- [03-data/raw_*.jsonl](03-data/) (336 raw calls), [results.json](03-data/results.json), [analysis_output.txt](03-data/analysis_output.txt)
