"""Where things live. Every location can be moved with an environment variable (tests do)."""
import os
from pathlib import Path


def state_dir() -> Path:
    if os.environ.get("MODEL_BENCH_STATE"):
        return Path(os.environ["MODEL_BENCH_STATE"])
    base = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
    return Path(base) / "model-bench"


def default_ledger() -> Path:
    """The one spend ledger every dispatcher shares: under the user's state dir, whatever MODEL_BENCH_STATE says."""
    base = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
    return Path(base) / "model-bench" / "spend.jsonl"


def runs_file() -> Path:
    return state_dir() / "runs.jsonl"


def outcomes_file() -> Path:
    return state_dir() / "delegate-outcomes.jsonl"


def run_dir(run_id: str) -> Path:
    return state_dir() / "runs" / run_id


def work_dir() -> Path:
    return state_dir() / "work"


def public_tasks() -> Path:
    return Path(os.environ.get("MODEL_BENCH_PUBLIC_TASKS") or Path(__file__).resolve().parent.parent / "tasks")


def private_tasks() -> Path:
    if os.environ.get("MODEL_BENCH_PRIVATE_TASKS"):
        return Path(os.environ["MODEL_BENCH_PRIVATE_TASKS"])
    base = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    return Path(base) / "dots-work" / "model-bench" / "tasks"


def dots_repo() -> Path:
    """The `repo = "dots"` alias: the chezmoi source checkout, or MODEL_BENCH_DOTS_REPO."""
    if os.environ.get("MODEL_BENCH_DOTS_REPO"):
        return Path(os.environ["MODEL_BENCH_DOTS_REPO"])
    return Path(os.environ.get("XDG_DATA_HOME") or str(Path.home() / ".local" / "share")) / "chezmoi"


def default_matrix() -> Path:
    return Path(os.environ.get("MODEL_BENCH_MATRIX") or Path(__file__).resolve().parent.parent / "matrix.toml")
