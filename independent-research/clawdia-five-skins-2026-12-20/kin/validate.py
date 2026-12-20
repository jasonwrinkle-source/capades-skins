import json,os,sys
from fractions import Fraction
OUT=os.path.dirname(os.path.abspath(__file__))
skin=json.load(open(os.path.join(OUT,"kincapades.json")))
errs=[];topics=[]
assert set(skin)=={"name","skin","domain","meter","about","categories","samples","scribe","sceneSetter"}, set(skin)
for c in skin["categories"]:
    for s in c["subcategories"]: topics+=s["topics"]
ids=[t["id"] for t in topics]
if len(ids)!=len(set(ids)): errs.append("dup ids")
poles=reasons=stats=mono=0
for t in topics:
    poles+=len(t["poles"])
    if len(t["poles"])==1: mono+=1
    if t["widget"] not in ("linear-sliders","trilinear-line"): errs.append(t["id"]+" widget")
    for p in t["poles"]:
        r=t["research"][p["key"]]; reasons+=len(r["reasonList"])
        if len(r["reasonList"])<2: errs.append(t["id"]+" floor")
        joined="; ".join(x["text"] for x in r["reasonList"])+"."
        if joined!=r["reasons"]: errs.append(t["id"]+" reasons mismatch")
        for j,x in enumerate(r["reasonList"]):
            if x["id"]!=f"R:{t['id']}:{p['key']}#{j+1}": errs.append(x["id"])
        if r["statistic"]!="No reliable statistic found.": stats+=1
def rhe(fr):
    n=fr.numerator//fr.denominator; rem=fr-n
    return n+1 if rem>Fraction(1,2) else n if rem< Fraction(1,2) else (n if n%2==0 else n+1)
neg=tot=0
for sid,s in skin["samples"].items():
    ratings=s["payload"]["ratings"]
    if s["count"]!=len(ratings) or len(ratings)!=len(topics): errs.append(sid+" count")
    for t in topics:
        r=ratings[t["id"]]; adv=r["advocacy"]; rec=r["receptivity"]
        vals=[adv[p["key"]] for p in t["poles"]]
        if abs(adv["intensity"])!=max(abs(v) for v in vals) or adv["intensity"] not in vals: errs.append(sid+t["id"]+" adv intensity")
        rvals=[rec[p["key"]] for p in t["poles"]]
        if abs(rec["intensity"])!=max(abs(v) for v in rvals) or rec["intensity"] not in rvals: errs.append(sid+t["id"]+" rec intensity")
        # receptivity must be a consistent openness fraction of advocacy (exact, round-half-even)
        ok=False
        for op in range(0,101):
            if all(rhe(Fraction(op,100)*adv[p["key"]])==rec[p["key"]] for p in t["poles"]): ok=True;break
        if not ok: errs.append(sid+t["id"]+" receptivity not derivable")
        neg+=sum(1 for v in vals if v<0); tot+=len(vals)
print(f"topics={len(topics)} poles={poles} monopoles={mono} reasons={reasons} pole_stats={stats} archetypes={len(skin['samples'])} negative_placements={neg}/{tot} ({neg/tot:.1%}) mismatches={len(errs)}")
for e in errs[:20]: print("ERR",e)
sys.exit(1 if errs else 0)
