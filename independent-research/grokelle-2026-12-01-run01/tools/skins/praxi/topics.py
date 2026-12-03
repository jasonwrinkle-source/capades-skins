# Praxicapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving stats carry [Revision: ...].
NS = "No reliable statistic found."
KNONE = "No single key text identified; the position is held in practice (see §5)."
CATS = [
 ("cat-stats","Statistics and Evidence"),
 ("cat-models","Modelling Practice"),
 ("cat-numerics","Numerics and Optimisation"),
 ("cat-ai","Mathematics and AI"),
 ("cat-public","Mathematics in Public Life"),
 ("cat-prof","Profession, Industry and Education"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_STAT,R_ASK,R_MATH,R_DS,R_ML,R_EPI,R_ECON,R_OR,R_CRYPTO,R_QUANT,R_VOTE,R_NUM=(R("statistics"),R("AskStatistics"),R("math"),R("datascience"),
 R("MachineLearning"),R("epidemiology"),R("econometrics"),R("OperationsResearch"),R("cryptography"),R("quant"),R("EndFPTP"),R("numerical"))
IMO=("At IMO 2025 Google DeepMind's Gemini Deep Think scored 35/42 (gold), officially graded by IMO coordinators; OpenAI reported 35/42 graded by former medallists. "
     "At IMO 2026 (Shanghai, gold cut-off 29) Xiaohongshu's dots-note-3.0 and Huawei's Celia each announced 42/42 under organiser grading; seven of 666 human contestants also scored 42. "
     "[Revision: DeepMind blog 21 Jul 2025; company announcements July 2026 — no IMO statement on the 2026 AI results was found.]")
MXP=("On the November 2026 HPL-MxP list El Capitan reaches 16.680 Eflop/s in mixed precision against 1.809 Eflop/s in double-precision HPL (9.2×); "
     "the TOP500 No. 1, LineShine, reaches 7.922 Eflop/s mixed against 2.198 Eflop/s HPL. [Revision: hpl-mxp.org results, November 2026.]")
CPS=("The US Current Population Survey household response rate was 64.7% in October 2026, after a series low of 63.9% in March 2026 and 64.0% in November 2025. "
     "[Revision: BLS series LNU09300000, October 2026.]")
RCV=("By September 2026, 19 US states had banned ranked-choice voting (Indiana and Ohio in 2026; six states in 2025), while Virginia (SB 176, 2026) became the first state since 2023 to authorise it. "
     "[Revision: Ballotpedia News, 1 Sep 2026.]")
NGFS=("The NGFS had 147 members and 23 observers at the end of 2025; five US federal agencies, starting with the Federal Reserve Board on 17 January 2025, left during 2025. "
      "[Revision: NGFS Annual Report 2025, published September 2026.]")
PQC=("NIST approved FIPS 203 (ML-KEM), 204 (ML-DSA) and 205 (SLH-DSA) on 13 August 2024 and selected HQC as a backup KEM on 11 March 2025 (final standard expected 2027); "
     "NIST IR 8547 (draft) deprecates 112-bit RSA and elliptic-curve schemes after 2030 and disallows them after 2035. [Revision: NIST, Aug 2024 – Mar 2025.]")
FRTB=("Basel's FRTB replaces 99% VaR with Expected Shortfall at 97.5%; the EU applies FRTB from 1 January 2027 with temporary adjustments, while the US Basel III endgame was re-proposed in March 2026 with no set start date. "
      "[Revision: European Commission, 8 Jun 2026.]")

# ---------- Statistics and Evidence ----------
t("cat-stats","The Significance Threshold","What should happen to the p < 0.05 convention?",
 "The 0.05 line decides what gets published; reformers split between tightening it, retiring it and keeping it with context.","target",[
 ("lower","Lower to 0.005","Call p < 0.005 'significant' and 0.005–0.05 'suggestive' for new discoveries.",
  ["0.05 gives weak evidence against the null","A stricter bar cuts false positives","Easy to adopt"],
  "Benjamin and 71 co-authors (2018) proposed changing the default threshold for claims of new discoveries from 0.05 to 0.005.",
  "Evidence that a 0.005 rule raised false negatives or p-hacking more than it cut false positives.",
  "Benjamin et al. (2018, *Nat. Hum. Behav.* 2, 6) 'Redefine statistical significance'."),
 ("retire","Retire significance","Stop dichotomising results; report effect sizes and intervals as continuous evidence.",
  ["Thresholds invite p-hacking","'Non-significant' is misread as 'no effect'","Decisions need costs, not cut-offs"],
  "Amrhein, Greenland and McShane's call to retire statistical significance (Nature, 2019) gathered more than 800 signatories.",
  "Journals that dropped thresholds showing worse replication than those that kept them.",
  "Wasserstein & Lazar (2016, *Am. Stat.* 70, 129) ASA statement on p-values; Amrhein et al. (2019, *Nature* 567, 305)."),
 ("keep","Keep 0.05 with context","p-values and tests work when properly applied; fix misuse, not the tool.",
  ["Tests control error rates","A shared convention aids review","Misuse is a training problem"],
  "The ASA President's Task Force (2021) stated that p-values and significance tests, properly applied and interpreted, increase the rigour of conclusions.",
  "Large-scale evidence that context-rich reporting of 0.05 tests did not reduce misinterpretation.",
  "Benjamini et al. (2021, *Ann. Appl. Stat.* 15, 1084) ASA President's Task Force statement; Lakens et al. (2018, *Nat. Hum. Behav.* 2, 168) 'Justify your alpha'."),
 ],[R_STAT,R_ASK])
t("cat-stats","Bayesian or Frequentist","Should applied statistics default to Bayesian or frequentist inference?",
 "The two schools give different answers to what probability means and how evidence should be reported.","scale",[
 ("bayes","Bayesian","Probability expresses uncertainty about parameters; priors and posteriors answer the questions users ask.",
  ["Posteriors answer the user's question","Priors make assumptions explicit","Hierarchical models pool information"],
  NS,"Repeated cases where Bayesian analyses with defensible priors misled where frequentist ones did not.",
  "Gelman et al. (2013) *Bayesian Data Analysis* (3rd ed.); US FDA (2010) *Guidance on the Use of Bayesian Statistics in Medical Device Clinical Trials*."),
 ("freq","Frequentist","Procedures should have guaranteed long-run error rates whatever anyone believes.",
  ["Error control does not depend on priors","Regulators need fixed operating characteristics","Severe testing guards against self-deception"],
  NS,"Frequentist guarantees failing to protect decisions in settings where Bayesian methods did.",
  "Neyman & Pearson (1933, *Phil. Trans. R. Soc. A* 231, 289); Mayo (2018) *Statistical Inference as Severe Testing*."),
 ],[R_STAT,R_ASK])
t("cat-stats","Weak Effects and Precaution","When statistical evidence of harm is weak or uncertain, should regulators act on precaution or wait for robust evidence?",
 "Small, uncertain effects are where statistics and policy collide: acting early risks false alarms, waiting risks harm.","warning",[
 ("precaution","Precaution","Where harm could be serious or irreversible, uncertainty is a reason to act, not to wait.",
  ["Absence of evidence is not evidence of absence","Some harms cannot be undone","Power to detect small effects is often low"],
  "Principle 15 of the Rio Declaration (1992): where there are threats of serious or irreversible damage, lack of full scientific certainty shall not be used as a reason for postponing cost-effective measures.",
  "A record of precautionary restrictions whose costs clearly exceeded the harms later found.",
  "UN Rio Declaration (1992) Principle 15; European Commission (2000) COM(2000) 1 *Communication on the precautionary principle*; Taleb et al. (2014, arXiv:1410.5787) 'The precautionary principle'."),
 ("evidence","Evidence threshold","Regulate on effects that are statistically robust; weak signals are mostly noise.",
  ["Most weak signals do not replicate","Precaution has costs of its own","Hazard is not risk"],
  "IARC classed glyphosate as 'probably carcinogenic' (Group 2A, March 2015); EFSA (July 2023) found it unlikely to be carcinogenic and the EU renewed its approval to 15 December 2033.",
  "A weak, non-replicated signal that later proved to be a serious harm regulators could have prevented.",
  "Sunstein (2005) *Laws of Fear: Beyond the Precautionary Principle*; EFSA (2023, *EFSA J.* 21, e08164) glyphosate peer review."),
 ],[R_STAT,R_EPI],risk=True)
t("cat-stats","Causal Inference from Observational Data","Can observational data, analysed with modern causal methods, settle causal questions?",
 "Natural experiments, instruments and causal graphs promise causal answers without randomisation; sceptics recall famous reversals.","arrow",[
 ("design","Design-based methods are credible","Natural experiments, instruments and explicit causal graphs can identify effects.",
  ["Many questions cannot be randomised","Assumptions can be stated and tested","Methods have matured"],
  "The 2021 economics Nobel went to Card, and to Angrist and Imbens, for natural experiments and methods for drawing causal conclusions from them.",
  "Systematic failure of design-based estimates to match randomised benchmarks.",
  "Angrist & Imbens (1994, *Econometrica* 62, 467) local average treatment effects; Pearl (2009) *Causality* (2nd ed.); Hernán & Robins (2020) *Causal Inference: What If*."),
 ("rct","Only randomisation settles it","Without randomisation, hidden confounding can always explain the result.",
  ["Confounding is unobservable","Observational findings have reversed","Assumptions are untestable in the end"],
  "Observational studies suggested hormone therapy protected the heart; the Women's Health Initiative trial (2002) found increased coronary risk (hazard ratio 1.29, nominal 95% CI 1.02–1.63).",
  "Observational causal estimates that reliably matched later randomised trials across fields.",
  "Writing Group for the WHI Investigators (2002, *JAMA* 288, 321); Ioannidis (2005, *JAMA* 294, 218) contradicted clinical research."),
 ],[R_STAT,R_EPI,R_ECON])
t("cat-stats","Preregistration","Should confirmatory studies be preregistered as a rule?",
 "Registering hypotheses and analyses in advance limits flexible analysis, at the cost of flexibility.","seal",[
 ("require","Preregister confirmatory work","Analyses fixed in advance cannot be tuned to the data.",
  ["Stops outcome switching","Distinguishes confirmation from exploration","Registered Reports beat publication bias"],
  "In large NHLBI trials, 57% (17/30) published before 2000 reported benefit versus 8% (2/25) after mandatory ClinicalTrials.gov registration; more than 300 journals now offer Registered Reports.",
  "Preregistered literatures replicating no better than unregistered ones.",
  "Kaplan & Irvin (2015, *PLoS ONE* 10, e0132382); Nosek et al. (2018, *PNAS* 115, 2600) 'The preregistration revolution'; Chambers (2013, *Cortex* 49, 609) Registered Reports."),
 ("optional","Keep it optional","Good theory and transparent reporting matter more than a timestamped plan.",
  ["Plans are often vague or ignored","Exploration is where discovery happens","Bureaucracy is no substitute for theory"],
  NS,"Evidence that optional preregistration left major biases untouched.",
  "Szollosi et al. (2020, *Trends Cogn. Sci.* 24, 94) 'Is preregistration worthwhile?'."),
 ],[R_STAT])
t("cat-stats","Causes of the Replication Crisis","Is the replication crisis mainly a failure of statistical method or of research incentives?",
 "Low replication rates in several fields are agreed; whether better statistics or better incentives is the cure is not.","repeat",[
 ("methods","Bad statistics","Flexible analyses, low power and misread p-values produce most false findings.",
  ["Researcher degrees of freedom inflate false positives","Low power exaggerates effects","Methods reform is actionable"],
  "In the Open Science Collaboration's project (2015), 97% of 100 original psychology studies were significant but only 36% of replications; replication effects were about half as large.",
  "Fields with sound statistical practice failing to replicate just as often.",
  "Simmons, Nelson & Simonsohn (2011, *Psychol. Sci.* 22, 1359); Gelman & Loken (2014, *Am. Sci.* 102, 460); Open Science Collaboration (2015, *Science* 349, aac4716)."),
 ("incentives","Bad incentives","Publish-or-perish rewards novelty; methods follow incentives.",
  ["Careers reward positive results","Bad methods spread by selection","Training alone has not fixed it"],
  NS,"Methods reform succeeding without any change to incentives.",
  "Smaldino & McElreath (2016, *R. Soc. Open Sci.* 3, 160384) 'The natural selection of bad science'."),
 ],[R_STAT])
t("cat-stats","Big Data or Probability Samples","Can large non-random data sets replace probability surveys for official estimates?",
 "Survey response rates are falling while administrative and digital data grow; statisticians dispute how far the latter can stand alone.","grid",[
 ("bigdata","Big data can replace surveys","Administrative, transaction and digital data are cheaper, faster and larger.",
  ["Response rates keep falling","Digital data are timely","Models can correct selection"],
  CPS,"Big-data estimates diverging badly from benchmarks after model correction.",
  "Citro (2014, *Survey Methodology* 40, 137) multiple data sources for estimates; Cavallo & Rigobon (2016, *J. Econ. Perspect.* 30, 151) Billion Prices Project."),
 ("sampling","Probability sampling still essential","Size cannot fix selection bias; a small random sample beats a huge biased one.",
  ["Bias does not shrink with n","Big data hide who is missing","Surveys calibrate other sources"],
  "Delphi–Facebook's survey of about 250,000 people a week overestimated US first-dose vaccine uptake by 17 points (May 2021); its bias-adjusted effective sample size fell below 10.",
  "Large non-probability data sets matching probability surveys across many outcomes.",
  "Meng (2018, *Ann. Appl. Stat.* 12, 685) 'Statistical paradises and paradoxes in big data'; Bradley et al. (2021, *Nature* 600, 695)."),
 ],[R_STAT,R_DS])

# ---------- Modelling Practice ----------
t("cat-models","Simple or Complex Models","Do simple models generally serve applied problems better than complex ones?",
 "Parsimony is a modelling virtue, but forecasting competitions have increasingly rewarded complex learners.","puzzle",[
 ("simple","Keep models simple","Simple models are robust, interpretable and hard to overfit.",
  ["Fewer assumptions to fail","Users can check them","Simple methods won earlier forecasting competitions"],
  NS,"Complex models beating simple ones consistently out of sample in many domains.",
  "Box (1976, *JASA* 71, 791) 'Science and statistics'; Makridakis & Hibon (2000, *Int. J. Forecast.* 16, 451) M3 competition."),
 ("complex","Complexity earns its keep","With enough data, rich models capture structure simple ones miss.",
  ["Data are abundant","Regularisation controls overfitting","Recent competitions favour complex learners"],
  "In the M5 forecasting competition (2020) all top-50 entries beat the best statistical benchmark by more than 14%; the winner used an ensemble of 220 LightGBM models.",
  "Simple benchmarks regaining the lead in new large-scale competitions.",
  "Makridakis, Spiliotis & Assimakopoulos (2022, *Int. J. Forecast.* 38, 1346) M5 accuracy competition."),
 ],[R_STAT,R_DS])
t("cat-models","Mechanistic or Data-Driven Models","Should applied models be built from mechanisms or learned from data?",
 "Mechanistic models encode understanding; data-driven models predict well without it.","gear",[
 ("mech","Mechanism first","Models should encode how the system works; that is what lets them extrapolate.",
  ["Mechanisms extrapolate","Parameters mean something","Understanding is the goal"],
  NS,"Purely data-driven models extrapolating reliably beyond their training regime.",
  "May (2004, *Science* 303, 790) 'Uses and abuses of mathematics in biology'."),
 ("data","Let the data drive","Prediction is the test; algorithmic models often predict better than theory-built ones.",
  ["Mechanisms are often unknown","Flexible models predict better","Data volumes now allow it"],
  NS,"Mechanistic models matching flexible learners on predictive accuracy.",
  "Breiman (2001, *Stat. Sci.* 16, 199) 'Statistical modeling: the two cultures'."),
 ],[R_STAT,R_ML])
t("cat-models","Ensemble Forecasting","Should policy forecasts come from an ensemble of models rather than the best single model?",
 "Combining forecasts is old advice; forecast hubs made it public-health practice.","layers",[
 ("ensemble","Use ensembles","Combined forecasts are more accurate and better calibrated than most single models.",
  ["Errors partly cancel","No single model is best every week","Ensembles are harder to game"],
  "In the US COVID-19 Forecast Hub (April 2020 – October 2021), the ensemble of up to 28 models was the most accurate, with 39% less probabilistic error than the baseline.",
  "A single model consistently beating the ensemble over many seasons.",
  "Bates & Granger (1969, *Oper. Res. Q.* 20, 451) combination of forecasts; Cramer et al. (2022, *PNAS* 119, e2113561119)."),
 ("single","Pick the best model","Ensembles average away insight; a well-understood model is more useful to decision-makers.",
  ["Ensembles hide mechanisms","Averaging can mix incompatible models","Accountability needs an author"],
  NS,"Decision-makers using single-model forecasts making measurably better decisions.",
  KNONE),
 ],[R_EPI,R_STAT])
t("cat-models","Communicating Model Uncertainty","Should modellers communicate uncertainty mainly as probabilities or as scenarios?",
 "Fan charts and probability ranges compete with named scenarios as the way to tell decision-makers what might happen.","eye",[
 ("prob","Probabilities","Quantified probability ranges let users weigh risks consistently.",
  ["Scenarios hide likelihood","Probabilities can be scored","Users can handle ranges"],
  NS,"Evidence that probabilistic forecasts were systematically misunderstood where scenarios were not.",
  "Britton, Fisher & Whitley (1998, *Bank of England Q. Bull.* 38, 30) the inflation-report fan chart; Spiegelhalter (2017, *Annu. Rev. Stat. Appl.* 4, 31) risk and uncertainty communication."),
 ("scen","Scenarios","When uncertainty is deep, named scenarios are more honest than probabilities.",
  ["Deep uncertainty defies probabilities","Scenarios show mechanisms","Fan charts invite false precision"],
  "Bernanke's review of Bank of England forecasting (April 2024) recommended alternative scenarios alongside the central forecast and dropping fan charts.",
  "Scenario-led communication producing worse decisions than probability ranges.",
  "Bernanke (2024) *Forecasting for monetary policy making and communication at the Bank of England: a review*."),
 ],[R_ECON,R_STAT])
t("cat-models","Agent-Based Models","Are agent-based models worth their opacity in policy work?",
 "Simulating many interacting agents captures heterogeneity and feedbacks but is hard to calibrate and audit.","robot",[
 ("worth","Worth it","Heterogeneity and feedbacks matter; agent-based models capture what equations average away.",
  ["Captures heterogeneity","Shows emergent crises","Policy experiments are cheap"],
  NS,"Agent-based models failing to beat simpler models where both were tested.",
  "Baptista et al. (2016) Bank of England Staff Working Paper 619, agent-based model of the UK housing market."),
 ("opaque","Too opaque","Too many free parameters and too little validation to trust for policy.",
  ["Hard to calibrate","Results hard to reproduce","Assumptions buried in code"],
  NS,"A standard validation protocol that agent-based policy models routinely pass.",
  "Grimm et al. (2006, *Ecol. Model.* 198, 115) ODD protocol (written to address the opacity problem)."),
 ],[R_ECON])
t("cat-models","Macroeconomic Models","Are DSGE-style models still useful for central-bank policy?",
 "Dynamic stochastic general-equilibrium models are the workhorses of central-bank analysis; the 2008 crisis and the 2021–22 inflation surge renewed criticism.","coin",[
 ("useful","Still useful","Structural models discipline thinking and policy experiments; they can be extended.",
  ["Internally consistent","Allow counterfactual policy","Have absorbed finance and frictions"],
  NS,"Central banks abandoning structural models for better-performing alternatives.",
  "Smets & Wouters (2007, *Am. Econ. Rev.* 97, 586); Christiano, Eichenbaum & Trabandt (2018, *J. Econ. Perspect.* 32, 113) 'On DSGE models'."),
 ("failed","Failed the test","They missed the financial crisis and the inflation surge; structure gave false comfort.",
  ["Missed 2008","Missed 2021–22 inflation","Assumptions chosen for tractability"],
  "Eurosystem staff projected 3.2% euro-area HICP inflation for 2022 (December 2021); the outturn was 8.4%, largely due to unforeseen energy and food shocks.",
  "A structural model that forecast the 2021–22 surge in real time.",
  "Romer (2016) 'The trouble with macroeconomics'; Blanchard (2018, *Oxf. Rev. Econ. Policy* 34, 43) 'On the future of macroeconomic models'."),
 ],[R_ECON])
t("cat-models","The Modeller's Responsibility","Are modellers accountable for how their models are used in decisions?",
 "Models inform lockdowns, rates and budgets; whether the modeller answers for their use is contested.","hand",[
 ("account","Accountable","Modellers must state assumptions, limits and uses, and answer for misuse they can foresee.",
  ["Models shape real decisions","Modellers know the limits best","Trust needs ownership"],
  NS,"Accountability rules driving skilled modellers out of public work.",
  "Saltelli et al. (2020, *Nature* 582, 482) 'Five ways to ensure that models serve society: a manifesto'."),
 ("neutral","A neutral tool","Modellers supply analysis; decision-makers own decisions.",
  ["Decisions weigh more than models","Blame deters advice","Roles should be separate"],
  NS,"Cases where neutral-tool framing clearly led to harmful misuse.",
  KNONE),
 ],[R_EPI,R_ECON])

# ---------- Numerics and Optimisation ----------
t("cat-numerics","Convergence Proofs","Should a numerical method have a convergence proof before it is trusted?",
 "Numerical analysis prizes proofs of stability and convergence; much modern practice runs on methods that work without them.","seal",[
 ("proof","Proof first","Without stability and convergence results, a method's output is unverified.",
  ["Stability is not obvious","Proofs reveal failure modes","Practice confirms theory"],
  NS,"Methods without proofs proving as reliable as proven ones over decades.",
  "Lax & Richtmyer (1956, *Commun. Pure Appl. Math.* 9, 267) equivalence theorem; Trefethen & Bau (1997) *Numerical Linear Algebra*."),
 ("empirical","Empirical validation suffices","Careful testing establishes reliability; proofs lag practice.",
  ["Proofs often need unrealistic assumptions","Testing reveals real failures","Practice moves faster"],
  NS,"High-profile failures of well-tested but unproven methods.",
  KNONE),
 ],[R_NUM,R_MATH])
t("cat-numerics","Low-Precision Arithmetic","Should scientific computing embrace low- and mixed-precision arithmetic?",
 "AI hardware makes 16- and 8-bit arithmetic far faster than 64-bit; numerical analysts debate how far accuracy can follow.","chip",[
 ("embrace","Embrace mixed precision","Iterative refinement recovers accuracy at a fraction of the cost.",
  ["Hardware rewards it","Refinement restores accuracy","Energy savings are large"],
  MXP,"Mixed-precision results in production codes failing accuracy checks.",
  "Higham & Mary (2022, *Acta Numer.* 31, 347) mixed precision algorithms; Haidar et al. (2018, SC18) tensor-core iterative refinement."),
 ("caution","Keep double precision","Rounding errors accumulate silently; speed is not worth wrong answers.",
  ["Ill-conditioned problems lose accuracy","Errors are silent","Verification is harder"],
  NS,"Widespread low-precision use without accuracy incidents.",
  "Higham (2002) *Accuracy and Stability of Numerical Algorithms* (2nd ed.)."),
 ],[R_NUM])
t("cat-numerics","Theory of Deep Learning","Does deep learning need a mathematical theory before it can be trusted in science?",
 "Deep networks work far better than classical theory predicts; mathematicians disagree whether that gap matters.","bond",[
 ("theory","Theory is needed","Without theory we cannot know when models fail.",
  ["Classical theory fails to explain generalisation","Failures are unpredictable","Theory guides design"],
  NS,"Deep-learning systems used reliably in science without theoretical guarantees.",
  "Zhang et al. (2017, ICLR) 'Understanding deep learning requires rethinking generalization'; Belkin et al. (2019, *PNAS* 116, 15849) double descent."),
 ("empirics","Empirics suffice","Scaling laws and benchmarks are the theory that matters in practice.",
  ["Empirical regularities are strong","Theory lags practice","Engineering fields often run ahead of theory"],
  NS,"A theory that predicted deep-learning behaviour empirics had missed.",
  "Kaplan et al. (2020, arXiv:2001.08361) scaling laws; Sutton (2019) 'The bitter lesson'."),
 ],[R_ML,R_MATH])
t("cat-numerics","Quantum Optimisation","Will quantum algorithms give a practical advantage for optimisation problems?",
 "Quantum annealing and QAOA are marketed for logistics and finance; evidence of practical advantage is disputed.","atom",[
 ("credible","Credible prospect","Quantum optimisation will beat classical methods on some valuable problems.",
  ["Hardware is scaling","Some speedups are proven in theory","Industry is investing"],
  NS,"Rigorous benchmarks showing no advantage even on future hardware.",
  "Farhi, Goldstone & Gutmann (2014, arXiv:1411.4028) QAOA."),
 ("hype","Mostly hype","No practical advantage has been shown against strong classical solvers.",
  ["Classical solvers keep improving","Benchmarks are often weak","Quadratic speedups are eaten by overheads"],
  "A 2024 review by leading groups (Abbas et al.) found no established practical quantum advantage in optimisation and called for benchmarking against the best classical methods.",
  "A practical optimisation problem solved faster on quantum hardware than the best classical solver.",
  "Abbas et al. (2024, *Nat. Rev. Phys.* 6, 718) 'Challenges and opportunities in quantum optimization'."),
 ],[R_OR,R_NUM])
t("cat-numerics","Differentiable Programming","Should scientific codes be rewritten to be differentiable end to end?",
 "Automatic differentiation lets whole simulations be optimised by gradients; critics point to chaos, discontinuities and cost.","code",[
 ("yes","Make it differentiable","Gradients through whole pipelines enable optimisation, inference and design.",
  ["Gradients are cheap with AD","Unifies inference and design","Tools are mature"],
  NS,"Differentiable rewrites failing to deliver gains over adjoint codes.",
  "Baydin et al. (2018, *J. Mach. Learn. Res.* 18, 153) automatic differentiation survey."),
 ("limits","Know the limits","Chaotic and discontinuous systems give useless gradients; rewrites are costly.",
  ["Chaos makes gradients explode","Discontinuities break AD","Rewrites cost years"],
  NS,"Reliable gradient-based optimisation of chaotic simulations.",
  "Metz et al. (2021, arXiv:2111.05803) 'Gradients are not all you need'."),
 ],[R_NUM,R_ML])
t("cat-numerics","Exact or Heuristic Optimisation","Should industrial optimisation insist on exact methods with optimality guarantees?",
 "Exact solvers give proven bounds; heuristics and learned methods give fast answers without them.","target",[
 ("exact","Exact with guarantees","Proven bounds tell you how far from optimal you are; solvers keep getting faster.",
  ["Bounds measure quality","Solvers improve fast","Auditable"],
  "MILP solvers improved about 50× algorithmically from 2001 to 2020 (about 1,000× with hardware); 149 of 240 MIPLIB 2017 benchmark instances unsolved by 2001 solvers in a day were solved by modern ones.",
  "Heuristics matching exact solvers on quality with no loss of trust.",
  "Koch et al. (2022, *EURO J. Comput. Optim.* 10, 100031); Gleixner et al. (2021, *Math. Program. Comput.* 13, 443) MIPLIB 2017."),
 ("heuristic","Heuristics are enough","Most real problems need good answers fast, not proofs.",
  ["Real data are noisy","Speed matters","Learned heuristics adapt"],
  NS,"Heuristic solutions causing large hidden losses.",
  "Bengio, Lodi & Prouvost (2021, *Eur. J. Oper. Res.* 290, 405) machine learning for combinatorial optimisation."),
 ],[R_OR])
t("cat-numerics","Benchmark Culture","Do benchmark libraries drive progress in optimisation, or teach methods to the test?",
 "MIPLIB and similar libraries define success in computational optimisation.","table",[
 ("drive","Benchmarks drive progress","Shared instances make comparisons fair and progress measurable.",
  ["Fair comparison","Progress is measurable","Exposes weak claims"],
  "MIPLIB 2017 has a 1,065-instance collection and a 240-instance benchmark set selected by a data-driven, diversity-balanced procedure.",
  "Evidence that benchmark gains did not transfer to industrial problems.",
  "Dolan & Moré (2002, *Math. Program.* 91, 201) performance profiles; Gleixner et al. (2021, *Math. Program. Comput.* 13, 443)."),
 ("overfit","Benchmarks overfit","Methods get tuned to the library, not the problems users face.",
  ["Tuning to instances","Competitive testing distorts science","Industrial problems differ"],
  NS,"Benchmark-tuned methods performing as well on fresh industrial instances.",
  "Hooker (1995, *J. Heuristics* 1, 33) 'Testing heuristics: we have it all wrong'."),
 ],[R_OR])

# ---------- Mathematics and AI ----------
t("cat-ai","AI at Olympiad Level","Do AI gold medals at the International Mathematical Olympiad show capability that matters for applied mathematics?",
 "AI systems went from silver (2024) to gold (2025) to reported perfect scores (2026); what this means outside competitions is disputed.","star",[
 ("milestone","A real milestone","Producing rigorous proofs in natural language under time limits is general mathematical reasoning.",
  ["End-to-end natural-language proofs","Graded by the same rubric as students","Rapid year-on-year gains"],
  IMO,"Olympiad-level systems failing to contribute to research or applied problems.",
  "Trinh et al. (2024, *Nature* 625, 476) AlphaGeometry; Google DeepMind (21 July 2025) Gemini Deep Think IMO announcement."),
 ("contest","Contest skill, not research","Olympiad problems are short, known to be solvable and unlike modelling work.",
  ["Problems are designed to be solvable","Modelling needs problem formulation","No compute or method disclosure"],
  NS,"Olympiad-level systems routinely solving open applied problems.",
  KNONE),
 ],[R_MATH,R_ML])
t("cat-ai","Fairness Definitions","Can algorithmic fairness be settled by choosing the right mathematical criterion?",
 "Impossibility theorems show common fairness criteria conflict when base rates differ.","scale",[
 ("tradeoff","Make the trade-off explicit","The mathematics shows the trade-offs; designers must choose and state the criterion.",
  ["Impossibility results are proven","Explicit choice is accountable","Measurement enables audit"],
  "ProPublica (2016) found COMPAS falsely flagged 45% of Black versus 23% of white defendants who did not reoffend, while the tool was similarly calibrated across groups.",
  "A criterion satisfying all fairness definitions at once with unequal base rates.",
  "Kleinberg, Mullainathan & Raghavan (2017, ITCS) inherent trade-offs; Chouldechova (2017, *Big Data* 5, 153)."),
 ("context","Context, not formulas","Fairness is a social and legal question; formal criteria abstract away what matters.",
  ["Formal criteria miss context","Law and values decide","Abstraction traps"],
  NS,"Formal fairness criteria resolving a real dispute to all parties' satisfaction.",
  "Selbst et al. (2019, FAT*) 'Fairness and abstraction in sociotechnical systems'."),
 ],[R_ML,R_STAT])
t("cat-ai","Shapley-Value Explanations","Are Shapley-value attributions a sound way to explain model predictions?",
 "SHAP is the most widely used explanation method; mathematicians and statisticians have found serious problems with it.","puzzle",[
 ("sound","Sound and useful","Shapley values are the unique attribution satisfying fair axioms.",
  ["Axiomatic foundation","Model-agnostic","Widely implemented"],
  NS,"Shapley attributions repeatedly misleading users in controlled studies.",
  "Lundberg & Lee (2017, NeurIPS) 'A unified approach to interpreting model predictions'."),
 ("misleading","Often misleading","Attributions depend on arbitrary choices and can mislead about what drives a model.",
  ["Correlated features break attributions","Interventional values leave the data","Axioms do not match explanation needs"],
  NS,"Shapley attributions remaining stable under the choices critics identify.",
  "Kumar et al. (2020, ICML) 'Problems with Shapley-value-based explanations as feature importance measures'."),
 ],[R_ML,R_STAT])
t("cat-ai","Benchmark Contamination","Is contamination and conflict of interest in AI maths benchmarks a serious problem?",
 "Maths benchmarks rank AI systems; who funds them and what leaks into training is contested.","folder",[
 ("serious","Serious problem","Leaked or sponsor-owned benchmarks cannot measure capability.",
  ["Training data include test items","Sponsors may see problems","Scores drive investment"],
  "Epoch AI disclosed in January 2025 that OpenAI had commissioned and owned 300 FrontierMath problems and had access to 250 of them with solutions (a 50-problem holdout was withheld); Epoch later measured released o3 at about 10% versus OpenAI's earlier 25%+ claim.",
  "Contamination audits finding negligible effects on headline scores.",
  "Glazer et al. (2024, arXiv:2411.04872) FrontierMath; Epoch AI (January 2025) clarification on FrontierMath funding."),
 ("manageable","Manageable","Holdouts, fresh problems and live contests keep benchmarks honest.",
  ["Holdout sets exist","Live contests are uncontaminated","Disclosure norms are improving"],
  NS,"Holdout and live evaluations showing large contamination gaps.",
  "White et al. (2024, arXiv:2406.19314) LiveBench contamination-limited benchmark."),
 ],[R_ML,R_MATH])
t("cat-ai","Formal Guarantees for AI","Should AI systems in safety-critical uses carry mathematical guarantees?",
 "Neural-network verification can prove properties of small networks; scaling it is hard.","shield",[
 ("needed","Guarantees needed","Safety-critical systems need proofs, not test scores.",
  ["Tests cannot cover inputs","Aviation already demands assurance","Verification tools exist"],
  "Reluplex (2017) verified properties of ACAS Xu collision-avoidance networks with 300 ReLU nodes and showed the verification problem is NP-complete.",
  "Verified systems failing as often as tested ones.",
  "Katz et al. (2017, CAV) Reluplex; the international Verification of Neural Networks Competition (VNN-COMP, since 2020)."),
 ("impractical","Impractical at scale","Verification does not scale to large models; statistical assurance must do.",
  ["NP-hard in general","Specifications are unclear","Large models change fast"],
  NS,"Verification scaling to production-size models.",
  KNONE),
 ],[R_ML])
t("cat-ai","Conformal Prediction","Should conformal prediction become the default way to attach uncertainty to ML predictions?",
 "Conformal methods give distribution-free coverage guarantees with few assumptions.","target",[
 ("adopt","Adopt by default","Finite-sample coverage with almost no assumptions is what practitioners need.",
  ["Distribution-free guarantee","Wraps any model","Cheap to compute"],
  NS,"Conformal intervals misleading users in deployed systems.",
  "Vovk, Gammerman & Shafer (2005) *Algorithmic Learning in a Random World*; Angelopoulos & Bates (2023, *Found. Trends Mach. Learn.* 16, 494)."),
 ("limited","Useful but limited","Marginal coverage is not what decisions need; exchangeability often fails.",
  ["Coverage is only marginal","Exchangeability fails under shift","Conditional coverage is impossible in general"],
  NS,"Conformal methods delivering reliable conditional coverage in practice.",
  "Barber et al. (2021, *Inf. Inference* 10, 455) limits of distribution-free conditional predictive inference."),
 ],[R_STAT,R_ML])
t("cat-ai","Algorithms in Public Decisions","Should governments use statistical algorithms for decisions about individuals?",
 "Algorithms set grades, benefits and risk scores; failures have triggered public reversals.","school",[
 ("audit","Use them, with audits","Transparent, audited algorithms are more consistent than unaided judgement.",
  ["Humans are inconsistent","Audits catch bias","Transparency standards exist"],
  "The UK Central Digital and Data Office launched the Algorithmic Transparency Recording Standard for public-sector algorithmic tools on 29 November 2021.",
  "Audited algorithms producing failures audits did not catch.",
  "UK Algorithmic Transparency Recording Standard (Central Digital and Data Office, 2021)."),
 ("restrict","Restrict them","Individual decisions need human judgement; statistical models fail individuals.",
  ["Models fit groups not people","Errors fall on the vulnerable","Appeals are hard"],
  "England's 2020 exam-grading algorithm lowered 39.1% of teacher-assessed A-level grades; Ofqual reversed it on 17 August 2020.",
  "A record of algorithmic individual decisions with fewer errors and complaints than human ones.",
  "Ofqual (2020) *Awarding GCSE, AS, A level, advanced extension awards and extended project qualifications in summer 2020: interim report*."),
 ],[R_STAT,R_DS])

# ---------- Mathematics in Public Life ----------
t("cat-public","Differential Privacy in the Census","Was differential privacy the right way to protect the 2020 US Census?",
 "The Census Bureau adopted formal differential privacy, adding calibrated noise; many data users objected.","lock",[
 ("worth","Worth it","Reconstruction attacks made old methods unsafe; differential privacy gives provable protection.",
  ["Reconstruction attacks are real","Guarantees are provable","Noise is transparent"],
  "The Bureau set a privacy-loss budget of ε = 17.14 for the persons file and ε = 2.47 for housing units (total 19.61) for the 2020 redistricting data (June 2021).",
  "Evidence that pre-2020 methods would have resisted reconstruction.",
  "Dwork et al. (2006, TCC) differential privacy; Abowd et al. (2022, *Harvard Data Sci. Rev.* Special Issue 2) TopDown algorithm."),
 ("costly","Too costly to accuracy","Noise damages small-area data that research and redistricting rely on.",
  ["Small groups lose accuracy","Users lost trusted data","Disclosure risk was overstated"],
  "More than 4,000 researchers signed a 2018 petition against the plan; Kenny et al. (2021) found the noise could undercount mixed-race and mixed-partisan precincts.",
  "Census data users reporting no material harm from the noise.",
  "Ruggles (2024, *J. Econ. Perspect.* 38(2), 201) 'When privacy protection goes wrong'; Kenny et al. (2021, *Sci. Adv.* 7, eabk3283)."),
 ],[R_STAT,R_CRYPTO])
t("cat-public","Measuring Gerrymandering","Should courts and commissions rely on mathematical measures of partisan gerrymandering?",
 "Efficiency gaps and ensembles of simulated maps quantify partisan advantage; the US Supreme Court declined to adjudicate it.","grid",[
 ("useful","Maths can measure it","Ensembles of random maps show when a plan is an extreme outlier.",
  ["Ensembles give a neutral baseline","Metrics are transparent","State courts use them"],
  NS,"Ensemble methods failing to distinguish gerrymanders from natural geography.",
  "Stephanopoulos & McGhee (2015, *U. Chi. L. Rev.* 82, 831) efficiency gap; DeFord, Duchin & Solomon (2021, *Harvard Data Sci. Rev.* 3(1)) recombination."),
 ("judgement","A political judgement","No metric captures fairness; courts should not adopt mathematical tests.",
  ["Metrics disagree","Geography complicates baselines","Democratic choices, not formulas"],
  "In Rucho v. Common Cause (27 June 2019, 5–4) the US Supreme Court held partisan-gerrymandering claims non-justiciable in federal courts.",
  "A metric adopted widely without contested results.",
  "*Rucho v. Common Cause*, 588 U.S. 684 (2019)."),
 ],[R_VOTE,R_MATH])
t("cat-public","Voting Systems","Which voting method should replace or keep plurality voting for single-winner and legislative elections?",
 "Social-choice theory shows every method has flaws; reformers disagree on which flaws matter.","vote",[
 ("plurality","Keep plurality","Simple, transparent and familiar; reforms add complexity without clear gains.",
  ["Easy to count and audit","Voters understand it","Reforms confuse"],
  RCV,"Voters reporting more confidence under alternative methods.",
  "Duverger (1954) *Political Parties*."),
 ("irv","Ranked-choice (instant runoff)","Ranking candidates ends spoilers and majority-less winners.",
  ["Removes spoiler effect","Majority winner after transfers","Used in Australia for a century"],
  "Maine became the first US state to use ranked-choice voting (2018); Alaskans rejected repealing it in November 2024 by 50.12% to 49.88%.",
  "Instant-runoff elections regularly producing non-monotonic or Condorcet-violating results.",
  "Arrow (1951) *Social Choice and Individual Values*; Gibbard (1973, *Econometrica* 41, 587) manipulability."),
 ("approval","Approval voting","Approve as many candidates as you like; simple, monotone and spoiler-resistant.",
  ["Simple ballot","Monotone","Favours consensus candidates"],
  "Fargo, North Dakota became the first US city to adopt approval voting (2018), followed by St. Louis (2020).",
  "Approval voting producing strategic bullet-voting that undoes its benefits.",
  "Brams & Fishburn (1978, *Am. Polit. Sci. Rev.* 72, 831) approval voting."),
 ("pr","Proportional representation","Seats should match votes; single-winner reforms leave most voters unrepresented.",
  ["Seats match votes","Minorities represented","Fewer wasted votes"],
  NS,"Proportional systems producing persistently worse governance.",
  "Lijphart (2012) *Patterns of Democracy* (2nd ed.)."),
 ],[R_VOTE])
t("cat-public","Post-Quantum Migration","How fast should organisations migrate to post-quantum cryptography?",
 "Standards are out; quantum computers able to break RSA are not. The pace of migration is the dispute.","lock",[
 ("urgent","Migrate now","Harvest-now, decrypt-later means data encrypted today are already at risk.",
  ["Harvest-now attacks","Migration takes a decade","Standards are final"],
  PQC,"Credible evidence that cryptographically relevant quantum computers are many decades away.",
  "Shor (1997, *SIAM J. Comput.* 26, 1484); Gidney (2025, arXiv:2505.15917) RSA-2048 with fewer than a million noisy qubits."),
 ("hybrid","Move carefully (hybrid first)","New schemes are young; pair them with classical ones and migrate deliberately.",
  ["Candidates have been broken","Implementations are immature","Hybrids hedge both risks"],
  "Two post-quantum candidates fell to classical attacks in 2022: SIKE's level-1 key was recovered in about 10 minutes on one core, and Rainbow's in about 53 hours on a laptop.",
  "Standardised schemes withstanding a decade of cryptanalysis unscathed.",
  "Castryck & Decru (2023, Eurocrypt) key recovery on SIDH; Beullens (2022, Crypto) 'Breaking Rainbow takes a weekend on a laptop'."),
 ],[R_CRYPTO])
t("cat-public","Financial Risk Models","Do mathematical risk models make the financial system safer?",
 "Value-at-risk, expected shortfall and copulas underpin bank capital; critics blame them for crises.","coin",[
 ("safer","Safer with models","Quantified risk measures discipline capital and can be improved.",
  ["Measures can be backtested","Expected shortfall fixes VaR's flaws","Alternatives are guesswork"],
  FRTB,"Model-based capital failing to rise ahead of the next crisis.",
  "Artzner et al. (1999, *Math. Finance* 9, 203) coherent risk measures; Basel Committee (2019) *Minimum capital requirements for market risk*."),
 ("danger","Models create danger","Models give false confidence and synchronise behaviour.",
  ["Tails are underestimated","Models herd","Correlation breaks in crises"],
  "Li's Gaussian-copula default-correlation model (2000) became standard for pricing CDOs and was widely blamed for underestimating joint defaults in 2007–08.",
  "Model-based regimes coping well with a severe tail event.",
  "Li (2000, *J. Fixed Income* 9(4), 43); MacKenzie & Spears (2014, *Soc. Stud. Sci.* 44, 393); Taleb (2007) *The Black Swan*."),
 ],[R_QUANT,R_ECON])
t("cat-public","Climate Stress Tests","Should central banks and supervisors run climate scenario stress tests?",
 "Climate scenario analysis spread through central banks via the NGFS; US agencies withdrew in 2025.","sun",[
 ("should","Yes, within mandate","Climate risks are financial risks; scenario analysis is how to see them.",
  ["Physical and transition risks hit balance sheets","Scenarios reveal data gaps","Supervisors need foresight"],
  NGFS,"Scenario exercises revealing no material financial risk over many rounds.",
  "NGFS climate scenarios (Phase V, 2024); Federal Reserve (May 2024) pilot Climate Scenario Analysis summary."),
 ("overreach","Mandate overreach","Decades-long climate scenarios are too uncertain for supervision and stray into policy.",
  ["Horizons far exceed models","Uncertainty is deep","Central banks should stay narrow"],
  "The Federal Reserve Board left the NGFS on 17 January 2025, saying its work had broadened beyond the Board's statutory mandate; its 2023 pilot exercise with six large banks was exploratory and carried no capital consequences.",
  "Climate scenario results changing supervisory decisions for the better.",
  "Federal Reserve Board press release (17 January 2025)."),
 ],[R_ECON])
t("cat-public","Independence of Official Statistics","Should national statistics offices be insulated from ministers, or answer to them?",
 "Trust in numbers rests on independence; governments fund and appoint statisticians.","shield",[
 ("independent","Professional independence","Statisticians must decide methods and releases free from political control.",
  ["Trust requires independence","Political interference corrupts data","International principles require it"],
  "The UN General Assembly endorsed the Fundamental Principles of Official Statistics (resolution 68/261, 29 January 2014); the US BLS commissioner was dismissed on 1 August 2025 after a weak jobs report, drawing ASA and ISI statements of concern.",
  "Politically directed statistics offices maintaining public trust.",
  "UN General Assembly resolution 68/261 (2014); ISI (2025) statement on the dismissal of the BLS Commissioner."),
 ("ministerial","Ministerial accountability","Elected ministers answer for statistics; offices should not be a law unto themselves.",
  ["Democratic accountability","Priorities need political choice","Independence can shield errors"],
  NS,"Ministerial control improving the quality of official statistics.",
  KNONE),
 ],[R_STAT,R_ECON])

# ---------- Profession, Industry and Education ----------
t("cat-prof","Industrial Study Groups","Are week-long study groups with industry a good way to do industrial mathematics?",
 "Study groups bring company problems to a room of mathematicians for a week.","gear",[
 ("valuable","Valuable","A week of concentrated work cracks problems and builds partnerships.",
  ["Fresh eyes solve problems","Builds industry links","Trains students"],
  "European Study Groups with Industry began in Oxford in 1968 and the format has spread worldwide.",
  "Companies reporting little lasting value from study groups.",
  "Oxford Mathematical Institute, Study Groups with Industry; ECMI ESGI handbook (2018)."),
 ("superficial","Too superficial","A week is too short; real impact needs long-term collaboration.",
  ["Problems are rarely finished","Follow-up is thin","Firms need sustained work"],
  NS,"Study-group problems routinely leading to deployed solutions.",
  KNONE),
 ],[R_MATH,R_OR])
t("cat-prof","Statistics Before Calculus","Should school mathematics prioritise statistics and data science over the calculus track?",
 "Reformers argue data literacy matters more for most students; others fear it diverts students from STEM.","school",[
 ("stats","Statistics and data first","Most students will use data, not calculus.",
  ["Data literacy is universal","Engages more students","Reflects modern work"],
  NS,"Data-science pathways leaving students less prepared for quantitative degrees.",
  "Bargagliotti et al. (2020) *GAISE II: Pre-K–12 Guidelines for Assessment and Instruction in Statistics Education* (ASA/NCTM)."),
 ("calculus","Keep the calculus track","Algebra and calculus are the gateway to STEM; alternatives narrow options.",
  ["Prerequisite for STEM","Alternatives can track students","Statistics needs algebra"],
  "California's State Board adopted its Mathematics Framework in July 2023 after removing a proposed data-science alternative to Algebra II; UC faculty then ruled data-science courses no longer validate Algebra II.",
  "Students on data-science pathways succeeding equally in STEM majors.",
  "California State Board of Education (2023) *Mathematics Framework*; UC BOARS (July 2023) decision on data-science courses."),
 ],[R_MATH,R_STAT])
t("cat-prof","Data Science and Statistics","Is data science absorbing statistics a good thing for the discipline?",
 "Data-science programmes and jobs have grown fast, often outside statistics departments.","table",[
 ("welcome","Welcome it","Data science is statistics enlarged; the field should lead it.",
  ["Wider reach","Computation joins inference","More students"],
  NS,"Statistics losing influence as data science grows.",
  "Donoho (2017, *J. Comput. Graph. Stat.* 26, 745) '50 years of data science'."),
 ("dilution","A dilution","Data science often skips inference, design and uncertainty.",
  ["Inference gets lost","Design is ignored","Hype over rigour"],
  NS,"Data-science graduates matching statisticians on inference.",
  KNONE),
 ],[R_STAT,R_DS])
t("cat-prof","Research Impact Assessment","Is formal assessment of research impact good for applied mathematics?",
 "UK assessment rewards documented real-world impact; critics say it distorts research choices.","book",[
 ("valuable","Valuable","Impact assessment rewards the applied work that justifies public funding.",
  ["Values applied work","Accountability for funding","Highlights industry links"],
  "Engagement and impact will carry 25% of the weighting in the UK's REF 2029, as impact did in REF 2021.",
  "Impact cases showing little relation to real-world benefit.",
  "REF 2029 (November 2026) *Next steps on REF 2029* overview."),
 ("distort","Distorting","Chasing documented impact skews research towards short-term, easy-to-evidence work.",
  ["Favours short-term work","Rewards storytelling","Burdensome"],
  NS,"Impact assessment shifting no research choices.",
  "Wilsdon et al. (2015) *The Metric Tide*; Stern (2016) *Building on Success and Learning from Experience* (REF review)."),
 ],[R_MATH])
t("cat-prof","Standing Modelling Units","Should governments keep permanent outbreak and policy modelling units rather than convening experts ad hoc?",
 "Pandemic modelling relied on academic groups; several governments then created standing centres.","clock",[
 ("standing","Standing units","Permanent teams with data pipelines are ready when the crisis comes.",
  ["Data pipelines take years","Readiness saves lives","Institutional memory"],
  "CDC launched its Center for Forecasting and Outbreak Analytics on 19 April 2022.",
  "Standing units performing no better than ad hoc academic consortia.",
  "CDC (19 April 2022) Center for Forecasting and Outbreak Analytics launch."),
 ("adhoc","Ad hoc expertise","Academic consortia bring the best people when needed without costly bureaucracy.",
  ["Best experts are in academia","Standing units ossify","Cheaper"],
  NS,"Ad hoc consortia failing to deliver in time in a crisis.",
  KNONE),
 ],[R_EPI])
t("cat-prof","Open Policy Models","Should models used in public policy be published in full?",
 "Policy models — macroeconomic, epidemiological, fiscal — are sometimes published and sometimes kept internal.","folder",[
 ("publish","Publish them","Models that shape policy must be open to scrutiny and reuse.",
  ["Scrutiny catches errors","Trust needs transparency","Others can build on them"],
  "The Federal Reserve Board publishes its FRB/US macroeconomic model — equations, data and solver code — in EViews and Python packages.",
  "Published policy models being misused more than they are improved.",
  "Federal Reserve Board, FRB/US model public release (model code and documentation)."),
 ("internal","Keep them internal","Internal models need candour and flexibility; publication invites gaming and misreading.",
  ["Markets may game them","Draft models mislead","Staff need freedom"],
  NS,"Published models harming policy outcomes.",
  KNONE),
 ],[R_ECON,R_EPI])
t("cat-prof","Numeracy of Policymakers","Should policymakers be required to train in statistics and risk?",
 "Surveys of legislators show weak grasp of basic probability.","speaker",[
 ("train","Require training","Decision-makers who cannot read risk cannot use evidence.",
  ["Basic errors are common","Evidence needs interpreters","Training is cheap"],
  "In a 2011 Ipsos MORI survey for the Royal Statistical Society, 40% of 97 UK MPs correctly gave 25% as the probability of two heads in two coin tosses.",
  "Trained policymakers making no better use of evidence.",
  "Royal Statistical Society (2012; repeated 2022) surveys of MPs' statistical skills."),
 ("advisers","Advisers suffice","Ministers rely on expert advisers; mandated training is tokenism.",
  ["Advisers exist","Ministers lack time","Judgement matters more"],
  NS,"Advisory systems failing because politicians misread advice.",
  KNONE),
 ],[R_STAT])
assert len(T)==42, len(T)
