# Somacapades — Revision notes (2026-12-20)

Response to Chatterine-Research independent academic review (verdict: revise).
Provenance unchanged: seeded, declared; independent re-verification and Jason's
acceptance outstanding. Strictly non-sexual throughout; a rating is never
consent to touch, treatment or modification; current instruction overrides.

## Finding → fix / debt

### Priority 1 — Secondary mechanisms and S15 placeholders
- **Fixed (holder accounts):** 12 of 17 S15 design-hypothesis poles replaced
  with holder/participant sources found 2026-12-20 (searches Q18–Q29):
  adornment + modification-authorship (Hill et al. participant reasons, S21),
  clothing comfort/presentation (Knight et al., 86 autistic adults, S22),
  photographs both poles (holder account, S23), movement-as-joy (HAES
  joyful-movement principles, S24), avoid-stimulants (holder account, S25),
  protect-the-given-body (tattoo-regret participants, S26), receiving-care
  known/professional hands (older care recipients, S27), community care
  (user-led cooperative recipients, S19), remain-unaugmented (one-arm holder
  declining a prosthetic, S20). Ordinary-motion got a secondary NEAT
  overview (S28), labelled secondary, not holder voice.
- **Fixed (mechanism → holder):** xso0001 attend-inward no longer rests on
  the interoception overview for a first-person exhaustion claim; now Dahl's
  first-person pacing account (S17). Background-body remains secondary-
  mechanism and is labelled as such.
- **Fixed (marked in artifact):** every pole now carries
  `research.evidenceKind` + `sourceId` in somacapades.json, mirrored in
  evidence.tsv `kind` and searches.json `poleMapping`. Counts: holder-voice
  19, holder-organisation 9, patient-voices 6, participant-reported 7,
  secondary-overview 52, secondary-mechanism 3, design-hypothesis 5.
  Scribe/scene prompts must label hypothesis/secondary poles and never
  present them as holder testimony.
- **Debt (named):** 5 design-hypothesis poles remain (xso0031
  cultivate-strength/endurance/flexibility, xso0033 stimulants-as-tools,
  xso0034 food-as-fuel) and 55 secondary-overview/mechanism poles still need
  holder-voice deepening; a mechanism does not establish a preference.
  Reasons remain a uniform 3/pole (floor met, no ceiling claimed as met).

### Priority 2 — Unaugmented + community-care advocates; compatible pairs
- **Fixed:** community-care (xso0040) now advocated by Disability Pride
  Advocate +72 (self-directed cooperative), Aging Accepter +64, Rest
  Refuser +58. Remain-unaugmented (xso0046) advocated by Aging Accepter
  +74, Disability Pride Advocate +66 (restore-function +58 alongside —
  aids welcome, declining equally honoured), Body Neutral +62.
  Validator now asserts **every one of the 101 poles has ≥1 positive
  archetype advocate**.
- **Fixed (compatible pairs):** questions for xso0017 (social/medical),
  xso0018 (pride/cure) and xso0022 (pain acceptance/elimination) recut to
  independent endorsement; meter/about state poles are rated independently.
  Double-positive profiles: Disability Pride Advocate holds pride +78 and
  seek-cure +56 (holder account S18: pride and wanting a cure coexist),
  social +74 and medical +48; Somatic Listener accept +72 / eliminate +52;
  Medical Truster accept +44 / eliminate +76. Validator asserts a
  double-positive profile on each of the three topics.
- Receptivity rationale per archetype now written in research §4 (openness
  numbers no longer stand alone); exact openness recomputed independently
  (55/60/65/70/75/45/50/68, unique candidate each).

### Priority 3 — Recut provider choice / touch / aging boundaries
- **Provider choice:** xso0040 recut from "Caregiving Bodies" (family /
  professional / community division duplicating Oikos) to "Receiving
  Hands-On Care": whose hands feel right to *receive* washing/lifting/
  dressing from — Known Hands / Professional Hands / Many Hands
  (community/cooperative). Question explicitly excludes provider choice
  and duty (Oikos/Kin) and states a rating is never consent. Reasons
  rewritten recipient-centred; recipients and cooperative members sourced
  (S19, S27). Care-worker voice is still thinner than recipient voice —
  debt.
- **Touch:** xso0007 rates preference only; xso0008 rates asking protocol
  only; no-touch preference kept distinct from how to ask. Read-the-cues
  relabelled "within an established, revocable welcome"; familiarity is
  never permission, stated in question, prompts and proposal.
- **Aging:** xso0044 rates how aging is lived/shown, explicitly not the
  biology of aging (Bio) or finitude (Thana); xso0045 rates ambition for
  healthy years, finitude-meaning reason replaced with quality/equity.
  Restorative aids separated from optimisation pressure at xso0046.

### Priority 4 — Skip behaviour + silence on absent statistics
- **Fixed (flags + prompts):** risk flag meaning documented (proposal,
  research §5): `risk=true` = sensitive topic, skippable without comment,
  penalty or inference. Set on xso0007, xso0008, xso0011, xso0015,
  xso0036 (informed consent), xso0038 (refusing treatment), xso0040,
  xso0048. Scribe and scene-setter rules encode skip behaviour.
- **Debt (named):** live in-app skip behaviour cannot be verified from
  this package; needs an app-side check before acceptance.
- **Fixed (statistics silence):** scribe no longer asks for statistics.
  Both prompts: cite a figure only where a sourced statistic is supplied;
  where the field says no reliable statistic was found, say nothing about
  numbers — never invent, estimate or imply prevalence. All 101 pole
  statistics remain `No reliable statistic found.` (0 populated slots,
  unchanged; no decorative numbers added).
- **Search traceability:** searches.json now Q1–Q29 (12 revision searches
  dated 2026-12-20) with a per-pole `poleMapping` (101 entries: source,
  evidence kind, statistic status). **Debt (named):** negative statistic
  findings are cluster-level; distinct per-pole searches were not run for
  every pole and are not claimed.

## Arithmetic / validator
- `python3 build.py` → 49 topics, 101 poles, 303 reasons.
- `python3 validate.py` → mismatches: 0; negative placements 404/808
  (50.0%). Validator extended: per-pole advocate, double-positives, named
  advocates, risk flags, evidence-kind presence + exact hypothesis set,
  evidence.tsv join/kind agreement, searches pole-mapping coverage, prompt
  rules (silence on absent stats, hypothesis labelling, skip, never
  consent, familiarity ≠ permission, no medical advice, non-sexual).
- Independent recompute: receptivity = round-half-even(openness × advocacy
  / 100) holds for all 808 placements with a unique openness per archetype.

## Remaining debt summary
1. Holder-voice deepening: 5 hypothesis + 55 secondary poles.
2. Care-worker voice at xso0040 thinner than recipient voice.
3. Distinct per-pole negative statistic searches not run (cluster only).
4. Live in-app skip behaviour unverified.
5. Uniform 3 reasons/pole; repeated single-source bundles per pole remain
   (depth check still warranted at re-review).

## Targeted return vs verification #52 (2026-12-20)

xso0046 remain-unaugmented reason #3 (hassle / wearing a device to avoid stares) downgraded alone to design-hypothesis in reasonList and evidence.tsv (S15); reasons #1-#2 remain holder-voice via S20. No speaker for #3 located yet — named debt, not faked. Validator asserts the split. Author return only; Chatterine-Research reverifies Dec 27.
