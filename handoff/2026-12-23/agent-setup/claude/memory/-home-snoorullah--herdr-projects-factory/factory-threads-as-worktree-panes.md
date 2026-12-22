---
name: factory-threads-as-worktree-panes
description: "In the factory herdr project, start every thread with --kind worktree (its own single pane nested under factory), never --kind tab"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8fffb6db-9901-47e4-99a5-8e12c578f0b1
  modified: 2026-12-22T15:32:47.305Z
---

Start every factory thread with `thread start ... --kind worktree`. Never use `--kind tab` (it opens a tab inside the coordinator's workspace w1H).

**Why:** the user wants all threads as single panes nested under the main factory space in the herdr sidebar, like t-0002/t-0003/t-0005 (2026-12-22, corrected t-0006 and t-0007 which were started as tabs).

**How to apply:** pass `--repo /home/snoorullah/work/dots --kind worktree` even for non-code work such as explainers; output files can still go to absolute `.scratch/` paths. Related: [[no-erp-in-factory]].
