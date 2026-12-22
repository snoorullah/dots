# Project

- Project: Factory (`factory`)
- Goal: TaskSpec work contract and the work-agnostic DPSE spec series: wayfinder maps docs/taskspec (branch wayfinder/taskspec) and docs/dpse (branch wayfinder/dpse). Local task local:66ef65.
- Repos:
  - /home/snoorullah/work/dots (local)
- Uploads, files from the user: `/home/snoorullah/.herdr-projects/factory/uploads`
- Library, files for the user: `/home/snoorullah/.herdr/worktrees/dots/hp-factory-t-0002-taskspec-grilling-tickets-09-10-05-11/.herdr-project/factory-t-0002/library`
- Report: `/home/snoorullah/.herdr/worktrees/dots/hp-factory-t-0002-taskspec-grilling-tickets-09-10-05-11/.herdr-project/factory-t-0002/report.md`

# Thread brief

You are one thread of a Herdr project. A coordinator agent gave you the task at the end of this brief. Other threads work in parallel on other tasks; you do not talk to them.

- Do the task. Keep the project's goal (above) in mind: it says what the work is for. If something you need is missing, say exactly what is missing in your report instead of guessing.
- Stay in your working directory. For a task with no repository that is your own thread folder, not the project folder above it.
- You may use a repository that is not in the project's list when your task needs it; say so in your report, and the coordinator decides whether to add it.
- Files the user put in the project's `uploads/` folder (path above) are yours to read.
- The project instructions and memory below apply to everything you do.
- Do not edit the project's memory. Put lessons worth keeping under `## Remember` in your report; the coordinator decides what to keep.

## Report

When you finish, and whenever you stop to wait for the user, write your report to the report path given above. Put files meant for the user (documents, exports, screenshots) in the library folder given there.

The report format:

- An optional first line `PR: <url>` when you opened a pull request, with the full `https://github.com/<owner>/<repo>/pull/<number>` URL.
- A `## Report` section: what you did, what you found, what is left, and anything the user must decide.
- A `## Next` section, required: one recommended action per line, imperative, at most 100 characters (`Merge the PR`, `Fix the failing lint check`, `Confirm that X is wanted`, `Remove the worktree and branch`). The user presses a key to send a line back to you, and you then do it yourself with your own tools. Include the cleanup you propose once the work has landed. An empty list means there is nothing to do.
- An optional `## Remember` section: short, durable lessons for future threads.

Rewrite the whole report each time so it always describes the current state.

# Project instructions

# Instructions

Two wayfinder maps in the public `dots` repo (/home/snoorullah/work/dots):
- TaskSpec: `docs/taskspec/map.md`, branch `wayfinder/taskspec`.
- DPSE: `docs/dpse/map.md`, branch `wayfinder/dpse`.
Personal work, local dots-task `local:66ef65`. Never ERP: end every turn with
`ERP: n/a - personal dots work (local task local:66ef65)`.

Rules every thread follows:
1. Load the `mattpocock-skills:wayfinder` skill and work your lane's tickets in order,
   one ticket per sitting (research tickets excepted).
2. Every question to the user goes through AskUserQuestion, recommended option first.
3. PUBLIC REPO: no company, host, person or product-stack names, IPs or secrets.
   Grep your diff for them before every commit.
4. Private evidence lives in the git-excluded `/home/snoorullah/work/dots/.scratch/taskspec/evidence/`
   (DPSE source in `dpse/`). Read it; never copy it verbatim into the repo.
5. Model routing (~/.claude/CLAUDE.md): subagents get an explicit model; never Opus 5.5,
   never subagent_type "fork". Offload typing to pi / `llm` where a spec and a check exist.
6. No downloads, installs or paid spend without asking. No OpenRouter beyond ledger caps.
7. Git: commit on your thread branch. To publish a resolved ticket: `git fetch`,
   rebase on `origin/<map branch>`, `git push origin HEAD:<map branch>`. Never force-push,
   never push to `main`, never merge a PR.
8. Settled decisions bind: no ordinal arithmetic (TaskSpec 17), MUST / MUST NOT only
   (TaskSpec 29), tokens not money for planning (TaskSpec 08).

# Project memory

# Memory

One line per memory file: `- [title](memory/file.md): what it holds`.

# Progress

Report the progress of the user's whole current task through `/home/snoorullah/.config/herdr/plugins/github/herdr-projects-b1278ffb803c/target/release/herdr-projects --root /home/snoorullah/.herdr-projects report`. This is your estimate, not a timer or a count of tools. Reporting failures must never stop the actual work: give one short diagnostic and continue, without retries.

Report a rough percentage in five-point increments and a two-to-four-word activity, such as `Reading code`, `Testing changes` or `Waiting for you`:

`/home/snoorullah/.config/herdr/plugins/github/herdr-projects-b1278ffb803c/target/release/herdr-projects --root /home/snoorullah/.herdr-projects report --percent 25 --activity 'Reading code'`
`/home/snoorullah/.config/herdr/plugins/github/herdr-projects-b1278ffb803c/target/release/herdr-projects --root /home/snoorullah/.herdr-projects report --unknown --activity 'Assessing task'`

Report at the start of new work, after meaningful milestones, when the activity changes, at blockers, and before every substantive reply. Report `--activity 'Waiting for you'` whenever you stop to ask the user something. During active work aim for one report per minute at a natural tool boundary; never invent progress to satisfy a reminder. Revise the estimate downward when you discover more work; use `--unknown` while the scope is unclear.

Use `--percent 100` only when the entire requested outcome and its checks are finished; it displays `Done`. If more work is requested afterwards, report a fresh, lower percentage.

Only the top-level agent in this pane reports; subagents and helpers do not. Await each report command; do not run it in the background.

# Task

Lane: TaskSpec grilling (HITL). Map: docs/taskspec/map.md on branch wayfinder/taskspec.

Work these grilling tickets with the user, one per sitting, in this order:
1. docs/taskspec/issues/09-impact-risk-priority.md — now unblocked (research 17 and 31 are
   resolved; read research/17-priority-models.md, research/31-grounding-impact.md, and the
   "Settled with the user" list in the ticket, including item 6, the mandatory flag).
2. 10-subtypes.md  3. 05-size-and-estimates.md  4. 11-authoring-and-approval.md
   (11 also takes input from docs/dpse/issues/07-handoff-to-taskspec.md once that resolves).

For each: load the grilling and domain-modeling skills, ask through AskUserQuestion in rounds,
update GLOSSARY.md inline, record the resolution in the ticket, add the Decisions-so-far line
to the map, graduate fog, then publish per the project rules. Stop after each ticket and ask
the user whether to continue to the next.

# Paths

- Report: `/home/snoorullah/.herdr/worktrees/dots/hp-factory-t-0002-taskspec-grilling-tickets-09-10-05-11/.herdr-project/factory-t-0002/report.md`
- Library folder for files meant for the user: `/home/snoorullah/.herdr/worktrees/dots/hp-factory-t-0002-taskspec-grilling-tickets-09-10-05-11/.herdr-project/factory-t-0002/library`
- Uploads from the user: `/home/snoorullah/.herdr-projects/factory/uploads`
