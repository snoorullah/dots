#!/usr/bin/env bash
# Gate for py-categorize-tests: the agent's test file must pass on the real categorize.py and must FAIL
# on each deliberately broken copy of it (so an empty or weak test cannot pass).
set -uo pipefail
export PYTHONDONTWRITEBYTECODE=1
TEST=nix/pkgs/timetrack/tests/test_categorize.py
SRC=nix/pkgs/timetrack/timetrack/categorize.py
fail=0
[ -f "$TEST" ] || { echo "FAIL $TEST does not exist"; exit 1; }
ORIG="$(mktemp)"; cp "$SRC" "$ORIG"
python3 "$TEST" >/tmp/real.out 2>&1 || { echo "FAIL the test does not pass on the real categorize.py"; tail -20 /tmp/real.out; exit 1; }
n=$(grep -cE '^\s+def test_' "$TEST"); [ "$n" -ge 5 ] || { echo "FAIL fewer than 5 test methods ($n)"; exit 1; }
mutant() {  # name old new
  cp "$ORIG" "$SRC"
  OLD="$2" NEW="$3" python3 - "$SRC" <<'PY' || { echo "GATE BUG: mutant text not found: $2"; cp "$ORIG" "$SRC"; exit 2; }
import os, sys
p = sys.argv[1]; s = open(p).read(); old = os.environ["OLD"]
if old not in s: sys.exit(1)
open(p, "w").write(s.replace(old, os.environ["NEW"], 1))
PY
  if timeout 20 python3 "$TEST" >/dev/null 2>&1; then echo "SURVIVED mutant: $1"; fail=1; else echo "killed   mutant: $1"; fi
  cp "$ORIG" "$SRC"
}
mutant "case sensitive"        're.IGNORECASE' '0'
mutant "last rule wins"        'for r in rules:' 'for r in reversed(rules):'
mutant "title rule ignored"    '("match_title" in r and _hit(r["match_title"], title))' 'False'
mutant "app rule ignored"      '("match_app" in r and _hit(r["match_app"], app))' 'False'
mutant "domain checks the app" '_hit(r["match_domain"], domain)' '_hit(r["match_domain"], app)'
mutant "fallback renamed"      'UNCATEGORIZED = "Uncategorized"' 'UNCATEGORIZED = "Other"'
mutant "full match not search" 're.search(pattern, value, re.IGNORECASE)' 're.fullmatch(pattern, value, re.IGNORECASE)'
mutant "empty value matches"   'bool(value) and re.search(pattern, value, re.IGNORECASE) is not None' 're.search(pattern, value or "", re.IGNORECASE) is not None'
mutant "rules table renamed"   '.get("rule", [])' '.get("rules", [])'
exit "$fail"
