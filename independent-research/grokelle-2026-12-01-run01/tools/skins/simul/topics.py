# Simulcapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving stats carry [Revision: ...].
NS = "No reliable statistic found."
KNONE = "No single key text identified; the position is held in practice (see §5)."
CATS = [
 ("cat-trust","Trusting Simulations"),
 ("cat-first","First Principles at Scale"),
 ("cat-ml","Machine Learning in Simulation"),
 ("cat-earth","Climate, Plasma and the Cosmos"),
 ("cat-infra","Software, Hardware and Energy"),
 ("cat-policy","Institutions and Policy"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_PHYS,R_HPC,R_CFD,R_QC,R_ML,R_PP,R_CLIM,R_FUS,R_ASTRO=R("Physics"),R("HPC"),R("CFD"),R("QuantumComputing"),R("MachineLearning"),R("ParticlePhysics"),R("climatechange"),R("fusion"),R("Astronomy")
JULIA={"network":"Discourse","name":"Julia Discourse","url":"https://discourse.julialang.org/"}
TOP500="On the November 2026 TOP500 list (68th edition, 16 November 2026) LineShine (NSC Shenzhen, China) is No. 1 at 2.198 EFlop/s HPL drawing 42.2 MW; El Capitan is No. 2 at 1.809 EFlop/s (29.7 MW), Frontier No. 3 at 1.353, Aurora No. 4 at 1.012 and JUPITER Booster No. 5 at 1.000 — five HPL exascale systems; the top ten were unchanged since June 2026. [Revision: TOP500 November 2026.]"
GREEN="The November 2026 Green500 is led by KAIROS (Toulouse, 73.28 GFlops/W, 46 kW); El Capitan runs at 60.94 GFlops/W and LineShine at 52.07 GFlops/W. [Revision: Green500 November 2026.]"
G2="The Muon g-2 Theory Initiative's 2025 White Paper (arXiv:2505.21476) bases its Standard Model value 116 592 033(62)×10⁻¹¹ on a lattice-QCD average for leading hadronic vacuum polarisation (7132(61)×10⁻¹¹); Fermilab's final measurement (June 2025, 127 ppb) is 116 592 070.5(14.8)×10⁻¹¹, a difference of 38(63)×10⁻¹¹. [Revision: WP25, May 2025; Fermilab final result, June 2025.]"
CMD3="CMD-3's 2023 pion form-factor measurement gives a larger two-pion cross-section than earlier experiments, conflicting with KLOE by roughly 5σ near the ρ peak and with BaBar by 2–3σ, so WP25 could not combine data-driven estimates into one number. [Revision: CMD-3 PRL 132, 231903 (2024); EPJC 84 (2024) review of tensions.]"

# ---------- Trusting Simulations ----------
t("cat-trust","Verification and Validation","Should every simulation used for a physics claim go through formal verification, validation and uncertainty quantification (VVUQ)?",
 "VVUQ is codified in engineering and weapons science but applied unevenly in academic physics.","check",[
 ("formal","Formal VVUQ (a documented process)","Claims need verified code, validated models and quantified uncertainty.",
  ["Unquantified numerical error can masquerade as physics","Regulators and funders need a defensible process","It forces explicit statements of the domain of validity"],
  "The US Stockpile Stewardship Program has certified nuclear weapons without explosive testing since the last US test (Divider, 23 September 1992), relying on simulation validated against historical test data and subcritical experiments.",
  "A domain where formal VVUQ added cost without catching any errors that expert review would have missed.",
  "Oberkampf & Roy (2010) *Verification and Validation in Scientific Computing*; National Research Council (2012) *Assessing the Reliability of Complex Models*."),
 ("judgement","Expert judgement (fit to purpose)","Experienced modellers judge adequacy; rigid protocols do not fit research codes.",
  ["Research codes change faster than formal processes","Validation data often do not exist for frontier regimes","Oreskes et al. argued numerical models cannot be strictly 'verified' at all"],
  NS,"A published result overturned because a missing VVUQ step would have caught the error.",
  "Oreskes, Shrader-Frechette & Belitz (1994, *Science* 263, 641) 'Verification, validation, and confirmation of numerical models in the earth sciences'."),
 ],[R_CFD])
t("cat-trust","Simulation as Experiment","Are computer simulations epistemically on a par with laboratory experiments?",
 "Philosophers and practitioners disagree whether simulations produce empirical knowledge or only explore models.","flask",[
 ("equivalent","Equivalent (simulations are experiments)","A well-validated simulation is a measurement on a model system, as an experiment is on a material one.",
  ["Both involve intervention, controls and error analysis","Lattice QCD outputs are quoted alongside measurements","Materiality is not what makes inference reliable"],
  NS,"A case where a validated simulation and an experiment disagreed and the simulation was right for reasons other than better input physics.",
  "Parker (2009, *Synthese*) 'Does matter really matter? Computer simulations, experiments, and materiality'; Morrison (2009, *Phil. Studies*) 'Models, measurement and computer simulation'."),
 ("inferior","Inferior (simulations explore models)","Simulations can only reveal consequences of assumptions; only nature can surprise.",
  ["The simulated system shares its assumptions with the theory","Experiments test materials that may differ from any model","Surprises in simulation are surprises about the model"],
  NS,"A simulation that revealed a genuinely new physical phenomenon later confirmed by experiment without being anticipated by theory.",
  "Guala (2002) 'Models, simulations, and experiments'; Winsberg (2010) *Science in the Age of Computer Simulation*."),
 ],[R_PHYS])
t("cat-trust","Code Comparison Projects","Are community code-comparison projects essential for trusting simulation results?",
 "Cosmology, climate and plasma physics run code-comparison projects; their value is disputed.","split",[
 ("essential","Essential (compare codes on shared problems)","Running different codes on the same problem exposes numerical artefacts.",
  ["Different codes disagree more than their authors expect","Shared initial conditions isolate numerics from physics","They build trust across groups"],
  "The Aquila comparison (Scannapieco et al. 2012, *MNRAS*) found large differences among 13 galaxy-formation runs using each code's own feedback model; AGORA's nine-code disk test (Kim et al. 2016, *ApJ* 833, 202), with standardised physics, found much better agreement.",
  "Evidence that code comparisons converge on shared errors rather than on the truth.",
  "Scannapieco et al. (2012) Aquila; Kim et al. (2014, *ApJS* 210, 14; 2016) AGORA; CMIP model intercomparison protocols."),
 ("limited","Limited value (agreement is not truth)","Codes that share physics assumptions agree for the wrong reasons.",
  ["Agreement measures shared assumptions","Comparisons absorb years of effort","Validation against data matters more"],
  NS,"A comparison project whose disagreement directly led to the discovery of a bug that changed published science.",
  "Lenhard & Winsberg (2010, *Stud. Hist. Phil. Mod. Phys.*) on holism and entrenchment in climate model pluralism."),
 ],[R_ASTRO])
t("cat-trust","Bitwise Reproducibility","Should simulations be reproducible bit for bit, or is statistical equivalence enough?",
 "Parallel floating-point arithmetic and changing compilers make bitwise reproducibility costly.","repeat",[
 ("bitwise","Bitwise (identical output on rerun)","Bit-identical reruns are the only unambiguous test that nothing changed.",
  ["They make debugging and regression testing tractable","Certification needs exact provenance","Statistical tests can hide small bugs"],
  NS,"A case where enforcing bitwise reproducibility blocked an important performance gain without catching a bug.",
  "Demmel & Nguyen (2013, ARITH) 'Fast reproducible floating-point summation'; Collange et al. (2015) 'Numerical reproducibility for the parallel reduction on multi- and many-core architectures'."),
 ("statistical","Statistical (equivalent distributions)","Chaotic systems diverge anyway; ensembles must agree in distribution.",
  ["Chaos amplifies rounding differences","Bitwise rules lock codes to old hardware","Climate ensembles are tested statistically"],
  NS,"A statistically equivalent result that hid an error a bitwise check would have caught.",
  "Baker et al. (2015, *Geosci. Model Dev.*) 'A new ensemble-based consistency test for the Community Earth System Model'."),
 ],[R_HPC])
t("cat-trust","Tuning Event Generators","Is tuning Monte Carlo event generators to data a legitimate part of simulation?",
 "LHC analyses depend on generators such as Pythia whose non-perturbative parameters are fitted to data.","dice",[
 ("legit","Legitimate (tuning encodes known physics)","Tunes encode non-perturbative physics no one can yet compute.",
  ["Hadronisation cannot be calculated from first principles","Tunes are documented and versioned","Systematic variations between tunes are propagated"],
  NS,"A measurement whose central value shifted outside its quoted uncertainty when the tune changed.",
  "Skands, Carrazza & Rojo (2014, *EPJC* 74, 3024) 'Tuning PYTHIA 8.1: the Monash 2013 tune'; Buckley et al. (2010) Professor tuning system."),
 ("masks","Masks physics (tuning hides gaps)","Fitted parameters absorb model failures that should be studied.",
  ["Tunes can absorb new physics","Over-tuned generators bias unfolding","Parameter degeneracies make tunes non-unique"],
  NS,"Evidence that tuning has never hidden a real discrepancy later traced to physics.",
  "Buckley et al. (2011, *Phys. Rep.* 504, 145) 'General-purpose event generators for LHC physics' (on model limitations)."),
 ],[R_PP])
t("cat-trust","Simulation-Based Inference","Should physicists infer parameters directly from simulators with neural density estimation?",
 "Simulation-based inference (SBI) skips explicit likelihoods; critics worry about simulator misspecification.","target",[
 ("embrace","Embrace (likelihood-free inference)","SBI extracts more information when likelihoods are intractable.",
  ["It uses the full simulator, not summary statistics","It is amortised and fast","It has been applied in cosmology and particle physics"],
  NS,"A field where SBI results were overturned by simulator misspecification no one checked.",
  "Cranmer, Brehmer & Louppe (2020, *PNAS* 117, 30055) 'The frontier of simulation-based inference'."),
 ("caution","Caution (simulator errors propagate)","A misspecified simulator gives confident wrong answers.",
  ["The posterior is only as good as the simulator","Neural estimators can be overconfident","Coverage tests are often skipped"],
  NS,"Systematic coverage tests showing SBI calibrated across realistic misspecification.",
  "Hermans et al. (2022, *TMLR*) 'A crisis in simulation-based inference? Beware, your posterior approximations can be unfaithful'."),
 ],[R_ML])
t("cat-trust","Open Simulation Code","Should code behind published simulation results be openly released?",
 "Many physics simulation codes are open; others are proprietary, export-controlled or classified.","lock",[
 ("mandatory","Mandatory (publish the code)","Results that cannot be rerun cannot be checked.",
  ["Code is part of the method","Most errors are found by others","Open code accelerates the field"],
  "In a study of 402 ACM papers backed by code, Collberg & Proebsting (*CACM*, 2016) could obtain and build only 32.3% within 30 minutes and 48.3% with more effort.",
  "Evidence that mandatory release lowers the quality or quantity of simulation research.",
  "Collberg & Proebsting (2016, *CACM* 59(3)) 'Repeatability in computer systems research'; Stodden et al. (2016, *Science*) 'Enhancing reproducibility for computational methods'."),
 ("discretion","At discretion (some code must stay closed)","Security, export control and code investment justify restricted release.",
  ["Weapons and some fusion codes are classified","Groups need time to profit from years of code development","Releasing unsupported code creates misuse"],
  NS,"A closed code whose results were found wrong only after release.",
  "US export-control and classification rules for weapons codes; the Stockpile Stewardship Program's restricted codes."),
 ],[R_HPC])
t("cat-trust","Peer Review of Code","Should referees review the code behind computational physics papers?",
 "Journals rarely require referees to run code; artefact evaluation exists in computer science.","eye",[
 ("review","Review (referees check code)","Code is the method; reviewing only the paper misses errors.",
  ["Artefact badges work in computer science","Codecheck reproduced CovidSim's Report 9 results","Errors in code are common"],
  "An independent Codecheck reproduced Imperial College's Report 9 results from the CovidSim code in 2020, with small variations attributed to averaging over runs (Nature news, June 2020).",
  "Evidence that code review by referees does not reduce published errors.",
  "Eglen & Nüst (2020) Codecheck certificate for CovidSim Report 9; ACM artefact-review badging."),
 ("infeasible","Infeasible (referees cannot run big codes)","Large codes need supercomputer time and months of expertise to review.",
  ["Exascale runs cannot be reproduced by a referee","Referees are unpaid and scarce","Community use is the real review"],
  NS,"A workable code-review scheme for leadership-scale simulations.",
  "Discussions of artefact review limits for HPC (e.g. SC conference reproducibility initiative)."),
 ],[R_HPC])

# ---------- First Principles at Scale ----------
t("cat-first","Lattice or Data for g-2","Has lattice QCD settled the muon g-2 hadronic contribution, or is the anomaly still a hint?",
 "The g-2 Standard Model value rests on a computational choice: lattice QCD or data-driven dispersive estimates. Carries over Experi's unheld 'Still a hint'.","nucleus",[
 ("settled","Settled by lattice (no anomaly)","Independent lattice groups now agree and match experiment.",
  ["Several lattice collaborations agree on the window observables","WP25 adopted the lattice average","The lattice is a first-principles QCD calculation"],
  G2,"A new lattice result with smaller errors that moves away from the experimental value.",
  "Borsanyi et al. (2021, *Nature* 593, 51) BMW lattice HVP; Aliberti et al. (2025, arXiv:2505.21476) WP25."),
 ("hint","Still a hint (the data-driven tension may return)","The dispersive data still disagree with experiment; the puzzle is not closed.",
  ["Older e⁺e⁻ data give a lower HVP","The lattice average is dominated by few groups","Data and lattice must agree before declaring victory"],
  CMD3,"Resolution of the CMD-3/KLOE tension in favour of the higher cross-section.",
  "Ignatov et al. (CMD-3, 2024, *PRL* 132, 231903); Davier et al. (2024, *EPJC*) on data tensions; Aoyama et al. (2020, *Phys. Rep.*) WP20."),
 ("both","Need both (no verdict until they agree)","Until lattice and data-driven estimates agree, neither settles the question.",
  ["Two methods with different systematics are the gold standard","The e⁺e⁻ puzzle is itself unexplained","Tau-decay data add a third input"],
  NS,"A demonstrated reconciliation of lattice and data-driven HVP.",
  "Colangelo et al. (2022) on window observables; WP25 discussion of combination."),
 ],[R_PP])
t("cat-first","Ab Initio Nuclear Physics","Can ab initio many-body methods now predict nuclei, or is phenomenology still needed?",
 "Chiral effective field theory plus large-scale many-body codes now reach heavy nuclei such as lead-208.","atom",[
 ("predictive","Predictive (first principles reach heavy nuclei)","Ab initio methods predict nuclear properties with quantified uncertainties.",
  ["Coupled-cluster methods reach lead-208","Uncertainties come from the forces, not the solver","Predictions now confront experiment"],
  "Hu et al. (2022, *Nature Physics* 18, 1196) predicted a lead-208 neutron skin of 0.14–0.20 fm, consistent with several probes but in mild tension with PREX.",
  "A systematic failure of ab initio predictions across a range of nuclei.",
  "Hu et al. (2022) neutron skin; Hergert (2020, *Front. Phys.*) 'A guided tour of ab initio nuclear many-body theory'."),
 ("phenomenology","Phenomenology still needed","Density-functional and shell-model phenomenology remain more accurate for most nuclei.",
  ["Chiral forces are fitted and truncated","Phenomenological models cover the whole chart","Ab initio results depend on the force chosen"],
  NS,"Ab initio predictions outperforming energy-density functionals across the nuclear chart.",
  "Bender, Heenen & Reinhard (2003, *RMP* 75, 121) on self-consistent mean-field models."),
 ],[R_PHYS])
t("cat-first","Exascale Payoff","Is the exascale generation of supercomputers paying off scientifically?",
 "Exascale machines cost hundreds of millions of dollars each and draw tens of megawatts.","chip",[
 ("worth","Worth it (new science at scale)","Exascale enables simulations impossible a decade ago.",
  ["Record turbulence and climate runs need it","National security codes require it","AI and simulation share the hardware"],
  TOP500,"Evidence that exascale-era results could have been obtained on smaller, cheaper systems.",
  "US DOE Exascale Computing Project (2016–2024) final reports; Yeung et al. (*JFM*, 2025) 32,768³ turbulence."),
 ("diminishing","Diminishing returns (algorithms beat flops)","Bigger machines yield less than better algorithms and models.",
  ["Many codes cannot use the full machine","HPL measures a benchmark, not science","Algorithmic gains have historically matched hardware gains"],
  NS,"A clear exascale-only discovery that shifted a field.",
  "PITAC (2005) and NITRD reports on algorithms versus hardware speed-ups."),
 ],[R_HPC])
t("cat-first","Quantum Simulation's Advantage","Where will the first useful quantum advantage in physics simulation come from?",
 "Quantum processors promise to simulate quantum matter; classical algorithms keep catching up.","orbital",[
 ("digital","Digital quantum computers (soon)","Error-corrected digital machines will beat classical methods within years.",
  ["Willow demonstrated below-threshold error correction","Quantum Echoes reported a 13,000× speed-up on a physics observable","Feynman's original motivation was simulation"],
  "Google reported (Nature, 22 October 2025) measuring OTOC(2) on 65 qubits in 2.1 hours per circuit versus an estimated 3.2 years on Frontier (~13,000×); Willow (December 2024) completed a random-circuit benchmark in under five minutes. [Revision: Google Quantum AI, Oct 2025.]",
  "A classical algorithm reproducing the Quantum Echoes observable in comparable time.",
  "Feynman (1982, *IJTP* 21, 467) 'Simulating physics with computers'; Google Quantum AI (2024, *Nature*) below-threshold error correction; (2025, *Nature*) 'Observation of constructive interference at the edge of quantum ergodicity'."),
 ("classical","Classical algorithms keep up","Tensor networks and clever classical methods keep erasing claimed advantages.",
  ["IBM's 2023 'utility' experiment was reproduced classically within weeks","Physical states are often weakly entangled","Classical hardware keeps improving"],
  "IBM's 127-qubit kicked-Ising experiment (*Nature*, June 2023) was matched by tensor-network and Pauli-dynamics simulations to absolute accuracy below 0.01 (*Science Advances*, 2024; Tindall et al., *PRX Quantum* 5, 010308, 2024).",
  "A useful physics result from a quantum computer that resists classical simulation for several years.",
  "Kim et al. (2023, *Nature* 618, 500); Begušić, Gray & Chan (2024, *Sci. Adv.*); Tindall et al. (2024, *PRX Quantum*)."),
 ("analogue","Analogue simulators first","Cold atoms and ion arrays already simulate many-body physics beyond classical reach.",
  ["Analogue devices scale to hundreds of particles","They target physics questions directly","They need no error correction"],
  NS,"Evidence that analogue simulators cannot be verified well enough to trust.",
  "Lloyd (1996, *Science* 273, 1073) 'Universal quantum simulators'; Bloch, Dalibard & Nascimbène (2012, *Nat. Phys.*) 'Quantum simulations with ultracold quantum gases'."),
 ],[R_QC])
t("cat-first","Simulating Turbulence","Will brute-force direct numerical simulation solve turbulence questions, or are closure models indispensable?",
 "Direct numerical simulation (DNS) resolves all scales at enormous cost; practical flows use LES or RANS models.","wave",[
 ("brute","Brute force (resolve every scale)","Bigger DNS runs settle questions models only parameterise.",
  ["DNS is free of closure assumptions","It provides ground truth for models","Exascale reaches higher Reynolds numbers"],
  "Yeung and colleagues ran forced isotropic turbulence on a 32,768³ grid (~35 trillion points) on Frontier, reaching Taylor-scale Reynolds number ~2,500 (ORNL, *JFM* 2025).",
  "A turbulence question that DNS at the largest scale failed to settle.",
  "Moin & Mahesh (1998, *Annu. Rev. Fluid Mech.*) 'Direct numerical simulation: a tool in turbulence research'; Yeung et al. (2025, *JFM*)."),
 ("model","Closure models (modelling is unavoidable)","Real flows will never be resolved; physics lies in good models.",
  ["DNS cost scales roughly as Re³","Engineering and climate flows are far beyond DNS","Models embody physical insight"],
  NS,"DNS reaching engineering Reynolds numbers for complex geometries.",
  "Pope (2000) *Turbulent Flows*; Spalart (2000, *Int. J. Heat Fluid Flow*) on DNS cost."),
 ],[R_CFD])
t("cat-first","Understanding from Simulation","Do large simulations give physical understanding, or only reproduce phenomena?",
 "Simulations can reproduce complex behaviour without revealing why it happens.","question",[
 ("explains","Explains (simulation yields understanding)","Controlled numerical experiments isolate mechanisms.",
  ["Switching physics on and off reveals causes","Simulations suggested mechanisms later confirmed","Understanding need not be analytic"],
  NS,"A simulated mechanism shown to be a numerical artefact.",
  "Humphreys (2004) *Extending Ourselves*; Lenhard (2006, *Phil. Sci.*) 'Surprised by a nanowire: simulation, control, and understanding'."),
 ("reproduces","Only reproduces (opacity limits insight)","Epistemic opacity means we see outputs, not reasons.",
  ["No one can follow billions of operations","Reproduction is not explanation","Insight still needs reduced models"],
  NS,"A complex-system insight obtained only from a large simulation and not reducible to a simpler model.",
  "Humphreys (2009, *Synthese*) 'The philosophical novelty of computer simulation methods' (epistemic opacity)."),
 ],[R_PHYS])

# ---------- Machine Learning in Simulation ----------
t("cat-ml","ML Surrogates","Should machine-learned surrogates replace expensive physics simulations?",
 "Neural emulators run orders of magnitude faster than the codes they learn from.","robot",[
 ("replace","Replace (surrogates for production)","Validated surrogates should do production runs.",
  ["They make ensembles and design loops affordable","They can be retrained as codes improve","Speed enables uncertainty quantification"],
  NS,"A surrogate failing badly outside its training distribution in a production setting.",
  "Kasim et al. (2021, *Mach. Learn.: Sci. Technol.*) 'Building high accuracy emulators for scientific simulations with deep neural architecture search'."),
 ("supplement","Supplement (the code stays in charge)","Surrogates help search; final answers must come from the physics code.",
  ["Extrapolation is unreliable","Errors are hard to bound","Surrogates inherit simulator biases"],
  "McGreivy & Hakim (*Nature Machine Intelligence*, 2024) found 79% (60 of 76) of papers claiming ML solvers beat standard methods for fluid PDEs used weak baselines.",
  "Surrogates with guaranteed error bounds across a realistic parameter range.",
  "McGreivy & Hakim (2024, *Nat. Mach. Intell.*) 'Weak baselines and reporting biases lead to overoptimism in ML for fluid-related PDEs'."),
 ],[R_ML])
t("cat-ml","Physics-Informed ML","Should machine-learning models be built to obey physical laws?",
 "Physics-informed neural networks (PINNs) and equivariant models embed physics; others prefer pure data-driven learning.","puzzle",[
 ("constraints","Physics constraints (build laws in)","Building in conservation laws and symmetries improves accuracy and trust.",
  ["Constraints reduce data needs","They guarantee physical consistency","Symmetries generalise better"],
  NS,"Evidence that unconstrained models generalise as well on physics tasks.",
  "Raissi, Perdikaris & Karniadakis (2019, *J. Comput. Phys.* 378, 686) PINNs; Batzner et al. (2022, *Nat. Commun.*) equivariant potentials."),
 ("data","Data first (let models learn)","Scale and data beat hand-built constraints.",
  ["PINNs often fail to train","Learned weather models succeeded without hard constraints","Constraints can encode wrong physics"],
  "Krishnapriyan et al. (NeurIPS 2021) showed standard PINNs fail on moderately hard convection and reaction problems because soft constraints create ill-conditioned loss landscapes.",
  "A pure data-driven model violating conservation in a way that ruins a forecast.",
  "Krishnapriyan et al. (2021, NeurIPS) 'Characterizing possible failure modes in PINNs'; Sutton (2019) 'The bitter lesson'."),
 ],[R_ML])
t("cat-ml","AI Weather Forecasting","Will machine-learned models replace physics-based numerical weather prediction?",
 "Learned models now beat leading physics-based systems on many forecast scores and run operationally.","cloud",[
 ("ai-led","AI-led (learned models take over)","Learned forecasts are more skilful and far cheaper.",
  ["GraphCast and GenCast beat ECMWF systems on most targets","ECMWF runs AIFS operationally","Cost falls by orders of magnitude"],
  "GraphCast beat ECMWF's HRES on 90.3% of 1,380 targets (*Science*, 2023); GenCast beat ENS on 97.2% of 1,320 targets (*Nature*, 2024); ECMWF made AIFS Single operational on 25 February 2025 and AIFS ENS on 1 July 2025. [Revision: ECMWF announcements, 2025.]",
  "Learned models failing on unprecedented extremes that physics models caught.",
  "Lam et al. (2023, *Science* 382, 1416) GraphCast; Price et al. (2025, *Nature* 637, 84) GenCast; ECMWF AIFS (2025)."),
 ("physics-led","Physics-led (models still needed)","Learned models depend on physics-based reanalyses and may fail on extremes.",
  ["Training data come from physics-based reanalysis","Climate change pushes beyond training data","Hybrid models keep physics in the loop"],
  NS,"A learned model trained without physics-based reanalysis matching operational skill.",
  "Bauer, Thorpe & Brunet (2015, *Nature* 525, 47) 'The quiet revolution of numerical weather prediction'; Kochkov et al. (2024, *Nature*) NeuralGCM hybrid."),
 ],[R_CLIM])
t("cat-ml","ML Baselines and Hype","Does machine learning for physics need stricter benchmarking rules?",
 "Studies find many ML-for-PDE papers compare against weak baselines.","scale",[
 ("reform","Reform (strict baselines and negative results)","Claims must be compared against state-of-the-art numerical methods.",
  ["Weak baselines inflate claimed speed-ups","Negative results are rarely published","Hype misdirects funding"],
  "McGreivy & Hakim (2024) found 79% of 76 ML-for-fluid-PDE papers claiming outperformance used weak baselines, and 93% of surveyed claims were positive.",
  "Evidence that weak baselines have not distorted the field's direction.",
  "McGreivy & Hakim (2024, *Nat. Mach. Intell.*); Kapoor & Narayanan (2023, *Patterns*) 'Leakage and the reproducibility crisis in ML-based science'."),
 ("fine","Self-correcting (normal growing pains)","Young fields over-claim; benchmarks and competition will correct it.",
  ["Benchmark suites are emerging","Real successes such as weather show the payoff","Rules can stifle exploration"],
  NS,"The field's error rate staying flat despite new benchmarks.",
  "PDEBench (Takamoto et al. 2022, NeurIPS Datasets and Benchmarks)."),
 ],[R_ML])
t("cat-ml","Foundation Models for Physics","Will large pretrained 'foundation models' transform physics simulation?",
 "Groups pretrain models across many physical systems, hoping for transferable surrogates.","layers",[
 ("promising","Promising (pretrain across physics)","Pretraining across many systems will yield general surrogates.",
  ["Pretraining transfers across fluid systems","It mirrors success in language","It lowers data needs for new problems"],
  NS,"Pretrained physics models failing to beat task-specific models at equal compute.",
  "McCabe et al. (2023, arXiv:2310.02994) 'Multiple Physics Pretraining for physical surrogate models' (Polymathic AI); Bommasani et al. (2021) on foundation models."),
 ("hype","Overhyped (physics is not language)","Physical systems differ too much for general pretraining to help.",
  ["Physics data are scarce and heterogeneous","Benchmarks are immature","Transfer gains are small so far"],
  NS,"A foundation model producing a new physics result no task-specific model could.",
  "McGreivy & Hakim (2024) on overoptimism; NAS/NASEM workshop reports on AI for science (2023–24)."),
 ],[R_ML])
t("cat-ml","AI-Written Research Code","Should physicists use AI assistants to write simulation code?",
 "Coding assistants now generate large parts of research code.","code",[
 ("welcome","Welcome (with tests)","AI assistants speed up coding; testing catches errors.",
  ["They lower the barrier to good practice","Physicists can focus on physics","Tests verify output regardless of author"],
  NS,"A published simulation result invalidated by an AI-introduced bug.",
  "No reliable peer-reviewed evaluation of AI-generated physics simulation code was found; general studies of coding assistants (e.g. Peng et al. 2023, arXiv:2302.06590) concern productivity."),
 ("restrict","Restrict (verify every line)","Subtle numerical bugs from AI tools may go unnoticed.",
  ["Numerical bugs are silent","Physicists often lack test coverage","Accountability needs human authorship"],
  NS,"Evidence that AI-written research code has a lower error rate than human-written code.",
  "Pearce et al. (2022, IEEE S&P) on insecure code from coding assistants."),
 ],[R_HPC])
t("cat-ml","Interpretability of Learned Models","Must machine-learned models in physics be interpretable?",
 "Black-box models can be accurate without revealing mechanisms.","spark",[
 ("required","Required (we must see why)","Physics seeks understanding; black boxes cannot be trusted outside training.",
  ["Interpretable models can be checked against theory","Symbolic regression recovers laws","High-stakes uses need explanation"],
  NS,"A case where an interpretable model was less trustworthy than a black box.",
  "Rudin (2019, *Nat. Mach. Intell.*) 'Stop explaining black box machine learning models for high stakes decisions'; Cranmer et al. (2020, NeurIPS) symbolic models from deep learning."),
 ("accuracy","Accuracy suffices (validate outputs)","Validated predictions are enough; interpretability is optional.",
  ["Many accepted physics tools are opaque","Validation is the real test","Interpretability methods are themselves unreliable"],
  NS,"A validated black box that failed in a way interpretability would have revealed.",
  "Lipton (2018, *ACM Queue*) 'The mythos of model interpretability'."),
 ],[R_ML])

# ---------- Climate, Plasma and the Cosmos ----------
t("cat-earth","Climate Models for Policy","Are today's climate models fit to guide policy?",
 "Climate projections underpin international policy; critics question their reliability.","co2",[
 ("fit","Fit for policy","Models have predicted warming well and are the best tool available.",
  ["Past projections matched later observations","Physical basis is well established","Uncertainty ranges are explicit"],
  "Hausfather et al. (*GRL*, 2020) found 14 of 17 model projections published 1970–2007 consistent with observed warming once forcing differences were accounted for; IPCC AR6 assesses climate sensitivity at 3 °C best estimate (likely 2.5–4 °C).",
  "Observed warming leaving the model ensemble range for a sustained period.",
  "Hausfather et al. (2020, *GRL* 47) 'Evaluating the performance of past climate model projections'; IPCC AR6 WGI (2021) ch. 7."),
 ("unfit","Unfit (too uncertain for decisions)","Clouds, regional change and tipping points are too uncertain for policy-grade projections.",
  ["Cloud feedbacks remain uncertain","Regional projections diverge","Hot models inflated some projections"],
  NS,"Independent validation showing regional projections are skilful.",
  "Palmer & Stevens (2019, *PNAS*) 'The scientific challenge of understanding and estimating climate change' (on model limits, though not arguing unfitness)."),
 ],[R_CLIM],risk=True)
t("cat-earth","Hot Models and Model Weighting","Should climate models be weighted by performance, or treated as equals?",
 "Some CMIP6 models have climate sensitivities above the IPCC's assessed range.","warning",[
 ("weight","Weight by performance","Models that fail observational tests should count less.",
  ["Hot models bias unweighted averages upward","Observations constrain sensitivity","IPCC AR6 used assessed warming, not raw model averages"],
  "Hausfather et al. (*Nature*, May 2022) warned that many CMIP6 models run 'hot' and recommended screening or weighting; AR6's very likely sensitivity range is 2–5 °C.",
  "Weighting schemes giving systematically worse out-of-sample predictions.",
  "Knutti (2010, *Climatic Change*) 'The end of model democracy?'; Hausfather et al. (2022, *Nature* 605, 26) 'Climate simulations: recognize the hot model problem'."),
 ("democracy","Model democracy (equal weights)","Performance metrics are arbitrary; equal weighting avoids hidden choices.",
  ["Models share code and are not independent anyway","Metrics reward tuning to the past","Weighting hides structural uncertainty"],
  NS,"A weighting scheme agreed across modelling centres and validated out of sample.",
  "Lenhard & Winsberg (2010) on climate model pluralism; Parker (2010) on ensemble interpretation."),
 ],[R_CLIM])
t("cat-earth","Km-Scale Digital Twins","Should climate computing go to kilometre-scale 'digital twins' or to large coarse ensembles?",
 "Destination Earth and storm-resolving models spend compute on resolution; others want more ensemble members.","grid",[
 ("resolution","Resolution first (km-scale twins)","Resolving storms removes key parameterisations.",
  ["Convection-permitting runs remove uncertain schemes","Users need local detail","Exascale makes it feasible"],
  "The EU's Destination Earth system launched in June 2024 on LUMI; its Climate Change Adaptation twin runs multi-decadal projections at 5–10 km resolution. [Revision: ECMWF/DestinE, 2024–25.]",
  "Km-scale runs failing to reduce key biases relative to coarse models.",
  "Bauer, Stevens & Hazeleger (2021, *Nat. Clim. Change*) 'A digital twin of Earth for the green transition'; Stevens et al. (2019) DYAMOND."),
 ("ensembles","Ensembles first (sample uncertainty)","Uncertainty needs many runs; one high-resolution run is a single sample.",
  ["Internal variability needs large ensembles","Policy needs probabilities","Resolution gains are uneven"],
  NS,"A single km-scale projection reliably outperforming a large coarse ensemble for decisions.",
  "Deser et al. (2020, *Nat. Clim. Change*) on large ensembles."),
 ],[R_CLIM])
t("cat-earth","Fusion Plasma Codes","Are plasma simulations predictive enough to design fusion reactors?",
 "Integrated modelling now underpins design of new tokamaks such as SPARC.","sun",[
 ("predictive","Predictive (codes can design machines)","Gyrokinetic and integrated models predict performance well enough to build on.",
  ["SPARC's design rests on integrated modelling","Turbulence codes match many experiments","Prediction saves costly iterations"],
  "Rodriguez-Fernandez et al. (*J. Plasma Phys.*, 2020) predicted Q ≈ 9 (about 100 MW) for SPARC's nominal DT H-mode with physics-based integrated modelling, and Q ≈ 11 from empirical scalings.",
  "A new device falling well short of code predictions.",
  "Rodriguez-Fernandez et al. (2020, *J. Plasma Phys.* 86); Jenko et al. (2000, *Phys. Plasmas*) GENE gyrokinetic code."),
 ("experiment-led","Experiment-led (codes follow devices)","Fusion plasmas are too complex; empirical scaling and experiments still lead.",
  ["Edge and disruption physics are poorly predicted","Empirical scalings carry the design","Past devices surprised designers"],
  NS,"Codes predicting disruptions reliably before they occur.",
  "ITER Physics Basis (1999, *Nucl. Fusion*) empirical scaling laws; Kates-Harbeck et al. (2019, *Nature*) on disruption prediction by learning from data."),
 ],[R_FUS])
t("cat-earth","Subgrid Physics in Cosmology","Do cosmological galaxy-formation simulations predict, or are they tuned to match?",
 "Hydrodynamic simulations calibrate subgrid feedback against observed galaxy populations.","galaxy",[
 ("predictive","Predictive (beyond calibrated quantities)","Calibrated on a few relations, simulations predict many others.",
  ["Many untargeted observables match","Calibration is transparent","Simulations have predicted new phenomena"],
  "The Millennium Simulation (Springel et al., *Nature* 2005) followed ~10¹⁰ particles; IllustrisTNG calibrated its model mainly to the stellar-mass function, stellar-to-halo-mass relation and cosmic star-formation density (Pillepich et al., *MNRAS* 2018).",
  "Major failures in untargeted predictions across simulation suites.",
  "Springel et al. (2005, *Nature* 435, 629); Schaye et al. (2015, *MNRAS*) EAGLE; Pillepich et al. (2018, *MNRAS*) IllustrisTNG model."),
 ("tuned","Tuned (subgrid knobs decide)","Subgrid choices drive the outcome; agreement reflects calibration.",
  ["Different feedback recipes give different galaxies","Calibrated relations cannot test the model","Resolution changes require retuning"],
  "The Aquila comparison (2012) found large differences in stellar mass, size and morphology among codes using their own feedback models.",
  "Convergence of independent subgrid models on the same untargeted predictions.",
  "Scannapieco et al. (2012) Aquila; Crain & van de Voort (2023, *ARA&A*) on enduring successes and challenges."),
 ],[R_ASTRO])
t("cat-earth","Physicists Modelling Society","Should physicists apply simulation and statistical physics to social, economic and epidemic systems?",
 "Econophysics, sociophysics and epidemic models bring physics methods to human systems.","people",[
 ("welcome","Welcome (physics tools travel well)","Statistical physics captures collective behaviour in many systems.",
  ["Network and epidemic models became essential in COVID-19","Universality applies beyond physics","Cross-disciplinary work refreshes fields"],
  NS,"Physics-derived social models consistently underperforming domain models.",
  "Castellano, Fortunato & Loreto (2009, *RMP* 81, 591) 'Statistical physics of social dynamics'; Pastor-Satorras et al. (2015, *RMP*) epidemic processes in networks."),
 ("overreach","Overreach (people are not particles)","Physicists ignore domain knowledge and overstate universality.",
  ["Human behaviour adapts to models","Domain experts are often sidelined","Simple models can mislead policy"],
  NS,"Evidence that physicist-led models had better policy outcomes than domain-led models.",
  "Critiques in the economics literature (e.g. Gallegati et al. 2006, *Physica A* 'Worrying trends in econophysics')."),
 ],[R_PHYS])
t("cat-earth","Archiving Simulation Output","Should large simulation outputs be archived, or regenerated when needed?",
 "Exascale runs produce petabytes; storage costs compete with compute.","folder",[
 ("archive","Archive (keep and share output)","Outputs are scientific data; sharing them multiplies their use.",
  ["Public releases such as IllustrisTNG enable hundreds of studies","Reruns may be impossible on future machines","Archiving supports reproducibility"],
  "IllustrisTNG publicly released its simulation outputs (Nelson et al., *Comput. Astrophys. Cosmol.* 2019); a snapshot of the 32,768³ turbulence run is served by the Johns Hopkins Turbulence Database.",
  "Archived outputs going largely unused relative to their cost.",
  "Nelson et al. (2019) IllustrisTNG public data release; Li et al. (2008, *J. Turbulence*) JHU turbulence database."),
 ("regenerate","Regenerate (keep code and inputs)","Storing inputs and code is cheaper than storing petabytes.",
  ["Storage costs are rising","Most output is never reread","Inputs plus code define the result"],
  NS,"A regenerated run failing to reproduce archived science.",
  KNONE),
 ],[R_HPC])

# ---------- Software, Hardware and Energy ----------
t("cat-infra","Research Software Engineers","Should simulation code be written by dedicated research software engineers rather than by physicists?",
 "The research software engineer (RSE) movement seeks careers for people who build research code.","gear",[
 ("career","RSE careers (professional engineers)","Code quality needs professionals with stable careers.",
  ["Physicists are rarely trained in software engineering","Codes outlive PhD students","RSEs improve performance and reliability"],
  "The US-RSE association reported more than 3,700 members by the end of 2025; the UK Society of RSE had 713 paid members in June 2025. A 2014 UK survey of 417 researchers found 92% used research software and 69% said research would be impractical without it. [Revision: US-RSE (Dec 2025); Society of RSE annual report (2025); SSI survey (2014).]",
  "Evidence that RSE-built codes are no more reliable than physicist-built ones.",
  "Baxter et al. (2012) 'The research software engineer'; Cohen et al. (2021, *IEEE Software*) 'The four pillars of research software engineering'."),
 ("scientists","Physicists code (domain knowledge first)","The physics is in the code; physicists must write it.",
  ["Domain knowledge shapes numerical choices","Separating roles slows research","Funding for RSEs is scarce"],
  NS,"A major code where physicist-only development led to unmaintainable software that RSEs rescued.",
  KNONE),
 ],[R_HPC])
t("cat-infra","Software Citation","Should research software be cited and credited like papers?",
 "Software authors often receive no citation credit.","book",[
 ("cite","Cite software (credit code authors)","Software is a research output and deserves citation.",
  ["It rewards maintenance","It improves provenance","Principles and DOIs already exist"],
  NS,"Evidence that software citation does not change hiring or funding.",
  "Smith, Katz, Niemeyer & FORCE11 (2016, *PeerJ Comput. Sci.* 2, e86) 'Software citation principles'."),
 ("papers","Papers suffice (code is a means)","Credit should go to scientific results; code papers already exist.",
  ["Citation counts are already inflated","Method papers cover major codes","Hiring rewards physics, not software"],
  NS,"A hiring system that rewarded software citations without harming physics output.",
  KNONE),
 ],[R_HPC])
t("cat-infra","Legacy Codes and Languages","Should physics keep its Fortran and C++ codes, move to Julia, or use Python over compiled kernels?",
 "Many production physics codes are decades-old Fortran or C++; newer languages promise productivity.","loop",[
 ("keep","Keep Fortran/C++ (proven codes)","Rewriting validated codes is costly and risky.",
  ["Decades of validation are embedded","Compilers and libraries are mature","Rewrites stall science"],
  NS,"A rewrite into a new language that delivered faster science without regressions.",
  "Stockpile and climate codes' long-lived Fortran bases; Kokkos (Edwards, Trott & Sunderland 2014, *JPDC*) for C++ portability."),
 ("julia","Julia (one fast high-level language)","Julia solves the 'two-language problem'.",
  ["Performance near C with high-level syntax","Multiple dispatch suits numerical code","Climate projects use it (CliMA)"],
  NS,"A large Julia physics code adopted widely beyond its founding group.",
  "Bezanson et al. (2017, *SIAM Review* 59, 65) 'Julia: a fresh approach to numerical computing'."),
 ("python","Python over compiled kernels","Python orchestrates; compiled kernels do the work.",
  ["Python dominates training and ML","Libraries such as NumPy and JAX are ubiquitous","It lowers the barrier for students"],
  NS,"Python-led codes failing to scale on leadership machines.",
  "Harris et al. (2020, *Nature* 585, 357) 'Array programming with NumPy'."),
 ],[JULIA])
t("cat-infra","Energy Cost of Computing","Should energy and carbon cost weigh heavily in decisions about simulation?",
 "Leading supercomputers draw 25–40 MW; AI training adds demand.","battery",[
 ("priority","Priority (count the carbon)","Computational physics must account for its energy use.",
  ["Top systems draw tens of megawatts","Efficiency varies widely","Climate scientists should model good practice"],
  GREEN+" On the same lists LineShine draws 42.2 MW and El Capitan 29.7 MW.",
  "Evidence that energy accounting misallocates compute away from high-value science.",
  "Lannelongue, Grealey & Inouye (2021, *Adv. Sci.*) 'Green algorithms'; Strubell, Ganesh & McCallum (2019, ACL) on ML energy."),
 ("secondary","Secondary (science first)","Compute energy is small next to the value of results.",
  ["HPC is a small share of electricity use","Simulations often replace costlier experiments","Efficiency improves each generation"],
  NS,"A credible estimate showing HPC's share of national emissions is large.",
  KNONE),
 ],[R_HPC])
t("cat-infra","Cloud or National Centres","Should physics simulation move to commercial clouds or stay in national computing centres?",
 "Cloud providers offer elastic GPUs; national centres offer tuned systems and expertise.","plug",[
 ("cloud","Cloud (elastic and commercial)","Clouds give flexible access and the newest hardware.",
  ["No queue for small and medium jobs","Hyperscalers build the largest AI systems","Pay-per-use suits bursty work"],
  "Microsoft Azure's Eagle is No. 7 on the November 2026 TOP500 at 561.2 PFlop/s. [Revision: TOP500 November 2026.]",
  "Total cost of cloud simulation matching national centres at scale.",
  KNONE),
 ("centres","National centres (shared public machines)","Public centres provide tightly coupled machines and expert support.",
  ["Tightly coupled codes need low-latency interconnects","Public ownership protects access","Centres train users"],
  TOP500,"Cloud systems matching national centres for tightly coupled physics codes at equal cost.",
  "US DOE leadership computing facilities (OLCF, ALCF); EuroHPC Joint Undertaking."),
 ],[R_HPC])
t("cat-infra","GPU Portability","Should physics codes be written for portability across vendors, or optimised for one?",
 "Vendor programming models (such as CUDA) give speed; portability layers spread risk.","hexagon",[
 ("portable","Portable (vendor-neutral layers)","Portability layers protect codes from vendor lock-in.",
  ["Top systems use AMD, Intel and NVIDIA GPUs","Codes outlive hardware","Portability layers are mature"],
  "The top five November 2026 systems use AMD (El Capitan, Frontier), Intel (Aurora), NVIDIA (JUPITER) and a custom Chinese processor (LineShine). [Revision: TOP500 November 2026.]",
  "Portability layers costing more performance than they save in porting effort.",
  "Edwards, Trott & Sunderland (2014, *JPDC*) Kokkos; Trott et al. (2022, *IEEE TPDS*) Kokkos 3."),
 ("native","Native (optimise for the machine)","Peak performance needs vendor-native code.",
  ["Abstractions leave performance on the table","Vendors support their own tools best","Lattice and ML codes are tuned for specific hardware"],
  NS,"Native-optimised codes outperforming portable ones over a machine's lifetime including porting costs.",
  KNONE),
 ],[R_HPC])
t("cat-infra","Open or Commercial Codes","Should physics rely on open-source simulation codes or on commercial packages?",
 "Some widely used physics codes are commercial or licensed; others are open.","coin",[
 ("open","Open source","Open codes can be inspected, extended and reproduced.",
  ["Reproducibility needs inspectable code","Open communities fix bugs","No licence barrier for poorer institutions"],
  NS,"Open codes found less reliable than commercial ones on standard benchmarks.",
  "Giannozzi et al. (2009, *J. Phys.: Condens. Matter*) Quantum ESPRESSO; Stodden et al. (2016)."),
 ("commercial","Commercial (supported packages)","Commercial codes are validated, documented and supported.",
  ["Support contracts fix problems quickly","Licences fund development","Industry uses them"],
  NS,"Commercial codes with documented validation exceeding open alternatives.",
  KNONE),
 ],[R_CFD])

# ---------- Institutions and Policy ----------
t("cat-policy","Allocating Supercomputer Time","Should supercomputer time go mainly to a few grand-challenge projects or be spread widely?",
 "Leadership facilities award large allocations competitively; others want broad access.","clock",[
 ("capability","Capability (few large allocations)","Leadership machines exist for runs no one else can do.",
  ["Grand challenges need the full machine","Small jobs can run elsewhere","Concentrated awards produce landmark results"],
  NS,"Grand-challenge allocations yielding less science per node-hour than broad ones.",
  "US DOE INCITE programme; PRACE/EuroHPC access calls."),
 ("broad","Broad access (many users)","Spreading time widens participation and serves most science.",
  ["Most science uses modest scale","Concentration favours established groups","Diversity of users drives innovation"],
  NS,"Broad allocation failing to produce results that capability runs did.",
  KNONE),
 ],[R_HPC])
t("cat-policy","Export Controls on Supercomputing","Are export controls on advanced chips and supercomputers justified when they restrict science?",
 "US rules restrict advanced chips and supercomputer items to China, including national supercomputing centres.","shield",[
 ("necessary","Necessary (security first)","Supercomputers support weapons and military AI; controls are justified.",
  ["Weapons simulation uses the same machines","Several Chinese centres are on the Entity List","Controls slow military applications"],
  "US BIS rules of October 2022 restricted advanced computing items and supercomputer end uses for China and added National Supercomputing Centers (including Shenzhen) to the Entity List; LineShine at NSC Shenzhen nonetheless topped the TOP500 in June 2026 using a domestic processor. [Revision: BIS Federal Register 13 Oct 2022; TOP500 Nov 2026.]",
  "Evidence that controls failed to slow military capability while harming open science.",
  "US BIS (2022) interim final rule; CRS report R48642 (2025) on export controls and advanced semiconductors."),
 ("harmful","Harmful to science","Controls fragment scientific computing and speed rival ecosystems.",
  ["They drove China to domestic processors","Collaboration and benchmarking suffer","Open science relies on shared tools"],
  NS,"Controls demonstrably preserving a lasting technological lead.",
  KNONE),
 ],[R_HPC],risk=True)
t("cat-policy","Weapons Simulation","Should physicists help sustain nuclear weapons through simulation?",
 "Stockpile stewardship replaces explosive testing with simulation; it is also the largest driver of US supercomputing.","seal",[
 ("legitimate","Legitimate (simulation instead of tests)","Simulation keeps the test moratorium viable and the stockpile safe.",
  ["It avoids explosive testing","It funds computing advances used across science","Weapons safety is a public good"],
  "The US has not conducted a nuclear explosive test since Divider (23 September 1992); El Capitan at Lawrence Livermore, the No. 2 TOP500 system, serves the NNSA stockpile mission. [Revision: TOP500 November 2026.]",
  "Evidence that simulation-based stewardship enables new weapon designs rather than maintenance.",
  "National Research Council (2002) *Technical Issues Related to the CTBT*; NNSA ASC 25-year accomplishments report (2022)."),
 ("troubling","Troubling (sustains the arsenal)","Simulation work entrenches nuclear weapons and their institutions.",
  ["It maintains weapons indefinitely","It concentrates computing in weapons labs","Physicists should not serve deterrence"],
  NS,"Evidence that stewardship has accelerated disarmament.",
  "Russell–Einstein Manifesto (1955); critiques in *Bulletin of the Atomic Scientists*."),
 ],[R_PHYS],risk=True)
t("cat-policy","Models in Emergency Policy","Should governments rely on simulation models when making urgent decisions?",
 "Epidemic and climate models have shaped major policies; their influence is disputed.","hand",[
 ("rely","Rely (best available evidence)","In emergencies, models are the best way to compare options.",
  ["Waiting for data costs lives","Models make assumptions explicit","Codecheck reproduced key COVID-19 results"],
  "Imperial College Report 9 (16 March 2020) projected about 510,000 deaths in Great Britain for an unmitigated epidemic and ICU demand over 30 times capacity; its results were independently reproduced (Codecheck, June 2020).",
  "Model-led decisions systematically worse than heuristic decisions in comparable cases.",
  "Ferguson et al. (2020) Report 9; Saltelli et al. (2020, *Nature* 582, 482) 'Five ways to ensure that models serve society'."),
 ("caution","Caution (models as one input)","Models are over-trusted and their uncertainties poorly communicated.",
  ["Scenario ranges are read as forecasts","Code quality was criticised","Models can crowd out other evidence"],
  NS,"Evidence that model uncertainty was well communicated and understood by decision makers.",
  "Saltelli et al. (2020) manifesto on model humility; Rhodes & Lancaster (2020) on evidence-making."),
 ],[R_PHYS],risk=True)
t("cat-policy","Computation in Physics Curricula","Should computation be a core part of every undergraduate physics degree?",
 "Most physics work involves computation, but many curricula treat it as optional.","school",[
 ("core","Core (integrated in every course)","Every physicist needs computation; it belongs in core courses.",
  ["Most graduates use computation at work","Computation deepens physics understanding","Integration beats a single elective"],
  "Caballero & Merner (*PRPER* 14, 020129, 2018) surveyed 1,246 faculty at 357 US institutions: over half of departments had faculty teaching computation, but only about 24–28% had a majority reporting it in introductory or advanced courses.",
  "Integrated computation reducing physics conceptual learning.",
  "Caballero & Merner (2018); AAPT (2016) 'Recommendations for computational physics in the undergraduate physics curriculum'."),
 ("elective","Elective (specialist option)","Curricula are full; computation is best taught as a specialist option.",
  ["Core physics content is already squeezed","Not all physicists compute","Specialist courses go deeper"],
  NS,"Graduates without computational training faring as well in employment.",
  KNONE),
 ],[R_PHYS])
t("cat-policy","Funding Balance","Should physics funding shift from experiments towards computation?",
 "Computation is cheaper per result in some fields; experiments remain the source of new data.","star",[
 ("computation","More to computation","Simulation now delivers results experiments cannot at comparable cost.",
  ["Computing returns grow with hardware","Simulation explores inaccessible regimes","It complements every experiment"],
  NS,"Fields where shifting money to computation slowed discovery.",
  "National Academies decadal surveys' computing recommendations."),
 ("experiments","Experiments first","New data are the source of physics; simulation depends on them.",
  ["Simulations need validation data","Surprises come from nature","Instruments take decades to build"],
  NS,"A major discovery made by simulation alone.",
  KNONE),
 ],[R_PHYS])
t("cat-policy","Supercomputer Rankings","Is the TOP500's Linpack ranking a useful measure of scientific computing?",
 "The HPL benchmark ranks machines by dense linear algebra, which few physics codes resemble.","table",[
 ("useful","Useful (a stable long-run yardstick)","HPL gives a consistent 30-year record of progress.",
  ["It is simple and comparable","Trends guide planning","HPCG and Green500 complement it"],
  TOP500,"Evidence that HPL rank has no relationship to scientific productivity.",
  "Dongarra, Luszczek & Petitet (2003) 'The LINPACK benchmark: past, present and future'."),
 ("misleading","Misleading (wrong metric)","Real codes are memory-bound; HPL rewards the wrong design.",
  ["HPCG runs at a few percent of HPL","Large AI systems never submit","Rankings drive prestige purchases"],
  "LineShine scores 22.0 PFlop/s on HPCG versus 2,198 PFlop/s on HPL — about 1%. [Revision: TOP500 November 2026.]",
  "Procurement decisions guided by HPL rank producing better science than application-based procurement.",
  "Dongarra & Heroux (2013, Sandia report) 'Toward a new metric for ranking high performance computing systems'."),
 ],[R_HPC])
