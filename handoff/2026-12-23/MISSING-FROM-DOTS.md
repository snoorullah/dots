# Missing from dots: what to install at home (Arch)

Personal items the work PC has that `main` does not capture yet.
Snapshot 2026-12-23. No downloads happen until you run the commands.

Where a file already sits in this handoff, the path is under `handoff/2026-12-23/agent-setup/`.
Copy it into place; it is not yet tracked by chezmoi.

Assumes `chezmoi apply` from `docs/install.md` has run (Nix, `uv`, `npm`, `cargo`, `go` present).

---

## 1. Tools

| Item | Install on Arch |
|---|---|
| `cage`, `gifski`, `oxipng`, `vhs`, `wf-recorder`, `wtype` | `sudo pacman -S cage gifski oxipng vhs wf-recorder wtype` (or `nix profile install nixpkgs#<name>`) |
| `charm-freeze` | `nix profile install nixpkgs#charm-freeze` (AUR: `freeze`) |
| `revdiff` | `nix profile install nixpkgs#revdiff`; skip if the attribute is absent |
| `chezmoi` | `sudo pacman -S chezmoi` |
| `feynman` 0.5.61 | `npm install -g --prefix ~/.local @companion-ai/feynman@0.5.61` |
| `agtop` 0.6.1 | `npm install -g --prefix ~/.local @ldegio/agtop@0.6.1` |
| `claude-powerline` 1.32.4 | `npm install -g --prefix ~/.local @owloops/claude-powerline@1.32.4` |
| `ccusage` 20.0.40 | `npm install -g --prefix ~/.local ccusage@20.0.40` |
| `code-review-graph` 2.4.0 | `uv tool install code-review-graph==2.4.0` |
| `mdr` / `mdreview` (Bubble Tea markdown viewer) | **source repo unknown.** Binary is a Go build. Until found, skip; the `mdreview` skill then does nothing |
| `rofi`, `nwg-displays`, `swappy` | `sudo pacman -S rofi-wayland nwg-displays swappy` |
| `postman`, `code` | AUR: `yay -S postman-bin visual-studio-code-bin` |

---

## 2. Scripts (copy from the handoff)

| Item | Install |
|---|---|
| `llm` (one-shot local model call) | `install -m755 agent-setup/bin/llm ~/.local/bin/llm` |
| `model-bench` wrapper | `install -m755 agent-setup/bin/model-bench ~/.local/bin/model-bench`. Needs your own key file at `~/.config/model-bench/openrouter.env` (not in this repo) |
| `mem-guard` | `install -m755 agent-setup/bin/mem-guard ~/.local/bin/mem-guard`; review its memory thresholds for the home RAM size |

---

## 3. Local models (Ollama)

| Item | Install |
|---|---|
| Ollama | `sudo pacman -S ollama` (CUDA: `ollama-cuda`), then `sudo systemctl enable --now ollama` |
| Model dir | Optional: `sudo systemctl edit ollama` and set `Environment=OLLAMA_MODELS=/your/path` |
| Models used by `llm`, pi, model-bench | `ollama pull qwen3-coder:30b` (18 GB), `ollama pull qwen3.6:27b-coding` (17 GB), `ollama pull qwen3.5:27b` (17 GB), `ollama pull qwen2.5:7b-instruct-q6_K` (6 GB). The 27-30b models want about 24 GB VRAM; pick the 7b if the home GPU is smaller |
| pi provider config | `mkdir -p ~/.pi/agent && cp agent-setup/pi/agent/models.json ~/.pi/agent/` |

---

## 4. Claude Code, codex, grok, pi

| Item | Install |
|---|---|
| Plugins (32) + 4 marketplaces | From `agent-setup/claude/plugins/known_marketplaces.json` run `claude plugin marketplace add <repo>` for each, then `claude plugin install <name>@<marketplace>` for each entry in `installed_plugins.json` |
| Global `CLAUDE.md` | Not in the handoff yet. Rebuild from your response-style and model-routing sections only |
| `pstack-models.md` | `cp agent-setup/claude/pstack-models.md ~/.claude/` |
| Output style `terse` | Copy `terse.md` into `~/.claude/output-styles/` (check it is in the handoff first; if not, recreate) |
| Skills `i-have-adhd`, `mdreview`, `terminal-browser` | `cp -a agent-setup/claude/skills/{i-have-adhd,mdreview} ~/.claude/skills/`; `terminal-browser` comes with the herdr plugin |
| Skills `diagram-design`, `hyperframes`, `hyperframes-cli` | `cp -a` the three dirs into `~/.claude/skills/` **only after the brand scrub** (see DRIFT.md section 3) |
| `settings.json` base | Not captured yet. Set `model`, `outputStyle`, `statusLine` (`~/.local/bin/dots-statusline`), `theme`; then run `chezmoi apply` so script `30-claude-hooks` merges the dots hooks |
| herdr agent-state hooks | `install -m755 agent-setup/claude/hooks/herdr-agent-state.sh ~/.claude/hooks/`; `cp -a agent-setup/pi/agent/extensions ~/.pi/agent/`. Codex and grok copies of the hook are not in the handoff: recreate from the claude one |
| `pi` CLI | Installed by `chezmoi apply` (pinned npm tools) |
| `codex` | `nix profile install nixpkgs#codex` or `npm install -g @openai/codex` |
| `grok` | Installed by `chezmoi apply` (pinned vendor installer) |

---

## 5. Small config (copy by hand from the work PC, or recreate)

None of these is in the repo yet.

| App | Path | Note |
|---|---|---|
| btop | `~/.config/btop/btop.conf` | |
| glow | `~/.config/glow/glow.yml` | |
| gowall | `~/.config/gowall/config.yml` | |
| tridactyl | `~/.config/tridactyl/tridactylrc` | |
| aether | `~/.config/aether/aether.toml` | |
| k9s | `~/.config/k9s/{config,aliases}.yaml` | |
| helm | `~/.config/helm/repositories.yaml` | re-add repos you use |
| keepassxc | `~/.config/autostart/org.keepassxc.KeePassXC.desktop` | database is yours, never in git |
| herdr-projects | `~/.config/herdr-projects/config.toml` | approvals are per machine |
| activitywatch | `~/.config/activitywatch/aw-server-rust/config.toml` | |
| model-bench matrices | `~/.config/model-bench/matrix-{lora,paid}.toml` | |
| default apps | `~/.config/mimeapps.list` | edit: app ids differ on Arch |

---

## 6. User units

| Item | Install |
|---|---|
| `powerhouse-collect-fast/slow` (service + timer) | Not in the handoff; the collectors' source is not in dots. Recreate after you decide where they live, then `systemctl --user enable --now <name>.timer` |

---

## 7. Order

1. Section 1 tools.
2. Section 3 Ollama, then the models you can fit.
3. Section 2 scripts, then section 4 Claude/pi/codex/grok.
4. Sections 5 and 6 last.
