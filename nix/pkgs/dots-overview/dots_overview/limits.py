"""Claude Code's real rate-limit usage, teed from the status line JSON.

`dots-statusline` pipes the status line document to `dots-overview limits tee`. Only five fields are kept
(ts, sess, model, five_hour, seven_day); cwd, paths, transcript path, cost and prompt text are never written.
`obs` reads the rows to replace its token-count proxy with the real weekly percentage.
"""
import json
import math
import os
import re
from pathlib import Path

from . import config

PATH = config.STATE_DIR / "limits.jsonl"
DEDUPE_SEC = 600
WEEK = 7 * 86400
_ID = re.compile(r"[A-Za-z0-9._-]{1,64}")


def _id(v):
    return v if isinstance(v, str) and _ID.fullmatch(v) else ""


def _window(w):
    if not isinstance(w, dict):
        return None
    pct, rs = w.get("used_percentage"), w.get("resets_at")
    if isinstance(pct, bool) or not isinstance(pct, (int, float)) or not math.isfinite(pct) or not 0 <= pct <= 100:
        return None
    if isinstance(rs, bool) or not isinstance(rs, int) or rs <= 0:
        return None
    return {"pct": float(pct), "resets_at": rs}


def parse(doc, now):
    """The row to keep for one status line document, or None when it carries no usable window."""
    if not isinstance(doc, dict):
        return None
    rl = doc.get("rate_limits")
    rl = rl if isinstance(rl, dict) else {}
    five, seven = _window(rl.get("five_hour")), _window(rl.get("seven_day"))
    if five is None and seven is None:
        return None
    model = doc.get("model")
    return {"ts": int(now), "sess": _id(doc.get("session_id")),
            "model": _id(model.get("id") if isinstance(model, dict) else None),
            "five_hour": five, "seven_day": seven}


def read_rows(path):
    rows = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if isinstance(r, dict):
                    rows.append(r)
    except OSError:
        pass
    return rows


def tee(text, path=None, now=None):
    """Append the row for `text` unless it repeats the last one within 10 minutes. Never raises."""
    try:
        import time
        now = time.time() if now is None else now
        row = parse(json.loads(text), now)
        if row is None:
            return False
        path = Path(path or PATH)
        rows = read_rows(path)
        if rows:
            last = rows[-1]
            if (last.get("five_hour") == row["five_hour"] and last.get("seven_day") == row["seven_day"]
                    and isinstance(last.get("ts"), (int, float)) and 0 <= row["ts"] - last["ts"] < DEDUPE_SEC):
                return False
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        with os.fdopen(fd, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, sort_keys=True) + "\n")
        return True
    except Exception:
        return False


def _seven(r):
    s = r.get("seven_day")
    if not isinstance(s, dict):
        return None
    pct, rs = s.get("pct"), s.get("resets_at")
    if isinstance(pct, bool) or not isinstance(pct, (int, float)) or isinstance(rs, bool) or not isinstance(rs, (int, float)):
        return None
    if not isinstance(r.get("ts"), (int, float)):
        return None
    return s


def latest(rows, now, max_age=21600):
    """The newest row whose weekly window is still open and whose sample is fresh."""
    best = None
    for r in rows:
        s = _seven(r)
        if s and s["resets_at"] > now and r["ts"] >= now - max_age and (best is None or r["ts"] > best["ts"]):
            best = r
    return best


def project(rows, now):
    """Where the weekly percentage stands and where it is heading at the reset. None without a fresh sample."""
    cur = latest(rows, now)
    if cur is None:
        return None
    resets = cur["seven_day"]["resets_at"]
    pct = cur["seven_day"]["pct"]
    start = resets - WEEK
    same = [r for r in rows if _seven(r) and r["seven_day"]["resets_at"] == resets and r["ts"] >= start]
    first = min(same, key=lambda r: r["ts"]) if same else cur
    if cur["ts"] - first["ts"] >= 3600:
        rate = (pct - first["seven_day"]["pct"]) / (cur["ts"] - first["ts"])
    else:
        rate = pct / max(3600, now - start)
    proj = round(pct + max(0, rate) * max(0, resets - now), 1)
    return {"pct": pct, "resetsAt": resets, "projectedAtReset": proj, "sampleTs": cur["ts"], "source": "limits"}
