#!/usr/bin/env bash
# Gate for nix-adhanpy-meta: evaluates nix/pkgs/adhanpy.nix offline with stub arguments and checks the attributes it produces.
set -uo pipefail
out="$(nix eval --offline --impure --json --expr '
  let
    f = import ./nix/pkgs/adhanpy.nix;
    r = f {
      lib = { };
      fetchPypi = args: args // { stub = "fetchPypi"; };
      python3Packages = { buildPythonPackage = attrs: attrs; setuptools = "setuptools"; };
    };
  in {
    inherit (r) pname version pyproject pythonImportsCheck;
    build-system = r.build-system;
    src = r.src;
    meta = r.meta or null;
  }' 2>&1)" || { echo "FAIL the file does not evaluate:"; echo "$out" | tail -15; exit 1; }
fail=0
chk() {  # label jq-filter expected-json
  local got; got="$(jq -c "$2" <<< "$out")"
  if [ "$got" != "$3" ]; then echo "FAIL $1: got $got, want $3"; fail=1; fi
}
chk "meta.description"      '.meta.description'  '"Islamic prayer times calculation library"'
chk "meta.homepage"         '.meta.homepage'     '"https://pypi.org/project/adhanpy/"'
chk "meta has only the two keys" '.meta | keys'  '["description","homepage"]'
chk "pname unchanged"       '.pname'             '"adhanpy"'
chk "version unchanged"     '.version'           '"1.0.5"'
chk "pyproject unchanged"   '.pyproject'         'true'
chk "imports check unchanged" '.pythonImportsCheck' '["adhanpy"]'
chk "build-system unchanged" '."build-system"'   '["setuptools"]'
chk "src unchanged"         '[.src.pname, .src.version, .src.hash]' '["adhanpy","1.0.5","sha256-m2Zw+NVj1h1Pn95YEWXL5pLJF3ELaUy2teITD/yQJoA="]'
exit "$fail"
