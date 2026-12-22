# bug-wallpaper-palette: same swatches for every wallpaper

Base: `home/private_dot_config/quickshell/dots/modules/wallpaper/` (call it `W/`).

## TL;DR

> The extractor works. The UI throws most of its output away.

Only 2 of 5 swatches come from the wallpaper (`surface`, `text`). Both are near-black / near-white by design. The other 3 are live-theme constants.

---

## 1. Root cause (3 stacked causes)

| # | Cause | Where |
|---|---|---|
| 1 | Swatches 2,4,5 (`accent`, `warn`, `fail`) read `Theme.color.*`, not the wallpaper | `W/parts/WallTile.qml:70-73`, `W/WallPanel.qml:256-259`, `W/js/Wall.js:117-121` |
| 2 | Only `surface` + `text` are passed to the tile | `W/js/Wall.js:85` |
| 3 | Backend returns no accent/primary at all: `primary` is read then used only for the `tags` word | `W/py/wp.py:195`, `W/py/wp.py:201-203` |
| 4 | `surface`/`on_surface` from `scheme-tonal-spot` are ~L 7% / ~L 90%: all tiles look alike | `W/py/wp.py:187-188` (args) |

Effect: swatch 1 = tinted near-black, swatch 3 = near-white, 2/4/5 = same on every tile.

---

## 2. Reproduction (read-only, nothing written)

`matugen 4.2.0`, same flags as `wp.py:187`, `--dry-run`:

| Wallpaper | `primary` | `surface` |
|---|---|---|
| `catppuccin/aesthetic.jpg` | `#a1c9fd` | `#111418` |
| `japanese-aesthetic/japan-alley.png` | `#fbb974` | `#19120c` |

→ `primary` differs strongly. `surface` differs by a hair. The picker shows only the second.

Live cache `~/.local/state/dots-wallpaper/palette-cache.json`: 22 entries, 13 distinct `surface`, 17 distinct `text`, no `primary` field.

---

## 3. A second, smaller cause: lazy fetch

| Fact | Where |
|---|---|
| Palette asked for the **selected** wallpaper only | `W/WallCtl.qml:111-116` |
| Unselected, unvisited tiles get `swatch: null` → grey `surfaceContainer` placeholder | `W/js/Wall.js:85`, `W/parts/WallTile.qml:69` |
| Grid shows a palette only after the user has arrowed over it | `W/WallCtl.qml:118` (`onMChanged`) |

So a fresh grid is uniformly grey, then slowly turns near-black tile by tile.

---

## 4. Fix (do not apply; design change needs user approval)

1. `wp.py palette`: also return `primary`, `secondary`, `tertiary` (and `container` tones) from the same matugen JSON. Same call, no extra cost.
2. `Wall.js:85`: pass `{surface, primary, secondary, tertiary, text}` to the tile.
3. `WallTile.qml:70-73` and `Wall.js:117-121`: swatch 2 = `primary`; swatches 4/5 = `secondary`/`tertiary` (or drop the `warn`/`fail` pair; they are status colours, not wallpaper colours).
4. Optional: background prefetch of all visible tiles in `askPalette`, serial, with the existing cache.
5. Cache: add a schema version to the key (`wp.py:181`) so old entries without `primary` are recomputed.
6. Tests to update: `W/tst/test_wp.py`, `W/tst/tst_wall.qml`, `W/tst/fixtures/walls.json`. Run `tests/all.sh` locally.

*Note:* the applied theme is separate and correct: `dots-theme wallpaper` maps roles itself (`home/private_dot_config/matugen/config.toml.tmpl:1-3`).

---

## 5. What works vs what does not

| Item | State |
|---|---|
| matugen dry-run extraction | WORKS (repro above) |
| Per-file palette cache keyed on path + mtime | WORKS (`wp.py:181-184`, `:205`) |
| Contrast ratio + AA tuning | WORKS (`wp.py:204`, `fit_text`) |
| Apply via `swww` + `dots-theme wallpaper` | WORKS (`wp.py:apply`) |
| Tags (dark/vivid/warm) use `primary` | WORKS but only as words |
| Tile swatches vary per wallpaper | BROKEN (this bug) |
| Accent swatch follows wallpaper | MISSING |
| Prefetch of palettes for all tiles | MISSING (lazy, selected only) |
| `wallpaper` shell script | Legacy fzf picker, no palette (`home/private_dot_local/private_bin/executable_wallpaper`) |
