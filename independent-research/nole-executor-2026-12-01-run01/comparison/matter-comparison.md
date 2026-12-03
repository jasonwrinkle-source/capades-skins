# Mattercapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/mattercapades.json`, `research/matter-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `mattercapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Matter is an applied-physics philosophy and technology map (72 topics, energy and quantum technology blocks); the independent Matter is built around specific materials and industry questions (room-temperature superconductivity, chips policy, proton therapy) and is the only skin in this batch that already respects the central-holder cap. Combine: production's broad frame with independent's concrete, evidenced topics.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 72 / 6 | 42 / 6 |
| Poles or flanks | 216 | 87 |
| Archetypes | 16 | 15 |
| One-word topic names | 18 | 0 |
| Topics with 'vs.' in the name | 18 | 0 |
| Archetypes at 80+ on more than 3 topics | 16 | 0 |
| Most topics one archetype holds at 80+ | 61 | 3 |
| Topics no archetype holds at 80+ | 0 | 4 |
| Poles no archetype rates 56+ (unheld) | 16 | 1 |
| Poles carrying a statistic with a source | 19 of 216 poles (9%) | 54 of 87 poles (62%) |
| Research document (KB) | 157 | 65 |
| Distinct author-year strings in the research document (crude regex proxy) | 44 | 256 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Applied physics: philosophy and strategy (12), domains and scale (9), quantum technology and hardware (12), energy, power and clean technology (14), materials and fabrication (15), life and medicine (10).
- **Independent:** Applied physics: quantum and correlated materials (7), materials discovery and supply (7), semiconductors and photonics (7), energy technologies (7), medical and radiation physics (6), industry, translation and facilities (8).
- **Practical consequence:** Production leans toward a taxonomy of technology areas and strategies (e.g. nuclear, renewables, fusion); independent poses concrete questions inside them. They overlap on energy and medicine.

## 3. Academic grounding and construct validity

- Existing: 19 of 216 poles carry a statistic (9%); 44 author-year strings in 157 KB.
- Independent: 54 of 87 poles (62%) carry a sourced number, the highest evidence density in the batch; 256 author-year strings in 65 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 18 one-word names, 18 'vs.' names, 4 near-duplicate pairs; 216 poles.
- Independent: no one-word names, 87 poles.

## 5. Rating semantics and geometry

- **Existing** uses 7 widget kinds: trilinear-line 49, triangle 7, single 6, star-radar 4, diamond 3, linear-sliders 2, hexad-radar 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 40, switchbox 1, triangle 1. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Production archetypes 'The Nuclear Advocate', 'The Renewables Advocate' and 'The Fusion Optimist' are named for a position; independent archetypes are named for fields. Energy topics are charged in both and need careful pole wording.

## 7. Archetypes

- Existing: 16 archetypes, all over the cap; one is 80+ on 61 of 72 topics.
- Independent: 15 archetypes, none over the cap (max 3), four topics without any 80+ holder: the only skin of the first six that meets the cap rule.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: self-discovery as a technology advocate or pragmatist.
- Independent: productive disagreement across industry, academia and policy.

## 9. Where the existing skin is superior

- Breadth over technology domains and scales.
- Quantum-technology and life-science topic coverage.
- Position-named archetypes for energy debates.

## 10. Where the independent skin is superior

- Evidence density: 62% against 9%.
- Concrete, answerable topic questions; cap-compliant archetypes.
- Supply-chain, policy and translation topics.

## 11. Where neither is satisfactory

- No survey of applied physicists' views on the contested topics was found by either.

## 12. Suitability for actual use within FlexCapades

- Independent is better for pairing; production gives a catalogue of sectors.

## 13. Self-criticism of the independent version

- Less breadth across sectors; may over-rely on topical items that will date.
