#!/usr/bin/env bash
# Gate for the sh-ops-human-bytes task: exit 0 only if ops_human_bytes prints exactly the specified strings.
set -uo pipefail
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
export OPS_STATE="$tmp/state" OPS_ROOT_STATE="$tmp/root" OPS_CONFIG="$tmp/config.toml" OPS_NOTIFY=true
unset OPS_ROOT_ENABLED INVOCATION_ID
# shellcheck disable=SC1091
source home/private_dot_local/lib/dots-ops/lib.sh
fail=0
type ops_human_bytes >/dev/null 2>&1 || { echo "FAIL ops_human_bytes is not defined"; exit 1; }
check() {  # input expected
  local got rc
  got="$(ops_human_bytes "$1" 2>&1)"; rc=$?
  if [ "$got" != "$2" ] || [ "$rc" != 0 ]; then echo "FAIL ops_human_bytes '$1': got '$got' (rc $rc), want '$2' (rc 0)"; fail=1; fi
}
bad() {  # input: must print nothing and return 1
  local got rc
  got="$(ops_human_bytes "$1" 2>/dev/null)"; rc=$?
  if [ -n "$got" ] || [ "$rc" != 1 ]; then echo "FAIL ops_human_bytes '$1': printed '$got' rc $rc, want nothing and rc 1"; fail=1; fi
}
check 0 "0B"
check 1 "1B"
check 1023 "1023B"
check 1024 "1.0KiB"
check 1075 "1.0KiB"
check 1126 "1.0KiB"
check 1127 "1.1KiB"
check 1536 "1.5KiB"
check 1048575 "1023.9KiB"
check 1048576 "1.0MiB"
check 1154047 "1.1MiB"
check 1572864 "1.5MiB"
check 2044723 "1.9MiB"
check 1073741823 "1023.9MiB"
check 1073741824 "1.0GiB"
check 5368709120 "5.0GiB"
check 1099511627776 "1.0TiB"
check 1125899906842624 "1024.0TiB"
check 007 "7B"
bad ""
bad abc
bad -5
bad 1.5
bad 1e3
bad " 5"
bad "5 "
exit "$fail"
