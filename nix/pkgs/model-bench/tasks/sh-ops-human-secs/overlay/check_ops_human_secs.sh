#!/usr/bin/env bash
# Gate for the sh-ops-human-secs task: exit 0 only if ops_human_secs prints exactly the specified strings.
set -uo pipefail
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
export OPS_STATE="$tmp/state" OPS_ROOT_STATE="$tmp/root" OPS_CONFIG="$tmp/config.toml" OPS_NOTIFY=true
unset OPS_ROOT_ENABLED INVOCATION_ID
# shellcheck disable=SC1091
source home/private_dot_local/lib/dots-ops/lib.sh
fail=0
check() {  # seconds expected
  local got
  got="$(ops_human_secs "$1" 2>&1)"
  if [ "$got" != "$2" ]; then echo "FAIL ops_human_secs $1: got '$got', want '$2'"; fail=1; fi
}
type ops_human_secs >/dev/null 2>&1 || { echo "FAIL ops_human_secs is not defined"; exit 1; }
check 0 "0s"
check 42 "42s"
check 59 "59s"
check 60 "1m00s"
check 125 "2m05s"
check 300 "5m00s"
check 3599 "59m59s"
check 3600 "1h00m"
check 3720 "1h02m"
check 7260 "2h01m"
check 86399 "23h59m"
exit "$fail"
