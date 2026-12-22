# Which broker lets agents ask for, and get, one-action approvals and injected secrets?

Type: research
Status: resolved
Blocked by: none

## Question

Ticket 07 decided: secret values never enter an agent's context; agents ask the user before any send, secret use, deploy,
k8s apply, merge or release; one approval covers one action; an approved secret is injected into that one call. Which existing
tools do this, starting with the one the user named (Infisical's agent-credentials / agent vault offering, exact name unknown),
and alternatives (1Password's agent features, HashiCorp Vault + an approval plugin, Teleport access requests, Akeyless, Doppler,
self-built on the bench bridge's inject-at-use pattern)? For each: self-hostable or not, cost, how the approval reaches the user
(desktop, phone, CLI), whether a grant can be scoped to one action, audit log, how it plugs into Claude Code / pi / herdr agents,
licence. Facts only, sourced; recommend a shortlist of two for ticket 09.

Research findings: `research/23-approval-broker.md`.

## Resolution (2026-12-10, research)

- The named product is **Infisical Agent Vault** (launched 2026-04-22): an inject-at-use HTTPS proxy, MIT core, self-hostable,
  5,000 brokered requests/month free. Its hooks ask your own server allow/deny per request (3 s timeout).
- **No tool ships one-approval-per-action with a phone/desktop push.** Every option needs a small glue service.
- Agent Vault covers network calls only (HTTP, MCP, DB, SSH). Sends, deploys, `kubectl apply`, merges and releases need a
  gate at the agent's tool call: a Claude Code `PreToolUse` hook (pi's equivalent is unknown).
- Shortlist for ticket 09: (1) Agent Vault + own hook server; (2) self-built broker: PreToolUse hook blocks, `ntfy` pings the
  user, an injector runs the approved call with the secret from OpenBao / `op run` / Bitwarden `aac run`.
- Still unknown: whether Agent Vault hooks are Pro-only; full self-host on the free licence; pi pre-tool hook; `op run` per-call
  prompting. Detail: research/23-approval-broker.md
