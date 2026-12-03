# Quantacapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results)  -- key_results is research-doc only.
NS = "No reliable statistic found."
CATS = [
 ("cat-quantum","Interpreting the Quantum"),
 ("cat-spacetime","Spacetime and Gravity"),
 ("cat-cosmos","Cosmology and Origins"),
 ("cat-particles","Particles and Unification"),
 ("cat-method","Method and Evidence"),
 ("cat-community","The Physics Community"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
R_PHYS={"network":"Reddit","name":"r/Physics","url":"https://www.reddit.com/r/Physics/"}
R_ASK={"network":"Reddit","name":"r/AskPhysics","url":"https://www.reddit.com/r/AskPhysics/"}
R_COSMO={"network":"Reddit","name":"r/cosmology","url":"https://www.reddit.com/r/cosmology/"}
NAT25="In Nature's 2025 survey of 1,101 physicists, preferred interpretations were Copenhagen 36%, epistemic/information-based 17%, many worlds (grouped with consistent histories, a grouping Nature later corrected) 15%, pilot wave 7% and spontaneous collapse 4%. [Revision: Nature survey published July 2025, corrected 12 Aug 2025.]"

# ---------- Interpreting the Quantum ----------
t("cat-quantum","Interpretation of Quantum Mechanics","Which account of what quantum mechanics says about the world comes closest to the truth?",
 "The founding dispute of the field, unresolved a century on; most other quantum stances follow from the answer.","wave",[
 ("copenhagen","Copenhagen (operational, measurement-centred)","The theory predicts measurement outcomes; it need not describe an observer-independent reality.",
  ["It is what is taught and what works in the lab","It avoids adding unobservable worlds or hidden particles","Bohr's complementarity captures that classical concepts are needed to report results"],
  NAT25,"A clean experimental distinction between interpretations, or a derivation of the measurement process from unitary dynamics alone.",
  "Bohr (1928, 1935) on complementarity; Heisenberg (1927) uncertainty; von Neumann (1932) measurement formalism."),
 ("everett","Many worlds (universal unitary branching)","The wavefunction never collapses; every outcome happens in a branching reality.",
  ["It takes the Schrödinger equation literally and adds nothing","Decoherence explains why branches do not interfere","It keeps physics local and deterministic at the level of the universal state"],
  NAT25,"A failure to recover the Born rule from branch structure, or evidence of a physical collapse.",
  "Everett (1957) relative-state formulation; Zurek (2003, Rev. Mod. Phys.) decoherence; Deutsch (1999) and Wallace (2012) decision-theoretic Born rule."),
 ("pilotwave","Pilot wave (particles guided by the wavefunction)","Particles always have positions, steered by a real wave; randomness is ignorance of initial positions.",
  ["It solves the measurement problem with definite particle positions","It reproduces all non-relativistic predictions","Bell himself saw it as proof that hidden variables are possible"],
  NAT25,"A satisfying, Lorentz-invariant extension to quantum field theory, or its absence becoming a dead end.",
  "de Broglie (1927); Bohm (1952, Phys. Rev.); Bell (1964) showing any such theory must be nonlocal."),
 ],[R_PHYS,R_ASK])
t("cat-quantum","Reality of the Wavefunction","Is the quantum state a real physical thing, or a summary of what someone knows or believes?",
 "Splits realists from operationalists and constrains which interpretations remain open.","layers",[
 ("ontic","Ontic (the wavefunction is physically real)","The quantum state is part of the furniture of the world.",
  ["Interference shows something wave-like physically spreads out","The PBR theorem rules out simple epistemic readings","Realist interpretations (Everett, Bohm, collapse) all treat it as real"],
  NS,"A viable psi-epistemic model that avoids the PBR assumptions and reproduces quantum predictions.",
  "Pusey, Barrett & Rudolph (2012, Nat. Phys.) 'On the reality of the quantum state' — under preparation independence, epistemic models fail."),
 ("epistemic","Epistemic (it encodes knowledge or belief)","The quantum state is an agent's information or degrees of belief about outcomes.",
  ["Collapse is then just updating on new information, not a physical jump","Spekkens' toy model reproduces many quantum features epistemically","QBism treats probabilities as personal and avoids nonlocal action"],
  NS,"An experiment that only makes sense if the state is physical, or a sharper no-go theorem without preparation independence.",
  "Spekkens (2007, Phys. Rev. A) toy theory; Fuchs, Mermin & Schack (2014, Am. J. Phys.) introduction to QBism."),
 ],[R_PHYS])
t("cat-quantum","Objective Collapse","Does the wavefunction physically collapse at some scale, or does it always evolve smoothly?",
 "Collapse theories are the interpretation that experiments can in principle refute; a bridge between foundations and the lab.","target",[
 ("physical","Physical collapse (a real dynamical process)","Nature spontaneously localises large superpositions; the Schrödinger equation is approximate.",
  ["It explains definite outcomes without observers","It makes testable predictions that differ from standard quantum mechanics","Penrose and Diósi tie collapse to gravity, linking two open problems"],
  "In Nature's 2025 survey, 4% of 1,101 physicists preferred spontaneous-collapse theories. [Revision: July 2025 survey, corrected 12 Aug 2025.]","An observed macroscopic superposition beyond the collapse bounds, or a detected collapse-noise signal.",
  "Ghirardi, Rimini & Weber (1986, Phys. Rev. D) GRW model; Diósi (1987) and Penrose (1996) gravity-related collapse."),
 ("nocollapse","No collapse (evolution is always unitary)","There is no physical collapse; apparent collapse is decoherence or updating.",
  ["Every test so far agrees with unitary quantum mechanics","Collapse models add free parameters chosen to hide themselves","Larger and larger superpositions keep being made in the lab"],
  NS,"A positive detection of spontaneous-collapse heating or decoherence beyond environmental noise.",
  "Zurek (2003) on decoherence; Arndt et al. (1999, Nature) C60 interference, since extended to larger molecules."),
 ])
t("cat-quantum","Nonlocality","Do Bell-inequality violations show that nature has genuinely nonlocal connections?",
 "Bell tests are among the most decisive experiments in physics, yet what they imply is still argued.","link",[
 ("nonlocal","Nonlocal (nature has real nonlocal influences)","Entangled systems influence each other in a way no local theory can explain.",
  ["Bell's theorem plus loophole-free experiments rule out local hidden variables","Pilot-wave and collapse theories are explicitly nonlocal","Denying nonlocality needs exotic moves such as many worlds or superdeterminism"],
  "In 2015 three loophole-free Bell tests (Delft, electron spins 1.3 km apart; NIST; Vienna) closed the detection and locality loopholes together; the 2022 Nobel Prize went to Aspect, Clauser and Zeilinger.",
  "A convincing local account of Bell correlations that does not give up measurement independence or single outcomes.",
  "Bell (1964); Clauser, Horne, Shimony & Holt (1969) CHSH; Hensen et al. (2015, Nature)."),
 ("local","Local (Bell is evaded another way)","Physics stays local; Bell's theorem is escaped by rejecting one of its other assumptions.",
  ["Many worlds denies single outcomes, so Bell's premise fails","No-signalling means no usable influence ever travels faster than light","Superdeterminism rejects the free-setting assumption"],
  NS,"A no-go result that blocks many-worlds and superdeterministic escapes, or evidence that measurement settings are free.",
  "Eberhard (1978) no-signalling; Hossenfelder & Palmer (2020, Front. Phys.) 'Rethinking superdeterminism'; Brown & Timpson (2016) on Everettian locality."),
 ],[R_ASK])
t("cat-quantum","Does Interpretation Matter","Is choosing an interpretation of quantum mechanics part of physics, or a matter of taste with no consequences?",
 "Divides foundations researchers from the 'shut up and calculate' tradition; shapes hiring and funding of foundations.","question",[
 ("matters","Matters (foundations are real physics)","The measurement problem is an open physical problem and interpretations guide new theory.",
  ["Bell's theorem and quantum information grew from foundations work","Quantum gravity may need a clear account of measurement","An unexplained core concept is a defect in a theory"],
  "In Nature's 2025 survey of 1,101 physicists, no interpretation won a majority (Copenhagen led at 36%). [Revision: July 2025 survey.]","Decades more of interpretation work without any new prediction or technique.",
  "Bell (1964, 1990 'Against measurement'); Deutsch (1985) on quantum computation grown from Everettian thinking."),
 ("idle","Idle (shut up and calculate)","All interpretations agree on predictions; the choice does not affect any calculation.",
  ["Experiments cannot distinguish the main interpretations","Physicists use the theory successfully without settling the question","Time spent on interpretation is time away from solvable problems"],
  NS,"An interpretation that yields a new testable prediction or a solved problem others could not reach.",
  "Mermin (1989, Physics Today) coined 'shut up and calculate' while describing, not endorsing, the attitude; Fuchs & Peres (2000, Physics Today) 'Quantum theory needs no interpretation'."),
 ])
t("cat-quantum","Determinism","Is nature fundamentally deterministic, or is chance built into its laws?",
 "A question as old as Laplace that quantum theory reopened; interpretations split sharply on it.","dice",[
 ("deterministic","Deterministic (chance is ignorance or branching)","Quantum randomness reflects hidden variables or branching, not genuine chance.",
  ["The Schrödinger equation itself is deterministic","Pilot-wave theory and many worlds are fully deterministic","Fundamental chance has no clear physical definition"],
  NS,"A proof that every deterministic completion is ruled out without extra, implausible assumptions.",
  "Laplace (1814); Bohm (1952); Everett (1957); 't Hooft (2016) cellular-automaton interpretation."),
 ("indeterministic","Indeterministic (chance is fundamental)","Some events are genuinely random; the laws give only probabilities.",
  ["Born-rule randomness passes every statistical test","Collapse theories and Copenhagen treat chance as basic","Certified randomness experiments rely on it"],
  NS,"A hidden-variable or branching account that makes extra, confirmed predictions.",
  "Born (1926) probability rule; Conway & Kochen (2006) free-will theorem; Pironio et al. (2010, Nature) certified randomness from Bell violations."),
 ])
t("cat-quantum","The Observer's Role","Do observers or agents play an essential role in quantum theory, or are they just more physical systems?",
 "Wigner's-friend arguments have made this concrete; it separates agent-centred from realist readings.","eye",[
 ("special","Special (observers or agents play an essential role)","Facts are relative to observers or agents; the theory is a tool for agents.",
  ["Wigner's-friend scenarios suggest no observer-independent facts","Relational quantum mechanics defines states only relative to systems","QBism makes the agent central and removes paradoxes"],
  NS,"A realist interpretation that handles extended Wigner's-friend scenarios without contradiction.",
  "Wigner (1961) 'Remarks on the mind-body question'; Rovelli (1996, Int. J. Theor. Phys.) relational QM; Frauchiger & Renner (2018, Nat. Commun.)."),
 ("physical","Physical (an observer is just another system)","An observer is a physical system like any other; nothing in the laws refers to minds.",
  ["Physics should not single out minds or measurements","Decoherence explains why observers see definite outcomes","Lab 'observers' are often detectors and electronics"],
  NS,"A demonstrated case where treating the observer as a system gives a wrong prediction.",
  "Zurek (2003); Bell (1990) 'Against measurement'; Everett (1957)."),
 ])

# ---------- Spacetime and Gravity ----------
t("cat-spacetime","Route to Quantum Gravity","Which programme is most likely to give a correct quantum theory of gravity?",
 "The central open problem of theoretical physics; research careers and departments align with one programme or another.","loop",[
 ("strings","Strings (string theory and holography)","String theory, with holography, is our best candidate for quantum gravity.",
  ["It includes the graviton automatically and is ultraviolet finite in perturbation theory","AdS/CFT gives a precise non-perturbative definition in some settings","It reproduces black-hole entropy for some black holes"],
  NS,"A failure to find any realistic vacuum, or a rival that reproduces the black-hole results more directly.",
  "Maldacena (1997) AdS/CFT; Strominger & Vafa (1996, Phys. Lett. B) black-hole microstate counting."),
 ("loops","Loops (loop quantum gravity and background independence)","Quantise geometry itself, without a background spacetime.",
  ["It keeps general relativity's background independence central","It predicts discrete spectra for area and volume","Loop quantum cosmology replaces the Big Bang singularity with a bounce"],
  NS,"Failure to recover smooth classical spacetime at large scales, or no testable prediction from the bounce.",
  "Ashtekar (1986) new variables; Rovelli & Smolin (1995, Nucl. Phys. B) area and volume spectra; Ashtekar, Pawlowski & Singh (2006, PRL) bounce."),
 ("other","Other routes (asymptotic safety, causal sets, emergent gravity)","The answer lies in a less-explored route: asymptotic safety, causal sets or gravity as emergent.",
  ["The two main programmes have not produced a test after decades","Asymptotic safety needs no new particles or dimensions","Causal sets predicted the order of magnitude of the cosmological constant"],
  NS,"Rapid empirical success of strings or loops, or the alternatives failing internal consistency checks.",
  "Weinberg (1979) asymptotic safety; Reuter (1998); Bombelli, Lee, Meyer & Sorkin (1987) causal sets; Jacobson (1995) thermodynamics of spacetime."),
 ],[R_PHYS])
t("cat-spacetime","Is Gravity Quantum","Must gravity be quantised like the other forces, or could it remain classical?",
 "Newly testable in principle with table-top entanglement experiments; once assumed, now openly argued.","orbital",[
 ("quantum","Quantum (gravity must be quantised)","Consistency requires that gravity, like everything else, be quantum.",
  ["Coupling classical gravity to quantum matter leads to paradoxes","Every other interaction has been quantised successfully","Black-hole thermodynamics already hints at quantum structure"],
  NS,"An observation that gravity cannot entangle masses, or a consistent hybrid theory surviving tests.",
  "Hawking (1975) radiation; Bose et al. and Marletto & Vedral (2017, PRL) gravitationally induced entanglement as a witness of quantum gravity."),
 ("classical","Classical (gravity may stay fundamentally classical)","Gravity may be fundamentally classical, with quantum matter coupled to it stochastically.",
  ["No experiment has yet shown gravity in a superposition","Consistent hybrid classical–quantum theories now exist","Gravity may be what causes quantum collapse"],
  NS,"A positive gravitationally induced entanglement experiment ruling out the hybrid models.",
  "Oppenheim (2023, Phys. Rev. X) 'A postquantum theory of classical gravity'; Penrose (1996) gravity-induced collapse."),
 ])
t("cat-spacetime","Status of Spacetime","Is spacetime a fundamental ingredient of the world, or does it emerge from something deeper?",
 "Holography and quantum-information approaches have pushed 'emergent spacetime' into the mainstream.","grid",[
 ("fundamental","Fundamental (spacetime is basic)","Spacetime, or its quantum version, is a basic ingredient of reality.",
  ["General relativity's geometric picture is spectacularly confirmed","Emergence claims often rely on special anti-de Sitter settings","Locality and causality are built on spacetime"],
  NS,"A complete emergent derivation of realistic, de Sitter–like spacetime.",
  "Einstein (1915) field equations; LIGO/Virgo (2016) gravitational-wave detection."),
 ("emergent","Emergent (spacetime arises from something deeper)","Spacetime is built from entanglement or other non-spatial degrees of freedom.",
  ["The Ryu–Takayanagi formula ties geometry to entanglement","Black-hole entropy scales with area, not volume","Spacetime geometry can be reconstructed from boundary quantum data"],
  NS,"Evidence that holographic results do not extend beyond anti-de Sitter space.",
  "Ryu & Takayanagi (2006, PRL); Van Raamsdonk (2010, Gen. Rel. Grav.) 'Building up spacetime with quantum entanglement'; Maldacena & Susskind (2013) ER=EPR."),
 ])
t("cat-spacetime","Black Hole Information","When a black hole evaporates, is the information that fell in preserved or destroyed?",
 "A fifty-year paradox that tests how quantum theory and gravity fit together.","hole",[
 ("preserved","Preserved (evaporation is unitary)","Information comes out in the Hawking radiation; quantum theory is not violated.",
  ["Holography implies unitary evaporation","Recent 'island' calculations reproduce the Page curve","Hawking himself conceded his bet in 2004"],
  "Hawking conceded his 1997 information-loss bet with John Preskill at a 2004 conference in Dublin.",
  "A consistent derivation that information is lost without contradicting unitarity elsewhere.",
  "Page (1993) curve; Penington (2019) and Almheiri, Engelhardt, Marolf & Maxfield (2019) islands and the Page curve; Almheiri, Marolf, Polchinski & Sully (2013) firewall."),
 ("lost","Lost (information is destroyed)","Black-hole evaporation genuinely destroys information; quantum evolution is not always unitary.",
  ["Hawking's original calculation shows thermal radiation","Island calculations rely on Euclidean methods and AdS assumptions","Gravity may cause the departure from unitarity"],
  NS,"A clear Lorentzian, non-AdS derivation of information recovery.",
  "Hawking (1976, Phys. Rev. D) 'Breakdown of predictability in gravitational collapse'; Unruh & Wald (2017) defence of information loss."),
 ])
t("cat-spacetime","Dark Matter","Is the missing mass in galaxies and clusters made of unseen particles, or is gravity different from what we think?",
 "Most of the universe's matter is unaccounted for; the two camps read the same data differently.","galaxy",[
 ("particles","Particles (unseen matter)","A new kind of matter, probably particles, explains the extra gravity.",
  ["The cosmic microwave background fits cold dark matter precisely","The Bullet Cluster shows mass offset from the hot gas","Structure formation needs non-baryonic matter"],
  "Planck 2018 gives a cold-dark-matter density Ωc h² = 0.1200 ± 0.0012, about 26.8% of the critical density; the LZ experiment (2024, 4.2 tonne-years) found no WIMP signal, excluding spin-independent cross-sections down to 2.2×10⁻⁴⁸ cm² at 40 GeV/c². [Revision: Planck 2018 (PR3) parameters; LZ 2024 run, published PRL 2025.]",
  "Continued null results across particle candidates, or a modified-gravity theory that fits the CMB as well.",
  "Zwicky (1933); Rubin & Ford (1970); Clowe et al. (2006) Bullet Cluster lensing; Planck Collaboration (2018/2020)."),
 ("modified","Modified gravity (laws change at low acceleration)","Gravity departs from Newton and Einstein at very low accelerations.",
  ["MOND predicted the tight radial-acceleration relation in galaxies","Particle searches keep coming up empty","Galaxy regularities look too simple for messy dark-matter halos"],
  "McGaugh, Lelli & Schombert (2016, PRL) found a tight radial-acceleration relation across 2,693 points in 153 SPARC galaxies.",
  "A relativistic modified-gravity theory that fits the CMB and cluster lensing without extra matter.",
  "Milgrom (1983) MOND; Bekenstein (2004) TeVeS; Skordis & Złośnik (2021, PRL) relativistic MOND fitting the CMB."),
 ],[R_COSMO])
t("cat-spacetime","Dark Energy","Is the accelerating expansion caused by a constant vacuum energy, or by something that changes over time?",
 "New survey data have made this a live empirical question for the first time.","sun",[
 ("constant","Cosmological constant (Λ is constant)","Dark energy is a cosmological constant, the simplest term allowed in Einstein's equations.",
  ["ΛCDM has fit the CMB, supernovae and galaxy surveys for 25 years","A constant needs only one parameter","Evolving dark-energy signals have shifted with calibration"],
  "DESI's 2025 DR2 results preferred evolving dark energy over Λ at 2.8–4.2σ depending on the supernova sample; the 4.2σ value fell to about 3.2σ after the DES supernova recalibration. [Revision: DESI DR2, March 2025; DES-Dovekie recalibration, August 2025.]",
  "A ≥5σ detection of evolving dark energy confirmed across independent data sets.",
  "Riess et al. (1998) and Perlmutter et al. (1999) discovery of acceleration; Weinberg (1989, Rev. Mod. Phys.) cosmological-constant problem."),
 ("dynamical","Dynamical (dark energy evolves)","Dark energy changes with time, perhaps a slowly rolling field.",
  ["DESI data hint that dark energy is weakening","Λ's tiny value is unexplained, and string theory may disfavour stable de Sitter vacua","A dynamical field is testable over time"],
  "DESI DR2 (2025) preferred w0 > −1, wa < 0 over ΛCDM at 3.1σ with CMB data; 2.8σ, 3.8σ and 4.2σ when adding Pantheon+, Union3 and DES-SN5YR supernovae (the last later ~3.2σ with DES-Dovekie). [Revision: DESI DR2, March 2025; checked 2026-12-01.]",
  "Upcoming data (Euclid, DESI final) driving the preference back below 2σ.",
  "Ratra & Peebles (1988) quintessence; Obied, Ooguri, Spodyneiko & Vafa (2018) de Sitter swampland conjecture."),
 ],[R_COSMO])
t("cat-spacetime","Passage of Time","Is the flow of time real, or are past, present and future equally real?",
 "Relativity seemed to settle it for the block universe; some physicists argue it did not.","clock",[
 ("block","Block (all times equally real)","There is no privileged present; the universe is a four-dimensional block.",
  ["Relativity of simultaneity leaves no universal 'now'","The fundamental laws do not single out a present moment","The felt flow can be explained by memory and entropy"],
  NS,"A physically meaningful preferred foliation detected in nature.",
  "Minkowski (1908); Rietdijk (1966) and Putnam (1967) arguments; Einstein's 1955 letter on past, present and future as an illusion."),
 ("passage","Passage (becoming is real)","Time really passes; the present is special and the future open.",
  ["The block reading takes the mathematics too literally","Quantum indeterminism suggests an open future","Some quantum-gravity programmes treat time as fundamental"],
  NS,"A complete physical theory in which passage plays no role and nothing is lost.",
  "Smolin (2013) 'Time Reborn'; Ellis (2006, arXiv gr-qc/0605049; 2014, Ann. N.Y. Acad. Sci.) evolving block universe; Prigogine (1980) on irreversibility."),
 ])
t("cat-spacetime","Time Travel","Do the laws of physics allow closed timelike curves, or do they forbid travel into the past?",
 "General relativity permits time-machine solutions; whether full physics forbids them is open.","repeat",[
 ("possible","Possible (closed timelike curves are allowed)","The laws allow travel into the past in principle.",
  ["Exact solutions of general relativity contain closed timelike curves","Traversable wormholes could be turned into time machines","No general proof of chronology protection exists"],
  NS,"A general theorem that quantum effects always prevent closed timelike curves.",
  "Gödel (1949, Rev. Mod. Phys.) rotating universe; Morris, Thorne & Yurtsever (1988, PRL) wormhole time machines; Deutsch (1991) quantum CTC model."),
 ("forbidden","Forbidden (physics protects chronology)","Quantum effects or energy conditions stop time machines forming.",
  ["Vacuum fluctuations diverge as a time machine forms","Time machines need exotic negative energy","Causal paradoxes suggest nature forbids them"],
  NS,"A consistent semiclassical calculation showing a time machine forming without divergence.",
  "Hawking (1992, Phys. Rev. D) chronology protection conjecture; Kay, Radzikowski & Wald (1997)."),
 ])

# ---------- Cosmology and Origins ----------
t("cat-cosmos","Cosmic Inflation","Did the universe go through a period of rapid inflation, and is the theory testable?",
 "Inflation is the standard account of the early universe, but leading cosmologists dispute that it is science.","star",[
 ("established","Established (inflation is the best account)","Inflation solves the horizon and flatness problems and predicted what the CMB shows.",
  ["It predicted nearly scale-invariant, Gaussian, adiabatic fluctuations","The measured spectral tilt matches simple models","No rival explains the data as economically"],
  "Planck 2018 measured the scalar spectral index ns = 0.9649 ± 0.0042, a small departure from scale invariance as inflation predicts; in 2017, 33 physicists including Guth, Linde and Hawking signed a letter defending inflation's testability. [Revision: Planck 2018 (PR3).]",
  "Detection of a signature inflation cannot accommodate, or a rival matching the data with fewer assumptions.",
  "Guth (1981, Phys. Rev. D); Linde (1982); Albrecht & Steinhardt (1982); Mukhanov & Chibisov (1981) quantum fluctuations."),
 ("doubtful","Doubtful (inflation is untestable or wrong)","Inflation is so flexible it predicts anything; other scenarios fit too.",
  ["Eternal inflation produces a multiverse where anything happens","Tensor modes predicted by simple models have not been found","Bouncing cosmologies can fit the same data"],
  "BICEP/Keck (2021) limited the tensor-to-scalar ratio to r < 0.036 (95%), excluding many simple inflation models. [Revision: BK18 data, published 2021.]",
  "A detection of primordial gravitational waves at the level simple inflation predicts.",
  "Ijjas, Steinhardt & Loeb (2017, Scientific American) 'Pop goes the universe'; Steinhardt & Turok (2002) cyclic model."),
 ],[R_COSMO])
t("cat-cosmos","The Multiverse","Is the multiverse a legitimate scientific hypothesis?",
 "Inflation and the string landscape both suggest one; critics say it abandons testability.","split",[
 ("science","Science (a legitimate hypothesis)","Our best theories predict other universes; taking them seriously is science.",
  ["Eternal inflation and the landscape both predict it","Unobservable consequences of good theories are accepted elsewhere","It can be tested indirectly, for example by bubble collisions"],
  NS,"A demonstration that the theories implying a multiverse are themselves wrong.",
  "Linde (1986) eternal chaotic inflation; Susskind (2003) 'The anthropic landscape of string theory'; Carroll (2018) 'Beyond falsifiability'."),
 ("notscience","Not science (beyond test)","Other universes cannot be observed, so the claim is metaphysics.",
  ["Nothing could count against it","It can explain any observation","It diverts effort from testable theory"],
  NS,"A concrete, confirmed observational signature of another universe.",
  "Ellis (2011, Scientific American) 'Does the multiverse really exist?'; Ellis & Silk (2014, Nature)."),
 ])
t("cat-cosmos","Anthropic Explanation","Can the fact that we exist explain why the constants of nature have the values they do?",
 "Anthropic reasoning predicted the cosmological constant's scale, yet many regard it as giving up.","eye",[
 ("legitimate","Legitimate (selection effects explain)","If many universes exist, we must find ourselves in one that permits observers.",
  ["Weinberg's anthropic bound anticipated the observed cosmological constant","Selection effects are standard in other sciences","The string landscape supplies a huge range of possible vacua"],
  "The string landscape is often quoted as about 10^500 vacua — a later illustrative estimate, not a figure in Bousso & Polchinski's 2000 paper.",
  "A dynamical mechanism fixing the constants uniquely.",
  "Carter (1974); Weinberg (1987, PRL) anthropic bound on Λ; Bousso & Polchinski (2000, JHEP)."),
 ("copout","Cop-out (it abandons explanation)","Anthropic reasoning stops the search for real explanations.",
  ["It can rationalise any value","Probability measures over infinite multiverses are ill-defined","Past 'unexplainable' numbers later got dynamical explanations"],
  NS,"A successful, non-trivial anthropic prediction verified after it was made.",
  "The measure problem in eternal inflation: Guth (2007, J. Phys. A 40) 'Eternal inflation and its implications'; Ellis & Silk (2014, Nature)."),
 ])
t("cat-cosmos","Fine-Tuning","Do the finely balanced values of physical constants need an explanation?",
 "Underlies design arguments, multiverse arguments and naturalness; some physicists reject the premise.","scale",[
 ("puzzle","Puzzle (it demands explanation)","Small changes to the constants would make life impossible; that calls for explanation.",
  ["The cosmological constant is many orders smaller than naive estimates","Stars and chemistry depend on finely balanced values","Puzzles like this drove past breakthroughs"],
  NS,"A derivation of the constants from a deeper theory, or a showing that life is robust to large changes.",
  "Barrow & Tipler (1986) 'The Anthropic Cosmological Principle'; Rees (1999) 'Just Six Numbers'."),
 ("nopuzzle","No puzzle (nothing to explain)","Without a probability distribution over constants, 'fine-tuned' has no meaning.",
  ["We have one universe, so no sample to judge probability","Life-permitting ranges may be wider than claimed","Calling numbers unlikely needs a measure no one has"],
  NS,"A principled measure over constants showing ours are improbable.",
  "Hossenfelder (2018) 'Lost in Math'; McGrew, McGrew & Vestrup (2001) normalisability problem."),
 ])
t("cat-cosmos","Beginning of the Universe","Did time have a beginning at the Big Bang, or did something come before?",
 "Singularity theorems suggest a start; quantum cosmology offers bounces, cycles and no-boundary proposals.","spark",[
 ("beginning","Beginning (time had a start)","The universe, and time itself, had a beginning.",
  ["Classical singularity theorems imply a past boundary","Inflating spacetimes are past-incomplete","The no-boundary proposal gives a beginning without an edge"],
  NS,"Observational evidence of a pre-Big-Bang phase, such as a bounce signature in the CMB.",
  "Hawking & Penrose (1970) singularity theorems; Hartle & Hawking (1983, Phys. Rev. D); Borde, Guth & Vilenkin (2003, PRL)."),
 ("nobeginning","No beginning (bounce, cycle or eternal)","The Big Bang was a transition, not the start of everything.",
  ["Singularities signal a breakdown of the theory, not a beginning","Loop quantum cosmology replaces the singularity with a bounce","Cyclic and conformal cyclic models are consistent with data"],
  NS,"Evidence that rules out bounces, such as a pattern only a true beginning could produce.",
  "Ashtekar, Pawlowski & Singh (2006); Steinhardt & Turok (2002); Penrose (2010) 'Cycles of Time'."),
 ],[R_COSMO])
t("cat-cosmos","Hubble Tension","Does the mismatch between early- and late-universe measurements of the expansion rate signal new physics?",
 "The most prominent crack in the standard cosmological model, or a measurement problem.","target",[
 ("newphysics","New physics (ΛCDM is missing something)","The tension is real and points to physics beyond the standard model of cosmology.",
  ["Independent late-universe methods tend to agree with each other","The discrepancy has grown more significant with better data","Early dark energy and other extensions can shift the inferred rate"],
  "SH0ES (2022) measured H0 = 73.04 ± 1.04 km/s/Mpc; Planck's ΛCDM fit gives 67.4 ± 0.5, a discrepancy of about 5σ. [Revision: SH0ES 2022; Planck 2018.]",
  "Convergence of independent distance-ladder methods on the Planck value.",
  "Riess et al. (2022, ApJL); Poulin, Smith, Karwal & Kamionkowski (2019, PRL) early dark energy."),
 ("systematics","Systematics (measurement errors will resolve it)","Unrecognised errors in the distance ladder will close the gap.",
  ["Some alternative calibrations give values closer to Planck","New-physics fixes tend to worsen other fits","Past tensions in cosmology have dissolved"],
  "The Chicago-Carnegie Hubble Program's TRGB calibration gives H0 = 70.39 ± 1.22 (stat) ± 1.33 (sys) km/s/Mpc, between the Planck and SH0ES values; SH0ES-led analyses attribute the gap to supernova sample selection. [Revision: Freedman et al., ApJ, May 2025; checked 2026-12-01.]","Several independent, systematics-clean methods confirming a high H0.",
  "Freedman et al. tip-of-the-red-giant-branch calibrations (2019 onward); JWST cross-checks of Cepheid photometry."),
 ],[R_COSMO])
t("cat-cosmos","Arrow of Time","Why does time have a direction — because of a special starting state, or because of the dynamics?",
 "The laws are nearly time-symmetric; the arrow must come from somewhere.","arrow",[
 ("boundary","Boundary condition (a low-entropy start, the Past Hypothesis)","The arrow comes from the universe's very low-entropy beginning.",
  ["Statistical mechanics explains entropy increase given a special start","Time-symmetric laws cannot produce an arrow on their own","Penrose's estimate shows how special the early state was"],
  "Penrose estimated the initial state occupied about 1 part in 10^(10^123) of the relevant phase space.",
  "A dynamical mechanism that makes a low-entropy start generic.",
  "Boltzmann (1896); Penrose (1979) Weyl curvature hypothesis; Albert (2000) 'Time and Chance' Past Hypothesis."),
 ("dynamical","Dynamical (the laws or the cosmos generate it)","The arrow arises from dynamics or cosmic structure, not a fine-tuned start.",
  ["Postulating a special start explains nothing","Unbounded entropy growth can create arrows in both directions","Some cosmologies generate arrows without fine-tuning"],
  NS,"A demonstration that such models secretly assume a special boundary condition.",
  "Carroll & Chen (2004) spontaneous inflation and the arrow of time; Barbour, Koslowski & Mercati (2014, PRL) gravitational arrow."),
 ])

# ---------- Particles and Unification ----------
t("cat-particles","Naturalness","Should physicists expect parameters like the Higgs mass to be 'natural', without delicate cancellations?",
 "Naturalness drove the expectation of new physics at the LHC; its absence is a crisis for some.","atom",[
 ("guide","Guide (fine-tuned parameters signal new physics)","Unexplained cancellations point to new physics that explains them.",
  ["Naturalness reasoning predicted the charm quark","Effective field theory makes delicate cancellations look unlikely","Abandoning it leaves no guide to where new physics lies"],
  "The Higgs boson was found at about 125 GeV in 2012; no new particles that would make it natural have appeared. [Revision: LHC status as of Run 2 publications; Run 3 ongoing, checked 2026-12-01.]",
  "Continued null results at higher energy and precision.",
  "'t Hooft (1980) technical naturalness; Gaillard & Lee (1974) charm-mass prediction; Giudice (2008) 'Naturally speaking'."),
 ("failed","Failed (naturalness misled us)","Naturalness is an aesthetic prejudice that has failed.",
  ["The LHC found the Higgs and nothing else","Naturalness needs a probability distribution we do not have","The cosmological constant is already wildly 'unnatural'"],
  "Run-2 LHC searches with 137–139 fb⁻¹ found no supersymmetry, excluding gluinos up to about 2.3 TeV. [Revision: full Run-2 dataset, ATLAS 2021 / CMS 2020.]",
  "Discovery of new particles near the TeV scale that stabilise the Higgs mass.",
  "Hossenfelder (2018) 'Lost in Math'; Giudice (2017) 'The dawn of the post-naturalness era'."),
 ],[R_PHYS])
t("cat-particles","Supersymmetry","Is supersymmetry still a promising idea about nature, or has the evidence turned against it?",
 "For decades the leading extension of the Standard Model; the LHC has narrowed its room.","bond",[
 ("promising","Promising (still worth pursuing)","Supersymmetry remains well motivated even if not at the energies probed so far.",
  ["It improves gauge-coupling unification","String theory naturally includes it","Heavier supersymmetric partners are still allowed"],
  "Super-Kamiokande (2020) set the proton lifetime limit τ/B(p→e⁺π⁰) > 2.4×10^34 years, constraining unified theories including supersymmetric ones. [Revision: Super-K I–IV, 2020.]",
  "Exclusion of supersymmetric partners across the full range a future collider can reach.",
  "Wess & Zumino (1974); Dimopoulos & Georgi (1981) supersymmetric unification; Haag, Łopuszański & Sohnius (1975)."),
 ("unlikely","Unlikely (nature probably does not use it at reach)","Supersymmetry was a bet that has not paid off.",
  ["The LHC found no superpartners","High-scale supersymmetry gives up the motivation that made it attractive","Decades of null results should update beliefs"],
  "ATLAS (139 fb⁻¹) excluded gluinos up to 2.30 TeV and first- and second-generation squarks up to 1.85 TeV. [Revision: full Run-2 dataset, 2021.]",
  "A discovery of superpartners at a future collider.",
  "ATLAS Collaboration (2021, JHEP) squark and gluino search; CMS (2020) inclusive search."),
 ])
t("cat-particles","A Final Theory","Is there a final, unified theory of all fundamental physics to be found?",
 "The dream of a theory of everything shapes the field's ambitions, but some reject it.","puzzle",[
 ("final","Final theory (a complete unified theory exists)","There is a final theory from which all fundamental laws follow.",
  ["Physics has unified forces repeatedly","Quantum gravity seems to require a single consistent framework","The search for unity has been reliably productive"],
  NS,"A demonstration that every candidate unification runs into an infinite regress.",
  "Weinberg (1992) 'Dreams of a Final Theory'; Glashow, Weinberg & Salam electroweak unification (1960s)."),
 ("tower","Effective tower (theories all the way down)","Physics may be a tower of effective theories without a final layer.",
  ["Effective field theory works without knowing the deeper layer","Every 'final' theory so far had a deeper replacement","Nothing guarantees nature has a bottom"],
  NS,"A theory that is complete and needs no further layer, and is confirmed.",
  "Wilson (1971) renormalisation group; Weinberg (1979) effective Lagrangians; Georgi (1993) effective field theory review."),
 ])
t("cat-particles","Symmetry as Foundation","Is symmetry the deepest principle of physics, or are symmetries approximate features that emerge?",
 "Gauge symmetry underlies the Standard Model, yet many symmetries are now seen as emergent.","hexagon",[
 ("fundamental","Fundamental (symmetry is the deepest principle)","Symmetry principles dictate the laws.",
  ["Noether's theorem ties symmetries to conservation laws","Gauge symmetry fixes the form of the Standard Model forces","Searching for symmetries has produced major discoveries"],
  NS,"Evidence that observed gauge symmetries are low-energy accidents.",
  "Noether (1918); Yang & Mills (1954); Coleman & Mandula (1967) no-go theorem."),
 ("emergent","Emergent (symmetries are approximate or derived)","Many symmetries are approximate and arise only at low energy.",
  ["Gauge symmetry is a redundancy of description, not a physical symmetry","Condensed matter shows symmetries emerging from disorder","Quantum gravity is expected to have no global symmetries"],
  NS,"A demonstration that fundamental symmetries cannot be emergent.",
  "Anderson (1972); Wen (2004) emergent gauge fields; Banks & Seiberg (2011) no global symmetries in quantum gravity."),
 ])
t("cat-particles","Beauty in Theory","Is mathematical elegance a reliable guide to true physical theories?",
 "Physicists from Dirac to the string era have trusted beauty; critics blame it for decades without new results.","star",[
 ("guide","Reliable guide (elegance tracks truth)","Beautiful theories have repeatedly turned out true.",
  ["Dirac's equation and general relativity were found partly by elegance","Elegance correlates with economy and depth","Mathematics proves unreasonably effective in physics"],
  NS,"A record of beautiful theories failing while ugly ones succeed.",
  "Dirac (1963, Scientific American) on the beauty of equations; Wigner (1960) 'The unreasonable effectiveness of mathematics'."),
 ("misleading","Misleading (beauty is no evidence)","Elegance is a psychological preference, not evidence.",
  ["Many beautiful theories were wrong","Aesthetic arguments have guided physics into untestable areas","Nature need not care what we find beautiful"],
  NS,"An aesthetic criterion that predicts which theories nature uses.",
  "Hossenfelder (2018) 'Lost in Math'; Kragh (2011) on beauty in physics."),
 ])
t("cat-particles","The Next Big Collider","Should physics build a next-generation collider such as the Future Circular Collider?",
 "The biggest money question in fundamental physics; it decides the field's direction for decades.","nucleus",[
 ("build","Build (a next collider such as FCC)","A Higgs factory and higher-energy machine is the clearest way to probe the unknown.",
  ["Precision Higgs measurements are guaranteed science","Colliders pay off even when no new particle is found","Without a new machine the field risks losing its expertise"],
  "The 2025 FCC feasibility study chose a 90.7 km ring; the FCC-ee first stage is costed at CHF 15.32 billion including four detectors. [Revision: FCC Feasibility Study, March 2025.]",
  "A cheaper technology reaching the same physics, or evidence of no new physics within reach.",
  "European Strategy for Particle Physics (2020) and its 2026 update naming FCC-ee as CERN's preferred next collider; US P5 report (2023) supporting an offshore Higgs factory."),
 ("wait","Wait (put the money elsewhere)","With no clear target, the money would do more elsewhere.",
  ["There is no firm prediction of new particles in reach","Smaller experiments can probe new physics more cheaply","Technology like muon or plasma colliders may soon be cheaper"],
  NS,"A strong prediction of new physics within the collider's reach.",
  "Hossenfelder (2019) arguments against FCC; Superconducting Super Collider cancellation (1993)."),
 ],[R_PHYS])

# ---------- Method and Evidence ----------
t("cat-method","Testability","Must a physical theory be testable to count as science, or can other evidence support it?",
 "The 'non-empirical confirmation' debate over string theory and the multiverse.","check",[
 ("required","Required (no test, no physics)","Theories earn their place only by risky predictions that could fail.",
  ["Falsifiability separates physics from speculation","Relaxing testability invites any theory","Physics' credibility depends on empirical discipline"],
  NS,"A case where non-empirical support reliably picked out a theory later confirmed.",
  "Popper (1959) 'The Logic of Scientific Discovery'; Ellis & Silk (2014, Nature) 'Defend the integrity of physics'."),
 ("nonempirical","Non-empirical support counts (other evidence can confirm)","Theory can gain support from lack of alternatives and unexpected explanatory links.",
  ["Physicists already trust theories like string theory for non-empirical reasons","Only-game-in-town arguments have worked before","Testing quantum gravity may take generations"],
  NS,"A demonstrably reliable non-empirical confirmation that later failed a test.",
  "Dawid (2013) 'String Theory and the Scientific Method'; Dawid (2019) meta-empirical assessment."),
 ])
t("cat-method","Mathematical Rigour","Should theoretical physics hold itself to mathematical rigour, or put physical intuition first?",
 "Quantum field theory still lacks a rigorous foundation in four dimensions; physicists split on whether it matters.","book",[
 ("rigour","Rigour (proofs and well-defined theories)","Physics needs mathematically well-defined theories, not just recipes.",
  ["Unclear foundations hide inconsistency","Rigorous results sharpen what a theory really predicts","The interacting quantum field theories of the Standard Model are not yet rigorously defined"],
  NS,"Rigorous work leaving physical understanding where it was for decades.",
  "Wightman axioms (1950s); Glimm & Jaffe (1981); Clay Millennium Problem on Yang–Mills existence and the mass gap (2000); Jaffe & Quinn (1993, Bull. AMS)."),
 ("intuition","Intuition (physical reasoning first)","Physical insight runs ahead of proof, and that is how progress is made.",
  ["Feynman diagrams and renormalisation worked before being justified","Insisting on rigour too early stalls discovery","Physics is judged by experiments, not proofs"],
  NS,"Errors from unrigorous reasoning causing a costly wrong turn.",
  "Feynman (1949) diagrams; Wilson's renormalisation group (1971); Witten's mathematical insights from physics (Fields Medal 1990)."),
 ])
t("cat-method","State of Fundamental Physics","Is fundamental physics in a crisis, or making normal hard progress?",
 "A recurrent debate since the Standard Model's completion; it shapes how the field sees itself.","warning",[
 ("crisis","Crisis (decades without new foundations)","Since the 1970s, theory has produced no confirmed new fundamental law.",
  ["The Standard Model's form has stood since the 1970s","Leading ideas made no confirmed predictions","Sociology rewards fashion over results"],
  NS,"A confirmed prediction from post-1980 fundamental theory.",
  "Smolin (2006) 'The Trouble with Physics'; Woit (2006) 'Not Even Wrong'; Hossenfelder (2018) 'Lost in Math'."),
 ("healthy","Healthy (normal hard progress)","Progress is real even if it is slow and experiments are hard.",
  ["The Higgs and gravitational waves were major confirmations","Holography and amplitudes have advanced deep understanding","Hard problems naturally take decades"],
  NS,"Further decades without a confirmed new fundamental prediction.",
  "ATLAS and CMS (2012) Higgs discovery; LIGO/Virgo (2016); Arkani-Hamed & Trnka (2014) amplituhedron."),
 ],[R_PHYS])
t("cat-method","AI in Theoretical Physics","Will AI discover new physical laws, or remain a tool that helps human theorists?",
 "Machine learning now finds equations in data; how far it goes is disputed.","robot",[
 ("discoverer","Discoverer (AI will find new laws)","AI will discover physical laws that humans miss.",
  ["Symbolic regression rediscovers known equations from data","AI explores theory spaces too large for people","Machine-found results may outpace human intuition"],
  "Udrescu & Tegmark's AI Feynman (2020, Science Advances) recovered all 100 test equations from the Feynman Lectures, against 71 for an earlier tool; independent benchmarks later found much lower recovery (about 55%) under other conditions. [Revision: 2020 paper; SRBench discussion.]",
  "AI systems failing to produce any new, confirmed law over the next decade.",
  "Udrescu & Tegmark (2020); Iten et al. (2020, PRL) SciNet; Cranmer et al. (2020) symbolic models from deep learning."),
 ("tool","Tool (AI assists, humans theorise)","AI is a powerful instrument, but theory needs understanding that only people supply.",
  ["Rediscovering known laws is not discovering new ones","Physical laws need interpretation and conceptual frameworks","Benchmarks overstate what systems can do"],
  NS,"An AI-proposed law confirmed by experiment that no human anticipated.",
  "La Cava et al. (2021) SRBench symbolic-regression benchmark."),
 ])
t("cat-method","Reduction and Emergence","Does everything follow in principle from the fundamental laws, or do new laws appear at each level?",
 "The split between high-energy and condensed-matter cultures; it affects funding and identity.","layers",[
 ("reduction","Reduction (everything follows from the fundamental laws)","All of physics follows in principle from the deepest laws.",
  ["Chemistry and condensed matter obey quantum electrodynamics","The arrows of explanation point down","Discovering the deepest laws is uniquely valuable"],
  NS,"A higher-level law shown not to follow, even in principle, from lower-level ones.",
  "Weinberg (1992) 'Dreams of a Final Theory' on explanatory arrows."),
 ("emergence","Emergence (new laws at each level)","New laws and concepts emerge at each level and cannot be derived usefully from below.",
  ["Superconductivity and the quantum Hall effect were not deduced from first principles","Universality makes microscopic details irrelevant","Each level needs its own concepts"],
  NS,"A routine derivation of complex phenomena from fundamental laws alone.",
  "Anderson (1972, Science 177) 'More is different'; Laughlin & Pines (2000, PNAS) 'The theory of everything'."),
 ])
t("cat-method","Information as Fundamental","Is information the basic stuff of physics, or always information about something physical?",
 "'It from bit' and quantum information have reshaped how many theorists think.","chip",[
 ("itfrombit","It from bit (information is basic)","Physics is fundamentally about information.",
  ["Quantum theory can be derived from information-theoretic axioms","Black-hole entropy links geometry and information","Erasing information has a physical cost"],
  NS,"An information-theoretic reconstruction that fails to give new physics.",
  "Wheeler (1989) 'Information, physics, quantum'; Landauer (1961); Chiribella, D'Ariano & Perinotti (2011) informational derivation of quantum theory."),
 ("derivative","Derivative (information is about physical stuff)","Information is always information about some physical system.",
  ["Information needs a carrier","'It from bit' blurs description with reality","Information-theoretic axioms still assume physics"],
  NS,"A successful physical theory with information as its only primitive.",
  "Timpson (2013) 'Quantum Information Theory and the Foundations of Quantum Mechanics' (information as an abstract noun, not a substance)."),
 ])
t("cat-method","Philosophy and Physics","Does philosophy help theoretical physics, or does physics do fine without it?",
 "Some physicists scorn philosophy; others credit it with key insights.","book",[
 ("useful","Useful (philosophy sharpens physics)","Philosophy clarifies concepts and sharpens physics.",
  ["Einstein credited Mach and Hume","Foundations of quantum mechanics are part-philosophical","Critiques of method need philosophical tools"],
  NS,"Evidence that philosophical work has never changed physics.",
  "Einstein (1944) letter to Thornton on philosophy; Rovelli (2018, Found. Phys.) 'Physics needs philosophy'."),
 ("useless","Useless (physics does without it)","Philosophy has not helped physics in our time.",
  ["Major discoveries came without philosophical input","Philosophy lags behind physics","Physicists can judge their own methods"],
  NS,"A clear modern case where philosophy unblocked a physics problem.",
  "Weinberg (1992) 'Against Philosophy', ch. 7 of 'Dreams of a Final Theory'; Hawking & Mlodinow (2010) 'philosophy is dead'."),
 ])

# ---------- The Physics Community ----------
t("cat-community","Big or Small Science","Should funding favour flagship facilities, or many small research groups?",
 "Flagship projects and small groups compete for the same budgets.","coin",[
 ("big","Big science (flagship facilities)","Some questions can only be answered with flagship facilities.",
  ["The Higgs and gravitational waves needed big machines","Big projects train people and drive technology","International collaboration builds trust"],
  NS,"Evidence that small groups produce more discoveries per unit of funding.",
  "Weinberg, A. M. (1961, Science) 'Impact of large-scale science on the United States'."),
 ("small","Small science (many small groups)","Many small groups produce more ideas for the money.",
  ["Many breakthroughs came from small groups","Big projects lock in priorities for decades","Diverse small groups hedge against wrong bets"],
  NS,"Evidence that small science cannot address the main open questions.",
  "Anderson (1972); Laughlin (2005) 'A Different Universe'."),
 ])
t("cat-community","String Theory's Dominance","Has string theory earned its central place, or has it crowded out alternatives?",
 "Critics in the mid-2000s made this a public row about hiring and fashion.","grid",[
 ("earned","Earned (it leads on merit)","String theory dominates because it produced the most results.",
  ["It yields deep mathematics and holography","It has more internal consistency checks than any rival","Researchers freely choose it"],
  NS,"Rival programmes getting equal resources and doing as well.",
  "Polchinski (2007) review of Smolin and Woit; Maldacena (1997)."),
 ("monoculture","Monoculture (it crowded out rivals)","Its dominance has narrowed the field and hurt alternatives.",
  ["Hiring has favoured string theorists","Rival approaches struggle for funding","Groupthink discourages dissent"],
  NS,"Data showing alternatives got fair hiring and still lagged.",
  "Smolin (2006) 'The Trouble with Physics'; Woit (2006) 'Not Even Wrong'."),
 ])
t("cat-community","Preprints and Journals","Is arXiv enough as the record of theoretical physics, or are refereed journals still needed?",
 "Theorists have relied on arXiv since 1991; journals argue that peer review still matters.","folder",[
 ("preprints","Preprints suffice (arXiv is the record)","arXiv is how theoretical physics communicates; journals add little.",
  ["Physicists read arXiv first","Refereeing is slow and often shallow","Open access is built in"],
  "arXiv received a record 42,152 new submissions in October 2026 (all fields), up from 24,226 in October 2024. [Revision: arXiv monthly-submission statistics retrieved 2026-12-01.]",
  "Evidence that unrefereed preprints are spreading serious errors.",
  "Ginsparg (1991) founding of arXiv; Ginsparg (2011, Nature) 'ArXiv at 20'."),
 ("journals","Journals needed (peer review matters)","Refereed journals provide quality control and career credit.",
  ["Refereeing catches errors","Careers and funding depend on refereed records","Journals curate for non-specialists"],
  NS,"Studies showing refereeing does not improve quality.",
  "SCOAP3 (2014) open-access consortium for particle physics journals."),
 ])
t("cat-community","Credit in Big Collaborations","Should credit in very large collaborations go to everyone alphabetically, or to specific contributors?",
 "Thousand-author papers make individual credit hard to see.","people",[
 ("collective","Collective (alphabetical lists of all members)","Everyone who contributes is an author, alphabetically.",
  ["Complex detectors need every contributor","Alphabetical order avoids status fights","Collaboration works best with shared credit"],
  "The 2015 combined ATLAS–CMS Higgs-mass paper in Physical Review Letters listed 5,154 authors, a record for one paper.",
  "Evidence that collective authorship harms early-career researchers.",
  "ATLAS and CMS Collaborations (2015, PRL 114, 191803)."),
 ("individual","Individual (credit specific contributions)","Credit should identify who did what.",
  ["Hiring committees need to see individual work","Contributor roles give fair recognition","Thousand-author lists say nothing about any one person"],
  NS,"Evidence that contributorship statements in big physics distort credit.",
  "CRediT contributor-role taxonomy (2014)."),
 ])
t("cat-community","Public Communication","Should physicists communicate bold ideas excitedly, or restrain claims to avoid hype?",
 "Wormhole and faster-than-light headlines have raised concerns about trust.","speaker",[
 ("engage","Engage boldly (excitement serves physics)","Excitement draws students and public support.",
  ["Fundamental physics depends on public funding","Big ideas inspire careers","Simplification is part of communication"],
  NS,"Evidence that excitement harms trust over time.",
  "Sagan (1980) 'Cosmos'; Hawking (1988) 'A Brief History of Time'."),
 ("restrain","Restrain hype (overclaiming harms trust)","Overclaiming damages trust in physics.",
  ["Retracted claims undermine public trust","Hype sets up false expectations","Accurate reporting is an ethical duty"],
  "The 2022 'wormhole on a quantum processor' claim (Jafferis et al., Nature) was challenged; Nature published the critique and reply in 2025.",
  "Evidence that cautious communication loses public support.",
  "BICEP2 (2014) gravitational-wave claim, later attributed to dust (2015); OPERA (2011) faster-than-light neutrinos traced to a loose cable."),
 ])
t("cat-community","Representation in Physics","Is women's and minorities' under-representation in physics due to structural barriers, or to individual choices and early education?",
 "Physics remains one of the least diverse sciences; the cause decides the fix.","people",[
 ("structural","Structural barriers (culture must change)","The culture and structure of physics drive people away.",
  ["Climate surveys report harassment and exclusion","Representation drops at each career stage","Departmental changes have raised representation"],
  "AIP data show women earned 27% of US physics bachelor's degrees in 2024–25, the highest share on record; 19% of physics doctorates went to women in the class of 2019. [Revision: AIP data for 2024–25 bachelor's and class-of-2019 PhDs.]",
  "Evidence that cultural interventions do not change representation.",
  "AIP TEAM-UP report (2020) on African American students in physics and astronomy."),
 ("choices","Individual choices (gap reflects preferences and early pipeline)","The gap reflects early education and individual preferences.",
  ["Gaps appear before university","Interests differ across groups","Departments cannot fix earlier gaps"],
  NS,"Evidence that equally prepared students leave physics at different rates.",
  "No canonical text; the pole rests on arguments from gaps that appear before university rather than on an established result."),
 ],risk=True)
t("cat-community","Setting Priorities","Should the field set priorities through community roadmaps, or through open competition for funding?",
 "Particle physics plans by consensus roadmaps; other areas compete grant by grant.","target",[
 ("roadmap","Community roadmap (P5, European Strategy)","Community roadmaps build consensus behind big projects.",
  ["Large projects need long-term commitment","Consensus persuades governments","Roadmaps balance big and small projects"],
  "The US P5 report (December 2023) recommended supporting an offshore Higgs factory; the 2026 European Strategy update names FCC-ee as CERN's preferred next flagship. [Revision: P5 December 2023; European Strategy update 2026.]",
  "Evidence that roadmaps lock out better ideas.",
  "P5 (2014, 2023) reports; European Strategy for Particle Physics (2020, 2026 update); Snowmass (2021)."),
 ("open","Open competition (fund the best ideas as they come)","Open competition funds the best ideas as they emerge.",
  ["Roadmaps entrench established groups","New ideas cannot wait years for the next plan","Competition rewards quality"],
  NS,"Evidence that open competition cannot sustain big projects.",
  "Bush (1945) 'Science, the Endless Frontier'."),
 ])
assert len(T)==42,len(T)
