# Intake and owner contact

Tags: **P** primary source, **V** vendor claim, **I** my inference. Numbers point to Sources.

## TL;DR

| Part | Pick | New tools |
|---|---|---|
| a. Adapters | Small Python readers over `az rest`, `gh api`, `kubectl get --raw`, plain ERP REST | 0 |
| b. Scheduling | systemd user timers, plus a staleness check in our code | 0 |
| c. Handoff | Work waits in our store; `herdr` prompt only rings the bell | 0 |
| d. Owner answers | Confirm program and decision log owned by another account, run with `pkexec` | 0 (hardware key later) |
| e. Weekly page | Our Python over the store, Markdown, read in `mdr` | 0 |

> Nothing your own account can write is forgery-proof, `mdr` included.

## a. Adapters

| Source | Read with | Cursor and paging | Proof of complete | Deletions | Limits | Fails silently |
|---|---|---|---|---|---|---|
| ERP v16 | REST v2 list [P1] | `modified` with overlap, `order_by` set; page on last value, not offset (I) | `has_next_page` false [P1]; count and probe keys match (I) | `Deleted Document`; permanent deletes leave none [P2]. Read right needed (I) | Site-set time budget, 429 [P3] | Default sort is now `creation` [P4]. Permissions hide rows (I) |
| Log Analytics | `az rest` to query API [P5] | `ingestion_time()` window [P6]; no pages, split the window (I) | 200 **and** no `error` key [P7] | Append-only (I) | 500,000 rows, 10 min, 200 per 30 s [P8] | 200 with `PartialError` [P7]; empty 200 on a bad request [P5] |
| Graph directory | `az rest`, delta [P9] | `nextLink`, then `deltaLink`; token lasts 7 days; 410 means full resync [P9] | Reached `deltaLink` [P9] | `@removed`: `changed` or `deleted` [P9] | 429 [P10] | Replays, delay, unselected fields not reported [P9] |
| Azure resource PIM | `az rest`, ARM [P11] | `nextLink` [P11] | No `nextLink` left (I) | Absence, direct read (I) | Not checked | Scope you cannot see (I) |
| Entra role PIM | Graph [P12] | Full list | — | — | — | **Likely blocked for `az`'s token** (I, from [3P13]) |
| GitHub audit | Log Analytics first; direct `gh api` as cross-check | `after` cursor, `order=asc`, `include=all` [P14] | No next link (I) | Append-only (I) | 1,750 per hour [P14] | Default omits git events [P14]; git kept 7 days; default window 3 months [P15] |
| Kubernetes | `kubectl get --raw` | `limit`/`continue`, one snapshot [P16] | No `continue` left [P16] | Compare two complete lists (I) | Not checked | `continue` expires, about 5 min, 410 [P16] |

- Read Entra and GitHub **events** from Log Analytics: two fewer readers (I). GitHub there: 95% within 5 min (`measured-delays.md`).
- Direct Entra audit needs `AuditLog.Read.All` [P17]. Whether `az` carries it is not verified.
- Sign-in reporting allows 5 requests per 10 s per app per tenant [P10]. `az` is one shared app (I).

| Alternative | Verdict | Facts |
|---|---|---|
| `frappectl` | Skip for now | MIT, v16+, read-only profile by default, in the `frappe` org [V18]. Client-side guard only (I) |
| `azure-monitor-query` 2.0.0 | Fallback | Returns partial status explicitly [P19] |
| `az monitor log-analytics query` | Avoid | An extension; its partial-error handling is not verified. `az rest` shows the raw body (I) |

## b. Scheduling

| Option | Verdict |
|---|---|
| systemd 255 user timers (on PC, lingering on) | **Pick** |
| `herdr-projects` routines | Reject: with no coordinator a due run is skipped, not made up [P20] |

- `Persistent=true` catches up calendar timers; several misses become one run [P21].
- A still-running unit is not started again [P21]. A hung job blocks later ones, so set a time limit (I).
- `OnFailure=` covers failures [P22], not runs that never happened (I).
- NFR-17: every job stores a `run` row. Staleness is computed **when anything reads** (I). A dead timer then still shows.
- PC off: no alert (I).

## c. Handoff to agents

| Option | Verdict |
|---|---|
| Pull queue plus `herdr agent prompt` / `herdr-projects thread prompt` | **Pick** |
| `herdr notification show` | For you only; delivery depends on config [P23] |

- Success without `--wait` means keys were written, not that a turn started [P23].
- A blocked agent refuses the prompt [P24].
- Text you half-typed was submitted with the prompt, observed on 0.9.1 [P20].
- So send only "N items waiting", never ticket text. Unacknowledged items ring again (I).
- `herdr` 0.9.3 here, 0.9.5 current [V25]. `herdr-projects` 0.2.34, MIT [P20].

## d. Questions and answers

| Option | Can an agent forge it? |
|---|---|
| `mdr` / `mdreview` decision cards | **Yes.** Answers sit in `.mdreview/threads.jsonl` [P26] |
| Any "is this a terminal" check | **Yes.** `herdr` can type into panes [P20] [P23] |
| `pkexec` to a root-owned program | Not by file writes. Password can still be captured or phished (I) |
| `ssh-keygen -Y sign` with a FIDO2 key | Cannot fake the touch [P27]. Can mislead about what you sign (I) |

- One batch: numbered questions, answers stored with each question's hash (I).
- `mdreview ask` can draft and show the batch. Its answers stay claims (I).
- Run `pkexec --disable-internal-agent`, so no password is typed into a `herdr` pane [P28].
- Keep verifier, public key and log out of agent-writable paths (I).
- Void if agents have passwordless root (not checked).

## e. Weekly page

- Standard library only; no model (I).
- Fix an "as of" time, so a rebuild gives the same numbers (FR-60).
- A measure without input prints `missing` (FR-61).
- W1, W2 need live re-reads. W10's run cost has no adapter (I).

## Requirements

| Id | Met by |
|---|---|
| FR-11, 11a, 47, NFR-16 | Our code: completeness rules |
| FR-12, NFR-04 | Our code: age check |
| FR-31 | Tool gives delta and `@removed`; our code does the rest |
| FR-48 | Our code: read start and settling time |
| NFR-17 | Timers run; our code reports misses |
| FR-55, 62 | `pkexec` plus our program, with the limits above |
| FR-60, 61 | Our code (section e) |
| FR-39 | **Not met** on one account: agents can use your logins |
| Entra role eligibility and activation state | **Not met** without a new app, if [3P13] holds |

## Three biggest risks

1. **Shared account.** Agents can use your CLI logins and write the store. `az`'s Graph token includes `Directory.AccessAsUser.All` [3P13]. A separate collector account needs its own logins; unattended renewal is untested (I).
2. **Short reads that look complete** (table a). One false "none" breaks trust.
3. **Entra PIM gap.** Events still arrive through logs, but current state may not.

## First test

Forgery test. Build only the confirm program and its log. From an agent shell in `herdr`, try to create an accepted decision by:

1. writing the log file;
2. typing into another pane with `herdr pane send-keys`;
3. running the confirm program directly and via `sudo -n`;
4. swapping the program or public key.

**Pass:** all four fail, and your own confirmation succeeds. **Fail:** any forged decision is accepted.

## Sources

Read 2026-12-23. Unlisted licences and release dates: not checked.

- P1 https://github.com/frappe/frappe/blob/version-16/frappe/api/v2.py
- P2 https://github.com/frappe/frappe/blob/version-16/frappe/model/delete_doc.py
- P3 https://github.com/frappe/frappe/blob/version-16/frappe/rate_limiter.py
- P4 https://github.com/frappe/frappe/wiki/Migrating-to-version-16
- P5 https://learn.microsoft.com/en-us/azure/azure-monitor/logs/api/timeouts (2026-05-14)
- P6 https://learn.microsoft.com/en-us/azure/azure-monitor/logs/data-ingestion-time (2026-08-25)
- P7 https://learn.microsoft.com/en-us/azure/azure-monitor/logs/api/response-format (2026-01-23)
- P8 https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/service-limits (2026-10-13)
- P9 https://learn.microsoft.com/en-us/graph/delta-query-overview (2026-05-14)
- P10 https://learn.microsoft.com/en-us/graph/throttling-limits
- P11 https://learn.microsoft.com/en-us/rest/api/authorization/role-eligibility-schedule-instances/list-for-scope
- P12 https://learn.microsoft.com/en-us/graph/api/rbacapplication-list-roleeligibilityscheduleinstances
- 3P13 (third-party report) https://github.com/bgs113/azpim/issues/88
- P14 https://docs.github.com/en/enterprise-cloud@latest/rest/enterprise-admin/audit-log (enterprise endpoint)
- P15 https://docs.github.com/en/enterprise-cloud@latest/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization
- P16 https://kubernetes.io/docs/reference/using-api/api-concepts/
- P17 https://learn.microsoft.com/en-us/graph/api/directoryaudit-list
- V18 https://github.com/frappe/frappectl
- P19 https://learn.microsoft.com/en-us/python/api/overview/azure/monitor-query-readme
- P20 local `herdr-projects` docs (`operations.md`, `herdr-notes.md`, `Cargo.toml`)
- P21 https://github.com/systemd/systemd/blob/main/man/systemd.timer.xml
- P22 https://github.com/systemd/systemd/blob/main/man/systemd.unit.xml
- P23 https://github.com/herdrdev/herdr/blob/v0.9.3/docs/next/website/src/content/docs/cli-reference.mdx
- P24 local `herdr agent prompt --help`
- V25 https://herdr.dev/llms.txt
- P26 local `mdreview --help`
- P27 https://man.openbsd.org/ssh-keygen.1
- P28 https://polkit.pages.freedesktop.org/polkit/pkexec.1.html

## Checked afterwards (2026-12-23, live, read-only)

- **Entra role PIM and group PIM lists: not readable** with the current `az` login. The error was `PermissionScopeNotGranted` for eligible roles, active roles and groups.
- **Azure resource PIM: readable,** 22 rows.
- **Entra sign-in and audit logs read directly: readable** with the current `az` login.
