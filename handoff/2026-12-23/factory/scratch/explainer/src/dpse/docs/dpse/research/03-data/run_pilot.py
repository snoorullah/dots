#!/usr/bin/env python3
"""Run the decomposition pilot via the `llm` CLI (local Ollama only).
usage: run_pilot.py requests.json out.jsonl model_flag(or -) n_runs
"""
import json, subprocess, sys, time
reqs = json.load(open(sys.argv[1])); out = sys.argv[2]; model = sys.argv[3]; n = int(sys.argv[4])
PROMPT = open(__file__.replace("run_pilot.py", "prompt.txt")).read()
done = set()
try:
    for l in open(out):
        d = json.loads(l); done.add((d["req"], d["model"], d["run"]))
except FileNotFoundError:
    pass
import os
cmd = [os.environ.get("LLM_BIN", "llm")] + ([] if model == "-" else ["-m", model])
mname = (os.environ.get("MNAME") or ("qwen3-coder:30b" if model == "-" else model))
with open(out, "a") as f:
    for r in reqs:
        for k in range(n):
            if (r["id"], mname, k) in done: continue
            t = time.time()
            p = subprocess.run(cmd + [PROMPT.replace("{{REQUEST}}", r["text"])], capture_output=True, text=True, timeout=300, stdin=subprocess.DEVNULL)
            f.write(json.dumps({"req": r["id"], "model": mname, "run": k, "secs": round(time.time()-t, 1),
                                "raw": p.stdout, "rc": p.returncode}) + "\n"); f.flush()
