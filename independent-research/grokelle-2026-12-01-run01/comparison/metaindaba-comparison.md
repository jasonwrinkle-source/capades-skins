# Meta-Indabacapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `d5d3297` (`skins/metaindabacapades.json`, `research/metaindaba-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `metaindabacapades.json` and its research document on main (read only after the freeze).
**Contamination status:** Not fully blind: exposed to the app's Indaba framing (audit 128). Production Meta-Indaba was built from another AI research package; only its document headers were read.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Meta-Indaba is a 57-topic, 13-category abstract map of the Indaba practice itself (difference, recognition, covenant, technology, founding authorship) apparently built from another AI package; the independent is a practical map of how meetings decide and end (consensus, facilitation, seats, dissent, traditions) with 26 institution and tradition archetypes. They overlap on dialogue ethics and conflict. Combine; both treat the Indaba concept. Independent Meta-Indaba is not fully blind.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 57 / 13 | 41 / 7 |
| Poles or flanks | 114 | 87 |
| Archetypes | 8 | 26 |
| One-word topic names | 44 | 0 |
| Topics with 'vs.' in the name | 0 | 0 |
| Archetypes at 80+ on more than 3 topics | 7 | 0 |
| Most topics one archetype holds at 80+ | 20 | 3 |
| Topics no archetype holds at 80+ | 3 | 0 |
| Poles no archetype rates 56+ (unheld) | 2 | 0 |
| Poles carrying a statistic with a source | n/a | 12 of 87 poles (14%) |
| Research document (KB) | 9 | 69 |
| Distinct author-year strings in the research document (crude regex proxy) | 2 | 68 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** The Indaba itself, as abstract values: experience of difference (3), recognition (4), discovery (3), identity and belonging (4), intellectual affection (3), openness and conviction (4), shared possibilities (4), dialogue ethics (4), covenant (5), boundaries and stakes (4), founding authorship (4), technology (7), community examination (8). Meter 'conviction'.
- **Independent:** How meetings run and end: consensus, consent or majority (6), facilitation and process (6), who gets a seat (6), dissent and the minority (6), traditions of meeting (6), conflict and mediation (5), how meetings end (6).
- **Practical consequence:** Production asks what an Indaba should value; independent asks how a meeting should be run. They would produce complementary profiles: values and procedure.

## 3. Academic grounding and construct validity

- Existing: a 9 KB review document with 2 author-year strings; I read only its headers. It is not in per-pole format.
- Independent (frozen): 12 of 87 poles (14%) carry a statistic; 68 author-year strings in 69 KB; the weakest evidence share among the four skins in this batch, since few meeting practices have measured outcomes.

## 4. Taxonomy, granularity and rating burden

- Existing: 57 topics in 13 categories of 3 to 8 each; 44 one-word names; 114 poles. Many categories are too small to browse.
- Independent: 41 topics, 7 categories of 5-6, no one-word names.

## 5. Rating semantics and geometry

- **Existing** uses 1 widget kinds: xy-switchbox 57. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 36, triangle 5. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production poles are abstract and symmetric ('Content and manner distinction' vs. 'Contextual impact'); they require interpretation but avoid loaded words. The independent skin uses named practices, which risks appearing to endorse them (Quaker discernment, Ubuntu).

## 7. Archetypes

- Existing: 8 archetypes (Critical examiner, Dialogical explorer, Tradition-centred participant, Autonomy-centred participant, Recognition-centred participant, Agonistic participant, Practical collaborator, Mediation skeptic); 7 over the cap.
- Independent: 26 archetypes naming real bodies and roles (COP presidency negotiator, WTO council chair, IETF working-group chair, Quaker clerk, IPCC plenary officer, traditional council elder), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: self-discovery about one's stance toward the Indaba concept.
- Independent: commonality and productive disagreement among people who run meetings.

## 9. Where the existing skin is superior

- Abstract coverage of recognition, covenant and founding authorship; direct fit to the project.

## 10. Where the independent skin is superior

- Concrete decision-process questions; role archetypes with real examples; a plain structure.

## 11. Where neither is satisfactory

- Neither tests the Indaba against measured meeting outcomes.

## 12. Suitability for actual use within FlexCapades

- Both together give values and process.

## 13. Self-criticism of the independent version

- Exposed to the app's Indaba framing; evidence is thin.
