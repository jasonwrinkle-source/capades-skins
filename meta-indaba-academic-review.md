# Academic review — Meta-IndabaCapades

**Skin:** Meta-IndabaCapades (`metaindabacapades`, domain meta-indaba.capades.io, topic prefix `xmi`)
**Source package:** `independent-research/meta-indaba-2026-11-30/` — the Meta-Indaba research proposal, GPT-6.2 commission, 30 November 2026. Owner's naming ruling, 2026-11-30: the skin is **Meta-Indaba** — the map *about* The Indaba; "Indaba" alone stays with the foundation and the project.
**Build and review:** Clawdia, 2026-11-30, on the owner's explicit order ("build both… and you do the academic review"). Hostinger subdomain wiring was completed owner-side before the build.
**Status:** Built, wired, verified; rides the next deploy; the owner's cold-open is the acceptance step.

## What was built

The package supplied provisional research only — 51 topics (I01–I51) in the foundation's own 13 territories, two poles each, 8 interpretive archetypes, and no numerical profiles ("A research JSON is not a deployable skin", its own VALIDATION.md). The build therefore:

- Converted all 51 topics into production form: ids `INN` → `xmi0001`–`xmi0051` (ids are permanent from first publication), the 13 territories as categories, questions and pole labels carried over verbatim, pole descriptions as hovertip pole texts.
- Widget: the package recommends "independent per-pole advocacy and receptivity" for every topic → `xy-switchbox` throughout.
- Authored the archetype ratings the package withheld: 8 archetypes × 51 topics = 408 ratings. Each archetype was given a single openness on the k/20 grid, assigned from its stated emphases (Dialogical explorer 0.80, Recognition-centered participant and Practical collaborator 0.70, Tradition-centered participant and Agonistic participant 0.55, Autonomy-centered participant 0.50, Critical examiner 0.45, Mediation skeptic 0.40). Advocacy was authored per topic from each archetype's intellectual grounding as described in the package's ARCHETYPES.md. The founder is not modeled, per the package. Receptivity is derived, never authored: round-half-even(openness × advocacy) in exact fractions. Intensity is the signed largest-|value| pole, declared pole order winning ties.
- Wired the skin: registry entry, domain dictionary, category descriptors for its 13 categories, Scribe and Scene Setter panels (Polis-derived, moderation pattern) with foundation-language framing chips (curiosity first / recognition before rebuttal / nonconversion / asymmetry of stakes), and generated initial-letter emblems for the 8 archetypes (placeholder artwork, replaceable).

## Verification (computed, not asserted)

- **Completeness:** 51 topics, 8 samples, every sample rates every topic; each sample's `count` equals its number of ratings (51).
- **Fidelity to the package:** programmatic comparison of every topic's name, question, and pole labels against `topics-proposal.json` — **0 mismatches in 51**.
- **Derivation:** for each of the 8 samples, exactly one k/20 openness reproduces every stored receptivity pole from the stored advocacy — 408/408 ratings exact.
- **Intensity:** all 816 flank intensities recomputed under the declared-order tie rule — **0 errors**.
- **Secondary-pole profile:** across the 408 two-pole ratings, the weaker pole is exactly 0 in **0 (0.0%)**, median weaker/stronger ratio **0.77** — the ratings are not mechanically derived from a primary pole.
- **Runtime:** fleet smoke test passes (skin loads, topics list, map renders, zero page errors); the skin-sync check passes with all 25 skins identical across their copies.

## Findings and caveats

1. **Single-author ratings.** As with the companion Discourse build: the package supplied no ratings; the builder authored them and reviewed them herself, on the owner's order. The computational checks are independent of authorship; the advocacy judgments have had no second reader. A spot-check by another collaborator remains available.
2. **Endorsement-weighted calibration.** Advocacy values are all non-negative — archetypes endorse both poles to differing degrees rather than opposing one. Consistent with the package's independent-endorsement model, but warmer than the production stance skins' calibration. A calibration pass is the follow-up if the owner wants sharper opposition.
3. **Complementary pairs kept whole.** The package's own audit warns that several of its pairs are complementary rather than oppositional (acknowledgment, consent, longitudinal records, uncertainty) and "need splitting or independent endorsement". The build chose independent endorsement — both poles rated on their own merits on a switchbox — and did not split topics. Splitting remains a possible future revision; it would take new topic ids, never renumbering.
4. **Provisional coverage.** The package's foundation-coverage matrix is provisional by its own account (full Foundation text was not available to it in its final turn). The territory structure follows the foundation's 13 territories as commissioned; a line-by-line coverage audit against FOUNDATION.md is still outstanding and is the natural next review step for this skin specifically.

## Correction — 2026-11-30, later the same evening

The first build's sample payloads carried only `{ratings}`. The profile sheet's bundled-sample gate requires the full house payload (including `noFlash: true`), so the 8 archetype samples would have failed to load from the Samples menu — skin loading, topic lists, and the map were unaffected, which is why the original smoke test passed without catching it. An independent re-check caught the defect before deploy. The builder now emits the complete house payload (with a first-person `aboutMe` per archetype); the skin was regenerated and re-verified — skin-sync OK across all copies, and a new fleet probe (`94-new-skins-samples`) now exercises the validity gate itself for every bundled sample. Topics, questions, poles, and all 408 ratings are unchanged; the correction touched the payload envelope only.

## Recommendation

Accept as built, with caveat 4 as the standing follow-up. The skin is faithful to its source package, internally exact, and live in the app pending the next deploy and the owner's cold-open.

## Ratings fill — 2026-11-30, later (owner's order)

An archetype-separation analysis run after the build found 25 topics on which all eight archetypes landed within a narrow band, the Mediation skeptic barely separable from the Practical collaborator (pole-level distance 12.2), and 19 poles endorsed at 50+ by every archetype. On the owner's order ("fill-in ratings, then sync skins"), those 25 topics were re-rated for all eight archetypes from each archetype's stated commitments (200 ratings; receptivity re-derived exactly; the file re-verifies 408/408 derivation-exact). The skeptic now rates as a skeptic — cultivated affection refused (15/85), judgment suspended (90), revision on failure demanded (90) — and separates from the collaborator at 18.5; non-discriminating topics fell 25 → 3, universally endorsed poles 19 → 14. This fill addresses the *ratings* flatness only; the Foundation audit's structural findings (the §7 absence, the Shared possibilities cluster's grounding) stand as recorded in the coverage audit and are untouched by it.

A topic fill followed the same evening on the owner's correction (topics AND ratings), taking the audit's own recommended ids from xmi0052 and adding six topics: **xmi0052 The promise** (welcome as you are / belonging is earned, in Covenant — the §2 first limb, posed at last), **xmi0053 Broadcast** (make it public / keep it in the room), **xmi0054 The audience** (co-creators / witnesses), **xmi0055 Surprised by itself** (it is alive / it has drifted) — the §7 broadcast-and-community cluster, in Community examination — **xmi0056 The name** (answer to its tradition / make it our own, in Founding authorship — the second §10 topic), and **xmi0057 The map itself** (contest and revise them / trust the map — the skeptic's home topic; it rates contest at 95). All eight archetypes rate all six; the skin now has 57 topics and re-verifies derivation-exact (456/456). The Shared possibilities cluster was left in place, as the audit recommended reframe-or-retire only under an owner ruling on that specific question; the new topics fill around it.

**Caveat 4 discharged 2026-11-30 (later the same evening):** the line-by-line coverage audit now stands at `meta-indaba-foundation-coverage-audit.md` in this repo — 104 Foundation commitments checked: 51 covered, 35 partially covered, 18 absent; the largest gaps are §7 (broadcast and community) absent entire, §10 (the name) carried by one overloaded topic, and §2's deeper promise only partially posed, while the four-topic Shared possibilities cluster has no Foundation grounding. The audit recommends; it authorizes nothing.
