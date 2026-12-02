# Simulcapades — research

Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; fast-moving figures carry a *[Revision: …]* tag and were re-verified at build time. Each pole carries a *Key results* line naming the papers, codes or texts it rests on (research doc only, no JSON key); the least-certain citations were spot-checked online (see §6).

## §1 Domain framing

**Domain.** Computational physics: simulation and computation as *methods* — how physicists build, verify, validate and trust numerical models; first-principles computing at scale (lattice QCD, ab initio nuclear theory, turbulence, quantum simulation); machine learning inside simulation; the big simulation programmes in climate, fusion and cosmology; the software, hardware and energy beneath them; and the institutions and policies that fund, allocate, rank and control computing.

**Meter.** *Conviction*: how firmly a holder stands for or against each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that computational physicists, software engineers, facility leaders, philosophers of simulation or policy users actually hold and argue for. Computed values are not positions; how far to trust them, how to make them, and how to run the enterprise are.

**Stance of the skin.** Physics seen from the terminal and the machine room: disputes over trust, scale, learning, big codes, software and institutions are mapped evenly, without assuming that simulation is superior or inferior to measurement or theory.

**Boundaries with neighbouring skins.** Simul owns simulation and computation as methods. Measurement and instruments stay in Experi; the content of physical theories (quantum foundations, quantum gravity, cosmological theory) stays in Quanta; applied mathematics as such (numerical analysis theorems, optimisation theory) belongs to Praxi; materials and condensed-matter claims (density functional theory of specific materials, superconductors) are left to Matter, which comes next. Where a topic touches a neighbour (g-2, turbulence, climate), Simul covers the *computational* question only.

**Carried over from Experi.** Experi's unheld *Still a hint* (Muon g-2) is taken up here as the computational dispute it really is — lattice QCD versus data-driven dispersive estimates (§3.9) — and is held by The Data-Driven Hadronic Phenomenologist. Experi's unheld *Linear* (collider after the LHC), *Secondary* (null results) and *Reinforce concepts* (teaching labs) were considered and not carried over: none has a natural computational counterpart, and the curriculum topic here (§3.40) is about computation in the degree, not lab pedagogy.

**Institutional archetypes.** Three: The Supercomputing Centre Director, The Weapons-Lab Simulation Scientist and The Government Science Adviser.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the papers, codes or texts that back it, or saying plainly that no single key text was identified.

**Post-hoc rules retrofit (2026-12-02, owner-approved at 8:51 AM CST).** This skin was built before the standing rule that no archetype is a central (80+) holder on more than 3 topics. The retrofit applied it. It supersedes any spread statement above.
- The old maximum was 10 central topics for one archetype (The Weapons-Lab Simulation Scientist); 3 topics had no central holder. The new maximum is 3, and every topic now has at least one central holder. Spread: 12 archetypes on 3 topics, 3 on 2, 3 on 1.
- Four archetypes were added (18 in all): The GPU Performance Engineer, The Reproducibility Editor, The AI-for-Science Founder and The Computational Physics Educator. The skin already had 3 institutional archetypes (supercomputing centre, weapons laboratory, government adviser), so no new institutional voice was needed.
- Original archetypes keep 80+ only on the holdings their own profiles name as defining; other 80+ values were lowered by new = min(78, old − 8), so each stays held (56+). Two understated holdings were raised. Each profile's derived "Holds at 80+" list is recomputed from the new values. Every change and its reason is listed in tools/skins/simul/RETROFIT-2026-12-02.md.
- Topics and poles are unchanged. This is not blind-compromising: only this run's own files and the guides already read were used; no production skin content and no earlier reconstruction was consulted.

## §2 Topic rationale

### Trusting Simulations

- **Verification and Validation** (§3.1). VVUQ is codified in engineering and weapons science but applied unevenly in academic physics. Poles: Formal VVUQ (a documented process) / Expert judgement (fit to purpose)

- **Simulation as Experiment** (§3.2). Philosophers and practitioners disagree whether simulations produce empirical knowledge or only explore models. Poles: Equivalent (simulations are experiments) / Inferior (simulations explore models)

- **Code Comparison Projects** (§3.3). Cosmology, climate and plasma physics run code-comparison projects; their value is disputed. Poles: Essential (compare codes on shared problems) / Limited value (agreement is not truth)

- **Bitwise Reproducibility** (§3.4). Parallel floating-point arithmetic and changing compilers make bitwise reproducibility costly. Poles: Bitwise (identical output on rerun) / Statistical (equivalent distributions)

- **Tuning Event Generators** (§3.5). LHC analyses depend on generators such as Pythia whose non-perturbative parameters are fitted to data. Poles: Legitimate (tuning encodes known physics) / Masks physics (tuning hides gaps)

- **Simulation-Based Inference** (§3.6). Simulation-based inference (SBI) skips explicit likelihoods; critics worry about simulator misspecification. Poles: Embrace (likelihood-free inference) / Caution (simulator errors propagate)

- **Open Simulation Code** (§3.7). Many physics simulation codes are open; others are proprietary, export-controlled or classified. Poles: Mandatory (publish the code) / At discretion (some code must stay closed)

- **Peer Review of Code** (§3.8). Journals rarely require referees to run code; artefact evaluation exists in computer science. Poles: Review (referees check code) / Infeasible (referees cannot run big codes)

### First Principles at Scale

- **Lattice or Data for g-2** (§3.9). The g-2 Standard Model value rests on a computational choice: lattice QCD or data-driven dispersive estimates. Carries over Experi's unheld 'Still a hint'. Poles: Settled by lattice (no anomaly) / Still a hint (the data-driven tension may return) / Need both (no verdict until they agree)

- **Ab Initio Nuclear Physics** (§3.10). Chiral effective field theory plus large-scale many-body codes now reach heavy nuclei such as lead-208. Poles: Predictive (first principles reach heavy nuclei) / Phenomenology still needed

- **Exascale Payoff** (§3.11). Exascale machines cost hundreds of millions of dollars each and draw tens of megawatts. Poles: Worth it (new science at scale) / Diminishing returns (algorithms beat flops)

- **Quantum Simulation's Advantage** (§3.12). Quantum processors promise to simulate quantum matter; classical algorithms keep catching up. Poles: Digital quantum computers (soon) / Classical algorithms keep up / Analogue simulators first

- **Simulating Turbulence** (§3.13). Direct numerical simulation (DNS) resolves all scales at enormous cost; practical flows use LES or RANS models. Poles: Brute force (resolve every scale) / Closure models (modelling is unavoidable)

- **Understanding from Simulation** (§3.14). Simulations can reproduce complex behaviour without revealing why it happens. Poles: Explains (simulation yields understanding) / Only reproduces (opacity limits insight)

### Machine Learning in Simulation

- **ML Surrogates** (§3.15). Neural emulators run orders of magnitude faster than the codes they learn from. Poles: Replace (surrogates for production) / Supplement (the code stays in charge)

- **Physics-Informed ML** (§3.16). Physics-informed neural networks (PINNs) and equivariant models embed physics; others prefer pure data-driven learning. Poles: Physics constraints (build laws in) / Data first (let models learn)

- **AI Weather Forecasting** (§3.17). Learned models now beat leading physics-based systems on many forecast scores and run operationally. Poles: AI-led (learned models take over) / Physics-led (models still needed)

- **ML Baselines and Hype** (§3.18). Studies find many ML-for-PDE papers compare against weak baselines. Poles: Reform (strict baselines and negative results) / Self-correcting (normal growing pains)

- **Foundation Models for Physics** (§3.19). Groups pretrain models across many physical systems, hoping for transferable surrogates. Poles: Promising (pretrain across physics) / Overhyped (physics is not language)

- **AI-Written Research Code** (§3.20). Coding assistants now generate large parts of research code. Poles: Welcome (with tests) / Restrict (verify every line)

- **Interpretability of Learned Models** (§3.21). Black-box models can be accurate without revealing mechanisms. Poles: Required (we must see why) / Accuracy suffices (validate outputs)

### Climate, Plasma and the Cosmos

- **Climate Models for Policy** (§3.22). Climate projections underpin international policy; critics question their reliability. Poles: Fit for policy / Unfit (too uncertain for decisions)

- **Hot Models and Model Weighting** (§3.23). Some CMIP6 models have climate sensitivities above the IPCC's assessed range. Poles: Weight by performance / Model democracy (equal weights)

- **Km-Scale Digital Twins** (§3.24). Destination Earth and storm-resolving models spend compute on resolution; others want more ensemble members. Poles: Resolution first (km-scale twins) / Ensembles first (sample uncertainty)

- **Fusion Plasma Codes** (§3.25). Integrated modelling now underpins design of new tokamaks such as SPARC. Poles: Predictive (codes can design machines) / Experiment-led (codes follow devices)

- **Subgrid Physics in Cosmology** (§3.26). Hydrodynamic simulations calibrate subgrid feedback against observed galaxy populations. Poles: Predictive (beyond calibrated quantities) / Tuned (subgrid knobs decide)

- **Physicists Modelling Society** (§3.27). Econophysics, sociophysics and epidemic models bring physics methods to human systems. Poles: Welcome (physics tools travel well) / Overreach (people are not particles)

- **Archiving Simulation Output** (§3.28). Exascale runs produce petabytes; storage costs compete with compute. Poles: Archive (keep and share output) / Regenerate (keep code and inputs)

### Software, Hardware and Energy

- **Research Software Engineers** (§3.29). The research software engineer (RSE) movement seeks careers for people who build research code. Poles: RSE careers (professional engineers) / Physicists code (domain knowledge first)

- **Software Citation** (§3.30). Software authors often receive no citation credit. Poles: Cite software (credit code authors) / Papers suffice (code is a means)

- **Legacy Codes and Languages** (§3.31). Many production physics codes are decades-old Fortran or C++; newer languages promise productivity. Poles: Keep Fortran/C++ (proven codes) / Julia (one fast high-level language) / Python over compiled kernels

- **Energy Cost of Computing** (§3.32). Leading supercomputers draw 25–40 MW; AI training adds demand. Poles: Priority (count the carbon) / Secondary (science first)

- **Cloud or National Centres** (§3.33). Cloud providers offer elastic GPUs; national centres offer tuned systems and expertise. Poles: Cloud (elastic and commercial) / National centres (shared public machines)

- **GPU Portability** (§3.34). Vendor programming models (such as CUDA) give speed; portability layers spread risk. Poles: Portable (vendor-neutral layers) / Native (optimise for the machine)

- **Open or Commercial Codes** (§3.35). Some widely used physics codes are commercial or licensed; others are open. Poles: Open source / Commercial (supported packages)

### Institutions and Policy

- **Allocating Supercomputer Time** (§3.36). Leadership facilities award large allocations competitively; others want broad access. Poles: Capability (few large allocations) / Broad access (many users)

- **Export Controls on Supercomputing** (§3.37). US rules restrict advanced chips and supercomputer items to China, including national supercomputing centres. Poles: Necessary (security first) / Harmful to science

- **Weapons Simulation** (§3.38). Stockpile stewardship replaces explosive testing with simulation; it is also the largest driver of US supercomputing. Poles: Legitimate (simulation instead of tests) / Troubling (sustains the arsenal)

- **Models in Emergency Policy** (§3.39). Epidemic and climate models have shaped major policies; their influence is disputed. Poles: Rely (best available evidence) / Caution (models as one input)

- **Computation in Physics Curricula** (§3.40). Most physics work involves computation, but many curricula treat it as optional. Poles: Core (integrated in every course) / Elective (specialist option)

- **Funding Balance** (§3.41). Computation is cheaper per result in some fields; experiments remain the source of new data. Poles: More to computation / Experiments first

- **Supercomputer Rankings** (§3.42). The HPL benchmark ranks machines by dense linear algebra, which few physics codes resemble. Poles: Useful (a stable long-run yardstick) / Misleading (wrong metric)


## §3 Reasons and statistics backing each position

### §3.1 Verification and Validation

- **Formal VVUQ.** Unquantified numerical error can masquerade as physics; Regulators and funders need a defensible process; It forces explicit statements of the domain of validity. *Stat:* The US Stockpile Stewardship Program has certified nuclear weapons without explosive testing since the last US test (Divider, 23 September 1992), relying on simulation validated against historical test data and subcritical experiments. *Move:* A domain where formal VVUQ added cost without catching any errors that expert review would have missed. *Key results:* Oberkampf & Roy (2010) *Verification and Validation in Scientific Computing*; National Research Council (2012) *Assessing the Reliability of Complex Models*.

- **Expert judgement.** Research codes change faster than formal processes; Validation data often do not exist for frontier regimes; Oreskes et al. argued numerical models cannot be strictly 'verified' at all. *Stat:* No reliable statistic found. *Move:* A published result overturned because a missing VVUQ step would have caught the error. *Key results:* Oreskes, Shrader-Frechette & Belitz (1994, *Science* 263, 641) 'Verification, validation, and confirmation of numerical models in the earth sciences'.

### §3.2 Simulation as Experiment

- **Equivalent.** Both involve intervention, controls and error analysis; Lattice QCD outputs are quoted alongside measurements; Materiality is not what makes inference reliable. *Stat:* No reliable statistic found. *Move:* A case where a validated simulation and an experiment disagreed and the simulation was right for reasons other than better input physics. *Key results:* Parker (2009, *Synthese*) 'Does matter really matter? Computer simulations, experiments, and materiality'; Morrison (2009, *Phil. Studies*) 'Models, measurement and computer simulation'.

- **Inferior.** The simulated system shares its assumptions with the theory; Experiments test materials that may differ from any model; Surprises in simulation are surprises about the model. *Stat:* No reliable statistic found. *Move:* A simulation that revealed a genuinely new physical phenomenon later confirmed by experiment without being anticipated by theory. *Key results:* Guala (2002) 'Models, simulations, and experiments'; Winsberg (2010) *Science in the Age of Computer Simulation*.

### §3.3 Code Comparison Projects

- **Essential.** Different codes disagree more than their authors expect; Shared initial conditions isolate numerics from physics; They build trust across groups. *Stat:* The Aquila comparison (Scannapieco et al. 2012, *MNRAS*) found large differences among 13 galaxy-formation runs using each code's own feedback model; AGORA's nine-code disk test (Kim et al. 2016, *ApJ* 833, 202), with standardised physics, found much better agreement. *Move:* Evidence that code comparisons converge on shared errors rather than on the truth. *Key results:* Scannapieco et al. (2012) Aquila; Kim et al. (2014, *ApJS* 210, 14; 2016) AGORA; CMIP model intercomparison protocols.

- **Limited value.** Agreement measures shared assumptions; Comparisons absorb years of effort; Validation against data matters more. *Stat:* No reliable statistic found. *Move:* A comparison project whose disagreement directly led to the discovery of a bug that changed published science. *Key results:* Lenhard & Winsberg (2010, *Stud. Hist. Phil. Mod. Phys.*) on holism and entrenchment in climate model pluralism.

### §3.4 Bitwise Reproducibility

- **Bitwise.** They make debugging and regression testing tractable; Certification needs exact provenance; Statistical tests can hide small bugs. *Stat:* No reliable statistic found. *Move:* A case where enforcing bitwise reproducibility blocked an important performance gain without catching a bug. *Key results:* Demmel & Nguyen (2013, ARITH) 'Fast reproducible floating-point summation'; Collange et al. (2015) 'Numerical reproducibility for the parallel reduction on multi- and many-core architectures'.

- **Statistical.** Chaos amplifies rounding differences; Bitwise rules lock codes to old hardware; Climate ensembles are tested statistically. *Stat:* No reliable statistic found. *Move:* A statistically equivalent result that hid an error a bitwise check would have caught. *Key results:* Baker et al. (2015, *Geosci. Model Dev.*) 'A new ensemble-based consistency test for the Community Earth System Model'.

### §3.5 Tuning Event Generators

- **Legitimate.** Hadronisation cannot be calculated from first principles; Tunes are documented and versioned; Systematic variations between tunes are propagated. *Stat:* No reliable statistic found. *Move:* A measurement whose central value shifted outside its quoted uncertainty when the tune changed. *Key results:* Skands, Carrazza & Rojo (2014, *EPJC* 74, 3024) 'Tuning PYTHIA 8.1: the Monash 2013 tune'; Buckley et al. (2010) Professor tuning system.

- **Masks physics.** Tunes can absorb new physics; Over-tuned generators bias unfolding; Parameter degeneracies make tunes non-unique. *Stat:* No reliable statistic found. *Move:* Evidence that tuning has never hidden a real discrepancy later traced to physics. *Key results:* Buckley et al. (2011, *Phys. Rep.* 504, 145) 'General-purpose event generators for LHC physics' (on model limitations).

### §3.6 Simulation-Based Inference

- **Embrace.** It uses the full simulator, not summary statistics; It is amortised and fast; It has been applied in cosmology and particle physics. *Stat:* No reliable statistic found. *Move:* A field where SBI results were overturned by simulator misspecification no one checked. *Key results:* Cranmer, Brehmer & Louppe (2020, *PNAS* 117, 30055) 'The frontier of simulation-based inference'.

- **Caution.** The posterior is only as good as the simulator; Neural estimators can be overconfident; Coverage tests are often skipped. *Stat:* No reliable statistic found. *Move:* Systematic coverage tests showing SBI calibrated across realistic misspecification. *Key results:* Hermans et al. (2022, *TMLR*) 'A crisis in simulation-based inference? Beware, your posterior approximations can be unfaithful'.

### §3.7 Open Simulation Code

- **Mandatory.** Code is part of the method; Most errors are found by others; Open code accelerates the field. *Stat:* In a study of 402 ACM papers backed by code, Collberg & Proebsting (*CACM*, 2016) could obtain and build only 32.3% within 30 minutes and 48.3% with more effort. *Move:* Evidence that mandatory release lowers the quality or quantity of simulation research. *Key results:* Collberg & Proebsting (2016, *CACM* 59(3)) 'Repeatability in computer systems research'; Stodden et al. (2016, *Science*) 'Enhancing reproducibility for computational methods'.

- **At discretion.** Weapons and some fusion codes are classified; Groups need time to profit from years of code development; Releasing unsupported code creates misuse. *Stat:* No reliable statistic found. *Move:* A closed code whose results were found wrong only after release. *Key results:* US export-control and classification rules for weapons codes; the Stockpile Stewardship Program's restricted codes.

### §3.8 Peer Review of Code

- **Review.** Artefact badges work in computer science; Codecheck reproduced CovidSim's Report 9 results; Errors in code are common. *Stat:* An independent Codecheck reproduced Imperial College's Report 9 results from the CovidSim code in 2020, with small variations attributed to averaging over runs (Nature news, June 2020). *Move:* Evidence that code review by referees does not reduce published errors. *Key results:* Eglen & Nüst (2020) Codecheck certificate for CovidSim Report 9; ACM artefact-review badging.

- **Infeasible.** Exascale runs cannot be reproduced by a referee; Referees are unpaid and scarce; Community use is the real review. *Stat:* No reliable statistic found. *Move:* A workable code-review scheme for leadership-scale simulations. *Key results:* Discussions of artefact review limits for HPC (e.g. SC conference reproducibility initiative).

### §3.9 Lattice or Data for g-2

- **Settled by lattice.** Several lattice collaborations agree on the window observables; WP25 adopted the lattice average; The lattice is a first-principles QCD calculation. *Stat:* The Muon g-2 Theory Initiative's 2025 White Paper (arXiv:2505.21476) bases its Standard Model value 116 592 033(62)×10⁻¹¹ on a lattice-QCD average for leading hadronic vacuum polarisation (7132(61)×10⁻¹¹); Fermilab's final measurement (June 2025, 127 ppb) is 116 592 070.5(14.8)×10⁻¹¹, a difference of 38(63)×10⁻¹¹. [Revision: WP25, May 2025; Fermilab final result, June 2025.] *Move:* A new lattice result with smaller errors that moves away from the experimental value. *Key results:* Borsanyi et al. (2021, *Nature* 593, 51) BMW lattice HVP; Aliberti et al. (2025, arXiv:2505.21476) WP25.

- **Still a hint.** Older e⁺e⁻ data give a lower HVP; The lattice average is dominated by few groups; Data and lattice must agree before declaring victory. *Stat:* CMD-3's 2023 pion form-factor measurement gives a larger two-pion cross-section than earlier experiments, conflicting with KLOE by roughly 5σ near the ρ peak and with BaBar by 2–3σ, so WP25 could not combine data-driven estimates into one number. [Revision: CMD-3 PRL 132, 231903 (2024); EPJC 84 (2024) review of tensions.] *Move:* Resolution of the CMD-3/KLOE tension in favour of the higher cross-section. *Key results:* Ignatov et al. (CMD-3, 2024, *PRL* 132, 231903); Davier et al. (2024, *EPJC*) on data tensions; Aoyama et al. (2020, *Phys. Rep.*) WP20.

- **Need both.** Two methods with different systematics are the gold standard; The e⁺e⁻ puzzle is itself unexplained; Tau-decay data add a third input. *Stat:* No reliable statistic found. *Move:* A demonstrated reconciliation of lattice and data-driven HVP. *Key results:* Colangelo et al. (2022) on window observables; WP25 discussion of combination.

### §3.10 Ab Initio Nuclear Physics

- **Predictive.** Coupled-cluster methods reach lead-208; Uncertainties come from the forces, not the solver; Predictions now confront experiment. *Stat:* Hu et al. (2022, *Nature Physics* 18, 1196) predicted a lead-208 neutron skin of 0.14–0.20 fm, consistent with several probes but in mild tension with PREX. *Move:* A systematic failure of ab initio predictions across a range of nuclei. *Key results:* Hu et al. (2022) neutron skin; Hergert (2020, *Front. Phys.*) 'A guided tour of ab initio nuclear many-body theory'.

- **Phenomenology still needed.** Chiral forces are fitted and truncated; Phenomenological models cover the whole chart; Ab initio results depend on the force chosen. *Stat:* No reliable statistic found. *Move:* Ab initio predictions outperforming energy-density functionals across the nuclear chart. *Key results:* Bender, Heenen & Reinhard (2003, *RMP* 75, 121) on self-consistent mean-field models.

### §3.11 Exascale Payoff

- **Worth it.** Record turbulence and climate runs need it; National security codes require it; AI and simulation share the hardware. *Stat:* On the November 2026 TOP500 list (68th edition, 16 November 2026) LineShine (NSC Shenzhen, China) is No. 1 at 2.198 EFlop/s HPL drawing 42.2 MW; El Capitan is No. 2 at 1.809 EFlop/s (29.7 MW), Frontier No. 3 at 1.353, Aurora No. 4 at 1.012 and JUPITER Booster No. 5 at 1.000 — five HPL exascale systems; the top ten were unchanged since June 2026. [Revision: TOP500 November 2026.] *Move:* Evidence that exascale-era results could have been obtained on smaller, cheaper systems. *Key results:* US DOE Exascale Computing Project (2016–2024) final reports; Yeung et al. (*JFM*, 2025) 32,768³ turbulence.

- **Diminishing returns.** Many codes cannot use the full machine; HPL measures a benchmark, not science; Algorithmic gains have historically matched hardware gains. *Stat:* No reliable statistic found. *Move:* A clear exascale-only discovery that shifted a field. *Key results:* PITAC (2005) and NITRD reports on algorithms versus hardware speed-ups.

### §3.12 Quantum Simulation's Advantage

- **Digital quantum computers.** Willow demonstrated below-threshold error correction; Quantum Echoes reported a 13,000× speed-up on a physics observable; Feynman's original motivation was simulation. *Stat:* Google reported (Nature, 22 October 2025) measuring OTOC(2) on 65 qubits in 2.1 hours per circuit versus an estimated 3.2 years on Frontier (~13,000×); Willow (December 2024) completed a random-circuit benchmark in under five minutes. [Revision: Google Quantum AI, Oct 2025.] *Move:* A classical algorithm reproducing the Quantum Echoes observable in comparable time. *Key results:* Feynman (1982, *IJTP* 21, 467) 'Simulating physics with computers'; Google Quantum AI (2024, *Nature*) below-threshold error correction; (2025, *Nature*) 'Observation of constructive interference at the edge of quantum ergodicity'.

- **Classical algorithms keep up.** IBM's 2023 'utility' experiment was reproduced classically within weeks; Physical states are often weakly entangled; Classical hardware keeps improving. *Stat:* IBM's 127-qubit kicked-Ising experiment (*Nature*, June 2023) was matched by tensor-network and Pauli-dynamics simulations to absolute accuracy below 0.01 (*Science Advances*, 2024; Tindall et al., *PRX Quantum* 5, 010308, 2024). *Move:* A useful physics result from a quantum computer that resists classical simulation for several years. *Key results:* Kim et al. (2023, *Nature* 618, 500); Begušić, Gray & Chan (2024, *Sci. Adv.*); Tindall et al. (2024, *PRX Quantum*).

- **Analogue simulators first.** Analogue devices scale to hundreds of particles; They target physics questions directly; They need no error correction. *Stat:* No reliable statistic found. *Move:* Evidence that analogue simulators cannot be verified well enough to trust. *Key results:* Lloyd (1996, *Science* 273, 1073) 'Universal quantum simulators'; Bloch, Dalibard & Nascimbène (2012, *Nat. Phys.*) 'Quantum simulations with ultracold quantum gases'.

### §3.13 Simulating Turbulence

- **Brute force.** DNS is free of closure assumptions; It provides ground truth for models; Exascale reaches higher Reynolds numbers. *Stat:* Yeung and colleagues ran forced isotropic turbulence on a 32,768³ grid (~35 trillion points) on Frontier, reaching Taylor-scale Reynolds number ~2,500 (ORNL, *JFM* 2025). *Move:* A turbulence question that DNS at the largest scale failed to settle. *Key results:* Moin & Mahesh (1998, *Annu. Rev. Fluid Mech.*) 'Direct numerical simulation: a tool in turbulence research'; Yeung et al. (2025, *JFM*).

- **Closure models.** DNS cost scales roughly as Re³; Engineering and climate flows are far beyond DNS; Models embody physical insight. *Stat:* No reliable statistic found. *Move:* DNS reaching engineering Reynolds numbers for complex geometries. *Key results:* Pope (2000) *Turbulent Flows*; Spalart (2000, *Int. J. Heat Fluid Flow*) on DNS cost.

### §3.14 Understanding from Simulation

- **Explains.** Switching physics on and off reveals causes; Simulations suggested mechanisms later confirmed; Understanding need not be analytic. *Stat:* No reliable statistic found. *Move:* A simulated mechanism shown to be a numerical artefact. *Key results:* Humphreys (2004) *Extending Ourselves*; Lenhard (2006, *Phil. Sci.*) 'Surprised by a nanowire: simulation, control, and understanding'.

- **Only reproduces.** No one can follow billions of operations; Reproduction is not explanation; Insight still needs reduced models. *Stat:* No reliable statistic found. *Move:* A complex-system insight obtained only from a large simulation and not reducible to a simpler model. *Key results:* Humphreys (2009, *Synthese*) 'The philosophical novelty of computer simulation methods' (epistemic opacity).

### §3.15 ML Surrogates

- **Replace.** They make ensembles and design loops affordable; They can be retrained as codes improve; Speed enables uncertainty quantification. *Stat:* No reliable statistic found. *Move:* A surrogate failing badly outside its training distribution in a production setting. *Key results:* Kasim et al. (2021, *Mach. Learn.: Sci. Technol.*) 'Building high accuracy emulators for scientific simulations with deep neural architecture search'.

- **Supplement.** Extrapolation is unreliable; Errors are hard to bound; Surrogates inherit simulator biases. *Stat:* McGreivy & Hakim (*Nature Machine Intelligence*, 2024) found 79% (60 of 76) of papers claiming ML solvers beat standard methods for fluid PDEs used weak baselines. *Move:* Surrogates with guaranteed error bounds across a realistic parameter range. *Key results:* McGreivy & Hakim (2024, *Nat. Mach. Intell.*) 'Weak baselines and reporting biases lead to overoptimism in ML for fluid-related PDEs'.

### §3.16 Physics-Informed ML

- **Physics constraints.** Constraints reduce data needs; They guarantee physical consistency; Symmetries generalise better. *Stat:* No reliable statistic found. *Move:* Evidence that unconstrained models generalise as well on physics tasks. *Key results:* Raissi, Perdikaris & Karniadakis (2019, *J. Comput. Phys.* 378, 686) PINNs; Batzner et al. (2022, *Nat. Commun.*) equivariant potentials.

- **Data first.** PINNs often fail to train; Learned weather models succeeded without hard constraints; Constraints can encode wrong physics. *Stat:* Krishnapriyan et al. (NeurIPS 2021) showed standard PINNs fail on moderately hard convection and reaction problems because soft constraints create ill-conditioned loss landscapes. *Move:* A pure data-driven model violating conservation in a way that ruins a forecast. *Key results:* Krishnapriyan et al. (2021, NeurIPS) 'Characterizing possible failure modes in PINNs'; Sutton (2019) 'The bitter lesson'.

### §3.17 AI Weather Forecasting

- **AI-led.** GraphCast and GenCast beat ECMWF systems on most targets; ECMWF runs AIFS operationally; Cost falls by orders of magnitude. *Stat:* GraphCast beat ECMWF's HRES on 90.3% of 1,380 targets (*Science*, 2023); GenCast beat ENS on 97.2% of 1,320 targets (*Nature*, 2024); ECMWF made AIFS Single operational on 25 February 2025 and AIFS ENS on 1 July 2025. [Revision: ECMWF announcements, 2025.] *Move:* Learned models failing on unprecedented extremes that physics models caught. *Key results:* Lam et al. (2023, *Science* 382, 1416) GraphCast; Price et al. (2025, *Nature* 637, 84) GenCast; ECMWF AIFS (2025).

- **Physics-led.** Training data come from physics-based reanalysis; Climate change pushes beyond training data; Hybrid models keep physics in the loop. *Stat:* No reliable statistic found. *Move:* A learned model trained without physics-based reanalysis matching operational skill. *Key results:* Bauer, Thorpe & Brunet (2015, *Nature* 525, 47) 'The quiet revolution of numerical weather prediction'; Kochkov et al. (2024, *Nature*) NeuralGCM hybrid.

### §3.18 ML Baselines and Hype

- **Reform.** Weak baselines inflate claimed speed-ups; Negative results are rarely published; Hype misdirects funding. *Stat:* McGreivy & Hakim (2024) found 79% of 76 ML-for-fluid-PDE papers claiming outperformance used weak baselines, and 93% of surveyed claims were positive. *Move:* Evidence that weak baselines have not distorted the field's direction. *Key results:* McGreivy & Hakim (2024, *Nat. Mach. Intell.*); Kapoor & Narayanan (2023, *Patterns*) 'Leakage and the reproducibility crisis in ML-based science'.

- **Self-correcting.** Benchmark suites are emerging; Real successes such as weather show the payoff; Rules can stifle exploration. *Stat:* No reliable statistic found. *Move:* The field's error rate staying flat despite new benchmarks. *Key results:* PDEBench (Takamoto et al. 2022, NeurIPS Datasets and Benchmarks).

### §3.19 Foundation Models for Physics

- **Promising.** Pretraining transfers across fluid systems; It mirrors success in language; It lowers data needs for new problems. *Stat:* No reliable statistic found. *Move:* Pretrained physics models failing to beat task-specific models at equal compute. *Key results:* McCabe et al. (2023, arXiv:2310.02994) 'Multiple Physics Pretraining for physical surrogate models' (Polymathic AI); Bommasani et al. (2021) on foundation models.

- **Overhyped.** Physics data are scarce and heterogeneous; Benchmarks are immature; Transfer gains are small so far. *Stat:* No reliable statistic found. *Move:* A foundation model producing a new physics result no task-specific model could. *Key results:* McGreivy & Hakim (2024) on overoptimism; NAS/NASEM workshop reports on AI for science (2023–24).

### §3.20 AI-Written Research Code

- **Welcome.** They lower the barrier to good practice; Physicists can focus on physics; Tests verify output regardless of author. *Stat:* No reliable statistic found. *Move:* A published simulation result invalidated by an AI-introduced bug. *Key results:* No reliable peer-reviewed evaluation of AI-generated physics simulation code was found; general studies of coding assistants (e.g. Peng et al. 2023, arXiv:2302.06590) concern productivity.

- **Restrict.** Numerical bugs are silent; Physicists often lack test coverage; Accountability needs human authorship. *Stat:* No reliable statistic found. *Move:* Evidence that AI-written research code has a lower error rate than human-written code. *Key results:* Pearce et al. (2022, IEEE S&P) on insecure code from coding assistants.

### §3.21 Interpretability of Learned Models

- **Required.** Interpretable models can be checked against theory; Symbolic regression recovers laws; High-stakes uses need explanation. *Stat:* No reliable statistic found. *Move:* A case where an interpretable model was less trustworthy than a black box. *Key results:* Rudin (2019, *Nat. Mach. Intell.*) 'Stop explaining black box machine learning models for high stakes decisions'; Cranmer et al. (2020, NeurIPS) symbolic models from deep learning.

- **Accuracy suffices.** Many accepted physics tools are opaque; Validation is the real test; Interpretability methods are themselves unreliable. *Stat:* No reliable statistic found. *Move:* A validated black box that failed in a way interpretability would have revealed. *Key results:* Lipton (2018, *ACM Queue*) 'The mythos of model interpretability'.

### §3.22 Climate Models for Policy

- **Fit for policy.** Past projections matched later observations; Physical basis is well established; Uncertainty ranges are explicit. *Stat:* Hausfather et al. (*GRL*, 2020) found 14 of 17 model projections published 1970–2007 consistent with observed warming once forcing differences were accounted for; IPCC AR6 assesses climate sensitivity at 3 °C best estimate (likely 2.5–4 °C). *Move:* Observed warming leaving the model ensemble range for a sustained period. *Key results:* Hausfather et al. (2020, *GRL* 47) 'Evaluating the performance of past climate model projections'; IPCC AR6 WGI (2021) ch. 7.

- **Unfit.** Cloud feedbacks remain uncertain; Regional projections diverge; Hot models inflated some projections. *Stat:* No reliable statistic found. *Move:* Independent validation showing regional projections are skilful. *Key results:* Palmer & Stevens (2019, *PNAS*) 'The scientific challenge of understanding and estimating climate change' (on model limits, though not arguing unfitness).

### §3.23 Hot Models and Model Weighting

- **Weight by performance.** Hot models bias unweighted averages upward; Observations constrain sensitivity; IPCC AR6 used assessed warming, not raw model averages. *Stat:* Hausfather et al. (*Nature*, May 2022) warned that many CMIP6 models run 'hot' and recommended screening or weighting; AR6's very likely sensitivity range is 2–5 °C. *Move:* Weighting schemes giving systematically worse out-of-sample predictions. *Key results:* Knutti (2010, *Climatic Change*) 'The end of model democracy?'; Hausfather et al. (2022, *Nature* 605, 26) 'Climate simulations: recognize the hot model problem'.

- **Model democracy.** Models share code and are not independent anyway; Metrics reward tuning to the past; Weighting hides structural uncertainty. *Stat:* No reliable statistic found. *Move:* A weighting scheme agreed across modelling centres and validated out of sample. *Key results:* Lenhard & Winsberg (2010) on climate model pluralism; Parker (2010) on ensemble interpretation.

### §3.24 Km-Scale Digital Twins

- **Resolution first.** Convection-permitting runs remove uncertain schemes; Users need local detail; Exascale makes it feasible. *Stat:* The EU's Destination Earth system launched in June 2024 on LUMI; its Climate Change Adaptation twin runs multi-decadal projections at 5–10 km resolution. [Revision: ECMWF/DestinE, 2024–25.] *Move:* Km-scale runs failing to reduce key biases relative to coarse models. *Key results:* Bauer, Stevens & Hazeleger (2021, *Nat. Clim. Change*) 'A digital twin of Earth for the green transition'; Stevens et al. (2019) DYAMOND.

- **Ensembles first.** Internal variability needs large ensembles; Policy needs probabilities; Resolution gains are uneven. *Stat:* No reliable statistic found. *Move:* A single km-scale projection reliably outperforming a large coarse ensemble for decisions. *Key results:* Deser et al. (2020, *Nat. Clim. Change*) on large ensembles.

### §3.25 Fusion Plasma Codes

- **Predictive.** SPARC's design rests on integrated modelling; Turbulence codes match many experiments; Prediction saves costly iterations. *Stat:* Rodriguez-Fernandez et al. (*J. Plasma Phys.*, 2020) predicted Q ≈ 9 (about 100 MW) for SPARC's nominal DT H-mode with physics-based integrated modelling, and Q ≈ 11 from empirical scalings. *Move:* A new device falling well short of code predictions. *Key results:* Rodriguez-Fernandez et al. (2020, *J. Plasma Phys.* 86); Jenko et al. (2000, *Phys. Plasmas*) GENE gyrokinetic code.

- **Experiment-led.** Edge and disruption physics are poorly predicted; Empirical scalings carry the design; Past devices surprised designers. *Stat:* No reliable statistic found. *Move:* Codes predicting disruptions reliably before they occur. *Key results:* ITER Physics Basis (1999, *Nucl. Fusion*) empirical scaling laws; Kates-Harbeck et al. (2019, *Nature*) on disruption prediction by learning from data.

### §3.26 Subgrid Physics in Cosmology

- **Predictive.** Many untargeted observables match; Calibration is transparent; Simulations have predicted new phenomena. *Stat:* The Millennium Simulation (Springel et al., *Nature* 2005) followed ~10¹⁰ particles; IllustrisTNG calibrated its model mainly to the stellar-mass function, stellar-to-halo-mass relation and cosmic star-formation density (Pillepich et al., *MNRAS* 2018). *Move:* Major failures in untargeted predictions across simulation suites. *Key results:* Springel et al. (2005, *Nature* 435, 629); Schaye et al. (2015, *MNRAS*) EAGLE; Pillepich et al. (2018, *MNRAS*) IllustrisTNG model.

- **Tuned.** Different feedback recipes give different galaxies; Calibrated relations cannot test the model; Resolution changes require retuning. *Stat:* The Aquila comparison (2012) found large differences in stellar mass, size and morphology among codes using their own feedback models. *Move:* Convergence of independent subgrid models on the same untargeted predictions. *Key results:* Scannapieco et al. (2012) Aquila; Crain & van de Voort (2023, *ARA&A*) on enduring successes and challenges.

### §3.27 Physicists Modelling Society

- **Welcome.** Network and epidemic models became essential in COVID-19; Universality applies beyond physics; Cross-disciplinary work refreshes fields. *Stat:* No reliable statistic found. *Move:* Physics-derived social models consistently underperforming domain models. *Key results:* Castellano, Fortunato & Loreto (2009, *RMP* 81, 591) 'Statistical physics of social dynamics'; Pastor-Satorras et al. (2015, *RMP*) epidemic processes in networks.

- **Overreach.** Human behaviour adapts to models; Domain experts are often sidelined; Simple models can mislead policy. *Stat:* No reliable statistic found. *Move:* Evidence that physicist-led models had better policy outcomes than domain-led models. *Key results:* Critiques in the economics literature (e.g. Gallegati et al. 2006, *Physica A* 'Worrying trends in econophysics').

### §3.28 Archiving Simulation Output

- **Archive.** Public releases such as IllustrisTNG enable hundreds of studies; Reruns may be impossible on future machines; Archiving supports reproducibility. *Stat:* IllustrisTNG publicly released its simulation outputs (Nelson et al., *Comput. Astrophys. Cosmol.* 2019); a snapshot of the 32,768³ turbulence run is served by the Johns Hopkins Turbulence Database. *Move:* Archived outputs going largely unused relative to their cost. *Key results:* Nelson et al. (2019) IllustrisTNG public data release; Li et al. (2008, *J. Turbulence*) JHU turbulence database.

- **Regenerate.** Storage costs are rising; Most output is never reread; Inputs plus code define the result. *Stat:* No reliable statistic found. *Move:* A regenerated run failing to reproduce archived science. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.29 Research Software Engineers

- **RSE careers.** Physicists are rarely trained in software engineering; Codes outlive PhD students; RSEs improve performance and reliability. *Stat:* The US-RSE association reported more than 3,700 members by the end of 2025; the UK Society of RSE had 713 paid members in June 2025. A 2014 UK survey of 417 researchers found 92% used research software and 69% said research would be impractical without it. [Revision: US-RSE (Dec 2025); Society of RSE annual report (2025); SSI survey (2014).] *Move:* Evidence that RSE-built codes are no more reliable than physicist-built ones. *Key results:* Baxter et al. (2012) 'The research software engineer'; Cohen et al. (2021, *IEEE Software*) 'The four pillars of research software engineering'.

- **Physicists code.** Domain knowledge shapes numerical choices; Separating roles slows research; Funding for RSEs is scarce. *Stat:* No reliable statistic found. *Move:* A major code where physicist-only development led to unmaintainable software that RSEs rescued. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.30 Software Citation

- **Cite software.** It rewards maintenance; It improves provenance; Principles and DOIs already exist. *Stat:* No reliable statistic found. *Move:* Evidence that software citation does not change hiring or funding. *Key results:* Smith, Katz, Niemeyer & FORCE11 (2016, *PeerJ Comput. Sci.* 2, e86) 'Software citation principles'.

- **Papers suffice.** Citation counts are already inflated; Method papers cover major codes; Hiring rewards physics, not software. *Stat:* No reliable statistic found. *Move:* A hiring system that rewarded software citations without harming physics output. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.31 Legacy Codes and Languages

- **Keep Fortran/C++.** Decades of validation are embedded; Compilers and libraries are mature; Rewrites stall science. *Stat:* No reliable statistic found. *Move:* A rewrite into a new language that delivered faster science without regressions. *Key results:* Stockpile and climate codes' long-lived Fortran bases; Kokkos (Edwards, Trott & Sunderland 2014, *JPDC*) for C++ portability.

- **Julia.** Performance near C with high-level syntax; Multiple dispatch suits numerical code; Climate projects use it (CliMA). *Stat:* No reliable statistic found. *Move:* A large Julia physics code adopted widely beyond its founding group. *Key results:* Bezanson et al. (2017, *SIAM Review* 59, 65) 'Julia: a fresh approach to numerical computing'.

- **Python over compiled kernels.** Python dominates training and ML; Libraries such as NumPy and JAX are ubiquitous; It lowers the barrier for students. *Stat:* No reliable statistic found. *Move:* Python-led codes failing to scale on leadership machines. *Key results:* Harris et al. (2020, *Nature* 585, 357) 'Array programming with NumPy'.

### §3.32 Energy Cost of Computing

- **Priority.** Top systems draw tens of megawatts; Efficiency varies widely; Climate scientists should model good practice. *Stat:* The November 2026 Green500 is led by KAIROS (Toulouse, 73.28 GFlops/W, 46 kW); El Capitan runs at 60.94 GFlops/W and LineShine at 52.07 GFlops/W. [Revision: Green500 November 2026.] On the same lists LineShine draws 42.2 MW and El Capitan 29.7 MW. *Move:* Evidence that energy accounting misallocates compute away from high-value science. *Key results:* Lannelongue, Grealey & Inouye (2021, *Adv. Sci.*) 'Green algorithms'; Strubell, Ganesh & McCallum (2019, ACL) on ML energy.

- **Secondary.** HPC is a small share of electricity use; Simulations often replace costlier experiments; Efficiency improves each generation. *Stat:* No reliable statistic found. *Move:* A credible estimate showing HPC's share of national emissions is large. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.33 Cloud or National Centres

- **Cloud.** No queue for small and medium jobs; Hyperscalers build the largest AI systems; Pay-per-use suits bursty work. *Stat:* Microsoft Azure's Eagle is No. 7 on the November 2026 TOP500 at 561.2 PFlop/s. [Revision: TOP500 November 2026.] *Move:* Total cost of cloud simulation matching national centres at scale. *Key results:* No single key text identified; the position is held in practice (see §5).

- **National centres.** Tightly coupled codes need low-latency interconnects; Public ownership protects access; Centres train users. *Stat:* On the November 2026 TOP500 list (68th edition, 16 November 2026) LineShine (NSC Shenzhen, China) is No. 1 at 2.198 EFlop/s HPL drawing 42.2 MW; El Capitan is No. 2 at 1.809 EFlop/s (29.7 MW), Frontier No. 3 at 1.353, Aurora No. 4 at 1.012 and JUPITER Booster No. 5 at 1.000 — five HPL exascale systems; the top ten were unchanged since June 2026. [Revision: TOP500 November 2026.] *Move:* Cloud systems matching national centres for tightly coupled physics codes at equal cost. *Key results:* US DOE leadership computing facilities (OLCF, ALCF); EuroHPC Joint Undertaking.

### §3.34 GPU Portability

- **Portable.** Top systems use AMD, Intel and NVIDIA GPUs; Codes outlive hardware; Portability layers are mature. *Stat:* The top five November 2026 systems use AMD (El Capitan, Frontier), Intel (Aurora), NVIDIA (JUPITER) and a custom Chinese processor (LineShine). [Revision: TOP500 November 2026.] *Move:* Portability layers costing more performance than they save in porting effort. *Key results:* Edwards, Trott & Sunderland (2014, *JPDC*) Kokkos; Trott et al. (2022, *IEEE TPDS*) Kokkos 3.

- **Native.** Abstractions leave performance on the table; Vendors support their own tools best; Lattice and ML codes are tuned for specific hardware. *Stat:* No reliable statistic found. *Move:* Native-optimised codes outperforming portable ones over a machine's lifetime including porting costs. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.35 Open or Commercial Codes

- **Open source.** Reproducibility needs inspectable code; Open communities fix bugs; No licence barrier for poorer institutions. *Stat:* No reliable statistic found. *Move:* Open codes found less reliable than commercial ones on standard benchmarks. *Key results:* Giannozzi et al. (2009, *J. Phys.: Condens. Matter*) Quantum ESPRESSO; Stodden et al. (2016).

- **Commercial.** Support contracts fix problems quickly; Licences fund development; Industry uses them. *Stat:* No reliable statistic found. *Move:* Commercial codes with documented validation exceeding open alternatives. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.36 Allocating Supercomputer Time

- **Capability.** Grand challenges need the full machine; Small jobs can run elsewhere; Concentrated awards produce landmark results. *Stat:* No reliable statistic found. *Move:* Grand-challenge allocations yielding less science per node-hour than broad ones. *Key results:* US DOE INCITE programme; PRACE/EuroHPC access calls.

- **Broad access.** Most science uses modest scale; Concentration favours established groups; Diversity of users drives innovation. *Stat:* No reliable statistic found. *Move:* Broad allocation failing to produce results that capability runs did. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.37 Export Controls on Supercomputing

- **Necessary.** Weapons simulation uses the same machines; Several Chinese centres are on the Entity List; Controls slow military applications. *Stat:* US BIS rules of October 2022 restricted advanced computing items and supercomputer end uses for China and added National Supercomputing Centers (including Shenzhen) to the Entity List; LineShine at NSC Shenzhen nonetheless topped the TOP500 in June 2026 using a domestic processor. [Revision: BIS Federal Register 13 Oct 2022; TOP500 Nov 2026.] *Move:* Evidence that controls failed to slow military capability while harming open science. *Key results:* US BIS (2022) interim final rule; CRS report R48642 (2025) on export controls and advanced semiconductors.

- **Harmful to science.** They drove China to domestic processors; Collaboration and benchmarking suffer; Open science relies on shared tools. *Stat:* No reliable statistic found. *Move:* Controls demonstrably preserving a lasting technological lead. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.38 Weapons Simulation

- **Legitimate.** It avoids explosive testing; It funds computing advances used across science; Weapons safety is a public good. *Stat:* The US has not conducted a nuclear explosive test since Divider (23 September 1992); El Capitan at Lawrence Livermore, the No. 2 TOP500 system, serves the NNSA stockpile mission. [Revision: TOP500 November 2026.] *Move:* Evidence that simulation-based stewardship enables new weapon designs rather than maintenance. *Key results:* National Research Council (2002) *Technical Issues Related to the CTBT*; NNSA ASC 25-year accomplishments report (2022).

- **Troubling.** It maintains weapons indefinitely; It concentrates computing in weapons labs; Physicists should not serve deterrence. *Stat:* No reliable statistic found. *Move:* Evidence that stewardship has accelerated disarmament. *Key results:* Russell–Einstein Manifesto (1955); critiques in *Bulletin of the Atomic Scientists*.

### §3.39 Models in Emergency Policy

- **Rely.** Waiting for data costs lives; Models make assumptions explicit; Codecheck reproduced key COVID-19 results. *Stat:* Imperial College Report 9 (16 March 2020) projected about 510,000 deaths in Great Britain for an unmitigated epidemic and ICU demand over 30 times capacity; its results were independently reproduced (Codecheck, June 2020). *Move:* Model-led decisions systematically worse than heuristic decisions in comparable cases. *Key results:* Ferguson et al. (2020) Report 9; Saltelli et al. (2020, *Nature* 582, 482) 'Five ways to ensure that models serve society'.

- **Caution.** Scenario ranges are read as forecasts; Code quality was criticised; Models can crowd out other evidence. *Stat:* No reliable statistic found. *Move:* Evidence that model uncertainty was well communicated and understood by decision makers. *Key results:* Saltelli et al. (2020) manifesto on model humility; Rhodes & Lancaster (2020) on evidence-making.

### §3.40 Computation in Physics Curricula

- **Core.** Most graduates use computation at work; Computation deepens physics understanding; Integration beats a single elective. *Stat:* Caballero & Merner (*PRPER* 14, 020129, 2018) surveyed 1,246 faculty at 357 US institutions: over half of departments had faculty teaching computation, but only about 24–28% had a majority reporting it in introductory or advanced courses. *Move:* Integrated computation reducing physics conceptual learning. *Key results:* Caballero & Merner (2018); AAPT (2016) 'Recommendations for computational physics in the undergraduate physics curriculum'.

- **Elective.** Core physics content is already squeezed; Not all physicists compute; Specialist courses go deeper. *Stat:* No reliable statistic found. *Move:* Graduates without computational training faring as well in employment. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.41 Funding Balance

- **More to computation.** Computing returns grow with hardware; Simulation explores inaccessible regimes; It complements every experiment. *Stat:* No reliable statistic found. *Move:* Fields where shifting money to computation slowed discovery. *Key results:* National Academies decadal surveys' computing recommendations.

- **Experiments first.** Simulations need validation data; Surprises come from nature; Instruments take decades to build. *Stat:* No reliable statistic found. *Move:* A major discovery made by simulation alone. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.42 Supercomputer Rankings

- **Useful.** It is simple and comparable; Trends guide planning; HPCG and Green500 complement it. *Stat:* On the November 2026 TOP500 list (68th edition, 16 November 2026) LineShine (NSC Shenzhen, China) is No. 1 at 2.198 EFlop/s HPL drawing 42.2 MW; El Capitan is No. 2 at 1.809 EFlop/s (29.7 MW), Frontier No. 3 at 1.353, Aurora No. 4 at 1.012 and JUPITER Booster No. 5 at 1.000 — five HPL exascale systems; the top ten were unchanged since June 2026. [Revision: TOP500 November 2026.] *Move:* Evidence that HPL rank has no relationship to scientific productivity. *Key results:* Dongarra, Luszczek & Petitet (2003) 'The LINPACK benchmark: past, present and future'.

- **Misleading.** HPCG runs at a few percent of HPL; Large AI systems never submit; Rankings drive prestige purchases. *Stat:* LineShine scores 22.0 PFlop/s on HPCG versus 2,198 PFlop/s on HPL — about 1%. [Revision: TOP500 November 2026.] *Move:* Procurement decisions guided by HPL rank producing better science than application-based procurement. *Key results:* Dongarra & Heroux (2013, Sandia report) 'Toward a new metric for ranking high performance computing systems'.


## §4 Archetype research

### The Lattice QCD Theorist (`sim-lattice`)
A member of a large lattice collaboration who computes hadronic quantities from first principles on leadership supercomputers. Why: Lattice QCD is the clearest case of simulation replacing measurement-based inputs; this holder treats it as settled first-principles physics. Holds at 80+: *Settled by lattice* (Lattice or Data for g-2, §3.9); *Predictive* (Ab Initio Nuclear Physics, §3.10). Receptive to: Receptive to formal VVUQ and code comparison. Closed to: Closed to the view that the g-2 tension is alive. Emblem: `sim-lattice.svg`.

### The Data-Driven Hadronic Phenomenologist (`sim-dispersive`)
A theorist who builds the hadronic vacuum polarisation from measured e⁺e⁻ cross-sections and dispersion relations. Why: Takes up Experi's unheld *Still a hint* pole: the dispersive data still disagree with experiment, and the e⁺e⁻ puzzle is itself unexplained. Holds at 80+: *Still a hint* (Lattice or Data for g-2, §3.9). Receptive to: Receptive to generator tuning and ab initio caution. Closed to: Closed to treating WP25's lattice average as final. Emblem: `sim-dispersive.svg`.

### The Climate Modeller (`sim-climate`)
A scientist at a national modelling centre who develops an Earth-system model and contributes to CMIP. Why: Defends climate models' fitness for policy and their energy accountability while favouring large ensembles. Holds at 80+: *Fit for policy* (Climate Models for Policy, §3.22); *Weight by performance* (Hot Models and Model Weighting, §3.23); *Priority* (Energy Cost of Computing, §3.32). Receptive to: Receptive to AI emulation of components. Closed to: Closed to AI replacing physics-based models and to model democracy. Emblem: `sim-climate.svg`.

### The ML-for-Science Researcher (`sim-ml`)
A researcher who builds neural surrogates, learned weather models and simulation-based inference tools. Why: Champions learned models across the board. Holds at 80+: *Embrace* (Simulation-Based Inference, §3.6); *AI-led* (AI Weather Forecasting, §3.17); *Promising* (Foundation Models for Physics, §3.19). Receptive to: Receptive to stricter baselines. Closed to: Closed to restricting AI tools and to HPL-centred rankings. Emblem: `sim-ml.svg`.

### The Quantum Simulation Researcher (`sim-quantum`)
A physicist on a superconducting-qubit team working towards beyond-classical simulation of quantum many-body dynamics. Why: Holds that digital quantum processors will deliver the first useful advantage. Holds at 80+: *Digital quantum computers* (Quantum Simulation's Advantage, §3.12). Receptive to: Receptive to analogue simulators. Closed to: Closed to the claim that classical algorithms will always catch up. Emblem: `sim-quantum.svg`.

### The Tensor-Network Classicist (`sim-tensor`)
A computational physicist who uses tensor networks and Pauli-path methods to simulate quantum devices classically. Why: Holds that classical algorithms keep pace with quantum claims, and is sceptical of hype elsewhere. Holds at 80+: *Classical algorithms keep up* (Quantum Simulation's Advantage, §3.12). Receptive to: Receptive to algorithmic investment. Closed to: Closed to foundation-model hype and quantum-advantage timelines. Emblem: `sim-tensor.svg`.

### The Cosmological Simulator (`sim-cosmo`)
An astrophysicist who runs large hydrodynamic galaxy-formation simulations and releases their outputs. Why: Defends code comparisons, archived outputs and the predictive power of calibrated simulations. Holds at 80+: *Essential* (Code Comparison Projects, §3.3); *Predictive* (Subgrid Physics in Cosmology, §3.26); *Archive* (Archiving Simulation Output, §3.28). Receptive to: Receptive to simulation-based inference. Closed to: Closed to treating subgrid calibration as mere curve-fitting. Emblem: `sim-cosmo.svg`.

### The Fusion Plasma Code Developer (`sim-plasma`)
A developer of gyrokinetic and integrated-modelling codes used to design tokamaks. Why: Holds that plasma codes are predictive and that ML-for-physics claims need strict baselines. Holds at 80+: *Physics constraints* (Physics-Informed ML, §3.16); *Reform* (ML Baselines and Hype, §3.18); *Predictive* (Fusion Plasma Codes, §3.25). Receptive to: Receptive to physics-informed ML. Closed to: Closed to experiment-only design. Emblem: `sim-plasma.svg`.

### The Research Software Engineer (`sim-rse`)
A professional software engineer embedded in a physics department who maintains community simulation codes. Why: Champions open code, code review, citation, portability and computational training. Holds at 80+: *Mandatory* (Open Simulation Code, §3.7); *RSE careers* (Research Software Engineers, §3.29); *Cite software* (Software Citation, §3.30). Receptive to: Receptive to Julia and Python front-ends. Closed to: Closed to closed code and to unreviewed research software. Emblem: `sim-rse.svg`.

### The Philosopher of Simulation (`sim-philosopher`)
A philosopher of science who studies how simulations generate knowledge in physics and climate science. Why: Holds that interpretability matters and that simulation alone can fail to explain. Holds at 80+: *Only reproduces* (Understanding from Simulation, §3.14); *Required* (Interpretability of Learned Models, §3.21). Receptive to: Receptive to judgement-based validation and caution about models in policy. Closed to: Closed to treating opacity as harmless. Emblem: `sim-philosopher.svg`.

### The Supercomputing Centre Director (`sim-centre`)
The director of a national leadership computing facility, responsible for procurement, allocations and operations. Institutional archetype. Why: Speaks for the institution that buys and runs exascale machines. Holds at 80+: *Worth it* (Exascale Payoff, §3.11); *Resolution first* (Km-Scale Digital Twins, §3.24); *Capability* (Allocating Supercomputer Time, §3.36). Receptive to: Receptive to energy accounting. Closed to: Closed to moving national computing to commercial clouds. Emblem: `sim-centre.svg`.

### The Weapons-Lab Simulation Scientist (`sim-stockpile`)
A computational physicist at a national security laboratory working on stockpile stewardship codes. Institutional archetype. Why: Speaks for the laboratories whose missions drove formal VVUQ and the largest machines. Holds at 80+: *Formal VVUQ* (Verification and Validation, §3.1); *Necessary* (Export Controls on Supercomputing, §3.37); *Legitimate* (Weapons Simulation, §3.38). Receptive to: Receptive to code comparison and ensembles. Closed to: Closed to open release of weapons codes and to AI-written code without review. Emblem: `sim-stockpile.svg`.

### The Sceptical Experimentalist (`sim-sceptic`)
An experimental physicist who uses simulations daily but holds that only measurement settles questions. Why: Holds that experiment leads, that simulation is not experiment, and that surrogates must stay subordinate. Holds at 80+: *Inferior* (Simulation as Experiment, §3.2); *Legitimate* (Tuning Event Generators, §3.5); *Experiments first* (Funding Balance, §3.41). Receptive to: Receptive to generator tuning and verification. Closed to: Closed to shifting funds from experiments to computing. Emblem: `sim-sceptic.svg`.

### The Government Science Adviser (`sim-adviser`)
A senior adviser who brings models to ministers during emergencies and climate negotiations. Institutional archetype. Why: Speaks for the policy institutions that consume simulation results. Holds at 80+: *Fit for policy* (Climate Models for Policy, §3.22); *Welcome* (Physicists Modelling Society, §3.27); *Rely* (Models in Emergency Policy, §3.39). Receptive to: Receptive to model weighting and interpretability. Closed to: Closed to ignoring models in emergencies. Emblem: `sim-adviser.svg`.

### The GPU Performance Engineer (`sim-perf`)
An HPC performance engineer who tunes simulation kernels for each new GPU generation and benchmarks real applications. Why: Holds Native (§3.34) because hand-tuned kernels still beat portability layers on new hardware, Misleading (§3.42) because LINPACK rankings reward a dense-matrix benchmark few science codes resemble, and Brute force (§3.13) because direct simulation at scale removes closure assumptions; leans Keep Fortran/C++ (§3.31). Added in the 2026-12-02 rules retrofit. Holds at 80+: *Brute force* (Simulating Turbulence, §3.13); *Native* (GPU Portability, §3.34); *Misleading* (Supercomputer Rankings, §3.42). Receptive to: Receptive to exascale investment and to resolution-first digital twins. Closed to: Closed to judging machines by one benchmark. Emblem: `sim-perf.svg`.

### The Reproducibility Editor (`sim-repro`)
A journal reproducibility editor who runs artifact evaluation for computational papers. Why: Holds Bitwise (§3.4) where it can be had and Review (§3.8) because a computational result is only as good as the code behind it; leans Restrict on AI-written research code until it can be reviewed (§3.20). Added in the 2026-12-02 rules retrofit. Holds at 80+: *Bitwise* (Bitwise Reproducibility, §3.4); *Review* (Peer Review of Code, §3.8). Receptive to: Receptive to open code, software citation and archiving outputs. Closed to: Closed to unreviewed code behind published results. Emblem: `sim-repro.svg`.

### The AI-for-Science Founder (`sim-aistartup`)
The founder of a start-up selling machine-learned surrogates and AI coding tools to engineering and physics teams, running everything on commercial cloud. Why: Holds Replace (§3.15), Welcome (§3.20) and Cloud (§3.33) because learned surrogates and AI-written code already cut cost and time, and elastic cloud suits bursty workloads better than national queues. Added in the 2026-12-02 rules retrofit. Holds at 80+: *Replace* (ML Surrogates, §3.15); *Welcome* (AI-Written Research Code, §3.20); *Cloud* (Cloud or National Centres, §3.33). Receptive to: Receptive to foundation models, AI weather forecasting and simulation-based inference. Closed to: Closed to national-centre monopolies and to blanket bans on AI-written code. Emblem: `sim-aistartup.svg`.

### The Computational Physics Educator (`sim-educator`)
A physics lecturer who built a department's computational curriculum around Python, notebooks and open codes. Why: Holds Core (§3.40), Python over compiled kernels (§3.31) and Open source (§3.35) because students learn by reading and changing real code, and teaching depends on tools anyone can install. Added in the 2026-12-02 rules retrofit. Holds at 80+: *Python over compiled kernels* (Legacy Codes and Languages, §3.31); *Open source* (Open or Commercial Codes, §3.35); *Core* (Computation in Physics Curricula, §3.40). Receptive to: Receptive to RSE careers, code review and software citation. Closed to: Closed to computation as an optional extra. Emblem: `sim-educator.svg`.



## §5 Gap analysis

- **Positions without an archetype (computed: no archetype at 56+).** *Unfit* (Climate Models for Policy). It has holders in practice — a minority of physicists and commentators who argue that cloud feedbacks and regional projections are too uncertain for policy — but none of the modelled computational roles holds it, and the best-cited sources on model limits (e.g. Palmer & Stevens 2019) argue for better models, not against using them. A climate-sceptic physicist archetype would fill it; it was left unmodelled rather than built to fit, and the topic is flagged `risk`.
- **Topics with no central (80+) holder (topic `archetype` = null; allowed, owner ruling 2026-12-01).** Subgrid Physics in Cosmology, Physicists Modelling Society and Supercomputer Rankings (3 of 42). In each, the modelled holders take moderate, both-ways views: the Cosmological Simulator defends calibrated simulations at 75 while conceding calibration; no modelled role is a full-time econophysicist; and the Centre Director values HPL as a yardstick while knowing its limits.
- **Experi carry-over.** Experi's unheld *Still a hint* (Muon g-2) now has a holder here (The Data-Driven Hadronic Phenomenologist, 85, §3.9), framed as the lattice-versus-dispersive computational dispute. *Linear*, *Secondary* and *Reinforce concepts* were considered and not carried over (see §1).
- **Thin topics.** Of 87 poles, 54 carry "No reliable statistic found." and 11 carry no single key text — mostly the software, career and institutional poles (RSE careers, citation, portability, allocation, curriculum, funding balance), where advocacy is strong but systematic evidence is thin. No survey of physicists' views on VVUQ, bitwise reproducibility, AI-written code or code peer review was found.
- **Institutional coverage.** Three institutional archetypes (The Supercomputing Centre Director, The Weapons-Lab Simulation Scientist, The Government Science Adviser). A funding-agency programme officer, a commercial-cloud HPC lead and a journal data editor would add further institutional views.
- **Concentration.** The Research Software Engineer is the central holder of 8 topics; software-practice topics are where one role naturally dominates. A physicist-coder archetype holding *Physicists code* and *Papers suffice* strongly would balance it (both are held only at 60 today).
- **Deliberately left out.** Density functional theory of specific materials and molecular dynamics force fields (Matter/Chem), numerical-analysis theorems (Praxi), interpretation of the physics being simulated (Quanta), and detector simulation as a measurement tool (Experi).
- **Method limits.** Open web sources only. Every §3 statistic was checked online on 2026-12-01; the fast-moving ones (TOP500/Green500 November 2026, WP25 and the final g-2 result, quantum-advantage claims, ECMWF AIFS operations, RSE membership) carry *[Revision: …]* tags and were re-verified at build time. Choices made while checking: the TOP500 No. 1 is now LineShine (China, June 2026 onward), not El Capitan; the Quantum Echoes speed-up is quoted as Google's own 13,000× estimate against Frontier, not as an independent benchmark; the Codecheck reproduction of Report 9 is cited from *Nature* news. *Key results* citations I was least sure of were spot-checked (§6).

- **Post-hoc rules retrofit (2026-12-02, owner-approved at 8:51 AM CST).** Cap now met (old maximum 10, new maximum 3; spread 12×3, 3×2, 3×1); 3 institutional archetypes, unchanged. Subgrid Physics, Physicists Modelling Society and Supercomputer Rankings, the three topics without a central holder, now have one (Cosmological Simulator, Government Science Adviser, GPU Performance Engineer). *Unfit* (Climate Models for Policy) is still unheld. Weak spots: the four new voices are drawn from the field's open arguments and add no new statistics or Key results; the AI-for-Science Founder is a commercial voice whose claims would be company claims if quoted; two holdings were raised from 70–75 to 80. Not blind-compromising; no production content consulted.



## §6 Sources

Statistics (all ✓ checked online 2026-12-01; fast-moving ones re-verified at build time; bracketed *[Revision]* tags in §3 give the list edition or release each reflects):
- ✓ TOP500, 68th edition (November 2026) — fetched directly from top500.org on 2026-12-01 (curl): list overview https://www.top500.org/lists/top500/2026/11/ ("On the 68th edition of the TOP500, LineShine remains the new No. 1 system"); full ranked table https://www.top500.org/lists/top500/list/2026/11/ (rank 1 LineShine, Rmax 2,198.40 PFlop/s, 42,220 kW); system page https://www.top500.org/system/180490/; debut on the 67th list https://www.top500.org/lists/top500/2026/06/ ("LineShine debuts as the new No. 1 system, ending El Capitan's run"); news release of 16 Nov 2026 — LineShine 2,198.40 PFlop/s, 42,220 kW, HPCG 22.00 PFlop/s; El Capitan 1,809.00 PFlop/s, 29,685 kW; Frontier 1,353; Aurora 1,012; JUPITER Booster 1,000; Eagle (Azure) 561.2 at No. 7. (§3.11, §3.32–§3.34, §3.38, §3.42)
- ✓ Green500, November 2026 — KAIROS 73.282 GFlops/W (46 kW); El Capitan 60.941; LineShine 52.070. (§3.32)
- ✓ Muon g-2 Theory Initiative WP25 (arXiv:2505.21476; muon-gm2-theory.illinois.edu) — a_μ(SM) = 116 592 033(62)×10⁻¹¹, lattice LO HVP 7132(61)×10⁻¹¹; Fermilab final result (June 2025, 127 ppb) 116 592 070.5(14.8)×10⁻¹¹. (§3.9)
- ✓ CMD-3, *PRL* 132, 231903 (2024); "Tensions in e⁺e⁻ → π⁺π⁻(γ) measurements", *EPJC* (2024) — ~5σ vs KLOE near the ρ peak, 2–3σ vs BaBar. (§3.9)
- ✓ Hu et al., *Nature Physics* 18, 1196 (2022) — ²⁰⁸Pb neutron skin 0.14–0.20 fm. (§3.10)
- ✓ Google Quantum AI, *Nature* (22 Oct 2025) OTOC(2): 65 qubits, 2.1 h/circuit vs ~3.2 years on Frontier (~13,000×); Google blog "Meet Willow" (Dec 2024). (§3.12)
- ✓ Kim et al., *Nature* (2023) 127-qubit utility experiment; Begušić, Gray & Chan, *Sci. Adv.* (2024) accuracy < 0.01; Tindall et al., *PRX Quantum* 5, 010308 (2024). (§3.12)
- ✓ ORNL news and Yeung et al., *JFM* (2025) — 32,768³ grid, ~35 trillion points, R_λ ≈ 2,500 on Frontier; JHTDB snapshot. (§3.13, §3.28)
- ✓ McGreivy & Hakim, *Nat. Mach. Intell.* (2024) — 79% (60/76) weak baselines; 93% positive claims. (§3.15, §3.18)
- ✓ Krishnapriyan et al., NeurIPS (2021) PINN failure modes. (§3.16)
- ✓ Lam et al., *Science* (2023) GraphCast 90.3% of 1,380 targets; Price et al., *Nature* (2024/25) GenCast 97.2% of 1,320; ECMWF news: AIFS Single operational 25 Feb 2025, AIFS ENS 1 July 2025. (§3.17)
- ✓ Hausfather et al., *GRL* (2020) 14 of 17 projections consistent; Hausfather et al., *Nature* 605, 26 (2022) hot models; IPCC AR6 WGI ch. 7 ECS 3 °C (likely 2.5–4, very likely 2–5). (§3.22–§3.23)
- ✓ Destination Earth launch (June 2024, LUMI); Climate Change Adaptation twin at 5–10 km (destine.ecmwf.int; destination-earth.eu). (§3.24)
- ✓ Rodriguez-Fernandez et al., *J. Plasma Phys.* (2020) — SPARC Q ≈ 9 (integrated modelling), Q ≈ 11 (scalings). (§3.25)
- ✓ Springel et al., *Nature* 435 (2005) ~1.0×10¹⁰ particles; Pillepich et al. (2018) TNG calibration targets; Scannapieco et al. (2012) Aquila; Kim et al. (2016) AGORA nine-code disk test. (§3.3, §3.26)
- ✓ Nelson et al. (2019) IllustrisTNG public data release. (§3.28)
- ✓ US-RSE (end-2025, >3,700 members); Society of RSE Trustees' Annual Report 2025 (713 paid members, June 2025); SSI UK Research Software Survey 2014 (417 researchers; 92% / 69%). (§3.29)
- ✓ Collberg & Proebsting, *CACM* 59(3) (2016) — 32.3% / 48.3% of 402 papers. (§3.7)
- ✓ Imperial College Report 9 (16 March 2020) ~510,000 deaths GB unmitigated; *Nature* news (June 2020) on Codecheck reproduction. (§3.8, §3.39)
- ✓ NNSA: Divider test 23 Sept 1992; Stockpile Stewardship and ASC 25-year report (2022). (§3.1, §3.38)
- ✓ US BIS interim final rule, *Federal Register* 13 Oct 2022 (advanced computing, supercomputer end use, Entity List incl. National Supercomputing Centers); CRS R48642. (§3.37)
- ✓ Caballero & Merner, *PRPER* 14, 020129 (2018) — 1,246 faculty, 357 institutions. (§3.40)

*Key results* spot-checked online on 2026-12-01: ✓ Parker (2009, *Synthese* 169, 483); ✓ Lenhard & Winsberg (2010) climate model pluralism; ✓ Lenhard (2006, *Phil. Sci.* 73, 605) nanowire; ✓ NRC (2012) *Assessing the Reliability of Complex Models*; ✓ Baker et al. (2015, *GMD* 8, 2829) pyCECT; ✓ Skands, Carrazza & Rojo (2014, *EPJC* 74, 3024); ✓ Cranmer, Brehmer & Louppe (2020, *PNAS*); ✓ Hermans et al. (2022, *TMLR*); ✓ Kasim et al. (*Mach. Learn.: Sci. Technol.* 3, 015013, publ. Dec 2021); ✓ Raissi, Perdikaris & Karniadakis (2019); ✓ McCabe et al. (arXiv:2310.02994) MPP; ✓ Kapoor & Narayanan (2023, *Patterns*); ✓ Pearce et al. (2022, IEEE S&P); ✓ Begušić, Gray & Chan (2024) — author list confirmed; ✓ Tindall et al. (2024); ✓ FLAG Review 2024 (arXiv:2411.04268); ✓ Smith, Katz, Niemeyer & FORCE11 (2016); ✓ Bauer, Stevens & Hazeleger (2021, *Nat. Clim. Change* 11, 80); ✓ Gallegati, Keen, Lux & Ormerod (2006, *Physica A* 370, 1); ✓ Rhodes & Lancaster (2020, *Health Sociology Review* 29, 177); ✓ Hausfather et al. (2022, *Nature*). **Result:** all 21 checked citations confirmed (titles, venues, authors); none removed or corrected. Kasim et al. dated by publication (27 Dec 2021; vol. 3, 2022).

Other groundings (standard citations named in §3, not individually re-opened): Oberkampf & Roy 2010; Oreskes, Shrader-Frechette & Belitz 1994; Morrison 2009; Guala 2002; Winsberg 2010; Humphreys 2004, 2009; Demmel & Nguyen 2013; Collange et al. 2015; Buckley et al. 2010, 2011; Stodden et al. 2016; Eglen & Nüst 2020; Borsanyi et al. 2021; Aoyama et al. 2020; Colangelo et al. 2022; Davier et al. 2024; Hergert 2020; Bender, Heenen & Reinhard 2003; Feynman 1982; Lloyd 1996; Bloch, Dalibard & Nascimbène 2012; Moin & Mahesh 1998; Pope 2000; Spalart 2000; Batzner et al. 2022; Sutton 2019; Bauer, Thorpe & Brunet 2015; Kochkov et al. 2024; Takamoto et al. 2022; Bommasani et al. 2021; Peng et al. 2023; Rudin 2019; Cranmer et al. 2020 (NeurIPS); Lipton 2018; Palmer & Stevens 2019; Knutti 2010; Parker 2010; Stevens et al. 2019; Deser et al. 2020; Jenko et al. 2000; ITER Physics Basis 1999; Kates-Harbeck et al. 2019; Schaye et al. 2015; Crain & van de Voort 2023; Castellano, Fortunato & Loreto 2009; Pastor-Satorras et al. 2015; Li et al. 2008; Baxter et al. 2012; Cohen et al. 2021; Edwards, Trott & Sunderland 2014; Trott et al. 2022; Bezanson et al. 2017; Harris et al. 2020; Lannelongue, Grealey & Inouye 2021; Strubell, Ganesh & McCallum 2019; Giannozzi et al. 2009; NRC 2002 (CTBT); Saltelli et al. 2020; AAPT 2016; Dongarra, Luszczek & Petitet 2003; Dongarra & Heroux 2013; Russell–Einstein Manifesto 1955.

Post-hoc rules retrofit (2026-12-02): no new sources, statistics or citations were added; the four new archetypes cite no works.
