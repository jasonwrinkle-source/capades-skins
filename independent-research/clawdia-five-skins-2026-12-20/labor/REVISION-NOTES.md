# Laborcapades — revision notes (2026-12-20)

Response to Chatterine-Research's independent academic review (verdict: revise;
Labor survives narrower). Proposal package only; nothing pushed. Provenance:
seeded, declared in artifact/proposal/research — not clean-room. Holder-voice
debt is named below, not padded; no statistic was invented; the only figures
anywhere are the review's own, in the quarantine list.

**Result:** 47 topics (was 48), 109 poles (was 110; 32 two-pole, 15 three-pole,
0 monopoles), 327 reasons, 8 archetypes + 4 samples, 564 profile-topic rows,
1,308 signed pairs. Validator: **PASS, 0 mismatches** (full matrix recomputed).
Topic IDs renumbered xla0001–xla0047; old→new mapping in §3 below.

## 1. Priority fixes (§7 of review)

1. **Re-source / label hypotheses / quarantine figures.**
   - Every reason now carries its evidence type **in the artifact**
     (`reasonList[].source` = `holder-voice-source` | `design-hypothesis`),
     checked against evidence.tsv by the validator. The Scribe/Setter
     instruction to label hypotheses is now implementable from reasonList alone.
   - **All 23 flagged figures quarantined:** every statistic slot in the
     artifact reads "No reliable statistic found." Disposition of each figure
     (proxy/context/rejected/removed-with-topic) is listed in
     labor-research.md §7, keyed to pre-revision IDs. BLS disability figure
     rejected as cited (review's recomputation 40.71%/77.94% noted); no
     replacement figure supplied.
   - Re-sourced inverted/thin poles: work-as-restitution (old xla0046) no
     longer rests on a coercion report — now an incarcerated author's own
     case for prison work (Prison Journalism Project), reasons rewritten to
     his terms (skills, debts, savings for release). Individual-negotiation
     inference removed with the reframed organizing topic (below).
     Availability (disconnect-against), noncompete-protection (US Chamber
     coalition comments) and human-appeal (Cornell ILR) poles moved from
     hypothesis to named holder-side sources. New topics sourced where a
     holder source was found (NY DOL wage-theft enforcement; Jan-Pro
     dependent-franchise amicus; Australian care-recipients' charter).
   - **Remaining debt:** 26 of 109 poles (78 of 327 reasons) are still design
     hypothesis, listed in labor-research.md §5. Each needs direct holder
     statements or explicit acceptance as a flagged hypothesis. Not padded.
2. **One openness per profile-topic.** Regenerated: a single openness per
   profile-topic (564 signed inputs, `openness.tsv`) multiplies every pole's
   advocacy to produce receptivity, exact-fraction round-half-even. Validator
   recomputes all 1,308 signed pairs and both intensities from the inputs —
   0 mismatches. (Previously 557/576 rows used unequal pole multipliers.)
3. **Consolidate named choices; expand unrepresented material relationships.**
   - Consolidated into Voca (removed): old xla0003 Meaning/calling,
     xla0005 Ambition, xla0007 Identity, xla0012 Where Work Happens,
     xla0016 Retirement Timing, xla0019 Pay Transparency.
   - Retained only where actor/decision changes: xla0006 effort → **Off-Duty
     Contact** (may an employer require off-hours availability?); xla0025
     bargaining → **Organizing and Retaliation** (recognition without firing);
     xla0010 schedule → **Who May Change the Schedule** (consent / notice /
     stability pay). Ownership keeps control + public ownership; automation
     keeps distribution of gains; AI keeps worker veto (review §6).
   - Also narrowed beyond the named list: Virtue of Work → **Duty to Work**
     (calling language removed); Useless Work → **Make-Work** (may pay/benefits
     be conditioned on pointless tasks); The Commute → **Travel Time and
     Cost** (who bears it; commute-as-boundary hypothesis dropped); Passion
     Labor → **Passion and Pay** (may love discount wages); Exit and Loyalty →
     **Exit Restrictions** (noncompetes).
   - **New material topics:** Unpaid Wages (withhold labor until paid / claim
     through process / state enforcement first); Tips and Service Charges;
     Algorithmic Discipline (human appeal vs platform discretion); Dependent
     Subcontractors (cannot set prices/clients); Care Recipient and Paid
     Carer (recipient directs / carer terms floor / agency mediates —
     household payer separated from worker setting terms). Migration gained a
     portable-status (no tied visas) pole. Housework outsource pole now names
     the externalized cost on the paid domestic worker (Oikos xoi0018 seam).
     Volunteering reframed: required unpaid work is not volunteering;
     voluntary gift labor preserved.
4. **Align scope, move conditions, prompts.**
   - `about` and both templates now state the narrowed material scope, the
     Voca exclusions, no-consent, **receptivity defined** (openness to
     hearing, not agreement/consent), **current instruction overrides
     rating**, unrated ≠ neutral, hypothesis labelling via reasonList, and
     "do not supply figures from memory" for quarantined statistic slots.
   - All 109 move conditions rewritten pole-specifically (validator checks
     uniqueness and absence of the old "A concrete case…" template, incl. the
     xla0001 sentence-break defect).

## 2. Other findings

- §4.1 taxonomy: six blocks no longer give career questions equal space;
  categories are Refusal and the Income Floor (4), Time and Body (7), Pay and
  Security (9), Power at Work (10), Care/Household/Informal (9), Futures and
  Boundaries (8). Shorter week at equal pay retained as institutional choice.
- §4.2 coverage: opposition sign-deep (archetype negative placements
  329/872, 37.7%). Poles with no negative advocacy in any profile fell
  13 → 10 (validator lists them); carried by reasons, not a profile — debt
  noted, not hidden. Street-vendor sample now explicitly one vendor, not a
  stand-in for all informal workers; Early Retiree sample replaced by Care
  Recipient to voice the new bargaining relationship.
- §4.3/§2 research: repeated single-reference shape per pole remains (one
  source bundle per pole) — depth debt, not cured by quota. Search log:
  30 entries incl. 7 revision searches, clustered by wing; **two
  distinguishable search paths mapped to each no-statistic pole remain debt**
  (stated in searches.json). Counterarguments/synonyms/unsuccessful searches
  not yet logged per pole.
- §4.7 coherence: calling no longer scored anywhere; emblems now 12 distinct
  files by content (validator hashes them).
- §3 numerical audit: all 23 slots quarantined (above); derived-quantity
  corrections recorded in research §7 rather than re-asserted in slots.

## 3. Old → new topic mapping (pre-revision ID → disposition)

Removed to Voca: xla0003, xla0005, xla0007, xla0012, xla0016, xla0019.
Transformed: xla0001→Duty to Work, xla0004→Make-Work, xla0006→Off-Duty
Contact, xla0010→Who May Change the Schedule, xla0013→Travel Time and Cost,
xla0025→Organizing and Retaliation, xla0047→Passion and Pay, xla0048→Exit
Restrictions. New: Unpaid Wages, Tips and Service Charges, Algorithmic
Discipline, Dependent Subcontractors, Care Recipient and Paid Carer.
All other topics retained under renumbered IDs (xla0001–xla0047 in
laborcapades.json order).

## 4. Remaining debt for reviewer / owner

1. 26 design-hypothesis poles need holder voice or explicit flagged-hypothesis
   acceptance (research §5 lists them).
2. Per-pole two-angle search logging for no-statistic markers; per-pole
   source depth beyond one bundle.
3. 10 poles with no negative profile advocacy.
4. No archetype for state-as-employer or migrant worker.
5. Statistic slots all empty by quarantine; any returning figure must be a
   disclosed proxy or verified pole-specific statistic.
6. Acceptance is Jason's; return to Chatterine-Research for verification.

## Targeted return vs verification #52 (2026-12-20)

xla0032 recut from Who Does the Housework (Oikos xoi0018 duplicate) to Funding Replacement Care: who funds replacement care and lost earnings — public-replacement-fund / employer-household-pays / family-absorbs-cost. xla0033 Paid Domestic Work preserved unchanged. Hypothesis debt now 27/109 poles (81/327 reasons), named in labor-research.md section 5; 9 poles no negative advocacy. Author return only; Chatterine-Research reverifies Dec 27.
