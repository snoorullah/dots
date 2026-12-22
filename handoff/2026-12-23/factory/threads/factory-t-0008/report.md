## Report

**Task 2 done: open-source alternatives to hyperresearch.**
Report: `.herdr-project/factory-t-0008/library/reports/Open source deep research harnesses.md`
Notes: `.herdr-project/factory-t-0008/library/research_notes/Open source deep research harnesses/`

- **No harness is shown to be better overall.** No independent study ranks them.
- **Pass all four gates (open licence, local, own LLMs, OpenRouter), in order of fit:** `drsh` (juanhuttemann/deep-research), `mole`, Local Deep Research, GPT Researcher, DeerFlow.
- **hyperresearch** passes the last two gates only through its unbenchmarked Codex route.
- **Recommendation:** trial `drsh` on one real ticket. Needs the user's install approval.
- **Limits:** code and docs read, partly; nothing run; search not exhaustive.

**Task 1 done: hyperresearch overview and course.**
The course is built, checked, and open in a herdr browser pane (`w27:p2`).

**5-line overview of hyperresearch**
1. A pip package that installs skills and subagents into Claude Code or Codex.
2. One prompt runs a 16-step pipeline: sweep, contradictions, depth, drafts, critics, patch, cite-check.
3. Every source goes to a Markdown vault. SQLite is a rebuildable cache.
4. Python gates block hallucinated quotes and unacknowledged retractions. Patching is edit-only.
5. Fetched pages are fenced as untrusted data. Defaults: 9 of 16 roles on Opus.

**Fit verdict for our research: don't adopt whole.**
- **Borrow now, no install:** fence fetched text; quote-integrity script; patch-only edits; count syndicated copies once.
- **Conflicts:** Opus-heavy defaults; budget in money not tokens (TaskSpec 08); no documented local-model role.
- **Trial later, needs your OK:** one `light` run in a scratch env, cheaper model mix, record tokens.
- **Caveat:** nothing was installed or run. Speed, cost and benchmark claims (DRACO 77.7) are the vendor's, hosted version only.

**Course:** `/home/snoorullah/work/dots/.scratch/hyperresearch-course/index.html`
- 7 modules, quizzes, tier explorer, ship-gate demo, fence demo, editable model-cost table, fit/gap table.
- Copy: `.herdr-project/factory-t-0008/library/hyperresearch-course.html`.
- Checks passed: `html.parser` clean, `node --check` ok, headless load plus click-through of all 7 modules with 0 console errors. No external fetches.
- An `index.html` already existed there (written 21:01, before my first call). I reviewed it, found it sound, and kept it rather than overwrite.

**How it was opened**
- `Prefix+Ctrl+b` runs herdr plugin action `zenbu-labs.terminal-browser.open-split`, which runs `terminal-browser open --split right`.
- I ran `terminal-browser open <file> --split right`. Same tool, with the file path.

**Found along the way**
- `.scratch/` shows as untracked (`?? .scratch/`) in `/home/snoorullah/work/dots`, not git-excluded as the brief says. Nothing committed. Add `.scratch/` to `.git/info/exclude` before any `git add -A`.
- The task gate refused `dots-task declare local:66ef65 2>&1 | tail -3` yet accepted the bare command. The parser likely rejects `2>&1` followed by a pipe. Worth a look in `gate.py`.

## Next

Approve installing `drsh` in a scratch env for a one-ticket trial with a token cap
Write the no-loss edit guard and quote check as small local scripts
Add `.scratch/` to the dots repo's `.git/info/exclude`
Remove the worktree and branch for this thread

## Remember

- The dots task gate allows bare `dots-task ...` commands; compound forms like `2>&1 | tail` may be refused. Run the bare command first.
- `Prefix+Ctrl+b` in herdr = `terminal-browser open --split right`; it accepts a file path or URL.
