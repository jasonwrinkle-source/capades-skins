# Group B merge summary — Nole run01 (Aesth, Fores, Sage, Flex, Meta-Indaba, Dance, Quest)

Worker: YoBiche (subagent). Worktree: `/home/hatch/workspace/scratch/nole-run01-merge/`,
branch `yobiche/nole-run01-merge-2026-12-02`. Started 2026-12-02 21:51 CST.
**Nothing committed, nothing pushed.** The coordinator commits.

## Scope and method

- Overwrote in place only the seven files: `aesthcapades.json`, `forescapades.json`,
  `sagecapades.json`, `flexcapades.json`, `metaindabacapades.json`, `dancecapades.json`,
  `questcapades.json`. No other skin JSON touched by this worker.
- Sources per skin: production JSON (worktree root, base) + frozen independent JSON
  (`scratch/nole-run01-merge-inputs/frozen/<skin>capades.json`) + that skin's synthesis
  (`comparison/<skin>-synthesis.md`, authoritative) and comparison file. Fores also folded
  in the pre-built `comparison/inventory/fores-inventory.json`. Dance/Quest also folded in
  the post-freeze dbdb722 give/receive topics from the branch tip
  (`origin/independent-research/nole-run01`, `skins/<skin>capades.json`).
- **Merge policy where a synthesis names a class but no items:** retain everything from
  both sources except items the synthesis names specifically. Class-level removals without
  an enumeration (near-duplicate pairs, unlisted categories) were NOT executed by guesswork;
  each is listed below as an exact owner question. Rationale: the comparisons themselves say
  the pairs were not enumerated / the cause was not examined, and deleting unlisted work
  would be silent loss. The one exception class executed mechanically is Sage's
  pure-company-ranking topics (see Sage), where "every pole is a bare company name" is an
  enumerable, auditable rule.
- Every topic in every merged file carries an explicit `"layer"` field (`"stance"` or
  `"inventory"`), assigned per the synthesis. No existing schema field was removed or
  renamed. Top-level fields (`skin`, `name`, `domain`, `meter`, `about`, `scribe`,
  `sceneSetter`, `defaultLayout`) are kept from production in all seven files; `about` /
  `scribe` / `sceneSetter` were NOT rewritten to describe the two layers (follow-up, see
  owner questions). The production `meter` word is kept in all seven (frozen meters
  differed: Fores fidelity vs belief; Sage conviction vs allegiance; Flex conviction vs
  stake; Dance practice vs groove; Quest practice vs fun).
- **No new topic IDs were created and no ID was remapped.** Every topic/sample ID in the
  merged files comes from production, frozen, the pre-built Fores inventory file
  (`xfo5001`–`xfo5018`, `xfoc51`–`xfoc56`), or the dbdb722 tip (`dan0043`–`dan0048`,
  `que0045`–`que0050`). Retired, never to be reused: Meta-Indaba category IDs `xmic03`,
  `xmic05` (merged away, see below).
- Ratings were carried over faithfully from both sources. No cross-source ratings were
  invented. The only rating changes are the ones the merge itself forces, all recorded
  per skin below: Sage (ratings stripped for 5 removed topics), Dance/Quest (tip ratings
  grafted for the 6 new topics), Fores (inventory samples' `skin` fields rewritten
  `forescapades-inventory` → `forescapades`).
- File formats match each file's own HEAD format: six files stay minified single-line
  (production style); `questcapades.json` stays pretty-printed, 2-space indent (its HEAD
  format). (Quest's git diff therefore looks large; it is the added frozen content, not a
  reformat — verified by structural diff against the pre-merge backup.)
- **Shared worktree note:** sibling merge workers are active in the same worktree at the
  same time (other skins were rewritten pretty-printed 03:56–03:57 UTC and emblems added
  for other skins). The `git status` of the worktree therefore shows their changes too.
  This worker's changes are exactly: the 7 files above + 183 emblem SVGs copied into
  `images/emblems/` (listed per skin below). Nothing else of mine.

## Emblems (all seven skins)

- Copied 183 emblem SVGs from the run01 branch
  (`independent-research/nole-executor-2026-12-01-run01/images/emblems/`) into the worktree
  `images/emblems/` via `git archive` + copy — one per frozen sample brought in:
  Aesth 19, Fores 24, Sage 30, Flex 30, Meta-Indaba 26, Dance 27, Quest 27. All 183
  verified present after copying.
- **99 emblem files are still missing in the worktree** (emblem field present in the JSON,
  file absent). 94 of these are **pre-existing production gaps**: the files are absent
  from capades-skins `origin/main` as well (main tracks only 68 emblem files) and from the
  run01 branch — they were never in this repo. Per skin: Aesth 8, Fores 58, Flex 6,
  Dance 10, Quest 12, Sage 0, Meta-Indaba 0. The other 5 are the Fores inventory
  archetypes (`forescapades-inventory-1` … `-5`), whose emblems were never drawn (the
  inventory notes say so). No artwork was invented. Owner question (global Q1 below):
  where do the production emblem SVGs live (presumably the app repo) and should they be
  copied into capades-skins, and who draws the 5 inventory emblems?

## Rating-contract verification (all seven skins)

Checked every carried-over rating with exact `Fraction` arithmetic under this model,
which was verified against the independent side's own stored data:

- `receptivity = round-half-even(openness × advocacy)` applies to the **non-intensity
  poles** (including the `line` value on trilinear-line topics). `intensity` is defined
  as the signed largest-|value| pole — it is NOT re-derived from openness (verified: the
  stored per-(archetype,topic) openness CSVs on the run01 branch reproduce receptivity
  exactly for frozen Aesth/Sage/Flex/Meta-Indaba — 0 mismatches in 798+1320+1380+1066
  ratings — and for frozen Fores the only mismatches are on the `intensity` pole itself,
  where stored `receptivity.intensity` follows signed-max instead of the formula).
- Trilinear-line ratings (`{intensity, line}`) are exempt from the intensity==signed-max
  check: production stores intensity there as a separate third number (Flex's own topic
  `xfl0004` says so). Openness consistency is still checked on the `line` value.
- **Result: 0 contract problems in Aesth, Sage, Flex, Meta-Indaba, Dance, Quest.**
  Fores has 8 flags, all carried-over production data, all left unchanged: on the two
  monopole-slider topics `xfo0013` (Providence and evil) and `xfo0064` (Knowledge of God
  and revelation), the four Reformed creed samples (`for-reformed-1986`, `-1934`,
  `-1646`, `-1563`) have an `advocacy` dict with **no `intensity` key at all**
  (e.g. `{"providence-and-evil": 90}`) while their `receptivity` does carry one
  (`{"intensity": 32, "providence-and-evil": 32}`). Owner question: backfill
  `advocacy.intensity` on those 8 ratings, or leave the production shape as is?

## Inventory validator

`comparison/inventory/validate_inventory.py` run against the standalone
`fores-inventory.json` (with its `REPO` path pointed at the worktree so it can find
`questcapades.json`): **`fores-inventory.json: 18 topics, 6 categories, 5 archetypes,
80+ per archetype [2, 2, 2, 3, 3]; 0 FAIL`**. The file was folded in as-is (topics,
categories, samples); only the 5 samples' `skin` fields were rewritten to
`forescapades` and `emblem` fields added (files missing — see Emblems).

## Counts at a glance

| Skin | Production before (topics / poles / samples) | Frozen independent (topics / poles / samples) | Merged after (topics / poles / samples) | Layers stance / inventory |
|---|---|---|---|---|
| Aesth | 50 / 140 / 9 | 42 / 94 / 19 | 92 / 234 / 28 | 42 / 50 |
| Fores | 118 / 342 / 58 | 42 / 125 / 24 | 178 / 467 / 87 | 136 / 42 |
| Sage | 54 / 182 / 16 | 44 / 116 / 30 | 93 / 278 / 46 | 44 / 49 |
| Flex | 32 / 94 / 8 | 46 / 102 / 30 | 78 / 196 / 37 | 46 / 32 |
| Meta-Indaba | 57 / 114 / 8 | 41 / 87 / 26 | 98 / 201 / 34 | 57 / 41 |
| Dance | 85 / 40 / 11 | 42 / 99 / 27 (+6 tip topics) | 133 / 139 / 38 | 43 / 90 |
| Quest | 82 / 54 / 20 | 44 / 98 / 27 (+6 tip topics) | 132 / 152 / 44 | 44 / 88 |

Counts are recursive (topics inside subcategories included — the flat count understates
production: Aesth "33" is really 50, Fores "9" is really 118, Sage "12" is really 54,
Dance "23" is really 85, Quest "34" is really 82). Samples column counts archetypes +
samples of kind `sample` together; Sage merged is 38 archetypes + 8 kind-`sample`
(product snapshots); all other merged skins are all kind-`archetype`.

---

## Aesthcapades

- **Before:** 50 topics / 140 poles / 9 archetypes, 7 categories (Taste & Judgment holds
  17 topics in 3 subcategories: Beauty & Value 7, Form & Meaning 5, Artist & Audience 5).
  **Frozen:** 42 / 94 / 19, 6 categories. **After:** 92 / 234 / 28.
- **Kept from production (inventory, 50):** all domain tastes — Visual Art 6, Music &
  Sound 4, Story & Word 8, Beauty & Adornment 3, Space & Place 3, Taste & Judgment 17,
  Food & Flavor 9.
- **Folded in from independent (stance, 42):** all six frozen categories — Beauty and
  Judgement 7, What Art Is 7, Taste, Class and Culture 7, Making, Machines and
  Authenticity 7, Museums, Money and Heritage 7, Criticism, Experience and Education 7 —
  plus all 19 independent archetypes and their sourced statistics (carried in the topics'
  existing fields).
  - Note on scope: the synthesis's stance bullet names only What Art Is, Making/Machines/
    Authenticity, and Museums/Money/Heritage, and its Retain list names the same three.
    The other three frozen categories are philosophy/policy by subject (beauty, class and
    culture, criticism/education), not taste inventory, and the Remove-or-demote section
    does not direct dropping them — so all 42 were retained as stance. Owner Q-A3 below.
- **Renamed (one-word names → questions, synthesis-directed):** 19 of the 21 one-word
  production names, each replaced by the topic's own existing `question` field (text up to
  its first `?`): `Depiction` → "How much do you want art to look like the world vs.
  depart from it?", `Era` → "Do you trust the old masters or the new edge?",
  `Materiality`, `Performance`, `Fiction`, `Tragedy`, `Style`, `Fashion`, `Architecture`,
  `Interiors`, `Landscape`, `Culture`, `Imperfection`, `Eating`, `Heat`, `Dining`, `Keto`,
  `Meals`, `Food` (full old→new list is in the merge log `/tmp/merge_report.json`). IDs
  unchanged; `question` fields unchanged. One rename caught in review and fixed: an
  early splitter broke on the abbreviation "vs." and produced the fragment "depart from
  it?" for `xae0001`; corrected to the full question before delivery.
  - **Not renamed (2):** `xae0011` Enhancement ("Attitudes toward makeup, grooming,
    cosmetic procedures, enhancement." — a statement, no question form in the source) and
    `xae0019` Amount ("The meta-aesthetic stance — the one that predicts most of the
    others." — likewise). Owner Q-A2.
- **Reorganise:** the synthesis says "split the 17-topic Taste & Judgment category".
  No restructure was done: the category is **already split** into the 3 subcategories
  above (Beauty & Value / Form & Meaning / Artist & Audience, ids `xaes01`–`xaes03`).
  Promoting them to top level would only lose the parent category's `about` text and
  churn IDs for no information gain. Owner Q-A4 if top-level promotion is still wanted.
- **Add (not built):** "Performing arts and games as an art form" — neither source has
  any such topic (comparison §11: no topic in either names film, theatre or games), so
  nothing was invented. Owner Q-A1.
- **Layer split:** stance 42 (all frozen), inventory 50 (all production).
- **New IDs / remaps:** none.
- **Emblems copied:** 19 (all frozen archetypes). Missing files: 8 production
  (`aesth-classicism`, `aesth-romanticism`, `aesth-modernism`, `aesth-postmodernism`,
  `aesth-omnivore`, `aesth-formalist-purist`, `aesth-avant-garde-provocateur`,
  `aesth-everyday-epicurean`); 1 production emblem was already in the repo
  (`aesth-documentary-photographer`).
- **Validation:** parses; topic/sample sets reconcile exactly (prod ∪ frozen, nothing
  added or dropped); no duplicate topic/sample/category IDs; every topic has `layer`;
  every sample has an `emblem` field; every sample's `count` == number of ratings;
  no dangling rating refs; no unresolved topic `archetype` refs; rating contract 0
  problems. One duplicate topic **name** (IDs differ): "Separating Art from Artist" —
  `xae0035` (production) vs `aesth0021` (frozen). Owner Q-A5.
- **Owner questions:**
  - **Q-A1.** The synthesis says to add performing arts and games as an art form, but
    neither source provides any such topics. Should new topics be researched/built, and
    by whom — or is the addition dropped?
  - **Q-A2.** `Enhancement` (xae0011) and `Amount` (xae0019) are still one-word names
    because their `question` fields are statements, not questions. What question-form
    names should they get — or are one-word names acceptable for these two?
  - **Q-A3.** I retained all six frozen categories as stance, including Beauty and
    Judgement, Taste/Class/Culture, and Criticism/Experience/Education, which the
    synthesis's stance bullet does not name. Confirm they stay as stance — or should
    some be dropped or moved to inventory?
  - **Q-A4.** Taste & Judgment is already split into 3 subcategories. Is that enough,
    or do you want the subcategories promoted to top-level categories?
  - **Q-A5.** "Separating Art from Artist" exists twice (`xae0035` production,
    `aesth0021` frozen). Same topic under two IDs, or two distinct topics needing
    disambiguating names?

---

## Forescapades

- **Before:** 118 topics / 342 poles / 58 archetypes (creed/confession documentary
  archetypes), 7 categories. **Frozen:** 42 / 125 / 24, 7 categories. **After:** 178 /
  467 / 87.
- **Kept from production (94 stance + 24 inventory):**
  - Stance, marked `"advanced": true` (see below): all doctrinal topics — God 26,
    Scripture & Authority 24, Community & Leadership 11, Salvation & Grace 13,
    Last Things 9, plus the stance side of Life & Morality (Intimacy 6, sanctity of
    life 5).
  - Inventory (24): all of Ritual & Worship 15 (Sacraments & ordinances 6, Liturgy &
    devotion 5, Sacred time & pilgrimage 4) + Life & Morality's `daily observance` 6
    (Alcohol and substance use, The Lord's Day, Oaths and swearing, Modesty and dress,
    Dietary law, Asceticism vs. Sanctified Joy) + `Stewardship` 3 (Tithing and giving,
    Gambling, Usury and interest (riba)). Subcategory IDs for the two Life & Morality
    inventory subcats: `xfos12`, `xfos13`.
  - The synthesis calls the inventory "a limited religious-practice inventory" and says
    "practice-facing Life & Morality topics". Intimacy and sanctity-of-life topics are
    moral positions, so they went to stance; Stewardship is the boundary call (2 of its
    3 topics are things you do). Owner Q-F1.
- **Folded in from independent (stance, 42):** all seven frozen categories (God,
  Prophecy and Scripture 8; Authority, Leadership and Worship 5; Salvation and the Last
  Things 5; Gender, Sexuality and Family 6; Membership and Boundaries 7; Land, Holy
  Places and Public Life 6; Institutions and Modern Life 5), all 24 role archetypes,
  sourced statistics carried in the topics' existing fields.
- **Folded in from the pre-built inventory file (inventory, 18 topics + 5 archetypes):**
  all six categories (`xfoc51` Worship and prayer, `xfoc52` Study, `xfoc53` Music and
  art, `xfoc54` Community life, `xfoc55` Places and pilgrimage, `xfoc56` Conversation
  and history), topics `xfo5001`–`xfo5018`, archetypes The Regular Worshipper, The
  Scholar, The Culture Lover, The Community Helper, The Curious Traveller
  (`forescapades-inventory-1` … `-5`). Their `skin` fields (top-level and payload) were
  rewritten `forescapades-inventory` → `forescapades`; their int ratings (single
  affinity, −100…100) carried as-is; `emblem` fields added pointing at
  `images/emblems/forescapades-inventory-N.svg` (files do not exist — never drawn).
  Inventory validator: **0 FAIL** (see above).
- **"Advanced" marking:** the synthesis says "mark denominational topics as advanced".
  There is no `advanced` mechanism in the schema and no enumeration of which topics
  count as denominational, so I implemented the reading the consolidated report §6.5
  supports — production doctrine as the advanced layer: all 94 retained production
  stance topics carry `"advanced": true`; the 42 frozen core stance topics do not.
  Owner Q-F2.
- **Reorganise (not restructured):** "Split the 26- and 24-topic categories" — God (26)
  and Scripture & Authority (24) are **already split** into subcategories (God: the
  nature of God 7, Christ 3, the fallen world 6, the covenant 6, anchors of faith 4;
  Scripture: the Word 8, the Law 4, sacred office 9, Prophecy 3; ids `xfos01`–`xfos09`).
  No promotion was done, for the same reason as Aesth. Owner Q-F3.
- **Remove-or-demote (checked, nothing to do):** "Pole text where label and description
  are identical" — no pole in the current production JSON has a `description` field at
  all (poles are `{key, label}` only), and no label contains a duplicated phrase
  (0 colon-duplication hits across all 342 poles). The comparison's example
  ("Sacred Tradition is equally authoritative: …") does not appear in the current file;
  it must describe the research document or an older version. "Duplicated topics" (5
  near-duplicate pairs, comparison §4) are not enumerated anywhere — not dropped.
  Owner Q-F6.
- **Add (not built):** "Jewish and Muslim doctrinal topics at the depth production gives
  Christianity" — no source provides them. Owner Q-F5.
- **Layer split:** stance 136 (42 frozen + 94 production), inventory 42 (24 production +
  18 pre-built).
- **New IDs / remaps:** none (inventory IDs are the pre-built file's own).
- **Emblems copied:** 24 (all frozen archetypes). Missing files: 63 — all 58 production
  creed archetypes (many share files, e.g. `for-methodist.svg` serves 5 dated Methodist
  samples) + the 5 inventory archetypes.
- **Validation:** parses; topic/sample sets reconcile exactly (prod ∪ frozen ∪ inventory
  file); no duplicate topic/sample/category IDs; every topic has `layer`; every sample
  has an `emblem` field; every sample's `count` == number of ratings; no dangling rating
  refs; no unresolved topic `archetype` refs; rating contract: 8 flags (see
  Rating-contract section — missing `advocacy.intensity` on `xfo0013`/`xfo0064` for 4
  Reformed samples), all else 0. One duplicate topic **name**: "Pilgrimage" —
  `xfo0090` (production) vs `xfo5013` (pre-built inventory). Owner Q-F4. One-word
  production names remain: 21 (synthesis did not direct renames for Fores).
- **Owner questions:**
  - **Q-F1.** Inventory boundary: I put Ritual & Worship + daily observance +
    Stewardship in inventory, and Intimacy + sanctity of life in stance. Is Stewardship
    (tithing/giving, gambling, usury) practice or stance — and is any Intimacy topic
    practice-facing enough to move?
  - **Q-F2.** I marked all 94 retained production stance topics `"advanced": true`
    (production doctrine = advanced layer). Is that the right marker — or should
    `advanced` mean only per-tradition denominational topics, and if so which topics,
    and under what field name?
  - **Q-F3.** God (26) and Scripture & Authority (24) are already split into
    subcategories. Is that enough, or promote the subcategories to top level?
  - **Q-F4.** "Pilgrimage" exists twice (`xfo0090` production, `xfo5013` inventory).
    Rename one, or are they distinct enough to keep?
  - **Q-F5.** Should Jewish and Muslim doctrinal topics be built to Christian depth —
    new research — or is the addition dropped?
  - **Q-F6.** The comparison counts 5 near-duplicate pairs in production but names
    none. Which pairs should merge or drop?
  - **Q-F7.** 8 ratings lack `advocacy.intensity` (4 Reformed samples × `xfo0013`,
    `xfo0064`). Backfill the missing key, or leave production's monopole-slider shape?
  - **Q-F8.** 58 production emblem files + 5 inventory emblems are missing (see
    Emblems). Where do the production SVGs live, and who draws the 5 inventory ones?

---

## Sagecapades

- **Before:** 54 topics / 182 poles / 16 samples (8 user-type archetypes + 8
  kind-`sample` product snapshots: ChatGPT, Gemini, Grok, Claude, DeepSeek, Llama,
  Mistral, Qwen — all dated 2026). **Frozen:** 44 / 116 / 30. **After:** 93 / 278 / 46
  (38 archetypes + 8 kind-`sample`).
- **Kept from production (inventory, 49):** all production topics except the 5 removed
  below — Paying and access 10 (minus none), Open and closed 9 (minus 2: see below),
  Trust and truth 6 (minus 3), Loyalty and switching 5, The assistant's role 5 (minus
  2), Which-model-for-which-job 10 (minus 2). All 16 production samples kept, including
  the 8 product snapshots (they are dated 2026 snapshots; the synthesis's Retain list
  names user-type archetypes but never directs dropping the snapshots). Owner Q-S4.
- **Folded in from independent (stance, 44):** all seven frozen categories
  (Capabilities and Limits 7, Measuring Models 6, Judgment and Values 7, Honesty/
  Sycophancy/Deception 6, Alignment and Control 7, Models at Work in the World 6,
  Building and Keeping Models 5) + all 30 institution/role archetypes. Frozen has zero
  company-named poles (verified).
- **Removed (synthesis: "Poles that rank named companies"):** 5 topics whose poles are
  **bare company/model names with no other content** — the enumerable half of the
  directive:
  - `xsa0005` The everyday assistant (ChatGPT / Gemini / Grok / Claude)
  - `xsa0042` Recommending a model (ChatGPT / Claude / Gemini / Grok)
  - `xsa0017` Best open model (DeepSeek / Llama / Mistral / Qwen)
  - `xsa0025` Most trusted model (Claude / ChatGPT / Gemini / Grok)
  - `xsa0041` Most responsible company (Anthropic / OpenAI / Google / xAI)
  - Their ratings were stripped from all 16 production samples (5 ratings each) and
    each sample's `count` reset 54 → 49. No frozen sample rated them (separate ID
    namespace). No category was left empty.
- **Kept but flagged (the other half):** 15 further topics whose poles lead with a
  company/model name but carry a descriptive quality in parentheses, e.g. `xsa0001`
  Best model for writing ("Claude (careful, human-sounding prose)"), `xsa0002`,
  `xsa0003`, `xsa0004`, `xsa0047`, `xsa0006`, `xsa0007`, `xsa0043`, `xsa0044`,
  `xsa0048`, `xsa0045`, `xsa0049`, `xsa0046`, `xsa0050`, `xsa0038`. These were kept
  unchanged: the synthesis simultaneously says to retain the Which-model topics and to
  remove company-ranking poles, and the two cannot both be satisfied mechanically —
  deleting all 15 would empty the retained Which-model category, and relabelling poles
  to bare qualities collapses distinctions (e.g. `xsa0006` would get two poles both
  reading "Image generation", and "Gemini (Nano Banana)" would reduce to nothing).
  Owner Q-S1 — this is the one substantive Sage decision outstanding.
- **Not built:** "A snapshot date for each time-sensitive topic" — no topic-level date
  field exists in the schema and no source supplies one; the production samples already
  carry `date: 2026`. Owner Q-S3. Near-duplicate 'best model for X' topics (23 pairs,
  comparison §4, "cause was not examined") — not enumerated, not dropped. Owner Q-S2.
  One-word names remain (4: `xsa0051` Self-hosting, `xsa0022` Hallucinations, `xsa0023`
  Citations, `xsa0026` Benchmarks) — the synthesis does not direct renames for Sage.
- **Layer split:** stance 44 (all frozen), inventory 49 (all retained production).
- **New IDs / remaps:** none.
- **Emblems copied:** 30 (all frozen archetypes). Missing files: **0** — every merged
  Sage sample's emblem file exists (all 16 production + all 30 frozen).
- **Validation:** parses; topic/sample sets reconcile exactly
  (prod − 5 dropped topics ∪ frozen); no duplicate topic/sample/category IDs; every
  topic has `layer`; every sample has an `emblem` field and file; every sample's
  `count` == number of ratings (49 for production samples, unchanged counts for frozen);
  no dangling rating refs; no unresolved topic `archetype` refs; rating contract 0
  problems; no duplicate topic names.
- **Owner questions:**
  - **Q-S1.** 15 topics still rank named companies in their poles (listed above).
    Delete them too (inventory falls to 34 topics and Which-model empties), relabel
    poles to bare qualities (accepting duplicates/empties on some), or keep them as a
    dated-2026 snapshot of the model lineup?
  - **Q-S2.** 23 near-duplicate pairs in production, cause unexamined and pairs
    unnamed. Which topics should merge or drop?
  - **Q-S3.** Time-sensitive topics need a snapshot date. Should a `snapshotDate`
    (or similar) field be added to topics — and if so, under what name, on which
    topics, with what value (2026, from the samples)?
  - **Q-S4.** The 8 product snapshots (ChatGPT, Gemini, Grok, Claude, DeepSeek, Llama,
    Mistral, Qwen) were kept as dated 2026 samples. Confirm they stay — or should the
    inventory be fully product-neutral, samples included?
  - **Q-S5.** 4 one-word names remain (Self-hosting, Hallucinations, Citations,
    Benchmarks). Rename to questions, or leave?

---

## Flexcapades

- **Before:** 32 topics / 94 poles / 8 archetypes, 7 categories (Rating 5, Comparing 4,
  Planning the night 5, Keeping it 4, Guarding it 3, Learning it 4, Shaping it 7).
  **Frozen:** 46 / 102 / 30, 7 categories. **After:** 78 / 196 / 37.
- **Kept from production (inventory, 32):** all feature-usage topics, first-person
  poles untouched (Palimpsest, Minus, the veil, the guide, and the rest).
- **Folded in from independent (stance, 46):** all seven frozen design-question blocks
  (First Run and Onboarding 6, Rating and Measurement 7, Comparison and Matching 6,
  AI-Written Output 6, Privacy and Data 7, Adult Content, Safety and Care 6, Building,
  Money and Growth 8) + all 30 stakeholder archetypes (regulators, standards editors,
  safety officers, users).
- **Removed (synthesis-directed, named):** the person-specific archetype
  `the-lawgiver` ("The Lawgiver" — described as the project's lawgiver who "ruled every
  line on this map", i.e. the owner). Sample deleted with its ratings. No production
  topic references it (verified: no topic `archetype` field names it). Its emblem file
  (`images/emblems/flexcapades-the-lawgiver.svg`) was already absent from the repo; no
  file was deleted.
- **Not built:** "Real usage data when the app has it" — no source. One-word names
  remain (7: `xfl0004` Intensity, `xfl0011` Heat, `xfl0012` Scribe, `xfl0013` Profiles,
  `xfl0014` Palimpsest, `xfl0018` Privacy, `xfl0019` Analytics) — the synthesis does
  not direct renames for Flex; note their `question` fields are long (up to ~250 chars)
  and would make poor names. Owner Q-X2.
- **Layer split:** stance 46 (all frozen), inventory 32 (all production). Flex remains
  a skin with both layers, per the owner decision recorded in the synthesis.
- **New IDs / remaps:** none.
- **Emblems copied:** 30 (all frozen archetypes). Missing files: 6 production
  (`flexcapades-the-witness`, `-the-builder`, `-the-tester`, `-the-munch-regular`,
  `-the-lurker`, `-the-open-book`); `flexcapades-the-convenor` was already in the repo.
- **Validation:** parses; topic/sample sets reconcile exactly
  (prod ∪ frozen, minus `the-lawgiver`); no duplicate topic/sample/category IDs; every
  topic has `layer`; every sample has an `emblem` field; every sample's `count` ==
  number of ratings; no dangling rating refs; no unresolved topic `archetype` refs;
  rating contract 0 problems (1 near-miss under the stricter first model — see
  Rating-contract section — resolves to 0 under the verified model); no duplicate
  topic names.
- **Owner questions:**
  - **Q-X1.** `about` / `scribe` / `sceneSetter` still describe usage only. Should
    they be updated to mention the design-stance layer?
  - **Q-X2.** 7 one-word names remain (Intensity, Heat, Scribe, Profiles, Palimpsest,
    Privacy, Analytics). Rename to questions (their question fields are very long),
    or leave?
  - **Q-X3.** 6 production emblem files missing (see Emblems).

---

## Meta-Indabacapades

- **Before:** 57 topics / 114 poles / 8 archetypes, 13 categories of 3–8 topics.
  **Frozen:** 41 / 87 / 26, 7 categories. **After:** 98 / 201 / 34.
- **Kept from production (stance, 57):** all 13 categories' topics — the values map.
  The synthesis's stance bullet names Covenant, Recognition, Dialogue ethics and
  founding authorship, and its Retain list names the first three; the other nine
  categories (Experience of difference, Discovery, Identity and belonging, Intellectual
  affection, Openness and conviction, Shared possibilities, Boundaries and stakes,
  Technology, Community examination) are values topics by subject, and no removal is
  directed for them — all retained as stance. Owner Q-M2.
- **Folded in from independent (inventory, 41):** all seven frozen procedure
  categories (Consensus, Consent or Majority 6; Facilitation and Process 6; Who Gets a
  Seat 6; Dissent and the Minority 6; Traditions of Meeting 6; Conflict and Mediation
  5; How Meetings End 6) + all 26 role archetypes (COP presidency negotiator, WTO
  council chair, IETF working-group chair, Quaker clerk, IPCC plenary officer,
  traditional council elder, and 20 more).
- **Reorganise (synthesis: "Reduce the 13 categories", "Categories of 3 topics
  (merge)"): ** the three 3-topic categories were merged into one category:
  `xmic01` **"Experience, discovery and affection"** (9 topics: Difference, Threat,
  Affinity, Self, Interpersonal, Collective, Admiration, Curiosity, Cultivation — in
  that order). Category IDs `xmic03` (Discovery) and `xmic05` (Intellectual affection)
  are retired and must never be reused. Categories: 13 → 11 production-side
  (18 total with frozen). The merged category has no `about` (none of the three had
  one — production Meta-Indaba categories carry no `about` field).
- **Renamed (one-word names → questions, synthesis-directed):** all 44 one-word
  production names, each replaced by its own existing `question` field (all are real
  questions ending in `?`, 40–110 chars). This also fixed the duplicate name
  "Criticism" (`xmi0034` vs `xmi0039` — now two distinct questions). IDs unchanged;
  `question` fields unchanged. Full list in `/tmp/merge_report.json`.
- **Layer split:** stance 57 (all production), inventory 41 (all frozen).
- **New IDs / remaps:** none (merged category reuses `xmic01`).
- **Emblems copied:** 26 (all frozen archetypes). Missing files: **0** — every merged
  Meta-Indaba sample's emblem file exists.
- **Validation:** parses; topic/sample sets reconcile exactly (prod ∪ frozen);
  no duplicate topic/sample/category IDs (after retiring `xmic03`/`xmic05`); every
  topic has `layer`; every sample has an `emblem` field and file; every sample's
  `count` == number of ratings; no dangling rating refs; no unresolved topic
  `archetype` refs; rating contract 0 problems; no duplicate topic names;
  **one-word names remaining: 0**.
- **Owner questions:**
  - **Q-M1.** The merged category is named "Experience, discovery and affection"
    (join of the three names). Confirm the name — or a different name / different merge
    targets for the small categories?
  - **Q-M2.** All 13 production categories were kept as stance, though the synthesis
    names only four as the stance feed. Confirm the other nine stay as stance.
  - **Q-M3.** The frozen procedure topics name real practices (Quaker discernment,
    Ubuntu, etc.); the comparison notes this risks reading as endorsement. Accept as
    is?
  - **Q-M4.** "Add statistics where available" — frozen topics carry the statistics
    they were built with; nothing further was added. Is a statistics pass wanted?

---

## Dancecapades

- **Before:** 85 topics / 40 poles / 11 archetypes, 9 categories (many with
  subcategories). 39 give/receive topics, 31 single-rating topics. **Frozen:** 42 / 99 /
  27, 7 categories. **After:** 133 / 139 / 38.
- **Kept from production (inventory, 85):** all style and social-floor topics in
  give/receive form (ballroom, swing, salsa, tango, country, partnering & connection,
  the social floor, music & movement, settings & scenes).
- **Folded in from independent (stance, 42):** all seven frozen categories — Leading
  and Following 6, Consent and Floor Culture 8, Styles, Music and Lineage 8, Learning
  and Teaching 5, Competition and Judging 7, Body, Health and Sound 4, Ownership and
  Money 4 — plus all 27 archetypes. Note: the synthesis's stance bullet names only
  Consent/Floor Culture, Competition/Judging, and Ownership/Money, and its Retain list
  the same three. The other four frozen categories are controversy/policy by subject
  (who leads, who owns a style, how teaching and bodies are treated), not style
  inventory, and no removal is directed — all 42 retained as stance. Owner Q-D4.
- **Folded in from the branch tip (dbdb722, post-freeze give/receive, 6 topics):**
  new category `cat-dir` "Giving and Receiving" with `dan0043` Taking the Lead, Taking
  the Follow; `dan0044` Asking and Being Asked; `dan0045` Saying No and Hearing No;
  `dan0046` Close Embrace: Holding and Being Held; `dan0047` Lifts and Dips: Basing and
  Flying; `dan0048` Feedback on the Floor. Layers per the synthesis: `dan0045` →
  **stance** (a norm: saying no / hearing no); the other five → **inventory** (role
  practice). Their ratings were grafted from the tip samples into the frozen samples:
  27 samples × 6 ratings = 162 grafted `{give, receive}` ratings (verified: the ONLY
  difference between frozen and tip samples is these 6 ratings plus the `count` bump
  42 → 48; no other rating or field changed). No new samples.
- **Not renamed:** 28 one-word production names (mostly dance names: Waltz, Tango,
  Foxtrot, Salsa, …) plus 1 frozen one-word name = 29 remaining. A question-form
  rename is not mechanically possible here: the `question` fields are descriptive
  sentences, and the question sentence ("Do you lead it, follow it, or switch?") is
  identical for ~20 dances — renaming would destroy the dance identity and create
  mass duplicate names. The comparison itself concedes dance names are style choices.
  Owner Q-D1.
- **Not dropped:** 6 near-duplicate pairs (comparison §4, unenumerated). Owner Q-D2.
- **Layer split:** stance 43 (42 frozen + `dan0045`), inventory 90 (85 production +
  5 tip).
- **New IDs / remaps:** none (tip IDs used as-is; `cat-dir` is the tip's own category).
- **Emblems copied:** 27 (all frozen archetypes). Missing files: 10 production
  (`the-waltz-romantic`, `the-lindy-hopper`, `the-tango-purist`, `the-salsa-regular`,
  `the-switch`, `the-competition-dancer`, `the-wedding-guest`, `the-wallflower`,
  `the-lyrical-fusionist`, `the-country-folk-dancer`); `the-ballroom-regular` was
  already in the repo.
- **Validation:** parses; topic/sample sets reconcile exactly
  (prod ∪ frozen ∪ 6 tip topics); no duplicate topic/sample/category IDs; every topic
  has `layer`; every sample has an `emblem` field; every sample's `count` == number
  of ratings (48 for frozen samples after the graft); no unresolved topic `archetype`
  refs; rating contract 0 problems. **One FAIL (pre-existing, carried over): 4
  production samples rate topic `xda0034`, which does not exist** — not in production,
  not in frozen, not in the tip, zero mentions in `dance-research.md` (production IDs
  jump `xda0033` → `xda0035`): `the-lindy-hopper` {give −5, receive 0},
  `the-tango-purist` {−20, 0}, `the-salsa-regular` {50, 25}, `the-ballroom-regular`
  {20, 20}. The ratings were carried over unchanged (faithful carry-over; counts still
  match). Owner Q-D3. One duplicate topic **name**: "Feedback on the Floor" —
  `xda0082` (production) vs `dan0048` (tip). Owner Q-D5.
- **Owner questions:**
  - **Q-D1.** 28 one-word dance/style names kept (question-form rename would duplicate
    or destroy the dance identity). Accept, or supply question-form names?
  - **Q-D2.** 6 near-duplicate pairs in production, unnamed. Which pairs merge/drop?
  - **Q-D3.** Four samples rate non-existent topic `xda0034`. Drop those 4 ratings,
    or restore the missing topic (what was it)?
  - **Q-D4.** I retained all seven frozen categories as stance, though the synthesis
    names only three. Confirm the other four stay as stance.
  - **Q-D5.** "Feedback on the Floor" exists twice (`xda0082` production, `dan0048`
    tip). Merge them, rename one, or keep both?
  - **Q-D6.** 10 production emblem files missing (see Emblems).

---

## Questcapades

- **Before:** 82 topics / 54 poles / 20 samples (17 archetypes + 3 kind-`sample` named
  persons: Maren, Theo, Priya — all without `emblem` fields), 8 categories (several
  with subcategories). 28 give/receive topics, 33 single-rating topics. **Frozen:**
  44 / 98 / 27, 7 categories. **After:** 132 / 152 / 44 (all kind-`archetype`).
- **Kept from production (inventory, 82):** all genre, combat, story, table-habit and
  player-seat give/receive topics.
- **Folded in from independent (stance, 44):** all seven frozen categories — The Table
  and the GM 6, Rules and Play Styles 7, Campaigns and Formats 5, Safety and Table
  Culture 8, Actual Play and Publishing 7, AI, Representation and Access 6, Money and
  Where We Play 5 — plus all 27 archetypes. Note: the synthesis's stance bullet names
  only Safety/Table Culture, AI/Representation/Access, and Money/Where We Play. The
  other four frozen categories are controversy/policy by subject and no removal is
  directed — all 44 retained as stance. Owner Q-Q4.
- **Folded in from the branch tip (dbdb722, 6 topics):** new category `cat-dir`
  "Running and Playing" with `que0045` Running the Game or Playing in It; `que0046`
  Making Rulings and Accepting Them; `que0047` Calling a Pause and Honouring It;
  `que0048` Character Death: Dealing It and Facing It; `que0049` Selling a GM's Time
  and Buying It; `que0050` Shared Authorship: Handing Over and Taking. All six →
  **inventory** (GM/player role practice, per the synthesis). Ratings grafted from tip
  samples: 27 × 6 = 162 grafted `{give, receive}` ratings (verified: the only
  frozen→tip sample differences are these 6 ratings plus `count` 44 → 50).
- **Removed (synthesis-directed, named):** named-person samples `maren`, `theo`,
  `priya`. Evidence for the drop: they are kind-`sample` (not archetypes), they rate
  only production taste topics (25/25/26 ratings, no stance content — nothing that
  counts as "carrying a stance" under the synthesis's own exception), and all three
  lack `emblem` fields entirely. Their ratings are gone with them. No production topic
  references them (verified). Owner Q-Q1.
- **Not renamed:** 12 one-word production names (Spectating, Superheroes, Cyberpunk,
  Post-Apocalyptic, Horror, Historical, One-shots, Backstories, Player-versus-player,
  Tone, Traps, Heists) + 3 frozen one-word names = 15 remaining. Same problem as
  Dance: the `question` fields are descriptive statements, and the genre questions
  ("would you run it, play in it, or both?") repeat identically — renaming would
  duplicate or destroy meaning. Only `Backstories` has a usable question form. Owner
  Q-Q2.
- **Not dropped:** 1 near-duplicate pair in production (comparison §4, unenumerated).
  Owner Q-Q3.
- **Layer split:** stance 44 (all frozen), inventory 88 (82 production + 6 tip).
- **New IDs / remaps:** none (tip IDs used as-is; `cat-dir` is the tip's own category).
- **Emblems copied:** 27 (all frozen archetypes). Missing files: 12 production
  (`the-forever-gm`, `the-method-actor`, `the-rules-lawyer`, `the-min-maxer`,
  `the-loot-goblin`, `the-lore-keeper`, `the-quiet-newcomer`, `the-one-shot-wanderer`,
  `the-old-school-dungeon-delver`, `the-collaborative-storyteller`,
  `the-tactical-campaign-architect`, `the-indie-solo-journaler`); 5 production emblems
  were already in the repo (`the-designer-publisher`, `the-simulationist-worldbuilder`,
  `the-collector`, `the-host`, `the-streamer`).
- **Validation:** parses; topic/sample sets reconcile exactly
  (prod ∪ frozen ∪ 6 tip topics, minus maren/theo/priya); no duplicate topic/sample/
  category IDs; every topic has `layer`; every sample has an `emblem` field; every
  sample's `count` == number of ratings (50 for frozen samples after the graft); no
  dangling rating refs; no unresolved topic `archetype` refs; rating contract 0
  problems; no duplicate topic names.
- **Owner questions:**
  - **Q-Q1.** Maren, Theo and Priya were dropped (named persons, no stance, no
    emblems). Confirm the deletion — their ratings are gone with them.
  - **Q-Q2.** 12 one-word names kept (rename would duplicate/destroy meaning).
    Accept, or supply question-form names?
  - **Q-Q3.** 1 near-duplicate pair in production, unnamed. Which pair merges/drops?
  - **Q-Q4.** I retained all seven frozen categories as stance, though the synthesis
    names only three. Confirm the other four stay as stance.
  - **Q-Q5.** 12 production emblem files missing (see Emblems).

---

## Global owner questions

- **Q-G1 (emblems).** 94 production emblem SVGs are absent from capades-skins
  (verified against `origin/main` and the run01 branch) and 5 Fores inventory emblems
  were never drawn. Where do the production SVGs live, should they be copied into
  `images/emblems/`, and who draws the 5 inventory ones?
- **Q-G2 (about/scribe).** `about`, `scribe` and `sceneSetter` are unchanged production
  text in all seven files and describe only the original single layer. Should they be
  updated to describe the two layers (and, for Fores, the advanced layer)?
- **Q-G3 (meter).** The production meter word was kept in all seven files though the
  frozen meters differ. Confirm — or should a merged skin carry a different meter?
- **Q-G4 (layout).** Production `defaultLayout` is kept as-is; it has no positions for
  the added topics. Does the app auto-place unpositioned topics, or is a layout pass
  needed before deploy?
- **Q-G5 (ratings burden).** Merged topic counts are now 78–178 per skin (Fores 178).
  The consolidated report notes layers should be ratable separately or the burden
  roughly doubles. Is there a plan for per-layer rating, or is the combined map the
  intended rating surface?

## Validation summary (per skin)

Run by `/tmp/validate_group_b.py` (structure + counts + layers + emblems + rating
refs + contract with exact fractions) plus the inventory validator above. Backups of
the pre-merge production files are at `/tmp/prod-backup-{aesth,fores,sage,flex,
metaindaba,dance,quest}.json` (note: `/tmp` is ephemeral — the coordinator should not
rely on these after a VM replacement; the authoritative pre-merge state is
`origin/main`).

| Skin | Parses | Topics/samples reconcile | All topics layered | No dup IDs | Counts == len(ratings) | Emblem field on all | Emblem files exist | No dangling refs | Contract problems |
|---|---|---|---|---|---|---|---|---|---|
| Aesth | yes | yes | yes (42/50) | yes | yes | yes | 20/28 (8 pre-existing gaps) | yes | 0 |
| Fores | yes | yes | yes (136/42) | yes | yes | yes | 24/87 (63 gaps: 58 pre-existing + 5 never drawn) | yes | 8 flags, all pre-existing prod (see above) |
| Sage | yes | yes | yes (44/49) | yes | yes | yes | 46/46 | yes | 0 |
| Flex | yes | yes | yes (46/32) | yes | yes | yes | 31/37 (6 pre-existing gaps) | yes | 0 |
| Meta-Indaba | yes | yes | yes (57/41) | yes | yes | yes | 34/34 | yes | 0 |
| Dance | yes | yes | yes (43/90) | yes | yes | yes | 28/38 (10 pre-existing gaps) | **NO — 4 refs to missing `xda0034` (pre-existing prod defect, carried over)** | 0 |
| Quest | yes | yes | yes (44/88) | yes | yes | yes | 32/44 (12 pre-existing gaps) | yes | 0 |

## Timing

Wall clock, America/Chicago. Session started 2026-12-02 21:51 CST. Times are elapsed
per skin including that skin's share of the joint analysis (syntheses, comparisons,
structure/ID/emblem/dbdb722 checks) and its merge + validation; the merge scripts
themselves run in under a second per skin — the work is the reading, the per-skin
judgment calls, and the verification.

| Skin | Elapsed |
|---|---|
| Shared setup & reading (all syntheses/comparisons/consolidated report, JSON structures, ID-collision + emblem + dbdb722 + openness-CSV checks) | ~35 min |
| Aesth (merge, rename fix + re-run, validation) | ~10 min |
| Fores (merge incl. inventory fold-in, `advanced` decision, contract deep-dive incl. stored-openness verification, validation) | ~20 min |
| Sage (company-pole analysis, 5-topic removal, validation) | ~12 min |
| Flex (merge, Lawgiver removal, validation) | ~6 min |
| Meta-Indaba (merge, category merge + 44 renames, validation) | ~10 min |
| Dance (merge incl. dbdb722 graft, xda0034 investigation, validation) | ~12 min |
| Quest (merge incl. dbdb722 graft, Maren/Theo/Priya decision, validation) | ~10 min |
| Emblem copying (183 files) + final validation pass + this summary | ~15 min |
| **Total** | **~2 h 10 min** |

## Files changed by this worker (for the coordinator's commit)

- Modified (7): `aesthcapades.json`, `forescapades.json`, `sagecapades.json`,
  `flexcapades.json`, `metaindabacapades.json`, `dancecapades.json`,
  `questcapades.json` (worktree root).
- Added (183): `images/emblems/<frozen-sample-id>.svg` — 19 Aesth (`aes-*`), 24 Fores
  (`for-*` role archetypes), 30 Sage (`sage-*`), 30 Flex (`flx-*`), 26 Meta-Indaba
  (`mind-*`), 27 Dance (`dan-*`), 27 Quest (`que-*`), all extracted from
  `origin/independent-research/nole-run01` at
  `independent-research/nole-executor-2026-12-01-run01/images/emblems/`.
- Not changed: anything else. In particular the other skins' files currently showing
  as modified in the worktree are sibling workers' concurrent work, not this worker's.
- Summary: this file (`scratch/nole-run01-merge-work/group-b-summary.md`, outside the
  repo worktree). Working scripts (not for commit): `/tmp/merge_group_b.py`,
  `/tmp/validate_group_b.py`, `/tmp/merge_report.json`, `/tmp/validation_summary.json`,
  `/tmp/contract_<skin>.txt`.
