# model-bench delegate: backlog from real use (2026-12-11)

Sources: the 'CI failures t-0013' field report (/home/snoorullah/work/data/model-bench-feedback-2026-12-11.md),
the Offload-card build (2 gate-environment failures), my own smoke runs.

| # | Problem | Fix | Size |
|---|---|---|---|
| D1 | A run-cap hit reads `infra_error`; callers retry instead of splitting | distinct status `budget_cap` with the numbers | S |
| D2 | No record of who wrote an applied patch | print a ready commit trailer `Assisted-by: <model> via model-bench <run id>`; record `repo` + `base` in runs.jsonl (also fixes obs candidates' null repo) | S |
| D3 | Local refused whenever any model is resident, even idle or the SAME model | resident == requested model -> local; resident other model idle (GPU util sample low, no in-flight bench run) -> local (Ollama evicts) | M |
| D4 | Tier fixed at dispatch: a queued local run waits to its timeout (727 s seen) | local watchdog: no first token within 60 s -> abort, one cloud retry | M |
| D5 | Plain `llm` hangs when the GPU is busy; no fallback | `model-bench ask` (text only, no tools, through the bridge) with --tier auto; `llm` gets a short local timeout | M |
| D6 | `--gate "cd x && test"` fails: gate is argv, not a shell | accept a shell string via `bash -c` when it contains shell syntax, documented | S |
| D7 | QML gates cannot run: no qmltestrunner in the sandbox | put the nix-provided Qt test runner on the sandbox PATH (bind its prefix) | S |
| D8 | Big files blow the run cap on tiny edits (83k in for a 3-line change) | cap stays (the user's call); spec guidance: name the line range; consider a read-window hint in the prompt | S |
| D9 | Diffs carry build junk (__pycache__) in repos without .gitignore | drop untracked build artefacts (pycache, *.pyc, node_modules) from the diff | S |

Order: D1, D2, D6 (small, unblock callers) -> D4, D3 (routing) -> D5 (llm) -> D7, D9, D8.
Build them WITH delegate (factory-builds-itself); each failure is a bench candidate.
| D10 | The installed bench needs MODEL_BENCH_OPENROUTER_KEY_FILE and MODEL_BENCH_SESSION set; a wrapper supplies them | default the key path to ~/.config/model-bench/openrouter.env and the session to <date>-work when unset | S |
