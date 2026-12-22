# Map: TaskSpec, one contract for every unit of work

Label: wayfinder:map · Task: local:66ef65 (project dots) · Tracker: local markdown in `docs/taskspec/`, branch `wayfinder/taskspec`, one PR when the map closes

## Destination

A ratified TaskSpec design and a working validator. The design covers the vocabulary, the
schema, subtypes, the hierarchy above a Task, impact/risk/priority scoring, and one task system
that replaces today's separate trackers. The validator checks a TaskSpec deterministically. It
also estimates the TaskSpec's size, cost and scores, and dry-runs its Task-level tests.
Acceptance: it flags today's 7 failed delegate specs as unfit and passes a rewrite of each.

## Notes

- Problem statement, in the user's words: [00-problem.md](00-problem.md). Its 12 properties are
  hypotheses to test, not requirements.
- Domain: one contract shared by the user, Claude and delegated cheap models for every unit of
  work, code and non-code. Vocabulary: `GLOSSARY.md` beside this file (created when the first
  term is settled).
- Every grilling ticket loads the grilling and domain-modeling skills. Research tickets load
  research.
- Questions go to the user through AskUserQuestion, recommended answer first. One ticket per
  sitting.
- **Execution override:** the destination includes a working validator, so this map carries
  building it. Build tickets graduate from the fog once the validator ticket is resolved. The
  override also covers the experiment harness, suite and nightly loop (tickets 22, 23, 25).
- The earlier work-factory map (`docs/work-factory/`) is **evidence only**. Its decisions
  (harness rules, cheap-agent tier, ratchet, context packs) are open to re-derivation here.
- Scope of the base TaskSpec: generic by design. Subtypes specified and validated here: code
  (e.g. feature, fix) and three non-code kinds (ops runbook, sales/marketing, personal admin).
- Authoring: Claude drafts TaskSpecs from the user's intent, and TaskSpecs are decomposed from
  the level above (Goal, Sprint). The validator checks both; the user approves.
- One task system: dots-task, its ERP link, company work, local work and taskwarrior become one
  system inside the factory. Designing that is in this map.
- References: this map defines only the reference **slot** in the schema. Resolution, expiry
  and drift belong to the separate reference-layer map.
- Research runs only after the grilling tickets it depends on (the user's order: doubts first,
  then research). Sources: Reddit, Hacker News, X, Quora, Medium, dev.to, GitHub, papers, search
  engines, current software-factory patterns; Exa and web fetch.
- Public repo: no company, host or person names, IPs or secrets in anything here. The failed
  specs stay private in `.scratch/taskspec/evidence/` (git-excluded); only anonymised findings
  are written here.

## Decisions so far

<!-- one line per resolved ticket: [title](issues/NN-slug.md): gist -->
- [Which controlled languages and fixed vocabularies exist across disciplines?](issues/20-controlled-languages.md): 41 systems; three layers recur (closed word list, clause templates, deterministic checker), growth gated by a human approver. Borrow: RFC 2119 verbs, STE dictionary + "use X", EARS templates, a register with stable IDs. Detail: research/20-controlled-languages.md
- [How are TaskSpec ideas tested scientifically, and what makes an idea win?](issues/21-experiment-method.md): pre-registered arms vs a free-text baseline on a growing suite with a held-out split; win = +10 pts held-out, CI > 0, cost ≤ +20%, replicates on a 2nd tier; ≤ $5/round, nightly unattended, starts after 01-03. Detail: experiments/PLAN.md

- [What is a Task, and what is a TaskSpec?](issues/01-what-is-a-task.md): a Task is the smallest
  independently verifiable complete outcome, with exactly one named parent; a TaskSpec is its
  contract, revisable while the Task endures; a Run is one attempt. `dots-task` records are
  Tasks without specs. Property 10 drops to a reference slot. Determinism, executor variance,
  the non-code atom and steps are deferred to experiment. Terms: GLOSSARY.md

- [What must every TaskSpec state?](issues/02-what-a-taskspec-states.md): eight required fields
  (id+hash, parent, outcome, assets, base, tests, boundary, size) plus optional human-needs;
  closed schema; tests must fail at the base; estimates are the validator's output, never the
  author's; size in the spec, budgets on the Run; write scope separate from read scope. Assets
  vs reference slots goes to ticket 27, tracker links to ticket 28.

- [How does the fixed vocabulary work?](issues/07-fixed-vocabulary.md): one append-only
  register of terms and approved words, GLOSSARY.md generated from it; governs the controlled
  slots only; clause templates for states and tests; MUST and MUST NOT the only obligation
  verbs; unapproved word fails with its replacement named; growth is Claude proposing and the
  user approving; seeded by harvesting the bench and failed specs.
- [Why did the delegate runs fail?](issues/14-why-delegates-failed.md): 7 lineages; the v1
  design catches 3, partly catches 3, misses 1. Size is the strongest predictor; no Run broke
  scope. Ten remaining gaps, filed as notes on tickets 02, 04, 05, 13 and 26. Detail:
  research/14-why-delegates-failed.md
- [Reference management prior art](issues/27-reference-management-prior-art.md): one `ref` type
  (kind, locator, immutable pin) in two roles, read-only refs and assets; borrow immutable
  pins, a closed kind vocabulary, canonical-form hashing and re-resolve drift checks; leave
  AST drift classification to the reference-layer map. Detail: research/27-reference-management.md

- [What is the hierarchy above a Task?](issues/08-hierarchy-and-dependencies.md): every level
  carries a spec in the same schema as a different subtype, and only a Task is dispatched;
  four edge types (blocks, supersedes, duplicates, relates-to) with blocks acyclic; effort
  share and unblocked share are computed, and effort share is explicitly not progress; size is
  measured weight priced per tier in tokens, never money. The level set itself goes to ticket 30.
- [Which notation can express a TaskSpec?](issues/15-notation-options.md): no single notation
  does both jobs; a typed closed record with controlled-English slots inside it, checked by a
  clause parser plus register lookup. Pydantic-to-JSON-Schema ranked first, CUE second.
  Detail: research/15-notation-options.md
- [How is agent work estimated before it runs?](issues/16-estimating-agent-work.md): a
  reference-class lookup over past Runs with support labels, not a model; the ledger needs
  spec features and typed stop reasons before it can fit anything. Detail: research/16-estimating-agent-work.md
- [What prior art exists for work contracts?](issues/19-prior-art-sweep.md): nobody enforces
  size or ambiguity; copy the pinned-base and must-fail-then-pass shape; the enforcement ideas
  are unproven and become arms. Detail: research/19-prior-art-sweep.md
- [How do others run experiments on specs?](issues/24-experiment-prior-art.md): the suite is
  underpowered for its own +10 bar; seven changes required before round 1, recorded in
  experiments/PLAN.md. Detail: research/24-experiment-prior-art.md
- [Can the rest of RFC 2119 be verified?](issues/29-verifying-rfc2119-words.md): no, drop all
  five with a named replacement each; MAY is unnecessary under default-deny; stop reasons stay
  at eight. Detail: research/29-verifying-rfc2119-words.md

- [Which notation does a TaskSpec use?](issues/06-notation.md): YAML on disk, two layers
  (typed closed record with controlled-English slots inside), subtypes add and narrow only,
  one deterministic spec-to-prompt renderer. The layer-1 language and schema tool go to ticket 32.
- [Which priority models exist?](issues/17-priority-models.md): ordinal arithmetic forbidden;
  lookup-table tiers plus lexicographic sort keys, priority flowing up blocks edges as a max;
  risk sets the allowance, never the rank; the output is a tier and a queue position, not a
  score. Detail: research/17-priority-models.md
- [What sits above a Task?](issues/30-level-set.md): one recursive WorkItem with a closed type
  registry, an allowed-parent table, a depth cap of 6 and permitted roots. A member-of edge is
  missing from both models: open amendment on ticket 08. Detail: research/30-level-set.md
- [What can impact be grounded in?](issues/31-grounding-impact.md): six grounds (spend at
  stake, time recovered, exposure count, incident evidence, external obligation, derived
  unblocking), taken as a max and never summed; agents may fetch evidence but never author a
  tier; ungroundable work is marked `grounding: none` and gets a fixed appetite.
  Detail: research/31-grounding-impact.md
- [How are impact, risk and priority defined, measured and combined?](issues/09-impact-risk-priority.md):
  four impact levels with a floor nobody authors; risk derived from reversibility and blast
  class, local, never raising rank; a declared tier table over inherited impact and deadline
  class; caps of 3 open P0 and 2 high-risk in flight; mandatory work in its own lane; a 36-cell
  allowance table on the Task's own impact, in tokens; overrides by the principal only, in
  their own field, expiring at 30 days. Derived values are never stored. The J1-J3 numbers go
  to ticket 33.
- [How do TaskSpec subtypes work?](issues/10-subtypes.md): two axes, `type` for the rung and
  `subtype` for the kind; four verbs (add, require, forbid, narrow) and never widen; required,
  exactly one, local and never inherited, with a counted `generic`; one family level, leaves
  only on items; its own append-only registry under the Register's gate; one renderer and one
  output shape; refuse an unknown subtype. Approved words gain a `scope`, amending ticket 07.
  The three non-code atoms go to ticket 34, never by analogy to code.
- [DPSE harvest](issues/08-hierarchy-and-dependencies.md) (2026-12-22): from the DPSE design conversation, folded in: `member-of` and `derived-from` edges with staleness on semantic change (08); obligation as a `mandatory` flag outside tiers (09); register change classes (07); outcome is a state, never an intervention (13); verified / validated / accepted kept apart (fog below). The rest of DPSE is its own work-agnostic map, `docs/dpse/map.md` on branch `wayfinder/dpse`.

- [Which language and schema tool does the factory use?](issues/32-harness-language.md): native and fast on Linux, macOS, Windows, Android, iOS; webview shells out; Python stays a host-only core behind five frozen interfaces, daemon API network-capable and authenticated; native UI chosen after a speed spike (provisional lean Flutter, Qt/QML equal); core port only on a named trigger. Detail: research/32-harness-language.md
- [How do trackers unify and sync?](issues/18-tracker-unification.md): one owner per Task, read-only mirrors elsewhere; reconcile by re-reading and flagging drift, never merging; promote is one ordered operation; 12 gaps in today's flow. Detail: research/18-tracker-unification.md

## Not yet specified

- **Building the validator.** Language, where it runs, how it is invoked (CLI, hook,
  `model-bench delegate` preflight). Build tickets graduate after "What does the validator check,
  and what does it output?".
- **The J1 to J3 numbers.** The scoring rules are settled (ticket 09); the threshold values,
  the root weights and the named constants are not, and the validator cannot score anything
  until they exist: [ticket 33](issues/33-threshold-config.md). Effort share may still be shown
  as effort and never as progress or priority.
- **The non-code subtypes' field sets.** The subtype mechanism is settled (ticket 10) and the
  `ops`, `sales` and `admin` family ids are reserved with no content. Their atoms come from
  evidence, not from analogy to code: [ticket 34](issues/34-non-code-atoms.md). Until it lands,
  only `code-feature`, `code-fix` and `generic` are usable.
- **Migrating existing work.** How today's open dots-tasks, ERP Tasks and taskwarrior items move
  into the one task system, once its shape is known.
- **Where a TaskSpec is seen.** Views for the user (Quickshell, herdr, a page) once the record
  and its scores are defined.
- **Task state and history.** A Task endures while its spec is revised, so it has states and a
  revision history. Neither is specified; graduates once the base field set (ticket 02) exists.
  DPSE harvest (2026-12-22): three separate statuses, never one pass. **Verified**: the gate
  passed, built as specified. **Validated**: the outcome actually holds. **Accepted**: the owner
  accepted it. Implementation done is not outcome achieved. Revisions are immutable;
  `derived-from` drives staleness (ticket 08).
- **Hand-off to the reference-layer map.** The exact interface the reference slot expects, once
  the slot is defined.

## Out of scope

- **The work-intelligence and integration layer** across Linear, GitHub, herdr projects, email
  and Slack, with work classes (planned, unplanned, routine, urgent) and budgets: its own map,
  per the user 2026-12-21. Closed ticket: [Research the work-intelligence and integration
  layer](issues/28-work-intelligence-layer.md). Ticket 12 keeps only the Task record across
  dots-task, the ERP and taskwarrior.

- **The reference layer itself** (resolving references to code with exact accuracy, expiry,
  drift checks, scoped knowledge queries): its own map.
- **TaskSpecs written by hand or by cheap models.** Authoring is Claude from intent, or
  decomposition from above.
