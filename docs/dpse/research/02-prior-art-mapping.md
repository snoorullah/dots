# 02 Prior-art mapping for the problem-representation constructs

Ticket: [02](../issues/02-prior-art-mapping.md) · Date: 2026-12-22 · Status: resolved

## TL;DR

- Most of the source's representation theory (PRT) restates 40 to 50 years of existing work.
- **Adopt** four things wholesale: the PROV-O vocabulary, the SQL:2011 two-time model, Dung-style attack relations, and GRADE's rating shape.
- **Adapt** the ATMS/JTMS justification idea, IBIS, KAOS and Toulmin into a small core.
- **Reject** QOC, DRL, i*, problem frames and Cynefin as spec bases. Borrow single ideas from the first four; Cynefin earns nothing.
- Estimated shrink: about 48 source entity types to about 13 core types. Roughly 70 percent disappear into roles, attributes, relations and imported vocabularies.
- No prior art covers: a deterministic readiness verdict, decision-impact ranking of gaps as a checkable rule, or reproducible decomposition of natural-language requests into typed units.

How sources were checked: bibliographic details and URLs were confirmed by web search or HTTP checks on 2026-12-22. Where only an abstract or index entry was seen, the note says so. Nothing here is quoted from the private source material; the PRT constructs are restated in our own words.

---

## 1. Construct to prior art to verdict

| PRT construct (restated) | Best prior art | Verdict |
|---|---|---|
| Proposition with a role (assertion, assumption, hypothesis, conclusion) | ATMS node with assumption flag (de Kleer); Toulmin datum/claim/warrant; AIF information node | **Adapt**: one `Proposition` type, role as a derived or declared attribute |
| Five independent dimensions: meaning, truth status, provenance, time, authority | PROV-O (provenance, agent, attribution); SQL:2011 periods (time); GRADE (rating); no single source for the set | **Adopt each piece, adapt the bundle**: keep them as separate attribute groups |
| Justification with AND/OR support sets | JTMS justifications (Doyle); ATMS environments and labels (de Kleer) | **Adapt**: keep the data shape (premises, conclusion, optional out-list), drop the engine |
| Dependency-directed invalidation | JTMS/ATMS retraction and nogoods | **Adopt the principle**, implement as a plain graph walk, no label algebra |
| Immutable revisions, branching, merge | PROV `wasRevisionOf`, `wasDerivedFrom`; version-control practice | **Adopt** PROV revision and derivation edges; merge stays a human decision record |
| Bitemporal: valid time vs recorded time | Snodgrass; SQL:2011 application-time and system-versioned periods | **Adopt** verbatim in concept; two period pairs on every revisable record |
| Evidence quality as a vector | GRADE domains (risk of bias, inconsistency, indirectness, imprecision, publication bias, plus upgrade factors) | **Adapt**: GRADE is a domain-specific vector for clinical evidence; keep the shape (named domains, downgrade or upgrade, one overall level kept separate from the vector), define our own domains |
| Gaps, then questions, then investigations | IBIS issue as question; Dung-style open attacks; value-of-information from decision theory | **Adapt** IBIS question; ranking has no prior art as a checkable rule (see section 4) |
| Competing formulations kept alive | IBIS positions on an issue; ATMS multiple contexts; argumentation extensions | **Adapt**: formulations are alternative positions on a root question |
| Conflicts between evidence or claims | Dung attack relation; AIF conflict node | **Adopt** a single `attacks` edge; conflict classes become edge attributes |
| Boundary (what is in or out of the problem) | Jackson problem frames (domain, machine, requirement); KAOS environment and agents | **Adapt**: a Boundary is a record that names in-scope, out-of-scope and assumed-external items |
| Stakeholder and authority | PROV Agent and Delegation; i* actors and dependencies | **Adopt** PROV Agent; **borrow** i* dependency edge only |
| Objective, requirement, constraint, success criterion | KAOS goal refinement with goals, requirements, expectations, domain properties; obstacles | **Adapt**: KAOS goal tree with kind attribute; adopt obstacle as the name for "what could stop this goal" |
| Verification vs validation vs acceptance | Systems-engineering usage; KAOS separates satisfaction from adequacy of goals | **Adapt**: three statuses on a goal or requirement; no prior art gives a work-agnostic checker |
| Outcome is not an intervention | Jackson: requirements are in the problem world, the machine is the solution; KAOS goal vs operation | **Adopt** as a lint rule, already supported by prior art |
| Rationale for a decision | IBIS decision, QOC criteria, DRL goals and alternatives | **Adapt** IBIS plus an explicit criteria list; reject the QOC and DRL notations |

---

## 2. Notes per prior art

### 2.1 JTMS (Doyle) and ATMS (de Kleer)

- **Gives:** a bookkeeping layer that records why each belief is held, so that retracting a premise withdraws only what depended on it. The JTMS keeps one consistent context; the ATMS keeps many at once, labelling each node with the minimal sets of assumptions that support it.
- **Lacks:** no notion of provenance, authority, evidence quality or time. Nodes are opaque symbols. The label computation can grow exponentially, and the engines are not a data format anyone exchanges.
- **Maturity:** mid-1970s to late-1980s. Textbook material, few maintained implementations. Doyle 1979 is the origin of the term.
- **Tooling:** academic Lisp code; no standard serialisation.
- **Domain-agnostic:** yes, wholly. It only sees nodes and justifications.
- **Verdict: adapt.** Take the justification record (supporting premises as AND, alternative justifications as OR, a conclusion) and the rule that invalidation walks the graph. Do not take the engine or labels. A plain reverse-dependency walk, run by a checker, gives the "reassess dependents" behaviour the source wants.
- Sources:
  - Doyle, "A truth maintenance system", Artificial Intelligence 12(3), 1979, doi:10.1016/0004-3702(79)90008-0. Citation seen via search listings; full text was not opened.
  - de Kleer, "An assumption-based TMS", Artificial Intelligence 28(2), 127 to 162, 1986. Author copy: https://www.dekleer.org/Publications/An%20Assumption-Based%20TMS.pdf . The doi 10.1016/0004-3702(86)90080-9 was inferred from sibling papers and not confirmed.

### 2.2 IBIS and gIBIS

- **Gives:** a three-type argument grammar: Issue (question), Position (candidate answer), Argument (supports or objects to a position). A decision picks a position. Simple enough for people to use unaided.
- **Lacks:** no truth status, no time, no evidence quality, no goals or constraints, no dependency propagation. A position is free text.
- **Maturity:** Kunz and Rittel 1970; Conklin and Begeman built the gIBIS hypertext tool in 1988. Revived as Compendium and dialogue-mapping practice. Stable and widely understood.
- **Tooling:** Compendium (open source, now unmaintained), several maps and issue trackers imitate the grammar.
- **Domain-agnostic:** yes. Born in planning and policy, used in software design.
- **Verdict: adapt.** This is the best fit for "gap, then question, then candidate answers, then decision". Keep Question, Option, Argument as relation, Decision.
- Sources: Conklin and Begeman, "gIBIS: a hypertext tool for exploratory policy discussion", ACM TOIS 6(4), 1988 (citation from memory; not re-opened). Overview of rationale systems: https://en.wikipedia.org/wiki/Design_rationale (secondary; used only to locate the lineage).

### 2.3 QOC (Questions, Options, Criteria)

- **Gives:** options are assessed against an explicit criteria list, giving a matrix of option versus criterion. Criteria are reusable across questions.
- **Lacks:** same gaps as IBIS; assessments are qualitative marks.
- **Maturity:** MacLean, Young, Bellotti and Moran, Human-Computer Interaction 6, 1991. Narrow uptake outside HCI. I could not open the primary paper in this session; only the lineage was confirmed through a secondary page.
- **Tooling:** essentially none.
- **Domain-agnostic:** mostly; HCI-flavoured examples.
- **Verdict: reject as a notation, borrow one idea:** a Decision record lists the criteria it used. IBIS plus a criteria list covers it.

### 2.4 DRL (Decision Representation Language)

- **Gives:** a richer rationale language than IBIS: goals, alternatives, claims, plus relations such as "is a subgoal of" and "presents evidence for". Lee and Lai evaluate it against IBIS and QOC and argue it is the most expressive of the three.
- **Lacks:** same absence of time, provenance and evidence grading; many relation types.
- **Maturity:** Lee 1990 (thesis), Lee and Lai 1991. Research prototype (SIBYL). No living ecosystem.
- **Tooling:** none maintained.
- **Domain-agnostic:** yes, in intent.
- **Verdict: reject.** Its extra relation types are the kind of bloat we want to avoid. Its one useful point, that goals and claims are first-class, is covered by KAOS and Toulmin.
- Sources: Lee and Lai, "What's in design rationale?", Human-Computer Interaction 6(3-4), 1991, doi:10.1080/07370024.1991.9667169; record at https://repository.upenn.edu/handle/20.500.14332/34578 (abstract-level only).

### 2.5 KAOS and obstacle analysis

- **Gives:** goal models with AND/OR refinement down to requirements assigned to agents; domain properties and assumptions kept apart from goals; **obstacles** as conditions whose truth would break a goal, with resolution tactics; a formal temporal-logic layer for checking.
- **Lacks:** assumes a system-to-be, so the vocabulary leans software. Nothing on evidence quality, provenance, competing problem framings or time-varying validity.
- **Maturity:** Dardenne, van Lamsweerde and Fickas 1993; van Lamsweerde and Letier 2000 (obstacles); van Lamsweerde's textbook 2009. Substantial case-study record, commercial tool Objectiver.
- **Tooling:** Objectiver (commercial); formal analysers are research code.
- **Domain-agnostic:** structure yes, wording no. The refinement and obstacle ideas transfer to any work with goals.
- **Verdict: adapt.** Use the goal tree, AND/OR refinement, domain-property-vs-goal distinction and the word "obstacle". Reject the formal-logic layer for now.
- Sources: van Lamsweerde and Letier, "Handling obstacles in goal-oriented requirements engineering", IEEE TSE 26(10), 978 to 1005, 2000, doi:10.1109/32.879820; preprint https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf (only the opening was read). Retrospective: https://discovery.ucl.ac.uk/10204032/1/Obstacle-analysis-retrospective.pdf (not read).

### 2.6 i* (i-star)

- **Gives:** actors with intentional dependencies: one actor depends on another for a goal, task, resource or softgoal. Good at surfacing who relies on whom.
- **Lacks:** no truth status, evidence, time or revision. Diagrams do not scale. Softgoals are qualitative.
- **Maturity:** Yu 1995 and 1997; a community around the iStar 2.0 language. Moderate.
- **Tooling:** goal-model editors (for example piStar), research grade.
- **Domain-agnostic:** yes for organisational settings.
- **Verdict: reject as a base.** Borrow the idea that a dependency between actors is a typed edge. Stakeholder and authority are better served by PROV Agent.
- Source: project page http://www.cs.toronto.edu/km/istar/ (HTTP 200 confirmed; contents not read in depth).

### 2.7 Jackson problem frames

- **Gives:** a discipline of separating the **world** (domain), the **machine** (solution) and the **requirement**, with the claim that requirements describe the world, not the machine. A catalogue of five recurring problem patterns.
- **Lacks:** no evidence, uncertainty, time or stakeholder model; pattern catalogue is software-shaped.
- **Maturity:** Jackson 2001 book. Influential in requirements teaching; little tooling.
- **Tooling:** negligible.
- **Domain-agnostic:** the separation principle is; the patterns are not.
- **Verdict: adapt the principle only.** It is the prior art for "outcome, not intervention", and is the citation for that lint rule. Reject the frame catalogue.
- Source: Jackson, "Problem Frames: Analyzing and Structuring Software Development Problems", Addison-Wesley, 2001 (citation from memory; not opened).

### 2.8 Toulmin

- **Gives:** the six-part shape of an argument: claim, grounds, warrant (why the grounds support the claim), backing (support for the warrant), qualifier (strength), rebuttal (conditions of defeat).
- **Lacks:** informal; no machine semantics until later formalisations.
- **Maturity:** Toulmin 1958, still the standard teaching model. Mapped into AIF.
- **Tooling:** many argument-mapping tools use it loosely.
- **Domain-agnostic:** yes; it was designed across fields.
- **Verdict: adapt.** Use its distinction between **grounds** and the **warrant** linking them to the claim. It tells us a justification needs a reason for the step, not only the premises. Qualifier and rebuttal become attributes and attack edges.
- Source: Toulmin, "The Uses of Argument", Cambridge University Press, 1958 (citation from memory).

### 2.9 W3C PROV-O (and PROV-DM)

- **Gives:** a ready vocabulary: Entity, Activity, Agent; relations for generation, usage, derivation, attribution, delegation, revision, plus bundles for provenance about provenance. OWL2 and RDF serialisations exist.
- **Lacks:** says nothing about truth, quality, authority level, or time of validity (only when things happened). Does not model argument structure.
- **Maturity:** W3C Recommendation, April 2013. Stable, widely implemented.
- **Tooling:** RDF stores, a Python library, and many domain profiles.
- **Domain-agnostic:** yes, wholly.
- **Verdict: adopt.** It covers provenance, agent, attribution and revision lineage. Using its terms removes about a quarter of the source's types outright and gives us interchange for free. We need not adopt RDF; the vocabulary and edge names are the gain.
- Sources: https://www.w3.org/TR/prov-o/ and https://www.w3.org/TR/prov-dm/ (both HTTP 200). Related W3C items checked for existence: SHACL https://www.w3.org/TR/shacl/ , OWL 2 https://www.w3.org/TR/owl2-overview/ , Data Quality Vocabulary https://www.w3.org/TR/vocab-dqv/ .

### 2.10 Bitemporal data (Snodgrass; SQL:2011)

- **Gives:** two independent time axes. **Valid time** is when a fact is true in the world; **transaction (recorded) time** is when the system held it. Lets you answer "what did we believe on date X about date Y".
- **Lacks:** a data-model facility, not a reasoning one. Says nothing about why a fact changed.
- **Maturity:** Snodgrass's temporal-query work from the 1990s; the SQL:2011 standard added application-time periods and system-versioned tables. Implemented in major commercial and open-source databases.
- **Tooling:** native in several databases; patterns exist for those without.
- **Domain-agnostic:** yes.
- **Verdict: adopt.** Put two period pairs on every record that can be revised: `valid_from/valid_to` and `recorded_from/recorded_to`. No new type needed.
- Sources: Kulkarni and Michels, "Temporal features in SQL:2011", SIGMOD Record 41(3), 34 to 43, 2012, doi:10.1145/2380776.2380786, see https://sigmodrecord.org/2012/09/30/temporal-features-in-sql2011/ (listing and excerpts only). Snodgrass, "Developing Time-Oriented Database Applications in SQL", Morgan Kaufmann, 1999 (from memory).

### 2.11 GRADE

- **Gives:** a method for rating confidence in a body of evidence: start from study design, downgrade for risk of bias, inconsistency, indirectness, imprecision and publication bias, upgrade for large effect or dose-response. Keeps evidence quality separate from strength of recommendation, which matches our verification/decision split.
- **Lacks:** built for clinical questions; domains reference trials and populations. Judgement-based, not mechanical. The domains do not fit, for example, a sales forecast.
- **Maturity:** BMJ series from 2008; adopted by many guideline bodies. Very mature in medicine.
- **Tooling:** guideline-authoring software in health; nothing general.
- **Domain-agnostic:** no. The pattern is, the domains are not.
- **Verdict: adapt.** Take the shape: a named vector of domains, each marked as downgrade, none or upgrade, plus a separate overall level that is allowed to differ from any single domain. Choose our own domain names after a decomposition study. Do not claim GRADE compatibility.
- Sources: Guyatt et al., "GRADE: an emerging consensus on rating quality of evidence and strength of recommendations", BMJ 336(7650), 924 to 926, 2008, doi:10.1136/bmj.39489.470347.AD, https://pubmed.ncbi.nlm.nih.gov/18436948/ (abstract and summary read); working group https://www.gradeworkinggroup.org/ (HTTP 200).

### 2.12 Better fit found: abstract argumentation (Dung) and the Argument Interchange Format

- **Gives:** Dung 1995 reduces argument conflict to a graph of arguments and a single attack relation, then defines which sets of arguments are jointly acceptable (grounded, preferred, stable and complete semantics). AIF (Chesñevar et al. 2006) gives a node-and-edge interchange model: information nodes, rule-application nodes, conflict nodes, preference nodes, with OWL reifications.
- **Lacks:** no time, provenance or quality; Dung's arguments are atomic and unstructured. Nothing on gaps or goals.
- **Maturity:** Dung 1995 is among the most-cited papers in AI argumentation; AIF has ontologies and an OWL2-EL profile. Tooling is research grade.
- **Domain-agnostic:** yes.
- **Verdict: adopt the attack relation and acceptance semantics idea; adapt AIF's node typing.** This is the cleanest answer for "competing formulations kept alive" and "conflicts between evidence": one `attacks` edge, with accepted sets computed, not stored. It replaces the source's six classes of evidence conflict with edge attributes.
- Sources: Dung, "On the acceptability of arguments and its fundamental role in nonmonotonic reasoning, logic programming and n-person games", Artificial Intelligence 77(2), 321 to 357, 1995, doi:10.1016/0004-3702(94)00041-X, see https://cse-robotics.engr.tamu.edu/dshell/cs631/papers/dung95acceptability.pdf ; AIF overview https://en.wikipedia.org/wiki/Argument_Interchange_Format and the OWL2-EL version https://dspace.library.uu.nl/handle/1874/371757 (abstract-level).

### 2.13 Cynefin

- Sorts situations into clear, complicated, complex, chaotic and confused, each with a response style.
- **Gives:** a prompt for choosing an approach. **Lacks:** no data model, no checkable semantics, contested rigour.
- **Verdict: reject.** It does not produce a record type or a rule. It could inform a later "inquiry kind" attribute, but earns no place in the core.

### 2.14 Considered and not chased

- OMG SBVR (business vocabularies and rules): HTTP 403 for the spec page, so it was not read. Possible later fit for vocabulary governance; not for this ticket.
- SEPIO, nanopublications and the Open Argumentation Ontology: searched; nothing relevant was retrieved. Unverified; leave as a follow-up if interchange becomes a goal.

---

## 3. How far does the ontology shrink?

The source catalogues about 48 distinct entity types across its chapters (42 in the semantic chapters, a few more in the ontology turns). Mapping each to a prior-art construct:

| Source group (approx. count) | Collapses to | Remaining types |
|---|---|---|
| Proposition, claim, assertion, fact, inference, hypothesis, assumption, observation, measurement, explanation, counterexample, claim contradiction (12) | one `Proposition` with role, kind and status attributes; assertion becomes a PROV attribution; contradiction and counterexample become `attacks` edges | 1 |
| Goal, objective, aspiration, preference, non-goal, need, success criterion, requirement, constraint, invariant (10) | KAOS-style `Goal` with kind, plus `Requirement` and `Constraint` (hard or soft) | 3 |
| Evidence item, source, epistemic assessment, evidence conflict, epistemic limitation, evidence assessment (6) | PROV `Entity` for the evidence, one `Assessment` record (GRADE-shaped); conflict becomes an edge | 2 |
| Gap, unknown, question, inquiry plan, investigation, investigation result (6) | IBIS `Question`; PROV `Activity` for the investigation, its result a Proposition | 2 |
| Proposed solution, intervention, existing implementation, technology preference, decision (5) | `Option` and `Decision` (IBIS); the rest are kinds of Option | 2 |
| Stakeholder, actor, perspective, authority (4) | PROV `Agent`; authority and perspective are edges or attributes | 1 |
| Dependency, assumption dependency, argument, justification (4) | edges: `supports`, `depends-on`, `attacks` | 0 |
| Utterance, source artifact, source fragment, interpretation, entity (5) | PROV `Entity` with a locator; interpretation is a derivation edge | 0 to 1 |
| Context, boundary, situation, formulation, causal model, revision, readiness, authorization (8) | `Boundary`, `Formulation`, `Revision`; causal model is a graph of propositions; authorization is a Decision by an agent with authority; readiness stays unresolved | 3 |
| Total | | about 13 to 15 |

**Estimate: from about 48 to about 13 core types, a drop of roughly 70 percent.** Add that six lifecycle vocabularies in the source reduce to attribute values on those types plus the three-way verification, validation and acceptance status, and that the relations (about eight: supports, attacks, derives-from, depends-on, refines, attributed-to, answers, revises) do the work the other types did.

This is an estimate from reading the catalogues, not a measured result. It must be tested against the real corpus in the minimal-slice research ticket before it is relied on.

---

## 4. Caveats and the biggest gaps

1. **No prior art gives a deterministic readiness verdict.** Every system above records structure. None says when a representation is sufficient for the next operation. The source's gate is also unmechanised, so this stays open.
2. **No prior art ranks gaps by decision impact as a checkable rule.** Value-of-information exists in decision theory but as a model, not a spec you can lint.
3. **No prior art covers reproducible decomposition of natural-language requests into typed units.** Everything above assumes someone already built the graph. That is the unmechanised core and is a separate ticket.
4. **Competing formulations of the problem itself** (not of the solution) have only partial cover: IBIS positions and Dung extensions work, but nobody standardised the pattern.
5. **Unread primaries.** Doyle 1979, Conklin and Begeman 1988, MacLean 1991, Jackson 2001, Toulmin 1958 and Snodgrass 1999 are cited from memory or secondary listings. Before they are quoted in the spec, open the originals. The doi for de Kleer 1986 is inferred.
6. **The shrink assumes lossy merging is acceptable.** Collapsing kinds into attributes loses type-level checks. Some kinds (hard vs soft constraint, assumption) may need to stay enforced by rules even if they are not types.
7. **Standards add surface.** PROV and SQL:2011 are adopted for their vocabulary and concept, not for an RDF or SQL implementation. Choosing a serialisation is a separate decision.
8. **Work-agnostic fit is judged by structure, not by trial.** None of the examples in the prior art spans three unlike kinds of work. The five-domain test is still to run.
