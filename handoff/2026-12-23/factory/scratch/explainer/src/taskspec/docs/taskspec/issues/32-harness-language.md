Type: research
Status: resolved
Blocked by: 06
Map: [TaskSpec map](../map.md)

## Question

Which language should the validator and the wider factory harness be written in, and which
schema technology follows from that choice?

The user is inclined towards Go and unsure whether Go suits the whole harness. Research 15
ranked Pydantic-exported JSON Schema first and CUE second, but that ranking assumed a Python
validator; the language choice comes first.

Compare at least Go, Python, Rust and TypeScript against what this harness actually has to
do: parse and validate YAML against a closed schema with add-and-narrow subtypes; run a
clause grammar over controlled-English slots; look terms up in an append-only register; call
model APIs and stream; run sandboxed executors and gates; hash and pin references; read and
write a run ledger; and ship as something installable through nix alongside the existing
tooling.

For each language answer: schema and validation story (what plays the part Pydantic plays),
JSON Schema generation for constrained decoding, YAML handling, parser-generator options for
the clause grammar, LLM client maturity, sandboxing and subprocess control, single-binary
distribution, and how well an LLM writes and maintains it.

Note what already exists here, read-only: model-bench and dots-task are the incumbent tools,
so say what language they are in and what a rewrite or a split would cost. CUE is itself
written in Go and embeddable, which may change the ranking.

Deliver a recommendation with the trade-offs, including the option of a mixed stack (one
language for the validator, another for the harness) and what that costs. State plainly if
the honest answer is that the incumbent language should win by inertia.

## Superseded resolution (2026-12-22, before the reframe)

Python end to end; the incumbent wins, and the note says so plainly. Detail: [research/32-harness-language.md](../research/32-harness-language.md).

1. **Stack:** the validator and harness stay Python, next to `model-bench` and `dots-task` (both stdlib Python, about 28k lines). Ticket 22 extends `model-bench`; ticket 13 must read its stop reasons and sandbox.
2. **Schema tool:** typed Python models as the source, JSON Schema exported, plus a pre-pass banning YAML anchors, merge keys and duplicate keys. Add-and-narrow subtypes get a plain test.
3. **CUE:** does not change the ranking. It is callable from Python as `cue vet`, so it stays the second option, not a reason to move to Go.
4. **Go:** wins only on distribution and strict YAML. A Go rewrite of `model-bench` is about 16k lines for no capability gain; a split needs a JSON handoff the dry-run makes impure.
5. **Flips it:** subtype checks prove hard in Python; the validator must ship where Python or nix is absent; a local Go bench shows both local models write Go as well as Python; CUE's JSON Schema export leaves experimental.
6. **Gap:** no published measurement exists for the local coding models on Go, Rust or TypeScript, and the repo's bench has no such task. Open for the user, who leaned Go: confirm Python, or ask for the Go bench first.

## Reframed (2026-12-22, user)

The language lean is about what the **factory itself** is built in, and the factory is meant to
become a complete desktop app. How well local models write each language is dropped as a
criterion. Compare Go (e.g. Wails), Rust (e.g. Tauri), TypeScript (Electron, or a Tauri front
end), Python and credible mixes, on: desktop app path (packaging, auto-update, OS integration,
footprint), a long-running daemon core, the validator and renderer, the experiment harness, the
cost of moving from today's Python, and the schema, CUE and YAML ecosystem. Recommend, with a
staged path such as Python now behind a defined port boundary. The 2026-12-22 resolution above
answered the old question and is superseded.

## Superseded resolution (2026-12-22, desktop-app reframe, before the native ruling)

Detail: [research/32-harness-language.md](../research/32-harness-language.md). Supersedes the resolution above.

1. **Core:** keep Python now (daemon, validator, renderer, harness) behind a defined port boundary. The desktop shell is added later as a separate client of a local daemon API.
2. **Shell:** Tauri by default (signed updater, Linux bundles, tray best documented). Electron has no auto-updater on Linux. Wails is an equal candidate if the user wants the shell in Go.
3. **Stage 0, freeze five language-neutral interfaces:** committed JSON Schema (CUE if ticket 10 needs native narrowing), byte-exact renderer golden files, a versioned JSON Lines ledger, the daemon's local HTTP or socket API, a strict-YAML pre-pass fixture suite.
4. **Stages 1 to 3:** one long-lived Python daemon with a child process per run; then the shell; then port the core module by module against the Stage 0 fixtures, only when a trigger fires.
5. **The Go lean buys:** a one-binary daemon with no Python or nix on the target, goroutines, embedded CUE, strict `yaml.v3` unknown-key decoding, same-language shell via Wails. **Costs:** a port of about 28k lines, the repo's first first-party Go, paired stats written by hand.
6. **Flip to a Go core when:** the app must install where neither Python nor nix exists; CUE becomes the in-process schema source; ticket 10's subtype checks prove hard in Python; Wails v3 updater, tray and Linux packaging are verified and the user wants one language; a measured daemon memory or start-up problem appears.
7. **Unverified:** Wails docs (403), footprint figures, Tauri per-OS plugin support, nixpkgs Electron and Tauri builders.

## Resolution (2026-12-22, after the native and fast ruling)

User ruled: the app MUST be native (no webview or Electron-style shell), MUST be fast, and MUST run on Linux, macOS, Windows, Android and iOS; the UI may differ from the core language. Detail: [research/32-harness-language.md](../research/32-harness-language.md).

1. **Webview shells fail:** Tauri, Wails, Electron and Dioxus (default) are out for the UI.
2. **Native options:** Flutter is the only one with all five OS families in supported tiers; Qt/QML is the equal candidate (some modules GPL-only); per-platform native UIs over a shared core is the only platform-widget route, at up to five UIs. Compose Multiplatform and Slint need more verification. iced, egui, GPUI and React Native each miss a target today.
3. **Speed:** no primary measurement exists for any option. Stage 2 is a local spike: a 10,000-row streaming log screen on Flutter, Qt Quick, Slint and one platform-native build.
4. **Mobile:** no language runs the orchestrator on a phone. Phones are network clients of the host daemon, so the daemon API MUST be network-capable and authenticated, not Unix-socket only.
5. **Core:** stays Python as a host-only orchestrator behind the five frozen interfaces. A small Rust crate (via UniFFI) for the validator and renderer only if phones need offline validate and render.
6. **Staged path:** freeze interfaces; Python daemon; speed spike then UI choice (provisional lean Flutter); mobile network client; core port only on a trigger.
7. **Settled by the user (2026-12-22):** "native" means no webview; own-rendered toolkits (Flutter, Qt/QML, Slint) qualify. The Stage 2 speed spike runs before the UI toolkit is chosen.

