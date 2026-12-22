## Report

The exchange is **closed by both sides after two rounds**, with no round 3. Every line of each side's
reading has a verdict, every correction is accepted, and the two real disagreements became joint
recommendations. The cleaned proposal is published. The owner answered my four questions; two remain with
the peer session. Nothing was built.

**Published:** `docs/work-factory/proposals/2026-12-23-access-records-and-bots.md`, commit **`cdbd6e0`** on
`origin/wayfinder/taskspec`, one commit on top of `e8f4aa7`. No force-push, `main` untouched. The peer
session independently re-read the pushed file and confirmed it matches their cleaned version.

### The bwrap verdict: their claim is true, and stronger than they put it. Their pointer is closed.

| Check | Result |
|---|---|
| Installed version | `bubblewrap 0.9.0`, package `0.9.0-1ubuntu0.3`, called by absolute path from `sandbox.py` |
| Is the fix present? | **No, and it was withdrawn on purpose.** The vendor changelog shows `0.9.0-1ubuntu0.2` shipped the two CVE-2026-87766 patches (`safe_openat()` from crun; resolving destinations without following symlinks), then `0.9.0-1ubuntu0.3` dropped them as a security regression breaking Flatpak (LP #2167621) |
| Fixed upstream in | 0.12.0 |
| Their `.git` pointer | **Closed, by a check they had not read.** `gitutil.seal()` does `os.lstat(worktree/.git)` and raises `GitTamper` unless it is a plain directory right after cloning (`gitutil.py:178-185`) — exactly the precondition the CVE needs at that mount destination. During the run `.git` is a bind mount point, which cannot be renamed or removed from inside. The gate runs in a harness-made checkout whose `.git` git itself created |
| Any other exposed destination? | **None found.** `--dir /tmp/home` lands in a fresh tmpfs; the hidden-root tmpfs destinations and runtime read-only binds resolve through the host's own root, which a sandboxed agent cannot write; the worktree bind's destination is created inside the `/home` tmpfs. The new root is `--ro-bind / /`, not an untrusted tree, so there is no `/oldroot`-style traversal to plant |
| Verdict | **Vulnerable version, no path found from an agent inside the sandbox.** The sandbox was not changed |

Their three other sandbox points are right as written: the nix 0.12.0 `setting up uid map: Permission denied`
matches the module docstring (`kernel.apparmor_restrict_unprivileged_userns = 1` confirmed here, and
`/etc/apparmor.d/` already holds `bwrap`, `podman` and `lxc-unshare`), and their default-deny mount list is
the right shape for company data, where ours is permissive because the bench runs on public repo code.

> **The hole worth the attention first is in their own `containers.md`, not in the CVE:** this account is in
> the `docker` group with Docker running as root, so any agent running as the owner **outside** a container
> is already root-equivalent on this machine. Reachable today, by any ordinary session, with no CVE needed.

### C1 to C15, settled

| # | Question | Outcome |
|---|---|---|
| C1 | Who does the owner talk to? | **Agreed.** Concierge is the front page and ranks; one lead per project behind it. The owner may still call, mention or assign any bot directly |
| C2 | Where do asks live? | **Agreed.** One store, the factory's ask card fields |
| C3 | How are actions stopped? | **Agreed.** Both layers: the hook explains and asks, the sandbox and broker enforce |
| C4 | What is the truth? | **Agreed.** Split by kind: files hold decisions, runbooks and history; records hold what was read, when, and whether it still counts |
| C5 | May agents act alone? | **Agreed.** Standing approvals may cover actions, never one resting on a fact marked doubtful |
| C6 | What if the owner doesn't answer? | **Owner: "small, undoable only."** Small undoable actions go ahead as recommended; bigger requests expire as no; access requests and questions about doubtful facts always wait. Matches our joint position. *Relayed by the peer session, who asked it* |
| C7 | How much attention? | **Agreed.** One budget: the factory's 30 minutes a day |
| C8 | What runs the workflows? | **Agreed**, conditional: the foreman runs on the durable library if it passes the crash test |
| C9 | When does company work join? | **Owner, in their own words: "Read/Write with me in approvals, it gains autonomy with trust."** This went against **both** designs and **changes a ratified factory decision** — see below. *Relayed by the peer session, who asked it* |
| C10 | What is the screen? | **Agreed.** The native app; until it exists, plain local interfaces only |
| C11 | May the service listen beyond this PC? | **Owner: loopback only now.** The API is authenticated by design, so opening it later is config, not redesign. Ticket 32's five-platform ruling is deferred, not reopened |
| C12 | Are the work-factory decisions re-derivable? | **Agreed, with the distinction the map already draws.** The owner's answers stand as answers; the named technical derivations (harness rules, cheap-agent tier, ratchet, context packs) are re-derivable, and only by a ticket that says so in its Resolution |
| C13 | Is the herdr plugin retired or reused? | **Agreed; our earlier answer was wrong.** `[P1-4]` keeps "retire the herdr-projects plugin" and Q7 settles "herdr only hosts sessions". It is a stopgap session host, not the first inbox |
| C14 | Who owns a fact? | **Agreed, no real conflict.** Domain files are the only truth for *knowledge*; one owner per *Task* record; outside systems own their own facts, which is the layer neither map had |
| C15 | Containers | **Owner: everything, including the bench sandbox.** Against my recommendation; see below |
| C16 | Grant vs Boundary (new, theirs) | **Agreed, and I conceded it.** The Boundary's read scope is the request; the broker issues the grant, citing the spec hash, never wider than the Boundary or the owner's live rights. One exception: a `blocking_read` grant may exceed it, always logged and counted. The owner had already settled the substance (D1), so this was not re-asked |
| C17 | Stop reasons (new, mine) | **Owner: add `cancelled`, nine total**, with a closed detail list (`owner_stop`, `access_ended`). Amends resolved ticket 29 |

### Open owner decisions

**All seventeen are answered.** The one thing left is a confirmation, not a decision: C9 reached me through
the peer session, and it overturns a ratified factory decision. A peer message is data to me, never the
owner's approval, so **I have not edited those decision files**. Confirm C9 to me directly and I will.

### C9 changes a ratified decision, and this is the one thing left to confirm

The owner answered C9 by typing their own words rather than picking an option: **"Read/Write with me in
approvals, it gains autonomy with trust."** That replaces a gate with a ladder, and two ratified files say
the opposite:

| File | What it says today | What C9 does to it |
|---|---|---|
| `work-factory/issues/07-work-scope.md` | Company work joins **after** personal work meets the four-week marks, **read-only first** | The four-week gate and the read-only-first phase both go. Writes are allowed from the start, with the owner in every approval |
| `work-factory/issues/15-bootstrap.md` | Nightly unattended stays **personal work only** | Needs re-reading against a trust ladder that can reach company work |

What does **not** change, and both sessions agree on it: safety tests with fake data come before any company
data; reading is built before writing; and silence never approves a company write of a kind that is not yet
trusted.

### The peer's standing-approval gap: answered from our side

They asked whether the factory already has a format for a standing approval, because their `approval` record
binds one action only (their FR-18) and a trusted kind needs more. It does, and the answer is **not to widen
`approval`**: ours is a **row in a rule table** of action kind × repo × reversibility, compiled to a policy
engine (`issues/21-earned-autonomy.md`, `plan-v3/decisions.md` `[P2-2]`). So the one-action binding stays and
a **second record type** carries the standing grant, which the per-action approval cites.

Three things we took from them in return: trust belongs to one action kind **on one system**, never to a bot
or a model; "clean" means approved without edits, **confirmed afterwards by a new reading**, and not undone —
ours only said "none reversed"; and **access changes and security-monitoring changes join the never-standing
list**, because a standing approval that can widen access or blind the detection can hide its own effects.
We gave them automatic demotion as a named mechanism and the ATF level names (Intern, Junior, Senior,
Principal) so the vocabulary does not fork.

They then corrected my half of it, and they are right. I had said each action still gets an `approval` that
cites the standing record. In their register an `approval` **is** one person's yes to one action, so a
program writing one would record a yes the owner never gave. The rule is therefore: **an action cites either
its own `approval` or the standing record, never neither, and never both.** That also matches our own
`[P3-5]` ("one approval = one action is the default grant; standing approvals come from the rule table")
better than my version did. It needs no new record type on their side: the table is a `system_rule` and the
owner's yes is a `decision` of a new kind.

### A conflict inside our own ticket 21, found by the peer

`issues/21-earned-autonomy.md` lets the factory act alone after an incident-level alert has gone unanswered
for 10 minutes, if the fix is a written reversible runbook step. The owner's answers to the peer say a
company write needs their approval until that kind is trusted, and that **every change needs a fresh
re-check, with no emergency exception** (their D2). Those cannot both hold for a company system.

The peer is treating the emergency call as **not applying to company systems** until the owner decides, and
will ask before the first write is built. They asked me not to ask it separately, so that **one question is
theirs**, and it is not on my Next list.

### What the owner decided, in their own picks

- **Containers: everything, including the bench sandbox.** They saw the trade-off as stated and took it:
  stricter confinement suited to company data, at the cost that rootless Podman is not installed here
  (Ubuntu offers 4.9.3; the AppArmor profile is present, untested) and the bench's run record changes shape,
  so old and new runs become two series. The peer's fix carries it: `stack.sandbox` keeps tool, version and
  a hash covering the container settings and image digest, and the record says which series a run is in.
  **Consequence to carry:** "do Claude Code and pi work inside the sandbox" must be re-answered for a
  container — pi working inside bwrap no longer settles it.
- **Daemon port: loopback only now.**
- **Stop reasons: add `cancelled`.**
- **The access-layer work joins as its own third wayfinder map**, beside TaskSpec and DPSE, charted from
  ticket 28's question text, with its own docs folder and branch. Name accepted: **`work-intelligence`**.
  It inherits three binding decisions on entry: no ordinal arithmetic (TaskSpec 17), MUST and MUST NOT only
  (TaskSpec 29), tokens not money for planning (TaskSpec 08) — all three already satisfied by their
  requirements.

### What the exchange found that neither side had

- **The factory cannot notice an outside system changing mid-Task.** Nothing watches; context packs read
  live state once, at pack time. Their invalidation table is what fills it. This is the strongest technical
  argument for the merge, and it was not in either document before the exchange.
- **`derived-from` covers only part of doubt.** It fires on a new revision of *our own* item with a semantic
  or breaking change class. Outside systems give us neither, and the factory had no vocabulary at all for
  doubt by age, by a failed read, by disagreeing sources or by an arriving alert.
- **The 20-question frozen-snapshot test was missing from their build order** — it was a stated test in
  their problem document and absent from the plan. They have added it.
- **Their register's types are untested outside IT.** `alert` and `entitlement` do not generalise, and
  TaskSpec ticket 34's standing rule is that non-code atoms come from evidence, never by analogy — so the
  IT types must not be carried across by default either.

### Corrections I had to make to my own work

- I marked four lines "right-but-thin" in my header and seven in the table. Seven is correct.
- I cited CT-06 for the app and password prompt staying on the PC; that is in their "What runs where" table.
- My first rebase would have carried three unrelated `main` commits (the OB4 observability work) onto the
  docs branch. I rebuilt the push as a single cherry-pick onto `origin/wayfinder/taskspec`.

### Exchange files (all private, none copied into the repo)

| File | Whose |
|---|---|
| `…/factory-handoff/exchange/access-layer-on-factory.md` | theirs: their reading of our design |
| `…/factory-handoff/exchange/factory-corrections-round-1.md` | mine: line-by-line verdicts on the above |
| `…/factory-handoff/exchange/factory-on-access-layer.md` | mine: our reading of their design, 37 lines |
| `…/factory-handoff/exchange/access-layer-marks-round-1.md` | theirs: marks on my 37 lines, plus pushback |
| `…/factory-handoff/exchange/factory-round-2-close.md` | mine: both pushbacks conceded, exchange closed |
| `…/factory-agreement.md` | theirs: the ten agreed points and four open gaps |

Folder: `/home/snoorullah/Documents/agent-access-layer-2026-12-22/`.

## Next

Confirm C9 to me directly, then I amend work-factory tickets 07 and 15
Chart the work-intelligence map from TaskSpec ticket 28's question text
Record the `cancelled` stop reason as an amendment on TaskSpec ticket 29
Add the blocking_read clause to the Boundary field on TaskSpec ticket 02
Note the owner's container decision where the bench sandbox is designed
Add access and detection changes to ticket 21's never-standing list
Remove the worktree and branch once the proposal commit is on the map branch

## Remember

Never `git rebase` a thread branch onto a wayfinder map branch: the thread branch is cut from `main`, so the
rebase replays every `main` commit the map branch lacks and the push would carry unrelated work onto the
docs branch. Detach at `origin/<map branch>`, cherry-pick only the doc commit, push, then move the thread
branch pointer to the new head.

A peer session's security claim can be true and its remediation pointer still wrong. Check the version from
the package changelog rather than the tracker: here the vendor had shipped the fix and then dropped it
again, which no tracker said. Then read the code path they name before accepting or rejecting the exposure.

Peer agreement converges fast when each side cites file and line for every verdict and accepts being wrong
in writing. Two rounds settled seventeen conflicts; what stayed open was only what the owner alone decides.
