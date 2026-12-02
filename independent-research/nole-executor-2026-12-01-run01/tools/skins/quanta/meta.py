# Quanta skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-01)
META = dict(name="Quantacapades", skin="quantacapades", file_prefix="quanta", id_prefix="qnt", date="2026", title="Quantacapades",
 key_results=True,
 domain="theoretical physics — quantum foundations, gravity, cosmology, unification and how the field judges its theories",
 meter="conviction",
 about="A map of the live disagreements in theoretical physics: what quantum mechanics says about reality, how gravity and spacetime fit with it, what cosmology can claim about origins, whether unification and naturalness still guide the field, how theories should be judged, and how the physics community should run itself. Rate your conviction and meet people who read the universe differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; each pole also carries a *Key results* line naming the theorems, papers or texts it rests on (research doc only, no JSON key, per owner ruling).",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed indaba among the stances recorded on this map of theoretical physics: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the conviction with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, and name the key results — theorems, papers, measurements — it rests on; say plainly when no reliable statistic exists.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what calculation, observation or experiment would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful review article for working physicists: state each position precisely, cite the results it rests on, give its strongest objection, and show what measurement would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real physics occasion — a conference panel after a surprising data release, a faculty hiring meeting, a funding-strategy workshop or a late-night seminar on the measurement problem — chosen to fit the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete result, measurement or funding decision at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Theoretical physics: quantum foundations, gravity and spacetime, cosmology, particle physics and unification — together with the methods by which theories are judged and the institutions through which the field runs.

**Meter.** *Conviction*: how firmly a holder stands for or against each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that theoretical physicists, cosmologists, philosophers of physics, or the leaders of physics institutions actually hold and argue for in print. Established results (that Bell inequalities are violated, that the Higgs boson exists) are not positions; what they mean, which programme to pursue next, and how to judge untested theory are.

**Stance of the skin.** Physics seen from the theorist's blackboard and the funder's desk: disputes over interpretation, gravity, cosmology, unification, method and community are mapped evenly, without presupposing any one interpretation of quantum mechanics or any one approach to quantum gravity.

**Boundaries with neighbouring skins.** Interpretations of *mathematics* (Platonism, proof, foundations) stay in Theori; applied and computational mathematics, including simulation methods, belong to Praxi; experimental technique and laboratory practice belong to Experi. Quanta keeps theory-of-physics questions, including the philosophy of physics.

**Key results.** Because this is a theory-heavy skin, every pole in §3 ends with a *Key results:* line naming the theorems, papers or texts that back it (owner ruling, 2026-12-01: research doc only, no schema change).
"""
S5 = '## §5 Gap analysis\n\n- **Positions without an archetype (computed: no archetype at 56+).** *Modified gravity* (Dark Matter), *Possible* (Time Travel), *Systematics* (Hubble Tension) and *Individual choices* (Representation in Physics). These are held in the literature (MOND researchers, CTC theorists, distance-ladder sceptics such as tip-of-the-red-giant-branch groups, and critics of structural explanations), but none fits the twelve archetypes, which are built around quantum foundations, quantum gravity, cosmology, particle phenomenology and institutions. A MOND phenomenologist, an observational-cosmology sceptic and a \'pipeline\' education researcher would fill them.\n- **Topics with no central (80+) holder.** Dark Energy, Time Travel, Fine-Tuning, Hubble Tension, Arrow of Time, AI in Theoretical Physics and Preprints and Journals carry no archetype at 80+; their topic `archetype` field is null. Opinion on these is genuinely moderate among the archetypes modelled, and the evidence on dark energy and the Hubble tension is still moving.\n- **Thin topics.** Of 86 poles, 58 carry "No reliable statistic found." — interpretation, spacetime, method and philosophy questions rest on theorems and arguments (named in each *Key results* line), not numbers. The Nature 2025 survey is the only large poll of physicists\' interpretive views found; no comparable survey of views on quantum-gravity programmes, the multiverse or naturalness was found.\n- **Institutional coverage.** Two institutional archetypes (The Big-Lab Director, The Funding Programme Officer) cover the community topics. A journal editor and an early-career researcher would add perspectives on Preprints and Journals and Credit in Big Collaborations.\n- **Deliberately left out.** Experimental technique and detector design (Experi), numerical relativity and lattice computation as methods (Praxi), condensed-matter and quantum-technology questions except where they bear on emergence, philosophy of mathematics (Theori), and named-person priority disputes.\n- **Method limits.** Open web sources only. Every §3 statistic was checked online on 2026-12-01 and fast-moving ones carry a *[Revision: …]* tag; the least-certain *Key results* citations were spot-checked (two removed, one corrected; see §6). Several statistics were corrected during checking (DESI\'s 4.2σ later reduced to ~3.2σ; the ~10^500 landscape figure is not in Bousso & Polchinski; AI Feynman\'s 100/100 is benchmark-specific; the Nature survey\'s many-worlds figure carries a correction). The remaining *Key results* texts are standard citations not individually re-opened.\n'
S6 = """## §6 Sources

Statistics (all ✓ checked online 2026-12-01):
- ✓ Gibney, E. "Physicists disagree wildly on what quantum mechanics says about reality, Nature survey shows." *Nature* (July 2025; correction 12 August 2025 on the many-worlds/consistent-histories grouping) — 1,101 respondents; Copenhagen 36%, epistemic 17%, many worlds 15%, pilot wave 7%, spontaneous collapse 4%. (§3.1, §3.3, §3.5)
- ✓ Hensen, B. et al. "Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres." *Nature* 526 (2015); Shalm et al. and Giustina et al., *PRL* 115 (2015); Nobel Prize in Physics 2022 press release. (§3.4)
- ✓ Preskill, J. comments on Hawking's concession (21 July 2004). (§3.11)
- ✓ Planck Collaboration. "Planck 2018 results VI. Cosmological parameters." *A&A* 641, A6 (2020) — Ωc h² = 0.1200 ± 0.0012; ns = 0.9649 ± 0.0042; H0 = 67.4 ± 0.5. (§3.12, §3.16, §3.21)
- ✓ LZ Collaboration. "Dark matter search results from 4.2 tonne-years of exposure of the LUX-ZEPLIN (LZ) experiment." *PRL* (2025) — 2.2×10⁻⁴⁸ cm² at 40 GeV/c². (§3.12)
- ✓ McGaugh, S., Lelli, F. & Schombert, J. "The radial acceleration relation in rotationally supported galaxies." *PRL* 117, 201101 (2016) — 2,693 points, 153 galaxies. (§3.12)
- ✓ DESI Collaboration. "DESI DR2 results II." *Phys. Rev. D* (2025) — 3.1σ (BAO+CMB), 2.8/3.8/4.2σ with Pantheon+/Union3/DES-SN5YR; DES-Dovekie recalibration (arXiv 2508.10514) lowers the last to ~3.2σ. (§3.13)
- ✓ BICEP/Keck Collaboration (2021, *PRL* 127, 151301) — r0.05 < 0.036 (95%). (§3.16)
- ✓ "A Cosmic Controversy." *Scientific American* blog (May 2017) — letter signed by 33 physicists. (§3.16)
- ✓ Bousso, R. & Polchinski, J. *JHEP* 06 (2000) 006; the ~10^500 figure is a later estimate. (§3.18)
- ✓ Riess, A. G. et al. *ApJL* 934, L7 (2022) — H0 = 73.04 ± 1.04, ~5σ. (§3.21)
- ✓ Penrose's 1 in 10^(10^123) estimate (The Emperor's New Mind, 1989; cited in Stanford Encyclopedia and review literature). (§3.22)
- ✓ ATLAS Collaboration. *JHEP* 02 (2021) 143 — gluinos to 2.30 TeV, squarks to 1.85 TeV (139 fb⁻¹); CMS SUS-19-006 (137 fb⁻¹). (§3.23, §3.24)
- ✓ Super-Kamiokande. *Phys. Rev. D* 102, 112011 (2020) — τ/B(p→e⁺π⁰) > 2.4×10^34 yr. (§3.24)
- ✓ CERN. FCC Feasibility Study (March 2025); CERN Courier "FCC feasibility study complete" — 90.7 km, CHF 15.32 billion for FCC-ee. (§3.28)
- ✓ Udrescu, S.-M. & Tegmark, M. "AI Feynman." *Sci. Adv.* 6 (2020) — 100/100 vs 71; SRBench discussion of lower independent recovery. (§3.32)
- ✓ arXiv monthly-submission statistics (arxiv.org/stats, retrieved 2026-12-01) — record 42,152 in October 2026; arXiv blog (4 Nov 2024) — 24,226 in October 2024. (§3.38)
- ✓ Physics Today, "First joint ATLAS and CMS paper sets record with 5154 authors" (2015). (§3.39)
- ✓ Quanta Magazine editor's note and "Wormhole experiment called into question" (2023); *Nature* critique and reply (2025). (§3.40)
- ✓ AIP Statistical Research: physics bachelor's recipients 2024–25 (27% women); Trends in Physics PhDs (19% women, class of 2019). (§3.41)
- ✓ Freedman, W. L. et al. "Status report on the Chicago-Carnegie Hubble Program." *ApJ* (May 2025) — H0 = 70.39 (TRGB); Riess et al. (2024, arXiv 2408.11770) on sample selection. (§3.21)
- ✓ P5 report, *Pathways to Innovation and Discovery in Particle Physics* (December 2023); europeanstrategy.cern on the 2026 update. (§3.28, §3.42)

Fast-moving statistics carry a bracketed *[Revision: …]* tag in §3 naming the data release or date they reflect (owner ruling 2026-12-01).

*Key results* spot-checked online on 2026-12-01 (the citations I was least sure of): ✓ Unruh & Wald, "Information loss", *Rep. Prog. Phys.* 80, 092002 (2017); ✓ Kay, Radzikowski & Wald, *Commun. Math. Phys.* 183 (1997); ✓ Deutsch, *Phys. Rev. D* 44, 3197 (1991); ✓ 't Hooft, *The Cellular Automaton Interpretation of Quantum Mechanics* (Springer 2016); ✓ Brown & Timpson, "Bell on Bell's theorem" (2016, in *Quantum Nonlocality and Reality*); ✓ Barbour, Koslowski & Mercati, *PRL* 113, 181101 (2014); ✓ Carroll & Chen (2004, hep-th/0410270); ✓ Ellis (2006, gr-qc/0605049) and (2014, *Ann. N.Y. Acad. Sci.*) — corrected from "Ellis (2014)" alone; ✓ Guth, *J. Phys. A* 40 (2007); ✓ Einstein to Thornton, 7 Dec 1944; ✓ Hawking & Mlodinow, *The Grand Design* (2010); ✓ Skordis & Złośnik, *PRL* (2021); ✓ Polchinski, "All strung out?", *American Scientist* (2007); ✓ Hossenfelder, *New York Times*, 23 Jan 2019; ✓ Mermin, *Physics Today*, April 1989; ✓ Banks & Seiberg, *Phys. Rev. D* 83 (2011); ✓ Obied, Ooguri, Spodyneiko & Vafa (2018); ✓ Bousso & Polchinski (2000); ✓ Penington (2019); ✓ Oppenheim (2023); ✓ PBR (2012); ✓ Ellis & Silk (2014); ✓ Anderson (1972); ✓ Weinberg (1992) ch. 7; ✓ Hawking (1992); ✓ Morris, Thorne & Yurtsever (1988). **Removed after checking:** "Gross (2005)" (no verifiable source for the attributed remark) and "Maudlin (2011)" (no specific text located). Causal sets' Λ estimate is confirmed in secondary sources but its original date was not pinned down.

Other groundings for reasons and *Key results* lines (standard texts and papers named in §3; cited by author, year and venue; not individually re-opened in this run): Bell 1964; Bohm 1952; Everett 1957; GRW 1986; PBR 2012; Zurek 2003; Wigner 1961; Frauchiger & Renner 2018; Rovelli 1996; Fuchs, Mermin & Schack 2014; Spekkens 2007; Hossenfelder & Palmer 2020; Maldacena 1997; Strominger & Vafa 1996; Ryu & Takayanagi 2006; Van Raamsdonk 2010; Maldacena & Susskind 2013; Rovelli & Smolin 1995; Ashtekar, Pawlowski & Singh 2006; Penington 2019; Almheiri et al. 2013, 2019; Hawking 1975, 1976, 1992; Oppenheim 2023; Bose et al. / Marletto & Vedral 2017; Milgrom 1983; Clowe et al. 2006; Gödel 1949; Morris, Thorne & Yurtsever 1988; Guth 1981; Linde 1986; Ijjas, Steinhardt & Loeb 2017; Weinberg 1979, 1987, 1989, 1992; Carter 1974; Hartle & Hawking 1983; Borde, Guth & Vilenkin 2003; Penrose 1979, 2010; Albert 2000; Carroll & Chen 2004; 't Hooft 1980; Giudice 2008, 2017; Wilson 1971; Noether 1918; Coleman & Mandula 1967; Anderson 1972; Laughlin & Pines 2000; Wheeler 1989; Landauer 1961; Popper 1959; Ellis & Silk 2014; Dawid 2013; Smolin 2006; Woit 2006; Hossenfelder 2018; Ginsparg 2011.
"""
SHAPES = {
 "qnt-string":'<path d="M6 40c8-20 18 20 26 0s18-20 26 0" fill="none"/><path d="M6 24c8-20 18 20 26 0s18-20 26 0" fill="none"/>',
 "qnt-loop":'<circle cx="24" cy="26" r="12" fill="none"/><circle cx="40" cy="26" r="12" fill="none"/><circle cx="32" cy="40" r="12" fill="none"/>',
 "qnt-everettian":'<path d="M32 58V34M32 34L14 10M32 34L50 10M32 34V8M23 22l-9 2M41 22l9 2" fill="none"/>',
 "qnt-bohmian":'<path d="M6 32c6-12 12-12 18 0s12 12 18 0 12-12 16 0" fill="none"/><circle cx="24" cy="32" r="4"/>',
 "qnt-qbist":'<circle cx="32" cy="30" r="18" fill="none"/><path d="M26 24a6 6 0 1 1 8 6c-2 1-2 3-2 5M32 42v1M44 44l10 10" fill="none"/>',
 "qnt-collapse":'<path d="M8 16c8 0 12 30 24 30s16-30 24-30" fill="none"/><path d="M32 46v12" fill="none"/>',
 "qnt-phenomenologist":'<circle cx="32" cy="32" r="22" fill="none"/><path d="M32 32L14 14M32 32l22 4M32 32l-6 22M32 32l10-20" fill="none"/>',
 "qnt-cosmologist":'<circle cx="32" cy="32" r="24" fill="none"/><circle cx="32" cy="32" r="14" fill="none"/><circle cx="32" cy="32" r="4"/>',
 "qnt-critic":'<path d="M32 8L58 54H6z" fill="none"/><path d="M32 24v16M32 46v1" fill="none"/>',
 "qnt-emergentist":'<path d="M8 54h48M14 54V44h36v10M20 44V34h24v10M26 34V24h12v10M30 24V14h4v10" fill="none"/>',
 "qnt-lab-director":'<circle cx="32" cy="34" r="20" fill="none"/><circle cx="32" cy="34" r="12" fill="none"/><path d="M32 6v8M12 54l6-6M52 54l-6-6" fill="none"/>',
 "qnt-programme-officer":'<path d="M32 8v48M14 16h36M14 16l-8 20h16zM50 16l-8 20h16zM20 56h24" fill="none"/>',
}
GLYPH_EXTRA = {
 "wave":"M2 12c3-6 5-6 8 0s5 6 8 0 4-6 4-6",
 "link":"M9 15l6-6M7 11l-2 2a4 4 0 0 0 6 6l2-2M17 13l2-2a4 4 0 0 0-6-6l-2 2",
 "dice":"M4 4h16v16H4zM8 8h.1M16 8h.1M12 12h.1M8 16h.1M16 16h.1",
 "hole":"M12 12m-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0M3 12c2-5 16-5 18 0M3 12c2 5 16 5 18 0",
 "galaxy":"M12 12m-2 0a2 2 0 1 0 4 0a2 2 0 1 0-4 0M12 4c6 0 9 4 7 8M12 20c-6 0-9-4-7-8",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "split":"M12 3v7M12 10l-7 10M12 10l7 10",
 "check":"M4 12l5 5L20 6",
 "people":"M8 8a3 3 0 1 0 0.1 0M16 8a3 3 0 1 0 0.1 0M3 20c0-4 3-6 5-6s5 2 5 6M11 20c0-4 3-6 5-6s5 2 5 6",
 "question":"M8 8a4 4 0 1 1 6 3c-1 1-2 2-2 4M12 19v1",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
}

# ---- Post-hoc rules retrofit, owner-approved 2026-12-02 08:51 CST (see RETROFIT-2026-12-02.md) ----
S1 += """
**Post-hoc rules retrofit (2026-12-02, owner-approved at 8:51 AM CST).** This skin was built before the standing rule that no archetype is a central (80+) holder on more than 3 topics. The retrofit applied it. It supersedes any spread statement above.
- The old maximum was 11 central topics for one archetype (The Contrarian Critic); the new maximum is 3, and every topic keeps at least one central holder. Spread: 14 archetypes on 3 topics, 3 on 2.
- Five archetypes were added (17 in all): The Philosopher of Cosmology, The Philosopher of Physics, The Survey Astronomer, The Supersymmetry Phenomenologist and The Machine-Learning Physicist. The skin already had 2 institutional archetypes (the laboratory director and the programme officer), so no new institutional voice was needed.
- Original archetypes keep 80+ only on the holdings their own profiles name as defining; other 80+ values were lowered by new = min(78, old − 8), so each stays held (56+). Two understated holdings were raised. Every change and its reason is listed in tools/skins/quanta/RETROFIT-2026-12-02.md.
- Topics and poles are unchanged. This is not blind-compromising: only this run's own files and the guides already read were used; no production skin content and no earlier reconstruction was consulted.
"""
S5 += """
- **Post-hoc rules retrofit (2026-12-02, owner-approved at 8:51 AM CST).** Cap now met (old maximum 11, new maximum 3; spread 14×3, 3×2); 2 institutional archetypes, unchanged. The new archetypes now hold three poles the first bullet lists as unheld: *Possible* (Philosopher of Physics, 80), *Systematics* (Survey Astronomer, 85) and *Modified gravity* (Philosopher of Physics, 60). Still unheld: *Individual choices* (Representation in Physics). Weak spots: the two institutional voices are generic (a laboratory director, a funder's programme officer) and are not grounded in a named body's texts; the Supersymmetry Phenomenologist and Survey Astronomer are described from the field's open arguments, with no new statistics; the new archetypes' 80+ holdings come with no new Key results. Not blind-compromising; no production content consulted.
"""
S6 += """
Post-hoc rules retrofit (2026-12-02) — works named in new archetype profiles, verified by script: Albert, *Time and Chance* (2000) (Open Library); Merritt, *A Philosophical Approach to MOND* (2020) (Open Library). No new statistics were added.
"""
SHAPES.update({
 "qnt-philcosmo":'<circle cx="32" cy="32" r="6"/><circle cx="32" cy="32" r="16" fill="none"/><circle cx="32" cy="32" r="26" fill="none" stroke-dasharray="4 5"/>',
 "qnt-philphys":'<path d="M12 52C12 30 52 34 52 12" fill="none"/><path d="M12 12c0 22 40 18 40 40" fill="none"/><circle cx="32" cy="32" r="4"/>',
 "qnt-survey":'<path d="M10 50l20-34 6 4-20 34z" fill="none"/><path d="M26 44l10 12M22 44l-8 12" fill="none"/><circle cx="48" cy="12" r="2"/><circle cx="54" cy="24" r="2"/><circle cx="44" cy="26" r="2"/>',
 "qnt-susy":'<circle cx="20" cy="32" r="10" fill="none"/><circle cx="44" cy="32" r="10"/><path d="M30 32h4" fill="none"/>',
 "qnt-mlphys":'<circle cx="14" cy="18" r="4"/><circle cx="14" cy="46" r="4"/><circle cx="32" cy="12" r="4"/><circle cx="32" cy="32" r="4"/><circle cx="32" cy="52" r="4"/><circle cx="50" cy="32" r="4"/><path d="M14 18L32 12M14 18L32 32M14 18L32 52M14 46L32 12M14 46L32 32M14 46L32 52M32 12L50 32M32 32L50 32M32 52L50 32" fill="none" stroke-width="1.5"/>',
})
