# Oikos creator repair — re-rate + §4 rewrite + labelling, hovertip and Scene Setter fixes (revision pass)

You built the Oikos whole-cloth skin ("How shall we inhabit the world?", 40 topics, 8 archetypes, 4 fictional samples). This is a revision pass on that skin, not a new skin. The academic review's verdict was **revise (pass with fixes)**, and the owner has now ruled on every open question. This prompt supersedes the earlier re-rate-only draft: the re-rate is now one part of a single repair round, with the division of labour below.

## Inputs (attached)

- `oikoscapades.json` — the current skin (the file you produced, as amended: widgets fixed, glyphs added, line ratings migrated).
- `oikos-research.md` — the §3 research (reasons, verified statistics, movers per pole). Use it as the basis for magnitude judgments and the §4 rewrite.
- `oikos-academic-review.md` — the review; read §4.4 (the codebook finding), §9 (the fix list) and §3(c) (the §4 templating finding) before starting.

## Owner rulings that govern this pass (2026-12-04, via Chatterine)

1. **Re-rate the 8 archetypes per topic** (review fix 2), with receptivity assessed individually per topic rather than as one uniform profile openness.
2. **Meter `commitment` approved** — it stands as written; no change.
3. **Stance mode approved for initial release; ratings are desired-life advocacy, not actual circumstances.** Rate what the archetype is *committed to* as a way of living, not the circumstances it happens to live in.
4. **Actual-life ratings are NOT part of this pass.** The owner approved optional actual-life ratings on the same taxonomy as a separate idea, subject to an architecture investigation (a different collaborator's study). Do not add actual-life fields, ratings, or questions to the skin. Narrative context in §3 may explain gaps; it does not substitute for granular measurement, and it is not your job to build the measurement here.
5. **Targeted international enrichment where meaningful**, with explicit geographic limitations stated — not a release prerequisite and not a full re-do.
6. **Repair division:** you (the original creator) do the substantive work — research, archetypes, distinct reasons, neighbour qualifiers, hovertips, differentiated Scene Setter instructions. Clawdia independently verifies your repair (no self-certification). Technical collaborators handle wiring, source pointers, live glyph checks and guide-vocabulary correction.
7. **Ample:** reconsider authentic fit during the re-rate; propose an additional coherent abundance-oriented archetype only if one is genuinely warranted — never forced coverage. Document the residual gap if none is authentic.

## Task A — Per-topic re-rate of the 8 archetypes (review fix 2)

For each archetype — Rooted household, Mobile explorer, Cooperative neighbor, Self-provisioning steward, Connected urbanite, Private simplifier, Care-centered household, Opportunity builder — re-judge the advocacy magnitude on each of the 40 topics as a genuine per-topic position, grounded in that archetype's §3 reasons for the topic. The review found the magnitudes are a schematic codebook — only six distinct values (−65, 0, 15, 50, 60, 90) across all 960 advocacy ratings, drawn from four pair-templates — so gradation between topics is not a real per-topic judgment. Directions are coherent and verified; the defect is magnitudes only.

- Keep the DIRECTION (which pole the archetype endorses) as it stands, unless the §3 reasons show the direction itself is wrong for that archetype — directions were verified coherent, so change one only with a stated reason from §3, and flag it in the repair note.
- Use the full −100..100 range with real gradation. A topic the archetype holds as a core commitment rates near ±90; a genuine lean rates in the middle range; true indifference is (0, 0) on both poles — the sanctioned no-stake form, to be used sparingly and only where the archetype genuinely holds no position. Do NOT collapse back to the old six values; the whole point of this pass is real per-topic gradation. Two topics the archetype holds differently must be allowed to rate differently.
- **Assess openness per topic, not one uniform profile openness.** Each archetype currently carries a single per-profile openness — Rooted household 45%, Mobile explorer 65%, Cooperative neighbor 65%, Self-provisioning steward 40%, Connected urbanite 70%, Private simplifier 35%, Care-centered household 75%, Opportunity builder 55%. Judge whether that openness genuinely varies by topic; where it does, record the per-topic openness for that topic. Receptivity is DERIVED, never rated directly: receptivity = round-half-even(openness × advocacy), computed with exact fractions, using the per-topic openness where you introduced one.
- **Line topics (17 of them — Building form, Settlement, Home size, Rootedness, Household sharing, Generations, Parenthood, Household animals, Daily transport, Travel range, Work time, Possessions, Financial margin, Food pattern, Water use, Neighbor ties, Digital presence):** judge the lean directly (line −100..100, positive toward the right/last pole) and the intensity (0..100, the strength of the position). Deliver advocacy.line and advocacy.intensity plus the per-topic openness; **do not rewrite the stored line receptivity values as an interim correction** — the line receptivity is serialized at wiring from the production convention, receptivity.line = round-half-even(openness × advocacy.line). If deriving receptivity from the line (rather than per pole) loses meaning a per-pole derivation carried on any topic, flag it in the repair note for review.
- The 4 fictional samples (Nora, Eli, Maya, Sam): leave their ratings UNCHANGED.
- Do not change anything else in the file in this task: no topic, category, pole, question, glyph, scribe/setter, or research-pointer changes. Ratings (and per-topic openness, where introduced) only.

## Task B — §4 archetype rewrite: distinct per-archetype reasoning (review fix 1, ruling 6)

The review found §4 templated to the point of misrepresentation: all 8 archetypes cite one of two reason-pairs (Tenure's "build equity; control alterations" or Building form's noise/privacy and land-use reasons), every entry has the identical open/closed frame over the same two topics, and two whys do not express their archetype at all (Mobile explorer's why is Detached's noise-and-privacy case, saying nothing about portability or opportunity; Private simplifier is given Attached's land-use reasons where its own profile is quiet and low overhead). The open/closed claims are accurate against the ratings — the defect is that they do not express the archetypes.

- Rewrite §4 per archetype: the why drawn from the §3 reasons across the topics that actually define that archetype, and the open/closed lines ranging over that archetype's real profile — not only xoi0001/xoi0002.
- Every archetype's why must be distinct from every other archetype's why, and must be checkable against its (re-rated) ratings.

## Task C — Neighbour qualifiers: one phrase each (review fix 3, ruling 6)

- **Separate (§3.25, household finance):** its Bankrate figure (26% of couples keep accounts completely separate) is a prevalence figure, not a stated preference — Pool's line, directly above it, already marks the same figure as a neighbour. Add one qualifying phrase on the Separate line itself.
- **Just-in-time:** its Provoke Insights figure (31% shop for groceries multiple times per week) is shopping *behaviour*, and behaviour is not desire. Add one qualifying phrase on its line.
- Model both on the Animal-free wording ("a prevalence figure, not a stated preference for pet-free living, folded as a neighbour").

## Task D — Hovertip pole texts: one plain sentence each (review fix 5, ruling 6)

All 80 pole hovertips are currently the same stub ("Prioritize \<gloss\>."). Replace each with one plain sentence describing the position, per the creation guide §2.3.

- Two poles are bundles and are flagged in the review: **Car-light** (xoi0011) packs shared vehicles and active travel into one pole, and **Flexible location** (xoi0013) packs remote and hybrid. Either split the gloss in the hovertip so both positions are named, or accept the bundle knowingly — record the choice per pole in the repair note.

## Task E — Scene Setter rules: differentiate from the Scribe's (review fix 7, ruling 6)

The Scene Setter template's opening fits ("Set a concrete household situation in which the listed commitments can be explored"), but its rules and rigor are the Scribe's, copied verbatim — they instruct a discussion, not the setting of a scene. Rewrite the Scene Setter rules as scene-setting instructions (situation, participants, place, what is explored in the scene), not a copy of the discussion rules. Keep the field structure identical.

## Task F — Ample (xoi0030, Water use) and lean-only poles (ruling 7)

- **Ample is embodied by no archetype** (maximum advocacy 15 across all 8; every archetype rates Conserve at 60 or above), and §5 does not name this gap. During the re-rate, reconsider whether any existing archetype authentically fits Ample. If one is genuinely warranted, propose an additional coherent abundance-oriented archetype — full profile (name, about, ratings on all 40 topics, §4 why) — and add it; if none is authentic, do not force coverage: document the residual gap in §5 instead.
- Review the other lean-only poles the same way, without forcing ratings anywhere: a missing rating means no position, not neutral.

## Task G — Targeted international enrichment (ruling 5)

Where a pole's statistic is US-only and a meaningful non-US figure genuinely exists, add it. Where no meaningful non-US figure exists, state the geographic limitation explicitly on the line. Targeted additions only — not a re-do of the research, and not a release gate.

## Explicitly out of scope for you (other lanes — do not do these)

- Line-receptivity serialization at wiring (production convention, Task A above).
- Topic `source` fields repointing from §2.n to §3.n (wiring; review fix 6).
- Glyph live-render check — the 40 glyph paths are syntax-validated but never visually rendered; the first live render confirms them (review fix 8).
- Creation-guide §2.3 vocabulary correction — the guide still prescribes the non-existent "slider" (review fix 9).
- Actual-life ratings (ruling 4 above) — separate architecture study, no implementation here.

## Rating contract (must hold exactly — verify before delivering)

- Rate advocacy per pole. Receptivity is DERIVED, never rated directly: receptivity = round-half-even(openness × advocacy), computed with exact fractions.
- Intensity = the signed largest-|value| pole; negative means aversion.
- Every archetype must rate all 40 topics; `count` must equal 40 for every profile. A proposed new archetype (Task F) must also rate all 40 topics, with `count` 40.
- Meter is `commitment` (ruling 2 — stands as written). Stance mode: desired-life advocacy, not actual circumstances (ruling 3).

## Deliverables (as files)

1. `oikoscapades.json` — the revised skin. Ratings, per-topic openness (where introduced), §4, hovertips, Scene Setter rules, and any proposed new archetype changed. Everything else byte-identical to the input file.
2. `oikos-research.md` — revised: neighbour qualifiers (Task C), international additions and geographic limitations (Task G), §5 Ample-gap note (Task F).
3. `oikos-repair-note.md` — per archetype, the topics where the magnitude changed materially, with one line of reasoning each grounded in §3 (which reasons support the new magnitude). Note any direction changes separately with their §3 reason; note any per-topic openness introduced; flag any loss of independent receptivity semantics from line derivation; record the Ample decision (new archetype proposed, or residual gap documented); record the bundled-pole choices (Task D); list the lean-only poles reviewed.

## Validation before you deliver

Re-check the contract on the finished file (all profiles × 40 topics present; counts match; receptivity derives exactly from advocacy under the rules above; intensities are the signed largest-|value| pole; any new archetype rates all 40 topics). A mechanical checker will re-verify on receipt, and an independent academic reviewer will re-review the fixes only — do not deliver a file you have not checked, and do not certify your own work: the review is someone else's.
