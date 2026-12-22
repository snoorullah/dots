# Controlled languages and fixed vocabularies: prior art for TaskSpec

Research note for ticket 20. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-14. Anything not verified is marked "unverified".
Fact-check 2026-12-14: 14 load-bearing claims checked against sources, all confirmed; 4 reworded.

---

## TL;DR

1. **No single system does all of it.** STE fixes words, EARS fixes sentence shape, SNOMED fixes IDs.
2. **Three layers recur everywhere**: closed word list, fixed sentence templates, a deterministic checker.
3. **Growth is always gated.** A named body approves, releases are versioned, locals file a change request.
4. **New in 2025-26**: glossary validators built for LLM agents, and constrained decoding to a vocabulary.
5. **Decoding guarantees form, not meaning.** Pair it with a vocabulary register and a rule-named validator.

---

## How to read the tables

- Rows are long because tables cannot wrap. Cells are kept terse.
- "Evidence" means evidence that it works, not that it exists.
- "Borrow" is one line for TaskSpec.

---

## 1. Established systems by discipline

| Item | Field | How meaning is fixed | How vocabulary grows | How conformance is checked | Evidence it works | Borrow |
|---|---|---|---|---|---|---|
| ASD-STE100 [2][3] | Aerospace docs | ~900 approved words (875 in Issue 9), 1 meaning + 1 part of speech each; ~1200 unapproved words (1274) with alternatives; 53 rules; technical nouns/verbs allowed [2][3] | Maintenance group; 9 issues since 1986; Issue 9 (Jan 2025) revised 555 entries [2][3] | Word/rule checkers flag unknown words, sentence length, passive; not all rules automatable; human review needed [4] | Long adoption beyond aerospace [3]; no comprehension study found in this pass (unverified); STE does not guarantee a reading grade [4] | Approved list + "not approved, use X" list + open category for house terms |
| Caterpillar Technical English (CTE) with KANT [6][7][8] | Heavy equipment manuals | Thousands of words, most with one meaning; tens of thousands of single-meaning phrases; syntax limits [6] | Ongoing vocabulary updates per new product; costly, needs terminologists [7] | ClearCheck author checker; passing text is guaranteed parseable by the MT system; interactive disambiguation [6][8] | French MT at least 2:1 productivity vs manual [7]; dealers preferred CTE text [6]; authors sometimes bypass checks; "valve" has 9+ meanings [7] | Checker should ask the author to pick a sense, not guess; bypass pressure is real |
| RFC 2119 / RFC 8174 (BCP 14) [9][10] | Internet standards | 10 key words in ALL CAPS with one defined force each [9]; lowercase keeps normal English [10] | Frozen since 1997; one 2017 clarification [10] | Convention plus editors; no tool named in the sources | Near-universal use in IETF text [9] (adoption claim: unverified count) | Closed obligation set; meaning only when exact case |
| ISO/IEC Directives Part 2, verbal forms [11] | Standards drafting | Separate verbs for requirement (shall), recommendation (should), permission (may), possibility (can), external constraint (must) [11] | Directives revised by ISO/IEC; table is closed ("forms not defined shall not be used") [11] | Editorial review by the standards body (tool: unverified) | Applied across ISO/IEC documents [11] | Split "must/should/may/can" into separate meanings; ban look-alikes |
| EARS [12][13][14] | Requirements | 5 templates, keywords While/When/Where/If-Then, fixed clause order, 1 system name [12] | Stable since 2009; refinements in follow-up papers [14] | Template conformance by reading; no specialist tool needed [12] | Rolls-Royce case study: qualitative and quantitative gains [13]; wider back-to-back studies [14]; used at Airbus, Bosch, NASA, Siemens (vendor claim) [12] | Fixed clause order makes every spec line parseable |
| INCOSE Guide to Writing Requirements v4 [15] | Systems engineering | 42 rules, 8 quality characteristics; R4 define all terms in a glossary; R7 ban vague terms; R36 consistent terms [15] | Guide revised by INCOSE working group (version 4) [15] | Rules are tool-checkable in part; third-party checkers exist (one IEEE paper on a DO-178C checker) [15] | Widely used guide; no controlled study in sources (unverified) | Banned-vague-words list, "each" not "all", one thought per sentence |
| Planguage [16] | Quality requirements | Fixed keywords: Scale, Meter, Must, Plan, Wish, Past, Defined [16] | Extensible keyword set; sub-keywords added [16] | Reading against keyword set; tooling not in sources | Practitioner accounts [16]; no study found (unverified) | Force a measurable scale + meter for every vague adjective |
| SNOMED CT [17][18][19][20] | Clinical terminology | Numeric concept IDs with no meaning in the number; fully specified names; description-logic definitions [17][18] | SNOMED International: monthly releases, national extensions with namespace IDs, member countries [17][20] | DL classifier plus MRCM rules; mandatory rules error, optional rules warn; automated checks that IDs are active [18][19] | 80+ countries use it; 370k+ concepts [17][20] | Stable ID + label + logical definition; blocking vs advisory rules |
| MedDRA [21][22][23] | Drug safety reporting | 5-level hierarchy; each lowest-level term maps to exactly one preferred term [21] | Change requests to the maintenance org; twice-yearly releases (March, September) [22] | Term Selection guide; qualified reviewer; "do not alter MedDRA", request a change [23] | Regulatory standard across ICH regions [23] | Many surface forms to one canonical term; no local forks |
| "Do Not Use" abbreviation lists [24][25][26][27] | Medication safety | Closed list of banned abbreviations, symbols, dose forms [24][27] | Accreditor and safety institute revise lists from error reports [24][27] | Prescription audits and feedback; no automatic parser (CPOE tools: unverified) [26] | Hong Kong study: 7.8% to 3.3% to 1.3% after reinforcement [25]; Milwaukee 62% to 81% hospital orders, clinics not significant [26] | A banned list works, but only with feedback; enforcement beats education alone |
| ICAO radiotelephony phraseology [28][29] | Air traffic control | Prescribed phrases; readback of safety-critical items required [29] | ICAO documents; changes after accidents (Tenerife) [30, secondary] | Readback/hearback by the controller; audits of recorded radio [29] | Non-standard phraseology a recurring factor in incidents [28]; compliance gaps persist [28] | Readback: delegate restates the instruction in the same words |
| IMO SMCP and Seaspeak [31][32] | Maritime radio | Standard phrases; "one phrase for one event"; avoid synonyms; 8 message markers (Instruction, Advice, Warning, Information, Question, Answer, Request, Intention) [31] | Maritime Safety Committee amends by set procedure [31] | Required in officer certification (STCW) [32]; no tool | Made mandatory in training [32]; outcome study not found (unverified) | Message markers = intent tag per statement |
| Brevity codes (US multi-service, NATO APP-7) [33] | Military tactical comms | Each code has one defined meaning; flags where meaning differs from NATO [33] | Joint working groups; reviews with published schedule [33] | Doctrine and training; no tool in source | Adopted across all US services [33] | Mark where a local meaning differs from the shared one |
| Five-paragraph OPORD [34] | Military orders | Fixed paragraph order; back-brief confirms understanding [34] | Doctrine revision (not detailed) | Subordinates back-brief the mission and intent [34] | Doctrine standard; no study in sources | Fixed section order plus a back-brief step |
| Legislative drafting manuals [35][36] | Law | Defined terms; "may" grants, "shall" directs [35]; UK office avoids "shall" [36]; labels must not mislead [36] | Drafting offices revise manuals; US manual 2022 edition [35] | Reviewer/counsel; tooling not in sources | Long practice; no study in sources | "X means Y" definitions at a stated scope; one label, one thing |
| LegalRuleML [37] | Legal rules as data | Deontic operators: obligation, permission, prohibition; a violation is not a contradiction [37] | OASIS standard 1.0, 2021 [37] | XML schema plus rule semantics [37] | Standardised; adoption evidence not found (unverified) | Treat "violated" as a state, not an error |
| Attempto Controlled English (ACE) [38] | Knowledge representation | Grammar maps each sentence to a unique logic form; ~100k-word base lexicon plus user lexicons [38] | User lexicons override the base; unknown words flagged or guessed [38] | APE parser reports unknown word, syntax error, unresolved reference [38] | Research system with open source parser and reasoner [38] | Parser as the validator; paraphrase back what was understood |
| SBVR (OMG) [39] | Business vocabulary and rules | Terms, names, verb concepts; keywords such as "it is obligatory that"; each wording tied to one meaning [39] | OMG versions: 1.2 (2013) to 1.5 (2019) [39] | Processor accepts conforming exchange documents; logic-based gap checks [39] | Standard; adoption evidence not found (unverified) | Separate the vocabulary from the rules that use it |
| Gherkin [40][41] | Behaviour specs | ~10 fixed keywords; same step text = same step; 70+ languages [40] | Keyword translations edited in a public repo [40] | Parser; gherkin-lint rules (no duplicate names, only-one-When, allowed tags) [41] | Very wide industry use (count unverified) | Keyword set + lint rules including "allowed tags" |
| DDD ubiquitous language [42][43] | Software design | One shared language per bounded context; same word may differ across contexts [42][43] | Grows with team understanding; experts object to awkward terms [42] | Conversation and code review; no tool in sources [42] | Widely taught pattern (Fowler) [42][43] | Scope vocabulary per context; do not force one global meaning |
| SKOS [44] | Thesauri on the web | One preferred label per language per concept; alternates and hidden labels (for misspellings) [44] | Defined by each vocabulary owner [44] | Integrity conditions (e.g. at most one prefLabel per language); tools can test them [44] | W3C Recommendation [44] | Preferred, alternate and hidden labels per concept |
| Wikidata properties [45][46] | Open knowledge graph | New property only after proposal, a week of discussion, consensus [45]; property constraints per property [46] | Community consensus; property creators [45] | Constraint reports; formalising them in SHACL/SPARQL was needed [46] | ~99% of properties have a constraint [46] | Proposal + waiting period + consensus before a new term |
| Basic English (Ogden) [47] | General English | 850 words; operators, things, qualities; paraphrase replaces eliminated words [47] | Fixed by Ogden; "dictionary clichés" for removed words [47] | None (human) | Depends on standard English idiom, so not self-contained [47] | A tiny verb set plus directives can paraphrase the rest |
| Kuhn survey, PENS scheme [1] | Meta-survey of 100 CNLs | Classifies languages on Precision, Expressiveness, Naturalness, Simplicity [1] | n/a | n/a | Surveys 100 English-based CNLs, 1930 to 2014 [1] | Use PENS to say where TaskSpec sits; do not chase P5E5N5S5 |

---

## 2. Novel and machine-oriented approaches

| Item | Field | How meaning is fixed | How vocabulary grows | How conformance is checked | Evidence it works | Borrow |
|---|---|---|---|---|---|---|
| Lojban [48][49][50] | Constructed language | Machine-tested unambiguous grammar; ~1350 root words (gismu) [48][49] | Community; experimental grammars kept as separate files [50] | PEG parsers (camxes) give a unique parse [48][50] | Grammar unambiguity shown by computer; semantic ambiguity stays [48] | Separate "parses one way" from "means one thing" |
| Toki Pona [51][52] | Minimal conlang | ~120-124 words; fluid word classes [51] | Community drift; words added [52] | Parsers exist but ambiguity remains (prepositions, dropped particles) [51] | Corpus study: usage still evolves like natural language [52] | A tiny vocabulary pushes meaning into context; not enough alone |
| Ithkuil [53] | Constructed language | Dense morphology to force explicit cognitive detail [53] | Author-controlled [53] | None cited | Design goals only; an exercise, not intended as a natural language [53] | Cautionary: precision by compression hurts usability |
| Grammar-constrained decoding (Outlines, XGrammar, others) [54][55][56][57] | LLM inference | Token mask built from a grammar or regex; invalid tokens cannot be emitted [54][57] | Change the grammar and recompile [55][57] | By construction at decode time [54][56] | Schema conformance 0.09 to 1.0 (Gemma-2B) [55]; function-call syntax 62% to 100% (Llama-3.1 8B) [56] | Mask a cheap model to the TaskSpec grammar and enum words |
| Ontology-constrained decoding for coding tasks [58][59][60] | Clinical NLP | Output limited to valid entity names or ICD-10 titles via prefix tree [58][59] | Vocabulary refreshed by the ontology owner [58] | Decoding guarantees valid codes; accuracy still evaluated [58][59] | LLM4BioEL beats prior baselines [58]; SG-LLM adds a validator-repair loop [60] | Closed-vocabulary decode plus a repair loop for wrong-but-valid words |
| Kiro specs, OpenSpec [61][62][63][64] | Agent spec tooling | EARS "WHEN ... THE SYSTEM SHALL" [61]; SHALL/MUST requirement plus WHEN/THEN scenario [62][63] | Delta specs: ADDED/MODIFIED/REMOVED merged on archive [63] | `openspec validate` structural checks, `--strict` for warnings [62]; Kiro optional SMT solver check [64] | Heavy adoption (star counts are secondary claims) [64]; no outcome study (unverified) | Delta-based vocabulary/spec change with validate-on-merge |
| CNL-P (controlled prompts) [65] | Prompt engineering | Precise grammar and semantic norms for prompts; linter with parser and semantic pass [65] | Paper-defined; extensions not described | Static analysis linter; LLM converts plain text to CNL-P [65] | Experiments report higher response quality (details unverified) [65] | Lint prompts like code; let an LLM draft, a linter judge |
| eXa-LM [66] | LLM to logic solver | LLM rewrites text into a controlled language (no synonyms, single-verb sentences) then a parser makes Prolog [66] | Prompt rules; extensible later [66] | Semantic analyser and solver [66] | FOLIO 92.9% accuracy, +5.5 over strongest compared method; own ablation only +2.14 over GPT-4o CoT, p=0.44 (preprint, not peer reviewed) [66] | LLM as translator into a CNL, a deterministic tool as judge |
| Visored [67] | LLM-written maths | Accepted sentence templates defined in external spec files [67] | Edit config; add rules when gaps appear [67] | Parser plus solver; diagnostics returned to the agent [67] | 222/244 miniF2F-valid problems, same split used for development (prototype) [67] | Language defined in data files, so widening it is a config edit |
| DSPy Signatures, BAML [68][69] | Typed prompt DSLs | Named typed fields; `Literal[...]` enums; schema types [68] | Code changes to signature or schema [68][69] | Pydantic validation; BAML schema-aligned parsing [68][69] | BAML reports 91-94% on a function-calling benchmark for several models (vendor result) [69] | Enum-typed fields for status/action words |
| Agora, A2A, FIPA ACL [70][71][72] | Agent protocols | Agora: plain-text protocol documents identified by hash [70]; A2A: typed message schema [72]; FIPA ACL: fixed performatives (ask, tell) [71] | Agora: agents negotiate new protocols at runtime [70]; A2A: extension URIs [72] | Schema validation (A2A); hash match (Agora) [70][72] | Research prototype (Agora); standard (A2A); older ACL [70][71][72] | Identify a protocol/vocabulary version by hash; closed performative set |
| ubilang spec [73][74] | Glossary standard for agents | One YAML glossary per bounded context on SKOS; each concept has status, origin, rejected words with reasons [73] | A word coined by an LLM counts as confirmed only with a recorded decision [74] | `ubilang check` validator; 42 named obligations; 91-case compatibility kit [74] | Draft; used in one project (self-reported) [73] | Closest match: rule-named obligations plus LLM-coinage gate |
| Agent Lexicon [75] | Repo vocabulary for agents | Reviewed candidate terms published as an immutable snapshot [75] | Scan, review, publish snapshot [75] | Guard, lint-diff, merge-check, MCP interface; deterministic [75] | Self-described product; no study (unverified) [75] | Vocabulary check in CI and as a tool-call guard |
| Controlled-vocabulary register note [76] | LLM prompt hygiene | One JSON entry per term: stable id, label, version, definition, scope note, known mislabels [76] | SemVer bump signals meaning change [76] | Lint warns on missing definition, unresolved reference (does not block) [76] | Single blog author; no study (unverified) [76] | Version the meaning, and keep a "known wrong labels" list |
| SAIA (12 verbs) [77] | Agent scripting | 12 verbs (ASK, VERIFY, CRITIQUE, REFINE...) each returning a typed result under JSON schema [77] | "Vocabulary will evolve" (author) [77] | JSON schema at API level [77] | v0 Show HN post; no evidence yet (unverified) [77] | A small verb set with typed outputs |
| STE and LLMs: SPECIALEX, white paper, Saab study [5][78][79] | Technical writing + LLM | STE lexicon turned into LLM tests: one POS, one special definition [78] | Standard owner stays STEMG; tools not endorsed [5] | Benchmark of checking, identifying, rewriting; GPT-4o judge for some tasks [78] | Experts preferred the fine-tuned model over base 68% overall, citing STE adherence, in one case study [79]; STEMG says AI cannot replace human oversight [5] | LLMs can check/rewrite to a lexicon, but still need a deterministic gate |

---

## 3. What TaskSpec should borrow

Ranked by fit to the stated property (one meaning per word, growable, deterministic check).

1. **Closed set of obligation verbs, case-exact.**
   Separate "must", "should", "may", "can" and "must-not".
   Meaning applies only in the fixed form; lowercase stays ordinary English.
   From: RFC 2119/8174 [9][10], ISO Directives Part 2 [11], US/UK drafting [35][36], SBVR modal keywords [39].

2. **Approved-word dictionary with a "not approved, use X" list.**
   Each word has one part of speech and one meaning.
   Add an open category for house terms, as STE does for technical nouns and verbs.
   Add hidden labels so common wrong words are caught, not rejected blindly.
   From: STE [2][3], CTE [6], SKOS prefLabel/altLabel/hiddenLabel [44], MedDRA [21], Do-Not-Use lists [24][27].

3. **Fixed clause order with keywords for every statement.**
   One trigger, one subject, one response; each scenario has WHEN and THEN.
   A regex or small grammar then checks the shape.
   From: EARS [12], Gherkin [40][41], OpenSpec [62][63], INCOSE R1/R18 [15], Planguage [16].

4. **A vocabulary register with stable IDs and rule-named findings.**
   Entry: id, preferred label, definition, scope note, rejected labels with reasons, status, origin, version.
   Validator reports the rule name, document and path, so any implementation matches.
   From: ubilang [73][74], Agent Lexicon [75], SKOS [44], SNOMED id plus label [17][19], register note [76].

5. **Gated growth: propose, discuss, approve, release.**
   LLMs may propose words; only a recorded human decision confirms them.
   No local forks; file a change request instead.
   Per-context extension namespaces, as SNOMED and DDD do.
   From: ubilang [74], MedDRA [22][23], Wikidata [45], SNOMED extensions [20], STE issues [2], DDD [43].

6. **Closed-world definitions: an undefined term is an error.**
   Every domain word must resolve to a register entry.
   Definitions state their scope ("in this spec").
   From: INCOSE R4/R36 [15], UK drafting [36], ACE unknown-word errors [38], STE tool "unknown word" alerts [4].

7. **Constrained decoding for the cheap delegated models.**
   Compile the register's enums and the statement grammar into a decode mask.
   This guarantees valid form only; it cannot stop a valid but wrong word.
   From: Outlines [54], XGrammar [56], Koo automata [55], LLM4BioEL [58], DSPy Literal [68].

8. **Validator-in-the-loop repair with localised diagnostics.**
   Feed rule-named findings back to the model and retry a bounded number of times.
   From: Visored [67], SG-LLM [60], CNL-P linter [65], ClearCheck [8], OpenSpec validate [62].

9. **Readback.**
   The delegate restates the contract in the same vocabulary before it works.
   A deterministic diff against the source catches drift.
   From: ICAO readback/hearback [29], OPORD back-brief [34], ACE paraphrase [38].

10. **Blocking vs advisory rules, rolled out to new content first.**
    Mandatory rules error; optional rules warn.
    When the vocabulary changes, apply the new rule to new specs first, then to old ones.
    From: SNOMED MRCM rule strength and content type [19], register-note lint [76], STE note that checkers cannot judge meaning [4].

### Gaps and cautions

- **No evidence found** of a comprehension study for STE in this pass (unverified).
- **Evidence for the 2025-26 agent tools is thin**: most are drafts, v0 posts or vendor claims.
- **Constrained decoding does not check meaning.** A model can emit a valid but wrong word.
- **Authors bypass checkers under deadline pressure** [7]; make the check a gate, not an option.
- **Tiny vocabularies shift ambiguity into context** (Toki Pona [51][52]).

---

## Sources

1. https://direct.mit.edu/coli/article/40/1/121/1455/A-Survey-and-Classification-of-Controlled-Natural
2. https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
3. https://www.asd-ste100.org/about_STE.html
4. https://www.asd-ste100.org/STEsoftware.html
5. https://www.asd-europe.org/news-media/publications/asd-position-papers/asd-ste100-simplified-technical-english-and-artificial-intelligence-ai/
6. https://aclanthology.org/www.mt-archive.info/90/CLAW-1996-Hayes.pdf
7. http://www2.lti.cs.cmu.edu/Research/Kant/PDF/lisanews.pdf
8. https://aclanthology.org/1995.tmi-1.12.pdf
9. https://www.rfc-editor.org/info/rfc2119/
10. https://www.rfc-editor.org/info/rfc8174/
11. https://www.iso.org/sites/directives/current/part2/
12. https://alistairmavin.com/ears/
13. https://doi.org/10.1109/re.2009.9
14. https://ieeexplore.ieee.org/document/5636542
15. https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf
16. https://modernanalyst.com/Resources/Articles/tabid/115/ID/2926/Specifying-Quality-Requirements-With-Planguage.aspx
17. https://www.snomed.org/what-is-snomed-ct
18. https://docs.snomed.org/education/snomed-ct-education-editorial-guide/readme/introduction-to-the-snomed-ct-editorial-guide
19. https://docs.snomed.org/snomed-ct-specifications/snomed-ct-machine-readable-concept-model/6-considerations
20. https://www.snomed.org/members
21. https://www.meddra.org/how-to-use/basics/hierarchy
22. https://admin.meddra.org/sites/default/files/page/documents_insert/essentials_on_meddra.pdf
23. https://admin.meddra.org/sites/default/files/guidance/file/001329_termselptc_r4_26_mar2026.pdf
24. https://www.jointcommission.org/en-us/knowledge-library/support-center/standards-interpretation/do-not-use-list-of-abbreviations
25. https://pubmed.ncbi.nlm.nih.gov/25098946/
26. https://ncbi.nlm.nih.gov/books/NBK133373/
27. https://www.ismp.org/system/files/resources/2024-04/ISMP_ErrorProneAbbreviation_List.pdf
28. https://www.caa.co.uk/publication/download/15972
29. https://www.icao.int/sites/default/files/APAC/Meetings/2025/2025%20ATMSG13/04-Information%20Papers/IP06%20Importance%20of%20ATC%20Readback%20and%20Hearback%20%20.pdf
30. https://www.ncaa.com.na/safetyinfo.php?dir=Safety+Workshop%2F29+September+2022&download=4+-+NCAA-PEL-Radiotelephony.pdf (secondary: regulator workshop slides)
31. https://wwwcdn.imo.org/localresources/en/OurWork/Safety/Documents/A.918(22).pdf
32. https://www.imo.org/en/ourwork/safety/pages/standardmarinecommunicationphrases.aspx
33. https://www.alssa.mil/mttps/brevity/
34. https://www.moore.army.mil/Infantry/DoctrineSupplement/ATP3-21.8/appendix_a/StepsofTroopLeadingProcedures/Step7/index.html
35. https://legcounsel.house.gov/sites/evo-subsites/legcounsel-evo.house.gov/files/documents/ManualDraftStyle_2022.pdf
36. https://www.gov.uk/government/publications/drafting-bills-for-parliament/2024-03-19-drafting-guidance
37. https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html
38. https://attempto.ifi.uzh.ch/site/pubs/papers/reasoningweb2008_fuchs.pdf
39. https://www.omg.org/spec/SBVR/1.5/PDF
40. https://cucumber.io/docs/gherkin/reference/
41. https://github.com/gherkin-lint/gherkin-lint
42. https://www.martinfowler.com/bliki/UbiquitousLanguage.html
43. https://martinfowler.com/bliki/BoundedContext.html
44. https://www.w3.org/TR/skos-reference/
45. https://www.wikidata.org/wiki/Wikidata:Property_creation
46. https://journals.sagepub.com/doi/10.3233/SW-243611
47. http://www.jbe-platform.com/content/journals/10.1075/lplp.39.2.05mce?crawler=true&mimetype=application%2Fpdf
48. https://www.lojban.org/publications/level0/lojbanLevel0.pdf
49. https://lojban.org/publications/cll/cll_v1.1_book.pdf
50. https://github.com/lojban/ilmentufa/
51. https://arxiv.org/html/1712.09359v3
52. https://arxiv.org/html/2508.10246
53. https://archive.org/stream/agrammaroftheithkuillanguage/A%20Grammar%20of%20the%20Ithkuil%20Language_djvu.txt
54. https://arxiv.org/abs/2307.09702
55. https://arxiv.org/html/2407.08103v3
56. https://proceedings.mlsys.org/paper_files/paper/2025/file/5c20ca4b0b20b0bd2f1d839dc605e70f-Paper-Conference.pdf
57. https://arxiv.org/html/2502.05111v1
58. https://aclanthology.org/2025.findings-emnlp.1292.pdf
59. https://arxiv.org/html/2503.20508v2
60. https://arxiv.org/abs/2601.05847
61. https://kiro.dev/docs/specs/feature-specs/
62. https://openspec.dev/docs/schemas/spec-driven
63. https://github.com/fission-ai/openspec/blob/main/docs/concepts.md
64. https://qtrl.ai/blog/spec-kit-vs-kiro-vs-openspec (secondary comparison)
65. https://arxiv.org/html/2508.06942v1
66. https://doi.org/10.20944/preprints202512.1848.v2
67. https://arxiv.org/html/2606.17581v1
68. https://dspy.ai/current/diving-deeper/signatures-in-depth/
69. https://boundaryml.com/blog/schema-aligned-parsing
70. https://arxiv.org/abs/2410.11905
71. https://arxiv.org/abs/2606.19135
72. https://a2a-protocol.org/latest/specification/
73. https://codeberg.org/tobiasbrennecke/ubiquitouslanguage-spec
74. https://www.ubiquitouslanguage.org/reference/obligations/
75. https://skeinrank.github.io/docs/agent-lexicon/
76. https://memo-init.github.io/blog/2026-07-controlled-vocabulary-for-llms/
77. https://news.ycombinator.com/item?id=47168745
78. https://aclanthology.org/2024.findings-emnlp.52.pdf
79. https://hdl.handle.net/2077/87918
