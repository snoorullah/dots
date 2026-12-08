"""`model-bench replay`: recorded request bodies sent upstream through the bridge, the shaper and the ledger, and no other way.

The bodies are the files `bridge.py host --capture-bodies DIR` wrote while a local model ran a task (`000001.body`, ...). A replay
re-sends them to a pinned, priced OpenRouter cell to measure caching, batching and cost on the requests a real agent really sent.
It gets the same preflight as a run, the same reservations, the same caps and the same halts; it never holds the key itself.
"""
import json
import unittest

from model_bench import cli
from model_bench.ledger import Ledger
from tests.or_helpers import NoLocalReadings, RemoteBenchCase, or_matrix_text

TOOLS = [{"type": "function", "function": {"name": "bash", "parameters": {"type": "object"}}}]


def body(n, **kw) -> bytes:
    """A request as a local agent run recorded it: the local model's name, an uncapped max_tokens, tools, a growing conversation."""
    msgs = [{"role": "user", "content": "fix the bug"}] + [{"role": "assistant", "content": f"step {i}"} for i in range(n)]
    return json.dumps({"model": "qwen3-coder:30b", "messages": msgs, "tools": TOOLS, "max_tokens": 99_999, "temperature": 0.7, **kw}).encode()


class Replay(RemoteBenchCase):
    def setUp(self):
        super().setUp()
        self.bodies = self.tmp / "bodies"
        self.bodies.mkdir()
        for i in range(3):
            (self.bodies / f"{i + 1:06d}.body").write_bytes(body(i, **({"stream": True} if i == 2 else {})))
        (self.bodies / "capture.json").write_text(json.dumps({"source": "public"}))      # replay refuses a capture not known to be public
        self.mf = self.tmp / "matrix.toml"

    def ledger(self):
        return Ledger(self.tmp / "state" / "spend.jsonl")

    def ledger_lines(self):
        f = self.tmp / "state" / "spend.jsonl"
        return [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []

    def posts(self, f):
        return [r for r in f.received() if r["method"] == "POST"]

    def replay(self, fake, *argv, matrix_kw=None, probe=None):
        self.mf.write_text(or_matrix_text(fake.upstream, **(matrix_kw or {})))
        out = []
        rc = cli.main(["replay", "--matrix", str(self.mf), "--bodies", str(self.bodies), "--max-usd", "0.01",
                      "--ledger-path", str(self.tmp / "state" / "spend.jsonl"), *argv],
                      probe=probe or NoLocalReadings(), out=out.append)
        self.out = out
        return rc

    # the named test
    def test_replay_goes_through_ledger(self):
        f = self.fake(args=["--peek", str(self.tmp / "state" / "spend.jsonl"), "--cost", "0.002"])
        rc = self.replay(f, "--session", "monday-am")
        self.assertEqual(rc, 0, self.out)
        sent = self.posts(f)
        self.assertEqual(len(sent), 3)
        # shaped: the recorded body was re-pinned, not forwarded as recorded
        for i, r in enumerate(sent):
            b = json.loads(r["body"])
            self.assertEqual(b["model"], "stub/model", "the cell's model, not the local one the body was recorded with")
            self.assertEqual(b["provider"]["only"], ["siliconflow/fp8"])
            self.assertIs(b["provider"]["allow_fallbacks"], False)
            self.assertEqual(b["max_tokens"], 4096, "the recorded 99999 is clamped")
            self.assertEqual(b["temperature"], 0)
            self.assertEqual(b["messages"], json.loads(body(i))["messages"], "the conversation is exactly what was recorded")
            self.assertEqual(b["tools"], TOOLS)
            self.assertEqual(r["path"], "/api/v1/chat/completions")
            self.assertEqual(r["headers"]["authorization"], f"Bearer {self.key}", "the key was injected by the bridge host")
        # ledgered: a reservation was already on disk when each request arrived, and each settled at its real cost
        for i, r in enumerate(sent, 1):
            held = [json.loads(l) for l in r["peek"].splitlines()]
            self.assertEqual([h["t"] for h in held].count("reserve"), i, f"request {i} found {i} reservations in the ledger when it arrived")
        rows = self.ledger_lines()
        self.assertEqual([r["t"] for r in rows].count("reserve"), 3)
        self.assertEqual({r["session"] for r in rows if r["t"] == "reserve"}, {"monday-am"})
        self.assertEqual(self.ledger().totals(), (0.006, 0.0))
        self.assertTrue(any("0.006" in l for l in self.out), self.out)

    def test_the_replay_has_no_path_to_the_upstream_but_the_bridge(self):
        """Everything that reached the upstream carries the bridge's Authorization and a pinned body; the replay's own artifacts and
        its output never hold the key."""
        f = self.fake()
        self.assertEqual(self.replay(f), 0, self.out)
        self.assertEqual([r["method"] for r in f.received() if r["method"] == "POST"], ["POST"] * 3)
        for r in f.received():
            if r["method"] == "POST":
                self.assertEqual(r["headers"]["authorization"], f"Bearer {self.key}")
                self.assertIn("provider", json.loads(r["body"]))
        from model_bench import remote
        self.assertEqual(remote.scan_artifacts(self.keyfile, [self.tmp / "state"]), [])
        self.assertNotIn(self.key, "\n".join(self.out))

    def test_the_replay_is_refused_like_a_run_when_a_cap_would_be_passed(self):
        f = self.fake()
        rc = self.replay(f, matrix_kw={"budget": {"total_usd": 0.005, "session_usd": 3, "week_usd": 15}})
        self.assertEqual(rc, 3)
        self.assertEqual(self.posts(f), [], "nothing was sent")
        self.assertTrue(any("total cap 0.0050" in l for l in self.out), self.out)
        self.assertEqual(self.ledger_lines(), [])

    def test_without_a_budget_table_a_replay_does_not_run_either(self):
        f = self.fake()
        rc = self.replay(f, matrix_kw={"budget": None})
        self.assertEqual(rc, 3)
        self.assertEqual(self.posts(f), [])
        self.assertTrue(any("[budget]" in l for l in self.out), self.out)

    def test_the_run_cap_is_the_one_on_the_command_line_and_binds_mid_replay(self):
        f = self.fake(args=["--cost", "0.006"])
        rc = self.replay(f)                # --max-usd 0.01: after two requests 0.012 is charged, so the third is denied
        self.assertEqual(len(self.posts(f)), 2)
        self.assertEqual(rc, 1)
        self.assertTrue(any("run cap 0.010000" in l for l in self.out), self.out)

    def test_max_usd_is_required_money_is_never_a_default(self):
        f = self.fake()
        self.mf.write_text(or_matrix_text(f.upstream))
        with self.assertRaises(SystemExit):
            cli.main(["replay", "--matrix", str(self.mf), "--bodies", str(self.bodies)], out=lambda *_: None)

    def test_a_402_stops_the_replay_after_the_first_request_and_halts_the_bench(self):
        f = self.fake(mode="status", args=["--status", "402", "--limit-source", "openrouter_key_limit"])
        rc = self.replay(f)
        self.assertEqual(rc, 4)
        self.assertEqual(len(self.posts(f)), 1)
        self.assertTrue(any("HALT" in l and "openrouter_key_limit" in l for l in self.out), self.out)
        self.assertIsNotNone(self.ledger().state().halt)

    def test_a_body_the_shaper_refuses_is_never_sent_and_stops_the_replay(self):
        (self.bodies / "000002.body").write_bytes(body(1, plugins=[{"id": "web"}]))
        f = self.fake()
        rc = self.replay(f)
        self.assertEqual(rc, 1)
        self.assertEqual(len(self.posts(f)), 1, "the first went, the second was refused by the shaper, the third was not tried")
        self.assertTrue(any("plugins" in l for l in self.out), self.out)

    def test_the_messages_route_replays_anthropic_shaped_bodies(self):
        f = self.fake()
        self.assertEqual(self.replay(f, "--route", "messages"), 0, self.out)
        self.assertEqual({r["path"] for r in self.posts(f)}, {"/api/v1/messages"})

    def test_limit_replays_only_the_first_n_bodies_in_order(self):
        f = self.fake()
        self.assertEqual(self.replay(f, "--limit", "2"), 0, self.out)
        sent = [json.loads(r["body"])["messages"] for r in self.posts(f)]
        self.assertEqual(sent, [json.loads(body(0))["messages"], json.loads(body(1))["messages"]])

    def test_an_empty_bodies_dir_or_an_unknown_cell_is_an_error_not_a_free_pass(self):
        f = self.fake()
        for p in self.bodies.iterdir():
            p.unlink()
        self.assertEqual(self.replay(f), 2)
        self.assertTrue(any("no *.body files" in l for l in self.out), self.out)
        self.assertEqual(self.replay(f, "--cells", "nothing/matches"), 2)

    def test_a_local_cell_cannot_be_replayed(self):
        f = self.fake()
        self.mf.write_text(or_matrix_text(f.upstream) + '''
[[runtime]]
id = "ollama"
kind = "ollama"
endpoint = "http://127.0.0.1:11434"
health = "/api/version"

[[model]]
id = "local-one"
quant = "Q4"
names = { ollama = "qwen3-coder:30b" }
''')
        out = []
        rc = cli.main(["replay", "--matrix", str(self.mf), "--bodies", str(self.bodies), "--max-usd", "0.01", "--cells", "local-one/*"], out=out.append)
        self.assertEqual(rc, 2)
        self.assertTrue(any("not a remote cell" in l for l in out), out)

    def test_two_cells_are_ambiguous(self):
        f = self.fake()
        self.mf.write_text(or_matrix_text(f.upstream, [{"id": "m-one"}, {"id": "m-two"}]))
        out = []
        rc = cli.main(["replay", "--matrix", str(self.mf), "--bodies", str(self.bodies), "--max-usd", "0.01"], out=out.append)
        self.assertEqual(rc, 2)
        self.assertTrue(any("exactly one cell" in l for l in out), out)
        self.assertEqual(self.posts(f), [])


if __name__ == "__main__":
    unittest.main()
