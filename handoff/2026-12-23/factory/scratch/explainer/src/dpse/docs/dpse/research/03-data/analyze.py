#!/usr/bin/env python3
"""Alignment + agreement for the decomposition pilot. Python stdlib only.
usage: analyze.py [--out results.json]   (reads requests.json and raw_*.jsonl in this directory)
"""
import json, glob, os, re, random, itertools, collections, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TYPES = ["goal","constraint","observation","assumption","proposed_solution","causal_claim","unknown","non_goal"]
REQS = {r["id"]: r for r in json.load(open(os.path.join(HERE, "requests.json")))}
random.seed(7)

def parse(raw):
    i, j = raw.find("["), raw.rfind("]")
    if i < 0 or j < 0: return None
    try:
        v = json.loads(raw[i:j+1])
        return v if isinstance(v, list) else None
    except Exception:
        return None

def norm(s): return re.sub(r"\s+", " ", s).strip().lower()

def locate(text, span):
    k = text.find(span)
    if k >= 0: return k, k+len(span)
    k = text.lower().find(span.lower().strip(" .,;"))
    if k >= 0: return k, k+len(span.strip(" .,;"))
    return None

def load():
    """returns runs[model][req] -> list of runs; each run = list of (s,e,type); plus quality stats"""
    runs = collections.defaultdict(lambda: collections.defaultdict(dict))
    q = collections.defaultdict(lambda: collections.Counter())
    for fn in sorted(glob.glob(os.path.join(HERE, "raw_*.jsonl"))):
        for l in open(fn):
            d = json.loads(l); m = d["model"]; r = d["req"]; k = d["run"]
            if k in runs[m][r]: continue          # dedupe resumed runs
            q[m]["calls"] += 1
            v = parse(d["raw"])
            if v is None:
                q[m]["parse_fail"] += 1; runs[m][r][k] = []; continue
            units = []
            for u in v:
                if not isinstance(u, dict) or "text_span" not in u or "type" not in u:
                    q[m]["bad_unit"] += 1; continue
                t = str(u["type"]).strip().lower()
                if t not in TYPES: q[m]["bad_type"] += 1; continue
                loc = locate(REQS[r]["text"], str(u["text_span"]))
                if loc is None: q[m]["unaligned_span"] += 1; continue
                q[m]["units"] += 1
                units.append((loc[0], loc[1], t))
            runs[m][r][k] = units
    return runs, q

def iou(a, b):
    inter = max(0, min(a[1], b[1]) - max(a[0], b[0]))
    union = (a[1]-a[0]) + (b[1]-b[0]) - inter
    return inter/union if union else 0.0

def match(A, B, thr):
    cand = sorted(((iou(a, b), i, j) for i, a in enumerate(A) for j, b in enumerate(B)), reverse=True)
    ua, ub, out = set(), set(), []
    for s, i, j in cand:
        if s < thr: break
        if i in ua or j in ub: continue
        ua.add(i); ub.add(j); out.append((i, j))
    return out

def kalpha_nominal(columns):
    """columns: list of lists of values (one list per unit, one value per coder). Krippendorff 2004, nominal."""
    o = collections.Counter()
    for col in columns:
        m = len(col)
        if m < 2: continue
        for a, b in itertools.permutations(range(m), 2):
            o[(col[a], col[b])] += 1/(m-1)
    n_c = collections.Counter()
    for (c, k), v in o.items(): n_c[c] += v
    n = sum(n_c.values())
    if n <= 1: return None
    do = sum(v for (c, k), v in o.items() if c != k)
    de = sum(n_c[c]*n_c[k] for c in n_c for k in n_c if c != k)
    if de == 0: return None   # no variation at all: alpha undefined (treated as perfect, flagged)
    return 1 - (n-1)*do/de

def charlabels(text, units):
    lab = ["none"]*len(text)
    for s, e, t in sorted(units, key=lambda u: -(u[1]-u[0])):   # shortest assigned last = wins
        for i in range(s, e): lab[i] = t
    return lab

def pair_tally(A, B, thr):
    """counts for one run pair"""
    mt = match(A, B, thr)
    c = collections.Counter()
    c["tp"] = len(mt); c["nA"] = len(A); c["nB"] = len(B)
    conf = collections.Counter()
    for i, j in mt:
        conf[(A[i][2], B[j][2])] += 1
    return c, conf

def tally_model(rr, thr, other=None):
    """per request tallies. rr: req-> {run: units}. If other is given, pairs are cross-model."""
    per = {}
    for r, rd in rr.items():
        c = collections.Counter(); conf = collections.Counter()
        if other is None:
            prs = list(itertools.combinations(sorted(rd), 2))
            pairs = [(rd[a], rd[b]) for a, b in prs]
        else:
            pairs = [(rd[a], other[r][b]) for a in sorted(rd) for b in sorted(other[r])]
        for A, B in pairs:
            c2, f2 = pair_tally(A, B, thr); c.update(c2); conf.update(f2)
        per[r] = (c, conf)
    return per

def f1(c):
    p = c["tp"]/c["nB"] if c["nB"] else 0; r = c["tp"]/c["nA"] if c["nA"] else 0
    return 2*p*r/(p+r) if p+r else 0.0

def agg(per, ids):
    c = collections.Counter(); conf = collections.Counter()
    for r in ids: c.update(per[r][0]); conf.update(per[r][1])
    return c, conf

def type_stats(conf):
    """per-type: P(B=T | A=T) summed over both orientations -> symmetric conditional agreement; + overall raw agreement and alpha"""
    out = {}
    for t in TYPES:
        a_t = sum(v for (x, y), v in conf.items() if x == t) + sum(v for (x, y), v in conf.items() if y == t)
        agree = sum(v for (x, y), v in conf.items() if x == t and y == t)*2
        out[t] = (agree/a_t if a_t else None, a_t)
    tot = sum(conf.values()); ag = sum(v for (x, y), v in conf.items() if x == y)
    cols = []
    for (x, y), v in conf.items(): cols += [[x, y]]*v
    return out, (ag/tot if tot else None), kalpha_nominal(cols) if cols else None

def boot(per, fn, B=2000):
    ids = list(per); vals = []
    for _ in range(B):
        s = [random.choice(ids) for _ in ids]
        v = fn(s)
        if v is not None: vals.append(v)
    vals.sort()
    return (vals[int(.025*len(vals))], vals[int(.975*len(vals))]) if vals else (None, None)

def char_alpha(rd_by_req, text_by_req, mode):
    cols = []
    for r, rd in rd_by_req.items():
        labs = [charlabels(text_by_req[r], u) for k, u in sorted(rd.items())]
        for i, ch in enumerate(text_by_req[r]):
            if ch.isspace(): continue
            col = [l[i] for l in labs]
            if mode == "member": col = ["in" if x != "none" else "out" for x in col]
            elif mode in TYPES: col = ["T" if x == mode else "o" for x in col]
            cols.append(col)
    return kalpha_nominal(cols)

def fmt(x, d=2): return "n/a" if x is None else f"{x:.{d}f}"

def main():
    runs, q = load()
    text = {r: REQS[r]["text"] for r in REQS}
    res = {"quality": {m: dict(v) for m, v in q.items()}, "models": {}}
    for m in sorted(runs):
        rr = runs[m]
        nruns = sorted({len(v) for v in rr.values()})
        entry = {"runs_per_request": nruns, "units_mean": None}
        allu = [len(u) for r in rr.values() for u in r.values()]
        entry["units_mean"] = sum(allu)/len(allu)
        # unit count stability per request: sd of unit count
        sds = []
        for r, rd in rr.items():
            xs = [len(u) for u in rd.values()]; mu = sum(xs)/len(xs)
            sds.append((sum((x-mu)**2 for x in xs)/max(1, len(xs)-1))**.5)
        entry["unit_count_sd_mean"] = sum(sds)/len(sds)
        for thr, name in ((0.5, "iou50"), (0.8, "iou80")):
            per = tally_model(rr, thr)
            ids = list(per)
            c, conf = agg(per, ids)
            lo, hi = boot(per, lambda s: f1(agg(per, s)[0]))
            entry[f"span_f1_{name}"] = {"f1": f1(c), "ci": (lo, hi)}
            if name == "iou50":
                ts, raw, al = type_stats(conf)
                entry["type_raw_agreement"] = raw; entry["type_alpha"] = al
                entry["type_alpha_ci"] = boot(per, lambda s: type_stats(agg(per, s)[1])[2])
                entry["type_raw_ci"] = boot(per, lambda s: type_stats(agg(per, s)[1])[1])
                entry["per_type"] = {t: {"cond_agree": ts[t][0], "n": ts[t][1]} for t in TYPES}
                entry["per_request_f1"] = {r: f1(per[r][0]) for r in per}
                entry["per_request_type_agree"] = {r: (type_stats(per[r][1])[1]) for r in per}
                entry["confusion"] = {f"{a}->{b}": v for (a, b), v in sorted(conf.items()) if a != b}
                # per-type bootstrap CI
                entry["per_type_ci"] = {t: boot(per, lambda s, t=t: type_stats(agg(per, s)[1])[0][t][0]) for t in TYPES}
        entry["char_alpha_member"] = char_alpha(rr, text, "member")
        entry["char_alpha_typed"] = char_alpha(rr, text, "all")
        entry["char_alpha_per_type"] = {t: char_alpha(rr, text, t) for t in TYPES}
        res["models"][m] = entry
    # between-model (iou50)
    base = "qwen3-coder:30b"
    res["between"] = {}
    for m in sorted(runs):
        if m == base: continue
        per = tally_model(runs[base], 0.5, other=runs[m])
        c, conf = agg(per, list(per)); ts, raw, al = type_stats(conf)
        res["between"][f"{base} vs {m}"] = {"f1": f1(c), "type_raw": raw, "type_alpha": al,
            "per_type": {t: ts[t][0] for t in TYPES}}
    # per-kind
    kinds = collections.defaultdict(list)
    for r in REQS: kinds[REQS[r]["kind"]].append(r)
    res["per_kind_f1"] = {}
    for m in sorted(runs):
        per = tally_model(runs[m], 0.5)
        res["per_kind_f1"][m] = {k: f1(agg(per, ids)[0]) for k, ids in kinds.items()}
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=str)
    # print
    print("QUALITY"); [print(" ", m, v) for m, v in res["quality"].items()]
    for m, e in res["models"].items():
        print(f"\n== {m} runs/req={e['runs_per_request']} units/run={e['units_mean']:.1f} sd_count={e['unit_count_sd_mean']:.2f}")
        for k in ("span_f1_iou50", "span_f1_iou80"):
            print(" ", k, fmt(e[k]["f1"]), "CI", tuple(fmt(x) for x in e[k]["ci"]))
        print("  char alpha membership", fmt(e["char_alpha_member"]), " typed", fmt(e["char_alpha_typed"]))
        print("  type raw agree", fmt(e["type_raw_agreement"]), "CI", tuple(fmt(x) for x in e["type_raw_ci"]),
              " alpha", fmt(e["type_alpha"]), "CI", tuple(fmt(x) for x in e["type_alpha_ci"]))
        for t in TYPES:
            p = e["per_type"][t]; ci = e["per_type_ci"][t]
            print(f"   {t:18s} cond-agree {fmt(p['cond_agree'])} n={p['n']:5d} CI {tuple(fmt(x) for x in ci)}  char-alpha {fmt(e['char_alpha_per_type'][t])}")
        print("  top confusions:", sorted(e["confusion"].items(), key=lambda kv: -kv[1])[:6])
    print("\nBETWEEN", json.dumps(res["between"], indent=1, default=str))
    print("\nPER KIND F1", json.dumps(res["per_kind_f1"], indent=1))
main()
