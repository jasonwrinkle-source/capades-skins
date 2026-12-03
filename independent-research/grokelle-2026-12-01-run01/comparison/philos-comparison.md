# Philoscapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/philoscapades.json`, `research/philos-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `philoscapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Philos is a compact, classical canon map (29 topics, 105 poles) with clean, multi-position poles (for example the four-way meta-ethics compass) but only 2 to 3 topics in each of three categories and 6 topics no archetype holds strongly; the independent Philos is larger (45 topics), adds philosophy of religion and applied questions, has 18 archetypes with the cap respected, and has sourced figures on a third of poles. Combine: production's well-formed multi-position topics inside the independent's wider frame.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 29 / 6 | 45 / 7 |
| Poles or flanks | 105 | 119 |
| Archetypes | 8 | 18 |
| One-word topic names | 1 | 1 |
| Topics with 'vs.' in the name | 0 | 0 |
| Archetypes at 80+ on more than 3 topics | 8 | 0 |
| Most topics one archetype holds at 80+ | 13 | 3 |
| Topics no archetype holds at 80+ | 6 | 0 |
| Poles no archetype rates 56+ (unheld) | 21 | 2 |
| Poles carrying a statistic with a source | 3 of 105 poles (3%) | 37 of 119 poles (31%) |
| Research document (KB) | 81 | 96 |
| Distinct author-year strings in the research document (crude regex proxy) | 3 | 227 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Core philosophy: epistemology and truth (8), metaphysics and ontology (8), axiology and normative ethics (5), philosophy of mind (3), existentialism (3), political philosophy and justice (2). Meter 'position'.
- **Independent:** Philosophy by questions people actually ask: reality and being (7), God and ultimate questions (6), knowledge and inquiry (7), right and wrong (6), foundations of morality (7), justice and the state (6), the good life and death (6).
- **Practical consequence:** Production's three small categories (mind, existentialism, politics) are thin; independent gives each area a balanced count, adds philosophy of religion, trolley-style cases and 'how much must we give?' questions. Production's tighter canon framing may suit philosophers better.

## 3. Academic grounding and construct validity

- Existing: 3 of 105 poles (3%) carry a statistic; 3 author-year strings in 81 KB. For a conceptual skin statistics matter less than coverage, the existing research document mentions PhilPapers 5 times and the independent one 39 times (a crude text count, not a check of use).
- Independent: 37 of 119 poles (31%); 227 author-year strings in 96 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 29 topics, one one-word name, six categories of uneven size (8, 8, 5, 3, 3, 2), no near-duplicates.
- Independent: 45 topics in seven categories of 6-7, one one-word name.

## 5. Rating semantics and geometry

- **Existing** uses 7 widget kinds: trilinear-line 10, diamond 7, triangle 6, heptad-radar 2, star-radar 2, octad-radar 1, xy-switchbox 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): triangle 25, slider 18, switchbox 2. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production poles ('Moral Realism', 'Moral Relativism', 'Error Theory', 'Expressivism') are stated plainly and each side is described in its own terms; the independent skin does the same with a Move line. This is the most neutral production skin in the batches read so far, in the samples read.

## 7. Archetypes

- Existing: 8 archetypes by school and type (Empiricism, Rationalism, Pragmatism, Phenomenology, Analytic Naturalist, Existential Humanist, Platonist Contemplative, Skeptic); all 8 over the cap, one is 80+ on 13 of 29 topics; 6 topics have no archetype at 80+.
- Independent: 18 archetypes, none over the cap, including regulator and religious-body roles.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: good for self-discovery of philosophical type.
- Independent: productive disagreement across religious and secular positions and across applied ethics.

## 9. Where the existing skin is superior

- Multi-position poles that capture real theoretical alternatives (four-way meta-ethics, four theories of justice, hedonism / eudaimonism / desire / objective list).
- Existentialist and absurdist material, which independent covers less.

## 10. Where the independent skin is superior

- Wider coverage; philosophy of religion; sourced statistics; cap-compliant archetype set.

## 11. Where neither is satisfactory

- Neither can claim archetype ratings are anchored to survey data; ratings are authored in both.

## 12. Suitability for actual use within FlexCapades

- Independent gives more to talk about with a friend; production gives a sharper classical map.

## 13. Self-criticism of the independent version

- Fewer multi-position poles; philosophy of mind and existentialism are thin.
