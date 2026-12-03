# Praxicapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/praxicapades.json`, `research/praxi-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `praxicapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Praxi is a very large (75 topics, 225 poles) practitioner's map of applied-mathematics method and values, with 32 'X vs. Y' topics and one archetype at 80+ on 72 of them; the independent Praxi is half the size, has the cap respected, and covers AI, fairness and public-life mathematics with sourced figures (44 of 87 poles). Combine: production's modelling and method depth with the independent AI, public-life and evidence blocks.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 75 / 6 | 42 / 6 |
| Poles or flanks | 225 | 87 |
| Archetypes | 13 | 15 |
| One-word topic names | 13 | 1 |
| Topics with 'vs.' in the name | 32 | 0 |
| Archetypes at 80+ on more than 3 topics | 13 | 0 |
| Most topics one archetype holds at 80+ | 72 | 3 |
| Topics no archetype holds at 80+ | 0 | 3 |
| Poles no archetype rates 56+ (unheld) | 13 | 1 |
| Poles carrying a statistic with a source | 6 of 225 poles (3%) | 44 of 87 poles (51%) |
| Research document (KB) | 158 | 70 |
| Distinct author-year strings in the research document (crude regex proxy) | 62 | 276 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Applied mathematics from the practitioner's chair: the art of modelling (13), computation and method (12), domains and arenas (11), uncertainty and data (18), rigour and validation (12), the applied life (9). Meter label 'practice'.
- **Independent:** Applied mathematics and its public stakes: statistics and evidence (7), modelling practice (7), numerics and optimisation (7), mathematics and AI (7), mathematics in public life (7: census privacy, gerrymandering, voting), profession, industry and education (7).
- **Practical consequence:** Production asks 'which kind of applied mathematician are you?'; independent asks 'what should applied mathematics do and be trusted for?'. They share statistics and modelling methodology. Production has one fairness topic ('Algorithmic Fairness, Accountability & Weapons of Math Destruction') and control topics ('Classical Optimal Control & MPC vs. Reinforcement Learning'); independent has fairness, AI-benchmark, census-privacy and voting topics, and no control-theory topic.

## 3. Academic grounding and construct validity

- Existing: 6 of 225 poles (3%) carry a statistic; 62 distinct author-year strings in 158 KB, the highest production count in this batch (it cites Levins' trilemma and similar).
- Independent: 44 of 87 poles (51%) carry a statistic, 276 author-year strings in 70 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 13 one-word names, 32 'vs.' names (the most in the batch), two near-duplicate pairs, and 225 poles to rate; the 'Uncertainty & Data' category holds 18 topics.
- Independent: 42 topics in six equal categories of seven, 87 poles, one one-word name.

## 5. Rating semantics and geometry

- **Existing** uses 8 widget kinds: trilinear-line 51, triangle 7, diamond 6, single 5, linear-sliders 2, star-radar 2, hexad-radar 1, xy-switchbox 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 40, triangle 1, switchbox 1. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production topic 'Mechanism Design & Social Choice Paradoxes' states the first pole as 'Taking … Seriously', i.e. a pole written from the advocate's angle with an implied 'hard engineering constraint'; poles such as 'The Interdisciplinary Bridge' double as identity labels. Independent poles are plainer, though Bayesian vs. frequentist is partisan in either skin.

## 7. Archetypes

- Existing: 13 archetypes, all over the cap; one is 80+ on 72 of 75 topics, so almost every stance is shared. Archetypes such as 'The Bayesian' and 'The Frequentist' are recognisable and well chosen.
- Independent: 15 archetypes, none over the cap (max 3).

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: self-discovery within the modelling and uncertainty debates; strong archetype names.
- Independent: commonality with ML, civic and policy audiences; productive disagreement on fairness definitions and significance thresholds.

## 9. Where the existing skin is superior

- Modelling philosophy (Levins' trilemma, predictive vs. explanatory) and uncertainty taxonomy.
- Archetype names that practitioners recognise.
- Computational-architecture topics.

## 10. Where the independent skin is superior

- Sourced statistics on half of poles against 3%.
- More AI, privacy and voting topics (production has one fairness topic and no topic named for privacy or voting).
- Cap-compliant archetypes and manageable size.

## 11. Where neither is satisfactory

- Neither includes a survey of how applied mathematicians divide on Bayesian vs. frequentist beyond the occasional journal poll.

## 12. Suitability for actual use within FlexCapades

- The independent skin is easier to complete and more likely to produce pair matches across fields; production adds depth for modellers.

## 13. Self-criticism of the independent version

- Thin on method taxonomy (no control-theory or spatial-statistics topic, both of which production has); may overweight statistics versus other applied mathematics.
