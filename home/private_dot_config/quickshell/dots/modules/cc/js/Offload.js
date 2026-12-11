// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Shaik Noorullah Shareef
//
// View-model for the Offload card on the Agents page (spec: docs/shell/specs/cc-agent-metrics.md, sections 1a, 1b).
// Inputs: the `models` block of agent-metrics.json and obs/report-latest.json. Both are optional. The card says what
// is missing instead of drawing zeros. Savings is an estimate and is always written as one.
// Pure functions with no QML imports, so qmltestrunner covers them without a compositor.
.pragma library
.import "AgentMetrics.js" as AM

var EMPTY = "No model usage yet. dots-overview writes it into agent-metrics.json on its next run."

function num(v) { return typeof v === "number" && isFinite(v) }
function obj(v) { return v && typeof v === "object" && !Array.isArray(v) ? v : null }
function plural(n, one, many) { return n + " " + (n === 1 ? one : many) }

function lane(name, key, tokens, usd, total) {
    var t = num(tokens) ? tokens : 0
    return { key: key, name: name, tokens: AM.tokens(t), share: total > 0 ? t / total : 0, usd: num(usd) && usd > 0 ? AM.money(usd) : "" }
}

// the flags the nightly report found: [{ text, action }], at most 4 shown
function flagsOf(report) {
    var r = obj(report), out = []
    var f = r && Array.isArray(r.flags) ? r.flags : []
    for (var i = 0; i < f.length; i++) if (f[i] && typeof f[i].text === "string") out.push({ text: f[i].text, action: typeof f[i].action === "string" ? f[i].action : "" })
    return out
}

// -> { has, empty, saved, savedNote, kept, lanes, ledger, local, queue, flagCount, flags, flagMore }
function card(doc, report) {
    var m = doc && obj(doc.models)
    var flags = flagsOf(report)
    var out = { has: false, empty: EMPTY, saved: "-", savedNote: "", kept: "", lanes: [], ledger: "", local: "", queue: "",
                flagCount: flags.length, flags: flags.slice(0, 4), flagMore: flags.length > 4 ? flags.length - 4 : 0 }
    if (!m || !obj(m.savings)) return out
    out.has = true
    var s = m.savings, w = obj(s.week) || {}
    out.saved = num(w.savedUsd) ? AM.money(w.savedUsd) : "-"
    out.savedNote = "this week, estimate at " + (s.tierLabel || s.tier || "Claude") + " prices"
    var td = obj(s.today), al = obj(s.all)
    var bits = []
    if (num(w.claudeTokenEquiv)) bits.push(AM.tokens(w.claudeTokenEquiv) + " tokens kept off Claude over " + plural(w.runs || 0, "run", "runs"))
    if (td && num(td.savedUsd)) bits.push("today " + AM.money(td.savedUsd))
    if (al && num(al.savedUsd)) bits.push("all time " + AM.money(al.savedUsd))
    out.kept = bits.join(", ")

    var ln = m.lanes && obj(m.lanes.today)
    if (ln) {
        var c = obj(ln.claude) || {}, l = obj(ln.local) || {}, o = obj(ln.openrouter) || {}
        var tot = (c.tokens || 0) + (l.tokens || 0) + (o.tokens || 0)
        out.lanes = [lane("Claude", "claude", c.tokens, null, tot), lane("Local", "local", l.tokens, null, tot), lane("OpenRouter", "openrouter", o.tokens, o.usd, tot)]
    }

    var b = m.openrouter && obj(m.openrouter.budget)
    if (b) {
        var caps = obj(b.caps), h = obj(b.headroom)
        var parts = []
        if (caps && num(caps.totalUsd)) parts.push("spent " + AM.money(b.settledTotal) + " of " + AM.money(caps.totalUsd))
        else parts.push("spent " + AM.money(b.settledTotal))
        if (caps && num(caps.weekUsd)) parts.push("week " + AM.money(b.settledWeek) + " of " + AM.money(caps.weekUsd))
        if (h && num(h.total)) parts.push("headroom " + AM.money(h.total))
        if (b.halted) parts.push("HALTED")
        out.ledger = "OpenRouter: " + parts.join(", ")
    }

    var lm = m.local && Array.isArray(m.local.byModel) ? m.local.byModel : []
    var lbits = []
    if (lm.length && obj(lm[0].week)) lbits.push(lm[0].key + ", " + plural(lm[0].week.requests || 0, "request", "requests") + " this week")

    var q = obj(m.queue)
    if (q) {
        var ol = obj(q.ollama)
        if (ol && ol.reachable) {
            var ld = Array.isArray(ol.loaded) ? ol.loaded : []
            lbits.push(ld.length ? "loaded " + ld[0].model + ", " + (ld[0].vramMib / 1024).toFixed(0) + " GB" + (num(ol.gpuUtilPct) ? ", GPU " + ol.gpuUtilPct + "%" : "") : "nothing loaded")
        }
        var sess = Array.isArray(q.claudeSessions) ? q.claudeSessions : [], working = 0
        for (var i = 0; i < sess.length; i++) if (sess[i] && sess[i].state === "working") working++
        var fl = Array.isArray(q.inflight) ? q.inflight.length : 0
        out.queue = working + " Claude working, " + plural(fl, "model run", "model runs") + " in flight"
    }
    out.local = lbits.length ? "Local: " + lbits.join("; ") : ""
    return out
}
