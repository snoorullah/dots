"""Scope is enforced by the harness on the final diff, never by the prompt (R5)."""
import re
from dataclasses import dataclass, field
from functools import lru_cache
from typing import List, Sequence, Tuple


@lru_cache(maxsize=None)
def _compile(glob: str):
    out, i = [], 0
    while i < len(glob):
        c = glob[i]
        if glob.startswith("/**", i) and i + 3 == len(glob):
            out.append("(?:/.*)?")  # "a/**" is a/ and everything below it
            i += 3
            continue
        if glob.startswith("**", i):
            out.append(".*")
            i += 2
            continue
        out.append("[^/]*" if c == "*" else "[^/]" if c == "?" else re.escape(c))
        i += 1
    return re.compile("^" + "".join(out) + "$")


def matches(path: str, globs: Sequence[str]) -> bool:
    return any(_compile(g).match(path) for g in globs)


@dataclass
class ScopeResult:
    violations: List[dict] = field(default_factory=list)
    diff_lines: int = 0


def check_scope(changes: Sequence[Tuple[str, int, int, bool]], allowed: Sequence[str],
                forbidden: Sequence[str], max_lines: int) -> ScopeResult:
    """changes are (path, added, deleted, binary). Forbidden wins over allowed. A binary change is
    always a violation: its size cannot be counted, so it cannot be held to max_diff_lines."""
    r = ScopeResult()
    for path, a, d, binary in changes:
        r.diff_lines += a + d
        if binary:
            r.violations.append({"kind": "binary", "path": path})
        if matches(path, forbidden):
            r.violations.append({"kind": "forbidden", "path": path})
        elif not matches(path, allowed):
            r.violations.append({"kind": "outside_allowed", "path": path})
    if r.diff_lines > max_lines:
        r.violations.append({"kind": "too_many_lines", "lines": r.diff_lines, "max": max_lines})
    return r
