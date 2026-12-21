#!/usr/bin/env python3
"""Validator (revision 2026-12-20). Intensity tie policy: greatest absolute
value; exact tie -> first-listed pole. Receptivity must equal
round-half-even(openness/100 * advocacy) for one openness per profile."""
import csv, hashlib, json, os, sys
from fractions import Fraction
def rhe(fr):
    fl=fr.numerator//fr.denominator; rem=fr-fl
    return fl+1 if rem>Fraction(1,2) else fl if rem<Fraction(1,2) else (fl if fl%2==0 else fl+1)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
skin=json.load(open("topocapades.json")); errs=[]
assert set(skin)=={"name","skin","domain","meter","about","categories","samples","scribe","sceneSetter"}, set(skin)
topics=[t for c in skin["categories"] for s in c["subcategories"] for t in s["topics"]]
ids=[t["id"] for t in topics]
if len(ids)!=len(set(ids)): errs.append("dup ids")
poles=reasons=mono=stats=risk=0
for t in topics:
    poles+=len(t["poles"]); mono+=len(t["poles"])==1; risk+=bool(t.get("risk"))
    if set(t["research"])!={p["key"] for p in t["poles"]}: errs.append(t["id"]+" research keys")
    for p in t["poles"]:
        r=t["research"][p["key"]]; reasons+=len(r["reasonList"])
        if len(r["reasonList"])<2: errs.append(t["id"]+" floor")
        if r["reasons"]!="; ".join(x["text"] for x in r["reasonList"])+".": errs.append(t["id"]+" reasons mismatch")
        for n,x in enumerate(r["reasonList"],1):
            if x["id"]!=f"R:{t['id']}:{p['key']}#{n}": errs.append(x["id"])
        if r["statistic"]!="No reliable statistic found.": stats+=1; errs.append(t["id"]+" populated pole statistic (figures are context only)")
arch=[s for s in skin["samples"].values() if s["kind"]=="archetype"]
neg=tot=ties=0; neg_int={}
for s in skin["samples"].values():
    if s["count"]!=len(s["payload"]["ratings"]) or s["count"]!=len(topics): errs.append(s["name"]+" count")
    # openness: exactly the candidates satisfying every receptivity value
    cand=set(range(101))
    for t in topics:
        r=s["payload"]["ratings"][t["id"]]
        for sec in ("advocacy","receptivity"):
            vals=[r[sec][p["key"]] for p in t["poles"]]
            want=vals[0] if abs(vals[0])>=abs(vals[1]) else vals[1]
            if r[sec]["intensity"]!=want: errs.append(f"{s['name']} {t['id']} {sec} intensity")
            if sec=="advocacy" and abs(vals[0])==abs(vals[1]) and vals[0]!=vals[1]: ties+=1
        for p in t["poles"]:
            a=r["advocacy"][p["key"]]; rec=r["receptivity"][p["key"]]
            cand={o for o in cand if rhe(Fraction(o,100)*a)==rec}
        neg+=sum(1 for k,v in r["advocacy"].items() if k!="intensity" and v<0); tot+=len(t["poles"])
        neg_int[s["name"]]=neg_int.get(s["name"],0)+(r["advocacy"]["intensity"]<0)
    if len(cand)!=1: errs.append(f"{s['name']} openness candidates {sorted(cand)}")
    else: print(f"{s['name']}: openness={cand.pop()} negative_intensities={neg_int[s['name']]}")
# emblems distinct and present
hashes={}
for aid,s in skin["samples"].items():
    path=s["emblem"]
    if not os.path.exists(path): errs.append(aid+" emblem missing"); continue
    hashes.setdefault(hashlib.md5(open(path,"rb").read()).hexdigest(),[]).append(aid)
for h,aids in hashes.items():
    if len(aids)>1: errs.append("emblem collision "+",".join(aids))
# evidence ledger joins and labels honestly
rows=list(csv.DictReader(open("evidence.tsv"),delimiter="\t"))
if len(rows)!=reasons: errs.append(f"evidence rows {len(rows)} != reasons {reasons}")
from collections import Counter
labels=Counter(r["grounding"] for r in rows)
pole_src={}
for r in rows: pole_src.setdefault((r["topic_id"],r["pole_key"]),set()).add(r["source_tags"])
for t in topics:
    srcs=[pole_src.get((t["id"],p["key"]),set()) for p in t["poles"]]
    if len(srcs)==2 and srcs[0] and srcs[0]==srcs[1]: errs.append(t["id"]+" same source bundle both poles")
print(f"topics={len(topics)} poles={poles} monopoles={mono} reasons={reasons} stats={stats} "
      f"archetypes={len(arch)} risk_flags={risk} exact_ties={ties} "
      f"negative_placements={neg}/{tot} ({neg/tot:.1%}) mismatches={len(errs)}")
for k,v in labels.items(): print(f"evidence[{v}] {k}")
for e in errs: print("MISMATCH",e)
sys.exit(1 if errs else 0)
