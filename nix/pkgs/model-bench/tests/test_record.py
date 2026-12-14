import copy
import json
import unittest
from pathlib import Path

from model_bench import record as R
from tests.helpers import tmpdir


def good():
    return {
        "v": 1, "run_id": R.new_run_id(), "ts": "2026-12-08T10:00:00Z", "task_id": "t", "task_hash": "ab" * 32,
        "base": "a" * 40,
        "stack": {"model": "m", "quant": "Q4_K_M", "runtime": {"id": "r", "version": "1"}, "agent": {"id": "a", "version": "2"},
                  "config_hash": "cd" * 32},
        "env": {"load1": 0.4, "swap_used_mib": 0},
        "preflight": {"ok": True, "reasons": []},
        "outcome": {"status": "pass", "gates": [{"argv": ["true"], "exit": 0}], "scope_violations": [], "diff_lines": 2},
        "metrics": {"wall_s": 12.5, "turns": 3},
        "artifacts": {"diff": "/x/diff.patch"},
    }


class Schema(unittest.TestCase):
    def bad(self, mutate, needle):
        r = good()
        mutate(r)
        with self.assertRaisesRegex(R.RecordError, needle):
            R.validate_record(r)

    def test_good_record_passes(self):
        R.validate_record(good())

    def test_stack_vet_is_checked(self):
        ok = {"ok": True, "findings": [], "sha256": "ab" * 32}
        r = good()
        r["stack"]["vet"] = ok
        R.validate_record(r)
        self.bad(lambda r: r["stack"].update(vet={**ok, "findings": ["x"]}), "vet.ok")
        self.bad(lambda r: r["stack"].update(vet={"ok": False, "findings": [], "sha256": "ab" * 32}), "vet.ok")
        self.bad(lambda r: r["stack"].update(vet={"ok": True, "findings": []}), "stack.vet")

    def test_wrong_schema_version(self):
        self.bad(lambda r: r.update(v=2), "v")

    def test_missing_top_level_key(self):
        self.bad(lambda r: r.pop("env"), "env")

    def test_unknown_status(self):
        self.bad(lambda r: r["outcome"].update(status="great"), "status")

    def test_null_anywhere_is_rejected_because_absent_means_absent(self):
        self.bad(lambda r: r["metrics"].update(tokens_per_s=None), "null")
        self.bad(lambda r: r["env"].update(gpu=None), "null")

    def test_metric_must_be_a_non_negative_number(self):
        self.bad(lambda r: r["metrics"].update(wall_s="12"), "wall_s")
        self.bad(lambda r: r["metrics"].update(wall_s=-1), "wall_s")

    def test_pass_requires_every_gate_exit_zero(self):
        self.bad(lambda r: r["outcome"]["gates"].append({"argv": ["false"], "exit": 1}), "pass")

    def test_pass_forbids_scope_violations(self):
        self.bad(lambda r: r["outcome"].update(scope_violations=[{"kind": "forbidden", "path": "x"}]), "pass")

    def test_fail_scope_requires_a_violation(self):
        self.bad(lambda r: r["outcome"].update(status="fail_scope"), "fail_scope")

    def test_refused_requires_a_failed_preflight_with_reasons(self):
        def m(r):
            r["outcome"] = {"status": "refused", "gates": [], "scope_violations": [], "diff_lines": 0}
        self.bad(m, "refused")

    def test_run_id_is_unique_and_sortable(self):
        a, b = R.new_run_id(), R.new_run_id()
        self.assertNotEqual(a, b)
        self.assertRegex(a, r"^\d{8}T\d{6}Z-[0-9a-f]{8}$")


class JobFields(unittest.TestCase):
    def delegate_rec(self, **extra):
        r = good()
        r.update(kind="delegate", prompt_sha256="a" * 64, **extra)
        return r

    def test_all_job_fields_validate(self):
        R.validate_record(self.delegate_rec(job_id="job-20261214T000000Z-abcdef01", attempt=2, sess="s1", task_ref="TASK-2026-00001",
                                            task_kind="fix", queue_wait_s=1.5, route_reason_code="gpu_held"))

    def test_bad_job_fields_are_rejected(self):
        for k, v in (("route_reason_code", "nope"), ("task_kind", "bugfix"), ("attempt", 0), ("attempt", True), ("queue_wait_s", -1),
                     ("job_id", ""), ("task_ref", "has space"), ("sess", 3)):
            with self.assertRaises(R.RecordError, msg=f"{k}={v!r}"):
                R.validate_record(self.delegate_rec(**{k: v}))


class Store(unittest.TestCase):
    def test_append_is_one_json_line_and_reads_back(self):
        f = tmpdir() / "state" / "runs.jsonl"
        a, b = good(), good()
        R.append_record(f, a)
        R.append_record(f, b)
        self.assertEqual(len(f.read_text().splitlines()), 2)
        self.assertEqual([r["run_id"] for r in R.read_records(f)], [a["run_id"], b["run_id"]])

    def test_invalid_record_is_never_written(self):
        f = tmpdir() / "runs.jsonl"
        r = good()
        r["metrics"]["wall_s"] = None
        with self.assertRaises(R.RecordError):
            R.append_record(f, r)
        self.assertFalse(f.exists())

    def test_reader_skips_nothing_and_rejects_a_torn_line(self):
        f = tmpdir() / "runs.jsonl"
        R.append_record(f, good())
        f.write_text(f.read_text() + '{"v": 1, "tru')
        with self.assertRaisesRegex(R.RecordError, "line 2"):
            R.read_records(f)

    def test_missing_file_is_no_runs(self):
        self.assertEqual(R.read_records(tmpdir() / "nope.jsonl"), [])


if __name__ == "__main__":
    unittest.main()
