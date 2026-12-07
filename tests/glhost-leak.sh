#!/usr/bin/env bash
# glhost-leak: a Quickshell scene must never leave a copy of the host GPU libraries behind.
#
# nix-gl-host (the wrapper around quickshell) copies ~4 GB of NVIDIA libraries into
# $TMPDIR/tmpXXXX/nix-gl-host and then moves them to $XDG_CACHE_HOME/nix-gl-host. A suite that
# points HOME or XDG_CACHE_HOME at a temp dir starts with an empty cache, so every launch pays
# that copy (27 s) and any kill during it (timeout, a killed run, load) strands the staging dir.
# tests/glhost.sh gives every scene suite one persistent, reused cache instead.
#
#   1  a real scene suite, run directly (not through all.sh), stages nothing under /tmp
#   2  nothing is left in /tmp afterwards, and nothing in the cache's own tmp
#   3  a second launch reuses the cache: same inode and mtime, a fraction of the time
# GLHOST_LEAK_SUITE picks the scene suite (default barpop-ui). SKIPs (exit 0) without quickshell.
set -uo pipefail
root="$(git rev-parse --show-toplevel)"
fails=0
ok()   { echo "PASS $*"; }
bad()  { echo "FAIL $*"; fails=$((fails + 1)); }
command -v quickshell >/dev/null 2>&1 || { echo "SKIP glhost-leak: quickshell not found"; exit 0; }

work="$(mktemp -d)"; mark="$work/.mark"; seen="$work/seen"; : > "$mark"; : > "$seen"
poll=""
# nix-gl-host staging dirs: /tmp/<anything>/nix-gl-host that this user created since the mark.
# Only the user's own and only ones newer than the mark, so a parallel suite cannot confuse it.
staged() { find /tmp -maxdepth 3 -type d -name nix-gl-host -user "$(id -u)" -newer "$mark" -not -path "$work/*" 2>/dev/null; }
cleanup() {
  [ -n "$poll" ] && kill "$poll" 2>/dev/null
  sort -u "$seen" 2>/dev/null | while read -r d; do [ -d "$d" ] && rm -rf -- "$(dirname "$d")"; done
  rm -rf "$work"
}
trap cleanup EXIT

suite="${GLHOST_LEAK_SUITE:-barpop-ui}"
( while :; do staged >> "$seen"; sleep 0.5; done ) & poll=$!

echo "== running tests/$suite.sh the way a developer would"
bash "$root/tests/$suite.sh" > "$work/suite.log" 2>&1; rc=$?
kill "$poll" 2>/dev/null; poll=""
echo "   $suite exit $rc: $(grep -cE '^PASS' "$work/suite.log") pass, $(grep -cE '^FAIL' "$work/suite.log") fail"

n="$(sort -u "$seen" | grep -c .)"
[ "$n" = 0 ] && ok "1 the scene run staged nothing under /tmp" || { bad "1 the scene run staged $n nix-gl-host copies under /tmp"; sort -u "$seen" | head -5; }
left="$(staged | grep -c .)"
[ "$left" = 0 ] && ok "2 no nix-gl-host copy left under /tmp" || bad "2 $left nix-gl-host copies left under /tmp"

# ---- 3. the second launch reuses the one cache -----------------------------------------
if [ ! -f "$root/tests/glhost.sh" ]; then bad "3 tests/glhost.sh is missing (no shared cache)"
else
  . "$root/tests/glhost.sh"; glhost_init quickshell
  stale="$(find "$GLHOST_TMP" -mindepth 1 -maxdepth 1 2>/dev/null | grep -c .)"
  [ "$stale" = 0 ] && ok "2 nothing left in the cache's own tmp" || bad "2 $stale entries left in $GLHOST_TMP"
  f="$XDG_CACHE_HOME/nix-gl-host/cache.json"
  if [ -f "$f" ]; then
    before="$(stat -c '%i %Y' "$f")"
    t0=$SECONDS; quickshell --version >/dev/null 2>&1; dt=$((SECONDS - t0))
    quickshell --version >/dev/null 2>&1
    after="$(stat -c '%i %Y' "$f")"
    [ "$before" = "$after" ] && ok "3 two more launches reuse the cache (inode and mtime unchanged)" || bad "3 the cache was rebuilt ($before -> $after)"
    [ "$dt" -le 5 ] && ok "3 a reused launch takes ${dt}s" || bad "3 a reused launch took ${dt}s"
  else
    echo "SKIP 3 no nix-gl-host cache (this host does not wrap quickshell with nix-gl-host)"
  fi
fi
echo "glhost-leak: $fails failure(s)"
[ "$fails" = 0 ]
