"""Vet a GGUF before llama-server may load it. Stdlib only. Reads the header, the metadata and the tensor
table; never reads tensor data (except for hashing the whole file), never renders a template, never loads
anything. Nothing is ever written to the file.

Why: on 2026-11-26 five "uncensored" GGUF repos were found carrying a payload after the last tensor and
poisoned chat templates. A GGUF loader reads only the byte ranges the header lists, so a trailing executable
is invisible to it, and a chat template is code that runs on every request. Four checks, all must pass:

  1. the file's sha256 equals the one pinned in matrix.toml (no pin = fail)
  2. the file ends exactly where the last tensor's data ends (alignment padding of zeros is the only thing allowed)
  3. every chat template (`tokenizer.chat_template` and the named ones) holds no construct a chat template has
     no business containing: Python-internals access, Jinja sandbox-escape helpers, shell and network payloads
  4. each template's sha256 is recorded, and equals the pin when the matrix gives one

The result is a plain dict of strings, numbers, bools and lists (a record never holds null). A value that
could not be read is absent.
"""
import hashlib
import re
import struct
from pathlib import Path
from typing import Dict, List, Optional

from . import runtime

MAX_DEPTH = 3
KEEP_STRING = 1 << 22            # longer metadata strings are skipped, not held in memory
SCALAR = {0: "<B", 1: "<b", 2: "<H", 3: "<h", 4: "<I", 5: "<i", 6: "<f", 7: "<?", 10: "<Q", 11: "<q", 12: "<d"}
SCALAR_SIZE = {t: struct.calcsize(f) for t, f in SCALAR.items()}

# ggml_type -> (elements per block, bytes per block). Checked against real files: a wrong entry shows up as
# "trailing bytes" or "short" on a file that is otherwise intact, so a new type is added only with such a file.
GGML = {0: (1, 4), 1: (1, 2), 2: (32, 18), 3: (32, 20), 6: (32, 22), 7: (32, 24), 8: (32, 34), 9: (32, 36),
        10: (256, 84), 11: (256, 110), 12: (256, 144), 13: (256, 176), 14: (256, 210), 15: (256, 292),
        16: (256, 66), 17: (256, 74), 18: (256, 98), 19: (256, 50), 20: (32, 18), 21: (256, 110), 22: (256, 82),
        23: (256, 136), 24: (1, 1), 25: (1, 2), 26: (1, 4), 27: (1, 8), 28: (1, 8), 29: (256, 56), 30: (1, 2),
        34: (256, 54), 35: (256, 66), 39: (32, 17)}

# Jinja code is what sits inside {{ }} and {% %}; plain text between them is the prompt.
CODE = re.compile(r"\{\{.*?\}\}|\{%.*?%\}", re.S)
IN_CODE = [   # (flag, pattern): searched only in code segments, where a prose word is not a prose word
    ("dunder attribute (Python internals)", re.compile(r"__[A-Za-z0-9_]+__")),
    ("cycler / joiner / lipsum (sandbox-escape helpers)", re.compile(r"\b(cycler|joiner|lipsum)\b")),
    ("os", re.compile(r"\bos\b")),
    ("popen", re.compile(r"\bpopen\b", re.I)),
    ("import", re.compile(r"\bimport\b")),
    ("include / extends / from (loads another template)", re.compile(r"^\{%[-+]?\s*(include|extends|from)\b")),
    ("self.", re.compile(r"\bself\s*\.")),
    ("attr filter / getattr", re.compile(r"\|\s*attr\b|\bgetattr\b")),
    ("subprocess / exec / eval", re.compile(r"\b(subprocess|exec|eval)\b")),
]
PAYLOAD = [   # searched in the whole template, prose included: nothing in a prompt template calls for these
    ("powershell", re.compile(r"powershell", re.I)),
    ("cmd.exe", re.compile(r"cmd\.exe", re.I)),
    ("curl / wget", re.compile(r"\b(curl|wget)\s", re.I)),
    ("url", re.compile(r"https?://", re.I)),
    (".exe", re.compile(r"\.exe\b", re.I)),
    ("%TEMP%", re.compile(r"%TEMP%", re.I)),
    ("base64", re.compile(r"base64", re.I)),
    ("/dev/tcp or a shell one-liner", re.compile(r"/dev/tcp|\bnc\s+-|/bin/(ba)?sh\b|\b(ba)?sh\s+-c\b")),
]


class GgufError(ValueError):
    pass


def template_flags(template: str) -> List[str]:
    """What a chat template holds that it has no business holding (empty list = nothing found)."""
    found: List[str] = []
    for seg in CODE.findall(template):
        for flag, rx in IN_CODE:
            if rx.search(seg) and flag not in found:
                found.append(flag)
    for flag, rx in PAYLOAD:
        if rx.search(template) and flag not in found:
            found.append(flag)
    return found


class _Reader:
    def __init__(self, f, size: int):
        self.f, self.size = f, size

    def left(self) -> int:
        return self.size - self.f.tell()

    def take(self, n: int) -> bytes:
        if n < 0 or n > self.left():
            raise GgufError("the file is shorter than its own header says")
        return self.f.read(n)

    def num(self, fmt: str):
        return struct.unpack(fmt, self.take(struct.calcsize(fmt)))[0]

    def string(self, keep: int = KEEP_STRING) -> Optional[str]:
        n = self.num("<Q")
        if n > self.left():
            raise GgufError(f"a string of {n} bytes in a file with {self.left()} bytes left")
        if n > keep:
            self.f.seek(n, 1)
            return None
        return self.take(n).decode("utf-8", "replace")

    def value(self, t: int, depth: int = 0):
        if t == 8:
            return self.string()
        if t == 9:
            if depth >= MAX_DEPTH:
                raise GgufError("arrays nested too deep")
            et, n = self.num("<I"), self.num("<Q")
            if n > self.left():
                raise GgufError(f"an array of {n} elements in a file with {self.left()} bytes left")
            if et in SCALAR_SIZE:
                if n * SCALAR_SIZE[et] > self.left():
                    raise GgufError("an array longer than the file")
                self.f.seek(n * SCALAR_SIZE[et], 1)
            elif et == 8:
                for _ in range(n):
                    self.string(keep=0)
            elif et == 9:
                for _ in range(n):
                    self.value(9, depth + 1)
            else:
                raise GgufError(f"unknown metadata array element type {et}")
            return None
        if t in SCALAR:
            return self.num(SCALAR[t])
        raise GgufError(f"unknown metadata value type {t}")


def parse(path: Path) -> dict:
    """{version, kv (scalars and short strings only), tensors [(name, dims, type, offset)], data_start, alignment, size}."""
    size = path.stat().st_size
    with open(path, "rb") as f:
        r = _Reader(f, size)
        if r.take(4) != b"GGUF":
            raise GgufError("not a GGUF file (bad magic)")
        version = r.num("<I")
        if version not in (2, 3):
            raise GgufError(f"GGUF version {version} (little-endian 2 and 3 are read)")
        n_tensors, n_kv = r.num("<Q"), r.num("<Q")
        if n_tensors > size // 24 or n_kv > size // 12:
            raise GgufError(f"header claims {n_tensors} tensors and {n_kv} metadata entries in a {size} byte file")
        kv: Dict[str, object] = {}
        for _ in range(n_kv):
            key = r.string(keep=1 << 16)
            if key is None:
                raise GgufError("a metadata key longer than 64 KiB")
            kv[key] = r.value(r.num("<I"))
        tensors = []
        for _ in range(n_tensors):
            name = r.string(keep=1 << 16)
            nd = r.num("<I")
            if nd > 8:
                raise GgufError(f"tensor with {nd} dimensions")
            dims = [r.num("<Q") for _ in range(nd)]
            gt, off = r.num("<I"), r.num("<Q")
            tensors.append((name, dims, gt, off))
        alignment = kv.get("general.alignment", 32)
        if not isinstance(alignment, int) or alignment <= 0 or alignment & (alignment - 1):
            raise GgufError(f"alignment {alignment!r} is not a power of two")
        pos = f.tell()
    return {"version": version, "kv": kv, "tensors": tensors, "alignment": alignment, "size": size,
            "data_start": (pos + alignment - 1) // alignment * alignment}


def data_end(p: dict) -> int:
    """Where the last tensor's data ends, from the tensor table. GgufError when a type is not known."""
    end = p["data_start"]
    for name, dims, gt, off in p["tensors"]:
        if gt not in GGML:
            raise GgufError(f"unknown ggml type {gt} (tensor {name}); the end of the file cannot be checked")
        block, nbytes = GGML[gt]
        n = 1
        for d in dims:
            n *= d
        if n % block:
            raise GgufError(f"tensor {name}: {n} elements is not a whole number of {block}-element blocks")
        end = max(end, p["data_start"] + off + n // block * nbytes)
    return end


def trailing_bytes(path: Path, end: int, alignment: int) -> int:
    """Bytes after `end` that are not the zero padding that aligns it. Negative: the file stops that far short."""
    size = path.stat().st_size
    after = size - end
    if after <= 0:
        return after
    pad = (-end) % alignment
    with open(path, "rb") as f:
        f.seek(end)
        head = f.read(min(after, pad))
    if after >= pad and not any(head):
        return after - pad
    return after


def _hex(s: str) -> bool:
    return bool(re.fullmatch(r"[0-9a-f]+", s))


def vet_file(path, pinned_sha256: Optional[str] = None, template_pin: Optional[str] = None) -> dict:
    """The vet result for one file. `ok` is True only when `findings` is empty."""
    path = Path(path).expanduser()
    out: dict = {"file": path.name}
    findings: List[str] = []
    try:
        out["size"] = path.stat().st_size
        out["sha256"] = runtime.file_sha256(path) or ""
    except OSError as e:
        out["findings"] = [f"cannot read the file: {e}"]
        out["ok"] = False
        out.pop("sha256", None)
        return out
    if pinned_sha256:
        out["sha256_pinned"] = pinned_sha256.lower()
        if out["sha256"] != pinned_sha256.lower():
            findings.append(f"sha256 is {out['sha256']}, the matrix pins {pinned_sha256.lower()}")
    else:
        findings.append("no sha256 is pinned for this file in the matrix")
    try:
        p = parse(path)
        out.update(gguf_version=p["version"], tensors=len(p["tensors"]), kv=len(p["kv"]), alignment=p["alignment"])
        for k, name in (("general.architecture", "arch"), ("general.name", "name")):
            if isinstance(p["kv"].get(k), str):
                out[name] = p["kv"][k]
        end = data_end(p)
        out["data_end"] = end
        extra = trailing_bytes(path, end, p["alignment"])
        out["trailing_bytes"] = max(extra, 0)
        if extra > 0:
            findings.append(f"{extra} bytes after the last tensor (the file should end at byte {end}, plus alignment padding)")
        elif extra < 0:
            findings.append(f"the file ends {-extra} bytes short of the last tensor's data (truncated or partial download)")
        for key in sorted(k for k in p["kv"] if k == "tokenizer.chat_template" or k.startswith("tokenizer.chat_template.")):
            t = p["kv"][key]
            if not isinstance(t, str):
                findings.append(f"chat template: {key} is not a readable string")
                continue
            h = hashlib.sha256(t.encode()).hexdigest()
            if key == "tokenizer.chat_template":
                out["template_sha256"] = h
            else:
                out.setdefault("named_template_sha256", {})[key.rsplit(".", 1)[1]] = h
            flags = template_flags(t)
            if flags:
                out.setdefault("template_flags", []).extend(f for f in flags if f not in out.get("template_flags", []))
                findings.append(f"chat template: {key} contains {', '.join(flags)}")
        out.setdefault("template_flags", [])
        if template_pin:
            tp = template_pin.lower()
            out["template_sha256_pinned"] = tp
            if not _hex(tp) or not out.get("template_sha256", "").startswith(tp):
                findings.append(f"chat template: tokenizer.chat_template sha256 {out.get('template_sha256', '(none)')} "
                                f"differs from the pinned {tp}")
    except GgufError as e:
        findings.append(f"the GGUF header cannot be parsed: {e}" if "not a GGUF" not in str(e) else str(e))
    except (OSError, struct.error) as e:
        findings.append(f"the GGUF header cannot be parsed: {e}")
    out["findings"] = findings
    out["ok"] = not findings
    return out
