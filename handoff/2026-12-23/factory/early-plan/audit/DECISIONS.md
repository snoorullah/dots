# Decisions — deduplicated across 12 domains, grouped by phase

> Recommended option is **first** in every row. Nothing is applied without your yes.
> **BLOCKS P0** = the matching Phase 0 PR cannot start until you answer.
> Every row will reach you as an `AskUserQuestion` picker, ≤ 5 live at a time.

Counts: **16 block Phase 0** · 14 in Phase 1 · 11 in Phase 2 · **12 in Phase 3 (incl. the three
rule changes — never defaulted)** · 6 in Phase 4 · 4 in Phase 5 · 1 table of stated defaults.
~120 domain rows collapsed to 63. The domain id(s) each row absorbs are in the last column.

Rev 4: a completeness critic found nine things you said plainly that were being applied as
defaults or left unowned. They are rows now — the notification look `[P0-16]`, the freeze
horizon vs "80-90% laid out" `[P0-14]`, the quick-settings gear `[P0-15]`, zero terminal menus
`[P0-6]`(b), the token ceiling's safe option first `[P0-13]`, per-task human minutes `[P2-10]`,
the archive summary `[P2-11]`, whether the brake ever stops you `[P3-6b]`, and ERP tracking of
the ERP-write go-live `[P3-10]`. Six cross-domain rulings added to §7.

---

## 0. Block Phase 0 — answer this week

| # | Decision | Options (recommended first) | Why | Absorbs |
|---|---|---|---|---|
| `[P0-1]` | **Approve the Phase 0 scope** in `ROADMAP.md` | **lanes A-E (22 PRs, 295 min)** · lanes A-C only (dummy actions, notifications, palette, detour; 26 h / 205 min) · conventions only | Lanes D (timeblocks) and E (ids) can slide to week 2; nothing in A-C waits on them | D12 `[P-1]` |
| `[P0-2]` | **Wallpaper: honest preview or the desktop follows the wallpaper?** | **`B` honest preview** · `C` accent follows wallpaper (rewrites `dots-theme.tmpl:174-176` + `tests/theme.sh:12-18`; some wallpapers fail contrast gates; a new domain) | The bug is literally the picker; `C` is a separate design change | D11 `[D-1]` |
| `[P0-3]` | **Hide-not-grey + the day-one removal table + one keymap** (`d`=Done, `n`=Deny, `a`=Answer, `y` copy, `u` undo, `J` jump, `j k` move) | **(a) approve: ~20 controls disappear on day one per D02 §16.1, each with a named restorer — incl. the 4 `WorkPage` row buttons (back in `D02-10`, Phase 4), the 4 unbuilt Scratch tabs (`Ask` → the concierge; the rest only on a proposal), `HandedCard`'s `See what was sent` (back in `D02-9`)** · (b) same but greyed-with-reason · (c) no removals until every backing domain ships | Buttons vanish across the CC, both popovers, sidebar, Scratch, moments; unapproved it reads as regression. The gear is its own row, `[P0-15]` | D02 `[D-6]` `[X-4]`, D05 §3.5 |
| `[P0-4]` | **Salah buttons + the 8 unbuildable quick-settings rows** | **(a) Salah mode real; Snooze relabelled 5 m; Tomorrow hidden until D03-5; 8 rows render nothing + one muted footer line** · (b) un-stub all four now, fake Tomorrow · (c) leave greyed | A button showing today's times for tomorrow is worse than no button | D02 `[D-5]`, D03 `[P-11]` |
| `[P0-5]` | **Spec cap 60 → 120 lines** (`cc-ui.sh:111`) | **(a) raise to 120** · (b) keep 60, shard `cc-verbs.md` · (c) retire the cap | `cc.md` is at 60/60 today, not "14 left" as conventions claims; sharding is working around the rule | D02 `[D-8]`, conv §11 #9 |
| `[P0-6]` | **Menus go, TUIs stay; 4 direct repoints (`Super+P` `M` `N` `,`) — and how many terminal menus keep a keybind** | **(a) three stay** (`Super+A` fzf until `D03-10`; `Super+Esc` away-pick fallback for when Quickshell is down; `Super+Shift+W`'s QS successor is `D11-1`) · **(b) zero — the brief's "don't want to have their keybinds even"**: `D03-10` moves into Phase 0 lane D (+0.4 h there, −0.4 h Phase 2), `D10-1` deletes the `H:363` fallback bind (−0.3 h); cost: with Quickshell down you type `timetrack-away-pick` in a terminal, no key · (c) two gone, keep only the `Super+Esc` fallback · prefix-only binds · keep otter | "otter" is `otter-launcher` 0.7.5, not a typo. (a) is recommended because the fallback is the one bind that still records an away reason when the shell is down; (c) is the honest reading of "their keybinds" if you want fewer | D10 `[D10-1]` `[D10-1b]` `[D10-2]` |
| `[P0-7]` | **Company data already in public history** — 23 tracked files name the org, your full name, both work emails; the masjid geo is in 4 commits | **(a) accept + strip forward: D10-1, D03-1 and `G-0` remove it from HEAD; `R-name`/`R-geo`/`repo-hygiene.sh` prevent re-introduction; history stays** · (b) `git filter-repo` + force-push · (c) make the repo private | **Leads disagree 2:1.** D10 and D03 say rewriting un-publishes nothing GitHub's event API and any fork already mirror, breaks every clone and every SHA in the ledger, and there are no secrets. D12 recommends the scrub. Does **not** block `G-0`. Not `[P0-12]`-defaulted | D12 `[P-6]`, D10 `[D10-8]`, D03 `[P-3a]` |
| `[P0-8]` | **`dots-work/erp-tracking/` skill dir** | **keep untracked + `.gitignore`d, hand-copied like `work.conf`** · move to a private repo · redact and track | Company skill in a public tree; `G-0` needs the path list | D12 `[P-8]` |
| `[P0-9]` | **Salah geo + Jumuah + where `salah week` computes** | **move lat/lon/city/masjid/`METHOD`/`MADHAB`/`TZ` to `~/.config/dots-work/salah.conf`; R-geo over render and source; a Jumuah weekday line; `adhd-prayer-times.sh --days N`, timetrack only parses** · leave as is · pull `adhanpy` into timetrack | timetrack stays pure-stdlib (`default.nix:1-7`); the public repo names a masjid today | D03 `[P-3]` `[P-18]` |
| `[P0-10]` | **Timeblock store + one focus engine + defaults** | **v10 = 4 tables (`plan` `block` `block_event` `anchor`), timestamped backup, scripted down-path; `block` is the store and `focus.json` a projection, 25-min default deleted; lead 15 · after 25 · reserve 15% (min 45) · min block 25 · replan 08:00 · `DRIFT_SEC` 300** · all 9-13 tables at v10 · keep two timers | The store of record for your own time — 20 min of schema review is the honest cost. The freeze horizon is split out as `[P0-14]` | D03 `[P-13]` `[P-1]` `[P-4]` |
| `[P0-11]` | **Conventions core batch for C1-C3** | **accept: registry at `~/.local/state/dots-factory/` · 8 additive ledger fields · name grammar `<role>-<work>-<slug>` ≤ 32 · SQLite + `fx_*` token mirror · ledger stays in `~/.claude/ticket-desk/`** · strike any row | Each has one real alternative and the file argues it; a batch keeps it to one picker | conv `[D-1]` `[D-2]` `[D-4]` `[D-6]` `[D-8]` |
| `[P0-12]` | **What happens to a question you do not answer** | **7 days of silence = the recommended option, applied, logged, one-key reversible — EXCEPT the three rule changes `[P3-1..3]`, `[P3-1b]`, `[P3-6b]`, `[P0-7]`, `[P0-16]`, `[P4-6]` and anything irreversible, which wait for your words** · the item parks · nothing moves | ~63 pickers over ~9 weeks is attention you do not have. A look you called ugly is never defaulted | D12 `[P-7]` |
| `[P0-13]` | **Program token ceiling — the number cannot be set honestly yet** | **(a) defer the number: Phase 0 runs on per-PR 1.5× aborts only (already in every row); `D06-2`'s first full ledger week yields one measured number in one unit, and this picker is asked ONCE then with the number beside it** · (b) one hard stop at `300,000k`/wk (total incl. cache) of factory-TAGGED spend now — a placeholder from n = 1 day in units `PLAN §8` says differ 89-168× across domains · (c) `250,000k` · (d) no ceiling ever | Rev 3 put the placeholder first. A ceiling in a unit no two domains share is a number, not a brake; the 1.5× abort is the brake that exists today | D12 `[P-2]`, D03 `[P-16]` |
| `[P0-14]` | **The freeze horizon vs "80-90% of every week laid out"** (D03 §8.2a, `[P-21]`) | **(a) blocks only for the next 3 days until 20 closed blocks exist (~2-4 weeks); days 4-7 carry objectives + a minute budget, drawn as `~ 4h` cells; widens to 7 days by itself** · (b) all 7 days blocked from day one at `pad = 1.5` — the literal ask, re-laid every 08:00 and wrong by Wednesday until `pad` is measured · (c) 5-day horizon | Rev 3 buried this inside `[P0-10]`'s defaults. For the first weeks "laid out" means budgeted, not blocked, for days 4-7; you should know that before `D03-3` builds it. **Blocks `D03-3`** | D03 `[P-21]` `[P-4]` |
| `[P0-15]` | **The quick-settings gear** (`QuickView.qml:38-42`, `live:false`, screenshot 4) | **(a) approved deletion in `D02-1b` — the system's settings are files (`habits.toml`, `work.conf`, `iqamah.conf`), there is no page to open** · (b) `open-config` verb: gear opens `habits.toml` in `$EDITOR` (+0.3 h) · (c) a settings page — a new domain, unestimated | Rev 3 hid it with "not planned", a silent deletion. Now it is yours. **Blocks `D02-1b`** | D02 §9, §16.1 |
| `[P0-16]` | **What the notification centre LOOKS like** (screenshots 5-6, "ugly as shit"; memory `design-changes-need-approval`) | **(a) `N1` renders two PNG variants of D01 §6.2/§6.3 from one fixture set — `A` dense list rows · `B` card tiles with an icon tile — you pick one; `N3`/`N4` build only the pick (+0.3 h in `N1`)** · (b) approve §6.2/§6.3 as written, no PNGs · (c) you sketch, we build | Sections (Waiting/Now/Earlier), group headers and card layout were arriving as "stated defaults". `N1`/`N2` (dismiss, expiry) do not wait. **Blocks `N3` only.** Never `[P0-12]`-defaulted | D01 `[D-15]`, §6.3a |

Not a decision, pre-approved by memory, done in Phase 0: `settings.json:79` → `claude-opus-5`;
`.gitignore` gets `.audit/` `.claude/` `dots-work/` (`G-0` absorbs D03 §0, D06 §0, D07 P1 c1, D11 §3).

---

## 1. Phase 1 — asked when Phase 0's gate passes

| # | Decision | Options (recommended first) | Why | Absorbs |
|---|---|---|---|---|
| `[P1-1]` | **Conventions batch for C4-C8** | **accept: lease table with `agent-claims` as the front · tab-per-task in a project workspace · `sdk` bypass scoped · company-name lint **scoped per owner**, not blanket · pre-commit = `names.sh` + `factory.sh` + changed-files grep, full `lint.sh` on pre-push** · strike any | D01 verified the blanket lint turns `all.sh` red on 6 existing files; D04 verified `lint.sh:4,28` each run a full chezmoi render | conv `[D-3]` `[D-7]` `[D-9]` `[D-10]` `[D-11]`, D12 `G-3` |
| `[P1-2]` | **How many main agents** | **3** (`main-rte` `main-pm` `main-plan`) · 5 (+`main-ops` `main-arch`) | The limit is attention (X02 s5). Ops and arch start as pipelines | D04 `[F-1]` |
| `[P1-3]` | **D04's 21 recommended design rows** (§18.1: Python daemon, no pipeline DSL, `dots-push` only push path, Hangar retired, stuck = 3 min, …) | **accept all 21** · accept with struck rows · one at a time | Nothing in D04 F1-F8 is buildable until answered; each row has a citation | D04 `[F-8]` |
| `[P1-4]` | **herdr-projects plugin** | **retire: one hand `sweep` of 11 thread folders + 2 orphan worktrees, then remove the plugin and the pin** · pin `0.2.34` permanently · take `3.2.33` | After migration nothing survives but a one-off cleanup | D04 `[F-3]`, conv `[D-12]` |
| `[P1-5]` | **Live-agent cap** | **6 default / 8 hard** · 3/5 · 10/16 · none | You ran 16 live agents on this boot; a cap of 3 reintroduces the detour complaint | D04 `[F-6]` |
| `[P1-6]` | **Unattended ceiling** | **draft PR; you click merge** · auto-merge on green · stop at branch push | "Delegate tasks, not judgment" | D04 `[F-4]`, D12 `[P-5]` |
| `[P1-7]` | **Notification tiers batch** | **four tiers `off/quiet/focus/salah`, one manual control (Quiet on/off, `1h`/`until off`) · salah floor = critical + incident + adhan, no VIP exception · D01 reads `salah.py` itself · blocked set read live from `agents.json` · a local `Done` on an ERP/mail row says `local only — ticket unchanged` and re-surfaces after 24 h · D01 never opens a blocking panel** · strike any | A prayer window with a VIP exception is not a prayer window | D01 `[D-5]` `[D-7]` `[D-12]` `[D-13]` `[D-14]`, L10 §2 |
| `[P1-8]` | **Factory feed file name** — leads disagree | **`agents.json`** (D01, D05 — the producer and every live QML reader) · `factory.json` (D02, D04) | Fable ruling: the producer owns the name | D02 `[X-1]`, D04 §18.1, D05 §2.1 |
| `[P1-10]` | **Token-mode ERP fetch replacing haiku-over-MCP** | **create the ERP API key; D07 P4 c1 proves reads live first** · keep haiku · drop the mirror | Exact data, zero model tokens — untested against the real server | D05 `[D5-4]`, L08 D5 |
| `[P1-11]` | **Concierge router engine + gate numbers** | **local `qwen2.5:7b` only, skipped when a 27-30b is resident, `ask-chips` otherwise; no remote tier** · add a Haiku tier behind a cap · rules + chips only | 24,564 MiB total; 18 GB + 6.3 GB do not co-reside. No remote tier = no egress | D08 `[C-1]` `[C-6]` |
| `[P1-12]` | **Human-minute estimate at claim time** | **yes, in timetrack `work.db` keyed by `work_id`, never `spend.db`; the same keypress sets the S/M/L token size (`D06-11`); the capture itself is `TT-4` (`[P2-10]`)** · none | Only 8 human-actor ticket rows exist today; timetrack PR4 was never started | D06 `[D-5]` |
| `[P1-13]` | **D07 defaults batch** | **cross-links as HD marker comments + PR footer · all three markers staged for the first 10 each · archive dirs appended to `vault-paths` · HR doctypes denied entirely in v1 (narrows a recorded decision)** · strike any | E-7 narrows memory `control-centre-decisions`, so it is flagged, not assumed | D07 `[E-2]` `[E-3]` `[E-6]` `[E-7]` |
| `[P1-14]` | **Monthly calibration review, in addition to weekly** | **yes: `dots-spend review --month` into D03's first-Sunday ritual (+0.5 h inside `D06-9`)** · weekly only | You said "every week once and every month once" | D06 `[D-6]`, D12 `B-14`, D03 `[P-12]` |
| `[P1-15]` | **Linear tracker read (`P10`)** — the live snapshot has `linear: 0` issues | **no, not yet: keep the `LINEAR` key; build the GraphQL read (2.0 h / 10 min) the week a Linear issue exists** · yes, build `P10` in Phase 5 | A yes/no you answer, not a default | D07 `[E-5]` |

`[P1-9]` (Org hierarchy) moved to Phase 2 as `[P2-8]`, so you see the Live list before you choose.

---

## 2. Phase 2 — act in place, locally

| # | Decision | Options (recommended first) | Why | Absorbs |
|---|---|---|---|---|
| `[P2-1]` | **Item-level inbox detail reaching the CC** | **(a) `dots-inbox items --json`, mount-guarded, no body text, 16-hex thread hash, never in `dots.cc state`** · (b) counts only · (c) full mirror | Without it the Waiting row can never say who or which thread | D02 `[D-3]`, L14 D1 |
| `[P2-2]` | **`approvals.kind` moves to conventions §3.2**; 2-4 options; `subject_kind` for `cap_` ids | **yes** · keep per-domain definitions | D04 §13.2 and D02 §11.1 define the same surface differently | D02 `[X-2]`, D04, D07, D08 |
| `[P2-3]` | **Calendar source + the one outbound call** | **local ICS hand-copied + `cal_event`; `Join` opens a browser only for `https`/loopback, validated at the writer** · CalDAV later · no Join | Never-send implies zero outbound calls, so Join needs saying | D03 `[P-2]` `[P-2a]`, D02 `[X-5]` |
| `[P2-4]` | **Plan tab + reserve + picker batch — and when you see the 80-90% band** | **(1) agents may only `interrupt --propose`, a keypress consumes · 8a ships brief + list + NEXT + one objectives line + a read-only 7-cell strip, no percentage · 8b (week grid WITH the 80-90% band, objective bars, weekly review) deferred to Phase 5 after 2 weeks of 8a use · `Super+A` → QS block picker, fzf deleted · shutdown ritual spends one `budget.py` prompt** · **(2) same, but `D03-8b` lands in Phase 2 right after 8a: the band and the objective bars are visible from the first planned week (+1.6 h / +35k / +30 min, moved from Phase 5, not added)** · strike any | A percentage on the *day* surface becomes a compliance metric (D03 §8.2); on the *week* screen it is what you asked for. Option (2) exists because "80-90% of every week" and "goals tracked" both sit in 8b and you should be able to buy them now | D03 `[P-14]` `[P-15]` `[P-17]`, D10 `[D10-6]`, L10 §2 |
| `[P2-5]` | **Launcher batch** | **`>` ad-hoc row never auto-submits · cheatsheet = TSV + QS card on `Super+/` (3 h) · cut `g:` `u:` `?` for lack of evidence (saves 6.5 h)** · strike any | `~/.zsh_history` is 9 lines since the home wipe; `ytm` not installed | D10 `[D10-3]` `[D10-4]` `[D10-7]` |
| `[P2-6]` | **Concierge bind + envelope** | **stay on `Super+Alt+N`; `Super+D` becomes a second alias after D10-7; `fx.capture_intent` in the envelope** · move to `Super+D` now · terminal popup only | Re-teaching a bind is a real ADHD cost | D08 `[C-4]` `[C-5]` |
| `[P2-7]` | **What the archive and HD comment carry** | **links + decisions only: no human minutes, no agent minutes, no tokens, no cost (`facts_hd()`); check 6 rejects any digit run not in the HD-safe block** | The rev-1 "include everything" option contradicted memory `timetrack-rebuild-plan` and is deleted | D07 `[E-3]`/`[E-4]` |
| `[P2-8]` | **The paperclip-style Org hierarchy** — asked once `A1`'s Live list is on screen | **v1 = zero-token Jinja render into `docs/factory-org.md` on demand** · build the Org sub-tab `A9` in Phase 3 (+4 h, +120k, +20 min) · drop it | Live answers "who is blocked"; the tree answers "how is the org shaped" | D05 `[D5-6]` (was `[P1-9]`) |
| `[P2-9]` | **How many questions the concierge may ask per capture** | **1** — lowest-confidence chip only · **up to 3** (your words: "asks 1-3 questions") · 0, chips only | The brief also says ten seconds, 0 clicks; flipping to 3 is a config line + 2 scenes | D08 `[C-7]` |
| `[P2-10]` | **Per-task human minutes — who owns the capture** ("see how much time was spent — agent and human both") | **(a) `TT-4` in Phase 2 under D03: the login gap-ask (timetrack PR4 of the month-end series, not started, no row owned it) — one picker over `now.json.tasks[]` for untracked minutes → `work.db clock_event actor='human'`; same keypress sets S/M/L. 1.5 h / 30k / 15 min, Fable's estimate, unreviewed** · (b) downgrade the promise to per-day human minutes (`attendance_day`, exists today) and show `—` per task | Agent minutes per task already come from `byTicket` (`A2`, `P6`). Human minutes per task exist in `work.db` but only 8 ticket rows carry a human actor; without the gap-ask the Cost tab's human column stays mostly `—` | D06 `[D-5]`, D03 `TT-4`, brief §"in flight" |
| `[P2-11]` | **Is the archive "summarized" or titled?** — `P6`'s summary is the first PR title | **(a) `P9` moves Phase 5 → Phase 2 right after `P6`, default ON, ASYNC: the template archive is written at close (no Ollama on the close path); the next 10-min sweep runs the local model over `facts_hd()`, three checks, replaces the line only on pass. Zero Claude tokens. +1.5 h / 375k out / 10 min moved into Phase 2** · (b) `P9` stays Phase 5, flag off — and the plan says plainly that the summary is a title plus the `What changed` list | You asked for a summary and zero Claude tokens; the local model gives both. Rev 2 demoted it only to keep Ollama off the close path, which the async design keeps | D07 `[E-8]`, §7.3 |

---

## 3. Phase 3 — the three standing rule changes + the brake

> These wait for your words. `[P0-12]`'s 7-day default never applies to `[P3-1]`, `[P3-1b]`, `[P3-2]`, `[P3-3]`, `[P3-6b]`.

| # | Decision | Options (recommended first) | Why | Absorbs |
|---|---|---|---|---|
| `[P3-1]` | **RULE CHANGE 1 — never-send → user-initiated send** | **(a) Slack replies only; grant keyed `(channel, thread_ts)`; `dots-send` (Go, stdlib) is the sole sender behind a single-use ≤ 10 s press token + `SO_PEERCRED` + Hyprland focus; a PreToolUse DENY LIST covering Slack send/schedule AND Gmail send/reply/forward (5 open today); 3 s hold then a persistent sent row; mail stays draft + Outlook; log holds metadata only; refuses when the Secret Service is locked** · (b) Slack but no deny list · (c) keep never-send, drafts everywhere | Verified live: `permissions.deny` has no send entry today. No agent, hook, daemon or workflow may ever send. Inline reply from a toast stays **no**. *Whether the send PRs get built is `[P3-1b]`* | D02 `[D-1]`, D12 `[P-3a]`, D01 `[D-6]`, L14 D2/D4/D5 |
| `[P3-1b]` | **Do we build Slack reply (`D02-5` `D02-6`, 11.5 h / 70 min) given D02-3's counter?** | **if ≥ 3/week: build** · **if < 3/week: drop both, keep drafts + `open thread`** (−11.5 h, −70 min) · build anyway below the threshold — you asked for working replies in plain words | The counter informs; you decide. Not `[P0-12]`-defaulted | D02 §15.1, `[D-1]` |
| `[P3-2]` | **RULE CHANGE 2 — Control Centre ERP read-only → write allow-list, one confirm per write** | **(a) adopt D07's wording: through `dots-erp` only — `Comment` on an HD Ticket with a `dots-*`/`note v1` marker; HD `status` within the 8 values, never down from Resolved/Closed; `Resolve` with `resolution_details` + ≥ 1 link + a lease; `Task` create from T1 after find-first; `ToDo` assignee fix. Everything else denied in code with a test: never a `Task.description`, never delete/cancel/submit/`run_sql`/`run_report`/`run_python`, no HR doctype. Same `DENY` table enforced on the interactive MCP path by `erp-track-hook`. This is also what makes the 4 `WorkPage` row buttons (`D02-10`) and `erp_mirror` (`W3`) possible** · (b) D12's narrower three (comment, status, ToDo) · (c) stay read-only | Amends memory `control-centre-decisions` exactly as it anticipated | D07 `[E-1a]`, D02 `[D-4]`, D12 `[P-3b]`, D08 `[C-3]`, L08 D3 |
| `[P3-3]` | **Unattended ERP writes (pipelines, push hook, no human)** | **no, not in this plan: `DOTS_ERP_PIPELINE_WRITES=off`, dry-run only; flip after 7 days of `applied` rows with no `denied`/`failed`, via one recap prompt** · adopt now · never | The riskiest half gets a staging period; the flip is one line | D07 `[E-1b]`, D04 `[F-7]` |
| `[P3-4]` | **How the CC answers an agent** | **(a) `prompt` for text into an idle pane; DENY ONLY for a blocked permission prompt via fresh read → sha256 → digit key → read-back, never `enter`; Allow requires `jump`** · (b) text only · (c) neither | Deny fails safe; a mis-picked Allow silently approves a destructive command | D02 `[D-2]` |
| `[P3-5]` | **`approve-once` (Allow from the CC)** | **not now; revisit after `deny` has weeks of clean audit** · build in D02-7 · never | Same discipline as approve-all | D02 `[D-7]` |
| `[P3-6]` | **Default spend limits and when enforcement starts** | **shadow 7 days, then P95 of 4 weeks (measured 187 M weighted/day); tiers 70/85/95/100; reserve 15%; denial only for `llmrun`/ERP-sync/headless/fan-out** · set a number now · never enforce | P95 not P80. **Blocks D06-8.** Whether *you* are ever denied is `[P3-6b]` | D06 `[D-1]`, X04 D2 |
| `[P3-6b]` | **Does the brake ever stop YOU?** — D06 §7.2 exempts every interactive path; the brief says "limits … so that I can keep everything under control" | **(a) no: your prompts are advisory at every level — ring, one injected line, digest; only unattended spawners are denied** · (b) yes, at level 4 only: past 100% of the daily limit your prompt gets ONE blocking confirm (`Enter` spends the reserve), never a silent deny (+0.3 h in `D06-8`, behind the §7.7 actor token) · (c) a separate hard interactive ceiling at 120% | (a). A hook that blocks you mid-thought is the detour trigger this plan exists to remove. Lifted out of `[P3-6]`'s option text so you answer it on its own; never `[P0-12]`-defaulted | D06 `[D-7]`, §7.2 |
| `[P3-7]` | **Risky reviews under the ladder** | **exempt `review-risky` + `incident` from every tier-down, drawing the reserve** · degrade like everything else | Your standing rule says risky changes get Opus 5 | D06 `[D-4]` |
| `[P3-8]` | **"Palette from": drop the third segment?** | **two segments (Wallpaper / Current)** · keep three and build a real Preset apply · leave segment 3 duplicating 2 | A visible control disappears, so it is yours | D11 `[D-2]` |
| `[P3-9]` | **Hangar + `dots-overview` snapshot poll** | **retire Hangar (keep as no-project fallback in `launch.py`); replace the poll with the daemon's own** | Part of `[P1-3]`'s batch, restated because it removes a live surface | D04 §18.1 |
| `[P3-10]` | **ERP tracking of the ERP-write PRs** — `P4` `P5` `D02-10` build in the dots repo (`ERP: n/a`) but, switched on, change company HD records; the `erp-tracking` rule tracks company work in the ERP | **(a) build PRs stay `ERP: n/a`; the GO-LIVE is company work: ONE `TASK-` + HD row "ERP write allow-list go-live", `dots-task declare` the day `P4 --apply` first runs against the real server, resolved with the three PR links, note as an HD comment; every later write is self-tracking (it IS an HD comment with a `dots-*` marker)** · (b) one `TASK-` per PR · (c) none | Three Tasks for one go-live is ceremony; zero leaves no row that says the allow-list exists. Memory `erp-notes-in-hd-comments` holds | D07 `[E-9]`, D12 §6 |

---

## 4. Phase 4 — the factory runs

| # | Decision | Options (recommended first) | Why | Absorbs |
|---|---|---|---|---|
| `[P4-1]` | **May `dots-factoryd` `agent prompt` on its own?** | **ship OFF; log would-be prompts for a week; then you flip it on with the guards (idle + unfocused + non-`main`, 30 s cooldown, 20/h global, 6/run, every prompt a ledger row)** · guarded-on from day one · never | herdr cannot report an empty input buffer; the guards come from a measured failure (X03 s8 #6) | D04 `[F-2]`, conv `[D-5]`, X03 D2 |
| `[P4-2]` | **Local-lane GPU policy** | **two lanes IF `F8` measures a bulk model co-residing with the 6.3 GB fast model** · fast lane resident, cold bulk loads · single 30B + queue · no local models in hooks | "6.3 + 18 fits in 24" does not hold before KV cache | D04 `[F-5]` |
| `[P4-3]` | **The unified spawn-cap number** | **one daily pool with per-kind sub-budgets, at a number you give** · keep `llmrun` and ERP-sync caps separate · raise `llmrun` only | Until you give a number the rows are seeded at today's constants. **Blocks D06-10** | D06 `[D-2]` |
| `[P4-4]` | **What gates retiring the ERP claude mod + the Artifact** | **7 clean parity runs of the last 7, counted; `/desk refresh` stops the day the mod is disabled** · a fixed 7-day shadow · delete at cutover | A calendar runs out regardless of a red diff | D05 `[D5-2]` |
| `[P4-5]` | **Retire `herdr-tsk`** (a third task store) | **yes** · keep | Conventions mint work ids in one place each | D10 `[D10-5]` |
| `[P4-6]` | **RULE CHANGE 3? — token totals per `TASK-` leave the machine** | **no for v1: ship the local loop (`D06-11` est/actual/`calib` stay in `spend.db`), revisit after 4 weeks. If ever yes: a bucketed S/M/L band in one HD comment on resolve, never a raw count, never human minutes** · band now (D12) · raw count | Two owning domains (D06, D07) say no; D12 proposed the band. Not `[P0-12]`-defaulted | D06 `[D-3]`, D12 `[P-3c]`, D07 `[E-4]`, X04 D4 |

---

## 5. Phase 5 — re-raised, not planned

| # | Decision | Recommended | Absorbs |
|---|---|---|---|
| `[P5-1]` | D03-8b week grid with the 80-90% band + reviews | only after 2 weeks of daily 8a use and you name what is missing — **or pick `[P2-4]` option (2) now and it lands in Phase 2** | D03 `[P-15]` |
| `[P5-2]` | *(folded into `[P2-8]`)* Org sub-tab | asked in Phase 2 | D05 `[D5-6]` |
| `[P5-3]` | Voice capture (whisper.cpp) | its own opt-in proposal; push-to-talk already exists (`H:429`); the locality proof cannot work for a child process | D08 `[C-2]`, X08 D2 |
| `[P5-4]` | Fitted forecast engine `T4 T6 T8` | after 8 weeks of `task_est`/`task_actual` rows (which `D06-11` starts writing in Phase 2); `T7` (silent model swap) stays parked outright; monthly is `[P1-14]` | D06 §9, D12 §4.4 |

---

## 6. Stated defaults — applied unless you say "not that one"

One line each. The owning file argues them; none has a real alternative worth a picker.

| Domain | Default |
|---|---|
| D01 | policy exported as a table, QML runs a 40-line loop · two stores linked by `notifId` · retention 72 h / cap 100 / dropped 7 days · a problem row is never aged out · VIP and salah names in `work.conf` only · swaync frozen as the waybar fallback · no blocking panels, `budget.py` untouched · (the LOOK is `[P0-16]`, not a default) |
| D03 | `FREE_WINDOW` still counts as worked, shown split · 3 chips + `+N`, `v` stays 1 · re-plan on tap, 08:00, session start · XP up-only · block data never leaves the machine · objectives `week` only · `salah-next.json` folds into `day.json.salah`; event key `url` · `calendar_.py` → `dayclass.py` · D03 runs un-throttled with per-PR ceilings · Reminders prayer row stays read-only · (the freeze horizon is `[P0-14]`, not a default) |
| D05 | extend `modules/cc`, no second window · Cost is its own sub-tab · no phone export |
| D06 | ledger at `~/.local/state/dots-factory/spend.db` · own Python reader, `ccusage` only in PR1 and tests · `source=local` rows at cost 0 · reserve 15% · scoring unit `weighted_tokens`, dollars display-only · no ERP write path in D06 · S/M/L bands seeded `20 / 60 / 180 M`, replaced by `calib` at `n ≥ 5` · (interactive exemption is `[P3-6b]`, not a default) |
| D07 | `--drift` not shipped · unclaimed auto-binds on exactly one candidate, cap 20 · (Linear is `[P1-15]`; the summary is `[P2-11]`) |
| D08 | reply truncated to 200 chars in code · `[never]` is a code deny list that config may only extend · W1 hand-off ≤ 15/day, 30 s cooldown, no wake until D04 `F3` · `Tab` hint removed in `D08-1`, restored by `W1`; `Ctrl+R` live in `D08-3` · (`max_questions` is `[P2-9]`) |
| D10 | `herdr-bar` stays · tmux-fzf family is absent on this box, no decision · `Super+Shift+W` → `Super+Alt+W` only after D11-1 lands · (how many terminal menus keep a key is `[P0-6]`) |
| D11 | AA badge on the result row only · fill the visible screen, not all 117 · no cache prune · no progress counter |
| D12 | `G-5` cut (program is `ERP: n/a`, except the `[P3-10]` go-live row) · `G-1` parked · Opus 5 reviews only the 17 **R** rows · §4.4 ids read as `D12-<id>` priors; §9.1 phase table deleted |

---

## 7. Cross-domain rulings Fable made (so no PR waits on them)

| Conflict | Ruling | Who edits |
|---|---|---|
| **`D01 [D-8]` rendered 3 snooze presets disabled-with-reason; `[P0-3]`/`D02 [D-6]` say hide-not-grey globally** | **hide wins.** `N8a` shows `10 m` · `tomorrow` + one muted footer line `3 more after the day plan lands` (D02 §9's pattern). Per-*item* disabled-with-reason (a row with no link) stays allowed; *source*-missing controls hide. `N8b` un-hides them | D01 — **done in rev 4** (§8.2, `[D-8]`) |
| Scratch's 4 unbuilt tabs (`Scratch.js:6-9` Terminal/Snippet/Math/Ask) were in no design | removed in `D02-1a` under `[P0-3]`; `Ask` → the concierge panel is its replacement; the other three return only on a D12 §8.1 proposal | D02 — **done in rev 4** (§16.1) |
| `HandedCard.qml:87` `See what was sent` (`usable:false`) had no PR | hidden by `D03-6` on instantiation; `D02-9` adds `show-sent` reading the `mailbox` row — the first producer of that row | D02, D03 — **done in rev 4** |
| `CaptureCard` dead `Tab`/`Ctrl+R` named in D08 §1, claimed by no PR | `Tab` hint removed in `D08-1`, restored by `W1` as the hand-off key; `Ctrl+R` live in `D08-3` via `task modify scheduled:` → `Time > Reminders` | D08 — **done in rev 4** (§1, §11.2) |
| D12 §9.1/§4.4 phased items under its own `W1 N5 A1 P2…` ids, colliding with the leads' ids and `ROADMAP` phases | §9.1 table + graph **deleted**; §4.4 ids declared `D12-<id>` sizing priors, never PR labels; §9.3, §14, `R1` relabelled to lead ids; phase of record is `ROADMAP.md` | D12 — **done in rev 4** |
| Timetrack PR4 (gap-ask) was depended on by `[P1-12]`/D06 `[D-5]` but owned by no row | adopted as `TT-4` under D03, Phase 2, behind `[P2-10]`; blocks on PR3's merge like every Time-page change | D03, ROADMAP — **done in rev 4** |
| `D01 N9` depends on `N6` yet D01's "minimum slice" lists it in Phase 0 | `N9` moves to Phase 1 after `N6`; Phase 0 ships `N1 N2 N3 N11` | ROADMAP |
| `D04 F2` and `D05 A7` are the same daemon handover | billed once in `F2`; D05 drops `A7` | D05 |
| `D02 [X-3]` any domain adding a CC control adds its `verbs.json` row in the same PR | adopted; D03 (`D03-11`), D05, D06 (`est-size`), D07, D08 (`Ctrl+R`) PRs carry it; `check_verb_table` enforces | D03 D05 D06 D07 D08 |
| `D02 [X-6]` `dots-spend remaining --json` for `gate: spend` | lands in `D06-7`; until then spend verbs grey (D05 §4.4) and `W1` says `no budget source` | D06 |
| D12 sizing vs lead tables (89× / 14× gaps) | lead tables govern (D12 §4.5); `G-1` parked until one token unit exists | D12 — done in rev 3 |
| `00-conventions.md:550` says `cc.md` has 14 lines left | it has 0 (`wc -l` = 60, `cc-ui.sh:111` asserts ≤ 60); `[P0-5]` raises the cap | conv |
| `herdr 0.9.3` has no focus-a-pane-by-id verb | D01 §9.2 and `dots-reg where` land on the pane's **tab** and record the pane id | D01, conv |
| D06 §14.2: no autonomous wake before D06-8 + approved limits | respected: D04 `F3`-`F4` sit in Phase 4; `W1` hands off to a *live* `main-pm` only and never wakes one | ROADMAP, D08 |
| D02 §16.1 said `WorkPage` buttons are "restored by D03, D05" — neither file mentions `WorkPage` | all four are ERP writes; restored by `D02-10` (Phase 4) behind `[P3-2]`; `Copy link` live from `D02-1a` | D02 — done in rev 3 |
| `budget.py` (2 blocking prompts/h, 8/day) was invisible to D01 and D03 | D03 §9.9 classifies every surface; D01 §15 states it never blocks | D03, D01 — done in rev 3 |

ERP: n/a — dots is the personal public repo, not company work (the one exception is `[P3-10]`).
