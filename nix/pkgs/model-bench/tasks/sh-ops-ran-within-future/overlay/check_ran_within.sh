#!/usr/bin/env bash
# Gate for the sh-ops-ran-within-future task: exit 0 only if ops_ran_within behaves as specified.
set -uo pipefail
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
export OPS_STATE="$tmp/state" OPS_ROOT_STATE="$tmp/root" OPS_CONFIG="$tmp/config.toml" OPS_NOTIFY=true
unset OPS_ROOT_ENABLED INVOCATION_ID OPS_FORCE
# shellcheck disable=SC1091
source home/private_dot_local/lib/dots-ops/lib.sh
ops_now() { echo 100000; }   # a fixed clock, set after sourcing
fail=0
last="$OPS_STATE/job.last"
expect() {  # label want-rc  (runs ops_ran_within job 3600)
  local label=$1 want=$2 rc=0
  ops_ran_within job 3600 || rc=$?
  if [ "$rc" != "$want" ]; then echo "FAIL $label: rc $rc, want $want"; fail=1; fi
}
rm -f "$last";                          expect "no .last file runs" 1
echo 99000 > "$last";                   expect "ran 1000s ago is skipped" 0
echo 100000 > "$last";                  expect "ran this very second is skipped" 0
echo 96400 > "$last";                   expect "exactly 3600s ago runs" 1
echo 96401 > "$last";                   expect "3599s ago is skipped" 0
echo 1000 > "$last";                    expect "long ago runs" 1
echo abc > "$last";                     expect "garbage runs" 1
echo "" > "$last";                      expect "empty file runs" 1
echo 100001 > "$last";                  expect "1s in the future runs" 1
echo 999999999 > "$last";               expect "far future runs" 1
echo 99000 > "$last"; OPS_FORCE=1 expect "forced runs even when recent" 1
# the skip is logged, a run is not
rm -f "$OPS_STATE/log.jsonl"
echo 99000 > "$last"; ops_ran_within job 3600
grep -q 'skipped: last run 0h ago' "$OPS_STATE/log.jsonl" 2>/dev/null || { echo "FAIL a skip must log 'skipped: last run 0h ago'"; fail=1; }
rm -f "$OPS_STATE/log.jsonl"
echo 999999999 > "$last"; ops_ran_within job 3600
[ ! -s "$OPS_STATE/log.jsonl" ] || { echo "FAIL a future timestamp must not log a skip"; fail=1; }
exit "$fail"
