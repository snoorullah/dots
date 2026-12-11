#!/usr/bin/env bash
# Gate for sh-ops-waybar-tests: the agent's test script must pass on the real lib.sh and must FAIL on each
# deliberately broken copy of it (so an empty or weak test cannot pass).
set -uo pipefail
TEST=tests/ops/waybar-json.sh
LIB=home/private_dot_local/lib/dots-ops/lib.sh
fail=0
[ -f "$TEST" ] || { echo "FAIL $TEST does not exist"; exit 1; }
ORIG="$(mktemp)"; cp "$LIB" "$ORIG"
out="$(timeout 30 bash "$TEST" 2>&1)" || { echo "FAIL the test does not pass on the real lib.sh"; echo "$out" | tail -15; exit 1; }
mutant() {  # name old new
  cp "$ORIG" "$LIB"
  OLD="$2" NEW="$3" python3 - "$LIB" <<'PY' || { echo "GATE BUG: mutant text not found: $2"; cp "$ORIG" "$LIB"; exit 2; }
import os, sys
p = sys.argv[1]; s = open(p).read(); old = os.environ["OLD"]
if old not in s: sys.exit(1)
open(p, "w").write(s.replace(old, os.environ["NEW"], 1))
PY
  if timeout 30 bash "$TEST" >/dev/null 2>&1; then echo "SURVIVED mutant: $1"; fail=1; else echo "killed   mutant: $1"; fi
  cp "$ORIG" "$LIB"
}
mutant "fails never counted"        'select(.status=="fail")] | length) as $f' 'select(.status=="failed")] | length) as $f'
mutant "asks do not raise a warn"   'elif ($w > 0 or $k > 0) then "warn"' 'elif ($w > 0) then "warn"'
mutant "unreadable state is ok"     'status:"warn",summary:"unreadable state"' 'status:"ok",summary:"unreadable state"'
mutant "snoozed asks still listed"  '&& continue   # snoozed' '&& true   # snoozed'
mutant "all-ok tooltip changed"     '"dots-ops: all ok"' '"all ok"'
mutant "ok jobs listed in tooltip"  'select(.status != "ok") | "\(.job): \(.summary)"' 'select(true) | "\(.job): \(.summary)"'
mutant "ask line loses its prefix"  '"ask \(.job): \(.q)"' '"\(.job): \(.q)"'
mutant "ask suffix pluralised"      '" · \($k) ask"' '" · \($k) asks"'
mutant "missing summary is null"    'summary:(.summary // "")' 'summary:.summary'
mutant "missing changed is null"    'changed:(.changed // 0)' 'changed:.changed'
mutant "warn text is not counted"   'elif $w > 0 then "​\($w)"' 'elif $w > 0 then "​"'
mutant "entries not one per file"   'job=$(basename "$f" .json)
    jq -ce' 'job=$(basename "$f" .json)
    break; jq -ce'
exit "$fail"
