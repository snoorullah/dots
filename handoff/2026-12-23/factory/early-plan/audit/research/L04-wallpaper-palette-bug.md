# L04 Wallpaper palette bug: root cause

Paths below are relative to `home/private_dot_config/quickshell/dots/modules/wallpaper/` unless absolute.

---

## TL;DR

> Not a cache or extractor bug. The picker was **designed** to show 3 of 5 swatches from `Theme`, and the 2 it extracts (surface, text) are near-black and near-white for every wallpaper.

1. **Constant by design**: accent, warn, fail come from `Theme`, never from the wallpaper.
2. **Nearly constant by tuning**: surface and text come from matugen `scheme-tonal-spot`, dark mode.
3. **Never exposed**: matugen `primary`, `secondary`, `tertiary` differ a lot per wallpaper. `wp.py` drops them.

---

## 1. Verified: per-file palette JSON does differ, barely

Cache: `~/.local/state/dots-wallpaper/palette-cache.json`, 22 entries (of 117 wallpapers).

| wallpaper | surface | text | tags |
|---|---|---|---|
| `japan-alley.png` | `#19120c` | `#eee0d5` | dark vivid warm |
| `aesthetic.jpg` | `#111418` | `#e1e2e8` | dark vivid cool |
| `cabin-2.jpg` | `#191114` | `#eedfe3` | dark vivid warm |
| `cloud-coffee.jpg` | `#0f1417` | `#dfe3e7` | dark vivid cool |

- All 22 entries: surface lightness ~6 percent, text ~90 percent, ratio 14.3 to 14.4.
- Only 15 distinct surface values, hue shift invisible at 8 px swatch height.
- Live `matugen image ... --json hex --dry-run` (v4.2.0) on two files, fields `wp.py` discards:

| wallpaper | primary | secondary | tertiary |
|---|---|---|---|
| `japan-alley.png` | `#fbb974` | `#e1c1a3` | `#bfcc9b` |
| `aesthetic.jpg` | `#a1c9fd` | `#bbc7db` | `#d7bee4` |

> The data to tell wallpapers apart is extracted and thrown away.

---

## 2. Pipeline map (what each hop does)

| # | Hop | file:line | What it does |
|---|---|---|---|
| 1 | Select tile | `js/Wall.js:142-163` | arrows set `st.sel` |
| 2 | Ask palette | `WallCtl.qml:111-116` | `askPalette()` asks for the SELECTED path only |
| 3 | argv | `js/Acts.js:8,13-18` | whitelist verb `palette`, runs `python3 wp.py palette PATH` |
| 4 | Extract | `py/wp.py:173-209` | matugen dry-run, keeps only surface, on_surface, primary |
| 5 | Matugen args | `py/wp.py:189-191` | `--mode dark --type scheme-tonal-spot --prefer saturation` |
| 6 | Reduce | `py/wp.py:195-203` | out = surface, text, ratio, tuned, tunedText, tags |
| 7 | Primary use | `py/wp.py:160-170,195` | `primary` only feeds `tags_for` (calm/vivid, cool/warm) |
| 8 | Cache | `py/wp.py:177-184,204-208` | key `path:mtime`, file `palette-cache.json` |
| 9 | Store in QML | `WallCtl.qml:88-94` | `pals[path] = o` |
| 10 | Tile model | `js/Wall.js:85` | `swatch = { surface, text }` only |
| 11 | Tile draw | `parts/WallTile.qml:64-75` | 5 rects, see table 3 |
| 12 | Preview model | `js/Wall.js:116-122` | 5 swatches, 3 with `src: "theme"` |
| 13 | Preview draw | `WallPanel.qml:249-260` | `src === "pal" ? c : Theme.color[k]` |
| 14 | Mini shell | `parts/MiniShell.qml:9-15,33,37,48,53` | surface, text from pal; accent, warn from `Theme` |

---

## 3. Root cause, file:line

| Swatch | Tile source | Preview source | Varies per wallpaper |
|---|---|---|---|
| surface | `WallTile.qml:70` `swatch.surface` | `Wall.js:117` | barely (near-black) |
| accent | `WallTile.qml:71` `Theme.color.accent` | `Wall.js:118` `src: "theme"` | never |
| text | `WallTile.qml:72` `swatch.text` | `Wall.js:119` | barely (near-white) |
| warn | `WallTile.qml:73` `Theme.color.waiting` | `Wall.js:120` | never |
| fail | `WallTile.qml:73` `Theme.color.failed` | `Wall.js:121` | never |

Colour values in a live session (`~/.local/state/dots-theme/tokens.json`, `home/.chezmoidata/palette.yaml:9`):
accent `#8ccff1` (light blue), waiting `#f2b04d` (amber), failed `#ff8a7a` (salmon), text light grey.
That matches the screenshot exactly: "light blue, light grey, amber, salmon".

Why the design does this:

- `js/Wall.js:9-10` and `parts/MiniShell.qml:7-8` state it: "dots-theme fixes the accent and the status colours in both modes".
- `home/private_dot_local/private_bin/executable_dots-theme.tmpl:20-21,174-177` pins accent and status from `PALETTE`.
- `tests/theme.sh:12-18,166-169` enforces it (accent never from matugen `primary`).

So the picker faithfully previews a theme that really is almost the same for every wallpaper. Only `surface`, `bg`, `fg`, `outline` family move (`executable_dots-theme.tmpl:160-165`, `M3` map), and tonal-spot dark keeps those at fixed tones, tinted only in hue.

Two aggravating factors:

1. **Surface hue is invisible**: tone 6 surfaces differ by about 2 to 8 RGB steps. See table 1.
2. **Lazy asking**: `WallCtl.qml:111-116` asks only for the selected path. Tiles never visited show the neutral `surfaceContainer` fallback (`WallTile.qml:69`). Cache holds 22 of 117.

---

## 4. Works vs gaps

| Item | State |
|---|---|
| matugen extraction per file | WORKS (`wp.py:189`), output differs per wallpaper |
| Palette cache keyed on mtime | WORKS (`wp.py:182-184`) |
| Contrast, AA tuning, tags | WORKS (`wp.py:138-170`) |
| `dots-theme wallpaper PATH` on apply | WORKS only for mode 1 (`wp.py:284-285`); modes 2, 3 skip it |
| Theme fixed accent/status | WORKS as designed (tests pass the contract) |
| Mode 2 "Current" preview | Shows current wallpaper's surface/text (`js/Wall.js:46`) |
| Mode 3 "Mode" preview | Blank surface and text, constant 8.1 ratio (`js/Wall.js:45`), a stub placeholder |
| Tile swatches that tell wallpapers apart | MISSING |
| Eager palette for all 117 tiles | MISSING (one at a time, selection first) |
| Image-derived accent in preview | MISSING (extracted, dropped) |
| `tests/theme.sh` | covers accent pinning; nothing asserts tiles differ |
| `tst/test_wp.py` palette tests (`:138-172`) | fake matugen, no check of distinctness |

---

## 5. Cache note

- Cache is not stale or shared: key includes full path and mtime (`wp.py:182`).
- No collision risk found. Do not look there.

---

## 6. Fix options (for the user to choose, none applied)

| Option | Change | Cost | Effect |
|---|---|---|---|
| A. Show source colours | `wp.py:201` add `primary`, `secondary`, `tertiary` (hex); `Wall.js:85` pass them; `WallTile.qml:71,73` and `WallPanel.qml` use them labelled "wallpaper" | small, QML + 1 py edit | tiles clearly differ; picker no longer mirrors the final theme |
| B. A plus keep theme row | two strips: "wallpaper" (primary, secondary, tertiary) and "result" (surface, accent, text) | medium | honest and distinct |
| C. Change theme to follow wallpaper accent | `dots-theme.tmpl:174-177` use matugen primary | large | **contradicts** the fixed-accent token contract and `tests/theme.sh:12-18`; needs user approval |
| D. Increase surface chroma | matugen `--type scheme-fidelity` or `scheme-content` | medium | surfaces differ, but contrast gates (`dots-theme:182-186`) may refuse |

Recommendation: **B**. Needs the user's approval (design change).

Side fixes that ride along:

1. Precompute palettes in the background for all tiles, a low-priority queue, 22 of 117 cached today.
2. Replace the mode 3 placeholder (`js/Wall.js:45`), or label it as a stub.
3. Add a test: two fake wallpapers with different `primary` give different tile swatches.

---

## 7. Unresolved

- Hardware check of the screenshot: not possible. The code path predicts it exactly.
- Whether the user wants the theme itself to vary per wallpaper (option C) is a product decision.
- Not read: `Theme.qml` (accent source) and `Palette.qml.tmpl`, beyond the cited `tokens.json`.
