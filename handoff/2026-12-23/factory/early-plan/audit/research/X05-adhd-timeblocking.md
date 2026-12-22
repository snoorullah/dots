# X05 ADHD-friendly time-blocking and daily-plan systems

Task `X05-adhd-timeblocking` (external research). PLAN ONLY, nothing built.

> **TL;DR** No head-to-head trial of time-blocking vs Pomodoro for ADHD adults exists in what I found.
> The solid evidence is for: external calendar, small steps, padded estimates, if-then plans.
> Steal: fixed blocks that end at salah, a ritual start and shutdown, a pinned "resume card", XP with no loss.

---

## 1. Evidence: blocks vs Pomodoro

| Claim | Source quality | Cite |
|---|---|---|
| Neither method is universally better | Blog / SEO grade, no trial | alibaba.com/product-insights, affine.pro/blog/time-blocking-strategies-for-adhd |
| Timer externalises time perception, helps *starting* | Blog grade, plausible | same |
| Time blocking helps *forgetting commitments*, builds routine | Blog grade | same |
| Hybrid: block defines the day, short timer inside block | Common advice, no trial | same |
| Only individual psychosocial treatment for adult ADHD with an RCT: Safren CBT | Strong (RCT) | https://chadd.org/attention-article/mastering-your-adult-adhd/ , https://pmc.ncbi.nlm.nih.gov/articles/PMC3874265 |
| That programme teaches: one calendar, one task list, break tasks small, distractibility delay | Strong | psychologytools.com/resource/mastering-your-adult-adhd-... |
| Time optimism is common: pad or double estimates, esp. for transitions | Clinical guidance | CHADD article above |

**Honest gap:** the "25 min fails for ADHD" and "90 min is ideal" numbers online are folklore.
The user already reports Pomodoro never works for them. That is enough reason to drop it as default.

### What block lengths and buffers the evidence supports

| Parameter | Recommendation | Basis |
|---|---|---|
| Block length | 30-90 min, set by *task* and by the next fixed event, never a fixed 25 | CBT chunking; user report |
| Hard ceiling | Time to next salah minus lead-in buffer | User requirement |
| Estimate padding | x1.5 to x2 on first estimate, tuned from actuals | CHADD / Safren guidance |
| Transition buffer | 5-10 min before and after a block | Reclaim buffers; ADHD transition cost |
| Daily slack | Reserve 10-20% (user wants incident and CEO-task space) | User brief |
| Task chunk | Break anything over ~60 min of work into steps | Safren "small steps" |
| Break | Optional timer inside a block, never forced | Hybrid advice |

Numbers in this table are design defaults, not trial results. Make them config, tune from data.

---

## 2. How the apps lay out a week and protect slack

| App | Layout model | Slack and buffer | Notes for us | Cite |
|---|---|---|---|---|
| **Reclaim** | Habits with an ideal time and an acceptable window; scheduled at ideal, moved inside window on conflict | Pre and post meeting buffers, travel time (from a location or `#needs_travel`), break rescheduling | Closest model: *window* not fixed slot | https://help.reclaim.ai/en/articles/12304529-auto-schedule-breaks-travel-time-with-buffers , https://reclaim.ai/features/buffer-time |
| **Motion** | Re-runs the whole algorithm on every new task or meeting; inputs: priority, deadline, duration, dependencies | Docs I could read do not describe buffers | Constant reshuffle is the thing to *avoid* for ADHD (plan moves under you) | https://www.usemotion.com/help/time-management/auto-scheduling/concept-auto-scheduling |
| **Sunsama** | Manual guided ritual, 10-15 min; weekly 3-5 objectives feed daily plan; newer "Plan my day" agent proposes, you review "judgement calls" | Flags tasks it moved because they did not fit | Propose-then-approve matches the user's "agents recommend" rule | https://help.sunsama.com/docs/usage-guides/daily-planning , https://www.sunsama.com/features/daily-planning-and-shutdown |
| **Akiflow** | Inbox to calendar drag; rituals | None automatic | Weekly: review last week, set goals, create time slots | https://akiflow.featurebase.app/en/help/articles/0805246-rituals |

I could not fetch Reclaim's "Buffer Time Overview" or Motion's chunking/ASAP pages.
Default buffer lengths and conflict priority are therefore **unverified**.

### Pattern extract

1. **Windows, not slots.** Reclaim's ideal-time plus acceptable-window is the right primitive.
2. **Fixed anchors first.** Salah, meetings, logout go down before anything else.
3. **Slack is a first-class block.** Named "Reserve", visible, consumed by incidents, released at a set hour.
4. **Propose, then freeze.** Sunsama commits the day after a review. Motion never freezes. Freeze wins for ADHD.
5. **Overflow rule.** Unfit tasks are shown as "moved, because X", not silently dropped.

---

## 3. Daily ritual design (Sunsama and Akiflow shape)

```
 Sunday/weekly   review last week -> 3-5 objectives -> lay out ~80-90%
 Morning start   see yesterday -> pick focus -> confirm plan (<=10 min)
 During day      one NEXT card, always visible
 Shutdown        review done, rate day, roll tasks, mark the edge of the day
```

| Step | Source | Our adaptation |
|---|---|---|
| Weekly 3-5 objectives | Sunsama | Maps to the user's "goals attached to blocks" |
| Estimate then drag | Sunsama | Estimates pre-filled from past actuals, user edits |
| Rate the day | Akiflow shutdown | One tap, no number lost, feeds nothing punitive |
| Shutdown edge | Sunsama blog "shutdown ritual" | Tie to the existing login-to-logout session |
| Calm design, no streaks or badges | Sunsama | Copy the no-streak part, keep XP as the user chose |

Day = login to logout (memory `day-is-a-session`). The ritual hangs off session start and end, not midnight.

---

## 4. Next action always visible, and returning from a detour

### Evidence

| Finding | Cite |
|---|---|
| Interruption makes the goal representation decay; prepare-to-resume during the lag helps | Altmann and Trafton, Memory for Goals, https://escholarship.org/uc/item/18b4r661 |
| Cues primed at the interruption and shown at resumption help | https://www.microsoft.com/en-us/research/publication/evaluating-cues-for-resuming-interrupted-programming-tasks/ |
| Visible windows for the suspended task act as resume reminders | same cluster of papers |
| Adult ADHD switch costs depend on how much preparation time is given | https://pubmed.ncbi.nlm.nih.gov/10885680/ , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7515948/ |
| If-then plans help executive function in ADHD; larger effect where self-regulation is weaker | Gawrilow, Gollwitzer, Oettingen 2011, https://www.socmot.uni-konstanz.de/sites/default/files/Gawrilow_Gollwitzer_Oettingen_Executive_Function_JSCP_2011.pdf ; Gollwitzer and Sheeran 2006 meta-analysis d=.65 (94 studies) |

Caveat: the ADHD if-then trials I found are on **children**. Adult transfer is plausible, not proven.

### Patterns

1. **Resume card.** On leaving a block, capture one line ("next: run the failing test"). Show it on return. This is the "interruption lag" encoding from Memory for Goals.
2. **One NEXT slot** pinned in the bar. Never a list. Others are a count.
3. **Detour = state, not guilt.** Types: *planned gap* (agents running, nothing blocking), *forced* (salah, incident), *drift*. Only drift nags.
4. **If-then starters** on each block: "When the Fajr block ends, then I open task X and read the resume card." Stored as the block's trigger line.
5. **Return keybind** already exists (`Super+Alt+B`, see `L09-focus-detour-moments.md`). Make it open the resume card, not only the window.

### Fix for the "all agents running, nothing blocking" case

Today the detour rule never reads agent state (see `L09`).
Proposal: add a third state **Free window**.

```
all agents running AND none blocked AND no deadline block due
  -> state = FREE_WINDOW (no nag, no detour timer)
  -> offer: "pull a Reserve-block task" or "rest"
  -> any agent turns blocked -> toast + resume card
```

Time spent in a free window is logged as *agent-covered human time*, useful for the token and time reports the user asked for.

---

## 5. Goals without streak guilt

| Finding | Cite |
|---|---|
| Streaks punish bad days; broken streak leads to shame leads to abandonment | Design essays, not trials: https://dev.to/nucleusos/why-streaks-make-adhd-worse-and-what-actually-helps-5147 , https://www.helloklarity.com/post/breaking-the-chain-why-streak-features-fail-adhd-users-and-how-to-design-better-alternatives |
| Alternatives: total active days not consecutive; optional; pattern views | same |
| Sunsama ships with no streaks or badges | https://www.sunsama.com/features/daily-planning-and-shutdown |

Evidence for "streaks hurt ADHD" is **design-blog grade**. Memory `control-centre-decisions` already records the user's choice: full XP and levels, against the evidence on streaks. Keep XP, drop streak loss.

### Rules for an XP system with no punishment

1. XP only goes **up**. No decay, no reset, no "lost".
2. Levels are cumulative total, never relative to yesterday.
3. Show **totals and rolling 7/30-day counts** ("19 active days this month"), never "0-day streak".
4. XP for *starting* a block and for *shutdown*, not only finishing. Rewards initiation, the ADHD weak point.
5. Missed block gives a neutral "moved" with no red. Reschedule is one tap.
6. Bonus for using the Reserve block well (handled an incident), so interruptions are not a failure.
7. Goals show *progress toward the weekly objective* as a bar that only fills.
8. Hide-able: one switch turns all gamification off.

---

## 6. Salah-aware blocks (user requirement)

No external app does this. Our own design:

```
free_until   = next_fixed_anchor.start - lead_in      (lead_in default 10-15 min, config)
block.max    = min(task.estimate*pad, free_until - now)
if block.max < min_useful (default 25 min): label it "Gap" - small tasks only
```

| Case | Behaviour |
|---|---|
| Asr in 60 min, 90 min task | Split into 45 + resume card, second part after Asr |
| Asr in 20 min | Gap block: inbox, triage, prep next block |
| Jumuah | Treated as a long anchor with travel and wudu buffer (config) |
| Salah mode on | Block ends with a gentle countdown, no hard kill |

Source of times is already local ("Calculated on this machine", see `L12-salah-sources.md`). Must keep that offline.

---

## 7. What to steal for this user

| # | Steal | From | Why |
|---|---|---|---|
| 1 | **Ideal time plus acceptable window** for recurring blocks | Reclaim | Absorbs slips without a full reshuffle |
| 2 | **Pre/post buffers as first-class blocks** | Reclaim | Transitions are the ADHD cost |
| 3 | **Propose, review "judgement calls", then freeze the day** | Sunsama | Matches "agents recommend, user approves" |
| 4 | **Weekly 3-5 objectives feeding daily blocks** | Sunsama, Akiflow | Goals attached to blocks, user ask |
| 5 | **Shutdown ritual** tied to logout, one-tap day rating | Sunsama, Akiflow | Gives the day an edge |
| 6 | **Resume card** captured at leave, shown on return | Memory for Goals research | Strongest evidence-based detour fix |
| 7 | **If-then trigger line** per block | Gollwitzer | Targets task initiation |
| 8 | **Estimates padded x1.5-2, auto-tuned from actuals** | Safren guidance, user's token-estimate idea | Same loop as the weekly prediction tuning the user wants |
| 9 | **Free window state** when agents run and nothing blocks | Own design | Fixes the stated detour bug |
| 10 | **Reserve block** daily, named and visible | User brief, Reclaim buffers | 80-90% planned, 10-20% protected |
| 11 | **XP up-only**, active-day counts, XP for starting | Own, design essays | Keeps the user's XP choice, removes guilt |

---

## 8. What NOT to copy

| Avoid | Why |
|---|---|
| **Motion-style continuous full re-plan** | Plan changes under you, kills trust and anchoring. Re-plan only on user tap or at a defined hour |
| **Fixed 25-min Pomodoro as default** | User says it never works; folklore for ADHD |
| **Streaks, streak loss, "overdue" red, missed-day alerts** | Shame loop; breaks `no streak punishment` |
| **Auto-filling 100% of the day** | Leaves no incident slack; user wants reserve |
| **Silent task dropping** on overflow | Say what moved and why |
| **Cloud calendar as source of truth** | timetrack is LOCAL ONLY; salah is local. Reclaim, Motion, Sunsama, Akiflow are all cloud |
| **Long rituals** | Sunsama's 10-15 min is the ceiling; aim for under 5 on a normal morning |
| **Hard-kill at block end** | Cut-offs trigger resentment; use countdown and resume card |
| **Task lists as the home screen** | One NEXT card, rest is a count |

---

## 9. Decisions for the user (not silently changed)

| # | Decision | Recommended |
|---|---|---|
| D1 | Retire the 25-min focus timer in favour of task-length blocks ending at salah | Yes |
| D2 | Free window state suppresses the detour nag | Yes |
| D3 | Does the plan re-run automatically or only on user tap | On tap and at a fixed daily hour |
| D4 | Reserve block size per day | 15% default, config |
| D5 | Keep XP but make it up-only, with a master off switch | Yes |
| D6 | Block data stays local (timetrack rule); ERP gets only task-level links the user approves | Keep local |

Note on D6: this touches the existing rule "no ERP integration of timetrack data". Needs the user's explicit call.

---

## 10. Gaps in this research

1. No RCT comparing time-blocking and Pomodoro in ADHD adults found.
2. ADHD if-then evidence is mostly children.
3. Reclaim buffer defaults, conflict priority and Motion chunking/ASAP docs were not retrievable. Treat as unknown.
4. Several sources are SEO or design blogs (alibaba.com product-insights, dev.to). Used only for direction, never for numbers.
5. Sunsama's agentic "Plan my day" doc did not say what happens to unfinished tasks.
