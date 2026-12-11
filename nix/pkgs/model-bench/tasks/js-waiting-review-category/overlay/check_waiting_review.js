// Gate for js-waiting-review-category: behaviour of Waiting.js, the icon table in WaitingPanel.qml, and the
// QML test file itself (its plain-JS test functions are run here, and must fail against a build without the change).
const fs = require("fs"), vm = require("vm")
const MOD = "home/private_dot_config/quickshell/dots/modules"
const read = (p) => fs.readFileSync(p, "utf8")
let failed = 0
function eq(label, got, want) {
  const g = JSON.stringify(got), w = JSON.stringify(want)
  if (g !== w) { console.log("FAIL " + label + ": got " + g + ", want " + w); failed = 1 }
}
function ok(label, cond) { if (!cond) { console.log("FAIL " + label); failed = 1 } }

function load() {
  const ctx = {}
  vm.createContext(ctx)
  vm.runInContext(read(MOD + "/barpop/js/Waiting.js").replace(/^\.pragma library.*$/m, ""), ctx)
  return ctx
}
const W = load()
const item = (o) => Object.assign({ id: "x", kind: "review", title: "T", ref: "R", src: "gh", url: "https://example.invalid/x",
  urgency: "active", waiting: true, ageSec: 600, actor: "ada", jump: null }, o || {})

eq("review item category", W.category(item({})), "review")
eq("herdr review stays agent", W.category(item({ src: "herdr" })), "agent")
eq("alert stays problem", W.category(item({ kind: "alert", waiting: false })), "problem")
eq("erp stays other", W.category(item({ kind: "erp" })), "other")
eq("dm stays chat", W.category(item({ kind: "dm" })), "chat")

const items = [item({ id: "m", kind: "mail" }), item({ id: "c", kind: "dm" }), item({ id: "r1" }), item({ id: "r2", ageSec: 9000 }),
               item({ id: "e", kind: "erp" }), item({ id: "p", kind: "alert", waiting: false, urgency: "critical" })]
const all = W.build(items, { filter: "all" })
eq("counts", all.counts, { all: 6, mail: 1, chat: 1, agent: 0, review: 2, problem: 1 })
eq("chips in order", all.chips.map(c => c.key + c.n).join(","), "all6,mail1,chat1,agent0,review2,problem1")
eq("chip labels", all.chips.map(c => c.label).join(","), "All,Mail,Chat,Agent,Review,Problem")
const rv = W.build(items, { filter: "review" })
eq("review filter title", rv.title, "Review")
eq("review filter rows", rv.rows.map(r => r.id).join(","), "r2,r1")
eq("review filter order line", rv.order, "rule: look within 4h")
eq("review filter count", rv.count, 2)
eq("review filter chip on", rv.chips.filter(c => c.on).map(c => c.key), ["review"])
eq("row category", rv.rows[0].category, "review")
ok("row icon is the filter icon", rv.rows[0].icon === rv.icon && rv.icon !== "clipboard-text" && rv.icon !== "clock")
eq("an unknown filter still means all", W.build(items, { filter: "nope" }).filter, "all")
eq("filter mail unchanged", W.build(items, { filter: "mail" }).rows.map(r => r.id).join(","), "m")

// the icon must be drawable and registered the way the panel registers its others
const icon = rv.icon
ok("icon " + icon + " is in common/PhosphorIcons.qml", read(MOD + "/common/PhosphorIcons.qml").includes('"' + icon + '":'))
const panel = read(MOD + "/barpop/WaitingPanel.qml")
const used = panel.match(/usedIcons: \(\{([^}]*)\}\)/)
ok("WaitingPanel usedIcons found", !!used)
if (used) {
  const map = {}
  for (const kv of used[1].matchAll(/(\w+):\s*"([^"]+)"/g)) map[kv[1]] = kv[2]
  eq("usedIcons has review -> the icon Waiting.js uses", map.review, icon)
  for (const k of ["all", "mail", "chat", "agent", "problem", "other", "prayer"]) ok("usedIcons keeps " + k, !!map[k])
  for (const k of Object.keys(W.ICON)) ok("every ICON entry (" + k + ") is in usedIcons", Object.values(map).includes(W.ICON[k]))
}

// run the plain-JS test functions of tst_waiting.qml against a Waiting context
function runTests(ctx) {
  const src = read(MOD + "/barpop/tst/tst_waiting.qml")
  const open = src.indexOf("{", src.indexOf("TestCase"))
  const body = src.slice(open + 1, src.lastIndexOf("}")).replace(/^\s*name:.*$/m, "")
  const fails = []
  const g = Object.create(null)
  const sandbox = {
    W: ctx,
    compare(a, b) { if (JSON.stringify(a) !== JSON.stringify(b)) throw new Error("compare " + JSON.stringify(a) + " != " + JSON.stringify(b)) },
    verify(c, m) { if (!c) throw new Error("verify " + (m || "")) },
    fail(m) { throw new Error(m || "fail") }
  }
  vm.createContext(sandbox)
  const names = [...body.matchAll(/function (test_\w+)\s*\(/g)].map(m => m[1])
  vm.runInContext(body + "\n;this.__names = " + JSON.stringify(names) + "; this.__fns = {" + names.map(n => n + ": " + n).join(",") + "}", sandbox)
  for (const n of names) { try { sandbox.__fns[n]() } catch (e) { fails.push(n + ": " + e.message) } }
  return { names, fails }
}
const real = runTests(load())
ok("tst_waiting.qml has tests", real.names.length >= 10)
for (const f of real.fails) ok("tst_waiting.qml " + f, false)

// the same test file must notice when review items fall back to category "other"
const old = load()
const orig = old.category
old.category = (it) => { const c = orig(it); return c === "review" ? "other" : c }
const mut = runTests(old)
ok("tst_waiting.qml does not notice review items being filed under other", mut.fails.length > 0)
process.exit(failed)
