# Open questions the foundation leaves open

> 7 questions, recommended answer first. One sitting, ~25 min, before `S01`.
> Each comes from two tickets that pull apart, or from a point the map left open.

---

## Q1. May the factory create an ERP Task?

- **Gap**
  - T08: ticket bookkeeping is never yours again.
  - T09: the ERP allow-list is comment, status and link, on tasks the factory owns.
  - Nothing says who creates the Task.
- **Recommended**: add "create a Task from the T1 template, after a find-first" to the allow-list.
  - It is an ask (Junior) and may go standing after 5 clean approvals [T21].
- Other options: you create every Task and the factory only comments · Tasks are created only by hand from the concierge's draft.
- Blocks: `D02-10` `make-ticket`, the ERP side of `P3`/`P4`. All of these come after the company gate.

---

## Q2. Is reading mail and messages an ask?

- **Gap**
  - T07 lists reading mail and messages as ask-first.
  - T09 lets local, cloud and Claude models read local-only data, mail included.
  - T08 hands mail and Slack triage to the factory.
- **Recommended**
  - Reading the local encrypted `~/Mail` copy and local inbox state needs no ask [T09].
  - Any fetch that uses a credential (IMAP, Slack API) is a secret use, so it is an ask [T07] until it goes standing.
- Other option: every read is an ask (T07 literal; triage then costs asks daily).
- Blocks: `D02-3`, inbox triage jobs.

---

## Q3. When does rung 3 start, and does the nightly ratchet wait for it?

- **Gap**
  - T16: the ratchet runs nightly and keeps bench-approved harness changes by itself.
  - T15: nightly unattended runs are the last rung. T15 sets no duration for rung 2.
- **Recommended**
  - The ratchet runs nightly from `S22` on its own loop branch.
  - Until rung 3, the changes it keeps reach the harness as one draft PR a week, which you merge.
  - Rung 3 starts after 2 clean weeks at rung 2. From then on, kept changes land by themselves and are shown in the weekly review [T16].
- Other options: the ratchet auto-keeps from day one (T16 literal) · rung 3 only after the company gate.

---

## Q4. May public dots code go to free endpoints?

- **Gap**
  - T09's open point: free endpoints may keep and train on prompts, so personal data goes only to paid no-retention endpoints.
  - The bench already ran `:free` models on dots tasks at $0 (stage 0).
- **Recommended**
  - Yes, for tasks in the public dots repo only: that code is already public.
  - Never for personal data (timetrack, mail, activity) or company data.
  - Every run record carries the endpoint's lane.
- Other option: paid no-retention endpoints only, everywhere.

---

## Q5. Where do the domain files live?

- **Gap**: T23 says "private git", not where. They will hold company decisions after the gate.
- **Recommended**
  - A local-only private repo under `~/.config/dots-work/knowledge/` (no remote), with an encrypted off-machine backup.
  - The backup matters: see memory home-wipe-2026-10-15.
  - Decide a remote at the company gate.
- Other options: a private GitHub repo now · a company-hosted repo now.
- Blocks: `S15`.

---

## Q6. Which secret store backs the injector?

- **Gap**: T14 names "OpenBao or Bitwarden" and picks neither.
- **Recommended**: OpenBao 2.7 (res 23).
  - MPL-2.0, self-hosted.
  - Single-use wrapping tokens + control groups match "one approval = one action".
- Other options
  - Bitwarden `aac run`: alpha, and its repo warns against sensitive credentials.
  - `op run`: re-prompting per call is unverified.
- Blocks: `S09`.

---

## Q7. Where do the views live, and what is an audit?

- **Gap**: the map lists "how the work factory is observed" as still open.
- **Recommended**
  - The Quickshell Control Centre holds the next step, ask cards and the daily view. It is the one trustworthy surface [T06].
  - herdr only hosts sessions.
  - An audit = run records + the AGT audit log + the weekly review as a markdown file.
  - No web dashboard: mission-control was rejected as a runtime [T24].
- Other options: a local web page · herdr panes as the dashboard.
- Blocks: `S08` card placement, `S21`.

---

## Not asked: settled by derivation

- **Naming and ids** (the map left it open until the charter).
  - Names are the charter's 7 roles: concierge, 4 stewards, planner, foreman, ops watcher.
  - Ids exist for task, run, ask and approval. One task is one session, so there is no per-agent registry → `S04` [T14, T23].
- **pi pre-tool hook** (T20 unknown): research 02 found pi's `tool_call` extension block. Wiring it is `S11`, not a question.


---

## Answered by the user (2026-12-10)

| Q | answer |
|---|---|
| Q1 ERP Task create | yes, as an ask: create from the T1 template after a find-first, added to the allow-list; may earn standing approval; after the company gate |
| Q2 mail/messages | reading the local encrypted copy and inbox state needs no ask; any credentialed fetch (IMAP, Slack API) is a secret use, so an ask until standing |
| Q3 ratchet vs trust ladder | ratchet runs nightly on its own branch; kept changes reach the harness as one weekly draft PR the user merges until 2 clean weeks at rung 2; then they land by themselves and show in the weekly review |
| Q4 free endpoints | yes for public dots code only; never personal or company data; every run record carries the endpoint's lane |
| Q5 domain files | local private repo ~/.config/dots-work/knowledge/, no remote, encrypted off-machine backup; a remote is decided at the company gate |
| Q6 secret store | OpenBao 2.7 |
| Q7 views | the Quickshell Control Centre (next step, ask cards, daily view); herdr only hosts sessions; audit = run records + AGT audit log + weekly review markdown |
| S01 | done 2026-12-10: ~/.claude/settings.json "model" switched from claude-opus-5-5 to claude-opus-5 (new sessions) |

Placement accepted without objection: J5 and J6 run as week 4/5 jobs (keeps week 3 under the 300-minute cap).
