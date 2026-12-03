# Dharmacapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/dharmacapades.json`, `research/dharma-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** 810c450 (tie rule), 15df8bc.
**Existing counterpart:** `dharmacapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** Both maps cover dharmic traditions; the existing Dharma has a tradition-spanning archetype set (11 including Jain, Sikh and Confucian) and many four-position poles, but 16 one-word topic names and a 3-topic 'Deity' category; the independent Dharma is more even (42 topics in 7 categories), has 20 archetypes, and sources 45 of 113 poles. Combine: production's Taoic and devotional range, independent's structure and evidence.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 43 / 6 | 42 / 7 |
| Poles or flanks | 147 | 113 |
| Archetypes | 11 | 20 |
| One-word topic names | 16 | 0 |
| Topics with 'vs.' in the name | 3 | 0 |
| Archetypes at 80+ on more than 3 topics | 11 | 0 |
| Most topics one archetype holds at 80+ | 33 | 3 |
| Topics no archetype holds at 80+ | 0 | 0 |
| Poles no archetype rates 56+ (unheld) | 3 | 0 |
| Poles carrying a statistic with a source | 3 of 147 poles (2%) | 45 of 113 poles (40%) |
| Research document (KB) | 101 | 105 |
| Distinct author-year strings in the research document (crude regex proxy) | 4 | 176 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Eastern religions, dharmic and Taoic: dharma and the Way (10), liberation and enlightenment (7), practice and discipline (10), deity and the divine (3), ethics and conduct (7), community and lineage (6). Meter 'practice'.
- **Independent:** Dharmic traditions and their neighbours: self, rebirth and liberation; ultimate reality and the sacred; scripture, lineage and authority; dharma, duty and ethics; where traditions begin and end; religion, state and nation; practice, ritual and modernity.
- **Practical consequence:** Coverage is similar at category level. Production has one combined Taoic-Confucian topic ('Confucian Social Order vs. Taoist Withdrawal'); independent has separate boundary questions ('Daoism: Philosophy or Religion?', 'Is Confucianism a Religion?', 'Is Shinto a Religion?', 'Who Is a Sikh?') plus religion-and-state topics that production lacks by category.

## 3. Academic grounding and construct validity

- Existing: 3 of 147 poles (2%) carry a statistic; 4 author-year strings in 101 KB.
- Independent: 45 of 113 poles (40%); 176 author-year strings in 105 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 43 topics; 16 one-word names ('Karma', 'Guru', 'Buddha'); a 3-topic Deity category.
- Independent: 42 topics in 7 categories; no one-word names; 1 near-duplicate pair.

## 5. Rating semantics and geometry

- **Existing** uses 8 widget kinds: trilinear-line 11, diamond 10, triangle 8, xy-switchbox 6, linear-sliders 3, octad-radar 2, star-radar 2, hexad-radar 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): triangle 29, slider 13. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production topics ('Liberation for whom?', 'Guru') present up to four positions in neutral phrasing, a strength. The topic on force ('When is force justified?') is one of the more sensitive in either skin.

## 7. Archetypes

- Existing: 11 archetypes (Theravada, Zen, Pure Land, Tibetan, Advaita, Vaishnava Bhakti, Confucian Ruism, Jain, Sikh and more); all over the cap, one 80+ on 33 topics.
- Independent: 20 archetypes, none over the cap, many are roles rather than only schools.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: strong self-discovery by tradition.
- Independent: broader commonality across lay practitioners, scholars and institutions.

## 9. Where the existing skin is superior

- Archetypes tied to named traditions; four-position poles on liberation and force.

## 10. Where the independent skin is superior

- More even structure; evidence on 40% of poles; plain names; cap-compliant archetypes.

## 11. Where neither is satisfactory

- No survey of practitioners' views on the contested topics was found by either.

## 12. Suitability for actual use within FlexCapades

- Both usable; combining gives tradition archetypes plus role archetypes.

## 13. Self-criticism of the independent version

- Outside-view accounts of traditions may be under-weighted; I read the production topic names, category list and a sample of poles for this comparison, not every pole.
