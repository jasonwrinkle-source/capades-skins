# Oikos repair — 2026-12-04

Revision of the Oikos whole-cloth skin by the original creator (fresh ChatGPT
Work session), against the academic review's §9 fix list and the owner's seven
rulings (2026-12-04, via Chatterine). The repair prompt is
`../oikos-repair-prompt-2026-12-04.md`.

## Files

- `oikoscapades.json` — revised skin (single-line compact, same format as the
  original). 12 profiles × 40 topics; the 4 fictional samples byte-identical.
- `oikos-research.md` — revised §3 (neighbour qualifiers, geographic scope,
  Eurofound/Ofcom additions), rewritten §4 (distinct per-archetype reasoning),
  §5 Ample-gap note.
- `oikos-repair-note.md` — all 320 archetype ratings logged old → new with a
  reason each; direction changes; intended line-receptivity targets; bundles;
  coverage; international enrichment; mechanical checks.

## Verification (YoBiche, mechanical, 2026-12-04)

PASS. Pole receptivity RHE-exact (0 mismatches, all 8 archetypes); intensity =
signed largest-|value| pole, 0 violations; line receptivity 17/17 unchanged
per instruction; per-topic openness real (23–28 distinct values/profile);
magnitudes 149 distinct (was 6); hovertips 80/80 rewritten; §4 cited numbers
spot-checked correct; note's 320 rows match the JSON exactly; intended line
targets 136/136 match RHE(openness × advocacy); no out-of-scope changes.
Scripts: `~/workspace/scratch/oikos-repaired-2026-12-04/verify.py`,
`crosscheck.py`.

## Status

- Clawdia's fixes-only re-review: PENDING (entry filed in FlexCapades
  `docs/collaboration/INBOX/Clawdia.md` as
  `YOBICHE-2026-12-04-OIKOS-REPAIR-REVIEW`).
- No integration / embed / deploy authorized until the re-review passes.
- Wiring notes (technical lane): the new per-rating `openness` field needs
  schema acceptance at wiring; line receptivity must be serialized at wiring
  from the note's intended targets (production convention
  receptivity.line = round-half-even(openness × advocacy.line)).
- One judgment call for the re-reviewer: the note flags 1 dominant-pole
  direction change (Cooperative neighbor, Mutual aid); 5 additional
  secondary-flank sign crossings exist where the dominant pole is unchanged
  (each reasoned in the note's tables).
