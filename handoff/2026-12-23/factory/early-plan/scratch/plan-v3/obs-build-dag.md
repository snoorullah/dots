# Observability build DAG (2026-12-14)

Source of truth for each slice: `plan-v3/obs-dashboard-design.md` §6 (slices) and
`research/30-metrics-catalog.md` (metrics, records `I1`–`I11`). Approved canvas:
https://claude.ai/artifact/QZA1kYazY6xYiQ9Fs77cvz (own tab after Time).

```
OB0 ─┐ (merged, PR #90)
OB1 ─┘
  ├──► Lane A: OB2 job outcomes ──► OB3 DuckDB views + rollup v2
  └──► Lane B: OB4 CC page skeleton (all six states, "needs data" tiles)
                     └──► (after A lands) wire tiles to rollup v2 fields
```

| Lane | Coordinator | Branch / worktree | Coders |
|---|---|---|---|
| A | Sonnet agent | `feat/obs-outcomes` → `.claude/worktrees/feat-obs-outcomes` | `model-bench delegate` per spec; escalate to coordinator after 1 real failure |
| B | Sonnet agent | `feat/obs-page` → `.claude/worktrees/feat-obs-page` | same |

Rules for both lanes:
- Claude writes the spec and reviews every diff; cheap models type (`--lane public`, gate wrapped in `sh -c '...'`).
- One commit per slice part; push the branch; open one PR per lane; never merge.
- Never touch `home/dot_zshenv.tmpl`, `home/.chezmoiscripts/run_onchange_after_30-claude-hooks.sh.tmpl`,
  `home/private_dot_config/dots-work/task-discipline/SKILL.md`. No new Claude Code hook registration.
- Spend: cheap-model runs only within the bench ledger caps; `--max-usd` at most 0.10 per run.
- Local tests: `tests/all.sh` runs in the pre-push hook (takes several minutes): push in the background.
