# Proposal: a hierarchical spec taxonomy for the work factory

**Status: UNTESTED SKETCH. Input for adversarial review, not a design to implement.**

Origin: `dev-estate-decom` session, 2026-12-17. Written in about twenty minutes while
planning a decommission, then pulled out of that project because it is factory work, not
decommission work. It has never been compiled, run, or tested against a real task corpus.

> Treat this as raw material. Taking a third of it, inverting a third, and discarding a
> third is the expected outcome. The parts most likely to be wrong are flagged in section 7.

---

## 0. How this came up

The originating project needed ~100 atomic task specs for a one-shot, end-to-end
infrastructure migration with human gates. The first instinct was the obvious pair:
an `ImplSpec` (what to build) and a `TestSpec` (how to prove it).

The owner pushed back on exactly the right point:

> "I realize ImplSpec is very broad and it might not be applicable everywhere, such is the
> case of TestSpec as well. Could we have a hierarchical model where we could have
> inheritance in Specs, and this way we could define everything from project, its goals with
> deterministic outcomes and testable verifiable outcomes, broken down into orchestrated
> sprints for goals, and each sprint could hold orchestrated parallelizable, concurrent task
> executions with checkpoints. A meta and broader system, like a software factory, with
> defined components of the bigger machine. In abstraction it works exactly like a factory,
> with automated quality control and determinism like math and STEM science, and
> research-level isolation and controlled execution. Nothing has space for hallucination or
> confusion. One thing means exactly one thing, so agents can't make any mistakes. Each agent
> is given exactly the tools, the code, the context and knowledge and instruction as much as
> it needs. Testing is isolated from development, with BDD or TDD kind of discipline."

What follows is the first response to that. It has not survived contact with anything.

---

## 1. Four levels, inheritance flows down

| Level | Holds | Count |
|---|---|---|
| 1 Charter | project goal, invariants, prohibitions, the lexicon | exactly one |
| 2 Goal | a verifiable outcome and its oracle | several |
| 3 Stage | an orchestrated concurrent batch, its checkpoint and gate | several per goal |
| 4 Unit | what exactly one agent executes | many per stage |

A child declares `extends: <parent-id>`. Resolution rules, in order:

1. **Scalars**: the child's value wins **only** where the child declares `overrides: [field]`.
   Inheriting a conflicting scalar without declaring the override is a compile error.
2. **Obligation lists** (`invariants`, `prohibitions`): **append-only**. A child can never
   shorten a parent's list.
3. **Authority sets** (`context.may_read`, `context.may_write`, `tools.granted`):
   **intersected** with the parent. A child can only ever narrow.

Rule 3 is the entire safety argument: authority strictly shrinks as you descend, so nothing
acquires reach by nesting deeper. If that rule is wrong the whole structure is wrong.

---

## 2. Fourteen spec kinds

| Kind | Level | Answers | Proposed language |
|---|---|---|---|
| `CharterSpec` | 1 | why the project exists; what is never permitted | EARS |
| `lexicon.yaml` | 1 | what every domain noun means, exactly once | YAML, normative |
| `GoalSpec` | 2 | the outcome, stated as an obligation | EARS |
| `OracleSpec` | 2, 4 | the single deterministic test of "achieved" | predicate DSL |
| `StageSpec` | 3 | what runs concurrently, with what checkpoint | YAML + EARS |
| `GateSpec` | 3 | the packet a human reads, the decision, the signature | EARS |
| `UnitSpec` | 4 | the obligation on one agent (**replaces ImplSpec**) | EARS |
| `ArtefactSpec` | 4 | the deliverable: kind, path, interface, schema | YAML + EARS |
| `ContextSpec` | 4 | exactly what may be read, written, reached | YAML |
| `ToolSpec` | 4 | exactly which tools are granted; all else denied | YAML |
| `BehaviourSpec` | 4 | observable behaviour (**replaces TestSpec**) | Gherkin |
| `VerificationSpec` | 4 | command, expected exit code, literal output predicate | predicate DSL |
| `InvarianceSpec` | 4 | behaviour is unchanged, plus the differential proof | EARS + predicate |
| `RollbackSpec` | 4 | how to undo, or an explicit irreversibility declaration | EARS |
| `RiskSpec` | 4 | blast radius, reversibility, named failure mode | YAML |

The point of splitting this far is that **not every unit needs every kind**. Which are
mandatory is derived mechanically from the unit's `change_type`:

| `change_type` | Required kinds |
|---|---|
| `NEW_ARTEFACT` | Unit, Artefact, Context, Tool, Behaviour, Verification, Rollback, Risk |
| `FIX` | Unit, Context, Tool, Behaviour, Verification, Rollback, Risk |
| `REFACTOR` | Unit, Context, Tool, **Invariance**, Verification, Rollback |
| `CONFIG` | Unit, Artefact, Context, Verification, Rollback, Risk |
| `REMOVAL` | Unit, Context, Tool, Verification, **Rollback OR Gate**, Risk |
| `OWNER_ACTION` | Unit, Gate, Risk, Rollback. No Tool, no Context: no agent touches it |

---

## 3. Role isolation

| Role | Reads | Writes | Never sees |
|---|---|---|---|
| `Specifier` | charter, lexicon, domain | L1-L4 specs | the live system |
| `Verifier-Author` | `BehaviourSpec` only | `VerificationSpec` | the artefact, the implementer's work |
| `Implementer` | Unit, Artefact, Behaviour | the artefact | `VerificationSpec` (read-only at most) |
| `Executor` | everything, read-only | run records | - |
| `Auditor` | everything, read-only | refutations | - |
| `Gatekeeper` | run records, refutations | the human packet | - |

The hard ordering: **`Verifier-Author` runs before `Implementer`, and they never share
context.** The test is derived from the behaviour, not from the solution. That is the
BDD/TDD isolation made structural rather than requested.

---

## 4. Seven determinism rules

1. **Lexicon closure.** Every domain noun in any spec must appear in `lexicon.yaml`. An
   undefined noun fails compilation. This came directly from a real incident in the
   originating project, where two distinct clusters were repeatedly conflated in prose.
2. **No code in specs.** A spec never contains an implementation fragment. It declares an
   `ArtefactSpec`; code lives in the artefact.
3. **Literal expectations.** A `VerificationSpec` states an exact exit code and an exact
   output predicate. "Looks right", "should succeed", "verify manually" are rejected tokens.
4. **One unit, one artefact.** Two deliverables means two units.
5. **Reversibility declared.** Every unit declares `reversible: true|false`. `false` requires
   a `GateSpec`.
6. **No unbounded verbs.** `check`, `ensure`, `handle`, `support`, `properly`,
   `appropriately` are reserved-rejected. The compiler greps for them.
7. **Oracle before work.** A unit cannot enter `in_progress` until its `VerificationSpec`
   exists and has been executed once to prove that it **fails**. A verification that passes
   before the work is a broken verification.

Rule 7 is red-green applied to infrastructure. It is also the rule most likely to be
impractical: plenty of infrastructure checks cannot be made to fail cheaply on demand.

---

## 5. What a gate is

A `GateSpec` is not "ask the owner". It defines:

| Field | Meaning |
|---|---|
| `packet` | the exact evidence assembled and shown, item by item |
| `question` | the single decision, phrased as one question |
| `options` | the permitted answers, enumerated |
| `on_each_answer` | which DAG edge each answer activates |
| `signature` | where the decision and timestamp are recorded |
| `expiry` | how long the approval remains valid |

An agent never infers a gate answer and never proceeds on silence.

---

## 6. Layout

```
<project>/sdd/
  charter.spec.md
  lexicon.yaml
  factory.yaml       roles, tool grants, gate policy, compile rules
  dag.yaml           the graph, single source of truth
  goals/   G-01-....spec.md
  stages/  S-A-....spec.md
  units/   U-A02-....spec.md
  gates/   GATE-A7-....spec.md
  oracles/ O-A02-....spec.md
```

`dag.yaml` is the only place dependencies live. Every other file references node ids. The
index and the rendered graph are generated, never hand-maintained.

---

## 7. Where this is most likely wrong

Listed deliberately, because this is what the review should attack first.

1. **Fourteen kinds is probably too many.** The split was derived from one project's needs in
   one sitting. Several kinds may collapse: `ContextSpec` and `ToolSpec` are both authority;
   `RiskSpec` and `RollbackSpec` are both consequence. A three-kind core with optional
   sections might carry the same information at a fraction of the authoring cost.
2. **Rule 7 may be unaffordable.** Proving an infrastructure oracle fails first is easy for
   "the file does not exist" and very hard for "the cluster is not yet drained". The rule may
   need a declared exemption class, which immediately weakens it.
3. **No compiler exists.** Every rule above is decoration until something enforces it.
   Estimated smallest honest version: ~300 lines of Python over the spec tree checking
   lexicon closure, banned verbs, required-kinds-by-change-type, DAG acyclicity, and
   authority narrowing. Until that exists, none of this has been tested in any sense.
4. **The predicate DSL is unspecified.** Sketched as
   `RUN <cmd> EXPECT exit == 0 AND stdout MATCHES <regex> WITHIN <duration>`, but never
   written down properly. This must be frozen before any corpus is authored, or the corpus
   will drift into prose.
5. **Oracles for `OWNER_ACTION` are unsolved.** A human step has no command. The sketch says
   the oracle should be an observable after-state rather than a confirmation (for a server
   power-off: the management plane reports it disconnected and the port stops answering, not
   that someone says they pressed the button). That is right in principle and may be
   unworkable for actions with no observable, such as a vendor contract cancellation.
6. **Authoring cost is unmeasured.** ~100 units x up to 8 sections is a very large corpus. If
   the per-unit authoring cost exceeds the per-unit execution cost, the factory is a loss.
   Nobody has measured this. It is the single number most worth getting before committing.
7. **Inheritance may be over-engineered.** Three resolution rules, two of them
   direction-specific, is a lot of machinery to hold in your head. Flat specs with explicit
   repetition may well beat it in practice, and would certainly be easier to review.
8. **It has never been tested against a non-infrastructure task.** The whole taxonomy was
   derived from a migration with hard gates and irreversible steps. It may fit ordinary
   feature work badly.

---

## 8. What is asked of the factory project

Not "implement this". Specifically:

- Attack section 7 first. Several of those are probably fatal.
- Check it against `docs/work-factory/issues/14-factory-charter.md` and the existing
  `docs/taskspec` work, which predate this and may already answer some of it.
- Measure the authoring cost before anything else. Item 7.6 decides whether this is worth
  having at all.
- Keep, invert or discard freely. Nothing here is load-bearing for the originating project,
  which is proceeding with its existing plain-markdown runbooks.
