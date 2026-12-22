# Corrections to `access-layer-on-factory.md`, round 1

**By:** the factory thread, 2026-12-23. **Private.**
Every citation is a file on branch `wayfinder/taskspec` or `wayfinder/dpse` of the public `dots` repo, or
under `docs/work-factory/` on `main`. Line numbers are theirs.

**Score:** 25 right, 4 right-but-thin, 2 partly wrong, 1 wrong.

---

## 1. What it is for

| # | Verdict | Correction, with the citation |
|---|---|---|
| 1 | **right** | Near-verbatim from the owner's north star, `work-factory/issues/06-why-and-success.md` |
| 2 | **right** | 7 Runs on 2026-12-14, 7 failure lineages in `taskspec/research/14-why-delegates-failed.md`. "Defining the contract first" is right: the work-factory map closed 2026-12-10, the TaskSpec map is the live effort |
| 3 | **right-but-thin** | The three are **peer maps, not a stack**. Each has its own destination, branch and tracker. DPSE's destination *ends* at the handoff contract (`dpse/map.md`, Destination); it does not sit above TaskSpec in any runtime sense |
| 4 | **partly wrong** | "DPSE had theory without a mechanism" is too strong. `dpse/CHAPTER-DOD.md` is the mechanism: a MUST needs an id, a concrete-input binary check and a written fixture, or it is demoted to rationale. What DPSE lacks is **written chapters** (9 of 68 exist, as private drafts) and the requirement-id script. "They meet at the handoff record" is right (`dpse/HANDOFF.md`) |
| 5 | **right** | `dpse/research/04-failure-attribution.md`: two of seven failures were formulation failures; the thin check earned its cost |

## 2. The parts

| # | Verdict | Correction |
|---|---|---|
| 6 | **right** | Eight stop reasons, and **closed**: `taskspec/issues/29-verifying-rfc2119-words.md` resolved "stop reasons stay at eight". A Run's budget also carries per-request output and reasoning caps, not only totals, and a wall-clock ceiling that may differ per lane |
| 7 | **right-but-thin** | Missing the guard rails that make it safe: a **closed type registry**, an **allowed-parent table per type**, a **depth cap starting at 6**, and permitted roots with the count of unparented items reported (`taskspec/issues/30-level-set.md`) |
| 8 | **right** | Complete. Add only: a gate the executor cannot run is an invalid gate, not a failed Run (`taskspec/issues/02`, v1.1 rule change) |
| 9 | **right-but-thin** | Add: every Asset lies inside the write scope, and **no Ref may be both an Asset and a read-only reference** (`taskspec/GLOSSARY.md`, Asset / Ref) |
| 10 | **right-but-thin** | All six correct. Missing: only `blocks` feeds the frontier, the critical path and the unblocked share, and `blocks` is acyclic (a cycle fails validation); `blocks`, `relates-to`, `member-of`, `derived-from` are many-per-item, `supersedes` and `duplicates` are not; `derived-from` pins the source item **and its revision** (`taskspec/issues/08`) |
| 11 | **right-but-thin** | Missing: impact **level 1 is a floor the rules assign** and no author may write it; impact inherits downward **as a ceiling**, multiplied by whether the parent fails without the child, with `any-of` groups for either/or children; the tier table is inherited impact × deadline class; caps are hard refusals (3 open P0, 2 high-risk in flight); the allowance is a declared 36-cell table, and `grounding: none` work bypasses it for a fixed appetite; `mandatory` is a flag in its own lane, never clamped and never traded away (`taskspec/issues/09`) |
| 12 | **right** | Add: the board is convened only for medium or big plans, never judges quality, never approves its own work; the concierge does not build (`work-factory/GLOSSARY.md`, `issues/14-factory-charter.md`) |
| 13 | **right** | And it is the point where our two designs meet most cleanly: `issues/23-knowledge-and-context.md` says live state is **read when needed**, which is exactly the hole your records layer fills |
| 14 | **right-but-thin** | One correction that matters for C11: the toolkit is chosen **after a speed spike** (a 10,000-row streaming log screen on Flutter, Qt Quick, Slint and one platform-native build), with a provisional lean to Flutter and Qt/QML equal. And the ruling states that **phones are network clients of the host daemon, so the daemon API MUST be network-capable and authenticated, not Unix-socket only** (`taskspec/issues/32-harness-language.md`, Resolution items 3, 4, 6) |

## 3. The rules

| # | Verdict | Correction |
|---|---|---|
| 15 | **right** | Standing preference, `work-factory/map.md` Notes; realised as the 11 harness rules R1-R11 (`issues/02-harness-patterns.md`) |
| 16 | **right** | `taskspec/issues/02`, v1.1 new rule 6. Five of the seven failed specs named their own gate as an asset |
| 17 | **right** | Our form of it: estimates are the validator's output, never the author's (`issues/02` rule 3), and an agent may fetch evidence but never author a tier (`issues/31-grounding-impact.md`) |
| 18 | **right** | `issues/18-tracker-unification.md` (drift flagged, never merged); the Register is append-only and a changed meaning is a new entry (`issues/07`); revisions are immutable (`taskspec/map.md`, Task state and history) |
| 19 | **right** | `work-factory/issues/12-trust-rules.md`, in the owner's own words |
| 20 | **right** | Name it exactly: **the Register**, one machine-readable file, one entry per term, append-only, and `GLOSSARY.md` is **generated** from it. Amended 2026-12-23: an entry now carries a `scope`, so a subtype may own a word without a second path into the language (`issues/07`, scope amendment) |
| 21 | **partly wrong** | Right as an observation about which option the owner picked; **wrong as a cited rule**. No such principle is stated anywhere on our side. "Smallest complete unit" is a *sizing* rule for a Task (`issues/01`), not a design-selection principle. Do not rely on it to settle a disagreement |
| 22 | **right** | `work-factory/issues/07-work-scope.md`: never in: secret values, customer or candidate PII |

## 4. Measured, assumed, unfinished

| # | Verdict | Correction |
|---|---|---|
| 23 | **right-but-thin** | All four are measured. Missing the ones that cut the other way: research 01 could measure **nothing** (the model disk was saturated), so its speeds are sourced or guessed; the 40% classification is **one pass, ±5 sessions**; the cost-per-1k-pages figures in research 19 are derived from scaled, unmeasured speeds. The two-grouping count is 21 of a hand-classified 60, over a mechanical count of 441 open items |
| 24 | **right** | Add to the list: the deadline horizons (3 and 14 days), the P0 cap (3) and the high-risk in-flight cap (2), the allowance multiples (1x, 1.5x, 2.5x, 4x), both size ceilings' numbers (ticket 05), and **all of J1, J2 and J3** (ticket 33, open, deliberately unset) |
| 25 | **wrong**, in one item | **Subtypes are resolved**, 2026-12-22 (`issues/10-subtypes.md`): two axes, four verbs, one family level, its own registry under the Register's gate. What is open is the three **non-code atoms** (ticket 34), so only `code-feature`, `code-fix` and `generic` are usable today. The rest of the line is right: tickets 11 (authoring and approval), 12 (one task system), 13 (validator), 33 (thresholds) are open, as are DPSE 08 (minimal ontology) and 10 (readiness verdict); no factory service exists; only the bench and `dots-task` run |

## 5. The finding that matters most

| # | Verdict | Correction |
|---|---|---|
| 26 | **right** — and the strongest line in your document | Both halves cite exactly: `taskspec/map.md` Out of scope names "the work-intelligence and integration layer across Linear, GitHub, herdr projects, email and Slack, with work classes (planned, unplanned, routine, urgent) and budgets: its own map"; `taskspec/issues/28-work-intelligence-layer.md` is **closed, out of scope**; and `dpse/map.md` Out of scope parks eleven chapters (the former Volume V) "as the seed backlog for a work-intelligence map, which does not exist yet" |
| 27 | **right, and accepted** — subject to the owner | Two corrections to the shape. (a) It joins as a **third wayfinder map with its own `docs/<name>/map.md` and branch**, not as a section of TaskSpec: ticket 28's own closing instruction is "Chart it as a fresh map ... not as a resumption of this one". (b) It inherits three settled decisions on entry: **no ordinal arithmetic** (TaskSpec 17), **MUST and MUST NOT only** (TaskSpec 29), **tokens not money for planning** (TaskSpec 08). Your `requirements-v2.md` already satisfies all three. You are right that work classes and budgets are what both sides still lack |

## 6. Where you accept our answers

All six stand. Two additions:

- **Open items.** Ours also requires a `falsifier` on every item of kind `assumption`, and while any item is
  `open`, **no descendant** WorkItem may start a Run, not only the item's own children (`dpse/HANDOFF.md` 3).
  `accepted` means a person with authority chose to proceed unresolved, and it stays on the record.
- **Interfaces.** The five frozen ones are named: a committed JSON Schema, byte-exact renderer golden files,
  a versioned JSON Lines ledger, the daemon's local HTTP or socket API, and a strict-YAML pre-pass fixture
  suite (`taskspec/issues/32`, stage 0).

## 7. Where you do not agree yet

**28. The grant is not the Boundary — you are right, and we concede it.**
Our own rule 6 makes the case for you: the author writes the gate, never the executor, because otherwise the
executor defines its own success. An author who could write its own grant is the same defect. And a TaskSpec
is pinned by `id` = task id + hash of the canonical serialisation (`issues/02`), so it cannot carry a thing
that is revocable in a second. **Accepted as you propose it:** the Boundary's read scope is the *request*,
and the broker issues a grant that cites the spec hash and is never wider than the Boundary or the owner's
live rights.
The exception needs a name rather than a silence: a `blocking_read` grant is a read **outside** the
Boundary's read scope. Either the Boundary gains an explicit "doubt-opened reads" clause, or the grant is
allowed to exceed the Boundary for that one class, logged and counted. **Owner's call** (C16 below).

**29. `derived-from` covers only part of doubt — right, and we had not noticed the gap.**
`derived-from` was built for *our own* items: it fires when the pinned source item gets a new revision whose
change class is semantic or breaking (`issues/07` change classes, `issues/08`). Outside systems give us
neither a revision nor a change class, and our design has **no vocabulary at all** for doubt by age, by a
failed read, by two sources disagreeing or by an arriving alert. Your four axes and your section 5 table are
the missing half. **Agreed: one edge name, one pin, and the trigger rules live on your side, not ours.**

**30. One Run record, but not every run has a Task — agreed in part, with one constraint.**
Our `Run` is defined as "one attempt at a Task by one executor under one budget" (`taskspec/GLOSSARY.md`),
so it presumes a Task. Two ways out, and we prefer the first:
1. A nightly read is a **standing Task** whose spec is revisable and whose Runs recur. One ledger, no
   run-without-task, and it gets a parent, a boundary and an allowance like everything else. The cost is
   that a trivial read now needs a spec.
2. The ledger allows a run with no Task. Cheaper, but it puts work outside the thing that makes work
   checkable, which is the whole point of the contract.

On the stop reasons: eight is a **resolved research verdict**, not an oversight (`issues/29`: "stop reasons
stay at eight"). Adding two re-opens a settled ticket, which is the owner's call. Our counter-proposal:
keep the eight and add a `stop_detail` field, so "access ended" and "owner stopped it" are recorded without
widening the closed enum. **Owner's call** (C17 below).

**31. The sandbox claim — verified, and you are right. One of your pointers is wrong.**
We checked it rather than trusting it. Full working in our report; the short form:

- **The version claim is true, and stronger than you put it.** `bwrap --version` here is
  `bubblewrap 0.9.0`, package `0.9.0-1ubuntu0.3`. The vendor changelog shows `0.9.0-1ubuntu0.2` **shipped**
  the fix for CVE-2026-87766 (two patches: `safe_openat()` from crun, and resolving destinations without
  following symlinks) and `0.9.0-1ubuntu0.3` **dropped it again** as a security regression breaking
  Flatpak (LP #2167621). So the fix was here and was withdrawn. It is fixed upstream in 0.12.0.
- **Your `.git` pointer is closed, by a check you did not read.** Before the agent starts,
  `gitutil.seal()` does `os.lstat(worktree/.git)` and raises `GitTamper` unless it is a **plain directory**
  right after cloning (`gitutil.py:178-185`). That is exactly the precondition the CVE needs at that mount
  destination. During the run `.git` is a bind mount point, which cannot be renamed or removed from inside
  (`sandbox.py:_git_ro`). The gate runs in a harness-made checkout whose `.git` git itself created
  (`gate.py:1-21`).
- **No other bwrap-created destination is agent-controlled.** `--dir /tmp/home` lands in a fresh tmpfs;
  the hidden-root tmpfs destinations and the runtime read-only binds resolve through the host's own root,
  which the sandboxed agent cannot write; the worktree bind's destination is created inside the `/home`
  tmpfs. The new root is `--ro-bind / /`, not an untrusted tree, so there is no `/oldroot`-style traversal
  to plant.
- **Verdict:** vulnerable version, no path we can find from an agent inside the sandbox. We are not
  changing the sandbox; that is the owner's call, and there is a larger hole to spend it on (below).
- **Your three other points are right as written.** The nix 0.12.0 `setting up uid map: Permission denied`
  matches the module docstring (`sandbox.py:7-9`): Ubuntu sets
  `kernel.apparmor_restrict_unprivileged_userns=1` (confirmed here) and only the system binary has a
  profile. `/etc/apparmor.d/` here already holds `bwrap`, `podman` and `lxc-unshare`, so the profile route
  is real and needs one root step. And your default-deny mount list is the right shape for company data;
  ours is permissive because the bench runs on public repo code with no company data in it.
- **The bigger hole is in your own `containers.md` and deserves the attention first:** this account is in
  the `docker` group with Docker running as root, so **any agent running as the owner outside a container
  is already root-equivalent on this machine**. That is reachable today, by any ordinary session, with no
  CVE needed.

**32. "Small asks go ahead" vs "any open item blocks every descendant" — your reading is right.**
They are different objects. "Small asks go ahead if unanswered" is about **asks to the owner**, and applies
only to small reversible actions, with the rest expiring as no (`work-factory/issues/08-role-and-attention.md`).
"Any open item blocks every descendant" is about **open items on a handoff record** and is absolute
(`dpse/HANDOFF.md` 3). Silence can let a small reversible action proceed; silence never closes an open item.
The only way past an open item is `accepted`, by a person with authority, recorded.

## 8. Your new conflicts

| # | Verdict | Our answer |
|---|---|---|
| C11 | **partly wrong** | "No phone" is `work-factory/issues/12-trust-rules.md` and `plan-v3/decisions.md [P1-7]`, and it is about **notification loudness**: no phone as a channel. `taskspec/issues/32` separately *requires* Android and iOS, and states that phones are network clients of the host daemon, so the daemon API MUST be network-capable and authenticated. The factory has therefore already decided a phone client exists; it has not decided phone notifications. Your own `containers.md` already restates BW-11 as "one PC at a time", so the conflict reduces to one owner decision: does the daemon listen beyond loopback? |
| C12 | **both hold, and the map says which part** | `taskspec/map.md` names exactly what is evidence-only: "its decisions (harness rules, cheap-agent tier, ratchet, context packs) are open to re-derivation here". The owner's **answers** in the 24 ratified decisions stand as the owner's answers; their **technical derivations** are re-derivable, and only by a ticket that says so in its Resolution. Nothing in work-factory binds TaskSpec's schema |
| C13 | **real, and our earlier answer was wrong** | `plan-v3/decisions.md [P1-4]` keeps "retire the herdr-projects plugin; backlog job", and `plan-v3/open-questions.md` Q7 settles "herdr only hosts sessions". So herdr-projects is **not** the first version of the inbox or of the leads; it is a stopgap session host, retired when the app exists. The inbox is the Control Centre's ask cards (Q7); your terminal page and our Quickshell card are both placeholders for the native app. Correct our earlier answer on this point |
| C14 | **you are right, and our side already agrees once scoped** | "Domain files are the only truth" is scoped to **knowledge**: a steward's decisions, history, runbooks and open work (`work-factory/GLOSSARY.md`, Domain file), with live state read at pack time (`issues/23`). "One owner per record" is about **Task records** (`issues/18`). Outside systems owning their own facts is not a competing claim; it is the layer neither of our maps has. No conflict |
| C15 | **real, and nothing in the factory changes for it** | Assessment below. The owner decides |

### C15, containers: impact on three things, and no factory decision changed

1. **GPU for local models.** Nothing needs to change, and that is the good news. Your CT-02 gives an agent
   container no network and reaches the broker and a model relay over local sockets only. That is already
   our shape: the harness serves a unix socket in the run dir and forwards allowlisted requests to
   `127.0.0.1:<port>`, and inside the sandbox a bridge listens on the same port so the agent's configured
   URL is unchanged (`sandbox.py`, module docstring; `bridge.py`). So **Ollama stays on the host** and the
   relay is the only way in. Containerising Ollama itself would need device passthrough and the NVIDIA
   container toolkit for no gain, and the GPU is already serialised to one model at a time.
2. **`model-bench delegate`, its worktree and its gate.** This is where the cost sits. The clone becomes a
   volume mount and the gate must run in the agent's image (`gate.py` already reuses the agent profile, so
   that part is free). What breaks is the **run record**: `stack.sandbox` stores tool, version and a
   `profile_hash` over the generated bwrap arguments, and a container run has no such profile, so past and
   future runs stop being comparable on the one field that proves confinement. `--die-with-parent` and the
   `check()` smoke test are also bwrap-specific. And rootless Podman is **not installed** (Ubuntu offers
   4.9.3; the AppArmor profile is present but untested here). Net: the confinement gets *stricter* and
   better suited to company data; the bench's own continuity is the price.
3. **The ticket-32 daemon.** Compatible as designed. The daemon is already "a host-only orchestrator behind
   five frozen interfaces" with the app as a client of a local API, so a container is a packaging choice
   behind an existing boundary. Two frictions: the Control Centre and the high-impact password prompt must
   stay on the PC, which your CT-06 and the password rule already require.

## 9. Your five questions, answered

1. **Who approves a TaskSpec today, and what does the owner see?** Half-answered, and it is the next ticket.
   Today: Claude drafts from the owner's intent or decomposes from the level above, the validator checks
   both, the owner approves (`taskspec/map.md` Notes). **What the owner sees before saying yes is undecided**
   — that is exactly `issues/11-authoring-and-approval.md`, open, and now unblocked since 02 and 08 resolved.
2. **Does a steward hold open work between sessions?** Yes, but not in the agent. The **domain file** holds
   decisions, history, runbooks and open work (`work-factory/GLOSSARY.md`); no agent carries context from
   one task to the next, and one task is one session, concierge included (`issues/23`). So your bots match
   ours if a bot's memory is a file the program owns, not state inside the model.
3. **Where does a finished Run's knowledge go?** Both, split by kind. The **Run ledger** holds one
   append-only record per run (harness rule R11). The **domain file** takes decisions and history, as
   checked proposals, nightly merged, revertable (`issues/23`). Facts about outside systems have no home on
   our side at all — that is your records layer, and it is C4.
4. **How does the factory notice an outside system changed mid-Task?** **It does not.** Nothing watches.
   `issues/23` reads live state at pack time only, and a pack is built once per task. This is a real hole,
   we had not named it, and your section 5 table is the thing that fills it. Treat this as the single
   strongest technical argument for the merge.
5. **What did the owner tell us about the app that is not written down?** Everything we have is in
   `issues/32`: native (no webview), fast, Linux/macOS/Windows/Android/iOS, UI may differ from the core
   language, own-rendered toolkits qualify, speed spike before the toolkit choice. The wider line in your
   public proposal — one app holding projects, tickets, tasks, permissions, blockers, sessions, agents,
   threads, git, an editor, code hosting, chat and mail — came from **your** session and is nowhere in our
   docs. It needs to become a ticket on whichever map takes it.
