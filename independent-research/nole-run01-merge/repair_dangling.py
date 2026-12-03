#!/usr/bin/env python3
"""Repair merge-introduced dangling rating refs (coordinator repair, 2026-12-02).

Problem (found by the coordinator's final validation pass): Group D skipped 20
frozen topics as duplicates of retained production topics, but carried the
frozen samples' ratings on those topics over verbatim. The ratings now point
at topic IDs that do not exist in the merged files (467 dangling ratings
across 8 skins). The frozen pole sets do NOT map onto the production
duplicates (different keys, different pole counts, different framings), so
remapping the ratings would invent ratings by inference, which the brief
forbids. Repair: strip the orphaned ratings and decrement each affected
sample's count by the number stripped. The data is not lost: it still exists
on the run01 branch (frozen JSONs); a remap decision can be revisited per
pair by the owner later.

Dance xda0034 (4 ratings) is NOT touched: a pre-existing production defect
(topic exists in no source); owner question Q-D3 is open on it.

Safety: the script refuses to run unless (a) every listed topic is absent
from the merged file's topic set, (b) present in the frozen file, (c) every
affected sample's count == len(ratings) before the repair, and (d) the file
can be re-dumped byte-identically (no-op round trip) before modification,
so file formatting is preserved.
"""
import json, os, sys

WORKTREE = os.path.expanduser("~/workspace/scratch/nole-run01-merge")
FROZEN = os.path.expanduser("~/workspace/scratch/nole-run01-merge-inputs/frozen")

# frozen topic id -> production duplicate it was skipped for (from group-d-summary)
SKIPPED = {
    "bio":      {"bio0001": "xbi0008", "bio0005": "xbi0009", "bio0019": "xbi0002", "bio0024": "xbi0032"},
    "dharma":   {"dha0008": "xdh0030"},
    "fast":     {"fas0027": "xfa0030", "fas0029": "xfa0018"},
    "lingua":   {"lingua0005": "xli0033", "lingua0020": "xli0004", "lingua0023": "xli0014",
                 "lingua0039": "xli0005", "lingua0041": "xli0003"},
    "philos":   {"phi0042": "xph0028"},
    "polis":    {"pol0021": "xpo0073", "pol0026": "xpo0100", "pol0027": "xpo0013",
                 "pol0033": "xpo0049", "pol0039": "xpo0085"},
    "tech":     {"tec0040": "xte0027"},
    "voca":     {"voc0020": "xvo0025"},
}
FNAME = {"voca": "vocapades.json"}
FROZEN_FNAME = {"voca": "vocacapades.json"}
def fname(s): return FNAME.get(s, s + "capades.json")
def ffname(s): return FROZEN_FNAME.get(s, s + "capades.json")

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

def dump_style(path, obj):
    """Return (kwargs, suffix) that reproduce the file's bytes exactly, or (None, None)."""
    raw = open(path, "rb").read()
    if b"\n" not in raw.strip():
        for ea in (False, True):
            for sep in ((",", ":"), (",", ": "), None):
                kw = {"ensure_ascii": ea}
                if sep: kw["separators"] = sep
                if json.dumps(obj, **kw).encode() == raw:
                    return kw, ""
        return None, None
    for ind in (1, 2, 4):
        for ea in (False, True):
            for suffix in ("\n", ""):
                if (json.dumps(obj, ensure_ascii=ea, indent=ind) + suffix).encode() == raw:
                    return {"ensure_ascii": ea, "indent": ind}, suffix
    return None, None

log = []
for skin, skipped in SKIPPED.items():
    path = os.path.join(WORKTREE, fname(skin))
    frozen = json.load(open(os.path.join(FROZEN, ffname(skin))))
    merged = json.load(open(path))
    style, suffix = dump_style(path, merged)
    assert style is not None, f"{skin}: cannot reproduce file format; aborting"
    mtopics = {t["id"] for t in all_topics(merged) if "id" in t}
    ftopics = {t["id"] for t in all_topics(frozen) if "id" in t}
    for tid, prod_dup in skipped.items():
        assert tid not in mtopics, f"{skin} {tid} unexpectedly present in merged file"
        assert tid in ftopics, f"{skin} {tid} not in frozen file"
        assert prod_dup in mtopics, f"{skin} production duplicate {prod_dup} missing from merged file"
    # pre-check counts
    for sid, s in (merged.get("samples") or {}).items():
        r = s.get("payload", {}).get("ratings", {})
        assert s.get("count") == len(r), f"{skin} {sid}: count {s.get('count')} != {len(r)} before repair"
    stripped = 0
    for sid, s in (merged.get("samples") or {}).items():
        r = s.get("payload", {}).get("ratings", {})
        hit = [tid for tid in skipped if tid in r]
        if not hit:
            continue
        old_count = s["count"]
        for tid in hit:
            del r[tid]
            stripped += 1
            log.append({"skin": skin, "sample": sid, "stripped_topic": tid,
                        "production_duplicate_kept": skipped[tid]})
        s["count"] = old_count - len(hit)
        assert s["count"] == len(r), f"{skin} {sid}: count mismatch after repair"
    # post-check: no dangling refs to the skipped ids remain
    for sid, s in (merged.get("samples") or {}).items():
        r = s.get("payload", {}).get("ratings", {})
        assert not (set(r) & set(skipped)), f"{skin} {sid}: skipped topic still rated"
    with open(path, "w") as f:
        f.write(json.dumps(merged, **style) + suffix)
    print(f"{skin}: stripped {stripped} orphaned ratings "
          f"({len(skipped)} skipped topics); file rewritten in original format")
    # verify the rewrite parses
    json.load(open(path))

json.dump(log, open(os.path.expanduser(
    "~/workspace/scratch/nole-run01-merge-work/dangling-repair-log.json"), "w"), indent=1)
print(f"\nTotal stripped: {len(log)} ratings. Log: "
      "~/workspace/scratch/nole-run01-merge-work/dangling-repair-log.json")
from collections import Counter
print(Counter(e["skin"] for e in log))
