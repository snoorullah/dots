# Turn 21

## USER

Proceed with chapter 5

## ASSISTANT

# Volume I — Foundations of Deterministic Problem Solving

# Chapter 5 — Epistemology, Evidence and Uncertainty

<text color="secondary" size="sm">Draft 0.1 · Proposed DPSE specification · Normative architecture</text>

## 5.1. Purpose and scope

Chapter 4 established the semantic ontology: the kinds of information DPSE must represent and the distinctions it must preserve.

This chapter addresses a more fundamental question:

**What is DPSE justified in believing, why is it justified in believing it, how strong is that justification, and what remains uncertain?**

A problem-solving system can have a sophisticated ontology and still make profoundly unreliable decisions if it cannot distinguish evidence from assertion, verification from plausibility, or confidence from correctness.

Consider the following scenario:

An organization reports that its application is experiencing frequent outages. An engineer suggests that the database is overloaded. A monitoring dashboard shows high database CPU utilization. A language model concludes that database capacity is the root cause and recommends replacing the database.

Several things have happened:

1. An outage problem has been reported.
2. A causal hypothesis has been proposed.
3. A measurement has been observed.
4. A causal interpretation has been inferred.
5. A solution has been recommended.

But what has actually been established?

- Did the outages occur?
- Were they caused by the database?
- Was CPU utilization high before, during or after the outages?
- Was the measurement taken from the affected database instance?
- Could another dependency have caused both symptoms?
- Would replacing the database resolve the issue?
- Is there enough evidence to justify the cost and risk of replacement?

The existence of a plausible explanation does not establish that explanation. A measurement that is accurate does not necessarily support the conclusion drawn from it. Multiple reports do not necessarily constitute independent corroboration.

DPSE therefore requires an explicit epistemic architecture.

### 5.1.1. Objectives

This chapter defines the principles and capabilities required to:

1. Assess the evidentiary support for claims and propositions.
2. Preserve the relationship between evidence and the claims it supports.
3. Distinguish observation, measurement, interpretation, inference and prediction.
4. Assess evidence quality, relevance, reliability and independence.
5. Represent uncertainty without manufacturing precision.
6. Manage contradictory and incomplete evidence.
7. Establish when evidence is sufficient for a particular decision.
8. Identify what additional evidence would materially improve a decision.
9. Support verification, validation, falsification and counterexample-driven reasoning.
10. Preserve epistemic limitations throughout downstream reasoning and execution.
11. Reassess conclusions when evidence, assumptions or context changes.

### 5.1.2. Foundational principle

DPSE MUST distinguish:

- What is asserted.
- What is observed.
- What is measured.
- What is inferred.
- What is supported by evidence.
- What has been verified.
- What remains uncertain.
- What is accepted for a particular decision.
- What is authorized for action.

These are separate questions.

A system may be justified in acting under uncertainty without being justified in claiming certainty.

Conversely, a system may possess strong evidence for a proposition but lack the authority to make a consequential decision based on it.

### 5.1.3. Scope boundary

This chapter establishes the epistemic foundation shared by all DPSE engines.

It does not yet define the complete causal inference engine, probabilistic reasoning engine, scientific experimentation engine or decision-theoretic framework. Those will be developed in later volumes.

The ontology established in Chapter 4 remains authoritative for semantic types. This chapter defines how the epistemic status and evidentiary justification of those objects are assessed.

---

## 5.2. Epistemology as a computational discipline

Epistemology is the study of knowledge, justification and the limits of knowing.

For DPSE, epistemology is not an abstract philosophical addition. It is an engineering requirement.

Every meaningful problem-solving operation depends on some representation of what is known and what is not known.

For example:

- Diagnosis depends on evidence about the current situation.
- Root-cause analysis depends on evidence about relationships and mechanisms.
- Solution discovery depends on justified assumptions about the problem.
- Constraint satisfaction depends on knowing which constraints are applicable.
- Validation depends on evidence that a candidate satisfies its requirements.
- Decision-making depends on what is sufficiently established to justify a choice.

If these epistemic foundations are unreliable, the downstream reasoning may be logically consistent and still produce an incorrect result.

### 5.2.1. Knowledge, belief and justification

DPSE SHOULD distinguish three concepts:

**Belief:** A proposition accepted or treated as true by an actor or reasoning process.

**Justification:** The reasons, evidence or methods supporting acceptance of that proposition.

**Knowledge claim:** A proposition presented as established within a defined epistemic and contextual framework.

DPSE MUST NOT treat belief as equivalent to knowledge.

It MUST NOT treat a justification as automatically valid merely because it is recorded.

It MUST preserve the distinction between a proposition and the reasons offered in its support.

### 5.2.2. Knowledge is context-dependent

A proposition may be sufficiently established for one purpose and insufficiently established for another.

Consider:

> The service can sustain 1,000 requests per second.

This may be adequately supported for preliminary capacity planning if it comes from a representative benchmark.

It may be insufficient for a contractual availability guarantee if the benchmark excludes realistic workloads, network conditions, failure modes and production configuration.

The underlying evidence has not changed. Its adequacy for the decision has.

Therefore:

**Evidence sufficiency MUST be evaluated relative to a specified claim, context and intended decision.**

### 5.2.3. Epistemic responsibility

DPSE MUST preserve the limits of its knowledge.

It MUST NOT:

- Convert plausible explanations into established causes.
- Treat repeated statements as independent corroboration.
- Treat an authoritative source as infallible.
- Treat a successful test as proof of all possible behavior.
- Treat a model prediction as an observation.
- Treat missing evidence as evidence of absence.
- Treat a confidence value as a substitute for justification.
- Conceal material disagreement between sources.

The system SHOULD make the reasoning behind material epistemic assessments inspectable.

---

## 5.3. The evidence model

### 5.3.1. Definition of evidence

An **Evidence Item** is an identifiable information product that is relevant to evaluating a particular claim, proposition, hypothesis, requirement or decision.

Evidence may originate from:

- Direct observation.
- Instrument measurement.
- Experiment.
- Controlled test.
- Operational telemetry.
- Documentary record.
- Mathematical derivation.
- Formal proof.
- Simulation.
- Expert assessment.
- Historical data.
- Survey or interview.
- External research.

Evidence is not intrinsically good or bad in isolation.

Its evidentiary value depends on the claim being evaluated, the method used to obtain it, its provenance, its applicability and its limitations.

### 5.3.2. Evidence is claim-relative

The same evidence item may be highly relevant to one claim and nearly irrelevant to another.

Example:

A CPU utilization measurement of 95% may support:

- The CPU was heavily utilized during the measurement interval.

It may provide limited support for:

- The CPU was the bottleneck.
- The CPU caused a service outage.
- Replacing the database will improve performance.
- The system cannot sustain additional traffic.

These are progressively stronger or different claims.

DPSE MUST explicitly associate evidence with the proposition it is intended to support or challenge.

It MUST NOT assign a generic evidence quality score to an item and assume that score applies to every claim.

### 5.3.3. Evidence and source

An evidence item MUST be distinguishable from its source.

For example:

- Source: production monitoring system.
- Evidence item: a particular CPU utilization time series.
- Claim: CPU utilization exceeded 90% during a specified interval.

The monitoring system is not itself the measurement.

The measurement is not itself the claim.

The claim is not automatically true merely because the measurement exists.

### 5.3.4. Evidence classes

DPSE SHOULD support at least the following evidence classes.

| Evidence class | Description | Example |
|---|---|---|
| Direct observation | Recorded observation of an event or condition | Operator observes failed deployment |
| Instrument measurement | Quantified result from a measurement process | Request latency measurement |
| Experimental evidence | Result from a designed intervention or experiment | A/B test |
| Operational evidence | Evidence from real system operation | Incident and telemetry records |
| Documentary evidence | Information contained in records or documents | Contract, policy, audit report |
| Test evidence | Result of executing a defined test | Integration test result |
| Mathematical evidence | Derivation through mathematical reasoning | Capacity calculation |
| Formal proof | Proof within a specified formal system | Model-checking result |
| Simulation evidence | Output of a simulated model | Traffic simulation |
| Expert evidence | Assessment by a qualified person | Independent engineering review |
| Statistical evidence | Statistical estimate or inference | Failure-rate estimate |
| Historical evidence | Recorded information about previous conditions or events | Prior incident records |

These classes are not mutually exclusive. A test report may contain measurements, observations, statistical analysis and expert interpretation.

### 5.3.5. Evidence is not truth by attachment

An evidence item may:

- Support a claim.
- Undermine a claim.
- Contradict a claim.
- Narrow the scope of a claim.
- Establish a condition under which a claim holds.
- Leave a claim unresolved.
- Be irrelevant to a particular claim.

DPSE MUST NOT assume that an evidence item validates every proposition contained in its source.

A document may contain ten claims, while a particular test result supports only one of them.

### 5.3.6. Evidence graph

The system SHOULD represent evidence relationships explicitly.

<CodeBlock language="mermaid" editable>
flowchart TD
    S["Source"]
    M["Method of acquisition"]
    E["Evidence item"]
    C1["Claim A"]
    C2["Claim B"]
    A["Epistemic assessment"]
    D["Decision"]

    S --> E
    M --> E
    E -->|"supports"| C1
    E -->|"undermines"| C2
    C1 --> A
    C2 --> A
    A --> D
</CodeBlock>

The evidence graph MUST preserve provenance and must allow one evidence item to participate in multiple assessments without duplicating or changing its original meaning.

---

## 5.4. Evidence quality and applicability

Evidence quality is multidimensional.

A single numerical score cannot reliably represent every aspect of evidence quality across every domain.

For example, a measurement can be precise but irrelevant, while an expert observation can be imprecise but highly relevant to an early-stage investigation.

DPSE SHOULD assess evidence using explicit dimensions.

### 5.4.1. Relevance

Relevance asks:

> Does this evidence bear on the proposition or decision being evaluated?

A highly reliable measurement may be irrelevant to the claim under consideration.

Relevance MUST be assessed relative to the target claim and its scope.

### 5.4.2. Reliability

Reliability concerns whether the evidence acquisition process can be trusted to produce dependable information.

Relevant considerations include:

- Instrument quality.
- Source integrity.
- Method consistency.
- Measurement errors.
- Data corruption.
- Reporting bias.
- Reproducibility.
- Operational reliability.

Reliability does not automatically establish relevance or correctness.

### 5.4.3. Validity

Validity concerns whether the method or evidence actually supports the intended interpretation.

For example, a benchmark may reliably measure performance under a particular workload but have poor validity as evidence of performance under a substantially different production workload.

DPSE SHOULD distinguish:

- Measurement validity.
- Construct validity.
- Internal validity.
- External validity.
- Model validity.
- Implementation correspondence.

The applicable distinctions depend on the evidence domain.

### 5.4.4. Accuracy and precision

These concepts MUST NOT be conflated.

- **Accuracy** concerns closeness to an accepted reference or true value.
- **Precision** concerns the degree of repeatability or dispersion of measurements.

A highly precise instrument may consistently produce biased measurements.

A measurement with many decimal places is not necessarily accurate.

### 5.4.5. Completeness

Completeness concerns whether material information required for the assessment is available.

Examples of incompleteness:

- A log omits the period immediately before an incident.
- A test covers only normal operating conditions.
- A financial analysis excludes maintenance costs.
- A research study excludes a relevant population.
- A performance benchmark omits failure recovery.

DPSE SHOULD record known coverage gaps.

It MUST NOT interpret an incomplete dataset as an exhaustive description unless an explicit completeness guarantee exists.

### 5.4.6. Independence

Evidence sources may be correlated or dependent.

Ten reports repeating the same original claim do not necessarily provide ten independent confirmations.

For example:

- Ten news articles repeat one press release.
- Three dashboards derive from the same telemetry stream.
- Multiple language models use the same underlying source material.
- Several expert opinions rely on the same flawed dataset.

DPSE MUST identify known common origins and dependencies between evidence sources.

It SHOULD distinguish independent corroboration from repeated propagation.

### 5.4.7. Timeliness

Evidence may become stale.

A network measurement from last year may not represent current network performance. An employee count may be outdated. A previously valid requirement may have been superseded.

DPSE SHOULD assess:

- Observation time.
- Publication time.
- Retrieval time.
- Validity interval.
- Expected rate of change.
- Decision time.

Evidence freshness MUST be evaluated according to the subject's rate of change and the intended decision.

### 5.4.8. Applicability

Evidence may be valid under conditions that do not match the current problem.

A test performed on one version of a system may not support claims about another version.

A study conducted in one population may not generalize to another.

A formal proof may establish a property of a model but not establish that a physical implementation correctly corresponds to that model.

DPSE MUST record material applicability conditions.

### 5.4.9. Evidence quality profile

A proposed evidence assessment can be represented as:

\[
Q(E,C)=
\{
R,\ Rel,\ V,\ A,\ I,\ T,\ P
\}
\]

Where:

- \(E\) = evidence item.
- \(C\) = target claim.
- \(R\) = reliability.
- \(Rel\) = relevance.
- \(V\) = validity.
- \(A\) = accuracy or precision, as applicable.
- \(I\) = independence.
- \(T\) = timeliness.
- \(P\) = applicability.

This is a conceptual assessment vector, not a universal scoring formula.

DPSE MUST NOT blindly combine these dimensions into a single score. Their importance and interaction depend on the claim, domain and decision.

---

## 5.5. Evidence acquisition and provenance

An evidence assessment is only as trustworthy as the process through which its evidence was obtained.

DPSE MUST preserve not only the evidence itself but also how it came into existence.

### 5.5.1. Evidence acquisition record

Every material evidence item SHOULD have an acquisition record containing:

| Field | Description |
|---|---|
| Evidence identity | Stable identifier |
| Source identity | Originating source |
| Acquisition method | How the evidence was obtained |
| Acquisition actor | Person, system or agent |
| Acquisition time | When it was obtained |
| Subject | What the evidence concerns |
| Conditions | Conditions under which it was obtained |
| Configuration | Relevant system or experimental configuration |
| Transformation history | Processing, filtering, conversion or aggregation |
| Integrity information | Hash, signature or equivalent where appropriate |
| Limitations | Known acquisition limitations |
| Original reference | Link to original material or recoverable source |

Not every field is applicable to every evidence type. The ontology and evidence contracts MUST define the required fields for each class.

### 5.5.2. Provenance chain

Evidence may be transformed before being used.

For example:

1. A monitoring system records raw measurements.
2. A collector aggregates the measurements.
3. An analytical process calculates a percentile.
4. An analyst interprets the result.
5. DPSE uses the interpretation to assess a hypothesis.

Each transformation may introduce assumptions, information loss or errors.

DPSE MUST preserve the derivation chain for material evidence.

<CodeBlock language="mermaid" editable>
flowchart TD
    A["Original telemetry"]
    B["Collection"]
    C["Filtering and aggregation"]
    D["Statistical calculation"]
    E["Analyst interpretation"]
    F["Claim assessment"]
    G["Decision"]

    A --> B --> C --> D --> E --> F --> G
</CodeBlock>

A derived result MUST NOT be presented as though it were directly observed.

### 5.5.3. Evidence integrity

For evidence whose integrity is material, DPSE SHOULD support:

- Content hashes.
- Digital signatures.
- Immutable or append-only records.
- Source authentication.
- Version identification.
- Chain-of-custody records.
- Access and modification logs.

Cryptographic integrity establishes that recorded content has not been changed relative to a trusted reference. It does not establish that the original content was accurate.

This distinction MUST be preserved.

### 5.5.4. Evidence independence and provenance graphs

Provenance MUST support relationships between evidence items.

For example:

- Derived from.
- Copied from.
- Aggregated from.
- Independently reproduced by.
- Generated by the same instrument.
- Based on the same dataset.
- Reviewed by.
- Modified by.

These relationships enable DPSE to identify apparent corroboration that is actually source duplication.

### 5.5.5. Provenance failure

If a material source or transformation cannot be identified, DPSE MUST mark the provenance limitation.

It MAY still use the evidence provisionally if the intended decision permits it.

However, it MUST NOT silently assign the evidence the same provenance status as independently traceable evidence.

---

## 5.6. Evidence versus verification versus validation

These terms are often used interchangeably, but DPSE requires their separation.

### 5.6.1. Evidence

Evidence is information relevant to evaluating a proposition or decision.

### 5.6.2. Verification

**Verification** determines whether a defined object, process or result satisfies specified requirements or properties.

It answers:

> Did we establish that the specified thing conforms to the specified conditions?

Examples:

- Does the implementation satisfy its interface contract?
- Does the calculation comply with its mathematical specification?
- Does the deployment artifact pass the required tests?
- Does the solution satisfy the mandatory security controls?

Verification requires defined criteria and an evaluation method.

### 5.6.3. Validation

**Validation** determines whether the result is suitable for its intended purpose and satisfies the actual needs or intended outcomes.

It answers:

> Did we establish that the right thing has been produced for the intended use?

Examples:

- Does the software solve the user's actual problem?
- Does the new process improve operational performance?
- Does the proposed solution achieve the desired business outcome?
- Does the system remain usable in its actual environment?

A solution can pass every specified test and still fail validation because the specification was wrong.

### 5.6.4. Verification and validation are not interchangeable

Consider a team that builds a replacement reporting system.

- Verification: the system produces reports according to the specification.
- Validation: the reports actually help the intended decision-makers perform their work.

A perfectly verified system can be invalid for its intended purpose.

Similarly, a successful pilot may validate a concept under particular conditions without verifying every contractual or technical requirement.

### 5.6.5. Formal proof and implementation correspondence

A formal proof establishes a property within a formal system and its assumptions.

It does not automatically establish that:

- The formal model captures the real-world system.
- The implementation conforms to the model.
- The operational environment satisfies the assumptions.
- The intended use remains within the proof's scope.

DPSE MUST preserve the distinction between:

1. A property proven about a model.
2. Evidence that the model represents the intended system.
3. Evidence that the implementation corresponds to the model.
4. Evidence that the deployed system behaves as expected.

### 5.6.6. Evidence assurance chain

<CodeBlock language="mermaid" editable>
flowchart TD
    A["Claim or requirement"]
    B["Evidence acquisition"]
    C["Evidence integrity and provenance"]
    D["Evidence quality assessment"]
    E["Verification"]
    F["Validation"]
    G["Decision suitability"]

    A --> B --> C --> D
    D --> E
    D --> F
    E --> G
    F --> G
</CodeBlock>

Not every problem requires every stage. DPSE MUST determine the applicable assurance requirements based on the problem's risk, context and intended decision.

---

## 5.7. Uncertainty: representation and classification

Uncertainty is not a single condition.

A problem may contain several fundamentally different kinds of uncertainty, each requiring a different response.

DPSE MUST identify the nature of material uncertainty before selecting an uncertainty-reduction method.

### 5.7.1. Aleatory uncertainty

**Aleatory uncertainty** arises from inherent variability or randomness in the phenomenon being studied.

Examples:

- Variability in network latency.
- Random hardware failure.
- Customer arrival rates.
- Natural variation in manufacturing output.

Additional information may characterize this uncertainty more accurately, but it may not eliminate the underlying variability.

### 5.7.2. Epistemic uncertainty

**Epistemic uncertainty** arises from incomplete or imperfect knowledge.

Examples:

- The cause of an outage is unknown.
- A system's capacity has not been measured.
- The reliability of a supplier is uncertain.
- A model's assumptions have not been validated.

It may be reduced through investigation, evidence acquisition, testing or improved models.

### 5.7.3. Model uncertainty

Model uncertainty arises because the chosen representation or model may not adequately capture the relevant system.

Examples:

- An optimization model omits a critical constraint.
- A causal model excludes a relevant variable.
- A simulation does not represent production behavior.
- An economic model ignores long-term maintenance costs.

Model uncertainty is not always reducible by collecting more data within the same model. Sometimes the model itself must be reconsidered.

### 5.7.4. Measurement uncertainty

Measurement uncertainty arises from limitations in the measurement process.

Examples:

- Instrument calibration.
- Sampling error.
- Resolution limits.
- Environmental interference.
- Measurement procedure variation.

DPSE SHOULD retain measurement uncertainty alongside the measured value where it is material.

### 5.7.5. Semantic uncertainty

Semantic uncertainty arises when the meaning, interpretation or reference of information is unclear.

Examples:

- "Fast" has no defined performance threshold.
- "Reliable" has no specified reliability measure.
- "The system" could refer to several services.
- "Recently" has no defined time interval.
- Two stakeholders use the same word differently.

Semantic uncertainty often requires clarification, disambiguation or alternative formulations rather than statistical analysis.

### 5.7.6. Structural uncertainty

Structural uncertainty concerns which entities, relationships, mechanisms or constraints belong in the model.

Examples:

- An unknown dependency may exist.
- A process may have an undiscovered feedback loop.
- An unrecognized stakeholder may influence the outcome.
- A system boundary may exclude an important external factor.

Structural uncertainty is particularly dangerous because a model can be internally consistent while omitting something decisive.

### 5.7.7. Decision uncertainty

Decision uncertainty concerns uncertainty about the consequences, desirability or relative value of available alternatives.

Examples:

- Whether a solution's cost is justified.
- Whether an irreversible change is worth the potential benefit.
- Whether a stakeholder will accept a trade-off.
- Whether a future market condition will make an investment valuable.

Decision uncertainty is not necessarily a knowledge defect. Some decisions involve irreducible future uncertainty and competing values.

### 5.7.8. Uncertainty taxonomy

| Type | Principal question | Typical response |
|---|---|---|
| Aleatory | How variable is the phenomenon? | Statistical characterization |
| Epistemic | What do we not know? | Investigation and evidence |
| Model | Is the representation adequate? | Model criticism and alternatives |
| Measurement | How reliable is the measured value? | Calibration and uncertainty analysis |
| Semantic | What does the information mean? | Clarification and interpretation |
| Structural | What have we omitted? | Boundary discovery and model expansion |
| Decision | What should we choose under uncertainty? | Decision analysis and value assessment |

These categories can overlap. DPSE SHOULD permit multiple uncertainty classifications for the same problem or proposition.

---

## 5.8. Probability, confidence and uncertainty

Probability is a useful mathematical representation of uncertainty, but not every uncertainty is appropriately expressed as a probability.

### 5.8.1. Probability

A probability represents a quantified assessment of the likelihood of an event or proposition under a defined probability model.

For an event \(A\):

\[
0 \leq P(A) \leq 1
\]

However, the number alone is insufficient.

A probability assessment SHOULD identify:

- The event or proposition.
- The relevant population or reference class.
- The time horizon.
- The conditioning information.
- The model or estimation method.
- The assumptions.
- The uncertainty in the estimate.

For example:

> There is a 20% probability of service failure within the next 30 days.

This statement is incomplete unless the service, failure definition, operating conditions and probability basis are known.

### 5.8.2. Frequentist interpretation

A frequentist interpretation relates probability to long-run frequencies under a defined process or population.

Example:

If a particular class of components has a failure rate estimated from a sufficiently representative sample, the estimate may support predictions about future components under comparable conditions.

### 5.8.3. Bayesian interpretation

A Bayesian interpretation represents uncertainty through probability distributions that are updated as evidence becomes available.

For hypothesis \(H\) and evidence \(E\):

\[
P(H \mid E)=
\frac{P(E \mid H)P(H)}{P(E)}
\]

The result depends on:

- Prior probability.
- Likelihood model.
- Observed evidence.
- Assumptions about how evidence was generated.

Bayesian updating does not eliminate the need to assess evidence quality or model validity.

A biased measurement can produce a mathematically correct update under an incorrect likelihood model.

### 5.8.4. Confidence

Confidence is an assessment of how strongly a proposition or estimate is supported.

It may be expressed qualitatively or quantitatively.

DPSE MUST distinguish:

- Statistical confidence intervals.
- Bayesian credible intervals.
- Subjective confidence.
- Model confidence.
- Evidence sufficiency.
- Operational readiness.

These are not equivalent concepts.

### 5.8.5. Qualitative uncertainty

Not all domains justify numerical probability estimates.

DPSE SHOULD support qualitative uncertainty descriptions such as:

- Well established.
- Strongly supported.
- Provisionally supported.
- Weakly supported.
- Unresolved.
- Materially disputed.
- Unknown.

These descriptions MUST have documented interpretation criteria within the applicable domain or evaluation process.

They MUST NOT be presented as universally calibrated numerical equivalents.

### 5.8.6. False precision

DPSE MUST NOT produce numerical precision that is unsupported by the evidence or model.

For example:

> The proposed solution has an 87.43% chance of success.

This is meaningless unless a defensible probability model, data basis, outcome definition and calibration process exist.

Where those conditions do not exist, the system SHOULD state the uncertainty qualitatively and explain what would be required to quantify it.

---

## 5.9. Competing evidence and contradictory claims

A reliable problem-solving system must be capable of holding conflicting evidence without prematurely forcing a single conclusion.

Contradiction is not necessarily a system failure. It may reveal:

- Different operating conditions.
- Different measurement methods.
- Different time periods.
- Different populations.
- Different definitions.
- Source bias.
- Actual disagreement about the underlying phenomenon.
- An incomplete or incorrect model.

### 5.9.1. Evidence conflict

An **Evidence Conflict** exists when two or more evidence items appear to support incompatible assessments of a proposition or related propositions.

Example:

- Monitoring system A reports 95% CPU utilization.
- Monitoring system B reports 45% CPU utilization.

Possible explanations include:

- Different measurement intervals.
- Different CPU aggregation methods.
- Different instances.
- Different sampling rates.
- Data loss.
- Instrument error.
- Genuine variation.

DPSE MUST investigate compatibility before declaring the evidence contradictory.

### 5.9.2. Claim contradiction

A **Claim Contradiction** exists when two claims express incompatible propositions under overlapping conditions and scope.

Example:

- Claim A: The system supports 10,000 concurrent users.
- Claim B: The system supports no more than 5,000 concurrent users.

These claims may be contradictory if they concern the same configuration, workload, environment and performance criteria.

They may not be contradictory if one concerns a different configuration or workload.

### 5.9.3. Contradiction handling

DPSE SHOULD classify conflicts into:

1. Apparent conflict caused by differing scopes or contexts.
2. Conflict caused by differing definitions.
3. Conflict caused by measurement or methodological differences.
4. Conflict caused by source reliability differences.
5. Genuine incompatible evidence.
6. Unresolved conflict.

The system MUST preserve the original evidence and claims regardless of resolution.

### 5.9.4. Evidence reconciliation

A reconciliation process SHOULD:

1. Identify the claims or assessments in conflict.
2. Compare their subjects and identity references.
3. Compare scope and temporal validity.
4. Compare measurement and acquisition methods.
5. Compare provenance and independence.
6. Identify assumptions that differ.
7. Determine whether the conflict can be explained.
8. Record any unresolved remainder.
9. Update the relevant epistemic assessments.

A conflict MUST NOT be resolved merely by selecting the most recent statement or the most confident source.

### 5.9.5. Disagreement is not always reducible

Some conflicts arise from different values or objectives rather than incompatible factual propositions.

For example:

- Engineering prioritizes reliability.
- Finance prioritizes cost reduction.
- Operations prioritizes reduced maintenance burden.

The correct response is not to decide that one stakeholder is factually wrong.

The system MUST distinguish empirical disagreement from normative disagreement.

This distinction will be developed further in the chapters on objectives, values and stakeholder perspectives.

---

## 5.10. Falsifiability, testing and counterexamples

DPSE MUST not merely collect evidence that supports a preferred hypothesis.

It MUST actively seek information that could demonstrate that the hypothesis is wrong.

### 5.10.1. Falsifiability

A hypothesis is falsifiable when there are identifiable observations or conditions that could count against it.

Consider:

> Database overload is causing the service outages.

A useful investigation must identify what would be expected if this hypothesis were true and what evidence would weaken it.

Potential tests:

- Compare database load with incident intervals.
- Examine query latency and connection saturation.
- Check whether outages occur when database load is low.
- Compare affected and unaffected services.
- Test whether reducing database load changes outage behavior.

A hypothesis without any conceivable discriminating test may be unsuitable for empirical diagnosis.

Not every meaningful proposition is empirically falsifiable. Mathematical, logical, normative and definitional propositions require different evaluation methods.

### 5.10.2. Counterexample

A **Counterexample** is an instance that demonstrates that a proposition, rule or generalization does not hold universally under its stated conditions.

Example:

> Every deployment using the new pipeline completes without downtime.

One deployment that produces downtime, under conditions covered by the claim, is a counterexample.

DPSE SHOULD actively search for counterexamples when evaluating universal or categorical claims.

### 5.10.3. Counterexample-driven refinement

A counterexample need not invalidate an entire model.

It may expose:

- An incorrect generalization.
- A missing condition.
- An unrecognized exception.
- A faulty assumption.
- A model boundary problem.
- A genuine structural defect.

The system SHOULD support refinement of a proposition while retaining its earlier form and the evidence that motivated the refinement.

### 5.10.4. Adversarial evidence search

DPSE SHOULD support a structured adversarial review that asks:

- What evidence would disprove this claim?
- Which assumptions are most vulnerable?
- What alternative explanation fits the observations?
- Which observation is inconsistent with the current model?
- What has the current investigation failed to examine?
- Which source might have a reason to report selectively?
- What happens if the most important assumption is false?

This is not equivalent to generating arbitrary objections. Challenges SHOULD be tied to identifiable claims, assumptions, mechanisms or evidence gaps.

### 5.10.5. Confirmation bias controls

DPSE SHOULD maintain a distinction between:

- Evidence sought to test a hypothesis.
- Evidence discovered incidentally.
- Evidence selected because it supports a hypothesis.
- Evidence selected because it challenges a hypothesis.

The system MUST NOT interpret the absence of contradictory evidence as strong confirmation unless the investigation was sufficiently capable of detecting relevant contradictions.

---

## 5.11. Evidence sufficiency and decision thresholds

One of the most important distinctions in DPSE is the difference between having enough evidence to make a decision and having enough evidence to claim that something is certainly true.

These are not the same.

### 5.11.1. Evidence sufficiency is purpose-relative

Consider two decisions:

**Decision A:** Should an engineer investigate a suspected database bottleneck?

**Decision B:** Should an organization spend ₹2 crore replacing its database infrastructure?

The evidence required for Decision A may be modest.

The evidence required for Decision B should be substantially stronger because the cost, risk and reversibility differ.

DPSE MUST evaluate evidence sufficiency relative to the consequence of the decision.

### 5.11.2. Decision-specific evidence threshold

A decision threshold SHOULD consider:

- Potential harm if the conclusion is wrong.
- Financial consequences.
- Reversibility.
- Time sensitivity.
- Availability of alternatives.
- Cost of additional investigation.
- Regulatory and contractual obligations.
- Stakeholder impact.
- Residual uncertainty.

A higher-consequence decision generally requires stronger justification, unless delay itself introduces greater risk.

### 5.11.3. Evidence sufficiency states

The following provisional states are proposed:

| State | Meaning |
|---|---|
| Insufficient | Available evidence cannot support the intended conclusion or decision |
| Preliminary | Evidence supports further investigation or low-consequence provisional action |
| Conditional | Evidence is adequate only under explicitly stated assumptions or conditions |
| Sufficient for purpose | Evidence meets the defined decision-specific requirements |
| Strongly established | Multiple appropriate lines of evidence provide robust support |
| Inconclusive | Evidence does not permit a justified determination |
| Superseded | A newer assessment or changed context invalidates the earlier assessment |

These are not universal truth rankings.

A claim may be sufficient for a reversible operational decision while remaining insufficient for a permanent architectural commitment.

### 5.11.4. Decision gates

DPSE SHOULD support evidence gates before consequential actions.

<CodeBlock language="mermaid" editable>
flowchart TD
    A["Claim or proposed decision"]
    B["Identify required evidence"]
    C["Assess available evidence"]
    D{"Sufficient for intended purpose?"}
    E["Proceed under stated conditions"]
    F["Acquire additional evidence"]
    G["Reassess"]
    H["Escalate or defer"]
    
    A --> B --> C --> D
    D -->|"Yes"| E
    D -->|"No, reducible gap"| F --> G --> D
    D -->|"No, unacceptable uncertainty"| H
</CodeBlock>

The decision gate MUST account for urgency and the consequences of waiting.

It MUST NOT block every action merely because uncertainty exists.

### 5.11.5. Conditional decisions

A decision MAY be justified only if particular conditions hold.

For example:

> Proceed with migration if the rollback mechanism has been tested, data integrity has been verified and the required maintenance window is approved.

DPSE SHOULD represent such decisions as conditional decisions rather than unconditional approvals.

The conditions MUST be traceable and verifiable.

### 5.11.6. Evidence sufficiency is not authority

Evidence may be sufficient to recommend an action without being sufficient to authorize it.

The system MUST maintain separate checks for:

- Epistemic justification.
- Policy compliance.
- Decision authority.
- Execution authorization.

This distinction is mandatory for any future agentic execution architecture.

---

## 5.12. Value of information and investigation planning

DPSE should not investigate everything.

Investigation consumes time, resources and attention. Some unknowns have little effect on the eventual decision, while others could change everything.

The system therefore needs a principled method for deciding what to investigate next.

### 5.12.1. Value of Information

**Value of Information (VOI)** estimates the expected benefit of obtaining additional information before making a decision.

Conceptually:

\[
VOI =
EV_{\text{with information}}
-
EV_{\text{without information}}
-
C_{\text{information}}
\]

Where:

- \(EV_{\text{with information}}\) is expected decision value after acquiring information.
- \(EV_{\text{without information}}\) is expected decision value without it.
- \(C_{\text{information}}\) is the cost of acquiring and using the information.

The calculation requires a defined decision model, outcome values and uncertainty model.

Where these are unavailable, DPSE MUST NOT present a heuristic estimate as a formal VOI calculation.

### 5.12.2. Investigation priority

A practical investigation priority can consider:

- Potential impact.
- Degree of uncertainty.
- Number of dependent decisions.
- Cost and time to investigate.
- Likelihood that the result changes the decision.

A provisional heuristic is:

\[
P_{\text{investigation}} =
\frac{
Impact \times Uncertainty \times Dependency
}{
InvestigationCost
}
\]

This is a prioritization aid, not a calibrated probability or universal optimization function.

### 5.12.3. Discriminating evidence

The best next investigation is not necessarily the one that collects the most information.

It is often the one that most clearly distinguishes between competing explanations.

Example:

Two hypotheses explain slow application response:

- H1: Database query execution is the bottleneck.
- H2: Network latency between application and database is the bottleneck.

Collecting another general application latency dashboard may not distinguish them.

A targeted measurement of query execution time versus network round-trip time may be substantially more useful.

### 5.12.4. Investigation planning

DPSE SHOULD construct an investigation plan containing:

1. The unresolved claim or question.
2. Competing hypotheses.
3. Evidence currently available.
4. Evidence needed to discriminate between hypotheses.
5. Acquisition method.
6. Expected cost and duration.
7. Possible outcomes.
8. Consequences of each outcome.
9. Stopping condition.
10. Decision that the result could change.

### 5.12.5. Investigation stopping

Investigation SHOULD stop when:

- The evidence is sufficient for the intended decision.
- Additional information is unlikely to change the decision.
- The cost of further investigation exceeds its expected benefit.
- The problem is no longer relevant.
- A higher-priority investigation takes precedence.
- The remaining uncertainty is irreducible or unacceptable.

DPSE MUST record why investigation stopped when material uncertainty remains.

---

## 5.13. Unknown unknowns and epistemic limitations

Known unknowns can be represented in a register.

Unknown unknowns are more difficult: they concern factors the current model has not identified as missing.

No ontology, dataset or reasoning engine can guarantee that it has discovered every relevant unknown.

DPSE MUST NOT claim exhaustive knowledge of an open-world problem merely because its current representation is complete according to a schema.

### 5.13.1. Sources of unknown unknowns

Potential sources include:

- Missing stakeholders.
- Unrecognized system dependencies.
- Unobserved operating conditions.
- Hidden incentives.
- Unanticipated failure modes.
- Incorrect system boundaries.
- Unrecognized cultural or organizational factors.
- Changes in the external environment.
- Model assumptions that exclude unexpected behavior.

### 5.13.2. Methods for exposing hidden uncertainty

DPSE SHOULD support:

- Boundary challenge.
- Alternative model construction.
- Independent review.
- Adversarial analysis.
- Scenario exploration.
- Sensitivity analysis.
- Outlier investigation.
- Historical anomaly analysis.
- Cross-domain analogies.
- Stakeholder diversity.
- Assumption stress testing.

These methods reduce the risk of omission but cannot guarantee its elimination.

### 5.13.3. Epistemic limitations register

Material limitations SHOULD be recorded explicitly.

A limitation record SHOULD include:

- Limitation identity.
- Affected claims or models.
- Description.
- Why it matters.
- Known impact.
- Whether it is reducible.
- Possible investigation method.
- Decision consequences.
- Review condition.

### 5.13.4. Epistemic humility

DPSE MUST be capable of saying:

- The evidence is insufficient.
- The available sources disagree.
- The causal mechanism is not established.
- The result depends on an unverified assumption.
- The model may omit relevant variables.
- The conclusion applies only under specified conditions.
- The system cannot currently determine the answer.

These statements are valid outputs of a problem-solving system, not failures to produce an answer.

---

## 5.14. Epistemic assessment lifecycle

Epistemic assessments MUST be revisable.

Evidence changes, sources are corrected, models evolve and new observations can invalidate earlier conclusions.

DPSE MUST NOT treat an epistemic assessment as a permanent attribute of a claim.

### 5.14.1. Assessment lifecycle

The proposed lifecycle is:

1. **Unassessed** — no formal evaluation has occurred.
2. **Under assessment** — evidence and applicability are being examined.
3. **Provisionally assessed** — an initial assessment exists, with unresolved limitations.
4. **Assessed** — a defined assessment procedure has been completed.
5. **Accepted for purpose** — the evidence is sufficient for a specified decision or use.
6. **Reassessment required** — material evidence or context has changed.
7. **Superseded** — a later assessment replaces the earlier one.
8. **Withdrawn** — the assessment is explicitly withdrawn.

These states describe the assessment process, not a universal progression toward truth.

### 5.14.2. Assessment record

Every material assessment SHOULD preserve:

| Field | Description |
|---|---|
| Assessment ID | Stable identity |
| Target | Claim, proposition, hypothesis or decision |
| Assessor | Person, system or agent |
| Assessment method | Method used |
| Evidence considered | Supporting and challenging evidence |
| Assumptions | Assumptions required |
| Scope | Applicable conditions |
| Result | Assessment outcome |
| Limitations | Remaining uncertainties |
| Decision purpose | Intended use of the assessment |
| Timestamp | Assessment time |
| Version | Assessment version |
| Review triggers | Conditions requiring reassessment |

### 5.14.3. Reassessment triggers

DPSE MUST support reassessment when:

- New material evidence appears.
- An evidence source is invalidated.
- A measurement or calculation is corrected.
- A relevant assumption is invalidated.
- A system configuration changes.
- A requirement is superseded.
- A previously excluded condition becomes relevant.
- The intended decision changes.
- A counterexample invalidates a generalization.
- A model's applicability is challenged.

### 5.14.4. Dependency-aware invalidation

When an assessment changes, downstream objects that depend on it MUST be identifiable.

For example:

<CodeBlock language="mermaid" editable>
flowchart TD
    A["Evidence item"]
    B["Claim assessment"]
    C["Causal hypothesis"]
    D["Problem diagnosis"]
    E["Solution candidate"]
    F["Decision"]
    G["Execution plan"]

    A --> B --> C --> D --> E --> F --> G
    A -. "invalidated" .-> B
    B -. "reassess" .-> C
    C -. "reassess" .-> D
    D -. "reassess" .-> E
    E -. "reassess" .-> F
    F -. "review" .-> G
</CodeBlock>

Invalidation MUST NOT automatically mean that every downstream object is false.

It means that the justification chain requires reassessment.

DPSE MUST preserve previous assessments and decisions for auditability.

---

## 5.15. Epistemic architecture and engine responsibilities

Epistemic management is a cross-cutting capability. It is not the responsibility of a single reasoning engine.

### 5.15.1. Shared epistemic services

The proposed architecture contains the following logical capabilities:

1. Evidence Registry.
2. Source and Provenance Manager.
3. Evidence Quality Assessor.
4. Claim Assessment Service.
5. Uncertainty Model.
6. Contradiction and Conflict Manager.
7. Verification and Validation Registry.
8. Investigation Planner.
9. Epistemic Dependency Manager.
10. Assessment History and Audit.

These are logical responsibilities, not a commitment to ten separate deployable services.

### 5.15.2. Interaction with PUFE

PUFE uses epistemic capabilities to:

- Assess claims in the original request.
- Distinguish reported conditions from established conditions.
- Identify unsupported assumptions.
- Detect missing evidence.
- Prioritize clarification and investigation.
- Establish whether a proposed problem formulation is sufficiently supported.

PUFE MUST preserve uncertainty rather than prematurely producing a definitive problem diagnosis.

### 5.15.3. Interaction with Problem Intelligence

The Problem Intelligence Engine uses evidence and epistemic assessments to:

- Evaluate problem hypotheses.
- Investigate causal relationships.
- Compare alternative explanations.
- Detect unsupported dependencies.
- Identify evidence gaps.
- Revise problem models.

It MUST distinguish causal evidence from mere association.

### 5.15.4. Interaction with Solution Discovery

The Solution Discovery Engine uses epistemic information to:

- Identify assumptions embedded in candidate solutions.
- Distinguish established constraints from uncertain constraints.
- Identify unsupported feasibility claims.
- Generate alternative candidates where evidence is weak.
- Avoid treating a preferred solution as established fact.

Candidate generation MAY proceed under uncertainty, but its assumptions and applicability MUST remain visible.

### 5.15.5. Interaction with Validation and Decision Intelligence

The Validation and Decision Intelligence Engine uses epistemic assessments to:

- Determine whether a candidate satisfies requirements.
- Assess whether test evidence is applicable.
- Evaluate robustness under uncertainty.
- Compare alternatives with incomplete information.
- Identify decisions sensitive to uncertain assumptions.
- Establish evidence gates and conditional decisions.

It MUST NOT report an alternative as validated beyond the scope of its actual validation evidence.

### 5.15.6. Interaction with Methodology Intelligence

The Methodology Intelligence Layer MUST consider epistemic requirements when selecting methods.

For example:

- A causal hypothesis may require an experiment or causal analysis.
- A numerical performance claim may require measurement.
- A logical contradiction may require formal reasoning.
- A stakeholder disagreement may require clarification.
- A model validity question may require independent validation.

The appropriate method depends on the type of uncertainty and the intended result.

---

## 5.16. Deterministic and probabilistic responsibility boundaries

The epistemic architecture must make an explicit distinction between activities that require probabilistic interpretation and activities that can be deterministically evaluated.

| Activity | Responsibility |
|---|---|
| Extracting claims from natural language | Probabilistic, with source traceability |
| Classifying evidence type | Hybrid |
| Identifying source provenance | Deterministic where source metadata exists |
| Evaluating source independence | Hybrid |
| Checking required evidence fields | Deterministic |
| Calculating a statistical estimate | Deterministic given specified inputs and method |
| Choosing a statistical model | Probabilistic or expert-guided |
| Checking formal proof validity | Deterministic within the formal system |
| Assessing real-world model applicability | Hybrid |
| Identifying contradictions | Hybrid |
| Checking declared scope compatibility | Deterministic where formalized |
| Determining evidence sufficiency | Hybrid, with deterministic policy gates |
| Selecting the next investigation | Hybrid |
| Recording an assessment | Deterministic |
| Invalidating dependent assessments | Deterministic based on declared dependencies |
| Authorizing consequential action | Deterministic policy and authority checks |

### 5.16.1. LLM restrictions

An LLM MAY:

- Identify potentially relevant evidence.
- Suggest competing explanations.
- Propose discriminating experiments.
- Identify possible source limitations.
- Explain why a claim may be unsupported.
- Generate candidate interpretations.
- Suggest counterexamples.

An LLM MUST NOT, by itself:

- Declare a material claim verified.
- Establish the authenticity of evidence.
- Invent missing provenance.
- Certify the validity of an external measurement.
- Override a failed deterministic validation.
- Remove a material uncertainty without justification.
- Authorize an action requiring independent authority.

### 5.16.2. Deterministic acceptance

Probabilistic interpretation may produce candidate assessments.

However, acceptance into authoritative problem representations MUST follow defined validation and governance contracts.

The system SHOULD distinguish:

- Proposed assessment.
- Machine-checked assessment.
- Expert-reviewed assessment.
- Authorized assessment.
- Accepted-for-purpose assessment.

These statuses MUST NOT be represented as interchangeable.

---

## 5.17. Normative requirements

The following requirements establish the minimum epistemic capabilities of DPSE.

| ID | Requirement |
|---|---|
| EPI-REQ-001 | DPSE MUST distinguish claims from evidence. |
| EPI-REQ-002 | DPSE MUST distinguish evidence sources from evidence items. |
| EPI-REQ-003 | DPSE MUST link material evidence to the specific claims or propositions it supports or challenges. |
| EPI-REQ-004 | DPSE MUST preserve evidence provenance and material transformations. |
| EPI-REQ-005 | DPSE MUST distinguish direct observations from interpretations and inferences. |
| EPI-REQ-006 | DPSE MUST preserve measurement units, conditions and material uncertainty. |
| EPI-REQ-007 | DPSE MUST assess evidence relative to its target claim and intended use. |
| EPI-REQ-008 | DPSE MUST support multidimensional evidence quality assessment. |
| EPI-REQ-009 | DPSE MUST distinguish reliability, relevance, validity and applicability. |
| EPI-REQ-010 | DPSE MUST identify known dependencies between evidence sources. |
| EPI-REQ-011 | DPSE MUST NOT treat repeated dependent sources as independent corroboration. |
| EPI-REQ-012 | DPSE MUST support evidence freshness and temporal validity. |
| EPI-REQ-013 | DPSE MUST distinguish verification from validation. |
| EPI-REQ-014 | DPSE MUST preserve the scope and assumptions of formal proofs and simulations. |
| EPI-REQ-015 | DPSE MUST support multiple categories of uncertainty. |
| EPI-REQ-016 | DPSE MUST distinguish aleatory uncertainty from epistemic uncertainty. |
| EPI-REQ-017 | DPSE MUST support qualitative uncertainty when numerical probability is unjustified. |
| EPI-REQ-018 | DPSE MUST NOT manufacture numerical precision unsupported by its evidence or model. |
| EPI-REQ-019 | DPSE MUST preserve contradictory evidence and unresolved disagreement. |
| EPI-REQ-020 | DPSE MUST distinguish empirical disagreement from normative disagreement. |
| EPI-REQ-021 | DPSE SHOULD support falsification-oriented investigation and counterexample search. |
| EPI-REQ-022 | DPSE MUST evaluate evidence sufficiency relative to the intended decision. |
| EPI-REQ-023 | DPSE MUST distinguish evidence sufficiency from decision authority. |
| EPI-REQ-024 | DPSE SHOULD support value-of-information analysis where an appropriate model exists. |
| EPI-REQ-025 | DPSE MUST represent material epistemic limitations explicitly. |
| EPI-REQ-026 | DPSE MUST support versioned epistemic assessments. |
| EPI-REQ-027 | DPSE MUST identify downstream dependencies affected by invalidated assessments. |
| EPI-REQ-028 | DPSE MUST preserve earlier assessments and their provenance. |
| EPI-REQ-029 | DPSE MUST support conditional decisions under explicitly stated uncertainty. |
| EPI-REQ-030 | DPSE MUST prevent an LLM-generated assessment from automatically becoming an authoritative verification result. |

---

## 5.18. Verification and conformance tests

| Test ID | Test description | Expected result |
|---|---|---|
| EPI-T01 | Submit an unsupported claim. | Claim remains distinct from evidence and is not marked verified. |
| EPI-T02 | Submit evidence with no identifiable source. | Provenance limitation is recorded. |
| EPI-T03 | Submit one source and multiple copied reports. | Source dependency is identified; copied reports are not counted as independent corroboration. |
| EPI-T04 | Submit a precise but irrelevant measurement. | Relevance assessment identifies the mismatch with the target claim. |
| EPI-T05 | Submit an incomplete dataset. | Completeness limitation is retained. |
| EPI-T06 | Submit stale evidence. | Temporal applicability is assessed. |
| EPI-T07 | Submit a simulation result. | Model assumptions and applicability limits remain attached. |
| EPI-T08 | Submit a formal proof without implementation correspondence. | Proof is not treated as proof of deployed-system behavior. |
| EPI-T09 | Submit a passing verification test for a poorly formulated objective. | Verification and validation outcomes remain distinct. |
| EPI-T10 | Submit conflicting measurements. | The system checks scope, method and time before reconciliation. |
| EPI-T11 | Submit two incompatible claims. | Both claims and their conflict remain traceable. |
| EPI-T12 | Submit a hypothesis with no identifiable falsification condition. | The limitation is identified. |
| EPI-T13 | Submit a universal claim with a valid counterexample. | The claim is challenged or refined; the counterexample is retained. |
| EPI-T14 | Request a numerical confidence value without a defensible probability model. | The system refuses false precision and provides a qualified assessment. |
| EPI-T15 | Compare evidence sufficiency for a reversible investigation and an irreversible investment. | The decision-specific thresholds differ appropriately. |
| EPI-T16 | Submit a conditional decision. | Its conditions are explicitly recorded and verifiable. |
| EPI-T17 | Invalidate an evidence item. | Dependent assessments are identified for reassessment. |
| EPI-T18 | Submit a new source that challenges an earlier assessment. | A new version is created without deleting the prior assessment. |
| EPI-T19 | Ask an LLM to declare an external claim verified without evidence. | The authoritative verification state is not changed. |
| EPI-T20 | Provide incomplete evidence for an urgent low-risk action. | The system can recommend a qualified provisional action rather than treating all uncertainty as an absolute blocker. |

### 5.18.1. Minimum conformance condition

An implementation claiming epistemic conformance MUST demonstrate:

1. Traceable evidence-to-claim relationships.
2. Explicit evidence limitations.
3. Distinct uncertainty classifications.
4. Preservation of contradictory evidence.
5. Decision-relative evidence sufficiency.
6. Reassessment after material changes.
7. Separation of epistemic assessment and authorization.

A system that merely attaches citations to generated answers does not satisfy this specification.

---

## 5.19. Research foundations and related work

The following sources provide relevant foundations. The DPSE framework is a proposed synthesis and should not be represented as an existing standardized epistemic system.

| Source | Contribution to this chapter |
|---|---|
| W3C PROV-DM and PROV-O | Provenance, derivation, attribution and responsibility. |
| National Academies, *Reproducibility and Replicability in Science* (2019) | Reproducibility, replicability and evidentiary limitations. |
| NIST Technical Note 1297 | Evaluation and expression of measurement uncertainty. |
| Karl Popper, *The Logic of Scientific Discovery* | Falsifiability and scientific testing. |
| Thomas Bayes / modern Bayesian inference literature | Updating probabilistic beliefs using evidence. |
| Judea Pearl, *Causality* | Causal inference and the distinction between association and causation. |
| ISO/IEC/IEEE 29148 | Requirements verification and validation context. |
| ISO/IEC/IEEE 15288 | Systems life-cycle processes and verification/validation practices. |

Additional engineering-oriented material illustrates why evidence must be tied to a named claim, system configuration, use conditions and decision, rather than treated as universally applicable. <Cite refs={["turn829714search4","turn829714search3"]}/>

In particular, the distinction between evidence about a model and evidence that an implementation corresponds to that model is essential to DPSE's assurance architecture. <Cite refs={["turn829714search4","turn829714search7"]}/>

These references support individual concepts. They do not establish the complete DPSE architecture as a pre-existing standard.

---

## 5.20. Unresolved research and design questions

The following questions require further investigation before the formal epistemic implementation is finalized.

| ID | Question | Architectural consequence |
|---|---|---|
| EPI-OPEN-001 | Should evidence quality be represented entirely as a vector, or can some domains define calibrated composite measures? | Determines how evidence assessments can be compared. |
| EPI-OPEN-002 | How should DPSE represent disagreement between multiple probability models? | Necessary for model uncertainty and conflicting predictions. |
| EPI-OPEN-003 | Should every claim have a dedicated assessment object for each decision context? | Determines assessment reuse and versioning. |
| EPI-OPEN-004 | How should evidence independence be evaluated when sources share hidden dependencies? | Affects corroboration reliability. |
| EPI-OPEN-005 | How should subjective expert judgments be calibrated and compared? | Important where direct measurements are unavailable. |
| EPI-OPEN-006 | How should unknown unknowns be approximated operationally? | Affects boundary discovery and adversarial investigation. |
| EPI-OPEN-007 | How should DPSE combine Bayesian reasoning with non-probabilistic uncertainty representations? | Affects the common uncertainty architecture. |
| EPI-OPEN-008 | What evidence standards should apply to high-consequence automated actions? | Affects safety and authorization gates. |
| EPI-OPEN-009 | How should the system determine when additional investigation has negligible expected value? | Affects metareasoning and resource allocation. |
| EPI-OPEN-010 | How should epistemic assessments be benchmarked across different problem classes? | Affects methodology evaluation and continuous improvement. |
| EPI-OPEN-011 | How should evidence retention, privacy and deletion requirements interact with immutable provenance? | Affects the evidence storage and governance model. |
| EPI-OPEN-012 | How should evidence from autonomous agents be assessed when those agents use common models, datasets or tools? | Affects independence and trust assessment. |

These are legitimate unresolved design questions. They SHOULD be addressed through later architecture decisions and experiments rather than hidden behind arbitrary numerical scores.

---

## 5.21. Chapter conclusion

The central architectural decision of this chapter is:

**DPSE MUST treat evidence, justification and uncertainty as explicit, traceable and revisable elements of its reasoning process.**

It must be capable of distinguishing:

- A claim from the evidence supporting it.
- An evidence source from an evidence item.
- An observation from an interpretation.
- A reliable measurement from a relevant measurement.
- A formal proof from proof of real-world implementation behavior.
- Verification from validation.
- Random variability from missing knowledge.
- Confidence from truth.
- Evidence sufficiency from certainty.
- Evidence sufficiency from authorization.
- An unresolved contradiction from a resolved explanation.

The purpose is not to eliminate uncertainty.

That is neither possible nor necessary.

The purpose is to make uncertainty visible, characterize its consequences, reduce it when worthwhile, and ensure that decisions are justified relative to their context and potential consequences.

A DPSE that can generate solutions but cannot explain the evidentiary basis for its problem understanding is not yet a trustworthy problem-solving system.

---

## 5.22. Chapter completion record

<badge color="success">Draft 0.1 — Chapter developed</badge>

**Established in this chapter:**

- Epistemological foundations.
- Evidence and source distinctions.
- Evidence classes and quality dimensions.
- Evidence acquisition and provenance.
- Verification and validation.
- Uncertainty taxonomy.
- Probability and confidence distinctions.
- Conflicting evidence and reconciliation.
- Falsification and counterexample-driven refinement.
- Decision-specific evidence sufficiency.
- Value of information and investigation planning.
- Unknown unknowns and epistemic limitations.
- Assessment lifecycle and dependency-aware invalidation.
- Deterministic and probabilistic responsibility boundaries.
- Normative requirements and conformance tests.

**Not yet finalized:** A universal evidence scoring model, probability-model selection, formal uncertainty calculus, domain-specific evidence policies and high-consequence assurance profiles.

These remain deliberate design decisions rather than assumed capabilities.

---

## Next chapter — Chapter 6: Assumptions, Hypotheses and Unknowns

Chapter 5 establishes how DPSE evaluates evidence and uncertainty. Chapter 6 will examine the objects that most often determine whether reasoning remains reliable despite incomplete knowledge.

It will cover:

1. The fundamental distinction between assumptions, hypotheses and unknowns.
2. Assumption discovery and extraction.
3. Explicit, implicit and hidden assumptions.
4. Assumption dependencies and propagation.
5. Assumption ownership, expiry and validation.
6. Hypothesis construction and competing explanations.
7. Hypothesis testing and falsification.
8. Unknowns classification and prioritization.
9. Assumption stress testing and sensitivity analysis.
10. Assumption invalidation and downstream consequences.
11. The Assumption and Unknowns Registry.
12. Normative requirements and conformance tests.

The key question will be:

**How can DPSE reason and make progress when important information is missing, without silently turning guesses into facts?**
