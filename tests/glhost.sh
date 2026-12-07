#!/usr/bin/env bash
# One persistent nix-gl-host cache for every Quickshell scene test. Source it, then:
#
#   . tests/glhost.sh; glhost_init "$QS"
#
# Why: quickshell is wrapped with nix-gl-host, which keeps a copy of the host GPU libraries
# (~4 GB, 27 s to build) in $XDG_CACHE_HOME/nix-gl-host, else $HOME/.cache/nix-gl-host. It builds
# that copy in $TMPDIR/tmpXXXX/nix-gl-host first and only then moves it into place. The scene
# suites set HOME to a throwaway dir, so every launch started with an empty cache, paid the copy,
# and any kill during it (timeout, an aborted run, load) stranded 2-4 GB in /tmp.
#
# glhost_init exports XDG_CACHE_HOME at ONE stable directory, builds the cache there once with a
# plain unkilled launch (its staging dir is inside that same directory, so a crash cannot reach
# /tmp), and sweeps staging dirs that earlier crashed runs left. Every later launch, in any suite,
# finds the cache up to date and reuses it. nix-gl-host takes a lock on the cache, so suites
# running side by side are safe. The user's real ~/.cache/nix-gl-host is never touched.
#
# Overrides: DOTS_GLHOST_BASE=<dir> moves the cache. Idempotent; a no-op when quickshell is
# missing or the directory cannot be created.

glhost_init() {
  [ -n "${DOTS_GLHOST_READY:-}" ] && return 0
  local qs="${1:-quickshell}"
  command -v "$qs" >/dev/null 2>&1 || [ -x "$qs" ] || return 0
  local base="${DOTS_GLHOST_BASE:-${XDG_CACHE_HOME:-$HOME/.cache}/dots-tests/glhost}"
  GLHOST_TMP="$base/tmp"
  mkdir -p "$base/xdg" "$GLHOST_TMP" 2>/dev/null || { echo "glhost: cannot create $base (scenes will use a per-run cache)" >&2; return 0; }
  # staging dirs of crashed runs: ours, and the ones older runs left in /tmp. Anything younger than
  # an hour may belong to a launch still running in another suite.
  find "$GLHOST_TMP" -mindepth 1 -maxdepth 1 -mmin +60 -exec rm -rf -- {} + 2>/dev/null
  find /tmp -mindepth 2 -maxdepth 2 -type d -name nix-gl-host -user "$(id -u)" -mmin +60 \
    -exec sh -c 'for d; do p="$(dirname "$d")"; [ "$(ls -A "$p" | wc -l)" = 1 ] && rm -rf -- "$p"; done' sh {} + 2>/dev/null
  export XDG_CACHE_HOME="$base/xdg"
  # build or refresh the cache now, to completion; its staging dir is under $base
  TMPDIR="$GLHOST_TMP" "$qs" --version >/dev/null 2>&1
  DOTS_GLHOST_READY=1; export DOTS_GLHOST_READY GLHOST_TMP
}
