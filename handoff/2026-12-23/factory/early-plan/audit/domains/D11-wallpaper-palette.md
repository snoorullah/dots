# D11 — Wallpaper palette: every wallpaper shows the same colours

> The extractor works. The picker throws away the only colours that differ,
> then shows you three constants from `Theme` instead.

PLAN ONLY. Nothing below is applied.

**Revision 2** after three reviews. Scope went **down**: one verb deleted, one PR deleted,
five decision gates reduced to two. See §10 for what was rejected and why.

Paths relative to `home/private_dot_config/quickshell/dots/modules/wallpaper/` unless absolute.

---

## 0. The one question that must be answered first `[D-1]`

Everything below is blocked on this. It is not a swatch question, it is the user's question.

> **When you pick a wallpaper, do you want the desktop to actually change colour,
> or just an honest preview of a theme that stays fixed?**

| | `B` honest preview | `C` the desktop follows the wallpaper |
|---|---|---|
| What changes | the picker stops lying; the applied desktop looks the same as today | the accent, and the whole desktop, move per wallpaper |
| Why it is even a question | `dots-theme.tmpl:174-176` **pins** the accent to `palette.yaml`; `tests/theme.sh:12-18` enforces it | that pin and that test are rewritten |
| Owned by | D11 (this plan) | **not D11** — `dots-theme` + the token contract |
| Risk | none to the theme | `dots-theme.tmpl:178-188` runs contrast gates on every surface and **raises** `ThemeError` if a wallpaper-derived accent fails them. Some wallpapers would refuse to apply |

Recommend **`B`**. The complaint ("shows the same colors from every wallpaper") is literally
true of the picker and is a bug D11 can fix. Whether the desktop *should* re-theme is a
separate, larger, reversible-with-difficulty design change.

> If the answer is `C`, §1 and §4.5's result line change meaning; D11 still ships PR 1
> unchanged, and the accent work becomes a new domain plan against `dots-theme`, not a PR here.

**Why the old plan was wrong here:** revision 1 found this exact pin, then filed it as
`[D-2]` "decide it later, separately". Shipping the honest preview alone and calling the bug
fixed is how the bug gets reported a second time.

---

## 1. Outcome for the user (under `B`)

| Today | After |
|---|---|
| 117 tiles, one palette | each tile's strip is that image's own colours |
| the preview pane claims to describe the wallpaper | one row *from the wallpaper*, one line saying the theme is fixed |
| "Palette from 1 / 2 / 3": 2 and 3 send the **same** argv | two segments, two different results |
| a fresh grid is uniformly grey, then near-black | the screen you are looking at fills in; grey means *reading*, not *same* |

One sentence: **the picker stops lying about what it is showing you.**

---

## 2. Root cause (verified, exact lines)

First located in `research/L04-wallpaper-palette-bug.md` (summary in
`research/bug-wallpaper-palette.md`). Every line below was re-verified against the tree for
this plan and D11 agrees with L04's diagnosis; a later agent should start from L04, not re-run it.

Not a cache bug — the cache key is `path:mtime` (`py/wp.py:182`) and is sound.

| # | Cause | file:line |
|---|---|---|
| 1 | 3 of 5 tile swatches read live `Theme`, never the image | `parts/WallTile.qml:71,73`; `js/Wall.js:118,120,121` |
| 2 | only `surface` + `text` reach the tile | `js/Wall.js:85` |
| 3 | `primary` is read, used for a **word**, then dropped | `py/wp.py:195` → `tags_for` → `out` at `:200-203` |
| 4 | `scheme-tonal-spot` dark pins surface ≈ L6%, text ≈ L90% | `py/wp.py:189-191` |
| 5 | segment 3 sends `"current"`, byte-identical to segment 2 | `js/Wall.js:136` |
| 6 | palette asked for the **selected** path only | `WallCtl.qml:110-116`; 22 of 117 cached |

### 2.1 Reproduction, re-run for this plan (`matugen 4.2.0`, read-only, `--dry-run`)

Same flags as `py/wp.py:189-191`:

```
matugen image PATH --json hex --dry-run --mode dark \
  --type scheme-tonal-spot --prefer saturation --quiet
```

| wallpaper | surface (shown) | primary (dropped) | secondary | tertiary |
|---|---|---|---|---|
| `japanese-aesthetic/japan-alley.png` | `#19120c` | `#fbb974` | `#e1c1a3` | `#bfcc9b` |
| `catppuccin/aesthetic.jpg` | `#111418` | `#a1c9fd` | `#bbc7db` | `#d7bee4` |

→ `surface` differs by ~8 RGB steps in an 8 px strip. `primary` differs by 90.
Live cache: 22 entries, **13 distinct** surfaces, no `primary` field, 4.4 KB.
Measured cost: **0.44 s per image** (12 real wallpapers, serial, warm cache).

The fixed accent is a **deliberate contract**: `dots-theme.tmpl:174-176` sets
`color["accent"] = norm(PALETTE["accent"])` with the comment *"the accent and the status set
never follow the wallpaper"*, and `tests/theme.sh:12-18` fails the build if any matugen
template derives an accent from `colors.primary`. So the picker is a faithful preview of a
theme that genuinely barely moves. That is `[D-1]`.

---

## 3. Shared prerequisite — the plan tree is not ignored

Verified: `git check-ignore .audit` → exit `1`. `.gitignore` holds only `__pycache__/` and
`*.py[cod]`. `git status` shows `?? .audit/`. `tests/lint.sh` scans **rendered targets**, so
it cannot see `.audit/` at all.

> One `git add -A` publishes the whole brief and every domain plan to a **public** repo.

**Before the first PR of this domain** (and of every other domain — this is not D11's to own
alone, it is a prerequisite each plan inherits):

1. add `.audit/` to `/home/snoorullah/.local/share/chezmoi/.gitignore`, **or** move the plan
   tree outside the repo;
2. the PR asserts `git check-ignore .audit` exits `0`.

---

## 4. Design (under `B`)

### 4.1 `wp.py palette` — three fields, one cache-key bump

```json
{ "v": 2, "surface": "#19120c", "text": "#eee0d5",
  "primary": "#fbb974", "secondary": "#e1c1a3", "tertiary": "#bfcc9b",
  "ratio": 14.3, "tuned": false, "tunedText": "#eee0d5",
  "tags": ["dark", "vivid", "warm"] }
```

- `py/wp.py:195` → `pick(cols.get("secondary"))`, `pick(cols.get("tertiary"))`,
  and stop discarding `primary`. **`.get`, never `cols["secondary"]`** — a hard subscript sits
  inside the `try` whose `except` already catches `KeyError` (`:198`), so one matugen
  scheme or version missing a role would turn the whole palette into
  `{"error": "matugen failed"}`: worse than today's bug.
- A missing role resolves to `""`, which the QML renders as the grey
  `Theme.color.surfaceContainer` fallback (§4.6 rule), **never** as a `Theme` colour.
- **No extra matugen call.** Same JSON, three more fields read out of it.
- Cache key gains a version: `CACHE_V = 2`, key `"v2:%s:%d" % (p, mtime)` (`:182`).
  **That is the whole cache change.** No prune, no dead-file eviction, no row cap — see §10.

### 4.2 `wp.py palette` takes more than one path

No new verb. No `js/Acts.js` whitelist entry. `"palette"` is already at `js/Acts.js:8`, and
`A.wp()` passes through any number of trailing args.

```
wp.py palette P1            → { …flat object, exactly as today… }      ← unchanged
wp.py palette P1 P2 … Pk    → { "pals": { "<path>": {…}, … } }         ← new, k ≤ 12
```

| Rule | Why |
|---|---|
| returns an entry for **every** path asked, cache hits included | otherwise a warm cache returns `{}` and the original bug is fully back on the second open |
| skips paths that are not readable files, with `{"error": …}` per path | `scan()` already marks `ok: false`; an unreadable path must not abort the call |
| **one** cache read + **one** `write_atomic` per invocation | single writer, single transaction |
| per-image timeout **2 s** in multi-path mode (`subprocess.run(..., timeout=2)`) | measured 0.44 s; 2 s is 4.5× headroom. The single-path call keeps `timeout=60` |
| per-call deadline **1500 ms**, checked before each image; returns what it has | bounds how long an interactive `apply`/`preview` can be parked behind it |
| **serial. No threads, no `--workers`, no `os.nice`** | see §10 |

**Worst case, stated so it can be approved:** any one call ≤ 1.5 s + one 2 s tail ≈ **3.5 s**
of queue delay for an interactive `apply` or `preview`. Filling one screen takes 2–4 calls.
No battery gate: this is the desktop workstation, there is no battery.

### 4.3 Where state lives

| State | Lives in | Lifetime |
|---|---|---|
| palette per image | `~/.local/state/dots-wallpaper/palette-cache.json` | until mtime changes |
| `pals` map | `WallCtl.qml:30` (in memory) | while the picker is open |
| `fillCalls`, `fillIdle`, `inFlight` | `WallCtl.qml` (new, in memory) | while the picker is open |
| chosen segment `st.extract` | `W.initial()` (`js/Wall.js:26`), not persisted | per open |

### 4.4 What runs when

```
picker opens
├─ scan                (disp, serial)         existing
├─ state               (disp)                 existing
├─ askPalette(sel)     (disp)                 existing — the selection is ALWAYS first
└─ fillVisible()       (disp, same queue)     NEW — behind the selection, never ahead of it
   └─ Timer 500 ms → palette <up to 12 visible paths> → merge into pals
```

The visible window is derived from the selection, not from `GridView` internals:
`from = max(0, sel - 4)`, `to = min(count - 1, from + 11)` — 12 paths, three rows at
`cellWidth: 145` / 4 columns (`WallPanel.qml:137,143`), which is one screenful
(`menus-ui.sh:353` asserts ≥ 12 tiles in view).

**Termination.** Revision 1 made the cursor stateless (*"idempotent by design"*), which is
exactly what removed every stop condition. Four guards, all required:

| Guard | Rule |
|---|---|
| in-flight | one fill call at a time (`inFlight` bool); the timer skips while set |
| monotonic | a reply that added **0** new entries to `pals` increments `fillIdle`; `fillIdle === 2` stops the timer for this open |
| hard cap | `fillCalls > 8` stops the timer, unconditionally |
| nothing pending | no visible path lacks a `pals` entry → stop |
| picker closed | `onWantedChanged(false)`: `fillTimer.stop()`, `disp.queue = []`, and if the running tag starts with `palette:` then `disp.proc.running = false` |

The cancel sets a property the `Dispatcher` already exposes, from `WallCtl.qml` — it does
**not** edit the md5-gated `Dispatcher.qml`. Worst-case orphan if the kill races: one
`python3` + one `matugen`, ≤ 2 s.

**No second `Dispatcher` instance** (revision 1 added one; deleted). One queue = one writer to
`palette-cache.json`, so the lost-update race cannot happen: `Dispatcher.pump()`
(`Dispatcher.qml:22-23`) returns early while `proc.running`.

### 4.5 The strips

**Tile** (`parts/WallTile.qml:64-74`) — one 8 px strip, still 5 cells, **geometry unchanged**
(tile 133 wide, cell 145×138, so the 4-column / ≥12-tile assertions at `menus-ui.sh:353-355`
hold):

```
[ primary | secondary | tertiary ][ surface | text ]      ← 3 + 2, 6 px gap between groups
```

Status colours leave the tile. They never varied and are not wallpaper colours.

**Preview pane** (`WallPanel.qml:244-263`) — **3 cells and one line**, not 8 cells in two rows:

| | What | objectName |
|---|---|---|
| row | 3 cells: `main` `second` `third`, captioned "From the wallpaper" | `wallSwatch` (NEW) |
| line | one `Cap`: `"theme you get: fixed accent, surface #19120c"` | `resultLine` (NEW) |
| on `t` | the 5-cell result row expands, same cells as today | `swatch` (unchanged) |

Only 3 cells ever change between wallpapers; the 5-cell result row was byte-identical across
all 117 images.

**`menus-ui.sh:347` (`swatch == 5`) is edited, not dodged.** `vis()` counts *visible* items, so
"kept in the tree but hidden" fails it. So: `:347` → `len(vis(m,"wallSwatch")) == 3` for every
non-`empty` scene, and one new scene `swatches` (result row expanded) keeps `swatch == 5`.
Both are in §5.1.

`js/Wall.js:116-122` gains `wallSwatches: [{n,c},{n,c},{n,c}]` from the selected palette;
QML resolution stays `src === "pal" ? c : Theme.color[k]`. `Wall.js` stays a pure
`.pragma library`.

**AA, `tuned` and `Show untuned` stay on the result row only** (`WallPanel.qml:266-290`,
unchanged) — applied as a default, not a question. That number measures text on surface, which
is what the result row is. `primary/secondary/tertiary` are never used as text on surface by
`dots-theme` (`M3` map, `dots-theme.tmpl:159-163`), so a ratio on the wallpaper row would be a
meaningless second number to read. Each wallpaper cell keeps its 1 px
`Qt.alpha(Theme.color.fg, 0.2)` border, so a near-black `primary` is still visible.

### 4.6 Failure and degraded modes

> Rule: a palette we do not have is **grey**. It is never filled in from `Theme`.

| Failure | Behaviour |
|---|---|
| matugen missing | `{"error": "matugen is not installed"}` today (`:186-187`). Multi-path returns it once per path; tiles stay grey; the preview shows the reason **verbatim, once** |
| matugen fails on one image | **not cached.** Today `palette()` returns before `cached[key] = out` (`:204`) on both error paths (`:197`, `:199`) and that stays. An error row keyed on `path:mtime` would pin that tile grey forever with no retry short of touching the file |
| palette not computed yet | grey `Theme.color.surfaceContainer` (as today, `WallTile.qml:69`). **No count line** — see §10 |
| ≥1 image failed this open | one line, only when there is something to act on: `"3 images could not be read"` / `"matugen is not installed"` |
| cache unreadable / corrupt | `except (OSError, ValueError)` → `{}` (as today, `:178-181`); everything recomputes |
| cache not writable | `except OSError: pass` (as today, `:206-208`). The session works in memory, nothing persists, **and the fill loop still stops** — `fillIdle` counts replies that added nothing to `pals`, which is memory, not the file |
| picker closed mid-fill | §4.4 cancel path |

No spinner, no pulse, no counter: `menus-ui.sh:108` forbids animation loops, and a number
incrementing under the eye is motion in a view the user is trying to read.

### 4.7 "Palette from": three segments become two `[D-2]`

Today segment 2 and segment 3 send **identical argv** (`js/Wall.js:136` →
`(st.extract === 0 && !salah) ? "wallpaper" : "current"`). Segment 3 is a label with nothing
behind it: a fake `ratio: 8.1` (`js/Wall.js:45`) and a notice that says "night"
(`js/Wall.js:96`). `tokens.json` has no `mode` source at all — `dots-theme.tmpl:233` accepts
only `("preset", "wallpaper")`, and the field is written by `finish()` at
`dots-theme.tmpl:192-193`.

**Subtract, do not build.** Revision 1 proposed a third behaviour (`dots-theme preset`, a new
`apply()` detach branch) — a new theme-apply path shipped out of a bug-fix domain.

| Seg | Name | Preview source | On apply |
|---|---|---|---|
| 1 | Wallpaper | the extracted palette (as today) | `dots-theme wallpaper PATH` (as today) |
| 2 | Current | **live** `Theme.color.*` | nothing — the theme is untouched |
| ~~3~~ | ~~Mode~~ | **deleted** | — |

Every change is a deletion:

- `js/Wall.js:45` — the `extract === 2` branch and its fake `ratio: 8.1`;
- `js/Wall.js:96` — the stale `"Mode palette active (night)"` notice;
- `js/Wall.js:16` `MODES` loses its third entry; the `3` key binding goes with it;
- `tests/menus-ui.sh:348` — `paletteSeg == 3` → `== 2`.

Segment 2 also hides the contrast row (`contrast.show: false`) and shows one line naming
`Theme.source`: there is no ratio for a theme we did not compute. `menus-ui.sh:360`'s
`contrastText == ["14.1:1 passes AA"]` is asserted on `default`, which is segment 1.

**Two things that look like work and are not.** Both were filed as majors; both are answered
by *not* writing the code revision 1 planned:

| Reviewer's finding | Why no edit |
|---|---|
| "§4.7 drops the salah guard" | correct about revision 1, which rewrote `js/Wall.js:136` to `extract===0 ? "wallpaper" : extract===1 ? "current" : "preset"` and silently lost `!salah` — it would re-theme during salah while the board's own notice (`js/Wall.js:95`, asserted at `menus-ui.sh:398`) says palette flips are held. With two segments, `(st.extract === 0 && !salah) ? "wallpaper" : "current"` is already right, so the line is **unchanged** |
| "`parts/MiniShell.qml` goes blank" | true of revision 1's `Palette[k]` plan. `MiniShell.qml:14-15` already falls back `surface !== "" ? surface : Theme.color.surface`, so segment 2 returning `surface: ""` draws the mini shell in the **live** theme — the correct preview of *keep my theme*, and what revision 1 got wrong by recomputing the current image's palette. `WallPanel.qml:239-241` untouched, `menus-ui.sh:360` still passes; test 12 asserts non-blank |

### 4.8 `--palette` must fail safe, not fail into a re-theme

`py/wp.py:383` today:

```python
out = apply(rest[0], o, pl if pl in ("wallpaper", "current", "mode") else "wallpaper")
```

`apply()` (`:284-285`) is the **only** branch that detaches `dots-theme wallpaper PATH`. So an
unrecognised `--palette` value selects the one branch that rewrites the live theme. In any
partial state — chezmoi applied one file, a stale Quickshell still loaded — the user asks for
"Current" (*keep my theme*) and gets re-themed.

| Change | |
|---|---|
| default inverts | unknown value → `"current"`, the **no-op**. Never `"wallpaper"` |
| `mode` stays accepted | mapped to `"current"` for one chezmoi-apply cycle, so a stale QML against a new `wp.py` is a no-op rather than a re-theme. Dropped in a later, separate PR |
| `js/Acts.js:28` | keeps accepting `"mode"` for the same cycle (`palette === "wallpaper" \|\| "current" \|\| "mode"`), so `tst_wall.qml:186-189` keeps passing untouched |

Also recorded, **not fixed here**: `apply()` returns early when `--output` is set
(`py/wp.py:275-276`), so a per-monitor apply never rethemes even in segment 1. Correct for one
screen of several; worth one line in the spec.

---

## 5. Tests — additions

| # | Where | Assertion |
|---|---|---|
| 1 | `tst/test_wp.py` (new `class Distinct`) | fake matugen branches on the image path; `palette(a)["primary"] != palette(b)["primary"]`; all three new keys present and `#rrggbb` |
| 2 | `tst/test_wp.py` | a payload **missing** `secondary`/`tertiary` still returns a palette, with `""` for the absent roles — not `{"error": …}` |
| 3 | `tst/test_wp.py` | a v1 cache row (no `primary`) is **recomputed**, not served |
| 4 | `tst/test_wp.py` | `palette A B C` returns all three, **cache hits included**: pre-warm the cache for `A`, assert `A` is in `pals` and that matugen ran only for `B` and `C` |
| 5 | `tst/test_wp.py` | multi-path does exactly **one** cache write: count `.tmp` renames, or assert `mtime` changed once |
| 6 | `tst/test_wp.py` | sleeping fake matugen + 3 paths → the call returns inside ~4 s with a partial `pals`, no hang |
| 7 | `tst/test_wp.py` | an unreadable path among readable ones → its entry is an error object, the others resolve |
| 8 | `tst/test_wp.py` | `apply --palette bogus` logs **no** `dots-theme` call; `--palette mode` likewise; `--palette wallpaper` does |
| 9 | `tst/test_wp.py` | **cache not writable** → `palette A B` still returns both and exits 0 (the `except OSError: pass` path of `:206-208`, the one the fill loop must survive) |
| 10 | `tst/tst_wall.qml` | two tiles with different `primary` give different `swatch` colours; `m.wallSwatches.length === 3`; `m.modes.length === 2`; no `8.1` anywhere; `W.nav(…, "3")` does not set `extract: 2` |
| 11 | `tst/tst_wall.qml` | `{ extract: 1 }` → `palette === "current"`, `pal.surface === ""`, `contrast.show === false`; `{ extract: 0, salah: true }` → `palette === "current"` (the guard still holds) |
| 12 | `tests/menus-ui.sh` | `tst/Scene.qml` `pal()` + `tst/fixtures/walls.json` gain the three fields with **visibly different** values per tile; new `len(vis(m,"wallSwatch")) == 3`; new `resultLine` has text; `miniShell` non-blank in the segment-2 scene |
| 13 | `tests/menus-ui.sh` | static rules re-run unchanged: no hex in sources (`:95`), `Process` only in `Dispatcher.qml` (`:103`), the Dispatchers are one file (`:104`), no animation (`:108`), no network, no company names |
| 14 | `tests/theme.sh` | **unchanged.** The token contract stands unless `[D-1]` is answered `C` |
| 15 | command | `bash tests/all.sh menus-ui theme lint` — locally, never CI |
| 16 | prerequisite | `git check-ignore .audit` exits `0` (§3) |

### 5.1 Existing assertions **edited** — a PR that deleted these would still look green

| Site | Today | After |
|---|---|---|
| `tests/menus-ui.sh:341` | scene list includes `modepal` | `swatches` added (PR 1); `modepal` removed (PR 3) |
| `tests/menus-ui.sh:347` | `len(vis(m,"swatch")) == 5`, every scene | `len(vis(m,"wallSwatch")) == 3`; `swatch == 5` only in the `swatches` scene |
| `tests/menus-ui.sh:348` | `len(vis(m,"paletteSeg")) == 3` | `== 2` |
| `tests/menus-ui.sh:395` | `"Mode palette" in texts(mp,"notice")[0]` | **deleted** with the notice and the `modepal` scene |
| `tst/tst_wall.qml:89-92` | `var md = mk({extract: 2})`, `compare(md.pal.src,"mode")`, `md.notice.icon === "moon"` | **deleted** with segment 3 |
| `tst/tst_wall.qml:93` | `W.nav(…,"3").st.extract === 2` | inverted: `"3"` must not change `extract` |
| `tst/tst_wall.qml:186-189` | four `A.apply(…, "mode")` argv compares | **unchanged** — `"mode"` stays whitelisted in `Acts.js` for one cycle (§4.8) |
| `tst/test_wp.py:23` | `MATUGEN` fixture has only `surface`, `on_surface`, `primary` | gains `secondary`, `tertiary`. **Without this edit, test 1 cannot pass** — revision 1 never listed this file |
| `tst/test_wp.py:199` | `test_palette_current_and_mode_skip_dots_theme` | **unchanged and still correct** — both still skip `dots-theme`, because unknown now maps to `current` |
| `py/wp.py:383` | tuple `("wallpaper","current","mode")`, unknown → `"wallpaper"` | unknown → `"current"`; `mode` → `current` |

`docs/shell/specs/menus.md:33,36` rewritten (3 lines; the file is 60 lines, keep it there).
Public-repo hygiene: all new fixtures are generic hexes and `/w/*.png` paths.

---

## 6. PRs

| # | Title | Scope | Depends | Agent h | Tokens k | Human min |
|---|---|---|---|---|---|---|
| 1 | **each tile shows its own wallpaper's colours** | `wp.py` 3 fields via `.get()`, `CACHE_V=2`; `tst/test_wp.py:23` fixture; `Wall.js:85,116`; `WallTile` strip; `WallPanel` wallpaper row + `resultLine`; `Scene.qml` + `walls.json`; `menus-ui.sh:341` (add `swatches`) + `:347` edits; tests 1-3, 10, 12-13 | — | 2.5 | 110 | 10 |
| 2 | fill the screen you are looking at | `palette` takes ≤ 12 paths, one read+write, 1.5 s deadline + 2 s per image; `WallCtl.fillVisible()` + the four guards + the cancel path; tests 4-7, 9 | 1 | 1.5 | 60 | 5 |
| 3 | two segments, and `--palette` fails safe | delete segment 3 + `ratio: 8.1` + the night notice; `wp.py:383` default inverts, `mode` alias; `menus-ui.sh:341` (drop `modepal`), `:348`, `:395` + `tst_wall.qml:89-93` edits; spec | 1 | 1.5 | 60 | 10 |

Totals: **5.5 agent hours, ~230 k tokens, 25 human minutes.**

- **PR 1 is the only one that must land.** It is the first PR that is useful on its own: the
  tiles visibly differ. Revision 1 claimed a data-only PR "already halves the bug" — it added
  three JSON fields and changed nothing the user can see; the picker still showed 117 identical
  strips. Invisible plumbing is not half a fix.
- PR 2 is optional comfort. PR 3 is optional honesty, and needs `[D-2]` approved first.
- **All three are blocked on `[D-1]` (§0).**

### 6.1 Done =

> Open the picker, arrow across three wallpapers from **different folders**, and the left three
> cells visibly differ each time.

That is the whole human step. The 25 minutes above is review, not verification.

### 6.2 Models

| Work | Tier |
|---|---|
| implementation, all three PRs | **Sonnet** |
| review of PR 3's `--palette` / `apply` change | **Opus 5** — it mutates the live theme |
| `walls.json`, `Scene.qml` `pal()` fixtures, the 3-line spec edit | drafted with `llm` (local, qwen3-coder:30b), gated by `bash tests/all.sh menus-ui theme lint` before it counts |

Never Opus 5.5.

---

## 7. Interfaces

| Domain | Contact |
|---|---|
| `D10-menus-removal` | **Ordering: D11 PR 1 lands before or with D10's keybind flip.** `D10:39,66` moves `Super+Shift+W` (fzf + chafa) to `Super+Alt+W` (the QS card), making this picker the **only** wallpaper path. Landing D10 first ships the bug as the sole route. The picker itself is a Quickshell board (`MenuWallpaperPicker`), not an otter/terminal menu — it stays |
| `D02-cc-live-actions` | **Hand-off accepted as out of scope.** `D02:474` says of the Control Centre theme swatch row: *"Hide the act. Clicking a swatch belongs to the wallpaper-palette bug domain."* D11 does not wire it. Clicking a swatch to re-theme is the `C` branch of `[D-1]`; if `[D-1]` is `B`, D02 hides the row permanently and that is the end of it |
| `tokens.schema.json` | untouched. D06 must not reuse the name |

### 7.1 One warning for the builder

`menus-ui.sh:104` md5-compares `Dispatcher.qml` across `MODS="winswitch wallpaper logomenu"`
(`:23`) — **three** modules, not four. A fourth copy exists and **already differs**:

| file | md5 |
|---|---|
| `wallpaper`, `logomenu`, `winswitch` | `56ddaa6b65b6a3df67eb26288a5796ff` |
| `modules/wsswitch/Dispatcher.qml` | `43101751ab017b7268f02d26f756c69f` |

`wsswitch` is outside `MODS` and outside D11. Do **not** re-sync it: that breaks an ungated
module for no reason in this domain.

---

## 8. Decisions for the user

Two. Revision 1 had five, for a cosmetic picker bug.

| # | Decision | Options | Recommend |
|---|---|---|---|
| `[D-1]` | **When you pick a wallpaper, should the desktop actually change colour, or just show an honest preview of a theme that stays fixed?** | `B` honest preview (this plan) · `C` the accent follows the wallpaper (rewrites `dots-theme.tmpl:174-176` + `tests/theme.sh:12-18`; a separate domain, and some wallpapers would fail the contrast gates) | **`B`** |
| `[D-2]` | "Palette from" has three segments; 2 and 3 send identical argv. Drop the third? | **two segments (Wallpaper / Current)** · keep three and build a real `Preset` apply (new theme-apply path, own ticket) · leave segment 3 duplicating segment 2 | **two** — a visible control disappears, which is a design change, so it is your call, not a default |

Everything else revision 1 asked about is now a **stated default, applied unless you say
otherwise**: AA on the result row only (§4.5), fill the visible screen rather than all 117
(§4.2), no cache pruning (§4.1), no progress counter (§4.6).

---

## 9. Unverified

1. The screenshot itself was never read by an agent. The code path predicts it exactly
   (accent `#8ccff1`, waiting `#f2b04d`, failed `#ff8a7a` — `home/.chezmoidata/palette.yaml:9`,
   `~/.local/state/dots-theme/tokens.json`).
2. 0.44 s/image was measured on 12 wallpapers with a warm page cache. A cold 569 MB folder
   will be slower on first touch. The 1.5 s deadline + 2 s per-image timeout bound it either
   way; the only consequence of cold is more fill calls, capped at 8.
3. One matugen panic was seen during timing, traced to a malformed path from the test harness,
   not to a wallpaper. Not reproduced against a real file. §4.6 is why it would not pin a tile.
4. `Theme.qml` was read only for `source` and the `color` block; `Tokens.qml` derivations were
   not re-derived here (`tests/theme.sh` does that).

---

## 10. Review notes — what was cut, and the minors rejected

**Cut outright** (the reviewers were right):

| Deleted from revision 1 | Why |
|---|---|
| PR 3 `palette-batch`: new verb, `Acts.js` whitelist entry, second `Dispatcher`, `--budget-ms`, `--workers 3`, `os.nice(10)`, 2 new scenes | it prefetched tiles that are off-screen. Three concurrent matugen subprocesses while the user arrows the grid is lag in the one view they are reading, buying nothing they can see |
| cache prune, dead-file eviction, 1024-row cap | maintenance surface for 117 rows ≈ 28 KB. Worse: the folder is resolved from state, so a removable mount or a pre-`chezmoi apply` symlink makes all 117 keys look gone — the prune becomes the trigger for the full recompute it was meant to avoid |
| `"palettes: 14 of 117 read"` and §4.8's "the count **is** the progress bar" | a number incrementing under the eye, in a view the user is scanning. Replaced by a line only when something failed and needs action |
| the 5-cell result row as a visible default | byte-identical across all 117 images. Collapsed to one line, expandable on `t` |
| `dots-theme preset` + a new `apply()` detach branch + `[D-4]` | a new theme-apply path shipped out of a bug-fix domain. Subtracted to two segments instead |
| `[D-3]`, `[D-5]` as approval gates | implementer calls the plan already answered. Now stated defaults |
| error rows persisted in the cache | the key is `path:mtime`, so a transient failure pins a tile grey forever. Today's behaviour (do not persist) is kept |

**Minors rejected:**

- *"Restructure the cache as `{path: {mtime, v, …}}` so prune needs no key parsing."* The prune
  is deleted, so nothing parses a key. `"v2:%s:%d"` stays. A cache-format migration to support
  code that no longer exists is work for nothing.
- *"State that the new scenes keep 5 `swatch` cells and 3 `paletteSeg` items, or add them to
  the skip tuple."* Moot: the two new scenes (`palettes-partial`, `no-matugen`) went with PR 3.
  The one scene that is added (`swatches`) is the scene that asserts `swatch == 5`.
- *"Add a `tst_wall.qml` case: `extract: 2` + `salah: true` → `palette === "current"`."*
  `extract: 2` stops existing. Test 11 asserts the guard at `extract: 0` + `salah: true`, which
  is the case that can actually re-theme.
- *"Make PR 4 depend on PR 3."* Both PRs that edited `js/Acts.js` are gone; the surviving PRs 2
  and 3 are each `Depends: 1` and touch disjoint parts of `wp.py main()` (`palette` vs `apply`).
  A conflict is a one-line rebase, not a dependency.
