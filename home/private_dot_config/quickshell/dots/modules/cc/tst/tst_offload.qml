import QtQuick
import QtTest
import "../js/Offload.js" as O

// js/Offload.js: the Agents page Offload card. Made-up numbers only.
TestCase {
    name: "Offload"

    function models() {
        var sl = function (r, p, o, u) { return { requests: r, prompt: p, cached: 0, out: o, wallSec: 1, usd: u } }
        return { v: 1, isEstimate: true,
                 local: { byModel: [{ key: "local-model-a", today: sl(6, 1, 1), week: sl(9, 1, 1), all: sl(9, 1, 1) }], totals: {} },
                 openrouter: { byModel: [], totals: {}, budget: { caps: { totalUsd: 4.75, weekUsd: 15, sessionUsd: 3 }, settledTotal: 0.66, settledWeek: 0.66, settledSession: 0.2, reserved: 0, halted: false, headroom: { total: 4.09, week: 14.3, session: 2.7 } } },
                 savings: { isEstimate: true, tier: "sonnet", tierLabel: "Sonnet 5.5", week: { runs: 30, claudeTokenEquiv: 773089, claudeUsd: 1.08, actualUsd: 0.09, savedUsd: 0.99 }, today: { savedUsd: 0.5 }, all: { savedUsd: 0.99 } },
                 lanes: { today: { claude: { tokens: 800000, usd: 18 }, local: { tokens: 150000, usd: 0 }, openrouter: { tokens: 50000, usd: 0.09 } } },
                 queue: { claudeSessions: [{ agent: "A", state: "working" }, { agent: "B", state: "idle" }, { agent: "C", state: "working" }], inflight: [{ kind: "delegate" }],
                          ollama: { reachable: true, loaded: [{ model: "local-model-a", vramMib: 18432 }], gpuUtilPct: 83 } } }
    }
    function doc() { return { v: 1, models: models() } }

    function test_headline_is_an_estimate() {
        var c = O.card(doc(), null)
        verify(c.has)
        compare(c.saved, "$0.99")
        verify(c.savedNote.indexOf("estimate") >= 0)
        verify(c.savedNote.indexOf("Sonnet 5.5") >= 0)
        compare(c.kept, "773.1K tokens kept off Claude over 30 runs, today $0.50, all time $0.99")
    }

    function test_lanes_share_of_todays_tokens() {
        var l = O.card(doc(), null).lanes
        compare(l.map(function (x) { return x.name }).join(","), "Claude,Local,OpenRouter")
        compare(Math.round(l[0].share * 100), 80)
        compare(Math.round(l[1].share * 100), 15)
        compare(l[2].usd, "$0.09")
        compare(l[0].usd, "")
        compare(l[0].tokens, "800.0K")
    }

    function test_ledger_local_and_queue_lines() {
        var c = O.card(doc(), null)
        compare(c.ledger, "OpenRouter: spent $0.66 of $4.75, week $0.66 of $15, headroom $4.09")
        compare(c.local, "Local: local-model-a, 9 requests this week; loaded local-model-a, 18 GB, GPU 83%")
        compare(c.queue, "2 Claude working, 1 model run in flight")
    }

    function test_halted_ledger_says_so() {
        var d = doc(); d.models.openrouter.budget.halted = true
        verify(O.card(d, null).ledger.indexOf("HALTED") >= 0)
    }

    function test_flags_are_a_quiet_list_capped_at_four() {
        var f = []
        for (var i = 0; i < 6; i++) f.push({ id: "x" + i, text: "flag " + i, action: "do " + i })
        var c = O.card(doc(), { flags: f })
        compare(c.flagCount, 6); compare(c.flags.length, 4); compare(c.flagMore, 2)
        compare(c.flags[0].action, "do 0")
        compare(O.card(doc(), { flags: [{ text: "t" }] }).flags[0].action, "")
        compare(O.card(doc(), { flags: "x" }).flagCount, 0)
        compare(O.card(doc(), null).flagCount, 0)
    }

    function test_absent_models_block_degrades() {
        var c = O.card({ v: 1 }, null)
        compare(c.has, false)
        compare(c.saved, "-")
        compare(c.lanes.length, 0)
        verify(c.empty.indexOf("No model usage yet") >= 0)
        compare(O.card(null, null).has, false)
        compare(O.card(undefined, undefined).has, false)
        compare(O.card({ v: 1, models: "x" }, null).has, false)
        compare(O.card({ v: 1, models: { v: 1, error: "ZeroDivisionError" } }, null).has, false)
    }

    function test_flags_still_show_when_models_are_absent() {
        var c = O.card({ v: 1 }, { flags: [{ text: "t", action: "a" }] })
        compare(c.has, false); compare(c.flagCount, 1)
    }

    function test_partial_models_never_throw() {
        var d = { v: 1, models: { v: 1, savings: { week: {} } } }
        var c = O.card(d, null)
        compare(c.has, true); compare(c.saved, "-"); compare(c.kept, ""); compare(c.ledger, ""); compare(c.queue, "")
        d.models.openrouter = { budget: { settledTotal: 0.1 } }
        compare(O.card(d, null).ledger, "OpenRouter: spent $0.10")
        d.models.queue = { ollama: { reachable: true, loaded: [] } }
        compare(O.card(d, null).local, "Local: nothing loaded")
    }
}
