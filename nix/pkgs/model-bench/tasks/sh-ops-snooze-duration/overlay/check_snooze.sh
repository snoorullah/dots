#!/usr/bin/env bash
# Gate for sh-ops-snooze-duration: ops_answer's `snooze[:<N>m|h|d]` and the dots-ops CLI that forwards it.
set -uo pipefail
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
export OPS_STATE="$tmp/state" OPS_ROOT_STATE="$tmp/root" OPS_CONFIG="$tmp/config.toml" OPS_NOTIFY=true OPS_ASK_UI=0 HOME="$tmp/home"
mkdir -p "$HOME"
unset OPS_ROOT_ENABLED INVOCATION_ID
LIB="$PWD/home/private_dot_local/lib/dots-ops/lib.sh"
CLI="$PWD/home/private_dot_local/private_bin/executable_dots-ops"
export OPS_LIB="$LIB"
# shellcheck disable=SC1090
source "$LIB"
ops_now() { echo 1000000; }
fail=0
eq() { if [ "$2" != "$3" ]; then echo "FAIL $1: got '$2', want '$3'"; fail=1; fi; }
snz() { jq -r .snooze_until "$OPS_STATE/pending/$1.json"; }
fresh() { rm -f "$OPS_STATE"/pending/*; ops_ask j "Reboot?" "user:true"; }

# every unit, the plain form, and the cap
for c in "snooze:30m 1001800" "snooze:2h 1007200" "snooze:3d 1259200" "snooze:1m 1000060" "snooze:90m 1005400" \
         "snooze:999999m 1604800" "snooze:7d 1604800" "snooze:8d 1604800" "snooze:30d 1604800" "snooze:48h 1172800" \
         "snooze 1086400"; do
  set -- $c; fresh
  ops_answer j "$1"; rc=$?
  eq "rc of $1" "$rc" "0"
  eq "snooze_until after $1" "$(snz j)" "$2"
done

# bad forms: nothing changes, rc is 2, a warn line is logged, and the ask stays live
for bad in "snooze:" "snooze:0m" "snooze:0h" "snooze:5" "snooze:5x" "snooze:-1h" "snooze:1.5h" "snooze:05m" "snooze:2H" \
           "snooze:h" "snooze: 2h" "snooze:2h " "snooze:1000000m" "snooze:2h:3m" "snooze:2hh"; do
  fresh; : > "$OPS_STATE/log.jsonl"
  ops_answer j "$bad"; rc=$?
  eq "rc of '$bad'" "$rc" "2"
  eq "'$bad' leaves snooze_until alone" "$(snz j)" "0"
  grep -q '"level":"warn"' "$OPS_STATE/log.jsonl" || { echo "FAIL '$bad' logged no warn"; fail=1; }
  ops_ask_pending j || { echo "FAIL '$bad' dropped the ask"; fail=1; }
done

# a snoozed ask is hidden until it wakes
fresh; ops_answer j snooze:2h
eq "snoozed ask hidden" "$(ops_live_asks | wc -l | tr -d ' ')" "0"
ops_now() { echo 1008000; }
eq "woken ask shown" "$(ops_live_asks | cut -f1)" "j"
ops_now() { echo 1000000; }

# the R54 token rule still holds for a timed snooze
fresh; tok="$(ops_pending_token j)"
ops_answer j snooze:2h "deadbeef$tok"; eq "wrong token: nothing happens" "$(snz j)" "0"
ops_answer j snooze:2h "$tok"; eq "right token: snoozed" "$(snz j)" "1007200"
fresh; tok="$(ops_pending_token j)"
ops_answer j snooze:5x "$tok"; rc=$?; eq "bad duration with a right token" "$rc:$(snz j)" "2:0"
# an answer for a job with no pending does nothing, even with a bad duration
rm -f "$OPS_STATE"/pending/*; ops_answer j snooze:5x; eq "no pending: rc 0" "$?" "0"
# the other answers still work
fresh; ops_answer j skip; [ ! -e "$OPS_STATE/pending/j.json" ] || { echo "FAIL skip left the pending"; fail=1; }
fresh; ops_answer j approve; [ ! -e "$OPS_STATE/pending/j.json" ] || { echo "FAIL approve left the pending"; fail=1; }

# the CLI forwards the timed form (real clock from here on)
ops_now() { date +%s; }
near() {  # label got want  (within 30 s)
  local d=$(( $2 - $3 )); [ "${d#-}" -le 30 ] || { echo "FAIL $1: got $2, want about $3"; fail=1; }
}
cli() { bash "$CLI" "$@"; }
fresh; cli answer j snooze:2h; eq "cli snooze:2h rc" "$?" "0"; near "cli snooze:2h" "$(snz j)" "$(( $(date +%s) + 7200 ))"
fresh; cli answer j snooze:45m; near "cli snooze:45m" "$(snz j)" "$(( $(date +%s) + 2700 ))"
fresh; cli answer j snooze; eq "cli plain snooze rc" "$?" "0"; near "cli plain snooze" "$(snz j)" "$(( $(date +%s) + 86400 ))"
fresh; cli answer j snooze:30d; near "cli cap" "$(snz j)" "$(( $(date +%s) + 604800 ))"
fresh; cli answer j snooze:5x 2>/dev/null; rc=$?; [ "$rc" -ne 0 ] || { echo "FAIL cli accepted snooze:5x"; fail=1; }
eq "cli bad duration leaves the ask" "$(snz j)" "0"
fresh; cli answer j snooze: 2>/dev/null; rc=$?; [ "$rc" -ne 0 ] || { echo "FAIL cli accepted 'snooze:'"; fail=1; }
fresh; cli answer j nap 2>/dev/null; rc=$?; eq "cli unknown answer rc" "$rc" "2"
usage="$(cli answer j nap 2>&1)"
case $usage in *"snooze[:<N>m|h|d]"*) ;; *) echo "FAIL the usage line does not show snooze[:<N>m|h|d]"; fail=1 ;; esac
exit "$fail"
