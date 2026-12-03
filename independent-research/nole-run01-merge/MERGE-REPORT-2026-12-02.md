# Nole run01 taxonomy merge — report 2026-12-02

**Branch:** `yobiche/nole-run01-merge-2026-12-02` (from capades-skins `origin/main`
`c00b11d`, "Merge PR #6: Nole/gRokelle run01 independent research").
**Status:** branch only. Nothing merged to main, nothing deployed, nothing in
FlexCapades. Merged JSONs overwrite the 25 root `<skin>capades.json` files on
this branch. Work ran 2026-12-02 ~21:51–22:50 CST (America/Chicago).

**Sources:** production = `origin/main` root JSONs; independent = the FROZEN
SHAs in `independent-research/nole-executor-2026-12-01-run01/MANIFEST.md`
(mostly `da15f36`; sex `ce2016c`; sage `1720a95`; discourse `0b80f9c`;
metaindaba `d5d3297`; flex `fbc2d1b`); merge spec = the per-skin syntheses in
`independent-research/nole-executor-2026-12-01-run01/comparison/<skin>-synthesis.md`;
inventory inputs = `comparison/inventory/<skin>-inventory.json` (+ the
newly built `experi-inventory.json` in this directory).

**Method:** four worker groups, split by affinity before dispatch —
(a) Chem/Theori/Quanta/Experi; (b) Aesth/Fores/Sage/Flex/Meta-Indaba/Dance/Quest;
(c) Matter/Discourse/Nous/Sex; (d) Simul/Praxi/Bio/Lingua/Philos/Dharma/Fast/Voca/Tech/Polis.
Each worker read the synthesis + comparison + both JSONs per skin and merged to
the synthesis. Group summaries are in this directory (`group-a-summary.md` …
`group-d-summary.md`); this report condenses them and records the coordinator's
final validation and one repair. The consolidated report's headline was treated
as a summary only — the syntheses were the spec.

## 1. Correction: the frozen independent JSONs are NOT the branch-root files

The task brief said the independent JSONs are the branch-root
`<skin>capades.json` at the frozen SHAs. **That is wrong, and following it
would have merged production against production.** Verified by md5 + counts
before any merging started: the root files at the frozen SHAs are production
snapshots (total ~1,860 topics; the batch-5 root files are byte-identical to
production main). The TRUE frozen independent JSONs are in
`independent-research/nole-executor-2026-12-01-run01/skins/<skin>capades.json`
at the frozen SHAs — totals **1,067 topics / 2,442 poles / 531 archetypes**,
exactly the consolidated report's independent frozen totals. The correct files
were extracted to `~/workspace/scratch/nole-run01-merge-inputs/frozen/` and all
workers used those. Two related filename corrections: the production Voca file
is `vocapades.json`, not `vocacapades.json` (the brief's name was wrong); the
frozen Voca file IS `vocacapades.json`, and the merged output went to
`vocapades.json`.

## 2. Layer representation — decision and verification

**Decision:** every topic in every merged JSON carries an explicit `"layer"`
field, `"stance"` or `"inventory"`. Sex physical-positions topics additionally
carry `"sublayer": "positions"`. No existing schema field was removed or
renamed. Two further new fields ride the same mechanism and are documented
where they occur: Fores marks its 94 retained production stance topics
`"advanced": true`; Experi's 8 Open Questions topics carry
`"snapshotDate": "2026-12-02"`.

**Verification (read from the app code, FlexCapades
`app/js/modules/02a-taxonomy-models.js`):** the topic loader reads topic fields
by name and ignores unknown ones. `deriveTopicRecords` (line 543) reads only
`topic.id` and `topic.risk`. `applySubcategoryOverlay` (line 666) copies all
topic keys except `name`/`id`/`risk` into `topicDetails` — so `layer` (and
`sublayer`, `advanced`, `snapshotDate`) are carried harmlessly and change no
behaviour. The flat-list entry (line 705) picks only id/name/category/
subcategory/risk/details. **Consequence:** a single JSON per skin honestly
carries both layers and remains loadable by the current app — but the app
loads both layers together as one map. Splitting the display by layer (separate
rating surfaces, per-layer meters) is app work that has NOT been done; until it
is, the merged files are data-complete but the two layers are not separately
ratable in the app. See owner question G5.

## 3. Baselines and merged totals

Production baseline recomputed from `origin/main` files (not taken from the
consolidated report, which predates Item 55 and counts poles differently):
**1,850 topics / 3,964 pole-entries / 410 samples (397 archetypes + 13
kind-`sample`)**. The report's 367 archetypes is stale by the +30 of Item 55;
its 4,644 "poles" counts flanks (give/receive pairs, single ratings) where this
report counts `poles`-array entries — see the counting note under the table.

Independent frozen baseline: **1,067 topics / 2,442 poles / 531 archetypes**.

Merged totals: **2,938 topics / 6,027 pole-entries / 995 samples
(985 archetypes + 10 kind-`sample`: 8 Sage product snapshots + Adam and Eve)**.
Layer split: **stance 1,605 / inventory 1,333**.

## 4. Per-skin counts (production → merged)

Poles = `poles`-array entries. Sex/Dance/Quest give/receive and single-rating
topics carry no `poles` array, so their pole counts understate the rating
surface; Group C's flank counting (each give/receive topic = 2 flanks, each
single = 1) gives Sex 765, Matter 162, Discourse 179, Nous 266. Samples =
archetypes + kind-`sample`.

| Skin | Prod topics / poles / samples | Merged topics / poles / samples | Stance | Inventory |
|---|---|---|---|---|
| Aesth | 50 / 140 / 9 | 92 / 234 / 28 | 42 | 50 |
| Bio | 46 / 102 / 6 | 108 / 202 / 27 | 84 | 24 |
| Chem | 76 / 245 / 14 | 106 / 287 / 32 | 55 | 51 |
| Dance | 85 / 40 / 11 | 133 / 139 / 38 | 43 | 90 |
| Dharma | 43 / 147 / 14 | 84 / 257 / 34 | 74 | 10 |
| Discourse | 51 / 105 / 12 | 98 / 151 / 29 | 70 | 28 |
| Experi | 73 / 219 / 11 | 106 / 267 / 29 | 51 | 55 |
| Fast | 33 / 82 / 5 | 73 / 186 / 31 | 31 | 42 |
| Flex | 32 / 94 / 8 | 78 / 196 / 37 | 46 | 32 |
| Fores | 118 / 342 / 58 | 178 / 467 / 87 | 136 | 42 |
| Lingua | 40 / 90 / 6 | 77 / 169 / 23 | 65 | 12 |
| Matter | 72 / 216 / 17 | 79 / 144 / 34 | 61 | 18 |
| Meta-Indaba | 57 / 114 / 8 | 98 / 201 / 34 | 57 | 41 |
| Nous | 55 / 158 / 8 | 115 / 248 / 43 | 97 | 18 |
| Philos | 29 / 105 / 13 | 99 / 247 / 38 | 73 | 26 |
| Polis | 111 / 333 / 51 | 178 / 449 / 92 | 150 | 28 |
| Praxi | 75 / 225 / 14 | 117 / 312 / 29 | 33 | 84 |
| Quanta | 70 / 221 / 17 | 109 / 274 / 35 | 84 | 25 |
| Quest | 82 / 54 / 20 | 132 / 152 / 44 | 44 | 88 |
| Sage | 54 / 182 / 16 | 93 / 278 / 46 | 44 | 49 |
| Sex | 370 / 87 / 38 | 397 / 168 / 61 | 41 | 356 |
| Simul | 80 / 237 / 17 | 122 / 324 / 31 | 49 | 73 |
| Tech | 40 / 113 / 8 | 83 / 220 / 38 | 65 | 18 |
| Theori | 74 / 212 / 19 | 106 / 257 / 38 | 67 | 39 |
| Voca | 34 / 101 / 10 | 77 / 198 / 37 | 43 | 34 |
| **Total** | **1,850 / 3,964 / 410** | **2,938 / 6,027 / 995** | **1,605** | **1,333** |

## 5. What was kept, folded in, added, removed — per skin

### Group A — Chem, Theori, Quanta, Experi

**Key finding:** the db5695f retrofit did NOT touch production (it modified
only `independent-research/` paths) — this was a full merge, not a top-up.
Verified: production vs frozen topic/sample IDs are disjoint namespaces, and
production contained zero frozen topic IDs.

- **Chem (76→106, 55 stance / 51 inventory).** Kept 74 production topics (2
  merged: "The Core Mission of Chemistry" + "Chemistry's purpose" into
  "Chemistry's identity", renamed "What is chemistry, and what is it for?").
  Folded in 14 frozen topics (Safety/Health/Environment 8 + Energy/Climate/
  Resources 6, all stance); the other 28 frozen topics duplicate production's
  conceptual core and were not retained. Folded in the pre-built
  chem-inventory (18 topics + 5 archetypes) and 3 institutional archetypes from
  the retrofit exactly as the synthesis directs (IUPAC, REACH/ECHA, OPCW).
  13 one-word names renamed as questions from their own `question` fields.
  11 subcategories created so no category exceeds 8 direct topics.
- **Theori (74→106, 67/39).** Kept 73 production topics ("Foundations" merged
  into "Foundations of Mathematics"). Folded in 15 frozen topics (Machines 4 +
  Profession 6 + Learning 5, all stance); the other 27 frozen topics duplicate
  production's foundations/proof core. Branches & Territory (21 topics) is the
  inventory layer. Pre-built theori-inventory (18 + 5) and 3 institutional
  archetypes (IMU, Clay, curriculum) folded in. 15 renames; 15 subcategories.
  Ambiguity: the synthesis stance paragraph lists foundations/proof as
  independent, but its Retain list gives only Machines/Profession/Learning —
  the Retain lists were followed (see owner question A8).
- **Quanta (70→109, 84/25).** All 70 production topics kept, all stance.
  Folded in 14 frozen topics (Method and Evidence 7 + Physics Community 7).
  Pre-built quanta-inventory (25 topics + 6 archetypes) is the whole inventory
  layer. No institutional archetypes exist to fold in (see owner question A2).
  14 renames; 13 subcategories (three 14-topic categories split, not two).
- **Experi (73→106, 51/55).** All 73 production topics kept (36 stance / 37
  inventory). Folded in 15 frozen topics (Open Questions under Test 8 + Labs/
  Funding/Society 7, all stance). The 8 Open Questions topics carry
  `"snapshotDate": "2026-12-02"`. Inventory built from scratch this session
  (`experi-inventory.json` in this directory: 18 topics / 6 categories / 5
  archetypes, validator 0 FAIL, 0 WARN) — no pre-built file existed. One ID
  remap: frozen `exp-collider` → `exp-collider-ind` (collided with production's
  different archetype). 15 renames; 11 subcategories.

Group A also established the corrected receptivity model: openness is
per-(archetype, topic), not per-archetype (proven by the frozen CSVs). 14,665
(adv, rec) pairs checked with exact Fraction arithmetic: **0 violations**.

### Group B — Aesth, Fores, Sage, Flex, Meta-Indaba, Dance, Quest

Merge policy where a synthesis names a class but no items: retain everything
from both sources except items the synthesis names specifically. Class-level
removals without an enumeration were NOT executed by guesswork; each is listed
as an owner question below.

- **Aesth (50→92, 42/50).** All 50 production topics = inventory (domain
  tastes); all 42 frozen topics = stance (all six frozen categories retained,
  though the synthesis names only three — see Q-A3). 19 of 21 one-word names
  renamed from their own `question` fields (2 left: Enhancement, Amount —
  their questions are statements). "Performing arts and games as an art form"
  not built — neither source has such topics. Duplicate name: "Separating Art
  from Artist" exists twice under different IDs.
- **Fores (118→178, 136/42).** Production doctrine (94 topics) = stance,
  marked `"advanced": true`; Ritual & Worship + daily observance + Stewardship
  (24) = inventory; frozen 42 = stance; pre-built fores-inventory (18 + 5)
  folded in. God (26) and Scripture & Authority (24) are already split into
  subcategories — not promoted. Jewish/Muslim doctrinal topics at Christian
  depth not built (no source). Duplicate name: "Pilgrimage" twice.
  8 carried-over ratings lack `advocacy.intensity` (4 Reformed samples ×
  xfo0013/xfo0064) — see §6.
- **Sage (54→93, 44/49).** Frozen 44 = stance; retained production 49 =
  inventory. Removed 5 topics whose poles are bare company/model names
  (The everyday assistant, Recommending a model, Best open model, Most trusted
  model, Most responsible company); their ratings stripped from all 16
  production samples (counts 54→49). 15 further topics whose poles lead with a
  company name but carry a descriptive quality were KEPT — deleting them would
  empty the retained Which-model category, and relabelling poles to bare
  qualities collapses distinctions (see Q-S1, the one substantive Sage
  decision outstanding). The 8 dated-2026 product snapshots kept. Emblem
  files: 0 missing — the only skin with full emblem coverage.
- **Flex (32→78, 46/32).** All 32 production topics = inventory (feature
  usage); all 46 frozen topics = stance (design questions). The
  person-specific archetype `the-lawgiver` (the owner) was removed per the
  synthesis. `about`/`scribe`/`sceneSetter` still describe usage only.
- **Meta-Indaba (57→98, 57/41).** All 57 production topics = stance (values
  map; synthesis names four categories, all thirteen kept — see Q-M2). All 41
  frozen topics = inventory (meeting procedure). The three 3-topic categories
  merged into one ("Experience, discovery and affection", reusing `xmic01`);
  category IDs `xmic03`, `xmic05` retired, never to be reused. All 44
  one-word production names renamed from their `question` fields. Emblem
  files: 0 missing.
- **Dance (85→133, 43/90).** All 85 production topics = inventory (style and
  social floor, give/receive form). All 42 frozen topics = stance. The 6
  post-freeze dbdb722 give/receive topics folded in (new category "Giving and
  Receiving"; `dan0045` Saying No/Hearing No → stance, the other five →
  inventory; 162 ratings grafted). 29 one-word names kept — a question-form
  rename would duplicate or destroy the dance identity. **Pre-existing
  production defect carried over: 4 samples rate topic `xda0034`, which does
  not exist in any source** (see §7).
- **Quest (82→132, 44/88).** All 82 production topics = inventory. All 44
  frozen topics = stance. The 6 dbdb722 topics folded in (new category
  "Running and Playing", all inventory; 162 ratings grafted). Named-person
  samples Maren, Theo, Priya removed (kind-`sample`, no stance content, no
  emblem fields). 15 one-word names kept for the same reason as Dance.

### Group C — Matter, Discourse, Nous, Sex

- **Matter (72→79, 61/18) — preserve INDEPENDENT base.** Frozen 42 topics =
  base (meter `conviction`; frozen had no `defaultLayout`, so the merged file
  has none). Folded in 19 production topics as two new categories (Materials &
  Fabrication 8; Energy, Power & Clean Technology 11). 14 of 17 production
  archetypes kept (ratings pruned to the 19 topics); 3 position-named
  archetypes dropped (Nuclear Advocate, Renewables Advocate, Fusion Optimist).
  Inventory = pre-built matter-inventory (18 + 5). Ambiguity: the synthesis
  describes the inventory as production domain topics; the pre-built file was
  used instead, per the brief (see Q-C1). Cost-and-scaling block not added
  (no owner ruling).
- **Discourse (51→98, 70/28) — preserve EXISTING base.** Production 51 kept.
  Folded in 19 frozen topics (Civility/Tone 7 + Facts/Corrections 6 +
  Deliberation 6, all stance); the other 25 frozen topics not directed.
  11 of 30 frozen archetypes kept. All 30 one-word production names renamed
  to their own `question` fields verbatim (long map labels — flagged).
  Inventory = pre-built discourse-inventory (28 + 6).
- **Nous (55→115, 97/18) — resolved: Levin + mainstream.** Production 55
  (Levin core) kept. All 42 frozen topics restored onto the same stance map,
  INCLUDING the 28 dropped in the later redo — all 28 verified present by
  name. 13 redo Levin archetypes brought in with ratings remapped to frozen
  IDs on the 14 restored topics only (redo nous0031–0044 → frozen IDs; the
  remap is exact — the 14 topics are pole-identical). Inventory = pre-built
  nous-inventory (18 + 5). "Leftovers" strawman pole NOT rewritten (no
  replacement wording directed). 7 near-overlap duals kept deliberately
  (Levin-framed + mainstream versions of Free will, Mind Uploading, etc.).
- **Sex (370→397, 41 stance / 356 inventory).** Interest inventory = 370
  production topics minus 14 near-duplicate removals (pairs chosen by the
  worker's semantic judgement — the comparison named only the count; removed
  topics' ratings pruned, NOT transferred) minus 12 orphan-rating prunes
  (production samples rated 12 topic IDs that no longer exist as topics).
  Positions layer: 7 topics (`sublayer: positions`, neutral-worded questions,
  names/glyphs/ratings unchanged); Queening → Sex acts > Oral, Gorean Slave
  Positions → Roleplay > Authority, both in the broader interest inventory.
  Stance map = all 41 frozen policy topics + 23 frozen archetypes. **Known
  weakness: 0% sourced statistics on the stance map** (every pole reads "No
  reliable statistic found"). The redo 6-topic Positions-and-Preferences block
  + 2 samples (810c450) NOT folded in (synthesis doesn't direct it). Adam and
  Eve had no `emblem` field in production — set to `images/emblems/adam.svg` /
  `eve.svg` (files do not exist).

### Group D — Simul, Praxi, Bio, Lingua, Philos, Dharma, Fast, Voca, Tech, Polis

Base = production, byte-faithful except the added `layer` field and three
directed rewordings (Bio "Xenophobia in green" → "A biased framing"; Voca
"Wasteful" → "Over-sacrifice"; Tech "wasteful speculative casinos" →
"speculative instruments with high costs"). Independent topics added as new
categories; topics duplicating a retained production topic were skipped (20
total — see §8 for the repair this forced). Samples: all production kept, all
independent added, ratings verbatim, no cross-source ratings (except the
Praxi remap).

- **Simul (80→122, 49/73).** All 42 frozen topics folded in; none skipped.
  "Simulation Optimist/Skeptic" archetypes kept (synthesis lists it open).
- **Praxi (75→117, 33/84).** All 42 frozen topics folded in. ID collision
  remapped: independent `pra-bayesian`/`pra-frequentist` →
  `pra-bayesian-statistician` / `pra-frequentist-methodologist` (production
  kept its IDs); topic `archetype` refs and emblems remapped. Emblem
  filename collision flagged: `pra-bayesian.svg` / `pra-frequentist.svg` are
  the independent portraits, now also serving the production archetypes.
- **Bio (46→108, 84/24).** 38 of 42 frozen topics folded in (4 skipped as
  duplicates). Pre-built bio-inventory (24 + 6). 12 line-convention entries.
- **Lingua (40→77, 65/12).** 37 of 42 frozen topics folded in (5 skipped).
  One override: frozen "Texting and Emoji" → inventory. 132 line-convention
  entries.
- **Philos (29→99, 73/26).** 44 of 45 frozen topics folded in (1 skipped:
  "The Meaning of Life"). Two small production categories dissolved into
  independent categories. Pre-built philos-inventory (26 + 7). 130
  line-convention entries.
- **Dharma (43→84, 74/10).** 41 of 42 frozen topics folded in (1 skipped).
  "Deity & The Divine" dissolved into "Dharma & The Way". Practice &
  Discipline (10) → inventory. **Islam check: zero hits for islam/muslim/
  sharia in either source** — the Islam-out ruling needed no exclusions.
- **Fast (33→73, 31/42).** 40 of 42 frozen topics folded in (2 skipped:
  "What Breaks a Fast?", "Breaking the Fast"). Production domain placeholder
  fixed to the independent domain line. "Breaking the fast" / "Breaking the
  fast early" NOT merged (would orphan ratings; no treatment specified).
- **Voca (34→77, 43/34).** 43 of 44 frozen topics folded in (1 skipped: "Pay
  Transparency"). "Retirement" already existed in production — nothing added.
- **Tech (40→83, 65/18).** 43 of 44 frozen topics folded in (1 skipped:
  "Right to Repair"). Dated-snapshot marker for legislation topics NOT added
  (no field name/format specified).
- **Polis (111→178, 150/28).** 39 of 44 frozen topics folded in (5 skipped).
  **All 51 dated platform samples kept** per the brief, overriding the
  synthesis's "latest edition only". Pre-built polis-inventory (28 + 6).
  Independent Polis is thinly sourced (4% of poles carry a statistic).

## 6. Validation (coordinator's final pass)

Script: `independent-research/nole-run01-merge/validate_merged_all.py`
(machine results: `final-validation.json`). It re-parses all 25 merged JSONs
and checks each against its production and frozen sources. Results:

- **Parses:** all 25. **Every topic layered:** 2,938/2,938 (stance 1,605 /
  inventory 1,333). **No duplicate topic, sample, or category IDs** in any
  skin. **Every sample's `count` == `len(payload.ratings)`:** 0 mismatches
  across 995 samples. **Every sample has an `emblem` field.** **No new
  intensity-sign violations:** the merge introduced zero — every merged flag
  is carried over from a source (see below).
- **Intensity contract** (intensity = signed largest-|value| pole, ties by the
  topic's declared pole order; both advocacy and receptivity flanks; line
  topics and single-pole topics classified separately — the first version of
  this check used dict order for ties and falsely flagged 558 Fores ratings;
  the corrected check reproduces the workers' counts). Carried-over
  intensity-sign violations, all pre-existing, all NOT fixed: **28 total** —
  Dharma 2 (frozen: dha-ambedkarite-buddhist/dha0030, dha-state-religious-
  affairs-official/dha0016, receptivity), Fores 19 (frozen), Polis 2 (frozen:
  pol-civil-liberties-lawyer/pol0018, pol-israeli-security-hawk/pol0043,
  receptivity), Sex 1 (frozen: sex-nordic-model-abolitionist/sex0037,
  receptivity tie), Tech 4 (frozen: tec-accelerationist-founder/tec0006,
  tec-us-federal-technology-official/tec0035, both flanks). Note: Group D's
  "20 violations" counted 12 more on Polis xpo0053 (Electoral College) that
  are clean under declared-pole-order tie-breaking — the stored values match
  the first-declared tied pole. The Quanta/Theori frozen flags (2 + 4) vanished
  with their topics, which the merge dropped per the syntheses (qnt0003
  Objective Collapse; thr0004 Actual Infinity, thr0012 Large Cardinals) — the
  ratings went with the topics, counts adjusted.
- **Missing `intensity` keys: 8**, all pre-existing production (Fores: 4
  Reformed samples × xfo0013/xfo0064, advocacy only, while receptivity on the
  same ratings carries one). Single-pole topics legitimately carry no
  intensity key (426 flank entries, all Fores monopole topics) — that is a
  production convention, not a defect.
- **Line-widget convention: 1,796 flank entries** (advocacy and receptivity
  counted separately) across 10 skins — on `trilinear-line` topics,
  production stores `{"line": <position>, "intensity": <n>}` where intensity
  is a separate stored magnitude, not the line value (e.g. Polis
  pol-democrat/xpo0094: line −17, intensity 70). This is a systematic older
  production convention, not per-rating errors. Group D counted the same
  phenomenon as 974 per-rating entries (its 10 skins only). Needs an owner
  ruling (Q-G2) — re-derive intensity as the line value, or keep the stored
  magnitude?
- **Receptivity** (receptivity = round-half-even(openness × advocacy), exact
  Fraction arithmetic): verified against the frozen openness CSVs where they
  exist — Group A 14,665 pairs, 0 violations; Group B frozen Aesth/Sage/Flex/
  Meta-Indaba, 0 mismatches (798 + 1,320 + 1,380 + 1,066 ratings). Production-
  side receptivity was carried over as-is: per-archetype openness lives
  outside the JSONs, so it cannot be re-derived from the files. No rating was
  altered by the merge except the repair in §8 and the prunes recorded in §5.
- **Inventory validator** (`comparison/inventory/validate_inventory.py`):
  all folded inventories 0 FAIL (bio, chem, discourse, fores, matter, nous,
  philos, polis, quanta, theori, and the newly built experi-inventory.json:
  0 FAIL, 0 WARN). One caveat from Group A: the "0 fail" holds against
  production Quest as reference; against frozen Quest it reports 2 FAILs per
  file on scribe/sceneSetter block shape.
- **Repo validators:** no other repo-level validators exist in capades-skins
  besides the inventory validator; the script above is this merge's check.

## 7. Known gaps and defects carried over (not fixed)

- **Emblem files missing: 396** (every sample has the `emblem` field; the file
  does not exist under `images/emblems/`). Split: **335 production-side**
  (pre-existing — the files were never in capades-skins; the repo held only 68
  emblem files before this merge, and the production emblems presumably live
  in the app repo) and **61 independent/inventory-side** (never drawn,
  including all inventory archetypes). 533 emblem SVGs were copied in from
  the run01 branch. Worst skins: Fores 63 (58 production + 5 inventory),
  Polis 57 (51 + 6), Sex 38 (all production), Theori 23, Quanta 21. Sage and
  Meta-Indaba have zero gaps. See Q-G4.
- **Inventory topics have no glyphs:** all 78 pre-built inventory topics
  (Bio 24, Philos 26, Polis 28) ship no `glyph`/`glyphLabel`. Group A notes
  the app falls back to a star/category glyph for glyph-less topics
  (`02g-definitions-ratings.js:740`), so they render, just without a custom
  icon. Inventory topics built by Group A carry no glyph either.
- **Dance `xda0034` (pre-existing production defect): 4 production samples
  rate a topic that exists in no source** — the-lindy-hopper {give −5,
  receive 0}, the-tango-purist {−20, 0}, the-salsa-regular {50, 25},
  the-ballroom-regular {20, 20}. Production IDs jump xda0033 → xda0035.
  Left unchanged (faithful carry-over; the owner question Q-D3 is open).
  This is the only dangling rating reference left in the merged files.
- **Sex stance statistics: 0% sourced** (see §5, Sex). **Polis independent
  sourcing: 4%.** Both are research-lane work, not merge work.
- **Fores `advanced` marker, Experi `snapshotDate` marker:** new fields with
  no app support yet; the app ignores them (see §2). Who maintains them is an
  owner question (Q-F2, Q-A6).
- **Group B's `about`/`scribe`/`sceneSetter`:** unchanged production text in
  all seven Group B files; they describe only the original single layer.
  Meter words kept from production throughout (frozen meters differed).
  `defaultLayout` kept as-is (Matter has none — its frozen base had none);
  it holds no positions for the added topics.

## 8. Coordinator repair: 467 orphaned ratings stripped (Group D skip leak)

The final validation pass found a real merge defect the workers' checks had
missed (their dangling-reference checks read ratings from the wrong path and
passed vacuously): **Group D skipped 20 frozen topics as duplicates of
retained production topics but carried the frozen samples' ratings on those
topics over verbatim.** The ratings pointed at topic IDs absent from the
merged files — 467 dangling ratings across 8 skins and 188 samples. No
production sample was affected (verified: 0 stripped ratings belong to a
production sample).

Repair (script `repair_dangling.py`, log `dangling-repair-log.json`): strip
each orphaned rating and decrement the sample's `count` by the number
stripped. Counts still reconcile everywhere afterwards (re-validated, §6).

| Skin | Skipped frozen topics (production duplicate kept) | Ratings stripped |
|---|---|---|
| Bio | Extended Evolutionary Synthesis, Contingency or Convergence, Origin of Life, De-extinction | 60 |
| Dharma | Self-Power or Other-Power? | 20 |
| Fast | What Breaks a Fast?, Breaking the Fast | 52 |
| Lingua | Animal Language, Spelling Reform, Endangered Languages, Loanwords and Purism, Teaching Grammar in Schools | 85 |
| Philos | The Meaning of Life | 18 |
| Polis | The Death Penalty, Universal Basic Income, Minimum-Wage Law, Birthright Citizenship, Defence Spending | 175 |
| Tech | Right to Repair | 30 |
| Voca | Pay Transparency | 27 |
| **Total** | **20 topics** | **467** |

Why strip rather than remap the ratings onto the production duplicates: the
frozen pole sets do NOT map onto the production duplicates — different keys,
different pole counts, different framings (e.g. frozen Origin of Life
[rna, metabolism] vs production [inevitable-chemistry, panspermia-seeding,
rare-bottleneck]; frozen Right to Repair [law, maker] vs production
[user-serviceable-rootable, sealed-appliance-security]). Remapping would
invent ratings by inference, which the brief forbids. A few pairs look
mappable (Lingua Loanwords [purism, borrow] → [borrowing, purism]; Polis
Minimum-Wage [high, mod, none] → [higher-federal-floor,
a-modest-federal-floor, no-federal-floor]), but per-pair remapping is a
judgement call for the owner, not a mechanical repair — and it is reversible:
the ratings still exist on the run01 branch in the frozen JSONs. See Q-G6.

File formats were preserved exactly by the repair (each file re-dumped with
its own style, verified by byte-identical no-op round trip before editing;
Group D's files are 1-space-indent pretty JSON, Group A/B/C's are
single-line compact or 2-space as production had them).

## 9. Owner questions (consolidated — these need Jason's call)

### Global

- **G1 — The 80+ cap of 3.** Carried-over archetypes remain over the cap
  (no archetype centrally holding 80+ on more than 3 topics): Group A 70/134
  (all 61 production archetypes, up to 53 topics); Group C Matter 13, Discourse
  11, Nous 7, Sex 28; Group B Fores 58 production creed archetypes (counts
  not re-measured post-merge), plus others. *Question: remove the over-cap
  archetypes, accept them as-is, or authorize a rating-surgery pass to bring
  them under the cap?* (Applying it means lowering advocacy values across
  production as well as independent ratings; the retrofit's cap pass at
  db5695f covers only the independent side.)
  - **RESOLVED by the targeted fix (owner order, Jason, 2026-12-02 ~23:04 CST
    — "go for targeted fix", making the archetype projection meaningful).**
    Independent side capped: the 15 remaining over-cap independent archetypes
    (Chem 3, Theori 4, Quanta 2, Simul 6) were brought to at most 3 topics at
    80+ by folding in the db5695f retrofit lowering verbatim (61 topic-ratings
    changed; 791 (adv,rec) pairs checked, 0 receptivity violations; 1
    derived-field intensity correction — qnt-critic qnt0029 rec.intensity
    16 → −16, so the (adv,rec) intensity pair describes the same pole per
    the merge validator's rule). Independent over-cap remaining: 0.
    Production grandfathered: the 385 over-cap production archetypes stay as
    authored; the cap applies to new archetypes only. Projection scores on
    each archetype's top-3 defining positions by advocacy (separate code
    change in FlexCapades, Part B of the targeted fix — not this branch).
    Before/after 80+ counts: chm-green 5→1, chm-precaution 10→3,
    chm-process 7→1, qnt-critic 4→2, qnt-lab-director 4→2, sim-centre 7→3,
    sim-climate 5→3, sim-ml 7→3, sim-rse 8→3, sim-sceptic 6→3,
    sim-stockpile 10→3, thr-aesthete 6→0, thr-ai-optimist 5→2,
    thr-educator 5→3, thr-finitist 4→0. No other archetype's 80+ count
    changed; no topics re-added; all counts still equal len(ratings).
- **G2 — Line-widget intensity (1,796 flank entries).** *Question:
  re-derive intensity as the line value on trilinear-line topics, or keep
  the stored separate magnitude?*
- **G3 — Intensity-sign violations (28 carried over) + 8 missing
  `advocacy.intensity` (Fores).** *Question: fix intensity sign to match the
  largest pole (e.g. Sex sex0037 tie, Tech tec0006/tec0035), and backfill the
  8 missing Fores keys — or leave the shipped production/independent data
  exactly as is?* (Fixing changes shipped data; it needs the owner's word.)
- **G4 — Emblem artwork (396 files missing).** *Question: where do the
  production emblem SVGs live (presumably the app repo) — should they be
  copied into capades-skins — and who draws the 61 independent/inventory
  emblems that were never drawn (including all inventory archetypes)?*
- **G5 — Ratings burden / per-layer rating.** Merged topic counts are now
  78–178 per skin (Fores 178). *Question: is there a plan for per-layer
  rating, or is the combined map the intended rating surface?* (The app
  currently loads both layers together — see §2.)
- **G6 — Remap vs strip for the 20 skipped duplicates (§8).** *Question: for
  any of the 20 skipped frozen topics, should the frozen samples' ratings be
  remapped onto the retained production duplicate (per-pair pole mapping), or
  does the strip stand?*
- **G7 — `about` / `scribe` / `sceneSetter` text.** Still single-layer
  production text in the merged files. *Question: should they be updated to
  describe the two layers (and, for Fores, the advanced layer)?*
- **G8 — Meter words.** Production meters kept throughout though frozen
  meters differed (Fores fidelity vs belief; Sage conviction vs allegiance;
  Flex conviction vs stake; Dance practice vs groove; Quest practice vs fun).
  *Question: confirm the production meter stays — or should a merged skin
  carry a different meter?*
- **G9 — Layout.** `defaultLayout` is kept as-is (Matter has none); it holds
  no positions for the added topics. *Question: does the app auto-place
  unpositioned topics, or is a layout pass needed before deploy?*

### Group A (Chem, Theori, Quanta, Experi)

- **A1 — Quanta institutional archetypes.** *Question: the synthesis calls
  for institutional archetypes for Quanta (journals, funders, collaboration
  spokespeople), but none exist yet — the retrofit's five quanta archetypes
  are programme/person types, not institutions. Should new institutional
  archetypes be authored, or is that Add item dropped?*
- **A2 — Non-directed retrofit archetypes.** *Question: should the 10
  retrofit archetypes the syntheses don't direct be folded in — the 5 quanta
  ones (Machine-Learning Physicist, Philosopher of Cosmology, Philosopher of
  Physics, Survey Astronomer, SUSY Phenomenologist) and the 5 experi ones
  (Accelerator Physicist, Open-Data Steward, IAU Dark-Sky Officer, Industry
  Physicist, Standard-Model Theorist)? They exist owner-approved at db5695f
  with cap-compliant ratings.*
- **A3 — Chem beginner path.** *Question: the synthesis calls for a short
  15–20 topic beginner path for Chem so non-chemists can enter. What form
  should it take — a named ordering of existing topics, a separate list, or
  something else? There is no schema field for it today.*
- **A4 — Same-name archetype pairs.** *Question: Theori has two "The
  Finitist"s (theo-finitist + thr-finitist), plus Formalist/Formalism,
  Platonist/Platonism, Structuralist/Structuralism, Constructivist pairs;
  Experi has two "The Tabletop Precision Physicist"s (exp-tabletop +
  exp-precision). Keep both of each pair, or retire one side's?*
- **A5 — Experi snapshot marker.** *Question: `snapshotDate: 2026-12-02`
  was added to the 8 Open Questions topics so stale live-dispute topics can
  be retired. Is that the right marker and field name, and who refreshes
  them, how often?*
- **A6 — Theori independent scope.** *Question: the synthesis stance
  paragraph lists what-mathematics-is, foundations and proof as coming from
  the independent skin, but its Retain list gives only Machines / Profession /
  Learning from independent (21 more topics: thr0001–thr0021). Should those
  21 topics be folded in too?*
- **A7 — Chem "advanced layer" tagging.** The synthesis says "consider"
  tagging insider topics as an advanced layer — not implemented, no tagging
  mechanism specified. *Question: implement it, and under what field?*

### Group B (Aesth, Fores, Sage, Flex, Meta-Indaba, Dance, Quest)

- **Q-A1.** *The synthesis says to add performing arts and games as an art
  form, but neither source provides any such topics. Should new topics be
  researched/built, and by whom — or is the addition dropped?*
- **Q-A2.** *`Enhancement` (xae0011) and `Amount` (xae0019) are still
  one-word names because their `question` fields are statements, not
  questions. What question-form names should they get — or are one-word
  names acceptable for these two?*
- **Q-A3.** *All six frozen Aesth categories were retained as stance,
  including Beauty and Judgement, Taste/Class/Culture, and
  Criticism/Experience/Education, which the synthesis's stance bullet does
  not name. Confirm they stay as stance — or should some be dropped or moved
  to inventory?*
- **Q-A4.** *Taste & Judgment is already split into 3 subcategories. Is that
  enough, or do you want the subcategories promoted to top-level categories?*
- **Q-A5.** *"Separating Art from Artist" exists twice (`xae0035`
  production, `aesth0021` frozen). Same topic under two IDs, or two distinct
  topics needing disambiguating names?*
- **Q-F1.** *Inventory boundary (Fores): Ritual & Worship + daily observance
  + Stewardship in inventory, Intimacy + sanctity of life in stance. Is
  Stewardship (tithing/giving, gambling, usury) practice or stance — and is
  any Intimacy topic practice-facing enough to move?*
- **Q-F2.** *All 94 retained production stance topics were marked
  `"advanced": true` (production doctrine = advanced layer). Is that the
  right marker — or should `advanced` mean only per-tradition denominational
  topics, and if so which topics, and under what field name?*
- **Q-F3.** *God (26) and Scripture & Authority (24) are already split into
  subcategories. Is that enough, or promote the subcategories to top level?*
- **Q-F4.** *"Pilgrimage" exists twice (`xfo0090` production, `xfo5013`
  inventory). Rename one, or are they distinct enough to keep?*
- **Q-F5.** *Should Jewish and Muslim doctrinal topics be built to Christian
  depth — new research — or is the addition dropped?*
- **Q-F6.** *The comparison counts 5 near-duplicate pairs in Fores
  production but names none. Which pairs should merge or drop?*
- **Q-F7.** *8 ratings lack `advocacy.intensity` (4 Reformed samples ×
  `xfo0013`, `xfo0064`). Backfill the missing key, or leave production's
  monopole-slider shape?* (Covered by G3 — listed here as asked.)
- **Q-S1.** *15 Sage topics still rank named companies in their poles. Delete
  them too (inventory falls to 34 topics and Which-model empties), relabel
  poles to bare qualities (accepting duplicates/empties on some), or keep
  them as a dated-2026 snapshot of the model lineup?*
- **Q-S2.** *23 near-duplicate pairs in Sage production, cause unexamined
  and pairs unnamed. Which topics should merge or drop?*
- **Q-S3.** *Time-sensitive Sage topics need a snapshot date. Should a
  `snapshotDate` (or similar) field be added to topics — and if so, under
  what name, on which topics, with what value (2026, from the samples)?*
- **Q-S4.** *The 8 Sage product snapshots (ChatGPT, Gemini, Grok, Claude,
  DeepSeek, Llama, Mistral, Qwen) were kept as dated 2026 samples. Confirm
  they stay — or should the inventory be fully product-neutral, samples
  included?*
- **Q-S5.** *4 one-word Sage names remain (Self-hosting, Hallucinations,
  Citations, Benchmarks). Rename to questions, or leave?*
- **Q-X1.** *Flex `about` / `scribe` / `sceneSetter` still describe usage
  only. Should they be updated to mention the design-stance layer?*
  (Covered by G7 — listed here as asked.)
- **Q-X2.** *7 one-word Flex names remain (Intensity, Heat, Scribe, Profiles,
  Palimpsest, Privacy, Analytics). Rename to questions (their question fields
  are very long), or leave?*
- **Q-M1.** *The merged Meta-Indaba category is named "Experience, discovery
  and affection" (join of the three names). Confirm the name — or a different
  name / different merge targets for the small categories?*
- **Q-M2.** *All 13 production Meta-Indaba categories were kept as stance,
  though the synthesis names only four as the stance feed. Confirm the other
  nine stay as stance.*
- **Q-M3.** *The frozen Meta-Indaba procedure topics name real practices
  (Quaker discernment, Ubuntu, etc.); the comparison notes this risks reading
  as endorsement. Accept as is?*
- **Q-M4.** *"Add statistics where available" (Meta-Indaba) — frozen topics
  carry the statistics they were built with; nothing further was added. Is a
  statistics pass wanted?*
- **Q-D1.** *28 one-word dance/style names kept (question-form rename would
  duplicate or destroy the dance identity). Accept, or supply question-form
  names?*
- **Q-D2.** *6 near-duplicate pairs in Dance production, unnamed. Which
  pairs merge/drop?*
- **Q-D3.** *Four samples rate non-existent topic `xda0034`. Drop those 4
  ratings, or restore the missing topic (what was it)?*
- **Q-D4.** *All seven frozen Dance categories were retained as stance,
  though the synthesis names only three. Confirm the other four stay as
  stance.*
- **Q-D5.** *"Feedback on the Floor" exists twice (`xda0082` production,
  `dan0048` tip). Merge them, rename one, or keep both?*
- **Q-Q1.** *Maren, Theo and Priya were dropped (named persons, no stance,
  no emblems). Confirm the deletion — their ratings are gone with them.*
- **Q-Q2.** *12 one-word Quest names kept (rename would duplicate/destroy
  meaning). Accept, or supply question-form names?*
- **Q-Q3.** *1 near-duplicate pair in Quest production, unnamed. Which pair
  merges/drops?*
- **Q-Q4.** *All seven frozen Quest categories were retained as stance,
  though the synthesis names only three. Confirm the other four stay as
  stance.*

### Group C (Matter, Discourse, Nous, Sex)

- **Q-C1 — Matter inventory source.** *The synthesis describes the
  inventory as production domain topics ("which areas I work in or
  follow"); the pre-built inventory file was folded in instead. If production
  topics re-tagged as inventory was wanted instead, that is a different
  build — which is it?*
- **Q-C2 — Matter cost-and-scaling.** *Does the owner want a cost-and-scaling
  / engineering-economics block added to Matter?*
- **Q-C3 — Cap compliance on all four skins** (Matter 13, Discourse 11, Nous
  7, Sex 28 over cap). *Remove the over-cap archetypes, accept them as-is,
  or authorize a rating-surgery pass?* (Covered by G1 — listed here as asked.)
- **Q-C4 — Nous inventory scope.** *Keep the 18-topic pre-built inventory,
  or trim it to just the practice topics (meditation, psychedelic research,
  neurotech, AI companions, etc.)?*
- **Q-C5 — Nous "Leftovers" pole + intensity defects.** *Authorize a fix
  pass — rewrite the "Leftovers" pole and recompute the xno0042–xno0050
  intensities from the stored poles?* (The 126 records are the line-widget
  convention of §6, counted per rating — see G2.)
- **Q-C6 — Sex redo block.** *Fold in the branch tip's 6-topic "Positions
  and Preferences" block + 2 samples (810c450), or leave them out?*
- **Q-C7 — Sex stance statistics: 0% sourced.** *Commission sourced figures
  for the stance topics, or ship the stance map unsourced?*
- **Q-C8 — Discourse renames.** The 30 one-word names were set to the full
  `question` field verbatim — long map labels, duplicating the question
  field. *Short question-style names instead, or keep as is?*

### Group D (Simul, Praxi, Bio, Lingua, Philos, Dharma, Fast, Voca, Tech, Polis)

- **Q-D-a — Simul stance archetypes.** *Keep "The Simulation
  Optimist/Skeptic" as stance archetypes? (They pre-load a position;
  synthesis lists it as open.)*
- **Q-D-b — Oversized categories.** *Split Simul Methods (18), Praxi
  Uncertainty & Data (18), Polis Economy (24) / Democracy & Government (26)?
  No split names were supplied — needs names before it can be done.*
- **Q-D-c — "X vs. Y" / one-word renames.** *Rewrite "X vs. Y" names (32 in
  Praxi) and one-word topic names (Dharma 16, Voca 13) as questions?
  Replacement wording was not supplied — needs wording.*
- **Q-D-d — Fast merge.** *Merge "Breaking the fast" + "Breaking the fast
  early" (and decide what happens to the dropped topic's ratings)?*
- **Q-D-e — Inventory artwork/glyphs.** *Bio/Philos/Polis inventory: 19
  inventory archetypes have no emblem artwork and 78 inventory topics have
  no glyphs — commission artwork, or drop the inventory archetypes?*
  (Covered by G4 — listed here as asked.)
- **Q-D-f — Line-widget intensity.** *Re-derive intensity as the line value,
  or keep the stored separate magnitude?* (Covered by G2.)
- **Q-D-g — Pole sign violations (20 per Group D's count; 28 per the final
  validator's count — see §6).** *Fix intensity sign to match the largest
  pole? Changes shipped production data — needs the owner's word.* (Covered
  by G3.)
- **Q-D-h — Topics the syntheses ask for but no source provides.**
  *Philosophy-of-mind / existentialism depth (Philos); further Taoic topics
  (Dharma); deeper contraindication/safety topics (Fast); dated-snapshot
  marker format for legislation topics (Tech) — build new research, or drop
  the asks?*
- **Q-D-i — Polis dated editions + thin sourcing.** *Confirm the dated
  platform editions stay (kept per the brief, against the synthesis's "latest
  edition only") — and confirm the thin independent sourcing (4%) is
  acceptable until the research lane adds statistics.*
- **Q-D-j — Voca file name.** *Confirm the merged output belongs at
  `vocapades.json` (the name the repo actually uses) rather than
  `vocacapades.json`.*
- **Q-D-k — Praxi emblem collision.** *`pra-bayesian.svg` /
  `pra-frequentist.svg` are the independent portraits, now also serving the
  production archetypes. A distinct portrait for the production pair is owed,
  or the sharing is accepted?*

## 10. Timing (America/Chicago)

Wall clock for the whole merge: 2026-12-02 ~21:51–22:50 CST. Workers ran in
parallel; per-group elapsed is wall time inside each group (reading +
judgement + verification — the merge scripts themselves run in seconds per
skin).

| Phase | Elapsed |
|---|---|
| Group A — Chem, Theori, Quanta, Experi (incl. building experi-inventory.json) | ~15 min (21:51–22:03) |
| Group B — Aesth, Fores, Sage, Flex, Meta-Indaba, Dance, Quest | ~2 h 10 min per the worker's timing table (session 21:51; delivered ~22:03 — the worker's per-skin estimates sum higher than the wall clock; table as recorded in group-b-summary.md) |
| Group C — Matter, Discourse, Nous, Sex | ~10 min (21:51–22:01) |
| Group D — Simul, Praxi, Bio, Lingua, Philos, Dharma, Fast, Voca, Tech, Polis | ~6 min (21:51–21:57) |
| Coordinator final validation (all 25 skins, corrected intensity check) | ~20 min |
| Coordinator repair (§8: 467 ratings, format-preserving, re-validated) | ~10 min |
| Merge report (this file) + commit + push + read-back verification | ~15 min |

## 11. Files changed, and what is NOT done

**On the branch (to commit):** 25 modified root JSONs
(`aesthcapades.json`, `biocapades.json`, `chemcapades.json`,
`dancecapades.json`, `dharmacapades.json`, `discoursecapades.json`,
`expericapades.json`, `fastcapades.json`, `flexcapades.json`,
`forescapades.json`, `linguacapades.json`, `mattercapades.json`,
`metaindabacapades.json`, `nouscapades.json`, `philoscapades.json`,
`poliscapades.json`, `praxicapades.json`, `quantacapades.json`,
`questcapades.json`, `sagecapades.json`, `sexcapades.json`,
`simulcapades.json`, `techcapades.json`, `theoricapades.json`,
`vocapades.json`); 533 new files under `images/emblems/` (independent
archetype SVGs copied from the run01 branch); this directory
(`independent-research/nole-run01-merge/`: this report, the four group
summaries, `final-validation.json`, `dangling-repair-log.json`,
`validate_merged_all.py`, `repair_dangling.py`, `experi-inventory.json`).

**NOT done, and not claimed:** nothing is merged to main; nothing is
deployed; no FlexCapades copy was touched (the app's skin copies are synced
by the normal deploy path, not by this branch). The app does not yet split
by layer (§2). No owner question in §9 has been answered. No emblem artwork
was commissioned or drawn. No ratings were altered except the §8 repair and
the prunes recorded in §5. The gap-analysis re-run that this merge was
waiting on is a separate decision (whether it now runs against these merged
taxonomies or the production ones is still open). The `independent-research/
nole-run01` branch was not touched.
