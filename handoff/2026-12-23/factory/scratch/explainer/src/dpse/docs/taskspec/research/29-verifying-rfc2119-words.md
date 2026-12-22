# Can SHOULD, MAY and the rest of RFC 2119 be verified? Prior art for TaskSpec

Research note for ticket 29. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-21. Companion to research 20 [20-controlled-languages.md], which it does not repeat.

Evidence grades, used on every sourced claim:

- **[o]** the source was opened and read in full or in the relevant part.
- **[s]** seen only in a search-result summary; the source itself was not opened. Re-check before citing onward.
- **(bg)** background knowledge, no source consulted. Treat as unverified.

---

## TL;DR

1. **Every non-MUST word collapses into one of three things**: a MUST in disguise, a record that a human weighed a deviation, or a judgement call nobody can check reliably.
2. **No discipline gates on SHOULD.** ISO, W3C, IETF test suites, aviation and clinical practice all keep it out of the pass/fail verdict [o][s].
3. **The only mechanical SHOULD is "default plus a deviation record with a named approver".** That needs a human approver; a Run approving its own deviation is a waiver, not a check.
4. **MAY has no failing state.** It is checkable only as a conditional MUST ("WHERE the feature is present, X MUST ..."). Drop the word; keep the conditional.
5. **Recommendation: all five words stay out.** The validator names the replacement instead.

---

## 1. What RFC 2119 says each word means

Opened source [1].

| Word | Definition (RFC 2119) | What a checker would have to test |
|---|---|---|
| SHOULD, RECOMMENDED | "there may exist valid reasons in particular circumstances to ignore a particular item, but the full implications must be understood and carefully weighed" | Whether the reasons were valid and the weighing was careful. Both are judgements. |
| SHOULD NOT, NOT RECOMMENDED | the behaviour may be "acceptable or even useful" in some circumstances, "but the full implications should be understood and the case carefully weighed" | The same, inverted. |
| MAY, OPTIONAL | "truly optional"; one vendor may include the item and another omit it | Nothing. Both outcomes conform. |

Two more facts from the same source [1]:

- Section 5 says an implementation without an option "MUST be prepared to interoperate" with one that has it. So the only testable part of an option is how it behaves **if present**, and how the rest behaves **if absent**. Both are MUST clauses.
- Section 6 says the keywords "MUST only be used where it is actually required for interoperation or to limit behavior which has potential for causing harm". The standard itself tells authors to use them sparingly.

RFC 8174 [2][s] adds only that the keywords carry meaning in UPPERCASE; lowercase is ordinary English. TaskSpec already makes the case question moot, because its controlled slots ban lowercase `should` and `may` as unapproved words (ticket 07).

---

## 2. How other disciplines check them

### 2.1 IETF and W3C conformance practice

| Practice | Finding | Grade |
|---|---|---|
| IETF tooling | Tools check that the BCP 14 boilerplate is present (idnits) [3] and tag keywords in markup [4]. No tool found that extracts SHOULD assertions into tests or evaluates compliance. | [s] |
| W3C QA Framework [13] | Splits **requirements** (needed to claim conformance) from **good practices** (advisory). Test assertions were derived from each MUST requirement. | [s] |
| W3C test-suite debate on SHOULD [14] | Proposal: test SHOULD/MAY too, but tag the tests and keep them out of the compliance score. Counter-position: anything important enough to test should be a MUST. The CSS test format carries `should` and `may` flags, where `may` marks preferred-but-optional behaviour. The thread did not settle. | [s] |
| W3C "at risk" [15] | A group may name specific features "at risk" at the call for implementations and drop them later without returning to an earlier stage; dropping any other feature does. Reviewers may object formally. Current-Process wording not checked. | [s] |
| Conformance classes | A product claims a named class, so an optional feature lives in a class or module of its own instead of in a SHOULD. QA Framework drafts defined degrees A, AA, AAA, later dropped. | [s] |

What this gives TaskSpec:

- **A SHOULD test is run but does not count.** Test suites that include SHOULD keep it as non-gating metadata. That is an advisory channel, not an obligation.
- **"At risk" is the closest thing to a deviation budget, and it is pre-declared.** The author names the weak clauses before the work starts; a clause that no implementation passes is deleted, not waived afterward. TaskSpec's equivalent is to delete a clause the Run cannot be held to, at authoring time.
- **Optional features get a class, not a keyword.** The nearest TaskSpec form is a conditional clause.

### 2.2 ISO/IEC Directives Part 2

- [16] A requirement is defined as criteria that are objectively verifiable and allow no deviation if conformity is claimed; a recommendation is a suggested choice that does not make other options mandatory [s].
- Documents without "shall" are not intended for conformity assessment [s].
- "May" is permission given by the document; "can" is a user's ability or a possibility. "May not" must not stand in for "shall not" [s, from a 2004 annex and secondary pages; the 2021 clause 7 tables were not opened].
- The ninth edition limits provisions to the defined verbal forms [s].

Auditors: ISO's own definitions put `should` outside conformity assessment. How individual certification auditors record a `should` finding was not sourced (bg: observations or opportunities for improvement, not nonconformities; unverified).

### 2.3 Requirements-engineering tooling

| Source | Finding | Grade |
|---|---|---|
| INCOSE guide v4 (42 rules) [17] | R7 bans vague terms; R8 bans escape clauses ("where possible", "as appropriate", "if necessary"). Rule numbers differ between editions. | [s] |
| Possibility words | A widely copied pitfalls list names "may", "might", "should", "ought", "could" as terms to avoid, because they express possibility, not obligation. Not the INCOSE text itself. | [s] |
| NASA systems engineering handbook [18] | "shall" marks a requirement, "will" a fact, "should" a goal; asks whether a means exists to measure compliance. | [s] |
| DOORS-style attributes | An enumerated verification-method attribute (analysis, inspection, demonstration, test) per requirement. | [s] |
| Reqtify, ISO 29148 | No shall/should/may checker or rule text found. | [s] |
| EARS (via research 20 [12]) | Has an optional-feature pattern (`Where <feature>, ...`) and an unwanted-behaviour pattern (`If <trigger>, then ...`). Both take a hard verb. | research 20 |

What this gives TaskSpec: requirement-quality practice treats `should` as an **escape clause** (INCOSE R8's class of defect), not as a lighter obligation. The one mechanical lever those tools give is a verification-method attribute, and a `should` clause is the one that cannot be given a method with a pass/fail verdict.

### 2.4 Regulated procedures where "should" steps are audited

| Domain | How "should" is handled | Grade |
|---|---|---|
| Aviation (EASA) [19] | Acceptable Means of Compliance are non-binding: following one gives presumed compliance; choosing another route puts the burden of proof on the applicant, who must show the rule itself is met. | [s] |
| Clinical trials [20] | A protocol deviation is any departure from the protocol. FDA's 2024 draft separates **important** deviations (those that could affect critical-to-quality factors, such as wrong dose or broken randomisation) from the rest; classification is a sponsor judgement given study context. | [s] |
| GMP [21] | "If a deviation occurs, it should be approved in writing by a competent person" and its impact assessed by quality risk management (EU GMP chapter 5, via a secondary source). | [s] |
| GxP and FDA guidance wording | That "should" in guidance means recommended, not required (bg; the search did not confirm it). | (bg) |

The pattern is the same in all three: a "should" is a **default path plus a deviation record** with a named human approver and a risk assessment. The audit checks that the record exists and is approved. It does not re-derive whether the reasoning was good. Even so, clinical practice reserves a distinct class (important deviation) for the cases that matter, which is a MUST under another name.

### 2.5 Agent-era handling of soft constraints

| Source | Finding | Grade |
|---|---|---|
| LLM-as-judge baseline [5] | A strong judge reached over 80% agreement with human preferences, about the human-human level. Documented biases: position, verbosity, self-enhancement, limited reasoning. This is pairwise preference, not a pass/fail on a clause. | [o abstract] |
| Judge-Bench [6] | Agreement on instruction-following varied by task; average Cohen's kappa roughly 0.10 to 0.28 in its table. | [s] |
| Coding-agent boundary study [7] | Judge-human kappa on instruction following: 0.37, -0.12 and -0.03 for three judges; authors blame class imbalance in part. | [s] |
| Rubric reward study [8] | Judges matched the human majority 50% to 75% of the time, kappa 0.08 to 0.44; judges stricter than humans on partial fulfilment. | [s] |
| Healthcare scoping review [9] | Judge-expert agreement 0.66 to 0.96, median 0.83 across 13 studies; one dataset showed 0.80 raw agreement but kappa 0.59. Multi-dimension rubrics less reliable. | [s] |
| Rating Roulette [10] | Same judge, same prompt, repeated runs: ratings agree poorly with themselves; forcing determinism lowered agreement with humans. | [s] |
| Rubric reward hacking [11] | Weak verifiers give proxy gains that do not transfer; exploitation concentrates in partial satisfaction of compound criteria; stronger verification does not help if the rubric leaves failure modes unstated. | [s] |
| Rule-based alternative [12] | A rule-based evaluator reported 97% raw agreement with expert annotators. Raw agreement, not kappa. | [s] |

What this gives TaskSpec:

- Raw agreement and kappa differ a lot; a headline of 80% can hide a kappa near 0.6 or far lower when one class dominates [9].
- Kappa on **instruction-following criteria** is mostly between 0 and 0.45 in the numbers above. As a convention (bg, Landis and Koch) 0.6 is the floor for "substantial". None of the soft-criteria figures reach it.
- A gate that flips between runs of the same judge [10] fails the Run for a reason the author cannot reproduce. That is a false positive paid for on the expensive tier.
- Partial-credit scoring is an optimisation tool for training, and it is itself exploitable [11]. A Run has no use for a fractional pass.

---

## 3. Per-word analysis

### SHOULD and RECOMMENDED

Possible checks:

1. **Rewrite as conditional MUST.** `X MUST hold unless <registered condition>`, where the condition is itself observable (an EARS `If ... then` shape). Fully mechanical. This is a MUST, so no new word is needed.
2. **Default plus deviation record.** The gate for X runs. If red, the Run may still pass when it carries a deviation entry with a reason code from a closed list. False-positive cost: none (it never fails more than a MUST). False-negative cost: unbounded, because the executor writes the entry itself. The regulated domains avoid this with a human approver (section 2.4); a Run has none mid-flight. It is the same failure as an executor writing its own gate.
3. **Judge scoring.** Rejected on the kappa and self-consistency numbers in section 2.5.

### SHOULD NOT and NOT RECOMMENDED

Same three options. A deterministic probe (changed-file count, a forbidden-path glob, diff size) exists for many of them, and each is already a `MUST NOT` with a threshold. A SHOULD NOT probe that is advisory only informs the reviewer; it never changes the verdict.

### MAY and OPTIONAL

Per RFC 2119 the item is "truly optional" [1]: nothing a Run does can violate it. The only checkable content is behaviour **conditional on use**:

- `WHERE the Run adds <thing>, <thing> MUST <observable>` (EARS optional-feature pattern, research 20 [12]).
- That clause is a MUST with a trigger. The permission itself needs no check.

---

## 4. Do we need a permission word at all?

**No.** Under default-deny, permission is data, not a verb.

1. **What is forbidden by default has to be machine-defined.** Define it as: any changed path not named as an Asset or matched by an allowance glob. A diff against that list is a cheap deterministic gate, and it is already what "unstated is forbidden" means in practice.
2. **Permissions that exist are of two kinds, and both are typed slots.**
   - A named Asset: permission to create or change that exact thing.
   - An allowance entry (a path glob in a typed scope field): permission to touch a class of files, such as test helpers or a lockfile. Authored by a human, validated by the register, checked by the same diff gate.
3. **A MAY in a controlled slot adds risk and no check.**
   - It cannot fail, so it cannot be gated.
   - Possibility words are a standing ambiguity flag in requirement-quality guidance (section 2.3).
   - To a cheap executor it reads as an invitation, which widens scope and cost.
4. **Where something genuinely is optional, write the conditional MUST** (section 3).
5. **The ISO distinction survives anyway.** ISO keeps "may" for permission and "can" for possibility (section 2.2); TaskSpec drops both and the register records them as not approved.

> Permission is carried by the Asset list and the allowance field. A verb adds nothing a diff gate does not already enforce.

---

## 5. Verdicts

| Word | Mechanical check, with false-positive cost | Verdict |
|---|---|---|
| SHOULD | None that gates. Conditional-MUST rewrite: no extra false positives, but it is a MUST. Deviation record: no false positives, unbounded false negatives (self-waiver). Judge: kappa 0.1 to 0.45 and run-to-run drift [6][7][8][10]. | **Drop.** Validator: `not approved, use MUST with an unless-clause, or delete the clause`. |
| SHOULD NOT | Deterministic probes exist (path glob, diff size) and are `MUST NOT` with a threshold. Otherwise as SHOULD. | **Drop.** Validator: `not approved, use MUST NOT with a stated limit`. |
| RECOMMENDED | Alias of SHOULD in RFC 2119 [1]. | **Drop.** Same replacement as SHOULD. |
| MAY | No failing state, so nothing to check. Conditional behaviour checks as a `WHERE` clause with MUST. False-positive cost: none. | **Drop.** Validator: `not approved, name the Asset or allowance, or write WHERE <feature>, <x> MUST <y>`. |
| OPTIONAL | Alias of MAY [1]. | **Drop.** Same replacement as MAY. |

### Optional extra, not recommended now

A **non-gating observation** channel: a deterministic probe whose result is written to the Run record and never read by the verdict. It is the W3C `should`-flag idea (run it, do not count it) (section 2.1). It is not an obligation word and needs no vocabulary entry. Build it only if reviewers ask for the signal. Judge-based observations would need a labelled set of the project's own specs and a measured kappa first; none is proposed.

---

## 6. If any non-MUST word survived: its effect on the stop reason

The recommendation is that none does, so this is the specified behaviour of the optional observation channel and of a rejected spec.

| Stop reason | Effect of a non-MUST clause |
|---|---|
| `passed` | Unchanged. An unmet advisory observation is recorded beside the verdict, never in it. |
| `gate_failed` | Only a MUST or MUST NOT gate reaches it. A SHOULD that must block is, by definition, a MUST. |
| `cost_cap`, `time_cap`, `length_stop` | None. Observation probes run after the gate and share the Run's caps; a probe that would breach a cap is skipped and recorded as skipped. |
| `no_change` | None. |
| `refused` | None at runtime. A spec containing SHOULD or MAY never reaches a Run, because validation rejects it first. Validation failure is not a stop reason. |
| `infra_error` | None from an observation probe. A probe that crashes is recorded as `probe_error` in the observation list. If it set `infra_error`, an advisory would become gating by the back door. |

The set stays closed at eight. A spec author who wants a SHOULD gets either a MUST (and `gate_failed` when it is red) or a deleted clause.

---

## Gaps and cautions

- **Most agent-era numbers are search summaries [s]**, and several cite 2026 preprints. Open each before it is quoted elsewhere.
- **W3C "at risk" text** is from older Process versions; the 2023 Process wording and the typical two-implementation exit rule were not checked.
- **No source found for how certification auditors record `should`** findings (ISO management-system practice), nor for FAA advisory-circular wording.
- **No IETF tool found** that turns SHOULD clauses into tests. That absence is a search result, not proof.
- **No kappa threshold for gating** is standard; 0.6 is a general convention (bg).

---

## Sources

1. https://www.rfc-editor.org/rfc/rfc2119.txt [o]
2. https://www.rfc-editor.org/info/rfc8174 [s]
3. https://github.com/ietf-tools/idnits [s]
4. https://draftforge.ietf.org/tools/surround-bcp14-keywords [s]
5. https://arxiv.org/abs/2306.05685 [o abstract via search]
6. https://arxiv.org/html/2406.18403v2 [s]
7. https://arxiv.org/pdf/2610.18206 [s]
8. https://arxiv.org/pdf/2512.23707 [s]
9. https://arxiv.org/pdf/2605.25273 [s]
10. https://arxiv.org/html/2510.27106 [s]
11. https://arxiv.org/pdf/2605.12474 [s]
12. https://arxiv.org/pdf/2511.17561v1 [s]
13. https://www.w3.org/TR/2005/REC-qaframe-spec-20050817 (W3C QA Framework) [s]
14. https://lists.w3.org/Archives/Public/public-test-infra/2013JulSep/0244.html (testing SHOULD thread) [s]
15. https://www.w3.org/html/wg/wiki/CR (CR and "at risk") [s]
16. https://iso.org/sites/directives/current/part2/index.xhtml (ISO/IEC Directives Part 2) [s]
17. https://www.incose.org/docs/default-source/working-groups/requirements-wg/gtwr/incose_rwg_gtwr_v4_040423_final_drafts.pdf (INCOSE guide v4) [s]
18. https://www.nasa.gov/seh/appendix-c-how-to-write-a-good-requirement [s]
19. https://www.easa.europa.eu/en/node/15702 (AMC and AltMoC) [s]
20. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/protocol-deviations-clinical-investigations-drugs-biological-products-and-devices [s]
21. https://mhrainspectorate.blog.gov.uk/2016/06/17/handling-of-unexpected-deviations (GMP deviations) [s]
