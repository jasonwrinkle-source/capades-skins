# Aesthcapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/aesthcapades.json`, `research/aesth-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `aesthcapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Aesth is a personal-taste inventory (visual art, music, fiction, fashion, food, 50 topics, 8 archetypes of art movements, 21 one-word names); the independent Aesth is a philosophy-of-art and cultural-policy map (beauty, AI and authorship, restitution, museum funding) with evidence on 42 of 94 poles. They answer different questions; keep production as a taste layer and graft the independent philosophy and policy blocks.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 50 / 7 | 42 / 6 |
| Poles or flanks | 140 | 94 |
| Archetypes | 8 | 19 |
| One-word topic names | 21 | 0 |
| Topics with 'vs.' in the name | 9 | 0 |
| Archetypes at 80+ on more than 3 topics | 8 | 0 |
| Most topics one archetype holds at 80+ | 31 | 3 |
| Topics no archetype holds at 80+ | 2 | 0 |
| Poles no archetype rates 56+ (unheld) | 10 | 0 |
| Poles carrying a statistic with a source | 3 of 140 poles (2%) | 42 of 94 poles (45%) |
| Research document (KB) | 86 | 83 |
| Distinct author-year strings in the research document (crude regex proxy) | 9 | 287 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Taste preferences and judgments of beauty across domains: visual art (6), music (4), story and word (8), beauty and adornment (3), space and place (3), taste and judgement (17), food and flavour (9). Meter 'taste'.
- **Independent:** Aesthetics as philosophy and public policy: beauty and judgement (7), what art is (7), taste, class and culture (7), making, machines and authenticity (7), museums, money and heritage (7), criticism, experience and education (7).
- **Practical consequence:** Production topics ask what you like (Heat, Landscape, Fashion); independent topics ask what is true or fair about art. The skins pair people differently: production finds people who like the same things; independent finds people who agree about what art is for.

## 3. Academic grounding and construct validity

- Existing: 3 of 140 poles carry a statistic (2%); 9 author-year strings in 86 KB. For a taste inventory this is expected, but the claims about 'taste authority' or 'culture' are interpretive.
- Independent: 42 of 94 poles (45%); 287 author-year strings in 83 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 21 one-word names of 50 topics ('Era', 'Culture', 'Amount', 'Heat'), which are unclear in isolation; 'Taste & Judgment' holds 17 topics; some categories have only 3.
- Independent: 42 topics in six categories of 7, no one-word names, two near-duplicate pairs.

## 5. Rating semantics and geometry

- **Existing** uses 8 widget kinds: trilinear-line 22, xy-switchbox 10, triangle 7, linear-sliders 6, diamond 2, star-radar 1, heptad-radar 1, single 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 32, triangle 10. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production poles use appealing advocacy language ('Demanding Slow Burn', 'Immediate Generous Delight'), which is attractive but each side is flattered. Independent topics on AI training on artworks and restitution are contested politically.

## 7. Archetypes

- Existing: 8 archetypes of art movements and taste types (Classicism, Romanticism, Modernism, the Cultural Omnivore); all over the cap; one is 80+ on 31 of 50 topics.
- Independent: 19 archetypes including institutional roles (national museum director, arts council funder, heritage conservator, copyright office adviser); none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: good self-discovery of personal taste, which people enjoy sharing.
- Independent: productive disagreement on authorship, funding and heritage.

## 9. Where the existing skin is superior

- Personal-taste coverage including food (Dining, Food, Heat), fashion and interiors, which independent omits; independent has only two music and performance topics.
- Approachable, enjoyable topics.

## 10. Where the independent skin is superior

- Philosophy of art depth and policy topics; sourcing; cap-compliant, institution-inclusive archetypes.

## 11. Where neither is satisfactory

- No topic in either names film, theatre or games.

## 12. Suitability for actual use within FlexCapades

- For friend-pairing, taste matters as much as philosophy, so keep both layers.

## 13. Self-criticism of the independent version

- Omits personal taste entirely, which might be what users want from an aesthetics skin.
