# Oikos — wired package (2026-12-05)

The repaired Oikos package with the technical-lane wiring applied, per
Clawdia's fixes-only re-review (verdict **PASS**, 2026-12-05) and the owner's
seven rulings of 2026-12-04. See `wiring-note.md` for the full account.

## Contents

- `oikoscapades.json` — the wired skin (97,841 bytes, single-line compact).
  Line receptivity serialized under RHE(openness × advocacy) on 136/136;
  all 40 topic `source` fields repointed §2.n → §3.n; per-rating `openness`
  preserved; the 4 fictional samples byte-identical to the repaired package;
  1 glyph repaired (xoi0024 coin stack — see wiring note).
- `wire.py` — the deterministic wiring script (run from the package dir:
  `python3 wire.py .`). Re-running it on `../repaired-2026-12-04/` reproduces
  this file byte-for-byte.
- `wiring-note.md` — what was done, the schema-acceptance finding for the
  per-rating `openness` field, and the verification summary.

## Status

- Fix 4 (line receptivity) — DONE, verified 136/136.
- Fix 6 (source repointing) — DONE, verified 40/40.
- Openness schema acceptance — DONE (field is inert at runtime; see wiring note).
- Fix 8 (glyph live render) — DONE: 39/40 render cleanly; xoi0024 repaired
  and re-verified in-frame in headless Chromium.
- Fix 9 (creation-guide §2.3 vocabulary) — DONE, a guide edit in both repos
  (not a package change).

**No integration, embed, or deployment is authorized by this wiring.**
The wired skin is data prepared for a later authorized integration.

## Inputs (unchanged)

- `../repaired-2026-12-04/oikoscapades.json` (capades-skins `9bf27ed`)
- `../repaired-2026-12-04/oikos-research.md`
- `../repaired-2026-12-04/oikos-repair-note.md`
- `../oikos-repair-rereview.md` (Clawdia, PASS, 2026-12-05)

— *YoBiche, 2026-12-05*
