# Biocapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/biocapades.json`, `research/bio-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** 15df8bc (QA: stale pointers).
**Existing counterpart:** `biocapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** Bio is the closest match in the batch: the existing Bio is the best-sourced production skin read so far (31 of 102 poles carry a statistic) and has a clear 8-category structure, though with only 6 archetypes; the independent Bio has 15 archetypes, more governance and profession topics, and similar evidence density (37 of 84). Combine: keep production's life-question structure and add the independent governance and profession blocks, with its wider archetype set.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 46 / 8 | 42 / 6 |
| Poles or flanks | 102 | 84 |
| Archetypes | 6 | 15 |
| One-word topic names | 6 | 2 |
| Topics with 'vs.' in the name | 2 | 0 |
| Archetypes at 80+ on more than 3 topics | 6 | 1 |
| Most topics one archetype holds at 80+ | 29 | 4 |
| Topics no archetype holds at 80+ | 11 | 2 |
| Poles no archetype rates 56+ (unheld) | 13 | 0 |
| Poles carrying a statistic with a source | 31 of 102 poles (30%) | 37 of 84 poles (44%) |
| Research document (KB) | 119 | 64 |
| Distinct author-year strings in the research document (crude regex proxy) | 7 | 248 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Life as a subject: what counts as alive (5), evolution's engine (10), genes and inheritance (4), minds and behaviour (4), cell, body and ageing (6), editing life (7), deep time and ecology (6), life elsewhere (4). Meter 'perspective'.
- **Independent:** Life sciences as a field: evolutionary theory (7), genes and genomes (7), biomedicine and the nature of life (7), ecology, conservation and agriculture (7), governing the life sciences (7), profession, publishing and the public (7).
- **Practical consequence:** Both cover evolution, gene editing and ecology; production adds origin-of-life and 'life elsewhere' topics, independent adds biomedicine controversies (amyloid hypothesis, ageing as a disease), research governance and publishing, which production lacks.

## 3. Academic grounding and construct validity

- Existing: 31 of 102 poles (30%) carry a statistic, the highest evidence density of any production skin in this batch; only 7 author-year strings in 119 KB suggests figures are given without full citations.
- Independent: 37 of 84 poles (44%), 248 author-year strings in 64 KB.
- The production skin's own research document cites few named works per figure; whether those figures are right was not re-verified.

## 4. Taxonomy, granularity and rating burden

- Existing: 46 topics in 8 categories (4 to 10 topics), 6 one-word names, 3 near-duplicate pairs, 102 poles.
- Independent: 42 topics in 6 equal categories, 2 one-word names, 84 poles.

## 5. Rating semantics and geometry

- **Existing** uses 6 widget kinds: linear-sliders 17, xy-switchbox 11, trilinear-line 8, triangle 5, monopole-slider 4, diamond 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 42. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production poles are vivid but loaded: 'Xenophobia in green' against 'Ecological harm' on invasive species, 'a costume, not the species' on de-extinction, 'a prejudice with a clipboard' in the topic question itself. Independent wording is plainer.

## 7. Archetypes

- Existing: only 6 archetypes for 46 topics (all over the cap; one is 80+ on 29), too few to separate the field.
- Independent: 15 archetypes with one over the cap (max 4 topics). Later commit 15df8bc fixed stale pointers only.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: good self-discovery on evolutionary philosophy, weaker on commonality across sub-fields.
- Independent: connects biologists with clinicians, regulators and ethicists.

## 9. Where the existing skin is superior

- Origin of life, life elsewhere, minds and behaviour; sharper evolutionary-philosophy topics (selection units, adaptationism, extended synthesis).
- Strong evidence density for a skin of its size.

## 10. Where the independent skin is superior

- Research governance and publishing topics (no production topic name mentions peer review or publishing), biomedicine controversies; broader and more neutral archetype set; similar evidence density.

## 11. Where neither is satisfactory

- No survey of how biologists divide on the contested topics was found by either.

## 12. Suitability for actual use within FlexCapades

- With only 6 archetypes, production produces coarse matches; independent's 15 allow finer pairing.

## 13. Self-criticism of the independent version

- No origin-of-life or astrobiology; one archetype slightly over the cap.
