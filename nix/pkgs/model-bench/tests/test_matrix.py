import unittest
from pathlib import Path

from model_bench import matrix as M
from tests.helpers import tmpdir

BASE = '''
[[model]]
id = "m1"
quant = "Q4_K_M"
names = { ollama = "m1:tag", llama-server = "/models/m1.gguf" }
sha256 = { llama-server = "abababababababababababababababababababababababababababababababab" }

[[model]]
id = "m2"
quant = "Q8_0"
names = { ollama = "m2:tag" }

[[runtime]]
id = "ollama"
kind = "ollama"
endpoint = "http://127.0.0.1:11434"
health = "/api/version"

[[runtime]]
id = "llama-server"
kind = "llama-server"
endpoint = "http://127.0.0.1:{port}"
health = "/health"
launch = ["llama-server", "-m", "{model}", "--port", "{port}"]

[[agent]]
id = "pi"
kind = "pi"
launch = ["pi", "--model", "{model_name}", "{prompt}"]
turns = "pi-json"

[[agent]]
id = "claude-code"
kind = "claude-code"
launch = ["claude", "-p", "{prompt}"]
env = { ANTHROPIC_BASE_URL = "{endpoint}" }
turns = "claude-stream-json"
'''


def load_text(text):
    p = tmpdir() / "matrix.toml"
    p.write_text(text)
    return M.load_matrix(p)


def load(extra=""):
    return load_text(BASE + extra)


class Expand(unittest.TestCase):
    def ids(self, m, pats=None):
        return [c.id for c in M.expand(m, pats)]

    def test_cross_product_skips_models_without_a_name_for_the_runtime(self):
        self.assertEqual(self.ids(load()), [
            "m1/ollama/pi", "m1/ollama/claude-code", "m1/llama-server/pi", "m1/llama-server/claude-code",
            "m2/ollama/pi", "m2/ollama/claude-code"])

    def test_exclude_removes_matching_cells(self):
        m = load('\n[[exclude]]\nruntime = "llama-server"\nagent = "claude-code"\nreason = "no anthropic route"\n')
        self.assertNotIn("m1/llama-server/claude-code", self.ids(m))
        self.assertIn("m1/llama-server/pi", self.ids(m))

    def test_cell_patterns_are_globs_on_the_cell_id(self):
        self.assertEqual(self.ids(load(), ["m2/*"]), ["m2/ollama/pi", "m2/ollama/claude-code"])

    def test_pattern_matching_nothing_is_an_error(self):
        with self.assertRaisesRegex(M.MatrixError, "no cell"):
            M.expand(load(), ["nope/*"])

    def test_cell_carries_the_runtime_specific_model_name(self):
        c = {c.id: c for c in M.expand(load())}
        self.assertEqual(c["m1/ollama/pi"].model_name, "m1:tag")
        self.assertEqual(c["m1/llama-server/pi"].model_name, "/models/m1.gguf")

    def test_a_leading_tilde_in_a_gguf_path_is_the_home_directory(self):
        m = load_text(BASE.replace('"/models/m1.gguf"', '"~/models/gguf/m1.gguf"'))
        c = {c.id: c for c in M.expand(m)}
        self.assertEqual(c["m1/llama-server/pi"].model_name, str(Path.home() / "models/gguf/m1.gguf"))
        self.assertEqual(c["m1/ollama/pi"].model_name, "m1:tag")

    def test_pins_by_file_path(self):
        m = load_text(BASE.replace('"/models/m1.gguf"', '"~/models/gguf/m1.gguf"').replace(
            'sha256 = {', 'chat_template_sha256 = { llama-server = "7f0e529032c25183" }\nsha256 = {'))
        pins = M.gguf_pins(m)
        self.assertEqual(pins, {Path.home() / "models/gguf/m1.gguf": {"sha256": "ab" * 32, "template": "7f0e529032c25183"}})

    def test_config_hash_is_stable_and_follows_the_config(self):
        a = {c.id: c.config_hash for c in M.expand(load())}
        b = {c.id: c.config_hash for c in M.expand(load())}
        self.assertEqual(a, b)
        c = {c.id: c.config_hash for c in M.expand(load_text(BASE.replace('["pi", "--model", "{model_name}", "{prompt}"]', '["pi", "-x", "{prompt}"]')))}
        self.assertNotEqual(a["m1/ollama/pi"], c["m1/ollama/pi"])
        self.assertEqual(a["m1/ollama/claude-code"], c["m1/ollama/claude-code"])


class Validation(unittest.TestCase):
    def bad(self, text, needle):
        p = tmpdir() / "matrix.toml"
        p.write_text(text)
        with self.assertRaisesRegex(M.MatrixError, needle):
            M.load_matrix(p)

    def test_unknown_placeholder_in_a_template(self):
        self.bad(BASE.replace('"{prompt}"]\nturns = "pi-json"', '"{promptt}"]\nturns = "pi-json"'), "promptt")

    def test_duplicate_ids(self):
        self.bad(BASE + '\n[[agent]]\nid = "pi"\nkind = "pi"\nlaunch = ["pi"]\nturns = "none"\n', "duplicate")

    def test_exclude_naming_an_unknown_id(self):
        self.bad(BASE + '\n[[exclude]]\nmodel = "ghost"\n', "ghost")

    def test_model_name_for_an_unknown_runtime(self):
        self.bad(BASE.replace('ollama = "m2:tag" }', 'ollama = "m2:tag", vllm = "x" }'), "vllm")

    def test_launch_needs_model_placeholder_for_server_runtimes(self):
        self.bad(BASE.replace('["llama-server", "-m", "{model}", "--port", "{port}"]', '["llama-server", "--port", "{port}"]'), "model")

    def test_a_gguf_without_a_pinned_sha256_cannot_be_vetted(self):
        self.bad(BASE.replace('sha256 = { llama-server = "%s" }\n' % ("ab" * 32), ""), "m1.*sha256")

    def test_the_pin_must_be_a_full_sha256(self):
        self.bad(BASE.replace("ab" * 32, "abc123"), "64 hex")

    def test_a_pin_for_a_runtime_without_a_name(self):
        self.bad(BASE.replace('names = { ollama = "m2:tag" }', 'names = { ollama = "m2:tag" }\nsha256 = { llama-server = "%s" }' % ("cd" * 32)), "llama-server.*no name")

    def test_a_template_pin_must_be_hex_of_at_least_16(self):
        self.bad(BASE.replace('sha256 = {', 'chat_template_sha256 = { llama-server = "xyz" }\nsha256 = {'), "chat_template_sha256")

    def test_twin_of_must_name_another_unedited_model(self):
        self.bad(BASE.replace('id = "m2"', 'id = "m2"\ntwin_of = "ghost"'), "twin_of")
        self.bad(BASE.replace('id = "m2"', 'id = "m2"\ntwin_of = "m2"'), "twin_of")
        self.bad(BASE.replace('id = "m1"', 'id = "m1"\ntwin_of = "m2"').replace('id = "m2"', 'id = "m2"\ntwin_of = "m1"'), "twin_of")
        m = load_text(BASE.replace('id = "m2"', 'id = "m2"\ntwin_of = "m1"\nedit = "abliterated"'))
        self.assertEqual([x.get("twin_of") for x in m.models], [None, "m1"])

    def test_unknown_turn_counter(self):
        self.bad(BASE.replace('turns = "pi-json"', 'turns = "mystery"'), "turns")


class Shipped(unittest.TestCase):
    """The matrix.toml in the repo: a public file, so no absolute home path and no store hash, and every GGUF pinned."""

    def test_it_loads_pins_every_gguf_and_has_no_machine_paths(self):
        from model_bench import paths
        text = paths.default_matrix().read_text()
        m = M.load_matrix(paths.default_matrix())
        self.assertNotIn("/home/", text)
        self.assertNotRegex(text, r"/nix/store/[0-9a-z]{32}")
        pins = M.gguf_pins(m)
        self.assertGreaterEqual(len(pins), 8)
        self.assertTrue(all(len(p["sha256"]) == 64 for p in pins.values()))
        self.assertTrue(all(str(path).startswith(str(Path.home())) for path in pins))      # ~ was expanded
        by_id = {x["id"]: x for x in m.models}
        for x in m.models:
            if x.get("twin_of"):
                self.assertEqual(by_id[x["twin_of"]]["quant"][:2], x["quant"][:2], x["id"])     # same quant family as its control

    def test_the_uncensored_files_have_a_twin_cell_for_every_agent(self):
        from model_bench import paths
        ids = [c.id for c in M.expand(M.load_matrix(paths.default_matrix()))]
        for edited, control in (("qwen3.8-27b-uncensored", "qwen3.8-27b"), ("qwen3.6-27b-abliterated", "qwen3.6-27b")):
            for agent in ("pi", "claude-code"):
                self.assertIn(f"{edited}/llama-server/{agent}", ids)
                self.assertIn(f"{control}/llama-server/{agent}", ids)

    def test_the_tiny_models_have_an_ollama_free_cell(self):
        from model_bench import paths
        ids = [c.id for c in M.expand(M.load_matrix(paths.default_matrix()))]
        for model in ("qwen3.5-4b", "qwen3-4b-instruct-2507", "gemma-4-e4b"):
            self.assertIn(f"{model}/llama-server/pi", ids)
            self.assertNotIn(f"{model}/ollama/pi", ids)
        self.assertFalse([i for i in ids if i.startswith("nuextract3/")])      # excluded, with the reason in the file


class Preflight(unittest.TestCase):
    def test_thresholds_default_and_override(self):
        m = load('\n[preflight]\nmax_disk_util = 0.1\n')
        self.assertEqual(m.preflight["max_disk_util"], 0.1)
        self.assertIn("ram_factor", m.preflight)


if __name__ == "__main__":
    unittest.main()
