# Sexcapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `ce2016c` (`skins/sexcapades.json`, `research/sex-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** 810c450 (OWNER-DIRECTED positions category, NOT blind).
**Existing counterpart:** `sexcapades.json` and its research document on main (read only after the freeze).
**Contamination status:** **Contaminated.** The frozen Sex (ce2016c) is blind. A later positions category was added by owner direction (not blind); this comparison uses the frozen version.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Sex is a very large practice-and-interest inventory (370 topics, 18 categories, 273 give/receive topics, 633 poles, a 654 KB research document); the frozen independent Sex is a small public-position map (consent, law, sexual health, culture; 41 topics, 23 institutional and role archetypes) with no sourced statistics on any pole. They are not competing versions of one skin. Preserve production as the interest inventory; adopt the independent as a separate positions layer only if the owner wants one.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 370 / 18 | 41 / 7 |
| Poles or flanks | 633 | 84 |
| Archetypes | 36 | 23 |
| One-word topic names | 183 | 1 |
| Topics with 'vs.' in the name | 0 | 0 |
| Archetypes at 80+ on more than 3 topics | 29 | 0 |
| Most topics one archetype holds at 80+ | 46 | 3 |
| Topics no archetype holds at 80+ | 186 | 0 |
| Poles no archetype rates 56+ (unheld) | 184 | 1 |
| Poles carrying a statistic with a source | 2 of 730 poles (0%) | 0 of 84 poles (0%) |
| Research document (KB) | 654 | 58 |
| Distinct author-year strings in the research document (crude regex proxy) | 1 | 52 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Intimacy, eroticism, BDSM, power exchange and relational geometries as interests and practices: 18 categories ranging from power exchange (17) and impact and body modification (40) to sex acts (28), positions (9), partner configurations (20) and connection and aftercare (12). Meter 'interest'. Explicit item-level content is not reproduced here.
- **Independent:** Frozen version (ce2016c): intimacy and desire (6), consent and negotiation (6), kink and BDSM (6), power exchange (6), relationship structures (6), sexual health as practice (5), sex in culture (6) as positions people hold on contested questions (consent law, PrEP, sex work law). Meter 'conviction'.
- **Practical consequence:** The two answer different questions: production 'what are you into and how (giving or receiving)?', independent 'what do you think is right or true about consent, law and health?'. Rating them together has little overlap; both include power-exchange and consent topics.

## 3. Academic grounding and construct validity

- Existing: 2 of 730 poles carry a statistic; 1 author-year string in 654 KB. Its research states reasons are grounded in the skin's own texts (a circular grounding; 96 self-referential lines were counted earlier). Since this is an interest inventory, the lack of statistics is less costly than the circularity.
- Independent (frozen): 0 of 84 poles carry a statistic (every Stat line reads 'No reliable statistic found'); 52 author-year strings in 58 KB. Topics such as HPV vaccination and PrEP access could plausibly carry sourced statistics (not checked); the absence is a gap in the independent skin.

## 4. Taxonomy, granularity and rating burden

- Existing: 370 topics, 183 one-word names, 14 near-duplicate pairs, categories up to 47 topics; completing it takes much longer than any other skin, and 186 topics have no archetype at 80+.
- Independent (frozen): 41 topics, 1 one-word name, 6 per category.

## 5. Rating semantics and geometry

- **Existing** uses 10 widget kinds: give_receive 273, single 76, triangle 8, diamond 3, ? 2, heptad-radar 2, star-radar 2, hexad-radar 2, decad-radar 1, linear-sliders 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 39, triangle 2. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.
- Production's 273 give/receive topics (the platform's directional-pair shape) are well matched to sexual practice; the frozen independent skin had none.

## 6. Neutrality and pole wording

- Production descriptions are practice-focused and non-judgemental; topic scope is explicit. Independent topics are contested and charged (kink as disorder, sex work law, consent law).

## 7. Archetypes

- Existing: 36 archetypes by interest role (Sadist, Masochist, Rope Bottom, Rigger, Brat, Dominant, Service Submissive, Exhibitionist, Voyeur and more); 29 over the cap, max 46 topics at 80+.
- Independent (frozen): 23 archetypes by institution and role (WHO sexual health officer, NHS commissioner, Crown prosecutor, sex therapist, kink educator, domestic-abuse campaigner), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: strong self-discovery and compatibility discovery for adults, the purpose of a pairing skin.
- Independent: productive disagreement on policy; little compatibility signal.

## 9. Where the existing skin is superior

- Everything an interest inventory needs: breadth, directionality (give/receive), and role archetypes.

## 10. Where the independent skin is superior

- Policy and health positions; role archetypes outside kink; plainer scale.

## 11. Where neither is satisfactory

- Neither calibrates archetype ratings to survey data on sexual interests.

## 12. Suitability for actual use within FlexCapades

- Production is the one a compatibility product needs; independent is better kept as a separate, optional layer.

## 13. Self-criticism of the independent version

- Zero sourced figures; wrong scope for an interest skin; a later positions category was added by owner direction (not blind).
