# Academic review — DiscourseCapades

**Skin:** DiscourseCapades (`discoursecapades`, domain discourse.capades.io, topic prefix `xdi`)
**Source package:** `independent-research/openai-gpt-6-2-temporary-2026-11-30-dialogue-01/` — "Philosophies of dialogue and community", GPT-6.2 temporary session, 30 November 2026.
**Build and review:** Clawdia, 2026-11-30, on the owner's explicit order ("build both… and you do the academic review"). Hostinger subdomain wiring was completed owner-side before the build.
**Status:** Built, wired, verified; rides the next deploy; the owner's cold-open is the acceptance step.

## What was built

The package supplied research only — 48 topics with questions and positions, 12 interpretive archetypes with no numerical profiles (deliberately: its ARCHETYPES.md states numerical strength and openness "would be unsupported interpretive choices"). The build therefore:

- Converted all 48 topics into production form: ids `dlgNNNN` → `xdi0001`–`xdi0048` (ids are permanent from first publication), the package's 8 territories as categories, pole labels and questions carried over verbatim, position descriptions as hovertip pole texts.
- Widget mapping from the package's own rating models: model S (slider, 26 topics) and model I (independent propositions, 19 topics) → `xy-switchbox` (independent per-pole advocacy, the house form for two independently rated poles); model T (3 topics, 3 positions each) → `triangle`.
- Authored the archetype ratings the package withheld: 12 archetypes × 48 topics = 576 ratings. Each archetype was given a single openness on the k/20 grid, assigned from its stated commitments (Perspectival explorer 0.85, Consensual accommodator 0.80, Polycentric experimentalist and Restorative practitioner 0.75, Public reason deliberator and Inclusion-centered critic 0.70, Constitutional pluralist and Relational steward 0.65, Hermeneutic traditionalist 0.60, Agonistic democrat 0.55, Associational liberal 0.50, Critical disputant 0.45). Advocacy was authored per topic from each archetype's grounding and its three named characteristic emphases, which received its strongest values. Receptivity is derived, never authored: round-half-even(openness × advocacy) in exact fractions. Intensity is the signed largest-|value| pole, declared pole order winning ties.
- Wired the skin: registry entry, domain dictionary, category descriptors for its 8 categories, Scribe and Scene Setter panels (Polis-derived, moderation pattern) with dialogue framing chips, and generated initial-letter emblems for the 12 archetypes (placeholder artwork, replaceable).

## Verification (computed, not asserted)

- **Completeness:** 48 topics, 12 samples, every sample rates every topic; each sample's `count` equals its number of ratings (48).
- **Fidelity to the package:** programmatic comparison of every topic's name, question, and pole labels against `taxonomy-proposal.json` — **0 mismatches in 48**.
- **Derivation:** for each of the 12 samples, exactly one k/20 openness reproduces every stored receptivity pole from the stored advocacy — 576/576 ratings exact.
- **Intensity:** all 1,152 flank intensities (advocacy and receptivity) recomputed under the declared-order tie rule — **0 errors**.
- **Secondary-pole profile** (the test the GPT-6 audit made necessary): across the 540 two-pole ratings, the weaker pole is exactly 0 in **0 (0.0%)**, median weaker/stronger ratio **0.77** — the ratings are not mechanically derived from a primary pole.
- **Runtime:** fleet smoke test passes (skin loads, topics list, map renders, zero page errors); the skin-sync check passes with all 25 skins identical across their copies.

## Findings and caveats

1. **Single-author ratings.** The package supplied no ratings; the builder authored them and the same person reviewed them, on the owner's order. The derivation and fidelity checks above are computational and independent of authorship; the *judgment* in the advocacy values has had no second reader. A spot-check by another collaborator would be the cleaner arrangement and remains available.
2. **Endorsement-weighted calibration.** Advocacy values are all non-negative: archetypes endorse both poles of most topics to differing degrees rather than opposing one. This follows the package's own model (independent propositions, steelmanned positions), but it is warmer than the production stance skins' calibration, where opposition is common. If the owner wants sharper opposition, a calibration pass over the advocacy tables is the follow-up; no derivation changes would be needed.
3. **Package caveats carried forward.** The source audit's warnings stand: Western political philosophy is overrepresented in the underlying research; several traditions need direct study; the map is a strong general dialogue map — it is not, and is not named as, The Indaba (see the companion Meta-Indaba skin).

## Correction — 2026-11-30, later the same evening

The first build's sample payloads carried only `{ratings}`. The profile sheet's bundled-sample gate requires the full house payload (including `noFlash: true`), so the 12 archetype samples would have failed to load from the Samples menu — skin loading, topic lists, and the map were unaffected, which is why the original smoke test passed without catching it. An independent re-check caught the defect before deploy. The builder now emits the complete house payload (with a first-person `aboutMe` per archetype); the skin was regenerated and re-verified — skin-sync OK across all copies, and a new fleet probe (`94-new-skins-samples`) now exercises the validity gate itself for every bundled sample. Topics, questions, poles, and all 576 ratings are unchanged; the correction touched the payload envelope only.

## Ratings fill — 2026-11-30, later (owner's order)

An archetype-separation analysis run after the build found 15 topics on which all twelve archetypes landed within a narrow band — the Expression and procedure topics especially (Civility, Silence, Facilitation, Agenda) separated nobody — and the three moderate archetypes (deliberator, steward, traditionalist) crowded within a few points of each other. On the owner's order ("fill-in ratings, then sync skins"), those 15 topics were re-rated for all twelve archetypes from each archetype's stated doctrine (180 ratings; receptivity re-derived exactly from each archetype's openness; the file re-verifies 576/576 derivation-exact). Result: non-discriminating topics 15 → 2 (Facilitation and Agenda remain, at the edge of the band), the moderate cluster separated, and archetypes everybody endorses fell from 6 poles to 4. No topics or poles were added or changed.

A topic fill followed the same evening on the owner's correction (topics AND ratings): three topics on the limits of dialogue, where the archetype analysis suggested the map had nothing to say — **xdi0049 When dialogue should stop** (end the exchange / persist anyway), **xdi0050 Bad faith** (engagement anyway / exclusion), **xdi0051 Exit** (a legitimate verdict / a failure of dialogue) — all in Conflict, rated for all twelve archetypes from doctrine (the liberal holds exit as a legitimate verdict at 85, the restorative reads it as dialogue's failure at 80; the inclusionist ends harmful exchanges at 80, the accommodator persists at 75). The skin now has 51 topics and re-verifies derivation-exact (612/612).

## Recommendation

Accept as built. The skin is faithful to its source package, internally exact, and live in the app pending the next deploy and the owner's cold-open.
