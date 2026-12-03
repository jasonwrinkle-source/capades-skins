# Group D merge summary — Nole run01 (2026-12-02, America/Chicago)

**Worker:** YoBiche (subagent). **Branch:** `yobiche/nole-run01-merge-2026-12-02` in
`/home/hatch/workspace/scratch/nole-run01-merge/`. **No commits or pushes made** (coordinator commits).
**Inputs used:** production JSONs at the worktree root; frozen independent JSONs from
`scratch/nole-run01-merge-inputs/frozen/`; per-skin syntheses + comparisons from
`independent-research/nole-executor-2026-12-01-run01/comparison/`; pre-built inventories
`comparison/inventory/{bio,philos,polis}-inventory.json`.

**FILE-NAME NOTE (Voca):** the brief said `vocacapades.json`, but the production file in the
worktree is **`vocapades.json`** (no `vocacapades.json` exists at the root). The merged Voca
output was written to `vocapades.json`. The frozen independent file is `vocacapades.json` as briefed.

## Method (same for all ten skins)

1. Base = production JSON, byte-faithful: every production topic kept with its original ID,
   fields and ratings, plus an added `"layer"` field. Verified afterwards: no production topic
   lost in any skin; production topics differ from HEAD only by the added `layer` field, except
   the three directed rewordings (Bio xbi0035, Voca xvo0030, Tech xte0033 — see below).
2. Independent topics added as new categories appended after the production categories, with
   their original IDs and fields, plus `"layer"`. Independent topics whose subject duplicates a
   retained production topic were **skipped** (listed per skin); the production topic was kept.
   Overlap was detected by normalised-name match (exact / difflib ≥ 0.75 / token Jaccard ≥ 0.6)
   and each candidate was judged individually — near-misses with a different framing were kept
   (e.g. Bio "A Sixth Mass Extinction" vs production "Mass extinctions"; Polis "Banning Nuclear
   Weapons" vs "Nuclear Weapons"; Tech "Right to Repair" was skipped as a true duplicate of
   production "Right to Repair & Hackability").
3. Samples: all production samples kept; all independent samples added with their ratings
   carried over verbatim. **No cross-source ratings were invented** — production archetypes rate
   only production topics, independent archetypes only independent topics, inventory archetypes
   only inventory topics. One exception forced by ID collision: Praxi (see below).
4. Every topic got `"layer": "stance"` or `"inventory"` per the synthesis category mapping
   (documented per skin below). Every sample has an `emblem` field.
5. Sample `count` was checked against `len(payload.ratings)` for every sample: **zero fixes
   needed** — every count already matched in both sources.
6. Independent emblem SVGs (217) were copied from
   `independent-research/nole-executor-2026-12-01-run01/images/emblems/` into the worktree
   `images/emblems/` (plus 2 copies under remapped Praxi IDs = **219 files added**).
   The 79 other untracked SVGs now in `images/emblems/` (disc-/mat-/nou-/sex- prefixes) are
   **not mine** — other merge groups working concurrently in this worktree; left untouched.
   Other groups also modified `discoursecapades.json`, `mattercapades.json`, `nouscapades.json`,
   `sexcapades.json` while I worked; I touched only my ten files.

## Totals

| Skin | Prod T / P / S | Ind T / P / S | Merged T / P / S | Stance | Inventory |
|---|---|---|---|---|---|
| Simul | 80 / 237 / 17 | 42 / 87 / 14 | 122 / 324 / 31 | 49 | 73 |
| Praxi | 75 / 225 / 14 | 42 / 87 / 15 | 117 / 312 / 29 | 33 | 84 |
| Bio | 46 / 102 / 6 | 42 / 84 / 15 | 108 / 202 / 27 | 84 | 24 |
| Lingua | 40 / 90 / 6 | 42 / 90 / 17 | 77 / 169 / 23 | 65 | 12 |
| Philos | 29 / 105 / 13 | 45 / 119 / 18 | 99 / 247 / 38 | 73 | 26 |
| Dharma | 43 / 147 / 14 | 42 / 113 / 20 | 84 / 257 / 34 | 74 | 10 |
| Fast | 33 / 82 / 5 | 42 / 110 / 26 | 73 / 186 / 31 | 31 | 42 |
| Voca | 34 / 101 / 10 | 44 / 99 / 27 | 77 / 198 / 37 | 43 | 34 |
| Tech | 40 / 113 / 8 | 44 / 109 / 30 | 83 / 220 / 38 | 65 | 18 |
| Polis | 111 / 333 / 51 | 44 / 99 / 35 | 178 / 449 / 92 | 150 | 28 |
| **Total** | **531 / 1927 / 144** | **429 / 989 / 217** | **1018 / 2564 / 380** | **667** | **351** |

Reconciliation: 531 prod + 429 ind + 78 pre-built inventory topics − 20 skipped independent
duplicates = 1,018. Samples: 144 prod + 217 ind + 19 inventory archetypes = 380.
No new topic IDs were created (no independent topic needed one — all kept their frozen IDs).
Two new **sample** IDs were created in Praxi (collision remap, see below).

## Per-skin detail

### Simul — 80/237/17 → 122/324/31 (stance 49, inventory 73)
- **Kept from production:** all 6 categories, all 80 topics (Epistemology of Simulation,
  Trust/Error/Reproducibility → stance; Methods, Machine & Code, Scale/Discretisation/Time,
  Computational Life → inventory), all 17 archetypes.
- **Folded in from independent:** all 42 topics, all 6 categories (Trusting Simulations,
  Climate/Plasma/Cosmos, Institutions and Policy → stance; First Principles at Scale, ML in
  Simulation, Software/Hardware/Energy → inventory), all 14 field-specific archetypes with
  their sourced evidence (independent topics carry the 38%-sourced statistics in their
  hovertips; production topics have no `research` field to graft into, so the evidence arrives
  with the topics themselves).
- **Skipped:** none (the two near-overlaps, "Simulation as Experiment" vs production
  "Computational experiment" and "Bitwise Reproducibility" vs "Reproducibility", are distinct
  framings and were both kept).
- **Not done (synthesis asks, no source wording supplied):** splitting the 18-topic Methods
  category; removing/demoting stance-named archetypes ("The Simulation Optimist/Skeptic" —
  the synthesis itself lists this as an open question, so they were **kept**). Owner call.
- **Validation:** parses; no dup topic/sample IDs; every topic layered; every sample has an
  emblem field; all 14 ind emblem files copied and valid SVG; 16 production samples' emblem
  files missing from the repo (pre-existing — see Emblem gaps). Rating checks: 0 pole violations.

### Praxi — 75/225/14 → 117/312/29 (stance 33, inventory 84)
- **Kept from production:** all 6 categories, all 75 topics (Art of Modeling, Uncertainty &
  Data, Computation & Method, Domains & Arenas, Applied Life → inventory; Rigor & Validation
  → stance, as the home of the significance/fairness method-ethics topics), all 14 archetypes.
- **Folded in from independent:** all 42 topics, all 6 categories (Mathematics and AI,
  Mathematics in Public Life, Statistics and Evidence → stance; Modelling Practice, Numerics
  and Optimisation, Profession/Industry/Education → inventory), 15 archetypes.
- **ID collision — remapped (new sample IDs):** production and independent both use
  `pra-bayesian` and `pra-frequentist` for *different* archetypes (prod "The Bayesian" /
  "The Frequentist" vs ind "The Bayesian Statistician" / "The Frequentist Methodologist").
  Production kept its IDs; independent remapped to **`pra-bayesian-statistician`** and
  **`pra-frequentist-methodologist`**, with `stackKey` and `emblem` updated, topic `archetype`
  references on the six affected independent topics remapped (pra0001, pra0006, pra0030 →
  statistician; pra0002, pra0005, pra0025 → methodologist), and emblem SVGs copied under
  the new names. Ratings verified faithful under the new IDs.
- **Emblem filename collision (flagged, not fixable from sources):** `pra-bayesian.svg` /
  `pra-frequentist.svg` in the worktree are the *independent* emblems (no production emblem
  file existed for either ID); production "The Bayesian"/"The Frequentist" now point at the
  independent portraits, and the remapped archetypes hold identical copies under their new
  names. A distinct portrait for the production pair is owed, or the sharing is accepted.
- **Not done:** rewriting the 32 "X vs. Y" names as questions and the one-word names — the
  synthesis directs it but supplies no replacement wording; inventing 30+ question wordings
  was out of scope. Owner/coordinator call. The "control and optimisation" pair was **not**
  added: its trigger (dropping production's convex-optimisation coverage) did not happen.
- **Validation:** parses; no dups; all layered; 15 ind emblems present; 11 prod emblem files
  missing (pre-existing). Rating checks: 0 violations.

### Bio — 46/102/6 → 108/202/27 (stance 84, inventory 24)
- **Kept from production:** all 8 categories, all 46 topics (all stance), all 6 archetypes.
- **Folded in from independent:** 38 of 42 topics (5 categories added whole: Evolutionary
  Theory, Genes and Genomes, Biomedicine, Ecology/Conservation/Agriculture, Governing the
  Life Sciences, Profession/Publishing/Public — all stance), all 15 archetypes.
- **Skipped independent duplicates:** "Extended Evolutionary Synthesis", "Contingency or
  Convergence", "Origin of Life", "De-extinction" (exact/near-exact matches; production kept).
  Kept as near-duplicates with different framing: "A Sixth Mass Extinction" (vs "Mass
  extinctions"), "Heritable Genome Editing" (governance framing vs production "Germline gene
  editing").
- **Inventory:** pre-built `bio-inventory.json` folded in whole — 24 topics in 6 categories
  (Watching wildlife, Growing and keeping, Citizen science, Reading and watching, Hands-on
  lab, Places), adapted to merged-skin topic shape (`monopole-slider`, one pole, hovertip
  from `research.self.reasons`; **no glyph** — the inventory files ship none, flagged as a
  gap), plus its 6 archetypes with plain single-number ratings. Inventory validator:
  **0 FAIL**.
- **Directed rewording done:** "Invasive species" (xbi0035) — question "Is 'invasive species'
  a scientific category or a prejudice with a clipboard?" → "Is 'invasive species' a
  scientific category, a value judgement, or both?"; pole label "Xenophobia in green" →
  "A biased framing" (pole **key** `xenophobia-in-green` unchanged, ratings intact).
- **Validation:** parses; no dups; all layered; 15 ind emblems copied; missing emblem files:
  6 prod + 6 inventory archetypes (no artwork exists for inventory archetypes anywhere).
  Rating checks: 0 pole violations; 12 line-convention entries (see Ratings note).

### Lingua — 40/90/6 → 77/169/23 (stance 65, inventory 12)
- **Kept from production:** all 7 categories, all 40 topics (Writing & script, Learning &
  machines → inventory; Rules & standards, Dialect & identity, Language & thought, World's
  tongues, Words in motion → stance), all 6 archetypes. Production's three-pole topics kept.
- **Folded in from independent:** 37 of 42 topics (all 6 categories), all 17 archetypes with
  sourced statistics. One per-topic layer override: independent "Texting and Emoji" →
  inventory (personal habit); rest of its category stance.
- **Skipped independent duplicates:** "Spelling Reform", "Endangered Languages",
  "Loanwords and Purism", "Animal Language" (production "Animal & AI language" covers it),
  "Teaching Grammar in Schools" (production "Grammar in school").
- **Domain line:** the synthesis/comparison claim a placeholder domain line
  ("lingua.capades.io"), but the worktree production file already carries a proper line
  ("Linguistics — How Language Lives, Changes, and Travels Between Tongues") — already
  resolved upstream; nothing changed.
- **Validation:** parses; no dups; all layered; 17 ind emblems copied; 5 prod emblem files
  missing (pre-existing). Rating checks: 0 pole violations; 132 line-convention entries.

### Philos — 29/105/13 → 99/247/38 (stance 73, inventory 26)
- **Kept from production:** all 29 topics, all 13 archetypes. Retained multi-position topics
  (Grand Normative Ethical Quartet, Meta-Ethics Compass, Four Theories of Justice, Responses
  to the Absurd) kept as stance.
- **Reorganised per synthesis** ("merge production's small categories into the independent
  structure"): production category "Political Philosophy & Justice" (2 topics) dissolved,
  its topics moved into independent "Justice and the State"; "Existentialism & The Human
  Condition" (3 topics) dissolved, its topics moved into independent "The Good Life and
  Death". "Philosophy of Mind & Consciousness" (3 topics) kept as its own production
  category — no independent category fits it.
- **Folded in from independent:** 44 of 45 topics (all 7 categories, all stance), all 18
  archetypes with statistics.
- **Skipped:** "The Meaning of Life" (duplicate of production "Meaning of a life").
- **Inventory:** pre-built `philos-inventory.json` folded in whole — 26 topics, 6 categories,
  7 archetypes (plain single-number ratings; no glyphs). Validator: **0 FAIL**.
- **Not done:** adding philosophy-of-mind / existentialism topics — no source provides them;
  owner call.
- **Validation:** parses; no dups; all layered; 18 ind emblems copied; missing emblem files:
  8 prod + 7 inventory. Rating checks: 0 pole violations; 130 line-convention entries.

### Dharma — 43/147/14 → 84/257/34 (stance 74, inventory 10)
- **Kept from production:** all 43 topics, all 14 archetypes, including the tradition
  archetypes (Jain, Sikh, Confucian, Taoic). Practice & Discipline (10 topics) → inventory;
  all other production categories → stance.
- **Reorganised per synthesis:** the 3-topic "Deity & The Divine" category dissolved; its
  topics (The Divine: Four Quadrants, Brahman, Buddha) moved into "Dharma & The Way".
- **Folded in from independent:** 41 of 42 topics (all 7 categories, all stance, incl.
  boundary and religion-and-state questions, statistics, role archetypes), all 20 archetypes.
- **Skipped:** "Self-Power or Other-Power?" (duplicate of production "Self-Power vs.
  Other-Power").
- **Islam check (owner ruling, 2026-12-02):** grepped both Dharma sources for
  islam/muslim/sharia — **zero hits in either**. Nothing to exclude; nothing was included.
- **Not done:** further Taoic topics (synthesis asks; no source provides them); renaming the
  16 one-word topics as questions (no replacement wording supplied). Owner call.
- **Validation:** parses; no dups; all layered; 20 ind emblems copied; 11 prod emblem files
  missing (pre-existing). Rating checks: **2 pole violations** (see Ratings note).

### Fast — 33/82/5 → 73/186/31 (stance 31, inventory 42)
- **Kept from production:** all 7 categories, all 33 topics, all 5 archetypes — all
  inventory (practice topics, incl. "what counts as a fast", electrolytes, circadian timing,
  refeeding, interior life).
- **Folded in from independent:** 40 of 42 topics (all 7 categories), all 26 archetypes.
  Layer split: Religious Fasts, Fasting unto Death and Protest, Metabolic Conditions and
  Vulnerable Groups, Fasting in Public Life, Fasting for Health: the Evidence → stance;
  How People Fast, Fasting Culture and Industry → inventory.
- **Skipped:** "What Breaks a Fast?", "Breaking the Fast" (exact duplicates of production).
- **Domain placeholder fixed:** production domain `"fast.capades.io"` replaced with the
  independent domain line, verbatim from the frozen source.
- **Not done:** merging the near-duplicate production pair "Breaking the fast" /
  "Breaking the fast early" — the synthesis says merge, but merging would orphan one
  topic's ratings and no merged wording/ratings treatment is specified. Both kept; owner call.
  Deeper contraindication/safety topics: not added (no source provides them beyond the
  independent medical topics already folded in).
- **Validation:** parses; no dups; all layered; 26 ind emblems copied; 5 prod emblem files
  missing (pre-existing). Rating checks: 0 pole violations; 21 line-convention entries.

### Voca — 34/101/10 → 77/198/37 (stance 43, inventory 34)
- **Kept from production:** all 6 categories, all 34 topics, all 10 archetypes — all
  inventory (Purpose, Effort, Structure, Reward, Identity personal core). File written to
  `vocapades.json` (see file-name note above).
- **Folded in from independent:** 43 of 44 topics (all 7 categories, all stance: Pay and
  Contracts, Voice and Power, Fairness and Inclusion, Machines and the Future of Work,
  Careers and Training, Time/Place/Health, Meaning and Calling), all 27 archetypes.
- **Skipped:** "Pay Transparency" (duplicate of production "Pay Transparency & Spread").
- **Directed rewording done:** "Sacrifice for the mission" (xvo0030) — harsh pole label
  "Wasteful" → **"Over-sacrifice"** (pole key `wasteful` unchanged, ratings intact).
  One-word renames not done (no replacement wording supplied).
- **Retirement topic:** synthesis asks to add one; production **already has** "Retirement" —
  nothing added.
- **Validation:** parses; no dups; all layered; 27 ind emblems copied; 7 prod emblem files
  missing (pre-existing). Rating checks: 0 pole violations; 60 line-convention entries.

### Tech — 40/113/8 → 83/220/38 (stance 65, inventory 18)
- **Kept from production:** all 6 categories, all 40 topics, all 8 ideological archetypes
  (Screens & Attention, Digital Identity & Self, Machine Future → inventory; AI &
  Intelligence, Connection & Social Media, Privacy & Surveillance → stance).
- **Folded in from independent:** 43 of 44 topics (all 7 categories, all stance: AI Rules
  and Risks, Platforms and Speech, Children/Screens/Wellbeing, Digital State, Privacy and
  Data, Living with Machines, Truth/Fakes/Elections), all 30 role archetypes.
- **Skipped:** "Right to Repair" (duplicate of production "Right to Repair & Hackability").
- **Directed rewording done:** "Crypto & Programmable Money" (xte0033) — question "Are
  decentralized blockchains vital financial freedom tools, or wasteful speculative casinos?"
  → "Are decentralized blockchains vital financial freedom tools, or speculative instruments
  with high costs?" (hovertip issue updated to match). Pole labels/texts left as the
  positions' own claims.
- **Not done:** the dated-snapshot marker for legislation-based topics (synthesis asks; no
  field name/format specified). Owner call.
- **Validation:** parses; no dups; all layered; 30 ind emblems copied; 6 prod emblem files
  missing (pre-existing). Rating checks: **4 pole violations**; 128 line-convention entries.

### Polis — 111/333/51 → 178/449/92 (stance 150, inventory 28)
- **Kept from production:** all 8 categories (with subcategories), all 111 topics (all
  stance: economy and democracy depth), **all 51 dated platform samples — NOT dropped**.
  The synthesis says "latest-edition party-platform archetypes only", but the brief
  explicitly overrode this ("Do NOT drop the dated platform samples"), and the owner-side
  emblem/palimpsest rules treat dated samples as the archetype set. All dated editions kept
  with their ratings intact.
- **Folded in from independent:** 39 of 44 topics (all 7 categories, all stance: Courts and
  Constitutions; Borders, Nations and History; War, Peace and the Planet; plus Elections,
  Speech/Protest/Liberty, Crime and Justice, Taxes/Trade/Welfare), all 35 role archetypes.
  Note: independent Polis is thinly sourced (4% of poles carry a statistic at freeze) — the
  synthesis's "add sourced statistics" could not be done from the JSON sources (statistics
  live in the research docs, not the topic JSONs); flagged for the research lane.
- **Skipped:** "Universal Basic Income", "Birthright Citizenship", "The Death Penalty",
  "Minimum-Wage Law", "Defence Spending" (duplicates of production topics). Kept as distinct:
  "Reparations for Slavery and Colonialism" (adds colonialism), "Banning Nuclear Weapons"
  (ban vs posture), "Term Limits for Top Judges" (different office from Congress).
- **Inventory:** pre-built `polis-inventory.json` folded in whole — 28 topics, 6 categories,
  6 archetypes (plain single-number ratings; no glyphs). Validator: **0 FAIL**.
- **Not done:** splitting the 24-topic Economy and 26-topic Democracy & Government categories
  (no split names supplied). Owner call.
- **Validation:** parses; no dups; all layered; 35 ind emblems copied; missing emblem files:
  51 prod + 6 inventory (pre-existing / no artwork). Rating checks: **14 pole violations**;
  491 line-convention entries.

## Emblems — status and gaps

- **Copied (219 files):** every independent archetype's SVG, from the run01 emblems dir into
  the worktree `images/emblems/`, filenames = sample IDs (plus the 2 remapped Praxi copies).
  All copied files verified to start with `<svg`.
- **Missing emblem files (pre-existing repo gap, NOT created by this merge):** 126 production
  samples reference `images/emblems/<id>.svg` files that do not exist in the repo
  (Simul 16, Praxi 11, Bio 6, Lingua 5, Philos 8, Dharma 11, Fast 5, Voca 7, Tech 6,
  Polis 51). The repo's `images/emblems/` held only 68 files before this merge. Production
  emblem fields were left exactly as they were.
- **Missing emblem files (new, inventory archetypes):** 19 (Bio 6, Philos 7, Polis 6) — the
  inventory files ship no artwork; their `emblem` fields were set to
  `images/emblems/<sample-id>.svg` and the files do not exist. Artwork (or a decision to
  drop the inventory archetypes) is owed.
- **Missing glyphs (new, inventory topics):** all 78 inventory topics have no `glyph` field —
  the inventory files ship none. Flagged as a gap, not invented.
- Praxi filename collision noted above (`pra-bayesian.svg`, `pra-frequentist.svg` are the
  independent portraits, now also serving the production archetypes).

## Ratings — verification and flags (nothing silently fixed)

- **Faithfulness:** independently re-verified after the merge — every production and
  independent sample's `payload.ratings` in the merged files is byte-identical to its source
  (Praxi remapped pair checked under the new IDs). No rating was invented, inferred, or altered.
- **Count check:** every sample's `count` already equalled `len(payload.ratings)` in all ten
  skins, both sources — **0 count fixes**.
- **Genuine intensity-contract violations (intensity ≠ signed largest-|value| pole), 20 total,
  all pre-existing, all sign errors (positive intensity where the largest pole is negative).
  Flagged, NOT fixed:**
  - Dharma (2, independent): `dha-ambedkarite-buddhist/dha0030/receptivity` (22 vs −22),
    `dha-state-religious-affairs-official/dha0016/receptivity` (16 vs −16).
  - Tech (4, independent): `tec-accelerationist-founder/tec0006` advocacy (70 vs −70) and
    receptivity (24 vs −24); `tec-us-federal-technology-official/tec0035` advocacy (60 vs −60)
    and receptivity (27 vs −27).
  - Polis (14): 12 on production topic xpo0053 (Electoral College) — the same 55/22 values
    repeated across all six dated Democrat editions (2000–2020) — plus independent
    `pol-civil-liberties-lawyer/pol0018/receptivity` (32 vs −32) and
    `pol-israeli-security-hawk/pol0043/receptivity` (16 vs −16).
  - Simul, Praxi, Bio, Lingua, Philos, Fast, Voca: 0.
  - Receptivity itself could not be checked against the contract (receptivity =
    round-half-even(openness × advocacy)) because per-archetype openness lives in a CSV
    outside the JSONs, not in either source file.
- **Line-widget convention (974 entries, systematic, NOT per-rating errors):** on
  `trilinear-line` topics, production ratings store `{"line": <position>, "intensity": <n>}`
  where intensity is a separate stored magnitude, not the line value (e.g. Polis
  pol-democrat/xpo0094: line −17, intensity 70). Counts: Bio 12, Lingua 132, Philos 130,
  Fast 21, Voca 60, Tech 128, Polis 491; Simul, Praxi, Dharma 0. All production-side; all
  independent-side ratings are pole-keyed and contract-clean. This looks like an older
  production convention (intensity as conviction strength, separate from line position),
  not 974 individual mistakes — needs an owner ruling on whether line-topic intensity
  should be re-derived as the line value or left as stored.

## Questions needing the owner's call

1. **Simul:** keep "The Simulation Optimist/Skeptic" as stance archetypes? (They pre-load a
   position; synthesis lists it as open.)
2. **Simul / Praxi / Polis:** split the oversized categories (Simul Methods 18, Praxi
   Uncertainty & Data 18, Polis Economy 24 / Democracy & Government 26)? No split names were
   supplied — needs names before it can be done.
3. **Praxi / Dharma / Voca:** rewrite "X vs. Y" names (32 in Praxi) and one-word topic names
   (Dharma 16, Voca 13) as questions? Replacement wording was not supplied — needs wording.
4. **Fast:** merge "Breaking the fast" + "Breaking the fast early" (and decide what happens
   to the dropped topic's ratings)?
5. **Bio / Philos / Polis inventory:** 19 inventory archetypes have no emblem artwork and
   78 inventory topics have no glyphs — commission artwork, or drop the inventory archetypes?
6. **Line-widget intensity (974 production ratings):** re-derive intensity as the line value,
   or keep the stored separate magnitude? (See Ratings note.)
7. **Pole sign violations (20):** fix intensity sign to match the largest pole (e.g. Polis
   xpo0053 Democrat editions, 55 → −55)? A one-line-per-rating fix, but it changes shipped
   production data — needs the owner's word.
8. **Philos / Dharma / Fast / Tech:** add the topics the syntheses ask for but no source
   provides (philosophy of mind / existentialism depth; further Taoic topics; deeper
   contraindication/safety topics; dated-snapshot marker format for legislation topics)?
9. **Polis:** confirm the dated platform editions stay (kept per the brief, against the
   synthesis's "latest edition only") — and confirm the thin independent sourcing (4%) is
   acceptable until the research lane adds statistics.
10. **Voca file name:** confirm the merged output belongs at `vocapades.json` (the name the
    repo actually uses) rather than `vocacapades.json`.

## Validation summary (all ten skins)

- JSON parses after write (re-parsed). No duplicate topic IDs; no duplicate sample IDs.
- Every topic has a `layer` field (stance/inventory split in the table above).
- Every archetype/sample has an `emblem` field; emblem files exist for all 217 independent
  archetypes; missing files are the 126 pre-existing production gaps + 19 inventory gaps above.
- `validate_inventory.py`: bio / philos / polis inventories all **0 FAIL** before folding in.
- Ratings faithful to sources (re-verified, including Praxi remapped pair); 0 count fixes;
  20 pole-sign violations flagged (not fixed); 974 line-convention entries classified
  separately (not errors as counted).

## Timing (America/Chicago)

Work ran 21:51–21:57 CST on 2026-12-02 (about 6 minutes wall clock; the merge itself is
scripted — `/tmp/merge.py` — so per-skin merge time is seconds; the bulk was shared
reading of the ten syntheses/comparisons and verification). Per-skin elapsed (script
merge + write + validate; reading/investigation shared across skins):

| Skin | Elapsed |
|---|---|
| Simul | <1 min |
| Praxi | <1 min (plus collision investigation/remap, ~1 min) |
| Bio | <1 min |
| Lingua | <1 min |
| Philos | <1 min (plus skip-leak bug fix and re-run, ~1 min) |
| Dharma | <1 min |
| Fast | <1 min |
| Voca | <1 min |
| Tech | <1 min |
| Polis | <1 min |
| Shared reading / overlap analysis / final verification | ~3 min |
| **Total** | **~6 min** |

## Files changed (worktree, uncommitted)

- Modified: `simulcapades.json`, `praxicapades.json`, `biocapades.json`, `linguacapades.json`,
  `philoscapades.json`, `dharmacapades.json`, `fastcapades.json`, `vocapades.json`,
  `techcapades.json`, `poliscapades.json` (all under
  `/home/hatch/workspace/scratch/nole-run01-merge/`).
- Added (untracked): 219 SVG files under `images/emblems/` (217 independent archetype
  emblems + 2 remapped Praxi copies). The other 79 untracked SVGs there belong to other
  merge groups.
- Merge script (for audit/re-run): `/tmp/merge.py` (ephemeral; the per-skin decisions —
  skip lists, layer maps, remaps, rewordings — are recorded in it and in this summary).
- Nothing committed, nothing pushed, no other repo touched.
