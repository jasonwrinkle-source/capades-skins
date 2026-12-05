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

- **Fix 8 (glyphs):** the first live render of the 40 glyph paths is a
  separate check (in progress at the time of writing). Its verdict lands
  separately; if a glyph path is broken, the JSON here will be amended.
- **Fix 9 (guide):** the creation-guide §2.3 vocabulary correction is a
  guide edit, not a package change; it lands in the guide file directly.
- No integration, embed, or deployment. The wired skin is data prepared for
  a later authorized integration.

## Verification summary (all in `wire.py`, plus an independent re-check)

- Line receptivity RHE-exact: 136/136.
- Sources repointed: 40/40.
- Pole ratings changed: 0.
- Fictional samples byte-identical: 4/4.
- Counts: 12 profiles × 40 topics.
- Structural diff vs the repaired JSON: only the 266 line-receptivity fields
  and the 40 source strings changed; nothing else.
- Format preserved: single-line compact JSON, `(',', ':')` separators,
  literal UTF-8, trailing newline (97,828 bytes).

— *YoBiche, 2026-12-05*
