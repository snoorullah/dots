"""Gate for py-inbox-one-stale-window: `alerts show`, the dashboard count and the brief must agree on when a
firing alert is stale, and that window must come from rules.toml [alerts] stale_hours."""
import os
import sys
import tempfile

sys.dont_write_bytecode = True
tmp = tempfile.mkdtemp(prefix="stale-window.")
os.environ.update(DOTS_INBOX_TEST="1", DOTS_INBOX_MAIL=tmp, XDG_CONFIG_HOME=tmp + "/cfg", XDG_STATE_HOME=tmp + "/state",
                  DOTS_OVERVIEW_STATE_DIR=tmp + "/ov")
sys.path.insert(0, "nix/pkgs/dots-inbox")
from dots_inbox import alerts, brief, config, db  # noqa: E402

failed = 0


def eq(label, got, want):
    global failed
    if got != want:
        print(f"FAIL {label}: got {got!r}, want {want!r}")
        failed = 1


brief.mail.count = lambda q: 0          # no notmuch here
NOW = 2_000_000_000
H = 3600
AGES_H = {"a1": 1, "a3": 3, "a5": 5, "a7": 7, "a13": 13}      # hours since the last mail about each firing alert


def fresh_db():
    conn = db.open_db()
    conn.execute("DELETE FROM alert_state")
    for name, h in AGES_H.items():
        conn.execute("INSERT INTO alert_state(name,scope,severity,state,since_unix,last_unix,repeats) VALUES(?,?,?,?,?,?,1)",
                     (name, "scope", "WARN", "firing", NOW - (h + 1) * H, NOW - h * H))
    conn.execute("INSERT INTO alert_state(name,scope,severity,state,since_unix,last_unix,repeats) VALUES('done','s','WARN','resolved',?,?,1)",
                 (NOW - H, NOW - H))
    conn.commit()
    return conn


def seen(rules):
    """(alerts.firing names, brief.counts alerts_firing, brief alerts section names) under a given rules.toml"""
    config.rules = lambda: rules
    conn = fresh_db()
    f = sorted(r["name"] for r in alerts.firing(conn, now=NOW))
    c = brief.counts(conn, now=NOW)["alerts_firing"]
    lines, _ = brief._alerts(conn, NOW - 16 * H, NOW)
    b = sorted(x.split("`")[1] for x in lines if x.startswith("- "))
    return f, c, b


def agree(label, rules, want):
    f, c, b = seen(rules)
    eq(label + ": alerts.firing", f, want)
    eq(label + ": brief.counts", c, len(want))
    eq(label + ": brief alerts section", b, want)


agree("default (no [alerts])", {}, ["a1", "a3", "a5"])
agree("empty [alerts]", {"alerts": {}}, ["a1", "a3", "a5"])
agree("stale_hours = 2", {"alerts": {"stale_hours": 2}}, ["a1"])
agree("stale_hours = 4", {"alerts": {"stale_hours": 4}}, ["a1", "a3"])
agree("stale_hours = 1.5 (float)", {"alerts": {"stale_hours": 1.5}}, ["a1"])
agree("stale_hours = 24", {"alerts": {"stale_hours": 24}}, ["a1", "a13", "a3", "a5", "a7"])
agree("stale_hours as a string number", {"alerts": {"stale_hours": "4"}}, ["a1", "a3"])
for label, bad in (("zero", 0), ("negative", -3), ("text", "soon"), ("none-ish", []), ("nan", float("nan")), ("inf", float("inf"))):
    agree("unusable stale_hours (" + label + ") means the 6 h default", {"alerts": {"stale_hours": bad}}, ["a1", "a3", "a5"])

# the window is read at call time, not frozen at import
config.rules = lambda: {"alerts": {"stale_hours": 2}}
conn = fresh_db()
eq("first read", [r["name"] for r in alerts.firing(conn, now=NOW)], ["a1"])
config.rules = lambda: {"alerts": {"stale_hours": 8}}
eq("second read follows the config", sorted(r["name"] for r in alerts.firing(conn, now=NOW)), ["a1", "a3", "a5", "a7"])

# one source of truth: the old constants are gone from the code
for mod, names in ((alerts, ("STALE_S",)), (brief, ("ALERT_STALE",))):
    for n in names:
        if hasattr(mod, n):
            print(f"FAIL {mod.__name__}.{n} still exists: two windows can drift again")
            failed = 1
sys.exit(failed)
