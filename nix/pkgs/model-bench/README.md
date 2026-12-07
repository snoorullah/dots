# model-bench

Run hand-written task specs through the full stack (model x runtime x agent), score every run with the
task's own gate, record everything. Every number it prints comes from a recorded run.

```
model-bench preflight [--matrix F] [--cells GLOB...]   read the machine; exit 3 if a run would be refused
model-bench validate <task-id> | --all                 gate fails on base, passes with the reference, reference in scope
model-bench run [--matrix F] [--tasks a,b] [--cells GLOB...] [--repeat 3]
model-bench report [--json] [--runs F]                 cell x task-shape table, each number with its run ids
```

## Where things live

| What | Where |
|---|---|
| public tasks | `tasks/<id>/{task.toml,reference.patch,overlay/}` (this directory) |
| private tasks | `~/.config/dots-work/model-bench/tasks/` only, never in the repo |
| matrix | `matrix.toml` (`--matrix` for another) |
| run records | `~/.local/state/model-bench/runs.jsonl`, artifacts in `runs/<run_id>/` |

## A task

`task.toml` fields: `id title repo base spec allowed_paths forbidden_paths gate max_diff_lines timeout_s max_turns tags`.
`repo` is a path or `dots`; `base` is a full commit sha; `gate` is a list of argv lists, all must exit 0.
`overlay/` (optional) holds files copied onto `base` in every worktree, e.g. the failing test.
The gate's own files (overlay files and any path a gate argv names) are always forbidden to the agent.

## What the bench decides, not the agent

1. One fresh worktree per run at `base`. The agent runs inside it.
2. After the agent exits the harness computes the diff, checks scope, applies the diff to a second clean
   worktree and runs the gate there.
3. Timeouts and turn limits are enforced by the harness with process-group kills (exact pgid).
4. Preflight refuses on a busy model disk, short RAM, high load or a foreign GPU process, and records `refused`.
5. A value the bench could not measure is absent from the record. Never 0, never estimated.

## Outcomes

`pass`, `fail_gate`, `fail_scope`, `timeout` (wall clock or `max_turns`; see `outcome.limit`),
`agent_error`, `infra_error`, `refused`.

## Tests

`bash tests/model-bench.sh` from the repo root. Real runtime and agents are never touched: the end-to-end
test runs a local HTTP stub (`tests/fake_server.py`) and fake agents (`tests/fake_agent.py`).
