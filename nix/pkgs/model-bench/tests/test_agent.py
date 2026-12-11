import json
import unittest

from model_bench import agent as A
from tests.helpers import tmpdir


def lines(*objs):
    return [json.dumps(o) for o in objs]


class Turns(unittest.TestCase):
    def count(self, kind, objs, limit=99):
        c = A.TurnCounter(kind, limit)
        hit = [c(l) for l in lines(*objs)]
        return c.turns, hit

    def test_pi_counts_turn_start_only(self):
        n, _ = self.count("pi-json", [{"type": "agent_start"}, {"type": "turn_start"}, {"type": "turn_end"}, {"type": "turn_start"}])
        self.assertEqual(n, 2)

    def test_claude_counts_distinct_assistant_message_ids(self):
        a = lambda i: {"type": "assistant", "message": {"id": i}}
        n, _ = self.count("claude-stream-json", [a("m1"), a("m1"), {"type": "user"}, a("m2")])
        self.assertEqual(n, 2)

    def test_limit_fires_on_the_turn_after_the_last_allowed(self):
        _, hit = self.count("pi-json", [{"type": "turn_start"}] * 3, limit=2)
        self.assertEqual(hit, [False, False, True])

    def test_garbage_lines_and_none_kind_never_fire(self):
        c = A.TurnCounter("pi-json", 1)
        self.assertFalse(c("not json"))
        self.assertFalse(A.TurnCounter("none", 1)('{"type": "turn_start"}'))


class Errors(unittest.TestCase):
    def write(self, objs):
        p = tmpdir() / "t.jsonl"
        p.write_text("\n".join(lines(*objs)) + "\n")
        return p

    def test_pi_connection_error_exits_zero_but_is_an_error(self):
        p = self.write([{"type": "turn_end", "message": {"stopReason": "error", "errorMessage": "Connection error."}}])
        self.assertEqual(A.transcript_error("pi-json", p), "Connection error.")

    def test_pi_clean_run_has_no_error(self):
        p = self.write([{"type": "turn_end", "message": {"stopReason": "stop"}}])
        self.assertIsNone(A.transcript_error("pi-json", p))

    def test_claude_result_is_error(self):
        p = self.write([{"type": "result", "is_error": True, "result": "API Error"}])
        self.assertEqual(A.transcript_error("claude-stream-json", p), "API Error")

    def test_api_retries_are_counted(self):
        p = self.write([{"type": "system", "subtype": "api_retry"}] * 3 + [{"type": "system", "subtype": "init"}])
        self.assertEqual(A.api_retries(p), 3)


class Render(unittest.TestCase):
    def test_prompt_is_one_argv_element_verbatim(self):
        spec = "Fix it.\nUse `quotes` and {braces} and $VARS."
        out = A.render(["agent", "--", "{prompt}"], {"prompt": spec})
        self.assertEqual(out, ["agent", "--", spec])

    def test_pi_models_json_pins_sampling_and_points_at_the_endpoint(self):
        d = tmpdir()
        A.prepare("pi", d, "http://127.0.0.1:8080", "m", {"temperature": 0, "seed": 42})
        j = json.loads((d / "models.json").read_text())["providers"]["bench"]
        self.assertEqual(j["baseUrl"], "http://127.0.0.1:8080/v1")
        self.assertEqual(j["models"][0]["samplingParams"], {"temperature": 0, "seed": 42})


if __name__ == "__main__":
    unittest.main()
