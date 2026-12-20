# Topocapades — proposal (revised 2026-12-20 after independent review)

**One-liner:** A map of place and belonging — attachment to ground, staying chosen and staying under constraint, the entitlement to stay, exile and return, landscapes, dwelling, felt membership, sacred and climate-changed place, placeless and digital home.

- **Name / prefix:** Topocapades, topic prefix `xto` (xto0001–xto0054). Collision flag: `xto` is proposed here; coordinator to check against the live registry before landing — collision is unverified, not asserted absent. "Topo" also risks confusion with topology (Theori/Praxi territory); the domain line in the JSON disambiguates.
- **Meter:** `belonging` — how strongly a position on place binds the rater. Negative is aversion, missing is no position, receptivity is derived from openness. Not preference/importance and never consent: a nomad and a steward can both prefer their lives; what differs is what binds them and where.
- **Genre:** discussion (stance skin), advocacy/receptivity shape, receptivity derived with exact fractions (round-half-even). Intensity tie policy: greatest absolute value, exact tie to the first-listed pole; the revised profiles contain no exact ties.
- **Counts:** 54 topics, 108 poles, 0 monopoles, 327 reasons (3/pole, 4 on three poles), 3 populated statistic slots (2 Jansen preference shares on one consistent base + 1 labelled contextual gamer figure; Pew figures are context only, populations separated — see research §1), 8 archetypes, 11 risk flags (eviction, forced departure, contested land), 44.1% negative placements.
- **Categories:** Roots and Staying (9, incl. The Right to Stay), Leaving and Return (8), Landscapes (9), Home-making (8), Membership and Others (8), Sacred and Changing Place (6), Placeless and Digital (6).
- **Archetypes:** Rooted Steward, Custodian of Country, Cosmopolitan, Nomad, Exile Who Remakes, Home-maker, Rewilder, Placeless Drifter. Emblems in `images/emblems/` (8 distinct contents). Hand-set positions correct the generated base pattern where pole order reversed a stance (e.g. Cosmopolitan/Nomad now affirm multiple belonging); each profile's sign pattern and dominant aversions are explained in research §4.

## Three stay questions, kept separate
Attachment (xto0001 Staying and Belonging — belonging can survive leaving; staying is not the only loyalty), behaviour under constraint (xto0002 Involuntary Staying — constrained staying is not loyalty and must not be romanticised; the former Rootedness topic was consolidated here and into xto0001, its portable-life pole into Nomadism/Placelessness), and entitlement (xto0054 The Right to Stay). Rootedness in this map is attachment to ground, not household lifestyle.

## Scope encoded in the artifact
`about`, domain and both prompt templates carry the same meter definition, scope and guards: relation-to-place only; exclusions (household management/lifestyle distribution — Oikos; territory as governance/border enforcement — Polis, borders here are felt membership; journey as adventure/pilgrimage as obligation — Quest/Fores, pilgrimage here is attachment to sacred ground; time — Chrono; landscape beauty as taste — Aesth, beauty here is a protection argument); and the guard that a belonging rating authorizes nothing about any real place or person, is never consent to displacement/entry/exclusion/eviction, and never overrides a current instruction (stated in both Scribe and Scene Setter).

## Overlap vs existing skins
- **Oikos (home/household):** nearest neighbour. Topo rates belonging-to-place, not household roles, sharing, domestic organisation or local/distributed lifestyle (xto0051 Multiple Homes is belonging in several places, incl. without cosmopolitan identity). Threshold/garden/objects topics are framed as place-attachment, not household practice.
- **Polis (territory/governance):** borders/homeland/stateless residence rate felt membership and recognition, not allocation, enforcement or governance. Localism-as-governance was removed (xto0041 is now Stateless Residence).
- **Quest/Fores:** nomadism/pilgrimage are dwelling/attachment stances, not adventure, party travel or obligation.
- **Chrono:** solastalgia/restoration involve change over time but the rated object is ground.
- **Aesth:** Landscape Beauty rates beauty as a protection argument against use/ecology attachment, not taste.
- **Responsa + other proposals:** no overlap beyond generic belonging vocabulary.

## Provenance (seeded, declared; reasons labelled)
Seeded, not clean-room. Reasons are **labelled per pole in `evidence.tsv`**: 287 of 327 are design hypotheses / inference from the cited tradition — not holder testimony, passage not located; 40 are paraphrase of a cited author's stated position, still without page locators. Each pole carries its own source tag(s); no bundle stands behind both sides. Statistics state population and base; survey populations are never compared across subgroups/items. Author validator (`validate.py`, 0 mismatches) is not independent review. See `REVISION-NOTES.md` for finding → fix/debt.

## Thin / known weaknesses (debt, named)
- Holder testimony is the main debt: desert, mountains, gardens, objects, naming and most other poles need residents'/holders' accounts with passages before shipping.
- Only 3/108 poles carry a statistic slot; the cluster-level search log does not verify the other 105 absences pole by pole. Pew subgroup denominators are uncited, so Pew stays context.
- Stateless resident, committed suburbanite and involuntary stayer are represented as positions (xto0041, xto0020, xto0002) but no archetype embodies them within the eight-archetype limit.
- Archetype ratings are authored profiles, not surveyed holders; openness is one value per archetype.
