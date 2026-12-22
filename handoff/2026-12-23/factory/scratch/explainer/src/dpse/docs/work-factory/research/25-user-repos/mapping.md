# Ticket 24: the user's 11 repos, verified and mapped

Checked 2026-12-10 via the GitHub API, PyPI, npm and each repo's README.
`[V]` = vendor claim, not independently measured. "unknown" = not found.
The user's notes (April 2026) are in `user-notes.md`.

---

## TL;DR

1. **AGT's "no human approval" is wrong today.** It has `require_approval`, a
   webhook/callback approval protocol, and a Claude Code PreToolUse plugin.
   It still has no push, no ask card, no secret injection: our glue stays.
2. **Directives all fit, with caveats:** `code-review-graph` (advisory, not a gate),
   BAML (pin the v0 line), AGT (policy layer under our broker), ATF (vocabulary, not code).
3. **Two notes are stale:** dev-browser dropped QuickJS in v1.0; oxdeai moved to the `oxdeai` org.
4. **Reject for now:** dapr-agents, E2B, mission-control (as a runtime). Idea only: mempalace, oxdeai, agency-agents.
5. **One real conflict:** AGT/ATF vs 21 on *what is graded* (see section 3).

---

## 1. Table

| repo | verified state (2026-12-10) | factory component | ticket | verdict |
|---|---|---|---|---|
| `code-review-graph` | MIT, 33.1k stars, v2.4.0 (2026-11-11), last commit 2026-11-12 | planner file-picking, context packs, review scope hint | 13, 23, 14 | **adopt** (directive), advisory only |
| `BoundaryML/baml` | Apache-2.0, 9.7k stars, `baml-py` 0.226.3 (2026-10-28); new language line 0.28.0 (2026-12-08) | typed output for cheap calls, concierge router | 13, 19 | **adopt** (directive), pin v0 |
| `microsoft/agent-governance-toolkit` | MIT, 6.7k stars, PyPI 4.1.0 (2026-06-11), `v5.0.0` tag with no release, commit today | policy layer under the broker | 14, 20, 21, 09 | **adopt** (directive), under our broker |
| `agentic-trust-framework` | spec v0.9.1 draft, 87 stars, no commit since 2026-04-11, Apache-2.0 repo, CC BY 4.0 spec | vocabulary for earned autonomy | 21 | **adopt the idea** (directive), partly |
| `MemPalace/mempalace` | MIT, 60.9k stars, v3.12.0 (2026-11-12), renamed from `milla-jovovich` | knowledge store candidate | 23 (22) | **idea only** |
| `builderz-labs/mission-control` | MIT, 6.6k stars, v2.4.0 (2026-12-05), self-described alpha | observability view | 14, 12 | **idea only**, reject as runtime |
| `oxdeai/oxdeai` | Apache-2.0, 20 stars, npm 2.0.3 (2026-11-18), moved from `AngeYobo` | single-use action authorization | 07, 20 | **idea only** (AGT covers it) |
| `e2b-dev/E2B` | Apache-2.0, 15.2k stars, active; self-host in `e2b-dev/runtime` | sandbox | none (bench bwrap) | **reject for now** |
| `SawyerHood/dev-browser` | MIT, 6.8k stars, v1.0.0 (2026-11-03); QuickJS gone | browser work | none owns it | **adopt**, narrow, gated |
| `dapr/dapr-agents` | Apache-2.0, 783 stars, v1.0.0 GA 2026-03-19, now v1.2.0 (2026-12-04) | pipeline runtime | 14 | **reject** for personal; revisit for company k8s |
| `msitarzewski/agency-agents` | MIT, 174k stars, no releases, pushed 2026-12-03 | steward role definitions | 14 | **idea only** |

---

## 2. Per-repo notes

### 2.1 `code-review-graph` (directive: use)

- **Verified:** MIT. v2.4.0 on 2026-11-11. Local SQLite, "cloud embeddings are opt-in".
  `https://github.com/tirth8205/code-review-graph`
- **Note vs today:** MCP tools are 30 (note said 22).
  The "8.2x average" is not in the README.
  Current figures: ~63x median vs reading the whole corpus (an upper bound no agent pays),
  **6.65x median vs a grep baseline** (range 4.2x to 72.6x).
  Impact analysis F1 0.69, "recall 1.0 is circular".
  Small single-file edits can cost *more* than a plain read. [V, self-measured, README "Limitations"]
- **Where it goes:**
  ```
  approved plan -> PLANNER names files for the spec  <-- impact radius suggests them
  context pack builder (23)                          <-- graph slice for code tasks
  Claude 1-in-5 reviewer / company diffs             <-- blast-radius hint to read first
  ```
- **Does NOT replace:** ticket 13's bar (gate + scope, deterministic).
  Impact is conservative and heuristic, so it cannot be the scope gate.
  Scope stays a forbidden-path / file-list check.
- **Glue needed:**
  1. Run `install --dry-run` first. It writes MCP entries, hooks, git hooks and rules files.
  2. Ticket 02 security note: repo hooks run with no trust dialog. Install per repo, review the diff.
  3. Keep `.code-review-graph/` out of the public dots repo (gitignore).
  4. Use `--tools` / `CRG_TOOLS` to expose only read tools to cheap agents.
     25 of 30 are read-only; 5 write.
- **Conflict:** none with a decided ticket, if kept advisory.

### 2.2 BAML (directive: use)

- **Verified:** Apache-2.0. `https://github.com/BoundaryML/baml`
- **Fact the note missed:** the repo now carries **two lines**.
  Stable v0: `baml-py` 0.226.3, 2026-10-28 (`README.v0.md` kept).
  New "programming language for agents": `baml-language-0.28.0`, 2026-12-08, nightlies daily.
  The main README now describes the new language.
  → **Pin v0 (`baml-py` 0.226.x).** The new line is moving daily.
- **Local models:** `openai-generic` provider with a `base_url` works for
  Ollama, OpenRouter and other OpenAI-compatible servers.
  `https://github.com/boundaryml/baml` (docs via Context7, `ollama.mdx`).
  llama.cpp server should work the same way: not tested here, unknown.
- **Where it goes:** every cheap call whose output is data, not a diff.
  ```
  concierge router  -> typed Route {kind, steward, urgency}
  triage / summary  -> typed result per 13's work kinds
  ticket-19 extract -> only where the endpoint has no json_schema grammar
  ```
- **Relation to ticket 19:** 19 picked NuExtract3 + llama.cpp `json_schema`
  (constrain while generating). BAML's schema-aligned parsing repairs output after.
  They stack: grammar where the server supports it, BAML where it does not.
- **Does not cover:** coding-agent loops that emit diffs (pi). Those stay gate-checked.
- **Unknown:** whether `temperature 0` and `seed` pass through the client options
  (13 requires them). Test before relying on it.
- **Conflict:** none. Adds a Python/Rust dependency to the foreman.

### 2.3 Microsoft agent-governance-toolkit (directive: use)

- **Verified:** MIT. 6.7k stars. Created 2026-03-02. PyPI 4.1.0 (2026-06-11).
  Tag `v5.0.0` exists (2026-07-27) but there is no GitHub release or PyPI 5.x.
  The README already describes v5: "pre-ACS `agent_os.policies` rule model is gone".
  Policy engine is now upstream `agent-control-spec` (`responsibleai` org).
  `https://github.com/microsoft/agent-governance-toolkit`
- **Note claim "no HITL approval flow": REFUTED.**
  Evidence:
  1. README policy example: `action: require_approval`, `approvers: [...]`.
  2. `agentmesh/governance/approval.py`: "pauses execution, requests human approval,
     resumes or denies". Handlers: `CallbackApproval`, `AutoRejectApproval`, webhook.
  3. `approval_webhook.py`: versioned, action-digest-bound request;
     fails closed on timeout or bad response; strict mode (`AGT_APPROVAL_STRICT=1`)
     rejects timeout auto-approval.
  4. A Claude Code plugin: PreToolUse "allow, deny, or ask".
  `https://github.com/microsoft/agent-governance-toolkit/blob/main/agent-governance-python/agent-mesh/src/agentmesh/governance/approval.py`
- **What it still lacks (for our design):**

  | need (ticket) | AGT has it? |
  |---|---|
  | ask card + desktop banner + ranked asks (08, 12, 14) | no: webhook only, we build the receiver |
  | secret injection at use (07, 20) | no: Agent Vault / injector still needed |
  | pi pre-tool hook (20 unknown) | no pi adapter listed (Claude Code, Codex CLI, Copilot CLI, OpenCode, TS, Python, .NET, Rust, Go) |
  | standing approvals, rule table (21) | no: we compile our table into policy rows |
  | 10-min emergency rule (21) | no |
  | one approval = one action (07) | yes in spirit: digest-bound request |

  The webhook module's own docstring says "wiring ... into the govern/bridge
  flow is a separate follow-up". May be stale: unknown. Check before building on it.
- **Where it goes:**
  ```
  agent tool call
    -> AGT policy (allow / deny / require_approval)       <-- decision layer
    -> require_approval -> OUR webhook -> ask card + banner
    -> approved -> injector runs call with secret (20)
    -> AGT audit trail + our run record
  ```
  It **sits under** the self-built broker as the decision engine.
  It does **not replace** the broker, the ask card or the injector.
- **Also gives:** audit log, MCP tool-poisoning scan, kill switch.
  The kill switch overlaps 21's emergency call and the ops watcher.
- **Unverified from the note:** Ed25519 identity, OPA/Cedar policies.
  README shows YAML only; Cedar/OPA not found in the part I read.
- **Risks:** large (6,174 files, five SDKs). Policy format changed between v4 and v5.
  PyPI lags `main`. Pin an exact version and test the policy file on upgrade.
  Its own `docs/LIMITATIONS.md`: per-action only, not a full defence.
- **Conflict:** with 14's wording "self-built broker". Resolved by reading 14
  as "self-built gate + ask flow", with AGT as engine. Needs the user's nod
  (design change). Also see section 3.

### 2.4 Agentic Trust Framework (directive: adopt the idea if it fits)

- **Verified:** a **specification, not code**. v0.9.1 "Public Review Draft, April 2026".
  Repo Apache-2.0, spec CC BY 4.0. 87 stars. Last commit 2026-04-11. No releases.
  `https://github.com/massivescale-ai/agentic-trust-framework`
  Published via CSA (blog 2026-02-02, per README).
  README lists AGT as "independent convergence".
- **Levels (MATURITY_MODEL.md):**

  | ATF level | meaning | our equivalent |
  |---|---|---|
  | 1 Intern | observe + report | read-only jobs (07: company starts here) |
  | 2 Junior | recommend, human approves all | 07 default: one approval per action |
  | 3 Senior | act + notify | 21 standing approval / trivial table row |
  | 4 Principal | autonomous | 15's nightly unattended (dots only) |

- **Where it differs from 21:**

  | | ATF | ticket 21 |
  |---|---|---|
  | what is graded | the agent | the action kind |
  | promotion rule | time gates 2/4/8 weeks, >95%/>99% accuracy, 5 gates, sign-off | 5 clean approvals in a row, user decides |
  | demotion | automatic: critical incident -> Intern; 3+ minor -> down one | user revokes; no automatic rule |
  | ceiling | Principal | never standing: messages to people, spend past cap, prod release |

- **Fit verdict: partial.** Adopt the 4-level vocabulary and the automatic demotion.
  Keep 21's promotion rule (simple, per action kind, user decides).
  Do not copy ATF's five gates: built for organisations with a governance board.
- **Recommended addition to 21 (needs user approval):** a reversed action or an
  incident revokes standing approvals for that action kind and drops it one level.
  Today 21 has revoke-by-user only.
- **Where it lives:** a `level` column in 21's rule table, shown in the weekly review.
  AGT policy rows are generated from it.
- **Conflict:** none if levels attach to action kinds. A conflict if they attach to agents.

### 2.5 mempalace (listed)

- **Verified:** MIT. Now `MemPalace/mempalace` (org rename). 60.9k stars.
  v3.12.0 (2026-11-12). Pushed today. 756 open issues.
  `https://github.com/MemPalace/mempalace`
- **Benchmark claims, checked against its own `docs/HISTORY.md`:**
  - 96.6% R@5 raw on LongMemEval: **stated, re-run by the project** on tag v3.3.0 (2026-04-14).
    It is *retrieval recall*, not question-answering accuracy.
  - 98.4% R@5 hybrid, held-out 450 questions. [V]
  - "100% with Haiku rerank": **removed** by the project; "teaching to the test".
  - "+34% palace boost": **retracted**.
  - Competitor comparison tables (Mem0, Zep ~85%): **removed**, unsourced.
  - LoCoMo 100% R@10: **removed** (retrieval returned everything by construction).
  - Other: LoCoMo hybrid R@10 88.9%, ConvoMem 92.9%, MemBench R@5 80.3%. [V]
  `https://github.com/MemPalace/mempalace/blob/develop/docs/HISTORY.md`
- **Note vs today:** 47 MCP tools (note: 19). Default store ChromaDB;
  `sqlite_exact` and a Rust backend exist. Temporal graph on SQLite is real.
  Fake sites distributing malware were reported (2026-04-11): install from PyPI only.
- **Fit:** 14's guardrail says knowledge lives in domain files, not agent memory.
  Mempalace is agent memory of verbatim sessions. 23's shortlist A is files-first with `qmd`.
- **Verdict: idea only.** Take: store verbatim, wing/room as plain metadata filters,
  tiered loading. Do not run it as the factory's store.
  Optional for 23: benchmark it against `qmd` on our own run records.
  Mining `~/.claude/projects` would pull secrets into an index: PII/secret scan first (09).
- **Unknown:** telemetry/network behaviour of the default install.

### 2.6 mission-control (listed; the "fog" view)

- **Verified:** MIT. v2.4.0 (2026-12-05). README: "**alpha software**; APIs, schemas
  may change". Next.js + SQLite. Adapters for Claude Code, Codex, CrewAI and others.
  `https://github.com/builderz-labs/mission-control`
- **Overlaps what we already decided:** own kanban (vs local tracker + ERP),
  own trust signals and approvals (vs 21), own cost views (vs 11), own RBAC.
- **Conflict:** 12 (dead buttons, wrong numbers kill trust) vs an alpha UI that
  changes schemas. 11/12 want views in our desktop shell (where is still open per map).
- **Verdict:** reject as the runtime. Idea only: its panels as a checklist for the
  observed views (activity stream, cost, agent heartbeats, evals).
- **Unknown:** whether it can read our JSONL run records without an adapter.

### 2.7 oxdeai

- **Verified:** moved to `oxdeai/oxdeai`. Apache-2.0. 20 stars. npm `@oxdeai/core` 2.0.3.
  Created 2026-02-26. Node 20+. The old `AngeYobo/oxdeai` path shows 0 stars.
  `https://github.com/oxdeai/oxdeai`
- **Idea:** signed, single-use authorization for *that exact action*
  ($500 approval cannot become $50,000 or run twice).
- **Overlap:** AGT's approval protocol is already action-digest-bound.
- **Verdict: idea only.** Our injector should refuse a replayed or altered approval.
  Do not add a second authorization layer.

### 2.8 E2B

- **Verified:** Apache-2.0, 15.2k stars, pushed 2026-12-09.
  Self-host is `e2b-dev/runtime` (Apache-2.0): Docker Compose on a Linux host,
  Terraform (GCP/AWS/Azure) or one k8s node. "talk to us" for production scale.
  `https://github.com/e2b-dev/runtime/blob/main/embed/README.md`
- **Machine flags:**
  1. Docker Compose adds a daemon and networks. Standing memory rule: labs must not
     use 192.168/10/172.16 ranges (xnet once killed the kube tunnel).
  2. Firecracker needs KVM. Whether this box exposes it to the stack: unknown.
- **Verdict: reject for now.** Today's bwrap bench sandbox is enough for ticket 13's bar.
  Revisit for company repos if a gate must run untrusted code.

### 2.9 dev-browser

- **Verified:** MIT. 6.8k stars. v1.0.0 (2026-11-03).
  `https://github.com/SawyerHood/dev-browser`
- **Note is stale:** 1.0 "replaces the Playwright/QuickJS implementation ... with
  Puppeteer/Bun". README: "`node:vm` ... is not a security sandbox".
  So the "QuickJS WASM sandbox" selling point is gone.
- **Fit:** agent writes short scripts, gets accessibility-tree snapshots. Cheap on tokens.
  Linux binary (glibc). Snap Chromium does not work on Ubuntu: use `dev-browser install`.
- **Verdict: adopt, narrow.** Browser tool for dots/dev work only.
  Run in the bwrap sandbox with its own Chrome profile (never the user's).
  Any send/submit through a page goes through AGT policy (07: sends are ask-first).
- **Owning ticket:** none. Needs a line in 14's tool list.

### 2.10 dapr-agents

- **Verified:** Apache-2.0, CNCF, 783 stars. v1.0.0-rc.1 2026-03-10, **v1.0.0 2026-03-19**
  (note's GA claim: consistent with the release date; KubeCon link not checked).
  v1.2.0 on 2026-12-04. `https://github.com/dapr/dapr-agents`
- **Fit:** durable workflow engine on Dapr sidecars, state stores, pub/sub.
- **Conflict with 14:** 14 chose a self-built deterministic pipeline
  (planner, foreman, ops watcher) with append-only run records.
  A Dapr runtime on one workstation is a large dependency for 15's thin slices.
- **Verdict: reject** for the personal factory. Revisit only if company work on the
  k8s cluster needs durable multi-step jobs (after 07's company gate).

### 2.11 agency-agents

- **Verified:** MIT, 174k stars, no releases, pushed 2026-12-03. Divisions: engineering,
  product, testing, security, research and more. Also a desktop app.
  `https://github.com/msitarzewski/agency-agents`
- **Fit:** 14's stewards are "a role + a domain file". This repo shows a role file shape
  (identity, mission, workflows, deliverables, metrics).
- **Conflicts:** personality-heavy prompts cost tokens on every cheap call (13);
  14 puts knowledge in domain files, not in persona text.
  The installer writes into `~/.claude` (supply-chain surface).
- **Verdict: idea only.** Copy the section layout for the 4 steward role files.
  Do not install the roster.
- **Unknown:** quality of individual roles: not read.

---

## 3. Real conflicts, plainly

1. **AGT/ATF vs 21: unit of trust.** ATF grades agents; 21 grades action kinds.
   Resolution proposed: levels per action kind. User decides.
2. **AGT vs 14 "self-built broker".** AGT can be the decision engine only.
   Ask card, banner, injector stay ours. User's nod needed.
3. **CRG vs 13 "deterministic bar".** Impact analysis is heuristic.
   Advisory only; the gate stays a file-list check.
4. **ATF automatic demotion vs 21.** 21 has none. Addition recommended, not applied.
5. **E2B vs standing Docker-subnet rule.** Another reason to wait.

No directive was overridden.

---

## 4. How the four directives fit

```
YOU <-- ask cards (ranked)
 |
CONCIERGE (cheap router) ......... BAML: typed Route output
 |
BOARD (4 stewards) ............... agency-agents: role-file layout (idea)
 |   briefs <- context packs (23): qmd + CRG graph slice; mempalace idea only
 v
PIPELINE
  planner ........................ CRG: impact radius picks the spec's files
  foreman: cheap run (pi / API) .. BAML for structured calls; llama.cpp json_schema
  every tool call ----------------+
                                  v
                    +-------------------------------+
                    | AGT policy: allow/deny/ask    |  <- rows generated from
                    |   (ATF level per action kind) |     21's rule table
                    +--------------+----------------+
                                   | require_approval
                                   v
                    OUR webhook -> ask card + banner -> YOU
                                   | approved (digest-bound; oxdeai idea)
                                   v
                    injector runs call with secret (OpenBao / Agent Vault)
  gate + scope (deterministic, 13) -> ladder -> merge gate
  dev-browser: tool inside bwrap, behind the same AGT policy
 |
run records (JSONL) -> domain files + nightly ratchet
OPS WATCHER: AGT kill switch + audit; 21 emergency rule
```

Not placed: dapr-agents, E2B, mission-control.

---

## 5. Still unknown

1. Does AGT's webhook transport plug into `govern` today, or is wiring "a follow-up"?
2. Is there a pi pre-tool hook? (Also unknown in ticket 20.) AGT has no pi adapter.
3. AGT v5: when does PyPI catch up with the `v5.0.0` tag? Ed25519 and Cedar/OPA claims.
4. BAML v0: do `temperature 0` and `seed` pass through? Works against llama.cpp?
5. CRG: end-to-end token saving when the agent then opens the files ("open work" per its README).
6. mempalace: telemetry; behaviour of the default install.
7. E2B: does this box give the stack KVM? Resource use idle?
8. mission-control: can it ingest our run records?
9. dapr-agents: KubeCon EU 2026 GA announcement not checked; only the release dates.
10. agency-agents: quality of the individual roles.
