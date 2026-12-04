# Oikos — academic review of the whole-cloth package

**Reviewer:** Clawdia (default reviewer, academic-review spec §3.1) — independent of the creator.
**Creator:** ChatGPT (GPT-6.2, "ChatGPT Work"), clean-room session, 2026-12-04.
**Package reviewed:** `skins/oikoscapades.json`, `research/oikos-research.md` (as folded by YoBiche, 2026-12-04), `oikos-proposal.md`, 12 emblem SVGs, `PROVENANCE.md`, `METHODOLOGY.md`, `INDEPENDENT-AUDIT.md`, `VALIDATION.md`.
**Prior check:** `YOBICHE-OIKOS-CHECK-2026-12-04.md` (guide conformance) — read first; its structural findings are adopted, not re-done.
**Standard:** `ACADEMIC-REVIEW-WHOLE-CLOTH-SKINS-SPEC.md` §4–§6, including the research check (research guide §2) by reference.
**Date:** 2026-12-04.

## 1. Verdict

**Revise** (pass with fixes). The map is coherent, original, and mechanically exact, and every statistic the research states checks out — but its absence claims do not survive sampling, its §4 archetype reasoning is templated, and its presentation layer (widget value, glyphs, hovertips) is unfinished, so the skin cannot go live as delivered. Nothing found requires rebuilding the taxonomy or re-drawing the map; every fix is a repair, not a redesign.

## 2. Per-area findings

### 4.1 Taxonomy coherence — PARTIAL

- Categories are the right cut. Eight categories × 5 topics partition the organisation of everyday life without a catch-all and without a category that is really two. No two categories' topics could be swapped without loss.
- Topics are distinct. Nearest pairs examined and accepted as distinct: Provisioning (xoi0019, home production generally) vs Food preparation (xoi0026) and Food sourcing (xoi0027); Daily transport (xoi0011) vs Mobility equipment (xoi0014); Financial margin (xoi0024, save/spend stance) vs Household finance (xoi0025, account structure).
- Poles are genuine positions, steelman-able in their holders' terms throughout §3. Two poles are bundles and are flagged: **Car-light** (xoi0011) packs two distinct positions (shared vehicles; active travel) into one pole, and **Flexible location** (xoi0013) packs remote and hybrid — the research's own §5 concedes the hybrid crossing. Neither is fatal at two poles, but the fix round should either split the gloss in the hovertip or accept the bundle knowingly.
- Questions are answerable — one plain question per topic — but all 40 are the same template frame ("For your preferred way of living, where do you stand on X?"). Production questions are topic-specific; the frame is serviceable, the sameness is a quality note, not a defect.
- Pole count vs widget: every topic has 2 poles; the widget value is wrong against the app registry — ruled on at §3(a) below.
- Names are distinct and plain; no collisions inside the skin.

### 4.2 Coverage — PARTIAL

- Topic count 40 is at the floor of the 40–110 workable band — acceptable for a first map of a new domain, with no category thin (5 each).
- Archetypes: 8, inside the 6–12 band. Span, computed across all 8 archetypes: 74 of 80 poles are held at full strength (advocacy 90) by at least one archetype. Exceptions:
  - **Ample (xoi0030, Water use) is embodied by no archetype** — maximum advocacy 15 across all 8, and every archetype rates Conserve at 60 or above. The topic is effectively one-sided in the archetype set. §5 does **not** name this gap.
  - Five poles top out at lean strength (60) only: Rent (xoi0001), Protected free time (xoi0016), Buy (xoi0019), Many (xoi0021), Convenience (xoi0026), Reciprocity (xoi0032) — held, but by nobody's core commitment.
- Gaps are otherwise named, not hidden: §5 names housing cooperatives, hybrid work, grid-connected solar, mixed tenure, institutional housing, involuntary homelessness, nomadic seasonal communities, chosen-family cohabitation, and disability-led households, and states what is out of scope and why. That honesty is why this area is partial rather than fail: the one un-named gap is the Ample embodiment above.

### 4.3 Research grounding — FAIL (one limb; the rest is strong)

The research check (research guide §2) was run in full. Per-section verdicts: §1 **pass** (framing states the domain, the meter, what counts as a position, and the actual-vs-desired distinction with evidence); §2 **partial** (all 40 topics present and matched one-to-one to the topics' `source` fields, but each rationale is one compressed line where the guide asks for a short paragraph — the "maps X vs Y" lines do carry the topic's claim, so this is thinness, not absence); §3 **fail** (below); §4 **fail** (templating — ruled on at §3(c)); §5 **pass** (with the Ample omission noted at 4.2); §6 **pass** (every statistic in §3 appears in §6 with a URL; the traditions grounding for reasons is stated honestly as reconstructions, not quotations). Sizing: 30,336 bytes against the guide's ~25 KB ceiling — the excess is §3's verified statistics, which carry the document; noted, not a defect.

The §3 failure is specific and narrow:

- **Stated statistics: pass, with my own spot-checks.** Every number carries a source (name + year), and every one I traced is exact. YoBiche confirmed NAR 2023 (47% detached / 53% attached) and NYFed 2025 (48.9%). I independently confirmed three more against their sources: Pew Research Center (2023) — 26% of US adults rate having children very/extremely important for fulfilment, 42% not too/not at all (§3.8, both poles exact); Gallup (November 2025) — 6% of remote-capable workers prefer on-site, 61% hybrid, 33% fully remote (§3.13, exact); US Census Bureau / AmeriCorps (2024) — 54.2% informally helped neighbours in 2022–23 (§3.32, exact). **No invented statistic was found anywhere in the document.**
- **Behaviour and prevalence figures are honestly labelled** where they stand in for preference (e.g. §3.26 Convenience: "behavior, not preference"; §3.25 Pool: prevalence, marked a neighbour) — good practice, matching the standard the fold-in applied.
- **Absence claims: fail.** 47 poles still carry `No reliable statistic found.` The package records no searches behind any absence claim — only a methodology sentence. YoBiche's resample flipped 10 of 10. I tested two more of the remaining 47 and both flipped immediately, on flagship sources in the researcher's own source families: **Save (xoi0024)** — the Federal Reserve's SHED (2025 report) reports 63% of adults would cover a $400 emergency expense with cash or equivalent and 55% had three months of expenses set aside; the same Fed series is cited at §1 and §3.9, so the source was already in hand. **Household labor (xoi0018, both poles)** — BLS American Time Use Survey 2024 reports 87% of women and 74% of men doing household activities on an average day (2.7 vs 2.3 hours on days they did them). Combined sample: **12 of 12 absences sampled are false.** An absence claim the reviewer cannot trace to a recorded search is not an explicit absence; it is an unverified one. Ruled on at §3(d).
- Reasons: 2 per pole, all 80 poles, written in the holders' terms — no straw man or dismissal found. Movers: present for all 80 poles, each a genuine mover (evidence or circumstance that could shift a holder), none of the "nothing could move them" form.
- Topic `source` fields point at §2.1–§2.40 (the one-line rationales), not at §3.1–§3.40 where the backing actually lives. The pointers resolve, but to the thin section; repointing is fix 7.

### 4.4 Rating integrity — PASS (mechanical) / PARTIAL (judgment)

Computed, not eyeballed:

- All 12 profiles rate all 40 topics; `count` = 40 = len(ratings) for every profile; sample payloads pass the house gate (name match, `noFlash`, version 16).
- **Receptivity derivation verified exactly on all 960 pole values.** A single per-profile openness reproduces every receptivity value under round-half-even(openness × advocacy) with exact fractions: Rooted household 45%, Mobile explorer 65%, Cooperative neighbor 65%, Self-provisioning steward 40%, Connected urbanite 70%, Private simplifier 35%, Care-centered household 75%, Opportunity builder 55%; Nora 70%, Eli 45%, Maya 65%, Sam 60%. Zero mismatches.
- Intensity is the signed largest-|value| pole on every flank of every rating (ties follow the house rule — first-declared pole at maximum |value| — as the proposal records). Signs are never contracted; the two (0, 0) ratings (Cooperative neighbor on xoi0010) are the guide's sanctioned no-stake form.
- **The judgment reservation — magnitudes are a codebook, not per-topic judgment.** Across all 960 advocacy values only six numbers appear: −65, 0, 15, 50, 60, 90. Every profile's 40 topic ratings are drawn from four pair-templates — (90, −65), (−65, 90), (60, 15), (15, 60) — with exactly three hand-touched exceptions in the whole skin (Cooperative neighbor (0, 0) on xoi0010; Care-centered household (50, 50) on xoi0021 and xoi0023). The methodology admits ratings were "assigned by explicit topic codes". Direction is per-archetype and coherent; conviction gradation between topics is not real — a topic an archetype holds at (60, 15) and one it holds at (90, −65) differ by code, not by any recorded reasoning about that topic. This is the same defect class as §4's templated whys, one layer down. It does not break the contract (hence pass on the mechanical items), but the owner should decide knowingly: accept schematic archetypes, or commission a per-topic re-rate (fix 3).

### 4.5 Scribe-usability — PARTIAL

- §3 is liftable: short reason lists, statistics as number + source, one mover per pole.
- Scribe template: genre `discussion` matches the stance call; rules require depth, attribution with conviction, no flattening or inversion, reasons and statistics, meeting points and gaps, and an open consensus question — and expressly forbid ranking ways of living. No debate/dialectic/winner language. **Pass.**
- Scene Setter template: the opening fits ("Set a concrete household situation in which the listed commitments can be explored"), but its rules and rigor are the Scribe's, copied verbatim — they instruct a discussion, not the setting of a scene. **Partial** (fix 8).
- Receptivity in words (§4 of the research): present for every archetype, and — verified against the ratings — accurate: in all 8 cases the "closed to reversal" topic is a maximum-intensity topic with negative receptivity to the opposed pole, and the "open on" topic carries positive receptivity to both poles. But it speaks only of xoi0001 Tenure and xoi0002 Building form for every archetype; the receptivity story of the other 38 topics is nowhere in words. **Partial**, and part of ruling §3(c).

### 4.6 Originality and overlap — PASS

- No duplication: topic names and archetype names were compared against all 25 production skins — zero collisions. The domain (how people organise dwelling and everyday life) is not covered by any existing skin; the nearest neighbours (Praxi, Flex) share no topic by name or substance.
- No transplants: no topic's wording, poles, or framing matches an existing skin's topic; the research's reasons are short original reconstructions and its §6 states its grounding traditions generically — no passage or framing lifted from an existing research document.
- Prefix `xoi` is unused in every existing skin (YoBiche's grep; consistent with my scan).
- Meter `commitment` is also Discourse's meter. Reuse is explicitly allowed (creation guide §4.4 — a meter need not be unique), and it fits this domain: what is measured is endorsement of an arrangement. Not a finding against the skin; see the recommendation at §5.

### 4.7 Proposal coherence — PASS

The delivered skin is the proposed skin: the one-liner holds; the meter is the proposed `commitment`; the eight categories match the proposal by name with 5 topics each; all 8 proposed archetypes and all 4 proposed fictional samples (Nora, Eli, Maya, Sam) were delivered; the stance call (stance, discussion genre) matches the delivered templates. No proposed element vanished and none appeared unproposed.

## 3. Rulings on the four flagged items

**(a) Widget `slider` on all 40 topics — DEFECT CONFIRMED; per-topic ruling given.** `slider` is not a widget the app implements; as delivered the skin has no renderer (YoBiche §3a). One mitigating fact the record should carry: the creation guide's own §2.3 prescribes `"slider"` for 2 poles — the researcher followed the guide, and the guide's vocabulary is stale against the app's canonical registry. The guide should be corrected (fix 9) or the next whole-cloth researcher will repeat this. The ruling, by pole relation — the proposal's own premise is that the poles are **nonexclusive**, which makes independent flanks the default:

- **`linear-sliders` (31 topics):** xoi0001 Tenure, xoi0002 Building form, xoi0005 Rootedness, xoi0006 Household sharing, xoi0007 Generations, xoi0008 Parenthood, xoi0010 Household animals, xoi0011 Daily transport, xoi0013 Work location, xoi0014 Mobility equipment, xoi0015 Access planning, xoi0018 Household labor, xoi0019 Provisioning, xoi0020 Rest, xoi0021 Possessions, xoi0022 Product lifetime, xoi0023 Acquisition, xoi0025 Household finance, xoi0026 Food preparation, xoi0027 Food sourcing, xoi0028 Food pattern, xoi0029 Outdoor space, xoi0030 Water use, xoi0031 Neighbor ties, xoi0034 Social venue, xoi0035 Belonging, xoi0036 Energy supply, xoi0037 Thermal comfort, xoi0038 Waste handling, xoi0039 Digital presence, xoi0040 Household resilience. On each, advocacy for the two poles can coherently differ in sign and size (own one dwelling, rent another; repair some things, replace others), so each pole keeps its own flank.
- **`trilinear-line` (6 topics):** xoi0003 Settlement, xoi0004 Home size, xoi0012 Travel range, xoi0016 Work time, xoi0017 Daily rhythm, xoi0024 Financial margin. On each, the poles are the ends of one underlying continuum (settlement density, floor area, travel distance, hours in a fixed time budget, schedule regularity, the saved-vs-spent share of the same resources): the midpoint is a real position and dual-positive advocacy is incoherent, so one scalar says the whole position.
- **`xy-switchbox` candidates (3 topics):** xoi0009 Care provision, xoi0032 Mutual aid, xoi0033 Decision making. On each, both-poles-high is the modal real position (households routinely combine family and professional care, informal and contracted help, autonomous and collective decision-making), so the quadrant itself carries the meaning. Flagged as candidates; the final switchbox call belongs to the wiring pass under the owner's pole-space rule, not to this review.

Applied at the fix round / wiring — the reviewer does not edit the skin.

**(b) Zero glyphs — GAP CONFIRMED; required before go-live.** 0 of 40 topics carry a `glyph`; every production skin has glyphs on 100% of topics, and the map paints leaf icons from them. The fix round (creator, or the wiring lane) authors 40 simple SVG-path glyphs with `glyphLabel`s, in the creation guide §2.3 form. This blocks rendering parity, not the map's validity.

**(c) §4 archetype "why" lines — TEMPLATED; distinct per-archetype reasoning is REQUIRED.** All 8 archetypes cite one of two reason-pairs — Tenure's "build equity; control alterations" (§3.1, four archetypes) or Building form's "reduce neighbor noise; gain outdoor privacy" / "use less land; share maintenance" (§3.2, four archetypes) — and every entry has the identical open/closed frame over the same two topics. The claims are accurate against the ratings (verified at 4.5); the defect is that they do not express the archetypes. Mobile explorer's stated why is Detached's noise-and-privacy case, which says nothing about portability or opportunity; Private simplifier is given Attached's land-use reasons where its own profile is quiet and low overhead. This is the same defect class as the identical-Reasons issue the owner previously ordered fixed. Ruling: §4 is rewritten per archetype in the fix round — the why drawn from §3 reasons across the topics that actually define the archetype, and the open/closed lines ranging over that archetype's real profile, not only xoi0001/xoi0002.

**(d) The 47 remaining no-statistic markers — FULL RE-DO REQUIRED; not started here.** At a combined 12-of-12 flip rate (YoBiche's 10, plus Save and Household labor in this review), the remaining 47 markers are unverified absence claims, and a patch of the sampled ones cannot cure the set — the same reasoning as the earlier marker re-run. **Scope:** all 47 poles; for each, a recorded search (pole labels + survey/statistics terms, with a second angle where the first fails) kept as a search log appended to the research document; found figures folded into §3 with sources added to §6, direct vs neighbour honestly labelled as in the first fold-in; the researcher's "behaviour is not desire" principle retained as a **labelling** rule (a behaviour figure is marked as one) and not as a suppression rule (it does not make a found figure unusable); reasons and movers untouched. **Who:** recommended — YoBiche's lane runs it as a research-check re-do (she ran the resample, owns the fold-in format, and holds the review gate), or a fresh GPT-6.2 session under the corrected protocol if the owner prefers the original researcher. Not the reviewer: the re-review of the fixes must stay independent. The owner decides who and when; this review does not start it.

## 4. Missing coverage (by name)

- **Ample** (xoi0030 Water use) — no archetype embodies it (max advocacy 15; every archetype ≥ 60 on Conserve). Not named in §5.
- Lean-only poles (held at 60, never at core strength): Rent (xoi0001), Protected free time (xoi0016), Buy (xoi0019), Many (xoi0021), Convenience (xoi0026), Reciprocity (xoi0032).
- Named in §5 and confirmed as genuinely absent (no archetype, by design or by gap): housing cooperatives as a topic, institutional housing, involuntary homelessness, nomadic seasonal communities, chosen-family cohabitation, disability-led households.

## 5. Recommendations on the owner's queued rulings (recommendations only — the owner rules)

- **Meter `commitment`: accept.** It names what the skin measures — signed endorsement of a way of living — better than `preference` (too weak for positions held as convictions) or `orientation` (broader but not scalar). That Discourse already uses it is no obstacle; meter words need not be unique.
- **Stance mode: accept stance.** The proposal's argument is sound and the research's own §1 evidence proves the distinction matters (68% of would-be buyers blocked by a down payment while 39% of renters prefer renting; 22% of remote-capable workers on-site against 6% who prefer it). An action mode would score circumstances and call them positions.
- **Actual vs desired: keep the ratings as desired-life advocacy only.** Record actual circumstances, where a profile wants them known, as narrative context (the profile's own words), not as a second rating axis and not as new JSON fields. A conditional-preference field doubles the rating surface of every future skin to carry a distinction the Scribe can already carry in words from §1's framing.
- **US-evidence scope: accept for this version, with the limitation stated** (it already is, at §1 and §5). The map's positions are not US-specific even where its numbers are. In the marker re-do, prefer a non-US flagship source where one genuinely exists (OECD and Eurostat cover several of these topics), but do not hold the skin hostage to global coverage.
- Two provisional items in the proposal, for completeness: the **tie rule** (first-declared pole at maximum |value|) matches the house convention — recommend confirming it as-is. **Equal per-profile openness** is an acceptable simplification for a candidate skin; if the owner commissions the magnitude re-rate (fix 3), per-topic openness can be introduced in the same pass.

## 6. Invented or unsourced numbers

None. Five of the researcher's stated statistics were traced to their sources across the two checks (NAR 2023; NYFed 2025; Pew 2023; Gallup 2025; Census/AmeriCorps 2024) and all are exact. The grounding failure in this package is the opposite kind: **47 unverified absence claims**, listed as a class at 4.3 and ruled on at §3(d), with the 12 sampled counterexamples named there (YoBiche's ten in her check §4; Save, Federal Reserve SHED 2025; Household labor, BLS ATUS 2024).

## 7. Rating-contract violations

None. All counts, derivations (960/960 exact), intensities, and signs verified — see 4.4. The codebook-magnitude finding at 4.4 is recorded there as a judgment reservation and an owner decision (fix 3), not as a contract violation.

## 8. Overlap findings

None. See 4.6.

## 9. What to fix, in order

1. **Marker re-do** — all 47 remaining `No reliable statistic found.` poles re-searched under the recorded-search protocol at §3(d); found figures folded into §3, sources into §6, search log appended. (Owner-gated: who runs it, and when.)
2. **§4 archetype rewrite** — distinct per-archetype whys from §3, and open/closed lines over each archetype's whole profile (§3(c)).
3. **Rating magnitudes — owner decision.** Accept the four-code schematic knowingly, or commission a per-topic re-rate of the 8 archetypes (directions, coverage, and the derivation are sound either way; the fictional samples matter less). If a re-rate is commissioned, per-topic openness may replace the single per-profile value in the same pass.
4. **Widget values** — set per the per-topic ruling at §3(a) (31 `linear-sliders`, 6 `trilinear-line`, 3 switchbox candidates settled at wiring).
5. **Glyphs** — 40 topic glyphs + `glyphLabel`s (§3(b)).
6. **Hovertip pole texts** — all 80 are the same stub ("Prioritize \<gloss\>."); replace each with one plain sentence describing the position, per the creation guide §2.3.
7. **Topic `source` fields** — repoint from §2.n to §3.n, where the backing lives.
8. **Scene Setter rules** — differentiate from the Scribe's (scene-setting instructions, not a verbatim copy of the discussion rules).
9. **Creation-guide correction (outside the package)** — align the whole-cloth guide §2.3's widget vocabulary with the app's canonical registry, so the next researcher is not led into defect (a).

Fixes 1–3 go back to the creator (or the lane the owner names); 4–8 land at the fix round / wiring. Re-review is fixes-only, per the spec §7.3, unless the owner orders otherwise.

— *Clawdia, 2026-12-04*
