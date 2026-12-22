# Control Centre: model metrics on the Agents page (PROPOSAL)

Not built. Needs your approval before any QML change.
Data already exists: `agent-metrics.json` `models` block, and `obs/report-latest.md`.

---

## Today's page (for reference)

```
Agents   11 listed, 0 waits on you
 STATE   FOR          NAME      WORK              LAST
 ...one row per agent...
 [ away card: gaps ]
 [ metricsCard:  RUNS  TOKENS  COST, LIST PRICE ]
```

---

## Option A: one new card, "Offload", under the metrics card

Smallest change. The agent rows and away card stay as they are.

```
+- Offload ------------------------------------------------+
|  SAVED THIS WEEK    $0.99   (estimate, Sonnet prices)    |
|  773k tokens kept off Claude over 30 runs                |
|  today $0.99 | all time $0.99                            |
|                                                          |
|  WHERE THE WORK WENT (today, fresh tokens)               |
|  Claude     ################################  5.8M       |
|  Local      #                                 148k       |
|  OpenRouter #                                 185k  $0.09|
|                                                          |
|  OPENROUTER   spent $0.66 of $4.75                       |
|  this week $0.66 of $15 | headroom $4.09                 |
|  LOCAL   qwen3.6:27b-coding   4 tasks  0 fail            |
|  LOADED  qwen3.6:27b-coding  18 GB  GPU 83%              |
|                                                          |
|  QUEUE   3 Claude working | 1 delegate run | 0 waiting   |
|                                                          |
|  FLAGS (1)                                               |
|  ! Claude 135M fresh this week, on course for 190M/120M  |
|    next: hand mechanical work to pi                      |
+----------------------------------------------------------+
```

Cost to build: about 1 day.
  ├─ 1 new `OffloadCard.qml` (about 150 lines), reads `models` and `obs`
  ├─ 1 helper in `js/AgentMetrics.js` (formatters, share bars)
  ├─ 1 line in `AgentsPage.qml` to place the card
  ├─ fixtures already carry `models`; add a flags fixture
  └─ risk: low. No existing element changes.

Changes to existing panel elements: none.

---

## Option B: a Models tab beside Agents, plus a headline strip

Richer. Agents page gets a one-line strip; detail lives in a new tab.

```
Agents  11 listed, 0 wait on you        SAVED $0.99 wk | 16% cheap
+----------------------------------------------------------+
| [ Agents ]  [ Models ]  [ Queue ]  [ Flags ]             |
+----------------------------------------------------------+
```

Models tab:

```
 ROUTE       TASKS  FRESH TOK    $      PASS   MED WALL
 Claude        26     5.80M    509.00    n/a      n/a
 Local          4     148k       0.00   100%     14s
 OpenRouter     2     185k       0.09   100%     8s

 CHEAP SHARE   tasks 16% (+16pt)   tokens 0% (+0pt)
 SAVINGS       claude-equiv $1.08  actual $0.09  saved $0.99

 MODEL                  ROUTE  TASKS FAIL  $
 qwen3.6:27b-coding     local     4    0   0.00
 qwen/qwen3.6-27b       or        2    0   0.09

 OPENROUTER LEDGER  total 4.75 | week 15 | session 3
   settled .66  reserved 0  headroom 4.09
```

Queue tab:

```
 CLAUDE SESSIONS   Aldebaran working | Regulus idle ...
 HERDR             claude 3 working 8 idle | pi 0
 IN FLIGHT         delegate qwen3.6 local 75s
 OLLAMA            loaded qwen3.6:27b-coding  GPU 83%
 WORKFLOWS         no record exists
```

Flags tab:

```
 ! Claude 135M fresh, on course for 190M of 120M
   next: hand mechanical work to pi
 ! 2 failed delegate runs wait to become bench tasks
   next: review the oldest in candidates.jsonl
 CANDIDATES (oldest 5)
   run id         day         status     cell
```

Cost to build: about 3 days.
  ├─ new `ModelsPage` with 3 sub-tabs (reuse `time/` tab pattern)
  ├─ new strip in the Agents header
  ├─ `Seg` or tab bar reused from the Time page
  ├─ one fixture per state: empty, partial, flags, halted ledger
  └─ risk: medium. Header and keyboard-focus order change.

---

## Existing elements that change

| Element | Option A | Option B |
|---|---|---|
| `AgentsPage.qml` header | none | adds the SAVED strip |
| agent rows | none | none |
| away card | none | none |
| `metricsCard` (RUNS, TOKENS, COST) | none | gains a route split line |
| keyboard row order | one more stop | tab bar is the first stop |
| `js/AgentMetrics.js` | + formatters | + formatters, + tab model |
| `CcState` | reads `models` | reads `models`, `obs` |

---

## Recommendation

Option A first. It shows the savings headline, the flags and the
queue now, for a day of work. Move to B only if you find yourself
wanting per-model tables.

Open decision for you:
  ├─ A or B?
  ├─ Show flags on the Agents page, or only in `report-latest.md`?
  └─ Is "fresh" = input + output + cache write the right measure
     for the 120M weekly cap? (cache reads are left out)
