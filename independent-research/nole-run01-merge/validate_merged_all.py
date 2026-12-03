#!/usr/bin/env python3
"""Final validation pass over all 25 merged Nole run01 skin JSONs.

Checks (per skin, merged file in the worktree):
  1. parses as JSON
  2. topic / pole / archetype / sample counts
  3. every topic carries layer stance|inventory (and sublayer where present)
  4. no duplicate topic / sample / category IDs
  5. every sample's count == len(ratings)
  6. every sample has an emblem field; emblem file exists under images/emblems/
  7. no dangling rating refs (rating keys subset of topic IDs)
  8. intensity == signed largest-|value| pole for non-line ratings;
     flags are compared against the union of the production + frozen
     sources' flags, so any NEW violation introduced by the merge is visible.
Also prints the production (origin/main) before-counts for the report table.

Run from the worktree root:  python3 ~/workspace/scratch/nole-run01-merge-work/validate_merged_all.py
"""
import json, os, subprocess, sys
from fractions import Fraction

WORKTREE = os.path.expanduser("~/workspace/scratch/nole-run01-merge")
FROZEN = os.path.expanduser("~/workspace/scratch/nole-run01-merge-inputs/frozen")
SKINS = ["aesth","bio","chem","dance","dharma","discourse","experi","fast","flex",
         "fores","lingua","matter","metaindaba","nous","philos","polis","praxi",
         "quanta","quest","sage","sex","simul","tech","theori","voca"]
FNAME = {"voca": "vocapades.json"}
FROZEN_FNAME = {"voca": "vocacapades.json"}
def fname(s): return FNAME.get(s, s + "capades.json")

def all_topics(d):
    out = []
    def walk(n):
        if isinstance(n, dict):
            if isinstance(n.get("topics"), list): out.extend(n["topics"])
            for v in n.values(): walk(v)
        elif isinstance(n, list):
            for v in n: walk(v)
    walk(d.get("categories", []))
    return out

def all_cat_ids(d):
    out = []
    def walk(n):
        if isinstance(n, dict):
            if "id" in n and ("topics" in n or "categories" in n or "subcategories" in n):
                out.append(n["id"])
            for v in n.values(): walk(v)
        elif isinstance(n, list):
            for v in n: walk(v)
    walk(d.get("categories", []))
    return out

def load_prod(skin):
    p = subprocess.run(["git","show",f"origin/main:{fname(skin)}"], cwd=WORKTREE,
                       capture_output=True, text=True)
    return json.loads(p.stdout)

def load_frozen(skin):
    with open(os.path.join(FROZEN, FROZEN_FNAME.get(skin, fname(skin)))) as f: return json.load(f)

def sample_ratings(s):
    # ratings live at sample.payload.ratings in every skin file
    p = s.get("payload")
    if isinstance(p, dict) and isinstance(p.get("ratings"), dict):
        return p["ratings"]
    if isinstance(s.get("ratings"), dict):
        return s["ratings"]
    return {}

def intensity_flags(d):
    """Contract check on advocacy AND receptivity flanks.
    Returns (flags, missing, line_conv, single_conv) where flags =
    {(sample, topic, flank)} with stored intensity != signed largest-|value|
    pole (ties broken by the topic's DECLARED pole order).
    Exempt (counted separately, not flags):
      - line-widget convention: flank keys exactly {intensity, line}
      - single-pole topics whose flank carries no intensity key, unless the
        sibling flank on the same rating DOES carry one (asymmetric = flag).
    """
    topics = {t["id"]: t for t in all_topics(d) if "id" in t}
    flags = set(); missing = set(); line_conv = set(); single_conv = set()
    for sid, s in (d.get("samples") or {}).items():
        for tid, r in sample_ratings(s).items():
            t = topics.get(tid)
            if t is None or not isinstance(r, dict): continue
            poles = [p.get("key") for p in (t.get("poles") or []) if isinstance(p, dict)]
            for flank in ("advocacy", "receptivity"):
                f = r.get(flank)
                if not isinstance(f, dict): continue
                if set(f.keys()) == {"intensity", "line"}:
                    line_conv.add((sid, tid, flank)); continue
                if "intensity" not in f:
                    sib = r.get("receptivity" if flank == "advocacy" else "advocacy")
                    if len(poles) <= 1 and not (isinstance(sib, dict) and "intensity" in sib):
                        single_conv.add((sid, tid, flank)); continue
                    missing.add((sid, tid, flank)); continue
                # signed largest-|value| pole, ties by declared pole order
                best = None; best_abs = -1
                for pk in poles:
                    v = f.get(pk)
                    if isinstance(v, (int, float)) and abs(v) > best_abs:
                        best_abs = abs(v); best = v
                if best is not None and f["intensity"] != best:
                    flags.add((sid, tid, flank))
    return flags, missing, line_conv, single_conv

def check_file(skin, d, label):
    topics = all_topics(d)
    tno_layer = [t.get("id") for t in topics if "layer" not in t]
    layers = {}
    for t in topics: layers[t.get("layer")] = layers.get(t.get("layer"), 0) + 1
    tids = [t["id"] for t in topics if "id" in t]
    dup_t = sorted({x for x in tids if tids.count(x) > 1})
    samples = d.get("samples") or {}
    sids = list(samples.keys())
    dup_s = sorted({x for x in sids if sids.count(x) > 1})
    cids = all_cat_ids(d)
    dup_c = sorted({x for x in cids if cids.count(x) > 1})
    count_bad = [(sid, s.get("count"), len(sample_ratings(s)))
                 for sid, s in samples.items()
                 if s.get("count") != len(sample_ratings(s))]
    no_emblem = [sid for sid, s in samples.items() if "emblem" not in s]
    emb_missing = []
    for sid, s in samples.items():
        em = s.get("emblem")
        if em:
            p = os.path.join(WORKTREE, "images", "emblems", os.path.basename(em))
            if not os.path.exists(p): emb_missing.append(sid)
    tset = set(tids)
    dangling = set()
    for sid, s in samples.items():
        for tid in sample_ratings(s):
            if tid not in tset: dangling.add((sid, tid))
    kinds = {}
    for s in samples.values(): kinds[s.get("kind")] = kinds.get(s.get("kind"), 0) + 1
    poles = sum(len(t.get("poles") or []) for t in topics)
    return dict(label=label, topics=len(topics), poles=poles,
                arch=kinds.get("archetype", 0), samp=kinds.get("sample", 0),
                layers=layers, no_layer=len(tno_layer),
                dup_t=dup_t, dup_s=dup_s, dup_c=dup_c,
                count_bad=count_bad, no_emblem=no_emblem,
                emb_missing=emb_missing, dangling=sorted(dangling))

rows = []
grand = {"prod_t":0,"prod_p":0,"prod_a":0,"mrg_t":0,"mrg_p":0,"mrg_a":0}
for skin in SKINS:
    prod = load_prod(skin)
    try:
        frozen = load_frozen(skin)
    except FileNotFoundError:
        frozen = None
    with open(os.path.join(WORKTREE, fname(skin))) as f:
        merged = json.load(f)
    pc = check_file(skin, prod, "prod")
    mc = check_file(skin, merged, "merged")
    pf, pmiss, pline, psingle = intensity_flags(prod)
    mf, mmiss, mline, msingle = intensity_flags(merged)
    ff, fmiss, fline, fsingle = intensity_flags(frozen) if frozen else (set(), set(), set(), set())
    new_flags = mf - pf - ff
    new_miss = mmiss - pmiss - fmiss
    grand["prod_t"] += pc["topics"]; grand["prod_p"] += pc["poles"]; grand["prod_a"] += pc["arch"]+pc["samp"]
    grand["mrg_t"] += mc["topics"]; grand["mrg_p"] += mc["poles"]; grand["mrg_a"] += mc["arch"]+mc["samp"]
    rows.append((skin, pc, mc, len(pf), len(ff), len(mf), len(new_flags),
                 len(pmiss), len(fmiss), len(mmiss), len(new_miss),
                 len(mline), len(msingle)))
    print(f"{skin:<11} prod {pc['topics']:>4}t/{pc['poles']:>4}p/{pc['arch']+pc['samp']:>3}s"
          f"  merged {mc['topics']:>4}t/{mc['poles']:>4}p/{mc['arch']+mc['samp']:>3}s"
          f"  stance={mc['layers'].get('stance',0):>3} inv={mc['layers'].get('inventory',0):>3}"
          f" nolayer={mc['no_layer']} dupT={len(mc['dup_t'])} dupS={len(mc['dup_s'])} dupC={len(mc['dup_c'])}"
          f" cntBad={len(mc['count_bad'])} noEmb={len(mc['no_emblem'])} embMiss={len(mc['emb_missing'])}"
          f" dangling={len(mc['dangling'])}")
    print(f"            intensity flags: prod={len(pf)} frozen={len(ff)} merged={len(mf)}"
          f" NEW={len(new_flags)} | missing-intensity: prod={len(pmiss)} frozen={len(fmiss)}"
          f" merged={len(mmiss)} NEW={len(new_miss)}"
          f" | line-convention={len(mline)} single-pole-convention={len(msingle)}")
    if mf:
        print(f"            merged intensity flags: {sorted(mf)[:12]}")
    if mmiss:
        print(f"            merged missing-intensity: {sorted(mmiss)[:12]}")
    if mc["dangling"]:
        print(f"            dangling refs: {mc['dangling'][:10]}")
    if mc["count_bad"]:
        print(f"            count mismatches: {mc['count_bad'][:10]}")
    if mc["dup_t"] or mc["dup_s"] or mc["dup_c"]:
        print(f"            dups: topics={mc['dup_t']} samples={mc['dup_s']} cats={mc['dup_c']}")

print()
print(f"GRAND prod: {grand['prod_t']} topics / {grand['prod_p']} poles / {grand['prod_a']} samples")
print(f"GRAND merged: {grand['mrg_t']} topics / {grand['mrg_p']} poles / {grand['mrg_a']} samples")
print()
# Fail summary
fails = []
for skin, pc, mc, npf, nff, nmf, nnew, npmiss, nfmiss, nmmiss, nnewmiss, *_ in rows:
    if mc["no_layer"]: fails.append(f"{skin}: {mc['no_layer']} topics without layer")
    if mc["dup_t"]: fails.append(f"{skin}: duplicate topic IDs {mc['dup_t']}")
    if mc["dup_s"]: fails.append(f"{skin}: duplicate sample IDs {mc['dup_s']}")
    if mc["dup_c"]: fails.append(f"{skin}: duplicate category IDs {mc['dup_c']}")
    if mc["count_bad"]: fails.append(f"{skin}: count!=len(ratings) {mc['count_bad'][:5]}")
    if mc["no_emblem"]: fails.append(f"{skin}: samples without emblem field {mc['no_emblem'][:5]}")
    if nnew: fails.append(f"{skin}: {nnew} NEW intensity-sign violations introduced by merge")
    if nnewmiss: fails.append(f"{skin}: {nnewmiss} NEW missing-advocacy.intensity introduced by merge")
    if mc["dangling"]: fails.append(f"{skin}: dangling rating refs {mc['dangling'][:5]} (pre-existing prod defect if in prod too)")
print("HARD FAILS:" if fails else "HARD FAILS: none")
for f in fails: print("  -", f)
print()
print("EMBLEM-FILE GAPS (field present, file absent) per skin:")
tot = 0
for skin, pc, mc, *_ in rows:
    tot += len(mc["emb_missing"])
    print(f"  {skin:<11} {len(mc['emb_missing'])}")
print(f"  TOTAL {tot}")
json.dump([{ "skin": r[0],
             "prod": {"topics": r[1]["topics"], "poles": r[1]["poles"],
                      "arch": r[1]["arch"], "samp": r[1]["samp"]},
             "merged": {"topics": r[2]["topics"], "poles": r[2]["poles"],
                        "arch": r[2]["arch"], "samp": r[2]["samp"],
                        "layers": r[2]["layers"]},
             "intensity": {"prod": r[3], "frozen": r[4], "merged": r[5], "new": r[6]},
             "missing_intensity": {"prod": r[7], "frozen": r[8], "merged": r[9], "new": r[10]},
             "line_convention_merged": r[11], "single_pole_convention_merged": r[12],
             "emb_missing": len(r[2]["emb_missing"]),
             "dangling": r[2]["dangling"],
             "count_bad": r[2]["count_bad"],
             } for r in rows],
          open(os.path.expanduser("~/workspace/scratch/nole-run01-merge-work/final-validation.json"), "w"),
          indent=1)
print()
print("Machine-readable results: ~/workspace/scratch/nole-run01-merge-work/final-validation.json")
