# Verify external claims

Ticket: [05](../issues/05-verify-external-claims.md). Checked 2026-12-22 against primary sources.

> Read-only checks. Repos via `gh api`, papers via arXiv and Crossref, standards via the publisher pages.

Verdicts: **true**, **partly** (what differs is stated), **false**, **unverifiable**.
"Where" = extract letter + turn (A turns 1-3, B 4-7, C 8-9, D 10-12, E 13-15, F vol1 ch1-3, G ch4-6, H ch7-9). `T` = turn, `GPT-2` = the second GPT reply in extract A.

---

## 1. Load-bearing claims

### 1.1 The two open-source projects

| # | Claim | Where | Verdict | Source |
|---|---|---|---|---|
| E1 | `strongdm/attractor` is a DOT-based pipeline runner; nodes are tasks, edges are transitions | B T6, E 7.7 | **true** (as a spec) | [attractor-spec.md](https://github.com/strongdm/attractor/blob/main/attractor-spec.md) first paragraph |
| E2 | Covers LLM tasks, conditional routing, human review, parallel execution | B T6 | **true** | spec s4 (handlers: codergen, wait.human, conditional, parallel, fan-in, tool, manager loop) |
| E3 | Engine, not the LLM, picks the next edge by a defined priority order | B T6 | **true** | spec s3.3: condition match, preferred label, suggested ids, weight, lexical tiebreak. The LLM outcome can *suggest* (`preferred_label`, `suggested_next_ids`) but conditions win |
| E4 | Parallel branches get isolated context clones; fan-in can select a best candidate | B T6 | **true** | spec s3.8, s4.8, s4.9. Fan-in default is a heuristic (rank by outcome status, then score) |
| E5 | Interviewer interface with freeform, multiple-choice, confirmation questions | B T6 | **true** | spec s6.2: types `YES_NO`, `MULTIPLE_CHOICE`, `FREEFORM`, `CONFIRMATION`. Also timeout, skip, and a recording interviewer |
| E6 | Checkpoint after each node; retries; validation; artifact store | B T6 | **true** | spec s3.2, s3.5, s5.3, s5.5, s7 |
| E7 | Repo holds natural-language specs, not a runnable engine; invites you to build it with a coding agent | B T6 | **true** | [README](https://github.com/strongdm/attractor): "contains NLSpecs to build your own version"; repo has 3 spec files and no code |
| E8 | Attractor is Apache 2.0 | B T6 | **true** | `licenseInfo` via `gh repo view` |
| E9 | `strongdm/cxdb` is an AI context store: immutable Turn DAG plus content-addressed blob store | B T6, E 7.7 | **true** | [README](https://github.com/strongdm/cxdb) |
| E10 | Branch from any turn, append, dedup, typed payloads and schema evolution, per-branch history, visualisation | B T6 | **true** | README feature list; type registry doc |
| E11 | Forking is cheap: new context points at an existing immutable turn | B T6 | **true** | README: "Forking is O(1)" |
| E12 | Branch-as-edit preserves old history | B T6 | **true** | `NEW_SPEC.md`: edit/delete via overlays or "branch-as-edit (recommended)" |
| E13 | Context = branch head; no general structural graph API | B T6 | **true** | README (`Context` = head pointer); `NEW_SPEC.md` intro |
| E14 | v1 has no query language, replication or multi-tenant isolation | B T6 | **partly** | True of the original v1 spec (`NEW_SPEC.md` s0 non-goals) and `docs/architecture.md` ("Not supported in v1": replication, single-tenant). But the current repo ships **CQL**, a query language for searching contexts (`docs/CQL_REFERENCE.md`), plus OAuth, scoped tokens and MCP in the changelog |
| E15 | Rust, Go and React implementation | B T6 | **true** | `gh repo view`: Rust, Go, TypeScript (React frontend) |
| E16 | CXDB is Apache 2.0 | B T6 | **true** | `licenseInfo` |
| E17 | `cxtx` captures Claude and Codex sessions into CXDB | B T6 | **true** | README: first-party wrapper for `codex` and `claude` |
| E18 | Both repos exist and are as described | B T6 | **true** | Created 2026-02-05 (attractor) and 2026-01-30 (cxdb). Attractor last pushed 2026-03-17; cxdb 2026-08-28. Both are young and moving |

### 1.2 Benchmark and judge-reliability numbers

| Claim | Where | Verdict | Source |
|---|---|---|---|
| "Blueprint First, Model Second: A Framework for Deterministic LLM Workflow" is a real paper | A, DS and GPT-2 2.1 | **true** | [arXiv 2508.02721](https://arxiv.org/abs/2508.02721) (v2, 2026-06-16; cs.SE; 12 pages) |
| TravelPlanner final pass rate 35.56% vs 18.00% baseline, same Claude Sonnet 4 backbone, +97.6% | A, DS and GPT-2 2.1 | **true** | Abstract and Table I. 35.56 / 18.00 = 1.976. Baseline is ATLAS. Evaluated on the 1000-task test set. Authors' own result; no independent replication found |
| Constraint violations 275 to 11 (-96.0%) | A | **true** | Same abstract ("11 vs 275"); the paper words 275 as "per 1000 tasks" |
| Same paper also gives +27.1% execution efficiency; transfer to ScienceWorld, ALFWorld and two production deployments | not in extracts | n/a | Abstract. Worth knowing: the claim is about *procedurally well-defined* workflows only |
| "One 2026 study: 11-14% mean flip rate on repeated pairwise evaluations; ~11 trials to stabilise" | A, GPT-2 1.7 | **partly** | [arXiv 2606.13685](https://arxiv.org/abs/2606.13685) "The Coin Flip Judge?" (single author). Mean flip rate is **13.6%** (13.3% and 13.9% for the two judges), not a range. "11 trials" = trials for a majority vote to match the 50-trial verdict with 95% probability (15 for high-variance questions). Scope is narrow: 29 tasks, two small OpenAI judges, identical repeats at temperature 1.0, one provider; the author flags cross-provider replication as open. The "11-14%" in the extract looks like a blend of 13.x% and the 11-trial figure |
| CL: "Pairwise 3-5 times with order swapped, majority vote cancels position bias" | A | **partly** | The same study says 11+ trials are needed for stability, and that position randomisation alone is not enough (cross-judge agreement 76%, prompt rewording flips 25% of majority outcomes). Treat 3-5 as a floor, not a guarantee |

---

## 2. Tooling and product claims

| Claim | Where | Verdict | Source |
|---|---|---|---|
| Spec Kit has `/speckit-constitution` ... `/speckit-converge`, a converge stage | D T11 s5, E 6.1 | **true** | [github/spec-kit README](https://github.com/github/spec-kit) ("Repeat implement and converge until convergence reports `Converged`"); `templates/commands/converge.md` exists |
| Spec Kit idea assessment: Intake, Research, Define, Shape, Decide, ending `go` / `needs-clarification` / `kill` | D T11 s5 | **true** | README, Idea assessment section. Ships as an installable extension, as does bug fixing |
| Spec Kit commands run as agent skills | D T11 s5 | **true** | README: "default skills syntax" |
| Agent Skills: folder with `SKILL.md`, optional `scripts/`, `references/`, `assets/`; progressive disclosure | D s8, E 7.1 | **true** | [agentskills.io/specification](https://agentskills.io/specification) |
| Agent Skills "originally Anthropic, now open" | D s8 | unverifiable here | Spec site does not state origin on the page read |
| pstack: "22 playbooks and 24 engineering principles"; `autopilot-full` vs `autopilot-stack`; per-role model config; multi-model review panels | D s9, E 7.2 | **true** | [cursor/plugins pstack README](https://github.com/cursor/plugins/tree/main/pstack): "twenty-two playbooks", "twenty-four principles", both autopilot playbooks, a default review panel |
| Matt Pocock skills list (`grill-me`, `grill-with-docs`, `domain-modeling`, `to-spec`, `to-tickets`, `tdd`, `implement`, `code-review`, `research`); user-invoked vs model-invoked | D s10, E 7.3 | **true** (upstream) | [mattpocock/skills](https://github.com/mattpocock/skills) README. The local install is an older or different cut (`grilling`, no `to-spec`); that is version drift, not an error in the claim |
| Tessl: Free $0, Team $100/month, Enterprise custom | D s12 | **partly** | Free (1,000 credits/month) and Enterprise (quote) confirmed on [tessl.io/pricing](https://tessl.io/pricing). The $100 Team figure appears only on aggregator sites. Vendor prices change; do not design on them |
| Tessl: factory loops, skill evaluation with/without, enterprise controls | D s12, E 7.4 | unverifiable | Vendor marketing; not read first-hand |
| The self-hosted code forge's latest major release added workflow-job webhook notifications | D s4.2, s7 | **true** | Vendor release notes (2026-10). Same notes deprecate the older run events |
| The code forge has webhooks with event-type and delivery headers | D | **true** | Release notes mention `X-*-Event`, `X-*-Event-Type` headers |
| Temporal: event history is a durable ordered record | D s6.4, E 6.5 | **true** | [Event History](https://docs.temporal.io/encyclopedia/event-history) |
| Temporal distinguishes transient failure, permanent failure, and a normal negative business outcome | D s6.4, E 6.5 | **partly** | Docs distinguish transient (auto-retried) from permanent / non-retryable failures ([retry policies](https://docs.temporal.io/encyclopedia/retry-policies)). The "negative business outcome is not a failure" split is a modelling convention, not stated as a docs rule |
| CloudEvents attributes id, source, type, subject, time, specversion | D s4.2, E 12.3 | **partly** | Required: `id`, `source`, `specversion`, `type`. `subject` and `time` are optional. [CloudEvents spec](https://github.com/cloudevents/spec/blob/main/cloudevents/spec.md). Dedup by source+id is correct |

---

## 3. Standards and institutions

| Claim | Where | Verdict | Source |
|---|---|---|---|
| DMN 1.6 formal, September 2026; 1.7 beta exists | E 6.2 | **partly** | OMG lists a 1.7 Beta1 (September 2026) with open issues. The 1.6 formal date conflicts across sources (an IBM post from September 2025 already treats 1.6 as official; the OMG table shows September 2026). OMG site returned 403 to direct fetch. [OMG DMN](https://www.omg.org/spec/DMN/) |
| BPMN 2.0.2 and CMMN 1.1 are the formal OMG versions | D, E 6.2 | unverifiable here | OMG returned 403; widely known to be current |
| ISO/IEC/IEEE 29148:2018 confirmed 2024; Edition 3 DIS in development at 10 Dec 2026 | E refs [3], [4] | **true** | [ISO 94091](https://www.iso.org/standard/94091.html): under development, replaces 2018; DIS ballot opened 2026-09-14 per Genorma. Ballot outcome not found |
| NIST SP 800-162 ABAC, "updated 2019" | E 15.3 | **true** | [NIST CSRC](https://csrc.nist.gov/pubs/sp/800/162/upd2/final): January 2014, includes updates as of 2019-08-02 |
| NIST AI 600-1 GenAI Profile, 26 July 2024 | E 15.5 | **true** | [NIST](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) |
| "OWASP Top 10 for Agentic Applications 2026" with the ten named categories | E 15.5 | **true** | [OWASP GenAI page](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) (published 2025-12-09). The ASI01-ASI10 names match secondary sources I could read; I did not open the PDF itself |
| OWL 2 (11 Dec 2012) and SSN/SOSA (19 Oct 2017) are W3C Recommendations | E refs | **true** | [OWL 2 Overview](https://www.w3.org/TR/owl2-overview/), [SSN](https://www.w3.org/TR/vocab-ssn/) |
| OWL 2 is open-world, not for required-field validation; SHACL validates graph shape | B E25, C T8 | **true** (standard teaching) | Not re-fetched; consistent with W3C specs |
| PROV-DM/PROV-O (2013), Toulmin 1958, Doyle 1979 TMS | B, C, E, F | **true** | Doyle: [AI 12(3) 231-272](https://doi.org/10.1016/0004-3702(79)90008-0) via Crossref |
| ISO/IEC 27001:2022, ISO/IEC 42001:2023 | E 15.6 | unverifiable here | ISO site blocked (JS challenge); dates match common knowledge |
| NASA SE Handbook: verification vs validation, trade-study framework | A | unverifiable here | Not re-fetched; "check edition" stands |
| NIST AI RMF emphasises repeatable testing and independent assessment | A 7.3 | unverifiable here | Not re-fetched |

---

## 4. Papers and bibliographic details

| Claim | Where | Verdict | Source |
|---|---|---|---|
| Ananth, Baer, Deichmann, J. Management 51(6), online 12 Nov 2024, DOI 10.1177/01492063241291532 | B E19, E refs | **true** (citation) | Crossref confirms authors, volume 51(6), pp. 2212-2244, 2024-11-12. Title is "Developing Problem Representations in Organizations: A Synthesis across Problem Finding, Framing and Formulation"; I did not read the body for the "premature frame reduction" point |
| Smith and Shaw, EJOR 274(2) 403-416, 2019 | B E20, E refs | **true** (citation) | DOI 10.1016/j.ejor.2018.05.003, "The characteristics of problem structuring methods: A literature review" |
| Simon 1973, AI 4, 181-201 | F | **true** | DOI 10.1016/0004-3702(73)90011-8 |
| Rittel and Webber 1973, Policy Sciences 4, 155-169 | F | **true** | DOI 10.1007/BF01405730 |
| Checkland 1989, Human Systems Management 8(4) 273-289 | F | **true** | DOI 10.3233/HSM-1989-8405 |
| Checkland and Haynes 1994, SDR 10(2-3) 189-197 | F | **true** | DOI 10.1002/sdr.4260100207 |
| Checkland 2000, Syst. Res. Behav. Sci. 17, S11-S58 | F | **true** | Crossref "A thirty year retrospective" |
| MAP-Elites paper addresses "illuminating a solution space" | A T2 | **true** | [arXiv 1504.04909](https://arxiv.org/abs/1504.04909), "Illuminating search spaces by mapping elites" |
| FunSearch and AlphaEvolve pair LLM candidates with automated evaluators and an evolutionary archive | A | **true** | [FunSearch, Nature 2023](https://www.nature.com/articles/s41586-023-06924-6); [AlphaEvolve, arXiv 2506.13131](https://arxiv.org/abs/2506.13131) |
| ...and "use the QD/MAP-Elites pattern" (CL wording) | A | **partly** | FunSearch uses an island-based evolutionary database; no source found calling it MAP-Elites. AlphaEvolve's own paper describes an evolutionary database inspired by MAP-Elites and island models (from memory of the paper; not re-read) |
| 2026 systematic review of bitemporal databases | C T9 s4 | **true** | Neelamegam, Bhogal, Samimi, Ozturkoglu, PRISMA-guided review, online May 2026 ([BCU open access PDF](https://www.open-access.bcu.ac.uk/17171/1/s42488-026-00162-x.pdf)). Valid time vs transaction time as stated |
| C-K theory has four operators C-K, K-C, C-C, K-K (Hatchuel and Weil) | A GPT-2 2.3 | **partly** | Four operator types exist (C-K, K-C, C-C, K-K), with *disjunction* and *conjunction* as the two expansion events. The extract's labelling is a simplification. Hatchuel and Weil 2009, *Research in Engineering Design* |
| "COREX" = OTSM-TRIZ plus Six-Box Scheme, applied to adaptive seat design | A DS, GPT-2 2.4 | **unverifiable** | No source found for the name. Closest hit is an OTSM-TRIZ automotive seat trade-off paper (2025) that does not use the name. Do not cite "COREX" |
| Lunar mission MCDA with seven indicators | A DS | unverifiable | Not found; low stakes |
| "Constraint-governed goal selection" with "identity layer" | A DS | unverifiable | Unsourced in the extract; no match found |
| "Source Code Agent ... emerging as the frontier of reliable AI systems" | A DS | **partly** | Source Code Agent is the framework name in the paper above. "Frontier" is promotional language, not a finding |
| Goodhart's Law wording "When a measure becomes a target..." | H T25 | **partly** | Extract H already flags this: the wording is Strathern's 1997 paraphrase, not Goodhart's original |
| H: `x+y<=100, x>=60, y>=50` is unsatisfiable | H T25 | **true** | 60+50=110 > 100 |
| H and G: Freeman, Sen, Rawls, Keeney-Raiffa, Saaty, Brooks, Pearl, Walton, Searle, NIST TN 1297, NASA SE, ISO 31000, NIST SP 800-30r1, National Academies 2019 | G, H | unverifiable here | Standard references with plausible dates; not individually checked. Low design leverage |
| ISO 15288, 29148 "cover requirements engineering and V&V" | G | **partly** | 29148 is requirements engineering; V&V is covered mainly by 15288 and 1012. The extract's own note on "assumptions" coverage stands |
| E14 (turn 14 preface): "I've verified the primary references" | E | **false** as a statement about process | Extract E shows no browsing in that slice and notes citations were patched for numbering errors. The citations that were checked above mostly hold, so the damage is to trust in the claim, not to the facts |

---

## 5. Counts

About 69 claim rows. 47 **true**, 12 **partly**, 1 **false** (a process claim, not a fact about the outside world), 9 unverifiable here or at all. Many standard-book references in G and H were triaged and are not counted individually.

---

## 6. Notes that change design decisions

1. **Attractor is a spec, not software.** E7 holds. Anything that says "use Attractor" means "implement the spec". Its ideas are the useful part and map straight onto TaskSpec: five-step deterministic edge selection where the LLM only *suggests*, `goal_gate` nodes that block exit until satisfied, outcome status (`SUCCESS`, `PARTIAL_SUCCESS`, `FAIL`) separate from routing, and a human-question model with a default and a timeout. Reuse the semantics; do not plan a dependency.
2. **CXDB's own docs no longer match the "v1 non-goals" list.** Any design note that cites CXDB as "no query language, single tenant" should say it describes the original v1 spec. The data model (immutable turns, head pointers, content-addressed blobs, branch-as-edit) is stable and is the part worth borrowing.
3. **The TravelPlanner gain is real but narrow.** It is a self-reported test-set result for a workflow where an expert can write the procedure as code. It supports "keep routing in a deterministic engine and call the LLM for bounded sub-tasks". It does not support "this beats agentic planning" in open-ended work, so do not use 97.6% as a general argument.
4. **Do not hard-code "11-14% flip rate, 11 trials".** The real figure is 13.6% mean, 11 trials for 95% agreement with a 50-trial verdict, from one small single-provider study. Make trial count and the position-randomisation policy configurable per register class, and require a measured flip rate on our own judges before relying on a number.
5. **Event envelope.** If TaskSpec adopts CloudEvents, make `id`, `source`, `type`, `specversion` required and `subject`, `time` optional. The extracts list all six as if required.
6. **Failure taxonomy.** A three-way split (transient, permanent, negative business outcome) is a good design, but it is our convention. Do not cite Temporal as the origin of the third class.
7. **Do not cite COREX or the "identity layer" framework.** No primary source found.
8. **Standards dates are moving.** DMN 1.6/1.7 and ISO 29148 Ed.3 are both in flux; pin versions in any reference list and re-check before publishing.
9. **Vendor pricing and skill-repo contents drift.** Spec Kit, pstack and the skills repo changed names and stages within the extracts' lifetime. Treat tool names as examples with a retrieval date, not as stable interfaces.
