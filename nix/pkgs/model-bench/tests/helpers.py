"""Shared test fixtures: a throwaway git repo with a tiny python module and a failing test."""
import os
import shutil
import subprocess
import tempfile
import textwrap
from pathlib import Path

ENV = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
       "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@localhost",
       "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@localhost"}


def sh(args, cwd):
    return subprocess.run(args, cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def make_repo(root: Path) -> tuple:
    """A repo whose lib.py has a bug; returns (repo, base_sha, reference_patch_text)."""
    repo = root / "repo"
    repo.mkdir()
    sh(["git", "init", "-q", "-b", "main"], repo)
    (repo / "lib.py").write_text("def add(a, b):\n    return a - b\n")
    (repo / "README.md").write_text("demo\n")
    sh(["git", "add", "-A"], repo)
    sh(["git", "-c", "commit.gpgsign=false", "commit", "-q", "-m", "base"], repo)
    base = sh(["git", "rev-parse", "HEAD"], repo)
    ref = textwrap.dedent("""\
        diff --git a/lib.py b/lib.py
        --- a/lib.py
        +++ b/lib.py
        @@ -1,2 +1,2 @@
         def add(a, b):
        -    return a - b
        +    return a + b
        """)
    return repo, base, ref


OVERLAY_TEST = "import unittest\nfrom lib import add\n\n\nclass T(unittest.TestCase):\n    def test_add(self):\n        self.assertEqual(add(2, 3), 5)\n\n\nunittest.main()\n"


def make_task(root: Path, repo: Path, base_sha: str, ref: str, tid="demo-add", **over) -> Path:
    """tasks/<id>/{task.toml,reference.patch,overlay/check_add.py}; gate = python3 check_add.py."""
    d = root / "tasks" / tid
    shutil.rmtree(d, ignore_errors=True)
    (d / "overlay").mkdir(parents=True)
    (d / "overlay" / "check_add.py").write_text(OVERLAY_TEST)
    (d / "reference.patch").write_text(ref)
    fields = {
        "id": tid, "title": "Fix add", "repo": str(repo), "base": base_sha,
        "spec": "Fix lib.add so that check_add.py passes. Change only lib.py.",
        "allowed_paths": ["lib.py"], "forbidden_paths": [],
        "gate": [["python3", "check_add.py"]], "max_diff_lines": 10, "timeout_s": 60, "max_turns": 10,
        "tags": ["python", "edit"],
    }
    fields.update(over)
    import json
    lines = []
    for k, v in fields.items():
        lines.append(f"{k} = {json.dumps(v)}")  # JSON scalars/arrays are valid TOML here
    (d / "task.toml").write_text("\n".join(lines) + "\n")
    return d


def tmpdir():
    return Path(tempfile.mkdtemp(prefix="mb-test-"))
