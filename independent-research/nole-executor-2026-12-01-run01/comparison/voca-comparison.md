# Vocacapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/vocacapades.json`, `research/voca-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `vocacapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Voca is a compact personal work-values map (34 topics, 101 poles) with real middle positions (8 of 101 poles carry a statistic); the independent Voca is broader (44 topics: pay, unions, DEI, AI at work, careers) with 27 archetypes and 36 of 99 poles sourced. Combine: keep production's personal-values core and add the independent labour-policy and fairness blocks.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 34 / 6 | 44 / 7 |
| Poles or flanks | 101 | 99 |
| Archetypes | 7 | 27 |
| One-word topic names | 13 | 3 |
| Topics with 'vs.' in the name | 4 | 0 |
| Archetypes at 80+ on more than 3 topics | 7 | 0 |
| Most topics one archetype holds at 80+ | 24 | 3 |
| Topics no archetype holds at 80+ | 3 | 0 |
| Poles no archetype rates 56+ (unheld) | 7 | 0 |
| Poles carrying a statistic with a source | 8 of 101 poles (8%) | 36 of 99 poles (36%) |
| Research document (KB) | 68 | 86 |
| Distinct author-year strings in the research document (crude regex proxy) | 17 | 102 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Work and vocation as personal orientation: purpose and meaning (4), effort and ambition (5), place and mode (6), structure and authority (7), reward and security (7), identity and boundaries (5). Meter 'inclination'. File is vocapades.json.
- **Independent:** Work as vocation and policy: meaning and calling (6), careers and training (7), time, place and health at work (6), pay and contracts (7), voice and power (6), fairness and inclusion (6), machines and the future of work (6). Meter 'conviction'.
- **Practical consequence:** Production helps individuals place their work values; independent covers contested workplace issues (pay transparency, unions, DEI programmes, algorithmic hiring). They overlap on calling, remote work and hours.

## 3. Academic grounding and construct validity

- Existing: 8 of 101 poles (8%) carry a statistic; 17 author-year strings in 68 KB.
- Independent (frozen): 36 of 99 poles (36%); 102 author-year strings in 86 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 13 one-word names ('Structure', 'Effort', 'Drive'), two near-duplicate pairs, 6 categories of 4-7.
- Independent (frozen): 3 one-word names, no near-duplicates, 7 categories of 6-7.

## 5. Rating semantics and geometry

- **Existing** uses 7 widget kinds: trilinear-line 22, triangle 5, xy-switchbox 2, linear-sliders 2, diamond 1, star-radar 1, hexad-radar 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 33, triangle 11. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production topics 'Structure' (Hierarchical / Hybrid / Flat) and 'Compensation Risk' (Security / Balanced / Upside) are neutral and short. 'Sacrifice for the mission' is worded so that 'Wasteful' reads as a harsh label.

## 7. Archetypes

- Existing: 7 archetypes (Calling, Ambitious Climber, Security Seeker, Balance Keeper, Master Craftsman, Entrepreneurial Founder, Free-Agent Portfolio); all over the cap, one 80+ on 24 of 34.
- Independent (frozen): 27 archetypes with roles such as vocational chaplain, school careers adviser, master electrician, none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: strong self-discovery of work values.
- Independent: productive disagreement on pay, unions and inclusion; commonality across careers.

## 9. Where the existing skin is superior

- Concise personal-values core; three-position poles with clear middles.

## 10. Where the independent skin is superior

- Labour-policy and fairness coverage; archetype breadth; sourced figures.

## 11. Where neither is satisfactory

- No survey of workers' views on the contested topics was found by either.

## 12. Suitability for actual use within FlexCapades

- Production is quick to rate; independent offers more places to disagree.

## 13. Self-criticism of the independent version

- Frozen version has no retirement topic, which production has (its closest is 'Career Breaks').
