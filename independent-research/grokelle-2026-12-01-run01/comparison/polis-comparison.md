# Poliscapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/poliscapades.json`, `research/polis-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** 810c450 (tie rule).
**Existing counterpart:** `poliscapades.json` and its research document on main (read only after the freeze).
**Contamination status:** **Contaminated.** The creation guide's worked politics example was seen before the run (audit item 108), so the independent Polis is not fully blind.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Polis is a 111-topic, 333-pole US-centred political-economy map whose 51 archetypes are largely US party platforms by election year (Democratic and Republican, 2000-2024); the independent Polis is a 44-topic multi-jurisdiction map (elections, courts, speech, crime, taxes, borders, war) with 35 institutional and voter archetypes. Combine: production's depth on the economy and democracy with independent's international scope and cap-compliant archetypes. Independent was not fully blind (the guide's worked politics example was seen).

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 111 / 8 | 44 / 7 |
| Poles or flanks | 333 | 99 |
| Archetypes | 51 | 35 |
| One-word topic names | 19 | 2 |
| Topics with 'vs.' in the name | 2 | 0 |
| Archetypes at 80+ on more than 3 topics | 51 | 0 |
| Most topics one archetype holds at 80+ | 82 | 3 |
| Topics no archetype holds at 80+ | 2 | 0 |
| Poles no archetype rates 56+ (unheld) | 25 | 0 |
| Poles carrying a statistic with a source | 20 of 327 poles (6%) | 4 of 99 poles (4%) |
| Research document (KB) | 171 | 80 |
| Distinct author-year strings in the research document (crude regex proxy) | 42 | 93 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Political economy, civic allocation and governance: the economy (24), health and care (7), climate, energy and environment (9), immigration and borders (7), democracy and government (26), rights and freedoms (18), education and culture (6), foreign policy and defence (14). Meter 'conviction'.
- **Independent:** Politics, law and public policy in several jurisdictions: elections and representation (6), courts and constitutions (6), speech, protest and personal liberty (5), crime and justice (6), taxes, trade and welfare (7), borders, nations and history (7), war, peace and the planet (7).
- **Practical consequence:** Production topic names are US-specific (Medicare, Sanctuary cities, Prescription drug prices); independent includes non-US questions (European Convention, compulsory voting, Australian and UN roles). Both include immigration, speech and taxation topics.

## 3. Academic grounding and construct validity

- Existing: 20 of 327 poles (6%) carry a statistic; 42 author-year strings in 171 KB. Party platforms are primary sources for archetype positions.
- Independent (frozen): only 4 of 99 poles (4%) carry a statistic; 93 author-year strings in 80 KB. This is a weakness: the independent Polis is the least statistically sourced of the skins compared so far.

## 4. Taxonomy, granularity and rating burden

- Existing: 19 one-word names, 2 'vs.' names, 1 near-duplicate pair; two categories of 24 and 26 topics.
- Independent: 2 one-word names, 7 categories of 5-7.

## 5. Rating semantics and geometry

- **Existing** uses 11 widget kinds: trilinear-line 83, triangle 5, linear-sliders 5, xy-switchbox 4, single 4, diamond 2, star-radar 2, hexad-radar 2, heptad-radar 2, quad-compass 1, quad-sliders 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 33, triangle 11. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production topics use three-position poles with a middle option ('Incentivize', 'Accommodation', 'Light-touch guardrails'), mostly neutral, though some poles repeat the label as the description ('Leave it to employers: leave it to employers.'). Gun control, hate speech and immigration are charged in both skins.

## 7. Archetypes

- Existing: 51 archetypes, mostly party platforms (a Democratic Party platform archetype plus editions for 2020, 2016, 2012, 2008, 2004 and 2000, with the same pattern for the Republican platform), all over the cap, one 80+ on 82 of 111 topics. The edition-by-edition platforms are documentary and checkable but are one party's drift over time rather than distinct constituencies.
- Independent: 35 archetypes (voter types and institutions such as the Australian Electoral Official, Council of Europe Lawyer, UN Human Rights Officer, IMF Economist), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: strong for US users locating themselves relative to party positions.
- Independent: more productive disagreement across jurisdictions and institutions.

## 9. Where the existing skin is superior

- Depth on the economy and democracy; documentary party-platform archetypes; US specifics (health, immigration, rights); more poles with statistics.

## 10. Where the independent skin is superior

- International and constitutional coverage; cap-compliant, institution-based archetypes.

## 11. Where neither is satisfactory

- No survey of voters' views was used by either to calibrate archetype ratings.

## 12. Suitability for actual use within FlexCapades

- For a US-only audience production is nearer to what users expect; for a global audience the independent frame is needed.

## 13. Self-criticism of the independent version

- Very thin statistics; US specifics are under-covered; contaminated by the guide's worked example.
