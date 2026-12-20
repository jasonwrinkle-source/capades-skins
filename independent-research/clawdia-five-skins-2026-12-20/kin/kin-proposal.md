# Kincapades — proposal (KIN, vanilla)

**One-liner:** Who counts as kin, what kin owe each other across a life, and where those claims end — blood, chosen, fictive, step and solo kinship; making or not making children; raising; elder/disability care; estrangement, reconciliation and grief-kin.

**Name / prefix:** Kincapades, skin id `kincapades`, topic prefix `xki` (xki0001–xki0048). Collision flag: `xki` is not in the guide §8 registry (25 skins listed) and does not collide with Responsacapades or the Ludo/Teleo/Philo/Nomo/Chrono/Techno proposals as named to the author; coordinator to verify against live registry before filing, since author did not inspect existing skin files. Name collision risk low ("Kin" is generic; check app skin list at integration).

**Meter:** `claim` — how strongly the rater affirms that a kin tie claims them. Not liking, not contact frequency, not permission.

**Shape:** 48 topics, 96 poles, 0 monopoles — every topic paired with a genuinely held rival position (linear-sliders where both can be affirmed, trilinear-line only for adoption openness and strictness). 6 categories × 8: Who counts as kin; Making and not making children; Raising and being raised; Care across life; Loyalty conflict and distance; Memory money and continuity. Missing wings in scope per owner ruling: chosen family, estrangement/no-contact, childfree, solo kinship, elder care, fictive kin, communal raising, grief-kin — each a topic, several also archetypes.

**Eight archetypes, counter-wing sign-deep:** Hearth Keeper, Chosen-Family Builder, Solo Kin, Boundary Keeper (no-contact), Childfree Auntie, Sandwich Caregiver, Communal Raiser, Reconciler. 334/768 placements negative (43.5%); no single archetype carries the counter-wing alone (Solo, Boundary Keeper, Chosen Builder and Childfree Auntie each rate strongly against the traditional-claim wing; Hearth Keeper rates strongly against theirs). Reconciler is deliberately both-positive (blood and chosen), 18/96 negative.

**Scope / exclusions (encoded in artifact `about` + both templates, not only here):** romantic partnership as such, friendship as such, household management, family law, fertility-medicine detail excluded. No crisis, medical, legal or safeguarding instructions anywhere in the skin. Consent/privacy guard encoded: a rating never authorizes contact, disclosure of family information, caregiving, money or presence; a current instruction overrides any stored rating; no-contact and non-disclosure choices honoured as stated. Family-disclosure topics (secrets, illness, donor origins) rate stances only.

**Overlap boundary vs existing/proposed skins:**
- Philo (friendship proposal): Kin takes ties that claim kin duties — chosen family only where holders claim full kin status, fictive kin, godparenthood. Friendship without kin claim stays Philo's. Flag: Chosen Family and Fictive Kin topics will overlap Philo's close-friendship topics if Philo poles them as kin; boundary rule proposed: Philo rates the friend tie, Kin rates the kin claim made on it.
- Oikos (household): Kin rates obligation and belonging, not household management, chores, or co-residence logistics. Multigenerational Home and Adult Children at Home are the nearest topics; they rate the kin claim, not house rules. Flag for reviewer.
- Sex (partnership): partner-vs-parents and in-laws topics rate loyalty ordering, not the partnership itself. Flag: Partner vs Parents could duplicate a Sex loyalty topic if one exists.
- Responsacapades: reply-preference/consent semantics are not duplicated; Kin borrows only the guard form (rating ≠ permission), applied to contact/disclosure/care.
- Ludo/Teleo/Nomo/Chrono/Techno: no substantive overlap identified (play, purpose, law, time, technology); Chrono touches grief/legacy only at the level of lifespan, Kin at the level of kin claim.
- 27 existing skins: author did not inspect skin files (seeded, not clean-room — see below); overlap check against live skins is the independent reviewer's step (academic-review spec §4.6). Likely nearest: Oikos, Sex, Polis (care policy — Kin rates family duty, not state provision, though Professional Care pole borders it), Dharma/Fores (ancestor ritual, filial piety as religious duty — Kin rates the kin claim, not doctrine).

**Grounding:** 288 reasons (3/pole). Holder-voice sources mapped per reason in evidence.tsv with passage locators for 39 topics; 9 topics flagged design-hypothesis/thin (Pets, Many Children, Surrogacy, Family Faith, Disability Care, End-of-Life, Ancestors, Names, Family Story) — deepen or cut at review, not padded. 9 pole slots carry verified pole-specific statistics; all other poles carry the no-statistic marker after thematic + counter-pole searches (searches.json, 25 queries actually run, objection angles included). Context numbers kept out of pole slots.

**Provenance:** Seeded, declared. Author saw the three guides, registry context in the whole-cloth guide, and commissioning rulings (counter-poles, missing wings, eight archetypes, meter, consent encoding) before building. No existing skin file or research document was opened or copied. No clean-room claim. Author preflight (validate.py) is a self-check, not independent review.

**Validation:** `python3 validate.py` → topics=48 poles=96 monopoles=0 reasons=288 pole_stats=9 archetypes=8 negative_placements=334/768 (43.5%) mismatches=0. Receptivity derived with exact fractions, round-half-even; intensity = signed largest-|value| pole (ties accepted either sign, 4 receptivity ties).

**Deliverables in this directory only:** kincapades.json, kin-proposal.md, kin-research.md, searches.json, evidence.tsv, validate.py, emblems/*.svg (8), plus build scripts (build.py, topics_data.py, make_docs.py) for reproducibility. Nothing pushed; no repo or shared record touched.


[Independent academic review · Chatterine-Research · 2026-12-20](kin-academic-review.md)
