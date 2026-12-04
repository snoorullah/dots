# Contract: close.json

Actionable month-close state. NOT part of metrics.json: that contract says inputs are
opened mode=ro and nothing is written back, and metrics.schema.json sets
additionalProperties:false. close.json is written by timetrack, which owns the truth.

| Item | Value |
|---|---|
| Path | `$TIMETRACK_STATE_DIR/close.json` (same dir resolution as the other timetrack state) |
| Writer | `timetrack close --refresh`, atomic write, mode 0600 |
| Schema | `docs/contracts/close.schema.json` |
| Version | `"v": 1`. A reader ignoring a higher v shows the empty state. |
| Stamp | `ts` unix seconds, `today` YYYY-MM-DD |
| Egress | none. Local file only. |

## Shape

    {
      "v": 1, "ts": 1764547200, "today": "2026-12-01",
      "month": "2026-11",            // month_to_close(); null when nothing needs closing
      "state": "open",               // open | ready | frozen   (DERIVED, never stored)
      "figure": { "workedMin": 6333, "targetMin": 9120,
                  "deltaMin": -2787, "basis": "net+wfh" },
      "items": [
        { "kind": "gap", "day": "2026-11-30", "ref": "2026-11-30T1764521444",
          "summary": "23:00-23:37, 37 min", "blocking": true,
          "choices": [ {"key":"working","label":"I was working"},
                       {"key":"dinner","label":"Dinner"}, ... ] },
        { "kind": "day_kind", "day": "2026-11-12", "ref": "2026-11-12",
          "summary": "working day with no activity", "blocking": true,
          "choices": [ {"key":"leave_paid","label":"Paid leave"}, ... ] },
        { "kind": "attest", "day": "2026-11-30", "ref": "2026-11-30",
          "summary": "net 2h48m of target 8h00m", "blocking": true,
          "choices": [ {"key":"confirmed",...}, {"key":"disputed",...} ] },
        { "kind": "invariant", "day": null, "ref": "aw:lower-bound",
          "summary": "2026-11-24 AW-sourced net 437 > measured 322",
          "blocking": true, "choices": [], "fix": "a gap escaped deduction" }
      ],
      "counts": { "gap": 1, "day_kind": 0, "attest": 1, "invariant": 0 }
    }

## Rules

1. `ref` is a STABLE NATURAL KEY, never a row id. gap: `<day>T<start_unix>`.
   day_kind and attest: the day. invariant: the doctor check name.
   Row ids are renumbered by the AW refresh; an id here reproduces the mislabel
   that bit the user by hand.
2. `invariant` items are READ-ONLY: `choices` is empty and `fix` carries doctor's hint.
   They clear when the gaps and kinds beneath them are answered. The UI must not
   offer an answer for them.
3. `state`: `frozen` when monthly_submission has the month; `ready` when no item is
   blocking; otherwise `open`. Derived on every write, never stored.
4. A missing source omits its key. Never 0, never a guess. Same rule as metrics.json.
5. No company, person or host names. Day, minutes and category only.

## Commands (argv only, never a shell string)

    timetrack close                      # human-readable summary of the month to close
    timetrack close --json               # print the document
    timetrack close --refresh            # rewrite close.json
    timetrack close answer <ref> <key>   # answer one item; rewrites close.json
    timetrack close --month YYYY-MM      # override the month

Freeze stays OUT of this command. `timetrack submit --month <m> --yes` remains the only
way to write the immutable row, and the user presses it. Never auto-freeze.
