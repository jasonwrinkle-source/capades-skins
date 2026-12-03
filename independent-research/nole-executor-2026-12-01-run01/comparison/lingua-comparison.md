# Linguacapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/linguacapades.json`, `research/lingua-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `linguacapades.json` and its research document on main (read only after the freeze).
**Contamination status:** None beyond the shared baseline in PROVENANCE: built from the three guides and the open web; no production file was opened before the freeze.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** Lingua is a near-peer comparison: both have about 40 topics and 90 poles, but production has only 5 archetypes and a placeholder domain line ('lingua.capades.io'), while the independent skin has 17 archetypes (including institutional roles) and sourced evidence on 30 of 90 poles. Preserve production's sharp topic voice, replace its archetype set with the independent one, and adopt the independent evidence.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 40 / 7 | 42 / 6 |
| Poles or flanks | 90 | 90 |
| Archetypes | 5 | 17 |
| One-word topic names | 9 | 1 |
| Topics with 'vs.' in the name | 1 | 0 |
| Archetypes at 80+ on more than 3 topics | 5 | 0 |
| Most topics one archetype holds at 80+ | 19 | 3 |
| Topics no archetype holds at 80+ | 14 | 0 |
| Poles no archetype rates 56+ (unheld) | 25 | 0 |
| Poles carrying a statistic with a source | 7 of 90 poles (8%) | 30 of 90 poles (33%) |
| Research document (KB) | 117 | 84 |
| Distinct author-year strings in the research document (crude regex proxy) | 5 | 307 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Language topics at the lay-and-linguist boundary: rules and standards (7), dialect and identity (4), language and thought (5), the world's tongues (8), writing and script (5), words in motion (5), learning and machines (6). Meter 'sensibility'.
- **Independent:** Language and linguistics: language, mind and origins (7), meaning, grammar and theory (7), correctness and change (7), language policy and rights (7), translation and technology (7), identity, power and speech (7). Meter 'usage'.
- **Practical consequence:** Overlap is high (prescriptivism, endangered languages, translation, Sapir-Whorf, dialects). Production adds writing and script, emoji, and learning methods (immersion vs. grammar-first); independent adds language models, accent discrimination, slurs and official-language policy.

## 3. Academic grounding and construct validity

- Existing: 7 of 90 poles (8%) carry a statistic; 5 author-year strings in 117 KB.
- Independent: 30 of 90 poles (33%); 307 author-year strings in 84 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 9 one-word names, 7 categories (4 to 8 topics); the domain field of the JSON reads 'lingua.capades.io', a placeholder rather than a description.
- Independent: 42 topics in 6 equal categories; one one-word name.

## 5. Rating semantics and geometry

- **Existing** uses 5 widget kinds: trilinear-line 14, linear-sliders 13, triangle 8, xy-switchbox 4, monopole-slider 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 36, triangle 6. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Production poles are in an engaging voice ('Drown usefully' for immersion; 'A flattening' for machine translation) that reads as slightly tilted; independent wording is plainer but its topics on slurs and identity-first language are politically charged.

## 7. Archetypes

- Existing: 5 archetypes for 40 topics, all over the cap; one is 80+ on 19; coarse.
- Independent: 17 archetypes, none over the cap (max 3), including a dictionary editor, language-academy member and national language-policy officer.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: easy to answer; good for self-discovery.
- Independent: wider for commonality between linguists, teachers, translators and policy people.

## 9. Where the existing skin is superior

- Readable, vivid topics; a three-pole structure on many topics gives a real middle position ('Both, in turn').

## 10. Where the independent skin is superior

- Sourced statistics, 17 archetypes, policy and technology topics, no placeholder text.

## 11. Where neither is satisfactory

- No survey of linguists' or the public's views on the contested topics was found by either; both have bilingualism and sign-language topics.

## 12. Suitability for actual use within FlexCapades

- Production is ready to use but its 5 archetypes limit pairing.

## 13. Self-criticism of the independent version

- Less playful voice; two-pole sliders where production uses a three-point line.
