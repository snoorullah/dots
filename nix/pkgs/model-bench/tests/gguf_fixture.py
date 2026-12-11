"""Synthetic GGUF files for the vet tests: a real header, metadata and tensor table, tiny tensors. No model
weights are involved; what the tests need is the layout (alignment, padding, where the data ends)."""
import hashlib
import struct
from pathlib import Path
from typing import List, Optional, Tuple

CLEAN_TEMPLATE = ("{%- for m in messages %}<|im_start|>{{ m.role }}\n{{ m.content }}<|im_end|>\n{%- endfor %}"
                  "{%- if add_generation_prompt %}<|im_start|>assistant\n{%- endif %}")


def _s(x: str) -> bytes:
    b = x.encode()
    return struct.pack("<Q", len(b)) + b


def _kv(key: str, value) -> bytes:
    if isinstance(value, str):
        return _s(key) + struct.pack("<I", 8) + _s(value)
    if isinstance(value, bool):
        return _s(key) + struct.pack("<I", 7) + struct.pack("<?", value)
    if isinstance(value, int):
        return _s(key) + struct.pack("<I", 4) + struct.pack("<I", value)
    if isinstance(value, list) and value and isinstance(value[0], str):     # array of strings (a vocab)
        return _s(key) + struct.pack("<I", 9) + struct.pack("<I", 8) + struct.pack("<Q", len(value)) + b"".join(_s(v) for v in value)
    if isinstance(value, list):                                              # array of f32 (token scores)
        return _s(key) + struct.pack("<I", 9) + struct.pack("<I", 6) + struct.pack("<Q", len(value)) + struct.pack(f"<{len(value)}f", *value)
    raise TypeError(value)


def build_gguf(path: Path, template: Optional[str] = CLEAN_TEMPLATE, trailing: bytes = b"", alignment: int = 32,
               extra_kv: Optional[dict] = None, pad_last: bool = True, truncate: int = 0,
               extra_templates: Optional[dict] = None) -> str:
    """Writes the file, returns its sha256. Two tensors: 64 x f32 (type 0) and 64 x q8_0 (type 8, 2 blocks of 34 bytes)."""
    kv = {"general.architecture": "llama", "general.name": "synthetic", "tokenizer.ggml.tokens": ["<a>", "<b>", "c"],
          "tokenizer.ggml.scores": [0.0, -1.0, -2.0]}
    if alignment != 32:
        kv["general.alignment"] = alignment
    if template is not None:
        kv["tokenizer.chat_template"] = template
    for name, t in (extra_templates or {}).items():
        kv[f"tokenizer.chat_template.{name}"] = t
    kv.update(extra_kv or {})
    tensors: List[Tuple[str, List[int], int, bytes]] = [("w0", [64], 0, bytes(range(256))), ("w1", [64], 8, b"\x07" * 68)]
    head = b"GGUF" + struct.pack("<IQQ", 3, len(tensors), len(kv)) + b"".join(_kv(k, v) for k, v in kv.items())
    infos, off = b"", 0
    for name, dims, gt, data in tensors:
        infos += _s(name) + struct.pack("<I", len(dims)) + b"".join(struct.pack("<Q", d) for d in dims) + struct.pack("<IQ", gt, off)
        off += (len(data) + alignment - 1) // alignment * alignment
    out = head + infos
    out += b"\0" * (-len(out) % alignment)
    for i, (_, _, _, data) in enumerate(tensors):
        out += data
        if pad_last or i < len(tensors) - 1:
            out += b"\0" * (-len(data) % alignment)
    out += trailing
    if truncate:
        out = out[:-truncate]
    Path(path).write_bytes(out)
    return hashlib.sha256(out).hexdigest()
