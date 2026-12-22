# model-bench

Run hand-written task specs through the full stack (model x runtime x agent), score every run with the
task's own gate, record everything. Every number it prints comes from a recorded run.

```
model-bench preflight [--matrix F] [--cells GLOB...]   read the machine; exit 3 if a run would be refused
model-bench validate <task-id> | --all                 gate fails on base, passes with the reference, reference in scope
model-bench vet <file.gguf> [--sha256 H] [--json]      sha256 pin, bytes after the last tensor, chat-template scan; exit 1 on a finding
model-bench run [--matrix F] [--tasks a,b] [--cells GLOB...] [--repeat 3] [--session ID]
model-bench replay --bodies DIR --max-usd N [--cells GLOB] [--route chat|messages] [--limit N]   recorded bodies -> one OpenRouter cell
model-bench ledger show | clear-halt --why TEXT | reconcile   the spend ledger (OpenRouter cells): totals, the way out of a halt, settle open reservations
model-bench report [--json] [--runs F]                 cell x task-shape table, each number with its run ids
model-bench delegate --repo DIR --prompt TEXT [--tier local|cloud] [--lane company|public] [--gate CMD]   one ad-hoc task, a diff back (docs/work-factory/delegate.md)
model-bench delegate-result RUN applied|edited|discarded | --scan REPO | --age   what became of a delegate diff (delegate-outcomes.jsonl); --age marks diffs open past 24 h unknown
```

## Where things live

| What | Where |
|---|---|
| public tasks | `tasks/<id>/{task.toml,reference.patch,overlay/}` (this directory) |
| private tasks | `~/.config/dots-work/model-bench/tasks/` only, never in the repo |
| matrix | `matrix.toml` (`--matrix` for another) |
| run records | `~/.local/state/model-bench/runs.jsonl`, artifacts in `runs/<run_id>/` |
| spend ledger | `~/.local/state/model-bench/spend.jsonl` (append-only, one flock for every dispatcher) |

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

## Cell transitions

When a cell ends the bench unloads what it loaded and then WAITS (up to `[preflight] settle_timeout_s`, default 90) until
the runtime itself says it is gone (Ollama `/api/ps`; for llama-server the process has exited) and nvidia-smi's used VRAM is
back within `vram_tolerance_mib` (default 512) of the lowest level seen when a cell began. Ollama's runner belongs to the
`ollama` user, so nvidia-smi shows it as `[No data]`; without the wait the next cell's first preflight counted it as a
foreign process and its VRAM as a RAM spill. If the deadline passes, the next cell's runs are recorded `refused` with the
reason (and the numbers); nothing is run on a half-freed GPU.

## Vetting a GGUF

`model-bench vet` runs automatically before any llama-server load, once per cell; a failed vet records every run of the
cell `refused` (reasons start with `vet:`), and `LlamaServer.start()` itself refuses a file the runner did not vet. It reads
the header, metadata and tensor table, never tensor data, and never renders a template.

| Check | Fails when |
|---|---|
| sha256 | it differs from `sha256 = { llama-server = "..." }` on the model in `matrix.toml`, or none is pinned |
| end of file | bytes remain after the last tensor's data (zero alignment padding is allowed), or the file stops short of it |
| header | not a GGUF, claims more tensors or strings than the file holds, or has a tensor type not in the size table (fails closed) |
| chat templates | `tokenizer.chat_template` or a named one holds Python internals (`__x__`), `cycler`/`joiner`/`lipsum`, `os`, `popen`, `import`, `self.`, `attr`, `exec`/`eval` inside `{{ }}`/`{% %}`, or anywhere: `powershell`, `cmd.exe`, `curl`/`wget`, URLs, `.exe`, `base64`, `/dev/tcp`, shell one-liners |
| template pin | optional `chat_template_sha256` (a prefix) differs from the template's sha256 |

The result is `stack.vet` in the run record (sha256, pinned sha256, size, tensors, `trailing_bytes`, `template_sha256`,
`template_flags`, `findings`). A model file is never modified. The scan does not prove a template is benign: a prompt-injection
template with no code in it passes, which is what the recorded `template_sha256` and the optional pin are for.

## llama-server needs the GPU wrapper here

The nix-built llama-server sees no GPU unless started through `nixglhost`. The runtime sets `gpu_wrapper = "nixglhost"`; its
path is found at launch (`gpu_wrapper_path`, `$MODEL_BENCH_GPU_WRAPPER`, `$PATH`, then the wrapper scripts named in
`gpu_wrapper_hints`, which exec it by its store path), so no store path is committed. After the load the bench asks nvidia-smi
whether the server's process tree holds at least `min_gpu_mib` (256) of VRAM. If not, or if nvidia-smi cannot be read, every run
of the cell is `refused` and the server stopped (`require_gpu = false` turns the check off for a CPU-only runtime). The record
keeps `stack.runtime.gpu_wrapper` and `gpu_mib`.

An uncensored or abliterated model names its unedited control with `twin_of = "<model id>"` (and `edit = "..."`); `report`
lists the pair adjacent, same runtime and agent, with the control in a `vs` column.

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

## Money: the OpenRouter lane

The agent never sees the key, a price or the balance. Only the bridge host talks to the upstream, and it does it through the ledger.

1. **Reserve first.** Before a billed request is sent, its worst case (`max_tokens` x completion price + the input estimate, both at
   the pinned price plus the 10% `max_price` margin) is written to `spend.jsonl` and fsynced. `spent` = settled + open reservations.
2. **Settle after.** The cost in the answer's `usage` replaces the reservation. A cut-off, dropped, mid-stream-errored or cost-less
   request stays charged at its reservation until `model-bench ledger reconcile` reads the real charge from `/generation` (host
   side, with the key). A 4xx the upstream refused costs nothing; a request that never left the machine is voided.
3. **Caps, from `[budget]` in the matrix** (no table, no remote cell): total test cap, work-session cap, ISO-week cap, a per-run
   cap (3x the unpadded profile, at least $0.005; $0 for a `:free` id) and 30 requests per run, retries included. A run is refused
   when spent + reserved + projected would pass any of them; a request is denied (403, never sent) at the same test.
4. **Retries** of a 429 or 5xx are the bridge's, at most `retries` times, each attempt with its own reservation inside the same caps.
5. **A 402, or a 403 that names a limit, halts the whole bench** (a `halt` line in the ledger; every dispatcher stops).
   `model-bench ledger clear-halt --why ...` is the only way out.
6. **Price drift**: before each cell the live endpoint price is compared with `price_per_m`; more than `price_drift_pct` (10) apart refuses.
7. **Key vs ledger**: after each cell the key's own `usage` growth is compared with what the ledger can account for; spend the ledger
   did not see halts the bench.

The work session (login to logout) is an input, not read from timetrack: pass `--session ID` (or `$MODEL_BENCH_SESSION`). Without it
all spend counts against one shared `unattributed` session, which is the safe side.

**Replay.** `bridge.py host --capture-bodies DIR --capture-source public|private` (local kinds only) records every request body a local
run sent and whose task they came from (`capture.json`); replay refuses unless that is `public`. `model-bench replay`
sends them, in order, to ONE remote cell: same preflight as a run, each request reserved in the ledger and shaped (the cell's model and
pin, the token caps) by the bridge host before it goes, the run cap is `--max-usd` (required) and the request cap is the number of
bodies. It stops at the first failed request. The replay holds no key and has no other route upstream.

**Stage 1b tooling.** `model-bench synth-bodies --out DIR [--task PUBLIC_ID] --turns 10 --prefix-tokens 30000 --seed S` writes a
pi-shaped body series (turn n+1 contains turn n; one shared prefix) and marks it a public capture. Give each experiment arm its own
`--seed`, or one arm warms the next one's cache. `replay` has opt-in switches, all off by default (today's behaviour is unchanged):
`--session-id none` (no `session_id` upstream), `--bust-cache` (fresh `[nonce N]` first in every system prompt), `--response-cache`
(the host adds `X-OpenRouter-Cache: true`; the agent's own `openrouter` headers are still dropped) and `--repeat N` (each body N
times in a row). The usage line records `cache_status` (HIT, MISS, other) and the replay prints `cached/prompt` and `cache HIT x of y`.
The shipped `matrix.toml` holds free cells only (a test guards that), so the paid 1b cell lives in a local copy: `cp matrix.toml
~/.config/model-bench/matrix-1b.toml`, append this block, and pass `--matrix` and `MODEL_BENCH_OPENROUTER_KEY_FILE` as usual.
```
[[model]]
id = "glm-5-3-flash"
quant = "fp4"
names = { openrouter = "z-ai/glm-5.3-flash" }
endpoint_tag = { openrouter = "relace/fp4" }
lane = { openrouter = "public" }
price_per_m = { openrouter = { prompt = 0.04, completion = 0.078 } }
```
A HIT whose answer carries no `cost` stays an open reservation: the ledger is not loosened for it.
`:batch` is not a model suffix on the inference routes. Batches go through `POST /api/v1/batches` (and `GET /api/v1/batches/{id}[/results]`),
which are outside `ALLOW["openrouter"]`, so the batch lane is dropped and the allowlist stays as it is. Should a `:batch` id ever
be sent on `/v1/chat/completions`, the shaper would forward it today (`DENIED_SUFFIXES` has no `batch`); adding `batch` there is a
tightening the owner may want, and is not done here.

**Paid-stage guards.** A paid cell is refused unless its key has a spending limit of at most `total_usd` + 0.25. A remote cell
refuses any ledger other than the shared default unless `--ledger-path FILE` is given. The shaper refuses `n`/`best_of` above 1,
non-function tools, file/image/audio parts, `web_search_options`, `mcp_servers` and `container`, strips reasoning keys the
endpoint does not list, and holds `max_price.request` and `.image` at 0. A private task never runs on a public-lane cell.

**Stage 0 (free, `max_price` 0, public tasks only).** Cells `*-free/openrouter/pi`; re-read the pins from the public
`/api/v1/models/<id>:free/endpoints` first.
