// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Shaik Noorullah Shareef
//
// View-model for the Observability page (design: the obs dashboard plan, slice OB4).
// Input: obs/report-latest.json as written by dots-overview obs (PR #92: jobs.cur rates, escalations, coverage), or null. Blocks that build does not
// write yet (net, cheapShare, overhead, minutes, trend) keep a guessed shape and give the "needs data" state while absent.
// A missing block gives the "needs data" state that names the record and the slice that adds it.
// A number is never shown from a source covering under half of its jobs, and never invented.
// Pure functions with no QML imports, so qmltestrunner covers them without a compositor.
.pragma library

var DASH = "—"
var MINUS = "−"
var MIN_N = 20          // a rate needs this many jobs before it shows a percentage
var STALE_SEC = 7200    // a limit sample older than 2 h is dimmed and the projection pauses
var TREND_WEEKS = 4
var DATA_ROWS = [["limit", "limit"], ["outcomes", "outcomes"], ["trailers", "trailers"], ["tags", "tags"],
                 ["shadow", "shadow"], ["calib", "calib"], ["rework", "rework"], ["asks", "asks"], ["rollup", "rollup"]]

function num(v) { return typeof v === "number" && isFinite(v) }
function obj(v) { return v && typeof v === "object" && !Array.isArray(v) ? v : null }
function rnd(v) { return Math.round(v) }

function ageText(s) {
    if (s < 60) return "now"
    if (s < 3600) return Math.floor(s / 60) + "m old"
    return Math.floor(s / 3600) + "h old"
}
function resetText(sec) {
    if (sec <= 0) return "resets now"
    var d = Math.floor(sec / 86400), h = Math.floor((sec % 86400) / 3600), m = Math.floor((sec % 3600) / 60)
    return "resets in " + (d > 0 ? d + "d " + h + "h" : h + "h " + m + "m")
}
function signed(v, digits) { return (v >= 0 ? "+" : MINUS) + Math.abs(v).toFixed(digits) }

// Wilson 95% interval for k of n, as fractions
function wilson(k, n) {
    if (!(n > 0)) return [0, 0]
    var z = 1.96, p = k / n, d = 1 + z * z / n
    var c = (p + z * z / (2 * n)) / d, m = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [Math.max(0, c - m), Math.min(1, c + m)]
}

// PR #92 rate block: {k, n, rate, enough[, ci]}. Anything else is not a rate.
function rateOf(v) {
    var r = obj(v)
    return r && num(r.k) && num(r.n) && r.n > 0 && num(r.rate) ? r : null
}
// report.jobs.cur (the 7-day window); null when no v2 rollup day exists yet
function curJobs(report) {
    var j = obj(report.jobs), c = j && obj(j.cur)
    return c && num(c.jobs) && rateOf(c.fpy) && rateOf(c.coverage) ? c : null
}
function dispCount(c, key) { var d = obj(c.dispositions); return d && num(d[key]) ? d[key] : 0 }
function outcomeCoverage(report) {
    var c = curJobs(report), r = c ? c.coverage : (obj(report.coverage) ? report.coverage.outcomes : null)
    r = rateOf(r)
    return r ? r.rate : null
}

function trendOf(report, id) {
    var t = obj(report.trend), pts = t && Array.isArray(t[id]) ? t[id] : []
    var clean = [], dots = 0
    for (var i = 0; i < pts.length; i++) { clean.push(num(pts[i]) ? pts[i] : null); if (num(pts[i])) dots++ }
    return { dots: dots, label: dots + " of " + TREND_WEEKS + " weeks", points: clean }
}

function tile(id, title, report) {
    return { id: id, title: title, state: "missing", verdict: "", chip: "MISSING", value: DASH, unit: "", lines: [], needs: "", slice: "",
             progress: null, dim: false, viz: { kind: "" }, trend: trendOf(report, id) }
}
function missing(t, needs, slice) { t.state = "missing"; t.chip = "MISSING"; t.value = DASH; t.needs = needs; t.slice = slice; return t }
function tooFew(t, done, lines) { t.state = "toofew"; t.chip = "TOO FEW"; t.value = DASH; t.progress = { done: done, total: MIN_N }; t.lines = lines; return t }
function shown(t, state, verdict, value) {
    t.state = state; t.verdict = verdict; t.chip = state === "partial" ? "PARTIAL" : verdict
    t.value = (state === "partial" ? "~" : "") + value
    return t
}
function stateFor(cov) { return cov >= 0.8 ? "ok" : "partial" }

function limitTile(report, now) {
    var t = tile("limit", "WEEKLY LIMIT", report)
    var c = obj(report.claude), l = c && obj(c.limit)
    if (!l || !num(l.pct)) {
        missing(t, "needs the limit tee (I1)", "OB1")
        if (c && num(c.weeklyFraction)) t.lines.push("proxy: " + rnd(c.weeklyFraction * 100) + "% of the old token cap, not the real limit")
        return t
    }
    var age = Math.max(0, now - (num(l.sampleTs) ? l.sampleTs : now))
    var proj = num(l.projectedAtReset) ? l.projectedAtReset : null
    t.value = rnd(l.pct) + "%"
    t.viz = { kind: "gauge", value: l.pct, proj: proj === null ? l.pct : proj, mark: 90 }
    if (age > STALE_SEC) {
        t.state = "stale"; t.chip = "STALE"; t.dim = true; t.unit = ageText(age); t.lines = ["projection paused"]
        return t
    }
    t.state = "ok"
    t.unit = "used now, real, " + ageText(age)
    if (proj !== null) t.lines.push("→ " + rnd(proj) + "% at reset")
    if (num(l.resetsAt)) t.lines.push(resetText(l.resetsAt - now))
    t.verdict = proj !== null && proj >= 100 ? "ACT" : (proj !== null && proj >= 90 ? "WATCH" : "OK")
    t.chip = t.verdict
    return t
}

function netTile(report) {
    var t = tile("net", "NET SAVED", report)
    var n = obj(report.net)
    var cov = n && num(n.coverage) ? n.coverage : 1
    if (!n || !num(n.pt) || !num(n.lo) || !num(n.hi) || !num(n.jobs) || cov < 0.5) {
        missing(t, "needs outcomes, turn tags, shadow ratios (I2 I4 I5)", "OB2 OB6 OB7")
        var s = obj(report.savings)
        if (s && s.isUpperBound) t.lines.push("old figure is an upper bound, not savings")
        return t
    }
    if (n.jobs < MIN_N) return tooFew(t, n.jobs, [n.jobs + " of " + MIN_N + " jobs", "no number until n = " + MIN_N])
    var verdict = n.lo > 0 ? "OK" : (n.hi < 0 ? "ACT" : "WATCH")
    shown(t, stateFor(cov), verdict, signed(n.pt, 1))
    t.unit = "pt of the weekly limit"
    t.lines = ["range " + signed(n.lo, 1) + " … " + signed(n.hi, 1) + " · " + n.jobs + " jobs"]
    return t
}

function fpyTile(report) {
    var t = tile("fpy", "FIRST-PASS YIELD", report)
    var c = curJobs(report)
    var cov = c ? c.coverage.rate : 0
    if (!c || cov < 0.5) {
        missing(t, "no outcome records yet (I2)", "OB2")
        if (c && c.coverage.n > 0) t.lines.push("outcomes known for " + c.coverage.k + " of " + c.coverage.n + " jobs")
        var k = obj(report.kpis), p = k && obj(k.passRate)
        if (p && num(p.passed) && num(p.n)) t.lines.push("gate passed " + p.passed + " of " + p.n + " runs (gate pass is not landed)")
        return t
    }
    var f = c.fpy, n = f.n
    if (n < MIN_N) return tooFew(t, n, [f.k + " of " + n + " jobs landed as-is so far", "no % until n = " + MIN_N])
    var pct = 100 * f.k / n, ci = Array.isArray(f.ci) && num(f.ci[0]) && num(f.ci[1]) ? f.ci : wilson(f.k, n)
    var verdict = ci[1] * 100 < 60 ? "ACT" : (pct < 60 ? "WATCH" : "OK")
    shown(t, stateFor(cov), verdict, rnd(pct) + "%")
    t.unit = "landed as-is, 1st try"
    var esc = rateOf(c.escalation), ret = rateOf(c.retryRate)
    t.lines = ["CI " + rnd(ci[0] * 100) + "–" + rnd(ci[1] * 100) + "% · " + f.k + " of " + n + " jobs",
               "retry " + (ret ? ret.k : 0) + "  esc " + (esc ? esc.k : 0) + "  edit " + dispCount(c, "edited") + "  drop " + dispCount(c, "discarded")]
    t.viz = { kind: "range", value: pct, lo: ci[0] * 100, hi: ci[1] * 100, mark: 60 }
    return t
}

function cheapTile(report) {
    var t = tile("cheap", "CHEAP SHARE", report)
    var c = obj(report.cheapShare)
    if (!c || !num(c.cheap) || !num(c.total)) {
        missing(t, "needs the Delegated-by trailer (I3)", "OB5")
        t.lines.push("old share mixed units, hidden")
        return t
    }
    if (c.total < MIN_N) return tooFew(t, c.total, [c.total + " agent commits so far", "no % until n = " + MIN_N])
    var pct = 100 * c.cheap / c.total
    shown(t, "ok", pct < 40 ? "WATCH" : "OK", rnd(pct) + "%")
    t.unit = "of agent commits"
    t.lines = [c.cheap + " of " + c.total + (num(c.linesPct) ? " · lines " + rnd(c.linesPct) + "%" : ""), "floor 40% by count"]
    t.viz = { kind: "donut", value: pct, mark: 40 }
    return t
}

function overheadTile(report) {
    var t = tile("overhead", "OVERHEAD RATIO", report)
    var o = obj(report.overhead)
    var good = o && num(o.ratio) && num(o.lo) && num(o.hi) && num(o.jobs) && num(o.tagged) && o.jobs > 0
    var cov = good ? o.tagged / o.jobs : 0
    if (!good || cov < 0.5) {
        missing(t, "needs Claude turn tags (I4)", "OB6")
        if (o && num(o.tagged) && num(o.jobs) && o.jobs > 0) t.lines.push("tags on " + o.tagged + " of " + o.jobs + " jobs")
        return t
    }
    if (o.jobs < MIN_N) return tooFew(t, o.jobs, [o.jobs + " of " + MIN_N + " jobs", "no number until n = " + MIN_N])
    shown(t, stateFor(cov), o.ratio <= 0.5 ? "OK" : "WATCH", o.ratio.toFixed(2))
    t.unit = "Claude spent / would have spent"
    t.lines = ["range " + o.lo.toFixed(2) + "–" + o.hi.toFixed(2) + " · " + o.jobs + " jobs"]
    if (t.state === "partial") t.lines.push("tags on " + o.tagged + " of " + o.jobs + " jobs (" + rnd(cov * 100) + "%)", "missing jobs not in ratio")
    return t
}

function minutesTile(report) {
    var t = tile("minutes", "YOUR MINUTES", report)
    var m = obj(report.minutes)
    if (m && num(m.perDay)) {
        shown(t, "ok", m.perDay <= 30 ? "OK" : "WATCH", String(rnd(m.perDay)))
        t.unit = "min/day on the factory"
        var bits = []
        if (num(m.asks)) bits.push("asks " + m.asks)
        if (num(m.review)) bits.push("review " + m.review)
        if (num(m.fix)) bits.push("fix " + m.fix)
        if (bits.length) t.lines = [bits.join("  ")]
        return t
    }
    missing(t, "no asks log yet (I9)", "OB11")
    if (m && num(m.proxyAgentHours)) {
        t.state = "proxy"; t.chip = "PROXY"; t.value = "~"
        t.lines = ["agents waited " + m.proxyAgentHours + " agent-hours", "(summed, not your minutes)"]
    }
    return t
}

function flagsOf(report) {
    var f = Array.isArray(report.flags) ? report.flags : [], out = []
    for (var i = 0; i < f.length && out.length < 3; i++) {
        if (!f[i] || typeof f[i].text !== "string") continue
        var id = typeof f[i].id === "string" ? f[i].id : ""
        out.push({ text: f[i].text, action: typeof f[i].action === "string" ? f[i].action : "",
                   tone: id.indexOf("limit") >= 0 || id.indexOf("cap") >= 0 ? "act" : "watch" })
    }
    return out
}

function dataRows(report, empty, tiles, now) {
    var cov = obj(report.coverage) || {}
    var lim = tiles[0]
    var o = obj(report.overhead)
    var derived = {
        limit: lim.state === "ok" ? 1 : (lim.state === "stale" ? 0.5 : null),
        trailers: obj(report.cheapShare) ? 1 : null,
        tags: o && num(o.tagged) && num(o.jobs) && o.jobs > 0 ? o.tagged / o.jobs : null
    }
    var out = []
    for (var i = 0; i < DATA_ROWS.length; i++) {
        var key = DATA_ROWS[i][0], label = DATA_ROWS[i][1], c = null, text = "none", mark = "none"
        if (key === "rollup") {
            if (!empty) { mark = "ok"; text = typeof report.day === "string" ? report.day : "ok" } else text = "no report"
        } else {
            c = num(cov[key]) ? cov[key] : (derived[key] === undefined ? null : derived[key])
            if (key === "outcomes") c = outcomeCoverage(report)
            if (c !== null) {
                mark = c >= 0.8 ? "ok" : (c >= 0.5 ? "part" : "none")
                text = mark === "none" ? "none" : rnd(c * 100) + "%"
            }
            if (key === "limit" && lim.state === "ok") { var l = obj(report.claude).limit; text = ageText(Math.max(0, now - l.sampleTs)).replace(" old", ""); mark = "ok" }
            if (key === "limit" && lim.state === "stale") { text = "stale"; mark = "none" }
        }
        out.push({ key: key, label: label, mark: mark, text: text })
    }
    return out
}

function weekText(day) {
    var m = typeof day === "string" ? /^(\d{4})-(\d{2})-(\d{2})$/.exec(day) : null
    if (!m) return ""
    var d = new Date(Date.UTC(Number(m[1]), Number(m[2]) - 1, Number(m[3])))
    var wd = d.getUTCDay()
    return "day " + (wd === 0 ? 7 : wd) + " of 7"
}

// -> { empty, header, tiles[6], flags[<=3], data[9] }. Never throws.
function page(report, now) {
    var empty = !obj(report)
    var r = empty ? {} : report
    var at = num(now) ? now : 0
    var tiles = [limitTile(r, at), netTile(r), fpyTile(r), cheapTile(r), overheadTile(r), minutesTile(r)]
    var data = dataRows(r, empty, tiles, at)
    var ok = 0
    for (var i = 0; i < data.length; i++) if (data[i].mark === "ok") ok++
    return { empty: empty, header: { week: weekText(r.day), dataOk: ok, dataTotal: data.length, text: "data " + ok + "/" + data.length + " ok" },
             tiles: tiles, flags: flagsOf(r), data: data }
}
