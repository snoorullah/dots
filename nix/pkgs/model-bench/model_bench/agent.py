"""Agent adapters: render the launch argv, prepare per-run config, count turns, classify the transcript.

Flags in matrix.toml come from the installed tools' own --help (pi 0.85.1, Claude Code 2.1.289):
  pi    --mode json  --print  --no-session  --provider  --model  --no-approve  --no-extensions
        --no-skills  --no-prompt-templates  --no-context-files  --offline  --tools
        (no --max-turns exists: the harness counts `turn_start` events and kills the process group)
        PI_CODING_AGENT_DIR points pi at a per-run models.json that holds the local endpoint and
        samplingParams (documented in pi's docs/models.md "Sampling Parameters").
  claude --bare (skips hooks, plugins, CLAUDE.md, keychain)  -p  --output-format stream-json
        --verbose (required by stream-json under -p, seen as an error without it)
        --no-session-persistence  --model  --permission-mode dontAsk  --allowedTools
        (no --max-turns exists in --help: the harness counts distinct assistant message ids)
        ANTHROPIC_BASE_URL + ANTHROPIC_API_KEY route it to the local endpoint (--bare accepts only
        ANTHROPIC_API_KEY, per its help text).
"""
import json
import string
from pathlib import Path
from typing import Callable, Dict, List, Optional


def render(argv: List[str], ctx: Dict[str, str]) -> List[str]:
    return [string.Formatter().vformat(a, (), ctx) for a in argv]


def prepare(kind: str, agent_dir: Path, endpoint: str, model_name: str, sampling: dict) -> None:
    """Per-run config the agent reads. Only pi needs a file; the rest rides on argv and env."""
    agent_dir.mkdir(parents=True, exist_ok=True)
    if kind == "pi":
        (agent_dir / "models.json").write_text(json.dumps({"providers": {"bench": {
            "baseUrl": endpoint.rstrip("/") + "/v1", "api": "openai-completions", "apiKey": "bench",
            "compat": {"supportsDeveloperRole": False, "supportsReasoningEffort": False},
            "models": [{"id": model_name, "contextWindow": 32768,
                        "samplingParams": {"temperature": sampling["temperature"], "seed": sampling["seed"]}}]}}}, indent=2))


class TurnCounter:
    """Feed it stdout lines; .turns is what the harness has seen; __call__ returns True once the
    agent has started more than max_turns turns (the caller then kills the process group)."""

    def __init__(self, kind: str, max_turns: int):
        self.kind, self.max_turns, self.turns, self._ids = kind, max_turns, 0, set()

    def __call__(self, line: str) -> bool:
        if self.kind == "none":
            return False
        try:
            j = json.loads(line)
        except ValueError:
            return False
        if self.kind == "pi-json" and j.get("type") == "turn_start":
            self.turns += 1
        elif self.kind == "claude-stream-json" and j.get("type") == "assistant":
            mid = (j.get("message") or {}).get("id")
            if mid is not None and mid not in self._ids:
                self._ids.add(mid)
                self.turns += 1
        return self.turns > self.max_turns


def transcript_error(kind: str, path: Path) -> Optional[str]:
    """Why the agent failed even though its process exited 0 (pi exits 0 on a connection error)."""
    last_err = None
    try:
        lines = path.read_text(errors="replace").splitlines()
    except OSError:
        return None
    for line in lines:
        try:
            j = json.loads(line)
        except ValueError:
            continue
        if kind == "pi-json" and j.get("type") == "turn_end":
            m = j.get("message") or {}
            last_err = m.get("errorMessage") or "stopReason=error" if m.get("stopReason") == "error" else None
        elif kind == "claude-stream-json" and j.get("type") == "result":
            last_err = (j.get("result") or "is_error") if j.get("is_error") else None
    return last_err


def api_retries(path: Path) -> int:
    """Claude Code emits a `system/api_retry` event per failed request (seen against a dead endpoint:
    up to 10 with growing delays). Counting them tells a dead endpoint from a slow model."""
    try:
        return sum('"api_retry"' in line for line in path.read_text(errors="replace").splitlines())
    except OSError:
        return 0
