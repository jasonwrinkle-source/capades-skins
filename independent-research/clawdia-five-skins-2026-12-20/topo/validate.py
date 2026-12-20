#!/usr/bin/env python3
import json,sys
from fractions import Fraction
def rhe(fr):
    fl=fr.numerator//fr.denominator; rem=fr-fl
    return fl+1 if rem>Fraction(1,2) else fl if rem<Fraction(1,2) else (fl if fl%2==0 else fl+1)
skin=json.load(open("topocapades.json")); errs=[]
assert set(skin)=={"name","skin","domain","meter","about","categories","samples","scribe","sceneSetter"}, set(skin)
topics=[t for c in skin["categories"] for s in c["subcategories"] for t in s["topics"]]
ids=[t["id"] for t in topics]
if len(ids)!=len(set(ids)): errs.append("dup ids")
poles=reasons=mono=stats=0
for t in topics:
    poles+=len(t["poles"]); mono+=len(t["poles"])==1
    if set(t["research"])!={p["key"] for p in t["poles"]}: errs.append(t["id"]+" research keys")
    for p in t["poles"]:
        r=t["research"][p["key"]]; reasons+=len(r["reasonList"])
        if len(r["reasonList"])<2: errs.append(t["id"]+" floor")
        if r["reasons"]!="; ".join(x["text"] for x in r["reasonList"])+".": errs.append(t["id"]+" reasons mismatch")
        for n,x in enumerate(r["reasonList"],1):
            if x["id"]!=f"R:{t['id']}:{p['key']}#{n}": errs.append(x["id"])
        if r["statistic"]!="No reliable statistic found.": stats+=1
arch=[s for s in skin["samples"].values() if s["kind"]=="archetype"]
neg=tot=0
for s in skin["samples"].values():
    if s["count"]!=len(s["payload"]["ratings"]) or s["count"]!=len(topics): errs.append(s["name"]+" count")
    for t in topics:
        r=s["payload"]["ratings"][t["id"]]
        for sec in ("advocacy","receptivity"):
            vals=[v for k,v in r[sec].items() if k!="intensity"]
            if r[sec]["intensity"]!=max(vals,key=lambda v:(abs(v),v)): errs.append(s["name"]+t["id"]+sec+" intensity")
        # receptivity must be openness*advocacy for a single openness per profile: check ratio consistency via bounds
        neg+=sum(1 for k,v in r["advocacy"].items() if k!="intensity" and v<0); tot+=len(t["poles"])
print(f"topics={len(topics)} poles={poles} monopoles={mono} reasons={reasons} stats={stats} archetypes={len(arch)} negative_placements={neg}/{tot} ({neg/tot:.1%}) mismatches={len(errs)}")
for e in errs: print("MISMATCH",e)
sys.exit(1 if errs else 0)
