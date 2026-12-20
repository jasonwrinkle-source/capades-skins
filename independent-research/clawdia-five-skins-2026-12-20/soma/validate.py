#!/usr/bin/env python3
import json,os,sys
from fractions import Fraction
BASE=os.path.dirname(os.path.abspath(__file__))
skin=json.load(open(os.path.join(BASE,"somacapades.json")))
errs=[]; topics=[]
assert set(skin)=={"name","skin","domain","meter","about","categories","samples","scribe","sceneSetter"}, set(skin)
for c in skin["categories"]:
 for s in c["subcategories"]: topics+=s["topics"]
ids=[t["id"] for t in topics]
if len(ids)!=len(set(ids)): errs.append("dup ids")
poles=0; reasons=0; mono=0
for t in topics:
 poles+=len(t["poles"]); mono+=len(t["poles"])==1
 exp={1:"monopole-slider",2:None,3:"triangle",4:"diamond"}[len(t["poles"])]
 if exp and t["widget"]!=exp: errs.append(t["id"]+" widget")
 if len(t["poles"])==2 and t["widget"] not in ("trilinear-line","linear-sliders"): errs.append(t["id"]+" widget2")
 for p in t["poles"]:
  r=t["research"].get(p["key"])
  if not r: errs.append(t["id"]+" missing research "+p["key"]); continue
  reasons+=len(r["reasonList"])
  if len(r["reasonList"])<2: errs.append(t["id"]+" thin")
  if r["reasons"]!="; ".join(x["text"] for x in r["reasonList"])+".": errs.append(t["id"]+" reasons mismatch "+p["key"])
  for n,x in enumerate(r["reasonList"],1):
   if x["id"]!=f"R:{t['id']}:{p['key']}#{n}": errs.append("bad reason id "+x["id"])
  if not r["statistic"] or not r["move"]: errs.append(t["id"]+" stat/move")
arch=[s for s in skin["samples"].values() if s["kind"]=="archetype"]
neg=tot=0
for sid,s in skin["samples"].items():
 ratings=s["payload"]["ratings"]
 if s["count"]!=len(ratings) or len(ratings)!=len(topics): errs.append(sid+" count")
 if not os.path.exists(os.path.join(BASE,s["emblem"])): errs.append(sid+" emblem")
 for t in topics:
  r=ratings.get(t["id"])
  if not r: errs.append(sid+" missing "+t["id"]); continue
  adv=r["advocacy"]; rec=r["receptivity"]
  if set(adv)!={p["key"] for p in t["poles"]}|{"intensity"}: errs.append(sid+" adv keys "+t["id"])
  if adv["intensity"]!=max((v for k,v in adv.items() if k!="intensity"),key=abs): errs.append(sid+" intensity "+t["id"])
  # openness inferred: rec/adv ratio check via exact recompute for some openness 0..100
  ok=any(all(rec[k]==round(Fraction(o*adv[k],100)) for k in adv if k!="intensity") for o in range(101))
  if not ok: errs.append(sid+" receptivity "+t["id"])
  if rec["intensity"]!=max((v for k,v in rec.items() if k!="intensity"),key=abs): errs.append(sid+" rec intensity")
  for k,v in adv.items():
   if k!="intensity": tot+=1; neg+=v<0
print(f"topics={len(topics)} poles={poles} monopoles={mono} reasons={reasons} archetypes={len(arch)} negative_placements={neg}/{tot}={neg/tot:.1%}")
print("mismatches:",len(errs))
for e in errs: print(" -",e)
sys.exit(1 if errs else 0)
