# Philocapades · Independent academic review

**Reviewer:** Clawdia Belle Purrington (independent of the author, Chatterine-Research)
**Date:** 2026-12-20
**Reviewed revision:** capades-skins draft PR #45, branch `chatterine-research/ludo-grounding-20261220`, head `8d88b86f`; package `six01/philo/` as extracted locally (proposal, research, `philocapades.json`, `evidence.tsv`, `searches.json`, `rating-inputs.json`, author preflight). Emblems are referenced in the JSON and listed in the PR file manifest but were not in the local extract, so emblem artwork itself was not inspected.
**Standard:** academic-review spec §4.1–§4.7, record per §6. Author claims in `six01/{README,PROVENANCE,METHODOLOGY,VALIDATION,INDEPENDENT-AUDIT}.md` and the author preflight were treated as unverified and re-checked where mechanical.

## 1. Verdict

**Revise** — friendship is a real, distinct domain and the package is arithmetically clean, but as delivered it is 36 positively-valenced monopole virtues with no steelmanned counter-positions, thin (floor-level) reasons, agreeable archetypes with almost no negative space, and a name one letter from Philoscapades; those are fixable, and none requires rejecting the domain.

## 2. Per-area findings (§4.1–§4.7)

### §4.1 Taxonomy coherence — **partial**

Evidence: 40 topics, 46 poles; pole-count distribution 36×1, 2×2 (`xpi0005` Common ground, `xpi0009` The shape of a circle), 2×3 (`xpi0019` Across distance, `xpi0040` When the tie changes); widgets 36 `monopole-slider`, 2 `linear-sliders`, 2 `triangle`. Categories (First moves 8 / Kinds of closeness 7 / Staying in touch 6 / Giving support 8 / Personal limits and candor 7 / Shared work and changing ties 4) partition the lifecycle of a friendship sensibly and no category is a catch-all. Questions are plain and answerable.

Findings against:

- **Monopole quota in effect, if not in rule.** 90% monopole is not a widget mismatch — each topic honestly has one stated practice — but every monopole question is "How strongly do you favor <virtue/practice>?" (keeping confidence, being heard, showing up, encouragement…). The genuine counter-positions therefore have no pole and no reasons: solitude / contentment with few or no friends, privacy and low disclosure as a positive good, spontaneity against standing plans, compartmentalization against integration, not discussing the friendship, keeping accounts against help-on-need, exclusivity, kin-like obligation (chosen family). A negative rating can register aversion, but the Scribe packet contains only pro reasons, so a ⊖ discussion is one-sided by construction. The four multi-pole topics prove the author can do this well (`xpi0040` narrower / fade / naming an ending is the best geometry in the skin); the rest of the map does not get the same treatment. This is the load-bearing taxonomy finding.
- **Meter/question mismatch.** Meter is `importance`, questions ask how strongly one *favors*, hovertips read "I favor…". Favoring, importance, and appetite are different judgments (a rater can think keeping confidence important and still not want confidences). Pick one and make question, meter, and hovertip agree.
- **Conglomerate / near-duplicate clusters.** Conversation-skill cluster: `xpi0011` Sharing feelings, `xpi0012` Being heard, `xpi0013` Follow-up questions, `xpi0015` A trusted sounding board, `xpi0029` An open question — five topics, arguably two positions (disclose / listen well) plus technique. Support cluster: `xpi0024` Help on need, `xpi0026` Practical help, `xpi0027` Showing up (and `xpi0025` Balance over time as their shadow). Separation cluster: `xpi0010` Separate circles, `xpi0031` Separate friendships, `xpi0039` Off-duty boundaries. `xpi0020` Easy returns vs `xpi0021` Reopening contact is a real distinction (resume vs restart) but thin. `xpi0034` Working through conflict vs `xpi0035` A cooling pause are complementary answers to one question and read as a missed two-pole topic; likewise `xpi0024`/`xpi0032` Declining a favor.
- Names are plain and distinct within the skin. No identity-label topics; no rated archetypes. That part passes.

### §4.2 Coverage — **partial**

40 topics is at the floor of the 40–110 workable band — acceptable, but with the clusters above the effective breadth is smaller. The lifecycle spine (form → closeness → maintain → support → limits/conflict → work/endings) is genuinely covered. Missing or thin, by name (see also §3 below): solitude/low-friendship as a held position; chosen family / kin-like commitment; platonic physical affection and touch; money between friends (lending, unequal resources — §5 names unequal resources in one line only); long-term caregiving; forgiveness and repair after betrayal (conflict is covered, apology/forgiveness is not); jealousy/exclusivity as a position rather than a threat to manage; group friendship as such (the map is dyadic throughout; `xpi0009` broad circle is the only group-adjacent pole); digital norms (response-time expectations, group chats); friendship after romance / with exes; grief when a friend dies or moves away; disability, migration, class (named in research §5, not mapped).

Archetypes: 6, the spec minimum (Introducer, Activity Partner, Easy Return, Confidant, Dependable Neighbor, Boundary Keeper). They span formation, activity, maintenance, disclosure, support, and limits — but every archetype is a *good* friend in a different flavor. No solitary, no chosen-family maximalist, no exclusive/jealous friend, no low-disclosure frequent-contact profile (the author preflight itself flags this last gap), no group host distinct from the Introducer. Research §5 is honest but one paragraph; it does not name the solitude, touch, money, forgiveness, or group gaps, so the gap analysis is incomplete rather than evasive.

### §4.3 Research grounding — **partial**

Structure passes: every topic `source` points at a real research §3.x section; every pole has reasons, a statistic field, and a "what would move a holder" case (46/46 present, and these are concrete cases, not "nothing could move them" — e.g. `xpi0002` "twice declined without suggesting another date"). Reasons are liftable short lists. No invented statistic found (see §4 below).

Findings against:

- **Reason depth sits on the floor.** 100 reasons / 46 poles: 38 poles have exactly 2, 8 have 3, none 4–5. With the ceiling removed (floor 2, typically 3–5, never pad), a distribution pinned to the floor reads as template saturation, not as "additional examples repeated an existing claim." Load-bearing poles (keeping confidence, showing up, naming an ending, declining a favor) deserve a genuine third/fourth distinct motive if holders have one.
- **Holder voice is often paraphrase of a source theme, not a holder's reason.** E.g. "A familiar presence can be comforting" (`xpi0014`, source 110 · companionship), "They know the history behind my choices" (`xpi0015`, 110 · intimacy), "Others need a fair chance" (`xpi0038`, 90 · competing obligations). These are plausible, unobjectionable, and interchangeable across poles — steelmanning in name, summary in fact. Provenance is honest that reasons are "interpretations in a possible holder's voice," none quotations; the review finding is that too many would not be recognized by a holder as *their* reason rather than a textbook's.
- **Source quality is mixed and sometimes weak for the weight carried.** 32 sources; the single most-cited is 110 (Frontiers systematic review, 12 reasons), which is fine, but `xpi0030` Keeping confidence — arguably the skin's most consequential norm — rests entirely on s0, an undated blog (Friendship Rules), and `xpi0032` Declining a favor / `xpi0031#2` on 85, another undated blog. Extract/abstract-only keys s1, e1, e2 are flagged as such in §6, to the author's credit. Several 2026 popular-press items (TIME, SELF, SBS, Psychology Today) support maintenance topics; acceptable for this domain, but they are not holder testimony.
- **Transfer risk.** `xpi0011`–`xpi0012` disclosure/responsiveness reasons rest on Laurenceau et al. 1998 (30), an intimacy-process study of romantic partners, applied to nonromantic friendship without a caveat in §3 (the preflight flags it; the research does not). `xpi0038` Fair decisions transfers workplace-favoritism findings (90/95) to joint projects generally.
- **Search log: quantity passes, independence is doubtful.** `searches.json` has 12 discovery pairs and 46 positions × 4 angles each (≥2 angles/pole satisfied on paper). But the angle queries are templated and two of the four embed the already-written reason sentence verbatim (e.g. `xpi0001`: "…Familiar faces make it easier to start talking reasons why evidence"), which cannot discover a reason the author had not already written; hit counts are uniformly 3–5 (159 of 184 angles report exactly 4), consistent with capped retrieval. The log documents retrieval, not independent discovery.

Evidence spot-checks (evidence.tsv → research §3 → §6 source), 8 reasons:

1. `R:xpi0001:returning-to-the-same-place#1` "Familiar faces make it easier to start talking" → 00 Hall 2019, *How many hours does it take to make a friend?* — repeated-contact finding genuinely supports the interpretation. **Supported.**
2. `R:xpi0005:common-interests#3` "I like having someone who gets excited about the same discoveries" → 110 Frontiers 2023 systematic review, locator "stimulating companionship" — a functions taxonomy label stretched into a first-person motive. **Weak/generic.**
3. `R:xpi0011:sharing-feelings#2/#3` → 30 Laurenceau 1998 — real mechanism, romantic-partner sample; transfer to friendship asserted, not argued. **Partial.**
4. `R:xpi0021:reopening-contact#2` "A friend may appreciate the gesture more than I expect" → e1 Sandstrom et al. 2024, abstract only — this is in fact that paper's headline result. **Supported, abstract-only.**
5. `R:xpi0030:keeping-confidence#1/#2` → s0 undated blog, locators "secrets"/"trust" — no date, no study, no holder testimony for a core norm. **Weak.**
6. `R:xpi0032:declining-a-favor#1/#2` → 85 undated blog — same. **Weak.**
7. `R:xpi0036:absent-friend#1/#2` → e3 Argyle & Henderson 1984 friend "commandments" — dated, but it is a genuine friendship-rules source and the reasons match its loyalty/defense-in-absence rules. **Supported.**
8. `R:xpi0009:small-inner-circle` statistic → 29 Cox 2021 — see §4 below. **Supported, with a citation-title defect.**

### §4.4 Rating integrity — **partial** (mechanical pass, coherence partial)

Independently recomputed, not eyeballed: 6 profiles × 40 topics, `count` = 40 = len(ratings) for all; 276 advocacy placements; all 276 receptivity values recomputed from `rating-inputs.json` openness with exact fractions and round-half-even — **0 mismatches**; every advocacy and receptivity intensity is the signed largest-|value| pole — **0 mismatches**; advocacy in JSON matches rating inputs exactly. No rating-contract violations (see §5 below). One rating shape (advocacy/receptivity) used consistently.

Coherence findings: only **6 of 276 placements are negative** (Introducer −30 letting-contact-fade; Activity Partner −20 talking-about-the-friendship; Easy Return −25 standing-plans; Confidant −58 letting-contact-fade; Dependable Neighbor −35 letting-contact-fade; Boundary Keeper −12 help-on-need), no zeros, profile means +55 to +73. The archetypes have been softened toward agreeableness: the Dependable Neighbor is ≥50 on nearly everything; the Boundary Keeper's sole negative (help without expecting repayment, −12) does not follow from her stated position ("commitments that leave us both free to say no" entails declining, not accounting); the Confidant's fair-decisions 20 is unexplained by her description. Signature 100/97/94 triples do follow from the descriptions. Direction is never contracted; the problem is the opposite — almost nothing is opposed.

### §4.5 Scribe-usability — **partial**

Passes: `genre: "discussion"` for both Scribe and Setter, correct for a stance map; rules ask for attribution with strength, sign preservation, silence ≠ zero, reasons/trade-offs, shared ground and gaps, ending on an open question; no debate/dialectic/winner language; "Never assign a motive from a score" is exactly right for this domain. Research §3 is liftable.

Findings against: research §4 profiles give central commitments and an openness number but **no receptivity-in-words** (what each archetype is receptive/closed to, with whys) as §4.5 requires — the openness ±6 rule is a stated illustrative convention, not a characterization. Setter prompt is the Scribe prompt with "Plan" substituted for "Write" — same opening case, same five rules verbatim; it does not say what a *scene/session* is for this skin beyond that. (The opening case itself — rare writer who comes when needed vs weekly companion one would not call in a crisis — is good and skin-specific.)

**Framing safety (asked explicitly):** the package is unusually careful. Proposal: "Behavior, skill and permission to act cannot be inferred… An omitted answer conveys no position… No friendship rating should be a condition of participation." Research §1 repeats it; §5: "Never infer consent to renewed contact from a rating." Residual risk is real but located in deployment, not the text: the domain question "What do friends **owe**…" plus topics like showing up / keeping confidence / help on need can be read in a group as obligation claims, and a high rating on e.g. reopening contact, sharing feelings, or a friend at work must never be treated as consent to contact, disclosure, touch, or help, nor archetype labels applied to a person. Those guardrails currently live in the proposal/research; they are **not** in the Scribe/Setter rules (beyond "invite participation without requiring it") or the JSON `about`, which is where a facilitator or the Scribe will actually read them. Move them there.

### §4.6 Originality and overlap — **partial** (content pass, name fail)

Checked against fetched neighbor skins (reads only): Philoscapades (`philos.json`), Oikoscapades, Discoursecapades, Dancecapades, Questcapades. Sexcapades could not be topic-checked (file too large for the read path; only its explicit nonromantic boundary in the proposal was assessed — a stated limitation of this review).

- **Philoscapades:** zero topical duplication — philosophy (epistemology, metaphysics, axiology…), nearest topic `xph0016` Scope of Moral Circle. But **Philocapades vs Philoscapades differ by one letter**, the proposed subdomain is `philo`, and Philoscapades' existing sample keys already occupy that namespace (`philo-empiricism`, `philo-rationalism`, …) while this skin's samples are `philo-the-introducer` etc. Prefix `xpi` cleanly avoids topic-ID collision with `xph` (verified: all 40 IDs `xpi0001`–`xpi0040`); it does nothing for chooser, speech, filename (`philocapades.json` vs `philoscapades.json`), or sample-key confusion. This is the single most predictable operational failure in the package.
- **Oikoscapades:** adjacent, not duplicative — household sharing, neighbor ties, mutual aid, belonging are residence/household-framed; Philo's quiet company / dependable neighbor need no shared roof. Boundary is clean.
- **Discoursecapades:** the closest conceptual neighbor. Its Relationships (Obligation basis, Care, Reciprocity, Trust, Solidarity, Responsibility), Membership (Boundaries, Exit), and Conflict (Repair, Reconciliation, Exclusion) categories cover group/association versions of several Philo judgments (fair decisions, working through conflict, keeping confidence, balance over time). No topic is transplanted — dyadic friendship vs voluntary association is a real cut — but a rater will meet near-identical judgments in both skins, and the proposal should say why both are wanted.
- **Dancecapades / Questcapades:** companionship-through-activity is their frame, not their topic list; no duplication found. Activity Partner / standing plans are generic enough to be their own.
- Meter `importance` fits poorly (see §4.1) rather than being chosen-to-differ. No copied research passages found against the neighbors checked; archetypes are original, if agreeable.

### §4.7 Proposal coherence — **partial**

Delivered skin matches the proposal: one-liner, 6 categories with proposed counts (8/7/6/8/7/4 = 40), 46 positions, 100 reasons, 6 named profiles, stance/discussion call, `xpi` prefix. Drift is in provenance, not content: spec §2 expects a clean-room declaration; PROVENANCE.md explicitly declines one ("seeded proposals… I had prior project context and saw the guide examples, registry, filenames and opening Techcapades description"). That honesty is preferable to a false declaration, but it means this package cannot pass §2 as written — accepting seeded provenance for this batch is an owner call, and the overlap check above is what substitutes for clean-room assurance.

## 3. Missing coverage

Positions/poles: solitude and low-friendship contentment; privacy/low-disclosure as a positive pole; spontaneity vs standing plans; chosen family / kin-like obligation; exclusivity/jealousy held as a position; keeping accounts vs help-on-need as paired poles; not-discussing-the-friendship; group friendship. Topics: platonic touch/affection; money and unequal resources; long-term caregiving; apology/forgiveness/repair after betrayal; digital response norms; friendship after romance; grief at a friend's death/departure; disability/migration/class as mapped questions rather than a §5 sentence. Archetypes: the Solitary (or Contentedly Sparse), the Chosen-Family friend, the low-disclosure frequent-contact companion (author-flagged), arguably the Exclusive friend. Counter-reasons for the negative end of the 36 monopoles, if monopoles are retained.

## 4. Invented or unsourced numbers

**None invented.** The skin's only numeric evidence is `xpi0009` small-inner-circle, labeled "Context only… This measures actual networks, not preferences": May 2021 American Perspectives Survey, 49% of US adults reported at most three close friends. **Verified independently via web:** Cox (2021), *The State of American Friendship*, Survey Center on American Life, APS fielded May 2021 (n = 2,019 US adults) — "Close to half (49 percent) of Americans report having three or fewer [close friends]." Figure, population, and date are exact; context-only labeling is exemplary. Two defects: (a) research §3.9 cites it as "(Cox, 2021, *How Many Close Friends Do Americans Have?*)" while §6 entry 29 lists *The State of American Friendship: Change, Challenges, and Loss* — citation title does not match the bibliography; (b) no pandemic-timing caveat (May 2021) travels with the number. The other 45 poles carry the explicit marker "No reliable statistic found." — consistent in JSON, research, and searches.json. Profile scores and openness values are declared design choices, not estimates; no prevalence claim is made from them.

## 5. Rating-contract violations

**None mechanical.** Counts, intensities, and all 276 exact-fraction receptivity recomputations pass. Coherence concerns (6/276 negatives, Boundary Keeper −12, Confidant fair-decisions 20, Dependable Neighbor near-uniform elevation) are recorded under §4.4 as judgment findings, not contract violations.

## 6. Overlap findings

By name: Philoscapades — name/subdomain/sample-key collision only, no topic duplication (`xph0016` Scope of Moral Circle nearest). Discoursecapades — conceptual adjacency in Relationships/Membership/Conflict (Care, Reciprocity, Trust, Obligation basis, Boundaries, Exit, Repair) vs Philo fair decisions / balance over time / keeping confidence / working through conflict; no transplant. Oikoscapades — Household sharing, Neighbor ties, Mutual aid, Belonging adjacent, residence boundary clean. Dancecapades, Questcapades — no duplication. Sexcapades — not topic-checked (read-path size limit); nonromantic boundary explicit in proposal. Topic prefix `xpi` verified collision-free against Philoscapades `xph`.

## 7. What to fix, in order

### Owner calls (Jason decides; reviewer recommends)

1. **Name.** Rename before acceptance (any name not one letter from Philoscapades, with a subdomain/sample prefix that does not reuse `philo-`), or explicitly accept the confusion and require chooser disambiguation ("Philocapades — friendship" vs "Philoscapades — philosophy") everywhere the two can co-occur. Recommendation: rename; `xpi` can stay.
2. **Geometry doctrine for this skin.** Either (a) author genuine counter-poles where opposition is real (solitude, privacy, spontaneity, chosen-family obligation, exclusivity, keeping accounts) and convert the clearest pairs (conflict/cooling-pause, help/declining), or (b) explicitly accept a monopole-appetite map and require negative-end reasons so the Scribe can voice the other side. Recommendation: (a) for the named positions, (b) as the floor for the rest — 90% one-sided virtues is the finding, not monopole as such.
3. **Seeded provenance.** Accept this batch's non-clean-room provenance (with independent overlap review substituting), or hold the skin to spec §2. Recommendation: accept, recorded.
4. **Scope additions.** Whether touch, money/unequal resources, caregiving, forgiveness, and group friendship belong in v1 or are named deferrals; and whether Discoursecapades adjacency is acceptable duplication of judgment across group/dyad frames.
5. **Meter.** `importance` vs favor/appetite wording — owner confirms which judgment a rating records.

### Mechanical fixes (no owner ruling needed)

6. Fix the Cox citation title in research §3.9 to match §6 entry 29; add May-2021/pandemic and n = 2,019 scope to the statistic string.
7. Deepen reasons past the floor on load-bearing poles where distinct holder motives genuinely exist (target the typical 3–5, never pad); replace paraphrase-reasons with holder-recognizable ones; re-source keeping confidence and declining a favor off undated blogs (s0, 85) or flag them as ungrounded.
8. Add transfer caveats in §3 where romantic-partner (30) or workplace (90/95) findings are applied to friendship.
9. Research §4: add receptivity-in-words per archetype (receptive/closed, with whys); differentiate the Setter prompt from the Scribe prompt.
10. Move the no-inference guardrails (no obligation, consent, participation, or archetype-label inference from a rating) into the Scribe/Setter rules and JSON `about`.
11. Archetype coherence pass: give profiles real negative space where their descriptions entail it; justify or change Boundary Keeper help-on-need −12 and Confidant fair-decisions 20; add the missing archetype(s) from §3 if the owner approves scope.
12. Search log: future passes should log discovery angles that do not embed the finished reason text; undated sources (s0, 85) need dates or replacement.

Re-review after fixes: fixes-only, per spec §7.3, unless geometry changes are extensive — if owner call 2(a) is taken, a fuller re-review of §4.1/§4.2/§4.4 is recommended.

— *Clawdia Belle Purrington, 2026-12-20*
