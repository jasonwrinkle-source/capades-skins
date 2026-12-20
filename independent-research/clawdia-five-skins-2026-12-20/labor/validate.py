#!/usr/bin/env python3
"""Author self-check (not independent review): recompute arithmetic from laborcapades.json.

Revision checks (2026-12-20 review): one openness per profile-topic regenerates both
signed channels (openness.tsv is the signed-input record); hypothesis reasons are
labelled in reasonList and agree with evidence.tsv; all statistic slots quarantined
to the no-statistic line; move conditions are pole-specific; emblems distinct.
"""
import json, csv, os, sys, hashlib
from fractions import Fraction
B = os.path.dirname(os.path.abspath(__file__))
skin = json.load(open(f"{B}/laborcapades.json"))
errs = []
assert set(skin) == {"name","skin","domain","meter","about","categories","samples","scribe","sceneSetter"}, set(skin)
topics = [t for c in skin["categories"] for s in c["subcategories"] for t in s["topics"]]
poles = reasons = hyp_poles = 0
ids = set(); moves = []
for t in topics:
    if t["id"] in ids: errs.append(f"dup id {t['id']}")
    ids.add(t["id"])
    if not t["id"].startswith("xla"): errs.append(f"prefix {t['id']}")
    want = "triangle" if len(t["poles"]) == 3 else "linear-sliders" if len(t["poles"]) == 2 else None
    if t["widget"] != want: errs.append(f"widget {t['id']} {t['widget']}!={want}")
    if set(t["research"]) != {p["key"] for p in t["poles"]}: errs.append(f"research keys {t['id']}")
    for p in t["poles"]:
        poles += 1; r = t["research"][p["key"]]; reasons += len(r["reasonList"])
        if len(r["reasonList"]) < 2: errs.append(f"floor {t['id']}/{p['key']}")
        if r["reasons"] != "; ".join(x["text"] for x in r["reasonList"]) + ".": errs.append(f"reasons mismatch {t['id']}/{p['key']}")
        if r["statistic"] != "No reliable statistic found.": errs.append(f"statistic not quarantined {t['id']}/{p['key']}: {r['statistic'][:60]}")
        if "A concrete case" in r["move"]: errs.append(f"templated move {t['id']}/{p['key']}")
        moves.append(r["move"])
        srcs = {x["source"] for x in r["reasonList"]}
        if srcs == {"design-hypothesis"}: hyp_poles += 1
        elif srcs != {"holder-voice-source"}: errs.append(f"reason source labels {t['id']}/{p['key']}: {srcs}")
        for n, x in enumerate(r["reasonList"], 1):
            if x["id"] != f"R:{t['id']}:{p['key']}#{n}": errs.append(f"reason id {x['id']}")
if len(set(moves)) != len(moves): errs.append(f"move conditions not unique: {len(moves)-len(set(moves))} duplicates")
# openness: one per profile-topic, regenerates receptivity exactly (half-even)
openness = {(r["profile_id"], r["topic_id"]): int(r["openness"])
            for r in csv.DictReader(open(f"{B}/openness.tsv"), delimiter="\t")}
arch = [s for s in skin["samples"].values() if s["kind"] == "archetype"]
samp = [s for s in skin["samples"].values() if s["kind"] == "sample"]
neg = tot = placements = rows = pairs = 0
emblem_hashes = {}
for pid, s in skin["samples"].items():
    ratings = s["payload"]["ratings"]
    if s["count"] != len(ratings) or len(ratings) != len(topics): errs.append(f"count {pid}")
    ep = os.path.join(B, s["emblem"])
    if not os.path.exists(ep): errs.append(f"emblem missing {pid}")
    else: emblem_hashes[pid] = hashlib.md5(open(ep, "rb").read()).hexdigest()
    for t in topics:
        r = ratings[t["id"]]; keys = [p["key"] for p in t["poles"]]; rows += 1
        o = openness.get((pid, t["id"]))
        if o is None: errs.append(f"openness missing {pid}/{t['id']}"); continue
        for shape in ("advocacy", "receptivity"):
            if set(r[shape]) != set(keys) | {"intensity"}: errs.append(f"shape {pid}/{t['id']}/{shape}")
            vals = [r[shape][k] for k in keys]
            if r[shape]["intensity"] != max(vals, key=abs): errs.append(f"intensity {pid}/{t['id']}/{shape}")
            if any(not -100 <= v <= 100 for v in vals): errs.append(f"range {pid}/{t['id']}")
        for k in keys:
            pairs += 1
            want = round(Fraction(o * r["advocacy"][k], 100))
            if r["receptivity"][k] != want:
                errs.append(f"openness recompute {pid}/{t['id']}/{k}: rec={r['receptivity'][k]} want={want} (o={o}, adv={r['advocacy'][k]})")
        placements += len(keys)
        if s["kind"] == "archetype":
            tot += len(keys); neg += sum(1 for k in keys if r["advocacy"][k] < 0)
if len(set(emblem_hashes.values())) != len(emblem_hashes): errs.append("emblems not distinct by content")
if len(openness) != rows: errs.append(f"openness rows {len(openness)}!={rows}")
ev = list(csv.DictReader(open(f"{B}/evidence.tsv"), delimiter="\t"))
if len(ev) != reasons: errs.append(f"evidence rows {len(ev)}!={reasons}")
evmap = {r["reason_id"]: r["evidence_type"] for r in ev}
for t in topics:
    for p in t["poles"]:
        for x in t["research"][p["key"]]["reasonList"]:
            if evmap.get(x["id"]) != x["source"]:
                errs.append(f"evidence/label mismatch {x['id']}: {evmap.get(x['id'])} vs {x['source']}")
# poles with no negative advocacy across all 12 profiles (coverage report, not error)
no_neg = []
for t in topics:
    for p in t["poles"]:
        if all(s["payload"]["ratings"][t["id"]]["advocacy"][p["key"]] >= 0 for s in skin["samples"].values()):
            no_neg.append(f"{t['id']}/{p['key']}")
print(f"topics={len(topics)} poles={poles} reasons={reasons} archetypes={len(arch)} samples={len(samp)} placements={placements}")
print(f"profile-topic rows={rows} signed pairs recomputed={pairs} openness inputs={len(openness)}")
print(f"archetype negative placements={neg}/{tot} ({neg/tot:.1%})")
print(f"monopoles={sum(1 for t in topics if len(t['poles'])==1)} two-pole={sum(1 for t in topics if len(t['poles'])==2)} three-pole={sum(1 for t in topics if len(t['poles'])==3)}")
print(f"design-hypothesis poles={hyp_poles}/{poles} ({hyp_poles*3} of {reasons} reasons)")
print(f"poles with no negative advocacy in any profile={len(no_neg)}: {', '.join(no_neg)}")
print("MISMATCHES:", len(errs))
for e in errs[:40]: print(" -", e)
sys.exit(1 if errs else 0)
