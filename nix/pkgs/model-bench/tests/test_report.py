"""An edited model (abliterated, uncensored) sits beside its unedited twin in the report."""
import unittest

from model_bench import report as rp


def run(i, model, runtime="llama-server", agent="pi", status="pass", twin_of=None, **metrics):
    stack = {"cell": f"{model}/{runtime}/{agent}", "model": model}
    if twin_of:
        stack["twin_of"] = twin_of
    return {"run_id": f"r{i}", "task_id": "t", "stack": stack, "outcome": {"status": status}, "metrics": metrics}


class Twins(unittest.TestCase):
    def rows(self, recs):
        return rp.build(recs, {"t": ["edit"]})

    def test_an_edited_model_is_listed_right_after_its_control_not_alphabetically(self):
        recs = [run(1, "aaa-uncensored", twin_of="zzz-control"), run(2, "mmm-other"), run(3, "zzz-control")]
        self.assertEqual([r["cell"].split("/")[0] for r in self.rows(recs)], ["mmm-other", "zzz-control", "aaa-uncensored"])

    def test_the_row_names_its_control_and_the_text_table_shows_it(self):
        rows = self.rows([run(1, "u", twin_of="c"), run(2, "c", status="fail_gate")])
        self.assertEqual({r["cell"]: r.get("twin_of") for r in rows}, {"c/llama-server/pi": None, "u/llama-server/pi": "c"})
        text = rp.render(rows)
        self.assertRegex(text, r"vs\b")
        self.assertRegex(text, r"u/llama-server/pi\s+edit\s+100%.*\bc\b")

    def test_without_twins_nothing_changes(self):
        rows = self.rows([run(1, "b"), run(2, "a")])
        self.assertEqual([r["cell"] for r in rows], ["a/llama-server/pi", "b/llama-server/pi"])
        self.assertNotIn("vs", rp.render(rows).splitlines()[0].split())

    def test_twins_pair_per_runtime_and_agent(self):
        recs = [run(1, "u", agent="pi", twin_of="c"), run(2, "u", agent="claude-code", twin_of="c"),
                run(3, "c", agent="pi"), run(4, "c", agent="claude-code")]
        self.assertEqual([r["cell"] for r in self.rows(recs)],
                         ["c/llama-server/claude-code", "u/llama-server/claude-code", "c/llama-server/pi", "u/llama-server/pi"])


if __name__ == "__main__":
    unittest.main()
