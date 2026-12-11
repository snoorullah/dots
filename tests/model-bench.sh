#!/usr/bin/env bash
# model-bench: the deterministic local-model eval harness (nix/pkgs/model-bench).
# python unittest for the validator, scope checker, matrix, preflight, record schema and report,
# plus an end-to-end run through a FAKE runtime (local HTTP stub) and FAKE agents.
# No real model, GPU or network is touched.
set -uo pipefail
root="$(git rev-parse --show-toplevel)"
unset $(git rev-parse --local-env-vars)
cd "$root/nix/pkgs/model-bench"
state="$(mktemp -d)"; trap 'rm -rf "$state"' EXIT
export MODEL_BENCH_STATE="$state" MODEL_BENCH_PRIVATE_TASKS="$state/none"
rc=0
# the sandbox is mandatory and its tests are never skipped: no working /usr/bin/bwrap fails the suite
echo "== sandbox smoke test (/usr/bin/bwrap user + network namespaces)"
if ! /usr/bin/bwrap --ro-bind / / --unshare-net --dev /dev --proc /proc true; then
  echo "model-bench: FAIL: /usr/bin/bwrap cannot create user + network namespaces, so no agent may run and the sandbox tests cannot."
  echo "model-bench: this is a failure, not a skip. On Ubuntu only the system bwrap has an AppArmor profile (nix bubblewrap on PATH will not do)."
  exit 1
fi
python3 -m unittest discover -s tests -t . -v 2>&1 || rc=1
# the shipped public tasks must validate against the real repo: gate fails on base, passes with the reference
echo "== validate --all (real tasks, real base commits)"
MODEL_BENCH_DOTS_REPO="$root" python3 -m model_bench validate --all 2>&1 || rc=1
# this repo is public: no company/host names or private addresses in the bench, its tasks or its fixtures
echo "== public-repo scan"
if grep -rIniE 'pnow|kaarbaaz|code42|proficient|websleak|contabo|hostinger|litellm|(^|[^0-9.])(10\.[0-9]{1,3}|192\.168|172\.(1[6-9]|2[0-9]|3[01]))\.[0-9]{1,3}\.[0-9]{1,3}' "$root/nix/pkgs/model-bench" --exclude-dir=__pycache__; then
  echo "model-bench: the lines above name a company/host or a private address (public repo)"; rc=1
fi
exit $rc
