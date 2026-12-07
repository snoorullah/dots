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
python3 -m unittest discover -s tests -t . -v 2>&1
