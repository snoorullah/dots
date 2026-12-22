# STYLE CONTRACT — the explainer chapters

Every chapter author MUST follow this file exactly. The chapters are written by
different authors and assembled by one shell page; this contract is the only
thing that makes them look and behave like one product.

Read it fully before writing a single line of HTML.

---

## 0. Privacy rules (non-negotiable)

- Never write any company, organisation, product, vendor, tool, model, host,
  person, repository, domain, IP address, key or token name into a chapter.
- Use role words instead: "the orchestration layer", "a local runner",
  "a cloud broker", "the company record system", "the terminal task manager",
  "a cross-platform UI toolkit", "the top-tier model".
- Restate everything in your own words. Never paste source text.
- No dates that identify a person's calendar. A bare month-and-year
  ("measured in late 2026") is fine when the source dates a measurement.
- Money: say "a fraction of a cent", "a few dollars a round". No invoices.

---

## 1. Fragment format

One chapter = one file:

```
/home/snoorullah/work/dots/.scratch/explainer/work/chapters/NN-slug.html
```

`NN` is the zero-padded chapter number (`01` … `18`), `slug` is the kebab-case
slug from the plan. The file is a FRAGMENT, not a document: no `<!DOCTYPE>`,
no `<html>`, `<head>` or `<body>`.

The file contains, in this order and nothing else:

1. Exactly one section element:

```html
<section class="chapter" id="ch-07" data-title="The Reveal: Meet the Factory">
  ...all visible content...
</section>
```

2. Optionally one `<style>` element. EVERY selector in it MUST start with
   `#ch-07` (your own id). No bare element selectors, no `:root`, no
   `@font-face`, no `body`. Media queries are allowed, and the selectors
   inside them still carry the prefix.

```html
<style>
#ch-07 .layer-cake { display: grid; gap: var(--sp-3); }
#ch-07 .layer-cake rect { fill: var(--c-surface-2); }
@media (max-width: 700px) { #ch-07 .layer-cake { gap: var(--sp-2); } }
</style>
```

3. Optionally one `<script>` element, wrapped in an IIFE. It MUST:
   - scope every lookup to its own section:
     `const root = document.getElementById('ch-07');`
     then `root.querySelector(...)` only — never bare `document.querySelector`;
   - declare nothing on `window`, define no global function or variable,
     add no listener to `window`, `document` or `body`;
   - never touch another section, the shell chrome, or `localStorage` keys
     outside the prefix `fx.ch-07.`;
   - be safe to run twice (the shell may re-register on navigation);
   - fail quietly: wrap risky work in `try { } catch (e) { }` so one broken
     chapter cannot break the page.

```html
<script>
(function () {
  var root = document.getElementById('ch-07');
  if (!root) return;
  FX.onEnter('ch-07', function () { /* start animation */ });
  FX.onLeave('ch-07', function () { /* stop timers */ });
}());
</script>
```

### 1.1 The shared helper `window.FX`

The shell provides `FX` before any chapter script runs. It is the ONLY global a
chapter may touch. Chapters may not extend it.

| Call | Meaning |
|---|---|
| `FX.onEnter(sectionId, fn)` | Run `fn()` when the section first scrolls into view (and again on later entries). Use it to start animation, never to build required content. |
| `FX.onLeave(sectionId, fn)` | Run `fn()` when the section scrolls out. Stop timers here. |
| `FX.get(key, fallback)` | Read persisted learner state (quiz answers, toggles). Keys are auto-namespaced per section. |
| `FX.set(key, value)` | Persist learner state (JSON-serialisable). |
| `FX.reducedMotion()` | `true` when the reader prefers reduced motion. Honour it: no autoplay, no looping motion. |
| `FX.fmt(n, digits)` | Format a number for display without locale surprises. |
| `FX.rng(seed)` | Deterministic pseudo-random generator for simulations, so a demo reproduces. |

If `FX` is missing, the chapter MUST still render and read correctly. Guard:
`if (typeof FX === 'undefined') return;`

Required content never depends on JavaScript. Interactions enrich; prose and
SVG carry the teaching.

---

## 2. Design tokens

The shell defines these CSS variables on `:root` and flips the colour set under
`[data-theme="dark"]`. Chapters MUST use the variables and MUST NOT hard-code a
colour, a font family, or a pixel spacing that a token covers.

### 2.1 Colour

| Token | Use |
|---|---|
| `--c-bg` | page background |
| `--c-surface` | card / callout background |
| `--c-surface-2` | nested surface, table stripe, SVG fill |
| `--c-border` | hairlines, SVG strokes at rest |
| `--c-text` | body text |
| `--c-text-dim` | captions, source notes, axis labels |
| `--c-accent` | the product / the answer; primary interactive |
| `--c-accent-soft` | tint of accent for fills |
| `--c-warn` | a failure, a red gate, a refusal |
| `--c-warn-soft` | tint of warn |
| `--c-ok` | a pass, a green gate, built-and-in-use |
| `--c-ok-soft` | tint of ok |
| `--c-info` | neutral highlight, "designed not built" |
| `--c-info-soft` | tint of info |
| `--c-muted` | aspiration, inactive, greyed |

Both themes are defined by the shell. Never assume a light background: test
your SVG against `--c-bg`, do not paint white.

Status colours are a vocabulary used across all chapters — keep them exact:

| Status | Token | Chip class |
|---|---|---|
| built and in use | `--c-ok` | `.status-built` |
| decided / ratified, not built | `--c-info` | `.status-decided` |
| experimental, waiting on a fair test | `--c-accent` | `.status-experimental` |
| aspiration | `--c-muted` | `.status-aspirational` |
| open question / contradiction | `--c-warn` | `.status-open` |

### 2.2 Spacing, radius, type

- Spacing: `--sp-1` … `--sp-6` (roughly 4, 8, 16, 24, 40, 64 px). Use only these.
- Radius: `--r-sm`, `--r-md`, `--r-lg`.
- Font stacks: `--font-sans`, `--font-mono`. System stacks only — never load a font.
- Sizes: `--fs-xs`, `--fs-sm`, `--fs-base`, `--fs-lg`, `--fs-xl`, `--fs-2xl`.
- Line length: body text sits in the shell's measure (about 68 characters).
  Do not override `max-width` on prose.
- Shadow: `--shadow-1` only, and sparingly.

---

## 3. Component classes

Use these; do not invent a parallel set. Styling for all of them lives in the
shell. Chapter `<style>` is for diagram-specific rules only.

```html
<!-- a short aside that matters -->
<aside class="callout callout-key">   <!-- key idea -->
<aside class="callout callout-warn">  <!-- a trap, a failure mode -->
<aside class="callout callout-open">  <!-- honest: unsettled, unset, unproven -->

<!-- an everyday comparison -->
<p class="analogy"><span class="analogy-label">Like this</span> …</p>

<!-- optional depth; collapsed by default -->
<details class="deep-dive">
  <summary>Why the numbers are not set yet</summary>
  <p>…</p>
</details>

<!-- first use of a term: plain words first, then the name -->
<p>… a check that fails before the work and passes after it
   (<span class="key-term" data-term="gate">gate</span>) …</p>

<!-- progressive reveal: one idea per step -->
<ol class="step-reveal">
  <li class="step">…</li>
</ol>

<!-- a figure: always a caption, always inline SVG -->
<figure class="figure">
  <svg …></svg>
  <figcaption>What the reader should take from it.</figcaption>
</figure>

<!-- a check-your-understanding item -->
<div class="quiz-item" data-answer="b"> … </div>

<!-- status chip, anywhere a claim needs calibrating -->
<span class="chip status-decided">decided, not built</span>

<!-- the last block of every chapter -->
<p class="one-line"><strong>In one line.</strong> …</p>
<p class="source-note">Sources: …</p>
```

Rules:

- `key-term` is used on FIRST use only, and the plain-language words come
  before it in the same sentence.
- `deep-dive` holds anything a reader can skip: derivations, exact figures,
  caveats, prior art. Never put a load-bearing idea inside one.
- `callout-open` is mandatory wherever a number is unset, a ticket is open, or
  a claim rests on one day of data, one rater, or an outside study.
- Tables: plain `<table>`, at most 4 columns, with a `<caption>`.

---

## 4. SVG rules

Every diagram is inline SVG written by hand. No images, no canvas unless the
interaction genuinely needs pixels (a simulation scatter is fine).

- Responsive: `viewBox` always; `width="100%"`; `height` unset; add
  `preserveAspectRatio="xMidYMid meet"`. Never a fixed pixel width.
- Colour: strokes use `currentColor` or a token (`var(--c-border)`); fills use
  tokens. No hex literals, no `white`, no `black`.
- Text inside SVG: `font-size: var(--fs-sm)` minimum (never below ~13px at
  default scale), `fill: var(--c-text)`, `font-family: var(--font-sans)`.
  Prefer HTML labels beside the SVG over tiny SVG text.
- Accessibility: `role="img"`, `aria-labelledby` pointing at a `<title>` and,
  when useful, a `<desc>`, both as the first children:

```html
<svg viewBox="0 0 640 320" width="100%" role="img"
     aria-labelledby="ch07-cake-t ch07-cake-d"
     preserveAspectRatio="xMidYMid meet">
  <title id="ch07-cake-t">Three layers of the factory</title>
  <desc id="ch07-cake-d">A stack: built, designed, aspiration.</desc>
  …
</svg>
```

- Every id inside a chapter (including SVG ids, gradient ids, marker ids) MUST
  be prefixed `chNN-`. Ids are global; collisions break other chapters.
- Interactive SVG parts need a keyboard path: `tabindex="0"`, a `role`, and the
  same behaviour on `Enter`/`Space` as on click. Hover-only information is a bug.
- Honour `FX.reducedMotion()`: no looping animation, no autoplay, no parallax.
- Keep one diagram under ~120 shapes. Split rather than cram.

---

## 5. Tone and length

- Plain words first, the precise term second, always in that order.
- Paragraphs: at most 3 sentences, each short. No paragraph over two screen
  lines on a phone.
- Second person. Active voice. Present tense.
- No hype, no marketing, no exclamation marks, no emoji.
- Never claim something is built when it is designed. Use the status chips.
- Numbers: say where each came from, in the sentence or in a `deep-dive`:
  measured here, one rater over one day, an outside study, a simulation, or
  not set yet. A number with no provenance does not go in.
- Visible text per chapter: 900–1800 words, NOT counting `deep-dive` contents.
  Under 900 is thin; over 1800 is a wall — split the idea into steps or a figure.
- Every chapter opens with a concrete failure, question or scene in its first
  two sentences. No chapter opens with a definition.
- Every chapter ends with exactly these two blocks, in this order:
  1. `<p class="one-line"><strong>In one line.</strong> …</p>` — one sentence,
     the thing to remember.
  2. `<p class="source-note">Sources: …</p>` — the repo-relative knowledge-note
     paths the chapter rests on, comma separated, as plain text (no links).

---

## 6. Fully offline

- No external URL of any kind: no CDN, no font service, no analytics, no image
  host, no `fetch`, no `import` from a URL, no `<link rel="preconnect">`.
- No build step, no framework, no bundler. Vanilla JavaScript only (ES2019 that
  runs unbundled in a current browser).
- No images. Illustration is inline SVG; code samples are `<pre><code>`.
- The whole explainer must work from a `file://` path with the network off.
- Nothing may require a server: no modules with `type="module"` + relative
  imports, no service worker.

---

## 7. Self-check before you hand a chapter over

1. One `<section class="chapter" id="ch-NN" data-title="…">`, nothing outside it
   but at most one `<style>` and one `<script>`.
2. Every CSS selector prefixed `#ch-NN`. Every id prefixed `chNN-`.
3. Script is an IIFE, touches only its own section, adds no global.
4. No hard-coded colour, font or pixel spacing that a token covers.
5. Every figure has a `<title>`, a `<figcaption>`, and a `viewBox`.
6. Visible text 900–1800 words; no paragraph over 3 sentences.
7. Every unset number, open ticket or thin-evidence claim carries a
   `callout-open` or a status chip.
8. Ends with "In one line" then the source note.
9. Zero external URLs; open the file offline and read it through.
10. Zero company, product, person, host or credential names.
