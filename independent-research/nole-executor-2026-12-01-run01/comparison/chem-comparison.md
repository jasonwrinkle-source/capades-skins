# Chemcapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/chemcapades.json`, `research/chem-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** post-freeze rules retrofit in progress by another worker (uncommitted when this was written).
**Existing counterpart:** `chemcapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Chem is a deep practitioner and philosophy-of-chemistry map (76 topics, many insider 'X vs. Y' choices) with almost no statistics; the independent Chem is a lighter map of live public controversies (PFAS, hazard vs. risk, batteries) with verified figures. Neither alone is best: keep the existing conceptual core, add the independent societal block and its evidence.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 76 / 8 | 42 / 6 |
| Poles or flanks | 245 | 93 |
| Archetypes | 13 | 10 |
| One-word topic names | 12 | 1 |
| Topics with 'vs.' in the name | 22 | 0 |
| Archetypes at 80+ on more than 3 topics | 13 | 9 |
| Most topics one archetype holds at 80+ | 55 | 17 |
| Topics no archetype holds at 80+ | 2 | 8 |
| Poles no archetype rates 56+ (unheld) | 20 | 9 |
| Poles carrying a statistic with a source | 9 of 245 poles (4%) | 25 of 93 poles (27%) |
| Research document (KB) | 169 | 49 |
| Distinct author-year strings in the research document (crude regex proxy) | 13 | 41 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Chemistry as an intellectual discipline: ontology of bonds, molecules and elements (9), periodic system (4), epistemology and modelling (13), sub-disciplinary cultures (17), ethics and safety (7), kinetics and emergence (7), codification and pedagogy (8), materials and drug discovery (11). Positions are mostly about how chemists think and which school of method they belong to.
- **Independent:** Chemistry as a field in public life: what chemistry is (7), how chemists know (7), making molecules (7), safety, health and environment (8: burden of proof, hazard vs. risk, PFAS, animal testing), energy and resources (6), chemistry and society (7).
- **Practical consequence:** A chemist rating the existing skin learns where they sit among methodological tribes; a layperson or policy reader has little to rate. The independent skin gives non-chemists real handles (PFAS, plastics, batteries) but under-covers the disciplinary core: no separate treatment of aromaticity, catalysis modes, flow versus batch, or the periodic table's edges beyond two topics.

## 3. Academic grounding and construct validity

- Existing: its research cites few outside works; of its poles, 9 of 245 carry a statistic and these are textbook-style constants (Avogadro constant, CRC Handbook values, plastics production) rather than population or survey figures. Its section 6 names traditions (Lavoisier, Bader, Scerri, Anastas and Warner) without per-pole citations, so a reader cannot trace a given pole to a text.
- Independent: 25 of 93 poles carry a dated, sourced statistic and each pole carries reasons, a 'Stat' line and a 'Move' line (what would change a holder's mind), with a verified-source list at the end; but the research is thinner on theory (49 KB against 169 KB), and the figures were verified at build time only against the open web, not against paywalled databases.
- Neither separates empirical findings from interpretation cleanly in the pole lines. The existing skin's philosophical topics (Is the bond real?) are properly framed as interpretive; the independent skin does the same but with less depth.

## 4. Taxonomy, granularity and rating burden

- Existing: 76 topics with 12 one-word names ('Control', 'Assembly', 'Lab risk') that say little out of context and 22 'X vs. Y' names; some pairs of topics ask nearly the same thing ('Chemistry's identity', 'The Core Mission of Chemistry', 'Chemistry's purpose' inside one 17-topic category). Rating burden is high: 245 poles.
- Independent: 42 topics, 93 poles, topic names that read as questions; at 7 topics per category the structure is regular but sometimes forced to fit, and it omits whole sub-fields the existing skin covers (kinetics, supramolecular and systems chemistry, protecting groups, catalysis modes).
- Practical consequence: a first-time user can finish the independent skin in one sitting; the existing skin needs sessions and rewards only people who already know the vocabulary.

## 5. Rating semantics and geometry

- **Existing** uses 13 widget kinds: trilinear-line 39, triangle 10, star-radar 5, single 4, quad-compass 4, diamond 3, hexad-radar 2, trilinear-sliders 2, xy-switchbox 2, quad-sliders 2, heptad-radar 1, give_receive 1, linear-sliders 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 34, triangle 7, switchbox 1. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production pole texts read as advocates' own statements, which suits stance maps, but some wording is loaded ('bizarre', 'exotic designer polymers won't fix global waste infrastructure' in the plastics topic). In the independent skin pole texts were written to be neutral and each carries reasons and a 'Move' line, but a few societal topics (Burden of Proof, PFAS Response) are policy-adjacent and could still read as tilted.

## 7. Archetypes

- Existing: 13 position-named archetypes (e.g. 'Retrosynthetic Total Synthesis Architect'). One archetype is at 80+ on as many as 55 of the 76 topics, and 13 archetypes exceed 3 topics at 80+, so archetypes show almost no contrast: most strong views are held by most archetypes.
- Independent (frozen): 10 archetypes, built before the central-holder cap, so it had the same flaw (one archetype at 80+ on 17 topics; 9 over the cap). A post-freeze retrofit by another worker is in progress; this comparison reads the frozen state. Institutional archetypes (IUPAC, REACH, OPCW) came only in the retrofit and are not in the frozen version.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: strong on self-discovery of one's chemical philosophy (reductionist, emergentist, realist); weaker on commonality across subfields because most topics are internal to one subfield.
- Independent: more productive for productive disagreement between chemists and the public (precaution, PFAS, animal testing), and for commonality with policy actors.

## 9. Where the existing skin is superior

- Depth and coverage of the discipline's conceptual questions (ontology, periodic table, mechanism, aromaticity, catalysis modes).
- Richer geometry choices (compass, radar and line widgets) for genuinely multi-way questions.
- Larger set of archetypes tied to sub-disciplines (analytical, materials, medicinal, polymer, ultrafast).

## 10. Where the independent skin is superior

- Verified, dated statistics on a quarter of poles against under 4% in production.
- Societal and regulatory topics (PFAS, hazard vs. risk, animal testing, batteries, aerosols, patents, chemists in policy); no production topic name mentions PFAS, hazard or animal testing.
- Plainer topic names and a manageable length.

## 11. Where neither is satisfactory

- No survey of how chemists actually distribute across these positions was found by either; population statistics for the philosophical topics are absent.
- Neither tests whether the archetypes' ratings match real chemists; both are authored.
- The frozen independent Chem also breaks the central-holder cap, so neither has archetypes that discriminate well.

## 12. Suitability for actual use within FlexCapades

- Production is closer to a research instrument for practising chemists; the independent skin is closer to a public-facing discussion map. FlexCapades pairs people, so a skin both a chemist and a policy-minded friend can rate is more useful than one only specialists can finish.

## 13. Self-criticism of the independent version

- Too thin on the discipline's core; two-pole sliders used for ends of one dimension; early archetypes broke the cap; no sub-field topics where chemists differ most.
