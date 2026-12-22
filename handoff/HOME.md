# Resume at home

Everything needed to rebuild this setup on the home Arch PC and pick the factory
work back up. Snapshot taken 2026-12-23 on the work PC.

Nothing here comes from the employer. Every file passed two scans before commit:
gitleaks (secrets) and the factory privacy denylist (employer names, repos, hosts,
tickets). Files that failed were held back on the work PC, not rewritten.

## 1. Where everything is

| What | Where |
|---|---|
| Desktop, shell, tools, services | `main` branch, applied by chezmoi + Nix (`docs/install.md`) |
| TaskSpec map (work contract) | branch `wayfinder/taskspec`, folder `docs/taskspec/` |
| DPSE map | branch `wayfinder/dpse` |
| Work-factory plan, access-layer proposal | branch `wayfinder/taskspec`, `docs/work-factory/` |
| Factory project state, threads, reports | this branch, `handoff/2026-12-23/factory/` |
| Home-setup project | this branch, `handoff/2026-12-23/home-setup/` |
| Claude Code, pi, herdr config, scripts | this branch, `handoff/2026-12-23/agent-setup/` |

## 2. Rebuild the machine (Arch)

The repo already supports Arch. Follow `docs/install.md` on `main`; in short:

```sh
sh -c "$(curl -fsLS get.chezmoi.io)" -- -b ~/.local/bin
chezmoi init snoorullah/dots      # clone, change nothing
chezmoi diff                      # review
cp -a ~/.config ~/.config.bak     # your own backup
chezmoi apply                     # pick herdr when asked for the multiplexer
```

`chezmoi apply` installs Nix if missing, runs `home-manager switch`, installs the
Arch system pieces (pipewire, polkit, hyprlock, keyd, greetd, Docker), enables the
user services and installs the pinned npm/cargo/pipx/uv/go tools. Log out, log in,
choose "Hyprland (dots)".

Pick **herdr** at the multiplexer prompt to leave tmux behind.

Not in the repo, copy by hand if wanted: `~/.secrets`, SSH keys, the OpenRouter key
(`~/.config/model-bench/openrouter.key`, mode 600). Make fresh keys at home rather
than carrying work ones.

## 3. Restore the agent setup

```sh
git clone https://github.com/snoorullah/dots ~/work/dots
cd ~/work/dots && git switch handoff/home-2026-12-23
A=handoff/2026-12-23/agent-setup
mkdir -p ~/.claude ~/.config/herdr ~/.local/bin
cp -rn $A/claude/{pstack-models.md,hooks,skills} ~/.claude/
cp -n  $A/herdr/* ~/.config/herdr/
cp -n  $A/bin/* ~/.local/bin/ && chmod +x ~/.local/bin/*
cp -rn $A/pi ~/.pi
```

| Item | Notes |
|---|---|
| `claude/plugins/*.json` | installed plugins and marketplaces: reinstall from these with `/plugin` |
| `claude/plugins/INDEX-marketplaces.txt` | marketplace names |
| `claude/memory/` | Claude memory per project; copy into `~/.claude/projects/<dir>/memory/` once the project dir exists |
| `bin/INDEX-all-names.txt` | every name in `~/.local/bin`, including binaries not copied |
| herdr plugins | listed in `herdr/plugins.json`; reinstall, then `herdr-projects configure` |

Held back (contain employer references, rewrite before restoring):
`~/.claude/CLAUDE.md`, `~/.claude/settings.json`, the `terse` output style, the
`task-discipline` skill, some `~/.local/bin` hooks. Recreate these by hand at home,
keeping only the personal rules (response style, model routing, AskUserQuestion).

## 4. Resume the factory

```sh
mkdir -p ~/.herdr-projects
cp -r handoff/2026-12-23/factory/project ~/.herdr-projects/factory
cp -r handoff/2026-12-23/home-setup/project ~/.herdr-projects/home-setup
```

Then open the project with `herdr-projects open factory`. The coordinator reads
`PROJECT.md` and its memory. Thread worktrees are not restored; restart a lane as a
fresh thread from its report.

| Folder | What it holds |
|---|---|
| `factory/project/` | PROJECT.md, memory, thread task files, inbox |
| `factory/threads/` | each thread's brief and final report |
| `factory/scratch/explainer/` | the 18-chapter explainer, open `index.html` |
| `factory/scratch/hyperresearch-course/` | the hyperresearch course |
| `factory/scratch/taskspec/` | DPSE evidence (some files held back) |
| `factory/proposals-uncommitted/` | proposals not yet on a map branch |
| `factory/uncommitted-main-checkout.diff` | uncommitted edits from the work checkout |
| `factory/early-plan/` | the first agentic-factory plan and research |
| `factory/model-bench/` | bench spend ledger and file hashes |

Open work at snapshot time:

1. TaskSpec lane: next ticket is 05 (size and estimates). Tickets 33 and 34 are new.
2. DPSE lane: ticket 08 (entity-type table) not started.
3. Experiment harness: the A0 cloud run was in progress on the work PC.
4. Third map `work-intelligence` agreed, not yet charted.
5. Access-layer C9 amendment to work-factory tickets 07 and 15 was in progress.
6. Home-setup drift audit was in progress; finish it at home against this machine.

## 4b. Connect your home Frappe ERP

The agent task tracking (Tasks in Frappe, mirrored tickets, hooks that remind and
check) is in `handoff/2026-12-23/agent-setup/erp-integration/`, rewritten to point at
any Frappe site. Its `README.md` is the full guide; in short:

```sh
E=handoff/2026-12-23/agent-setup/erp-integration
mkdir -p ~/.config/erp ~/.claude/skills
cp $E/erp.env.example ~/.config/erp/erp.env && chmod 600 ~/.config/erp/erp.env
$EDITOR ~/.config/erp/erp.env        # ERP_URL, API key/secret, default project, ERP_SCOPE_REGEX
cp -r $E/skills/* ~/.claude/skills/
cp $E/bin/* ~/.local/bin/ && chmod +x ~/.local/bin/{erp-track-hook,dots-task,dots-track-hook,timetrack-ticket-hook}
```

Then merge `claude-hooks.json` into `~/.claude/settings.json` and add the MCP entry
from `mcp.example.json` (named `erp`) to `~/.claude.json`.

| On the Frappe side | Needed |
|---|---|
| An API user with key and secret | yes |
| Project, Task, Timesheet doctypes (ERPNext) | yes |
| An MCP server exposing `query_documents`, `create_document`, `update_document` | yes |
| Helpdesk app plus the Task-to-ticket mirror (2 custom fields, 1 Server Script) | optional |

Differences from the work setup: `dots-task` is now a standalone script with its own
JSON store plus `dots-task sync` to pull open ERP tasks. `ERP_SCOPE_REGEX` decides
which repos are tracked; empty means none.

## 5. Known gaps

- Untested on Arch. Expect a short fix round on the first `chezmoi apply`.
- Held-back files are listed on the work PC only, so no employer names reach this repo.
- The ERP hooks and `dots-task` are untested against a real Frappe site.
- Model-bench run results, pi sessions and Claude transcripts were not carried.
