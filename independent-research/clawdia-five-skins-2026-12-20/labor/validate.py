#!/usr/bin/env python3
"""Author self-check (not independent review): recompute arithmetic from laborcapades.json."""
import json,csv,os,sys
from fractions import Fraction
B=os.path.dirname(os.path.abspath(__file__))
skin=json.load(open(f"{B}/laborcapades.json"))
errs=[]
assert set(skin)=={"name","skin","domain","meter","about","categories","samples","scribe","sceneSetter"}, set(skin)
topics=[t for c in skin["categories"] for s in c["subcategories"] for t in s["topics"]]
poles=reasons=0
ids=set()
for t in topics:
 if t["id"] in ids: errs.append(f"dup id {t['id']}")
 ids.add(t["id"])
 if not t["id"].startswith("xla"): errs.append(f"prefix {t['id']}")
 want="triangle" if len(t["poles"])==3 else "linear-sliders" if len(t["poles"])==2 else None
 if t["widget"]!=want: errs.append(f"widget {t['id']} {t['widget']}!={want}")
 if set(t["research"])!={p["key"] for p in t["poles"]}: errs.append(f"research keys {t['id']}")
 for p in t["poles"]:
  poles+=1; r=t["research"][p["key"]]; reasons+=len(r["reasonList"])
  if len(r["reasonList"])<2: errs.append(f"floor {t['id']}/{p['key']}")
  if r["reasons"]!="; ".join(x["text"] for x in r["reasonList"])+".": errs.append(f"reasons mismatch {t['id']}/{p['key']}")
  for n,x in enumerate(r["reasonList"],1):
   if x["id"]!=f"R:{t['id']}:{p['key']}#{n}": errs.append(f"reason id {x['id']}")
arch=[s for s in skin["samples"].values() if s["kind"]=="archetype"]
samp=[s for s in skin["samples"].values() if s["kind"]=="sample"]
neg=tot=placements=0
for pid,s in skin["samples"].items():
 ratings=s["payload"]["ratings"]
 if s["count"]!=len(ratings) or len(ratings)!=len(topics): errs.append(f"count {pid}")
 if not os.path.exists(os.path.join(B,s["emblem"])): errs.append(f"emblem {pid}")
 for t in topics:
  r=ratings[t["id"]]; keys=[p["key"] for p in t["poles"]]
  for shape in ("advocacy","receptivity"):
   if set(r[shape])!=set(keys)|{"intensity"}: errs.append(f"shape {pid}/{t['id']}/{shape}")
   vals=[r[shape][k] for k in keys]
   if r[shape]["intensity"]!=max(vals,key=abs): errs.append(f"intensity {pid}/{t['id']}/{shape}")
   if any(not -100<=v<=100 for v in vals): errs.append(f"range {pid}/{t['id']}")
  placements+=len(keys)
  if s["kind"]=="archetype":
   tot+=len(keys); neg+=sum(1 for k in keys if r["advocacy"][k]<0)
ev=list(csv.DictReader(open(f"{B}/evidence.tsv"),delimiter="\t"))
if len(ev)!=reasons: errs.append(f"evidence rows {len(ev)}!={reasons}")
print(f"topics={len(topics)} poles={poles} reasons={reasons} archetypes={len(arch)} samples={len(samp)} placements={placements}")
print(f"archetype negative placements={neg}/{tot} ({neg/tot:.1%})")
print(f"monopoles={sum(1 for t in topics if len(t['poles'])==1)} two-pole={sum(1 for t in topics if len(t['poles'])==2)} three-pole={sum(1 for t in topics if len(t['poles'])==3)}")
print("MISMATCHES:",len(errs))
for e in errs: print(" -",e)
sys.exit(1 if errs else 0)
