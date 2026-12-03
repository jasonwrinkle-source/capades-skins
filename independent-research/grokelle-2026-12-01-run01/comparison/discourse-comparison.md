# Discoursecapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `0b80f9c` (`skins/discoursecapades.json`, `research/discourse-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `discoursecapades.json` and its research document on main (read only after the freeze).
**Contamination status:** Not fully blind: exposed to the app's Indaba wording (audit 124). Production Discourse was built from another AI research package; only the document headers were read and nothing from that package was used.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Discourse is a compact, abstract, two-pole map of how a community should talk and decide (51 topics, 8 even categories, philosophically named archetypes such as Nyaya-based 'Critical disputant'), apparently built from another AI research package; the independent Discourse is a concrete map of rhetoric, argument, civility and public debate (44 topics, 30 institutional archetypes). They address different subjects (dialogue ethics for a community vs. the practice of public argument). Combine only if the owner wants both; the existing is the better fit to the project's own Indaba purpose. Independent Discourse is not fully blind.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 51 / 8 | 44 / 7 |
| Poles or flanks | 105 | 110 |
| Archetypes | 12 | 30 |
| One-word topic names | 30 | 0 |
| Topics with 'vs.' in the name | 0 | 0 |
| Archetypes at 80+ on more than 3 topics | 11 | 0 |
| Most topics one archetype holds at 80+ | 17 | 3 |
| Topics no archetype holds at 80+ | 2 | 0 |
| Poles no archetype rates 56+ (unheld) | 0 | 0 |
| Poles carrying a statistic with a source | n/a | 37 of 110 poles (34%) |
| Research document (KB) | 7 | 93 |
| Distinct author-year strings in the research document (crude regex proxy) | 2 | 99 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** Dialogue and community: purpose (6), knowledge (6), expression (6), power (6), decisions (6), membership (6), relationships (6), conflict (9). Meter 'commitment'. The 7 KB academic review reads as an overview of an abstract scheme.
- **Independent:** Rhetoric, argument and public discussion: persuasion and rhetoric (7), the craft of argument (6), debate as a format (7), civility, tone and calling out (7), facts, corrections and truth-telling (6), deliberation across divides (6), discussion in institutions and online (5). Meter 'conviction'.
- **Practical consequence:** Production asks what a community owes its members in conversation (Civility, Care, Plural institutions) in abstract terms; independent asks concrete practices (steelman, call out or call in, comment sections). They overlap on civility and conflict.

## 3. Academic grounding and construct validity

- Existing: its research is a 7 KB review document with 2 author-year strings and no per-pole statistics; I read only its headers. Its provenance as a build from another AI package was noted in the header and was not used as input.
- Independent (frozen): 37 of 110 poles (34%) carry a statistic; 99 author-year strings in 93 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 51 topics, 30 one-word names ('Civility', 'Care', 'Admission'), 8 categories of 6 (and one of 9), 105 poles.
- Independent (frozen): 44 topics, no one-word names, 110 poles.

## 5. Rating semantics and geometry

- **Existing** uses 2 widget kinds: xy-switchbox 48, triangle 3. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): triangle 22, slider 22. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production poles are short and symmetric ('Restraint: require considerate delivery' / 'Candor: protect direct criticism despite discomfort'), a strength. Independent poles are fuller but the topic questions are phrased as questions inviting a yes-no ('Is Civility a Duty?'), which can read as leading.

## 7. Archetypes

- Existing: 12 archetypes named for philosophical traditions (Critical disputant, Public reason deliberator, Agonistic democrat, Constitutional pluralist, Consensual accommodator, Hermeneutic traditionalist, Relational steward, Inclusion-centred critic, Polycentric experimentalist, Associational liberal, Restorative practitioner...); 11 over the cap, one 80+ on 17 topics.
- Independent: 30 archetypes naming institutions and roles (BBC editorial standards adviser, IFCN fact-checker, university free-expression officer, debate commission official), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: strong at helping a person find their stance on community norms.
- Independent: productive disagreement on public-discussion practices.

## 9. Where the existing skin is superior

- Elegant, even structure; symmetric short poles; philosophically coherent archetypes.

## 10. Where the independent skin is superior

- Concrete practices; role archetypes; sourced figures; plain topic names.

## 11. Where neither is satisfactory

- Neither calibrates its archetypes to data.

## 12. Suitability for actual use within FlexCapades

- The existing skin fits the project's own purpose (shared discovery) more directly.

## 13. Self-criticism of the independent version

- Exposed to the app's Indaba wording; may over-lean to debate formats.
