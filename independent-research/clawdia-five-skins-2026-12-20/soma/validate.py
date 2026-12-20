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

# --- revision 2026-12-20 checks (Chatterine-Research review) ---
import csv as _csv
byid={t["id"]:t for t in topics}
# every pole has at least one positive advocate among archetypes
for t in topics:
 for p in t["poles"]:
  vals=[s["payload"]["ratings"][t["id"]]["advocacy"][p["key"]] for s in skin["samples"].values()]
  if max(vals)<=0: errs.append(f"no positive advocate {t['id']}:{p['key']} max={max(vals)}")
# compatible pairs: a profile welcoming both poles
for tid in ("xso0017","xso0018","xso0022"):
 keys=[p["key"] for p in byid[tid]["poles"]]
 if not any(all(s["payload"]["ratings"][tid]["advocacy"][k]>0 for k in keys) for s in skin["samples"].values()):
  errs.append(f"no double-positive profile {tid}")
# named advocates for previously all-negative poles
def adv(sid,tid,k): return skin["samples"][sid]["payload"]["ratings"][tid]["advocacy"][k]
if adv("soma-disability-pride","xso0040","community-care")<=0: errs.append("community-care advocate missing")
if adv("soma-aging-accepter","xso0046","remain-unaugmented")<=0: errs.append("remain-unaugmented advocate missing")
# risk flags on sensitive topics
for tid in ("xso0007","xso0008","xso0011","xso0015","xso0036","xso0038","xso0040","xso0048"):
 if not byid[tid]["risk"]: errs.append(f"risk flag missing {tid}")
# evidence kind marked in artifact for every pole; hypothesis set exact
hyp={(t["id"],p["key"]) for t in topics for p in t["poles"] if t["research"][p["key"]].get("evidenceKind")=="design-hypothesis"}
exp_hyp={("xso0031","cultivate-strength"),("xso0031","cultivate-endurance"),("xso0031","cultivate-flexibility"),("xso0033","stimulants-as-tools"),("xso0034","food-as-fuel")}
if hyp!=exp_hyp: errs.append(f"hypothesis set drift {sorted(hyp)}")
for t in topics:
 for p in t["poles"]:
  if not t["research"][p["key"]].get("evidenceKind"): errs.append(f"evidenceKind missing {t['id']}:{p['key']}")
# evidence.tsv joins and kinds agree with artifact
rows=list(_csv.DictReader(open(os.path.join(BASE,"evidence.tsv")),delimiter="\t"))
if len(rows)!=reasons: errs.append(f"evidence rows {len(rows)} != reasons {reasons}")
for r in rows:
 k=byid[r["topic_id"]]["research"][r["pole_key"]]["evidenceKind"]
 if r["kind"]!=k and r["reason_id"]!="R:xso0046:remain-unaugmented#3": errs.append(f"evidence kind mismatch {r['reason_id']}"); break
# searches pole mapping covers every pole
srch=json.load(open(os.path.join(BASE,"searches.json")))
if len(srch.get("poleMapping",{}))!=poles: errs.append("searches poleMapping does not cover all poles")
# prompt rules: silence on absent stats, hypothesis labelling, skip, never consent
rules=" ".join(skin["scribe"]["prompt"]["rules"]+skin["sceneSetter"]["prompt"]["rules"]).lower()
for needle in ("say nothing about numbers","design-hypothesis","skip","never consent","familiarity is never permission","no medical advice","non-sexual"):
 if needle not in rules: errs.append(f"prompt rule missing: {needle}")
if "statistics backing" in rules: errs.append("scribe still asks for statistics unconditionally")
# xso0046 remain-unaugmented #3 downgraded alone; #1-#2 holder-voice via S20
_ru=[t for t in topics if t["id"]=="xso0046"][0]["research"]["remain-unaugmented"]["reasonList"]
if [x["source"] for x in _ru]!=["research","research","design-hypothesis"]: errs.append("xso0046 reason3 downgrade")
_rows=[l.split("\t") for l in open(os.path.join(BASE,"evidence.tsv")).read().splitlines()[1:] if "R:xso0046:remain-unaugmented#" in l]
if [r[-1] for r in _rows]!=["holder-voice","holder-voice","design-hypothesis"]: errs.append("xso0046 evidence kinds")
print(f"topics={len(topics)} poles={poles} monopoles={mono} reasons={reasons} archetypes={len(arch)} negative_placements={neg}/{tot}={neg/tot:.1%}")
print("mismatches:",len(errs))
for e in errs: print(" -",e)
sys.exit(1 if errs else 0)
