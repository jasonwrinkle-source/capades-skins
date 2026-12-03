# Consolidated report: Phase 7 and findings across all skins

Researcher: **Grok Bot (Nole)**. Written 2026-12-02. Branch `independent-research/nole-run01`, draft PR #6. Nothing in production, app code or main was touched; nothing was merged or deployed.

**Read this first: what this report is and is not.**

- The commission text says 22 domains. The repository holds **25** production skin files (it includes Flex, Discourse and Meta-Indaba). All 25 were compared. I did not establish why the numbers differ.
- The independent side of every comparison is the **frozen** version (see MANIFEST.md for SHAs), not later revisions. Nine independent skins are not fully blind (see PHASE0-ADDENDUM.md and each comparison's header).
- The existing side was read by **structural measures computed by script** (topic, pole and archetype counts; regex counts of statistics and author-year strings) and by **reading each skin's outline and a sample of poles**. I did **not** read all 4,644 production poles, and I did **not** re-verify production citations. Every "existing skin lacks X" statement in the comparison files rests on topic names, category lists and samples, and could be wrong where a topic is named differently.
- The measures are crude. "Statistic carried" is a regex over the research document's per-pole `Stat` or `Statistic` lines. "Author-year strings" is a rough regex count and not a count of verified citations.
- Comparison and synthesis files are one reader's judgement. Layer assignments in the syntheses now record the owner decisions below; production was not changed.

## Resolved owner decisions (2026-12-02)

These were the four blocking decisions in section 6. All four are now closed. Syntheses were updated to match; production skins were not changed.

1. **Both layers.** Each skin has a **stance map** (what you hold to be true, right or wise) and an **inventory layer** (what you do, prefer or practise). What feeds each layer is set out in `comparison/<skin>-synthesis.md`.
2. **Nous.** Levin-centred, but with mainstream interpretations and surrounding topics too. Keep the Levin core, and restore the frozen independent mainstream map (`da15f36`), including the 28 topics dropped in the later redo, on the same stance map — not as a rival skin.
3. **Flex and Meta-Indaba as skins.** This update treats both as remaining skins and gives each a stance map and an inventory layer. I did not receive separate wording for this decision beyond the instruction that all four blocking decisions are now closed.
4. **Sex positions layer.** Yes. A physical-positions preference layer (for example missionary, cowgirl) sits alongside the existing interest inventory. Rate each position as a personal preference, in neutral wording. Seed it from the ordinary physical-position topics already in production (69, Cowgirl, Doggystyle, Missionary, Reverse cowgirl, Spooning, Standing Sex); move Queening and Gorean Slave Positions into the broader interest inventory. Under the catalog-wide both-layers rule, the frozen independent policy topics feed a stance map; that was not the wording of this decision.

**Spec and platform implications of both layers.**

- Each skin is two products, and they should be ratable separately — otherwise the burden roughly doubles (production already has 1,850 topics).
- The layers want different widgets: inventory often uses give/receive or a single preference rating; stance uses multi-pole lines, triangles and compasses. Meters may also differ (conviction vs. interest, taste or practice).
- The schema and the creation guides need a layer field, or two documents per skin, and a rule for how archetypes are shared or split across layers.
- Pairing must say whether matches use stance, inventory, or both.
- Core-versus-advanced is a second axis; do not conflate it with stance-versus-inventory.
- Some domains have little existing inventory material (see below). Building those inventories needs new work, or the inventory layer will be thin.
- Sex's physical-positions layer needs a plain preference shape and a neutrality check on wording.
- Nous is one stance map with a Levin centre and a mainstream block, plus only a thin practice inventory.

**Where two layers fit poorly.** Natural splits: Aesth, Dance, Quest, Fast, Voca, Tech, Sage, Sex (interest inventory plus physical positions), Flex (usage vs. design), and reasonably Experi, Simul, Praxi, Lingua, Dharma. Awkward or poor, because both versions are almost entirely stance maps and the inventory would have to be newly built or stretched from method topics: **Quanta, Bio, Philos, Polis, Discourse**, and to a lesser extent Chem, Theori, Matter, Fores and Nous. Sex's policy stance map is a third kind of thing and is the weaker of its three pieces (unsourced at freeze).

**Interest inventory layers built (post-comparison synthesis, 2026-12-02).** For the poor-fit skins above, inventory layers were built from scratch in `comparison/inventory/`. They use the platform format: meter `interest`, plain-affinity `single` topics, and archetype samples. These files are not frozen independent work. Each topic asks how much you enjoy doing, following or visiting something, not whether you agree. Each topic names a real activity or source, and no statistics are used. Archetype ratings are authored by rule, and glyphs are not drawn. The id prefixes (topics from 5001, categories from c51) and the `<skin>capades-inventory` names are proposals. Counts and validation results are in MANIFEST. Batch 1 (Quanta, Bio, Philos, Polis, Discourse) has 24–28 topics per skin. Batch 2 (Chem, Theori, Matter, Fores, Nous) is lighter, at 18 topics per skin. All ten files validate with 0 failures under `comparison/inventory/validate_inventory.py`.


## 1. Findings across all 25 skins (computed)

| Measure | Existing (production), 25 skins | Independent (frozen), 25 skins |
|---|---|---|
| Topics | 1,850 | 1,067 |
| Poles or flanks | 4,644 | 2,442 |
| Archetypes | 367 | 531 |
| One-word topic names | 527 (28% of topics) | 27 (2.5%) |
| Archetypes at 80+ on more than 3 topics ("over the cap") | 354 of 367; all archetypes are over in 19 of the 25 skins | 47 of 531; all within the cap in 19 skins; the over-cap ones are in Chem (9), Theori (11), Quanta (10), Experi (10), Simul (6), Bio (1) |
| Topics no archetype holds at 80+ | 327 (Sex 186, Dance 31, Quest 21, the rest few) | 39 |
| Poles with a sourced statistic | 228 of 4,330 parseable poles (5%), 22 skins | 762 of 2,442 (31%), 25 skins |
| Research documents (KB) | 3,448 | 2,032 |

Caveats. The cap rule (an archetype 80+ on at most three topics) came from the creation guide that governed the independent work; production skins were presumably not built under it, so "over the cap" measures distance from that rule and is not a defect by production's own standard. Production action maps carry sparse archetype ratings, so null counts there partly reflect unrated topics.

**Verdicts from the 25 syntheses.** The original combine/preserve counts (combine 21, preserve existing 2, preserve independent 1, owner decision first 1) are historical. All 25 syntheses now follow the owner rule of both layers; see the resolved decisions above and each synthesis.

**A warning about my own verdicts.** Twenty-one of 25 recommendations say "combine". The commission warns that synthesis is not necessarily better than either original. Two causes make "combine" the easy answer: the two sides often cover different parts of a domain (the scopes differ more than the quality does), and I may be inclined to find something to keep on each side. The combines I trust least are those where the scopes barely overlap (Sage, Sex, Dance, Quest, Flex, Meta-Indaba): there the honest finding is "two different skins", and "combine" may mean "keep both as separate layers or separate skins". The combines I trust most are where scopes overlap and one side clearly has a strength the other lacks (Chem, Lingua, Fores, Fast).

### Per-skin headline (details in `comparison/<skin>-comparison.md` and `-synthesis.md`)

| Skin | Headline | Verdict | Flag |
|---|---|---|---|
| Chem | Existing is a deep disciplinary map with few statistics; independent is a lighter public-controversy map with sourced figures | Combine, existing base | Retrofit by another worker (db5695f), not measured here |
| Theori | Existing maps branches and foundations for mathematicians; independent is accessible and adds machines and education | Combine, independent core plus advanced layer | Retrofit by another worker (db5695f), not measured here |
| Quanta | Existing is bigger and richer on symmetry and fine-tuning; independent adds method and community with sourced figures | Combine | Retrofit by another worker (db5695f), not measured here |
| Experi | Existing is lab-culture and instruments; independent is live disputes with the best evidence density in its batch | Combine | Retrofit by another worker (db5695f), not measured here |
| Simul | Existing is the stronger epistemology; independent is topical and far better evidenced | Combine | |
| Matter | Independent is cap-compliant and 62% sourced; existing is broader across sectors | Preserve independent base | |
| Praxi | Existing is large (225 poles, 32 'X vs. Y' names); independent covers AI and public life | Combine | |
| Bio | Closest match; existing is well sourced (30%) but has 6 archetypes | Combine, existing categories | |
| Aesth | Existing is a taste inventory; independent is philosophy and policy | Combine as two layers | |
| Lingua | Near-equal scope; existing has 5 archetypes and a placeholder domain line | Combine, existing topics, independent archetypes | |
| Nous | Existing is Levin-centred; frozen independent is a mainstream map | Resolved: Levin-centred plus mainstream (including 28 dropped topics) | Later redo was directed, not blind |
| Philos | Existing is compact with well-formed multi-position topics; independent is wider | Combine | |
| Dharma | Similar coverage; existing has tradition archetypes, independent has evidence | Combine | |
| Fores | Existing uses 58 creeds as archetypes and 118 doctrinal topics; independent is a cross-tradition core | Combine as two layers | |
| Fast | Existing is a personal practice map; independent adds religious, medical and legal fasting | Combine | |
| Dance | Existing is a per-dance give/receive inventory; frozen independent is a controversy map | Combine | Post-freeze give/receive topics (dbdb722) |
| Quest | Same split as Dance | Combine | Post-freeze give/receive topics (dbdb722) |
| Voca | Existing is a compact work-values core; independent adds labour policy | Combine | |
| Tech | Existing is personal life with ideology archetypes; independent is policy | Combine | |
| Polis | Existing is US-centred with 51 platform archetypes; independent is multi-jurisdiction with only 4% sourced | Combine | Not fully blind (guide example) |
| Sex | Existing is a 370-topic interest inventory; frozen independent is a small positions map with zero sourced figures | Resolved: interest inventory plus physical-positions preference layer; stance from independent policy topics | Not blind after freeze (positions category) |
| Sage | Existing is a consumer's map with product archetypes; independent is about models as objects of debate | Combine as two layers | Not fully blind |
| Discourse | Existing is compact, abstract and fits the project's purpose; independent is concrete rhetoric | Preserve existing | Not fully blind |
| Meta-Indaba | Existing is abstract values; independent is meeting procedure | Two layers (values stance, procedure inventory); remains a skin | Not fully blind |
| Flex | Existing is first-person app features; independent is design questions | Two layers (usage inventory, design stance); remains a skin | Not blind (owner order) |

## 2. Recurring methodological weaknesses

**In the existing catalog** (as observed in measures and samples, not every pole):

1. **Archetypes with little contrast.** In 19 of 25 skins every archetype is rated 80+ on more than three topics; the extreme cases are one archetype at 80+ on 82 of 111 topics (Polis), 75 of 118 (Fores), 72 of 75 (Praxi), 64 of 80 (Simul). If most archetypes hold most strong views, archetype matching carries little information.
2. **Thin sourcing.** About 5% of poles carry a statistic; most research documents say "no reliable statistic found". Bio (30%) and Tech (15%) are the exceptions. Production research for Fast, Flex, Sex, Bio and Fores says reasons are grounded in the skin's own texts, which is circular grounding; Sex has about 96 self-referential lines.
3. **Naming and redundancy.** 28% of topic names are one word ('Era', 'Amount', 'Heat', 'Structure') and so unclear out of context; near-duplicate topics occur (Sex 14 pairs, Sage 23 by the script's measure, Fores 5, Theori 4, Matter 4).
4. **Uneven structure.** Category sizes run from 2 to 47 topics; several skins have a single 24- to 47-topic category.
5. **Loaded or duplicated pole text.** Examples seen: 'Xenophobia in green' (Bio), 'wasteful speculative casinos' (Tech), label and description identical (Fores, Polis), company-level evaluations (Sage).
6. **Placeholder metadata.** The domain line reads 'fast.capades.io', 'flex.capades.io' and 'lingua.capades.io'.
7. **Very large skins.** Sex 370 topics, Fores 118, Polis 111: not completable in a sitting.

**In the independent work** (self-criticism, repeated from each comparison):

1. **Two-pole sliders for single dimensions.** The guide offered slider, triangle and switchbox only; production uses a richer widget set and AGENTS.md says line or switchbox should beat two independent sliders when the poles are ends of one dimension. My skins use independent two-pole sliders heavily.
2. **Frozen archetypes breached the cap** in six skins (Chem, Theori, Quanta, Experi, Simul, Bio), documented but not fixed at freeze.
3. **Thin statistics in some skins:** Sex 0%, Polis 4%, Meta-Indaba 14%, Theori 15%, Quest 16%.
4. **Archetype ratings are authored**, not calibrated to any survey; the same is true of production.
5. **Scope divergence on action maps.** Dance, Quest and Sex were built as controversy or policy maps; production's are taste and practice inventories. This is the largest single scope error.
6. **Topical content dates** (Tech legislation, Sage models, Experi anomalies); no snapshot-date field exists.
7. **Not blind in nine skins** (Flex by order; Nous, Sex, Dance, Quest by later direction; Polis, Sage, Discourse, Meta-Indaba by exposure to the guide example or app wording).
8. **Phase 1 was only partly done** (the two Flex spec files and the hosted app guide were not fully read).
9. **Quote checks leave artefact flags** (two per skin in Dance and Quest) that a human should look at.

## 3. Platform-level limitations the research revealed

1. **Schema gaps.** There is no field for receptivity or openness; the independent work stored it in a side CSV per skin. Intensity has no schema field of its own either.
2. **Documented shapes do not match the production shapes.** The creation guides describe slider, triangle and switchbox; production uses at least 14 kinds (trilinear-line, triangle, give_receive, single, xy-switchbox, diamond, star, hexad, heptad and decad radars, quad compass, quad and linear sliders). The `give_receive` shape (a directional pair) appears in AGENTS.md but not in the guides I was given.
3. **Meter labels are not standardised.** Production uses about 16 different meter words (taste, groove, fun, allegiance, stake, understanding, conviction and more); the independent skins mostly use 'conviction'. Whether a meter should change the meaning of the rating is undefined.
4. **Research documents have no common format.** Production research is per-pole for most skins, a short academic review for Discourse and Meta-Indaba (7 and 9 KB), and app documentation for Flex. Statistics cannot be compared across skins without parsing each format.
5. **Archetype semantics are unstated.** Production uses schools (Philos), creeds (Fores), platforms by election year (Polis), product names (Sage), named persons (Quest) and one portrait of the author (Flex). There is no rule for what an archetype is.
6. **Rating burden is unmanaged.** There is no ceiling on topic count and no layered or optional-topic mechanism, though several skins would benefit from "core plus advanced".
7. **No freshness mechanism.** Topics tied to events or product lineups have no date, owner or expiry.

## 4. Recommended improvements to skin-creation specifications

1. Document every production widget and the directional pair; add a rule choosing the line or switchbox for single-dimension positions (AGENTS.md house rule) and a decision table for which widget to use.
2. Add schema fields for receptivity and intensity, or state explicitly that they are derived and where they live.
3. Define "central" and set a cap on how many topics an archetype may be 80+, **with a contrast check** (for each topic, at least some archetypes at low values) rather than only a cap.
4. Cap topic count and category size (for example at most about 45 topics and 8 per category) and add a "core plus advanced layer" option.
5. Require topic names to be self-explanatory questions; ban one-word names.
6. Define archetype types (school, document, role, institution) and require one declared type per skin, with documentary archetypes (creeds, platforms, charters) marked as such.
7. Standardise the research document format: per-pole reasons, statistic with source and year, "Move" line (what would change a holder's mind), verified-source list with a date. Ban circular grounding in the skin's own texts.
8. Require a non-placeholder domain line, a stated scope (stance map vs. taste or practice inventory vs. action map) and a snapshot date for time-sensitive topics.
9. Require pole text to be written neutrally; flag evaluative words and label-duplicating text automatically.
10. State the independence procedure for blind builds (what may be read before freezing) so contamination is recorded the same way every time.

## 5. Phase 7: challenging the catalog

**Premise to challenge:** that 22 (or 25) independent domains are the right split. What the comparisons suggest, all as hypotheses for the owner and not conclusions:

**Overlap and redundancy seen across skins**

- **AI cluster (Sage, Tech, Nous, Praxi, and partly Polis).** The independent versions each carry AI topics: Sage (capabilities, alignment, model welfare), Tech (AI rules and risks), Nous (machine minds, AI welfare), Praxi (AI at Olympiad level, fairness). "Can AI do original science?" recurs across Sage, Theori, Experi, Simul, Matter. Suggest a **shared AI skin** or linked cross-skin topics instead of five partial treatments.
- **Science cluster (Chem, Theori, Quanta, Experi, Simul, Matter, Praxi, Bio).** Eight skins share the same shape (how the field knows, evidence standards, open data, credit, careers, AI in research). Production's versions are insider "X vs. Y" maps. Suggest one **shared 'science practice' module** (evidence standards, openness, credit, AI) linked from all eight, with each skin keeping only its discipline-specific topics.
- **Religion and ultimate questions (Fores, Dharma, Philos, Fast, partly Nous).** Philos has God and ultimate questions, Fast has religious fasts, Nous has contemplative and meditation topics. Suggest a shared 'religion and public life' layer, or deciding which skin owns each topic.
- **Dialogue (Discourse, Meta-Indaba, Flex).** Discourse and Meta-Indaba overlap strongly in dialogue ethics and conflict (and the production versions came from other AI packages). They could be one skin with two layers. Flex is a different thing: app documentation (see below).
- **Platforms and politics (Polis, Tech, Discourse).** Speech, moderation and misinformation sit in Tech, Discourse and Polis.

**Domains that may be divided**

- **Fores** (118 topics in production): by tradition (Judaism, Christianity, Islam, others), or into a core plus per-tradition advanced layers.
- **Polis:** the US-centred production map and the multi-jurisdiction independent map are different skins; one per jurisdiction family may serve better than one global map.
- **Sex (370 topics):** the interest inventory could be divided by theme into smaller skins if the platform allows per-skin discovery.
- **Chem, Praxi, Theori:** each has a tail of insider sub-field topics that could be an advanced layer (see syntheses).

**Domains that may not benefit from this methodology**

- **Flex:** both versions are about the app itself. Production Flex is a feature-usage survey; independent Flex is a design-question map. This is product research, and a feedback channel or a roadmap vote may serve better than a skin; it also carries the most contamination.
- **Sex (as a stance map):** the independent version scored 0% sourced and answered a different question than the product's purpose; the methodology of research-grounded stances fits policy questions (consent law, health) but not the interest inventory, which needs a different approach (an action map with directional pairs, no stance poles).
- **Meta-Indaba:** a skin about the discovery process itself risks self-reference; its evidence is thin in both versions.
- **Sage and Tech (as written):** time-sensitive and tied to products and legislation; they need a snapshot-date mechanism.

**Missing domains (hypotheses from noticing gaps; none was researched)**

Candidates that appear in the independent skins' margins or that the catalog does not obviously cover: **health and medicine** (only touched in Bio, Fast and Matter), **money and personal finance** (touched in Voca and Polis), **family, parenting and care** (touched in Voca and Sex), **place, cities and housing**, **sport and fitness**, **food and cooking** (production Aesth and Fast touch it), **music as its own domain**, **history and memory**, **animals and the environment** (touched in Bio, Chem, Polis), **education and learning** (touched in Praxi, Lingua, Voca), **travel**, and **humour**. Each would need its own Phase 2-style research before being proposed in earnest; this is a prompt list, not a finding.

**Entirely different approaches worth considering**

1. **Layered skins** (core of about 30 topics plus advanced layers) instead of one flat map, which solves the rating-burden and the specialist-vs-public problem seen in most comparisons.
2. **Cross-skin linked topics** (one AI topic referenced from Sage, Tech, Nous) so rating it once informs several maps.
3. **Documentary archetypes** (creeds, platforms, charters, codes of practice) where such documents exist, because they are checkable; Fores and Polis in production already do this, and the independent skins' institution archetypes are an attempt at the same.
4. **Two rating products per skin**: stance maps and inventory layers. This is now an owner decision, not only a suggestion. The guides and schema still do not define it; see the implications under Resolved owner decisions.
5. **Calibration against survey data** (PhilPapers, Pew, professional surveys) where available, to anchor archetype ratings that are currently authored.

## 6. Prioritised recommendations for subsequent development

1. **Owner decisions (resolved 2026-12-02).** Both layers for every skin; Nous is Levin-centred plus mainstream (including the 28 dropped topics); Flex and Meta-Indaba remain skins under this update; Sex gets a physical-positions preference layer with neutral wording, alongside the interest inventory. Implementation work can proceed from the syntheses.
2. **Cheap defect fixes in production** (no research needed): placeholder domain lines (Fast, Flex, Lingua), label-duplicating poles (Fores, Polis), one-word topic names, loaded wording (Bio, Tech, Sage, Aesth), the person-specific archetype (Flex), near-duplicate topics.
3. **Archetype contrast fixes** across the 19 skins whose archetypes are all over the cap: re-rate so each archetype is strongly marked on a few topics and neutral elsewhere.
4. **Graft the independent evidence** (sourced statistics and Move lines) onto production poles after re-verifying the sources, since the independent figures were verified at build time against the open web only. Start with Chem, Quanta, Experi, Simul, Matter, Praxi, Lingua, Aesth where production sourcing is under 10%.
5. **Graft production depth into thin independent areas** (Theori branches, Simul epistemology, Chem sub-fields, Philos multi-position topics, Fores creeds as an advanced layer).
6. **Spec changes** in section 4, starting with the widget documentation, receptivity field, topic and category size limits and the neutrality check.
7. **Cross-skin work** in section 5 (shared AI module, shared science-practice module).
8. **Further research** (not done here): an actual read of every production pole for neutrality; survey calibration; the missing-domain candidates.

## 7. What was not done

- No production citations were re-verified. The independent skins' sources were verified at build time only (open web); some figures (Sidhu et al. in Quest) were read from a search excerpt and labelled as such.
- Production Discourse and Meta-Indaba research was read by header only.
- Every production topic was not read; comparisons rely on outlines and samples.
- The comparisons use frozen independent versions; post-freeze work (Nous Levin redo, Sex positions, Dance and Quest give/receive topics, the Chem/Theori/Quanta/Experi retrofit by another worker) is not measured.
- The 22-versus-25 discrepancy was not resolved.
