"""Host-side helpers for a remote (OpenRouter) runtime: the key's own checks and the leak search.

Nothing here runs in the sandbox. The key is read from its file at the moment it is needed and never kept, logged or put
in an exception message: every error names what is wrong, never the value.
"""
import json
import urllib.error
import urllib.request
from pathlib import Path
from typing import Iterable, List

from .bridge import UpstreamError, key_forms, load_key_file, parse_upstream

SCAN_CHUNK = 1 << 20


class KeyRefused(Exception):
    """The key must not be used."""


def check_key(upstream: str, key_file, insecure: bool = False, timeout: float = 15.0) -> dict:
    """GET <upstream>/v1/key with the key (host side only, never the agent) and return its `data`. A management key is refused:
    it can mint other keys, so it belongs in the user's dashboard and never on the bench path. An answer that cannot be read
    refuses too, rather than assuming the key is an ordinary one."""
    try:
        key = load_key_file(str(key_file))
        up = parse_upstream(upstream, key, insecure)
    except UpstreamError as e:
        raise KeyRefused(str(e))
    url = f"{'https' if up.tls else 'http'}://{up.host}:{up.port}{up.prefix}/v1/key"
    request = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as r:
            data = json.loads(r.read(1 << 20))["data"]
        if not isinstance(data, dict):
            raise ValueError("data is not an object")
    except urllib.error.HTTPError as e:
        raise KeyRefused(f"the key's own limits cannot be read: HTTP {e.code}")
    except (OSError, ValueError, KeyError) as e:
        raise KeyRefused(f"the key's own limits cannot be read: {e.__class__.__name__}")
    if data.get("is_management_key") or data.get("is_provisioning_key"):
        raise KeyRefused("this is a management key: refused. It can mint other keys, so it stays in the dashboard; use an ordinary, capped key")
    return data


def scan_artifacts(key_file, roots: Iterable) -> List[Path]:
    """The files under `roots` (files or directories; a missing one is skipped) that hold the key, raw or as base64. Returns
    paths only. Symlinks are not followed: the agent could point one anywhere."""
    forms = key_forms(load_key_file(str(key_file)))
    keep = max(len(f) for f in forms) - 1
    hits: List[Path] = []
    for root in map(Path, roots):
        files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file() and not p.is_symlink()) if root.is_dir() else []
        for f in files:
            try:
                with open(f, "rb") as fh:
                    tail = b""
                    while chunk := fh.read(SCAN_CHUNK):
                        window = tail + chunk
                        if any(x in window for x in forms):
                            hits.append(f)
                            break
                        tail = window[-keep:] if keep else b""
            except OSError:
                continue
    return hits
