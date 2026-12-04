// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Shaik Noorullah Shareef
//
// View-model for the Time > Close sub-tab (contract: docs/contracts/close-json.md). timetrack
// writes close.json; this file only reads it and shapes it for drawing: which state the month
// is in, one row per item, the choices of the selected row and the cursor that moves over them.
// Pure functions with no QML imports, so qmltestrunner covers them without a compositor.
// The tab PREPARES a month. Nothing here builds a freeze: the submit line is text for the user
// to type. A key the file leaves out is a key the page says is missing, never a zero.
.pragma library
.import "Metrics.js" as M

var KNOWN_V = 1
var KINDS = { gap: "Unaccounted time", day_kind: "What kind of day", attest: "Confirm the day", invariant: "Check" }
var MONTH_RE = /^[0-9]{4}-[0-9]{2}$/
var STATES = ["open", "ready", "frozen"]

// where close.json lives: timetrack's own state dir, resolved the way its config.py does
// (TIMETRACK_STATE_DIR, else $XDG_DATA_HOME or ~/.local/share, then /timetrack)
function stateDir(override, xdgData, home) {
    if (override) return String(override)
    return (xdgData ? String(xdgData) : String(home || "") + "/.local/share") + "/timetrack"
}

// ---- file -------------------------------------------------------------------------------
// -> { state: missing | invalid | version | ok, doc, v, ageSec }. Same shape as Metrics.parse.
// A document from a newer writer (v above KNOWN_V) is the "version" state: the page shows its
// empty state instead of guessing at fields it has not seen.
function parse(text, nowTs) {
    if (text === null || text === undefined || text === "") return { state: "missing", doc: null, ageSec: -1 }
    var d = null
    try { d = JSON.parse(text) } catch (e) { d = null }
    if (!d || typeof d !== "object" || Array.isArray(d)) return { state: "invalid", doc: null, ageSec: -1 }
    var v = Number(d.v)
    if (!(v >= 1) || Math.floor(v) !== v) return { state: "invalid", doc: null, ageSec: -1 }
    if (v > KNOWN_V) return { state: "version", v: v, doc: null, ageSec: -1 }
    if (d.month !== null && !(typeof d.month === "string" && MONTH_RE.test(d.month))) return { state: "invalid", doc: null, ageSec: -1 }
    if (d.month !== null && (STATES.indexOf(d.state) < 0 || !Array.isArray(d.items))) return { state: "invalid", doc: null, ageSec: -1 }
    var age = (Number(d.ts) > 0 && Number(nowTs) > 0) ? Math.max(0, nowTs - d.ts) : -1
    return { state: "ok", doc: d, ageSec: age }
}

// ---- rows -------------------------------------------------------------------------------
function str(v) { return typeof v === "string" ? v : "" }

function choiceList(it) {
    // an invariant is read-only whatever the file says (contract rule 2)
    if (it.kind === "invariant" || !Array.isArray(it.choices)) return []
    var out = []
    for (var i = 0; i < it.choices.length; i++) {
        var c = it.choices[i]
        if (c && typeof c.key === "string" && c.key !== "") out.push({ key: c.key, label: str(c.label) !== "" ? c.label : c.key })
    }
    return out
}

function rowOf(it) {
    var day = str(it.day)
    var ch = choiceList(it)
    return {
        ref: str(it.ref), kind: str(it.kind), title: KINDS[it.kind] || str(it.kind) || "Item",
        day: day, dayLabel: day !== "" ? M.dayLabel(day) : "", summary: str(it.summary),
        blocking: it.blocking !== false, choices: ch, fix: str(it.fix), readOnly: ch.length === 0
    }
}

// "Worked 105:33 of 152:00, behind by 46:27 (net+wfh)". "" when the file has no figure or
// leaves a number out: a partial figure is never padded with zeros.
function figureLine(fig) {
    if (!fig || typeof fig !== "object" || !M.num(fig.workedMin) || !M.num(fig.targetMin) || !M.num(fig.deltaMin)) return ""
    var d = Math.round(fig.deltaMin)
    var gap = d === 0 ? "on target" : (d < 0 ? "behind by " + M.hm(-d) : "ahead by " + M.hm(d))
    return "Worked " + M.hm(fig.workedMin) + " of " + M.hm(fig.targetMin) + ", " + gap + (str(fig.basis) !== "" ? " (" + fig.basis + ")" : "")
}

// The month as the tab draws it. kind: none (nothing to close) | open | ready | frozen.
// -> null when there is no document at all (the tab then shows the file state instead).
function model(doc) {
    if (!doc) return null
    if (doc.month === null || doc.month === undefined) return { kind: "none", month: "", monthLabel: "", figure: "", rows: [], counts: [], blocking: 0, submit: "" }
    var rows = []
    if (doc.state === "open") for (var i = 0; i < doc.items.length; i++) if (doc.items[i] && typeof doc.items[i] === "object") rows.push(rowOf(doc.items[i]))
    var counts = [], at = {}
    rows.forEach(function (r) {
        if (at[r.kind] === undefined) { at[r.kind] = counts.length; counts.push({ kind: r.kind, title: r.title, n: 0 }) }
        counts[at[r.kind]].n++
    })
    return {
        kind: doc.state, month: doc.month, monthLabel: M.monthLabel(doc.month), figure: figureLine(doc.figure), rows: rows, counts: counts,
        blocking: rows.filter(function (r) { return r.blocking }).length,
        submit: doc.state === "ready" ? "timetrack submit --month " + doc.month + " --yes" : ""
    }
}

// ---- cursor -----------------------------------------------------------------------------
function rowCount(m) { return m && m.kind === "open" ? m.rows.length : 0 }
function choiceCount(m, row) { return m && m.kind === "open" && m.rows[row] ? m.rows[row].choices.length : 0 }

// keep the cursor on a real row and a real choice after the file changed under it
function clampCursor(m, row, col) {
    var r = Math.max(0, Math.min(row, rowCount(m) - 1))
    if (r < 0) r = 0
    return { row: r, col: Math.max(0, Math.min(col, choiceCount(m, r) - 1)) }
}

// What Enter would send for the cursor. -> { ok, ref, key, label, what } or { ok: false, why }
function answerFor(m, row, col) {
    var r = m && m.kind === "open" ? m.rows[row] : null
    if (!r) return { ok: false, why: "Nothing selected." }
    if (r.readOnly) return { ok: false, why: "Nothing to answer here. " + (r.fix !== "" ? r.fix + "." : "It clears when the days beneath it are answered.") }
    var c = r.choices[col]
    if (!c) return { ok: false, why: "Pick an answer with h and l first." }
    return { ok: true, ref: r.ref, key: c.key, label: c.label, what: (r.dayLabel !== "" ? r.dayLabel + ", " : "") + r.summary }
}

// ---- words for the states that have no list ----------------------------------------------
// parsed is parse()'s result; asked is true once a refresh was requested this session.
function emptyText(parsed, asked) {
    var ask = asked ? " A refresh was asked for just now; this page updates when it lands." : ""
    if (!parsed || parsed.state === "missing") return "No close.json yet. Run timetrack close --refresh to write it." + ask
    if (parsed.state === "invalid") return "close.json is not valid JSON or has an unexpected shape. timetrack close --refresh rewrites it." + ask
    if (parsed.state === "version") return "close.json is version " + parsed.v + "; this build reads version " + KNOWN_V + ". Update the control centre."
    return ""
}
