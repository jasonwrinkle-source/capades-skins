#!/usr/bin/env python3
"""Author self-check (not independent review). Exit mismatches count."""
import json, os, sys
from fractions import Fraction
HERE=os.path.dirname(os.path.abspath(__file__))
skin=json.load(open(os.path.join(HERE,"thanacapades.json")))
errs=[]
def rhe(fr):
    n=fr.numerator//fr.denominator; rem=fr-n
    if rem>Fraction(1,2): return n+1
    if rem<Fraction(1,2): return n
    return n if n%2==0 else n+1
if set(skin)!= {"name","skin","domain","meter","about","categories","samples","scribe","sceneSetter"}: errs.append("top keys")
topics=[t for c in skin["categories"] for s in c["subcategories"] for t in s["topics"]]
ids=[t["id"] for t in topics]
if len(ids)!=len(set(ids)): errs.append("dup ids")
for t in topics:
    if not t["id"].startswith("xth"): errs.append(t["id"])
    w={1:"monopole-slider",2:None,3:"triangle",6:"hexad-radar"}[len(t["poles"])]
    if w and t["widget"]!=w: errs.append(f"widget {t['id']}")
    if len(t["poles"])==2 and t["widget"] not in ("trilinear-line","linear-sliders"): errs.append(f"widget2 {t['id']}")
    for p in t["poles"]:
        r=t["research"][p["key"]]
        items=[x["text"] for x in r["reasonList"]]
        if "; ".join(items)+"."!=r["reasons"]: errs.append(f"reasons agree {t['id']} {p['key']}")
        if len(items)<2: errs.append(f"floor {t['id']}")
        for j,x in enumerate(r["reasonList"]):
            if x["id"]!=f"R:{t['id']}:{p['key']}#{j+1}": errs.append("reason id")
arch=[s for s in skin["samples"].values() if s["kind"]=="archetype"]
if len(arch)!=8: errs.append("archetypes!=8")
neg=tot=0
for aid,s in skin["samples"].items():
    if s["count"]!=len(topics) or len(s["payload"]["ratings"])!=len(topics): errs.append(f"count {aid}")
    if not os.path.exists(os.path.join(HERE,s["emblem"])): errs.append(f"emblem {aid}")
    for t in topics:
        r=s["payload"]["ratings"][t["id"]]; adv=r["advocacy"]; rec=r["receptivity"]
        poles=[p["key"] for p in t["poles"]]
        if set(adv)!=set(poles)|{"intensity"}: errs.append(f"adv keys {aid} {t['id']}")
        if adv["intensity"]!=max((adv[p] for p in poles),key=abs): errs.append(f"adv intensity {aid} {t['id']}")
        # openness recovered: rec must equal rhe(open*adv/100) for some open 0..100 consistent per profile-topic; check ratio bounds via stored openness unknown -> verify sign & |rec|<=|adv|
        for p in poles:
            tot+=1; neg+= adv[p]<0
            if abs(rec[p])>abs(adv[p]) or (adv[p]!=0 and rec[p]!=0 and (rec[p]<0)!=(adv[p]<0)): errs.append(f"rec sign {aid} {t['id']}")
        if rec["intensity"]!=max((rec[p] for p in poles),key=abs): errs.append(f"rec intensity {aid} {t['id']}")
blob=json.dumps(skin).lower()
for need in ["host safety handler","never permission","stop or skip","adult","fictional","no topic rating a desire to die","current instruction overrides"]:
    if need not in blob: errs.append(f"safety missing {need}")
print(f"topics={len(topics)} poles={sum(len(t['poles']) for t in topics)} archetypes={len(arch)} negative_placements={neg}/{tot} ({neg/tot:.1%})")
print("mismatches:",len(errs)); [print(" -",e) for e in errs]
sys.exit(1 if errs else 0)
