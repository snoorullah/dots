# New work the foundation needs and the old plan lacks

Each row is a candidate PR.
Sizes are new estimates: **S** ≤ 2 agent-h, **M** 3-5 h, **L** 6-8 h. None is measured.
Builder for `NW-01`..`NW-34` and `NW-36`: Claude by hand, Opus 5 plans, Sonnet implements, in reviewed PRs [T15].
`NW-35` is a week-6 factory job; `NW-37`..`NW-42` are jobs or parked items.

> 42 items: 35 PR candidates in the thin slices, `NW-35` a week-6 job, 6 more jobs or parked.
> Code lives in the public dots repo (as the bench does).
> Domain files, company tasks and denylists stay private [T09, T17, T23].

---

## 1. Base: bench, records, public repo

| id | what | size | depends on | verified by | ticket |
|---|---|---|---|---|---|
| `NW-01` | land the model bench on main (`feat/model-bench` + `feat/openrouter-runtime`, 54 commits ahead); it is the foreman's runner | M | — | bench unit tests + `tests/all.sh` green locally | T15, T17 |
| `NW-02` | bench: drop a foreign venv from PATH inside the sandbox (bench issue 1) | S | NW-01 | gate run with a venv first on PATH exits 0, not 127 | T17 |
| `NW-03` | bench: VRAM warning names the real holder (bench issue 2) | S | NW-01 | fixture with a foreign holder names it | T17 |
| `NW-04` | GPU lease (bench issue 3): bench, `llm`, pi and the concierge take one lock; preflight refuses while it is held | M | NW-01 | two claimants: second waits/refuses; lease freed after `kill -9` | T17 |
| `NW-05` | public-repo strip forward + repo-wide name lint; the denylist is read from a private file | M | — | lint red on a planted name, green on HEAD | T09 |
| `NW-06` | run record v1: one append-only JSONL schema for bench, foreman, concierge, broker, watcher | S | NW-01 | schema test; each writer emits v1 | T02 (R11), T13 |
| `NW-07` | spec schema v1 + validator: files, gate argv, forbidden paths, diff-line budget, limits; gate fails on base, passes on reference | M | NW-01 | rejects 3 bad fixtures; all 14 bench tasks validate | T02 (R1, R2), T13 |

---

## 2. Money and token caps

| id | what | size | depends on | verified by | ticket |
|---|---|---|---|---|---|
| `NW-08` | one ledger: OpenRouter $ (bench) + Claude fresh tokens (cache reads excluded); $3/day, $15/week, 120M fresh/week; warn 70/85/95, stop at 100 | M | NW-06 | fixtures cross each tier; totals match `ccusage` on a fixture day | T09, T11 |
| `NW-09` | Claude cap hard stop for every path, interactive included; raising it is an ask | M | NW-08, NW-12, NW-13 | at 100%: deny + ask card; approve → one raise | T09, T08, T11 |

---

## 3. Approval broker on AGT

| id | what | size | depends on | verified by | ticket |
|---|---|---|---|---|---|
| `NW-10` | pin `agent-governance-toolkit` 4.1.0; policy file + Claude Code PreToolUse: ask for send, secret use, deploy, `k8s apply`, merge, release; deny ERP writes; deny `claude-opus-5-5` | M | — | ≥ 15-call fixture table matches; strict mode fails closed on timeout | T14, T24, T07, T13 |
| `NW-11` | pi pre-tool gate: wire AGT into pi's `tool_call` block (pi has no AGT adapter) | S | NW-10 | pi fixture run tries `git push` → blocked + ask | T20, T24, res 02 |
| `NW-12` | ask store + ranking: every ask carries T08's fields; rank urgency × size; 30 min/day budget, overflow held with count + holding cost; at deadline small proceeds, rest expire no; a big ask near its deadline is flagged `interrupt` [T12] | M | NW-06 | one fixture per rule, incl. big ask 1 h from deadline → flagged | T08 |
| `NW-13` | broker receiver: AGT approval webhook → ask store → ask card in the CC + banner by loudness tier; one approval = one action, digest-bound, replay refused; an `interrupt` ask (big, near its deadline) raises a banner that may break a block, like an incident or an urgent CEO ask [T12] | L | NW-10, NW-12 | approve → one call; replay or altered args → refused; big ask near deadline → banner | T14, T12, T24 |
| `NW-14` | injector: the approved call runs with the secret from the store; the value never reaches context, log or run record | M | NW-13, open Q6 | grep of transcripts + records for the fixture secret = 0; unapproved reuse refused | T07, T14 |

---

## 4. Earned autonomy

| id | what | size | depends on | verified by | ticket |
|---|---|---|---|---|---|
| `NW-15` | rule table: action kind × repo × reversibility → ATF level; visible, editable; compiles to AGT rows; unmatched = ask | M | NW-10 | table edit → policy diff; unmatched kind → ask | T21, T24 |
| `NW-16` | standing approvals: 5 clean in a row → proposal ask; revocable; an incident demotes to Junior, re-earn 5; listed in the weekly review | M | NW-15, NW-12 | fixtures for propose, revoke, demote | T21, T24 |
| `NW-17` | emergency call: incident unanswered 10 min (or salah/away) + a written reversible runbook step → act, then report. Placed in `S20`; it ships with zero runbooks, so it can only refuse until one is written (stubs until the company gate) | M | NW-20, runbooks | no runbook → no act; report written | T21 |
| `NW-36` | trust-ladder state: drafts only → standing after 2 clean weeks → nightly unattended, dots only | S | NW-16, NW-18 | ladder rung read from state; rung 3 refuses a non-dots repo | T15 |

---

## 5. Pipeline: foreman, merge gate, watcher

| id | what | size | depends on | verified by | ticket |
|---|---|---|---|---|---|
| `NW-18` | foreman: spec → cheap run in a clean worktree (bench runner) → gate re-run + scope → ladder (2 cheap on different models → Sonnet → Opus 5 → ask) → draft PR; then babysits it: re-run the gate on a red check, rebase, flaky re-run, review-bot comments → a fix run, all bounded (2 retries, then an ask) [T08, G-6]; `claude -p --bare` for Claude steps | L | NW-01, 06, 07, 08, 10 | 3 fixtures: cheap pass; cheap fails twice → Sonnet with the log; a gate-file edit → rejected; red-CI fixture → 2 bounded retries, then an ask; conflict fixture → rebased | T14, T13, T02, T15, T08 |
| `NW-19` | merge-gate sampler: random 1-in-5 Claude review (seeded so tests repeat); every company diff | S | NW-18 | 50 fixture runs → about 10 flagged (seeded random, not stratified); company flag → all | T13 |
| `NW-34` | endpoint lanes in the foreman: company → ZDR only; personal → paid no-retention; public dots → open Q4 (reuses the bench lane guard) | S | NW-18 | company fixture to a non-ZDR pin refused locally | T07, T09, T13 |
| `NW-20` | ops watcher: caps, stuck or looping runs, failed gates, its own heartbeat; incident = sound + banner. Cluster only after the company gate | M | NW-06, NW-08, NW-13 | stuck fixture → incident; killed watcher → visible fault | T14, T12, T02 (R6) |

---

## 6. Knowledge layer

| id | what | size | depends on | verified by | ticket |
|---|---|---|---|---|---|
| `NW-23` | domain files repo: private git, validity frontmatter, 4 steward files (dots seeded; the other three stubbed until the company gate) | S | open Q5 | schema check passes | T23, T14 |
| `NW-24` | write path: proposals as branches → secret/PII scan + schema check → nightly merge → weekly review; revert by commit | M | NW-23 | planted fake key/PII blocked; clean one merged; revert works | T23, T09 |
| `NW-25` | `qmd` index over domain files + run records (BM25 + vector + rerank) | S | NW-23 | query returns the seeded decision | T23, res 24 |
| `NW-26` | pack builder: cheap 16k, Sonnet 40k, Opus 80k, concierge 8k; trims, logs drops, cites sources; reads live sources at pack time; a turn cap per role (every session ends with its task); an agent may query for more only within the same pack cap | M | NW-25 | pack ≤ budget; drop log present; every chunk cited; a fixture session at its turn cap ends; an extra query over the cap is refused | T23 |
| `NW-27` | `code-review-graph` pinned 2.4.0: review `install --dry-run`, read tools only for cheap agents, `.code-review-graph/` gitignored; advisory file picking | S | NW-26 | impact list for a fixture diff; no write tools exposed | T23, T24 |
| `NW-28` | `mempalace` index (PyPI only, scan before ingest) + own recall eval vs `qmd`; Graphiti only if the eval shows misses. Day 1 with `qmd`, in `S16` [T23] | M | NW-24, NW-25 | recall@5 table, qmd vs mempalace | T23 |

---

## 7. The crew

| id | what | size | depends on | verified by | ticket |
|---|---|---|---|---|---|
| `NW-21` | concierge: cheap router (BAML typed `Route {kind, steward, urgency}`), Sonnet on judgment; ranked next-step list from tasks + asks; summon; one task = one session under the concierge's turn cap (`NW-26`); 8k pack | L | NW-12, NW-22, NW-26 | golden capture set routes (report); next-step list never empty across a fixture day | T14, T06, T08, T23 |
| `NW-22` | BAML v0 pin (`baml-py` 0.226.x) + check temperature 0 and seed pass through; verify it beyond the concierge route: the cheap-agent triage (`D08-2`) and archive-summary (`P9`) calls need typed output too [T13] | S | — | same call twice → same output on llama-server and OpenRouter; a triage and a summary fixture return schema-valid output | T13, T24 |
| `NW-29` | advisory board: convened only for medium/big plans; each steward briefs from its domain file; one merge (Sonnet, Opus 5 if big) → plan ask card; no debate, no execution | M | NW-23, NW-26, NW-12 | medium fixture → one plan + ask; small fixture skips the board | T14 |
| `NW-30` | planner: approved plan → valid specs + the day's typed blocks (45/90/180, before salah, 70% week, 1 main goal + alternates); morning plan, evening recap, weekly plan-vs-actual; owns parking a broken block with a resume note and replanning the day [T10] | L | NW-07, NW-29, `D03-1` | fixture day: blocks end before salah, reserve ≥ 30%; specs validate; a broken block → parked with a resume note, day replanned | T14, T10 |

---

## 8. Measures and the ratchet

| id | what | size | depends on | verified by | ticket |
|---|---|---|---|---|---|
| `NW-31` | daily view: spend vs cap + tier; asks shown vs held + holding cost; blocks plan vs actual; cheap share by count + token trend; escalations | M | NW-08, NW-12, NW-06 | numbers from fixture records equal a hand count | T11, T12 |
| `NW-32` | nightly ratchet: escalated run → labelled bench task (reference from the fix that worked); Sonnet researcher on a fixed budget, local/free compute first; keep only on pass↑ or cost↓ with no held-out regression; auto-revert on a > 5-pt weekly drop | L | NW-01, NW-18, NW-33 | fixtures for keep, revert, auto-revert | T16, res 22 |
| `NW-33` | bench growth: tune / held-out split; ≥ 20 tasks; first multi-file tasks | M | NW-01 | split recorded; count ≥ 20 | T16, res 22 |
| `NW-35` | company-gate check: reports 06's 4 success marks from records (next-step gap ≤ 10 min, cheap share ≥ 40% by count, zero dead controls, resume after a day away) and its 4 failure signs, which mean stop or redesign: (1) you stop opening it for a week (CC opens per day = 0 for 7 days); (2) cheap share still < 40% after 4 weeks, or Claude spend not falling; (3) a cap breached, or cost per task rising 2 weeks running; (4) more time fixing agent output than doing the work (review + fix minutes > direct-work minutes) | M | NW-31, NW-21 | fixture weeks pass and fail as expected, on all 8 checks | T07, T06 |

---

## 9. Jobs and parked items (not thin slices)

| id | what | size | when | ticket |
|---|---|---|---|---|
| `NW-37` | re-run `qwen3-coder-30b` after the task fixes | S job | after NW-04 | T17 |
| `NW-38` | Qwen3.8-27B pi LoRA A/B on the bench (14 × 2, $0) | S job | after NW-04 | res 26 |
| `NW-39` | uncensored shortlist through the bench; `gguf_vet.py` before every load | S jobs | after NW-04 | T18 |
| `NW-40` | `dev-browser`, narrow: bwrap, own profile, behind AGT | S | after NW-10 | T24 |
| `NW-41` | Kaggle 4B/MoE runs, unsandboxed, under 5 constraints (`sandbox: none` recorded) | S | after the runtime lands | res 22 |
| `NW-42` | sales/marketing extraction pipeline (NuExtract3 + deterministic first) | M | parked: personal research, not factory scope yet | T19 |
