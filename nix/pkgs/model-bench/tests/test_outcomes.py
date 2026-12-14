"""The outcome log and `model-bench delegate-result`: what happened to each delegate diff. No model, no network."""
import json
import os
import subprocess
import time
import unittest
from unittest import mock

from model_bench import cli, outcomes as oc
from tests.helpers import tmpdir

NOW = 1_765_713_600           # 2026-12-14T12:00:00Z
SHA = "3f2a" * 10
DIFF = "diff --git a/a.txt b/a.txt\n--- a/a.txt\n+++ b/a.txt\n@@ -1 +1 @@\n-one\n+two\n"


def run_row(run_id, ago_h, diff=None, files=("a.txt",), status="pass", **extra):
    ts = NOW - int(ago_h * 3600)
    r = {"kind": "delegate", "run_id": run_id, "job_id": "job-" + run_id,
         "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(ts)),
         "outcome": {"status": status, "files": list(files)}, "artifacts": {"diff": str(diff)} if diff else {}}
    r.update(extra)
    return r


def row(**kw):
    base = {"v": 1, "run_id": "r1", "job_id": "job-r1", "disposition": "applied", "ts": NOW, "by": "cli"}
    base.update(kw)
    return base


def git(repo, *args):
    """One git command in `repo`, signed as t@localhost; returns stripped stdout."""
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@localhost", "-c", "commit.gpgsign=false", *args],
                          cwd=repo, check=True, capture_output=True, text=True).stdout.strip()


def live_row(run_id, ago_s=3600, diff=None, files=("a.txt",)):
    """A delegate run whose ts is `ago_s` seconds before real now (the git scan tests need real timestamps, not the fixed NOW)."""
    ts = int(time.time()) - ago_s
    return {"kind": "delegate", "run_id": run_id, "job_id": "job-" + run_id,
            "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(ts)),
            "outcome": {"status": "pass", "files": list(files)},
            "artifacts": {"diff": str(diff)} if diff else {}}


class Rows(unittest.TestCase):
    def test_a_valid_row_passes_and_bad_ones_name_the_problem(self):
        oc.validate_row(row(applied_patch_sha=SHA, edited_lines=4, escalated_to="qwen3.6-27b-coding", commit="abc1234"))
        for bad, needle in ((row(prompt="x"), "unknown key"), (row(commit=None), "null"), (row(disposition="merged"), "disposition"),
                            (row(escalated_to="has space"), "escalated_to"), (row(by="me"), "by"), (row(edited_lines=-1), "edited_lines"),
                            (row(applied_patch_sha="zz"), "applied_patch_sha")):
            with self.assertRaisesRegex(oc.OutcomeError, needle):
                oc.validate_row(bad)

    def test_append_and_read_round_trip_and_a_corrupt_line_is_skipped(self):
        p = tmpdir() / "o.jsonl"
        self.assertEqual(oc.read_outcomes(p), [])
        oc.append_outcome(p, row(run_id="a"))
        with open(p, "a") as fh:
            fh.write("not json\n")
        oc.append_outcome(p, row(run_id="b", disposition="discarded"))
        self.assertEqual([r["run_id"] for r in oc.read_outcomes(p)], ["a", "b"])
        with self.assertRaises(oc.OutcomeError):
            oc.append_outcome(p, row(disposition="nope"))
        self.assertEqual(len(oc.read_outcomes(p)), 2)

    def test_latest_by_run_keeps_the_last_row(self):
        got = oc.latest_by_run([row(disposition="applied", ts=1), row(disposition="edited", ts=2), row(run_id="r2")])
        self.assertEqual((got["r1"]["disposition"], got["r2"]["disposition"]), ("edited", "applied"))


class Results(unittest.TestCase):
    def setUp(self):
        self.tmp = tmpdir()
        self.runs, self.out = self.tmp / "runs.jsonl", self.tmp / "o.jsonl"
        self.diff = self.tmp / "diff.patch"
        self.diff.write_text(DIFF)

    def write_runs(self, *rows):
        self.runs.write_text("".join(json.dumps(r) + "\n" for r in rows))

    def test_patch_id_is_a_stable_40_hex(self):
        a = oc.patch_id(self.diff)
        self.assertRegex(a, r"^[0-9a-f]{40}$")
        other = self.tmp / "same.patch"
        other.write_text(DIFF.replace("a/a.txt", "a/a.txt"))
        self.assertEqual(oc.patch_id(other), a)
        self.assertIsNone(oc.patch_id(self.tmp / "missing"))

    def test_an_unknown_run_is_refused_and_edited_carries_lines_and_patch_sha(self):
        self.write_runs(run_row("r1", 1, self.diff))
        with self.assertRaisesRegex(oc.OutcomeError, "no delegate run"):
            oc.record_result("nope", "applied", runs_path=self.runs, out_path=self.out)
        r = oc.record_result("r1", "edited", runs_path=self.runs, out_path=self.out, edited_lines=3, escalated_to="m-1", now=NOW)
        self.assertEqual((r["job_id"], r["disposition"], r["edited_lines"], r["escalated_to"], r["by"]), ("job-r1", "edited", 3, "m-1", "cli"))
        self.assertEqual(r["applied_patch_sha"], oc.patch_id(self.diff))
        d = oc.record_result("r1", "discarded", runs_path=self.runs, out_path=self.out)
        self.assertNotIn("applied_patch_sha", d)

    def test_aging_marks_only_old_open_jobs_and_is_idempotent(self):
        self.write_runs(run_row("old", 30, self.diff), run_row("young", 2, self.diff), run_row("done", 40, self.diff),
                        run_row("nodiff", 40, None, files=()), run_row("failed", 40, self.diff, status="fail_gate"))
        oc.append_outcome(self.out, row(run_id="done", job_id="job-done"))
        self.assertEqual(oc.age_open_jobs(runs_path=self.runs, out_path=self.out, now=NOW), 1)
        self.assertEqual(oc.age_open_jobs(runs_path=self.runs, out_path=self.out, now=NOW), 0)
        got = oc.latest_by_run(oc.read_outcomes(self.out))
        self.assertEqual((got["old"]["disposition"], got["old"]["by"]), ("unknown", "age"))
        self.assertNotIn("young", got)
        self.assertEqual(got["done"]["disposition"], "applied")


class Cli(unittest.TestCase):
    def test_delegate_result_and_age_through_the_cli(self):
        tmp = tmpdir()
        (tmp / "state").mkdir()
        (tmp / "state" / "runs.jsonl").write_text(json.dumps(run_row("r1", 1)) + "\n" + json.dumps(run_row("r2", 400)) + "\n")
        lines = []
        with mock.patch.dict(os.environ, {"MODEL_BENCH_STATE": str(tmp / "state")}):
            self.assertEqual(cli.main(["delegate-result", "r1", "discarded"], out=lines.append), 0, lines)
            self.assertEqual(cli.main(["delegate-result", "--age"], out=lines.append), 0, lines)
            self.assertEqual(cli.main(["delegate-result", "ghost", "applied"], out=lines.append), 2)
            with self.assertRaises(SystemExit):
                cli.main(["delegate-result"], out=lines.append)
        got = oc.latest_by_run(oc.read_outcomes(tmp / "state" / "delegate-outcomes.jsonl"))
        self.assertEqual((got["r1"]["disposition"], got["r2"]["disposition"]), ("discarded", "unknown"))


class ScanRepo(unittest.TestCase):
    def setUp(self):
        self.tmp = tmpdir()
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        git(self.repo, "init", "-q", "-b", "main")
        (self.repo / "a.txt").write_text("one\n")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "base")
        self.runs, self.out = self.tmp / "runs.jsonl", self.tmp / "o.jsonl"

    def write_runs(self, *rows):
        self.runs.write_text("".join(json.dumps(r) + "\n" for r in rows))

    def scan(self):
        return oc.scan_repo(self.repo, runs_path=self.runs, out_path=self.out, now=time.time())

    def test_a_trailer_commit_is_found_and_recorded_applied(self):
        (self.repo / "a.txt").write_text("two\n")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "fix\n\nDelegated-by: model-bench r1 (some-model)\n")
        sha = git(self.repo, "rev-parse", "HEAD")
        self.write_runs(live_row("r1"))
        self.assertEqual(self.scan(), 1)
        got = oc.latest_by_run(oc.read_outcomes(self.out))["r1"]
        self.assertEqual((got["disposition"], got["by"], got["commit"]), ("applied", "scan", sha))
        self.assertNotIn("applied_patch_sha", got)

    def test_an_unedited_patch_is_found_by_patch_id(self):
        diff = self.tmp / "diff.patch"
        (self.repo / "a.txt").write_text("two\n")
        diff.write_text(git(self.repo, "diff"))          # taken BEFORE the commit, from the working tree change
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "plain fix, no trailer")
        self.write_runs(live_row("r1", diff=diff))
        self.assertEqual(self.scan(), 1)
        got = oc.latest_by_run(oc.read_outcomes(self.out))["r1"]
        self.assertEqual((got["disposition"], got["by"]), ("applied", "scan"))
        self.assertRegex(got["commit"], r"^[0-9a-f]{40}$")
        self.assertEqual(got["applied_patch_sha"], oc.patch_id(diff))

    def test_an_edited_commit_is_not_matched(self):
        diff = self.tmp / "diff.patch"
        diff.write_text(DIFF)                            # one -> two ...
        (self.repo / "a.txt").write_text("three\n")      # ... but the commit says three: edited, different patch-id
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "other change")
        self.write_runs(live_row("r1", diff=diff))
        self.assertEqual(self.scan(), 0)
        self.assertEqual(oc.read_outcomes(self.out), [])

    def test_a_second_scan_writes_zero(self):
        (self.repo / "a.txt").write_text("two\n")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "Delegated-by: model-bench r1\n")
        self.write_runs(live_row("r1"))
        self.assertEqual(self.scan(), 1)
        self.assertEqual(self.scan(), 0)
        self.assertEqual(len(oc.read_outcomes(self.out)), 1)

    def test_the_cli_scan_option(self):
        (self.repo / "a.txt").write_text("two\n")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "Delegated-by: model-bench r1\n")
        state = self.tmp / "state"
        state.mkdir()
        (state / "runs.jsonl").write_text(json.dumps(live_row("r1")) + "\n")
        lines = []
        with mock.patch.dict(os.environ, {"MODEL_BENCH_STATE": str(state)}):
            self.assertEqual(cli.main(["delegate-result", "--scan", str(self.repo)], out=lines.append), 0, lines)
        self.assertIn("scanned: 1 applied", lines)
        got = oc.latest_by_run(oc.read_outcomes(state / "delegate-outcomes.jsonl"))
        self.assertEqual((got["r1"]["disposition"], got["r1"]["by"]), ("applied", "scan"))


if __name__ == "__main__":
    unittest.main()
