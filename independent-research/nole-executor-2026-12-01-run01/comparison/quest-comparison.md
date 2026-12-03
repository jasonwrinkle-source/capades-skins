# Questcapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/questcapades.json`, `research/quest-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** dbdb722 (give/receive topics, owner decision after freeze).
**Existing counterpart:** `questcapades.json` and its research document on main (read only after the freeze).
**Contamination status:** **Post-freeze change.** The frozen Quest (da15f36) has 44 topics. After the freeze, six give/receive topics were added on an owner decision (commit dbdb722; 50 topics now). This comparison uses the frozen version.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Quest is a table-habits and taste inventory for tabletop roleplaying (82 topics, 8 categories, 28 give/receive and 33 single-rating topics, 12 archetypes including three named characters); the frozen independent Quest is a map of controversies in the hobby (X-Card, AI art, paid GMs, open licences) with 27 archetypes. The independent was later extended by owner decision with six give/receive topics (dbdb722), which this comparison does not measure. Combine: production's style, genre and table topics with the independent controversies and archetypes.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 82 / 8 | 44 / 7 |
| Poles or flanks | 110 | 98 |
| Archetypes | 12 | 27 |
| One-word topic names | 12 | 3 |
| Topics with 'vs.' in the name | 4 | 0 |
| Archetypes at 80+ on more than 3 topics | 12 | 0 |
| Most topics one archetype holds at 80+ | 32 | 3 |
| Topics no archetype holds at 80+ | 21 | 0 |
| Poles no archetype rates 56+ (unheld) | 32 | 0 |
| Poles carrying a statistic with a source | 2 of 112 poles (2%) | 16 of 98 poles (16%) |
| Research document (KB) | 95 | 98 |
| Distinct author-year strings in the research document (crude regex proxy) | 4 | 59 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Tabletop roleplay as practice and taste: your seat at the table (8), systems and weight (10), genres and settings (12), dice, death and danger (10), story and character (13), combat and challenge (10), the table itself (13), formats and fandom (6). Meter 'fun'.
- **Independent:** Frozen version (da15f36): the table and the GM (6), rules and play styles (7), campaigns and formats (5), safety and table culture (8), actual play and publishing (7), AI, representation and access (6), money and where we play (5). Meter 'practice'.
- **Practical consequence:** Production asks what you like and how you play (High Fantasy, Boss Fights, Session zero, Phones at the table); independent asks what the hobby should do (AI at the table, paid GMs, content warnings, open licences). The two share dice honesty, session zero and safety tools.

## 3. Academic grounding and construct validity

- Existing: 2 of 112 poles (2%) carry a statistic; 4 author-year strings in 95 KB.
- Independent (frozen): 16 of 98 poles (16%); 59 author-year strings in 98 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 12 one-word names, 4 'vs.' names, 1 near-duplicate pair; 21 topics have no archetype at 80+, a sign that many topics are pure taste topics.
- Independent (frozen): 3 one-word names, 1 near-duplicate pair; categories of 5-8.

## 5. Rating semantics and geometry

- **Existing** uses 5 widget kinds: single 33, give_receive 28, xy-switchbox 9, trilinear-line 7, triangle 5. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 34, triangle 10. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.
- Production uses 28 give/receive topics (for example running and playing); the frozen independent version had none, which was filled after the freeze by owner decision (dbdb722).

## 6. Neutrality and pole wording

- Sampled production poles ('Fudge to save the story' / 'Fudge only to avert disaster' / 'Let them fall') are plainly worded with a real middle; several production topic lines are jokes ('The true final boss of every campaign: five adults, one calendar'), which is charming but not neutral.

## 7. Archetypes

- Existing: 12 archetypes (The Forever GM, The Method Actor, The Rules Lawyer, The Min-Maxer, The Loot Goblin, The Lore Keeper, The Quiet Newcomer, The One-Shot Wanderer, three named persons Maren, Theo, Priya, The Old-School Dungeon Delver); all over the cap, one 80+ on 32 topics.
- Independent (frozen): 27 archetypes including roles in publishing (indie zine designer, third-party 5e publisher), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: playful self-discovery, easy to answer.
- Independent: productive disagreement on AI, safety tools, money and licences.

## 9. Where the existing skin is superior

- Genres, settings, combat and character-creation taste; humour and approachability; give/receive coverage of the player and GM seats.

## 10. Where the independent skin is superior

- Controversy and policy coverage (AI, safety culture, licences, paid GMs); 27 archetypes; roles from publishing and organised play.

## 11. Where neither is satisfactory

- No survey of the hobby's audience is used by either to calibrate archetype ratings.

## 12. Suitability for actual use within FlexCapades

- For friend-pairing, taste and controversy matter together; the combined skin gives both.

## 13. Self-criticism of the independent version

- Frozen version had no taste topics (genres, combat) and no give/receive topics; archetypes are authored rather than data-derived.
