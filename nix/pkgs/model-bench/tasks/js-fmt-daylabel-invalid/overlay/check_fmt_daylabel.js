// Gate for js-fmt-daylabel-invalid: exit 0 only if Fmt.dayLabel handles impossible dates as specified.
const fs = require("fs"), vm = require("vm")
const src = fs.readFileSync("home/private_dot_config/quickshell/dots/modules/overview/js/Fmt.js", "utf8")
const F = {}
vm.createContext(F)
vm.runInContext(src.replace(/^\.pragma library.*$/m, ""), F)
let failed = 0
function eq(label, got, want) {
  if (got !== want) { console.log("FAIL " + label + ": got " + JSON.stringify(got) + ", want " + JSON.stringify(want)); failed = 1 }
}
// real dates are labelled as before
eq("tue", F.dayLabel("2026-10-27"), "Tue 27 Oct")
eq("first of the year", F.dayLabel("2026-01-01"), "Thu 1 Jan")
eq("last of the year", F.dayLabel("2026-12-31"), "Thu 31 Dec")
eq("leap day", F.dayLabel("2024-02-29"), "Thu 29 Feb")
eq("30-day month end", F.dayLabel("2026-04-30"), "Thu 30 Apr")
eq("century leap", F.dayLabel("2000-02-29"), "Tue 29 Feb")
// impossible dates come back exactly as given
for (const k of ["2026-02-29", "2026-02-31", "2026-04-31", "2026-13-01", "2026-00-10", "2026-11-00", "2026-06-45", "1900-02-29"]) {
  eq("impossible " + k, F.dayLabel(k), k)
}
// not a date at all: unchanged behaviour
eq("junk", F.dayLabel("x"), "x")
eq("empty", F.dayLabel(""), "")
eq("number", F.dayLabel(5), "5")
eq("wrong shape", F.dayLabel("2026-1-5"), "2026-1-5")
eq("undefined", F.dayLabel(undefined), "undefined")
// neighbours unchanged
eq("clip", F.clip("abcdef", 4), "abc…")
eq("age", F.age(7200), "2h")
process.exit(failed)
