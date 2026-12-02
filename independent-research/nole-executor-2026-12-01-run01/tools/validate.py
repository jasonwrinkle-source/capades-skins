#!/usr/bin/env python3
"""Generic validator (guide §7 + extras). Usage: python3 tools/validate.py <skin-dir-name>
Size rule: owner override 2026-12-01 -> research 13 KB .. ~5 MB (no 25 KB cap).
Unheld-pole check: every pole that no archetype holds at >=56 (strong) must be named in research §5."""
import json, os, re, csv, sys, xml.dom.minidom, importlib
from fractions import Fraction
TOOLS=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(TOOLS)
sys.path.insert(0,os.path.join(TOOLS,"skins",sys.argv[1])); meta=importlib.import_module("meta").META
P=meta["file_prefix"]; J=json.load(open(f"{R}/skins/{meta['skin']}.json")); doc=open(f"{R}/research/{P}-research.md").read()
ACT=meta.get("shape")=="activity"   # activity skin (guide §4.3): single-shape ratings, genre "story"
op={} if ACT else {(a,t):int(o) for a,t,o in list(csv.reader(open(f"{R}/research/{P}-openness.csv")))[1:]}
V=lambda r: r if ACT else r["advocacy"]
res=[]; ok=lambda n,c,d="": res.append((n,"PASS" if c else "FAIL",d))
allowed={"name","skin","domain","meter","about","categories","samples","scribe","sceneSetter"}
ok("top-level keys only allowed",set(J)==allowed,sorted(set(J)^allowed))
ok("meter is one word",len(J["meter"].split())==1,J["meter"])
topics=[t for c in J["categories"] for t in c.get("topics",[])+[x for s in c.get("subcategories",[]) for x in s["topics"]]]
ok("topic count 40-110",40<=len(topics)<=110,len(topics))
GR=lambda t: t.get("type")=="give_receive"   # directional pair (AGENTS.md): type + give_label/receive_label, plain {give, receive} ratings
ok("required topic fields",all(all(k in t for k in (["id","name","question","type","give_label","receive_label","risk","source"] if GR(t) else ["id","name","question","poles","widget","risk","source"])) for t in topics))
ok("give_receive topics: no widget/poles/hovertip/intensity keys (owner NOLE-003), only valid in action (activity) skins",all(not ({"widget","poles","hovertip","intensity"} & set(t)) for t in topics if GR(t)) and (ACT or not any(GR(t) for t in topics)),sum(GR(t) for t in topics))
for t in topics:
    if GR(t): t["poles"]=[{"key":"give","label":t["give_label"]},{"key":"receive","label":t["receive_label"]}]   # flanks play the pole role below
W={2:"slider",3:"triangle",4:"switchbox"}
ok("2-4 poles & widget matches",all(W.get(len(t["poles"]))==t["widget"] for t in topics if not GR(t)),{w:sum(t.get("widget")==w for t in topics) for w in W.values()})
ok("unique topic ids / names",len({t["id"] for t in topics})==len(topics)==len({t["name"] for t in topics}))
cn=[c["name"] for c in J["categories"]]; ok("category names distinct from topic names",not set(cn)&{t["name"] for t in topics})
ok("no category over 8 direct topics without subcategories",all(len(c.get("topics",[]))<=8 for c in J["categories"]))
secs=set(re.findall(r"^### §3\.(\d+) ",doc,re.M))
ok("every source -> existing §3 section",all(t["source"].startswith(f"{P}-research.md §3.") and t["source"].split("§3.")[1] in secs for t in topics))
arch=[k for k,v in J["samples"].items() if v["kind"]=="archetype"]
ok("archetypes >= 6",len(arch)>=6,len(arch))
viol=[]; n=0; ni=0; fl=0
for sid,s in J["samples"].items():
    rt=s["payload"]["ratings"]
    if s["count"]!=len(rt): viol.append((sid,"count"))
    if set(rt)!={t["id"] for t in topics}: viol.append((sid,"missing topics"))
    for t in topics:
        r=rt[t["id"]]; keys=[p["key"] for p in t["poles"]]
        if ACT:
            if GR(t):
                if set(r)!=set(keys): viol.append((sid,t["id"],"give_receive keys")); continue
                n+=2
                if any(not (isinstance(r[k],int) and -100<=r[k]<=100) for k in keys): viol.append((sid,t["id"],"give_receive range"))
                continue
            if set(r)!=set(keys)|{"intensity"}: viol.append((sid,t["id"],"single-shape keys")); continue
            vals=[r[k] for k in keys]; m=max(abs(x) for x in vals); ni+=1; n+=len(keys)
            if any(not -100<=x<=100 for x in vals): viol.append((sid,t["id"],"range"))
            if r["intensity"]!=next(x for x in vals if abs(x)==m): viol.append((sid,t["id"],"intensity"))
            continue
        a,rc=r["advocacy"],r["receptivity"]
        if set(a)!=set(keys)|{"intensity"} or set(rc)!=set(keys)|{"intensity"}: viol.append((sid,t["id"],"keys")); continue
        o=op[(sid,t["id"])]
        for k in keys:
            n+=1; exact=round(Fraction(o,100)*a[k])
            if rc[k]!=exact: viol.append((sid,t["id"],k,"recept"))
            if round(o/100*a[k])!=exact: fl+=1
            if not -100<=a[k]<=100: viol.append((sid,t["id"],k,"range"))
        for d in (a,rc):
            ni+=1; vals=[d[k] for k in keys]; m=max(abs(v) for v in vals)
            if d["intensity"]!=next(v for v in vals if abs(v)==m): viol.append((sid,t["id"],"intensity"))
    f=f"{R}/{s['emblem']}"
    if not os.path.exists(f): viol.append((sid,"emblem missing"))
    else: xml.dom.minidom.parse(f)
ok(("ratings complete; count=len; single shape (activity skin, no advocacy/receptivity split); intensity signed-max (tie -> first-declared pole); emblems parse" if ACT else "ratings complete; count=len; receptivity exact-fraction; intensity signed-max (tie -> first-declared pole); emblems parse"),not viol,f"{n} receptivity + {ni} intensity values recomputed; float would differ on {fl}; violations={viol[:5]}")
neg=sum(1 for s in J["samples"].values() for r in s["payload"]["ratings"].values() for k,v in V(r).items() if k!="intensity" and v<0)
ok("negative advocacy values present (sign preserved verbatim by builder)",neg>0,neg)
sp=lambda a,b: doc.split(f"\n## §{a} ")[1].split(f"\n## §{b} ")[0]
s2,s3,s4,s5=sp(2,3),sp(3,4),sp(4,5),sp(5,6)
ok("§2 covers every topic",all(f"**{t['name']}**" in s2 for t in topics))
miss=[]
for t in topics:
    h=f"### §3.{t['source'].split('§3.')[1]} {t['name']}"
    if h not in s3: miss.append((t["id"],"heading")); continue
    blk=s3.split(h)[1].split("\n### ")[0]
    for p in t["poles"]:
        lab=p["label"].split(" (")[0]; line=[l for l in blk.splitlines() if l.startswith(f"- **{lab}.**")]
        if not line or "*Stat:*" not in line[0] or "*Move:*" not in line[0] or len(line[0].split("*Stat:*")[0].split(";"))<2: miss.append((t["id"],lab))
ok("§3 every topic & pole: >=2 reasons, stat or explicit none, move sentence",not miss,miss[:5])
if meta.get("key_results"):
    kmiss=[]
    for t in topics:
        blk=s3.split(f"### §3.{t['source'].split('§3.')[1]} {t['name']}")[1].split("\n### ")[0]
        for p in t["poles"]:
            lab=p["label"].split(" (")[0]; line=[l for l in blk.splitlines() if l.startswith(f"- **{lab}.**")]
            if not line or "*Key results:*" not in line[0]: kmiss.append((t["id"],lab))
    ok("§3 Key results line on every pole (key_results skins)",not kmiss,kmiss[:5])
ok("§4 covers every archetype",all(f"(`{a}`)" in s4 for a in arch))
pos=[doc.find(f"\n## §{i} ") for i in range(1,7)]; ok("six sections in order",all(p>=0 for p in pos) and pos==sorted(pos))
sz=len(doc.encode()); ok("research size 13 KB .. 5 MB (owner override)",13000<=sz<=5_000_000,f"{sz} bytes")
unheld=[(t["name"],p["label"].split(" (")[0]) for t in topics for p in t["poles"]
        if max((J["samples"][a]["payload"]["ratings"][t["id"]] if ACT else J["samples"][a]["payload"]["ratings"][t["id"]]["advocacy"])[p["key"]] for a in arch)<56]
unnamed=[u for u in unheld if f"*{u[1]}*" not in s5]
ok("unheld poles (no archetype >=56) all named in §5",not unnamed,f"{len(unheld)} unheld: {unheld}; not named: {unnamed}")
sc=json.dumps(J["scribe"]).lower()
if ACT: ok("activity skin: scribe/sceneSetter genre and output are story (guide §4.5)",all(J[k].get("genre")=="story" and J[k].get("output")=="story" for k in ("scribe","sceneSetter")))
ok("scribe asks reasons/stats, attribution, meeting points, gaps, open question",all(w in sc for w in ["reasons","statistic","attribute","meeting points","gaps","open question"]))
ok("scribe/sceneSetter avoid debate/dialectic/winner",not any(w in sc+json.dumps(J["sceneSetter"]).lower() for w in ["debate","dialectic","winner"]))
ok("filenames exact",all(os.path.exists(x) for x in (f"{R}/skins/{P}capades.json",f"{R}/research/{P}-research.md")))
out="\n".join(f"{s:4} {n}  {d}" for n,s,d in res); print(out)
open(f"{R}/research/{P}-validation-output.txt","w").write(out+"\n")
sys.exit(0 if all(s=="PASS" for _,s,_ in res) else 1)
