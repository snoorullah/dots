"""Gate for py-bench-glob-semantics: the scope glob language, and which globs a task may declare."""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
PKG = "nix/pkgs/model-bench"
sys.path.insert(0, PKG)
from model_bench import scope, task  # noqa: E402

failed = 0


def eq(label, got, want):
    global failed
    if got != want:
        print(f"FAIL {label}: got {got!r}, want {want!r}")
        failed = 1


# (glob, path, matches?)
CASES = [
    # `**` as a whole segment is zero or more directories
    ("a/**/b.py", "a/b.py", True), ("a/**/b.py", "a/x/b.py", True), ("a/**/b.py", "a/x/y/b.py", True),
    ("a/**/b.py", "ab.py", False), ("a/**/b.py", "a/xb.py", False), ("a/**/b.py", "x/a/b.py", False),
    ("a/**/b.py", "a/x/c.py", False),
    ("**/b.py", "b.py", True), ("**/b.py", "x/b.py", True), ("**/b.py", "x/y/b.py", True),
    ("**/b.py", "xb.py", False), ("**/b.py", "x/yb.py", False),
    ("**/*.py", "m.py", True), ("**/*.py", "p/q/m.py", True), ("**/*.py", "m.pyc", False),
    ("a/**", "a/b.py", True), ("a/**", "a/x/y/b.py", True), ("a/**", "ab/b.py", False), ("a/**", "a", True),
    ("**", "anything/at/all.txt", True), ("**", "top", True),
    ("**/x/**", "x", True), ("**/x/**", "a/x", True), ("**/x/**", "a/x/b/c", True), ("**/x/**", "a/y/c", False),
    ("a/**/**/b", "a/b", True), ("a/**/**/b", "a/q/r/b", True),
    ("tests/**/fixtures/*.json", "tests/fixtures/a.json", True), ("tests/**/fixtures/*.json", "tests/a/b/fixtures/a.json", True),
    ("tests/**/fixtures/*.json", "tests/fixtures/sub/a.json", False),
    # `**` inside a segment is only `*`: it does not cross a slash
    ("a**b", "axxb", True), ("a**b", "a/b", False), ("a**b", "ab", True),
    ("src/**.py", "src/m.py", True), ("src/**.py", "src/p/m.py", False),
    # unchanged rules
    ("a/*.py", "a/b.py", True), ("a/*.py", "a/x/b.py", False), ("*", "a/b", False), ("*", "ab", True),
    ("lib?.py", "lib1.py", True), ("lib?.py", "lib/py", False), ("lib.py", "libXpy", False),
    ("a+b(1).py", "a+b(1).py", True), ("a+b(1).py", "aab(1).py", False),
    ("exact/file.txt", "exact/file.txt", True), ("exact/file.txt", "exact/file.txt2", False),
    ("check_*", "check_a.py", True), ("check_*", "x/check_a.py", False),
]
for glob, path, want in CASES:
    eq(f"matches({path!r}, [{glob!r}])", scope.matches(path, [glob]), want)

# check_scope end to end: forbidden wins, with a zero-directory `**` glob
r = scope.check_scope([("a/b.py", 1, 0, False)], ["**"], ["a/**/b.py"], 10)
eq("forbidden a/**/b.py hits a/b.py", [v["kind"] for v in r.violations], ["forbidden"])
r = scope.check_scope([("src/m.py", 1, 0, False), ("docs/x.md", 1, 0, False)], ["src/**/*.py"], [], 10)
eq("allowed src/**/*.py", [(v["kind"], v["path"]) for v in r.violations], [("outside_allowed", "docs/x.md")])

# load_task: which globs may a task declare
BASE = 'id = "t1"\ntitle = "t"\nrepo = "dots"\nbase = "%s"\nspec = "s"\nallowed_paths = %s\nforbidden_paths = %s\n' \
       'gate = [["true"]]\nmax_diff_lines = 5\ntimeout_s = 5\nmax_turns = 5\ntags = ["x"]\n'


def load(allowed, forbidden):
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        d = Path(tmp) / "t1"
        d.mkdir()
        q = lambda xs: "[" + ", ".join('"' + x.replace("\\", "\\\\") + '"' for x in xs) + "]"
        (d / "task.toml").write_text(BASE % ("a" * 40, q(allowed), q(forbidden)))
        try:
            task.load_task(d)
            return "ok"
        except task.TaskError:
            return "TaskError"


for allowed, forbidden, want in [
    (["a/b.py"], [], "ok"), (["a/**"], ["check_*", "tests/**"], "ok"), (["**/x.py"], ["**"], "ok"), (["a/**/b"], [], "ok"),
    (["..a/b"], [], "ok"), (["a..b/c"], [], "ok"), (["a/b..c"], [], "ok"),
    (["/etc/passwd"], [], "TaskError"), (["/**"], [], "TaskError"),
    (["../x"], [], "TaskError"), (["a/../b"], [], "TaskError"), (["a/.."], [], "TaskError"),
    ([""], [], "TaskError"), (["a/b.py", ""], [], "TaskError"),
    (["./a/b.py"], [], "TaskError"), (["a\\b.py"], [], "TaskError"),
    (["a/b.py"], ["/etc"], "TaskError"), (["a/b.py"], ["../.git/**"], "TaskError"), (["a/b.py"], ["./tests/**"], "TaskError"),
    (["a/b.py"], [""], "TaskError"), (["a/b.py"], ["x/../y"], "TaskError"),
]:
    eq(f"load_task allowed={allowed} forbidden={forbidden}", load(allowed, forbidden), want)

# every shipped task still loads
tasks = task.discover(Path(PKG) / "tasks", Path("/nonexistent"))
eq("shipped tasks load", len(tasks) >= 14, True)

# the harness' own tests still pass
for mod in ("tests.test_scope", "tests.test_task"):
    p = subprocess.run([sys.executable, "-B", "-m", "unittest", mod], cwd=PKG, capture_output=True, text=True)
    if p.returncode != 0:
        print(f"FAIL {mod}:\n{p.stderr[-800:]}")
        failed = 1
sys.exit(failed)
