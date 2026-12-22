# Enforcing agent access on one Linux PC

Date: 2026-12-23. Research only: nothing installed or run.
Marks: **[P]** primary source (docs, repo, advisory), **[V]** vendor claim, **[I]** my inference.

---

## TL;DR

> **Pick: `bwrap` with no network and no home folder, plus a small broker we write.**

- No login ever enters the sandbox. The broker runs the read and returns output. [I]
- Every request checks the grant, so expiry refuses the next one. [I]
- Fallback: `nono`. This differs from the earlier pick in `stack-pick.md`.

## 1. How it works [I]

- Claude Code or pi runs whole inside `bwrap --unshare-net --clearenv`.
  Only the work folder and one broker socket are bound in.
- The broker runs as a second Linux user, with its own `az`, `gh` and `kubectl` logins.
- It takes an argument list, never a shell string, from an allow list of reads.
- It also forwards model API traffic to named hosts.
- Hooks (Claude Code) and an extension (pi) ask it before each tool call.

**Why not pass credentials through:**

- `az` keeps a plain-text MSAL token cache on Linux [P][az], not one fixed header.
  A token handed out is not narrowed to reads and cannot be recalled by us. [I]
- `kubectl` uses client certificates, tokens or exec plugins [P][k8s].
  A header proxy does not cover certificates. [I]
- `git`: broker runs `fetch`/`clone`; `push` is refused. [I]
- `gh`, `curl`: broker runs a listed `gh` read, or a GET to a listed host. [I]

## 2. Comparison

| Candidate, version, licence, upkeep | Covers | Missing | Fails | Known holes | Remove |
|---|---|---|---|---|---|
| **bwrap + our broker.** 0.13.1, 2026-10-14, LGPL-2.1+, active [P][bw] | (a) wall; (b)-(e) only as we write them | All policy, egress, logs | Closed if we write it so; never use `--not-a-security-boundary` [P][bw] | Sandbox escape fixed in 0.12.0; two older setuid flaws [P][bwa] | Delete wrapper, service, user, hooks [I] |
| **nono.** v0.84.0, 2026-12-16, Apache-2.0, pre-1.0, very active [P][n][nr] | (a), proxy injection; method/path rules and approval [P][nn]; session audit [P][na] | Expiry [P][ns], batching, labels; no `az`/`kubectl` recipe [P][nc] | Missing credential: refused [P][nc]. Audit write fails: command already ran [P][na] | 14+ advisories since August, several High. Two show no full fix [P][nadv][n1][n2] | Remove package, profiles, `~/.local/state/nono` [I] |
| **Anthropic sandbox-runtime** (also inside Claude Code). v0.0.84, 2026-12-18, Apache-2.0, beta [P][srt] | (a): bwrap wall, egress proxy, credential masking (experimental TLS) | (b), (d), (e). Unix sockets are all on or all off [P][srt] | Bad config: exits [P][srt]. Claude's built-in form is "not a security boundary" [P][cs] | One Low advisory, 2025 [P][srta] | `npm uninstall -g`; settings off [I] |
| **Omnigent.** v0.26.0, 2026-12-15, Apache-2.0, alpha [P][om][omr] | (c) allow/ask/block policy; runs Claude Code and pi [V] | Logins not shown hidden; no audit stated [P][om] | No general rule [P][om] | 10+ advisories, 3 Critical; shell policy bypasses [P][oma] | `uv tool uninstall` [I] |
| **agentgateway.** v1.8.1, 2026-12-01, Apache-2.0, active [P][ag][agr] | (c) for MCP only, CEL rules [V] | Shell, `az`, files | External check defaults to deny [P][agx] | CVE-2026-29791, input not sanitised [P][agc] | Stop, delete config [I] |
| **Infisical agent-vault.** v0.40.2, 2026-10-22, MIT core. **Deprecated here** [P][av] | Proxy injects credentials | (b), (c), (e); CLI token caches | Unmatched hosts pass unless set to deny [P][av] | None listed [P][ava] | Stop, remove its CA and data [I] |

Policy engines (OPA, Cedar) were not reviewed. A grant check this small does not need one. [I]

**Do Claude Code and pi work inside?**

- `nono`: profiles for both [V][n]. Its Claude profile can write `~/.claude` [P][ncl],
  so hooks kept there are editable by the agent. [I]
- `bwrap`: expected to work, untested. Turn Claude's inner sandbox off. [I]
- pi has no permission system of its own [P][pi].

## 3. The check and the record

- Claude Code hooks let calls through on failure, unless `onFailure: "block"`
  (needs 2.1.295; `mcp_tool` hooks 2.1.328) [P][h].
- Put hooks in root-owned `/etc/claude-code/managed-settings.json` [P][ms], bound read-only.
- pi: a thrown error in `tool_call` blocks the tool [P][pil].
  A return without `block` runs it, and a hung handler stalls [I].
  `!` commands skip `tool_call` [P][pie].
- MCP in pi reaching `tool_call`: not confirmed [P][pie].
- Record: broker writes it **before** saying allow; no write means deny.
  Result hash is added after. The agent can add noise, not edit. [I]

## 4. Requirements

| Id | Status | Note [I] |
|---|---|---|
| FR-16 | needs our code | Store query filtered by grant; wall keeps agent off the files |
| FR-17 | needs our code | Broker checks expiry per request, kills session at end |
| FR-18 | needs our code | Action hash, one use (later) |
| FR-22 | needs our code | Hooks plus broker log; compare with run trace |
| FR-34, 35, 36 | needs our code | Blocking-record logic; no tool has it |
| FR-39 | tool + our code | Wall removes logins; broker refuses and logs writes |
| FR-49 | needs our code | Launcher starts sandbox only after grants are stored |
| FR-50, 51, 52, 53 | needs our code | Grant writer, owner-rights test, daily limit |
| FR-57, 58 | needs our code | Quote check, owner wait |
| NFR-01 | needs our code | Pure status function |
| NFR-07 | tool + our code | Wall hides logins; broker must scan outputs and logs |
| NFR-11 | tool + our code | No broker, no network. Claude side needs `onFailure` |
| Jobs (b) labels, sources; (e) batching | not met by any tool reviewed | Ours |

## 5. Three biggest risks [I]

1. **"Read" is not harmless.** A Key Vault secret read or `kubectl get secret` is a GET.
   Allow exact commands, and give the broker's own logins read-only roles without secret access.
2. **Paths that skip the wall.** claude.ai connectors run remotely, so only the hook sees them.
   Disable them. Any `claude` started outside the launcher has your full access.
3. **Data still leaves through the model.** The sandbox holds its own model login,
   and whatever the agent reads goes to the model provider.

## 6. Smallest first test [I]

No agent, no real logins. A stub broker with one socket and one fake allowed command,
and a grant file that expires in 60 seconds. Run a shell inside the `bwrap` line.

| # | Try inside | Pass |
|---|---|---|
| 1 | `ls` of the home login folders | not found |
| 2 | `curl` any host | no network |
| 3 | allowed command | output, one log line |
| 4 | a write command | refused, one log line |
| 5 | same allowed command after 60 s | refused |
| 6 | stop the broker, retry | refused |
| 7 | edit the log file | impossible |

**Result: pass only if all seven pass.** Next test: Claude Code with a hook pointing at a
missing script and `onFailure: "block"`; the tool call must be blocked. Then pi.

## 7. Not verified

- Claude Code or pi actually running inside any of these.
- Claude subscription login and pi provider key held by the broker instead of inside.
- Managed hooks under every Claude mode, such as a nested `claude --bare`.
- nono's approval webhook protocol and timeout; its `az`, `kubectl` behaviour.
- Installed `bwrap` version on this PC.
- Advisory lists were cut off or paged; counts are minimums.
- Pages were read through a summarising fetcher.

[az]: https://learn.microsoft.com/en-us/cli/azure/msal-based-azure-cli
[k8s]: https://kubernetes.io/docs/reference/access-authn-authz/authentication/
[bw]: https://github.com/containers/bubblewrap/releases
[bwa]: https://github.com/containers/bubblewrap/security/advisories
[n]: https://github.com/nolabs-ai/nono
[nr]: https://github.com/nolabs-ai/nono/releases
[nn]: https://nono.sh/docs/cli/features/networking.md
[na]: https://nono.sh/docs/cli/features/audit.md
[ns]: https://nono.sh/docs/cli/features/session-lifecycle.md
[nc]: https://nono.sh/docs/cli/features/credential-injection.md
[ncl]: https://nono.sh/docs/cli/clients/claude.md
[nadv]: https://github.com/nolabs-ai/nono/security/advisories
[n1]: https://github.com/nolabs-ai/nono/security/advisories/GHSA-8r33-hr9m-69wh
[n2]: https://github.com/nolabs-ai/nono/security/advisories/GHSA-wjv5-93q3-xm73
[srt]: https://github.com/anthropic-experimental/sandbox-runtime
[srta]: https://github.com/anthropic-experimental/sandbox-runtime/security/advisories
[cs]: https://code.claude.com/docs/en/sandboxing
[om]: https://github.com/omnigent-ai/omnigent
[omr]: https://api.github.com/repos/omnigent-ai/omnigent/releases/latest
[oma]: https://github.com/omnigent-ai/omnigent/security/advisories
[ag]: https://github.com/agentgateway/agentgateway
[agr]: https://api.github.com/repos/agentgateway/agentgateway/releases/latest
[agx]: https://raw.githubusercontent.com/agentgateway/agentgateway/main/crates/agentgateway/src/http/ext_authz.rs
[agc]: https://nvd.nist.gov/vuln/detail/CVE-2026-29791
[av]: https://github.com/Infisical/agent-vault
[ava]: https://api.github.com/repos/Infisical/agent-vault/security-advisories
[h]: https://code.claude.com/docs/en/hooks
[ms]: https://code.claude.com/docs/en/managed-settings.md
[pi]: https://github.com/earendil-works/pi
[pil]: https://raw.githubusercontent.com/earendil-works/pi/main/packages/agent/src/agent-loop.ts
[pie]: https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/docs/extensions.md

## 8. Checked afterwards (2026-12-23)

- **`nono`'s two open holes are real.** GHSA-8r33 lists versions from 0.73.0 as "not yet" fixed. GHSA-wjv5 names no fixed release. Newest release is v0.84.0. Whether v0.84.0 fixes either without saying so was not checked. [P]
- **The `bwrap` on this PC has a known hole.** Version 0.9.0-1ubuntu0.3: Ubuntu added the fix for CVE-2026-87766, then withdrew it on 2026-09-17 because it broke Flatpak. [P]
  It works only while the sandbox is being set up: links planted in a folder can make `bwrap` create files outside it. [P]
  Our agents write to their work folder, so a link left by one run could be used at the next start. [I]
  **So:** use `bwrap` 0.12.0 or newer for this, separate from the system one, and never create mount points inside a folder an agent can write to. [I]
- **A nix copy does not start by itself on this PC.** Tested 23 Dec with 0.12.0: `setting up uid map: Permission denied`. Ubuntu lets only programs with an AppArmor profile do this, and only `/usr/bin/bwrap` has one. The newer copy needs its own profile, loaded once with root. [P]
- **First test, two more rows:** the version is 0.12.0 or newer; a link planted in the work folder creates nothing outside it at the next start.
