# Techcapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/techcapades.json`, `research/tech-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** 810c450 (tie rule).
**Existing counterpart:** `techcapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Tech is an AI-and-attention-centred personal technology map (40 topics, 6 archetypes with ideological names such as e/acc, cypherpunk, digital minimalist) with 36 distinct author-year strings in its research document; the independent Tech is a policy map (AI regulation, privacy law, platform speech, age limits, digital ID) with 44 topics and 30 institution and role archetypes. Combine: production's personal-life topics and ideology archetypes with the independent policy blocks.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 40 / 6 | 44 / 7 |
| Poles or flanks | 113 | 109 |
| Archetypes | 6 | 30 |
| One-word topic names | 9 | 1 |
| Topics with 'vs.' in the name | 2 | 0 |
| Archetypes at 80+ on more than 3 topics | 6 | 0 |
| Most topics one archetype holds at 80+ | 18 | 3 |
| Topics no archetype holds at 80+ | 9 | 0 |
| Poles no archetype rates 56+ (unheld) | 22 | 1 |
| Poles carrying a statistic with a source | 17 of 113 poles (15%) | 28 of 109 poles (26%) |
| Research document (KB) | 74 | 108 |
| Distinct author-year strings in the research document (crude regex proxy) | 36 | 132 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Technology and digital life: AI and intelligence (8), privacy and surveillance (7), screens and attention (6), connection and social media (7), digital identity and self (3), the machine future (9). Meter 'stance'.
- **Independent:** Technology policy and digital life: AI rules and risks (7), privacy and data (7), platforms and speech (7), children, screens and wellbeing (7), truth, fakes and elections (5), the digital state and security (6), living with machines (5). Meter 'conviction'.
- **Practical consequence:** Production asks how you live with technology (Screen time, Notifications, Digital Detox); independent asks how it should be governed (Section 230, age verification, digital ID, data centres). Overlap: AI, privacy, social media.

## 3. Academic grounding and construct validity

- Existing: 17 of 113 poles (15%) carry a statistic; 36 author-year strings in 74 KB.
- Independent (frozen): 28 of 109 poles (26%); 132 author-year strings in 108 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 9 one-word names, 1 near-duplicate pair, 6 categories (3 to 9 topics).
- Independent: 1 one-word name, 7 categories of 5-7.

## 5. Rating semantics and geometry

- **Existing** uses 4 widget kinds: trilinear-line 29, triangle 9, star-radar 1, linear-sliders 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 23, triangle 21. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production poles lean in the voice of one side: 'Censorship-Resistant Ledgers: Permissionless digital cash protects dissidents' against 'Regulated Sovereign Money: Democratic monetary policy ... serve society far better', with the topic question calling blockchains 'wasteful speculative casinos'. Independent wording avoids these evaluative words.

## 7. Archetypes

- Existing: 6 archetypes: techno-optimist/e-acc (with a documentary grounding in Andreessen's manifesto), AI safety advocate, cypherpunk, open-source commons builder, digital minimalist, algorithmic justice critic; all over the cap, one 80+ on 18 of 40.
- Independent (frozen): 30 archetypes including AI safety researcher, frontier lab policy lead, police digital lead, security cryptographer, smartphone-free parent; none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: recognisable ideological camps for self-discovery.
- Independent: commonality and productive disagreement among developers, regulators and families.

## 9. Where the existing skin is superior

- Recognisable ideological archetypes; personal-life topics (attention, notifications, digital legacy, transhumanism).

## 10. Where the independent skin is superior

- Policy coverage; 30 role archetypes; neutral pole wording.

## 11. Where neither is satisfactory

- Neither includes a survey-based calibration of archetype ratings.

## 12. Suitability for actual use within FlexCapades

- Both are usable; the combination serves both personal and policy discussions.

## 13. Self-criticism of the independent version

- Light on personal digital habits; topics on fast-moving legislation will date.
