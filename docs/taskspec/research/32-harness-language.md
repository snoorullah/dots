# Language for a factory that becomes a desktop app: Go, Rust, TypeScript, Python and mixes

Research note for ticket 32 (reopened and reframed). Bracketed numbers `[n]` point to the
Sources list. Date of research: 2026-12-22. Anything not verified is marked "unverified".
Method: official docs and release pages fetched on 2026-12-22, plus local code ("local
code"). Many fetches returned only part of a page; those claims are marked "partial" or
"unverified". Nothing was installed, run or paid for.

The earlier version of this note asked how well local models write each language. The
user's lean concerns which language the factory itself is built in, so that criterion and its
sources are dropped. Material on schema, YAML and parsers is kept where it still decides
something.

---

## TL;DR

1. **Recommendation: keep Python for the core now, behind a defined port boundary, and add
   the desktop shell later as a separate process.** The core is a daemon with a local API;
   the shell talks to it. Nothing the factory does today is blocked in Python.
2. **Make five interfaces language-neutral now** (section 9): schema source, renderer golden
   files, ledger format, daemon API, and the strict-YAML pre-pass. Then any later port is a
   module-by-module swap against fixtures, not a rewrite.
3. **The shell is where the language choice bites, not the core.** Of the shell options only
   Tauri has a verified auto-update path on Linux, macOS and Windows [4]; Electron has none
   on Linux [7]; Wails and PySide were not confirmed (section 3).
4. **The Go lean buys** one-binary daemon, goroutines, embedded CUE, strict YAML decode and a
   same-language shell (Wails). **It costs** a rewrite of about 28k lines of stdlib Python
   and a first first-party Go toolchain in nix (section 8).
5. **Flip to a Go core** when a trigger in section 10 fires: chiefly, the app must install on
   machines with neither Python nor nix, or CUE becomes the schema source of truth.

---

## 1. What the factory must be

| # | Job | Source ticket |
|---|---|---|
| J1 | Long-running daemon: schedule runs, hold state, stream model output, survive crashes | 22, 27 |
| J2 | Run sandboxed executors and gates, control subprocesses and their process groups | 22 |
| J3 | Validate YAML TaskSpecs: closed typed record, add-and-narrow subtypes | 06, 13 |
| J4 | Render spec to prompt deterministically; clause grammar and append-only register | 06, 07, 13 |
| J5 | Experiment harness: paired stats (McNemar, bootstrap, Holm), run ledger | 22, 27 |
| J6 | Desktop app: install, update, tray, notifications, hotkeys, autostart, file watching | new |

---

## 2. What exists today (local code)

| Item | Language | Size | Packaging |
|---|---|---|---|
| `model-bench` (`nix/pkgs/model-bench`) | Python, stdlib only | ~16k lines, ~27 modules | nix `writeShellApplication` plus `python3`, no pip |
| `dots-overview`, `dots-task` | Python, stdlib only | ~12.5k lines; shells out to taskwarrior | same |
| Go in repo | none | no `go.mod`, no `buildGoModule` | |
| Rust in repo | one third-party package | `otter-launcher.nix` via `buildRustPackage` | first-party Rust: none |

A first-party Go or Rust core would be the first of its kind here; `buildGoModule` needs a
pinned vendor hash [11].

---

## 3. Desktop app path (criterion 1)

| Shell | Linux packaging | mac / Windows | Auto-update | OS integration | Footprint |
|---|---|---|---|---|---|
| **Tauri 2** (Rust shell, any web UI) | AppImage, deb, rpm, Flatpak, Snap, AUR [5] | app bundle, DMG, App Store; installer, Store [5] | built in, **signed, mandatory**; Linux updates the AppImage; MSI and NSIS on Windows; deb and rpm not covered by the page [4] | tray (no tray click events on Linux, icon and menu work [6]); official plugins for autostart, global shortcut, notification, single instance, store (support columns unreadable on the fetched page [12]) | "very small binaries by default", no figures given [13]; uses system webview: WebKitGTK 4.1 on Linux, WebView2 on Windows [14] |
| **Wails** (Go shell, any web UI) | not confirmed (unverified) | not confirmed (unverified) | not confirmed (unverified) | native dialogs, menus, dark/light, event system [1]; tray not confirmed (unverified) | "native rendering engines, no embedded browser", one binary [1]; MIT [1] |
| **Electron** (TS, bundled Chromium) | Forge is the recommended packager; formats not covered by the page [8] | Squirrel.Mac, Squirrel.Windows, MSIX [7] | **none on Linux**: docs say to use the distro package manager [7] | tray works; location varies by desktop environment on Linux [9] | bundles its own browser and Node (size unverified) |
| **Python, PySide6/Qt** | pyside6-deploy exists; its page was truncated (unverified) [15] | unverified | no built-in updater found (unverified) | Qt tray and notifications (unverified) | Qt libraries bundled (unverified) |
| **Python, pywebview** | not covered | backends: WinForms, Cocoa, GTK or Qt [16] | none | tray not mentioned on the page [16] | small: does not bundle a GUI toolkit or renderer [16] |

Notes:

1. **Wails status is unclear.** Its README lists both v2 and v3.0.0 as "Stable" [1]; the docs
   site returned HTTP 403 and was not read. Treat v3 maturity as unverified.
2. **Flatpak of a Tauri app is documented** but needs generated Node and Cargo source lists,
   AppStream metadata and a tray permission [17]. It is workable, not free.
3. **Nix.** Nixpkgs has `buildGoModule` [11]. The fetched parts of the manual did not show an
   Electron or Tauri section (partial, 675k-character page, about half read); whether
   nixpkgs has a first-class Tauri or Electron builder is unverified.
4. **The updater and the nix target conflict.** A signed in-app updater replaces the install;
   nix expects the store to own versions. The app path therefore needs two channels: nix for
   the user's machine, signed bundles for anyone else. This holds in every language.

---

## 4. Daemon and orchestrator core (criterion 2)

| Axis | Python | Go | Rust | TypeScript |
|---|---|---|---|---|
| Concurrency for N streaming runs | threads or asyncio; IO-bound, so the GIL does not bind | goroutines | tokio | event loop |
| Subprocess control | `subprocess`; sandbox is an external tool | `os/exec` with context kill (unverified detail) | `std::process`; `process_group` and `pre_exec` exist on Unix; no kill-on-drop, you kill the child yourself [18] | `spawn` with `signal` (AbortSignal) and `detached` [19] |
| Official Anthropic SDK | yes | yes | beta | yes (all from the earlier fetch of the SDK overview page [20]) |
| Crash isolation | a daemon crash loses in-memory state; mitigate with a ledger | same | same; panics can be `abort` or caught | same |
| Single-binary daemon | no (nix wraps `python3`) | yes | yes | no |

1. The model-API and subprocess jobs are plain programming in all four; none is blocked.
2. **Crash isolation comes from architecture, not language:** one process per run, a ledger
   as the source of truth, the daemon restartable. That is a design for the boundary in
   section 9, and it is the same in every language.
3. Rust's SDK is beta [20], which weighs against a Rust core, not against a Rust shell.

---

## 5. Validator and renderer (criterion 3)

The ticket 06 design: YAML on disk, a closed typed record, add-and-narrow subtypes, a
deterministic renderer, a clause grammar and an append-only register.

| Language | Closed record | Subtype narrowing | JSON Schema out | Strict YAML |
|---|---|---|---|---|
| Python | Pydantic models; `extra` setting not confirmed on the fetched page [21] | inheritance plus validators; by convention | built in, `model_json_schema` [21] | PyYAML or ruamel: duplicate-key behaviour unverified |
| Go | struct plus decoder | embedding; by convention | `invopop/jsonschema`, `additionalProperties: false` by default [22] | `yaml.v3` `KnownFields` rejects unknown keys; duplicates not stated [23] |
| Rust | serde `deny_unknown_fields` [24] | enums and traits | `schemars` (unverified) | `serde_yaml` archived [25] |
| TypeScript | Zod `strictObject` [26] | `.extend` | `z.toJSONSchema` [26] | `yaml` or `js-yaml` (unverified) |
| CUE | closed definitions | native: unification narrows; a new version may not forbid what the old allowed [27] | `Generate`, experimental [28] | native YAML import [29] |

Findings:

1. **Only CUE makes "add and narrow only" a language property.** All four host languages need
   a hand-written check that a subtype sample validates under its base.
2. **A pre-pass banning anchors, aliases, merge keys and duplicate keys** is about 50 lines
   in any language and removes the YAML difference between them. TaskSpec is a flat closed
   record and has no use for those features.
3. **The renderer is a pure function** (spec plus register in, text out). Pure functions port
   cleanly: golden files are the contract. Parser generators exist in all four (Lark [30],
   `participle` [31], `pest` [32], Chevrotain [33]); the grammar is small, so the choice is a
   late detail.
4. **Rust's default YAML crate is dead** [25], a supply-chain mark for YAML on disk.

---

## 6. Experiment harness (criterion 4)

Ticket 22 needs exact McNemar, paired bootstrap and Holm.

| Language | Library status |
|---|---|
| Python | `scipy.stats.bootstrap` exists [34]; `statsmodels` `mcnemar(table, exact=True)` uses the binomial distribution [35]; Holm is a few lines or `statsmodels.stats.multitest` (unverified) |
| Go | `gonum/stat`: no bootstrap, no exact test, no p-value adjustment on the fetched page; chi-square distance only [36]. Exact McNemar is a binomial tail: small to write, but all of it is hand-written |
| Rust | `statrs` (unverified) |
| TypeScript | no standard option found (unverified) |

Python is the only option with the three statistics in maintained libraries. In another
language the harness hand-writes them and tests them against Python's output.

---

## 7. CUE, schema and YAML ecosystem (criterion 6)

| Question | Finding |
|---|---|
| Implementation | Go; embeddable through `cuelang.org/go/cue` [37] |
| Use from other languages | the `cue` CLI (`cue vet`, `cue export`) as a subprocess; installable by `go install` or the official distribution [38]; no Python binding found (unverified) |
| JSON Schema in | `jsonschema.Extract`, Draft 4 to 2020-12 [28] |
| JSON Schema out | `jsonschema.Generate`, experimental [28] |
| Go types to CUE | `cue get go` [37] |

CUE does not change the daemon or shell choice. It favours a **Go core** only if the schema
lives in CUE and the validator runs in-process; from any other language it is one subprocess.

---

## 8. Options by criterion

Scale: strong, ok, weak. "Shell" options assume the core is separate.

| Option | Desktop path | Daemon core | Validator, renderer | Harness stats | Move cost from Python | Ecosystem |
|---|---|---|---|---|---|---|
| **A. Python core, no shell yet** | n/a (web UI on localhost possible) | ok | strong | strong | none | strong |
| **B. Python core, Tauri shell** (UI in TS) | strong: updater, many formats | ok | strong | strong | low: new shell only, plus a small Rust layer | strong |
| **C. Python core, Wails shell** | ok, unverified updater | ok | strong | strong | low: new Go shell, a second toolchain | ok |
| **D. All Go** (Go core, Wails shell) | ok, unverified | strong | ok | weak (hand-written) | high: ~28k lines | ok; CUE embeds |
| **E. All Rust** (Rust core, Tauri) | strong | ok; SDK beta | ok; dead YAML crate | weak | highest | weak |
| **F. All TypeScript** (Electron) | weak: no Linux updater [7] | ok | strong | weak | high | strong; heaviest runtime |
| **G. All Python desktop** (PySide6 or pywebview) | unverified; tray and updater gaps | ok | strong | strong | none | ok |

Mixes in short:

1. **A then B or C** is the staged path. The shell is a separate process, so the core
   language never reaches the packaging decision.
2. **D** is the cleanest end state for a single-language app, at the price of a rewrite
   whose first step has no user-visible gain.
3. **E and F** lose on one axis each that cannot be fixed by effort: Rust's beta SDK and dead
   YAML crate for a core; Electron's missing Linux updater [7] with Linux as the first target.

---

## 9. Recommendation and staged path

**Stage 0, now: stay Python, and make the boundary explicit.** Do these now; each is cheap
and each is what makes a later port mechanical.

| # | Interface to freeze | Form | Why it is the port boundary |
|---|---|---|---|
| 1 | Schema source of truth | JSON Schema files committed, generated from the Pydantic models; CUE if ticket 10 needs native narrowing | any language validates against it |
| 2 | Renderer contract | golden files: spec fixture in, prompt text out, byte-exact | a port passes the same fixtures |
| 3 | Run ledger | append-only JSON Lines, versioned, with a written field list | every language reads and writes it |
| 4 | Daemon API | local HTTP or Unix socket, JSON bodies, an event stream; written as an OpenAPI or similar description (format not yet chosen) | a shell in any language is a client |
| 5 | Strict-YAML pre-pass | rules written as a fixture suite (accept and reject files) | identical behaviour across parsers |

**Stage 1: the daemon.** Run the harness as one long-lived Python process with a
per-run child process, state in the ledger, restart safe. This is also what a desktop shell
needs, so it is not wasted.

**Stage 2: the shell, when a desktop app is wanted.** Build it as a client of the daemon API.
Default choice: **Tauri**, because its updater, bundle formats and tray are the best
documented here [4][5][6]. A Python sidecar can be bundled and driven over a local socket,
which the Tauri sidecar page itself suggests for long-running work [39] (that page's example
is a short-lived process; the long-running case is its suggestion, not a tested path).
**Wails is the equal candidate if the user wants the shell in Go**; confirm its updater,
packaging and tray first (all unverified).

**Stage 3: port the core only on a trigger** (section 10), one module at a time, validated
against the fixtures of Stage 0.

**What the Go lean buys under this framing**

1. One-binary daemon and shell with no Python or nix on the target machine.
2. Goroutines and context kill for the orchestrator.
3. CUE embedded, no subprocess; `yaml.v3` `KnownFields` [23].
4. A single language for core and shell if Wails is the shell.

**What it costs**

1. About 28k lines of stdlib Python to port, with sandbox, ledger, remote and usage modules
   each needing parity tests.
2. A first-party Go toolchain and vendor hash in nix [11].
3. Hand-written paired statistics [36].
4. Wails maturity and updater are unverified, so the single-language shell is not yet a
   verified benefit.

---

## 10. What would flip the recommendation

| Trigger | Flip to |
|---|---|
| App must install on machines with neither Python nor nix, and a bundled interpreter is unacceptable | Go core (D), Rust only if Go fails a requirement |
| CUE chosen as the schema source and in-process validation wanted | Go validator first, then core |
| Ticket 10 subtype rules prove hard to check by hand in Python | CUE via `cue vet` (stays Python), then Go if embedding is needed |
| Wails v3 updater, tray and Linux packaging verified, and the user wants one language | shell in Go (C); then D |
| Daemon needs hard real-time or many thousands of concurrent runs | Go core |
| Python daemon memory or start-up cost is measured to be a problem on the target | Go core |
| Tauri's Linux tray or webview limits [6][17] block a required feature | Wails or Electron shell, re-evaluated |

---

## 11. Consequences for tickets 06, 13, 22

| Ticket | Consequence |
|---|---|
| 06 notation | Keep YAML on disk. Add: the schema is exported as committed JSON Schema; the renderer gets byte-exact golden fixtures; the strict-YAML rule set becomes a fixture suite. The notation does not depend on the host language, so no change to the closed-record or subtype rules |
| 13 validator | Python module beside `model-bench`, pure where possible (spec in, typed report out). Its report format and failure-mode enum are part of the language-neutral interface set. Reads run stop reasons from the ledger, not from Python objects, so a later split stays cheap |
| 22 experiment harness | Python modules in `model-bench`; stats from `scipy` and `statsmodels` [34][35]. Writes only through the ledger format. A later port must pass a stats fixture set (inputs and expected p-values) |

---

## Gaps and cautions

- **Wails** docs site returned 403; updater, tray, Linux packaging and v3 maturity are
  unverified. Its README says v3.0.0 is "Stable" [1] without detail.
- **PySide6 and pywebview** deployment pages were truncated or silent on updater and tray.
- **Tauri plugin support columns** (Linux, macOS, Windows) did not render [12]; per-OS
  support for autostart, global shortcut and file watching is unverified.
- **No footprint figures** (RAM, binary MB) were found on primary pages; footprint is
  qualitative here. Measuring a hello-world per shell would settle it, locally and free.
- **Nixpkgs** Electron and Tauri builders were not found in the part of the manual read.
- **Duplicate-key behaviour** of PyYAML, ruamel and `yaml.v3` is unconfirmed; the pre-pass
  makes it moot.
- **Carried from the earlier note:** `schemars`, `statrs`, `yaml`/`js-yaml` and CUE Python
  bindings were not fetched.

---

## Sources

Fetched 2026-12-22.

1. https://github.com/wailsapp/wails and its raw README (v2 and v3.0.0 both labelled Stable)
2. (unused; number kept free)
3. (unused; number kept free)
4. https://v2.tauri.app/plugin/updater/
5. https://v2.tauri.app/distribute/
6. https://v2.tauri.app/learn/system-tray/
7. https://www.electronjs.org/docs/latest/api/auto-updater
8. https://www.electronjs.org/docs/latest/tutorial/application-distribution
9. https://www.electronjs.org/docs/latest/tutorial/tray
10. (unused; number kept free)
11. https://nixos.org/manual/nixpkgs/stable/#sec-language-go (partial; manual 675k characters)
12. https://v2.tauri.app/plugin/ (support columns unreadable)
13. https://v2.tauri.app/concept/size/
14. https://v2.tauri.app/start/prerequisites/
15. https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html (truncated)
16. https://pywebview.flowrl.com/guide/
17. https://v2.tauri.app/distribute/flatpak/
18. https://doc.rust-lang.org/std/process/struct.Command.html
19. https://nodejs.org/api/child_process.html
20. https://platform.claude.com/docs/en/api/client-sdks (from the earlier note's fetch)
21. https://pydantic.dev/docs/validation/latest/concepts/json_schema/ (partial)
22. https://pkg.go.dev/github.com/invopop/jsonschema
23. https://pkg.go.dev/gopkg.in/yaml.v3 (partial)
24. https://serde.rs/container-attrs.html
25. https://github.com/dtolnay/serde-yaml
26. https://zod.dev/json-schema
27. https://cuelang.org/docs/concept/the-logic-of-cue/ (partial)
28. https://pkg.go.dev/cuelang.org/go/encoding/jsonschema
29. https://cuelang.org/docs/reference/command/cue-help-import/
30. https://github.com/lark-parser/lark
31. https://github.com/alecthomas/participle
32. https://pest.rs/
33. https://github.com/Chevrotain/chevrotain
34. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html
35. https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html
36. https://pkg.go.dev/gonum.org/v1/gonum/stat
37. https://cuelang.org/docs/concept/how-cue-works-with-go/
38. https://cuelang.org/docs/introduction/installation/
39. https://v2.tauri.app/learn/sidecar-nodejs/
40. Local code: `nix/pkgs/model-bench`, `nix/pkgs/dots-overview`, `nix/pkgs/otter-launcher.nix`
