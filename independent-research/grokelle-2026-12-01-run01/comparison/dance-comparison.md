# Dancecapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `da15f36` (`skins/dancecapades.json`, `research/dance-research.md`, copies of the frozen state used here are read straight from that commit). **Later commits touching it:** dbdb722 (give/receive topics, owner decision after freeze).
**Existing counterpart:** `dancecapades.json` and its research document on main (read only after the freeze).
**Contamination status:** **Post-freeze change.** The frozen Dance (da15f36) has 42 topics. After the freeze, six give/receive topics were added on an owner decision (commit dbdb722; 48 topics now). This comparison uses the frozen version.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Dance is a taste-and-habit inventory of partner-dance styles and the social floor (85 topics, 9 categories, 28 one-word names, 10 archetypes, 31 topics that no archetype holds at 80+); the frozen independent Dance is a map of controversies in partner dance (leading and following, consent and floor culture, judging, ownership). The independent was later extended by owner decision with give/receive topics (dbdb722), which this comparison does not measure. Combine: independent's questions on production's style and floor coverage.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 85 / 9 | 42 / 7 |
| Poles or flanks | 118 | 99 |
| Archetypes | 10 | 27 |
| One-word topic names | 28 | 1 |
| Topics with 'vs.' in the name | 1 | 0 |
| Archetypes at 80+ on more than 3 topics | 9 | 0 |
| Most topics one archetype holds at 80+ | 22 | 3 |
| Topics no archetype holds at 80+ | 31 | 0 |
| Poles no archetype rates 56+ (unheld) | 45 | 0 |
| Poles carrying a statistic with a source | 3 of 111 poles (3%) | 21 of 99 poles (21%) |
| Research document (KB) | 91 | 106 |
| Distinct author-year strings in the research document (crude regex proxy) | 6 | 68 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Partner dance as practice and taste: partnering and connection (13), ballroom (12), swing and blues (7), salsa and club (6), Argentine tango (6), country and folk (7), the social floor (14), music and movement (10), settings and scenes (10). Meter 'groove'.
- **Independent:** Frozen version (da15f36): leading and following (6), consent and floor culture (8), styles, music and lineage (8), learning and teaching (5), competition and judging (7), body, health and sound (4), ownership and money (4). Meter 'practice'.
- **Practical consequence:** Production asks, dance by dance, how much you lead and follow it and how much you like it (Waltz, Viennese Waltz, Two-Step, Line Dancing); independent asks what the scene should do (Who Leads, How to Ask, Judging Systems, Who Owns Lindy Hop). Production does hold some floor-etiquette topics ('Asking someone to dance', 'Declining a dance', 'Rotating partners').

## 3. Academic grounding and construct validity

- Existing: 3 of 111 poles (3%) carry a statistic; 6 author-year strings in 91 KB.
- Independent (frozen): 21 of 99 poles (21%); 68 author-year strings in 106 KB. Dance has few population statistics; the independent skin's figures mostly come from event, membership or competition counts.

## 4. Taxonomy, granularity and rating burden

- Existing: 85 topics, 28 one-word names (dance names such as 'Waltz', 'Salsa'), six near-duplicate pairs; the 118 poles are unevenly spread, with 31 topics no archetype rates at 80+. Because dance names are style choices, the production skin rates style taste.
- Independent (frozen): 42 topics, 1 one-word name, no near-duplicates.

## 5. Rating semantics and geometry

- **Existing** uses 5 widget kinds: give_receive 39, single 31, trilinear-line 9, triangle 5, diamond 1. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): slider 27, triangle 15. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.
- Production is mostly give/receive (39 of 85 topics: Close embrace, Open hold, Waltz, Viennese Waltz, Tango, Foxtrot ... each rated as giving, i.e. leading, and receiving, i.e. following) plus 31 'single' rating topics; the frozen independent version had only sliders and triangles, the gap later filled by owner decision (dbdb722) on production's shape.

## 6. Neutrality and pole wording

- Sampled production topic 'Styling & Embellishment' contrasts 'Clean Minimalist Lines' with 'Expressive Solo Flair' in even terms; its descriptive topic lines for dances are plain and positive.

## 7. Archetypes

- Existing: 10 archetypes (The Waltz Romantic, Savoy-Tradition Lindy Hopper, Milonguero, The Salsa Regular, The Switch, The Competition Dancer, The Wedding Guest, The Wallflower, ...); all over the cap.
- Independent (frozen): 27 archetypes (milonguero, neotango DJ, Mundial organiser, Lindy Hop historian, ...), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: easy to answer and enjoyable; high self-discovery value.
- Independent: more productive disagreement on consent, judging, heritage and ownership.

## 9. Where the existing skin is superior

- Fine coverage of individual dances and settings, each rated as leader and as follower; approachable.

## 10. Where the independent skin is superior

- Controversy and policy coverage; 27 archetypes; some evidence.

## 11. Where neither is satisfactory

- No survey of dancers' views on the contested topics was found by either.

## 12. Suitability for actual use within FlexCapades

- For friend-pairing, the combined skin is best: shared style taste plus shared views on the scene.

## 13. Self-criticism of the independent version

- Frozen version had no give/receive topics and no per-dance taste topics.
