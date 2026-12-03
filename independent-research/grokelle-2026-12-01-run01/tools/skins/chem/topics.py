# Chemcapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
NS = "No reliable statistic found."
CATS = [
 ("cat-foundations","What Chemistry Is"),
 ("cat-knowing","How Chemists Know"),
 ("cat-making","Making Molecules"),
 ("cat-hazard","Safety, Health and Environment"),
 ("cat-energy","Energy, Climate and Resources"),
 ("cat-society","Chemistry and Society"),
]
# topic: (cat, name, question, why, glyph, communities, poles)
# pole: (key, label, hover, [reasons], stat, move)
T = []
def t(cat,name,q,why,glyph,poles,comm=None): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or []))
R_CHEM={"network":"Reddit","name":"r/chemistry","url":"https://www.reddit.com/r/chemistry/"}
R_LAB={"network":"Reddit","name":"r/labrats","url":"https://www.reddit.com/r/labrats/"}
R_ORG={"network":"Reddit","name":"r/OrganicChemistry","url":"https://www.reddit.com/r/OrganicChemistry/"}

# ---------- What Chemistry Is ----------
t("cat-foundations","Reduction to Physics","Is chemistry, in principle, just applied quantum physics?",
 "The oldest identity question in the field: whether chemical explanation is borrowed from physics or is its own.",
 "atom",[
 ("reducible-in-principle","Reducible (in principle, physics explains it all)","Chemistry follows from the Schrödinger equation; only computing power stands in the way.",
  ["Every chemical property arises from electrons and nuclei obeying quantum mechanics","Dirac (1929) held the laws for 'the whole of chemistry' were already known","Ab initio methods keep recovering chemical facts from first principles"],NS,
  "A chemical concept that resists every quantum derivation even with exact computation."),
 ("autonomous-chemical-concepts","Autonomous (chemistry has its own concepts)","Bonds, functional groups and aromaticity are explanatory in their own right, not shorthand for physics.",
  ["Key concepts (bond, valence, functional group) have no exact quantum definition","Chemists explain and predict with them where physics computes but does not explain","Emergent patterns like the periodic system are discovered at the chemical level"],NS,
  "Exact, cheap derivations that make chemical concepts redundant in everyday explanation."),
])
t("cat-foundations","Reality of the Bond","Is the chemical bond a real thing in molecules, or a useful model chemists impose?",
 "The bond is chemistry's central concept; whether it is real or a tool shapes how chemists read every structure.",
 "bond",[
 ("real-entity","Real (bonds exist in molecules)","Bonds are physical features: measurable lengths, energies and electron density between atoms.",
  ["Bond lengths and energies are measured consistently by diffraction and spectroscopy","Electron-density analysis (e.g. Bader's QTAIM) finds bond paths","Bonds are transferable between molecules, as real parts should be"],NS,
  "Cases where 'the bond' cannot be located without arbitrary choices of method."),
 ("useful-model","Model (a powerful fiction)","A bond is a way of carving a quantum whole into parts; different carvings give different bonds.",
  ["The molecular wavefunction has no unique division into atom-pair links","Different partitioning schemes disagree on bond orders","Hard cases (C2 quadruple bond debate, hypervalence) show the concept bending"],NS,
  "A single partitioning that all methods converge on across hard cases."),
])
t("cat-foundations","Molecular Shape","Do molecules have a definite shape in themselves?",
 "Structure is how chemists think, yet quantum theory only yields shape after approximations; this topic asks who wins.",
 "hexagon",[
 ("intrinsic-shape","Intrinsic (shape is a real property)","Molecules have geometries we measure, model in plastic and design drugs around.",
  ["X-ray and microwave spectroscopy fix geometries to fractions of an ångström","Shape explains reactivity, chirality and drug binding","Isomers with the same formula behave differently because of shape"],NS,
  "A demonstration that measured shapes depend mainly on the measuring context."),
 ("context-dependent-shape","Context-dependent (shape appears under approximation)","Shape emerges from the Born–Oppenheimer separation and environment, not from the full isolated quantum state.",
  ["The exact isolated-molecule eigenstate is spherically symmetric (Woolley 1978)","Shape requires fixing nuclei, an approximation, or decoherence by environment","Fluxional molecules show shape is sometimes ill-defined"],NS,
  "A first-principles account deriving fixed shape without approximation or environment."),
])
t("cat-foundations","Chemical Kinds","Are elements and compounds natural kinds fixed by their microstructure?",
 "Classification is chemistry's backbone; the topic asks whether its categories are discovered essences or useful sorting.",
 "grid",[
 ("microstructural-essence","Essence (kinds are fixed by microstructure)","Water just is H2O; elements are defined by atomic number.",
  ["Atomic number gives a sharp, non-arbitrary criterion for elements","Kripke–Putnam style 'water is H2O' fits chemical practice","Kinds support reliable induction across samples"],NS,
  "Widespread cases where chemists classify against microstructure for good reasons."),
 ("pragmatic-classification","Pragmatic (kinds serve purposes)","Chemical categories are drawn to suit interests; real water is a shifting mix of ions and clusters.",
  ["Pure H2O is rarely what anyone handles; isotopes and ions complicate it","Polymers, alloys and mixtures resist essence-talk","Classification schemes change with use (e.g. metal/non-metal borders)"],NS,
  "A clean essentialist account of mixtures, polymers and isotopic variation."),
])
t("cat-foundations","One Periodic Table","Is there one best form of the periodic table?",
 "The periodic table is chemistry's emblem, and its form is genuinely contested (e.g. which elements belong in group 3).",
 "table",[
 ("one-optimal-table","One table (there is a best form)","Nature fixes one correct arrangement; disputes like group 3 have a right answer.",
  ["Periodicity is objective, so its best representation should be too","IUPAC opened a project (2015) to settle the group-3 membership","A single standard serves teaching and communication"],NS,
  "A demonstration that every candidate form is equally faithful to the data."),
 ("many-valid-tables","Many tables (forms serve purposes)","Spiral, left-step and long forms each reveal different truths; no single one is 'the' table.",
  ["Different forms highlight different relationships (electron configuration vs properties)","Electron-configuration anomalies resist a perfect fit","History shows a great many proposed forms"],"Mazurs (1974) catalogued roughly 700 published forms of the periodic system.",
  "A form that is best on every criterion chemists care about."),
])
t("cat-foundations","Chemistry's Identity","What is chemistry, at heart?",
 "Self-image shapes funding, teaching and status; three distinct pictures compete.",
 "flask",[
 ("central-science","The central science (the hub of the sciences)","Chemistry connects physics to biology, medicine, materials and earth science.",
  ["Biology, medicine and materials are built on chemical understanding","Citation maps place chemistry near the centre of the sciences (Balaban & Klein 2006)","The textbook framing 'Chemistry: The Central Science' (Brown & LeMay) is widely taught"],NS,
  "Evidence that neighbouring fields now bypass chemistry as a link."),
 ("applied-physics","Applied physics (physics of molecules)","Chemistry is the domain where quantum physics is applied to many-electron systems.",
  ["Explanations bottom out in physics","Theoretical chemistry is largely quantum mechanics and statistical mechanics","Computational tools come from physics"],NS,
  "A strong case that chemical explanation is not derivative (see Reduction to Physics)."),
 ("art-of-making","The art of making (it creates its own objects)","Chemistry uniquely creates the substances it studies; it is a creative craft as much as a science.",
  ["Most known substances are synthetic and did not exist before chemists made them","Synthesis involves design, taste and craft","Hoffmann argued chemistry is distinctively about making (The Same and Not the Same, 1995)"],"The CAS Registry lists over 200 million disclosed substances (219 million, 2024).",
  "Evidence that synthesis is becoming automated and choice-free."),
],[R_CHEM])
t("cat-foundations","Natural versus Synthetic","Does it matter whether an identical molecule was made by nature or by a chemist?",
 "The natural/synthetic line drives consumer choices and regulation; chemists and the public often disagree on it.",
 "leaf",[
 ("identity-is-all","Identity is all (same molecule, same thing)","A molecule's properties depend on its structure, not its origin.",
  ["Synthetic and natural vitamin C are the same compound","Toxicity depends on dose and structure, not origin","The 'natural is safe' heuristic misleads (many toxins are natural)"],NS,
  "Data that origin systematically changes risk even after accounting for impurities."),
 ("provenance-matters","Provenance matters (origin carries more)","How a substance was made matters: impurities, stereoisomer mixes, ecology and context differ.",
  ["Synthetic routes leave different trace impurities and isomer ratios","Production methods carry different environmental costs","Isotope ratios and context legitimately distinguish products"],NS,
  "Analyses showing product differences vanish once purity is controlled."),
])
# ---------- How Chemists Know ----------
t("cat-knowing","Engine of Discovery","What mainly drives chemical discovery?",
 "Where discovery comes from decides how labs are funded and run.",
 "spark",[
 ("theory-led","Theory (prediction leads)","Theory and computation increasingly tell chemists where to look.",
  ["Computation screens candidates before synthesis","Predicted molecules and materials keep being made","Theory gives understanding that guides design"],NS,
  "A record showing most key discoveries had no theoretical guidance."),
 ("experiment-led","Experiment (the bench leads)","New chemistry comes from systematic experiment; theory explains afterwards.",
  ["Many reactions were found experimentally and explained later","Real systems are too complex for current theory","Instruments open new phenomena"],NS,
  "A run of major discoveries made first in silico."),
 ("serendipity-led","Serendipity (prepared accidents)","Many landmark finds were accidents noticed by prepared minds.",
  ["Teflon, mauve and cisplatin's activity were unplanned","Exploration beyond plans finds what plans miss","Over-planned research narrows discovery"],NS,
  "Evidence that serendipitous finds are a small share of high-impact chemistry."),
])
t("cat-knowing","Computation's Reach","Should computation now come before the bench?",
 "Computational chemistry has grown from niche to everyday tool; the question is its rightful priority.",
 "chip",[
 ("computation-first","Computation first (simulate, then make)","Predict properties in silico and make only the most promising candidates.",
  ["Density functional theory is among the most used methods in science","Structure prediction now covers whole proteomes","Computation is cheaper and safer than failed syntheses"],"Two DFT papers (Lee–Yang–Parr 1988; Becke 1993) rank in the ten most-cited papers ever (Van Noorden, Nature 2014); the AlphaFold database holds over 200 million predicted protein structures (2022).",
  "Systematic cases where computational ranking misled more than intuition."),
 ("bench-first","Bench first (experiment decides)","Computation is a helper; real chemistry happens in flasks.",
  ["Methods have known errors for kinetics, solvation and transition metals","Reality includes impurities and conditions models omit","Experiment is the final judge"],NS,
  "Blind tests where computation reliably beats experienced chemists."),
])
t("cat-knowing","AI and Self-Driving Labs","Will AI and robotic labs transform how chemistry is done?",
 "Automation and machine learning are among the fastest-growing chemistry methods; claims and critiques are both loud.",
 "robot",[
 ("transformative","Transformative (a new era)","Closed-loop robots and models will do in days what took years.",
  ["Robots run experiments around the clock","Models learn from data no human can hold in mind","Early demonstrations made real progress"],"A mobile robot chemist ran 688 experiments in 8 days (Burger et al., Nature 2020); the A-Lab synthesised 36 of 57 target compounds in 17 days (Szymanski et al., Nature 2023, as corrected; originally reported as 41 of 58).",
  "Repeated failures of autonomous results under independent checking."),
 ("overhyped","Overhyped (useful but oversold)","AI helps, but data quality, chemical judgment and verification limit it.",
  ["Chemical data are sparse, biased and poorly reported","Claims of novelty have not always survived scrutiny","Robots handle narrow, well-posed tasks only"],"Independent re-analysis argued that the A-Lab's reported compounds were not genuine new discoveries because of characterisation problems (Leeman et al., PRX Energy 2024); the Nature paper was later corrected (to 36 of 57 targets) and its novelty claim narrowed to 'new to the prediction platform' (C&EN report on the correction).",
  "Independently verified autonomous discoveries across diverse chemistry."),
],[R_LAB])
t("cat-knowing","Reproducibility","Does chemistry have a reproducibility crisis?",
 "Trust in the literature underlies every experiment; the scale of the problem is disputed.",
 "repeat",[
 ("real-crisis","Real crisis (a serious problem)","Too many published procedures cannot be repeated; incentives reward speed over reliability.",
  ["Chemists report widespread failure to reproduce others' results","Yields and selectivities are often overstated","Key details (purity, trace metals, stirring) go unreported"],"In Nature's 2016 survey, 87% of 106 chemists had failed to reproduce someone else's experiment and about 64% their own (Baker 2016).",
  "Systematic replication studies showing most procedures work as written."),
 ("manageable-noise","Manageable (normal friction)","Chemistry is largely self-correcting; failed repeats usually trace to fixable details.",
  ["Useful reactions get used and corrected quickly","Failed repeats often reflect skill or conditions, not false claims","Checked journals show low failure rates"],"Chemists in the same survey estimated a median 70% of published work in their field is reproducible (Baker 2016 raw data); Organic Syntheses rejected about 7.5% of submissions for irreproducibility 2010–2016 (Bergman & Danheiser 2016).",
  "Evidence that irreproducible results persist and mislead for years."),
],[R_LAB])
t("cat-knowing","Open Data Mandates","Should raw data and full procedures be mandatory for publication?",
 "The concrete policy answer to reproducibility worries; costs and benefits fall on different people.",
 "folder",[
 ("mandatory-open-data","Mandatory (no data, no paper)","Spectra, raw files and complete procedures should be required and machine-readable.",
  ["Reuse and checking need raw data","Machine learning needs open, structured data","Funders paid for the data"],NS,
  "Evidence that mandates cost much and yield little reuse."),
 ("editorial-discretion","Discretion (journals and fields decide)","Requirements should fit each subfield; blanket rules burden small labs and industry.",
  ["Data formats vary across subfields","Industrial and patent constraints are real","Burden falls hardest on small groups"],NS,
  "Evidence that voluntary sharing leaves critical data missing."),
])
t("cat-knowing","Mechanism or Prediction","Do chemists need to know the mechanism, or is reliable prediction enough?",
 "Machine learning makes prediction without explanation possible, reopening what understanding means.",
 "arrow",[
 ("mechanism-needed","Mechanism (explanation is the goal)","Knowing how a reaction proceeds is understanding; it lets chemists generalise and fix failures.",
  ["Mechanism generalises beyond training data","It guides rational optimisation","It is what chemists teach and reason with"],NS,
  "Cases where black-box prediction outperforms mechanism-led design consistently."),
 ("prediction-suffices","Prediction (results are what count)","If a model predicts reliably, it delivers; mechanism is nice but optional.",
  ["Many useful processes ran for decades before mechanisms were known","Mechanisms are often revised; predictions can be tested directly","Complex systems may have no simple mechanism"],NS,
  "Black-box models failing badly outside their training range."),
])
t("cat-knowing","Bonding Pictures","Which picture of bonding should chemists reason with?",
 "Valence-bond and molecular-orbital pictures give different stories of the same molecules; both are taught.",
 "orbital",[
 ("molecular-orbital","Molecular orbitals (delocalised picture)","Orbitals spread over the molecule explain spectra, aromaticity and magnetism best.",
  ["MO theory explains O2's paramagnetism","It underlies most computational chemistry","Frontier-orbital ideas predict reactivity"],NS,
  "Problems where MO reasoning systematically misleads."),
 ("valence-bond","Valence bonds (localised picture)","Electron pairs and resonance match chemists' structural intuition.",
  ["Lewis structures and curly arrows are VB thinking","Modern VB methods are quantitative (Shaik & Hiberty 2008)","It maps directly onto reaction mechanisms"],NS,
  "Cases where VB cannot account for observed properties."),
 ("pluralist-toolbox","Toolbox (use both)","Both are approximations to the same quantum facts; choose by problem.",
  ["They are mathematically convergent at high level","Each is clearer for some problems","Pluralism is how chemists actually work"],NS,
  "A unified picture that is simpler than both for all tasks."),
])
# ---------- Making Molecules ----------
t("cat-making","Total Synthesis Today","Is the total synthesis of complex natural products still worth major effort?",
 "Total synthesis was chemistry's prestige field; its value is now argued.",
 "hexagon",[
 ("still-essential","Essential (proving ground and engine)","Making complex molecules from scratch trains chemists, invents methods and supplies scarce compounds.",
  ["Hard targets force new reactions and strategies","It trains problem-solvers industry hires","It confirms structures and supplies analogues"],NS,
  "Evidence that methods and training come more efficiently from other work."),
 ("diminishing-returns","Diminishing returns (time to move on)","Long campaigns for single molecules yield little; effort should shift to function and methods.",
  ["Many syntheses take years for milligrams","Biosynthesis and engineering can supply compounds","Funding could go to pressing problems"],NS,
  "A run of medicines or methods traceable to recent syntheses."),
],[R_ORG])
t("cat-making","Why Make a Molecule","Should chemists make molecules for their structure or for what they do?",
 "Chemistry chooses its targets; motives range from challenge and beauty to function.",
 "target",[
 ("structure-and-challenge","Structure (challenge and curiosity)","Novel structures are worth making because they test and extend what chemistry can do.",
  ["Strained or exotic molecules test theory","Curiosity-driven work yields unexpected uses","Challenge drives method invention"],NS,
  "Evidence that structure-first work rarely produces lasting value."),
 ("function-first","Function (make what does something)","Targets should be chosen for a property: a drug, catalyst or material.",
  ["Society funds chemistry for its uses","Function gives clear success criteria","Pressing needs (medicine, energy) call for it"],NS,
  "Cases where function-first programmes missed what curiosity found."),
])
t("cat-making","Modular versus Bespoke Synthesis","Should synthesis favour simple modular reactions or bespoke strategies for each target?",
 "Click chemistry and automated assembly challenge the ideal of individually designed routes.",
 "puzzle",[
 ("modular-click","Modular (reliable building blocks)","A few reliable, high-yielding reactions joining modules make chemistry faster and automatable.",
  ["Click reactions are robust and selective","Modularity enables automation and libraries","Recognised by the 2022 Nobel Prize (Sharpless, Meldal, Bertozzi)"],NS,
  "Important target classes that modular methods cannot reach."),
 ("bespoke-strategy","Bespoke (each target its own route)","The best routes come from strategy tailored to each molecule's structure.",
  ["Complex 3D molecules need tailored disconnections","Strategy yields shorter, more elegant routes","Retrosynthetic analysis (Corey) is a creative discipline"],NS,
  "Modular approaches matching bespoke routes on complex targets."),
],[R_ORG])
t("cat-making","Future Toolkit","Which tools will make most molecules in the coming decades?",
 "Three catalytic paradigms compete for the future of synthesis.",
 "gear",[
 ("enzymes","Enzymes (biology's catalysts)","Engineered enzymes will do selective chemistry in water at mild conditions.",
  ["Directed evolution tailors enzymes (2018 Nobel, Arnold)","High selectivity and mild conditions","Renewable, biodegradable catalysts"],NS,
  "Persistent limits on enzyme scope and stability."),
 ("metal-catalysis","Metal catalysis (proven workhorse)","Transition-metal catalysts, like palladium cross-coupling, remain the backbone.",
  ["Cross-coupling transformed drug synthesis (2010 Nobel)","Broad scope and predictable behaviour","Huge industrial base"],NS,
  "Alternatives matching metal catalysis in scope at lower cost."),
 ("electrons-and-photons","Electrons and light (electro- and photochemistry)","Electricity and light will replace chemical reagents as the energy source.",
  ["Renewable electricity is getting cheaper","Photoredox opens new reaction types","Fewer stoichiometric reagents and wastes"],NS,
  "Scale-up difficulties that persist despite investment."),
])
t("cat-making","Catalyst Metals","Should chemistry keep relying on precious metals or move to abundant ones?",
 "Palladium, platinum and iridium are scarce and costly; iron, nickel and copper are not but behave differently.",
 "coin",[
 ("precious-metals","Precious metals (use what works)","Precious-metal catalysts are reliable, efficient at low loading and recyclable.",
  ["Low loadings make cost manageable","Well-understood behaviour","Metals can be recovered"],NS,
  "Supply shocks or prices that make precious metals impractical."),
 ("earth-abundant-metals","Abundant metals (iron, nickel, copper)","Sustainable chemistry should run on common metals.",
  ["Scarcity and mining impact","Price volatility","Base metals can offer new reactivity"],NS,
  "Evidence that abundant-metal processes are worse overall in life-cycle terms."),
])
t("cat-making","Molecular Beauty","Does beauty or elegance matter in chemistry?",
 "Chemists talk of 'elegant' syntheses and 'beautiful' molecules; whether that is more than taste is disputed.",
 "star",[
 ("elegance-matters","Elegance matters (beauty guides)","Elegant structures and routes are often better, and beauty motivates good work.",
  ["Short, elegant routes often waste less","Symmetry and simplicity track deeper truth","Aesthetic drive sustains research"],NS,
  "Evidence that aesthetic preferences lead chemists astray."),
 ("utility-only","Utility only (results count)","What matters is whether it works, costs less and is safe.",
  ["Industry judges by cost and yield","Beauty is subjective","Aesthetic bias can favour flashy over useful"],NS,
  "Evidence that elegance predicts practical success."),
])
t("cat-making","Superheavy Elements","Is the creation of new superheavy elements worth the effort?",
 "Element-making is chemistry's frontier of the periodic table; it is costly and yields atoms one at a time.",
 "nucleus",[
 ("worth-pursuing","Pursue (test the limits of matter)","New elements test nuclear and relativistic theory and complete the table.",
  ["Relativistic effects change chemistry at the bottom of the table","The 'island of stability' remains unexplored","Fundamental knowledge is its own justification"],"118 elements are now confirmed and named (IUPAC, 2016).",
  "Evidence that no new element can be made or studied chemically."),
 ("low-priority","Low priority (little practical return)","Atoms that last milliseconds teach little chemistry for the cost.",
  ["Half-lives are often milliseconds or less","Huge accelerator cost","Little chemistry can be done on single atoms"],NS,
  "A long-lived superheavy isotope with measurable chemistry."),
])
# ---------- Safety, Health and Environment ----------
t("cat-hazard","Burden of Proof","Who should prove what before a chemical is sold?",
 "The core design choice of chemical regulation: the EU's REACH and the US TSCA put the burden differently.",
 "scale",[
 ("producer-proves-safety","Producer proves safety (no data, no market)","Makers should show a chemical is safe before selling it.",
  ["Makers profit and hold the data","Harm may appear only after decades","REACH's 'no data, no market' (Art. 5) shows it can work"],"The US TSCA Inventory lists 86,770 chemicals, 42,377 active in commerce (EPA, May 2024), many with limited hazard data.",
  "Evidence that pre-market proof blocks safe innovation with little health gain."),
 ("regulator-proves-harm","Regulator proves harm (act on evidence)","Chemicals should be allowed unless evidence of harm is shown.",
  ["Proving safety is impossible in principle","Testing every substance is costly","Innovation needs a predictable path"],NS,
  "Cases where harm was clear long before regulators could act."),
])
t("cat-hazard","Hazard or Risk","Should chemicals be regulated by what they could do, or by expected exposure?",
 "Hazard-based rules ban by intrinsic properties; risk-based rules weigh dose and exposure.",
 "warning",[
 ("hazard-based","Hazard (intrinsic properties)","Substances with dangerous properties should be restricted regardless of current exposure estimates.",
  ["Exposure is hard to predict and changes","Simple rules are enforceable","The CFC phase-out under the Montreal Protocol worked"],"Under the Montreal Protocol, the ozone layer is projected to recover to 1980 levels around 2066 over Antarctica (WMO/UNEP 2022 assessment).",
  "Cases where hazard bans caused worse substitutes."),
 ("risk-based","Risk (dose makes the poison)","Regulation should weigh hazard by real exposure; most hazards are harmless at real doses.",
  ["Paracelsus: the dose makes the poison","Hazard bans can remove useful, safe-in-use products","Resources should target real risks"],NS,
  "Exposure estimates repeatedly proving far too low."),
])
t("cat-hazard","PFAS Response","How should society deal with PFAS 'forever chemicals'?",
 "PFAS are the defining chemical-policy case of the 2020s.",
 "drop",[
 ("class-wide-ban","Class-wide restriction (ban the family)","Restrict PFAS as a class because they persist and substitutes keep proving similar.",
  ["Extreme persistence means harm accumulates","Substance-by-substance assessment is too slow","Regrettable substitution within the class"],"An OECD database (2018) identified 4,730 PFAS-related CAS numbers; the 2023 EU restriction proposal covers about 10,000 PFAS; the US EPA set 4 parts per trillion limits for PFOA and PFOS in drinking water (2024).",
  "Evidence that many PFAS are low-risk and irreplaceable."),
 ("substance-by-substance","Substance by substance (assess each)","PFAS differ hugely; regulate the harmful ones on evidence.",
  ["Fluoropolymers behave differently from small PFAS","Blanket bans hit medical and energy uses","Evidence-based rules are more defensible"],NS,
  "Evidence that individual assessments fail to keep pace."),
 ("essential-use-only","Essential use only (allow where needed)","Phase PFAS out except where they are essential and lack alternatives.",
  ["Balances persistence with real needs","Montreal Protocol used essential-use exemptions","Pushes innovation in substitutes"],NS,
  "Essential-use exemptions proving unmanageable."),
])
t("cat-hazard","Plastics Path","What is the main way out of the plastics problem?",
 "Plastics are the most visible chemical product and pollutant; strategies differ sharply.",
 "loop",[
 ("cap-production","Cap production (make less)","Reduce virgin plastic production; recycling cannot keep up.",
  ["Recycling rates are low","Pollution scales with production","Reuse avoids the problem"],"Of about 8,300 million tonnes of virgin plastic made to 2015, about 9% was recycled, 12% incinerated and 79% accumulated in landfills or the environment (Geyer, Jambeck & Law 2017).",
  "Recycling systems achieving high real-world rates at scale."),
 ("better-recycling","Better recycling (close the loop)","Improve mechanical and chemical recycling so plastics stay in use.",
  ["Plastics have major benefits (weight, hygiene)","Chemical recycling can handle mixed waste","A circular economy keeps the value"],NS,
  "Life-cycle analyses showing chemical recycling worse than alternatives."),
 ("bio-based-substitution","Substitute (bio-based and degradable)","Replace fossil plastics with bio-based or degradable materials.",
  ["Renewable feedstocks","Degradability reduces long-term pollution","New polymer chemistry is advancing"],NS,
  "Evidence that 'degradable' plastics persist in real environments."),
])
t("cat-hazard","Green Chemistry Metrics","Should green chemistry metrics be mandatory?",
 "Green chemistry (Anastas & Warner's twelve principles) is widely endorsed; whether to enforce it is not.",
 "leaf",[
 ("mandatory-metrics","Mandatory (measure and report waste)","Require reporting of waste and process-mass metrics.",
  ["What is measured is managed","Pharmaceutical processes are very wasteful","Voluntary uptake is uneven"],"Sheldon's E-factor for pharmaceuticals runs from about 25 to over 100 kg waste per kg product (Sheldon 2007, Green Chem.).",
  "Evidence mandatory metrics cause box-ticking without improvement."),
 ("voluntary-metrics","Voluntary (encourage, don't force)","Metrics are best as tools industry adopts by choice.",
  ["Metrics are crude and can mislead","Industry already cuts waste to cut cost","Mandates add burden"],NS,
  "Evidence that voluntary adoption stalls."),
])
t("cat-hazard","Animal Testing","Is animal testing still necessary for chemical safety?",
 "Toxicology is moving toward cell, computer and other new approach methods; how far is disputed.",
 "mouse",[
 ("still-necessary","Still necessary (whole organisms matter)","Only whole animals capture systemic and long-term toxicity reliably today.",
  ["Metabolism and organ interaction are complex","Regulatory acceptance needs validated methods","Public safety demands caution"],NS,
  "Validated non-animal methods predicting systemic toxicity reliably."),
 ("replace-with-nams","Replace (new approach methods)","Cell-based, computational and organ-on-chip methods should replace animal tests.",
  ["Animal results translate poorly to humans","Ethics of animal suffering","The EU banned animal testing for cosmetics (full marketing ban 2013)"],NS,
  "Cases where replacing animal tests missed real harm."),
])
t("cat-hazard","Lab Safety Culture","Is lab safety best secured by institutional rules or by experienced judgment?",
 "Laboratory accidents, such as the fatal 2008 UCLA fire, keep raising this question.",
 "shield",[
 ("institutional-rules","Rules (systems and oversight)","Formal rules, training and inspections should govern lab safety.",
  ["People err; systems catch errors","Accidents often involve inexperienced workers","Clear accountability"],NS,
  "Evidence rule-heavy regimes have no better safety records."),
 ("expert-judgment","Judgment (expertise and mentoring)","Safety comes from skilled chemists teaching careful practice; rules alone breed box-ticking.",
  ["Rules cannot anticipate novel chemistry","Mentoring builds real awareness","Paperwork can displace attention"],NS,
  "Accident reports showing expertise was present but failed."),
],[R_LAB])
t("cat-hazard","Public Chemical Worry","Is public worry about 'chemicals' mostly misplaced?",
 "'Chemical-free' marketing and chemophobia shape policy and trust.",
 "eye",[
 ("misplaced-fear","Misplaced (correct the fear)","Much public fear is chemophobia; everything is chemicals and dose matters.",
  ["'Natural' is not safer by default","Fear drives poor choices and marketing","Better education fixes it"],"In a 2015 UK survey, 60% agreed 'everything is made of chemicals' and 75% disagreed that all chemicals are dangerous (Royal Society of Chemistry, Public attitudes to chemistry).",
  "Past chemical scandals the public suspected before experts."),
 ("legitimate-signal","Legitimate (worry is a signal)","Public concern often reflects real past harms and should be heeded.",
  ["Lead, DDT, PCBs and thalidomide were real harms","Experts have been wrong before","Trust is earned"],NS,
  "Evidence that concern mostly tracks media salience, not risk."),
])
# ---------- Energy, Climate and Resources ----------
t("cat-energy","Decarbonising Chemicals","What is the main path to a low-carbon chemical industry?",
 "Chemicals are a large, hard-to-abate source of emissions.",
 "plug",[
 ("electrify-and-green-hydrogen","Electrify (clean power and hydrogen)","Use renewable electricity and green hydrogen for heat and feedstocks.",
  ["Renewables are cheapest new power","Electrified crackers are being piloted","Green hydrogen can replace grey"],"Direct CO2 emissions from primary chemical production were about 920 Mt in 2022 (IEA).",
  "Persisting cost gaps that make electrification uncompetitive."),
 ("capture-carbon","Capture (keep plants, capture CO2)","Add carbon capture to existing plants.",
  ["Existing assets can continue","Some process CO2 is pure and cheap to capture","Faster than rebuilding"],NS,
  "Capture projects repeatedly underperforming targets."),
 ("switch-feedstocks","Switch feedstocks (biomass, waste, CO2)","Make chemicals from renewable carbon rather than fossil carbon.",
  ["Chemicals need carbon atoms, not just energy","Biomass and waste are renewable carbon sources","Avoids fossil extraction"],NS,
  "Land-use and supply limits on renewable carbon."),
])
t("cat-energy","Hydrogen's Role","Should hydrogen become a central energy carrier?",
 "Hydrogen is both a chemical feedstock and a proposed fuel; its scale is contested.",
 "h2",[
 ("central-carrier","Central (a hydrogen economy)","Hydrogen should power industry, transport and storage widely.",
  ["Burns clean at point of use","Stores renewable energy","Decarbonises steel and chemicals"],NS,
  "Cost data showing hydrogen loses to direct electrification broadly."),
 ("niche-feedstock","Niche (feedstock first)","Hydrogen's main role is decarbonising existing uses like ammonia and refining.",
  ["Conversion losses are large","Electrification is more efficient where possible","Current hydrogen is almost all fossil-based"],"Global hydrogen production was 97 Mt in 2023, with low-emissions hydrogen under 1 Mt (IEA Global Hydrogen Review 2024).",
  "Rapid cost falls making green hydrogen cheap."),
])
t("cat-energy","Making Things from CO2","Is turning CO2 into products a meaningful climate lever?",
 "Carbon utilisation is a chemistry-led climate idea; its scale is the dispute.",
 "co2",[
 ("meaningful-lever","Meaningful (CO2 as feedstock)","CO2 can become fuels, polymers and materials at scale.",
  ["Catalysis for CO2 conversion is advancing","Some products store carbon long-term","Builds a circular carbon economy"],NS,
  "Life-cycle analyses showing little net benefit."),
 ("marginal-distraction","Marginal (small and possibly greenwash)","CO2 use is tiny compared with emissions and often re-releases the carbon.",
  ["Converting CO2 needs lots of energy","Fuels re-emit the CO2","It can delay real cuts"],"About 230 Mt of CO2 is used per year, mostly for urea and enhanced oil recovery (IEA, Putting CO2 to Use, 2019).",
  "Large-scale processes storing CO2 durably at low cost."),
])
t("cat-energy","Nitrogen Future","Should we scale clean ammonia, or use less nitrogen fertiliser?",
 "The Haber–Bosch process feeds billions but drives emissions and nitrogen pollution.",
 "wheat",[
 ("green-ammonia-at-scale","Clean ammonia (keep feeding the world)","Make ammonia with green hydrogen and keep fertiliser abundant.",
  ["Food security depends on it","Clean ammonia removes most emissions","Ammonia also stores energy"],"About 48% of the world population is fed through Haber–Bosch nitrogen (Erisman et al., Nature Geoscience 2008).",
  "Evidence that nitrogen pollution damage outweighs production fixes."),
 ("use-less-nitrogen","Use less (efficiency first)","Cut nitrogen waste through efficient farming.",
  ["Much applied nitrogen is lost","Nitrogen pollution harms water and air","Efficiency is cheaper than new plants"],"Global cropland nitrogen use efficiency fell from about 68% in the early 1960s to about 47% by 2009 (Lassaletta et al., Environ. Res. Lett. 2014).",
  "Evidence that yields drop sharply with less nitrogen."),
])
t("cat-energy","Battery Materials","Should battery supply come mainly from more mining or from recycling and new chemistries?",
 "Lithium, cobalt and nickel underpin electrification; supply strategy is a chemistry and ethics question.",
 "battery",[
 ("mine-more","Mine more (build supply)","Expand mining and refining to meet demand.",
  ["Demand is rising quickly","Recycled supply lags years behind","Diversified supply improves security"],NS,
  "Rapid recycling and substitution meeting demand."),
 ("recycle-and-substitute","Recycle and substitute (new chemistries)","Recycle cells and shift to abundant chemistries like sodium-ion or iron phosphate.",
  ["Mining has social and environmental costs","Abundant elements avoid bottlenecks","Recycling recovers value"],NS,
  "Cost or performance gaps keeping alternatives niche."),
])
t("cat-energy","Stratospheric Aerosols","Should chemists research spraying aerosols into the stratosphere to cool the climate?",
 "Solar geoengineering is a chemistry-and-atmosphere proposal with deep governance concerns.",
 "sun",[
 ("research-it","Research it (know the options)","Careful research is needed in case it is needed.",
  ["Volcanic eruptions show cooling works","Climate risks may force hard choices","Ignorance is not safety"],"The 1991 Pinatubo eruption cooled global mean temperature by about 0.5 °C, peaking in 1992, close to the prediction of Hansen et al. (1992).",
  "Evidence research itself makes deployment likelier and harmful."),
 ("leave-it-alone","Leave it alone (too risky)","Deliberately altering the stratosphere is dangerous and undermines emission cuts.",
  ["Ozone chemistry and rainfall effects are uncertain","Termination shock risk","Moral hazard and governance gaps"],NS,
  "Robust governance and low-risk results from small studies."),
])
# ---------- Chemistry and Society ----------
t("cat-society","Dual-Use Knowledge","Should dangerous chemical knowledge be published openly?",
 "Chemistry produces knowledge usable for medicine and for weapons; AI raises the stakes.",
 "lock",[
 ("publish-openly","Publish (openness protects)","Open science serves defence, safety and progress; secrecy fails anyway.",
  ["Defensive research needs knowledge","Secrecy slows beneficial work","Information leaks regardless"],NS,
  "A documented attack enabled by openly published methods."),
 ("restrict-details","Restrict (some details withheld)","Certain synthesis details and tools should be restricted.",
  ["Lowering barriers to harm is real","AI can generate toxic designs quickly","Responsible disclosure norms exist elsewhere"],"A generative model, re-aimed at toxicity, proposed 40,000 candidate toxic molecules in under six hours (Urbina et al., Nature Machine Intelligence 2022).",
  "Evidence that restrictions do not reduce misuse."),
])
t("cat-society","Chemist's Responsibility","Are chemists answerable for how their discoveries are used?",
 "From Fritz Haber's gas warfare to modern pollutants, chemistry's history forces this question.",
 "hand",[
 ("answerable-for-uses","Answerable (foresee and refuse)","Chemists share responsibility for foreseeable uses of their work.",
  ["Haber's chemical weapons work is a standing lesson","Chemists best foresee risks","Professional codes (e.g. The Hague Ethical Guidelines, 2015) expect it"],"The OPCW verified destruction of 100% of declared chemical weapons stockpiles (about 72,304 tonnes) in July 2023.",
  "Evidence that individual responsibility changes nothing."),
 ("neutral-toolmaker","Neutral (knowledge is neutral)","Discovery is neutral; responsibility lies with those who apply it.",
  ["Uses cannot be predicted","Same chemistry heals and harms","Policy is a social, not individual, task"],NS,
  "Cases where a chemist clearly could have prevented harm."),
])
t("cat-society","Industry Money","Is industry funding of academic chemistry healthy?",
 "Chemistry has unusually close ties to industry; independence and relevance pull opposite ways.",
 "coin",[
 ("healthy-partnership","Partnership (good for both)","Industry links bring relevance, jobs and real problems.",
  ["Chemistry's uses are industrial","Funding gaps are filled","Graduates get jobs"],NS,
  "Evidence industry funding biases results."),
 ("independence-risk","Risk to independence (keep distance)","Industry money can steer research and silence uncomfortable findings.",
  ["History of industry-funded doubt (lead, tobacco)","Agenda-setting by funders","Secrecy clauses"],NS,
  "Evidence industry-funded chemistry is as reliable and open as public."),
])
t("cat-society","Publishing Model","Who should own chemistry's journals, and should they be free to read?",
 "Learned societies fund themselves from journals; open access threatens that model. Two axes: access and ownership.",
 "book",[
 ("open-society","Open, society-run","Free to read, run by learned societies.",
  ["Knowledge should be free","Societies reinvest in the field"],NS,"Evidence open access starves societies of income."),
 ("open-commercial","Open, commercial","Free to read, run by commercial publishers.",
  ["Commercial scale makes open access work","Competition drives service"],NS,"Evidence article charges exclude poorer authors."),
 ("subscription-society","Subscription, society-run","Paid subscriptions supporting societies.",
  ["Income funds conferences, prizes and outreach","Quality control is proven"],NS,"Evidence subscriptions block access widely."),
 ("subscription-commercial","Subscription, commercial","Paid access via commercial publishers.",
  ["Investment in platforms","Stable business model"],NS,"Evidence of excess profits at public expense."),
])
t("cat-society","Patents in Chemistry","Do strong patents serve chemistry and medicine well?",
 "Chemistry is heavily patented, above all in pharmaceuticals.",
 "seal",[
 ("strong-patents","Strong patents (reward the risk)","Strong patents fund costly, risky development.",
  ["Drug development is long and failure-prone","Patents disclose inventions publicly","Investment needs protection"],"About 90% of drug candidates entering clinical trials fail (Sun et al., Acta Pharm. Sin. B 2022).",
  "Evidence patents mostly reward minor tweaks."),
 ("limited-patents","Limited patents (access and openness)","Patent scope and length should be reined in.",
  ["Evergreening extends monopolies","High prices limit access","Open collaboration can work"],NS,
  "Evidence weaker patents reduce new medicines."),
])
t("cat-society","Teaching Chemistry","Should chemistry be taught principles-first or through real-world contexts?",
 "Education shapes who becomes a chemist and what the public knows.",
 "school",[
 ("principles-first","Principles first (foundations then use)","Teach atomic structure, bonding and thermodynamics rigorously first.",
  ["Foundations enable everything later","Context can dilute rigour","Coherent logical order"],NS,
  "Evidence principles-first loses most students."),
 ("context-first","Context first (start from life)","Start from real problems and everyday chemistry.",
  ["Engagement improves learning","Most students will not become chemists","Relevance builds public literacy"],"In a 2015 UK survey, only 31% agreed the chemistry they learnt at school had been useful in everyday life (Royal Society of Chemistry).",
  "Evidence context-first weakens later achievement."),
])
t("cat-society","Chemists in Policy","Should chemists publicly advocate on policy?",
 "Chemists are trusted but often quiet; advocacy could spend or build that trust.",
 "speaker",[
 ("advocate","Advocate (speak up)","Chemists should actively press for evidence-based policy.",
  ["Expertise is needed in public debate","Silence cedes ground to misinformation","The public trusts chemists"],"In a 2015 UK survey, 84% agreed chemists make a valuable contribution to society and 93% saw chemists as honest (Royal Society of Chemistry).",
  "Evidence that advocacy erodes trust."),
 ("stay-neutral","Neutral (inform, don't advocate)","Chemists should provide evidence and let others decide.",
  ["Advocacy risks perceived bias","Values are not scientific expertise","Honest brokers keep trust"],NS,
  "Evidence that neutrality lets bad policy pass."),
])
