# The level set above a Task: fixed ladder or one recursive node

Research note for ticket 30. Bracketed numbers `[n]` point to the Sources list.
Date of research: 2026-12-21. Anything not verified is marked "unverified".
Local evidence is counts only. No item titles, names or identifiers from private trackers appear here.

---

## TL;DR

1. **Recommendation: one recursive `WorkItem`** with `type`, one `parent`, its own spec. Only type `task` is dispatched.
2. **Keep the ladder as a validator profile, not as storage.** A table of allowed parent types per type gives the ladder's discipline without the ladder's schema.
3. **Neither model fixes the biggest local problem.** 21 of 60 sampled items sit in two groupings at once (a project and a wave). A single parent cannot hold that. Both models need a non-parent membership edge.
4. **The recursive model's edge is smaller than argument suggests.** In the sample, 4 of 60 items (7%) need recursion or a new type that a ladder cannot give. The rest of the gap is policy (orphans) or shared (two parents).
5. **Public evidence on how often work refuses a rung does not exist in what I found.** Say so; do not infer a rate.

---

## 1. Part 1: what the literature and tools show

### 1.1 OKRs: a tree where the middle layers are the failure

| Finding | Source |
|---|---|
| re:Work sets no fixed number of levels; "how many levels of team OKRs" is left to each organisation | [1] |
| re:Work wants a mix of top-down and bottom-up; "not every organizational OKR needs to be reflected in every team OKR", but each team OKR should connect to at least one | [1] |
| Cascading criticism: each layer waits for the layer above, so teams may set goals well into the year; needs central software and a person to chase updates | [2] |
| Study of one large software company (47 interviews, survey of ~4,000 with 512 replies): setting OKRs was the most reported challenge; over half of managers were "not very effective" at turning OKRs into team goals; 76% did not know how to find other teams' goals; 12 different tools in use | [3] |

Reading for TaskSpec:

1. OKR practice moved from a strict cascade to alignment links. A node needs a connection upward, not a mandatory rung per level [1].
2. The failure sits in translating a goal one level down. That is a decomposition problem, not a level-naming problem [3].
3. [3] is one company and self-reported; its authors say it may not generalise.
4. I did not verify what Doerr's book says about cascades (search found only secondary commentary). Unverified.

### 1.2 Work breakdown structures

| Finding | Source |
|---|---|
| 100% rule: the WBS holds 100% of the scope; children of a parent sum to 100% of it; no overlap between elements | [4][5] |
| Define elements by outcome, not action; action-based elements break the rule | [4] |
| WBS dictionary: a document that details each element (scope, milestones, owner, resources, acceptance criteria) | [4][5] |
| Depth: the PMI standard fixes no number of levels, "appropriate for effectively managing the project" | [5] |
| Depth in practice: "two to four levels will suffice" for most projects; three minimum; extra levels only for high cost or high risk; examples reach 5 (software) and 7 (fire-control) | [4] |
| An 80-hour limit on the lowest activity is a rule of thumb | [4] |

Reading for TaskSpec:

1. The WBS is recursive by nature. The standard sets no ladder; element names are free and the dictionary gives each element its meaning [4][5]. That is the recursive model with a spec per node, which ticket 08 already chose.
2. The 100% rule is a validator rule that holds under either model: children's scope is the parent's scope. It also matches the "denominator coverage" honesty rule in ticket 08.
3. I found no published critique of the 100% rule in these sources. The Wikipedia article has no criticism section and does not discuss agile or uncertain work [4]. A critique may exist elsewhere. Unverified.

### 1.3 Trackers: ladders with a configurable top

| Tool | Hierarchy | What it does when work does not fit | Source |
|---|---|---|---|
| Jira | Epic, Story, Sub-task by default; Premium adds levels above Epic | Levels above Epic are admin-defined; below Epic they are not; changes apply instance-wide and "can affect existing parent and child relationships" | [6][7] |
| Azure Boards | Basic: Epic, Issue, Task. Agile and Scrum: Epic, Feature, Story/PBI, Task | Add portfolio backlog levels if "more than two or three backlog levels" are needed; base process cannot be changed after project creation | [8] |
| GitHub | Sub-issues nest to eight levels, up to 100 per parent | The tool is recursive with a depth cap; no named levels | [9] |
| Linear | Parent and sub-issues; Initiative and Project above | Depth limit not stated on the page I fetched. Unverified | [10] |

Reading for TaskSpec:

1. Every mature ladder tool ended up with an escape: a configurable top (Jira, Azure) or plain recursion with a cap (GitHub) [6][8][9].
2. Changing a ladder later is a known-risky migration in Jira: the hierarchy is instance-wide and can break existing links [6][7].
3. Azure's guidance ("more than two or three backlog levels") points at where teams stop: shallow [8].
4. I found no study that counts how often work is forced onto the wrong rung. The Jira dataset papers exist [11] but I did not find a parent-link or depth statistic in them. Unverified; see section 4.

### 1.4 Recursive and self-similar task models

| Model | How it nests | Dependencies | Source |
|---|---|---|---|
| Taskwarrior | Dotted project names give hierarchy; `depends:` is a separate DAG edge | `depends` means "id1 and id2 should be completed before this task" | local man page, task 3.5.0 (web docs returned 404) |
| Org-mode | Headline depth set by star count; no general depth limit stated | via add-ons (not checked) | [12] |
| OmniFocus | Action groups may sit inside action groups; each group is sequential or parallel | order inside the container | [13] |
| TaskPaper | indentation tree | - | nothing found. Unverified |

Reading for TaskSpec:

1. Personal-task tools converge on one node that nests, with the container's own type (sequential or parallel) deciding behaviour [13]. That is the `type` field.
2. Taskwarrior separates grouping (project string) from ordering (`depends`). That is ticket 08's split of parent from the four edge types.

### 1.5 Hierarchical planning in AI

| Finding | Source |
|---|---|
| HTN planning has two kinds of task: primitive (executable, like a classical action) and compound (abstract, decomposed by methods) | [14][15] |
| One task network can hold both kinds; HDDL is the standard input language for the 2020 competition track | [14] |
| HTN is strictly more expressive than STRIPS, undecidable in the general case; restricted forms are decidable | [15] |
| ADaPT decomposes a sub-task further only when the executor fails, so depth follows task difficulty and model capability; gains up to 28.3, 27 and 33 points on three benchmarks | [16] |

Reading for TaskSpec:

1. HTN is the recursive model: one node concept, a type that says compound or primitive, and only primitive tasks execute [14][15]. TaskSpec's `task` versus everything else is the same split.
2. ADaPT is the strongest fit for the cheap-agent goal. Depth is not fixed by the schema; it follows what the executor can do [16]. A fixed ladder would hard-code a depth the executor has to match. A recursive tree lets a weak executor get one more level of decomposition.
3. The undecidability result is about planning with free-form methods. It is not a warning about a tree with a closed type set. Do not cite it as a risk here.

---

## 2. Part 2: local evidence

Read-only. Sources present and read: the `dots-task` store (a taskwarrior database, pending items), the TaskSpec tracker, the work-factory tracker, and one untracked taxonomy proposal. Taskwarrior data is the same store as the dots-task data, not a second source. No other tracker data was present.

### 2.1 The corpus

| Source | Items | Open |
|---|---|---|
| `dots-task` pending items | 441 | 441 |
| TaskSpec tracker tickets | 31 | 17 (16 open, 1 claimed) |
| Work-factory tracker tickets | 24 | 0 (all resolved) |
| Taxonomy proposal | 1 document | - |

Origin of the 441: 208 created by sessions, 141 from a lane import, 74 mirrored from code-host items, 18 from the ERP.

### 2.2 How the existing data already expresses hierarchy

The corpus carries hierarchy in five different ways at once. No level set was ever enforced.

| Mechanism | Items using it |
|---|---|
| Project string, flat | 208 |
| Project string, dotted three parts (root, domain, topic) | 141 |
| No project at all | 92 |
| Wave tag (a time phase shared across domains) | 141 |
| Queue tag (waiting-on-owner groupings) | 110 |
| Explicit parent reference | 16 |
| Task id cited in the description (an implicit link to an ERP task) | 200 |

### 2.3 Depth, skipped rungs, two parents (all 441, mechanical)

| Measure | Result |
|---|---|
| Deepest stored hierarchy | 4 levels: lane root, domain, topic, task |
| Explicit parent chains | 13 items one level deep, 1 item two levels deep, 2 unresolved |
| Longest `blocks`-style chain | 9 items (an ordering edge, not parentage) |
| Items populating any of the six rungs above Task | 349 of 441 |
| Items populating all six | 0 |
| Items with no rung at all | 92 (21%) |
| Items in two stored groupings at once (project plus wave) | 141 |
| Items with a project and an explicit parent | 16 (14 resolve to a listed item) |
| Task numbers cited by more than one item | 13 of 179 |
| Task numbers appearing under more than one origin (same work, two trackers) | 9 |

The ladder's names do not even agree inside this repo:

1. The problem statement lists eight names (company, domain, project, sub-project, goal, sprint, outcome, KPI).
2. The untracked taxonomy proposal uses four levels: charter, goal, stage, unit.
3. The trackers use two: map, ticket.

### 2.4 Sample classification (60 items, seeded random draw from the 441)

Each item was classified by hand. Test applied: could the item and its real grouping be placed on the ladder (company, domain, project, sub-project, goal, sprint, task) with one unambiguous parent and no distortion?

| Result | Count of 60 |
|---|---|
| Fits the ladder cleanly | 20 |
| Needs an escape hatch under the fixed ladder | 40 (67%) |
| Has two plausible parents | 28 (47%) |
| Has no plausible parent | 15 (25%) |
| Has exactly one plausible parent | 17 (28%) |

Why the 40 need a hatch, and whether the recursive model removes it:

| Reason | Count | Fixed ladder | Recursive WorkItem |
|---|---|---|---|
| Two groupings at once: a project and a wave (cross-cutting phase) | 21 | needs a hatch | **also needs one**: a tree has one parent. Needs a membership edge. |
| No parent at all: loose chore or mirrored code-host item | 15 | needs an inbox rung or a null parent | solved if root items are allowed; a ladder could allow it too. Policy, not model. |
| A task hanging off another task (a review of a change) | 2 | no rung for task-under-task | solved: allow `task` parent type `task`, or type `review` |
| A phase: scope-bounded stage that is not a sprint | 1 | no rung | solved: add type `phase` |
| A bundle of several tickets as one item | 1 | no rung | solved: add type `batch` |

Summary for the choice between models:

1. **4 of 60 (7%)** are solved only by recursion plus a type registry.
2. **15 of 60 (25%)** are solved by letting a root item have no parent. Either model can allow that.
3. **21 of 60 (35%)** are solved by neither. They need a second edge. Ticket 08's four edge types do not include membership; `relates-to` carries no semantics.

Sampling limits: one draw of 60 from one person's open work, classified by one reviewer. The sample is skewed towards infrastructure and decommission work. Treat the percentages as indicative; the counts are exact for this draw.

### 2.5 The trackers

TaskSpec open tickets (17) by type: 9 grilling (the output is a decision), 4 research, 3 task, 1 prototype.

| Observation | Why it matters |
|---|---|
| The map is both the project and the goal: it carries a destination, a notes section and a parent task | One object on two rungs. A ladder has to pick one or split it into two records that say the same thing. |
| 9 of 17 open tickets are decisions, not executable work | They are neither a rung nor a dispatchable Task. They need a `type`, and the executor is the person. |
| One ticket is blocked by ten others and gates the build | An integrator or milestone. Not a rung. |
| The map text names a separate map for another layer | A map nested next to a map. The structure is already recursive. |
| Hierarchy depth is two (map, ticket); three with the task that tracks the map | Matches the shallow depth seen in the trackers in 1.3 |

### 2.6 What I could not measure

1. How often a level is skipped for completed work: only open items were read; the completed store was not sampled.
2. Whether the lane import reflects a deliberate ladder. It looks like one (domain and topic) with a wave on top, but the intent is not recorded.
3. Any external rate, see section 4.

---

## 3. Recommendation, ranked

| Rank | Option | Verdict |
|---|---|---|
| 1 | One recursive `WorkItem` (`type`, one `parent`, own spec), a closed type registry, an allowed-parent table per type, a depth cap, and a separate membership edge | **Choose this** |
| 2 | Recursive storage with the six-rung ladder enforced as a validator profile | Same storage as rank 1. Fine as a default profile, not a separate model. |
| 3 | Fixed ladder stored as level numbers or per-level tables | Not recommended |

Evidence behind rank 1:

1. Every tool studied ended up recursive or with a configurable top [6][8][9][12][13].
2. WBS practice is recursive with a dictionary per element and no fixed names [4][5].
3. HTN and ADaPT are the same shape: one node, a primitive-or-compound type, execute only primitives; depth follows the executor [14][15][16].
4. The local data uses five mechanisms and no ladder, and the repo's own docs disagree on the ladder (8, 4 and 2 levels), see 2.3.
5. 7% of the sample needs a new type a ladder cannot give (2.4). A small number, but the cost of being wrong is a schema migration, not a field.

What the evidence does not support: a claim that the ladder "breaks half the work". The split by cause in 2.4 shows most hatches come from policy (orphans) or a second grouping, and the recursive model does not fix the second.

### 3.1 Guard rails the recursive model needs

1. **Closed type registry.** The set of `type` values is a controlled vocabulary under ticket 07's rules. A new type is a vocabulary change, gated.
2. **Allowed-parent table.** Each type lists the types it may sit under. This is the ladder, as data. `task` may not have children of non-task types unless the table says so.
3. **Depth cap.** Start at 6; observed depth is 4 locally and WBS practice is 2 to 4, up to 7 in extreme cases [4]. GitHub caps at 8 [9].
4. **Only `task` is dispatched.** The validator rejects a dispatch of any other type.
5. **Membership edge.** Add a fifth edge type, `member-of`, for cross-cutting groupings (waves, queues). It carries no parenthood and no share arithmetic. Share is computed over the parent tree only. Cost: one more edge in the ticket 08 table.
6. **Root items allowed**, with a flag the validator reports as "unparented, N items". Do not hide them in an inbox rung.

---

## 4. Evidence gaps

1. **How often real work refuses a fixed rung.** No study found. The nearest is dataset papers on public Jira projects [11], which I did not find a parent-link statistic in. A mining study on the sub-task or parent-link fraction could be run later; unverified that one exists.
2. **Failure reports on level-set changes.** Only vendor documentation warns about it [6][7]. No incident reports found.
3. **WBS critique.** None found in the sources read.
4. **OKR cascade at the originating company.** Only secondary commentary found.
5. **TaskPaper.** Nothing found.

---

## 5. Cost of each model

### 5.1 Maintenance

| Cost | Fixed ladder | Recursive WorkItem |
|---|---|---|
| Schema | one record shape per level, or a level field; rules per rung | one record shape |
| Validator rules | one rule set per rung | one rule set plus the allowed-parent table |
| Authoring | author must pick a rung; a wrong pick is a validation failure | author picks a type; the table limits the choices |
| Reporting | shares are easy, level names are stable in reports | shares need a walk over a tree of variable depth |
| Drift | rungs fill with items that fit none (the local 21% orphan rate suggests it) | type sprawl; mitigated by the closed registry |
| Cognitive load | high at the top, low below | lower overall; the type name carries the meaning |

### 5.2 What breaks when a new level is needed

1. **Fixed ladder.** Every item below the new rung changes its parent chain. IDs, reports and the validator change. Jira shows the shape: levels are instance-wide and a change "can affect existing parent and child relationships" [6][7]. Azure does not allow changing the base process after creation [8].
2. **Recursive.** Add one value to the type registry and its row in the allowed-parent table. Existing items stay valid. Items that should move are re-parented one at a time. No schema change.

### 5.3 Cost of changing the answer later

1. **Start recursive, later want a ladder:** add the ladder as the allowed-parent table and run it as a lint. Existing data is a valid subset if it already followed the profile. Cheap.
2. **Start with a ladder, later want recursive:** every record carries a level number or a rung-specific shape, and every consumer reads it. A migration across storage, validator and reports. Expensive.
3. The asymmetry is the argument. If storage is `type` plus `parent`, the ladder is a rule that can be added or removed without touching data.

---

## Sources

1. Google re:Work, "Set goals with OKRs". https://rework.withgoogle.com/intl/en/guides/set-goals-with-okrs (fetched 2026-12-21)
2. Greg Bayer, "Cascading OKRs: more trouble than it's worth", Mind the Product. https://www.mindtheproduct.com/cascading-okrs-more-trouble-than-its-worth/
3. "Objectives and Key Results in Software Teams", arXiv 2311.00236. https://arxiv.org/abs/2311.00236 (single company, self-reported)
4. Wikipedia, "Work breakdown structure". https://en.wikipedia.org/wiki/Work_breakdown_structure (secondary; no criticism section)
5. PMI, Practice Standard for Work Breakdown Structures. https://www.pmi.org/learning/library/practice-standard-work-breakdown-structures-8063 (search snippet; full standard not read)
6. Atlassian, "Configuring hierarchy levels". https://confluence.atlassian.com/display/JIRAPortfolioServer0318/Configuring+hierarchy+levels
7. Atlassian, "Configure custom hierarchy levels in your plan". https://support.atlassian.com/jira-software-cloud/docs/configure-custom-hierarchy-levels-in-advanced-roadmaps/
8. Microsoft, "Default processes and process templates", Azure Boards. https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/choose-process
9. GitHub Docs, "Adding sub-issues". https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues
10. Linear Docs, "Parent and sub-issues". https://linear.app/docs/parent-and-sub-issues (depth not stated)
11. "An Alternative Issue Tracking Dataset of Public Jira Repositories", arXiv 2201.08368. https://arxiv.org/abs/2201.08368 (snippet only; no hierarchy statistic found)
12. Org Manual, "Headlines". https://orgmode.org/manual/Headlines.html
13. Omni Group, OmniFocus 4 manual, "The Outline". https://support.omnigroup.com/documentation/omnifocus/mac/4.3/en/the-outline
14. Höller et al., "HDDL: An Extension to PDDL for Expressing Hierarchical Planning Problems", AAAI 2020. https://arxiv.org/abs/1911.05499
15. Wikipedia, "Hierarchical task network". https://en.wikipedia.org/wiki/Hierarchical_task_network (secondary)
16. Prasad et al., "ADaPT: As-Needed Decomposition and Planning with Language Models", Findings of NAACL 2024. https://arxiv.org/abs/2311.05772
