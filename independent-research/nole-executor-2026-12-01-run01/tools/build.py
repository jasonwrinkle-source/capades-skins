#!/usr/bin/env python3
"""Generic skin builder. Usage: python3 tools/build.py <skin-dir-name>   (data in tools/skins/<name>/)
Data modules: topics.py (CATS, T), archetypes.py (A), meta.py (META, S1, S5, S6, SHAPES, GLYPH_EXTRA).
Writes skins/<skin>.json, research/<prefix>-research.md, research/<prefix>-openness.csv, images/emblems/*.svg.
Derived values: receptivity = round(Fraction(openness,100)*advocacy) (exact round-half-even);
intensity = signed largest-|value| pole; on an exact tie at the maximum |value| the first-declared pole wins
(owner ruling 2026-12-02, replacing the earlier 'positive wins').
Activity skins (META["shape"]=="activity", guide §4.3): single per-pole rating set + intensity, no receptivity/openness;
rating strings are "a,b,c" (no "|openness"); no openness CSV is written."""
import json, os, sys, csv, importlib
from xml.sax.saxutils import escape as xesc
from fractions import Fraction
TOOLS=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(TOOLS)
sys.path.insert(0,TOOLS)
from glyphs import GLYPH
def load(name):
    sys.path.insert(0,os.path.join(TOOLS,"skins",name))
    mods=[importlib.import_module(m) for m in ("topics","archetypes","meta")]
    sys.path.pop(0)
    for m in ("topics","archetypes","meta"): sys.modules.pop(m,None)
    return mods
def intensity(vals):
    # first-declared pole among those at the maximum |value| wins (owner ruling 2026-12-02)
    m=max(abs(v) for v in vals)
    return next(v for v in vals if abs(v)==m)
def recept(o,a): return round(Fraction(o,100)*a)
W={2:"slider",3:"triangle",4:"switchbox"}
def short(label): return label.split(" (")[0]
def build(name):
    CT,CA,M=load(name); meta=M.META; G=dict(GLYPH,**M.GLYPH_EXTRA); act=meta.get("shape")=="activity"
    T=CT.T; res=f"{meta['file_prefix']}-research.md"
    for i,t in enumerate(T,1): t["id"]=f"{meta['id_prefix']}{i:04d}"; t["sec"]=i
    cats=[]
    for cid,cname in CT.CATS:
        tops=[]
        for t in (x for x in T if x["cat"]==cid):
            if t.get("gr"):   # directional pair (action maps; AGENTS.md "Directional pair"): type give_receive + labels, no poles/widget
                assert len(t["poles"])==2 and t["poles"][0][0]=="give" and t["poles"][1][0]=="receive",t["name"]
                o={"id":t["id"],"name":t["name"],"type":"give_receive","give_label":t["poles"][0][1],"receive_label":t["poles"][1][1],
                   "question":t["q"],
                   "hovertip":{"issue":t["q"],"poles":[{"label":short(p[1]),"text":p[2]} for p in t["poles"]]},
                   "glyph":G[t["glyph"]],"glyphLabel":t["glyph"]+" icon","risk":bool(t.get("risk",False)),
                   "source":f"{res} §3.{t['sec']}"}
            else:
              o={"id":t["id"],"name":t["name"],"question":t["q"],
               "poles":[{"key":p[0],"label":p[1]} for p in t["poles"]],
               "hovertip":{"issue":t["q"],"poles":[{"label":short(p[1]),"text":p[2]} for p in t["poles"]]},
               "glyph":G[t["glyph"]],"glyphLabel":t["glyph"]+" icon","risk":bool(t.get("risk",False)),
               "widget":W[len(t["poles"])],"source":f"{res} §3.{t['sec']}"}
            if t.get("comm"): o["communities"]=t["comm"]
            o["archetype"]=None; tops.append(o)
        cats.append({"id":cid,"name":cname,"topics":tops})
    samples={}; rows=[]; best={}
    for aid,a in CA.A.items():
        assert len(a["r"])==len(T),(aid,len(a["r"]))
        ratings={}
        for t,s in zip(T,a["r"]):
            if act:
                assert "|" not in s,(aid,t["id"],s); advs=[int(x) for x in s.split(",")]
                assert len(advs)==len(t["poles"]),(aid,t["id"],s)
                one={p[0]:v for p,v in zip(t["poles"],advs)}
                if not t.get("gr"): one["intensity"]=intensity(advs)   # give_receive: plain {"give": v, "receive": v} (AGENTS.md)
                ratings[t["id"]]=one
            else:
                advs,op=s.split("|"); op=int(op); advs=[int(x) for x in advs.split(",")]
                assert len(advs)==len(t["poles"]),(aid,t["id"],s)
                adv={p[0]:v for p,v in zip(t["poles"],advs)}; rec={k:recept(op,v) for k,v in adv.items()}
                adv["intensity"]=intensity(advs); rec["intensity"]=intensity([rec[p[0]] for p in t["poles"]])
                ratings[t["id"]]={"advocacy":adv,"receptivity":rec}; rows.append((aid,t["id"],op))
            kind=a.get("kind","archetype")
            if kind=="archetype" and max(advs)>=80 and (t["id"] not in best or max(advs)>best[t["id"]][1]): best[t["id"]]=(aid,max(advs))
        samples[aid]={"name":a["name"],"kind":a.get("kind","archetype"),"count":len(ratings),"about":a["about"],
          **({"links":a["links"]} if a.get("links") else {}),
          "skin":meta["skin"],"stack":a["name"],"stackKey":aid,"date":meta["date"],"emblem":f"images/emblems/{aid}.svg",
          "payload":{"app":"sexcapades","version":16,"noFlash":True,"profileName":a["name"],"archetype":a["name"],
                     "aboutMe":a["me"],"skin":meta["skin"],"ratings":ratings}}
    for c in cats:
        for o in c["topics"]:
            if o["id"] in best: o["archetype"]=best[o["id"]][0]
    skin={k:meta[k] for k in ("name","skin","domain","meter","about")}
    skin.update(categories=cats,samples=samples,scribe=meta["scribe"],sceneSetter=meta["sceneSetter"])
    for d in ("skins","research","images/emblems"): os.makedirs(f"{ROOT}/{d}",exist_ok=True)
    json.dump(skin,open(f"{ROOT}/skins/{meta['skin']}.json","w"),ensure_ascii=False,indent=1)
    if not act:
        with open(f"{ROOT}/research/{meta['file_prefix']}-openness.csv","w",newline="") as f:
            w=csv.writer(f); w.writerow(["archetype","topic","openness"]); w.writerows(rows)
    for k,s in M.SHAPES.items():
        open(f"{ROOT}/images/emblems/{k}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" stroke="#333" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="#333"><title>{xesc(CA.A[k]["name"])}</title>{s}</svg>\n')
    L=[f"# {meta['title']} — research\n",meta["intro"]+"\n",M.S1,"## §2 Topic rationale\n"]
    for cid,cname in CT.CATS:
        L.append(f"### {cname}\n")
        for t in (x for x in T if x["cat"]==cid):
            L.append(f"- **{t['name']}** (§3.{t['sec']}). {t['why']} Poles: {' / '.join(p[1] for p in t['poles'])}\n")
    L.append("\n## §3 Reasons and statistics backing each position\n")
    for t in T:
        L.append(f"### §3.{t['sec']} {t['name']}\n")
        for p in t["poles"]:
            kr=f" *Key results:* {p[6]}" if len(p)>6 and p[6] else ""   # optional, theory-heavy skins; research doc only, no JSON key
            L.append(f"- **{short(p[1])}.** {'; '.join(p[3])}. *Stat:* {p[4]} *Move:* {p[5]}{kr}\n")
    L.append("\n## §4 Archetype research\n")
    for aid,a in CA.A.items():
        L.append(f"### {a['name']} (`{aid}`)\n{a['about']} Why: {a['why']} {meta.get('s4labels',('Receptive to','Closed to'))[0]}: {a['open']} {meta.get('s4labels',('Receptive to','Closed to'))[1]}: {a['closed']} Emblem: `{aid}.svg`.\n")
    L+=["\n",M.S5,"\n",M.S6]
    open(f"{ROOT}/research/{res}","w").write("\n".join(L))
    print(f"built {meta['skin']}: {len(T)} topics, {len(samples)} profiles")
if __name__=="__main__": build(sys.argv[1])
