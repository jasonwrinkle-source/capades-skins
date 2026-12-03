# Flexcapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `fbc2d1b` (`skins/flexcapades.json`, `research/flex-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `flexcapades.json` and its research document on main (read only after the freeze).
**Contamination status:** **Not blind (owner order).** The independent Flex was built with the app documentation available. Production Flex is itself app documentation.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Flex is a compact 32-topic map of the FlexCapades app's own features written in a first-person voice, with a placeholder domain line 'flex.capades.io' and 7 archetypes (one is 'The Lawgiver', whose description reads as a portrait of the project's author); the independent Flex is a 46-topic map of product-design questions (onboarding, rating geometry, matching, AI output, privacy, safety, funding) with 30 institution archetypes. The independent version was built with the app documentation available (owner order), so this is not a blind comparison. Combine: keep production's personal feature topics, adopt the independent design-question blocks.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 32 / 7 | 46 / 7 |
| Poles or flanks | 94 | 102 |
| Archetypes | 7 | 30 |
| One-word topic names | 7 | 0 |
| Topics with 'vs.' in the name | 0 | 0 |
| Archetypes at 80+ on more than 3 topics | 5 | 0 |
| Most topics one archetype holds at 80+ | 26 | 3 |
| Topics no archetype holds at 80+ | 3 | 0 |
| Poles no archetype rates 56+ (unheld) | 17 | 0 |
| Poles carrying a statistic with a source | 0 of 94 poles (0%) | 25 of 102 poles (25%) |
| Research document (KB) | 70 | 86 |
| Distinct author-year strings in the research document (crude regex proxy) | 0 | 101 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** The app's features as things a user rates: rating (5), comparing (4), planning the night (5), keeping it (4), guarding it (3), learning it (4), shaping it (7). Meter 'stake'. It is written as first-person poles ('I don't open Minus').
- **Independent:** The app's design and policy choices: first run and onboarding (6), rating and measurement (7), comparison and matching (6), AI-written output (6), privacy and data (7), adult content, safety and care (6), building, money and growth (8). Meter 'conviction'.
- **Practical consequence:** Production asks 'do you use this feature?'; independent asks 'how should the product behave?'. Production is a usage survey; independent is a design debate.

## 3. Academic grounding and construct validity

- Existing: all 94 poles state 'no reliable statistic found'; no author-year strings in 70 KB; the research is app documentation, so 'statistics' are not meaningful here.
- Independent: 25 of 102 poles (25%) carry a statistic; 101 author-year strings in 86 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 32 topics in 7 categories (3 to 7); 7 one-word names; one near-duplicate pair.
- Independent: 46 topics, no one-word names, categories of 6-8.

## 5. Rating semantics and geometry

- **Existing** uses 2 widget kinds: trilinear-line 28, triangle 4. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 37, triangle 8, switchbox 1. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Production poles are in the owner's voice ('Never open it. If the app needs a manual, the app is wrong.'), which is fun but not neutral. Independent poles are neutral about design choices but the AI-output and adult-content topics are charged.

## 7. Archetypes

- Existing: 7 archetypes (The Lawgiver, The Witness, The Builder, The Tester, The Munch Regular, The Lurker, The Open Book); 5 over the cap, one 80+ on 26 of 32 topics. 'The Lawgiver' is described as the project's lawgiver who 'ruled every line on this map', which appears to be the owner.
- Independent: 30 archetypes naming regulators and roles (EU data-protection official, W3C accessibility editor, UK online-safety regulator, app-store reviewer, open-source licence steward), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: shows how users relate to the app; useful as product research.
- Independent: shows where stakeholders disagree about the product's design.

## 9. Where the existing skin is superior

- Voice and humour; feature-level coverage written by the person who built it; specific features (Palimpsest, Minus, the veil).

## 10. Where the independent skin is superior

- Design questions outside the owner's view; stakeholder archetypes; sourced figures; neutral wording.

## 11. Where neither is satisfactory

- Neither is calibrated to real app-user data.

## 12. Suitability for actual use within FlexCapades

- Production is closest to a feature-usage survey; independent suits stakeholder discussions.

## 13. Self-criticism of the independent version

- Not blind (built with documentation by order); may reflect the docs' assumptions.
