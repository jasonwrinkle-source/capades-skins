# Oikos wiring note — 2026-12-05

**What this is:** the wired Oikos skin — the repaired package (`../repaired-2026-12-04/`)
with the technical-lane wiring items applied, per Clawdia's fixes-only re-review
(verdict PASS, 2026-12-05) and the owner's seven rulings of 2026-12-04.
No integration, embed, or deployment is authorized by this wiring; it prepares
the skin so that a later authorized integration has correct data to work with.

**Inputs (unchanged):** `../repaired-2026-12-04/oikoscapades.json` (capades-skins `9bf27ed`),
`../repaired-2026-12-04/oikos-research.md`, `../repaired-2026-12-04/oikos-repair-note.md`.
**Script:** `wire.py` in this directory (run from the package dir:
`python3 wire.py .`). It is deterministic; re-running it on the repaired
package reproduces this file byte-for-byte.

## Fix 4 — line-receptivity serialization (owner ruling 1)

For each of the 17 `trilinear-line` topics, for each of the 8 archetype samples,
the stored receptivity was replaced by the production convention
**RHE(openness × advocacy)**, exact `Fraction` arithmetic, round-half-even,
on **both** components (lean/`line` and `intensity`), per the repair note's
instruction ("At wiring use exact half-even rounding on both lean and intensity").

- 136 line ratings processed (17 topics × 8 archetypes).
- 135 differ from the stored value in at least one component — exactly the
  count the repair note states ("135 differ from the new production target in
  at least one component"), which cross-confirms the convention.
- 266 field-level changes (most differing ratings changed in both components).
- After wiring, line receptivity is RHE-exact on **136/136** (independently
  re-verified with fresh code, not the wiring script's own checks).
- Pole receptivity is untouched (0 pole ratings changed) and remains RHE-exact.
- The 4 fictional samples (Nora, Eli, Maya, Sam) are byte-identical to the
  repaired package — out of scope, per the repair prompt.

## Fix 6 — topic `source` repointing (§2.n → §3.n)

All 40 topics' `source` fields were repointed from `oikos-research.md §2.n`
to `oikos-research.md §3.n`, where the backing lives. Verified 1:1 before
repointing: §3.n's header name equals topic n's name for all 40 topics, and
each topic's prior source was exactly `§2.n`. 40/40 repointed.

## Fix 8 — glyph live render (first live render of the 40 paths)

All 40 glyph paths were rendered in headless Chromium exactly as the app
renders them (24×24 viewBox, `icon-glyph` stroke), and each was validated
with the browser's own `getBBox()`. Full report:
`~/workspace/scratch/oikos-glyph-render/glyph-render-report-2026-12-05.md`.

- **39 of 40 render cleanly** (recognisable shapes matching their labels).
  Three are stylised but acceptable: xoi0005 rooted tree, xoi0010 paw print,
  xoi0014 shared equipment (share-cycle arrows).
- **1 was broken and is repaired here: xoi0024 Financial margin ("coin stack").**
  Its top coin was drawn as a full ellipse with a single arc and a near-zero
  chord (`M12 8a8 3 0 1 0 0-.01`); the SVG arc conversion centres that ellipse
  at (20,8) instead of (12,8), so it spanned x 12–28 — shifted 8 units right
  of the stack body and clipped by the viewBox (browser getBBox x=4 w=24).
  The fix draws the top ellipse as two half-arcs centred at (12,8):
  `M4 8a8 3 0 0 1 16 0a8 3 0 0 1-16 0` (the rest of the path is unchanged).
  Verified in headless Chromium: fixed bbox x=4 y=5 w=16 h=14 (in-frame),
  and it reads as a centred coin stack (side-by-side screenshot:
  `~/workspace/scratch/oikos-glyph-render/xoi0024-fix-test.png`).
  No other glyph needed a change (39/39 others byte-identical).

## Per-rating `openness` — schema acceptance

The new per-rating `openness` field (a 0–1 fraction, e.g. 0.4) is preserved
as-is in every archetype rating. Schema acceptance, verified against the app
on `main` (FlexCapades):

- The app has **no** reference to `openness` anywhere in `app/js/modules/`
  and no strict rating-field validation, so the field cannot break loading.
- `sxNormalizeRating` rebuilds a normalized view from `give`/`receive`/
  `advocacy`/`receptivity` only; it never reads `openness`.
- The import path (`applyProfileRatings`, 06c1) handles placement-shaped
  ratings (`{advocacy, receptivity}`) in its own branch, which reads only
  `rating.advocacy`, `rating.receptivity`, `rating.give`, `rating.receive`
  and returns before the positional/numeric fallbacks. The top-level
  `openness` is therefore never misread as a flank value.
- **Caveat (documented, not a defect):** on profile import the stored rating
  keeps only `advocacy`/`receptivity` — `openness` is dropped from the
  runtime record. The canonical file retains it. This is correct: `openness`
  is the derivation data for the (now serialized) receptivity, not a
  runtime input, and the app never needs it after wiring.

## What this wiring does NOT do

- **Fix 9 (guide):** the creation-guide §2.3 vocabulary correction is a
  guide edit, not a package change; it landed in the guide file directly
  (both repos).
- No integration, embed, or deployment. The wired skin is data prepared for
  a later authorized integration.

## Verification summary (all in `wire.py`, plus an independent re-check)

- Line receptivity RHE-exact: 136/136.
- Sources repointed: 40/40.
- Pole ratings changed: 0.
- Fictional samples byte-identical: 4/4.
- Glyphs: 39/40 clean as rendered; xoi0024 repaired and re-verified in-frame.
- Structural diff vs the repaired JSON: only the 266 line-receptivity fields,
  the 40 source strings, and the 1 glyph path changed; nothing else.
- Format preserved: single-line compact JSON, `(',', ':')` separators,
  literal UTF-8, trailing newline (97,841 bytes).

— *YoBiche, 2026-12-05*
