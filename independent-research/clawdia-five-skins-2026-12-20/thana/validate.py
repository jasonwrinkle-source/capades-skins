#!/usr/bin/env python3
"""Author self-check (not independent review). Exit mismatches count.

Includes: key-collision check vs the Theori keys named in the
Chatterine-Research review (all former-prefix keys 0001-0048 except
0021 and 0032), cross-check of every reason/sample/research pointer,
and independent recomputation of each profile's openness (single
whole-percent value consistent with every signed entry, round-half-even).
Integration remains blocked until a live-registry check confirms the
xmo prefix is unused; this script cannot perform that check.
"""
import json, os, sys, re, csv, hashlib
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
skin = json.load(open(os.path.join(HERE, "thanacapades.json")))
errs = []
def rhe(fr):
    n = fr.numerator // fr.denominator; rem = fr - n
    if rem > Fraction(1, 2): return n + 1
    if rem < Fraction(1, 2): return n
    return n if n % 2 == 0 else n + 1
if set(skin) != {"name", "skin", "domain", "meter", "about", "categories", "samples", "scribe", "sceneSetter"}:
    errs.append("top keys")
topics = [t for c in skin["categories"] for s in c["subcategories"] for t in s["topics"]]
ids = [t["id"] for t in topics]
if len(ids) != len(set(ids)): errs.append("dup ids")
# --- key collision vs Theori keys named in review ---
theori = {f"xth{i:04d}" for i in range(1, 49)} - {"xth0021", "xth0032"}
if len(theori) != 46: errs.append("theori set size")
techno = {f"xtn{i:04d}" for i in range(1, 41)}
if set(ids) != {f"xmo{i:04d}" for i in range(1, 50)}:
    errs.append("expected the 49 assigned Thana IDs")
collide = set(ids) & (theori | techno)
if collide: errs.append(f"key collision with Theori or Techno: {sorted(collide)}")
for t in topics:
    if not re.fullmatch(r"xmo\d{4}", t["id"]): errs.append(f"prefix {t['id']}")
    w = {1: "monopole-slider", 2: None, 3: "triangle", 6: "hexad-radar"}[len(t["poles"])]
    if w and t["widget"] != w: errs.append(f"widget {t['id']}")
    if len(t["poles"]) == 2 and t["widget"] not in ("trilinear-line", "linear-sliders"):
        errs.append(f"widget2 {t['id']}")
    if set(t["research"]) != {p["key"] for p in t["poles"]}: errs.append(f"research poles {t['id']}")
    for p in t["poles"]:
        r = t["research"][p["key"]]
        items = [x["text"] for x in r["reasonList"]]
        if "; ".join(items) + "." != r["reasons"]: errs.append(f"reasons agree {t['id']} {p['key']}")
        if len(items) < 2: errs.append(f"floor {t['id']}")
        if r["statistic"] != "No reliable statistic found.":
            errs.append(f"populated statistic slot (withheld pending verification) {t['id']} {p['key']}")
        for j, x in enumerate(r["reasonList"]):
            if x["id"] != f"R:{t['id']}:{p['key']}#{j+1}": errs.append(f"reason id {x['id']}")
            if x["source"] != "hypothesis": errs.append(f"reason source label {x['id']}={x['source']}")
# belief / hope separation
by = {t["id"]: t for t in topics}
if by["xmo0042"]["name"] != "Afterlife Belief": errs.append("xmo0042 not belief")
if by["xmo0049"]["name"] != "Afterlife Hope": errs.append("xmo0049 not hope")
if "hope-without-belief" not in {p["key"] for p in by["xmo0049"]["poles"]}: errs.append("hope-without-belief missing")
# --- evidence ledger joins exactly to JSON reasons ---
rows = list(csv.DictReader(open(os.path.join(HERE, "evidence.tsv")), delimiter="\t"))
json_reasons = {(t["id"], p["key"], x["id"]) for t in topics for p in t["poles"] for x in t["research"][p["key"]]["reasonList"]}
led_reasons = {(r["topic_id"], r["pole_key"], r["reason_id"]) for r in rows}
if json_reasons != led_reasons: errs.append(f"evidence join mismatch json-only={sorted(json_reasons-led_reasons)[:3]} ledger-only={sorted(led_reasons-json_reasons)[:3]}")
if any(r["status"] != "design-hypothesis" for r in rows): errs.append("evidence status vocab")
if any(not r["source_locator"] or not r["thematic_basis"] for r in rows): errs.append("evidence locator/basis blank")
# --- research pointers: every reason text + topic section present, no old labels/keys ---
md = open(os.path.join(HERE, "thana-research.md")).read()
for t in topics:
    if t["source"].split()[-1] not in md: errs.append(f"research pointer {t['id']} {t['source']}")
    for p in t["poles"]:
        for x in t["research"][p["key"]]["reasonList"]:
            if x["text"] not in md: errs.append(f"reason absent from research {x['id']}")
for name in ["thanacapades.json", "evidence.tsv", "thana-research.md", "thana-proposal.md", "searches.json", "SAFETY-TESTS.md", "REVISION-NOTES.md"]:
    txt = open(os.path.join(HERE, name)).read()
    if re.search(r"(?:xth|xtn)\d{4}", txt): errs.append(f"former colliding key remains in {name}")
    if "holder/inference" in txt: errs.append(f"ambiguous label in {name}")
# --- samples: counts, emblems distinct, openness recomputation ---
arch = [s for s in skin["samples"].values() if s["kind"] == "archetype"]
samp = [s for s in skin["samples"].values() if s["kind"] == "sample"]
if len(arch) != 8: errs.append("archetypes!=8")
if len(samp) != 4: errs.append("samples!=4")
emblems = []
neg = tot = 0
openness = {}
for aid, s in skin["samples"].items():
    if s["count"] != len(topics) or len(s["payload"]["ratings"]) != len(topics): errs.append(f"count {aid}")
    if set(s["payload"]["ratings"]) != set(ids): errs.append(f"rating keys {aid}")
    ep = os.path.join(HERE, s["emblem"])
    if not os.path.exists(ep): errs.append(f"emblem {aid}")
    else: emblems.append(hashlib.md5(open(ep, "rb").read()).hexdigest())
    cands = set(range(0, 101))
    for t in topics:
        r = s["payload"]["ratings"][t["id"]]; adv = r["advocacy"]; rec = r["receptivity"]
        poles = [p["key"] for p in t["poles"]]
        if set(adv) != set(poles) | {"intensity"}: errs.append(f"adv keys {aid} {t['id']}")
        if adv["intensity"] != max((adv[p] for p in poles), key=abs): errs.append(f"adv intensity {aid} {t['id']}")
        if rec["intensity"] != max((rec[p] for p in poles), key=abs): errs.append(f"rec intensity {aid} {t['id']}")
        for p in poles:
            tot += 1; neg += adv[p] < 0
            cands = {o for o in cands if rhe(Fraction(o * adv[p], 100)) == rec[p]}
    if len(cands) != 1: errs.append(f"openness recompute {aid}: {sorted(cands)}")
    else: openness[aid] = cands.pop()
if len(emblems) != len(set(emblems)): errs.append("duplicate emblem contents")
# weak-pole screen: every pole advocated > +29 somewhere in cast
weak = []
for t in topics:
    for p in t["poles"]:
        mx = max(s["payload"]["ratings"][t["id"]]["advocacy"][p["key"]] for s in skin["samples"].values())
        if mx <= 29: weak.append(f"{t['id']}/{p['key']} max={mx}")
if weak: errs.append(f"weakly represented poles: {weak}")
# named sample assertions (review additions)
def adv(aid, tid, pk): return skin["samples"][aid]["payload"]["ratings"][tid]["advocacy"][pk]
checks = [
    (adv("thana-digital-refuser", "xmo0038", "delete-digital") >= 80, "digital refuser"),
    (adv("thana-uncertain-hoper", "xmo0049", "hope-without-belief") >= 80 and adv("thana-uncertain-hoper", "xmo0042", "unknowable") >= 70, "uncertain hoper"),
    (adv("thana-quiet-mourner", "xmo0009", "private-grief") >= 85 and adv("thana-quiet-mourner", "xmo0044", "collective-mourning") <= -70, "quiet mourner"),
    (adv("thana-comfort-and-time", "xmo0019", "comfort-first") >= 65 and adv("thana-comfort-and-time", "xmo0025", "hope-for-time") >= 70, "comfort-and-time"),
]
for ok, nm in checks:
    if not ok: errs.append(f"sample assertion {nm}")
# --- safety on each surface individually ---
need = ["host safety handler", "never permission", "stop or skip", "adult", "fictional",
        "no topic rating a desire to die", "current instruction overrides",
        "risk flags never gate the opt-out", "do not begin",
        "never elicit personal disclosures", "design hypotheses",
        "never infer belief from hope"]
surfaces = {"about": skin["about"], "scribe": json.dumps(skin["scribe"]), "sceneSetter": json.dumps(skin["sceneSetter"])}
for nm, txt in surfaces.items():
    for n in need:
        if n not in txt.lower(): errs.append(f"safety missing [{nm}] {n}")
print(f"topics={len(topics)} poles={sum(len(t['poles']) for t in topics)} "
      f"reasons={sum(len(r['reasonList']) for t in topics for r in t['research'].values())} "
      f"archetypes={len(arch)} samples={len(samp)} risk_flagged={sum(1 for t in topics if t['risk'])} "
      f"negative_placements={neg}/{tot} ({neg/tot:.1%})")
print("openness recomputed:", openness)
print("key collision vs Theori and Techno:", "CLEAN" if not collide else sorted(collide),
      "| integration blocked pending live-registry confirmation that xmo is unused")
print("mismatches:", len(errs)); [print(" -", e) for e in errs]
sys.exit(1 if errs else 0)
