# TaskSpec: the problem, as stated by the user (2026-12-14)

Status: problem statement only. Nothing here is decided. Wayfinder charts the map
from this file; research runs only after the doubts are cleared.

## 1. The problem

There is no clear, unambiguous definition of a **Task**: one that is sized and
calculated, says **what** must be done and not **how**, how much agentic time it
needs, whether it needs a human, how many tokens it should cost, and so on.

**Observed symptom (2026-12-14):** tasks sent to model delegates come back with
the cost cap hit, the time cap hit, or something completely wrong. Example from
today: slice OB1 failed on two cheap models (one ignored the spec and summed
token counts; one spent its whole output budget reasoning and wrote nothing)
before a Sonnet agent did it.

**User's diagnosis:** there is no defined, determinate, unambiguous contract
between humans, agents and delegated subagents. Nobody knows exactly what a
task is. The meaning must be the same for everyone involved.

## 2. Properties the user believes a Task needs

These are the user's starting hypotheses, not a spec. The research must test
them: some may be wrong, some missing.

1. A complete unit of work producing a meaningful, observable, testable outcome (deterministically).
2. Defined deterministically, so it always produces one solution.
3. States exact starting and terminal states: given input x, always output y.
4. Has clear Task-level test scenarios. These say whether the Task is complete;
   they are not code tests (a unit test can pass while the Task test fails).
5. Always one unit of work, sizeable, with finite steps.
6. Written in a fixed vocabulary: every word has exactly one meaning everywhere;
   no interchangeable words; the vocabulary may grow over time.
7. Shows meta process and behaviour but never code or code examples. It names the
   assets (functions, classes, files...) to create or modify, and the start and
   terminal states.
8. Uses a schema-based, verifiable notation (pseudo code, algorithmic or
   mathematical notation, a DSL, or something more native to agents) that can be
   checked deterministically: this TaskSpec passes or fails.
9. Hierarchical: a TaskSpec holds more specs, or is held by one. How this works
   is not yet imagined.
10. Works with ASTs and static/dynamic analysis so it references anything with
    100% accuracy. Because of this, references are time-sensitive and expire.
11. Draws scope and boundary: which files, projects and functions are touched,
    and what new files and code will be added.
12. Estimates its share of the bigger picture: how much of its Scope, Sprint and
    Project it completes, directly and by unblocking other Tasks (Tasks have
    directed relationships). What it costs (e.g. 5% of weekly tokens), how long,
    what it needs from the human, and what exists once it is done. The person has
    everything needed for an informed decision.

## 3. The wider frame: not just Tasks

- **TaskSpec as a type hierarchy:** a generic TaskSpec with specialised subtypes,
  e.g. `FeatImplTaskSpec` (feature implementation), held in code.
- **Domain-agnostic:** the same system tracks Company, Domains, Projects, Goals,
  Sprints, Outcomes, KPIs and SubProjects across every domain of the business.
  Everything is related and connected meaningfully.
- **Truthful references, always:** a code↔knowledge reference layer where every
  piece of knowledge, file, function or code block is referenced directly. So no
  duplicates, and the relevant knowledge comes back segregated by type of context
  along with its code.
- **Queryable, not dumped:** like hovering a function in an IDE to see its docs,
  but divided and queryable, returning exactly what is asked (not 100k tokens).
- **Drift-checked:** the references can be checked for drift against the code.

- **Impact- and risk-based scoring and priority (added 2026-12-14):** every Task,
  and everything above it (Sprint, Project, Goal...), carries an impact score and
  a risk score, and a priority is calculated from them, so the system says which
  work to do first and decisions get better. How impact, risk and priority are
  defined, measured and combined is open (part of the research).

## 4. Research the user asked for (after clarification)

A novelty and discovery study, run like a scientist: Reddit, Quora, X, Hacker
News, search engines, Medium, dev.to, other platforms, GitHub, research papers,
and current software-factory patterns. Tools: Exa, web scraping, and others.

## 5. Process the user asked for

1. Write this down (this file).
2. Use wayfinder: chart the map, go through every doubt together.
3. Then run the research.
