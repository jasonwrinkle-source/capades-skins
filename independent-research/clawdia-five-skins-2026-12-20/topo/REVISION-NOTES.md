# Topocapades — revision notes (2026-12-20)

Response to Chatterine-Research's independent academic review (verdict: revise)
and the five-proposal REVIEW.md. Priority order as commissioned. Provenance:
seeded, declared; no invented statistics; debt named rather than papered over.
Author validator is not independent verification; Jason retains acceptance.

## Priority 1 — Document actual voices; separate survey populations

- **Finding:** all 324 reasons labelled "holder-voice paraphrase"; same citation
  bundle behind both poles of every topic; Rose1996 behind both custodianship
  and mortgaging title (xto0039); institutional-dividend reason not established
  by the staying survey.
  **Fix:** per-pole source tags (`build.py` SRC, emitted in `evidence.tsv`);
  no bundle stands behind both sides (validator-enforced). Grounding relabelled
  honestly: 287/327 reasons = "design hypothesis / inference from cited
  tradition — not holder testimony; passage not located (debt)"; 40/327 =
  "paraphrase of cited author's stated position; page locator not in package
  (debt)". Property-title pole now cites de Soto (2000) as its holder voice;
  Rose (1996) stands only behind custodianship. Institutional-dividend reason
  replaced. **Debt:** holder passages/locators for nearly every pole, incl.
  residents' accounts of desert, mountains, gardens, naming, objects.
- **Finding (numerical audit):** Pew stayer 74% / mover 44% different subgroups
  and items; Jansen bases inconsistent, motives conflated with shares;
  Coulson 55/740 a defined group, not general endorsement.
  **Fix:** Pew withheld from pole slots, moved to research §1 as context with
  populations/items separated, no cross-subgroup difference, 44% explicitly not
  leaving-for-growth; subgroup denominators searched for and not found, so not
  cited. Jansen restated on one consistent base (81/705 = 11.5% city centre,
  92/705 = 13.0% rural, 257/705 = 36.5% smaller municipality, same
  distribution; 654 no-preference-excluded base noted; motives separate from
  shares). Coulson slot labelled "Contextual only… 55 of 740 (7.4%)".
  UNHCR 123.2M remains context. Statistic slots: 5 → 3.
- **Finding:** 18 cluster search entries, no two paths per negative result;
  103 no-statistic markers = unverified coverage.
  **Fix/debt:** 6 revision searches logged with queries and outcomes (incl. the
  unsuccessful Pew-denominator search) in `searches.json`, whose note now states
  plainly that the log does not verify the 105 no-statistic markers pole by
  pole. That verification remains debt; no searches were fabricated.

## Priority 2 — Reconcile ties; explain or correct profile positions

- **Finding:** patterned ratings — Cosmopolitan multiple-belonging −68 /
  single +94, Nomad −79/+91, unexplained; Drifter alone with 47 negative
  intensities, six profiles with none; 14 signed tie discrepancies (Drifter
  xto0048–0054).
  **Fix:** hand-set overrides (`build.py` OVERRIDES, ~70 profile-topic rows)
  wherever pole order had reversed a stance: Cosmopolitan multiple +88/single
  −64 and world-belonging +95; Nomad multiple +86/single −68, nomadism +94;
  likewise refuge, diaspora, open threshold, digital home, stateless
  belonging, etc. Dominant-aversion rows added per profile. Negative
  intensities now: Steward 5, Custodian 6, Cosmopolitan 1, Nomad 2, Exile 0
  (ambivalence by design, now with named aversions), Home-maker 4, Rewilder
  11, Drifter 45 (counter-wing, explained). Each profile's sign pattern is
  explained in research §4 (NOTES). Tie policy declared — greatest absolute
  value, exact tie → first-listed pole — in proposal, research §4, build and
  validator; Drifter base/modifiers adjusted and overrides applied so exact
  ties are now **0** (validator counts them). Both underlying poles intact.
  **Debt:** profiles remain authored, not surveyed.

## Priority 3 — Consolidate redundant stay decisions; preserve involuntary staying; separate rootedness from Oikos

- **Finding:** Staying Put forced contrast (staying as failure to leave);
  Rootedness/Staying/Right-to-Stay conflated; xto0002 repeats Oikos xoi0005;
  xto0051 vs Oikos xoi0035; xto0034 vs Polis enforcement; xto0043 vs Fores
  obligation; xto0024 vs Aesth taste.
  **Fix:** three separate stay questions — attachment xto0001 "Staying and
  Belonging" (belonging can survive leaving; care-for-a-relative case in
  reasons/moves), behaviour under constraint xto0002 "Involuntary Staying"
  (constraint recognised vs staying read as commitment; Thalheimer et al. 2025
  / Carling), entitlement xto0054 The Right to Stay (moved to Roots and
  Staying). Former Rootedness consolidated into xto0001, portable-life into
  Nomadism/Placelessness; rootedness = attachment to ground, not household
  lifestyle. Borders reframed to felt membership; Localism (governance)
  replaced by xto0041 Stateless Residence; Pilgrimage reframed to attachment
  to sacred ground; Landscape Beauty to protection-vs-use/ecology; Multiple
  Homes explicitly not lifestyle distribution and incl. several homes without
  compulsory cosmopolitan identity; Threshold reframed as hospitality/belonging
  boundary. Category "Borders and Others" → "Membership and Others".
- **Missing constituencies:** stateless resident (xto0041, Belton), committed
  suburbanite (xto0020 fourth reason + Home-maker override +88), involuntary
  stayer (xto0002), displaced person who rejects return without rejecting home
  (xto0011 fourth reason, Ghosn & Chu 2021; Exile return +70/remaking +78).
  **Debt:** no archetype embodies the first three within the eight limit.

## Priority 4 — Align meter, guards and scope in both prompts

- **Finding:** Setter lacked the Scribe's current-instruction override; every
  move opened with the same lived-case formula; `about` excluded governance/
  aesthetic judgment that returned as scored questions; 0 risk flags; 8 emblem
  paths but 6 distinct contents.
  **Fix:** identical meter definition (belonging binds; negative = aversion;
  missing = no position; receptivity from openness; never preference/consent),
  scope exclusions with the bounded seams named, survey-population and
  design-hypothesis cautions, and the authorization/consent/current-instruction
  guard now in **both** Scribe and Scene Setter, matching `about` and the
  proposal. Setter scene case: leaving to care for a relative while keeping
  local commitments. Moves are topic-specific concrete cases (`build.py`
  CASES, 54 cases). Risk flags: 0 → 11 (involuntary staying, right to stay,
  exile, refuge, tenure, borders, homeland, gentrification, custodianship,
  stateless residence, climate-changed home). Emblems: 8 distinct contents
  (initials + colour per archetype; validator checks collisions).

## Validator recompute

`python3 build.py && python3 validate.py` → exit 0:
54 topics, 108 poles, 0 monopoles, 327 reasons, 3 statistic slots,
8 archetypes, 11 risk flags, 0 exact ties, negative placements 381/864
(44.1%), 0 mismatches. Validator independently checks: reason IDs/floor,
intensity under the first-listed tie policy, a single exact openness per
profile satisfying all 864 receptivity values (round-half-even), emblem
presence/distinctness, evidence-ledger join (327 rows) and no shared source
bundle across a topic's poles. It is the author's validator, not independent
verification.

## Remaining debt (for re-review)

1. Holder testimony with passages for most poles (287 design hypotheses).
2. Pew subgroup denominators; pole statistics for 105 poles; per-pole search
   paths verifying no-statistic markers.
3. Archetypes for stateless/suburbanite/involuntary-stayer constituencies, or
   a ruling that positions suffice; suburban-attachment full citation.
4. `xto` prefix collision check against the live registry.

## Targeted return vs verification #52 (2026-12-20)

xto0002 recut: question no longer assumes departure impossible while a reason assumes it possible. Poles are now remove-barriers (make leaving real) and support-staying (make staying livable), independently rateable; profiles split genuinely (Nomad/Drifter affirm barriers, Rooted/Custodian/Homemaker affirm support, Exile Returner affirms both; no profile forced to oppose both). All three pole-slot figures moved to context (topo-research.md section 1): Jansen xto0017/xto0018 preference shares (705 vs 654 bases separate, no stayer/mover comparison) and Coulson xto0049 55/740 gamers' attachment. stats=0, validator-enforced. Author return only; Chatterine-Research reverifies Dec 27.
