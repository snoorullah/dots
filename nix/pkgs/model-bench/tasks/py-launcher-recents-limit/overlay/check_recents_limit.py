"""Gate for py-launcher-recents-limit: exit 0 only if `launcher_recents.py load --limit N` behaves as specified."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = "home/private_dot_config/quickshell/dots/modules/launcher/js/launcher_recents.py"


class Limit(unittest.TestCase):
    def setUp(self):  # a fresh store per test; k11 is the newest of 12
        self.state = tempfile.mkdtemp()
        rows = [{"p": "apps", "key": "k%d" % i, "title": "T%d" % i, "sub": "", "icon": "", "q": "", "ts": 1000 + i}
                for i in range(11, -1, -1)]
        with open(os.path.join(self.state, "recents.json"), "w") as f:
            json.dump(rows, f)

    def run_cli(self, *args):
        env = dict(os.environ, DOTS_LAUNCHER_STATE=self.state)
        p = subprocess.run([sys.executable, SCRIPT, *args], env=env, capture_output=True, text=True)
        assert p.returncode == 0, p.stderr
        return json.loads(p.stdout)

    def keys(self, *args):
        out = self.run_cli(*args)
        return [r["key"] for r in out["rows"]]

    def test_default_is_still_eight_newest(self):
        self.assertEqual(self.keys("load"), ["k%d" % i for i in range(11, 3, -1)])
        self.assertEqual(self.keys(), ["k%d" % i for i in range(11, 3, -1)])

    def test_limit_three_gives_the_three_newest(self):
        self.assertEqual(self.keys("load", "--limit", "3"), ["k11", "k10", "k9"])

    def test_limit_above_eight_is_honoured(self):
        self.assertEqual(len(self.keys("load", "--limit", "12")), 12)

    def test_limit_above_stored_count_gives_everything(self):
        self.assertEqual(len(self.keys("load", "--limit", "100")), 12)

    def test_limit_zero_gives_nothing(self):
        self.assertEqual(self.run_cli("load", "--limit", "0"), {"rows": []})

    def test_bad_limits_report_an_error_and_no_rows(self):
        for bad in (["--limit", "abc"], ["--limit", "-1"], ["--limit", "2.5"], ["--limit"]):
            out = self.run_cli("load", *bad)
            self.assertEqual(out, {"rows": [], "error": "bad limit"}, bad)

    def test_add_and_forget_are_unchanged(self):
        out = self.run_cli("add", json.dumps({"p": "apps", "key": "k99"}))
        self.assertEqual(out, {"rows": []})
        self.assertEqual(self.keys("load", "--limit", "1"), ["k99"])
        self.assertEqual(self.run_cli("forget"), {"rows": []})
        self.assertEqual(self.run_cli("load", "--limit", "5"), {"rows": []})


if __name__ == "__main__":
    unittest.main()
