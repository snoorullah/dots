"""The OpenRouter runtime in the matrix and in preflight (T36-T39, P1-P4).

A remote cell declares its pin (endpoint_tag, price) and its privacy `lane`; preflight for it reads no disk, no GPU and no model
file, and the company lane refuses (never falls back) whatever cannot be shown to be zero-data-retention.
"""
import json
import os
import shutil
import unittest
from pathlib import Path
from unittest import mock

from model_bench import cli, matrix as M, preflight, record
from model_bench.matrix import Lane
from tests.helpers import make_repo, make_task, tmpdir
from tests.or_helpers import KEY_ENV, FakeOpenRouter, make_key, or_matrix_text
from tests.test_matrix import load_text

UP = "https://openrouter.ai/api"


def load(models=None, **kw):
    return load_text(or_matrix_text(UP, models, **kw).replace("insecure_upstream = true\n", ""))


class MatrixShape(unittest.TestCase):
    def test_a_complete_openrouter_cell_loads_with_its_lane_as_an_enum(self):
        m = load([{"lane": "public"}, {"id": "co", "lane": "company", "name": "stub/zdr-model"}])
        cells = M.expand(m)
        self.assertEqual([c.lane for c in cells], [Lane.PUBLIC, Lane.COMPANY])
        self.assertEqual(cells[0].runtime["kind"], "openrouter")
        self.assertIsInstance(cells[0].lane, Lane)

    def test_a_local_cell_has_no_lane(self):
        from tests.test_matrix import BASE
        self.assertTrue(all(c.lane is None for c in M.expand(load_text(BASE))))

    # T36
    def test_matrix_openrouter_requires_upstream_key_env_and_endpoint_tag(self):
        base = or_matrix_text(UP).replace("insecure_upstream = true\n", "")
        M_ = lambda t: load_text(t)
        self.assertTrue(M_(base))
        for name, text in (("upstream", base.replace(f'upstream = "{UP}"\n', "")),
                           ("key_env", base.replace(f'key_env = "{KEY_ENV}"\n', "")),
                           ("endpoint_tag", base.replace('endpoint_tag = { openrouter = "siliconflow/fp8" }\n', ""))):
            with self.subTest(missing=name):
                with self.assertRaises(M.MatrixError) as cm:
                    M_(text)
                self.assertIn(name, str(cm.exception))
        with self.assertRaises(M.MatrixError) as cm:
            M_(base.replace('health = "/v1/models"', 'health = "/v1/models"\nlaunch = ["curl", "x"]'))
        self.assertIn("launch", str(cm.exception))

    def test_an_endpoint_tag_must_be_a_provider_slug(self):
        for bad in ("", "Has Space", "../x", "a//b", "UPPER/fp8"):
            with self.subTest(tag=bad):
                with self.assertRaises(M.MatrixError):
                    load([{"tag": bad}])

    # T37
    def test_matrix_key_env_is_a_name_not_a_value(self):
        for bad in ("sk-or-v1-abcdef0123456789", "lowercase_name", "HAS SPACE_KEY_FILE", "MODEL_BENCH_OPENROUTER_KEY"):
            with self.subTest(key_env=bad):
                with self.assertRaises(M.MatrixError) as cm:
                    load_text(or_matrix_text(UP).replace(f'key_env = "{KEY_ENV}"', f'key_env = "{bad}"').replace("insecure_upstream = true\n", ""))
                self.assertIn("key_env", str(cm.exception))
                self.assertNotIn("sk-or-v1-abcdef0123456789", str(cm.exception))

    # P1
    def test_matrix_requires_lane(self):
        with self.assertRaises(M.MatrixError) as cm:
            load([{"lane": None}])
        self.assertIn("lane", str(cm.exception))
        for bad in ("private", "PUBLIC", ""):
            with self.subTest(lane=bad):
                with self.assertRaises(M.MatrixError):
                    load([{"lane": bad}])

    def test_the_company_lane_cannot_name_a_free_model(self):
        with self.assertRaises(M.MatrixError) as cm:
            load([{"lane": "company", "name": "stub/model:free"}])
        self.assertIn("free", str(cm.exception))
        self.assertTrue(load([{"lane": "public", "name": "stub/model:free", "price": None}]))

    def test_a_paid_model_needs_its_price_a_free_one_does_not(self):
        with self.assertRaises(M.MatrixError) as cm:
            load([{"price": None}])
        self.assertIn("price_per_m", str(cm.exception))
        for bad in ({"prompt": -1, "completion": 1}, {"prompt": "x", "completion": 1}):
            with self.subTest(price=bad):
                with self.assertRaises(M.MatrixError):
                    load([{"price": bad}])

    def test_the_upstream_is_https_and_the_insecure_flag_is_loopback_only(self):
        with self.assertRaises(M.MatrixError):
            load_text(or_matrix_text("http://example.org/api"))
        with self.assertRaises(M.MatrixError):
            load_text(or_matrix_text("http://127.0.0.1:9/api").replace("insecure_upstream = true\n", ""))
        self.assertTrue(load_text(or_matrix_text("http://127.0.0.1:9/api")))

    def test_the_shipped_matrix_loads_and_never_sets_the_insecure_flag(self):
        p = Path(M.__file__).resolve().parent.parent / "matrix.toml"
        self.assertNotIn("insecure_upstream", p.read_text())
        self.assertTrue(M.load_matrix(p))


def facts(**kw) -> preflight.RemoteFacts:
    base = dict(lane=Lane.PUBLIC, free=False, pin_tag="siliconflow/fp8", quant="fp8", key_problem=None, key_limit_remaining=5.0,
                endpoints=[{"tag": "siliconflow/fp8", "quantization": "fp8"}], zdr_tags={"siliconflow/fp8"}, sandbox=[])
    base.update(kw)
    return preflight.RemoteFacts(**base)


class RemotePreflightDecision(unittest.TestCase):
    def test_a_good_pin_is_ok_and_needs_no_disk_gpu_or_model_size(self):
        ok, why = preflight.decide_remote(facts())
        self.assertEqual((ok, why), (True, []))
        import inspect
        self.assertEqual(set(inspect.signature(preflight.decide_remote).parameters), {"f"}, "no readings, no model size: nothing local")

    def test_sandbox_key_credit_and_pin_problems_each_refuse_with_a_reason(self):
        for kw, word in ((dict(sandbox=["sandbox unusable: x"]), "sandbox"), (dict(key_problem="key file is visible"), "key file"),
                         (dict(key_limit_remaining=0.0), "credit"), (dict(endpoints=None), "unmeasured"),
                         (dict(endpoints=[{"tag": "other/fp8", "quantization": "fp8"}]), "siliconflow/fp8"),
                         (dict(endpoints=[{"tag": "siliconflow/fp8", "quantization": "bf16"}]), "quantization")):
            with self.subTest(**{k: v for k, v in kw.items()}):
                ok, why = preflight.decide_remote(facts(**kw))
                self.assertFalse(ok)
                self.assertTrue(any(word in w for w in why), why)

    # P3
    def test_company_lane_refuses_free_and_non_zdr_pin(self):
        co = dict(lane=Lane.COMPANY)
        self.assertEqual(preflight.decide_remote(facts(**co)), (True, []))
        for kw in (dict(free=True), dict(zdr_tags={"someone/else"}), dict(zdr_tags=set()), dict(zdr_tags=None)):
            with self.subTest(**kw):
                ok, why = preflight.decide_remote(facts(**co, **kw))
                self.assertFalse(ok)
                self.assertTrue(all(w.startswith("privacy:") for w in why) and why, why)

    def test_the_public_lane_does_not_ask_for_the_zdr_list(self):
        self.assertEqual(preflight.decide_remote(facts(zdr_tags=None)), (True, []))
        self.assertEqual(preflight.decide_remote(facts(free=True)), (True, []))


class RemoteRun(unittest.TestCase):
    """The real CLI, runner, sandbox and bridge against the OpenRouter stub; fake agent; no network."""

    def setUp(self):
        self.tmp = tmpdir()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.repo, self.base, self.ref = make_repo(self.tmp)
        self.task_dir = make_task(self.tmp, self.repo, self.base, self.ref, timeout_s=20, max_turns=10)
        self.keyfile, self.key = make_key(self.tmp)
        env = {"MODEL_BENCH_STATE": str(self.tmp / "state"), "MODEL_BENCH_PUBLIC_TASKS": str(self.tmp / "tasks"),
               "MODEL_BENCH_PRIVATE_TASKS": str(self.tmp / "none"), KEY_ENV: str(self.keyfile)}
        p = mock.patch.dict(os.environ, env)
        p.start()
        self.addCleanup(p.stop)
        self.lines = []

    def fake(self, **kw):
        f = FakeOpenRouter(self.tmp, **kw)
        self.addCleanup(f.stop)
        return f

    def run_bench(self, fake, models=None, agents=None, probe=None, cells=None):
        mf = self.tmp / "matrix.toml"
        agents = agents or [{"mode": "reference", "extra": f'"--patch", "{self.task_dir / "reference.patch"}", "--hit", ', "tasks": str(self.tmp / "tasks")}]
        mf.write_text(or_matrix_text(fake.upstream, models, agents))
        probe = probe or NoLocalReadings()
        rc = cli.main(["run", "--matrix", str(mf), "--repeat", "1", *(["--cells", *cells] if cells else [])], probe=probe, out=self.lines.append)
        return rc, record.read_records(self.tmp / "state" / "runs.jsonl"), probe

    # T38
    def test_remote_preflight_skips_gpu_and_disk_checks(self):
        rc, recs, probe = self.run_bench(self.fake())
        self.assertEqual(rc, 0, self.lines)
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "pass", r)
        self.assertEqual(probe.touched, [], "no disk, RAM, VRAM or GPU reading was taken for a remote cell")
        self.assertTrue(r["preflight"]["ok"])
        self.assertEqual(r["stack"]["runtime"]["kind"], "openrouter")
        self.assertEqual(r["stack"]["runtime"]["endpoint_tag"], "siliconflow/fp8")
        self.assertEqual(r["stack"]["lane"], "public")
        for k in ("model_load_s", "peak_vram_mib", "probe_source", "probe_tokens_per_s"):
            self.assertNotIn(k, r["metrics"])
        self.assertNotIn("vet", r["stack"])

    # T39
    def test_remote_cell_does_not_wait_for_vram_to_settle(self):
        models = [{"id": "m-one"}, {"id": "m-two"}]
        with mock.patch.object(cli.Bench, "_settle", side_effect=AssertionError("a remote cell must not wait for VRAM")):
            rc, recs, probe = self.run_bench(self.fake(), models)
        self.assertEqual([r["outcome"]["status"] for r in recs], ["pass", "pass"], self.lines)
        self.assertEqual(probe.touched, [])

    def test_the_agent_reached_upstream_through_the_bridge_with_the_pinned_cell_only(self):
        f = self.fake()
        self.run_bench(f)
        posts = [(r["method"], r["path"]) for r in f.received() if r["method"] == "POST"]
        self.assertEqual(posts, [("POST", "/api/v1/chat/completions")])

    def test_the_runner_pins_each_run_with_its_own_session_and_records_the_shape(self):
        f = self.fake()
        rc, recs, _ = self.run_bench(f, [{"id": "m-one"}, {"id": "m-two"}])
        sent = [json.loads(r["body"]) for r in f.received() if r["method"] == "POST"]
        self.assertEqual(len(sent), 2)
        self.assertEqual(sent[0]["provider"]["only"], ["siliconflow/fp8"])
        self.assertNotEqual(sent[0]["session_id"], sent[1]["session_id"])
        self.assertEqual({s["session_id"] for s in sent}, {f"mb-{r['run_id']}" for r in recs})
        self.assertEqual(sent[0]["max_tokens"], 25, "the fake agent asked for 25: under the clamp, so kept")
        shape = json.loads(Path(recs[0]["artifacts"]["shape"]).read_text())
        self.assertEqual((shape["pin"], shape["lane"], shape["session_id"]), ("siliconflow/fp8", "public", f"mb-{recs[0]['run_id']}"))
        self.assertEqual(recs[0]["stack"]["sampling"]["in_effect"], {"temperature": 0, "seed_supported": False})

    def test_the_seed_is_sent_only_where_the_pinned_endpoint_lists_it(self):
        f = self.fake(endpoints=[{"tag": "siliconflow/fp8", "quantization": "fp8", "supported_parameters": ["seed", "tools"]}])
        rc, recs, _ = self.run_bench(f)
        (sent,) = [json.loads(r["body"]) for r in f.received() if r["method"] == "POST"]
        self.assertEqual(sent["seed"], 42)
        self.assertEqual(recs[0]["stack"]["sampling"]["in_effect"], {"temperature": 0, "seed": 42, "seed_supported": True})

    # P4 and the pin check, through the runner: refused, nothing sent, nothing re-routed
    def test_company_lane_hard_fails_no_fallback(self):
        f = self.fake(zdr=["other/endpoint"])
        rc, recs, _ = self.run_bench(f, [{"lane": "company"}])
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "refused")
        self.assertFalse(r["preflight"]["ok"])
        self.assertTrue(any(w.startswith("privacy:") for w in r["preflight"]["reasons"]), r["preflight"])
        self.assertEqual([x for x in f.received() if x["method"] == "POST"], [], "never sent, never re-routed")

    def test_a_missing_pin_is_refused_and_nothing_runs(self):
        f = self.fake(endpoints=[{"tag": "elsewhere/fp8", "quantization": "fp8"}])
        rc, recs, _ = self.run_bench(f)
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertIn("siliconflow/fp8", " ".join(recs[0]["preflight"]["reasons"]))
        self.assertEqual([x for x in f.received() if x["method"] == "POST"], [])

    def test_a_key_file_the_sandbox_would_show_the_agent_is_refused(self):
        import tempfile
        d = Path(tempfile.mkdtemp(prefix="mb-visible-", dir="/var/tmp"))      # /var is a system dir: bound read-only INTO the sandbox
        self.addCleanup(shutil.rmtree, d, True)
        kf, _ = make_key(d)
        f = self.fake()
        with mock.patch.dict(os.environ, {KEY_ENV: str(kf)}):
            rc, recs, _ = self.run_bench(f)
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertIn("visible inside the sandbox", " ".join(recs[0]["preflight"]["reasons"]))
        self.assertEqual([x for x in f.received() if x["method"] == "POST"], [])

    # K4, integrated: the upstream echoes the key into a 200 body, the agent writes it to its transcript
    def test_a_key_found_in_run_artifacts_is_infra_error_key_leak_and_the_matrix_halts(self):
        f = self.fake(mode="echo-200")
        agents = [{"mode": "noop", "extra": '"--hit", "--print-response", ', "tasks": str(self.tmp / "tasks")}]
        rc, recs, _ = self.run_bench(f, [{"id": "m-one"}, {"id": "m-two"}], agents)
        self.assertEqual(len(recs), 1, "the second cell never ran: the matrix halted")
        r = recs[0]
        self.assertEqual(r["outcome"]["status"], "infra_error")
        self.assertIn("key_leak", r["outcome"]["reason"])
        self.assertNotIn(self.key, json.dumps(r), "the record names the file, never the key")
        self.assertNotEqual(rc, 0)
        self.assertTrue(any("HALT" in l for l in self.lines), self.lines)


class NoLocalReadings:
    """A probe that records every use: a remote cell must make none."""

    def __init__(self):
        self.touched = []

    def readings(self, *a, **k):
        self.touched.append("readings")
        raise AssertionError("a remote cell read the machine")

    def vram_used_mib(self):
        self.touched.append("vram_used_mib")
        raise AssertionError("a remote cell read VRAM")


if __name__ == "__main__":
    unittest.main()
