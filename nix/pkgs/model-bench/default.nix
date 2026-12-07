# model-bench: the local-model eval harness. Pure stdlib python plus git; nvidia-smi comes from the
# system (it ships with the driver, not with nixpkgs). Tasks and matrix.toml travel with the source.
{ python3, writeShellApplication, git }:
writeShellApplication {
  name = "model-bench";
  runtimeInputs = [ python3 git ];
  text = ''
    export PYTHONPATH="${./.}:''${PYTHONPATH:-}"
    exec python -m model_bench "$@"
  '';
}
