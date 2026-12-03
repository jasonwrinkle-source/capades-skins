# INDEPENDENT AUDIT — methodology findings (run01: Chem, Theori, Quanta, Experi)

1. **Sizing contradiction (most important).** The guide asks for 40–110 topics, 2–4 reasons per pole, a statistic line and a "move" sentence per pole, a per-topic §2 paragraph of 3–5 sentences, *and* 13–18 KB (≤25 KB) of research. At 42 topics / 97 poles, even terse §3 entries (~290 bytes per pole) give ~28 KB for §3 alone. The 25 KB ceiling is only reachable with about 20–25 topics or one reason per pole. I kept §3 complete (the guide calls it load-bearing) and trimmed §2 to one sentence plus pole labels, giving 49 KB. Recommendation: scale the size target with pole count (e.g. ~300–400 bytes per pole + 4 KB).
   **Owner ruling (2026-12-01):** keep 40+ topics; research may run up to ~5 MB. The 25 KB cap is waived for this run; the validator now enforces 13 KB – 5 MB.
2. **Openness has no home in the schema.** Receptivity is defined as openness × advocacy, but only receptivity is stored. Openness can only be approximately inferred back. Recommendation: allow an `openness` key per rating, or a per-profile table.
   **Owner ruling (2026-12-01):** keep openness in `research/<prefix>-openness.csv`.
3. **Intensity tie rule is unspecified** for equal-magnitude, opposite-sign poles. I used "positive wins"; the engine's rule should be documented.
   **Owner ruling (2026-12-01):** keep "positive wins".
4. **"Do not set intensity directly" vs the JSON example**, which stores intensity. I store derived intensity, computed by script; the guide could say so explicitly.
5. **Percent semantics.** "openness × advocacy" with openness 0–100 means openness/100 × advocacy (the example 40 → 22 from 55 confirms). The text should say so.
6. **`source` example (`RESEARCH.md §3.1.1`)** does not match the required research filename (`<prefix>-research.md`) or its flat §3 structure. I used `chem-research.md §3.N`.
7. **Typo:** §2.5 says `scribed` for `scribe`.
8. **Payload constants** (`app: "sexcapades"`, `version: 16`) are copied blind from the example; whether they are correct for a new skin is unverified.
9. **Stance-skin hovertip and §2 duplicate each other.** One could be generated from the other (I generated both from one data file).
10. **Delivery location conflict:** §6 says the repo root; §9 says an isolated `independent-research/...` folder. I followed §9 (later, more specific, non-destructive).
11. **Archetype-only skins.** Samples are optional per the guide; I made none. The academic-review spec's coverage check may want concrete samples.
12. **"Real links only" for communities** is hard to verify blind. I used only three Reddit communities I am confident exist (r/chemistry, r/labrats, r/OrganicChemistry) and gave no archetype links.

Domain-level critique: chemistry's live disputes are split between philosophy-of-chemistry questions (few holders, no statistics) and policy questions (many statistics, but closer to environmental policy than chemistry proper). A taxonomy that balances these will always have statistically thin conceptual topics; that is a property of the domain, not a defect of the research.

## Added after Theori
13. **Statistics are structurally scarce in pure mathematics.** 76 of Theori's 88 poles carry "No reliable statistic found." The guide's §3.3 template (reasons + statistics) fits empirical domains; for mathematics and philosophy the load-bearing backing is theorems and texts. Recommendation: allow a "Key results / texts" line per pole as an alternative to a statistic, so the Scribe can lift theorem-level backing (e.g. "Cohen 1963: CH independent of ZFC").
14. **Unheld-pole check is worth keeping.** It found 9 (Chem) and 6 (Theori) poles that no archetype holds strongly; most are institutional or industry-side positions, suggesting a recurring bias toward intellectually defined archetypes. Recommendation: include at least one institutional archetype (editor, funder, industry, regulator) per skin.
15. **Cross-skin boundary.** Theori, Praxi (applied mathematics), Philos (philosophy) and Quanta (theoretical physics) overlap at their edges (e.g. Effectiveness in Science; computation). The registry gives one line per skin; a short boundary note per skin would reduce overlap a reviewer must later flag.
16. **Stance-skin genre for Theori is clear** ("discussion"); no activity-shape ratings were needed.

## Added after Quanta
17. **Re-verifying 'known' figures pays off.** The Chem • pass found three problems in figures cited from memory: the A-Lab result (Szymanski et al., Nature 2023) was later formally corrected from 41 of 58 to 36 of 57 targets, with 'novel' narrowed to 'new to the prediction platform', after Leeman et al. (PRX Energy 2024) disputed it; the OECD 4,730-PFAS figure is from OECD 2018, not 2021; Geyer et al.'s 9/12/79% are shares of ~6,300 Mt of plastic *waste*, not of all plastic produced. Two wordings were also tightened (Pinatubo cooling; Lassaletta's 2009 endpoint). Recommendation: the guide should require online verification of every figure, not just new ones.
18. **Fast-moving numbers need a date and the latest revision.** In Quanta, DESI's 4.2σ evolving-dark-energy preference fell to ~3.2σ after the DES supernova recalibration; the Nature 2025 interpretation survey carries a correction on its many-worlds grouping; the '10^500 vacua' figure is commonly misattributed. Recommendation: statistics in physics skins should carry the revision they reflect.
19. **Key results line works without a schema change.** 86/86 Quanta poles carry one; the validator enforces it via `key_results=True`. It roughly doubles the useful backing for theory poles (59 of 86 have no statistic).
20. **Institutional archetypes reduce unheld poles.** Quanta's two institutional archetypes hold the community poles (journals, individual credit, roadmaps, structural barriers) that went unheld in Chem/Theori; unheld poles fell to 4, all empirical-minority or social positions.
21. **Topic `archetype` = null is common for moderate topics** (7 of 42 in Quanta). The guide does not say whether null is acceptable; I treat it as allowed and report it.

## Added after Experi
22. **Spot-checking Key results catches misattributions.** In Quanta, 2 of 26 checked citations were removed (an attributed Gross 2005 remark and a Maudlin 2011 text could not be located) and one date was corrected (Ellis 2006/2014); in Experi, 2 of 20 were replaced. Roughly 1 in 10 'remembered' citations failed. Recommendation: require spot-checks for every theory-heavy skin.
23. **Revision tags exposed a stale figure.** Re-checking Quanta's arXiv statistic for its tag found the October 2024 record (24,226) had been far exceeded (42,152 in October 2026, arXiv stats retrieved 2026-12-01). Fast-moving numbers should be re-verified at each build, not just tagged.
24. **Carry-over of unheld poles works when framed empirically.** Two of Quanta's four unheld poles became held in Experi by reframing them as experimental topics; the other two had no natural experimental holder and are recorded as not carried over rather than forced.
25. **Null topic archetypes rise in empirical skins** (10 of 42 in Experi): live puzzles attract moderate, evidence-waiting views. This is a feature of the domain, not a modelling gap; it is logged per the owner ruling.
26. **Overlapping topics across skins.** Experi deliberately reframes Quanta's Hubble-tension and dark-matter topics as measurement questions (distance ladder, wide binaries, search strategy) to avoid duplicate questions. A cross-skin duplicate-question check would help a reviewer.
27. **'Official' counts can lag reality.** The Experi Starlink figure: SpaceX has published no current constellation count since June 2025 ("more than 7,800"); the independent McDowell catalogue (11,177 active, 2026-11-26) is the best primary count. Recommendation: when a guide asks for official figures, allow a labelled primary independent catalogue when the official series has stopped.
28. **Build-time re-verification changed a headline fact.** Simul's draft assumption (El Capitan as TOP500 No. 1) was wrong: the November 2026 list is led by LineShine (China, 2.198 EFlop/s) since June 2026. Fast-moving numbers must be re-checked at build, not recalled.
29. **Carry-over via the right method.** Experi's unheld *Still a hint* (g-2) became a held pole in Simul by recasting it as the lattice-versus-dispersive computational dispute; Simul holds it at 85 through a data-driven phenomenologist. The other three Experi unheld poles had no computational counterpart and were not forced.
30. **Derived 'Holds' text.** Simul derives each archetype's list of 80+ poles from its ratings, removing a class of prose/number drift seen as a risk in earlier skins. Recommendation: adopt for future skins.
31. **Concentration risk.** One role (The Research Software Engineer) is the central holder of 8 of 42 Simul topics; logged in §5 with a suggested balancing archetype.
32. **An unheld pole left honest.** *Unfit* (Climate Models for Policy) has no modelled holder; rather than invent a fringe archetype, it is named in §5 and the topic flagged `risk`.
33. **Headline fact confirmed at source.** The TOP500 No. 1 claim (LineShine, 2.198 EFlop/s, Nov 2026) was re-checked by fetching top500.org's list, table, system and June-2026 pages directly; confirmed, with exact URLs now in Simul §6.
34. **Charts lag announcements.** Matter's perovskite/Si record: the NLR (formerly NREL) chart revision of 2026-07-17 shows 35.2%, while LONGi announced 35.5% in July 2026. Both are reported, labelled. Recommendation: cite the chart revision and label newer vendor claims.
35. **Spread design works.** Designing the ratings matrix with a cap of 3 central topics per archetype gave 15 archetypes with central counts 3/2/1 and 4 null topics, versus Simul's 8-topic concentration.
36. **Builder robustness.** An ampersand in an archetype name ("R&D") broke emblem XML; fixed by renaming in data (shared tools untouched). Recommendation: escape titles in the builder in a future tools revision.
37. **Spot-checks still catch ~1 in 10.** Of 22 Matter Key-results citations checked, one could not be confirmed (replaced), one vague citation was removed, and two figures were made precise.
38. **Unheld pole left honest again.** *Precaution* (RF exposure) has no applied-physics holder; named in §5, topic flagged `risk`.

## Added after Praxi
39. **Builder escape fixed at source.** Emblem titles are now XML-escaped in `build.py`; all earlier skins rebuild byte-identical, so the fix changed no published output.
40. **Carry-over by generalisation.** Matter's unheld *Precaution* (RF exposure) had no applied-physics holder; recast as the general statistical question of acting on weak effects, it gains a natural holder (an environmental risk statistician, 85). Generalising a pole to the discipline that owns the underlying method is a reusable carry-over tactic.
41. **Company claims vs organiser statements.** The IMO 2026 AI perfect scores come from company announcements and press; no IMO statement was found. They are reported, labelled, alongside the IMO-certified 2025 result. Recommendation: for contest or benchmark results, prefer the organiser's own statement and say when none exists.
42. **Primary data over pages.** Two fast-moving figures were taken from primary data rather than summaries (BLS API for CPS response rates; hpl-mxp.org results table), after the BLS web page refused automated fetches.
43. **Spot-checks again caught precision, not fabrication.** 25 least-certain Key-results citations checked: none removed; two made precise (WHI interval; FrontierMath ownership wording).
44. **Spread holds with fewer institutions.** With 3 institutional archetypes and the cap of 3, central counts were 11×3, 2×2, 2×1 and 3 null topics.
45. **Unheld pole is institutional.** The only unheld pole (*Ministerial accountability*) is a political rather than a mathematical stance; adding a minister or legislator archetype would hold it, but none was invented.

## Added after Bio
46. **Zero unheld poles.** Bio is the first skin with no unheld pole: designing at least one 56+ holder per pole into the matrix from the start (and carrying Praxi's *Ministerial accountability* into a governance topic) removed the gap rather than logging it.
47. **Company vs official body.** De-extinction is the clearest case for rule 16(d): Colossal's 'dire wolf' claim (company press release, 1 Dec 2026) is reported only beside the IUCN SSC Canid Specialist Group's assessment that the animals are 'not dire wolves'.
48. **Contested-origin topics handled by quotation.** For SARS-CoV-2 origins, both poles quote the official bodies' own wording and confidence levels (WHO SAGO; CIA 'low confidence') and the topic is flagged `risk`; no verdict is implied.
49. **Spot-checks found a venue error and an unconfirmable citation.** Of 22 checked, one venue was corrected (Goldstein & King 2016 is in *Trends Cell Biol.*), one citation was removed, and one review was moved to the pole it actually supports.
50. **Fast-moving biology is policy-heavy.** Most tagged figures (all but the LTEE generation count and malaria burden) are governance or monitoring facts (regulations, court rulings, policies, funds, indices), not laboratory measurements; these change on legal and reporting cycles, so re-verification at build should include court and regulatory dockets.

## Added after Aesth
51. **Humanities thinness is structural.** 52 of 94 poles have no reliable statistic. Rather than pad with weak surveys, each such pole names its key texts, and the few real numbers (Vessel 2018, Topaz 2019, the 2004 *Fountain* poll, DCMS engagement gaps, Art Basel & UBS) are each tied to the pole they bear on.
52. **Sensitive topics carried by official wording.** Restitution, AI training, cultural appropriation and censorship each quote the bodies involved (British Museum, HL4863, the Universal Museums declaration, the Germany–Nigeria declaration, the French Ministry of Culture; the UK report, USCO, the EU AI Act, *Getty*, *Bartz*; the Productivity Commission; UN A/HRC/23/34, EO 14253), and no verdict is implied.
53. **Spot-checks found one venue error.** Of 36 key-result citations checked (Crossref, publisher or official record), Hyman (2010) 'Art and neuroscience' turned out to be a book chapter (Frigg & Hunter, *Beyond Mimesis and Convention*), not a *Philosophical Investigations* article. It was corrected and nothing was removed.
54. **One figure was withheld rather than guessed.** The 2026 Art Basel & UBS report gives no 2025 NFT total, so *Digital Originals* states none instead of carrying an older or company figure forward.
55. **AI-and-art figures move on legal cycles.** *Thaler* certiorari (Mar 2026), the UK report (Mar 2026), the *Bartz* settlement approval (2026) and USCO Part 3 (still pre-publication in Dec 2026) all changed or were confirmed within the year, so build-time re-checks must include court dockets and copyright.gov.

## Added after Lingua
56. **A headline finding fell during the year.** The 2025 *Science* bonobo-compositionality result was challenged by a 2026 *PeerJ* reanalysis (permutation p = 0.26); the skin cites both in one statistic rather than either alone — build-time re-checks should include post-publication critiques, not only new releases.
57. **Organiser numbers changed edition-to-edition.** Ethnologue's 29th edition (2026) revised living languages (7,159 → 7,170) and endangered (3,193 → 3,226); the [Revision] tag records both.
58. **Policy facts moved within weeks.** The DOJ memorandum implementing EO 14224 was noticed in the Federal Register on 12 Nov 2026, and the UK settlement English rule (B2 from Mar 2027) was announced 5 Mar 2026; KS2 2026 results were already out. Each was confirmed on the official page at build.
59. **Pole-support check caught two misattributions.** Two plausible-looking key texts actually argued the opposite pole (Kennedy 2002 against blanket prohibition; Tiersma as a plain-language advocate); both were removed and one pole now states no single key text.
60. **One page could not be opened.** A September 2026 Quebec Superior Court judgment on Bill 96 surfaced in search, but the court PDF could not be retrieved, so it is not cited — search syntheses are not treated as sources.

## Added after Nous
61. **Critique pairing as a build step.** Every headline empirical claim (Cogitate 2025; covert awareness, Bodien 2024; the 73% Turing-test pass; the serotonin umbrella review; AWARE II; psychedelic trials) was re-checked for published critiques at build time, and the challenge is stated in the same stat line or the opposite pole.
62. **A comparison figure was wrong in my draft.** Regier et al. (2013) reference kappas were first written as PTSD 0.46 / major neurocognitive 0.61; the paper gives 0.67 / 0.78 (0.46 is schizophrenia). Corrected before build.
63. **Venue checks caught two drafts.** Seth (2025) now carries *BBS* 49, e315; De Freitas et al. 'AI companions reduce loneliness' is a 2024 working paper, not a journal article. Two uncertain references (a Sneddon 2015 item, an 'Andrews 2025' item) were replaced or removed, and an EFSA report that does not clearly argue its pole was dropped (pole now KNONE).
64. **Official wording read at source.** The RCOG fetal-awareness conclusion was quoted from the PDF's §6 rather than a search synthesis (it says pain before 28 weeks is 'unlikely', not impossible); Neuralink's '21 Neuralnauts' was read on the company page and labelled.
65. **Fast-moving status items.** No FDA psilocybin decision as of Dec 2026 (Compass NDA completed Nov 2026, company claim); UK Mental Health Act 2025 autism/learning-disability change not yet commenced; EU AI Act Art. 50 in application from 2 Aug 2026 — each carries a [Revision] tag.

## Added after Philos
66. **From-memory citations were the weak point; Nous fixed.** The eight Nous citations kept from memory were all verified online; one title (Morse 2006) was wrong in my draft and corrected. From Philos onward no citation is accepted from memory.
67. **Whole-registry verification is feasible.** All 206 Philos citations were checked by script (Crossref, Open Library) with hand confirmation for 18; this replaced the earlier sample spot-check. Crossref throttles requests whose User-Agent carries an example mailto (HTTP 429); a plain UA with 1.6 s pacing worked. Open Library intermittently failed TLS (5 items confirmed by hand instead).
68. **Reprints mislead machine checks.** Classic papers (Quine 1948/1951, Carnap 1950, Williams 1953, Singer 1972) matched only later anthology reprints on Crossref; original venue, volume and pages were confirmed on PhilPapers/JSTOR/PDCnet records.
69. **Three behavioural statistics were drafted from memory and were imprecise.** DePaulo et al. 1996, Goodwin & Darley 2008 and De Brigard 2010 were rewritten to match their abstracts or full text (e.g. De Brigard's 59% of 80 who stay connected) before build.
70. **Survey questions were rationed across skins.** PhilPapers 2020 items already used in Theori (abstract objects) and Nous (free will, hard problem, physicalism, personal identity) were not reused; properties were framed as universals vs tropes instead.

71. **Dharma: carrying unheld poles across skins works when the angle is genuine.**
    - Philos's two unheld poles became held poles here: Buddhist *dukkha* of rebirth for "coming into existence is a harm", and Abhidharma reductionism for mereological nihilism.
    - The topic text marks where the Buddhist framing differs from the analytic one rather than equating them.
72. **Official wording beats paraphrase on contested topics.**
    - Dalai Lama vs PRC succession, Sri Lanka Art. 9, Japan Arts. 20/89 with the Ehime ruling, India Arts. 17/25/48 and the *Stainislaus* and *Prabhoo* judgments: each is quoted verbatim from a fetched copy.
    - The 2 July 2025 PRC position is cited via two news reports (China Daily, Anadolu), because the MFA transcript page was not fetched; this is noted.
73. **Drafted statistic corrected.**
    - The US reincarnation figure was drafted as an exact "27%". The Pew chapter fetched says "about one-quarter", with 39% among 'nothing in particular', and was rewritten to the source wording.
    - The Japanese adherent counts were confirmed in the Bunkachō PDF itself: Shinto 86,359,612 and Buddhist 80,463,918.
74. **Registry misses cluster on translations and trade books.**
    - Open Library and Crossref missed Penguin/Bantam translations (Lau, Miller) and several trade or academic books; Open Library also intermittently dropped TLS.
    - All 13 were confirmed by hand from DOI, WorldCat, JSTOR/MUSE, publisher or national-bibliography records. None failed.
75. **Coverage asymmetry is structural.**
    - Credible attitude surveys exist for India, China and Japan, but not for Tibet, monastic communities, the Jain or Sikh diaspora, or Daoist clergy. Hence 68 of 113 poles have no statistic (rule 16e).
    - Hindu and Buddhist internal disputes get more topics than Jain, Sikh, Daoist, Confucian or Shinto ones. §5 records this as a limitation.
76. **Fast-moving items.**
    - Sabarimala nine-judge reference (verdict expected by mid-December 2026).
    - Dalai Lama succession.
    - Indian state anti-conversion laws (Pew count of nine dates from early 2021).
    - *Shūkyō Nenkan* (annual).
    - Pew global landscape.
    - Each carries a [Revision] tag or appears in §5.

77. **Fores: rival official bodies inside one faith are the best even-handedness check.**
    - Where a tradition is divided, both sides' own texts are quoted: CCAR 1983/1999 vs the Orthodox Union 2017; SBC 2000 vs UM News on the 2024 General Conference; *Familiaris Consortio* 84 vs *Amoris Laetitia* 305 n.351; the OIC Fiqh Academy 1985 vs Al-Azhar's 2002 fatwa; Iran's Art. 5 vs Najaf's limited view.
78. **Sacred-site and definition topics need dated, sourced practice, not only law.**
    - The Temple Mount status quo is given in Jordan's words and the Chief Rabbi's, with police practice from a named Ynet interview and WireIsrael (12 November 2026), tagged [Revision].
    - The UK anti-Muslim hostility definition is cited from GOV.UK and the Lords answer HL2157 (29 July 2026), which also confirms the APPG definition was not adopted.
79. **Drafted fast-moving wording corrected to sources.**
    - A drafted "no draft law as of 29 November" for Haredi conscription was replaced by the Jerusalem Post's 22 November wording (legal review under way, no detailed proposal) and the ToI 63–49 vote.
    - The UMC figure was aligned to UM News wording ('self-avowed practicing homosexuals'; superintendents not to penalise).
    - A Temple Mount stat that credited the Times of Israel for police practice was re-attributed to Ynet and WireIsrael, the pages actually read.
80. **Search-snippet claims were kept out.**
    - Sistani's view on wilāyat al-faqīh (the ijtihadnet page did not load) is carried by Walbridge 2001, not by a quotation; Al-Azhar's 2017 statement on Tunisia's marriage reform and the WCC/PCID/WEA 'Christian Witness' text were not used because they could not be read in full.
81. **Registry year mismatches matter for books with several editions.**
    - Open Library matched earlier or later editions for Rahman, Saeed, Shapiro, Pummer (1987 Brill vs 2016 Eerdmans), Numbers and Cohen. Each was resolved by correcting the year to the verified edition or by a hand check of the ISBN record (manual.json).

82. **An activity skin needs its own rating shape.**
    - Fast rates practice, not stance, so the guide's single-shape rule (§4.3) and the "story" genre (§4.5) apply. The tools gained a gated activity mode instead of forcing fasting into advocacy and receptivity. Stance skins re-validated 0 FAIL after the change.
83. **Draft DOIs were wrong more often than expected.**
    - Of the hand-drafted DOIs, hassanein, cienfuegos and ivanović resolved to unrelated papers, and vieira and annas returned 404. Each was found again by Crossref bibliographic search. Ivanović was replaced by Stängle 2022.
    - Two working titles (Stängle, Sarri) differed from the DOI record and failed the title-similarity check. They were corrected to the record, not forced through.
84. **Blocked survey pages were not replaced by search summaries.**
    - Pew pages returned a JavaScript challenge. The 2012 Ramadan figure was used because the search index reproduces the page's own text. The Orthodox Lent (27%/68%/87%) and Yom Kippur (46%) figures appeared only in generated summaries, so they were dropped and are named in §5.
85. **Law and company items were dated, and company claims labelled.**
    - The santhara appeal (pending since 31 Aug 2015) and Israel's force-feeding law (upheld 11 Sep 2016, Jerusalem Post) carry [Revision] tags. A stat line that cited only the 2015 Library of Congress note for the 2016 ruling was re-attributed after the JPost page was read.
    - Zero, Prolon and Buchinger wording is quoted as "Company claim —" and always sits beside an independent critique or trial.
86. **Health mapping stays out of advice.**
    - Pole hovers describe practices ("Fast with a risk-scored plan"), never recommend them. The intro, §1 and both scribe prompts state that the skin gives no health advice and that sensitive topics are flagged.

## Added after Dance

87. **Quoted rules were string-checked, not just read.**
    - Every single-quoted fragment in the 42 rule, code and heritage texts and the 15 stat lines was matched by script against the fetched files. Seven fragments had joined separate headings and sentences or added a bracket inside the quote (Black Forest Hop, WDSF dress, DigiPress); they were re-quoted to the exact wording. Two matches (an NDCA PDF with line numbers; a CDSS hyphen break) were confirmed by eye.
88. **A blocked governing body was not replaced by summaries.**
    - usadance.org returned a JavaScript challenge, so USA Dance's 2019 couple-definition change is not used. The SafeSport Officer rests on the U.S. Center for SafeSport's own Code page and the USOPC affiliate list (which lists USA Dance as a Recognized Sport Organization, not an NGB). British Dance Council and Sport England figures were summary-only and dropped.
89. **Rules that disagree are shown side by side.**
    - WDSF (D.2.1.1: 'A couple consists of a male and a female partner'), NDCA (leader and follower 'without regard to the sex or gender of the dancer') and the Mundial ('cualquier nacionalidad y género') are each quoted in their own words on the same topic, with [Revision] tags, and no verdict.
90. **Statistics are thin, and §5 says so.**
    - 78 of 99 poles have no reliable statistic. No fetchable survey of consent practice, harassment reports or role balance was found; none was invented. Health findings carry their authors' own limits (Karkou: 'a paucity of high-quality studies'; Fong Yan: 'little experimental research').
91. **One Key-results mismatch was fixed on read-back.**
    - A Dunedin feedback quote had been attached to the free-floor pole of Line of Dance, where it did not support the pole; it was removed.

## Added after Quest

92. **Company voices were kept, but labelled.**
    - Tabletop RPGs are a commercial hobby, so publisher statements are often the primary texts. Policy statements (Wizards, Paizo) are quoted as statements; numbers and remarks that serve a company (Roll20's user count, StartPlaying's earnings, Hasbro's CEO on AI, Wyrmworks' 'first' braille claim, Wizards' own OGL survey) carry a claim label in the Key results and stat lines.
93. **Bot-checked help pages were read through a second fetch service, not summaries.**
    - Pathfinder Infinite and DriveThruRPG help pages blocked curl. They were read with WebFetch, the passages used were saved to the workspace, and they are marked 'via fetch'. Wizards' AI FAQ and the AL Organizer's Guide, seen only in search summaries, were not quoted.
94. **A Key-results line that undercut its own pole was moved.**
    - The X-Card notes that 'Some GMs… fear that the X-Card will limit their creativity' also rebut that fear, so they were moved from the 'talk instead of tools' pole to the 'use the X-Card' pole; the former now rests on care-ethics and discourse research (Spencer 2025; Bowman and Hugaas 2025).
95. **A dead official page was not reconstructed.**
    - Wizards' 2020 diversity statement now redirects to a store page and archive fetches failed, so representation topics rest on the 2022 Hadozee statement (through NME), Paizo's remaster post and scholarship (Cote and Saidel; Justice; Trammell and Garcia).
96. **Practice statistics remain absent.**
    - No fetchable survey measures how often tables use safety tools, fudge dice, pay GMs or play online. 82 of 98 poles say so plainly.

## Added after Voca

97. **Conflicting official texts are given side by side, not reconciled.**
    - On strikes, the ICJ majority (10–4) is quoted beside Judge Tomka's dissent, and UN News's note that the opinion leaves scope open.
    - On DEI, Executive Order 14173 and EEOC guidance are quoted beside the European Commission's diversity charters and Kalev, Dobbin and Kelly.
98. **Official texts were taken from authoritative copies when the primary site blocked fetches.**
    - EUR-Lex returned bot checks, so the 2003 and 2019 directives come from legislation.gov.uk's copies of the adopted texts, and the 2023 and 2024 directives from Commission and Parliament pages.
    - The FTC release comes from a copy at business.cch.com. Each copy is named in §6.
99. **A widely repeated figure was dropped because the verified source did not contain it.**
    - The well-known share of US jobs 'at risk' from Frey and Osborne is not in the abstract read online, so the work is cited only for its method.
100. **Registry errors were caught by DOI lookup.**
    - Three DOIs pointed to unrelated papers, and one title was wrong. They were corrected and re-verified.
    - One book with no matching record (Freeman and Medoff) was dropped. One article with no readable abstract (Moss-Pech 2021) was removed rather than cited unread.
101. **Weak Key results are named in §5.**
    - Kleiner and Krueger (licensing) are used as general support for degree requirements and university.
    - Jäger et al.'s null result on wages backs both board poles.


## Added after Tech

102. **A dedicated "no key text" marker replaces loose citations.**
    - 15 poles (for example *Nothing to hide, nothing to fear*, *Leave it to makers*, *Allow as a last resort*) are positions argued in public for which no fetched text states the position in its own words. Their Key results line says so, and §5 lists them, rather than borrowing a work that argues something adjacent.
103. **Fast-moving rules were rechecked at build time, and several had changed.**
    - The AI Act's high-risk dates moved (AI Omnibus, Regulation (EU) 2026/1744); the UK cancelled its national digital ID (21 July 2026); England's phone guidance became statutory (29 June 2026). Earlier search results or general knowledge would have been wrong on all three.
104. **Blocked primary sites were replaced by authoritative copies or by WebFetch, and named.**
    - hhs.gov, ofcom.org.uk, commonslibrary.parliament.uk and esafety.gov.au were read via fetch; the TAKE IT DOWN Act via a CRS-summary copy; the Los Angeles verdict via BBC because AP blocked. Each is marked in §6.
105. **Summary-only and unfetchable items were dropped.**
    - The EU child-abuse regulation's negotiating status, Access Now's shutdown counts, an eSafety follow-up count and a CCW conference number were not used.
106. **Registry problems were caught by lookup.**
    - Two DOIs pointed to the wrong records and were corrected. A law-review DOI did not resolve, so the SSRN record is cited. One article (Citron and Wittes 2017) could not be verified and was removed.
107. **Evidence on the most-argued question is shown as contested.**
    - Social media and teen mental health carries harm evidence (Twenge et al.; Braghieri et al.), small-effect evidence (Orben and Przybylski; Odgers) and the Surgeon General's precautionary wording, without ruling.

## Added after Polis

108. **A known contamination risk was handled in the open.**
    - The guide's worked example for this domain had been seen before the run. Polis avoids its structure (no state/market/commons topic, no party-platform archetype, no copied ratings) and says so in §1, §5 and PROVENANCE.
109. **Several courts and parliaments had moved since general knowledge would suggest.**
    - The US Supreme Court decided the IEEPA tariff case (Feb 2026), the Fed-governor case (Jun 2026) and birthright citizenship (Jun 2026); England and Wales rejected assisted dying (Sep 2026); the Courts and Tribunals Bill reached Lords third reading on the build day. Each is tagged [Revision] with its check date.
110. **Search summaries were used only to find pages, not as evidence.**
    - Status facts were confirmed on fetched article, court or Parliament API pages; figures that appeared only in summaries (homicide rates, arrest counts, tariff revenue) were dropped.
111. **Thin evidence is shown, not padded.**
    - 32 of 99 poles carry the "no key text" marker, and §5 lists the primary texts that were blocked on the day (for example the CRC's General Comment 24 and the Quebec Secession Reference) as follow-ups.
112. **Opponents without a central topic are kept on purpose.**
    - Six archetypes (for example the Disability-Rights Campaigner on assisted dying and the Israeli Security Hawk on Palestine) hold no topic at 80+ but give each sensitive topic a named opposing voice.

## Added after Sex

113. **A scope correction was applied in the middle of the build, not after it.**
    - The first draft followed my own brief (abortion, gender medicine, fertility) and passed validation. When the guide registry's authoritative entry ('Intimacy, eroticism, BDSM, and power exchange') arrived, the draft was reworked: 25 topics replaced, 16 kept, unused citations removed, and stale emblems deleted.
114. **Non-explicit by construction.**
    - Kink and power-exchange topics are framed as questions of ethics, law, evidence and community norms (consent as a defence, safety frameworks, coercive control, discrimination). No pole describes an act or technique.
115. **Evidence is thinner than in the policy skins, and the skin says so.**
    - 52 of 84 poles have no published key text in their own words. Most kink-community positions live in practice and advice books, not in official or peer-reviewed texts. No statistic is used.
116. **A fast-moving law was caught at build time.**
    - The Crime and Policing Act 2026 s.104 (pornography depicting strangulation) came into force on 6 November 2026; it was found by a status check and tagged [Revision].


## Flex paused (2026-12-02 05:06 CST) — contamination recorded

117. **Flex was started and then paused by the owner before any skin file was written.**
    - Under the coordinator's source ruling, four public docs pages were read (local copies under FlexCapades/site-tree/public_html/hosted/): quickstart.html, glossary.html and faq.html in full; guide.html in part (contents; Select profiles, Shared appetite, Blind Comparison, Stacks and the palimpsest, Circle Minus: the indaba, Scene Setter, Heat, Scribe 5.0, Scene Sentinel and GibberLink, Share and export, What the gate counts, colophon).
    - They showed no Flex topics, poles or archetypes. They did expose existing-skin content: archetype examples "a Sadist or a Rope Bunny" (Sexcapades), the Democratic Party platform as a dated stack with donkey/elephant emblems (Poliscapades), denominational creed stacks with Methodist cross-and-flame and Lutheran rose emblems (Forescapades); Sexcapades samples Adam Peasant, Eve Vale and BothInches; Questcapades' demo roster "Friday Knights"; Sexcapades' size (~400 topics, 18 categories, 44 subcategories) and example categories "Power exchange" and "Service & ritual"; one-line taglines for 18 skins.
    - All of these skins were finished before this exposure, so their content is unaffected; Flex, when resumed, is not blind about the app's features (by ruling) and must say so.
118. **A git log line exposed one existing Flex topic.**
    - `git log -5` (run to copy the commit author identity) showed an owner commit subject saying the existing Flex skin (prefix xfl) has a topic xfl0008 explaining Circle Minus, where "feud" was replaced by "disagreement", and that Forescapades xfo0118 has revelation/social-pressure poles. Later workers read author identity with `--author=Nole` only.
119. **Carried contamination note for Sage, Discourse and Meta-Indaba.**
    - The glossary and guide define the Indaba ("a meeting to talk and reach consensus", "not a debate") and Circle Minus as the app's disagreement view. Discourse and Meta-Indaba will be built after reading that wording and must record it; Sage was not touched by these pages beyond the guide's note that Scribe runs on the user's own AI keys.

## Added after Sage

120. **An AI system mapping views about AI models has a stake in the answers.**
    - Topics such as refusals, model character, ending abusive chats, retiring models and accepting correction touch the researcher's own kind. Mitigation: developer texts are labelled claims, sceptics (the Neurosymbolic Sceptic, the Alignment Pessimist, the Red-Teamer, the AI-Ethics Researcher) hold central or strong positions, and the skin takes no side. A human reviewer should still check these topics for tilt.
121. **Behaviour topics lean on two developers' documents.**
    - OpenAI's Model Spec and Anthropic's constitution are the clearest published texts on values, honesty and correction. Other developers' policies were not fetched; this is a gap, listed in §5.
122. **Most evidence is preprints and single experiments.**
    - 36 of 49 articles are arXiv preprints, and the striking figures (14% alignment faking, 85% persistence of deception, 36% accuracy drop) come from the authors' own test setups. §3 reports them as results of those setups, not as rates in ordinary use.
123. **arXiv verification went through DataCite.**
    - The arXiv API returned 403 on the build day; the verifier checked title, year and authors against DataCite's record of each arXiv DOI instead. This is the same metadata, from the DOI registrar.


## Added after Discourse

124. **Discourse was built after seeing the app's own framing of discussion.**
    - The Flex docs read earlier call the Indaba consensus-seeking and 'not a debate'. To avoid echoing it, debate is mapped as a contested format with central defenders (Agonist Political Theorist, Public Forum Debate Coach, Circuit Policy Debater), and the skin takes no view on whether public talk should aim at consensus. The Tannen 'argument culture' topic is standard in the literature but a reviewer should know the researcher had seen the app's wording.
125. **The Scribe template cannot say 'debate'.**
    - validate.py (following the guide) fails any scribe or sceneSetter containing 'debate', 'dialectic' or 'winner'. A Discourse skin has debate as a subject, so the scene setter had to say 'televised candidates' forum'. Recommendation: allow the word when it names a topic rather than a mode of the Scribe.
126. **Many norms have no citable text.**
    - 40 of 110 poles carry the 'no published key text' marker (civility as a duty, calling out, 'don't feed the trolls'); they are widely held but argued in essays and advice rather than codes or studies. 73 poles have no statistic.
127. **Anglophone bias.**
    - Five of six institutions are UK or US; non-Western rhetorical traditions (Confucian, nyāya, African oratory) are absent. Listed in §5 as a real gap.


## Added after Meta-Indaba

128. **Meta-Indaba was built after two exposures to the app's framing.**
    - The Flex docs call the Indaba 'a meeting to talk and reach consensus' and 'not a debate'; an inbox entry revealed that production Meta-Indaba's 'Shared possibilities' cluster is reframed onto the Foundation's 'cultivation of shared possibilities'. Guard: no 'shared possibilities' topic, category or pole; majority by default, no blocks, 'it breeds groupthink', 'no agreement can be legitimate' and 'too many meetings' are held at 76–84. Residual risk: emphasis on consensus questions follows the registry line and may also reflect the exposures.
129. **The COP21 indaba rests on reported text.**
    - ENB and Reuters blocked direct fetch; their passages were read from search-index text, saved by hand and marked as reported. The Reuters line on who sits at an indaba is a delegate's reported paraphrase, not a rule text.
130. **Traditions are thin on primary text.**
    - No fetchable primary text on lekgotla procedure was found, and the Makwanyane judgment (ubuntu) was blocked. Ubuntu rests on the 1993 postamble and Metz 2007; the Traditional Council Elder and South African Reconciliation Veteran are types, not spokespeople.
131. **Most poles have no statistic.**
    - 75 of 87 poles have no reliable statistic and 32 have no published key text; meeting norms are written as rules and guides more than measured.


## Added after the 2026-12-02 fixes

132. **Clawdia's review entry was read (05:37 CST, 2026-12-02).**
    - Entry CLAWDIA-2026-12-02-NOLE-001 in FlexCapades docs/collaboration/INBOX/Grok.md relayed four owner rulings. Reading it disclosed three production details: production Nous's centre of gravity (Michael Levin's work: basal cognition, bioelectric patterning, diverse intelligences); that production Dance and Quest store two-sided topics in give/receive form; and that production Sex has a positions category. It also gave the house tie rule (first-declared pole wins) and a count of 37 differing intensity values across 8 skins.
133. **The Nous redo and the Sex positions category are directed corrections, not blind work.**
    - Both follow the owner's approval at 05:38 CST. No production skin file was opened; topics, poles, archetypes and ratings were designed from the run's own reading of primary sources. Their direction, though, came from the disclosed production content. Each skin's §1 says so.
134. **Tie rule changed to first-declared.**
    - On an exact tie at the maximum |value|, the first-declared pole now wins, replacing "positive wins" (item 3). Rebuilding changed 37 intensity values across 8 skins (dharma 2, fast 3, fores 19, polis 2, quanta 2, sex 1, tech 4, theori 4), the same count the reviewer gave. Only intensity fields changed.
135. **Dance and Quest give/receive not done.**
    - No give/receive format is defined in the builder, the validator or the three guides, so no shape was guessed. A proposed shape is in FIXES-2026-12-02.md, pending the owner's ruling.
136. **Stale boundary notes.**
    - Sage, Voca, Philos, Dharma and Tech §1 boundary notes still name Nous topics that the redo dropped. They were left unedited (FIXES-2026-12-02.md).


## Added after Flex

137. **Flex is not fully blind, and says so.**
    - Built last under the owner's order allowing everything except the Flex skin files. The app's docs were read and shaped the topic list; the earlier commit-subject incident (118) exposed one production topic. Recorded in §1, §5 and PROVENANCE. No production Flex JSON, samples, bibliography or earlier Flex reconstruction was opened; no repo-wide search was run. Overlap with production Flex on documented features should be expected and would not show independent convergence.
138. **Circle Minus left out on purpose.**
    - To avoid echoing the exposed production topic, the skin has no topic on how the app presents disagreement between profiles. This is a known coverage gap.
139. **Sensitive topics are not all two-sided in published text.**
    - Of 10 sensitive topics, 5 quote both sides in their own words; on the other 5 one side has no published text this run could find (marked). The intimacy-coordinator carry rests on an actor's reported remarks (Variety, 2022) as the only published wording against required coordinators.
140. **The app's own docs are quoted as claims.**
    - 13 short passages from the docs are used as key results for the app's current choices, labelled as the app's claims. They are not evidence that those choices are right.
141. **Commission text not read by this worker.**
    - The commission file listed in the brief was not present in the attachments folder; work followed notes/03 and the parent's brief.


## Final QA, 2026-12-02 (final summary)

142. **The commission path was wrong, and the commission was never read.**
    - The attachments folder named in the briefs is empty. The store path does not exist.
    - No worker in this run read the commission text. Every skin followed the parent's briefs and notes/03.
    - notes/03 now records this. It corrects the Flex worker's note ("not in the attachments folder").
143. **Fast's thin categories were filled with honest evidence.**
    - Three topics were added (§3.43–3.45). §3.43 has no statistic; its texts are an ethics argument and a care-order proposal.
    - §3.44 rests on a ten-person pilot and on the lean-mass finding from TREAT's in-person cohort (ages 18–64).
    - §3.45 has no outcome trial for people without diabetes.
    - These limits are written into Fast §5.
144. **Stale Nous pointers fixed.**
    - Sage, Voca, Philos (§1 and §5), Dharma (§1 and §5) and Tech (§1 and §5) now name current Nous topics, or say a subject was dropped in the redo and no skin holds it.
    - Fores, Lingua, Aesth and Bio point only to subjects Nous still holds, so they were left alone. Sex's note had already been corrected.
145. **Six orphan emblems removed.**
    - nou-biological-psychiatrist, nou-classification-committee, nou-critical-psychiatry, nou-neurodiversity-advocate, nou-neurolaw-scholar and nou-neurotech-entrepreneur (.svg).
    - Nothing in the run folder referenced them, and a rebuild does not recreate them. 540 emblems remain, one per archetype.
146. **Duplicate title removed.**
    - Nous *Independent Replication* (nous0028) is now *Replicating the Bioelectric Findings*, distinct from Experi *Independent Replication*.
    - The cross-skin check now finds 0 exact duplicate titles among 1,078 topics.
147. **Bio cap edge case.**
    - The Population Geneticist rated *Standard synthesis suffices* (bio0001) at exactly 80. That made it an 80+ holder on 4 topics, although its designated central topics were 3.
    - The value was lowered to 78. Two values in that profile changed (advocacy and receptivity); nothing else changed.
148. **Cap and institutions not met by the five earliest skins.**
    - Chem, Theori, Quanta, Experi and Simul predate ruling 15 (cap 3), and Chem and Theori predate ruling 5 (institutions). Their 80+ holders reach up to 17 topics.
    - Left as an open item: fixing them means re-authoring their matrices.
149. **Quote re-check found 1 real fault, now fixed.**
    - The Al-Azhar 2002 fatwa quote (Fores) left out a transliterated parenthetical without marking it; it now shows "…".
    - Every other flag was a text-extraction artefact, a report title, or a source blocked today and confirmed another way.
    - 6 spans remain unconfirmable by script today: Philos 4, Fores 1, Fast 1 (Pew).
150. **A source URL had moved.**
    - The GOARCH fasting article is at /-/when-you-fast. The URL in fast-work/urls.txt (/-/fasting) now returns 404, and goarch.org blocks scripts.
    - The quotes were confirmed from a search-index copy of the article.
151. **Boundary overlaps left for the owner.**
    - The Nous redo overlaps Bio, and there are a few near-overlaps elsewhere, listed under Open items. None is an exact duplicate.
152. **Flex exposure file.**
    - tools/skins/flex/EXPOSURE-AND-PLAN.md was already committed with the Flex skin, before this pass.
    - Final QA did not change it.

| Skin | Mode | Topics | Archetypes | Institutional | Citations verified | Quote check (re-run in final QA, 2026-12-02) | Blind status |
|---|---|---|---|---|---|---|---|
| Chem | stance | 42 | 17 | 3 (IUPAC, REACH/ECHA, OPCW; added in the 2026-12-02 rules retrofit) | No registry (before the Philos rule); every statistic re-verified online, 3 corrected; retrofit works: 2 of 2 verified by script. | No scripted check (no official-text quotes); retrofit: 11 official-text spans, 0 misses. | Blind; post-hoc rules retrofit 2026-12-02 (cap 3, institutions), not blind-compromising |
| Theori | stance | 42 | 17 | 3 (IMU, Clay Mathematics Institute, England's DfE; added in the 2026-12-02 rules retrofit) | No registry; statistics checked online; retrofit works: 2 of 2 verified by script. | No scripted check; retrofit: 8 official-text spans, 0 misses. | Blind; post-hoc rules retrofit 2026-12-02 (cap 3, institutions), not blind-compromising |
| Quanta | stance | 42 | 17 | 2 | 26 key-results works spot-checked online; retrofit works: 2 of 2 verified by script. | No scripted check | Blind; post-hoc rules retrofit 2026-12-02 (cap 3), not blind-compromising |
| Experi | stance | 42 | 18 | 3 (IAU CPS added in the 2026-12-02 rules retrofit) | 20 spot-checked | No scripted check; retrofit: 2 official-text spans, 0 misses. | Blind; post-hoc rules retrofit 2026-12-02 (cap 3, institutions), not blind-compromising |
| Simul | stance | 42 | 18 | 3 | 21 spot-checked | No scripted check | Blind; post-hoc rules retrofit 2026-12-02 (cap 3), not blind-compromising |
| Matter | stance | 42 | 15 | 5 | 22 spot-checked | No scripted check | Blind |
| Praxi | stance | 42 | 15 | 3 | 25 spot-checked | No scripted check | Blind |
| Bio | stance | 42 | 15 | 3 | 22 spot-checked | No scripted check | Blind |
| Aesth | stance | 42 | 19 | 4 | 36 spot-checked | No scripted check | Blind |
| Lingua | stance | 42 | 17 | 4 | 46 spot-checked | No scripted check | Blind |
| Nous | stance | 44 | 24 | 4 | 43 new works by script (43/43); 58 kept works re-verified (57 script, 1 by hand) | 21 spans, 0 misses | **Directed correction, not blind** (Levin redo, owner order) |
| Philos | stance | 45 | 18 | 3 | 209 registry entries, all verified (script or by hand) | 16 quoted spans: 6 re-confirmed; 6 are report titles; 4 not re-confirmable today (UN Declaration on Future Generations, the French philosophy programme ×2, Goodwin and Darley) | Blind |
| Dharma | stance | 42 | 20 | 4 | 124 (111 script, 13 by hand) | 32 spans: all confirmed (Sri Lanka Art. 9 by eye: margin text in the PDF) | Blind |
| Fores | stance | 42 | 24 | 4 | 119 (109 script, 10 by hand) | 125 spans: all confirmed except 1 (Bahá'í International Community, not re-fetched); 1 unmarked omission fixed (Al-Azhar fatwa, now shows "…"); 1 report title | Blind |
| Fast | activity | 45 | 26 | 6 | 59 (57 script, 2 by hand) | 56 spans in older topics: all confirmed except the Pew 2012 Ramadan figure (Pew blocks direct fetch; read through the search index at build time); 23 spans in the 3 new topics, 0 misses | Blind (final-QA additions used only this run's files and the open web) |
| Dance | activity | 42 | 27 | 5 | 24 (20 script, 4 by hand) | 2 flagged, both text-extraction artefacts (PDF line numbers, a hyphen break), wording confirmed | Blind; give/receive format pending |
| Quest | activity | 44 | 27 | 3 | 25 (all script) | 2 flagged, both extraction artefacts (two-column PDF, spacing), wording confirmed | Blind; give/receive format pending |
| Voca | stance | 44 | 27 | 3 | 44 (all script) | 0 misses | Blind |
| Tech | stance | 44 | 30 | 5 | 47 (45 script, 2 by hand) | 0 misses | Blind |
| Polis | stance | 44 | 35 | 7 | 33 (all script) | 54 spans, 0 misses | Blind; the guide's worked politics example was seen before the run (audit 108; notes/00 item 3) |
| Sex | stance | 47 | 25 | 3 | 39 (29 + 10 for positions) | 20 spans + 7 positions spans: 0 real misses (2 flags are positions quotes whose source file is stored with the positions work) | Blind core; scope reworked mid-build (audit 113); **positions category is a directed correction, not blind** |
| Sage | stance | 44 | 30 | 5 | 56 (36 DataCite, 13 Crossref, 7 books incl. 1 by hand) | 76 spans, 0 misses | Blind, with the carried Flex-doc exposure note (audit 119) |
| Discourse | stance | 44 | 30 | 6 | 48 (all script) | 69 spans, 0 misses | Blind, with exposure to the app's Indaba wording (audit 124) |
| Meta-Indaba | stance | 41 | 26 | 6 | 31 (all script) | 39 spans, 0 misses | Blind, with two exposures to the app's framing (audit 128) |
| Flex | stance | 46 | 30 | 7 | 40 (39 script, 1 by hand) | 69 spans, 0 misses | **Not fully blind** by owner order (audit 117–119, 137–138) |
| **Total** | 22 stance, 3 activity | **1,078** | **567** | **104** | | | |

**Blind status.** See PROVENANCE, final summary. Directed or not fully blind: Nous (Levin redo), the Sex positions category, and Flex. Earlier exposures: notes/00 items 1–6 and audit 108, 117–119, 124, 128, 133, 137–138.

**Open items.** These are listed in full in PROVENANCE and METHODOLOGY, final summary:
- Dance and Quest give/receive is pending the owner.
- The cap of 3 and the institutional rule are not met by the five earliest skins.
- Nous overlaps Bio.
- Topics dropped from Nous are held by no skin.
- 6 quotes could not be re-confirmed by script.
- The commission text has not been read.
- The compare phase needs authorisation.

## Added after the Dance/Quest give/receive step (2026-12-02, ~09:05 CST)
153. **Dance and Quest give/receive done, after the freeze, on an owner decision.** 6 directional topics each (Dance §3.43–3.48, Quest §3.45–3.50), appended so no existing id or section number moved. The shape follows AGENTS.md "Directional pair" (`type: "give_receive"`, `give_label`, `receive_label`; ratings `{"give": v, "receive": v}`), not the nested-intensity form of proposal A, which no format document defines. The freeze copies are in `frozen-da15f36/` (byte copies of the da15f36 versions). See PROVENANCE, "Added 2026-12-02 (~09:05 CST)".
154. **Validation.** `tools/validate.py dance` and `quest` both: all checks PASS, 0 FAIL, including the new check "give_receive topics: no widget key, 2 hovertip flanks" (6 topics each). Dance 48 topics, 111 poles/flanks; Quest 50 topics, 110. Unheld flanks 0; central cap of 3 holds. Quote check on the new texts: 0 new misses (the 2 earlier artefact flags in each skin remain).
155. **New evidence is thin.** Dance: 11 of 12 new flanks have *No reliable statistic found* (one rule fact, WSDC). Quest: 8 of 12 say none; the four figures are a 2024 survey (read via a search excerpt, full text not fetchable), a blog's secondary reading of old surveys, an organiser's observation (Pathfinder) and a company earnings claim (StartPlaying). The lifts topic rests on one dancer's guideline page. Ratings are illustrative.
156. **Not blind-compromising, but not blind either.** The *shape* is the owner's; the content was built from this run's own files and the open web. The format documents (AGENTS.md, BRIEFING_HYPERMAP_TYPES.md, the two Flex spec files) were read for the format only. Any comparison with the production Dance and Quest skins should treat the directional topics as post-freeze, owner-shaped additions.
157. **Intensity per flank.** The owner phrase "each with its own poles and intensity" was read in the substance of AGENTS.md: two flanks, each a −100…100 value whose magnitude is its intensity. If production stores a separate `intensity` per flank, `build.py` needs one line and `validate.py` one check; flagged for the owner.
158. **Concurrent edits.** Another worker's Chem and Theori retrofit (owner-approved) was in progress in the same folder during this step; it was left alone. The generic `build.py` and `validate.py` changes here do not alter their output.

## Post-hoc rules retrofit of the five earliest skins (2026-12-02, owner-approved at 8:51 AM CST)

159. **What changed.** Chem, Theori, Quanta, Experi and Simul were built on 2026-12-01, before ruling 15 (no archetype is a central 80+ holder on more than 3 topics) and before the two-institution rule. The owner approved bringing them up to the standing rules. All five now meet the cap, every topic has at least one central holder, and each skin has at least 2 institutional archetypes. Topics and poles are unchanged.
160. **Old and new maximum central counts.** Chem 17 → 3 (The Precautionary Regulator); Theori 17 → 3 (The Platonist); Quanta 11 → 3 (The Contrarian Critic); Experi 9 → 3 (The Tabletop Precision Physicist); Simul 10 → 3 (The Weapons-Lab Simulation Scientist). Topics with no central holder before: Chem 8, Theori 2, Quanta 7, Experi 10, Simul 3; now 0 in each.
161. **Method, and why the ratings moved.** Each original archetype keeps 80+ only on the holdings its own profile ("Why") names as defining. Its other 80+ values were lowered by new = min(78, old − 8): still strong holdings (56+), no longer defining ones. Openness is unchanged, so receptivity moves in proportion. Ten values were raised to 80 (one, Chem's Philosopher on molecular shape, to 85) where a profile already named a holding but rated it 60–75 (Chem 2, Quanta 2, Experi 4, Simul 2). Every change, with its reason, is in tools/skins/<skin>/RETROFIT-2026-12-02.md (253 changed topic profiles in all: Chem 52, Theori 96, Quanta 40, Experi 38, Simul 27).
162. **Archetypes added (27).** Chem +7 (The Structural Realist, The IUPAC Terminology Officer, The REACH Agency Official, The OPCW Ethics Officer, The Electrochemical Energy Engineer, The Sufficiency Campaigner, The Battery-Minerals Engineer); Theori +6 (The Ethnomathematician, The Ethics-in-Mathematics Advocate, The IMU Prize Committee Officer, The Clay Institute Prize Officer, The National Curriculum Official, The Working Research Mathematician); Quanta +5 (The Philosopher of Cosmology, The Philosopher of Physics, The Survey Astronomer, The Supersymmetry Phenomenologist, The Machine-Learning Physicist); Experi +5 (The Standard-Model Theorist, The Open-Data Steward, The Industry Physicist, The IAU Dark-Sky Officer, The Accelerator Physicist); Simul +4 (The GPU Performance Engineer, The Reproducibility Editor, The AI-for-Science Founder, The Computational Physics Educator). 27 emblems were drawn in the same line-art style.
163. **Institutional voices (7 new).** IUPAC, REACH/ECHA and OPCW (Chem); IMU, Clay Mathematics Institute and England's Department for Education (Theori); IAU CPS (Experi). Each is grounded in an official page or legal text fetched on 2026-12-02 and labelled as an organisation, legal-text or treaty claim. Quoted spans were checked by script against the saved texts: Chem 11, Theori 8, Experi 2; 0 misses (RETROFIT-quotecheck.txt in each skin's tools folder). EUR-Lex and ECHA blocked scripted fetches, so REACH is quoted from legislation.gov.uk's copy of the EU text, and ECHA's PFAS pages were not used.
164. **Citations.** Six works named in new profiles were verified online by script (RETROFIT-cites-verified.json): Bader 1990 and Scerri (Crossref; the record found is the 2019 2nd edition, so the text now says "2007, 2nd ed. 2019"), Thurston 1994 and D'Ambrosio 2006 (Crossref), Albert 2000 and Merritt 2020 (Open Library). No new statistics were added.
165. **Unheld poles.** Chem 9 → 2 (still unheld: *Open, commercial*, *Subscription, commercial*); Theori 6 → 1 (*Preferences and choices*); Quanta 4 → 1 (*Individual choices*); Experi 4 → 4 (unchanged); Simul 1 → 1 (*Unfit*). All still-unheld poles are named in §5, and §5 now says which earlier-unheld poles the new voices hold.
166. **Weak spots.** The new voices add no new statistics or Key results, so their 80+ holdings rest on each skin's existing §3 evidence. Several institutional voices rest on a single official page, and all seven are Western or global bodies headquartered in the West. Ten raises (60–75 → 80–85) are judgement calls justified by the archetypes' own profiles. Quanta and Simul's existing institutional voices remain generic (not tied to a named body's texts).
167. **Blind status.** Not blind-compromising. The retrofit used only this run's own files, the three guides already read, and official texts fetched from the open web. No production skin JSON, no earlier reconstruction and no comparison file was opened. Note for the compare phase: comparison and synthesis files for these five skins were committed by another worker in the same folder at about 9:11–9:12 AM CST, during this retrofit; they describe the pre-retrofit archetype sets and were not opened or changed here.
168. **Summary table.** Archetypes 540 → 567; institutional 97 → 104. The topic total (1,078) was not changed by this retrofit; the Dance and Quest JSONs now hold 48 and 50 topics after the separate give/receive step, which that step's owner should reflect in the table.

## Give/receive shape correction (2026-12-02, ~09:55 CST, owner via CLAWDIA-2026-12-02-NOLE-003)
169. **Shape corrected to the owner's confirmed form.** Directional topics carry give/receive as keys, `give_label`/`receive_label` on the topic, and one scalar per flank (`{"give": v, "receive": v}`). They have no poles, no separate intensity and now no hovertip, because dbdb722's hovertip held a flank `poles` array. Ratings and content are unchanged. Items 154 (its "2 hovertip flanks" check) and 157 (the open intensity question) are superseded; 157 is resolved as "no separate intensity field".
170. **Validation.** `tools/validate.py dance` and `quest`: 0 FAIL with the tightened check "give_receive topics: no widget/poles/hovertip/intensity keys". All 25 run01 skins re-validate at 0 FAIL.
