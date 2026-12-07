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

1. One fresh clone per run at `base` (`git clone --shared`, origin removed). The agent runs inside it, in the sandbox below.
2. After the agent exits the harness computes the diff, checks scope, applies the diff to a second clean
   clone and runs the gate there.
3. Timeouts and turn limits are enforced by the harness with process-group kills (exact pgid).
4. Preflight refuses on a busy model disk, short RAM, high load, a foreign GPU process or a sandbox that does not work, and records `refused`.
5. A value the bench could not measure is absent from the record. Never 0, never estimated.

## The sandbox (mandatory)

Every agent runs inside `/usr/bin/bwrap` (absolute path: Ubuntu's AppArmor only lets the system binary make user
namespaces; a nix bubblewrap on PATH cannot). There is no flag to turn it off.

| Property | How |
|---|---|
| writes only the run clone | whole filesystem `--ro-bind / /`; the clone is the only `--bind` |
| no secrets | `/home`, `/run` (docker, ssh-agent, dbus, keyring sockets), `/root` and every non-system top-level dir are empty tmpfs; `--clearenv`; fresh `HOME=/tmp/home` |
| scratch is private | `--tmpfs /tmp` |
| no network but the model | `--unshare-all` (empty net namespace); a unix socket in the run dir is bridged to `127.0.0.1:<port>`, and a forwarder inside listens on the same port |
| dies with the harness | `--die-with-parent`, pid namespace; timeouts and turn limits still `killpg` the exact pgid |
| git works, push does not | clone has no remote and no credentials; its objects are borrowed read-only from the main repo |

What is bound back read-only is derived per agent (reasons in `model_bench/sandbox.py`, `RO_REASONS`): the agent's real
executable (for pi the whole node package dir), the interpreter on its `#!` line, `bridge.py`, the object stores of the
shared clone, and an agent's `ro_paths` from `matrix.toml`. Agent config (pi's `models.json`) is bound read-only and copied
to `/tmp/agent-config`, because pi writes a credential store next to it.

`preflight` runs a smoke test (`bwrap --ro-bind / / --unshare-net ... true`) and refuses when it fails or bwrap is missing.
Every record carries `stack.sandbox` = `{tool, version, profile_hash}` (the hash is over the generated arguments with the
per-run paths replaced by slots).

Not prevented: see `Known gaps` below.

## Known gaps

- The model endpoint is bridged whole: an agent can call any API the runtime serves on that port (for Ollama that includes
  `/api/delete` and `/api/pull`). Ollama has no read-only mode.
- The gate runs outside the sandbox, on the agent's diff applied to a clean clone (the gate is the task author's code, but it
  executes what the agent wrote).
- World-readable files outside the hidden roots (`/etc`, `/usr`, `/var`, `/nix`, `/opt`, `/sys`) are readable.
- A kernel or bubblewrap escape defeats all of it; this is namespaces, not a VM.

## Outcomes

`pass`, `fail_gate`, `fail_scope`, `timeout` (wall clock or `max_turns`; see `outcome.limit`),
`agent_error`, `infra_error`, `refused`.

## Tests

`bash tests/model-bench.sh` from the repo root. Real runtime and agents are never touched: the end-to-end
test runs a local HTTP stub (`tests/fake_server.py`) and fake agents (`tests/fake_agent.py`).
