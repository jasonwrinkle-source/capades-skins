#!/usr/bin/env python3
"""Oikos wiring — line-receptivity serialization + source repointing (fix 4 + fix 6).

Reads the repaired package's oikoscapades.json and writes the wired version:
  1. Fix 4 (owner ruling 1): for each of the 17 trilinear-line topics, for each of
     the 8 archetype samples, serialize line receptivity under the production
     convention RHE(openness x advocacy), exact Fraction arithmetic, round-half-even,
     on BOTH components (lean/line and intensity), per the repair note's instruction.
     The 4 fictional samples are untouched (out of scope, per the repair prompt).
  2. Fix 6: repoint every topic's `source` from "oikos-research.md §2.n" to
     "oikos-research.md §3.n", where the backing lives. Verified 1:1: §3.n's header
     name equals topic n's name for all 40 topics.
  3. The per-rating `openness` field is preserved as-is (it is the data the
     receptivity was derived from). Schema acceptance (see wiring note): the app
     reads advocacy/receptivity and ignores `openness` at runtime; no code path
     breaks on it, and the placement-shaped import branch never misreads it.

Output preserves the repaired file's format: single-line compact JSON,
separators (',', ':'), literal UTF-8 (ensure_ascii=False), trailing newline.

Usage: python3 wire.py  (run from the Oikos package dir; paths are relative)
Writes: wired-2026-12-05/oikoscapades.json  + prints a verification report.
Exit 1 on any verification failure.
"""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

PKG = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
REPAIRED = PKG / "repaired-2026-12-04" / "oikoscapades.json"
RESEARCH = PKG / "repaired-2026-12-04" / "oikos-research.md"
OUTDIR = PKG / "wired-2026-12-05"
OUT = OUTDIR / "oikoscapades.json"

ARCHETYPE_KINDS = {"archetype"}

# Fix 8 (glyph live render, 2026-12-05): the first live render of the 40 glyph
# paths found 39 clean and 1 broken. xoi0024 Financial margin ("coin stack")
# drew its top coin as a full ellipse with a single arc and a near-zero chord
# (M12 8a8 3 0 1 0 0-.01), which the SVG arc conversion centres at (20,8)
# instead of (12,8) — the top coin spans x 12-28, shifted 8 right of the
# stack body and clipped by the 24x24 viewBox (browser getBBox x=4 w=24).
# The fix draws the top ellipse as two half-arcs centred at (12,8).
# Verified in headless Chromium: fixed bbox x=4 y=5 w=16 h=14 (in-frame),
# and it reads as a centred coin stack. No other glyph needed a change.
GLYPH_FIXES = {
    "xoi0024": (
        "M12 8a8 3 0 1 0 0-.01M4 8v8a8 3 0 0 0 16 0V8M4 12a8 3 0 0 0 16 0",
        "M4 8a8 3 0 0 1 16 0a8 3 0 0 1-16 0M4 8v8a8 3 0 0 0 16 0V8M4 12a8 3 0 0 0 16 0",
    ),
}


def rhe(frac):
    """Round-half-even of an exact Fraction -> int. Python's round() on a
    Fraction is banker's rounding; assert it on known half cases."""
    return round(frac)


def main():
    # Sanity: round() on Fraction is round-half-even.
    assert round(Fraction(5, 2)) == 2 and round(Fraction(7, 2)) == 4
    assert round(Fraction(-5, 2)) == -2 and round(Fraction(-7, 2)) == -4

    raw = REPAIRED.read_bytes()
    data = json.loads(raw.decode("utf-8"), parse_float=Fraction, parse_int=int)

    topics = []
    for cat in data["categories"]:
        for t in cat["topics"]:
            topics.append(t)
    assert len(topics) == 40, len(topics)
    line_topics = [t for t in topics if t.get("widget") == "trilinear-line"]
    pole_topics = [t for t in topics if t.get("widget") == "linear-sliders"]
    assert len(line_topics) == 17 and len(pole_topics) == 23

    # --- Fix 6 pre-check: §3.n header name == topic n name; source is §2.n ---
    res = RESEARCH.read_text(encoding="utf-8")
    s3 = {int(n): name.strip() for n, name in re.findall(r"^### §3\.(\d+) (.+)$", res, re.M)}
    assert len(s3) == 40, len(s3)
    for i, t in enumerate(topics):
        n = i + 1
        assert s3[n].lower() == t["name"].strip().lower(), (n, s3[n], t["name"])
        assert t.get("source") == f"oikos-research.md §2.{n}", (t["id"], t.get("source"))

    samples = data["samples"]
    assert len(samples) == 12, len(samples)
    archetypes = [k for k, v in samples.items() if v.get("kind") in ARCHETYPE_KINDS]
    fictional = [k for k, v in samples.items() if v.get("kind") == "sample"]
    assert len(archetypes) == 8 and len(fictional) == 4, (archetypes, fictional)
    fictional_before = {k: json.dumps(samples[k], sort_keys=True, default=str) for k in fictional}

    # --- Fix 4: serialize line receptivity ---
    line_ids = {t["id"] for t in line_topics}
    processed = 0
    differ = 0
    changes = []  # (sample, topic, field, old, new)
    for skey in archetypes:
        ratings = samples[skey]["payload"]["ratings"]
        assert len(ratings) == 40
        for tid in line_ids:
            r = ratings[tid]
            adv, rec, op = r["advocacy"], r["receptivity"], r["openness"]
            assert isinstance(op, Fraction) and 0 <= op <= 1, (skey, tid, op)
            t_line = rhe(op * Fraction(adv["line"]))
            t_int = rhe(op * Fraction(adv["intensity"]))
            assert -100 <= t_line <= 100 and -100 <= t_int <= 100, (skey, tid, t_line, t_int)
            old_line, old_int = rec["line"], rec["intensity"]
            if old_line != t_line or old_int != t_int:
                differ += 1
                if old_line != t_line:
                    changes.append((skey, tid, "line", old_line, t_line))
                if old_int != t_int:
                    changes.append((skey, tid, "intensity", old_int, t_int))
            rec["line"] = t_line
            rec["intensity"] = t_int
            processed += 1
    assert processed == 136, processed
    # Cross-check against the repair note: 135 of the 136 differ in >= one component.
    assert differ == 135, f"differ={differ} (note says 135)"

    # --- Fix 6: repoint sources ---
    for i, t in enumerate(topics):
        t["source"] = f"oikos-research.md §3.{i + 1}"

    # --- Fix 8: repair the broken glyph path(s) ---
    glyph_changes = 0
    for tid, (old_path, new_path) in GLYPH_FIXES.items():
        topic = next(t for t in topics if t["id"] == tid)
        assert topic["glyph"] == old_path, f"glyph {tid} does not match the expected broken path"
        topic["glyph"] = new_path
        glyph_changes += 1
    print(f"glyph paths repaired: {glyph_changes} (expect {len(GLYPH_FIXES)})")
    assert glyph_changes == len(GLYPH_FIXES)

    # --- Verification: pole receptivity still RHE-exact and unchanged ---
    # (recompute from stored openness/advocacy; pole intensity = signed largest-|value|)
    for skey in archetypes:
        ratings = samples[skey]["payload"]["ratings"]
        for t in pole_topics:
            r = ratings[t["id"]]
            adv, rec, op = r["advocacy"], r["receptivity"], r["openness"]
            for pole in t["poles"]:
                k = pole["key"]
                assert rec[k] == rhe(op * Fraction(adv[k])), (skey, t["id"], k)
            poles = [rec[pole["key"]] for pole in t["poles"]]
            # signed largest-|value| pole of the receptivity; ties -> larger value
            best = poles[0]
            for v in poles[1:]:
                if abs(v) > abs(best) or (abs(v) == abs(best) and v > best):
                    best = v
            assert rec["intensity"] == best, (skey, t["id"], rec["intensity"], best)

    # --- Verification: fictional samples untouched ---
    for k in fictional:
        after = json.dumps(samples[k], sort_keys=True, default=str)
        assert after == fictional_before[k], f"fictional sample {k} changed!"

    # --- Verification: openness preserved in the 8 archetypes ---
    # (The 4 fictional samples carry the old form with no per-rating openness;
    # they are out of scope and already verified byte-identical above.)
    for skey in archetypes:
        for tid, r in samples[skey]["payload"]["ratings"].items():
            assert "openness" in r, (skey, tid)
            assert isinstance(r["openness"], Fraction), (skey, tid)

    # --- Write, preserving format ---
    # Fractions must render as plain decimals (0.4, not "2/5"): default=dec
    # converts each Fraction to the float whose shortest repr round-trips.
    # (Fractions were kept only for exact arithmetic; the file stores decimals.)
    OUTDIR.mkdir(parents=True, exist_ok=True)

    def dec(o):
        if isinstance(o, Fraction):
            return float(o)
        raise TypeError(repr(o))

    text = json.dumps(data, separators=(",", ":"), ensure_ascii=False, default=dec)
    OUT.write_text(text + "\n", encoding="utf-8")

    # --- Verification: structural diff vs repaired (only intended changes) ---
    before = json.loads(raw.decode("utf-8"))
    after = json.loads(OUT.read_text(encoding="utf-8"))

    def walk(a, b, path, diffs):
        if type(a) is not type(b) and not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
            diffs.append((path, a, b))
            return
        if isinstance(a, dict):
            assert set(a) == set(b), f"keys differ at {path}: {set(a)^set(b)}"
            for k in a:
                walk(a[k], b[k], f"{path}.{k}", diffs)
        elif isinstance(a, list):
            assert len(a) == len(b), f"len differ at {path}"
            for i, (x, y) in enumerate(zip(a, b)):
                walk(x, y, f"{path}[{i}]", diffs)
        else:
            if a != b:
                diffs.append((path, a, b))
    diffs = []
    walk(before, after, "$", diffs)
    # Classify diffs: allowed = line receptivity line/intensity in archetypes,
    # a topic source string, or a declared glyph repair. Nothing else.
    bad = []
    for path, a, b in diffs:
        m = re.match(r"^\$\.samples\.([^.]+)\.payload\.ratings\.(xoi\d+)\.receptivity\.(line|intensity)$", path)
        s = re.match(r"^\$\.categories\[\d+\]\.topics\[\d+\]\.source$", path)
        g = re.match(r"^\$\.categories\[\d+\]\.topics\[\d+\]\.glyph$", path)
        if m:
            assert m.group(1) in archetypes, path
            assert m.group(2) in line_ids, path
        elif s:
            assert a.startswith("oikos-research.md §2.") and b.startswith("oikos-research.md §3."), path
        elif g:
            assert (a, b) in list(GLYPH_FIXES.values()), path
        else:
            bad.append((path, a, b))
    assert not bad, f"unexpected diffs: {bad[:10]}"
    n_line = sum(1 for p, _, _ in diffs if ".receptivity." in p)
    n_src = sum(1 for p, _, _ in diffs if p.endswith(".source"))
    n_glyph = sum(1 for p, _, _ in diffs if p.endswith(".glyph"))
    print(f"line receptivity fields changed: {n_line} (expect {len(changes)})")
    print(f"source fields changed: {n_src} (expect 40)")
    print(f"glyph paths changed: {n_glyph} (expect {len(GLYPH_FIXES)})")
    assert n_line == len(changes) and n_src == 40 and n_glyph == len(GLYPH_FIXES)
    assert len(diffs) == len(changes) + 40 + len(GLYPH_FIXES)

    # --- Format check: single line, compact, trailing newline, UTF-8 literal ---
    out_raw = OUT.read_bytes()
    assert out_raw.count(b"\n") == 1 and out_raw.endswith(b"\n")
    assert "§".encode() in out_raw and b"\\u00a7" not in out_raw
    print(f"processed line ratings: {processed}")
    print(f"line receptivities differing from stored: {differ} (note says 135)")
    print(f"field-level changes: {len(changes)}")
    print(f"wrote {OUT} ({len(out_raw)} bytes)")
    print("ALL WIRING CHECKS PASSED")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print(f"WIRING FAILED: {e}", file=sys.stderr)
        sys.exit(1)
