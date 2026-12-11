// Gate for js-parse-gpu-zero-total: exit 0 only if Parse.gpu rejects a zero or negative total memory and nothing else changes.
const fs = require("fs"), vm = require("vm"), assert = require("assert")
const src = fs.readFileSync("home/private_dot_config/quickshell/dots/modules/system/js/Parse.js", "utf8")
const P = {}
vm.createContext(P)
vm.runInContext(src.replace(/^\.pragma library.*$/m, ""), P)
let failed = 0
function same(label, got, want) {
  try { assert.deepStrictEqual(JSON.parse(JSON.stringify(got)), want) }
  catch (e) { console.log("FAIL " + label + ": got " + JSON.stringify(got) + ", want " + JSON.stringify(want)); failed = 1 }
}
// still parsed as before
same("normal", P.gpu("62, 7, 2048, 24576"), { temp: 62, busy: 7, vramPct: 8, vramLabel: "2 of 24 GB" })
same("no spaces", P.gpu("40,10,512,8192"), { temp: 40, busy: 10, vramPct: 6, vramLabel: "0.5 of 8 GB" })
same("full", P.gpu("40, 10, 24576, 24576"), { temp: 40, busy: 10, vramPct: 100, vramLabel: "24 of 24 GB" })
same("over full", P.gpu("55, 100, 30000, 24576"), { temp: 55, busy: 100, vramPct: 122, vramLabel: "29.3 of 24 GB" })
same("nothing used", P.gpu("40, 10, 0, 8192"), { temp: 40, busy: 10, vramPct: 0, vramLabel: "0 of 8 GB" })
same("padded", P.gpu("  70 , 3 , 1024 , 12288 \n"), { temp: 70, busy: 3, vramPct: 8, vramLabel: "1 of 12 GB" })
// unreadable, as before
same("empty", P.gpu(""), null)
same("too few fields", P.gpu("1,2,3"), null)
same("letters", P.gpu("a,b,c,d"), null)
same("N/A", P.gpu("[N/A], 3, 1, 2"), null)
same("undefined", P.gpu(undefined), null)
// the bug: a total of zero (or less) is not a reading
same("zero total", P.gpu("40, 10, 100, 0"), null)
same("zero total, decimal", P.gpu("40, 10, 100, 0.0"), null)
same("zero total, nothing used", P.gpu("40, 10, 0, 0"), null)
same("negative total", P.gpu("40, 10, 100, -1"), null)
// neighbours unchanged
same("warmth", P.warmthToKelvin(50), 4500)
same("band", P.band("5200"), "5 GHz")
process.exit(failed)
