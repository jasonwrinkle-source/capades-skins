# Theori skin metadata and fixed research sections
META = dict(name="Theoricapades", skin="theoricapades", file_prefix="theori", id_prefix="thr", date="2026", title="Theoricapades",
 domain="pure and theoretical mathematics — its nature, foundations, proofs and practice",
 meter="conviction",
 about="A map of the live disagreements in pure mathematics: what mathematical objects are, which foundations and axioms to accept, what a proof is for, how mathematics is best done, what machines change, how the profession should run, and how mathematics should be learned. Rate your conviction and meet people who see mathematics differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01 unless marked otherwise in §6.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed indaba among the stances recorded on this map of mathematics: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the conviction with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, and say plainly when no reliable statistic exists — in much of this domain the backing is argument and theorem, not numbers.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what argument, theorem or evidence would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey for working mathematicians: state each position precisely, cite the theorems and texts it rests on, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real mathematical occasion — a seminar after a disputed talk, a refereeing meeting, a proof-assistant sprint or a school curriculum panel — chosen to fit the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete theorem, proof or decision at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Pure and theoretical mathematics: the study of number, structure, space and proof for their own sake — together with the philosophy, foundations, practice, institutions and teaching that surround it.

**Meter.** *Conviction*: how firmly a holder stands for or against each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that mathematicians, logicians, philosophers of mathematics or educators actually hold and argue for. Theorems are not positions (no one 'holds' that there are infinitely many primes); what theorems mean, which axioms to accept, and how to do and teach mathematics are.

**Stance of the skin.** Mathematics seen from the working mathematician's desk: its disputes about existence, foundations, proof, practice, machines, profession and learning are mapped evenly, without presupposing Platonism, formalism or any one foundation.
"""
S5 = '## §5 Gap analysis\n\n- **Positions without an archetype (computed: no archetype at 56+).** *Refereed publication* (When Is a Proof Accepted), *Tools, not authors* (Credit for Machine Contributions), *Traditional journals* (Publishing), *Drop* (Fields Medal Age Limit), *Preferences and choices* (Gender Gap) and *Distorting* (Competitions). These are institutional and social positions; the archetypes are mostly defined by philosophy and method. A journal editor or society-officer archetype, a competition critic, and a sceptic of structural explanations of the gender gap would fill them.\n- **Thin topics.** Statistics are scarce by nature here: of 88 poles, 76 carry "No reliable statistic found." — the philosophical and foundational topics (§3.1–§3.14) rest on theorems and arguments, not numbers, apart from the PhilPapers survey. Credit for Machine Contributions and Training for the AI Era are new questions with little literature. Large Cardinals and Consistency of Foundations are specialist; most raters will hold weak views.\n- **Deliberately left out.** Disputes internal to particular fields (e.g. which approach to the Langlands programme), applied and computational mathematics (they belong to the Praxi skin), the philosophy of probability and statistics, mathematical physics questions (Quanta), and named-person priority disputes. A survey of working mathematicians\' (as opposed to philosophers\') views on Platonism would strengthen §3.1; none reliable was found.\n- **Method limits.** Open web sources only. All §3 statistics were re-checked online on 2026-12-01; textual groundings listed in §6 were not re-opened.\n'
S6 = """## §6 Sources

Statistics (all ✓ re-checked online 2026-12-01 during writing):
- ✓ PhilPapers Survey 2020, "Abstract objects: Platonism or nominalism?" (survey2020.philpeople.org, N = 1,639). (§3.1)
- ✓ Mathlib statistics page (mathlib.org/mathlib_stats.html), definitions/theorems/contributors counts, read 2026-12-01. (§3.17)
- ✓ Oliveira e Silva, T., Herzog, S. & Pardi, S. "Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18." *Math. Comp.* 83 (2014). (§3.18)
- ✓ Platt, D. & Trudgian, T. "The Riemann hypothesis is true up to 3·10^12." *Bull. London Math. Soc.* 53 (2021). (§3.18)
- ✓ Erdős Number Project (J. Grossman, Oakland University), Erdős co-author data. (§3.26)
- ✓ Cranshaw, J. & Kittur, A. "The Polymath Project: Lessons from a successful online collaboration in mathematics." CHI 2011. (§3.26)
- ✓ Google DeepMind, "AI achieves silver-medal standard solving IMO problems" (25 July 2024) and "Advanced version of Gemini with Deep Think officially achieves gold-medal standard at the IMO" (21 July 2025). (§3.28)
- ✓ The Cost of Knowledge (signatory count as of August 2025, via Wikipedia summary of thecostofknowledge.com); Heyman, T., Moors, P. & Storms, G. "On the Cost of Knowledge: Evaluating the boycott against Elsevier." *Front. Res. Metr. Anal.* 1 (2016). (§3.32)
- ✓ NSA public statements describing itself as the largest US employer of mathematicians (NSA LinkedIn/press materials). (§3.35)
- ✓ American Mathematical Society, Annual Survey, *New Doctorate Recipients 2017–2018*. (§3.36)
- ✓ Sisk, V. F. et al. "To what extent and under which circumstances are growth mind-sets important to academic achievement? Two meta-analyses." *Psychol. Sci.* 29 (2018). (§3.38)
- ✓ Ellington, A. J. "A meta-analysis of the effects of calculators on students' achievement and attitude levels in precollege mathematics classes." *J. Res. Math. Educ.* 34 (2003). (§3.40)
- ✓ OECD, *Does Math Make You Anxious?* PISA in Focus 48 (2015), from PISA 2012. (§3.42)

Event and fact references re-checked 2026-12-01: Gonthier's Coq proof of the four-colour theorem (2005); Flyspeck formal proof of the Kepler conjecture (completed August 2014; *Forum Math. Pi* 2017); completion of the Liquid Tensor Experiment (Lean community blog, 14 July 2022).

Groundings for reasons (texts and traditions drawn on, not re-opened this run): Gödel (1931; 1938/1940; "What is Cantor's continuum problem?" 1947); Cohen (1963); Cantor; Hilbert, "On the infinite" (1925); Brouwer; Bishop, *Foundations of Constructive Analysis* (1967); Dummett, *Elements of Intuitionism* (1977); Quine and Putnam on indispensability; Benacerraf, "Mathematical truth" (1973); Field, *Science Without Numbers* (1980); Shapiro, *Philosophy of Mathematics: Structure and Ontology* (1997); Resnik (1997); Maddy, *Defending the Axioms* (2011); Hamkins, "The set-theoretic multiverse" (2012); Kunen (1971); Banach & Tarski (1924); Russell (1901/1903); Lawvere, ETCS (1964); *Homotopy Type Theory* (2013); Wigner (1960); Hamming (1980); Lakoff & Núñez, *Where Mathematics Comes From* (2000); Freudenthal, *Lincos* (1960); Hardy, *A Mathematician's Apology* (1940); Appel & Haken (1976); Tymoczko (1979); Jaffe & Quinn (1993); Thurston, "On proof and progress in mathematics" (1994); Gowers, "The two cultures of mathematics" (2000); Grothendieck, *Récoltes et Semailles*; Aigner & Ziegler, *Proofs from THE BOOK*; Mochizuki (2012; PRIMS 2021); Scholze & Stix (2018); Voevodsky, IAS lecture (2010); Leslie, Cimpian et al., *Science* 347 (2015); Curry–Howard correspondence; Cambridge Ethics in Mathematics Project.
"""
SHAPES = {
 "thr-platonist":'<path d="M8 50h48M14 50V22M26 50V22M38 50V22M50 50V22M8 22l24-14 24 14z" fill="none"/>',
 "thr-formalist":'<path d="M10 14h44M10 26h30M10 38h44M10 50h22" fill="none"/>',
 "thr-constructivist":'<path d="M12 52h40M18 52V40h28v12M24 40V28h16v12M28 28V16h8v12" fill="none"/>',
 "thr-structuralist":'<circle cx="14" cy="14" r="4"/><circle cx="50" cy="14" r="4"/><circle cx="14" cy="50" r="4"/><circle cx="50" cy="50" r="4"/><path d="M18 14h28M14 18v28M50 18v28M18 50h28" fill="none"/>',
 "thr-formalizer":'<rect x="10" y="10" width="44" height="44" rx="4" fill="none"/><path d="M20 33l8 8 16-18" fill="none"/>',
 "thr-problem-solver":'<path d="M10 10h20v14a6 6 0 1 1 0 12v18H10zM34 10h20v44H34V36a6 6 0 1 0 0-12z" fill="none"/>',
 "thr-aesthete":'<path d="M32 6l7 16 18 2-13 12 4 18-16-9-16 9 4-18L7 24l18-2z" fill="none"/>',
 "thr-pragmatist":'<path d="M12 52L52 12M40 12h12v12M12 40l8 8M22 30l8 8M32 20l8 8" fill="none"/>',
 "thr-finitist":'<circle cx="14" cy="32" r="4"/><circle cx="28" cy="32" r="4"/><circle cx="42" cy="32" r="4"/><path d="M52 22v20" fill="none"/>',
 "thr-educator":'<path d="M4 24l28-14 28 14-28 14zM14 30v12c10 8 26 8 36 0V30" fill="none"/>',
 "thr-ai-optimist":'<rect x="14" y="20" width="36" height="28" rx="4" fill="none"/><path d="M24 34h4M36 34h4M32 20V10M24 42h16" fill="none"/>',
}
GLYPH_EXTRA = {
 "venn":"M9 12m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0M15 12m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0",
 "compass":"M12 3v3M12 6l-6 15M12 6l6 15M8 15h8",
 "question":"M8 8a4 4 0 1 1 6 3c-1 1-2 2-2 4M12 19v1",
 "infinity":"M12 12c-2-3-6-4-8-2s0 6 3 5 3-2 5-3 3-4 6-5 5 3 3 5-6 1-8-2",
 "lambda":"M7 4l10 16M12 11l-5 9",
 "split":"M12 3v7M12 10l-7 10M12 10l7 10",
 "tower":"M8 21h8M9 21V9h6v12M10 9V5h4v4",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "qed":"M6 6h12v12H6z",
 "check":"M4 12l5 5L20 6",
 "dots":"M5 12h.1M9 12h.1M13 12h.1M17 12h.1M21 12h.1",
 "people":"M8 8a3 3 0 1 0 0.1 0M16 8a3 3 0 1 0 0.1 0M3 20c0-4 3-6 5-6s5 2 5 6M11 20c0-4 3-6 5-6s5 2 5 6",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "medal":"M12 15m-5 0a5 5 0 1 0 10 0a5 5 0 1 0-10 0M8 3l4 7 4-7",
 "brain":"M12 4c-4 0-7 3-7 7 0 3 2 5 4 6v3h6v-3c2-1 4-3 4-6 0-4-3-7-7-7zM12 4v13",
}

# ---- Post-hoc rules retrofit, owner-approved 2026-12-02 08:51 CST (see RETROFIT-2026-12-02.md) ----
S1 += """
**Post-hoc rules retrofit (2026-12-02, owner-approved at 8:51 AM CST).** This skin was built before two standing rules: no archetype is a central (80+) holder on more than 3 topics, and each skin has at least 2 institutional archetypes. The retrofit applied them. It supersedes any spread or institution statement above.
- The old maximum was 17 central topics for one archetype (The Platonist); the new maximum is 3, and every topic keeps at least one central holder. Spread: 13 archetypes on 3 topics, 3 on 2, 1 on 1.
- Six archetypes were added (17 in all): The Ethnomathematician, The Ethics-in-Mathematics Advocate, The Working Research Mathematician, and three institutional voices grounded in official texts — The IMU Prize Committee Officer (International Mathematical Union), The Clay Institute Prize Officer (Clay Mathematics Institute) and The National Curriculum Official (Department for Education, England). Their official-text quotes are organisation claims and were checked by script against the fetched pages.
- Original archetypes keep 80+ only on the holdings their own profiles name as defining; other 80+ values were lowered by new = min(78, old − 8), so each stays held (56+). Every change and its reason is listed in tools/skins/theori/RETROFIT-2026-12-02.md.
- Topics and poles are unchanged. This is not blind-compromising: only this run's own files, the guides already read, and official texts fetched from the open web were used; no production skin content and no earlier reconstruction was consulted.
"""
S5 += """
- **Post-hoc rules retrofit (2026-12-02, owner-approved at 8:51 AM CST).** Cap now met (old maximum 17, new maximum 3; spread 13×3, 3×2, 1×1); 3 institutional archetypes (IMU, Clay Mathematics Institute, England's Department for Education). The new archetypes now hold five poles the first bullet lists as unheld: *Refereed publication* (Clay Institute Prize Officer, 85), *Traditional journals* (Clay, 60), *Drop* (Working Research Mathematician, 70), *Tools, not authors* (Working Research Mathematician, 60), *Distorting* (Ethnomathematician, 60). Still unheld: *Preferences and choices* (Gender Gap) — no voice here argues it, and inventing one to fill the slot would not be honest research. Weak spots: the three institutional voices are Western (UK, US-founded CMI, IMU in Berlin) and each rests on one official page; the IMU voice holds only one topic centrally; the curriculum voice speaks for England only. Not blind-compromising; no production content consulted.
"""
S6 += """
Post-hoc rules retrofit (2026-12-02) — official texts behind the three institutional archetypes (quoted spans checked by script, 0 misses; saved copies in the work folder):
- ✓ International Mathematical Union, "Fields Medal". https://www.mathunion.org/imu-awards/fields-medal (organisation claim)
- ✓ Clay Mathematics Institute, "Rules for the Millennium Prizes". https://www.claymath.org/millennium-problems/rules/ (organisation claim)
- ✓ Department for Education, "National curriculum in England: mathematics programmes of study". https://www.gov.uk/government/publications/national-curriculum-in-england-mathematics-programmes-of-study/national-curriculum-in-england-mathematics-programmes-of-study (organisation claim)
- ✓ Works named in new archetype profiles, verified by script: Thurston, "On proof and progress in mathematics", *Bull. AMS* 30 (1994) (Crossref); D'Ambrosio, *Ethnomathematics: Link between Traditions and Modernity* (2006) (Crossref 10.1163/9789460911415).
"""
SHAPES.update({
 "thr-ethno":'<circle cx="32" cy="32" r="24" fill="none"/><path d="M8 32h48M32 8c-10 8-10 40 0 48M32 8c10 8 10 40 0 48" fill="none"/>',
 "thr-ethics":'<path d="M32 10v44M16 54h32M12 18h40" fill="none"/><path d="M12 18l-6 16h12zM52 18l-6 16h12z" fill="none"/>',
 "thr-imu":'<circle cx="32" cy="38" r="16" fill="none"/><path d="M24 8l8 14 8-14" fill="none"/><path d="M26 38h12M32 32v12" fill="none"/>',
 "thr-clay":'<path d="M14 10h28l8 8v36H14z" fill="none"/><path d="M42 10v8h8M20 30h22M20 38h22M20 46h14" fill="none"/>',
 "thr-curriculum":'<path d="M10 52V22l22-12 22 12v30z" fill="none"/><path d="M22 52V34h20v18M10 22h44" fill="none"/>',
 "thr-researcher":'<circle cx="26" cy="26" r="14" fill="none"/><path d="M36 36l18 18" fill="none"/><path d="M20 26h12M26 20v12" fill="none"/>',
})
