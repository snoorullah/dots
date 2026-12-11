// Gate for js-fmt-hms: exit 0 only if Fmt.hms behaves as specified. Loads the QML .pragma library file in plain node.
const fs = require("fs"), vm = require("vm"), assert = require("assert")
const src = fs.readFileSync("home/private_dot_config/quickshell/dots/modules/overview/js/Fmt.js", "utf8")
const ctx = {}
vm.createContext(ctx)
vm.runInContext(src.replace(/^\.pragma library.*$/m, ""), ctx)
const F = ctx
let failed = 0
function eq(label, got, want) {
  if (got !== want) { console.log("FAIL " + label + ": got " + JSON.stringify(got) + ", want " + JSON.stringify(want)); failed = 1 }
}
if (typeof F.hms !== "function") { console.log("FAIL Fmt.hms is not defined"); process.exit(1) }
eq("0", F.hms(0), "0:00")
eq("5", F.hms(5), "0:05")
eq("59", F.hms(59), "0:59")
eq("60", F.hms(60), "1:00")
eq("125", F.hms(125), "2:05")
eq("599", F.hms(599), "9:59")
eq("3599", F.hms(3599), "59:59")
eq("3600", F.hms(3600), "1:00:00")
eq("3725", F.hms(3725), "1:02:05")
eq("36000", F.hms(36000), "10:00:00")
eq("86399", F.hms(86399), "23:59:59")
eq("90000", F.hms(90000), "25:00:00")
eq("61.9", F.hms(61.9), "1:01")
eq("-5", F.hms(-5), "0:00")
eq("NaN", F.hms(NaN), "0:00")
eq("undefined", F.hms(undefined), "0:00")
eq("null", F.hms(null), "0:00")
eq("Infinity", F.hms(Infinity), "0:00")
eq("string", F.hms("125"), "2:05")
// the neighbours must not change
eq("mmss", F.mmss(1500), "25:00")
eq("hm", F.hm(7500), "2h 05m")
eq("pct", F.pct(1, 3), 33)
eq("age", F.age(300), "5m")
eq("badge", F.badge(120), "99+")
process.exit(failed)
