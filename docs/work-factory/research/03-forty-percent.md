# Is 40% of work for cheap agents realistic?

Window: 2026-11-09 to 2026-12-07 (28 days, file mtime + message timestamps).
Script: scratchpad `tok.py` (usage sums), `pr.py` (PR labels).

---

## TL;DR

> 40% **by task count**: yes, already true. 40% **by tokens**: no, ~3% today, ~11% ceiling.

1. **By count**, 42% of sessions are fully specifiable. Almost all are one template (security-review spawns), not real work.
2. **By tokens**, those sessions are 2.5% of output. 89% of tokens sit in 16 long judgment sessions.
3. **By plan PRs**, 34% (37 of 110) are cheap-ready; 21% of agent-hours.
4. With a stronger model writing specs, 66% of PRs and 54% of hours become cheap-eligible.
5. Raising it needs a metric choice first: count, hours or tokens. Ticket 05 (measures) must pick.

---

## 1. Token baseline (28 days)

Cache reads dominate: 8.82B of 9.82B total tokens. Fresh = input + output + cache-creation.

| Bucket | Input | Output | Cache create | Cache read | Total |
|---|---|---|---|---|---|
| **All** | 0.1M | 38.6M | 356.8M | 8,820.5M | **9,216M** |

Per week (ISO weeks, millions of tokens):

| Week | Output | Cache create | Cache read | Fresh (out+create) |
|---|---|---|---|---|
| W46 (Nov 9) | 6.1 | 37.2 | 1,372.5 | 43.3 |
| W47 | 19.8 | 160.1 | 3,945.0 | 180.0 |
| W48 | 2.8 | 37.3 | 1,257.8 | 40.1 |
| W49 | 9.9 | 120.6 | 2,227.5 | 130.5 |
| W50 (Dec 7, 1 day) | 0.0 | 1.6 | 17.7 | 1.7 |

> Load is spiky: W47 is 4x W48. A flat budget will either starve W47 or idle W48.

Per project family (company work is anonymised):

| Project | Output | Cache create | Cache read | Share of total |
|---|---|---|---|---|
| `company-1` infra repo + its worktrees | 21.2M | 196.2M | 4,129M | 47% |
| `personal-0` home root | 6.9M | 86.9M | 2,638M | 30% |
| `company-2` herdr project lanes | 10.3M | 71.4M | 2,029M | 23% |
| `company-3` app-repo worktrees | 0.1M | 2.3M | 24M | 0.3% |

- Company work is about 70% of all tokens.
- `personal-1` (dotfiles repo) shows no usage: work done from the home root is counted in `personal-0`.

Per model:

| Model | Output | Cache create | Cache read |
|---|---|---|---|
| `claude-sonnet-5-5` | 15.7M | 159.2M | 2,578M |
| `claude-opus-5` | 14.5M | 103.0M | 3,315M |
| `claude-fable-5-2` | 3.7M | 39.1M | 604M |
| `claude-opus-5-5` | 3.3M | 36.6M | 2,042M |
| `claude-haiku-5-5` | 0.9M | 13.0M | 101M |
| `claude-opus-4-8` | 0.3M | 3.3M | 100M |
| `claude-fable-5-1` | 0.3M | 2.4M | 78M |
| `claude-haiku-4-5` | 0.0M | 0.2M | 2M |

- **Finding:** `claude-opus-5-5` (banned in the routing rules) carries 3.3M output and 2.0B cache reads.
- **Finding:** Haiku is under 0.5% of fresh tokens; Tier 1 is barely used.
- Local models do not appear here at all (Ollama is not logged by Claude Code).

---

## 2. Task shapes: last 28 days of sessions

66 top-level sessions with usage in the window (subagent files are counted in section 1, not sampled here).
Only the first user message and tool names were inspected.

Rules used:

| Class | Rule |
|---|---|
| **A** fully specifiable | First message is a fixed template or a written procedure; read-only or structured output; under 12 turns; no user steering |
| **B** spec once by a stronger model | First message is "read the brief and do it" (a coordinator wrote the spec); bounded scope; tools are Bash, Edit, ERP calls |
| **C** judgment | Free-form user ask, coordinator role, incident work, design work, or over 150 turns |

Result:

| Class | Sessions | % of sessions | Output tokens | % of output |
|---|---|---|---|---|
| **A** | 28 | 42.4% | 0.22M | 2.5% |
| **B** | 22 | 33.3% | 0.75M | 8.4% |
| **C** | 16 | 24.2% | 7.95M | 89.2% |

Composition of A:

- 27 of 28 are the same two templates: "review this change for security vulnerabilities" and "validate these candidate findings".
- 1 is a ticket-desk refresh that follows a written procedure.
- These are already harness-shaped. They are not evidence that ordinary work is cheap-ready.
- Without them, A is 1 of 38 sessions (3%).

Composition of B:

- 22 lane workers, each started by "read the brief and do what it says".
- Mean 56 turns, max 152, ERP update calls in most.
- The briefs exist because a stronger coordinator wrote them: B is already the live pattern.
- Open question for ticket 04: can a local model hold a 50 to 150 turn Bash and ERP loop?

Composition of C:

- 5 coordinator or "continue the work" sessions (700 to 1,900 turns each).
- Incident triage, ticket sweeps, close-out chains, worktree setup, a design-reading task.
- These alone are 89% of output tokens.

Caveat: classification is by first message and tool mix, one pass, by me. Treat the split as +/- 5 sessions.

---

## 3. The plan's 110 PRs

Source: `ROADMAP.md` rows (112 rows; 2 marked "not in totals" excluded).
Rules for PRs:

| Class | Rule |
|---|---|
| **A** | Rename, delete, lint, doc, config move, test harness, small wiring; no **R** flag; seams exist |
| **B** | Feature code with clear seams that needs a written spec first (UI card, new reader, CLI verb) |
| **C** | **R**-flagged (Opus review), or touches send gates, enforcement, policy, ERP writes, registry/leases, state machines, supervision, or depends on a pending `[P*]` decision |

| Class | PRs | % of PRs | Agent-hours | % of hours |
|---|---|---|---|---|
| **A** cheap-ready | 37 | 33.6% | 51.0 | 21.1% |
| **B** after a spec | 34 | 30.9% | 80.4 | 33.3% |
| **C** judgment | 39 | 35.5% | 110.0 | 45.6% |
| **Total** | 110 | | 241.4 | |

- A + B = 71 PRs (64.5%), 131.4 h (54.4%).
- Every **R**-flagged PR is in C by rule.
- Every PR names Sonnet as implementer. No PR assumes a local model. The plan's own "cheap tier" is Haiku-or-Sonnet, not a local model.
- Hand-labelled A rows: `G-0`, `N2`, `N11`, `D03-0`, `D03-1`, `D03-2`, `D06-1`, `D08-1`, `C1`, `C2`, `C8`, `G-3`, `A5`, `D10-8..11`, `G-7`, and 20 others (full list in `pr.py`).

Caveat: the plan labels hours in different units (F, O, T, W) and says "+/- 2x". Hours are the least-bad common column.

---

## 4. Is 40% realistic today?

| Measure | Today | Ceiling with specs | 40% met? |
|---|---|---|---|
| Sessions (count) | 42% A | 76% A+B | Yes, but A is mostly one template |
| Plan PRs (count) | 34% A | 65% A+B | Close; 3 PRs short |
| Plan agent-hours | 21% A | 54% A+B | No today; yes with specs |
| Claude Code output tokens | 2.5% A | 11% A+B | **No** |
| Total tokens (cache incl.) | n/a | n/a | Cache reads are 96% of volume, not shiftable to a local model |

> Verdict: 40% is realistic only as a share of **tasks or PR hours**, and only once specs exist. As a share of **tokens or cost** it is not.

Why tokens stay out of reach:

1. 89% of output tokens are in 16 long sessions. Each is coordinator or incident work needing judgment.
2. B sessions average 56 turns; local models are unproven on that length (ticket 04).
3. Cache reads are 96% of volume. A local model has no equivalent saving, so moving a long session local changes cost differently than token counts suggest.

---

## 5. What would raise it

In order of leverage:

1. **Pick the metric.** Tasks, hours or tokens each give a different answer. Recommend PR-hours plus a separate fresh-token ceiling. (ticket 05)
2. **Template the recurring A work.** The 27 security-review spawns are already templates; run them on Haiku or local and log them. Saves little but proves the harness.
3. **Make the brief the unit of work.** B is already live (22 lane sessions). Standardise the brief schema (inputs, files, check command, stop rule) so a cheap agent can take it.
4. **Split the C coordinators.** 5 coordinator sessions are 89% of output. Moving status sweeps, ERP bookkeeping and mirror updates out of them into scripted jobs shrinks C without any model change.
5. **Raise Haiku use.** It is under 0.5% of fresh tokens today. "Does X exist / is it merged / is it synced" checks belong there.
6. **Stop the banned-model leak.** `claude-opus-5-5` appears in 3.3M output and 2.0B cache reads; fix routing before measuring savings.
7. **Add deterministic gates** (tests, `helm template`, lint) per PR so C-by-risk PRs can fall to B. Gates move PRs between classes more than model choice does.
8. **Spec the 34 B PRs once** (about 80 agent-hours of work, one strong-model pass) before dispatch.

Open items for other tickets:

- Ticket 04 (cheap tier): reliability of a local model over 50 to 150 turn loops; not measured here.
- Ticket 05 (measures): the metric choice in step 1.
