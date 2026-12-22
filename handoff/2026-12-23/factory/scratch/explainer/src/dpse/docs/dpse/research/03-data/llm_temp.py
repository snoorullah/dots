#!/usr/bin/env python3
"""llm — one-shot local model call via Ollama. Stdin (optional) is appended to the prompt.

  llm "write a PriorityClass named x"            # draft (default model)
  kubectl get pods -A | llm sum "not-Ready pods and why"
  llm -m qwen3.5:27b "..."                       # reasoning model
Env: LLM_MODEL, LLM_REASON_MODEL, LLM_CTX.
"""
import json, os, sys, urllib.request

FAST = os.environ.get("LLM_MODEL", "qwen3-coder:30b")
REASON = os.environ.get("LLM_REASON_MODEL", "qwen3.6:27b-coding")
SUM_SYS = ("Summarize the input for an engineer who will act on it. Answer the question asked; "
           "quote exact names, errors and numbers; say 'not in input' rather than guess. Max 25 lines.")

args, model, system = sys.argv[1:], FAST, None
if args[:1] == ["-m"]:
    model, args = args[1], args[2:]
elif args[:1] == ["-r"]:
    model, args = REASON, args[1:]
if args[:1] == ["sum"]:
    system, args = SUM_SYS, args[1:]
prompt = " ".join(args)
if not sys.stdin.isatty():
    data = sys.stdin.read()
    if data:
        prompt = f"{prompt}\n\n<input>\n{data}\n</input>"
if not prompt.strip():
    sys.exit(__doc__)

body = {"model": model, "prompt": prompt, "stream": False, "think": False,
        "options": {"temperature": float(os.environ.get("LLM_TEMP", "0.2")), "num_ctx": int(os.environ.get("LLM_CTX", "32768"))}}
if system:
    body["system"] = system
req = urllib.request.Request("http://localhost:11434/api/generate", json.dumps(body).encode(),
                             {"Content-Type": "application/json"})
try:
    print(json.load(urllib.request.urlopen(req, timeout=900))["response"].strip())
except Exception as e:
    sys.exit(f"llm: {model} failed: {e}")
