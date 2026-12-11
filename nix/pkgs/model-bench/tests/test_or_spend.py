"""The ledger inside the real bridge host and runner (L1-L6, T26, T28, T29, T31 end to end).

Upstream is the stub, the key a throwaway file, the clock the real one: no network, no real key, $0.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from model_bench import bridge, ledger as L
from model_bench.ledger import Ledger
from model_bench.sandbox import Sandbox
from tests.or_helpers import KEY_ENV, FakeOpenRouter, RemoteBenchCase, make_key, or_matrix_text, spend_args, spend_argv, write_shape
from tests.test_bridge import exchange, req

CHAT = json.dumps({"model": "m", "messages": [{"role": "user", "content": "x"}], "max_tokens": 25}).encode()
STREAM = json.dumps({"model": "m", "stream": True, "messages": [{"role": "user", "content": "x"}], "max_tokens": 25}).encode()
PRICE = dict(price_prompt=0.07, price_completion=0.28)


class SpendHost(unittest.TestCase):
    """One bridge host per test: its own stub, its own ledger, its own caps."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="mb-spend-"))
        cls.addClassCleanup(shutil.rmtree, cls.tmp, True)
        cls.keyfile, cls.key = make_key(cls.tmp)
        env = mock.patch.dict(os.environ, {KEY_ENV: str(cls.keyfile)})
        env.start()
        cls.addClassCleanup(env.stop)

    def host(self, mode="ok", fake_args=(), shape=None, **caps):
        d = Path(tempfile.mkdtemp(dir=self.tmp))
        self.d = d
        self.ledger_file = d / "spend.jsonl"
        fake = FakeOpenRouter(d, mode=mode, args=["--peek", self.ledger_file, *fake_args])
        self.addCleanup(fake.stop)
        self.fake = fake
        spend = spend_args(d, **caps)
        self.usage = spend["usage"]
        cm = Sandbox().bridge(d / "br", None, "openrouter", d / "bridge.jsonl", upstream=fake.upstream, key_env=KEY_ENV, insecure_upstream=True,
                              shape=write_shape(d, **(shape or {})), **spend)
        sock = cm.__enter__()
        self.addCleanup(cm.__exit__, None, None, None)
        self.led = Ledger(self.ledger_file)
        return sock

    def posts(self):
        return [r for r in self.fake.received() if r["method"] == "POST"]

    def usage_lines(self):
        return [json.loads(l) for l in self.usage.read_text().splitlines()] if self.usage.exists() else []

    def ledger_lines(self):
        return [json.loads(l) for l in self.ledger_file.read_text().splitlines()] if self.ledger_file.exists() else []

    # L1
    def test_reserve_written_before_send(self):
        sock = self.host()
        exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        (post,) = self.posts()
        seen = [json.loads(l) for l in post["peek"].splitlines()]
        self.assertEqual([l["t"] for l in seen], ["reserve"], "when the upstream got the request the ledger already held its reservation, and nothing else")
        self.assertGreater(seen[0]["usd"], 0)
        self.assertEqual(sorted(l["t"] for l in self.ledger_lines()), ["gen", "reserve", "settle"])
        self.assertEqual(seen[0]["req"], self.usage_lines()[0]["req"], "the usage line and the reservation are the same request")

    def test_nothing_is_sent_while_the_ledger_cannot_be_written(self):
        """Deterministic form of L1: hold the ledger's lock, as another dispatcher mid-write would. The host blocks in its reservation and
        the upstream hears nothing; only when the lock is released does the request go."""
        import fcntl
        import threading
        import time
        sock = self.host()
        self.ledger_file.touch()
        fd = os.open(self.ledger_file, os.O_RDWR)
        fcntl.flock(fd, fcntl.LOCK_EX)
        got = []
        t = threading.Thread(target=lambda: got.append(exchange(sock, req("POST", "/v1/chat/completions", CHAT))[0]))
        t.start()
        try:
            time.sleep(0.6)
            self.assertEqual(self.posts(), [], "the reservation could not be written, so the request was not sent")
        finally:
            os.close(fd)             # releases the lock
        t.join(20)
        self.assertEqual(got, [200])
        self.assertEqual(len(self.posts()), 1)

    def test_the_reservation_is_the_worst_case_of_the_body_that_was_sent(self):
        sock = self.host()
        exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        (post,) = self.posts()
        (res,) = [l for l in self.ledger_lines() if l["t"] == "reserve"]
        sent = json.loads(post["body"])
        self.assertEqual(res["body_bytes"], len(post["body"].encode()))
        self.assertEqual(res["max_tokens"], sent["max_tokens"])
        self.assertEqual(res["usd"], L.reservation_usd(res["body_bytes"], sent["max_tokens"], 0.07, 0.28, 1.10))

    def test_the_real_cost_settles_the_reservation(self):
        sock = self.host(fake_args=["--cost", "0.0042"])
        exchange(sock, req("POST", "/v1/chat/completions", STREAM))
        self.assertEqual(self.led.totals(), (0.0042, 0.0))
        (s,) = [l for l in self.ledger_lines() if l["t"] == "settle"]
        self.assertEqual((s["usd"], s["source"]), (0.0042, "usage"))

    # L3
    def test_aborted_stream_charged_at_reservation(self):
        sock = self.host("abort")
        try:
            exchange(sock, req("POST", "/v1/chat/completions", STREAM))
        except OSError:
            pass
        (res,) = [l for l in self.ledger_lines() if l["t"] == "reserve"]
        self.assertNotIn("settle", [l["t"] for l in self.ledger_lines()])
        self.assertEqual(self.led.totals(), (0.0, res["usd"]), "no usage ever came: the worst case stays charged")
        self.assertIn("gen", [l["t"] for l in self.ledger_lines()], "the generation id seen in the first chunk is kept for reconcile")

    def test_an_answer_without_a_cost_stays_charged_at_its_reservation(self):
        sock = self.host("no-cost")
        exchange(sock, req("POST", "/v1/chat/completions", STREAM))
        (res,) = [l for l in self.ledger_lines() if l["t"] == "reserve"]
        self.assertEqual(self.led.totals(), (0.0, res["usd"]))

    def test_a_mid_stream_error_stays_charged_at_its_reservation(self):
        sock = self.host("midstream-error")
        exchange(sock, req("POST", "/v1/chat/completions", STREAM))
        (res,) = [l for l in self.ledger_lines() if l["t"] == "reserve"]
        self.assertEqual(self.led.totals(), (0.0, res["usd"]))

    def test_a_4xx_the_upstream_refused_before_running_costs_nothing(self):
        sock = self.host("status", ["--status", "429", "--retry-after", "0"])
        exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertEqual(self.led.totals(), (0.0, 0.0))

    def test_a_5xx_may_have_been_billed_so_it_stays_charged(self):
        sock = self.host("status", ["--status", "502"])
        exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        (res,) = [l for l in self.ledger_lines() if l["t"] == "reserve"]
        self.assertEqual(self.led.totals(), (0.0, res["usd"]))

    def test_a_connection_that_never_opened_is_voided(self):
        sock = self.host()
        self.fake.stop()
        status, _, body, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertEqual(status, 502)
        self.assertEqual(self.led.totals(), (0.0, 0.0), "nothing left the machine: the reservation is released")
        self.assertIn("void", [l["t"] for l in self.ledger_lines()])

    # L4
    def test_request_cap_counts_agent_retries(self):
        sock = self.host(max_requests=3)
        codes = [exchange(sock, req("POST", "/v1/chat/completions", CHAT))[0] for _ in range(5)]
        self.assertEqual(codes, [200, 200, 200, 403, 403], "the agent's 4th and 5th request are denied")
        self.assertEqual(len(self.posts()), 3, "and never reach the upstream")
        denied = [u for u in self.usage_lines() if "denied" in u]
        self.assertEqual(len(denied), 2)
        self.assertIn("run request cap", denied[0]["denied"])
        self.assertEqual(denied[0]["scope"], "requests")
        status, _, body, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertIn("run request cap", json.loads(body)["error"]["message"])
        self.assertIn('"verdict": "deny"', (self.d / "bridge.jsonl").read_text())

    # T28
    def test_run_cap_denies_further_requests_mid_run(self):
        sock = self.host(fake_args=["--cost", "0.01"], run_cap=0.015)
        codes = [exchange(sock, req("POST", "/v1/chat/completions", CHAT))[0] for _ in range(3)]
        self.assertEqual(codes, [200, 200, 403], "two requests cost 0.02, so the third would pass the 0.015 run cap")
        self.assertEqual(len(self.posts()), 2)
        (d,) = [u for u in self.usage_lines() if "denied" in u]
        self.assertEqual(d["scope"], "run")
        self.assertIn("run cap 0.015000", d["denied"])

    def test_the_total_cap_denies_a_request_whatever_the_run_cap(self):
        sock = self.host(total=0.00001, run_cap=1.0)
        status, _, body, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertEqual(status, 403)
        self.assertIn("total cap", json.loads(body)["error"]["message"])
        self.assertEqual(self.posts(), [])

    def test_a_halted_ledger_denies_every_request(self):
        sock = self.host()
        self.led.halt("a 402 came back")
        status, _, body, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertEqual(status, 403)
        self.assertIn("halted", json.loads(body)["error"]["message"])
        self.assertEqual(self.posts(), [])

    def test_an_answer_that_reports_a_web_search_halts_the_ledger_and_settles_its_cost(self):
        for how in ("details", "anthropic", "cost"):
            with self.subTest(how):
                sock = self.host(fake_args=["--cost", "0.02", "--search", "1", "--search-as", how])
                status, _, _, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT))
                self.assertEqual(status, 200)
                st = self.led.state()
                self.assertIn("web search", st.halt or "")
                (rid,) = [l["req"] for l in self.ledger_lines() if l["t"] == "reserve"]
                self.assertIn(rid, st.halt, "the halt names the request")
                (settle,) = [l for l in self.ledger_lines() if l["t"] == "settle"]
                self.assertEqual(settle["usd"], 0.02)
                status, _, body, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT))
                self.assertEqual(status, 403, "and nothing more is sent")
                self.assertIn("halted", json.loads(body)["error"]["message"])

    def test_a_normal_answer_does_not_halt(self):
        sock = self.host(fake_args=["--cost", "0.02"])
        exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertIsNone(self.led.state().halt)
        self.assertEqual([l["usd"] for l in self.ledger_lines() if l["t"] == "settle"], [0.02])

    def test_a_free_model_reserves_nothing_but_still_counts_its_requests(self):
        sock = self.host(fake_args=["--cost", "0"], shape=dict(model="stub/model:free", price_prompt=None, price_completion=None), run_cap=0.0, max_requests=2)
        codes = [exchange(sock, req("POST", "/v1/chat/completions", CHAT))[0] for _ in range(3)]
        self.assertEqual(codes, [200, 200, 403])
        self.assertEqual({l["usd"] for l in self.ledger_lines() if l["t"] == "reserve"}, {0.0})

    def test_a_free_model_that_gets_charged_anyway_is_stopped_at_once(self):
        sock = self.host(fake_args=["--cost", "0.000001"], shape=dict(model="stub/model:free", price_prompt=None, price_completion=None), run_cap=0.0)
        codes = [exchange(sock, req("POST", "/v1/chat/completions", CHAT))[0] for _ in range(2)]
        self.assertEqual(codes, [200, 403], "a free run's cap is zero: the first charge closes it")

    def test_a_listing_is_not_reserved(self):
        sock = self.host()
        exchange(sock, req("GET", "/v1/models"))
        self.assertEqual(self.ledger_lines(), [])

    # retries: 429 and 5xx before any token are re-sent, each with its own reservation, inside the same caps
    def test_a_429_is_retried_and_each_attempt_has_its_own_reservation(self):
        sock = self.host("status", ["--status", "429", "--retry-after", "0", "--fail-first", "2", "--cost", "0.003"], retries=2)
        status, _, body, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertEqual(status, 200)
        self.assertEqual(len(self.posts()), 3)
        self.assertEqual([l["t"] for l in self.ledger_lines()].count("reserve"), 3)
        self.assertEqual(self.led.totals(), (0.003, 0.0), "the two refused attempts cost nothing, the third its real cost")
        self.assertEqual([u["status"] for u in self.usage_lines()], [429, 429, 200], "every attempt is a usage line")

    def test_retries_stop_at_the_budgeted_count_and_the_agent_gets_the_last_answer(self):
        sock = self.host("status", ["--status", "429", "--retry-after", "0"], retries=2)
        status, _, body, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertEqual(status, 429)
        self.assertEqual(len(self.posts()), 3, "one request and two retries")

    def test_a_retry_is_inside_the_request_cap(self):
        sock = self.host("status", ["--status", "500", "--retry-after", "0"], retries=5, max_requests=2)
        status, _, body, _ = exchange(sock, req("POST", "/v1/chat/completions", CHAT))
        self.assertEqual(len(self.posts()), 2, "the cap stops the retries")
        self.assertEqual(status, 403)
        self.assertIn("run request cap", json.loads(body)["error"]["message"])

    def test_nothing_but_429_and_5xx_is_retried(self):
        for status in (400, 401, 402, 403, 404):
            with self.subTest(status=status):
                sock = self.host("status", ["--status", str(status)], retries=3)
                self.assertEqual(exchange(sock, req("POST", "/v1/chat/completions", CHAT))[0], status)
                self.assertEqual(len(self.posts()), 1)

    # the host does not start without its caps
    def test_the_host_refuses_to_start_without_a_ledger_a_budget_and_a_usage_file(self):
        d = Path(tempfile.mkdtemp(dir=self.tmp))
        fake = FakeOpenRouter(d)
        self.addCleanup(fake.stop)
        base = [sys.executable, str(Path(bridge.__file__)), "host", "--kind", "openrouter", "--upstream", fake.upstream, "--key-env", KEY_ENV,
                "--insecure-upstream", "--shape", str(write_shape(d))]
        full = spend_argv(d)
        for drop in ("--ledger", "--usage", "--budget"):
            with self.subTest(missing=drop):
                argv = list(full)
                i = argv.index(drop)
                del argv[i:i + 2]
                p = subprocess.run([*base, "--sock", str(d / f"s{drop}"), *argv], capture_output=True, text=True, timeout=20,
                                   env={"PATH": os.environ["PATH"], KEY_ENV: str(self.keyfile)})
                self.assertNotEqual(p.returncode, 0)
                self.assertIn(drop, p.stderr)
                self.assertFalse((d / f"s{drop}").exists(), "refused before it listens")


class SpendRun(RemoteBenchCase):
    """The runner holds a run to the caps before anything is sent, and records what the ledger saw."""

    def ledger(self):
        return Ledger(self.tmp / "state" / "spend.jsonl")

    def ledger_lines(self):
        f = self.tmp / "state" / "spend.jsonl"
        return [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []

    def posts(self, f):
        return [r for r in f.received() if r["method"] == "POST"]

    def test_a_run_writes_its_reservations_and_settlements_under_its_session(self):
        f = self.fake(args=["--cost", "0.0007"])
        rc, recs, _ = self.run_bench(f, agents=[self.agent(extra='"--hit", "--hits", "2", "--stream", ')], argv=["--session", "monday-am"])
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "pass", r)
        rows = self.ledger_lines()
        self.assertEqual({x["session"] for x in rows if x["t"] == "reserve"}, {"monday-am"})
        self.assertEqual({x["run"] for x in rows if x["t"] == "reserve"}, {r["run_id"]})
        self.assertEqual(self.ledger().totals(), (0.0014, 0.0))
        self.assertEqual(r["metrics"]["cost_usd"], 0.0014, "the record and the ledger agree")

    def test_without_a_session_the_spend_is_unattributed_not_uncapped(self):
        f = self.fake()
        self.run_bench(f)
        self.assertEqual({x["session"] for x in self.ledger_lines() if x["t"] == "reserve"}, {L.UNATTRIBUTED})

    def test_the_session_comes_from_the_environment_too(self):
        f = self.fake()
        with mock.patch.dict(os.environ, {"MODEL_BENCH_SESSION": "from-env"}):
            self.run_bench(f)
        self.assertEqual({x["session"] for x in self.ledger_lines() if x["t"] == "reserve"}, {"from-env"})

    # T26 end to end
    def test_guard_refuses_a_run_that_would_pass_the_total_cap(self):
        f = self.fake()
        rc, recs, _ = self.run_bench(f, budget={"total_usd": 0.0005, "session_usd": 0.001, "week_usd": 15, "max_cost_per_run_usd": 0.001})
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "refused")
        self.assertEqual(self.posts(f), [], "nothing was sent")
        why = " ".join(r["preflight"]["reasons"])
        self.assertIn("total cap 0.0005", why)
        self.assertIn("projected", why)
        self.assertEqual(self.ledger_lines(), [], "a refused run reserves nothing")

    def test_a_second_run_is_refused_when_the_first_used_the_headroom(self):
        f = self.fake(args=["--cost", "0.0009", "--key-limit", "0.2"])      # a paid cell's key is limited to at most the total cap plus 0.25
        models = [{"id": "m-one"}, {"id": "m-two"}]
        rc, recs, _ = self.run_bench(f, models, budget={"total_usd": 0.0015, "session_usd": 3, "week_usd": 15, "max_cost_per_run_usd": 0.001})
        self.assertEqual([r["outcome"]["status"] for r in recs], ["pass", "refused"])
        self.assertIn("total cap", " ".join(recs[1]["preflight"]["reasons"]))
        self.assertEqual(len(self.posts(f)), 1)

    # T28 end to end
    def test_run_cap_makes_the_run_infra_error_with_the_cap_in_the_reason(self):
        f = self.fake()
        agents = [self.agent("noop", '"--hit", "--hits", "1", "--tolerate-errors", ')]       # the agent survives the 403 and does nothing
        rc, recs, _ = self.run_bench(f, agents=agents, budget={"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "max_cost_per_run_usd": 0.000001})
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "infra_error", r)
        self.assertIn("budget: run cap 0.000001", r["outcome"]["reason"])
        self.assertEqual(self.posts(f), [])
        self.assertNotIn("cost_usd", r["metrics"], "no request went out, so there is no cost line")
        self.assertEqual(r["metrics"]["requests"], 0)

    def test_the_request_cap_stops_a_chatty_agent_and_says_so(self):
        f = self.fake()
        agents = [self.agent("noop", '"--hit", "--hits", "5", "--tolerate-errors", ')]
        rc, recs, _ = self.run_bench(f, agents=agents, budget={"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "max_requests_per_run": 3})
        (r,) = recs
        self.assertEqual(len(self.posts(f)), 3)
        self.assertEqual(r["metrics"]["requests"], 3, "a denied request is not a request")
        self.assertEqual(r["outcome"]["status"], "infra_error")
        self.assertIn("run request cap", r["outcome"]["reason"])
        self.assertEqual(r["outcome"]["bridge_denied"], 2)

    def test_a_cap_another_dispatcher_used_up_mid_run_halts_the_matrix(self):
        """Within one dispatcher the run cap always binds first (preflight reserves a whole run cap of headroom). A total, session or
        week cap can only be hit mid-run by someone else spending at the same time: simulated by seeding the shared ledger and
        letting preflight miss it."""
        f = self.fake(args=["--key-limit", "0.2"])
        other = L.RunBudget(run="someone-else", cell="c", task="t", session="x", total=1, session_cap=1, week=1, run_cap=1, max_requests=30, retries=0)
        led = self.ledger()
        led.reserve("theirs", other, "m", 0.01)
        led.settle("theirs", 0.01, "usage")
        agents = [self.agent("noop", '"--hit", "--hits", "3", "--tolerate-errors", ')]
        with mock.patch.object(Ledger, "check_run", return_value=[]):
            rc, recs, _ = self.run_bench(f, [{"id": "m-one"}, {"id": "m-two"}], agents,
                                         budget={"total_usd": 0.01, "session_usd": 3, "week_usd": 15, "max_cost_per_run_usd": 0.02})
        self.assertEqual(len(recs), 1, "the second cell never ran")
        self.assertEqual(recs[0]["outcome"]["status"], "infra_error")
        self.assertIn("total cap", recs[0]["outcome"]["reason"])
        self.assertEqual(self.posts(f), [])
        self.assertNotEqual(rc, 0)
        self.assertTrue(any("HALT" in l and "total cap" in l for l in self.lines), self.lines)

    def test_a_halted_ledger_refuses_every_run(self):
        f = self.fake()
        self.ledger().halt("a 402 came back")
        rc, recs, _ = self.run_bench(f)
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertIn("halted: a 402 came back", recs[0]["preflight"]["reasons"])
        self.assertEqual(self.posts(f), [])

    def test_a_remote_cell_without_a_budget_table_is_refused(self):
        f = self.fake()
        rc, recs, _ = self.run_bench(f, budget=None)
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertIn("[budget]", " ".join(recs[0]["preflight"]["reasons"]))
        self.assertEqual(self.posts(f), [])

    # the shaper takes its caps from the budget
    def test_max_tokens_and_the_reasoning_cap_come_from_the_budget(self):
        f = self.fake(endpoints=[{"tag": "siliconflow/fp8", "quantization": "fp8", "supported_parameters": ["reasoning", "tools"]}])
        agents = [self.agent(extra='"--hit", "--max-tokens", "9000", ')]
        self.run_bench(f, agents=agents, budget={"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "max_tokens": 600, "reasoning_max_tokens": 200})
        (sent,) = [json.loads(r["body"]) for r in self.posts(f)]
        self.assertEqual(sent["max_tokens"], 600, "the agent asked for 9000: clamped to the budget's, not the constant 4096")
        self.assertEqual(sent["reasoning"], {"max_tokens": 200})

    def test_no_reasoning_cap_where_the_endpoint_does_not_list_reasoning(self):
        f = self.fake()
        self.run_bench(f)
        (sent,) = [json.loads(r["body"]) for r in self.posts(f)]
        self.assertNotIn("reasoning", sent)
        self.assertEqual(sent["max_tokens"], 25)

    # L6
    def test_price_drift_refuses_stage(self):
        pricing = {"prompt": "0.00000015", "completion": "0.00000028"}          # prompt 0.15 vs the matrix's 0.07 per 1M
        f = self.fake(endpoints=[{"tag": "siliconflow/fp8", "quantization": "fp8", "pricing": pricing}])
        rc, recs, _ = self.run_bench(f)
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "refused")
        why = " ".join(r["preflight"]["reasons"])
        self.assertIn("price drift", why)
        self.assertIn("0.15", why)
        self.assertIn("0.07", why)
        self.assertEqual(self.posts(f), [])

    def test_a_price_within_ten_percent_is_fine(self):
        pricing = {"prompt": "0.000000075", "completion": "0.00000030"}
        f = self.fake(endpoints=[{"tag": "siliconflow/fp8", "quantization": "fp8", "pricing": pricing}])
        rc, recs, _ = self.run_bench(f)
        self.assertEqual(recs[0]["outcome"]["status"], "pass", recs[0])

    def test_an_endpoint_that_lists_no_price_cannot_be_checked_and_refuses(self):
        f = self.fake()
        f.proc.kill()
        f.proc.wait()
        g = FakeOpenRouter(self.tmp, endpoints=[{"tag": "siliconflow/fp8", "quantization": "fp8", "pricing": None}])
        self.addCleanup(g.stop)
        rc, recs, _ = self.run_bench(g)
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertIn("price", " ".join(recs[0]["preflight"]["reasons"]))

    def test_a_free_model_that_is_priced_now_is_refused(self):
        f = self.fake(endpoints=[{"tag": "siliconflow/fp8", "quantization": "fp8", "pricing": {"prompt": "0.0000001", "completion": "0"}}])
        rc, recs, _ = self.run_bench(f, [{"name": "stub/model:free", "price": None}])
        self.assertEqual(recs[0]["outcome"]["status"], "refused")
        self.assertIn("price drift", " ".join(recs[0]["preflight"]["reasons"]))

    # T29
    def test_free_quota_guard_refuses_when_daily_remaining_too_low(self):
        f = self.fake(args=["--free-remaining", "5"])
        rc, recs, _ = self.run_bench(f, [{"name": "stub/model:free", "price": None}],
                                     budget={"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "profile_requests": 8})
        (r,) = recs
        self.assertEqual(r["outcome"]["status"], "refused")
        why = " ".join(r["preflight"]["reasons"])
        self.assertIn("free", why)
        self.assertIn("5 requests left", why)
        self.assertIn("8", why)
        self.assertEqual(self.posts(f), [])

    def test_a_free_cell_with_enough_quota_runs_and_is_held_to_max_price_zero(self):
        f = self.fake(args=["--free-remaining", "900", "--cost", "0"], endpoints=[{"tag": "siliconflow/fp8", "quantization": "fp8", "pricing": {"prompt": "0", "completion": "0"}}])
        rc, recs, _ = self.run_bench(f, [{"name": "stub/model:free", "price": None}])
        self.assertEqual(recs[0]["outcome"]["status"], "pass", recs[0])
        (sent,) = [json.loads(r["body"]) for r in self.posts(f)]
        self.assertEqual(sent["provider"]["max_price"], {"prompt": 0, "completion": 0, "request": 0, "image": 0})
        self.assertEqual(self.ledger().totals(), (0.0, 0.0))

    # T31
    def test_key_usage_drift_refuses_next_cell(self):
        f = self.fake(args=["--cost", "0.02", "--key-usage-scale", "2"])
        budget = {"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "max_cost_per_run_usd": 0.05}
        rc, recs, _ = self.run_bench(f, [{"id": "m-one"}, {"id": "m-two"}], budget=budget)
        self.assertEqual(len(recs), 1, "the second cell never ran")
        self.assertNotEqual(rc, 0)
        halt = [l for l in self.lines if "HALT" in l]
        self.assertTrue(halt, self.lines)
        self.assertIn("ledger drift", halt[0])
        self.assertIn("0.040000", halt[0], "the key's number")
        self.assertIn("0.020000", halt[0], "the ledger's number")
        self.assertIn("halt", [l["t"] for l in self.ledger_lines()], "and the halt is in the ledger, for every dispatcher")

    def test_a_key_and_a_ledger_that_agree_do_not_halt(self):
        f = self.fake(args=["--cost", "0.02"])
        budget = {"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "max_cost_per_run_usd": 0.05}
        rc, recs, _ = self.run_bench(f, [{"id": "m-one"}, {"id": "m-two"}], budget=budget)
        self.assertEqual([r["outcome"]["status"] for r in recs], ["pass", "pass"])
        self.assertEqual(rc, 0)

    def lagged(self, scale="1"):
        # three cells, three key reads each: the first cell's cost reaches the key's usage only at the second cell's last read
        f = self.fake(args=["--cost", "0.02", "--key-usage-scale", scale, "--first-cost-from-read", "6"])
        budget = {"total_usd": 4.75, "session_usd": 3, "week_usd": 15, "max_cost_per_run_usd": 0.05}
        return self.run_bench(f, [{"id": "m-one"}, {"id": "m-two"}, {"id": "m-three"}], budget=budget)

    def test_a_key_counter_that_lags_into_the_next_cell_does_not_halt(self):
        # Seen live 2026-12-10: the first cell's last charges reached the key's usage only during the second cell, and a per-cell
        # comparison called them unseen spend. Key and ledger agreed to the cent overall.
        rc, recs, _ = self.lagged()
        self.assertEqual([r["outcome"]["status"] for r in recs], ["pass"] * 3, self.lines)
        self.assertEqual(rc, 0)
        self.assertNotIn("halt", [l["t"] for l in self.ledger_lines()])

    def test_unseen_spend_still_halts_when_the_counter_also_lags(self):
        rc, recs, _ = self.lagged(scale="2")
        self.assertNotEqual(rc, 0)
        self.assertLess(len(recs), 3)
        self.assertIn("halt", [l["t"] for l in self.ledger_lines()])


class LedgerCli(RemoteBenchCase):
    """`model-bench ledger show | clear-halt | reconcile`: the human's view of spend.jsonl, and the only way out of a halt."""

    def led(self):
        return Ledger(self.tmp / "state" / "spend.jsonl")

    def seed(self):
        led = self.led()
        rb = L.RunBudget(run="r1", cell="m/openrouter/a", task="t", session="s1", total=5, session_cap=3, week=15, run_cap=1, max_requests=30, retries=0)
        led.reserve("a", rb, "m", 0.02)
        led.settle("a", 0.004, "usage")
        led.reserve("b", rb, "m", 0.03)
        led.note_gen("b", "gen-b")
        return led

    def cli(self, *argv):
        from model_bench import cli
        out = []
        rc = cli.main(["ledger", *argv], out=out.append)
        return rc, "\n".join(out)

    def test_show_prints_settled_open_and_halt(self):
        self.seed().halt("a 402 came back")
        rc, text = self.cli("show")
        self.assertEqual(rc, 0)
        self.assertIn("settled 0.004000", text)
        self.assertIn("reserved 0.030000", text)
        self.assertIn("total 0.034000", text)
        self.assertIn("halted: a 402 came back", text)
        self.assertIn("session s1: 0.034000", text)
        self.assertIn("1 open", text)

    def test_show_on_an_empty_ledger(self):
        rc, text = self.cli("show")
        self.assertEqual(rc, 0)
        self.assertIn("total 0.000000", text)
        self.assertIn("not halted", text)

    def test_clear_halt_needs_a_reason_and_writes_it_down(self):
        led = self.seed()
        led.halt("a 402 came back")
        with self.assertRaises(SystemExit):
            self.cli("clear-halt")
        rc, text = self.cli("clear-halt", "--why", "topped up by hand")
        self.assertEqual(rc, 0)
        self.assertIsNone(led.state().halt)
        self.assertIn("topped up by hand", (self.tmp / "state" / "spend.jsonl").read_text(), "the ledger keeps who cleared it and why")

    def test_clear_halt_on_a_ledger_that_is_not_halted_says_so(self):
        rc, text = self.cli("clear-halt", "--why", "x")
        self.assertEqual(rc, 1)
        self.assertIn("not halted", text)

    # L5, through the CLI and the real host-side /generation read
    def test_reconcile_settles_open_requests_from_the_upstreams_own_figure(self):
        f = self.fake(args=["--generation-cost", "0.0123"])
        mf = self.tmp / "matrix.toml"
        mf.write_text(or_matrix_text(f.upstream))
        led = self.seed()
        rc, text = self.cli("reconcile", "--matrix", str(mf))
        self.assertEqual(rc, 0, text)
        self.assertEqual(led.totals(), (0.0163, 0.0), "b settled at 0.0123 beside a's 0.004")
        self.assertIn("0.012300", text)
        (r,) = [x for x in f.received() if x["path"].startswith("/api/v1/generation")]
        self.assertEqual(r["path"], "/api/v1/generation?id=gen-b")
        self.assertEqual(r["headers"]["authorization"], f"Bearer {self.key}", "host side, with the key, never the agent")

    def test_reconcile_leaves_what_it_cannot_read_charged(self):
        f = self.fake()
        mf = self.tmp / "matrix.toml"
        mf.write_text(or_matrix_text(f.upstream))
        led = self.seed()
        f.stop()
        rc, text = self.cli("reconcile", "--matrix", str(mf))
        self.assertEqual(rc, 0)
        self.assertEqual(led.totals(), (0.004, 0.03))
        self.assertIn("0 settled", text)

    def test_fetch_generation_cost_reads_total_cost_and_never_raises(self):
        f = self.fake(args=["--generation-cost", "0.5"])
        cfg = {"upstream": f.upstream, "insecure_upstream": True}
        from model_bench import remote
        self.assertEqual(remote.fetch_generation_cost(cfg, self.keyfile, "gen-1"), 0.5)
        f.stop()
        self.assertIsNone(remote.fetch_generation_cost(cfg, self.keyfile, "gen-1"))
        self.assertIsNone(remote.fetch_generation_cost(cfg, self.tmp / "missing", "gen-1"))


if __name__ == "__main__":
    unittest.main()
