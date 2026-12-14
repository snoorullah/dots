import QtQuick
import QtTest
import "../js/Obs.js" as O

// js/Obs.js: the Observability page. Made-up numbers only.
TestCase {
    name: "Obs"

    readonly property int now: 1761600000
    function limit(age, proj) { return { pct: 61, resetsAt: now + 241200, projectedAtReset: proj === undefined ? 88 : proj, sampleTs: now - age, source: "limits" } }
    function rate(k, n) { return { k: k, n: n, rate: n ? k / n : null, enough: n >= 20 } }
    // PR #92 shape: report.jobs = { cur, prev }; a = applied first try, r = applied after a retry, e = edited, x = applied after escalation, d = discarded, u = unknown
    function jobs(a, r, e, x, d, u) {
        var applied = a + r + x, known = applied + e + d, total = known + (u || 0)
        return { cur: { days: 1, jobs: total, dispositions: { applied: applied, edited: e, discarded: d, unknown: u || 0, open: 0, no_diff: 0 },
                        coverage: rate(known, known + (u || 0)), acceptance: rate(applied + e, known), fpy: rate(a, known), editRate: rate(e, applied + e),
                        discardRate: rate(d, known), retryRate: rate(r, total), escalation: rate(x, known), byKind: {} }, prev: null }
    }
    function full() {
        return { v: 1, day: "2025-10-31", claude: { weeklyFraction: 0.6, limit: limit(180, 92) },
                 kpis: { passRate: { passed: 7, n: 16 } }, savings: { isUpperBound: true },
                 jobs: jobs(27, 8, 4, 5, 2, 3), net: { pt: 2.9, lo: 1.2, hi: 4.6, jobs: 49, coverage: 0.9 },
                 cheapShare: { cheap: 27, total: 87, linesPct: 22 }, overhead: { ratio: 0.36, lo: 0.29, hi: 0.47, jobs: 49, tagged: 49 },
                 minutes: { perDay: 24, asks: 11, review: 9, fix: 4 },
                 coverage: { instrumentation: 2, days: 1, outcomes: rate(46, 49), limits: "limits", trailers: 0.96, tags: 0.84, shadow: 0.6, calib: 0.78, rework: 1, asks: 1 } }
    }
    function tileOf(p, id) { for (var i = 0; i < p.tiles.length; i++) if (p.tiles[i].id === id) return p.tiles[i]; return null }

    function test_empty_null_and_garbage() {
        var cases = [null, 5, "x", []]
        for (var i = 0; i < cases.length; i++) {
            var p = O.page(cases[i], now)
            verify(p.empty)
            compare(p.tiles.length, 6)
            for (var k = 0; k < 6; k++) { compare(p.tiles[k].state, "missing"); compare(p.tiles[k].value, "—") }
            compare(p.data[8].mark, "none")
            compare(p.data[8].text, "no report")
            compare(p.header.text, "data 0/9 ok")
        }
    }

    function test_day_one() {
        var p = O.page({ v: 1, day: "2025-10-31", claude: { weeklyFraction: 1.36, limit: null }, kpis: { passRate: { passed: 7, n: 16 } }, savings: { isUpperBound: true } }, now)
        verify(!p.empty)
        for (var k = 0; k < 6; k++) { compare(p.tiles[k].state, "missing"); compare(p.tiles[k].value, "—"); verify(p.tiles[k].needs !== ""); verify(p.tiles[k].slice !== "") }
        compare(tileOf(p, "limit").lines[0], "proxy: 136% of the old token cap, not the real limit")
        compare(tileOf(p, "fpy").lines[0], "gate passed 7 of 16 runs (gate pass is not landed)")
        compare(tileOf(p, "net").lines[0], "old figure is an upper bound, not savings")
        compare(p.header.text, "data 1/9 ok")
        compare(p.header.week, "day 5 of 7")
    }

    function test_too_few() {
        var r = full(); r.jobs = jobs(4, 2, 1, 0, 0)
        var t = tileOf(O.page(r, now), "fpy")
        compare(t.state, "toofew"); compare(t.chip, "TOO FEW"); compare(t.value, "—")
        compare(t.progress.done, 7); compare(t.progress.total, 20)
    }

    function test_stale_limit() {
        var r = full(); r.claude.limit = limit(10800)
        var t = tileOf(O.page(r, now), "limit")
        compare(t.state, "stale"); compare(t.dim, true); compare(t.chip, "STALE"); compare(t.value, "61%")
        compare(t.unit, "3h old"); compare(t.lines[0], "projection paused")
    }

    function test_partial_overhead() {
        var r = full(); r.overhead.tagged = 31
        var t = tileOf(O.page(r, now), "overhead")
        compare(t.state, "partial"); compare(t.value, "~0.36"); compare(t.chip, "PARTIAL"); compare(t.verdict, "OK")
        verify(t.lines.indexOf("tags on 31 of 49 jobs (63%)") >= 0)
    }

    function test_full() {
        var p = O.page(full(), now)
        var states = p.tiles.map(function (t) { return t.state }).join(",")
        compare(states, "ok,ok,ok,ok,ok,ok")
        compare(tileOf(p, "fpy").value, "59%"); compare(tileOf(p, "fpy").verdict, "WATCH")
        compare(tileOf(p, "net").value, "+2.9"); compare(tileOf(p, "net").verdict, "OK")
        compare(tileOf(p, "limit").verdict, "WATCH"); compare(tileOf(p, "limit").unit, "used now, real, 3m old")
        compare(tileOf(p, "limit").lines[1], "resets in 2d 19h")
        compare(tileOf(p, "cheap").value, "31%"); compare(tileOf(p, "overhead").value, "0.36"); compare(tileOf(p, "minutes").value, "24")
        verify(p.header.dataOk >= 5)
        compare(tileOf(p, "limit").viz.kind, "gauge"); compare(tileOf(p, "fpy").viz.kind, "range"); compare(tileOf(p, "cheap").viz.kind, "donut")
    }

    function test_coverage_floor() {
        var r = full(); r.net.coverage = 0.4; r.jobs = jobs(10, 5, 5, 5, 5, 40)
        var p = O.page(r, now)
        compare(tileOf(p, "net").state, "missing"); compare(tileOf(p, "net").value, "—")
        compare(tileOf(p, "fpy").state, "missing"); compare(tileOf(p, "fpy").value, "—")
    }

    function test_flags_max_three_and_tone() {
        var r = full()
        r.flags = [{ id: "a", text: "one", action: "x" }, { id: "claude_limit_pace", text: "two", action: "y" }, { id: "c", text: "three" }, { id: "d", text: "four" }, { id: "e", text: "five" }]
        var f = O.page(r, now).flags
        compare(f.length, 3); compare(f[0].tone, "watch"); compare(f[1].tone, "act"); compare(f[2].action, "")
    }

    function test_trend_label() {
        var r = full(); r.trend = { fpy: [58, null, 51] }
        compare(tileOf(O.page(r, now), "fpy").trend.label, "2 of 4 weeks")
        compare(tileOf(O.page(r, now), "net").trend.label, "0 of 4 weeks")
    }

    function test_net_negative_and_acting() {
        var r = full(); r.net = { pt: -1.4, lo: -2.0, hi: -0.3, jobs: 30, coverage: 1 }
        var t = tileOf(O.page(r, now), "net")
        compare(t.value, "−1.4"); compare(t.verdict, "ACT")
    }

    function test_proxy_minutes() {
        var r = full(); r.minutes = { proxyAgentHours: 21 }
        var t = tileOf(O.page(r, now), "minutes")
        compare(t.state, "proxy"); compare(t.chip, "PROXY"); compare(t.value, "~"); compare(t.slice, "OB11")
    }
}
