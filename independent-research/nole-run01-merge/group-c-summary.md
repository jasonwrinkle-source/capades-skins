# Nole run01 merge — Group C summary (Matter, Discourse, Nous, Sex)

Worker: YoBiche (subagent). Worktree: `/home/hatch/workspace/scratch/nole-run01-merge/`
(branch `yobiche/nole-run01-merge-2026-12-02`). **Nothing committed or pushed.**
Merge script (re-runnable, but note it reads the production JSONs from the worktree,
so it is only valid against pristine production files):
`~/workspace/scratch/nole-run01-merge-work/merge_group_c.py`
Full machine report: `~/workspace/scratch/nole-run01-merge-work/group-c-report.json`

Counting method used throughout: topics = topics in categories + subcategories;
**flanks (poles)** = each topic's `poles` array entries, plus 2 per `give_receive` topic
and 1 per `single` topic (those types carry no `poles` array). The validator's
poles-array-only sums are Matter 144, Discourse 151, Nous 248, Sex 168 (Sex is low
because most of its topics are give_receive/single with no poles array).
Samples = archetypes + dated/real-person samples (the JSON `samples` dict).

## Timing (approx. wall-clock, America/Chicago)

| Skin | Elapsed |
|---|---|
| Matter | ~2 min |
| Discourse | ~1 min |
| Nous | ~2 min |
| Sex | ~2 min |
| Build + validation + fix + summary | ~3 min |
| **Total** | **~10 min (21:51–~22:01 CST, 2026-12-02)** |

Script build time itself was <2 s per skin; the bulk was reading the syntheses,
comparisons, inventories and redo files and making the per-skin decisions below.

## Shared rules applied to all four

- Every topic carries `"layer": "stance"` or `"layer": "inventory"`. Sex positions
  topics additionally carry `"sublayer": "positions"`.
- Ratings carried over faithfully, pruned only to retained topic IDs. No rating was
  invented, inferred, or altered — including carried-over ratings that violate the
  contract or the cap (flagged below, not fixed).
- Every sample's `count` was reset to `len(payload.ratings)`.
- **No new topic IDs were minted by me.** Inventory IDs (`xma/xdi/xno5001+`,
  categories `x*51–56`) are the pre-assigned IDs from the pre-built inventory files.
  The only ID remapping is Nous redo archetype ratings (see Nous).
- New category IDs created: Matter `xmac07`, `xmac08` only.
- Emblems: 79 SVGs copied into the worktree `images/emblems/` (15 Matter + 11
  Discourse + 30 Nous + 23 Sex; sources below). No artwork was invented.

---

## Matter — PRESERVE INDEPENDENT BASE

| | Before (production) | Before (frozen independent) | After (merged) |
|---|---|---|---|
| Topics | 72 | 42 | **79** (61 stance + 18 inventory) |
| Flanks (poles) | 216 | 87 | **162** |
| Samples | 17 | 15 | **34** (15 frozen + 14 production + 5 inventory) |
| Categories | 6 | 6 | 14 (6 frozen + 2 folded production + 6 inventory) |

- **Base:** frozen independent Matter (`da15f36` file, 42 topics / 6 categories).
  Top-level kept from frozen: meter stays `conviction`, frozen `about`. Frozen had
  no `defaultLayout`, so the merged file has none either (as the frozen skin shipped).
- **Folded in from production (19 topics, all `layer: stance`):**
  - New category `xmac07` "Materials & Fabrication" (8): Metamaterials (xma0020),
    Nanofabrication (xma0021), Defects & Disorder (xma0060), Custom University
    Cleanroom Craft vs. Foundry PDKs (xma0062), Materials Synthesis vs. Operando
    Characterization (xma0063), Additive Manufacturing vs. Traditional Forged
    Metallurgy (xma0064), Strength vs. Toughness (xma0065), Ultrafast
    Non-Equilibrium & Floquet Materials Engineering (xma0066).
  - New category `xmac08` "Energy, Power & Clean Technology" (11): Fusion (xma0013),
    Baseload (xma0014), Nuclear waste, safety, and proliferation (xma0031), Nuclear
    Fission Architecture (xma0072), Power Electronics & Wide-Bandgap Priority
    (xma0052), Battery Chemistry Frontier (xma0053), Photovoltaics: Silicon Scaling
    vs. Perovskite Tandems (xma0054), Hydrogen & Electrofuels vs. Direct
    Electrification (xma0055), Extreme-Environment & Fusion First-Wall Materials
    (xma0056), Solid-State Cooling & Waste-Heat Recovery (xma0057), Direct Air
    Capture & Separations Materials Realism (xma0058).
  - The other 53 production topics were NOT folded in: covered by frozen topics
    (e.g. xma0018 2D materials → mat0005; xma0019 Superconductors → mat0001/0002;
    xma0022 Semiconductors → mat0015–0021 block; xma0015 Energy storage → mat0027;
    xma0069 2D Twistronics → mat0005; xma0059 Strong Correlations → mat0002/0006;
    xma0061 Interconnects → mat0019), or outside what the synthesis directs
    (quantum-technology block, philosophy/strategy, life/medicine, domains/scale),
    or vague one-word topics (xma0017 Materials, xma0012 Energy, xma0016 Optimization).
- **Production archetypes:** 14 of 17 kept, ratings pruned to the 19 folded topics
  (52–53 ratings pruned each; each now rates all 19). **Dropped (3):**
  `mat-nuclear` (production "The Nuclear Advocate" — same ID as frozen "The
  Nuclear Engineer", which wins as base; also position-named),
  `mat-renewables` ("The Renewables Advocate"), `mat-fusion` ("The Fusion
  Optimist") — position-named archetypes, per synthesis Remove-or-demote.
- **Inventory layer:** full pre-built `matter-inventory.json` (18 topics, 6
  categories, 5 archetypes), validated with `validate_inventory.py` (0 FAIL).
  **Ambiguity flagged:** the synthesis describes the inventory as production domain
  topics ("which areas I work in or follow"); I folded the pre-built inventory file
  instead, per the coordinator brief listing it as the inventory input. If the
  coordinator wanted production topics re-tagged as inventory instead, that is a
  different build.
- **Cost-and-scaling topics NOT added** — synthesis says "if the owner wants";
  no owner ruling exists. See owner question 1.
- **Emblems copied:** 15 frozen archetypes from the run01 branch. The 13 kept
  production archetypes' emblem files (except `mat-fel-photon-science.svg`, already
  in the worktree) exist in NEITHER the worktree NOR the branch — pre-existing
  production gap in this repo (emblems presumably live in the app repo). The 5
  inventory archetypes have no artwork anywhere — gap.
- **Cap:** the 15 frozen archetypes are all within cap (max 3 topics at 80+).
  **13 of the 14 kept production archetypes are still over cap** on just the 19
  retained topics (80+ counts: mat-quantum 6, mat-pragmatist 16, mat-bell-labs 15,
  mat-crystal-grower 6, mat-ftqc-architect 6, mat-silicon-realist 17,
  mat-materials-genome 16, mat-energy-decarbonizer 16, mat-biophys-soft-matter 8,
  mat-photonics-engineer 14, mat-spintronics-ferroic 12,
  mat-structural-metallurgist 17, mat-medical-physicist 9). Only
  mat-fel-photon-science is within cap. Ratings were NOT altered (merge rules).
  See owner question 2.
- **Contract check:** 0 violations.
- **Validation:** parses as JSON; no duplicate topic/sample IDs; every topic has
  `layer`; every sample has `emblem` field and `count == len(ratings)`; all
  ratings reference existing topics. 18 emblem *files* missing (13 production +
  5 inventory, as above).

## Discourse — PRESERVE EXISTING BASE

| | Before (production) | Before (frozen independent) | After (merged) |
|---|---|---|---|
| Topics | 51 | 44 | **98** (70 stance + 28 inventory) |
| Flanks (poles) | 105 | 110 | **179** |
| Samples | 12 | 30 | **29** (12 production + 11 independent + 6 inventory) |
| Categories | 8 | 7 | 17 (8 production + 3 folded + 6 inventory) |

- **Base:** production Discourse (51 topics / 8 even categories, meter `commitment`,
  `defaultLayout` kept — it holds layout settings only, no topic IDs).
- **Folded in from independent (19 topics, all `layer: stance`, frozen category
  names/IDs kept):** "Civility, Tone and Calling Out" (dsc0021–0027, 7),
  "Facts, Corrections and Truth-Telling" (dsc0028–0033, 6), "Deliberation and
  Talking Across Divides" (dsc0034–0039, 6). The other 25 frozen topics (rhetoric,
  craft of argument, debate formats, institutions/online) were NOT folded in —
  the synthesis directs only these three blocks. Overlap note: production
  "Civility" (xdi0016, restraint/candor) and frozen "Is Civility a Duty?"
  (dsc0021) are kept as separate topics — same subject, different angle.
- **Independent archetypes:** 11 of 30 kept (role archetypes that add contrast to
  the 12 philosophical production archetypes), ratings pruned 44 → 19 each
  (25 pruned): disc-bbc-editorial-standards-adviser,
  disc-ifcn-signatory-fact-checker, disc-university-free-expression-officer,
  disc-debate-commission-official, disc-deliberation-scholar, disc-deep-canvasser,
  disc-bridge-building-organiser, disc-misinformation-researcher,
  disc-investigative-journalist, disc-online-community-moderator,
  disc-trauma-therapist. The other 19 frozen archetypes were not brought in.
- **One-word renames (30):** each one-word production topic name was replaced by
  its own `question` field, verbatim (no wording invented). This also resolves the
  duplicate "Exit" names (xdi0034 and xdi0051 get different question-names):

  | ID | Old name | New name (its question field) |
  |---|---|---|
  | xdi0002 | Agreement | When a voluntary discussion has clarified the disagreement, what further goal should it pursue? |
  | xdi0003 | Persuasion | Which conversational aims merit support? |
  | xdi0008 | Testimony | What should be the default toward ordinary testimony from a credible speaker? |
  | xdi0009 | Expertise | Which forms of authority merit recognition? |
  | xdi0010 | Perspective | Which commitments should guide inquiry across differing perspectives? |
  | xdi0011 | Tradition | When inherited practice lacks decisive evidence either way, what is the default? |
  | xdi0014 | Interpretation | When a statement is ambiguous, what should guide first interpretation? |
  | xdi0015 | Emotion | Which roles may emotion legitimately play in joint inquiry? |
  | xdi0016 | Civility | When criticism is accurate but abrasive, what should a voluntary forum prioritize? |
  | xdi0017 | Silence | Which participation rights should a forum recognize? |
  | xdi0020 | Facilitation | Who should control meeting procedure? |
  | xdi0021 | Credibility | Which practices should guide credibility assessments? |
  | xdi0022 | Agenda | Who should set the initial agenda of a voluntary group? |
  | xdi0023 | Transparency | Which protections should govern deliberative records? |
  | xdi0026 | Justification | What should a shared political rule require? |
  | xdi0028 | Experimentation | When institutional outcomes are uncertain, which should be preferred? |
  | xdi0031 | Admission | When capacity is limited in a voluntary association, what should determine admission? |
  | xdi0032 | Toleration | Which responses to disapproved beliefs should a community recognize? |
  | xdi0033 | Boundaries | Which protections should a voluntary association maintain? |
  | xdi0034 | Exit | When membership is burdensome but exit is feasible, which duty takes precedence? |
  | xdi0038 | Care | When care for a close member and impartial allocation conflict, what should normally prevail? |
  | xdi0039 | Reciprocity | Which norms should guide assistance? |
  | xdi0040 | Trust | For a new member with no track record, what is the default? |
  | xdi0041 | Solidarity | Which collective commitments deserve protection? |
  | xdi0042 | Responsibility | Who should bear responsibility for repairing systemic exclusions? |
  | xdi0044 | Repair | After a serious breach of a voluntary group's rules, which responses deserve support? |
  | xdi0045 | Reconciliation | After wrongdoing has stopped and obligations have been met, what should be expected? |
  | xdi0046 | Mediation | What should a mediator prioritize when parties voluntarily seek help? |
  | xdi0047 | Exclusion | When repeated non-dangerous rule violations persist, which should be the default? |
  | xdi0051 | Exit | When a member leaves over an unresolved disagreement, how should the community read the leaving? |

  Flag: these names are long for map labels; the `question` field duplicates them.
  If the coordinator prefers short question-style names instead, that is a rewording pass.
- **Statistics:** synthesis says "add statistics where figures exist" — the frozen
  statistics live in the research document, not in topic fields (frozen topics
  carry no statistic field), so nothing was added to the JSON. Nothing invented.
- **Inventory layer:** full pre-built `discourse-inventory.json` (28 topics, 6
  categories, 6 archetypes), validated with `validate_inventory.py` (0 FAIL).
  (Synthesis said the inventory was "empty until built" — this file is that build.)
- **Emblems copied:** 11 frozen archetypes from the run01 branch. All 12 production
  emblem files were already in the worktree. The 6 inventory archetypes have no
  artwork anywhere — gap.
- **Cap:** 11 of 12 production archetypes still over cap (80+ counts 4–17;
  only discourse-pluralist is within cap). The 11 folded independent archetypes
  and 6 inventory archetypes are all within cap. Ratings NOT altered. See owner
  question 2.
- **Contract check:** 0 violations.
- **Validation:** parses; no duplicate IDs; every topic has `layer`; every sample
  has `emblem` field and `count == len(ratings)`; all ratings reference existing
  topics. 6 emblem *files* missing (inventory archetypes only).

## Nous — RESOLVED (Levin core + mainstream, 28 dropped topics restored)

| | Before (production) | Before (frozen independent) | After (merged) |
|---|---|---|---|
| Topics | 55 | 42 | **115** (97 stance + 18 inventory) |
| Flanks (poles) | 158 | 90 | **266** |
| Samples | 8 | 17 | **43** (8 production + 17 frozen + 13 redo + 5 inventory) |
| Categories | 8 | 6 | 20 (8 production + 6 frozen + 6 inventory) |

- **Base:** production Nous (Levin-centred, 55 topics / 8 categories, meter
  `conviction`, `defaultLayout` kept — settings only, no topic IDs).
- **Mainstream block restored from frozen independent (`da15f36`), all 42 topics
  with frozen IDs and frozen category names/IDs:** Theories of Consciousness (7),
  Machine Minds (7), Animal and Edge-Case Minds (7), Self, Will and Agency (7),
  Mental Health and Diagnosis (7), Altered States, Death and Neurotech (7).
  **All 28 dropped topics verified present by name** (Physicalism About the Mind;
  Does Experience Overflow Access?; Predictive Processing; Chatbots That Say They
  Have Feelings; The Turing Test as Evidence; Mind Uploading; AI Companions;
  Octopus Farming; Fetal Pain; Life in Locked-In and Minimally Conscious States;
  What Libet Experiments Show; Neuroscience in the Courtroom; Split Brains and the
  Unity of Mind; Can We Trust Introspection?; Psychedelic Therapy; What Is a Mental
  Disorder?; Categories or Dimensions?; Prolonged Grief Disorder; Antidepressants
  and the Serotonin Story; The Rise in ADHD Diagnoses; Autism: Difference or
  Disorder?; Compulsory Treatment; Near-Death Experiences; Brain Death as Death;
  Meditation's Benefits; Is Hypnosis a Special State?; Mental Privacy and
  Neurorights; Brain Implants: Hope or Hype?). The 14 already restored in the redo
  plus these 28 = the full frozen set of 42, all on the same stance map.
- **Near-overlaps kept as deliberate duals** (Levin-framed production topic +
  mainstream frozen topic, different IDs/poles): Free will (xno0055 vs nous0022);
  Mind Uploading (xno0043 "Mind Uploading & Digital Afterlives" vs nous0012);
  The hard problem, reframed (xno0039 vs nous0001); Meditation & Pure Awareness
  (xno0044 vs nous0038 "Meditation's Benefits"); Psychedelics & Ego Dissolution
  (xno0045 vs nous0028 "Psychedelic Therapy"); Animal Consciousness Frontier
  (xno0041 vs nous0018); Large Language Models (xno0040 vs nous0008).
- **Redo material (branch commits 810c450/15df8bc):** per the synthesis, only the
  Levin *archetypes* were taken from the redo — the redo's 30 Levin topics were
  NOT added (production already covers the Levin ground; adding them would
  duplicate it). The 13 new redo archetypes (nou-basal-cognition-biologist,
  nou-cell-learning-experimentalist, nou-plant-behaviour-researcher,
  nou-neurocentric-sceptic, nou-organicist-philosopher-of-biology,
  nou-active-inference-theorist, nou-developmental-geneticist,
  nou-regenerative-medicine-scientist, nou-cancer-geneticist,
  nou-synthetic-morphology-engineer, nou-sceptical-biophysicist,
  nou-evolutionary-biologist, nou-biosafety-committee-chair) were brought in with
  ONLY their ratings on the 14 restored topics, remapped to frozen IDs
  (redo nous0031–0044 → frozen nous0001, nous0003, nous0004, nous0007, nous0022,
  nous0024, nous0008, nous0009, nous0014, nous0015, nous0016, nous0018, nous0021,
  nous0040). The 14 restored topics are pole-identical between redo and frozen, so
  the remap is exact. Each redo archetype keeps 14 ratings; its 30 ratings on
  redo Levin topics were dropped (no counterpart in the merged file; no ratings
  invented for production Levin topics). Their `count` is 14.
- **Inventory layer:** full pre-built `nous-inventory.json` (18 topics, 6 categories,
  5 archetypes), validated with `validate_inventory.py` (0 FAIL). **Ambiguity
  flagged:** the synthesis/task says the inventory is thin — only a few frozen
  practice topics (meditation, psychedelic therapy, neurotech, AI companions) seed
  a small inventory, and mainstream theory topics must NOT be forced into it. The
  pre-built file's 18 topics are all interest-format (following/reading/doing),
  not forced theory topics, so I folded the whole file — but it is 18 topics,
  not "a few". See owner question 3.
- **Emblems copied:** 30 total. Frozen 17: 11 from the run01 branch tip, 6 from
  the frozen commit `da15f36` (nou-biological-psychiatrist,
  nou-classification-committee, nou-critical-psychiatry, nou-neurodiversity-advocate,
  nou-neurolaw-scholar, nou-neurotech-entrepreneur — removed as orphans from the
  branch tip in 15df8bc; byte-verified against the frozen commit). Redo 13: from
  the branch tip. Production emblems: `nous-illusionist.svg` was already in the
  worktree; the other 7 production archetypes' files exist in NEITHER worktree
  nor branch (pre-existing gap). The 5 inventory archetypes have no artwork — gap.
- **Contract violations (pre-existing production defects, carried over unchanged,
  NOT fixed): 7 production archetypes × 9 topics (xno0042–xno0050) × 2 flanks =
  126 records.** On these nine later-added "line" topics (Plants & Fungal
  Networks; Mind Uploading & Digital Afterlives; Meditation & Pure Awareness;
  Psychedelics & Ego Dissolution; The Cognitive Light Cone; Platonic Space of
  Patterns; Target Morphology & Anatomical Homeostasis; Evolutionary Innovation
  via Bioelectric Shift; Redrawing the Human Cognitive Light Cone) each rating
  has a single `line` pole whose value does not match `intensity` (e.g.
  nous-chauvinist on xno0042: advocacy `{line: -40, intensity: 92}`). The
  intensity looks computed from something other than the stored pole. See owner
  question 4.
- **"Leftovers" strawman pole NOT rewritten** — the synthesis notes it still needs
  a rewrite but gives no replacement wording, and merge rules forbid improving pole
  wording beyond what the synthesis directs. See owner question 4.
- **Cap:** 7 of 8 production archetypes still over cap (nous-pluralist 32,
  nous-contemplative-panpsychist 21, nous-illusionist 15,
  nous-neuro-computationalist 12, nous-embodied-biopsychist 8, nous-chauvinist 7,
  nous-electroceutical-bioengineer 6; only nous-keeper is within cap). Frozen,
  redo, and inventory archetypes are all within cap. Ratings NOT altered.
- **Validation:** parses; no duplicate IDs; every topic has `layer`; every sample
  has `emblem` field and `count == len(ratings)`; all ratings reference existing
  topics. 12 emblem *files* missing (7 production + 5 inventory, as above).

## Sex — RESOLVED (interest inventory + positions preference layer + stance map)

| | Before (production) | Before (frozen independent) | After (merged) |
|---|---|---|---|
| Topics | 370 | 41 | **397** (356 inventory incl. 7 positions + 41 stance) |
| Flanks (poles) | 709 | 84 | **765** |
| Samples | 38 | 23 | **61** (38 production + 23 independent) |
| Categories | 18 | 7 | 25 (18 production + 7 frozen) |

- **Interest inventory (layer `inventory`):** production's 370 topics, trimmed by
  14 near-duplicate removals → 356. **The comparison named a count (14 pairs) but
  did not name the pairs**, so the pairs below are my semantic judgement
  (same practice, no meaningful distinction); the removed topic's ratings were
  pruned, NOT transferred to the survivor (no inference). Borderline pairs I
  considered and KEPT: Lipstick/Makeup, Cold Touch/Temperature,
  Lactation/Breastfeeding, Tease & Denial/Edging, Female/Male humiliation
  (complements, not duplicates), Cowgirl/Reverse cowgirl (distinct positions),
  Discipline/Domestic Discipline, Flogging/Fire Flogging, Foot/Boot Worship,
  Older Men/Older Women.

  | Removed | Name | Survivor | Survivor name |
  |---|---|---|---|
  | t0059 | Clit Spanking | t0060 | Pussy Spanking |
  | t0081 | Ball Kicking | t0082 | Ballbusting |
  | t0078 | Fish Hooks | t0079 | Flesh Hooks |
  | t0244 | Fear | t0245 | Fear Play |
  | t0247 | Military Interrogation | t0246 | Interrogation |
  | t0170 | Knee High Socks | t0171 | Socks |
  | t0286 | FMF threesomes | t0278 | Threesomes |
  | t0436 | MMF threesomes | t0278 | Threesomes |
  | t0057 | OTK Spanking | t0056 | Hand spanking |
  | t0327 | Orgasm denial | t0326 | Orgasm control |
  | t0360 | Domestic service | t0359 | Acts of service |
  | t0357 | Pursuit & Capture | t0351 | Hunter / prey |
  | t0036 | Speech restriction | t0035 | Gags |
  | t0337 | Anal Chastity | t0328 | Chastity |
- **Pre-existing orphan ratings pruned:** production samples rated 12 topic IDs
  that no longer exist as topics (t0051, t0052, t0053, t0054, t0055, t0115, t0151,
  t0290, t0408, t0426, t0427, t0428 — topics deleted from production earlier while
  their ratings lingered). These were pruned along with the 14 duplicate removals;
  e.g. submissive/top/bottom/master-mistress/slave/owner/pet/daddy-mommy/little/
  experimentalist/non-monogamist/hotwife/cuckquean/bull/stag-vixen each went
  382 → 356 ratings. All `count` fields reset to match.
- **Physical-positions preference layer (`layer: inventory`, `sublayer: positions`,
  7 topics, in the Positions category):** each question rewritten in neutral
  personal-preference wording; names, glyphs, research text, and ratings
  unchanged (ratings carry over as-is).

  | ID | Name | New question (old question replaced) |
  |---|---|---|
  | t0317 | 69 | How much do you enjoy 69 — giving and receiving oral sex at the same time? |
  | t0318 | Cowgirl | How much do you enjoy cowgirl — being on top, or having your partner on top of you? |
  | t0319 | Doggystyle | How much do you enjoy doggystyle — sex from behind? |
  | t0320 | Missionary | How much do you enjoy missionary — face-to-face sex? |
  | t0321 | Reverse cowgirl | How much do you enjoy reverse cowgirl — being on top facing away, or having your partner on top facing away? |
  | t0322 | Spooning | How much do you enjoy spooning — lying side by side, one partner behind the other? |
  | t0323 | Standing Sex | How much do you enjoy standing sex? |

  No new positions added — production's seven cover the common physical positions;
  none was judged missing. Loaded wording removed (e.g. "Do you fuck standing
  up", "take it from behind… is it the depth, the grip on the hips, or the
  not-seeing-each-other that does it for you").
- **Queening (t0324) and Gorean Slave Positions (t0325) moved OUT of the positions
  layer into the broader interest inventory** (still `layer: inventory`, no
  sublayer, ratings/type/give-receive labels unchanged): Queening → "Sex acts >
  Oral" subcategory; Gorean Slave Positions → "Roleplay & identity > Authority"
  subcategory (alongside Gor, t0132).
- **Stance map (`layer: stance`, 41 topics):** all frozen independent Sex topics
  (ce2016c), 7 categories with frozen names/IDs, plus all 23 frozen archetypes
  with ratings unchanged. **KNOWN WEAKNESS (flagged, not fixed): the frozen
  independent Sex has 0% sourced statistics** — every pole's statistic reads "No
  reliable statistic found". No statistics were invented. See owner question 6.
- **Redo positions work (810c450) NOT folded in:** the branch tip adds a 6-topic
  "Positions and Preferences" block (sex0042–0047: Variety in Positions; The
  Orgasm Gap; Top, Bottom or Versatile; Who Is on Top; Talking About Preferences;
  Adapting for Pain, Pregnancy or Age) plus 2 samples (sex-sex-advice-columnist,
  sex-pelvic-health-physiotherapist). The synthesis directs the positions layer to
  be seeded from the production Positions category, not from this block, so it was
  left out. See owner question 5.
- **Emblems copied:** 23 frozen archetypes from the run01 branch. All 38
  production emblem files are missing from BOTH the worktree and the branch
  (pre-existing production gap in this repo). Adam and Eve had NO emblem field at
  all in production — set to `images/emblems/adam.svg` /
  `images/emblems/eve.svg` (files do not exist anywhere) and flagged as gaps.
- **Cap:** 28 samples remain over cap (80+ counts: sadist 5, masochist 11,
  rope-bunny 7, rigger 10, brat 8, brat-tamer 11, dominant 9, service-submissive 11,
  exhibitionist 12, voyeur 12, degradee 7, degrader 5, primal 12, prey 15,
  cuckold 13, sensation-seeker 7, edge-player 7, master-mistress 40, slave 30,
  owner 4, pet 4, daddy-mommy 6, little 7, adam 53, eve 66, roleplay-enthusiast 33,
  findom 30, blood-bodymod-player 27). The synthesis's "apply a cap so archetypes
  discriminate" cannot be met without rating surgery, which merge rules forbid.
  See owner question 2.
- **Contract check:** 1 violation, frozen-side, carried over unchanged:
  sex-nordic-model-abolitionist on sex0037 (Sex Work Law), receptivity
  `{dec: -35, nord: 35, ban: -9, intensity: 35}` — a tie at |35| where the
  first-declared tie rule gives −35, not 35.
- **Validation:** parses; no duplicate IDs; every topic has `layer`; the 7 positions
  topics have `sublayer: positions` and Queening/Gorean do not; every sample has
  an `emblem` field and `count == len(ratings)`; all ratings reference existing
  topics. 38 emblem *files* missing (all production samples, as above).

---

## Things needing the owner's call (exact questions)

1. **Matter — cost-and-scaling topics.** Synthesis: "Add cost-and-scaling topics,
   if the owner wants an engineering-economics angle." *Question: does the owner
   want a cost-and-scaling / engineering-economics block added to Matter?*
2. **Cap compliance on all four skins.** Carried-over production archetypes remain
   over the 80+-on-more-than-3-topics cap (Matter 13, Discourse 11, Nous 7,
   Sex 28). Merge rules forbade altering ratings, so nothing was changed.
   *Question: remove the over-cap archetypes, accept them as-is, or authorize a
   rating-surgery pass to bring them under the cap?*
3. **Nous inventory scope.** I folded the full 18-topic pre-built inventory file;
   the synthesis/task calls the Nous inventory "thin/small", seeded by only a few
   practice topics. *Question: keep the 18-topic inventory, or trim it to just
   the practice topics (meditation, psychedelic research, neurotech, AI
   companions, etc.)?*
4. **Nous "Leftovers" pole + intensity defects.** The strawman pole wording on
   "Parts that outlive the whole" was not rewritten (no replacement directed), and
   126 carried-over rating records on xno0042–xno0050 violate the intensity
   contract (single `line` pole vs a separate intensity number).
   *Question: authorize a fix pass — rewrite the "Leftovers" pole and recompute
   the xno0042–xno0050 intensities from the stored poles?*
5. **Sex redo block.** The branch tip's 6-topic "Positions and Preferences" block
   + 2 samples were left out (synthesis doesn't direct them). *Question: fold
   them into the merged Sex skin, or leave them out?*
6. **Sex stance statistics: 0% sourced.** The frozen independent Sex stance map
   carries no sourced statistics on any pole. *Question: commission sourced
   figures for the stance topics (HPV vaccination, PrEP, etc.), or ship the
   stance map unsourced?*
7. **Emblem gaps.** (a) The 16 inventory archetypes (5 Matter + 6 Discourse + 5
   Nous) have no emblem artwork anywhere. (b) Production emblem files are absent
   from this repo for 13 Matter + 7 Nous + 38 Sex samples (Discourse production
   emblems are all present). *Question: draw emblems for the inventory
   archetypes, and confirm the production Sex/Matter/Nous emblems live in the app
   repo (not capades-skins)?*

## Ambiguities / judgement calls (for the coordinator, not the owner)

- **Matter inventory source:** synthesis describes the inventory as production
  domain topics; I used the pre-built inventory file per the coordinator brief.
- **Discourse renames:** names set to the full `question` field verbatim — long
  map labels, duplicating the question field. A short-question rewording pass is
  possible if the coordinator prefers.
- **Sex near-duplicate 14:** the comparison gave only the count; the 14 pairs are
  my semantic judgement (table above). The exact 14 may differ from the
  comparison's own list.
- **Matter base top-level:** meter `conviction` and no `defaultLayout` (frozen
  base). If the app needs a `defaultLayout`, production's cannot be reused
  as-is (it references production topic IDs).
- **Other workers were active in the same worktree** (bio, dharma, fast, lingua,
  philos, polis, praxi, simul, tech, voca files show as modified). I touched
  only `mattercapades.json`, `discoursecapades.json`, `nouscapades.json`,
  `sexcapades.json` plus new files under `images/emblems/` for my four skins'
  independent/redo archetypes. Nothing committed, nothing pushed.
