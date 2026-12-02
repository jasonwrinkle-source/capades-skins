# Theoricapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/theoricapades.json`, `research/theori-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** 810c450 (tie rule); post-freeze rules retrofit in progress by another worker.
**Existing counterpart:** `theoricapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Theori maps the philosophy and territory of pure mathematics in unusual depth (21 branch-specific topics) but is unreadable to non-mathematicians; the independent Theori is accessible, adds machines, education and the profession, and has verified figures. Combine: production's foundations and branches as an advanced layer, independent's accessible core and evidence on top.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 74 / 6 | 42 / 7 |
| Poles or flanks | 212 | 88 |
| Archetypes | 18 | 11 |
| One-word topic names | 16 | 3 |
| Topics with 'vs.' in the name | 22 | 0 |
| Archetypes at 80+ on more than 3 topics | 18 | 11 |
| Most topics one archetype holds at 80+ | 47 | 17 |
| Topics no archetype holds at 80+ | 0 | 2 |
| Poles no archetype rates 56+ (unheld) | 8 | 6 |
| Poles carrying a statistic with a source | 7 of 212 poles (3%) | 13 of 88 poles (15%) |
| Research document (KB) | 154 | 46 |
| Distinct author-year strings in the research document (crude regex proxy) | 17 | 58 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Pure and theoretical mathematics for mathematicians: foundations and ontology (14), method and style (11), branches and territory (21, e.g. 'Archimedean Real/Complex vs. p-Adic & Non-Archimedean Worlds'), proof and verification (10), beauty and reality (8), the mathematical life (10).
- **Independent:** Mathematics as a human enterprise: what mathematics is (7), foundations and axioms (7), proof and knowledge (7), how it is done (6), machines and mathematics (4), the profession (6), learning mathematics (5).
- **Practical consequence:** A working mathematician can place themselves finely in the existing skin, but a curious non-mathematician cannot answer 'Soft Functional Analysis vs. Hard Harmonic & PDE Analysis'. The independent skin lets teachers, students and engineers take part, but gives research mathematicians little to differentiate on in branches.

## 3. Academic grounding and construct validity

- Existing: 7 of 212 poles carry a statistic; research names mathematicians and schools (Hilbert, Grothendieck, Woodin, Hamkins) but few verifiable sources per pole.
- Independent: 13 of 88 poles carry a statistic (an example is the Fields Medal age limit); each pole carries reasons, a Stat line and a Move line, and sources are listed with a tick for those verified at build time. The independent version cites less on pure theory than a mathematician would want.

## 4. Taxonomy, granularity and rating burden

- Existing: 74 topics, 16 one-word names ('Foundations', 'Mathematics', 'Purpose', 'Method') and near-duplicates (for instance 'Foundations of Mathematics' and 'Foundations'); branch topics are written as two-sided insider choices.
- Independent: 42 topics with a clear sequence from philosophy to practice; but the branch landscape is absent.
- Rating burden: 212 poles against 88.

## 5. Rating semantics and geometry

- **Existing** uses 8 widget kinds: trilinear-line 49, linear-sliders 9, diamond 5, single 5, triangle 3, hexad-radar 1, star-radar 1, xy-switchbox 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 38, triangle 4. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Existing pole texts sometimes carry evaluative words ('bizarre ultrametric geometry'); the independent texts were written to be neutral, with reasons and a Move line per pole, but the AI and ethics topics are contested and may still read as leaning.

## 7. Archetypes

- Existing: 18 archetypes, a good mix of philosophical schools (Formalism, Platonism, Logicism) and person-types (Erdos-Gowers Problem-Solver); every archetype is 80+ on many topics (up to 47) and 18 exceed the cap, so they blur together.
- Independent (frozen): 11 archetypes before retrofit (17 now), max 17 topics at 80+ per archetype; includes institutional archetypes (IMU prize committee, Clay Institute, national curriculum) only after retrofit.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: strong self-discovery along the philosophy-of-mathematics axes; the school archetypes give recognisable names.
- Independent: adds commonality with educators and the public, and a productive disagreement over AI proof, credit and the Fields age limit.

## 9. Where the existing skin is superior

- Richest map of foundations and of schools (set-theoretic universe vs. multiverse, reverse mathematics, Godel).
- Archetypes named for real schools and people give users something to recognise.
- Covers branch-level taste, which research mathematicians care about.

## 10. Where the independent skin is superior

- Accessible to non-specialists and teachers.
- A four-topic Machines category (AI proving, training for the AI era, credit for machine contributions, and one more) where production has one AI topic ('AI & Automated Theorem Proving in Pure Math'), plus education and profession topics with sourced facts.
- Fewer, plainer topics and a statistics-with-sources field on about 15% of poles.

## 11. Where neither is satisfactory

- No survey of mathematicians' foundational views was found by either; the best known (Bourbaki-style or philosophical) are anecdotal.
- Both lack topics on mathematics outside Western tradition beyond one ethnomathematics archetype in the independent skin.

## 12. Suitability for actual use within FlexCapades

- For FlexCapades pairing, a two-layer skin works best: a short core everyone can rate and a branch layer for research mathematicians.

## 13. Self-criticism of the independent version

- No branch-level topics; theory depth thin; frozen archetypes broke the cap; two-pole sliders for one-dimensional questions.
