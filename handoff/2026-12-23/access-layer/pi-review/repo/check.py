import json,re,sys
norm=lambda s: re.sub(r"[\s*`|]+"," ",s).strip().lower()
docs=norm(open("REGISTER.md").read()+" "+open("REQUIREMENTS.md").read())
d=json.load(open("findings.json")); f=d["findings"]; bad=[]
if not (isinstance(f,list) and 3<=len(f)<=15): bad.append("need 3 to 15 findings")
if not str(d.get("summary","")).strip(): bad.append("summary is missing")
for i,x in enumerate(f):
    for k in("title","where","quote","problem","example","repair","severity"):
        if not str(x.get(k,"")).strip(): bad.append(f"finding {i}: field '{k}' is missing")
    if x.get("severity") not in("blocks","serious","minor"): bad.append(f"finding {i}: severity must be blocks, serious or minor")
    q=norm(str(x.get("quote","")))
    if len(q)<20 or q not in docs: bad.append(f"finding {i}: 'quote' must be at least 20 characters copied exactly from ONE place in REGISTER.md or REQUIREMENTS.md, not from research/")
    if len(str(x.get("example","")))<60: bad.append(f"finding {i}: 'example' needs concrete field values and the wrong result")
if bad: print("\n".join(bad)); sys.exit(1)
print("ok",len(f))
