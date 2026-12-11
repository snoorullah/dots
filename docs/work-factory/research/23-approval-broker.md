# Research 23: approval broker for agent secrets and actions

Ticket: `issues/20-approval-broker.md`. Date: 2026-12-10.
Facts only. Every claim has a URL. Unverified = marked.

---

## TL;DR

1. **Infisical "Agent Vault"** is the named product. It injects secrets at a proxy. Its hook feature can ask a human per request.
2. **No tool ships "one approval = one action" plus phone/desktop push out of the box.** Every option needs a small glue service.
3. Shortlist: **Infisical Agent Vault + own hook server**, and **self-built broker** (Claude Code hook + `ntfy` + inject-at-use).

---

## Comparison table

Legend: Y yes, N no, ? unknown or not verified.

| Tool | Self-host | Licence | Cost, one person | Approval reaches you | 1 action / 1 use | Audit | Secret out of agent process |
|---|---|---|---|---|---|---|---|
| Infisical Agent Vault | Y | MIT core, `ee` dir paid | 5,000 req/mo free, then $1 per 10,000 | Your hook server decides: Slack, email, anything | Per-request hook; one-use = your server's logic | Y, session logs | Y (proxy attaches it) |
| 1Password (desktop + `op run`, "for Claude") | N (SaaS) | Proprietary | Personal plans; price not verified | Biometric prompt on your device | Per-task (Claude for Chrome); `op run` prompts per unlock | Y (activity log, service accounts) | Y with `op run`; Y in the browser flow |
| 1Password Unified Access | N | Proprietary | Enterprise, no price | Not detailed | Task-scoped, auto-deprovision | Y, unified | Y (claimed) |
| HashiCorp Vault control groups | Y (BSL) | BSL 1.1; control groups need Enterprise | Enterprise or HCP Plus, sales or hourly | None. No notification | Single-use wrapping token | Y (Vault audit) | N alone; needs a wrapper |
| OpenBao 2.7 control groups | Y | MPL 2.0 | Free | None. Docs say no notification | Single-use wrapping token | Y (audit devices; not re-verified) | N alone; needs a wrapper |
| Teleport access requests | Y | Community: personal free; access requests Enterprise only | Enterprise, quote | Slack buttons, web UI | Role grant with TTL, not one action | Y | N (not a secret injector) |
| Akeyless SecretlessAI + Runtime Authority | Hybrid only (SaaS + your gateway) | Proprietary | Free tier: 5 agent clients, 100 session opens/client/day | Not mentioned for human approval | Task-scoped JIT | ? | Y (secretless) |
| Doppler | On-prem offered | Proprietary | ? | No approval flow found | Scoped expiring token, not per use | ? | Y via `doppler run` env injection |
| Bitwarden Agent Access SDK | Y (Bitwarden self-host) | Apache-2.0 | Free; needs a Bitwarden vault | CLI prompt (`aac listen`) | Per credential by domain or item id | ? | Y with `aac run` (env into child process) |
| `loonshoot/agent_vault` (MCP) | Y | MIT | Free | Link via ngrok / `ntfy.sh` | Per-secret or per-vault window | ? | N (value returned in MCP response) |
| Self-built (hook + proxy) | Y | Yours | Free | Anything you wire | Yes, by design | Yours | Y if proxy or wrapper injects |

---

## Per-tool notes

### 1. Infisical Agent Vault

- **Name:** "Agent Vault", a product inside Infisical.
  - Docs: https://infisical.com/docs/documentation/platform/agent-vault/overview
  - Launched 2026-04-22 as research preview: https://infisical.com/blog/agent-vault-the-open-source-credential-proxy-and-vault-for-agents
- **Old repo is deprecated.** Notice: "no longer the recommended way to run Agent Vault for any use case". https://github.com/Infisical/agent-vault
  - Repo stays MIT; `ee` dir needs an Infisical licence.
- **How it works:** agent routes calls through an HTTPS proxy.
  - Proxy swaps placeholders for real credentials on the way out. https://infisical.com/docs/documentation/platform/agent-vault/how-it-works.md
  - TLS is intercepted with the proxy's own CA.
  - Works for APIs, MCP servers, databases, SSH. https://infisical.com/docs/documentation/platform/agent-vault/overview.md
- **Sessions:** time-bound grant scoped to one bundle. https://infisical.com/blog/dont-give-ai-agents-your-env
  - Stops attaching credentials within about a minute of expiry or revoke.
  - Services can be limited to hosts, methods, paths.
- **Approval hooks:** the key feature. https://infisical.com/docs/documentation/platform/agent-vault/hooks.md
  - Proxy POSTs a signed request to your server before attaching a credential.
  - HTTP and MCP: checked per request. Databases and SSH: once per connection.
  - Your server answers `allow` or `deny` within 3 seconds.
  - Docs suggest: record pending, ping a human (Slack, email), deny with "try again", allow on retry.
  - Your server sees the request but never the credential.
- **Hook rules:** match by method, path, MCP tool name. https://github.com/Infisical/cli/pull/512
- **Proposals:** agent requests access for a new host; human reviews an `approval_url`; agent polls. https://github.com/Infisical/agent-vault/blob/main/AGENTS.md
  - That file describes the old OSS repo main branch. Whether the product has the same flow: unknown.
- **Cost:** https://infisical.com/pricing.md
  - First 5,000 brokered requests per month free; then $1 per 10,000.
  - Pro: self-hosted proxies, audit logs, 30-day session log retention.
  - Core is MIT, free to self-host.
- **Audit:** session logs of method, host, path, status, credential attached or not. https://infisical.com/blog/dont-give-ai-agents-your-env
  - Pro: 30 days. Enterprise: own S3, SIEM stream.
- **Claude Code:** `HTTPS_PROXY` env; old CLI used `agent-vault run -- claude`. https://raw.githubusercontent.com/Infisical/agent-vault/main/README.md
  - The README states Claude Code usage. The new product docs do not mention Claude Code.
- **Gaps:** one-use semantics must be coded in your hook server. Latency budget is 3 s, so approval is two-step.

### 2. 1Password

- **"1Password for Claude"** (2026-07-16): per-task approval; biometric on your device; credential injected into the webpage; Claude never sees it. Mac only; Claude in Chrome. https://1password.com/blog/1password-for-claude
  - Covers browser logins, not shell, `kubectl`, or API keys.
- **CLI route:** `op run` resolves secret references only in the subprocess; desktop app handles the biometric prompt. https://developer.1password.com/docs/cli/secret-references
  - Prompt is on unlock, not per command. Treat as unverified for "one use".
- **Service accounts:** token-scoped to vaults, no approval step, secrets via SDK. https://1password.com/blog/service-accounts-sdks-agentic-ai
  - Activity Log tracks use.
- **Agent hooks repo:** Claude Code, Cursor, Copilot, Windsurf. Validates `.env` mounts; no approval gating. https://www.1password.dev/agent-hooks
- **Unified Access:** enterprise suite incl. Credential Broker, task-scoped credentials, audit. https://1password.com/product/unified-access
  - Not for individuals per the page. Price not published.
- **Self-host:** no. **Licence:** proprietary.

### 3. HashiCorp Vault and OpenBao

- **Vault control groups:** second party must approve; request returns a limited-duration wrapping token. https://developer.hashicorp.com/vault/docs/enterprise/control-groups
  - Enterprise only. Docs describe no notification.
  - Vault licence is BSL 1.1: https://www.infoq.com/news/2026/11/vault-fork-openbao-27 (contrasts with OpenBao MPL 2.0).
  - HCP Plus cluster rates: https://developer.hashicorp.com/hcp/docs/vault/tiers-and-features (page lists tiers; hourly figures came from a search summary, not verified).
- **OpenBao 2.7** (2026-11-06) adds control groups, MPL 2.0. https://www.infoq.com/news/2026/11/vault-fork-openbao-27
  - Single-use wrapping token; requester and approver are separate identities; "does not send any notification". https://openbao.org/docs/concepts/control-groups/
  - Approve via API `sys/control-group/authorize`.
- **Fit:** a real one-use approval primitive, self-hostable, free. But you build the notifier and the injector yourself.

### 4. Teleport

- Access requests, Slack approve/deny buttons, web UI. https://goteleport.com/docs/identity-governance/access-requests/plugins/slack-review.md
  - "Identity Governance is available only with Teleport Enterprise."
  - Slack reviews are bound to Slack identity; docs warn this lowers security.
- Community Edition: personal use free; companies under 100 staff and $10M revenue. https://github.com/gravitational/teleport/discussions/39158
- Grants are role and time based, not one action. Not a secret injector. https://goteleport.com/resources/guides/security-approval-workflows-slack/
- **Verdict:** wrong shape for one person's secrets.

### 5. Akeyless

- Free tier includes SecretlessAI and Agentic Runtime Authority: 5 agent clients, 100 session opens per client per day. https://akeyless.io/pricing/
  - Pure SaaS or Hybrid SaaS with your own gateway. Not self-hostable alone.
- Runtime Authority GA 2026-09-09; Claude Enterprise integration; human approval not mentioned. https://www.helpnetsecurity.com/2026/09/09/akeyless-agentic-runtime-authority-identity-control-layer/
- Proprietary. Approval delivery: unknown.

### 6. Doppler

- `doppler run` injects env into the process; scoped, read-only, expiring token bound to a directory. https://www.doppler.com/agents-claude-code
- No per-use approval described. On-prem offered.
- Cost for one person: unknown (not on the page).

### 7. Bitwarden

- **Agent Access SDK:** Apache-2.0, early alpha, 760 stars. https://github.com/bitwarden/agent-access
  - Human approves in a CLI (`aac listen`); end-to-end encrypted tunnel.
  - `aac run` injects secrets as env vars into a child process only.
  - Fetch by domain or vault item id.
  - Repo warns against sensitive credentials in early preview.
- Announcement: https://bitwarden.com/blog/how-bitwarden-helps-secure-agentic-ai-access-to-your-credentials.md
- Bitwarden Secrets Manager itself: no approval feature found.

### 8. MCP-based brokers

- `loonshoot/agent_vault`: MCP server, mobile approval via ngrok link or `ntfy.sh`, MIT. https://github.com/loonshoot/agent_vault
  - 1 star, proof of concept.
  - **Returns the secret in the MCP tool response.** That breaks the decided rule.
- `CrimsonWorks-Inc/agent-vault`: local placeholder proxy, free. https://github.com/CrimsonWorks-Inc/agent-vault (not opened; from search listing only).
- No credible, mature MCP approval broker found.

### 9. Self-build: inject-at-use pattern

- Claude Code `PreToolUse` hook sees tool name and Bash command on stdin; can allow, deny, or ask. https://code.claude.com/docs/en/hooks
  - Default hook timeout 600 s. Async approval needs `asyncRewake`.
  - A hook can therefore block while your broker pings you (`ntfy`, desktop notify) and waits.
- Broker runs the approved command with the secret injected (env from `op run`, `doppler run`, `aac run`, or OpenBao) outside the agent.
- Cost: your time. Audit: your log. Single-use: your token logic.
- pi and shell agents: unknown whether pi has an equivalent pre-tool hook.

---

## Recommended shortlist of two (for ticket 09)

**1. Infisical Agent Vault + your own hook server**
- Real inject-at-use proxy; secret never in agent.
- Hook gives a per-request decision point.
- MIT core, self-host free, cloud free under 5,000 requests a month.
- Needs: hook server that stores pending approvals, notifies you, answers once.
- Covers network calls only (HTTP, MCP, DB, SSH). Not local file or `kubectl` exec.

**2. Self-built broker (Claude Code `PreToolUse` hook + notifier + injector)**
- Only option that covers sends, deploys, `kubectl apply`, merges, releases as one-action gates.
- Store can be OpenBao (single-use wrapping token), `op run`, or Bitwarden `aac run`.
- Full control of audit and single-use semantics.
- Cost: you own the code; pi support unknown.

Why not the rest:
- Vault: Enterprise only, BSL.
- Teleport: Enterprise-only access requests, wrong shape.
- 1Password: strong UX but approval is per task or unlock, and Unified Access is enterprise.
- Akeyless: SaaS-bound, approval unknown.
- Doppler: no approval flow.
- Bitwarden: alpha; good as a store candidate.
- MCP brokers: leak the value to the model.

---

## Still unknown

1. Does Agent Vault (product) support the old "proposal" flow, or only hooks?
2. Can the Agent Vault control plane be fully self-hosted on the free MIT licence, with hooks enabled? Docs do not say.
3. Is the Agent Vault hook feature Pro-only?
4. Infisical Pro price per identity for Agent Vault use (list shows $18/identity/month for platform only; source: search summary https://dev.to/beton/infisical-pricing-teardown-2026-1ang).
5. Does `op run` re-prompt per invocation, or only per unlock window?
6. 1Password personal price in 2026; Doppler and Bitwarden Secrets Manager price for one person.
7. Akeyless human-approval delivery channel.
8. Does pi expose a pre-tool hook usable for approvals?
9. OpenBao audit log details for control-group approvals (not fetched).
10. Mac-only limit of "1Password for Claude": does a Linux equivalent exist?
