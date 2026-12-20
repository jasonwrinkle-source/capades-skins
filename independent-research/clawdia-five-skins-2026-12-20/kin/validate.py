import json,os,sys,hashlib,re,csv
from fractions import Fraction
OUT=os.path.dirname(os.path.abspath(__file__))
skin=json.load(open(os.path.join(OUT,"kincapades.json")))
errs=[];topics=[]
assert set(skin)=={"name","skin","domain","meter","about","categories","samples","scribe","sceneSetter"}, set(skin)
for c in skin["categories"]:
    for s in c["subcategories"]: topics+=s["topics"]
ids=[t["id"] for t in topics]
if len(ids)!=len(set(ids)): errs.append("dup ids")
poles=reasons=stats=mono=0; moves=[]; glyphs=[]
for t in topics:
    poles+=len(t["poles"]); glyphs.append(t["glyph"])
    if len(t["poles"])==1: mono+=1
    if t["widget"] not in ("linear-sliders","trilinear-line"): errs.append(t["id"]+" widget")
    for p in t["poles"]:
        r=t["research"][p["key"]]; reasons+=len(r["reasonList"]); moves.append(r["move"])
        if len(r["reasonList"])<2: errs.append(t["id"]+" floor")
        joined="; ".join(x["text"] for x in r["reasonList"])+"."
        if joined!=r["reasons"]: errs.append(t["id"]+" reasons mismatch")
        for j,x in enumerate(r["reasonList"]):
            if x["id"]!=f"R:{t['id']}:{p['key']}#{j+1}": errs.append(x["id"])
            if x["source"] not in ("holder-voice-source","source-informed-inference","design-hypothesis"): errs.append(x["id"]+" grounding label")
            if re.search(r"\b(most|many|nearly|widely|majority|minority)\b|%",x["text"]): errs.append(x["id"]+" prevalence cue in reason")
        if r["statistic"]!="No reliable statistic found.": stats+=1; errs.append(t["id"]+" populated pole statistic (context figures stay out of pole slots)")
if len(set(moves))!=len(moves): errs.append("move lines not distinct")
if len(set(glyphs))!=len(glyphs): errs.append("topic glyphs not distinct")
# safeguards in full in about + both templates; no superseded Philo name
guard_bits=["never authorizes contact","current instruction","overrides any stored rating","honoured as stated",
"justify a boundary","No crisis, medical, legal or safeguarding"]
for where,text in [("about",skin["about"]),
                   ("scribe"," ".join(skin["scribe"]["prompt"]["rules"])),
                   ("sceneSetter"," ".join(skin["sceneSetter"]["prompt"]["rules"]))]:
    for bit in guard_bits:
        if bit not in text: errs.append(f"{where} missing safeguard: {bit}")
blob=json.dumps(skin)
if re.search(r"\bPhilo\b(?!capades)",blob): errs.append("superseded Philo name present")
if "images/emblems/" in blob: errs.append("stale emblem path images/emblems/")
# emblems resolve and are distinguishable
hashes=set()
for sid,s in skin["samples"].items():
    path=os.path.join(OUT,s["emblem"])
    if not os.path.isfile(path): errs.append(sid+" emblem missing at "+s["emblem"]); continue
    hashes.add(hashlib.md5(open(path,"rb").read()).hexdigest())
if len(hashes)!=len(skin["samples"]): errs.append("emblems not distinguishable")
def rhe(fr):
    n=fr.numerator//fr.denominator; rem=fr-n
    return n+1 if rem>Fraction(1,2) else n if rem< Fraction(1,2) else (n if n%2==0 else n+1)
neg=tot=bothpos=0; privacy_advocates=[]
for sid,s in skin["samples"].items():
    ratings=s["payload"]["ratings"]
    if s["count"]!=len(ratings) or len(ratings)!=len(topics): errs.append(sid+" count")
    if ratings["xki0030"]["advocacy"]["private-illness"]>=70: privacy_advocates.append(sid)
    for t in topics:
        r=ratings[t["id"]]; adv=r["advocacy"]; rec=r["receptivity"]
        vals=[adv[p["key"]] for p in t["poles"]]
        if all(v>0 for v in vals): bothpos+=1
        # Tie rule: greatest absolute value, exact tie -> first-listed pole (signed).
        if adv["intensity"]!=(vals[0] if abs(vals[0])>=abs(vals[1]) else vals[1]): errs.append(sid+t["id"]+" adv intensity tie rule")
        rvals=[rec[p["key"]] for p in t["poles"]]
        if rec["intensity"]!=(rvals[0] if abs(rvals[0])>=abs(rvals[1]) else rvals[1]): errs.append(sid+t["id"]+" rec intensity tie rule")
        ok=False
        for op in range(0,101):
            if all(rhe(Fraction(op,100)*adv[p["key"]])==rec[p["key"]] for p in t["poles"]): ok=True;break
        if not ok: errs.append(sid+t["id"]+" receptivity not derivable")
        neg+=sum(1 for v in vals if v<0); tot+=len(vals)
if not privacy_advocates: errs.append("no affirmative privacy advocate (private-illness >=70)")
# evidence ledger joins to JSON reasons and grounding labels
rows=list(csv.DictReader(open(os.path.join(OUT,"evidence.tsv")),delimiter="\t"))
if len(rows)!=reasons: errs.append(f"evidence rows {len(rows)} != reasons {reasons}")
ground={}
for row in rows: ground[row["grounding"]]=ground.get(row["grounding"],0)+1
print(f"topics={len(topics)} poles={poles} monopoles={mono} reasons={reasons} pole_stats={stats} archetypes={len(skin['samples'])} "
      f"negative_placements={neg}/{tot} ({neg/tot:.1%}) both_positive_profile_topics={bothpos} "
      f"privacy_advocates={','.join(privacy_advocates)} emblems_distinct={len(hashes)} grounding={ground} mismatches={len(errs)}")
for e in errs[:20]: print("ERR",e)
sys.exit(1 if errs else 0)
