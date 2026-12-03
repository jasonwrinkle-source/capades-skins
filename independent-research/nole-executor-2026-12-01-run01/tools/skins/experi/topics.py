# Expericapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving stats carry [Revision: ...].
NS = "No reliable statistic found."
CATS = [
 ("cat-evidence","Evidence and Discovery"),
 ("cat-tests","Open Questions under Test"),
 ("cat-instruments","Instruments and Scale"),
 ("cat-integrity","Data and Integrity"),
 ("cat-society","Labs, Funding and Society"),
 ("cat-careers","Careers and Training"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
R_PHYS={"network":"Reddit","name":"r/Physics","url":"https://www.reddit.com/r/Physics/"}
R_PP={"network":"Reddit","name":"r/ParticlePhysics","url":"https://www.reddit.com/r/ParticlePhysics/"}
R_ASTRO={"network":"Reddit","name":"r/Astronomy","url":"https://www.reddit.com/r/Astronomy/"}
R_FUSION={"network":"Reddit","name":"r/fusion","url":"https://www.reddit.com/r/fusion/"}
OPERA="OPERA's 2011 report of neutrinos arriving ~60 ns early (about 6σ) was traced in 2012 to a loose fibre-optic connector; the spokesperson resigned in March 2012."
BICEP="BICEP2 announced r = 0.2 primordial B-modes at a press conference on 17 March 2014; the joint BICEP2/Keck–Planck analysis (January 2015) attributed the signal largely to dust and set r < 0.12."

# ---------- Evidence and Discovery ----------
t("cat-evidence","The Five-Sigma Rule","Should every discovery claim meet one fixed five-sigma bar, or should the bar depend on the claim?",
 "Particle physics' 5σ convention defines what counts as a discovery; other fields use different bars.","dice",[
 ("fixed","Fixed 5σ (one universal bar)","One high, universal threshold protects the field from flukes.",
  ["Many 3σ effects have vanished","A fixed rule prevents special pleading","It absorbs look-elsewhere effects and underestimated systematics"],
  "The 2015–16 750 GeV diphoton excess at the LHC drew about 500 theory papers before it disappeared in the larger 2016 data set (announced at ICHEP, 5 August 2016).",
  "Evidence that a fixed bar has blocked or delayed genuine discoveries.",
  "Lyons (2013, arXiv:1310.1284) 'Discovering the significance of 5σ'; ATLAS and CMS Higgs discovery papers (2012)."),
 ("flexible","Flexible (bar scales with the claim)","Extraordinary claims need more than 5σ; well-expected ones may need less.",
  ["5σ is a convention, not a law of statistics","Prior plausibility should matter","Systematic errors, not statistics, usually decide"],
  NS,"A flexible rule being bent to let a favoured result through.",
  "Lyons (2013) proposing claim-dependent thresholds; Cousins (2017, Synthese) 'The Jeffreys–Lindley paradox and discovery criteria in high energy physics'."),
 ],[R_PP])
t("cat-evidence","Blind Analysis","Should every precision analysis be done blind, with the result hidden until the method is frozen?",
 "Blinding guards against unconscious bias, but costs time and flexibility.","eye",[
 ("mandatory","Mandatory (hide the answer until the method is fixed)","Analysts must not see the result until cuts and corrections are frozen.",
  ["Experimenter bias is real and well documented","It makes results credible to outsiders","It stops 'tuning until it looks right'"],
  "Fermilab's muon g-2 experiment kept its clock frequency hidden from analysts; corrections to earlier runs were finalised before the final data set was unblinded (result released June 2025).",
  "Evidence that blinding causes errors to be missed that open analysis would catch.",
  "Klein & Roodman (2005, Annu. Rev. Nucl. Part. Sci.) 'Blind analysis in nuclear and particle physics'; Muon g-2 Collaboration (2025)."),
 ("judgement","Judgement (blind where it helps)","Blinding is a tool, not a rule; some analyses need to see the data to debug them.",
  ["Exploratory and survey science cannot always blind","Blinding can hide real detector problems","Good cross-checks can replace it"],
  NS,"A documented bias in an unblinded analysis that changed a headline result.",
  "Discussion of blinding costs in Klein & Roodman (2005)."),
 ])
t("cat-evidence","Statistical Framework","Which statistical framework should experimental physics use to report results?",
 "Frequentist and Bayesian methods can give different answers for limits and discoveries.","scale",[
 ("frequentist","Frequentist (coverage and p-values)","Report confidence intervals with guaranteed coverage and p-values.",
  ["Results do not depend on subjective priors","Coverage is a checkable property","It is the standard of the large collaborations"],
  NS,"Frequentist limits behaving pathologically in a case that matters.",
  "Neyman (1937) confidence intervals; Feldman & Cousins (1998, Phys. Rev. D 57) unified approach."),
 ("bayesian","Bayesian (posteriors and evidence)","Use priors and posteriors; they answer the question physicists actually ask.",
  ["Physicists want the probability that a parameter lies in a range","Combining data and nuisance parameters is natural","Cosmology already works this way"],
  NS,"Prior choices driving conclusions in a high-profile case.",
  "Jeffreys (1939) 'Theory of Probability'; D'Agostini (2003) 'Bayesian Reasoning in Data Analysis'; Planck cosmological-parameter analyses."),
 ("pragmatic","Both (whichever suits the problem)","Use whichever method fits; report both when they differ.",
  ["Each framework has known failure modes","Agreement between them is reassuring","Dogma wastes time"],
  NS,"A case where mixing frameworks led to a misleading combination.",
  "Cousins (1995, Am. J. Phys. 63) 'Why isn't every physicist a Bayesian?'; Particle Data Group statistics review."),
 ])
t("cat-evidence","Reading an Anomaly","When an experiment sees an anomaly, should physicists first treat it as a signal or as an error?",
 "Anomalies drive new physics and also drive wasted effort.","warning",[
 ("signal","Signal first (take it seriously as new physics)","Anomalies deserve serious attention as possible new physics.",
  ["Many discoveries began as anomalies","Dismissing anomalies is how discoveries are missed","Theory work on anomalies sharpens tests"],
  NS,"A run of anomalies that all turned out to be errors.",
  "Davis's Homestake solar-neutrino deficit (from 1968) leading to neutrino oscillations (Super-Kamiokande 1998; SNO 2001–02); Cronin & Fitch (1964) CP violation."),
 ("systematics","Systematics first (assume an error until excluded)","Assume an unrecognised error until it has been ruled out.",
  ["Most anomalies are systematic errors","Extraordinary claims need extraordinary checks","Premature excitement damages credibility"],
  OPERA,"An anomaly dismissed as error that later proved real.",
  "OPERA Collaboration (2011, 2012); 750 GeV diphoton (2015–16)."),
 ])
t("cat-evidence","Null Results","Are null results as valuable as discoveries?",
 "Most searches find nothing; how the field values that shapes careers and publishing.","target",[
 ("valued","Valued (exclusions are discoveries about nature)","Ruling out theories is progress and should be rewarded.",
  ["Exclusions shape what theorists pursue","Michelson–Morley was a null result","Publication bias against nulls distorts the record"],
  "The LZ experiment's 2024 search (4.2 tonne-years) found no WIMP signal and set the world's strongest limits, down to 2.2×10⁻⁴⁸ cm² at 40 GeV/c². [Revision: LZ 2024 run, published PRL 2025.]",
  "Evidence that null-result papers are rarely used.",
  "Michelson & Morley (1887); LZ Collaboration (2025, PRL)."),
 ("secondary","Secondary (discoveries matter more)","Null results matter, but discoveries are what the field is for.",
  ["Funding follows discoveries","Null results are easier to produce","A limit rarely changes a field on its own"],
  NS,"A null result that transformed a field.",
  "No canonical text; the pole rests on arguments about incentives rather than an established result."),
 ])
t("cat-evidence","Independent Replication","Must a discovery be confirmed by an independent experiment before it is accepted?",
 "Two-experiment confirmation (ATLAS and CMS) is the gold standard; many fields cannot afford it.","repeat",[
 ("required","Required (a second experiment must confirm)","No discovery stands until a second, independent experiment confirms it.",
  ["Independent systematics catch hidden errors","ATLAS and CMS were built partly for this","Single-experiment claims have often failed"],
  BICEP,"A correct single-experiment discovery held back for years for lack of a second instrument.",
  "ATLAS and CMS (2012) Higgs observations; BICEP2/Keck & Planck joint analysis (2015, PRL 114, 101301)."),
 ("internal","Internal cross-checks suffice","Strong internal cross-checks can be enough where no second experiment exists.",
  ["Some facilities are unique","Waiting years for confirmation slows science","Internal cross-checks can be very strong"],
  NS,"A unique-facility claim later overturned.",
  "LIGO's first detection (2016) using two sites of one collaboration."),
 ])
t("cat-evidence","Theory-Led or Exploratory","Should experiments be designed to test specific predictions, or to look broadly for the unexpected?",
 "Searches tuned to models can miss surprises; broad searches face look-elsewhere costs.","question",[
 ("theory","Theory-led (test predictions)","Experiments should test sharp predictions.",
  ["The Higgs search succeeded by targeting a prediction","Targeted searches are more sensitive","Theory tells you where to look"],
  NS,"A major discovery missed because searches were too narrow.",
  "ATLAS and CMS (2012) Higgs discovery; Reines & Cowan (1956) neutrino detection."),
 ("exploratory","Exploratory (look everywhere)","Experiments should look broadly for anything unexpected.",
  ["Many discoveries were unexpected","Theory has been a poor guide since the Standard Model","Machine learning makes model-independent searches practical"],
  NS,"Model-independent searches producing only false alarms.",
  "Cronin & Fitch (1964); Bednorz & Müller (1986) high-temperature superconductivity; LHC Olympics 2020 (Kasieczka et al., Rep. Prog. Phys. 2021)."),
 ])

# ---------- Open Questions under Test ----------
t("cat-tests","Wide-Binary Test of Gravity","Do Gaia wide-binary stars show a departure from Newtonian gravity at low acceleration?",
 "A rare direct test of modified gravity in the Solar neighbourhood; analyses disagree sharply.","star",[
 ("mond","MOND signal (deviation found)","Wide binaries at low acceleration move faster than Newton predicts.",
  ["Several independent samples show a boost","The boost matches MOND's predicted size","It is a clean test with no dark matter involved"],
  "Chae (2023) found a gravity boost γ = 1.43 ± 0.06 for Gaia wide binaries beyond ~2,000 au, consistent with MOND; a 2024 critical review argued that noise undermines the opposing 16σ exclusion. [Revision: Gaia DR3 analyses, 2023–25.]",
  "Analyses with fully modelled hidden companions and noise showing no boost.",
  "Chae (2023, ApJ); Hernández, Chae & Aguayo-Ortiz (2024, MNRAS 533, 729) critical review of wide-binary tests."),
 ("newtonian","Newtonian (no deviation)","Wide binaries follow Newtonian gravity.",
  ["Careful modelling of hidden triples removes the signal","MOND is excluded at high significance in some analyses","Data quality cuts drive apparent boosts"],
  "Banik et al. (2024, MNRAS) analysed 8,611 Gaia DR3 wide binaries and found αgrav = −0.021 (+0.065/−0.045), consistent with Newton and excluding MOND at 16σ. [Revision: Gaia DR3, 2024.]",
  "A future data release showing a boost that survives every modelling choice.",
  "Banik et al. (2024, MNRAS 527, 4573); Pittordis & Sutherland (2023)."),
 ],[R_ASTRO])
t("cat-tests","The Distance Ladder","Is the Cepheid–supernova distance ladder reliable enough to support the Hubble tension?",
 "The Hubble tension stands or falls on distance-ladder systematics; JWST was meant to decide.","grid",[
 ("sound","Sound (the ladder is reliable)","JWST confirms the ladder; the tension is real.",
  ["JWST reproduces Hubble Space Telescope Cepheid distances","Different distance indicators agree at the ~1% level","Differences trace to supernova sample selection"],
  "Riess et al. (2024) found JWST and HST Cepheid distances agree to about 0.03 mag, and a 35-host TRGB compilation gave H0 ≈ 72.1–73.3 km/s/Mpc. [Revision: JWST analyses, 2024–25; checked 2026-12-01.]",
  "A demonstrated systematic shift in Cepheid or supernova calibration.",
  "Riess et al. (2022, ApJL 934, L7); Riess et al. (2024, arXiv:2408.11770)."),
 ("systematic","Systematics remain (the ladder may be biased)","Systematic errors in the ladder are not yet under control.",
  ["Other indicators give lower values","Crowding and dust affect Cepheid photometry","The Planck value needs no new physics"],
  "The Chicago-Carnegie Hubble Program's TRGB-based value is H0 = 70.39 ± 1.22 (stat) ± 1.33 (sys) km/s/Mpc, closer to Planck's 67.4. [Revision: Freedman et al., ApJ, May 2025.]",
  "Several independent methods converging on the high value.",
  "Freedman et al. (2019, 2025, ApJ) tip-of-the-red-giant-branch calibrations."),
 ],[R_ASTRO])
t("cat-tests","Muon g-2","Does the muon's magnetic moment still point to new physics?",
 "A two-decade anomaly that may have been resolved by better theory.","orbital",[
 ("hint","Still a hint (the data-driven tension may return)","Data-driven predictions still disagree; the case is not closed.",
  ["Data-driven and lattice predictions still disagree","Resolving the e⁺e⁻ data puzzle could restore a tension","New physics could hide in the hadronic uncertainty"],
  "The 2025 Theory Initiative white paper could not combine data-driven estimates because of tensions among e⁺e⁻ measurements, including CMD-3. [Revision: WP25, May 2025.]",
  "Data-driven estimates converging on the lattice value.",
  "Aoyama et al. (2020, Phys. Rep.) WP20; CMD-3 (2023) pion cross-section."),
 ("resolved","Resolved (no anomaly)","Lattice QCD shows the Standard Model agrees with experiment.",
  ["The lattice prediction agrees with the final measurement","Several lattice groups agree","The old discrepancy came from input data"],
  "Fermilab's final measurement (June 2025, 127 ppb) and the Theory Initiative's 2025 Standard Model value differ by 38(63)×10⁻¹¹ — no tension. [Revision: final FNAL result, June 2025; WP25.]",
  "A new data-driven or lattice result restoring a significant tension.",
  "Borsanyi et al. (2021, Nature) BMW lattice HVP; Muon g-2 Theory Initiative (2025, arXiv:2505.21476)."),
 ],[R_PP])
t("cat-tests","Neutron Lifetime Puzzle","Is the gap between 'beam' and 'bottle' measurements of the neutron lifetime new physics or a hidden error?",
 "A long-running discrepancy between two precise methods.","atom",[
 ("exotic","New physics (e.g. a dark decay channel)","The neutron may sometimes decay into undetected particles.",
  ["Both methods have survived scrutiny","A dark decay channel would explain the gap","Independent experiments keep the gap open"],
  "Beam experiments give 887.7 ± 2.2 s and magnetic-bottle UCNτ gives 877.75 s, a ~9.5 s gap (~4.6σ). [Revision: as quoted in 2025 reviews; checked 2026-12-01.]",
  "Direct searches excluding the proposed dark decays.",
  "Fornal & Grinstein (2018, PRL) dark-decay proposal; Yue et al. (2013, PRL) NIST beam result."),
 ("systematic","Systematic (one method has a hidden error)","An unknown systematic, probably in the beam method, explains the gap.",
  ["Dark-decay searches have found nothing","A new pulsed-beam measurement agrees with bottles","Beam experiments have fewer independent checks"],
  "J-PARC's pulsed-beam measurement gave 877.2 (+4.4/−4.0) s, consistent with bottle values and 2.3σ from the proton-trap beam average. [Revision: Fuwa et al., arXiv:2412.19519, December 2024.]",
  "A second independent beam result confirming 888 s.",
  "Gonzalez et al. (2021, PRL) UCNτ; Fuwa et al. (2024)."),
 ])
t("cat-tests","Sterile Neutrinos","Do short-baseline neutrino anomalies point to a sterile neutrino?",
 "LSND and MiniBooNE anomalies motivated decades of searches.","wave",[
 ("alive","Alive (sterile neutrinos may still explain anomalies)","Sterile neutrinos, perhaps in richer models, may still explain the anomalies.",
  ["The anomalies themselves are unexplained","More complex sterile models remain allowed","The gallium anomaly persists"],
  NS,"Full exclusion of multi-sterile and decaying-sterile models.",
  "LSND (2001); MiniBooNE (2018, PRL); BEST (2022) gallium anomaly."),
 ("ruledout","Ruled out (no light sterile neutrino)","The single light sterile neutrino explanation is dead.",
  ["MicroBooNE excluded it with two beams","Cosmology disfavours extra light neutrinos","Simpler explanations of the anomalies exist"],
  "MicroBooNE (Nature, published 3 December 2025) excluded the single light sterile neutrino explanation of LSND and MiniBooNE at 95% CL, using two beams. [Revision: 2025 analysis using ~60% of MicroBooNE data.]",
  "A confirmed oscillation signal at short baseline.",
  "MicroBooNE Collaboration (2025, Nature)."),
 ],[R_PP])
t("cat-tests","Dark Matter Search Strategy","Should dark-matter searches scale up flagship detectors, or diversify into many small experiments?",
 "Big xenon detectors near the 'neutrino fog' compete with axion and light-dark-matter ideas.","galaxy",[
 ("scaleup","Scale up (next-generation WIMP detectors)","Build the next large xenon detector to reach the neutrino fog.",
  ["WIMPs remain well motivated","Large detectors have proven technology","They also do neutrino physics"],
  "The proposed XLZD observatory would hold 60 tonnes (optionally 80) of liquid xenon, after LZ's 2024 null result. [Revision: XLZD Design Book, EPJC 2025.]",
  "Continued null results reaching the neutrino fog.",
  "LZ (2025, PRL); XLZD Collaboration (2025, Eur. Phys. J. C)."),
 ("diversify","Diversify (axions, light dark matter, small experiments)","Spread effort across many cheaper, varied experiments.",
  ["The parameter space is vast","Small experiments innovate faster","Axions are well motivated too"],
  "ADMX's 2025 run (1.10–1.31 GHz) found no axion and excluded KSVZ axions even at fractional dark-matter densities. [Revision: arXiv:2504.07279, 2025.]",
  "A WIMP detection in a large detector.",
  "Peccei & Quinn (1977); Sikivie (1983) haloscope; ADMX Collaboration (2025)."),
 ])
t("cat-tests","Quantum Gravity in the Lab","Can table-top experiments test whether gravity is quantum within this generation?",
 "Proposals to entangle masses through gravity have made quantum gravity a lab question.","link",[
 ("reach","Within reach (tabletop tests this generation)","Lab tests of quantum gravity can be done within a generation.",
  ["Mass superpositions are growing fast","Gravitational entanglement proposals are concrete","Precision gravity has reached small masses"],
  "In 2023 a 16-microgram mechanical oscillator was placed in a Schrödinger-cat state, the largest mass then superposed. [Revision: Bild et al., Science 2023.]",
  "Decoherence barriers proving insurmountable.",
  "Bose et al. (2017, PRL); Marletto & Vedral (2017, PRL); Bild et al. (2023, Science)."),
 ("distant","Decades away","The required masses and isolation are decades away.",
  ["Required masses are far beyond today's superpositions","Decoherence grows fast with size","Casimir and electromagnetic backgrounds swamp gravity"],
  NS,"A demonstrated gravitational interaction between superposed masses.",
  "Westphal et al. (2021, Nature) gravity between 90 mg masses."),
 ])
t("cat-tests","Testing Collapse Models","Are experiments testing spontaneous wavefunction collapse worth pursuing?",
 "Collapse models make falsifiable predictions; experiments have started to rule some out.","target",[
 ("worthwhile","Worthwhile (cheap tests of a deep question)","Tests of collapse are cheap and probe a deep question.",
  ["Collapse models make clean predictions","Underground experiments have already ruled out some","Results constrain quantum foundations broadly"],
  "Donadi et al. (2021, Nature Physics) found no collapse-induced radiation at Gran Sasso, ruling out the parameter-free Diósi–Penrose model.",
  "Remaining models moved beyond any reachable regime.",
  "Ghirardi, Rimini & Weber (1986); Donadi et al. (2021, Nat. Phys.)."),
 ("lowpriority","Low priority (adjustable models can always retreat)","Collapse models can always retreat by adjusting parameters.",
  ["Free parameters let models dodge each bound","Standard quantum mechanics passes every test","Money is better spent elsewhere"],
  NS,"A positive collapse signal.",
  "Carlesso et al. (2022, Nat. Phys.) review of non-interferometric tests."),
 ])

# ---------- Instruments and Scale ----------
t("cat-instruments","Collider after the LHC","What kind of collider should follow the LHC?",
 "The choice will shape particle physics for 50 years.","nucleus",[
 ("circular","Circular (FCC-ee)","A large circular Higgs factory, later a hadron collider.",
  ["Highest luminosity for Higgs, Z and top","The tunnel can host a 100 TeV machine later","CERN has the expertise"],
  "The 2025 feasibility study chose a 90.7 km ring with FCC-ee costed at CHF 15.32 billion; the 2026 European Strategy update names it CERN's preferred next collider. [Revision: March 2025 study; 2026 strategy update.]",
  "Cost growth or a cheaper alternative reaching the same physics.",
  "FCC Feasibility Study (2025); European Strategy for Particle Physics (2026 update)."),
 ("linear","Linear (ILC or CLIC)","A linear electron–positron collider.",
  ["Cheaper to start","Upgradeable in energy","Polarised beams aid precision"],
  NS,"A host government committing funding.",
  "ILC Technical Design Report (2013); CLIC Conceptual Design Report (2012)."),
 ("muon","Muon collider","A muon collider reaching 10 TeV in a compact ring.",
  ["High energy in a small footprint","Muons avoid synchrotron losses","It excites a new generation"],
  "The US P5 report (December 2023) recommended vigorous R&D toward a 10 TeV parton-centre-of-mass collider including a muon collider — the 'muon shot'. [Revision: P5 2023.]",
  "Unsolved cooling or neutrino-radiation problems.",
  "P5 (2023); International Muon Collider Collaboration studies."),
 ],[R_PP])
t("cat-instruments","Tabletop or Big Machines","Can tabletop precision experiments compete with big machines in finding new physics?",
 "Atomic and molecular experiments now probe energy scales beyond the LHC indirectly.","chip",[
 ("tabletop","Tabletop (precision can rival colliders)","Precision experiments can find new physics more cheaply.",
  ["Electron EDM limits probe scales beyond the LHC","Small teams innovate rapidly","Costs are tiny by comparison"],
  "JILA's 2023 measurement set |de| < 4.1×10⁻³⁰ e·cm, improving on ACME's 2018 limit of 1.1×10⁻²⁹ by about 2.4×. [Revision: Roussy et al., Science 2023.]",
  "Precision results that cannot be interpreted without colliders.",
  "ACME (2018, Nature 562); Roussy et al. (2023, Science 381)."),
 ("bigmachine","Big machines indispensable","Only big machines produce new particles directly.",
  ["Indirect limits do not identify new particles","Colliders measure many things at once","Only direct production proves new particles"],
  NS,"A tabletop discovery of new physics.",
  "ATLAS and CMS (2012)."),
 ])
t("cat-instruments","Next Gravitational-Wave Detectors","Should the next generation of gravitational-wave astronomy prioritise ground-based or space-based detectors?",
 "Einstein Telescope and Cosmic Explorer compete with LISA for attention and money.","wave",[
 ("ground","Ground first (Einstein Telescope, Cosmic Explorer)","Third-generation ground detectors offer the biggest gain soonest.",
  ["They see far more events","Proven technology","They can be upgraded"],
  "The Einstein Telescope site has not been chosen; Sardinia, the Meuse-Rhine region and Lusatia remain candidates with a decision planned for 2027. [Revision: ET website, checked 2026-12-01.]",
  "Funding or site delays pushing ground detectors past LISA.",
  "LIGO/Virgo (2016) first detection; Einstein Telescope Conceptual Design (2011)."),
 ("space","Space first (LISA)","LISA opens a frequency band no ground detector can reach.",
  ["Supermassive black-hole mergers are only visible from space","LISA is already adopted","Complementary science"],
  "ESA formally adopted LISA on 25 January 2024, with launch planned for 2035. [Revision: ESA, January 2024.]",
  "Major LISA cost overruns or delays.",
  "LISA Pathfinder (2016, PRL); ESA LISA adoption (2024)."),
 ])
t("cat-instruments","Satellite Constellations","Should satellite mega-constellations be regulated to protect astronomy?",
 "Bright satellites streak telescope images; operators and astronomers disagree on remedies.","star",[
 ("regulate","Regulate (protect the sky)","Rules on brightness and numbers are needed.",
  ["Streaks contaminate survey images","The night sky is a shared resource","Voluntary measures are not enough"],
  "Jonathan McDowell's satellite catalogue counted 11,177 active Starlink satellites in orbit (of 17,316 active satellites) on 26 November 2026; SpaceX's own last published figure was 'more than 7,800' (June 2025). Rubin Observatory simulations of 40,000 low-orbit satellites predict trails in about 10% of images. [Revision: McDowell catalogue data as of 2026-11-26 — independent catalogue, no current official count; Rubin FAQ.]",
  "Mitigation software removing nearly all impact.",
  "McDowell (2020, ApJL) on the Starlink constellation; IAU CPS reports."),
 ("adapt","Adapt (astronomy can mitigate)","Astronomy can adapt with software and scheduling.",
  ["Satellites bring broadband to remote areas","Streak masking is improving","Operators have darkened satellites"],
  NS,"Survey science losses that mitigation cannot fix.",
  "SpaceX darkening measures (2020); Rubin streak-masking pipeline."),
 ],[R_ASTRO])
t("cat-instruments","Detector R&D Funding","Should detector R&D be funded generously as open-ended research, or tied to specific projects?",
 "Most detector innovation happens before projects are approved.","gear",[
 ("bluesky","Blue-sky (fund generic R&D)","Fund open-ended instrument research.",
  ["Breakthrough technologies came from generic R&D","Projects are too late to change technology","Instrument people need stable careers"],
  NS,"Generic R&D producing little that projects use.",
  "Charpak (1968) multiwire proportional chamber; CERN RD collaborations."),
 ("project","Project-driven (fund what a project needs)","Tie R&D to specific approved projects.",
  ["Projects provide focus and deadlines","Accountability is clearer","Funding is limited"],
  NS,"Projects stalling for lack of earlier R&D.",
  "No canonical text; the pole rests on funding-accountability arguments."),
 ])
t("cat-instruments","Quantum Sensors","Will quantum sensors transform experimental physics, or bring incremental gains?",
 "Atomic clocks, magnetometers and interferometers are entering many fields.","orbital",[
 ("transformative","Transformative (quantum sensors will reshape experiments)","Quantum sensors will reshape many experiments.",
  ["Clocks now test gravity over centimetres","Sensors are reaching dark-matter searches","Quantum-limited measurement is spreading"],
  NS,"Quantum sensors failing to beat classical sensors outside the lab.",
  "Bothwell et al. (2022, Nature) gravitational redshift across a millimetre-scale atomic sample; Degen, Reinhard & Cappellaro (2017, Rev. Mod. Phys.)."),
 ("incremental","Incremental (useful but overhyped)","Quantum sensors bring incremental gains, not a revolution.",
  ["Many advantages vanish outside shielded labs","Classical sensors keep improving","Hype follows quantum funding"],
  NS,"A field-transforming measurement by quantum sensors.",
  "No canonical text; the pole rests on engineering arguments."),
 ])
t("cat-instruments","Accelerator Technology","Should accelerator research focus on plasma wakefield acceleration, or on proven radio-frequency technology?",
 "Plasma accelerators promise huge gradients; RF cavities are mature.","spark",[
 ("plasma","Plasma acceleration (next frontier)","Plasma accelerators will shrink machines dramatically.",
  ["Gradients are a thousand times higher","Compact accelerators would cut costs","Demonstrations are advancing quickly"],
  "BELLA (2019, PRL) accelerated electrons to 7.8 GeV in a 20 cm plasma; CERN's AWAKE accelerated electrons to about 2 GeV in a proton-driven 10 m plasma (2018).",
  "Beam-quality and efficiency problems remaining unsolved.",
  "Tajima & Dawson (1979, PRL); Gonsalves et al. (2019, PRL 122, 084801); AWAKE (2018, Nature)."),
 ("rf","Conventional RF (proven path)","Proven radio-frequency technology is the reliable path.",
  ["Plasma beams lack quality and repetition rate","Every working collider uses RF","Superconducting RF keeps improving"],
  NS,"A plasma accelerator delivering collider-quality beams.",
  "Padamsee (2009) on superconducting RF; LHC design report (2004)."),
 ])

# ---------- Data and Integrity ----------
t("cat-integrity","Open Data","Should experiments release their full data to the public?",
 "Open data enables reuse and checks but costs effort.","folder",[
 ("release","Release (public data, after a delay)","Release full data to everyone after a reasonable delay.",
  ["Public money funds the data","Outsiders find new results","Openness builds trust"],
  "The LHC experiments endorsed CERN's open-data policy in December 2020; CMS has released nearly 5 petabytes of real and simulated data. [Revision: CMS decade-of-open-data note; checked 2026-12-01.]",
  "Evidence of misuse or misinterpretation of released data.",
  "CERN Open Data Policy (2020)."),
 ("restricted","Restricted (collaboration first)","Collaborations should control data that they built the instruments to collect.",
  ["Builders deserve first use","Data need expertise to analyse","Releasing data well is costly"],
  NS,"A major result from outside analysis of open data.",
  "No canonical text; the pole rests on arguments about builders' credit and data quality."),
 ])
t("cat-integrity","Machine Learning in Analysis","Should experiments embrace machine learning in core analyses, or restrict it to where it can be understood?",
 "Deep learning now tags jets and finds anomalies; physicists worry about black boxes.","robot",[
 ("embrace","Embrace (ML improves sensitivity)","Machine learning improves sensitivity and should be used widely.",
  ["Taggers outperform hand-built variables","Anomaly detection widens searches","Calibration controls the risks"],
  NS,"ML-driven errors in a published result.",
  "ATLAS GN2 transformer flavour tagging; Shlomi, Battaglia & Vlimant (2021) graph networks; Kasieczka et al. (2021) LHC Olympics."),
 ("caution","Caution (interpretability first)","Use ML only where it can be understood and validated.",
  ["Black boxes hide systematics","Simulation mismodelling can be learned","Reviewers cannot check what they cannot see"],
  NS,"Standard validation catching every ML pitfall.",
  "'Unknown unknowns: model misspecification in machine learning for physics' (2026 preprint, arXiv:2608.13633)."),
 ])
t("cat-integrity","Announcing Results","Should big results be announced publicly before peer review?",
 "Press conferences before review have produced both triumphs and embarrassments.","speaker",[
 ("announce","Announce when ready (seminar or press)","Announce results when the collaboration is confident.",
  ["The Higgs was announced at a seminar before review","Collaboration review is rigorous","The public wants timely news"],
  OPERA,"A long run of announcements that held up.",
  "CERN Higgs seminar (4 July 2012); LIGO announcement (11 February 2016)."),
 ("wait","Wait for peer review","Wait for peer review before public announcement.",
  ["Retractions damage trust","External referees catch errors","Hype distorts public understanding"],
  BICEP,"Peer review missing errors that public scrutiny would catch.",
  "BICEP2 (2014) and joint analysis (2015); OPERA (2011–12)."),
 ])
t("cat-integrity","Policing Extraordinary Claims","Does physics correct extraordinary claims well enough, or does it need reform?",
 "Recent superconductivity scandals tested the system.","shield",[
 ("selfcorrect","Self-correcting (replication works)","Replication and scrutiny catch false claims quickly.",
  ["LK-99 was debunked within weeks","Retractions do happen","Open preprints speed scrutiny"],
  "Independent groups showed within weeks in 2023 that LK-99's apparent transition came from a copper-sulfide impurity, not superconductivity.",
  "False claims lasting years before correction.",
  "Nature news (August 2023) on LK-99; Matter (2023) Cu₂S first-order transition."),
 ("reform","Needs reform (journals and institutions act too slowly)","Journals and institutions are too slow to act on misconduct.",
  ["Dias's papers stayed in print for years","Investigations are slow","Journals resist retractions"],
  "Nature retracted Dias's 2023 room-temperature-superconductor paper in November 2023; a University of Rochester investigation (February 2024) found fabrication and falsification, and he left the university in 2024.",
  "Faster, transparent misconduct procedures.",
  "Nature (2023) retraction notice; University of Rochester investigation report (2024)."),
 ])
t("cat-integrity","Reproducibility in Physics","Is physics free of a reproducibility crisis, or should it be concerned?",
 "Physics is often held up as a model; others see warning signs.","repeat",[
 ("sound","Sound (physics reproduces well)","Physics results reproduce well.",
  ["Multiple experiments routinely cross-check","Fundamental constants agree across methods","Collaboration review is strict"],
  NS,"Systematic surveys showing poor reproducibility in physics.",
  "CODATA consistency of fundamental constants."),
 ("concern","Concern (hidden problems exist)","Physics has hidden reproducibility problems.",
  ["Small-lab condensed-matter results often fail","Code and data are rarely shared","Incentives reward novelty"],
  NS,"Surveys showing high reproducibility.",
  "LK-99 (2023) and Dias (2023) episodes; Baker (2016, Nature) survey across sciences."),
 ])
t("cat-integrity","Reviewing Collaboration Papers","Is a big collaboration's internal review enough, or are external referees still essential?",
 "Thousand-author papers pass many internal reviews before submission.","people",[
 ("internal","Internal review is enough","Internal review in large collaborations is more rigorous than any external referee.",
  ["Internal review involves hundreds of experts","External referees cannot see the data","Journal review adds little"],
  "The 2015 combined ATLAS–CMS Higgs-mass paper listed 5,154 authors.",
  "External referees finding major errors.",
  "ATLAS and CMS (2015, PRL 114, 191803)."),
 ("external","External referees essential","Independent external review is still essential.",
  ["Groupthink happens inside collaborations","Outsiders bring fresh eyes","Journals provide independent accountability"],
  NS,"External review adding nothing over a decade.",
  "No canonical text; the pole rests on independence arguments."),
 ])

# ---------- Labs, Funding and Society ----------
t("cat-society","Fusion Timeline","Will fusion power reach the grid soon, or is it still decades away?",
 "Ignition has been achieved; power plants are another matter.","sun",[
 ("soon","Soon (2030s–2040s)","Fusion power plants are within reach in the 2030s or 2040s.",
  ["NIF reached ignition and then more than quadrupled its target gain","Private firms are building prototypes","High-field magnets shrink tokamaks"],
  "NIF produced 3.15 MJ from 2.05 MJ of laser energy in December 2022 and a record 8.6 MJ from 2.08 MJ (gain 4.13) on 7 April 2025. [Revision: April 2025 record.]",
  "Repeated delays of prototype plants.",
  "Lawson (1957) criterion; NIF ignition (2022, PRL 2024); Creely et al. (2020, J. Plasma Phys.) SPARC."),
 ("distant","Distant (decades away)","Grid fusion remains decades away.",
  ["NIF's wall-plug energy balance is far from positive","ITER keeps slipping","Materials and tritium problems are unsolved"],
  "NIF's 2022 shot used about 300 MJ from the grid; ITER's 2024 baseline puts research operations in 2034 and deuterium–tritium operation in 2039. [Revision: ITER 2024 baseline.]",
  "A private plant delivering net electricity on schedule.",
  "ITER baseline (2024)."),
 ],[R_FUSION])
t("cat-society","Public or Private Fusion","Should fusion development be led by private companies or by public programmes?",
 "Private fusion investment has grown fast; public megaprojects are slow.","coin",[
 ("private","Private lead","Private companies will move faster.",
  ["Competition drives speed","Private capital is flowing","Public projects are bureaucratic"],
  "The Fusion Industry Association's 2025 report lists total private fusion funding to date of about $8.97 billion. [Revision: FIA 2025 report.]",
  "Private firms missing milestones repeatedly.",
  "Fusion Industry Association (2025); Commonwealth Fusion Systems SPARC programme."),
 ("public","Public lead","Public programmes should lead fusion.",
  ["Fusion needs decades of basic research","Public results are shared openly","Private firms overpromise"],
  NS,"A private firm delivering net power first.",
  "ITER Organization; JET's final deuterium–tritium campaign set a record 69.26 MJ in one pulse (2024)."),
 ],[R_FUSION])
t("cat-society","Military Funding of Physics","Is military funding of physics research acceptable?",
 "Defence agencies have funded physics since the Second World War.","shield",[
 ("acceptable","Acceptable","Defence money funds good science.",
  ["Lasers and GPS came partly from defence funding","Basic research is publishable","Defence agencies fund long-term work"],
  NS,"Defence funding steering research toward harm.",
  "Forman (1987, Hist. Stud. Phys. Biol. Sci.) 'Behind quantum electronics'."),
 ("avoid","Avoid","Physicists should avoid military funding.",
  ["Research can feed weapons","Secrecy conflicts with open science","Military priorities distort fields"],
  NS,"Evidence that military funding has no effect on research direction.",
  "Russell–Einstein Manifesto (1955); Pugwash Conferences."),
 ])
t("cat-society","Science across Sanctions","Should scientific collaborations continue with countries under sanctions?",
 "CERN's break with Russia tested the ideal of science without borders.","link",[
 ("open","Keep collaborating","Science should keep collaborating across borders.",
  ["Science diplomacy builds peace","Individual scientists are not their governments","Collaboration loses expertise"],
  NS,"Collaboration being used to support aggression.",
  "CERN Convention (1953) on peaceful purposes; SESAME light source (Middle East)."),
 ("suspend","Suspend","Institutional ties should end when a state wages aggression.",
  ["Institutions should not legitimise aggression","Sanctions need to be credible","Individuals can still participate"],
  "CERN ended its cooperation agreements with Belarus on 27 June 2024 and with Russia on 30 November 2024, while scientists of those nationalities with other affiliations continue.",
  "Suspension harming science without effect on policy.",
  "CERN Council decision (15 December 2023)."),
 ])
t("cat-society","Facilities' Carbon Footprint","Should physics facilities treat their carbon footprint as a top priority?",
 "Big machines consume a city's worth of electricity.","leaf",[
 ("priority","Priority","Facilities must cut their footprint.",
  ["Physics should lead on climate","Energy costs threaten budgets","Public support depends on it"],
  "CERN used 1.290 TWh of electricity in 2024, with the LHC taking about 55%. [Revision: CERN Environment Report 2023–2024.]",
  "Footprint cuts that cripple science.",
  "CERN Environment Reports (2021–2024)."),
 ("secondary","Secondary (science comes first)","The science justifies the energy; footprint is secondary.",
  ["Physics' footprint is small globally","Spin-off technologies save energy","Efficiency gains are already made"],
  NS,"Evidence that facility emissions matter significantly.",
  "No canonical text; the pole rests on proportionality arguments."),
 ])
t("cat-society","Cost Overruns","Are cost overruns an acceptable price of frontier facilities?",
 "Flagship projects routinely exceed budgets and schedules.","coin",[
 ("accept","Accept (frontier science is uncertain)","Overruns are the price of building what has never been built.",
  ["First-of-a-kind facilities cannot be costed precisely","JWST delivered spectacular science","Cancellation wastes sunk investment"],
  "JWST's 1997 estimate was about $500 million for a 2007 launch; it cost about $10 billion and launched on 25 December 2021.",
  "Overruns repeatedly undermining entire programmes.",
  "JWST (NASA); LIGO's decades-long development."),
 ("cap","Cap (strict limits and cancellation)","Strict cost caps and willingness to cancel are needed.",
  ["Overruns crowd out other science","Caps force discipline","Honest estimates require consequences"],
  NS,"Caps killing projects that would have succeeded.",
  "Superconducting Super Collider cancellation (1993)."),
 ])
t("cat-society","Access to User Facilities","Should beam time at major facilities be granted purely by open merit review?",
 "Light sources, neutron sources and telescopes serve thousands of users.","gear",[
 ("merit","Merit review (open, free access)","Allocate time by open, international merit review.",
  ["Best science wins","Open access maximises output","Users from small institutions get a chance"],
  NS,"Merit review entrenching established groups.",
  "Practice at synchrotron and neutron user facilities."),
 ("host","Host priority (funders' researchers first)","Countries that fund facilities should get priority.",
  ["Funders need a return","Domestic users sustain support","Reciprocity is fair"],
  NS,"Host priority reducing science quality.",
  "No canonical text; the pole rests on funding-return arguments."),
 ])

# ---------- Careers and Training ----------
t("cat-careers","Credit for Instrument Builders","Should building instruments count as research for hiring and promotion?",
 "Detector builders often struggle to get credit compared with analysts.","gear",[
 ("research","Research (instrument building is science)","Building instruments is research and should count as such.",
  ["Instruments make discoveries possible","Builders' skills are scarce","Without credit, talent leaves"],
  NS,"Evidence that instrument builders already get fair credit.",
  "Galison (1997) 'Image and Logic'."),
 ("support","Support (papers remain the measure)","Publications remain the fair measure of research.",
  ["Papers are comparable across candidates","Instrument work is credited in technical papers","Hiring needs clear criteria"],
  NS,"Better instrument credit improving discoveries.",
  "No canonical text; the pole rests on assessment arguments."),
 ])
t("cat-careers","Postdoctoral Years","Are long postdoctoral periods a necessary apprenticeship, or a problem to fix?",
 "Experimental physicists often spend many years in temporary positions.","clock",[
 ("reform","Reform (shorten and stabilise)","Long postdocs waste talent and should be reformed.",
  ["Talented people leave","Temporary contracts disrupt lives","Staff-scientist roles are underused"],
  NS,"Shorter postdocs harming research quality.",
  "National Academies (2014) 'The Postdoctoral Experience Revisited'."),
 ("apprenticeship","Apprenticeship (necessary training)","Postdocs are a necessary apprenticeship.",
  ["Independence takes time","Mobility spreads ideas","Selection needs a track record"],
  NS,"Evidence that long postdocs do not improve outcomes.",
  "No canonical text; the pole rests on training arguments."),
 ])
t("cat-careers","Teaching Labs","Should introductory physics labs teach experimental skills, or reinforce lecture concepts?",
 "Evidence suggests traditional labs add little to concept learning.","school",[
 ("skills","Skills and inquiry","Labs should teach experimentation: design, data and judgement.",
  ["Traditional labs add little to concept learning","Skills transfer to research","Students engage more with open tasks"],
  "Holmes & Wieman (2018, Physics Today) found traditional labs gave no measurable gain in content learning across nine courses and nearly 3,000 students.",
  "Skills-focused labs failing to improve skills.",
  "Holmes & Wieman (2018); Holmes, Wieman & Bonn (2015, PNAS) critical-thinking labs."),
 ("concepts","Reinforce concepts","Labs should reinforce what students learn in lectures.",
  ["Concepts are the foundation","Structured labs are easier to run","Many students will not become experimentalists"],
  NS,"Further evidence that concept labs fail.",
  "No canonical text; the pole rests on curricular arguments."),
 ])
t("cat-careers","Careers in Mega-Collaborations","Is a career in a thousand-person collaboration a good path for young physicists?",
 "Collaborations give access to frontier science but obscure individual contributions.","people",[
 ("good","Good path","Big collaborations give access to frontier science and training.",
  ["Unique science","Broad training","Strong networks"],
  "The combined ATLAS–CMS Higgs-mass paper (2015) had 5,154 authors.",
  "Evidence that collaboration members struggle to get jobs.",
  "ATLAS and CMS (2015)."),
 ("risky","Risky","Individual visibility suffers in giant collaborations.",
  ["Contributions are hard to show","Projects take decades","Small labs build independence"],
  NS,"Evidence that collaboration alumni do well.",
  "No canonical text; the pole rests on career arguments."),
 ])
t("cat-careers","Lab and Collaboration Culture","Should labs and collaborations adopt formal codes of conduct with enforcement?",
 "Harassment and exclusion cases have prompted formal codes in many collaborations.","seal",[
 ("formal","Formal codes and enforcement","Formal codes with enforcement are needed.",
  ["Informal norms failed many people","Clear rules protect everyone","Codes help retain under-represented groups"],
  NS,"Codes failing to change behaviour.",
  "APS Code of Conduct; AIP TEAM-UP report (2020)."),
 ("informal","Informal norms suffice","Informal norms and good leadership suffice.",
  ["Bureaucracy discourages openness","Good leaders matter more","Codes can be misused"],
  NS,"Informal approaches failing.",
  "No canonical text; the pole rests on organisational arguments."),
 ])
t("cat-careers","Citizen Science","Can citizen scientists make real research contributions to physics?",
 "Volunteers classify galaxies and search for pulsars.","people",[
 ("research","Real research","Citizen scientists make real discoveries.",
  ["Einstein@Home volunteers' computers found pulsars","Volunteers spot anomalies algorithms miss","It scales human judgement"],
  "Zooniverse has more than 3 million registered volunteers; Einstein@Home has found 94 pulsars (55 radio, 39 gamma-ray). [Revision: as reported by NASA and AEI; checked 2026-12-01.]",
  "Citizen contributions becoming redundant with ML.",
  "Lintott et al. (2008, MNRAS) Galaxy Zoo; Einstein@Home pulsar discoveries (Max Planck Institute for Gravitational Physics)."),
 ("outreach","Mainly outreach","Its main value is outreach and engagement.",
  ["Machine learning outperforms volunteers","Quality control is costly","Discoveries are rare"],
  NS,"Continued citizen discoveries.",
  "No canonical text; the pole rests on cost-benefit arguments."),
 ])
t("cat-careers","Leaving Academia","Is leaving academia for industry a success or a loss for physics?",
 "Most physics PhDs who take permanent jobs go to the private sector.","arrow",[
 ("success","Success","Industry careers are a success of physics training.",
  ["Physicists are valued widely","Industry funds innovation","Not everyone should be a professor"],
  "About 73–74% of US physics PhDs taking potentially permanent positions initially worked in the private sector. [Revision: AIP data for the classes of 2017–18.]",
  "Evidence that industry careers drain academic talent.",
  "AIP Statistical Research (2020) 'Where do new PhDs work?'."),
 ("loss","Loss","Losing trained physicists harms research.",
  ["Training investment is lost","The best leave for pay","Labs lose continuity"],
  NS,"Evidence that departures do not harm research.",
  "No canonical text; the pole rests on workforce arguments."),
 ])
assert len(T)==42,len(T)
