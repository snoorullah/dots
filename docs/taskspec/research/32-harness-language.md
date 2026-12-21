# Language and UI stack for a factory that becomes a native desktop and mobile app

Research note for ticket 32 (reopened twice). Bracketed numbers `[n]` point to the Sources
list. Date of research: 2026-12-22. Anything not verified is marked "unverified".
Method: official docs, project READMEs and release pages fetched on 2026-12-22, plus local
code ("local code"). Many fetches returned only part of a page; those claims are marked
"partial" or "unverified". Nothing was installed, run or paid for. Performance evidence is
from primary sources only; where none exists the note says "no primary measurement".

Rulings from the user: the app is **native, not a webview shell, and fast** (startup, input
latency, scrolling, memory); targets are **Linux, macOS, Windows, Android and iOS**; the UI
may be **a different language from the core**, a client of a local daemon API. Local-model
fluency stays dropped; schema, YAML and statistics material is kept where it still decides
something.

---

## TL;DR

1. **Tauri, Wails and Electron fail the "native" ruling.** All three draw the UI in a
   webview or a bundled browser (section 3). They are out for the UI.
2. **Core: keep Python now, behind the five frozen interfaces (section 10).** Mobile does not
   change this: phones cannot host a long-running orchestrator in any language
   (section 4), so mobile is a network client of a host daemon.
3. **UI: no option wins on primary evidence alone.** Ranked by verified coverage and
   maturity: Flutter, Qt/QML, per-platform native, Compose Multiplatform, Slint. The
   user's speed ruling needs a measured spike, because no framework publishes a primary
   benchmark (section 3.4).
4. **One decision is the user's:** does "native" mean no webview (own-rendered toolkits
   qualify) or platform widgets (only the per-platform route qualifies)? Section 3.
5. **A Rust core via UniFFI** [64] is the later option if phones need offline validation or
   rendering. It would hold the pure parts only (validator, renderer), not the orchestrator.

---

## 1. What the factory must be

| # | Job | Source ticket |
|---|---|---|
| J1 | Long-running daemon: schedule runs, hold state, stream model output, survive crashes | 22, 27 |
| J2 | Run sandboxed executors and gates, control subprocesses and their process groups | 22 |
| J3 | Validate YAML TaskSpecs: closed typed record, add-and-narrow subtypes | 06, 13 |
| J4 | Render spec to prompt deterministically; clause grammar and append-only register | 06, 07, 13 |
| J5 | Experiment harness: paired stats (McNemar, bootstrap, Holm), run ledger | 22, 27 |
| J6 | Native app on three desktops and two phone OSes: install, update, tray, notifications | new |

---

## 2. What exists today (local code)

| Item | Language | Size | Packaging |
|---|---|---|---|
| `model-bench` (`nix/pkgs/model-bench`) | Python, stdlib only | ~16k lines, ~27 modules | nix `writeShellApplication` plus `python3`, no pip |
| `dots-overview`, `dots-task` | Python, stdlib only | ~12.5k lines; shells out to taskwarrior | same |
| Go or Rust in repo | none first-party | one third-party Rust package (`otter-launcher.nix`) |

A first-party Go or Rust core would be the first of its kind here; `buildGoModule` needs a
pinned vendor hash [11].

---

## 3. Native UI options (criterion 1, redone)

Three kinds of "native", used as labels below. **Webview**: HTML in a system webview or
bundled browser (Tauri, Wails, Electron, Dioxus default). **Own-rendered**: compiled code
draws its own pixels, no webview, no platform widgets (Flutter, Qt Quick, Slint, Compose MP,
GPUI, egui, iced). **Platform-native**: the OS's own widgets and accessibility tree
(SwiftUI, Jetpack Compose, WinUI, GTK, React Native).

**Webview shells against the ruling.** They fail it, plainly.

1. **Tauri** uses the system webview: WebKitGTK on Linux, WebView2 on Windows [14].
2. **Wails** says "native rendering engines, no embedded browser" [1]; that is the system
   webview again, not native widgets. Dioxus desktop and mobile default to a webview and
   call the non-webview renderers experimental [54].
3. **Electron** bundles Chromium [7][8].


### 3.1 Options table

"Mobile" and "desktop" columns say what the primary page states. Maturity labels are the
project's own words; "no label" means the fetched page gave none.

| Option | Kind | Language | Desktop (L / M / W) | Android | iOS | Maturity (primary words) | Licence |
|---|---|---|---|---|---|---|---|
| **Flutter** | own-rendered (Impeller) [42] | Dart | all three "Supported" tier [41] | "Supported", API 24 to 37 [41] | "Supported", iOS 15 to 27 [41] | support tiers, no beta label on desktop [41][66] | not fetched (unverified) |
| **Qt / QML** | own scene graph (Qt Quick) with platform accessibility hooks [47][48] | C++, QML; Rust, Python bindings (unverified) | listed [44] | Android 9 to 17 [44] | iOS 18 or later [44][46] | tiers cover embedded targets only; mobile not tiered [44] | LGPL v3, GPL v3 or commercial; some modules GPL-only [45] |
| **Slint** | own-rendered (femtovg, skia, software) [49] | `.slint` plus Rust, C++, JS, Python | listed [49] | listed [49] | listed [49] | Rust and C++ "stable 1.x"; JS and Python Beta; mobile maturity not stated (unverified) [49][69] | royalty-free, GPLv3 or commercial [49] |
| **Compose Multiplatform** | own-rendered; engine not confirmed on fetched pages [50] | Kotlin | Windows 10, macOS 13 arm64, Ubuntu 20.04 [52] | API 21 and up [52] | iOS 14 and up [52] | web "Beta" [50]; per-platform table not readable (unverified) [52] | not fetched |
| **Dioxus native / Blitz** | own-rendered (Vello via AnyRender) [55] | Rust | Windows, macOS, Linux, Android browser builds [55] | experimental renderer [54] | experimental renderer [54] | Blitz "beta", "many bugs and missing features" [55]; WGPU and Skia renderers "experimental" [54] | not fetched |
| **iced** | own-rendered (wgpu, tiny-skia) [56] | Rust | Windows, macOS, Linux, web [56] | not listed | not listed | "currently experimental software" [56] | not fetched |
| **egui / eframe** | own-rendered, immediate mode [57] | Rust | Linux, macOS, Windows [57] | listed [57] | not listed [57] | "interfaces are still changing"; breaking releases [57] | not fetched |
| **GPUI** | own-rendered (Metal, DirectX 11, wgpu) [59] | Rust | macOS, Windows, Linux, FreeBSD [59] | not listed | experimental [58][59] | pre-1.0, breaking changes [59] | Apache-2.0 [59] |
| **React Native (+ out-of-tree)** | platform-native widgets (UWP XAML or Composition on Windows [61]) | TypeScript | Windows and macOS (Microsoft repos) [60]; Linux only via community Skia renderer [60] | core platform (unverified here) | core platform (unverified here) | desktop variants are out-of-tree [60] | not fetched |
| **Gio** | own-rendered, immediate mode [62] | Go | macOS, Linux, Windows [62] | listed [62] | listed [62] | pre-1.0 tags "for reference only"; web experimental [62] | not stated on page (unverified) |
| **Fyne** | own widgets (rendering not stated on page) [63] | Go | desktop packaging guide [63] | `fyne package -os android` [63] | `fyne package -os ios` [63] | no label found [63] | BSD-3-Clause [63] |
| **Per-platform native** (SwiftUI, Jetpack Compose, WinUI, GTK4 or Qt) | platform-native | Swift, Kotlin, C# or C++, C | one UI per OS | Kotlin | Swift | first-party platform stacks (not fetched; unverified) | platform terms |

**iced**, **egui**, **GPUI** and **React Native** each miss a target today (see 3.2).

### 3.2 Findings per option

1. **Flutter** is the only option whose own page puts all five OS families in a "Supported"
   tier with tested versions [41]. Impeller is the default renderer on iOS, Android API 29
   and up, and desktops from 3.47 [42]. TalkBack and VoiceOver are confirmed; Narrator,
   NVDA and Orca are not [43]. Dart calls C through `dart:ffi`; Rust is not mentioned [65].
2. **Qt / QML** lists all five OS families [44]. Most modules are LGPL v3, but Qt Graphs,
   Qt GRPC, Qt HTTP Server, Qt Quick 3D and others are GPL v3 only [45]. The licensing page
   does not address iOS or static linking (unverified; a question for counsel). Some
   platforms are "only supported for certain types of commercial licenses" [44]. Per-OS
   accessibility backends are not listed [48].
3. **Slint** names all six platforms [49], but no fetched page states Android or iOS
   maturity or accessibility (unverified). Its licence choice is the clearest [49].
4. **Compose Multiplatform** shares Jetpack Compose APIs [51], lists minimum versions for
   all five OS families [52], and documents VoiceOver and desktop accessibility [53].
   Per-platform stability labels did not render (unverified).
5. **Dioxus, Blitz, iced, egui, GPUI** show the Rust own-rendered path is not ready for all
   six: Blitz is beta with "many bugs" [55]; Dioxus non-webview renderers are experimental
   [54]; iced has no mobile [56]; egui has no iOS and changing interfaces, but an AccessKit
   path on Windows and macOS [57]; GPUI has no Android and iOS experimental [58][59].
6. **React Native** gives real widgets on phones, but desktop targets are separate
   Microsoft projects and Linux is community-only [60]: in practice three UI codebases.
7. **Gio and Fyne** matter only if the core is Go. Both list mobile [62][63]; neither
   fetched page gives a maturity label or accessibility detail [62][63].
8. **Per-platform native** is the only platform-native route on every OS, at the price of up
   to five UIs. Shared logic crosses by FFI; UniFFI generates Kotlin, Swift and Python
   bindings [64]. First-party SwiftUI, WinUI and GTK docs were not fetched (unverified).

**Accessibility, packaging, daemon access.** Screen readers confirmed on fetched pages:
Flutter on TalkBack and VoiceOver [43]; Compose MP on VoiceOver [53]; egui on Windows and
macOS via AccessKit [57]. Everything else is unverified. No primary page states an update
path for any native toolkit; phones update through the stores, and the desktop channel is a
Stage 2 task. Every option reaches the daemon with its language's HTTP or socket client
(not fetched, unverified); Qt GRPC is GPL-only [45].

### 3.4 Performance evidence (primary only)

| Option | What the primary pages state | Measurement |
|---|---|---|
| Flutter | Impeller precompiles shaders and builds pipeline state upfront for "predictable performance"; no figures [42] | no primary measurement |
| Qt Quick | scene graph "can render fluidly at 60 FPS"; guidance only, no benchmark figures [47] | no primary measurement |
| Slint | design goals: minimal memory, compiled UI, single memory region; no figures [49] | no primary measurement |
| egui | author expects about 1 to 2 ms per frame, 60 Hz goal; self-reported [57] | self-reported, no method |
| GPUI | goal of a new frame every 8 ms; no data [58] | no primary measurement |
| Dioxus | desktop binaries under 3 MB, apps under 5 MB; self-reported, webview default [54] | self-reported, no method |
| Compose MP | "high-performance hardware-accelerated" rendering on desktop; no figures [50] | no primary measurement |
| iced, Gio, Fyne, React Native | nothing on the fetched pages [56][62][63][60] | no primary measurement |

**Nothing here can rank the options on speed.** The "fast" ruling needs a local spike: one
screen with a 10,000-row streaming run log, measuring cold start, first paint, scroll frame
time, input latency and memory on one desktop and one phone, for Flutter, Qt Quick, Slint
and one platform-native build. Keep the numbers in the repo.

---

## 4. The mobile constraint

**Premise.** The task states that Python cannot realistically be embedded as a long-running
core on iOS or Android. No primary page was found for that claim; it is an input.

**What the platform docs add.** Android needs a foreground service with a visible
notification, and only for user-noticeable work [67]. iOS: the Apple page fetched had only
a title; from general knowledge (**unverified**) backgrounded apps are suspended and
background time is short and at the system's discretion [68].

So in **any language**, a phone cannot be the factory's orchestrator. It cannot hold
streaming runs, subprocesses or sandboxes for hours. Two designs remain:

| Question | Network client (recommended) | Embedded portable core (Rust via UniFFI) |
|---|---|---|
| On the phone | UI only | UI plus validator and renderer |
| Orchestrator | host daemon | host daemon |
| Offline | cached reads, queued edits | local validate and render |
| Transport, auth | HTTPS plus WebSocket or server-sent events; per-device token or mutual TLS (a suggestion, not researched) | same, plus library calls |
| Cost and risk | none beyond the API; host down means read-only | Rust crate, bindings [64], builds; two validators can drift |

Consequences:

1. **The daemon API must reach the network** and be authenticated; a Unix socket alone is
   not enough. Local desktop can keep the socket; phones need TLS over the network.
2. **The ledger helps offline.** An append-only, versioned ledger makes queued edits
   mergeable: the host accepts or rejects against a spec version.
3. **Embedding is only for pure functions.** The validator and renderer are pure (spec in,
   text out) (section 6), so they are the only candidates for a shared crate. Do it when
   offline editing on a phone is a stated need, not before.

---

## 5. Daemon and orchestrator core (criterion 2)

1. Streaming runs and subprocess control are plain programming in Python (asyncio or
   threads; the GIL does not bind on IO), Go (goroutines, `os/exec`), Rust (tokio;
   `process_group` exists, no kill-on-drop [18]) and TypeScript (`spawn` with
   `AbortSignal` [19]). None is blocked.
2. Official Anthropic SDKs: Python, Go and TypeScript yes, Rust beta [20] (from the earlier
   fetch). That weighs against a Rust orchestrator, not against a Rust library for pure
   functions (section 4).
3. **Crash isolation comes from architecture, not language:** one process per run, a ledger
   as source of truth, a restartable daemon (section 10).
4. Only Go and Rust build a single-binary daemon; Python needs nix to wrap `python3`.

---

## 6. Validator and renderer (criterion 3)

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

1. **Only CUE makes "add and narrow only" a language property** [27]; every host language
   needs a hand-written check that a subtype sample validates under its base.
2. **A pre-pass banning anchors, aliases, merge keys and duplicate keys** is about 50 lines
   in any language and removes the YAML difference between them.
3. **The renderer is a pure function** (spec plus register in, text out); golden files are
   the contract. Parser generators exist in all four [30][31][32][33]; the grammar is small.
4. **Rust's default YAML crate is archived** [25], a supply-chain mark for YAML on disk.

---

## 7. Experiment harness (criterion 4)

Ticket 22 needs exact McNemar, paired bootstrap and Holm. Python has them in maintained
libraries: `scipy.stats.bootstrap` [34], `statsmodels` `mcnemar(table, exact=True)` [35],
Holm in a few lines (`statsmodels.stats.multitest` unverified). Go's `gonum/stat` showed no
bootstrap, exact test or p-value adjustment on the fetched page [36]. Rust `statrs` and a
TypeScript option were not verified. In any other language the harness hand-writes the
statistics and tests them against Python's output.

---

## 8. CUE, schema and YAML ecosystem (criterion 6)

CUE is implemented in Go and embeddable via `cuelang.org/go/cue` [37]; from other
languages it is the `cue` CLI as a subprocess [38]; no Python binding found (unverified).
It imports JSON Schema (Draft 4 to 2020-12) and generates it experimentally [28]; `cue get
go` converts Go types [37]. It favours a **Go core** only if the schema lives in CUE and
validation runs in-process. It does not affect the UI choice.

---

## 9. Core and UI combinations

Scale: strong, ok, weak. "Native" is the user's ruling.

| Option | Native | Six targets | Core and harness | Move cost from Python | Risk |
|---|---|---|---|---|---|
| **A. Python core, Flutter UI** | own-rendered: ok | strong [41] | strong | low: new UI only | third language; speed unmeasured |
| **B. Python core, Qt/QML UI** | own-rendered: ok | ok [44] | strong | low | licence split [45] |
| **C. Python core, per-platform UIs** | strong | strong | strong | low each, high total | up to five UIs |
| **D. Python core, Compose MP UI** | own-rendered: ok | ok, labels unverified [52] | strong | low | Kotlin as third language |
| **E. Python core, Slint UI** | own-rendered: ok | mobile unverified | strong | low | mobile, accessibility unverified |
| **F. Rust core + UniFFI** | depends on UI | strong for logic [64] | weak: stats hand-written, SDK beta [20][36] | high: ~28k lines | rewrite, no user-visible gain first |
| **G. Go core, Gio or Fyne UI** | own-rendered: ok | ok, labels missing [62][63] | ok; stats hand-written [36] | high | immature UI |
| **H. Webview shell** | **fails** | n/a | n/a | n/a | excluded by ruling |

A to E differ only in the UI client, so the choice can be deferred or made per platform.
F and G buy one language, not speed or nativeness, and phones cannot host the orchestrator
anyway (section 4). Wails was the Go case for one language; it fails the native ruling, so
the Go lean loses its strongest argument. CUE embedding [37] and a one-binary daemon remain.

---

## 10. Recommendation and staged path

**Stage 0, now: stay Python, and freeze the boundary.** Each is cheap and makes any later
port mechanical.

| # | Interface to freeze | Form | Why it is the port boundary |
|---|---|---|---|
| 1 | Schema source of truth | JSON Schema files committed, generated from the Pydantic models; CUE if ticket 10 needs native narrowing | any language validates against it |
| 2 | Renderer contract | golden files: spec fixture in, prompt text out, byte-exact | a port passes the same fixtures |
| 3 | Run ledger | append-only JSON Lines, versioned, with a written field list | every language reads and writes it |
| 4 | Daemon API | HTTP, JSON bodies, an event stream, bearer or mutual-TLS auth; on desktop a Unix socket may carry the same API; written as an OpenAPI or similar description (format not yet chosen) | a UI in any language, on any device, is a client |
| 5 | Strict-YAML pre-pass | rules written as a fixture suite (accept and reject files) | identical behaviour across parsers |

Interface 4 changes from the earlier version: it is **network-capable and authenticated from
the start**, because phones reach it over the network (section 4).

**Stage 1: the daemon.** One long-lived Python process, a child per run, state in the
ledger, restart safe.

**Stage 2: the UI spike, then the UI.** Run the section 3.4 spike on Flutter, Qt Quick, Slint
and one platform-native build. Pick on measured numbers plus coverage and accessibility.
Provisional lean, before measuring: **Flutter** if "native" means no webview, because it is
the only option verified "Supported" on all six targets with mobile screen readers confirmed
[41][43]; **Qt/QML** as the equal candidate where C++ speed or desktop depth matters and the
licence split is acceptable [44][45]; **per-platform native** if the user means platform
widgets. Build the desktop UI first; the phone UI is a thinner client of the same API.

**Stage 3: mobile.** A network client of the host daemon; offline is cached reads plus
queued edits. Add a Rust crate with UniFFI [64] for the validator and renderer only when
offline validation on a phone is a stated need; golden fixtures test the two
implementations against each other. **Stage 4:** port the core only on a trigger
(section 11), one module at a time, against the Stage 0 fixtures.

**Does mobile change the core language?** No. No language can run the orchestrator on a
phone [67][68], so the core is a host process either way. A Rust core compiled everywhere
would serve only the pure parts: a small crate, not a reason to rewrite about 28k lines.
Python keeps the statistics in maintained libraries [34][35] and stays host-only.

---

## 11. What would flip the recommendation

| Trigger | Flip to |
|---|---|
| Phones must validate and render specs offline | add a Rust crate with UniFFI [64] for J3 and J4 only; keep Python for the orchestrator |
| App must install on desktops with neither Python nor nix, and a bundled interpreter is unacceptable | Go core, or Rust core if the SDK gap closes [20] |
| CUE chosen as schema source and in-process validation wanted | Go validator first, then core |
| Spike shows a toolkit misses the speed ruling | drop it; a different row of section 3.1 or per-platform native |
| Slint verifies Android, iOS and accessibility, and the user wants a Rust-aligned UI | Slint [49] |
| "Native" means platform widgets | per-platform native UIs (option C) |
| Qt licence terms for iOS or static linking are unacceptable | Flutter, or Qt commercial |

---

## 12. Consequences for tickets 06, 13, 22

| Ticket | Consequence |
|---|---|
| 06 notation | Keep YAML on disk. The schema is exported as committed JSON Schema; the renderer gets byte-exact golden fixtures; the strict-YAML rule set becomes a fixture suite. The renderer and validator stay pure functions, so a later Rust or UniFFI port for phones is possible without a notation change |
| 13 validator | Python module beside `model-bench`, pure where possible (spec in, typed report out). Its report format and failure-mode enum join the language-neutral set. It is the first candidate for a shared crate if phones need offline validation. Reads run stop reasons from the ledger, not Python objects |
| 22 experiment harness | Python modules in `model-bench`; stats from `scipy` and `statsmodels` [34][35]; host-only, never on a phone. Writes only through the ledger format. A later port must pass a stats fixture set. The harness may also host the Stage 2 UI speed spike |

---

## Gaps and cautions

- **Python-on-mobile** is the task's premise; no primary page cited. **iOS background
  limits** come from general knowledge; the Apple page had only a title [68].
- **No primary speed measurement** exists for any option (section 3.4); rankings are
  coverage and maturity.
- **Unverified:** Slint mobile maturity and accessibility; Compose MP stability labels;
  Flutter desktop screen readers and licence; Qt per-OS accessibility and iOS LGPL terms;
  SwiftUI, WinUI, GTK4 and React Native mobile (not fetched); update paths for every
  native toolkit; Wails updater, tray and v3 maturity (docs returned 403; moot under the
  native ruling).
- **Carried over:** YAML duplicate-key behaviour, nixpkgs Electron and Tauri builders,
  `schemars`, `statrs`, `yaml`/`js-yaml`, CUE Python bindings.

---

## Sources

Fetched 2026-12-22. Numbers 1 to 40 carry over from the earlier version; 41 to 70 are new.

1. https://github.com/wailsapp/wails and its raw README (v2 and v3.0.0 both labelled Stable)
2. (unused)
3. (unused)
4. https://v2.tauri.app/plugin/updater/
5. https://v2.tauri.app/distribute/
6. https://v2.tauri.app/learn/system-tray/
7. https://www.electronjs.org/docs/latest/api/auto-updater
8. https://www.electronjs.org/docs/latest/tutorial/application-distribution
9. https://www.electronjs.org/docs/latest/tutorial/tray
10. (unused)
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
41. https://docs.flutter.dev/reference/supported-platforms
42. https://docs.flutter.dev/perf/impeller
43. https://docs.flutter.dev/ui/accessibility
44. https://doc.qt.io/qt-6/supported-platforms.html
45. https://doc.qt.io/qt-6/licensing.html
46. https://doc.qt.io/qt-6/ios.html
47. https://doc.qt.io/qt-6/qtquick-performance.html
48. https://doc.qt.io/qt-6/accessible.html
49. https://github.com/slint-ui/slint (README)
50. https://github.com/JetBrains/compose-multiplatform (README)
51. https://kotlinlang.org/docs/multiplatform/compose-multiplatform-and-jetpack-compose.html
52. https://kotlinlang.org/docs/multiplatform/compose-compatibility-and-versioning.html (partial; stability table missing)
53. https://kotlinlang.org/docs/multiplatform/compose-accessibility.html
54. https://github.com/DioxusLabs/dioxus (README)
55. https://github.com/DioxusLabs/blitz (README)
56. https://github.com/iced-rs/iced (README)
57. https://github.com/emilk/egui (README)
58. https://www.gpui.rs/
59. https://github.com/zed-industries/gpui (README)
60. https://reactnative.dev/docs/out-of-tree-platforms
61. https://github.com/microsoft/react-native-windows
62. https://github.com/gioui/gio
63. https://github.com/fyne-io/fyne and https://docs.fyne.io/started/ (partial)
64. https://mozilla.github.io/uniffi-rs/latest/
65. https://docs.flutter.dev/platform-integration/bind-native-code
66. https://docs.flutter.dev/platform-integration/desktop
67. https://developer.android.com/develop/background-work/services/foreground-services
68. https://developer.apple.com/documentation/backgroundtasks (title only; body not read)
69. https://docs.slint.dev/latest/docs/slint/ (no status for mobile)
70. Local code: `nix/pkgs/model-bench`, `nix/pkgs/dots-overview`, `nix/pkgs/otter-launcher.nix`
