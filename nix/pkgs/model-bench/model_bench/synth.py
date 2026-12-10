"""`model-bench synth-bodies`: a deterministic series of request bodies shaped like a pi run, for the cache experiments (no model needed).

Turn n holds the whole of turn n-1 and appends one assistant tool call and its result, which is how a coding agent grows its
context. The first messages (a system prompt, the task, and a block of repository text) are the shared prefix, sized in
approximate tokens (4 characters each; the provider's own `prompt_tokens` is the real number and the replay prints it).
Different seeds give different prefixes, so one experiment arm never warms the cache of the next. Nothing here reads a model, a
repository or a key: the filler is generated from the seed alone.
"""
import json
import random
from typing import List

CHARS_PER_TOKEN = 4
RESULT_CHARS = 1200       # one tool result per turn: a file excerpt or a command's output
SYSTEM = ("You are a coding agent working in a repository. Use the tools to read files and run commands, make the smallest change "
          "that fixes the task, and stop when the task's check passes.")
TOOLS = [{"type": "function", "function": {"name": "bash", "description": "Run a shell command.",
                                           "parameters": {"type": "object", "properties": {"command": {"type": "string"}}, "required": ["command"]}}}]
_WORDS = ("alpha beta gamma delta value item list node path file line total count start end index offset width height label name "
          "parse format check range limit entry token state frame split merge write read open close build test fail pass skip "
          "input output error result cache query field table order group chunk batch stream window").split()


def _filler(rng: random.Random, chars: int) -> str:
    out, n = [], 0
    while n < chars:
        line = " ".join(rng.choice(_WORDS) + str(rng.randrange(1000)) for _ in range(9))
        out.append(line)
        n += len(line) + 1
    return "\n".join(out)


def build(spec: str, turns: int, prefix_tokens: int, seed: str = "0", max_tokens: int = 128) -> List[bytes]:
    """`turns` request bodies (bytes, ready to write as `NNNNNN.body`). The model name in them is a placeholder: the shaper replaces it."""
    if turns < 1 or prefix_tokens < 1:
        raise ValueError("turns and prefix_tokens must be >= 1")
    rng = random.Random(f"model-bench-synth:{seed}")
    head = f"Task:\n{spec}\n\nRepository notes:\n"
    context = head + _filler(rng, max(0, prefix_tokens * CHARS_PER_TOKEN - len(SYSTEM) - len(head)))
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": context}]
    bodies = []
    for turn in range(turns):
        bodies.append(json.dumps({"model": "local-model", "messages": messages, "tools": TOOLS, "stream": True,
                                  "stream_options": {"include_usage": True}, "max_tokens": max_tokens, "temperature": 0}, separators=(",", ":")).encode())
        call = f"call_{turn}"
        messages = [*messages,
                    {"role": "assistant", "content": None, "tool_calls": [{"id": call, "type": "function",
                                                                          "function": {"name": "bash", "arguments": json.dumps({"command": f"sed -n {turn * 40 + 1},{turn * 40 + 40}p src/file{turn}.py"})}}]},
                    {"role": "tool", "tool_call_id": call, "content": _filler(rng, RESULT_CHARS)}]
    return bodies
