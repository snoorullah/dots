# DPSE conversation — synthesis (private; derived from extract-A..H)

Read: Claude (turns 3, 4, 10, 15, 19, 26, 27 first-hand) + 8 Sonnet readers (all 27 turns in full).
Spot-checked: turn-15 audit counts paragraphs only (tables skipped); 97.6% = 18%→35.56% relative.

## 1. What it is
Six-volume spec series, ~9 of Vol I's 15 chapters drafted, Vols II–VI unwritten.
- Vol I  PUFE/PRT: understand + represent a problem before solving it (the genuinely new part)
- Vol II solution discovery (TRIZ, C-K, morphological, MAP-Elites, Pareto, VOI) — method names only
- Vol III deterministic execution & evaluation  — what TaskSpec + experiments/ already build
- Vol IV agentic factory (skills→engine checks, trust ladder) — work-intelligence map (ticket 28)
- Vol V enterprise factory (ERP, IdP, BI, integration plane) — work-intelligence map; company content
- Vol VI conformance & governance — TaskSpec validator/gates

## 2. Strongest ideas (agreed across readers)
1. The request is not the problem: need, outcome, symptom, diagnosis, intervention are separate objects.
   A proposed solution is never inherited as a constraint (turn 3).
2. Meaning ≠ truth ≠ provenance ≠ time ≠ authority: five independent dimensions (Ch 4).
3. Propositions immutable; assertion/assumption/hypothesis/conclusion are ROLES on them (turns 7–9).
4. Revisions append-only; failure of an assumption propagates "reassess dependents", never delete (Ch 3, 6).
5. LLM proposes, deterministic layer registers; LLM never verifies or authorizes (Ch 1, 5).
6. Verification ≠ validation ≠ acceptance; implementation done ≠ outcome achieved (Ch 9).
7. Gaps drive inquiry, ranked by decision impact; ask the fewest high-value questions (turn 3).
8. Readiness is a list of conditions relative to the next operation, never one score (Ch 3, turn 7).

## 3. Systemic weaknesses (all 8 readers, independently)
1. "Deterministic" has no mechanism; retreats every time to "reproducible control record".
   The sufficiency/readiness gates have no checker. Hard checks ("material", independence,
   semantic loss) are undefined.
2. Taxonomy bloat & drift: 42–50 entity types, 6+ unmapped status vocabularies, requirement ids
   collide (PRT-REQ-001 ×3), chapter plan silently changed 18→15, lifecycles without transitions.
3. No oracles: ~100 requirements and 58 "tests" with no inputs or expected outputs; the five-domain
   ontology test was proposed, never run; worked examples are all software/ops.
4. No minimal slice; scope grows every turn.
5. Conflicts with settled TaskSpec decisions: multiplies ordinals (ticket 17), SHOULD/MAY (ticket 29),
   prices in currency (ticket 08).

> DPSE has the upstream theory TaskSpec lacks; TaskSpec has the mechanism DPSE lacks.
> They meet at the unwritten Ch 15 (PUFE→handoff) = TaskSpec ticket 11 (authoring from intent).

## 4. Harvest into TaskSpec (concrete)
| # | Idea | TaskSpec target |
|---|---|---|
| H1 | outcome must be an observable condition, not an intervention | validator lint, tickets 02/13 |
| H2 | verification / validation / acceptance as separate statuses | fog "Task state and history"; Gate |
| H3 | immutable revisions + invalidation propagation (`invalidates`/`derived-from`) | ticket 08 edge amendment (with `member-of`) |
| H4 | mandatory/obligation flag separate from tier; appetite-drop must not apply | ticket 09 |
| H5 | register change classes: additive/refinement/deprecation/semantic/breaking | ticket 07 amendment |
| H6 | typed Assumption/Unknown records | research-14 "inline self-doubt" gap; ticket 11 |
| H7 | deterministic/hybrid/probabilistic operation table | tickets 03, 13 (which checks are pure) |
| H8 | gap register: blocking/material/optional | `human_needs`, ticket 11 |
Supports (no change): Run stop reasons (state ≠ outcome); author-writes-gate rule; tier output; max-not-sum.

## 5. Research worth doing
| R | Question | Why |
|---|---|---|
| R1 | Prior art: ATMS/JTMS (de Kleer), IBIS/QOC/DRL, KAOS/i* obstacle analysis, Jackson problem frames, PROV-O, bitemporal (Snodgrass), GRADE, Toulmin | ~half of PRT looks reinvented; adopt standards, shrink the ontology |
| R2 | Can an LLM decompose NL into typed units reproducibly? (N runs × M real requests, Krippendorff α) | the crux: PUFE step 1 is the unmechanised core |
| R3 | Did any of research 14's 7 failed Runs fail from wrong-problem framing? | tells whether PUFE earns its cost |
| R4 | Smallest type set covering the bench + failed specs | the minimal slice |
| R5 | Verify external claims (Attractor/CXDB E1–E18, TravelPlanner, judge flip rate) | several rest on one source |

## 6. How to complete it
Don't keep writing prose chapters. Apply TaskSpec's own rule to DPSE:
every normative statement compiles to schema + checker + fixture, or is demoted to rationale.
- New wayfinder map "Problem formulation (PUFE)"; destination = minimal Problem Dossier →
  parent-level TaskSpec handoff, experiment-gated via experiments/PLAN.md.
- First tickets: R2 (decomposition agreement), R3 (failure attribution), handoff contract (Ch 15).
- Vols III/VI are absorbed by TaskSpec; IV/V go to the work-intelligence map; II waits on Vol I.
- The turn-27 "Master Specification Register" = wayfinder map + ticket-07 register: already built.

## 7. Privacy
Turn 12 / Vol V carry company specifics. Everything DPSE-derived stays in .scratch/ unless
rewritten in own words and anonymised. PRT theory is generic and can be.
