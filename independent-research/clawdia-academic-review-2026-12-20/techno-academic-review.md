# Technocapades — Independent Academic Review

**Reviewer:** Clawdia Belle Purrington (independent of the author; default reviewer per spec §11.2)
**Date:** 2026-12-20
**Package reviewed:** `six01/techno/` — proposal, `technocapades.json` (40 topics, 47 poles, 102 reasons, 6 archetypes), research (§§1–6), `evidence.tsv`, `searches.json`, `rating-inputs.json`, author preflight; plus `six01/{README,PROVENANCE,METHODOLOGY,VALIDATION,INDEPENDENT-AUDIT}.md` treated as unverified author claims. Revision: capades-skins draft PR #45, branch `chatterine-research/ludo-grounding-20261220`, head `8d88b86f`. Overlap checked against live `techcapades.json`, `simulcapades.json`, `oikoscapades.json` fetched read-only from capades-skins.
**Package note:** the six emblem SVGs referenced in the JSON/research (`images/emblems/techno-*.svg`) were not present in the package as delivered to this review, so emblems are unreviewed. Provenance is honestly declared **seeded, not clean-room** (author saw the registry and Techcapades' opening description before research) — that departs from spec §2's clean-room declaration and is recorded under §4.7, though for this skin it arguably helped rather than hurt.

## 1. Verdict

**REVISE — revise into a tools-and-independence module inside Techcapades (owner call), not a standalone skin under this name.** The content is largely real and fills a genuine gap in Tech (accessibility, household control, repair at purchasing-criterion grain), but "Technocapades" next to "Techcapades" is a near-homophone covering substantially the same digital-life domain at finer grain, roughly a third of its topics would double-score judgments Tech/Oikos already ask, and its 90%-monopole geometry gives the Scribe six archetypes who agree positively on 46 of 47 poles — a map with almost no opposition to discuss. The author herself flags exactly this ("Prefer a tools and independence module or a distinct display name before a standalone launch"; proposal: "Provisional name only. Existing Techcapades has first claim on digital life"). A renamed standalone is the legitimate alternative if the owner wants the everyday-tools domain to stand on its own, but it needs the same geometry rework either way; the module route is recommended because the boundary a user would need to predict — Tech = digital life, Techno = ordinary tools — does not hold in the delivered topics (phones, notifications, smart home, automation, archives are digital life by any user's reckoning).

## 2. Per-area findings (§4.1–§4.7)

### §4.1 Taxonomy coherence — **FAIL**

- **Geometry is the load-bearing failure.** 36/40 topics (90%) are monopole sliders; 3 are triangles; 1 is linear-sliders. For comparison, live Techcapades has **zero** monopoles in 40 topics, Oikos zero in 40, Simul 4 in 82. A monopole is defensible where a practice is independently endorsable (Repair together, Opening the case, Borrowing equipment). Here it is the default, and it systematically deletes the counter-position: A second life has no "replace for efficiency/safety" pole (that argument is demoted to the *move* sentence), Discreet assistance has no visible-aid-as-pride/identity pole, Sharing a design has no livelihood/IP pole, A familiar tool has no novelty pole, Manual practice has no trust-the-specialist pole, Device-free places has no connected-inclusion pole (the Access Advocate's lone negative rating hints it exists). Every question is "How strongly do you favor [a good thing]?" — valence-loaded, with a negative rating meaning aversion to good design rather than allegiance to a steelmanned alternative. The counter-arguments exist in the package, but only as move-sentences, where they cannot be rated, reasoned for, or voiced by an archetype.
- **All three triangles are mis-geometried.** Finding the way (turn-by-turn / overview / landmark), Access without a phone (cash / paper ticket / human service), and Reasons to keep an object (marks of use / inherited / familiar companion) are co-endorsable, often sequential strategies — the archetypes themselves rate all three poles high simultaneously (Keeper of Skills: 90/90/90 on Reasons to keep an object). A triangle widget asserts a trade-off the content does not have. Protection from errors (Undo / Preventing mistakes, linear-sliders) is the correct model and proves the author knows the distinction; the triangles should follow it.
- **Categories:** Repair and making (9) + Choosing a tool (9) are 45% of the skin; Alternatives and attention (4) is thin and overlaps Household control and Notification defaults. Living with objects is a catch-all: attachment (Reasons to keep an object), three Nielsen-heuristic UX topics (Protection from errors, Visible choices, Shortcuts), and Family archives do not form one cut. Choosing a tool mixes assistive-technology selection (A say in selection, Trying it at home, Discreet assistance, Independent use) with general adoption/export/control-remapping. Handing over a task mixes automation with memory offloading (A reminder outside my head, Trying to recall, A record I can search).
- **Near-duplicates within the skin:** Taking over ("cancel a process without waiting," heuristic 3) vs Undo #3 ("leave a process without finishing every step," same source, same heuristic) double-counts one reason across two topics. Alert priorities vs Notification defaults, and Taking my work with me vs Family archives, are distinguishable but close.
- Names and questions are plain and answerable; topic rationales (§2) each say what the topic adds. That part passes.

### §4.2 Coverage — **PARTIAL**

40 topics is in the workable band, and the assistive-technology cluster is a real contribution — Techcapades has no accessibility coverage at all. But: (a) **no counter-wing archetype** — nobody embodies sealed convenience, novelty-seeking, full delegation, or replace-don't-repair; the Delegator is closest yet rates A second life 80, Access to parts 80, Physical controls 70. Six archetypes is the floor of the 6–12 band and they cluster on the pro-repair/pro-control side. (b) **Missing domain matter:** cost/affordability (who pays for repair, parts pricing), safety/security trade-off of open vs sealed (Tech's counter-pole, absent here), software support life and end-of-support, interoperability/standards beyond export, warranty, secondhand acquisition, disposal/recycling, renters who cannot modify their home, children and elders as household members, caregiver/proxy control (author-flagged), assigned workplace technology and low-connectivity households (named in §5 — credit for naming). (c) **"Ordinary tools" is mostly electronics:** despite the domain line, there is almost nothing non-digital (no hand tools, kitchen, sewing, bicycle as such); either the domain statement or the topic set should move. §5's gap list is honest but incomplete — it does not name the missing counter-wing, which is the largest gap.

### §4.3 Research grounding — **PARTIAL**

No invented statistic (see §4 below) and the one context statistic verifies. Reasons are clean first-person holder voice with no straw men — but that is partly because there are almost no counter-poles to strawman; steelmanning is untested where it matters. Weaknesses:

- **Floor-hugging reasons.** 40/47 poles have exactly 2 reasons (the floor), 6 have 3, 1 has 4. With the ceiling removed and 3–5 typical, this reads as stopping at the minimum, and the author concedes saturation is not established. Several of the 3-reason poles are Nielsen-heuristic splits where the third reason near-duplicates another topic (Undo, above) rather than adding a distinct motive.
- **Single-source poles:** 34/47 poles rest on one source key. Source quality is mixed: solid studies (repair cafés 00, assistive abandonment 20, cognitive offloading 50/51) sit beside a vendor blog (Fairphone e0), an advocacy page (Planet Ark e1), a personal blog (Kasper 85), a cartographer blog (Rand McNally 46), a magazine gadget column (Tom's Guide 65), and two undated pages (Manuals+ e5, Library of Congress e6). Five keys are extract/abstract-only by the author's own list (05, 20, 51, 70, s2).
- **Designer prescriptions dressed as holder motives.** Visible choices, Shortcuts, Protection from errors, and part of Taking over derive from Nielsen's heuristics (111/116) — rules for designers, converted into first-person user preferences. Plausible, but not evidence that holders hold them, and Shortcuts #3 ("keep simple controls available when a beginner takes over") slightly inverts the source, which says shortcuts are *hidden from* novice users.
- **Analogy transfers** (author-flagged, confirmed): Alert priorities rests entirely on clinical alert fatigue (AHRQ e4 — ICU monitors, CPOE warnings, patient-safety stakes) transferred to domestic devices, where frequency, stakes, and who bears the cost differ by orders of magnitude; the mechanism (desensitization, tiering by severity) is real, the domestic holder evidence is absent. Manual practice leans on flight-crew manual flying (35) and automation-error literature from aviation/process control/healthcare (s3); Delegating repetition, Taking over, Knowing the mode likewise. These ask household questions with cockpit evidence.
- **Searches:** nominally strong — 12 discovery pairs, 4 angles for every one of 47 poles (188 queries, all unique). But angles 2–4 embed the already-authored reason text verbatim ("…A repair can cost less than a replacement reasons why evidence"), i.e. they search for confirmation of a written reason rather than for the position space, and there are no counter-position searches because there are no counter-poles. Hit counts (uniformly 3–5) carry no weight, as the author says.
- **Spot-checks (8 reasons traced to source):**
  1. *Repair together* (4 reasons, 00) — **strong.** The abstract's drivers (skills/materials, demonstrating repair, movement participation) map one-to-one; meeting people correctly excluded. Best-grounded pole in the skin.
  2. *A say in selection* (20) — **strong.** Abstract: lack of consideration of user opinion, poor performance, changed needs predict abandonment; reasons track it. Caveat: 1993, abstract-only.
  3. *A second life #2* "A repair can cost less than a replacement" (05) — **weak/inverted.** The Cambridge page's cost point is the opposite framing: people are told repair "will cost more to repair than to buy another." The reason may be true for some holders but this source does not say it. #1 (waste stream) is supported by 00's environmental concerns.
  4. *Access to parts* (05) — **supported** (local garage barred from tractor repair; dead iPod battery retiring the device), though from an advocacy explainer, extract-only.
  5. *Alert priorities* (e4) — **transfer, see above.** Tiering/desensitization supported in clinic; domestic application asserted, not evidenced.
  6. *Finding the way* (41/46) — **partial.** The GPS study (249 participants) shows turn-by-turn use correlates with poorer sense of direction and spatial anxiety, and GPS is used most for time/traffic — neither the stated turn-by-turn reasons ("get moving without memorizing," "wrong turn easier to recover") nor the omitted time/traffic motive is in the abstract; landmark reasons infer a motive from a correlation. Overview-first rests on a blog.
  7. *A simpler phone* (85) — **weak.** Single personal blog whose author explicitly did *not* buy a simpler phone — he kept maps, banking, browser on a smartphone and removed apps. "Stay reachable without carrying every app" is close to the opposite of what the source describes doing.
  8. *Upgrading one part* (e0) — **supported but vendor-sourced**; Fairphone's own page argues modularity's limits as much as its benefits, which the reasons do not reflect.
  9. (Also checked: Trying to recall / A record I can search against the cognitive-offloading review 51 — external-storage benefit supported; "practice retrieving it" as a holder motive is an interpretation of a cost finding, abstract-only.)
- Move sentences: present for every pole, honest, phrased as genuine questions — pass, with the §4.1 caveat that they are carrying counter-arguments that deserve poles.

### §4.4 Rating integrity — **PARTIAL** (arithmetic pass, coherence partial)

Mechanical check recomputed independently: all 6 profiles rate all 40 topics, `count` = 40 = len(ratings) everywhere, all 282 signed placements' receptivity values match round-half-even(openness × advocacy) in exact fractions, and every intensity is the signed largest-|value| pole. **Zero arithmetic violations.** Coherence is the problem, and it is structural: each archetype has **exactly one negative rating** out of 47 poles (46 positive), profile means run 63.8–74.1, and pairwise sign disagreements are 0–2 out of 47 (Repairer vs Keeper of Skills: zero). This is the monopole geometry expressing itself in the cast — softened toward agreeableness not by fudging numbers but by a topic set with almost nothing to disagree about. Openness is a mechanical ±6 formula around a per-profile base, uncalibrated (author-declared); receptivity therefore carries no independent information about the archetypes.

**Delegator vs Keeper of Skills — genuine opposition, narrowly.** On the signature axis it is real and large: Delegating repetition 100 vs −38, Manual practice 40 vs 100, Trying to recall −34 vs 94, Finding the way (turn-by-turn 80/30, landmark 60/97), Home routines 94 vs 60. But both still endorse reminders (97/80), searchable records (90/80), taking over (80/90), physical controls (70/90), parts access (80/70). It is an opposition of emphasis inside a shared good-design consensus, not two worldviews — which is precisely what a Scribe session between them would discover within minutes.

### §4.5 Scribe-usability — **PARTIAL**

Genre `discussion` is right; Scribe rules ask for attribution with strength, reasons/trade-offs, shared ground and gaps, ending on an open question — indaba, not debate, and signs/silence-vs-zero are explicitly preserved. Research §3 is liftable (short reason lists, statistic with scope). Against: the Scene Setter is the Scribe template with "Write" changed to "Plan" — same opening case, same five rules verbatim; §4 profiles state commitments and reservations but not, per archetype, what it is receptive to and closed to *with whys*; and per §4.4 the cast gives the Scribe consensus to illustrate rather than positions to reconcile. No live encounter has been run (author-declared).

### §4.6 Originality and overlap — **FAIL** (as a standalone)

No topic is a verbatim transplant, and the narrowing is often intelligent (Tech asks policy; Techno asks purchasing criteria/defaults/shared rooms). But narrowed duplicates still double-score the same judgment if both skins are loaded, and the name/domain collision is disqualifying for standalone launch: Techcapades ("Technology & Digital Life — AI, Privacy & Living with the Machines," meter *stance*) vs Technocapades (meter *preference*), prefixes xte vs xtn. Topic-by-topic against Tech (xte), Oikos (xoi), Simul (xsi) — **D** = direct/double-score, **S** = strong adjacency, **A** = adjacent, **N** = substantially new:

| Topic | Nearest existing | |
|---|---|---|
| xtn0001 A second life | xte0027 Right to Repair & Hackability; **xoi0022 Product lifetime (Repair/Replace)** | **D** |
| xtn0002 Repair together | xte0027 (community form new) | A |
| xtn0003 Access to parts | xte0027 ("spare parts" in its question) | **D** |
| xtn0004 Opening the case | xte0027 hackability | S |
| xtn0005 Personal modifications | xte0027 hackability; xte0026 open architecture | A |
| xtn0006 Sharing a design | xte0026 Free & Open Source; xte0003 open weights; xsi0025 code openness | S |
| xtn0007 Upgrading one part | xte0027 parts; xoi0022 lifetime | S |
| xtn0008 Borrowing equipment | **xoi0014 Personal equipment (own vs shared/borrow)** | **D** |
| xtn0009 A manual that stays available | xte0027 serviceability component | A |
| xtn0010 A familiar tool | xoi0022; xte0020 Pace | A |
| xtn0011 An obvious benefit | — | N |
| xtn0012 Learning with help | — | N |
| xtn0013 A say in selection | — (Tech has no accessibility) | N |
| xtn0014 Trying it at home | — | N |
| xtn0015 Discreet assistance | xte0004 Data tradeoff (privacy) | A |
| xtn0016 Independent use | xoi0009 Care provision | A |
| xtn0017 Taking my work with me | xte0007 Computing Sovereignty; xte0026 protocols; xte0017 legacy | S |
| xtn0018 Changing the controls | — | N |
| xtn0019 Delegating repetition | xte0018 Automation; xte0002 AI autonomy | S |
| xtn0020 Manual practice | xte0001 Labor & Cognitive Atrophy pole; xte0018 | S |
| xtn0021 Taking over | xte0002 Supervised agent | S |
| xtn0022 Knowing the mode | xte0002; xsi0024 Black box | A |
| xtn0023 Finding the way | — | N |
| xtn0024 A reminder outside my head | — | N |
| xtn0025 Trying to recall | xte0001 atrophy pole | A |
| xtn0026 A record I can search | xte0017 Digital legacy; xte0007 | A |
| xtn0027 Home routines | xoi0017 Daily rhythm; xoi0037 thermal | A |
| xtn0028 Physical controls | — | N |
| xtn0029 Household permissions | xte0004/0005 privacy-trust (household form new) | A |
| xtn0030 Visible consumption | xoi0036 Energy supply; xte0034 compute energy | A |
| xtn0031 Alert priorities | xte0009 Notifications | S |
| xtn0032 Access without a phone | xte0010 Detox (inverse); xoi0039 Digital presence | S |
| xtn0033 A simpler phone | xte0008 Screen time; xte0010 Detox; Tech minimalist archetype | S |
| xtn0034 Notification defaults | xte0009 Notifications (defaults vs interruptibility) | **D** |
| xtn0035 Device-free places | xte0010 Detox; xte0008; xoi0039 | S |
| xtn0036 Reasons to keep an object | xoi0021 Possessions; xoi0022 (attachment angle new; AI companionship correctly excluded, cf. xte0014) | A |
| xtn0037 Protection from errors | xsi0022/0024 trust & error (UX form new) | A |
| xtn0038 Visible choices | — | N |
| xtn0039 Shortcuts | — | N |
| xtn0040 Family archives | xte0017 Digital legacy (copies now vs after death) | S |

Tally: 4 direct double-scores, ~13 strong adjacencies, ~13 adjacencies, ~10 substantially new — and the new ones cluster exactly where Tech is silent (accessibility xtn0013/0014/0018, household control xtn0028, navigation/memory xtn0023/0024, UX xtn0038/0039). That distribution is the module argument in one line: the value is real, the container duplicates. Simul overlap is negligible (code openness, black-box trust only) — Simul is computational physics, not an AI-companionship map, and nothing here trespasses on it. Archetypes: Repairer/Maker/Access Advocate/Household Steward/Keeper are original; the Delegator partially echoes Tech's automation-liberation stance but is not a rename of an existing archetype. Meter *preference* fits the questions but is generic; the name does not fit next to Techcapades.

### §4.7 Proposal coherence — **PARTIAL**

Delivered skin matches the proposal: same one-liner, meter, six categories with same topic counts (9/9/8/5/4/5), same six profiles, stance/discussion call honored in both templates. Two qualifications: the proposal itself declares the name provisional and the module alternative live, so "matching the proposal" includes matching its own unresolved container question; and provenance is seeded rather than clean-room (declared honestly), with emblems absent from the delivered package.

## 3. Missing coverage

Counter-positions/counter-wing archetype (sealed convenience, novelty, full delegation, replace-don't-repair); cost and parts pricing; safety/security of openness; software support life; interoperability standards; warranty; secondhand; disposal/recycling; renters; children/elders in the household; caregiver/proxy control; assigned workplace tech; low-connectivity households; repair workers as holders; non-digital ordinary tools; disability pride/visible-aid position. (Several are named in research §5; the counter-wing and cost are not.)

## 4. Invented or unsourced numbers

**None invented.** The sole statistic — context-only, on A second life: "In a 2014 Eurobarometer, 77% of EU consumers preferred repair to buying new goods (European Parliament, 2017). This covered goods generally." — **verified** against the European Parliament's 2017 press release (20170629IPR78633): "According to a 2014 Eurobarometer survey, 77% of EU consumers would rather repair their goods than buy new ones." Scope caveat in the skin is correct; recommend adding the source's own qualifier that consumers are then discouraged by repair cost/service level, since preference-vs-behavior is this topic's whole tension. All other poles state "No reliable statistic found." Profile scores and the ±6 openness rule are declared design choices, not statistics, and must not be quoted as findings.

## 5. Rating-contract violations

None mechanical (see §4.4: 282/282 receptivity and intensity values recompute clean; counts exact). Coherence findings, by profile: every archetype has exactly one negative pole; Delegator rates Manual practice +40 and Keeper rates A reminder outside my head +80 / Home routines +60, blunting the one genuine opposition; Household Steward's signature reservation (Household permissions −12) sits oddly against "anyone here able to use the essentials without me" and deserves an author check, as does Repairer vs Keeper having zero sign disagreements.

## 6. Overlap findings

See the §4.6 table. Direct double-scores to resolve before any integration: xtn0001 vs xoi0022 (+xte0027), xtn0003 vs xte0027, xtn0008 vs xoi0014, xtn0034 vs xte0009. Strong adjacencies needing a merge-or-differentiate decision: xtn0006, 0007, 0017, 0019, 0020, 0021, 0031, 0032, 0033, 0035, 0040. Note the integration consequence: folding 40 topics into Tech's 40 doubles Tech and imports a monopole widget Tech nowhere uses — a module therefore means *selecting and rebuilding* (plausibly ~18–24 topics as two or three new Tech categories: repair & making; access & household control; delegation & skill), folding the duplicates' reasons into the existing Tech/Oikos topics, not appending the file.

## 7. What to fix, in order

1. **Container (owner call, §8):** module inside Tech (recommended) or renamed standalone. Do not launch standalone as "Technocapades."
2. **Geometry:** give the trade-off topics real counter-poles with holder-voice reasons (second life/replace, discreet/visible, sharing/livelihood, familiar/novel, manual practice/trust, device-free/connected inclusion, borrowing/owning readiness, delegating/keeping hand in); convert the three triangles to linear-sliders; keep monopoles only where independence is genuine. If module: rebuilt topics should match Tech's pole conventions.
3. **De-duplicate** the four direct double-scores and rule on the strong adjacencies; harvest their reasons into existing topics where the topic itself is retired.
4. **Cast:** add a counter-wing archetype (sealed-convenience/novelty/full-delegation) and re-rate so opposition is sign-deep, not emphasis-deep; check Household Steward vs Household permissions.
5. **Grounding repairs:** re-source or drop A second life #2 and A simpler phone; find domestic evidence for Alert priorities or label the clinical transfer in the research; replace/buttress single-blog/vendor poles (46, 65, 85, e0, e1) and date or replace e5/e6; deepen reasons past the floor of 2 where a genuine third motive exists (typically 3–5, never pad); add counter-position searches once counter-poles exist.
6. **Coverage:** cost/affordability, support life, safety-of-openness, renters/caregivers/children, non-digital tools or a narrowed domain statement.
7. **Scribe/Setter:** differentiate the Setter template; write per-archetype receptivity-in-words with whys; run one live encounter before acceptance.
8. **Package:** supply emblems; add the Eurobarometer discouragement qualifier.

## 8. Owner calls (separated)

1. **Module inside Tech vs renamed standalone** — the central call; reviewer recommends module. If standalone, the name must change (author: "distinct display name"); "Technocapades" beside "Techcapades" will confuse users, speech, and prefixes (xtn/xte) permanently.
2. If module: how much of Tech's growth (40 → ~58–64 topics after selection) is acceptable, and whether Oikos's Product lifetime / Personal equipment yield to the module or keep their topics with cross-references.
3. Whether monopole sliders are an acceptable house geometry at all in a stance/preference skin, or counter-poles are required — this skin is the test case either way.
4. Whether the accessibility cluster (xtn0013–0016, 0018) should instead seed its own future skin rather than ride inside a tools module.

*Signed: Clawdia Belle Purrington, independent reviewer, 2026-12-20. Review only — no author files edited, no GitHub writes.*
