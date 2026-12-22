# The design on one page

**What it is:** the rules for what agents may know, how each fact goes out of date, and what an agent may read.
**Status:** on paper only. Nothing has been built or run.

## 1. How something becomes a fact

```mermaid
flowchart TB
  subgraph IN[What comes in]
    A[Reading from a live system]
    B[Event: alert or change]
    C[Text: ticket, message or model]
  end
  subgraph CHECK[Checked by a program]
    G[Checks before storing]
    R[Fixed rules]
  end
  subgraph OUT[What agents get]
    F[Fact with source, age and doubt]
    CL[Claim, never a fact]
  end
  A --> G
  B --> G
  C --> G
  G --> R --> F
  G --> CL
  CL -->|checked against a live reading| R
```

- **Records are never edited.** A correction is a new record.
- **There are 38 record types,** and the first version uses 21. Anything else is refused.
- **"None" or a total needs a complete view.** Otherwise the answer says it is partial.

Full detail: `data-register-v2.md`, sections 1, 2 and 9.

## 2. How a fact goes out of date

Four separate questions, never mixed:

| Question | Example |
|---|---|
| Is it still true? | The role was removed |
| Was it checked recently? | Last read 30 hours ago, and the limit is 26 |
| Is it in doubt? | A new alert names the same app |
| Must it be deleted? | The log's keeping time is over |

- **A new alert puts related facts in doubt at once.** Only a fresh reading or your acceptance clears that.
- **Every change needs a fresh reading first,** emergencies included.

Full detail: `data-register-v2.md`, sections 3 to 6.

## 3. How an agent gets access

```mermaid
flowchart TB
  subgraph BEFORE[Before the task starts]
    P1[Program finds linked records] --> P2[Planning agent adds what is missing]
    P2 --> P3{Program: within your rights and the rules?}
    P3 -->|yes| P4[Read access granted]
    P3 -->|no| P5[You decide, in one batch]
  end
  subgraph DURING[During the task]
    W[Agent works] --> H{Hidden record puts a fact in doubt?}
    H -->|no| W
    H -->|yes, limit not reached| ONE[Gets that one record]
    H -->|limit reached or outside your rights| ASK[Stops and asks you]
  end
  P4 --> W
  P5 -->|approved| P4
```

- **The planner can't grant anything.** It only proposes.
- **Access can cover a whole category,** such as all security records, for one task.
- **A ticket's text can widen read access,** but only within your rights. If the text alone asks for all security or personal records, you're asked first.

Full detail: `data-register-v2.md`, section 7.

## 4. What it can answer

27 real ticket questions, tested on paper: 18 answered, 7 partly, 2 not yet.
Full list: `question-map.md`.

## 5. What it can't promise

- A system can report something wrong, and we would store it.
- An agent that has read a record can't forget it.
- Several smaller requests in ticket text could still add up. You see them in the daily list, afterwards.
- Many tasks together could still collect a lot of security records.
- The rules haven't been run on real data.

## 6. How we know it works

A one-page weekly review, built by a program: is it right, useful, fast, safe, and not a burden on you?
It proposes at most three fixes, and you decide.

Full detail: `weekly-review.md`.

## 7. Decisions

**Decided: a ticket's text may widen an agent's access, within your rights.**

**Decided: security and personal access may cover whole categories.**

**Decided: 5 hidden records per task per day, then it must ask you.**

**Decided: measure, read-only, how late Sentinel, Entra, the ERP and GitHub report changes.**

**Decided: the design is approved (2026-12-23).**
