import hashlib
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from model_bench import runtime


class SwapDefeatsNothing(unittest.TestCase):
    """The vet trusts a cached sha256 of a model file. A file swapped for one of the same size,
    with its old mtime put back (touch -r), must not be served the old hash: the cache key has to
    change on any content write, which only ctime (not settable from user space) guarantees."""

    def test_same_size_same_mtime_swap_is_rehashed(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(runtime.paths, "state_dir", return_value=Path(d)):
            f = Path(d) / "model.gguf"
            f.write_bytes(b"A" * 4096)
            first = runtime.file_sha256(f)
            st = f.stat()
            with open(f, "r+b") as h:            # same size, different content
                h.write(b"B" * 4096)
            os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns))   # put the old mtime back
            self.assertEqual(f.stat().st_mtime_ns, st.st_mtime_ns)
            second = runtime.file_sha256(f)
            self.assertNotEqual(first, second)
            self.assertEqual(second, hashlib.sha256(b"B" * 4096).hexdigest())


if __name__ == "__main__":
    unittest.main()
