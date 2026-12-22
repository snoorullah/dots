+++
name = "Home Setup"
goal = "Replicate this work PC's personal setup (tools, systems, agent skills, hooks, scripts, herdr) on the home Arch PC via nix + dots, with nothing from the company"
coordinator_profile = "opus5"
thread_profile = "sonnet"
max_parallel_threads = 10
auto_resolve_days = 7
nudge = true
mute = false

[[repos]]
path = "/home/snoorullah/work/dots"
+++

# Instructions

## Goal
The owner's home PC runs Arch Linux (and still uses tmux, not herdr). Everything personal set up on this work PC (Ubuntu + nix home-manager + chezmoi, both from the public dots repo) must be replicable there: tools, systems and services, agent skills, hooks, scripts, Claude Code and pi configuration, herdr and its plugins, local models setup. Decided: keep Arch, add nix + dots (no reinstall).

## Rules
1. Nothing from the company goes home or into dots: no company repos, hosts, IPs, credentials, ERP/ticketing config or company-only skills and hooks. dots already gates company-managed bits (`orgManaged` in nix/home.nix); extend that pattern, don't fork it.
2. dots is a PUBLIC repo: no company, host or person names, IPs or secrets. Secrets travel separately (age is installed); never print a secret value.
3. Find drift first: what this PC has that dots does not capture (packages installed outside nix, ~/.claude skills/hooks/settings/plugins, ~/.config, ~/.local/bin scripts, systemd user units, herdr config and plugins, model-bench and Ollama setup).
4. Plan, then build in small PRs/commits to dots on a feature branch; never push to main, never force-push. Anything Arch-specific goes behind a host/OS switch.
5. No installs or downloads on this PC without the owner's approval. The home PC is where things get installed.
6. Model routing per ~/.claude/CLAUDE.md: Sonnet implements, Haiku checks, Opus 5 judges risky/security parts. Never Opus 5.5.
7. Questions to the owner go through AskUserQuestion. Personal work: no ERP tracking; end turns with "ERP: n/a - personal dots work".
8. Every thread starts with `--kind worktree` (its own pane under this project), never a tab.
