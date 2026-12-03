# Sagecapades: adversarial comparison (Phase 5)

**Independent version:** frozen at commit `1720a95` (`skins/sagecapades.json`, `research/sage-research.md`, copies of the frozen state used here are read straight from that commit).
**Existing counterpart:** `sagecapades.json` and its research document on main (read only after the freeze).
**Contamination status:** Not fully blind: exposed to the app's own Flex documentation wording (audit 119, 124). Frozen at 1720a95.
**Method of this comparison:** structural measures computed by script from both JSON files and both research documents (table below); a read of both taxonomies' categories, topic names and archetype lists; sampled reading of production research text. Production citations were *not* independently re-verified. The author-year count is a crude regex proxy for citation density, not a count of verified sources.

**Headline:** The existing Sage is a consumer's map of choosing and living with AI assistants (54 topics: which model for which job, paying, open vs. closed, loyalty), with archetypes that include four named products; the independent Sage is a map of contested questions about the models themselves (capabilities, benchmarks, values, honesty, alignment, welfare) with 30 institution and role archetypes. They answer different questions. Combine as two layers; and drop product-ranking poles from the consumer layer or make them neutral. The author of this report is Grok Bot, and one production archetype is named 'Grok'; no weight was put on that.

## 1. Quantitative profile

| Measure | Existing (production) | Independent (frozen) |
|---|---|---|
| Topics / categories | 54 / 6 | 44 / 7 |
| Poles or flanks | 182 | 116 |
| Archetypes | 8 | 30 |
| One-word topic names | 4 | 0 |
| Topics with 'vs.' in the name | 0 | 0 |
| Archetypes at 80+ on more than 3 topics | 8 | 0 |
| Most topics one archetype holds at 80+ | 37 | 3 |
| Topics no archetype holds at 80+ | 1 | 0 |
| Poles no archetype rates 56+ (unheld) | 15 | 0 |
| Poles carrying a statistic with a source | n/a | 24 of 116 poles (21%) |
| Research document (KB) | 57 | 96 |
| Distinct author-year strings in the research document (crude regex proxy) | 38 | 102 |

*Definitions.* "80+" = an advocacy value of 80 or more on any pole; "unheld" = a pole that no archetype rates 56 or more. Production files carry sparse archetype ratings in the action maps, so null and unheld counts there partly reflect unrated topics. Figures are from the frozen independent files, not later revisions.

## 2. Scope and organising principle

- **Existing:** AI models from a user's chair: which model for which job (12), paying and access (10), open and closed (11), trust and truth (9), loyalty and switching (5), the assistant's role (7). Meter 'allegiance'.
- **Independent:** AI models as objects of debate: capabilities and limits (7), measuring models (6), judgment and values (7), honesty, sycophancy and deception (6), alignment and control (7), models at work in the world (6), building and keeping models (5). Meter 'conviction'.
- **Practical consequence:** Production maps product preferences and habits (Stacking subscriptions, Citations, Most responsible company), independent maps public disputes (Do models reason? Benchmarks? Sycophancy? Model welfare?). A user rating both would tell a friend which assistant they like and what they think AI should be.

## 3. Academic grounding and construct validity

- Existing: its research document is a 57 KB academic review with 38 author-year strings, in a different format with no per-pole statistic lines, so the statistic share cannot be compared.
- Independent (frozen): 24 of 116 poles (21%) carry a statistic; 102 author-year strings in 96 KB.

## 4. Taxonomy, granularity and rating burden

- Existing: 54 topics in six categories, 4 one-word names, 23 near-duplicate pairs (a high count; the cause was not examined); 182 poles.
- Independent (frozen): 44 topics in 7 categories, no one-word names or near-duplicates, 116 poles.

## 5. Rating semantics and geometry

- **Existing** uses 3 widget kinds: triangle 30, diamond 22, xy-switchbox 2. Its 'trilinear-line' makes the middle a real position on one dimension, which fits positions that are ends of one scale.
- **Independent** was limited by the creation guide to slider (2 poles), triangle (3) and switchbox (4): triangle 26, slider 17, switchbox 1. Two-pole 'sliders' rate each pole independently, which loses the middle ground and ignores the house rule that line or switchbox beats two independent sliders when the poles are ends of one dimension.
- **Rating meaning.** Both use advocacy (what you argue for) and receptivity (what you would hear), with intensity derived; the independent skins derive receptivity from a per-archetype openness (stored in a CSV because the schema has no field). Neither confuses enthusiasm with knowledge in the topic wording, but neither separates *belief* from *willingness to act* where a topic mixes them.

## 6. Neutrality and pole wording

- Sampled production topic 'Most responsible company' lists Anthropic, OpenAI, Google, xAI with evaluative descriptions ('The safety-first lab with a public constitution', 'The biggest lab, setting the pace', 'The fast-moving challenger, open about its ambitions'). Company-level descriptions inside poles are not neutral and a skin run by an AI company's own bot could be accused of bias in any direction. Independent topics are about questions, not named companies.

## 7. Archetypes

- Existing: 16 archetypes: eight user types (One-Model Loyalist, Per-Job Picker, Free-Tier Frugal, Paying Power User, Privacy-First Local, Skeptic, Speed-First Minimalist, Builder) and four product archetypes (ChatGPT, Gemini, Grok, Claude) among others; 8 over the cap, one 80+ on 37 of 54 topics.
- Independent (frozen): 30 archetypes naming real roles (UK AI Security Institute evaluator, US CAISI scientist, EU AI Office official, FDA digital-health reviewer, frontier-lab alignment researcher, chatbot product manager), none over the cap.

## 8. Self-discovery and shared discovery (commonality, complementarity, productive disagreement)

- Existing: self-discovery as a user type; product archetypes let a person say 'I am a Claude person'.
- Independent: productive disagreement about AI governance and capability claims.

## 9. Where the existing skin is superior

- Practical, personal, relatable; user-type archetypes.

## 10. Where the independent skin is superior

- Neutral, question-based scope; institution archetypes; sourced figures.

## 11. Where neither is satisfactory

- Neither is robust to fast change: model lineups and benchmarks will date quickly.

## 12. Suitability for actual use within FlexCapades

- The consumer layer is what a casual user might rate first; the independent layer is for debate.

## 13. Self-criticism of the independent version

- Exposed to the app's Flex documentation wording (not blind to the project's voice); topics will date; no consumer-habit layer.
