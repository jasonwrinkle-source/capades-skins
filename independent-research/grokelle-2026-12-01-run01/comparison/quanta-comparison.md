# Quantacapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/quantacapades.json`, `research/quanta-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** 810c450 (tie rule).
**Existing counterpart:** `quantacapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** Both build a map of theoretical physics; the existing one is bigger (70 topics, 15 interpretation- and programme-named archetypes) and richer on fine-tuning and symmetry, the independent one adds the community and method questions with sourced figures. Combine: keep production's interpretation and quantum-gravity core, graft in the independent Method and Community blocks and evidence.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 70 / 6 | 42 / 6 |
| Poles or flanks | 221 | 86 |
| Archetypes | 15 | 12 |
| One-word topic names | 14 | 6 |
| Topics with 'vs.' in the name | 13 | 0 |
| Archetypes at 80+ on more than 3 topics | 15 | 10 |
| Most topics one archetype holds at 80+ | 42 | 11 |
| Topics no archetype holds at 80+ | 3 | 7 |
| Poles no archetype rates 56+ (unheld) | 20 | 4 |
| Poles carrying a statistic with a source | 18 of 221 poles (8%) | 28 of 86 poles (33%) |
| Research document (KB) | 160 | 70 |
| Distinct author-year strings in the research document (crude regex proxy) | 33 | 272 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Theoretical physics as a blackboard discipline: foundations and interpretation (14), quantum gravity and spacetime (14), cosmology (11), emergence and information (8), symmetry and fine-tuning (14), the theorist's life (9). Meter label is 'understanding'.
- **Independent:** Theoretical physics and how the field judges its own theories: interpreting the quantum (7), spacetime and gravity (8), cosmology and origins (7), particles and unification (6), method and evidence (7), the physics community (7). Meter label is 'conviction'.
- **Practical consequence:** Production gives a quantum-foundations specialist more to differentiate on; the independent skin gives a wider public (and science-policy readers) topics like big or small science, preprints, and the dominance of string theory. The two share about the same four-block physics core.

## 3. Academic grounding and construct validity

- Existing: 18 of 221 poles carry a statistic (8%), mostly physical constants and experimental bounds; 33 distinct author-year strings in a 160 KB research document.
- Independent: 28 of 86 poles (33%) carry a statistic; 272 distinct author-year strings in 70 KB. Citation density is much higher in the independent research, but its theory coverage is thinner (about 44% of production's length).
- Neither includes survey data on how physicists actually distribute across interpretations beyond the commonly quoted conference polls; the independent skin uses those polls where they exist and says so.

## 4. Taxonomy, granularity and rating burden

- Existing: 14 one-word topic names and 13 with 'vs.', three near-duplicate pairs; 221 poles to rate. Two categories with 14 topics each are too large for browsing.
- Independent: 6 one-word names, one near-duplicate, 86 poles; category sizes 6-8 are even.

## 5. Rating semantics and geometry

- **Existing** uses 8 widget kinds: trilinear-line 39, diamond 11, triangle 6, linear-sliders 5, star-radar 3, single 3, hexad-radar 2, xy-switchbox 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 40, triangle 2. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production topic 'Dark energy' has a middle pole ('Slowly dynamical') and neutral pole language; the independent skin was written to the same standard and adds a 'Move' line. Interpretation topics are inherently partisan in both.

## 7. Archetypes

- Existing: 15 archetypes named for interpretations and research programmes (Copenhagen, Many-Worlds, De Broglie-Bohm, QBism, GRW, RQM, string-holographic); all 15 exceed the cap, and one holds 80+ on 42 of 70 topics.
- Independent (frozen): 12 archetypes, 10 over the cap (max 11 topics at 80+); a post-freeze retrofit by another worker adds institutional archetypes and a cap, not read here.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: excellent for self-discovery among foundations camps.
- Independent: more commonality with experimentalists and the public; productive disagreement on prioritisation, funding and what counts as testable.

## 9. Where the existing skin is superior

- Interpretation and quantum-gravity depth, with archetypes drawn from named programmes.
- Symmetry and fine-tuning is a full category of 14 topics.
- More topics on the structure of theories (emergence, information).

## 10. Where the independent skin is superior

- One third of poles carry sourced numbers against about 8%.
- Method, testability and community topics (preprints, big or small science, string theory's dominance).
- Shorter, with plain topic names.

## 11. Where neither is satisfactory

- Neither provides a reproducible method for placing archetype ratings; both are authored.
- Neither covers applied or phenomenological bridging to experimentalists in depth.

## 12. Suitability for actual use within FlexCapades

- For pairing, the production core gives foundations specialists a precise map; the independent additions give a route for others to join.

## 13. Self-criticism of the independent version

- Fine-tuning and symmetry are thin; frozen archetypes break the cap; two-pole sliders for single dimensions.
