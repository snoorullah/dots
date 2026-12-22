# dots

One user setup on every Linux: Hyprland desktop, shell, tools and agent tooling.
For one person who wants the same machine on Arch, Debian/Ubuntu, Fedora/RHEL and NixOS.
It is also a public working copy of a personal "work factory" design (see below).

> chezmoi owns the files. Nix (home-manager) owns the packages.
> A run script per distro family installs the root-level pieces.

---

## 1. Quick start

```sh
sh -c "$(curl -fsLS get.chezmoi.io)" -- -b ~/.local/bin
chezmoi init snoorullah/dots   # clone + write the config, change nothing
chezmoi diff                      # every file that would change
cp -a ~/.config ~/.config.bak     # your own backup
chezmoi apply
```

Then log out and choose "Hyprland (dots)" in your login manager.
You are asked once for the multiplexer: tmux (default) or herdr.
On NixOS, run `nixos-rebuild` first. Details: [docs/install.md](docs/install.md).

Read the diff before the first apply. There are no automatic backups.

---

## 2. What you get

| Piece | What it is | Docs |
|---|---|---|
| Hyprland session | "Hyprland (dots)" login entry, lock screen, idle | [docs/install.md](docs/install.md) |
| Shell | zsh, aliases, starship prompt, pinned plugins | `home/private_dot_config/zsh/` |
| Multiplexer | tmux or herdr, chosen at init | [docs/herdr-trial.md](docs/herdr-trial.md) |
| Quickshell shell | Bar, notifications, OSD, media, quick panel, calendar | [docs/quickshell-shell.md](docs/quickshell-shell.md) |
| Waybar | The older bar; `dots-shell use waybar` switches back | [docs/quickshell-shell.md](docs/quickshell-shell.md) |
| Work overview | Pill, dropdown, full panel, focus timer, heatmap | [docs/overview-ui.md](docs/overview-ui.md) |
| Work tracking | Taskwarrior tasks, one per piece of work, read-only completion checks | [docs/overview-tracking.md](docs/overview-tracking.md) |
| dots-ops | Small systemd jobs: disk, updates, backups, firewall; approvals for risky steps | [docs/dots-ops.md](docs/dots-ops.md) |
| Launchers | `dots-launch*` pickers: windows, files, emoji, hosts, snippets | `home/private_dot_local/private_bin/` |
| Focus tools | Break and focus timers, prayer-time nudges, time tracking | `home/private_dot_config/adhd/`, `timetrack/` |
| Local models | Ollama on the GPU, `model-bench` to measure and delegate | [docs/work-factory/model-bench.md](docs/work-factory/model-bench.md), [docs/work-factory/delegate.md](docs/work-factory/delegate.md) |
| Agent setup | Claude Code hooks and skills, pi, herdr config | [handoff/HOME.md](handoff/HOME.md) |
| ERP tracking | Agent work logged as Tasks in a self-hosted Frappe ERP | [handoff/2026-12-23/agent-setup/erp-integration/README.md](handoff/2026-12-23/agent-setup/erp-integration/README.md) |

JSON shapes shared by the shell and its scripts: [docs/contracts/](docs/contracts/).

---

## 3. Repository layout

```
home/        chezmoi source (.chezmoiroot points here): dotfiles, ~/.config, ~/.local
nix/         flake, home.nix, per-host config (nix/hosts/nixos-laptop), pinned packages
system/      root-level files: apparmor, dots-ops, keyd, sshd, zram
tools/       pin scripts for zsh and tmux plugins, helpers
tests/       render and behaviour tests; tests/lint.sh is the lint gate
third_party/ licenses and NOTICE for vendored material
docs/        install, ops, shell docs, JSON contracts, design maps
handoff/     snapshot to resume on a new machine
lefthook.yml local CI: runs tests/all.sh before every push
```

---

## 4. The factory

A personal system where agents do the owner's work and a deterministic harness controls them.
Cheap models do bounded jobs. Gates judge the result. The owner approves what matters.
These are design maps, written as markdown tickets. Start at the map file.

| Map | In plain words | Start here |
|---|---|---|
| TaskSpec | One contract for every unit of work, code or not, plus a validator | [docs/taskspec/map.md](docs/taskspec/map.md) |
| DPSE | How to formulate a problem so it can be solved deterministically | [docs/dpse/map.md](docs/dpse/map.md) |
| Work factory | The overall plan: concierge, approvals, knowledge, model bench | [docs/work-factory/README.md](docs/work-factory/README.md) |

Reading order:

1. [docs/taskspec/00-problem.md](docs/taskspec/00-problem.md): the problem in the owner's words.
2. [docs/taskspec/GLOSSARY.md](docs/taskspec/GLOSSARY.md) and [docs/dpse/GLOSSARY.md](docs/dpse/GLOSSARY.md): the vocabulary.
3. The map of your choice, then its `issues/` folder, one ticket per decision.
4. [docs/dpse/HANDOFF.md](docs/dpse/HANDOFF.md): where a formulated problem becomes a TaskSpec.
5. [docs/work-factory/plan-v3/README.md](docs/work-factory/plan-v3/README.md): the build plan.

Status: design and research. The model bench is the part that exists as code.
The chapter bar for DPSE is [docs/dpse/CHAPTER-DOD.md](docs/dpse/CHAPTER-DOD.md).

---

## 5. New machine, or resume elsewhere

Everything needed to rebuild the setup and pick the factory work back up is in
[handoff/HOME.md](handoff/HOME.md).

| Step | Where |
|---|---|
| Rebuild the desktop | [docs/install.md](docs/install.md) |
| Restore Claude Code, pi and herdr config | `handoff/2026-12-23/agent-setup/` |
| Restore the factory project state | `handoff/2026-12-23/factory/` |
| Restore the home-setup project | `handoff/2026-12-23/home-setup/` |
| Connect a self-hosted Frappe ERP | [handoff/2026-12-23/agent-setup/erp-integration/](handoff/2026-12-23/agent-setup/erp-integration/README.md) |

---

## 6. Maintenance

| Task | Command |
|---|---|
| Update | `chezmoi update` |
| Review before applying | `chezmoi diff` |
| Lint | `bash tests/lint.sh` |
| Full local suite | `bash tests/all.sh` |
| Re-run run-once scripts | `chezmoi state delete-bucket --bucket=scriptState` |
| Roll back packages | `home-manager generations`, then run that generation's `activate` |
| Roll back files | restore from the copy you made before the first apply |
| NixOS | `sudo nixos-rebuild switch --flake ~/.local/share/chezmoi/nix#nixos-laptop` |

dots-ops keeps the machine tidy after the first apply: cleanup, updates, backups,
firewall and ssh checks, one Waybar icon, approvals for risky work.
Log out and in once so the `dots-ops` group applies. See [docs/dots-ops.md](docs/dots-ops.md).

Install [lefthook](https://github.com/evilmartians/lefthook) once per clone with
`lefthook install`. GitHub Actions is not used; the suite runs locally on push.

---

## 7. Privacy

This repo is public.

- It holds no secrets, not even encrypted ones.
- It names no cluster, host or private repository.
- Secrets and private infrastructure are copied by hand, mode 0600:
  `~/.secrets`, `~/.kube/*`, tunnel configs, SSH keys. See section 2 of [docs/install.md](docs/install.md).
- Without them everything else still works.
- `tests/lint.sh` fails the build if a script names a company, project or host.
- Handoff files passed a secret scan and a private-identifier scan before commit.
  Files that failed were held back, not rewritten.
