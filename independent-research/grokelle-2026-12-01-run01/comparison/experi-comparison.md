# Expericapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/expericapades.json`, `research/experi-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `expericapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Experi is a lab-culture and instrument-craft map (73 topics, many 'X vs. Y' insider choices); the independent Experi is built on live empirical disputes (muon g-2, wide binaries, distance ladder) with the best evidence density in the batch (41 of 86 poles with sourced figures). Combine: keep production's instrument and lab-life depth, adopt the independent open-questions block and evidence.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 73 / 6 | 42 / 6 |
| Poles or flanks | 219 | 86 |
| Archetypes | 11 | 13 |
| One-word topic names | 15 | 0 |
| Topics with 'vs.' in the name | 24 | 0 |
| Archetypes at 80+ on more than 3 topics | 11 | 10 |
| Most topics one archetype holds at 80+ | 51 | 9 |
| Topics no archetype holds at 80+ | 2 | 10 |
| Poles no archetype rates 56+ (unheld) | 15 | 4 |
| Poles carrying a statistic with a source | 8 of 219 poles (4%) | 41 of 86 poles (48%) |
| Research document (KB) | 153 | 61 |
| Distinct author-year strings in the research document (crude regex proxy) | 7 | 189 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Experimental physics as a craft and a culture: mission and discovery strategy (19), detectors and instruments (20), data, noise and discovery standards (11), environment and extremes (4), data analysis and openness (6), the experimental life (13). Meter label is 'experience'.
- **Independent:** Experimental physics as evidence and institutions: evidence and discovery (7), open questions under test (8), instruments and scale (7), data and integrity (6), labs, funding and society (7), careers (7). Meter 'conviction'.
- **Practical consequence:** Production is the better inventory of what an experimentalist's days and instrument choices look like; the independent skin better engages the public controversies that bring non-experimentalists in. Production's category 'Environment & Extremes' has only 4 topics and independent's categories are all 6-8.

## 3. Academic grounding and construct validity

- Existing: 8 of 219 poles carry a statistic (6 with year), 7 distinct author-year strings in a 153 KB document: thin sourcing for a skin about evidence.
- Independent: 41 of 86 poles (48%) carry a sourced number with a year; 189 author-year strings in 61 KB. The figures were checked at build time against the open web.

## 4. Taxonomy, granularity and rating burden

- Existing: 15 one-word names, 24 'vs.' names, two near-duplicate pairs; 219 poles.
- Independent: no one-word names, 86 poles.

## 5. Rating semantics and geometry

- **Existing** uses 8 widget kinds: trilinear-line 50, triangle 6, quad-compass 4, linear-sliders 4, diamond 4, single 3, hexad-radar 1, xy-switchbox 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 40, triangle 2. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Both treat 'discovery standards' with named stances. The independent open-questions topics each give two or three positions on live disputes; the muon g-2 and wide-binary topics risk reading as tied to a currently unfolding result and may age quickly.

## 7. Archetypes

- Existing: 11 archetypes, all exceed the cap and one is 80+ on 51 of 73 topics.
- Independent (frozen): 13 archetypes, 10 over the cap (max 9); 10 topics with no archetype at 80+. Post-freeze retrofit by another worker, not read here.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: good self-discovery as a type of experimentalist.
- Independent: productive disagreement between theorists and experimentalists on interpretation of anomalies, and between public and private funding.

## 9. Where the existing skin is superior

- Depth on instruments, detection modalities and extreme environments.
- Lab-culture topics (credit, lab role, theorist relationship).
- Archetypes tied to detector and platform types.

## 10. Where the independent skin is superior

- Evidence density: about 48% of poles against 4%.
- Live open questions, facilities, funding and careers.
- Plain topic names.

## 11. Where neither is satisfactory

- Neither separates what is measured from what is claimed in anomaly topics beyond the wording.
- No survey of experimentalists' views on blinding or openness found.

## 12. Suitability for actual use within FlexCapades

- Production serves practitioners; independent serves a mixed audience.

## 13. Self-criticism of the independent version

- Short on instrument craft; open-question topics may date; frozen archetypes break the cap.
