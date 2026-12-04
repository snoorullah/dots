import QtQuick
import QtTest
import "../js/Close.js" as C
import "../js/Metrics.js" as M
import "../js/Keys.js" as K

// js/Close.js: the Time > Close view-model. Made-up numbers only. The document below is the
// contract's example (docs/contracts/close-json.md): one gap, one day_kind, one attest and one
// invariant, month still open.
TestCase {
    name: "Close"

    function mk(extra) {
        var d = {
            v: 1, ts: 1764547200, today: "2026-12-01", month: "2026-11", state: "open",
            figure: { workedMin: 6000, targetMin: 9000, deltaMin: -3000, basis: "net+wfh" },
            items: [
                { kind: "gap", day: "2026-11-30", ref: "2026-11-30T1764521444", summary: "23:00-23:37, 37 min", blocking: true,
                  choices: [{ key: "working", label: "I was working" }, { key: "dinner", label: "Dinner" }, { key: "break", label: "Break" }] },
                { kind: "day_kind", day: "2026-11-12", ref: "2026-11-12", summary: "working day with no activity", blocking: true,
                  choices: [{ key: "leave_paid", label: "Paid leave" }, { key: "leave_unpaid", label: "Unpaid leave" }] },
                { kind: "attest", day: "2026-11-30", ref: "2026-11-30", summary: "net 2h48m of target 8h00m", blocking: true,
                  choices: [{ key: "confirmed", label: "Confirmed" }, { key: "disputed", label: "Disputed" }] },
                { kind: "invariant", day: null, ref: "aw:lower-bound", summary: "AW-sourced net above measured", blocking: true, choices: [], fix: "a gap escaped deduction" }
            ],
            counts: { gap: 1, day_kind: 1, attest: 1, invariant: 1 }
        }
        for (var k in extra) d[k] = extra[k]
        return d
    }
    function ok(extra) { return C.parse(JSON.stringify(mk(extra)), 1764547300) }

    // ---- parse: the four states, in Metrics.parse's shape ----
    function test_parse_states() {
        compare(C.parse("", 0).state, "missing")
        compare(C.parse(null, 0).state, "missing")
        compare(C.parse("{not json", 0).state, "invalid")
        compare(C.parse("[1]", 0).state, "invalid")
        compare(C.parse("42", 0).state, "invalid")
        compare(C.parse(JSON.stringify({ month: null }), 0).state, "invalid")   // no v
        compare(C.parse(JSON.stringify({ v: 1.5, month: null }), 0).state, "invalid")
        compare(C.parse(JSON.stringify({ v: 0, month: null }), 0).state, "invalid")
        var p = ok({})
        compare(p.state, "ok"); compare(p.doc.month, "2026-11"); compare(p.ageSec, 100)
        compare(C.parse(JSON.stringify(mk({})), 0).ageSec, -1)
    }
    function test_parse_shape_is_checked() {
        compare(ok({ month: "November" }).state, "invalid")
        compare(ok({ state: "closed" }).state, "invalid")
        compare(ok({ items: "none" }).state, "invalid")
        compare(C.parse(JSON.stringify({ v: 1, ts: 1, month: null }), 0).state, "ok")
    }
    // the contract: a reader that does not know a higher v shows the empty state
    function test_version_gate() {
        var p = ok({ v: 2 })
        compare(p.state, "version"); compare(p.v, 2); compare(p.doc, null)
        compare(C.parse(JSON.stringify({ v: 99, anything: [] }), 0).state, "version")
        compare(C.model(p.doc), null)
        verify(C.emptyText(p, false).indexOf("version 2") >= 0)
        verify(C.emptyText(p, false).indexOf("version 1") >= 0)
    }

    // ---- where the file lives (timetrack's config.py) ----
    function test_state_dir() {
        compare(C.stateDir("/x/state", "/data", "/home/u"), "/x/state")
        compare(C.stateDir("", "/data", "/home/u"), "/data/timetrack")
        compare(C.stateDir(undefined, "", "/home/u"), "/home/u/.local/share/timetrack")
        compare(C.stateDir("", undefined, "/home/u"), "/home/u/.local/share/timetrack")
    }

    // ---- row model ----
    function test_open_rows() {
        var m = C.model(ok({}).doc)
        compare(m.kind, "open"); compare(m.month, "2026-11"); compare(m.monthLabel, "Nov 2026")
        compare(m.rows.length, 4); compare(m.blocking, 4)
        compare(m.rows.map(function (r) { return r.kind }).join(","), "gap,day_kind,attest,invariant")
        compare(m.rows[0].ref, "2026-11-30T1764521444")   // the natural key passes through untouched
        compare(m.rows[0].dayLabel, "Mon 30 Nov")
        compare(m.rows[0].choices.map(function (c) { return c.key }).join(","), "working,dinner,break")
        compare(m.rows[0].choices[0].label, "I was working")
        compare(m.rows[0].readOnly, false)
        compare(m.rows[2].ref, "2026-11-30")
        compare(m.counts.map(function (c) { return c.kind + ":" + c.n }).join(","), "gap:1,day_kind:1,attest:1,invariant:1")
        compare(m.submit, "")   // nothing to freeze while items block
    }
    function test_invariant_is_read_only() {
        var m = C.model(ok({}).doc), r = m.rows[3]
        compare(r.readOnly, true); compare(r.choices.length, 0); compare(r.fix, "a gap escaped deduction"); compare(r.dayLabel, "")
        // a hostile file that gives an invariant choices still gets none (contract rule 2)
        var d = mk({})
        d.items[3].choices = [{ key: "working", label: "x" }]
        compare(C.model(d).rows[3].choices.length, 0)
    }
    function test_choices_are_cleaned() {
        var d = mk({})
        d.items[0].choices = [{ key: "working", label: "Working" }, { label: "no key" }, null, { key: "", label: "empty" }, { key: "dinner" }]
        var c = C.model(d).rows[0].choices
        compare(c.length, 2); compare(c[1].key, "dinner"); compare(c[1].label, "dinner")
        d.items[0].choices = "nope"
        compare(C.model(d).rows[0].readOnly, true)
    }
    function test_figure_line() {
        compare(C.model(ok({}).doc).figure, "Worked 100:00 of 150:00, behind by 50:00 (net+wfh)")
        compare(C.figureLine({ workedMin: 9100, targetMin: 9000, deltaMin: 100 }), "Worked 151:40 of 150:00, ahead by 1:40")
        compare(C.figureLine({ workedMin: 9000, targetMin: 9000, deltaMin: 0, basis: "net" }), "Worked 150:00 of 150:00, on target (net)")
        // absent or partial: no line at all, never zeros
        compare(C.model(ok({ figure: undefined }).doc).figure, "")
        compare(C.figureLine({ workedMin: 6000, targetMin: 9000 }), "")
        compare(C.figureLine({ workedMin: "6000", targetMin: 9000, deltaMin: 0 }), "")
        compare(C.figureLine(null), "")
    }
    function test_other_states() {
        var n = C.model(ok({ month: null, state: undefined, items: undefined, figure: undefined }).doc)
        compare(n.kind, "none"); compare(n.rows.length, 0); compare(n.monthLabel, "")
        var r = C.model(ok({ state: "ready", items: [] }).doc)
        compare(r.kind, "ready"); compare(r.rows.length, 0)
        compare(r.submit, "timetrack submit --month 2026-11 --yes")
        var f = C.model(ok({ state: "frozen", items: [] }).doc)
        compare(f.kind, "frozen"); compare(f.submit, "")
        compare(f.figure, "Worked 100:00 of 150:00, behind by 50:00 (net+wfh)")
        // items of a ready or frozen month are not drawn as a list
        compare(C.model(ok({ state: "frozen" }).doc).rows.length, 0)
        compare(C.model(null), null)
    }
    function test_no_freeze_in_the_model() {
        var m = C.model(ok({}).doc)
        compare(JSON.stringify(m).indexOf("submit --month"), -1)
        var keys = [], rd = C.model(ok({ state: "ready", items: [] }).doc)
        for (var k in rd) keys.push(k)
        compare(keys.indexOf("freeze"), -1)
    }
    function test_empty_text() {
        verify(C.emptyText({ state: "missing" }, false).indexOf("timetrack close --refresh") >= 0)
        verify(C.emptyText({ state: "missing" }, false).indexOf("asked for") < 0)
        verify(C.emptyText({ state: "missing" }, true).indexOf("A refresh was asked for") >= 0)
        verify(C.emptyText({ state: "invalid" }, true).indexOf("not valid") >= 0)
        compare(C.emptyText({ state: "ok" }, true), "")
        verify(C.emptyText(null, false).indexOf("No close.json") >= 0)
    }

    // ---- cursor and answers ----
    function test_cursor() {
        var m = C.model(ok({}).doc)
        compare(C.rowCount(m), 4); compare(C.choiceCount(m, 0), 3); compare(C.choiceCount(m, 3), 0); compare(C.choiceCount(m, 9), 0)
        compare(C.rowCount(C.model(ok({ state: "ready", items: [] }).doc)), 0)
        compare(C.rowCount(null), 0)
        var c = C.clampCursor(m, 9, 9)
        compare(c.row, 3); compare(c.col, 0)
        c = C.clampCursor(m, 0, 9)
        compare(c.row, 0); compare(c.col, 2)
        c = C.clampCursor(C.model(ok({ month: null }).doc), 5, 5)
        compare(c.row, 0); compare(c.col, 0)
    }
    function test_answer_for() {
        var m = C.model(ok({}).doc)
        var a = C.answerFor(m, 0, 1)
        compare(a.ok, true); compare(a.ref, "2026-11-30T1764521444"); compare(a.key, "dinner"); compare(a.label, "Dinner")
        compare(a.what, "Mon 30 Nov, 23:00-23:37, 37 min")
        a = C.answerFor(m, 2, 0)
        compare(a.ref, "2026-11-30"); compare(a.key, "confirmed")
        a = C.answerFor(m, 3, 0)
        compare(a.ok, false); verify(a.why.indexOf("a gap escaped deduction") >= 0); verify(a.why.indexOf("Nothing to answer") === 0)
        compare(C.answerFor(m, 7, 0).ok, false)
        compare(C.answerFor(m, 0, 7).ok, false)
        compare(C.answerFor(null, 0, 0).ok, false)
        compare(C.answerFor(C.model(ok({ state: "ready", items: [] }).doc), 0, 0).ok, false)
    }

    // ---- Metrics.dims and Metrics.nav for the close sub-tab ----
    function test_dims_for_close() {
        var m = C.model(ok({}).doc)
        var d = M.dims(null, { sub: "close", row: 0 }, { closeRows: C.rowCount(m), closeCols: C.choiceCount(m, 0) })
        compare(d.rows, 4); compare(d.cols, 3)
        d = M.dims(null, { sub: "close", row: 1 }, { closeRows: C.rowCount(m), closeCols: C.choiceCount(m, 1) })
        compare(d.rows, 4); compare(d.cols, 2)
        d = M.dims(null, { sub: "close", row: 3 }, { closeRows: 4, closeCols: 0 })
        compare(d.rows, 4); compare(d.cols, 1)
        d = M.dims(null, { sub: "close", row: 0 }, {})
        compare(d.rows, 1); compare(d.cols, 1)
    }
    function test_nav_for_close() {
        var st = { sub: "close", zone: "list", row: 0, col: 0, period: 1, weekOff: 0, detail: false, scroll: 0 }
        var d = { rows: 4, cols: 3 }
        var r = M.nav(st, "col", 1, d)
        compare(r.st.col, 1); compare(r.effect, "")
        r = M.nav(r.st, "col", 5, d)
        compare(r.st.col, 2)
        r = M.nav(r.st, "move", 1, { rows: 4, cols: 2 })
        compare(r.st.row, 1); compare(r.st.col, 0)   // another item starts on its first answer
        r = M.nav(r.st, "move", 9, { rows: 4, cols: 1 })
        compare(r.st.row, 3)
        r = M.nav(r.st, "primary", null, { rows: 4, cols: 1 })
        compare(r.effect, "answer")
        r = M.nav(st, "primary", null, d)
        compare(r.effect, "answer"); compare(r.st.row, 0)
        r = M.nav(st, "period", 1, d)
        compare(r.st.period, 1)   // p has no meaning here
    }

    // ---- the registry stays in step across its four lists ----
    function test_close_sits_after_report() {
        var ids = M.SUBS.map(function (s) { return s[0] })
        compare(ids.indexOf("close"), ids.indexOf("report") + 1)
        compare(M.subId("Close"), "close"); compare(M.subName("close"), "Close")
        compare(ids.join(","), K.SUBTABS.join(","))
        compare(M.SUBS.map(function (s) { return s[1] }).join("|"),
                "Today|Week|Days|Heatmap|Focus zones|Progress|Report|Close|Screen and health|Reminders|Agents")
    }
    function test_close_keys() {
        var st = { page: "time", sub: "close", zone: "list", mode: "", kind: "", pending: "", filterActive: false }
        var ev = function (t) { return { key: 0, text: t, shift: false, ctrl: false, alt: false } }
        compare(K.resolve(ev("r"), st).action, "act.run")
        compare(K.resolve(ev("h"), st).action, "col"); compare(K.resolve(ev("l"), st).arg, 1)
        compare(K.resolve(ev("j"), st).action, "move")
        compare(K.resolve({ key: 0x01000004, text: "", shift: false, ctrl: false, alt: false }, st).action, "primary")
        // no key on this page freezes anything, and digits stay global page switches
        var acts = K.actionList(st)
        compare(acts.length, 1); compare(acts[0][1], "run")
        compare(K.resolve(ev("5"), st).action, "tab")
        compare(K.resolve(ev("s"), st).action, "")
        compare(K.resolve(ev("y"), st).action, "")
    }
    function test_close_hints() {
        ["tabs", "list", "detail"].forEach(function (z) { compare(M.hints("close", z).length, 5) })
        var keys = M.hints("close", "list").map(function (h) { return h[0] }).join(" ")
        verify(keys.indexOf("h l") >= 0); verify(keys.indexOf("r") >= 0); verify(keys.indexOf("Enter") >= 0)
        var labels = M.hints("close", "list").map(function (h) { return h[1] }).join(" ")
        verify(labels.indexOf("submit") < 0 && labels.indexOf("freeze") < 0)
    }
}
