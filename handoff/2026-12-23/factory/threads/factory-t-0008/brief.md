# Project

- Project: Factory (`factory`)
- Goal: TaskSpec work contract and the work-agnostic DPSE spec series: wayfinder maps docs/taskspec (branch wayfinder/taskspec) and docs/dpse (branch wayfinder/dpse). Local task local:66ef65.
- Repos:
  - /home/snoorullah/work/dots (local)
- Uploads, files from the user: `/home/snoorullah/.herdr-projects/factory/uploads`
- Library, files for the user: `/home/snoorullah/.herdr/worktrees/dots/hp-factory-t-0008-hyperresearch-overview-and-interactive-s/.herdr-project/factory-t-0008/library`
- Report: `/home/snoorullah/.herdr/worktrees/dots/hp-factory-t-0008-hyperresearch-overview-and-interactive-s/.herdr-project/factory-t-0008/report.md`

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

- [Preferences](memory/preferences.md): no ERP tracking in this project

## memory/preferences.md

# Preferences

- **No ERP tracking in Factory** (user, 2026-12-22). Don't create ERP Tasks or HD tickets for this project's work.
  Don't end turns with `ERP-tracked:` or `ERP: n/a` lines. Track work with the local dots task only.

# Progress

Report the progress of the user's whole current task through `/home/snoorullah/.config/herdr/plugins/github/herdr-projects-b1278ffb803c/target/release/herdr-projects --root /home/snoorullah/.herdr-projects report`. This is your estimate, not a timer or a count of tools. Reporting failures must never stop the actual work: give one short diagnostic and continue, without retries.

Report a rough percentage in five-point increments and a two-to-four-word activity, such as `Reading code`, `Testing changes` or `Waiting for you`:

`/home/snoorullah/.config/herdr/plugins/github/herdr-projects-b1278ffb803c/target/release/herdr-projects --root /home/snoorullah/.herdr-projects report --percent 25 --activity 'Reading code'`
`/home/snoorullah/.config/herdr/plugins/github/herdr-projects-b1278ffb803c/target/release/herdr-projects --root /home/snoorullah/.herdr-projects report --unknown --activity 'Assessing task'`

Report at the start of new work, after meaningful milestones, when the activity changes, at blockers, and before every substantive reply. Report `--activity 'Waiting for you'` whenever you stop to ask the user something. During active work aim for one report per minute at a natural tool boundary; never invent progress to satisfy a reminder. Revise the estimate downward when you discover more work; use `--unknown` while the scope is unclear.

Use `--percent 100` only when the entire requested outcome and its checks are finished; it displays `Done`. If more work is requested afterwards, report a fresh, lower percentage.

Only the top-level agent in this pane reports; subagents and helpers do not. Await each report command; do not run it in the background.

# Task

The user asked, verbatim: "https://github.com/jordan-gibbs/hyperresearch give me an overview of what this is and how it helps in researching for us? how it works, use html/react to build an interactive short course, open it in the pane using herdr browser Idk what its using, the shortcut is Prefix+Ctrl+b"

## Context: who "us" is
This project ("factory") researches and designs a deterministic, accountable way to get work done through AI agents and people. Its research today is done by Claude Code subagents writing Markdown notes on wayfinder maps (docs/taskspec and docs/dpse on branches wayfinder/taskspec and wayfinder/dpse of /home/snoorullah/work/dots), with cheap local/cloud models for drafts. Judge hyperresearch against THAT workflow: what it would add, what it costs, what overlaps, what conflicts (e.g. it defaults to Opus for many roles, which our model-routing rules avoid; it is a pip install, and installs need the user's approval).

## What to do
1. Understand the tool properly. The README is already saved at /home/snoorullah/work/dots/.scratch/hyperresearch-README.md. Read more of the repo with `gh api repos/jordan-gibbs/hyperresearch/contents/<path> -H 'Accept: application/vnd.github.raw'` (key files: skills/deep-research/SKILL.md, src/hyperresearch/skills/hyperresearch.md and the 16 step skills, docs/roadmap-2.0/README.md, docs/source-search.md, core/untrusted.py, core/citecheck.py). Read only; do NOT pip install, clone into the repo, or run it.
2. Build an interactive short course (5-8 short modules, ADHD-friendly: short sections, visuals, a few check questions) covering: what it is; the 16-step pipeline and tiers/gears/levers; the vault (markdown truth, SQLite cache, lifecycle, provenance); verification (cite-check, quote-integrity, retractions, independence, patch-never-regenerate); hostile web input; cost and models; and a final module "How it would help our research", with a concrete fit/gap table and a recommendation. Plain HTML + vanilla JS, or React only if you vendor nothing from a CDN: it must work offline as ONE self-contained file. Write it to /home/snoorullah/work/dots/.scratch/hyperresearch-course/index.html (git-excluded; do not commit).
3. Check it: html.parser clean, `node --check` on its scripts, no external URLs except plain text links to the repo, headless load without console errors (google-chrome headless is available).
4. Open it in a herdr browser pane. The user's keybinding for it is Prefix+Ctrl+b but nobody knows what it runs: find out from herdr's own CLI help (`herdr --help`, `herdr pane --help`, etc.) and herdr's config (~/.config/herdr/), then open the file in a pane in THIS workspace. If herdr has no browser pane, say what the keybinding actually runs and fall back to the closest working option.
5. Report: a 5-line overview of the tool, the fit verdict for our research, the course path, and how it was opened.

No installs, no spend, no commits. Ask the user any decision through AskUserQuestion in your pane.

# Paths

- Report: `/home/snoorullah/.herdr/worktrees/dots/hp-factory-t-0008-hyperresearch-overview-and-interactive-s/.herdr-project/factory-t-0008/report.md`
- Library folder for files meant for the user: `/home/snoorullah/.herdr/worktrees/dots/hp-factory-t-0008-hyperresearch-overview-and-interactive-s/.herdr-project/factory-t-0008/library`
- Uploads from the user: `/home/snoorullah/.herdr-projects/factory/uploads`
