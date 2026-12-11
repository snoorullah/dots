// Gate for js-profiles-split-comms: the bar's profile map, the Hyprland key table and the spec must all agree.
const fs = require("fs"), vm = require("vm")
const MOD = "home/private_dot_config/quickshell/dots/modules"
const read = (p) => fs.readFileSync(p, "utf8")
let failed = 0
function eq(label, got, want) {
  const g = JSON.stringify(got), w = JSON.stringify(want)
  if (g !== w) { console.log("FAIL " + label + ": got " + g + ", want " + w); failed = 1 }
}
function ok(label, cond) { if (!cond) { console.log("FAIL " + label); failed = 1 } }

const ctx = {}
vm.createContext(ctx)
vm.runInContext(read(MOD + "/bar/js/Profiles.js").replace(/^\.pragma library.*$/m, ""), ctx)
const P = ctx

eq("profile names, in order", P.list.map(p => p.name), ["Agents", "Dev", "Web", "Chat", "Mail", "Review", "Notes", "Other"])
const owner = { 1: "Agents", 2: "Web", 3: "Dev", 4: "Chat", 5: "Mail", 6: "Review", 7: "Notes", 8: "Other", 9: "Other", 10: "Other", 11: "Other", 12: "Other" }
for (const id in owner) eq("profileOf(" + id + ")", P.profileOf(Number(id)), owner[id])
eq("profileOf string id", P.profileOf("5"), "Mail")
eq("profileOf(0)", P.profileOf(0), "")
eq("profileOf(-1)", P.profileOf(-1), "")
eq("primary Chat", P.primary("Chat"), 4)
eq("primary Mail", P.primary("Mail"), 5)
eq("primary Comms is gone", P.primary("Comms"), -1)
eq("barList length", P.barList().length, 8)
eq("barList names", P.barList().map(p => p.name).join(","), "Agents,Dev,Web,Chat,Mail,Review,Notes,Other")
eq("stickyProfile follows Mail", P.stickyProfile(5, "Dev"), "Mail")
eq("workspacesOf Mail", P.workspacesOf([{ id: 4 }, { id: 5 }, { id: 5 }], "Mail").length, 2)
eq("workspacesOf Chat", P.workspacesOf([{ id: 4 }, { id: 5 }], "Chat").length, 1)

// no workspace owned twice, keys unique single capitals, icons unique and drawable
const seenWs = {}, keys = {}, icons = {}
const table = read(MOD + "/common/PhosphorIcons.qml"), registry = read(MOD + "/bar/IconRegistry.qml")
for (const p of P.list) {
  for (const w of p.ws) { ok("ws " + w + " owned twice", !seenWs[w]); seenWs[w] = 1 }
  ok("key " + p.key + " is one capital letter", /^[A-Z]$/.test(p.key))
  ok("key " + p.key + " used twice", !keys[p.key]); keys[p.key] = 1
  ok("icon " + p.icon + " used twice", !icons[p.icon]); icons[p.icon] = 1
  ok("icon " + p.icon + " is not in PhosphorIcons.qml", table.includes('"' + p.icon + '":'))
  ok("icon " + p.icon + " is not in bar/IconRegistry.qml", registry.includes('name: "' + p.icon + '"'))
}

// the Hyprland template: profkeys must be exactly key -> primary workspace, and no key may shadow another Super+Ctrl bind
const tmpl = read("home/private_dot_config/hypr/hyprland.lua.tmpl")
const m = tmpl.match(/local profkeys = \{([^}]*)\}/)
ok("profkeys table found", !!m)
const got = {}
if (m) for (const kv of m[1].matchAll(/([A-Z])\s*=\s*(\d+)/g)) got[kv[1]] = Number(kv[2])
const want = {}
for (const p of P.list) want[p.key] = p.ws[0]
eq("profkeys == profile keys -> first workspace", Object.entries(got).sort(), Object.entries(want).sort())
const other = new Set([...tmpl.matchAll(/"\s*\+\s*CTRL\s*\+\s*([A-Za-z0-9]+)"/g)].map(x => x[1].toUpperCase()))
for (const p of P.list) ok("Super+Ctrl+" + p.key + " is already bound to something else", !other.has(p.key))
ok("window rule to workspace 4 still there", /workspace = "4 silent"/.test(tmpl))
ok("window rule to workspace 5 still there", /workspace = "5 silent"/.test(tmpl))

// the spec table
const doc = read("docs/shell/specs/profiles.md")
ok("spec still lists Comms", !/^\| Comms \|/m.test(doc))
for (const p of P.list) {
  const row = doc.split("\n").find(l => l.startsWith("| " + p.name + " |"))
  ok("spec has a row for " + p.name, !!row)
  if (row) ok("spec row for " + p.name + " names Super+Ctrl+" + p.key, row.includes("Super+Ctrl+" + p.key))
}
ok("spec row for Chat lists workspace 4 only", /^\| Chat \| 4 \|/m.test(doc))
ok("spec row for Mail lists workspace 5 only", /^\| Mail \| 5 \|/m.test(doc))

// the bar test must follow the change
const tst = read(MOD + "/bar/tst/tst_profiles.qml")
ok("tst_profiles.qml still mentions Comms", !/Comms/.test(tst))
ok("tst_profiles.qml checks Chat", /"Chat"/.test(tst))
ok("tst_profiles.qml checks Mail", /"Mail"/.test(tst))
ok("tst_profiles.qml expects 8 profiles in the bar list", /compare\(l\.length, 8\)/.test(tst))
process.exit(failed)
