# Simulcapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/simulcapades.json`, `research/simul-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `simulcapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Simul is the stronger epistemology-of-simulation and method map (80 topics, trust and error as its own category); the independent Simul is topical (ML surrogates, climate models, export controls) and far better evidenced (33 of 87 poles vs. 5 of 237). Combine: production's epistemology and method base with independent's ML, climate and policy categories.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 80 / 6 | 42 / 6 |
| Poles or flanks | 237 | 87 |
| Archetypes | 16 | 14 |
| One-word topic names | 18 | 0 |
| Topics with 'vs.' in the name | 24 | 0 |
| Archetypes at 80+ on more than 3 topics | 16 | 6 |
| Most topics one archetype holds at 80+ | 64 | 10 |
| Topics no archetype holds at 80+ | 1 | 3 |
| Poles no archetype rates 56+ (unheld) | 8 | 1 |
| Poles carrying a statistic with a source | 5 of 237 poles (2%) | 33 of 87 poles (38%) |
| Research document (KB) | 169 | 72 |
| Distinct author-year strings in the research document (crude regex proxy) | 21 | 213 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Computational physics as a way of knowing: the epistemology of simulation (16), methods (18), scale, discretisation and time (13), the machine and the code (13), trust, error and reproducibility (11), the computational life (9). Meter label is 'stance'.
- **Independent:** Computational physics in use: trusting simulations (8), first principles at scale (6), machine learning in simulation (7), climate, plasma and the cosmos (7), software, hardware and energy (7), institutions and policy (7).
- **Practical consequence:** Production asks what a simulation is and how to trust it, and independent asks what to do with simulations in climate, AI and policy. A user of both sees little overlap except the verification-and-validation questions.

## 3. Academic grounding and construct validity

- Existing: 5 of 237 poles carry a statistic (2%), 21 author-year strings in 169 KB.
- Independent: 33 of 87 poles (38%), 213 author-year strings in 72 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 18 one-word names, 24 'vs.' names, no near-duplicates; the largest skin in the batch at 237 poles.
- Independent: no one-word names, 87 poles, and one near-duplicate pair.

## 5. Rating semantics and geometry

- **Existing** uses 7 widget kinds: trilinear-line 54, triangle 10, diamond 5, linear-sliders 4, single 3, star-radar 2, xy-switchbox 2. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 39, triangle 3. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Production names like 'The Simulation Optimist' and 'The Simulation Skeptic' pre-load the stance; the independent archetypes are field-specific persons.

## 7. Archetypes

- Existing: 16 archetypes, all over the cap; one is 80+ on 64 of 80 topics, the highest in the batch, meaning that archetype holds almost every strong stance.
- Independent (frozen): 14, six over the cap (max 10); retrofit by another worker not read here.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: self-discovery on the epistemology axes.
- Independent: connects computational physicists with climate and AI audiences.

## 9. Where the existing skin is superior

- Epistemology of simulation, a real philosophical map.
- Methods, discretisation, hardware and code topics.
- Trust, error and reproducibility as a full category.

## 10. Where the independent skin is superior

- Sourced statistics on 38% of poles.
- ML, climate, weapons-simulation and export-control topics.
- Plain names and smaller size.

## 11. Where neither is satisfactory

- No survey of computational physicists' views on trust in simulation was found by either.

## 12. Suitability for actual use within FlexCapades

- Production is the more complete instrument for computational physicists.

## 13. Self-criticism of the independent version

- Thin on epistemology and method; frozen archetypes break the cap.
