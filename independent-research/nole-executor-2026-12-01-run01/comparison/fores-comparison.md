# Forescapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/forescapades.json`, `research/fores-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** 810c450 (tie rule).
**Existing counterpart:** `forescapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** Fores is the most different pair: the existing Fores is a 118-topic, 342-pole Judeo-Christian-Islamic doctrinal map whose 58 archetypes are actual creeds and confessions (each a checkable document), heavily Christian in its topic mix; the independent Fores is a 42-topic map across six traditions (including Baha'i, Druze and Samaritan) that asks faith-internal and public-life questions. Preserve production's creed-as-archetype idea and doctrine depth; adopt the independent breadth, evidence and boundary-and-public-life topics.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 118 / 7 | 42 / 7 |
| Poles or flanks | 342 | 125 |
| Archetypes | 58 | 24 |
| One-word topic names | 19 | 0 |
| Topics with 'vs.' in the name | 5 | 0 |
| Archetypes at 80+ on more than 3 topics | 58 | 0 |
| Most topics one archetype holds at 80+ | 75 | 3 |
| Topics no archetype holds at 80+ | 4 | 0 |
| Poles no archetype rates 56+ (unheld) | 22 | 0 |
| Poles carrying a statistic with a source | 43 of 343 poles (13%) | 62 of 125 poles (50%) |
| Research document (KB) | 330 | 119 |
| Distinct author-year strings in the research document (crude regex proxy) | 19 | 211 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** The Abrahamic faiths, as doctrine: God (26), scripture and authority (24), community and leadership (11), salvation and grace (13), ritual and worship (15), life and morality (20), last things (9). Meter 'belief'.
- **Independent:** Abrahamic faith-internal questions across Jewish, Christian, Muslim, Baha'i, Druze and Samaritan traditions: God, prophecy and scripture (8); authority, leadership and worship (5); salvation and last things (5); gender, sexuality and family (6); membership and boundaries (7); land, holy places and public life (6); institutions and modern life (5). Meter 'fidelity'.
- **Practical consequence:** Production gives theologians a very fine map, with topic names such as 'The Trinity', 'The Holy Spirit and the filioque', 'The number of sacraments', 'The Lord's Supper', which are mainly Christian and denominational. Independent has fewer doctrinal fine points but more cross-tradition and public-life topics (Temple Mount, clergy abuse, blasphemy laws).

## 3. Academic grounding and construct validity

- Existing: 43 of 343 poles (13%) carry a statistic; 19 author-year strings in 330 KB. The 58 creeds are primary sources, which is strong grounding for doctrinal stance; the research document is very large.
- Independent: 62 of 125 poles (50%); 211 author-year strings in 119 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 118 topics (a 26-topic and a 24-topic category), 19 one-word names, 5 near-duplicate pairs, 342 poles. Far beyond what a person rates in a sitting.
- Independent: 42 topics in 7 categories, 125 poles, no one-word names.

## 5. Rating semantics and geometry

- **Existing** uses 11 widget kinds: trilinear-line 78, triangle 16, single 8, xy-switchbox 5, diamond 4, linear-sliders 2, hexad-radar 1, heptad-radar 1, octad-radar 1, star-radar 1, monopole-slider 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): triangle 37, slider 3, switchbox 2. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production topic 'Tradition as authority' has poles whose label and description are the same sentence ('Sacred Tradition is equally authoritative: Sacred Tradition is equally authoritative with Scripture'), a mechanical rather than written wording. 'Scope of Salvation' includes 'Exclusive Path: Taking God's decisive revelation seriously means…', a pole written from inside one position. Independent wording attempts to state each position in its own terms.

## 7. Archetypes

- Existing: 58 archetypes, each a creed or confession (Methodist creed, Belhar Confession, The Social Creed 1908, Al-Ghazali's Jerusalem Tract, Holy and Great Council of Crete 2016); all 58 over the cap; one archetype is 80+ on 75 of 118 topics.
- Independent: 24 role archetypes (Haredi Rosh Yeshiva, Religious Zionist Rabbi, Vatican Doctrinal Official...), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: for people who know their denomination, finding which creed they fit is a strong self-discovery tool.
- Independent: wider commonality and productive disagreement across traditions, for example on boundaries and public life.

## 9. Where the existing skin is superior

- Creeds as archetypes: documentary, checkable and historically grounded.
- Doctrinal depth for denominational theology.
- Last-things and sacrament topics.

## 10. Where the independent skin is superior

- Cross-tradition coverage including Baha'i, Druze and Samaritan; public-life topics; sourced figures on half of poles; manageable size and cap-compliant archetypes.

## 11. Where neither is satisfactory

- No survey of how members of each tradition distribute across the doctrinal questions was found by either.

## 12. Suitability for actual use within FlexCapades

- The production skin is too long for ordinary use but excellent as an advanced layer.

## 13. Self-criticism of the independent version

- Fewer doctrinal fine points; role archetypes are authored rather than documentary.
