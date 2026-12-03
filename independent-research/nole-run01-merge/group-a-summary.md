# Group A merge summary — Chem, Theori, Quanta, Experi

**Worker:** YoBiche (subagent) · **Date:** 2026-12-02 (America/Chicago) · **Branch:** `yobiche/nole-run01-merge-2026-12-02`
**Worktree:** `/home/hatch/workspace/scratch/nole-run01-merge/` · **No commit/push made** (coordinator commits).

**Files changed by this worker — ONLY these:**
- `chemcapades.json`, `theoricapades.json`, `quantacapades.json`, `expericapades.json` (overwritten in place)
- 52 new files under `images/emblems/` (copied from the run01 branch — see Emblems)
- Nothing else. Other skin JSONs in the worktree show as modified — those are sibling workers (other groups) writing concurrently 03:56–03:59 UTC; my four files were written 03:59:29–03:59:30 UTC. Verify no sibling overwrote my four before committing.
- Working files (not in the repo): `~/workspace/scratch/nole-run01-merge-work/` — `merge.py`, `validate.py`, `merge-report.json`, `validation-report.json`, `validation-output.txt`, `experi-inventory.json` + notes, `inv_experi.py`, `build_inv.py`, `backup-prod-orig/` (pre-merge production copies).

## Headline numbers

| Skin | Topics before → after | Poles before → after | Samples before → after | Cats before → after | Layer split (stance / inventory) |
|---|---|---|---|---|---|
| Chem | 76 → **106** | 245 → **287** | 14 → **32** | 8 → 16 | 55 / 51 |
| Theori | 74 → **106** | 212 → **257** | 19 → **38** | 6 → 15 | 67 / 39 |
| Quanta | 70 → **109** | 221 → **274** | 17 → **35** | 6 → 14 | 84 / 25 |
| Experi | 73 → **106** | 219 → **267** | 11 → **29** | 6 → 14 | 51 / 55 |
| **Total** | **293 → 427** | **897 → 1,085** | **61 → 134** | **26 → 59** | **257 / 170** |

No samples removed in any skin. No ratings invented; no cross-source ratings (validated — every sample rates only its own source's topics).

## CRITICAL finding: the retrofit did NOT touch production

The task brief said to check whether retrofit material (db5695f) was already in production. **It was not — and could not have been.** Commit `db5695f` modified only paths under `independent-research/nole-executor-2026-12-01-run01/` (the independent skins, research docs, tools, emblems). The production root JSONs were untouched by it. Verified independently:

- Production topic IDs (`xch`/`xth`/`xqa`/`xex`) vs frozen IDs (`chm`/`thr`/`qnt`/`exp`) — disjoint namespaces; production contained zero frozen topic IDs.
- Production sample IDs vs frozen sample IDs — disjoint except one experi collision (see Experi).
- Topic-name overlap production vs retained frozen blocks: empty for all four skins.
- So this was a **full merge, not a top-up**. The retrofit still mattered: (a) its institutional archetypes were folded in for Chem/Theori exactly as the syntheses' Add sections direct; (b) its cap pass exists on the branch for any future cap work (see below).

## Receptivity contract — model correction (important)

The comparison docs say the independent skins derive receptivity from "a per-archetype openness (stored in a CSV)". **That is wrong.** The frozen openness CSVs (`research/<skin>-openness.csv` at `da15f36`) are keyed by **(archetype, topic)** — `archetype,topic,openness`, integer percent, varying per topic (e.g. chm-precaution: 0.25 on chm0022, 0.30 on chm0023/24, 0.40 on chm0025/27/30, up to 0.55). My first validator pass (single-openness-per-archetype model) flagged all 46 frozen archetypes with exactly one "bad" pair each — a false positive from the wrong model. Re-checked against the CSVs with exact Fraction arithmetic (`receptivity = round-half-even(openness/100 × advocacy)`):

- **14,665 (adv, rec) pairs checked across the four merged skins: 0 violations.**
- Chem 3,651 · Theori 4,274 · Quanta 3,974 · Experi 2,766 pairs, all exact.
- Production archetypes DO fit a single per-archetype openness (verified by interval fit) — the two sources use different openness granularities; both are contract-compliant as carried.
- Intensity also verified everywhere (signed largest-|value| pole; receptivity intensity = that pole's receptivity).
- No carried-over rating was altered. Nothing was silently fixed.

## The 80+ cap of 3 — NOT applied (deliberate, flagged)

The syntheses say "apply the cap of 3". The task brief says "Do not alter carried-over ratings". I followed the brief: **ratings carried verbatim, cap violations reported, not fixed.** Applying the cap would mean lowering advocacy values on 70 of 134 archetypes — including **all 61 production archetypes** (up to 53 topics at 80+ for che-polymer, 51 for exp-metrologist). Capping only the independent side while production stays untouched would be incoherent. The retrofit's cap pass exists at `db5695f` for the independent side only. **Owner question 1** (below) asks whether to cap at all.

Over-cap counts (topics with any advocacy ≥ 80, merged skin):
- Chem 17 archetypes over cap: all 14 production (18–53 topics) + chm-precaution 10, chm-process 7, chm-green 5. Institutional + inventory archetypes comply (≤ 3).
- Theori 23: all 19 production (13–46) + thr-aesthete 6, thr-educator 5, thr-ai-optimist 5, thr-finitist 4.
- Quanta 19: all 17 production (6–42) + qnt-critic 4, qnt-lab-director 4.
- Experi 11: all 11 production (27–51); all 13 frozen experi archetypes comply after pruning to the 15 retained topics.

## Emblems

- **52 SVGs copied** from the run01 branch (`git show origin/independent-research/nole-run01:independent-research/nole-executor-2026-12-01-run01/images/emblems/<id>.svg`) into worktree `images/emblems/`: all 46 frozen archetype emblems + 6 institutional (chm-iupac, chm-echa, chm-opcw, thr-imu, thr-clay, thr-curriculum). All 52 verified present after copying.
- **Pre-existing gap on main (NOT caused by this merge): 57 of 61 production sample emblem files do not exist in capades-skins.** Only 68 emblem files are tracked on origin/main; of my four skins' production emblems only 4 exist on disk (che-instrumentalist, theo-finitist, quanta-asymptotic-safety, quanta-causal-dynamical-triangulations). The JSON `emblem` fields are all present; the files are absent. See Owner question 7.
- **21 inventory archetype emblems do not exist anywhere** (never drawn; inventory notes say so). Their `emblem` fields were set to the conventional path `images/emblems/<sample-id>.svg` (e.g. `images/emblems/chemcapades-inventory-1.svg`) so the field exists and follows the convention; the files are owed as artwork.
- **Mis-copy caught and fixed:** my first emblem pass copied the branch's `exp-accelerator.svg` onto production's `exp-accelerator` — that file is the *retrofit independent archetype's* emblem, not production's. Removed. Production `exp-accelerator.svg` remains absent like the other 56 production emblems.
- Total emblem files missing on disk after merge: 78 (57 production + 21 inventory). Validation lists them per skin.

## Inventory validation

- `validate_inventory.py` (production Quest as reference): **chem 0 FAIL, quanta 0 FAIL, theori 0 FAIL.** (Note: with the *frozen* Quest as reference it reports 2 FAILs per file on scribe/sceneSetter block shape — the MANIFEST's "0 fail, 0 warn" holds against production Quest, which is what the files were built against. The symlink I used for the run is at `~/workspace/scratch/nole-run01-merge-inputs/questcapades.json`, pointing at the worktree production file.)
- My built **experi-inventory.json: 0 FAIL, 0 WARN** (18 topics / 6 categories / 5 archetypes, 80+ per archetype [2,2,2,2,2]). Built with the same generator (`build_inv.py` + `inv_experi.py`, both in merge-work) following the other three files' rules. File saved at `~/workspace/scratch/nole-run01-merge-work/experi-inventory.json` (+ notes). It is NOT in the repo worktree; coordinator decides whether it belongs in `comparison/inventory/`.

## How inventory topics were folded in (mechanical adaptation, recorded)

Inventory topics arrive without `poles`, `widget`, `glyph`, `hovertip`, `source`, `communities`, `archetype`. To make them production-shaped I added, mechanically from the topic's own fields only:
- `poles`: one pole, `key` = slug of the topic name, `label` = topic name; `widget`: `monopole-slider`; `archetype`: `null`.
- `hovertip`: `{issue: <question>, poles: [{label: <name>, text: <research.self.reasons>}]}`.
- `layer`: `inventory`. Kept `research` block as-is (app ignores unknown fields).
- No `glyph`/`glyphLabel` added (no artwork exists). The app falls back to a star/category glyph for glyph-less topics (`02g-definitions-ratings.js:740`), so this renders, just without a custom icon.
- No `source`/`communities` (not in inventory data).
- Inventory sample `skin` / `payload.skin` changed from `<skin>-inventory` to the merged skin id (e.g. `chemcapades`); sample IDs kept (`chemcapades-inventory-1`, … — proposal IDs, owner/YoBiche to confirm at wiring time).

## Widget mapping (frozen topics)

- Frozen `slider` (2 poles, independent sliders) → production `linear-sliders` (identical semantics; the production widget for this shape). Counts: chem 12, theori 15, quanta 14, experi 15 retained topics mapped; `triangle` kept as-is.
- No retained frozen topic used `switchbox` (the only frozen switchbox topic, chm0039 Publishing Model, is in the non-retained Society block).
- Post-merge widget census per skin is in the validation output; no `slider`/`switchbox` remains in any merged file.

## Category splits (synthesis: no category over 8 direct topics)

Implemented as in-schema `subcategories` (the shape quest/sex/polis use: category keeps `id`/`name`/`about`, gains `subcategories: [{id, name, topics}]`, drops top-level `topics`). Subcategory IDs are globally sequential per skin (`xchs01…`, `xths01…`, `xqas01…`, `xexs01…`, matching the `xqus01…` convention). Category names unchanged, so `defaultLayout.branchOverrides` keys still match. After merge every category in all four skins has ≤ 8 direct topics (validated). Detail per skin below.

## What was NOT implemented (synthesis items with no schema or no direction)

- **Chem "beginner path" (15–20 topics):** no schema field for a path exists; not built. Owner question 4.
- **Chem "tag insider X vs. Y topics as an advanced layer":** the synthesis says "consider" — not implemented, no tagging mechanism specified.
- **Quanta institutional archetypes (journals, funders, collaboration spokespeople):** none exist yet anywhere; the 5 retrofit quanta archetypes are programme/person types, not institutional. Owner question 2.
- **Near-duplicate pairs considered and KEPT** (synthesis named no specific pair for quanta/experi): quanta `Dark matter` (xqa0013, the phenomenon) vs `Dark Matter Theory Landscape` (xqa0050, the theories) — different questions; experi `Authorship` (xex0024, general) vs `Authorship & Credit in Large Collaborations` (xex0050, large-collaboration scope) — different scopes.
- **Theori stance-text ambiguity:** the synthesis stance paragraph lists "what mathematics is, foundations, proof, machines, profession, education" as independent, but its Retain list gives only Machines / Profession / Learning from independent (foundations/proof come from production, which the comparison says is better there). I followed the Retain lists (15 topics). If the owner meant all six independent categories, that is 21 more topics (thr0001–thr0021) to fold in.
- **Statistics/Move lines:** they live in the research docs (`research/<skin>-research.md`, §-referenced by each topic's `source` field), not in the JSON. Folding the topics carried the `source` pointers; no statistic fields were added to topics.
- **Frozen categories have no `about`:** carried as-is (cat-hazard, cat-energy, etc. have no `about` key). Production categories keep theirs.
- **Single top-level `meter`:** kept production's (`understanding` / `position` / `experience`). The inventory layer's `interest` meter is carried by `layer: "inventory"` + `type: "single"`; a merged file has one `meter` field, so this is a wiring note, not something I could fix in the JSON.

---
## Per-skin detail

### Chem — 76 → 106 topics, 245 → 287 poles, 14 → 32 samples, 8 → 16 categories

**Production before:** 76 topics / 245 poles / 14 samples / 8 categories. **Merged:** 106 / 287 / 32 / 16. Layers: stance 55, inventory 51.

**Kept from production (74 topics):** all except the merged identity trio (below).
- Stance (41): Ontology & Metaphysics 9, Periodic System 4, Epistemology 13, Disciplinary Identity identity-side 4 (xch0015 survivor, xch0016, xch0018, xch0059), Ethics/Sustainability/Lab Safety 7, Materials/Energy stance-side 4 (xch0037, xch0040, xch0041, xch0069).
- Inventory (33): Disciplinary Identity method-side 11 (total synthesis, protecting groups, retrosynthetic design, C-H activation, flow vs. batch, click vs. bespoke, precious vs. earth-abundant, catalyst discovery, activation modes, main-group mimics, metal-metal bonding), Kinetics/Thermo/Emergence 7, Codification/Pedagogy/Life 8, Materials method-side 7.

**Folded in from independent — Safety, Health and Environment (8, `cat-hazard`, chm0022–29) + Energy, Climate and Resources (6, `cat-energy`, chm0030–35), all stance.** IDs kept (`chm…`). The other 28 frozen chem topics were NOT retained (What Chemistry Is / How Chemists Know / Making Molecules / Chemistry and Society duplicate production's conceptual core, which the comparison rates better). Frozen archetypes' ratings on those 28 topics were dropped with the topics.

**Inventory layer folded in:** chem-inventory.json, 18 topics / 6 categories (`xchc51–56`, xch5001–5018) + 5 archetypes (`chemcapades-inventory-1…5`, count 18 each).

**Institutional archetypes from the db5695f retrofit (synthesis Add: "IUPAC terminology, REACH regulator, OPCW" — exact match):** chm-iupac (The IUPAC Terminology Officer), chm-echa (The REACH Agency Official), chm-opcw (The OPCW Ethics Officer). Ratings taken from db5695f verbatim, pruned to the 14 retained topics → count 14 each. The other 4 retrofit chem archetypes (chm-realist, chm-electro, chm-minerals, chm-sufficiency) were NOT folded in — they are not institutional and the synthesis does not direct them; they remain available at db5695f.

**Removed/merged:** xch0076 (The Core Mission of Chemistry) + xch0019 (Chemistry's purpose) merged into xch0015 (Chemistry's identity), per synthesis "near-duplicate topics in Disciplinary Identity merged into one". Survivor renamed "What is chemistry, and what is it for?" Their ratings were removed from all 14 production samples (counts 76 → 74); no other production topic was dropped.

**Renamed (13):** the 12 one-word names, each reworded as a question from the topic's own `question` field: Orbitals → "Are orbitals real, or just math?"; Mechanisms → "Are electron-pushing arrows indispensable, or a misleading crutch?"; Experimentation → "Does theory lead the bench, or the bench lead theory?"; Sustainability → "Should sustainability constrain discovery from day one?"; Chemophobia → "How should chemists respond to chemophobia?"; Control → "Is chemistry ruled by thermodynamics or by kinetic trapping?"; Catalysis → "Which catalytic paradigm holds the greatest promise?"; Assembly → "Does the frontier lie in covalent frameworks or reversible assemblies?"; Nomenclature → "Which naming system should chemists prioritize?"; Pedagogy → "What is the best way to introduce students to molecules?"; Dissemination → "Do you publish openly, or patent and protect?"; Materials → "MOFs, polymers, or soft matter: which materials lead?" — plus the xch0015 survivor rename above.

**Reorganised (11 subcategories):** Ontology → "What exists" (5) / "Kinds & classification" (4); Epistemology → "How we know" (5) / "Models & explanation" (3) / "New instruments of knowing" (5); Disciplinary Identity → "Identity & values" (4) / "Making molecules" (5) / "Catalysis, activation & process" (6); Materials → "Origins & the plastics question" (2) / "Energy, materials & matter" (5) / "Drug discovery" (4). Periodic (4), Ethics (7), Kinetics (7), Codification (8) left flat (≤ 8).

**Samples:** production 14 (counts 76 → 74) + frozen 10 (counts 42 → 14) + institutional 3 (42 → 14) + inventory 5 (18). No samples removed.

**New IDs created:** none for topics (independent IDs kept; inventory IDs as built). No ID remaps.

**Emblems copied (13):** chm-autolab, chm-educator, chm-green, chm-medchem, chm-openscience, chm-philosopher, chm-precaution, chm-process, chm-reductionist, chm-synthesist, chm-iupac, chm-echa, chm-opcw. **Emblem files still missing (18):** 13 production (all except che-instrumentalist) + 5 inventory.

**Validation:** hard checks pass (parse, counts, layer on all 106 topics, no dup ids/names, count == len(ratings), all rating keys resolve, no cross-source ratings, ≤ 8 direct topics per category, no `slider`/`switchbox` left). Receptivity: 3,651 pairs, 0 violations. Over cap: 17 archetypes (see above). Unheld topics (no archetype ≥ 56 on any pole): 1 — chm0031 Hydrogen's Role.

**Same-name notes:** frozen "The Green Chemist" (chm-green) vs production "Green & Sustainable Chemistry Reformer" (che-green); "The Medicinal Chemist" (chm-medchem) vs "The Medicinal Chemist & Drug Hunter" (che-medicinal); "The Industrial Process Chemist" (chm-process) vs "The Industrial Process Pragmatist" (che-process). Distinct IDs, kept as-is.

### Theori — 74 → 106 topics, 212 → 257 poles, 19 → 38 samples, 6 → 15 categories

**Production before:** 74 / 212 / 19 / 6. **Merged:** 106 / 257 / 38 / 15. Layers: stance 67, inventory 39.

**Kept from production (73 topics):** all except xth0002 (below).
- Stance (52): Foundations & Ontology 13 (after drop), Method & Style 11, Proof & Verification 10, Beauty & Reality 8, The Mathematical Life 10.
- Inventory (21): Branches & Territory, all 21 topics, as the opt-in advanced layer per synthesis.

**Folded in from independent — Machines and Mathematics (4, `cat-machines`, thr0028–31) + The Mathematical Profession (6, `cat-profession`, thr0032–37) + Learning Mathematics (5, `cat-learning`, thr0038–42), all stance.** The other 27 frozen theori topics were NOT retained (What Mathematics Is / Foundations and Axioms / Proof and Knowledge / How Mathematics Is Done duplicate production's foundations/proof core). See the stance-text ambiguity note above.

**Inventory layer folded in:** theori-inventory.json, 18 topics / 6 categories (`xthc51–56`, xth5001–5018) + 5 archetypes (`theoricapades-inventory-1…5`, count 18 each).

**Institutional archetypes from the db5695f retrofit (synthesis Add: "IMU, Clay, curriculum bodies" — exact match):** thr-imu (The IMU Prize Committee Officer), thr-clay (The Clay Institute Prize Officer), thr-curriculum (The National Curriculum Official). Ratings from db5695f verbatim, pruned to the 15 retained topics → count 15 each. The other 3 retrofit theori archetypes (thr-ethno, thr-ethics, thr-researcher) were NOT folded in — not institutional, not synthesis-directed; available at db5695f.

**Removed/merged:** xth0002 ("Foundations") merged into xth0001 ("Foundations of Mathematics") as a near-duplicate, per synthesis ("Duplicate or one-word topics ('Foundations', 'Mathematics', 'Purpose')"). Its ratings removed from all 19 production samples: four samples went 72 → 71 and fifteen went 74 → 73. (The four at 71 already missed two other topics before the merge; preserved as-is.)

**Renamed (15):** Mathematics → "Is math discovered or invented?"; Infinity → "Is infinity a thing, or just a direction?"; Method → "Do you submerge problems in machinery or crack them directly?"; Thinking → "Do you think in pictures or in symbols?"; Intuition → "Do you trust mathematical intuition?"; Combinatorics → "How strong is your passion for the finite and discrete?"; Continuity → "Do you live in the discrete world or the continuous one?"; Purpose → "What is mathematics for?" (poles Pure / Pasteur's Quadrant / Applied); Proof → "Do you trust formal rigor, or mathematical intuition?"; Values → "What makes good math: a beautiful proof or a powerful theorem?"; Results → "Do you value simple results or deep ones?"; Beauty → "Is beauty in math a guide to truth, or just a pleasure?"; Instrument → "How do you explore mathematics?"; Reward → "What is the ultimate reward of pure mathematics?"; Output → "Do you publish fast, or perfect first?"

**Reorganised (15 subcategories):** Foundations → "Foundations & frameworks" (4) / "Truth & knowledge" (6) / "Infinity & the universe" (3); Method & Style → "Abstraction" (4) / "Thinking & intuition" (4) / "Purity & experiment" (3); Branches → "Number theory & algebra" (6) / "Geometry & topology" (5) / "Analysis, dynamics & combinatorics" (5) / "Logic, computation & the field" (5); Proof → "Machine proof" (3) / "What proof is for" (3) / "Standards & trust" (4); Life → "Working together" (5) / "Profession & publishing" (5). Beauty (8) left flat.

**Samples:** production 19 (counts as above) + frozen 11 (42 → 15) + institutional 3 (42 → 15) + inventory 5 (18). No samples removed.

**New IDs created:** none. No ID remaps.

**Emblems copied (14):** thr-aesthete, thr-ai-optimist, thr-constructivist, thr-educator, thr-finitist, thr-formalist, thr-formalizer, thr-platonist, thr-pragmatist, thr-problem-solver, thr-structuralist, thr-imu, thr-clay, thr-curriculum. **Emblem files still missing (23):** 18 production (all except theo-finitist) + 5 inventory.

**Validation:** hard checks pass. Receptivity: 4,274 pairs, 0 violations. Over cap: 23 archetypes. Unheld topics: 0.

**Same-name notes:** frozen "The Finitist" (thr-finitist) vs production "The Finitist" (theo-finitist) — identical names, distinct IDs; likewise "The Formalist" (thr-formalist) vs "Formalism" (theo-formalism), "The Platonist" vs "Platonism", "The Structuralist" vs "Mathematical Structuralism", "The Constructivist" vs "The Constructivist & Univalent Type Theorist". Kept as-is; owner question 5 asks whether to retire one side of each pair.

### Quanta — 70 → 109 topics, 221 → 274 poles, 17 → 35 samples, 6 → 14 categories

**Production before:** 70 / 221 / 17 / 6. **Merged:** 109 / 274 / 35 / 14. Layers: stance 84, inventory 25.

**Kept from production (70 topics, all stance):** the synthesis is explicit that neither version built a genuine inventory for Quanta and that research-programme affiliation is stance, not practice — so every production topic is stance. The inventory layer here is solely the folded-in interest inventory.

**Folded in from independent — Method and Evidence (7, `cat-method`, qnt0029–35) + The Physics Community (7, `cat-community`, qnt0036–42), all stance.** The other 28 frozen quanta topics were NOT retained (Interpreting / Spacetime / Cosmology / Particles duplicate production's core).

**Inventory layer folded in:** quanta-inventory.json, 25 topics / 6 categories (`xqac51–56`, xqa5001–5025) + 6 archetypes (`quantacapades-inventory-1…6`, count 25 each).

**Institutional archetypes:** none folded in. The synthesis Add asks for "Institutional archetypes (journals, funders, collaboration spokespeople)" but no such archetype exists: the 5 retrofit quanta archetypes (qnt-mlphys, qnt-philcosmo, qnt-philphys, qnt-survey, qnt-susy) are programme/person types, not institutional. Owner question 2.

**Removed/merged:** none. Near-duplicate candidates considered and kept (see above): `Dark matter` vs `Dark Matter Theory Landscape`.

**Renamed (14):** Wavefunction → "Is the wavefunction physical reality or human ignorance?"; Measurement → "What happens when you measure?"; Determinism → "Is the universe deterministic or intrinsically random?"; Spacetime → "Is spacetime fundamental or emergent?"; Singularities → "Do quantum effects prevent gravitational singularities?"; Ambition → "Is a final Theory of Everything achievable?"; Universes → "Are there other universes?"; Time → "Does time flow, or is reality an unchanging 4D block?"; Micro-macro → "Where does fundamental physical reality live?"; Information → "Is information the stuff of reality, or just a way of describing it?"; Symmetry → "Is symmetry the foundation, or is its breaking where the action is?"; Fine-Tuning → "Is fine-tuning a crisis or a fact of nature?"; Beauty → "Should beauty or falsifiability guide theoretical physics?"; Mathematics → "Is mathematics discovered or invented?"

**Reorganised (13 subcategories):** Foundations → "Interpretation" (4) / "Wavefunction & measurement" (5) / "Probability, determinism & Bell" (5); Quantum Gravity → "Programmes" (4) / "Spacetime & quantization" (5) / "Beyond GR & SUSY" (5); Cosmology → "Origins" (6) / "Dark sector & distance" (5); Symmetry → "Symmetry & fine-tuning" (4) / "QFT structure" (6) / "Methods & puzzles" (4); Life → "Working style" (4) / "Judgment & strategy" (5). Emergence (8) left flat. Note: the synthesis says "split the two 14-topic categories" but production has THREE 14-topic categories (Foundations, Quantum Gravity, Symmetry) — I split all three, plus the 9-topic Life to meet the ≤ 8 rule.

**Samples:** production 17 (counts unchanged: four at 65, thirteen at 70 — the four at 65 miss five topics already, preserved as-is) + frozen 12 (42 → 14) + inventory 6 (25). No samples removed.

**New IDs created:** none. No ID remaps.

**Emblems copied (12):** qnt-bohmian, qnt-collapse, qnt-cosmologist, qnt-critic, qnt-emergentist, qnt-everettian, qnt-lab-director, qnt-loop, qnt-phenomenologist, qnt-programme-officer, qnt-qbist, qnt-string. **Emblem files still missing (21):** 15 production (all except quanta-asymptotic-safety, quanta-causal-dynamical-triangulations) + 6 inventory.

**Validation:** hard checks pass. Receptivity: 3,974 pairs, 0 violations. Over cap: 19 archetypes. Unheld topics: 0.

### Experi — 73 → 106 topics, 219 → 267 poles, 11 → 29 samples, 6 → 14 categories

**Production before:** 73 / 219 / 11 / 6. **Merged:** 106 / 267 / 29 / 14. Layers: stance 51, inventory 55.

**Kept from production (73 topics):**
- Stance (36): Mission & Discovery Strategy 19, Data/Noise & Standards of Discovery 11, Data/Analysis & Openness 6.
- Inventory (37): Detectors & Instruments 20, Environment & Extremes 4, The Experimental Life & Lab Culture 13.

**Folded in from independent — Open Questions under Test (8, `cat-tests`, exp0008–15) + Labs, Funding and Society (7, `cat-society`, exp0029–35), all stance.** The other 27 frozen experi topics were NOT retained (Evidence / Instruments / Data & Integrity / Careers duplicate production). **Dated-snapshot marker:** the 8 Open Questions topics each carry `"snapshotDate": "2026-12-02"` (field name my choice; the app ignores unknown fields). Owner question 6 asks whether this is the right marker and who refreshes them.

**Inventory layer built and folded in:** experi-inventory.json (built by me this session — see Inventory validation), 18 topics / 6 categories (`xexc51–56`, xex5001–5018) + 5 archetypes (`expericapades-inventory-1…5`, count 18 each). Categories: Visiting big science / Doing it yourself / Watching and listening / Reading / Citizen science / Places and events. Topics cover CERN/observatory/lab visits, cloud-chamber and detector building, physics videos/podcasts/streams, popular books/blogs/preprints, Galaxy Zoo / Gravity Spy / cosmic-ray apps, festivals/lectures/museums.

**Institutional archetypes:** none folded in — the synthesis Add for Experi does not ask for any (it asks only for the dated-snapshot marker). The 5 retrofit experi archetypes (exp-accelerator, exp-datasteward, exp-iaucps, exp-industry, exp-smtheorist) were NOT folded in, including exp-iaucps (institutional, IAU) since it is not synthesis-directed. Available at db5695f. Owner question 1 covers them.

**Removed/merged:** none. Near-duplicate candidates considered and kept (see above): `Authorship` vs `Authorship & Credit in Large Collaborations`.

**Renamed (15):** Measurement → "Do you measure one thing perfectly, or find new things roughly?"; Scale → "Does discovery come from giant colliders or tabletop lasers?"; Reproducibility → "Is experimental physics in a reproducibility crisis?"; Instruments → "Should you build your own instruments or integrate commercial hardware?"; Probing → "Do you smash the system or listen for rare signals?"; Signal-to-background → "Do you chase fainter signals, or quieter backgrounds?"; Calibration → "Do you calibrate at the detector or on a clean test beam?"; Error → "Do you collect massive datasets first, or engineer systematics down first?"; Deployment → "Does your experiment belong in a basement or the wild elements?"; Analysis → "Do you analyse through a model, or let the data speak?"; Authorship → "Do you prefer massive collaborations or small-lab independence?"; Collaboration → "Do you race the other labs, join them, or both?"; Credit → "Does the credit go to whoever is first, or the whole team?"; Workplace → "Do you work in the lab, or out in the field?"; Presence → "Do you work hands-on at the detector, or run it remotely?"

**Reorganised (11 subcategories):** Mission → "Discovery strategy" (7) / "Measurement & metrology" (5) / "Flagships, facilities & frontiers" (7); Detectors → "Design & craft" (8) / "Signals & processing" (4) / "Platforms, people & places" (8); Data/Noise → "Standards" (5) / "Anomalies & inference" (6); Life → "Roles & credit" (5) / "Lab craft" (5) / "Culture" (3). Environment (4), Data/Analysis (6) left flat.

**Samples:** production 11 (counts unchanged, 73 each) + frozen 13 (42 → 15) + inventory 5 (18). No samples removed.

**New IDs / remaps (1):** frozen `exp-collider` ("The Collider Experimentalist") collided with production `exp-collider` ("The Big Science Collider Physicist") — same ID, different archetypes. Remapped the frozen one to **`exp-collider-ind`**, emblem `images/emblems/exp-collider-ind.svg` (copied from the branch's `exp-collider.svg`), `stackKey` updated to match. Production `exp-collider` untouched. This was the only sample-ID collision in all four skins. (The retrofit's experi `exp-accelerator` also collides with production's, but it was not folded in.)

**Emblems copied (13):** exp-collider-ind (from branch exp-collider.svg), exp-dm, exp-early, exp-editor, exp-facility, exp-fusion, exp-galaxy, exp-gw, exp-ladder, exp-neutrino, exp-precision, exp-quantum, exp-statistician. **Emblem files still missing (16):** 11 production (all) + 5 inventory.

**Validation:** hard checks pass. Receptivity: 2,766 pairs, 0 violations. Over cap: 11 archetypes (all production). Unheld topics: 0.

**Same-name note:** frozen "The Tabletop Precision Physicist" (exp-precision) vs production "The Tabletop Precision Physicist" (exp-tabletop) — identical names, distinct IDs. Kept as-is; owner question 5.

---
## Owner questions (exact wording for the coordinator to put to Jason)

**Q1 — The 80+ cap of 3.** "Should the cap of 3 — no archetype centrally holding (80+) more than 3 topics — be applied to the merged skins? Right now 70 of 134 archetypes are over cap, including all 61 production archetypes (up to 53 topics for the Chem Polymer archetype). Applying it means lowering advocacy values across production as well as independent ratings; the retrofit's cap pass at db5695f covers only the independent side."

**Q2 — Quanta institutional archetypes.** "The synthesis calls for institutional archetypes for Quanta (journals, funders, collaboration spokespeople), but none exist yet — the retrofit's five quanta archetypes are programme/person types, not institutions. Should new institutional archetypes be authored, or is that Add item dropped?"

**Q3 — Non-directed retrofit archetypes.** "Should the 10 retrofit archetypes the syntheses don't direct be folded in — the 5 quanta ones (Machine-Learning Physicist, Philosopher of Cosmology, Philosopher of Physics, Survey Astronomer, SUSY Phenomenologist) and the 5 experi ones (Accelerator Physicist, Open-Data Steward, IAU Dark-Sky Officer, Industry Physicist, Standard-Model Theorist)? They exist owner-approved at db5695f with cap-compliant ratings."

**Q4 — Chem beginner path.** "The synthesis calls for a short 15–20 topic beginner path for Chem so non-chemists can enter. What form should it take — a named ordering of existing topics, a separate list, or something else? There is no schema field for it today."

**Q5 — Same-name archetype pairs.** "The merge leaves identical or near-identical archetype names on both sides: Theori has two 'The Finitist's (theo-finitist + thr-finitist), plus Formalist/Formalism, Platonist/Platonism, Structuralist/Structuralism, Constructivist pairs; Experi has two 'The Tabletop Precision Physicist's (exp-tabletop + exp-precision). Keep both of each pair, or retire one side's?"

**Q6 — Experi snapshot marker.** "I added `snapshotDate: 2026-12-02` to the 8 Open Questions topics so stale live-dispute topics can be retired. Is that the right marker and field name, and who refreshes them, how often?"

**Q7 — Missing emblem artwork.** "57 production archetype emblem files are absent from capades-skins main (only 4 of my four skins' production emblems exist there) and 21 inventory archetype emblems were never drawn. Where do the production emblems live — are they generated at deploy time, or in another repo — and should inventory emblems be commissioned?"

**Q8 — Theori independent scope.** "Theori's synthesis stance paragraph lists what-mathematics-is, foundations and proof as coming from the independent skin, but its Retain list gives only Machines / Profession / Learning from independent (21 more topics: thr0001–thr0021). I followed the Retain lists. Should those 21 topics be folded in too?"

## Timing table (America/Chicago; per-skin times approximate — analysis was interleaved with shared investigation; wall-clock anchors are exact)

| Skin / phase | Elapsed | Notes |
|---|---|---|
| Shared setup + retrofit investigation | ~3 min | 21:51–21:54 — counts, frozen-vs-branch diff, db5695f scope |
| Chem | ~2 min | Topic/layer/rename/split decisions; inventory generator pattern studied here |
| Theori | ~1 min | Topic/layer/rename/split decisions |
| Quanta | ~1 min | Topic/layer/rename/split decisions |
| Experi | ~2 min | Topic/layer/rename/split decisions + built + validated experi-inventory.json |
| Merge script + emblem copies | ~2 min | merge.py run 21:59; 52 emblems copied |
| Validation + receptivity-contract investigation | ~2 min | All hard checks pass 22:01; contract model corrected (per-topic openness) |
| Summary (this file) | ~2 min | Done 22:03 |
| **Total** | **~15 min** | **21:51 – 22:03 CST (wall clock; merge + validation done in ~10 min)** |

## Validation appendix (full output in `validation-output.txt`)

Run: `python3 validate.py` in merge-work (exit 0). Hard checks per skin — all pass:
- JSON parses; topic/pole/sample/category counts reconcile with `merge-report.json`.
- Every topic has `layer` ∈ {stance, inventory}; no duplicate topic IDs, sample IDs, or topic names.
- Every sample's `count` == len(ratings); every rating key resolves to a topic in the merged file; no cross-source ratings.
- Every sample has an `emblem` field. Emblem *files* missing on disk: chem 18, theori 23, quanta 21, experi 16 (78 total = 57 production + 21 inventory; see Emblems).
- No category has > 8 direct topics; subcategory coverage exact in every split category; no `slider`/`switchbox` widget remains.
- Receptivity contract: 14,665 (adv, rec) pairs checked with exact Fraction arithmetic — 0 violations (production: single-openness-per-archetype fit; frozen/institutional: per-(archetype,topic) openness from the run01 CSVs at da15f36 / db5695f).
- Intensity derivation verified everywhere; all ratings in [−100, 100]; give/receive topic xch0026 validated in its own shape.
- Inventory files: chem/quanta/theori 0 FAIL under `validate_inventory.py` (production-Quest reference); experi-inventory.json 0 FAIL, 0 WARN.
- Topics no archetype holds at 56+: exactly 1 in all four skins — chm0031 Hydrogen's Role (Chem).

## Files for the coordinator

- Merged JSONs: `chemcapades.json`, `theoricapades.json`, `quantacapades.json`, `expericapades.json` (worktree root; single-line compact JSON, `ensure_ascii=False`, no trailing newline — matching production byte style).
- 52 emblem SVGs under `images/emblems/` (new, untracked).
- This summary: `~/workspace/scratch/nole-run01-merge-work/group-a-summary.md`.
- Scripts + reports: `~/workspace/scratch/nole-run01-merge-work/{merge.py, validate.py, merge-report.json, validation-report.json, validation-output.txt, experi-inventory.json, experi-inventory-notes.md, inv_experi.py, backup-prod-orig/}`.
