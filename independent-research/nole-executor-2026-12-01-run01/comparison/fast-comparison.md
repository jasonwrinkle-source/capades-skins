# Fastcapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/fastcapades.json`, `research/fast-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** 15df8bc (3 topics added to thin categories).
**Existing counterpart:** `fastcapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Fast is a personal fasting-practice map (33 topics, 82 poles, 5 archetypes, a placeholder domain line 'fast.capades.io', 1 author-year string in 91 KB); the independent Fast is broader (religious, medical, protest and public-law fasting, 42 topics, 26 archetypes) and cited on 34 of 110 poles. Combine: keep production's practice voice and topics and graft the independent religious, medical and public blocks.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 33 / 7 | 42 / 7 |
| Poles or flanks | 82 | 110 |
| Archetypes | 5 | 26 |
| One-word topic names | 0 | 0 |
| Topics with 'vs.' in the name | 5 | 0 |
| Archetypes at 80+ on more than 3 topics | 5 | 0 |
| Most topics one archetype holds at 80+ | 19 | 3 |
| Topics no archetype holds at 80+ | 8 | 0 |
| Poles no archetype rates 56+ (unheld) | 27 | 0 |
| Poles carrying a statistic with a source | 5 of 82 poles (6%) | 34 of 110 poles (31%) |
| Research document (KB) | 91 | 87 |
| Distinct author-year strings in the research document (crude regex proxy) | 1 | 94 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Fasting as a personal practice: purpose and meaning (5), what counts as a fast (6), rhythm and protocol (3), the body and the evidence (6), breaking and refeeding (3), the social table (5), interior life and safety (5). Meter 'discipline'.
- **Independent:** Fasting across religion, protest, health and public life: religious fasts (8), fasting unto death and protest (5), the evidence for health (7), metabolic conditions and vulnerable groups (5), how people fast (6), fasting culture and industry (5), fasting in public life (6). Meter 'practice'.
- **Practical consequence:** Production's questions are what a faster decides (dry or water, hold the window, how to break it); independent's are what religion, medicine and law say about fasting (Ramadan with diabetes, VSED, hunger strikes). Overlap: what breaks a fast, dry fasting, intermittent fasting.

## 3. Academic grounding and construct validity

- Existing: 5 of 82 poles (6%) carry a statistic; 1 author-year string in 91 KB. The production research states reasons and has a single author-year string, so claims on autophagy and refeeding cannot be traced from it.
- Independent: 34 of 110 poles (31%); 94 author-year strings in 87 KB, fewer than other skins but with named clinical and religious sources.

## 4. Taxonomy, granularity and rating burden

- Existing: 33 topics, no one-word names, five 'vs.' names, two near-duplicate pairs (for example 'Breaking the fast' and 'Breaking the fast early'); placeholder domain line.
- Independent (frozen): 42 topics, two near-duplicate pairs, no one-word names.

## 5. Rating semantics and geometry

- **Existing** uses 5 widget kinds: xy-switchbox 18, trilinear-line 9, triangle 4, diamond 1, star-radar 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): triangle 24, slider 17, switchbox 1. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production poles ('True Zero-Intake Abstention: Only complete cessation of digestion flips the full metabolic switch', 'Keep Fasts Quiet', 'Openly Share & Normalize') assert health mechanisms as fact in the pole text; the health claims are contested and the poles do not mark them as claims. Independent wording separates a Stat line and a Move line.

## 7. Archetypes

- Existing: 5 archetypes (Metabolic Optimizer, Devotional Ascetic, Ramadan Observer, Circadian Minimalist, Solidarity & Extended-Fast Purist); all over the cap.
- Independent: 26 archetypes (imam, observant Muslim faster, diabetes clinician, Orthodox posek, Jain shravika, hunger striker...), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: good self-discovery on one's own practice.
- Independent: more commonality among religious and secular fasters; productive disagreement on safety and public-law.

## 9. Where the existing skin is superior

- Practice detail (electrolytes, refeeding, circadian window); readable voice.

## 10. Where the independent skin is superior

- Religious, medical and law coverage; sourced evidence; 26 archetypes.

## 11. Where neither is satisfactory

- No survey of fasters' practices beyond the sources the independent research cites was found by either.

## 12. Suitability for actual use within FlexCapades

- Independent provides more places to meet; production helps a practitioner.

## 13. Self-criticism of the independent version

- Light on practice detail; fewer author-year strings than the other independent skins.
