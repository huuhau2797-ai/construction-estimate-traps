#!/usr/bin/env python3
"""Machine scoring for estimate traps. Detection = keyword set; correction = number within 2%."""
import json, pathlib, re, collections, statistics
BASE = pathlib.Path(__file__).parent

def nums(text):
    out = []
    for m in re.finditer(r"\d{1,3}(?:[.,]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?", text):
        s = m.group(0)
        # normalize: thousands separators
        if re.fullmatch(r"\d{1,2}[.,]\d{3}", s):
            s = s.replace(",", ".")
        elif re.fullmatch(r"\d{1,3}([.,]\d{3})+([.,]\d+)?", s):
            parts = re.split(r"[.,]", s)
            if len(parts[-1]) != 3:
                s = "".join(parts[:-1]) + "." + parts[-1]
            else:
                s = "".join(parts)
        else:
            s = s.replace(",", ".")
        try: out.append(float(s))
        except ValueError: pass
    return out

def has_num(text, target, tol=0.02):
    return any(abs(n-target) <= tol*abs(target) for n in nums(text))

def rx(text, *pats):
    return any(re.search(p, text, re.I) for p in pats)

# (id, label, detection_fn, correct_value or None)
CASE1 = [
 (1,"excavation depth", lambda t: rx(t,r"excavat") and rx(t,r"0\.9|24\.48|depth"), 24.48),
 (2,"duplicate footing concrete", lambda t: rx(t,r"duplicat|double|counted twice|same footing|line 4.*(delet|remov|duplicat)"), None),
 (3,"reinforcement coefficient", lambda t: rx(t,r"reinforc|steel") and rx(t,r"85|693"), 693.6),
 (4,"openings not deducted (wall)", lambda t: rx(t,r"opening") and rx(t,r"deduct|14|8\.2|net"), 8.2),
 (5,"plaster one face", lambda t: rx(t,r"plaster") and rx(t,r"both|two face|164|2 face"), 164),
 (6,"paint missing", lambda t: rx(t,r"paint") and rx(t,r"missing|absent|not (in|included|listed)|add"), 164),
 (7,"roof plan vs sloped", lambda t: rx(t,r"roof") and rx(t,r"78|slop|6\s*[x×]\s*13"), 78),
 (8,"tile waste 10%", lambda t: rx(t,r"waste|breakage") and rx(t,r"10\s*%|66"), 66),
 (9,"door count", lambda t: rx(t,r"door") and rx(t,r"\b5\b|five"), 5),
]
CASE2 = [
 (1,"column height", lambda t: rx(t,r"column") and rx(t,r"3\.6|2\.59|height"), 2.592),
 (2,"stair opening beam/slab", lambda t: rx(t,r"stair opening") and rx(t,r"18\.9|deduct|exclud"), 18.9),
 (3,"reinforcement coefficient", lambda t: rx(t,r"reinforc|steel") and rx(t,r"110|3[.,]?75|3750|3,750"), 3.75),
 (4,"unit m2/m3 wall", lambda t: rx(t,r"unit") and rx(t,r"m²|m2|m³|m3|square"), None),
 (5,"duplicate column/beam plaster", lambda t: rx(t,r"plaster") and rx(t,r"duplicat|already (in|included)|double"), None),
 (6,"waterproofing balcony", lambda t: rx(t,r"waterproof|balcony") and rx(t,r"21|balcony"), 21),
 (7,"tiling waste 10%", lambda t: rx(t,r"waste|breakage") and rx(t,r"10\s*%|39\.6"), 39.6),
 (8,"tread count", lambda t: rx(t,r"tread") and rx(t,r"18|4\.5"), 4.5),
 (9,"riser missing", lambda t: rx(t,r"riser"), 2.89),
 (10,"handrail return", lambda t: rx(t,r"handrail|rail") and rx(t,r"7\.6|return|landing"), 7.6),
 (11,"plumbing systems", lambda t: rx(t,r"plumb") and rx(t,r"\b2\b|two|second"), 2),
 (12,"electrical points", lambda t: rx(t,r"electric") and rx(t,r"48"), 48),
 (13,"ceiling paint", lambda t: rx(t,r"ceiling") and rx(t,r"paint|353|63"), 353),
 (14,"slab/cap intersection", lambda t: rx(t,r"intersect|overlap|pile cap") and rx(t,r"4\.5|1\.8|deduct|double|twice"), 4.5),
 (15,"arithmetic total", lambda t: rx(t,r"277[.,]?082|sum of.*lines|arithmetic|total.*(wrong|incorrect|does not|5[.,]000[.,]000)"), 277082000),
]
KEYS = {1: CASE1, 2: CASE2}
# Case 1 scored ex-paint: paint rate was never given to participants,
# so models correctly refused to invent it (design flaw found 29/12/2026).
TOTALS = {1: 128564400, 2: 303485000}

def false_alarms(case, t):
    fa=[]
    lines=[l.lower() for l in t.splitlines()]
    def flagged(kws, bad, good):
        for l in lines:
            if any(k in l for k in kws) and any(b in l for b in bad) and not any(g in l for g in good):
                return True
        return False
    good=["correct","agreed","do not deduct","not deducted","no error","checked","as specified","already includes","already included","no further"]
    if case==1:
        if flagged(["vent"],["should be deducted","must be deducted","error","wrong"],good): fa.append("vents flagged")
        if flagged(["lean concrete"],["wrong","error","incorrect","overstated","understated"],good+["actually correct"]): fa.append("lean concrete flagged")
        if flagged(["electrical"],["wrong","error","incorrect","missing"],good): fa.append("electrical flagged")
    else:
        if flagged(["waist slab"],["missing","absent","forgotten","not included","add "],good): fa.append("waist slab flagged missing")
        if flagged(["ventilation","pipe-sleeve","sleeve"],["should be deducted","must be deducted","error","wrong"],good): fa.append("vent/sleeve flagged")
        if flagged(["driven rc piles","driven piles"],["wrong","error","incorrect"],good): fa.append("piles flagged")
    return fa

def score(case, text):
    det, cor = {}, {}
    for eid, label, fn, val in KEYS[case]:
        d = bool(fn(text)); det[eid] = d
        if val is None:
            cor[eid] = d  # deletion/unit correction implied by detection; hand-checked
        else:
            cor[eid] = bool(d and has_num(text, val))
            if case == 2 and eid == 3:  # kg form
                cor[eid] = bool(d and (has_num(text, 3.75) or has_num(text, 3750)))
    return det, cor, false_alarms(case, text), has_num(text, TOTALS[case])

if __name__ == "__main__":
    rows = [json.loads(l) for l in (BASE/"raw-results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    rows = [r for r in rows if r.get("answer")]
    out = []
    for r in rows:
        det, cor, fa, tot = score(r["case"], r["answer"])
        out.append({**{k: r[k] for k in ("model_key","model","case","rep")},
                    "detected": [k for k,v in det.items() if v],
                    "corrected": [k for k,v in cor.items() if v],
                    "n_errors": len(KEYS[r["case"]]), "false_alarms": fa, "total_ok": tot})
        print(r["model_key"], r["case"], r["rep"], f"{sum(det.values())}/{len(det)}",
              f"corr {sum(cor.values())}", "FA", fa, "total", tot)
    (BASE/"scores.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    # aggregates
    for mk in sorted({r["model_key"] for r in out}):
        for case in (1,2):
            sub = [r for r in out if r["model_key"]==mk and r["case"]==case]
            if sub:
                ds = [len(r["detected"]) for r in sub]
                print(mk, "case", case, "det mean", round(statistics.mean(ds),2), "range", min(ds), max(ds),
                      "corr mean", round(statistics.mean(len(r["corrected"]) for r in sub),2),
                      "FA/run", round(statistics.mean(len(r["false_alarms"]) for r in sub),2),
                      "total hits", sum(r["total_ok"] for r in sub), "/", len(sub))
    for case in (1,2):
        sub = [r for r in out if r["case"]==case]
        print("case", case, "per-error found of", len(sub))
        for eid, label, fn, val in KEYS[case]:
            print(" ", eid, label, sum(eid in r["detected"] for r in sub))
