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
   clone and runs the gate there, in the same sandbox with no network at all (see `The gate` below).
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
| no network but the model | `--unshare-all` (empty net namespace); a unix socket in the run dir is served by an HTTP-aware forwarder on the host (method + path allowlist, see `The bridge`), and a pipe inside listens on the same port |
| the agent's `.git` is read-only | `worktree/.git` is bound read-only over the writable clone: the agent cannot edit its config or hooks, nor rename or replace it (see `The agent's checkout is hostile`) |
| dies with the harness | `--die-with-parent`, pid namespace; timeouts and turn limits still `killpg` the exact pgid |
| git works, push does not | clone has no remote and no credentials; its objects are borrowed read-only from the main repo |

What is bound back read-only is derived per agent (reasons in `model_bench/sandbox.py`, `RO_REASONS`): the agent's real
executable (for pi the whole node package dir), the interpreter on its `#!` line, `bridge.py`, the object stores of the
shared clone, and an agent's `ro_paths` from `matrix.toml`. Agent config (pi's `models.json`) is bound read-only and copied
to `/tmp/agent-config`, because pi writes a credential store next to it.

`preflight` runs a smoke test (`bwrap --ro-bind / / --unshare-net ... true`) and refuses when it fails or bwrap is missing.
Every record carries `stack.sandbox` = `{tool, version, profile_hash}` (the hash is over the generated arguments with the
per-run paths replaced by slots).

## The gate

The gate executes what the agent wrote (a test file it may touch, or any code its diff changes that the gate imports), so it
runs in the same profile as an agent: same hidden roots and secret hiding, fresh `$HOME`, cleared environment, `.git`
read-only. It gets NO network at all (an empty net namespace, no bridge) and its own clean clone is the only writable bind.
`validate` and `run` call the same function, so a task whose gate only passes with network access, or outside the sandbox, is
invalid at validate time. A gate argv is resolved on the host PATH (`python3`, `bash`, ...); a tool that lives only under the
hidden `$HOME` and is not argv[0] is not visible to the gate.

## The bridge

The host half of the bridge parses each request and forwards only the method + path pairs the runtime kind's allowlist holds
(`ALLOW` in `model_bench/bridge.py`), one request per connection, with the response streamed back as it arrives (SSE is not
buffered). Anything else gets a 403, is never sent to the runtime, and is logged to the run's `bridge.jsonl` (artifact
`bridge_log`; the record's `outcome.bridge_denied` counts the denials). Request bodies are never logged.

| Runtime kind | Allowed | Why |
|---|---|---|
| `ollama`, `llama-server` | `POST /v1/chat/completions` | pi (OpenAI-compatible provider) |
| | `POST /v1/messages` (any query string, Claude Code sends `?beta=true`) | Claude Code |
| | `POST /v1/messages/count_tokens`, `GET /v1/models` | read-only, same families; not seen from the agents |

`tests/observed-requests.jsonl` is what the real `pi` and `claude` binaries sent through this bridge against the request-logging
stub; a test keeps the allowlist and that file in agreement. Claude Code also sends `HEAD /api/hello` (a reachability check): it
is refused and the agent carries on. A route a new agent needs shows up as a denial in `bridge.jsonl`; add it to `ALLOW` with
the evidence.

## The agent's checkout is hostile

After the agent exits the harness runs git on the agent's clone, outside the sandbox. Git config (`core.fsmonitor`,
`diff.external`, filter drivers, hooks), `.gitattributes` drivers, `.git/objects/info/alternates`, a swapped `.git`, nested
repositories and symlinks can all turn that into command execution or a file read. So:

1. `.git` is read-only inside the sandbox (no edit, rename or replacement; `git status/diff/log` still work, `git add/commit` do not).
2. Before the agent starts the harness copies `.git` to a directory of its own (minimal config, no hooks) and reads the
   alternates once; only object directories of the source repo are accepted.
3. After the agent exits the run is refused (`infra_error`, reason `tampered: ...`) unless `.git` is the same inode with the same
   config, hooks, attributes and alternates.
4. The diff is taken with `GIT_DIR` = the harness's copy, the agent's tree only as `GIT_WORK_TREE`, a private index and a
   hardened environment (no system or global config, no fsmonitor, hooks, pager, external diff, textconv or attributes file).
5. A symlink, a gitlink or a `.git` below the top level in the agent's tree is a scope violation (`symlink`, `gitlink`,
   `nested_git`); such a diff never reaches the gate.

Not prevented: see `Known gaps` below.

## Known gaps

- World-readable files outside the hidden roots (`/etc`, `/usr`, `/var`, `/nix`, `/opt`, `/sys`) are readable by the agent and the gate.
- The agent can send any request body to an allowed route (it can make the runtime generate as much as it likes, up to the run's timeout).
- A kernel or bubblewrap escape defeats all of it; this is namespaces, not a VM.

## Outcomes

`pass`, `fail_gate`, `fail_scope`, `timeout` (wall clock or `max_turns`; see `outcome.limit`),
`agent_error`, `infra_error`, `refused`.

## Tests

`bash tests/model-bench.sh` from the repo root. Real runtime and agents are never touched: the end-to-end
test runs a local HTTP stub (`tests/fake_server.py`) and fake agents (`tests/fake_agent.py`).
