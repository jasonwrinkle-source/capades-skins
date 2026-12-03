# Praxicapades — research

Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; fast-moving figures carry a *[Revision: …]* tag and were re-verified at build time. Each pole carries a *Key results* line naming the papers, reports or rulings it rests on (research doc only, no JSON key); the least-certain citations were spot-checked online (see §6).

## §1 Domain framing

**Domain.** Applied mathematics in the broad sense: statistics and the standards of evidence, mathematical modelling for policy, numerical analysis and optimisation, the mathematics of AI and of AI for mathematics, mathematics in public institutions (census, elections, cryptography, finance, central banking, official statistics), and the profession, industry links and school curricula that carry mathematics into use.

**Meter.** *Conviction*: how firmly a holder stands for or against each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that statisticians, modellers, numerical analysts, operations researchers, cryptographers, central-bank and statistics-office staff, industrial mathematicians or educators actually hold and argue for. Theorems are not positions; how much to trust a method, which standard to adopt, and how institutions should use mathematics are.

**Stance of the skin.** Mathematics seen from the trial protocol, the forecast round, the solver, the census and the classroom: disputes are mapped evenly, without assuming that any school, method or institution is right.

**Boundaries with neighbouring skins.** Praxi owns applied mathematics and statistics as *methods and institutions*. Pure mathematics, proof, foundations and the human competition culture stay in Theori (Praxi's olympiad topic asks only what AI results mean for applied capability); simulation practice in physics — verification, HPC, ML surrogates for physical codes — stays in Simul (Praxi's numerics topics ask about proofs, precision and optimisation theory as such); measurement standards and reproducibility of physics experiments stay in Experi; materials and devices stay in Matter. Living systems (epidemiology beyond modelling practice) go to Bio, which comes next.

**Carried over from Matter.** Matter's only unheld pole, *Precaution* (Radiofrequency Exposure), is carried over as a general statistics question: *Weak Effects and Precaution* (§3.3), where The Environmental Risk Statistician holds *Precaution* at 85. Simul's *Unfit* (Climate Models for Policy) was again considered and not carried over; its nearest Praxi neighbours are *Communicating Model Uncertainty* and *Climate Stress Tests*.

**Central-holder spread.** As in Matter, no archetype is the central (80+) holder of more than 3 topics.

**Institutional archetypes.** Three, as requested: The National Statistics Office Methodologist, The Central-Bank Modelling Unit Head and The Industrial Mathematics Lead.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the papers, reports or rulings that back it, or saying plainly that no single key text was identified.

## §2 Topic rationale

### Statistics and Evidence

- **The Significance Threshold** (§3.1). The 0.05 line decides what gets published; reformers split between tightening it, retiring it and keeping it with context. Poles: Lower to 0.005 / Retire significance / Keep 0.05 with context

- **Bayesian or Frequentist** (§3.2). The two schools give different answers to what probability means and how evidence should be reported. Poles: Bayesian / Frequentist

- **Weak Effects and Precaution** (§3.3). Small, uncertain effects are where statistics and policy collide: acting early risks false alarms, waiting risks harm. Poles: Precaution / Evidence threshold

- **Causal Inference from Observational Data** (§3.4). Natural experiments, instruments and causal graphs promise causal answers without randomisation; sceptics recall famous reversals. Poles: Design-based methods are credible / Only randomisation settles it

- **Preregistration** (§3.5). Registering hypotheses and analyses in advance limits flexible analysis, at the cost of flexibility. Poles: Preregister confirmatory work / Keep it optional

- **Causes of the Replication Crisis** (§3.6). Low replication rates in several fields are agreed; whether better statistics or better incentives is the cure is not. Poles: Bad statistics / Bad incentives

- **Big Data or Probability Samples** (§3.7). Survey response rates are falling while administrative and digital data grow; statisticians dispute how far the latter can stand alone. Poles: Big data can replace surveys / Probability sampling still essential

### Modelling Practice

- **Simple or Complex Models** (§3.8). Parsimony is a modelling virtue, but forecasting competitions have increasingly rewarded complex learners. Poles: Keep models simple / Complexity earns its keep

- **Mechanistic or Data-Driven Models** (§3.9). Mechanistic models encode understanding; data-driven models predict well without it. Poles: Mechanism first / Let the data drive

- **Ensemble Forecasting** (§3.10). Combining forecasts is old advice; forecast hubs made it public-health practice. Poles: Use ensembles / Pick the best model

- **Communicating Model Uncertainty** (§3.11). Fan charts and probability ranges compete with named scenarios as the way to tell decision-makers what might happen. Poles: Probabilities / Scenarios

- **Agent-Based Models** (§3.12). Simulating many interacting agents captures heterogeneity and feedbacks but is hard to calibrate and audit. Poles: Worth it / Too opaque

- **Macroeconomic Models** (§3.13). Dynamic stochastic general-equilibrium models are the workhorses of central-bank analysis; the 2008 crisis and the 2021–22 inflation surge renewed criticism. Poles: Still useful / Failed the test

- **The Modeller's Responsibility** (§3.14). Models inform lockdowns, rates and budgets; whether the modeller answers for their use is contested. Poles: Accountable / A neutral tool

### Numerics and Optimisation

- **Convergence Proofs** (§3.15). Numerical analysis prizes proofs of stability and convergence; much modern practice runs on methods that work without them. Poles: Proof first / Empirical validation suffices

- **Low-Precision Arithmetic** (§3.16). AI hardware makes 16- and 8-bit arithmetic far faster than 64-bit; numerical analysts debate how far accuracy can follow. Poles: Embrace mixed precision / Keep double precision

- **Theory of Deep Learning** (§3.17). Deep networks work far better than classical theory predicts; mathematicians disagree whether that gap matters. Poles: Theory is needed / Empirics suffice

- **Quantum Optimisation** (§3.18). Quantum annealing and QAOA are marketed for logistics and finance; evidence of practical advantage is disputed. Poles: Credible prospect / Mostly hype

- **Differentiable Programming** (§3.19). Automatic differentiation lets whole simulations be optimised by gradients; critics point to chaos, discontinuities and cost. Poles: Make it differentiable / Know the limits

- **Exact or Heuristic Optimisation** (§3.20). Exact solvers give proven bounds; heuristics and learned methods give fast answers without them. Poles: Exact with guarantees / Heuristics are enough

- **Benchmark Culture** (§3.21). MIPLIB and similar libraries define success in computational optimisation. Poles: Benchmarks drive progress / Benchmarks overfit

### Mathematics and AI

- **AI at Olympiad Level** (§3.22). AI systems went from silver (2024) to gold (2025) to reported perfect scores (2026); what this means outside competitions is disputed. Poles: A real milestone / Contest skill, not research

- **Fairness Definitions** (§3.23). Impossibility theorems show common fairness criteria conflict when base rates differ. Poles: Make the trade-off explicit / Context, not formulas

- **Shapley-Value Explanations** (§3.24). SHAP is the most widely used explanation method; mathematicians and statisticians have found serious problems with it. Poles: Sound and useful / Often misleading

- **Benchmark Contamination** (§3.25). Maths benchmarks rank AI systems; who funds them and what leaks into training is contested. Poles: Serious problem / Manageable

- **Formal Guarantees for AI** (§3.26). Neural-network verification can prove properties of small networks; scaling it is hard. Poles: Guarantees needed / Impractical at scale

- **Conformal Prediction** (§3.27). Conformal methods give distribution-free coverage guarantees with few assumptions. Poles: Adopt by default / Useful but limited

- **Algorithms in Public Decisions** (§3.28). Algorithms set grades, benefits and risk scores; failures have triggered public reversals. Poles: Use them, with audits / Restrict them

### Mathematics in Public Life

- **Differential Privacy in the Census** (§3.29). The Census Bureau adopted formal differential privacy, adding calibrated noise; many data users objected. Poles: Worth it / Too costly to accuracy

- **Measuring Gerrymandering** (§3.30). Efficiency gaps and ensembles of simulated maps quantify partisan advantage; the US Supreme Court declined to adjudicate it. Poles: Maths can measure it / A political judgement

- **Voting Systems** (§3.31). Social-choice theory shows every method has flaws; reformers disagree on which flaws matter. Poles: Keep plurality / Ranked-choice (instant runoff) / Approval voting / Proportional representation

- **Post-Quantum Migration** (§3.32). Standards are out; quantum computers able to break RSA are not. The pace of migration is the dispute. Poles: Migrate now / Move carefully (hybrid first)

- **Financial Risk Models** (§3.33). Value-at-risk, expected shortfall and copulas underpin bank capital; critics blame them for crises. Poles: Safer with models / Models create danger

- **Climate Stress Tests** (§3.34). Climate scenario analysis spread through central banks via the NGFS; US agencies withdrew in 2025. Poles: Yes, within mandate / Mandate overreach

- **Independence of Official Statistics** (§3.35). Trust in numbers rests on independence; governments fund and appoint statisticians. Poles: Professional independence / Ministerial accountability

### Profession, Industry and Education

- **Industrial Study Groups** (§3.36). Study groups bring company problems to a room of mathematicians for a week. Poles: Valuable / Too superficial

- **Statistics Before Calculus** (§3.37). Reformers argue data literacy matters more for most students; others fear it diverts students from STEM. Poles: Statistics and data first / Keep the calculus track

- **Data Science and Statistics** (§3.38). Data-science programmes and jobs have grown fast, often outside statistics departments. Poles: Welcome it / A dilution

- **Research Impact Assessment** (§3.39). UK assessment rewards documented real-world impact; critics say it distorts research choices. Poles: Valuable / Distorting

- **Standing Modelling Units** (§3.40). Pandemic modelling relied on academic groups; several governments then created standing centres. Poles: Standing units / Ad hoc expertise

- **Open Policy Models** (§3.41). Policy models — macroeconomic, epidemiological, fiscal — are sometimes published and sometimes kept internal. Poles: Publish them / Keep them internal

- **Numeracy of Policymakers** (§3.42). Surveys of legislators show weak grasp of basic probability. Poles: Require training / Advisers suffice


## §3 Reasons and statistics backing each position

### §3.1 The Significance Threshold

- **Lower to 0.005.** 0.05 gives weak evidence against the null; A stricter bar cuts false positives; Easy to adopt. *Stat:* Benjamin and 71 co-authors (2018) proposed changing the default threshold for claims of new discoveries from 0.05 to 0.005. *Move:* Evidence that a 0.005 rule raised false negatives or p-hacking more than it cut false positives. *Key results:* Benjamin et al. (2018, *Nat. Hum. Behav.* 2, 6) 'Redefine statistical significance'.

- **Retire significance.** Thresholds invite p-hacking; 'Non-significant' is misread as 'no effect'; Decisions need costs, not cut-offs. *Stat:* Amrhein, Greenland and McShane's call to retire statistical significance (Nature, 2019) gathered more than 800 signatories. *Move:* Journals that dropped thresholds showing worse replication than those that kept them. *Key results:* Wasserstein & Lazar (2016, *Am. Stat.* 70, 129) ASA statement on p-values; Amrhein et al. (2019, *Nature* 567, 305).

- **Keep 0.05 with context.** Tests control error rates; A shared convention aids review; Misuse is a training problem. *Stat:* The ASA President's Task Force (2021) stated that p-values and significance tests, properly applied and interpreted, increase the rigour of conclusions. *Move:* Large-scale evidence that context-rich reporting of 0.05 tests did not reduce misinterpretation. *Key results:* Benjamini et al. (2021, *Ann. Appl. Stat.* 15, 1084) ASA President's Task Force statement; Lakens et al. (2018, *Nat. Hum. Behav.* 2, 168) 'Justify your alpha'.

### §3.2 Bayesian or Frequentist

- **Bayesian.** Posteriors answer the user's question; Priors make assumptions explicit; Hierarchical models pool information. *Stat:* No reliable statistic found. *Move:* Repeated cases where Bayesian analyses with defensible priors misled where frequentist ones did not. *Key results:* Gelman et al. (2013) *Bayesian Data Analysis* (3rd ed.); US FDA (2010) *Guidance on the Use of Bayesian Statistics in Medical Device Clinical Trials*.

- **Frequentist.** Error control does not depend on priors; Regulators need fixed operating characteristics; Severe testing guards against self-deception. *Stat:* No reliable statistic found. *Move:* Frequentist guarantees failing to protect decisions in settings where Bayesian methods did. *Key results:* Neyman & Pearson (1933, *Phil. Trans. R. Soc. A* 231, 289); Mayo (2018) *Statistical Inference as Severe Testing*.

### §3.3 Weak Effects and Precaution

- **Precaution.** Absence of evidence is not evidence of absence; Some harms cannot be undone; Power to detect small effects is often low. *Stat:* Principle 15 of the Rio Declaration (1992): where there are threats of serious or irreversible damage, lack of full scientific certainty shall not be used as a reason for postponing cost-effective measures. *Move:* A record of precautionary restrictions whose costs clearly exceeded the harms later found. *Key results:* UN Rio Declaration (1992) Principle 15; European Commission (2000) COM(2000) 1 *Communication on the precautionary principle*; Taleb et al. (2014, arXiv:1410.5787) 'The precautionary principle'.

- **Evidence threshold.** Most weak signals do not replicate; Precaution has costs of its own; Hazard is not risk. *Stat:* IARC classed glyphosate as 'probably carcinogenic' (Group 2A, March 2015); EFSA (July 2023) found it unlikely to be carcinogenic and the EU renewed its approval to 15 December 2033. *Move:* A weak, non-replicated signal that later proved to be a serious harm regulators could have prevented. *Key results:* Sunstein (2005) *Laws of Fear: Beyond the Precautionary Principle*; EFSA (2023, *EFSA J.* 21, e08164) glyphosate peer review.

### §3.4 Causal Inference from Observational Data

- **Design-based methods are credible.** Many questions cannot be randomised; Assumptions can be stated and tested; Methods have matured. *Stat:* The 2021 economics Nobel went to Card, and to Angrist and Imbens, for natural experiments and methods for drawing causal conclusions from them. *Move:* Systematic failure of design-based estimates to match randomised benchmarks. *Key results:* Angrist & Imbens (1994, *Econometrica* 62, 467) local average treatment effects; Pearl (2009) *Causality* (2nd ed.); Hernán & Robins (2020) *Causal Inference: What If*.

- **Only randomisation settles it.** Confounding is unobservable; Observational findings have reversed; Assumptions are untestable in the end. *Stat:* Observational studies suggested hormone therapy protected the heart; the Women's Health Initiative trial (2002) found increased coronary risk (hazard ratio 1.29, nominal 95% CI 1.02–1.63). *Move:* Observational causal estimates that reliably matched later randomised trials across fields. *Key results:* Writing Group for the WHI Investigators (2002, *JAMA* 288, 321); Ioannidis (2005, *JAMA* 294, 218) contradicted clinical research.

### §3.5 Preregistration

- **Preregister confirmatory work.** Stops outcome switching; Distinguishes confirmation from exploration; Registered Reports beat publication bias. *Stat:* In large NHLBI trials, 57% (17/30) published before 2000 reported benefit versus 8% (2/25) after mandatory ClinicalTrials.gov registration; more than 300 journals now offer Registered Reports. *Move:* Preregistered literatures replicating no better than unregistered ones. *Key results:* Kaplan & Irvin (2015, *PLoS ONE* 10, e0132382); Nosek et al. (2018, *PNAS* 115, 2600) 'The preregistration revolution'; Chambers (2013, *Cortex* 49, 609) Registered Reports.

- **Keep it optional.** Plans are often vague or ignored; Exploration is where discovery happens; Bureaucracy is no substitute for theory. *Stat:* No reliable statistic found. *Move:* Evidence that optional preregistration left major biases untouched. *Key results:* Szollosi et al. (2020, *Trends Cogn. Sci.* 24, 94) 'Is preregistration worthwhile?'.

### §3.6 Causes of the Replication Crisis

- **Bad statistics.** Researcher degrees of freedom inflate false positives; Low power exaggerates effects; Methods reform is actionable. *Stat:* In the Open Science Collaboration's project (2015), 97% of 100 original psychology studies were significant but only 36% of replications; replication effects were about half as large. *Move:* Fields with sound statistical practice failing to replicate just as often. *Key results:* Simmons, Nelson & Simonsohn (2011, *Psychol. Sci.* 22, 1359); Gelman & Loken (2014, *Am. Sci.* 102, 460); Open Science Collaboration (2015, *Science* 349, aac4716).

- **Bad incentives.** Careers reward positive results; Bad methods spread by selection; Training alone has not fixed it. *Stat:* No reliable statistic found. *Move:* Methods reform succeeding without any change to incentives. *Key results:* Smaldino & McElreath (2016, *R. Soc. Open Sci.* 3, 160384) 'The natural selection of bad science'.

### §3.7 Big Data or Probability Samples

- **Big data can replace surveys.** Response rates keep falling; Digital data are timely; Models can correct selection. *Stat:* The US Current Population Survey household response rate was 64.7% in October 2026, after a series low of 63.9% in March 2026 and 64.0% in November 2025. [Revision: BLS series LNU09300000, October 2026.] *Move:* Big-data estimates diverging badly from benchmarks after model correction. *Key results:* Citro (2014, *Survey Methodology* 40, 137) multiple data sources for estimates; Cavallo & Rigobon (2016, *J. Econ. Perspect.* 30, 151) Billion Prices Project.

- **Probability sampling still essential.** Bias does not shrink with n; Big data hide who is missing; Surveys calibrate other sources. *Stat:* Delphi–Facebook's survey of about 250,000 people a week overestimated US first-dose vaccine uptake by 17 points (May 2021); its bias-adjusted effective sample size fell below 10. *Move:* Large non-probability data sets matching probability surveys across many outcomes. *Key results:* Meng (2018, *Ann. Appl. Stat.* 12, 685) 'Statistical paradises and paradoxes in big data'; Bradley et al. (2021, *Nature* 600, 695).

### §3.8 Simple or Complex Models

- **Keep models simple.** Fewer assumptions to fail; Users can check them; Simple methods won earlier forecasting competitions. *Stat:* No reliable statistic found. *Move:* Complex models beating simple ones consistently out of sample in many domains. *Key results:* Box (1976, *JASA* 71, 791) 'Science and statistics'; Makridakis & Hibon (2000, *Int. J. Forecast.* 16, 451) M3 competition.

- **Complexity earns its keep.** Data are abundant; Regularisation controls overfitting; Recent competitions favour complex learners. *Stat:* In the M5 forecasting competition (2020) all top-50 entries beat the best statistical benchmark by more than 14%; the winner used an ensemble of 220 LightGBM models. *Move:* Simple benchmarks regaining the lead in new large-scale competitions. *Key results:* Makridakis, Spiliotis & Assimakopoulos (2022, *Int. J. Forecast.* 38, 1346) M5 accuracy competition.

### §3.9 Mechanistic or Data-Driven Models

- **Mechanism first.** Mechanisms extrapolate; Parameters mean something; Understanding is the goal. *Stat:* No reliable statistic found. *Move:* Purely data-driven models extrapolating reliably beyond their training regime. *Key results:* May (2004, *Science* 303, 790) 'Uses and abuses of mathematics in biology'.

- **Let the data drive.** Mechanisms are often unknown; Flexible models predict better; Data volumes now allow it. *Stat:* No reliable statistic found. *Move:* Mechanistic models matching flexible learners on predictive accuracy. *Key results:* Breiman (2001, *Stat. Sci.* 16, 199) 'Statistical modeling: the two cultures'.

### §3.10 Ensemble Forecasting

- **Use ensembles.** Errors partly cancel; No single model is best every week; Ensembles are harder to game. *Stat:* In the US COVID-19 Forecast Hub (April 2020 – October 2021), the ensemble of up to 28 models was the most accurate, with 39% less probabilistic error than the baseline. *Move:* A single model consistently beating the ensemble over many seasons. *Key results:* Bates & Granger (1969, *Oper. Res. Q.* 20, 451) combination of forecasts; Cramer et al. (2022, *PNAS* 119, e2113561119).

- **Pick the best model.** Ensembles hide mechanisms; Averaging can mix incompatible models; Accountability needs an author. *Stat:* No reliable statistic found. *Move:* Decision-makers using single-model forecasts making measurably better decisions. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.11 Communicating Model Uncertainty

- **Probabilities.** Scenarios hide likelihood; Probabilities can be scored; Users can handle ranges. *Stat:* No reliable statistic found. *Move:* Evidence that probabilistic forecasts were systematically misunderstood where scenarios were not. *Key results:* Britton, Fisher & Whitley (1998, *Bank of England Q. Bull.* 38, 30) the inflation-report fan chart; Spiegelhalter (2017, *Annu. Rev. Stat. Appl.* 4, 31) risk and uncertainty communication.

- **Scenarios.** Deep uncertainty defies probabilities; Scenarios show mechanisms; Fan charts invite false precision. *Stat:* Bernanke's review of Bank of England forecasting (April 2024) recommended alternative scenarios alongside the central forecast and dropping fan charts. *Move:* Scenario-led communication producing worse decisions than probability ranges. *Key results:* Bernanke (2024) *Forecasting for monetary policy making and communication at the Bank of England: a review*.

### §3.12 Agent-Based Models

- **Worth it.** Captures heterogeneity; Shows emergent crises; Policy experiments are cheap. *Stat:* No reliable statistic found. *Move:* Agent-based models failing to beat simpler models where both were tested. *Key results:* Baptista et al. (2016) Bank of England Staff Working Paper 619, agent-based model of the UK housing market.

- **Too opaque.** Hard to calibrate; Results hard to reproduce; Assumptions buried in code. *Stat:* No reliable statistic found. *Move:* A standard validation protocol that agent-based policy models routinely pass. *Key results:* Grimm et al. (2006, *Ecol. Model.* 198, 115) ODD protocol (written to address the opacity problem).

### §3.13 Macroeconomic Models

- **Still useful.** Internally consistent; Allow counterfactual policy; Have absorbed finance and frictions. *Stat:* No reliable statistic found. *Move:* Central banks abandoning structural models for better-performing alternatives. *Key results:* Smets & Wouters (2007, *Am. Econ. Rev.* 97, 586); Christiano, Eichenbaum & Trabandt (2018, *J. Econ. Perspect.* 32, 113) 'On DSGE models'.

- **Failed the test.** Missed 2008; Missed 2021–22 inflation; Assumptions chosen for tractability. *Stat:* Eurosystem staff projected 3.2% euro-area HICP inflation for 2022 (December 2021); the outturn was 8.4%, largely due to unforeseen energy and food shocks. *Move:* A structural model that forecast the 2021–22 surge in real time. *Key results:* Romer (2016) 'The trouble with macroeconomics'; Blanchard (2018, *Oxf. Rev. Econ. Policy* 34, 43) 'On the future of macroeconomic models'.

### §3.14 The Modeller's Responsibility

- **Accountable.** Models shape real decisions; Modellers know the limits best; Trust needs ownership. *Stat:* No reliable statistic found. *Move:* Accountability rules driving skilled modellers out of public work. *Key results:* Saltelli et al. (2020, *Nature* 582, 482) 'Five ways to ensure that models serve society: a manifesto'.

- **A neutral tool.** Decisions weigh more than models; Blame deters advice; Roles should be separate. *Stat:* No reliable statistic found. *Move:* Cases where neutral-tool framing clearly led to harmful misuse. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.15 Convergence Proofs

- **Proof first.** Stability is not obvious; Proofs reveal failure modes; Practice confirms theory. *Stat:* No reliable statistic found. *Move:* Methods without proofs proving as reliable as proven ones over decades. *Key results:* Lax & Richtmyer (1956, *Commun. Pure Appl. Math.* 9, 267) equivalence theorem; Trefethen & Bau (1997) *Numerical Linear Algebra*.

- **Empirical validation suffices.** Proofs often need unrealistic assumptions; Testing reveals real failures; Practice moves faster. *Stat:* No reliable statistic found. *Move:* High-profile failures of well-tested but unproven methods. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.16 Low-Precision Arithmetic

- **Embrace mixed precision.** Hardware rewards it; Refinement restores accuracy; Energy savings are large. *Stat:* On the November 2026 HPL-MxP list El Capitan reaches 16.680 Eflop/s in mixed precision against 1.809 Eflop/s in double-precision HPL (9.2×); the TOP500 No. 1, LineShine, reaches 7.922 Eflop/s mixed against 2.198 Eflop/s HPL. [Revision: hpl-mxp.org results, November 2026.] *Move:* Mixed-precision results in production codes failing accuracy checks. *Key results:* Higham & Mary (2022, *Acta Numer.* 31, 347) mixed precision algorithms; Haidar et al. (2018, SC18) tensor-core iterative refinement.

- **Keep double precision.** Ill-conditioned problems lose accuracy; Errors are silent; Verification is harder. *Stat:* No reliable statistic found. *Move:* Widespread low-precision use without accuracy incidents. *Key results:* Higham (2002) *Accuracy and Stability of Numerical Algorithms* (2nd ed.).

### §3.17 Theory of Deep Learning

- **Theory is needed.** Classical theory fails to explain generalisation; Failures are unpredictable; Theory guides design. *Stat:* No reliable statistic found. *Move:* Deep-learning systems used reliably in science without theoretical guarantees. *Key results:* Zhang et al. (2017, ICLR) 'Understanding deep learning requires rethinking generalization'; Belkin et al. (2019, *PNAS* 116, 15849) double descent.

- **Empirics suffice.** Empirical regularities are strong; Theory lags practice; Engineering fields often run ahead of theory. *Stat:* No reliable statistic found. *Move:* A theory that predicted deep-learning behaviour empirics had missed. *Key results:* Kaplan et al. (2020, arXiv:2001.08361) scaling laws; Sutton (2019) 'The bitter lesson'.

### §3.18 Quantum Optimisation

- **Credible prospect.** Hardware is scaling; Some speedups are proven in theory; Industry is investing. *Stat:* No reliable statistic found. *Move:* Rigorous benchmarks showing no advantage even on future hardware. *Key results:* Farhi, Goldstone & Gutmann (2014, arXiv:1411.4028) QAOA.

- **Mostly hype.** Classical solvers keep improving; Benchmarks are often weak; Quadratic speedups are eaten by overheads. *Stat:* A 2024 review by leading groups (Abbas et al.) found no established practical quantum advantage in optimisation and called for benchmarking against the best classical methods. *Move:* A practical optimisation problem solved faster on quantum hardware than the best classical solver. *Key results:* Abbas et al. (2024, *Nat. Rev. Phys.* 6, 718) 'Challenges and opportunities in quantum optimization'.

### §3.19 Differentiable Programming

- **Make it differentiable.** Gradients are cheap with AD; Unifies inference and design; Tools are mature. *Stat:* No reliable statistic found. *Move:* Differentiable rewrites failing to deliver gains over adjoint codes. *Key results:* Baydin et al. (2018, *J. Mach. Learn. Res.* 18, 153) automatic differentiation survey.

- **Know the limits.** Chaos makes gradients explode; Discontinuities break AD; Rewrites cost years. *Stat:* No reliable statistic found. *Move:* Reliable gradient-based optimisation of chaotic simulations. *Key results:* Metz et al. (2021, arXiv:2111.05803) 'Gradients are not all you need'.

### §3.20 Exact or Heuristic Optimisation

- **Exact with guarantees.** Bounds measure quality; Solvers improve fast; Auditable. *Stat:* MILP solvers improved about 50× algorithmically from 2001 to 2020 (about 1,000× with hardware); 149 of 240 MIPLIB 2017 benchmark instances unsolved by 2001 solvers in a day were solved by modern ones. *Move:* Heuristics matching exact solvers on quality with no loss of trust. *Key results:* Koch et al. (2022, *EURO J. Comput. Optim.* 10, 100031); Gleixner et al. (2021, *Math. Program. Comput.* 13, 443) MIPLIB 2017.

- **Heuristics are enough.** Real data are noisy; Speed matters; Learned heuristics adapt. *Stat:* No reliable statistic found. *Move:* Heuristic solutions causing large hidden losses. *Key results:* Bengio, Lodi & Prouvost (2021, *Eur. J. Oper. Res.* 290, 405) machine learning for combinatorial optimisation.

### §3.21 Benchmark Culture

- **Benchmarks drive progress.** Fair comparison; Progress is measurable; Exposes weak claims. *Stat:* MIPLIB 2017 has a 1,065-instance collection and a 240-instance benchmark set selected by a data-driven, diversity-balanced procedure. *Move:* Evidence that benchmark gains did not transfer to industrial problems. *Key results:* Dolan & Moré (2002, *Math. Program.* 91, 201) performance profiles; Gleixner et al. (2021, *Math. Program. Comput.* 13, 443).

- **Benchmarks overfit.** Tuning to instances; Competitive testing distorts science; Industrial problems differ. *Stat:* No reliable statistic found. *Move:* Benchmark-tuned methods performing as well on fresh industrial instances. *Key results:* Hooker (1995, *J. Heuristics* 1, 33) 'Testing heuristics: we have it all wrong'.

### §3.22 AI at Olympiad Level

- **A real milestone.** End-to-end natural-language proofs; Graded by the same rubric as students; Rapid year-on-year gains. *Stat:* At IMO 2025 Google DeepMind's Gemini Deep Think scored 35/42 (gold), officially graded by IMO coordinators; OpenAI reported 35/42 graded by former medallists. At IMO 2026 (Shanghai, gold cut-off 29) Xiaohongshu's dots-note-3.0 and Huawei's Celia each announced 42/42 under organiser grading; seven of 666 human contestants also scored 42. [Revision: DeepMind blog 21 Jul 2025; company announcements July 2026 — no IMO statement on the 2026 AI results was found.] *Move:* Olympiad-level systems failing to contribute to research or applied problems. *Key results:* Trinh et al. (2024, *Nature* 625, 476) AlphaGeometry; Google DeepMind (21 July 2025) Gemini Deep Think IMO announcement.

- **Contest skill, not research.** Problems are designed to be solvable; Modelling needs problem formulation; No compute or method disclosure. *Stat:* No reliable statistic found. *Move:* Olympiad-level systems routinely solving open applied problems. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.23 Fairness Definitions

- **Make the trade-off explicit.** Impossibility results are proven; Explicit choice is accountable; Measurement enables audit. *Stat:* ProPublica (2016) found COMPAS falsely flagged 45% of Black versus 23% of white defendants who did not reoffend, while the tool was similarly calibrated across groups. *Move:* A criterion satisfying all fairness definitions at once with unequal base rates. *Key results:* Kleinberg, Mullainathan & Raghavan (2017, ITCS) inherent trade-offs; Chouldechova (2017, *Big Data* 5, 153).

- **Context, not formulas.** Formal criteria miss context; Law and values decide; Abstraction traps. *Stat:* No reliable statistic found. *Move:* Formal fairness criteria resolving a real dispute to all parties' satisfaction. *Key results:* Selbst et al. (2019, FAT*) 'Fairness and abstraction in sociotechnical systems'.

### §3.24 Shapley-Value Explanations

- **Sound and useful.** Axiomatic foundation; Model-agnostic; Widely implemented. *Stat:* No reliable statistic found. *Move:* Shapley attributions repeatedly misleading users in controlled studies. *Key results:* Lundberg & Lee (2017, NeurIPS) 'A unified approach to interpreting model predictions'.

- **Often misleading.** Correlated features break attributions; Interventional values leave the data; Axioms do not match explanation needs. *Stat:* No reliable statistic found. *Move:* Shapley attributions remaining stable under the choices critics identify. *Key results:* Kumar et al. (2020, ICML) 'Problems with Shapley-value-based explanations as feature importance measures'.

### §3.25 Benchmark Contamination

- **Serious problem.** Training data include test items; Sponsors may see problems; Scores drive investment. *Stat:* Epoch AI disclosed in January 2025 that OpenAI had commissioned and owned 300 FrontierMath problems and had access to 250 of them with solutions (a 50-problem holdout was withheld); Epoch later measured released o3 at about 10% versus OpenAI's earlier 25%+ claim. *Move:* Contamination audits finding negligible effects on headline scores. *Key results:* Glazer et al. (2024, arXiv:2411.04872) FrontierMath; Epoch AI (January 2025) clarification on FrontierMath funding.

- **Manageable.** Holdout sets exist; Live contests are uncontaminated; Disclosure norms are improving. *Stat:* No reliable statistic found. *Move:* Holdout and live evaluations showing large contamination gaps. *Key results:* White et al. (2024, arXiv:2406.19314) LiveBench contamination-limited benchmark.

### §3.26 Formal Guarantees for AI

- **Guarantees needed.** Tests cannot cover inputs; Aviation already demands assurance; Verification tools exist. *Stat:* Reluplex (2017) verified properties of ACAS Xu collision-avoidance networks with 300 ReLU nodes and showed the verification problem is NP-complete. *Move:* Verified systems failing as often as tested ones. *Key results:* Katz et al. (2017, CAV) Reluplex; the international Verification of Neural Networks Competition (VNN-COMP, since 2020).

- **Impractical at scale.** NP-hard in general; Specifications are unclear; Large models change fast. *Stat:* No reliable statistic found. *Move:* Verification scaling to production-size models. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.27 Conformal Prediction

- **Adopt by default.** Distribution-free guarantee; Wraps any model; Cheap to compute. *Stat:* No reliable statistic found. *Move:* Conformal intervals misleading users in deployed systems. *Key results:* Vovk, Gammerman & Shafer (2005) *Algorithmic Learning in a Random World*; Angelopoulos & Bates (2023, *Found. Trends Mach. Learn.* 16, 494).

- **Useful but limited.** Coverage is only marginal; Exchangeability fails under shift; Conditional coverage is impossible in general. *Stat:* No reliable statistic found. *Move:* Conformal methods delivering reliable conditional coverage in practice. *Key results:* Barber et al. (2021, *Inf. Inference* 10, 455) limits of distribution-free conditional predictive inference.

### §3.28 Algorithms in Public Decisions

- **Use them, with audits.** Humans are inconsistent; Audits catch bias; Transparency standards exist. *Stat:* The UK Central Digital and Data Office launched the Algorithmic Transparency Recording Standard for public-sector algorithmic tools on 29 November 2021. *Move:* Audited algorithms producing failures audits did not catch. *Key results:* UK Algorithmic Transparency Recording Standard (Central Digital and Data Office, 2021).

- **Restrict them.** Models fit groups not people; Errors fall on the vulnerable; Appeals are hard. *Stat:* England's 2020 exam-grading algorithm lowered 39.1% of teacher-assessed A-level grades; Ofqual reversed it on 17 August 2020. *Move:* A record of algorithmic individual decisions with fewer errors and complaints than human ones. *Key results:* Ofqual (2020) *Awarding GCSE, AS, A level, advanced extension awards and extended project qualifications in summer 2020: interim report*.

### §3.29 Differential Privacy in the Census

- **Worth it.** Reconstruction attacks are real; Guarantees are provable; Noise is transparent. *Stat:* The Bureau set a privacy-loss budget of ε = 17.14 for the persons file and ε = 2.47 for housing units (total 19.61) for the 2020 redistricting data (June 2021). *Move:* Evidence that pre-2020 methods would have resisted reconstruction. *Key results:* Dwork et al. (2006, TCC) differential privacy; Abowd et al. (2022, *Harvard Data Sci. Rev.* Special Issue 2) TopDown algorithm.

- **Too costly to accuracy.** Small groups lose accuracy; Users lost trusted data; Disclosure risk was overstated. *Stat:* More than 4,000 researchers signed a 2018 petition against the plan; Kenny et al. (2021) found the noise could undercount mixed-race and mixed-partisan precincts. *Move:* Census data users reporting no material harm from the noise. *Key results:* Ruggles (2024, *J. Econ. Perspect.* 38(2), 201) 'When privacy protection goes wrong'; Kenny et al. (2021, *Sci. Adv.* 7, eabk3283).

### §3.30 Measuring Gerrymandering

- **Maths can measure it.** Ensembles give a neutral baseline; Metrics are transparent; State courts use them. *Stat:* No reliable statistic found. *Move:* Ensemble methods failing to distinguish gerrymanders from natural geography. *Key results:* Stephanopoulos & McGhee (2015, *U. Chi. L. Rev.* 82, 831) efficiency gap; DeFord, Duchin & Solomon (2021, *Harvard Data Sci. Rev.* 3(1)) recombination.

- **A political judgement.** Metrics disagree; Geography complicates baselines; Democratic choices, not formulas. *Stat:* In Rucho v. Common Cause (27 June 2019, 5–4) the US Supreme Court held partisan-gerrymandering claims non-justiciable in federal courts. *Move:* A metric adopted widely without contested results. *Key results:* *Rucho v. Common Cause*, 588 U.S. 684 (2019).

### §3.31 Voting Systems

- **Keep plurality.** Easy to count and audit; Voters understand it; Reforms confuse. *Stat:* By September 2026, 19 US states had banned ranked-choice voting (Indiana and Ohio in 2026; six states in 2025), while Virginia (SB 176, 2026) became the first state since 2023 to authorise it. [Revision: Ballotpedia News, 1 Sep 2026.] *Move:* Voters reporting more confidence under alternative methods. *Key results:* Duverger (1954) *Political Parties*.

- **Ranked-choice.** Removes spoiler effect; Majority winner after transfers; Used in Australia for a century. *Stat:* Maine became the first US state to use ranked-choice voting (2018); Alaskans rejected repealing it in November 2024 by 50.12% to 49.88%. *Move:* Instant-runoff elections regularly producing non-monotonic or Condorcet-violating results. *Key results:* Arrow (1951) *Social Choice and Individual Values*; Gibbard (1973, *Econometrica* 41, 587) manipulability.

- **Approval voting.** Simple ballot; Monotone; Favours consensus candidates. *Stat:* Fargo, North Dakota became the first US city to adopt approval voting (2018), followed by St. Louis (2020). *Move:* Approval voting producing strategic bullet-voting that undoes its benefits. *Key results:* Brams & Fishburn (1978, *Am. Polit. Sci. Rev.* 72, 831) approval voting.

- **Proportional representation.** Seats match votes; Minorities represented; Fewer wasted votes. *Stat:* No reliable statistic found. *Move:* Proportional systems producing persistently worse governance. *Key results:* Lijphart (2012) *Patterns of Democracy* (2nd ed.).

### §3.32 Post-Quantum Migration

- **Migrate now.** Harvest-now attacks; Migration takes a decade; Standards are final. *Stat:* NIST approved FIPS 203 (ML-KEM), 204 (ML-DSA) and 205 (SLH-DSA) on 13 August 2024 and selected HQC as a backup KEM on 11 March 2025 (final standard expected 2027); NIST IR 8547 (draft) deprecates 112-bit RSA and elliptic-curve schemes after 2030 and disallows them after 2035. [Revision: NIST, Aug 2024 – Mar 2025.] *Move:* Credible evidence that cryptographically relevant quantum computers are many decades away. *Key results:* Shor (1997, *SIAM J. Comput.* 26, 1484); Gidney (2025, arXiv:2505.15917) RSA-2048 with fewer than a million noisy qubits.

- **Move carefully.** Candidates have been broken; Implementations are immature; Hybrids hedge both risks. *Stat:* Two post-quantum candidates fell to classical attacks in 2022: SIKE's level-1 key was recovered in about 10 minutes on one core, and Rainbow's in about 53 hours on a laptop. *Move:* Standardised schemes withstanding a decade of cryptanalysis unscathed. *Key results:* Castryck & Decru (2023, Eurocrypt) key recovery on SIDH; Beullens (2022, Crypto) 'Breaking Rainbow takes a weekend on a laptop'.

### §3.33 Financial Risk Models

- **Safer with models.** Measures can be backtested; Expected shortfall fixes VaR's flaws; Alternatives are guesswork. *Stat:* Basel's FRTB replaces 99% VaR with Expected Shortfall at 97.5%; the EU applies FRTB from 1 January 2027 with temporary adjustments, while the US Basel III endgame was re-proposed in March 2026 with no set start date. [Revision: European Commission, 8 Jun 2026.] *Move:* Model-based capital failing to rise ahead of the next crisis. *Key results:* Artzner et al. (1999, *Math. Finance* 9, 203) coherent risk measures; Basel Committee (2019) *Minimum capital requirements for market risk*.

- **Models create danger.** Tails are underestimated; Models herd; Correlation breaks in crises. *Stat:* Li's Gaussian-copula default-correlation model (2000) became standard for pricing CDOs and was widely blamed for underestimating joint defaults in 2007–08. *Move:* Model-based regimes coping well with a severe tail event. *Key results:* Li (2000, *J. Fixed Income* 9(4), 43); MacKenzie & Spears (2014, *Soc. Stud. Sci.* 44, 393); Taleb (2007) *The Black Swan*.

### §3.34 Climate Stress Tests

- **Yes, within mandate.** Physical and transition risks hit balance sheets; Scenarios reveal data gaps; Supervisors need foresight. *Stat:* The NGFS had 147 members and 23 observers at the end of 2025; five US federal agencies, starting with the Federal Reserve Board on 17 January 2025, left during 2025. [Revision: NGFS Annual Report 2025, published September 2026.] *Move:* Scenario exercises revealing no material financial risk over many rounds. *Key results:* NGFS climate scenarios (Phase V, 2024); Federal Reserve (May 2024) pilot Climate Scenario Analysis summary.

- **Mandate overreach.** Horizons far exceed models; Uncertainty is deep; Central banks should stay narrow. *Stat:* The Federal Reserve Board left the NGFS on 17 January 2025, saying its work had broadened beyond the Board's statutory mandate; its 2023 pilot exercise with six large banks was exploratory and carried no capital consequences. *Move:* Climate scenario results changing supervisory decisions for the better. *Key results:* Federal Reserve Board press release (17 January 2025).

### §3.35 Independence of Official Statistics

- **Professional independence.** Trust requires independence; Political interference corrupts data; International principles require it. *Stat:* The UN General Assembly endorsed the Fundamental Principles of Official Statistics (resolution 68/261, 29 January 2014); the US BLS commissioner was dismissed on 1 August 2025 after a weak jobs report, drawing ASA and ISI statements of concern. *Move:* Politically directed statistics offices maintaining public trust. *Key results:* UN General Assembly resolution 68/261 (2014); ISI (2025) statement on the dismissal of the BLS Commissioner.

- **Ministerial accountability.** Democratic accountability; Priorities need political choice; Independence can shield errors. *Stat:* No reliable statistic found. *Move:* Ministerial control improving the quality of official statistics. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.36 Industrial Study Groups

- **Valuable.** Fresh eyes solve problems; Builds industry links; Trains students. *Stat:* European Study Groups with Industry began in Oxford in 1968 and the format has spread worldwide. *Move:* Companies reporting little lasting value from study groups. *Key results:* Oxford Mathematical Institute, Study Groups with Industry; ECMI ESGI handbook (2018).

- **Too superficial.** Problems are rarely finished; Follow-up is thin; Firms need sustained work. *Stat:* No reliable statistic found. *Move:* Study-group problems routinely leading to deployed solutions. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.37 Statistics Before Calculus

- **Statistics and data first.** Data literacy is universal; Engages more students; Reflects modern work. *Stat:* No reliable statistic found. *Move:* Data-science pathways leaving students less prepared for quantitative degrees. *Key results:* Bargagliotti et al. (2020) *GAISE II: Pre-K–12 Guidelines for Assessment and Instruction in Statistics Education* (ASA/NCTM).

- **Keep the calculus track.** Prerequisite for STEM; Alternatives can track students; Statistics needs algebra. *Stat:* California's State Board adopted its Mathematics Framework in July 2023 after removing a proposed data-science alternative to Algebra II; UC faculty then ruled data-science courses no longer validate Algebra II. *Move:* Students on data-science pathways succeeding equally in STEM majors. *Key results:* California State Board of Education (2023) *Mathematics Framework*; UC BOARS (July 2023) decision on data-science courses.

### §3.38 Data Science and Statistics

- **Welcome it.** Wider reach; Computation joins inference; More students. *Stat:* No reliable statistic found. *Move:* Statistics losing influence as data science grows. *Key results:* Donoho (2017, *J. Comput. Graph. Stat.* 26, 745) '50 years of data science'.

- **A dilution.** Inference gets lost; Design is ignored; Hype over rigour. *Stat:* No reliable statistic found. *Move:* Data-science graduates matching statisticians on inference. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.39 Research Impact Assessment

- **Valuable.** Values applied work; Accountability for funding; Highlights industry links. *Stat:* Engagement and impact will carry 25% of the weighting in the UK's REF 2029, as impact did in REF 2021. *Move:* Impact cases showing little relation to real-world benefit. *Key results:* REF 2029 (November 2026) *Next steps on REF 2029* overview.

- **Distorting.** Favours short-term work; Rewards storytelling; Burdensome. *Stat:* No reliable statistic found. *Move:* Impact assessment shifting no research choices. *Key results:* Wilsdon et al. (2015) *The Metric Tide*; Stern (2016) *Building on Success and Learning from Experience* (REF review).

### §3.40 Standing Modelling Units

- **Standing units.** Data pipelines take years; Readiness saves lives; Institutional memory. *Stat:* CDC launched its Center for Forecasting and Outbreak Analytics on 19 April 2022. *Move:* Standing units performing no better than ad hoc academic consortia. *Key results:* CDC (19 April 2022) Center for Forecasting and Outbreak Analytics launch.

- **Ad hoc expertise.** Best experts are in academia; Standing units ossify; Cheaper. *Stat:* No reliable statistic found. *Move:* Ad hoc consortia failing to deliver in time in a crisis. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.41 Open Policy Models

- **Publish them.** Scrutiny catches errors; Trust needs transparency; Others can build on them. *Stat:* The Federal Reserve Board publishes its FRB/US macroeconomic model — equations, data and solver code — in EViews and Python packages. *Move:* Published policy models being misused more than they are improved. *Key results:* Federal Reserve Board, FRB/US model public release (model code and documentation).

- **Keep them internal.** Markets may game them; Draft models mislead; Staff need freedom. *Stat:* No reliable statistic found. *Move:* Published models harming policy outcomes. *Key results:* No single key text identified; the position is held in practice (see §5).

### §3.42 Numeracy of Policymakers

- **Require training.** Basic errors are common; Evidence needs interpreters; Training is cheap. *Stat:* In a 2011 Ipsos MORI survey for the Royal Statistical Society, 40% of 97 UK MPs correctly gave 25% as the probability of two heads in two coin tosses. *Move:* Trained policymakers making no better use of evidence. *Key results:* Royal Statistical Society (2012; repeated 2022) surveys of MPs' statistical skills.

- **Advisers suffice.** Advisers exist; Ministers lack time; Judgement matters more. *Stat:* No reliable statistic found. *Move:* Advisory systems failing because politicians misread advice. *Key results:* No single key text identified; the position is held in practice (see §5).


## §4 Archetype research

### The Frequentist Methodologist (`pra-frequentist`)
A biostatistician who designs and reviews confirmatory clinical trials. Why: Defends error-controlled testing, preregistration and clean benchmarks. Holds at 80+: *Frequentist* (Bayesian or Frequentist, §3.2); *Preregister confirmatory work* (Preregistration, §3.5); *Serious problem* (Benchmark Contamination, §3.25). Receptive to: Receptive to a stricter 0.005 threshold and to the view that data science dilutes statistics. Closed to: Closed to dropping inference in favour of pure prediction. Emblem: `pra-frequentist.svg`.

### The Bayesian Statistician (`pra-bayesian`)
An academic statistician who builds hierarchical Bayesian models and writes on statistical reform. Why: Wants significance retired, blames bad statistics for the replication crisis and backs ensemble maps in redistricting. Holds at 80+: *Retire significance* (The Significance Threshold, §3.1); *Bad statistics* (Causes of the Replication Crisis, §3.6); *Maths can measure it* (Measuring Gerrymandering, §3.30). Receptive to: Receptive to optional preregistration and to the limits critics find in conformal coverage. Closed to: Closed to bright-line significance rules. Emblem: `pra-bayesian.svg`.

### The Environmental Risk Statistician (`pra-risk`)
A statistician advising a public-health and environment agency on weak, uncertain hazards. Why: Holds the precautionary line on weak effects, prefers probabilistic communication and wants standing modelling units. Holds at 80+: *Precaution* (Weak Effects and Precaution, §3.3); *Probabilities* (Communicating Model Uncertainty, §3.11); *Standing units* (Standing Modelling Units, §3.40). Receptive to: Receptive to scepticism about financial risk models. Closed to: Closed to waiting for certainty before acting on serious or irreversible harm. Emblem: `pra-risk.svg`.

### The Causal-Inference Economist (`pra-causal`)
An applied econometrician who works with natural experiments and instruments. Why: Trusts design-based causal inference, wants policy models published and doubts formal impact assessment. Holds at 80+: *Design-based methods are credible* (Causal Inference from Observational Data, §3.4); *Distorting* (Research Impact Assessment, §3.39); *Publish them* (Open Policy Models, §3.41). Receptive to: Receptive to evidence thresholds in regulation and to census-data accuracy concerns. Closed to: Closed to 'only randomisation counts'. Emblem: `pra-causal.svg`.

### The Infectious-Disease Modeller (`pra-modeller`)
A mathematical epidemiologist who contributed to pandemic forecast hubs. Why: Prefers simple mechanistic models and multi-model ensembles. Holds at 80+: *Keep models simple* (Simple or Complex Models, §3.8); *Mechanism first* (Mechanistic or Data-Driven Models, §3.9); *Use ensembles* (Ensemble Forecasting, §3.10). Receptive to: Receptive to agent-based models for heterogeneous contact patterns. Closed to: Closed to single black-box forecasts. Emblem: `pra-modeller.svg`.

### The Numerical Analyst (`pra-numerical`)
A university numerical analyst working on stability, error analysis and linear algebra. Why: Requires convergence proofs and is wary of low precision, unproven differentiable codes and contest-driven AI claims. Holds at 80+: *Proof first* (Convergence Proofs, §3.15). Receptive to: Receptive to scepticism about agent-based models and to a calculus-first school track. Closed to: Closed to 'it works on the benchmark'. Emblem: `pra-numerical.svg`.

### The Operations Researcher (`pra-optimiser`)
An optimisation researcher who builds exact mixed-integer solvers. Why: Champions exact solvers and benchmark libraries and is sceptical of quantum optimisation claims. Holds at 80+: *Mostly hype* (Quantum Optimisation, §3.18); *Exact with guarantees* (Exact or Heuristic Optimisation, §3.20); *Benchmarks drive progress* (Benchmark Culture, §3.21). Receptive to: Receptive to approval voting and to learned heuristics inside exact solvers. Closed to: Closed to unbenchmarked speed-up claims. Emblem: `pra-optimiser.svg`.

### The Machine-Learning Theorist (`pra-ml-theorist`)
A mathematician working on the theory of deep learning and AI for mathematics. Why: Wants a theory of deep learning, embraces mixed precision and reads AI olympiad golds as a real milestone. Holds at 80+: *Embrace mixed precision* (Low-Precision Arithmetic, §3.16); *Theory is needed* (Theory of Deep Learning, §3.17); *A real milestone* (AI at Olympiad Level, §3.22). Receptive to: Receptive to big data and differentiable programming. Closed to: Closed to dismissing AI progress as contest tricks. Emblem: `pra-ml-theorist.svg`.

### The Algorithmic-Fairness Researcher (`pra-fairness`)
A computer scientist and mathematician who studies fairness and explanation in deployed models. Why: Holds modellers accountable, insists on explicit fairness trade-offs and distrusts Shapley explanations. Holds at 80+: *Accountable* (The Modeller's Responsibility, §3.14); *Make the trade-off explicit* (Fairness Definitions, §3.23); *Often misleading* (Shapley-Value Explanations, §3.24). Receptive to: Receptive to proportional representation and to benchmark scepticism. Closed to: Closed to 'the model is just a neutral tool'. Emblem: `pra-fairness.svg`.

### The Cryptographer (`pra-cryptographer`)
A public-key cryptographer working on lattice schemes and their standardisation. Why: Urges post-quantum migration and wants formal guarantees for critical systems; supports differential privacy. Holds at 80+: *Guarantees needed* (Formal Guarantees for AI, §3.26); *Migrate now* (Post-Quantum Migration, §3.32). Receptive to: Receptive to instant-runoff voting. Closed to: Closed to waiting for a cryptographically relevant quantum computer. Emblem: `pra-cryptographer.svg`.

### The Quantitative Finance Modeller (`pra-quant`)
A risk modeller at a bank who builds market-risk and capital models. Why: Defends financial risk models, doubts DSGE and climate stress tests, and prefers plurality's simplicity. Holds at 80+: *Safer with models* (Financial Risk Models, §3.33). Receptive to: Receptive to Shapley attributions for model explanation. Closed to: Closed to decades-long climate scenarios in supervision. Emblem: `pra-quant.svg`.

### The National Statistics Office Methodologist (`pra-stats-office`)
A senior methodologist at a national statistics office. Institutional archetype. Why: Defends probability sampling, differential privacy and the professional independence of official statistics. Holds at 80+: *Probability sampling still essential* (Big Data or Probability Samples, §3.7); *Worth it* (Differential Privacy in the Census, §3.29); *Professional independence* (Independence of Official Statistics, §3.35). Receptive to: Receptive to audited algorithms in public decisions. Closed to: Closed to ministerial control of methods or releases. Emblem: `pra-stats-office.svg`.

### The Central-Bank Modelling Unit Head (`pra-central-bank`)
The head of a central bank's macroeconomic modelling and forecasting division. Institutional archetype. Why: Defends DSGE-style models and climate scenario analysis within mandate. Holds at 80+: *Still useful* (Macroeconomic Models, §3.13); *Yes, within mandate* (Climate Stress Tests, §3.34). Receptive to: Receptive to scenario communication and to complex models where data allow. Closed to: Closed to publishing internal models in full. Emblem: `pra-central-bank.svg`.

### The Industrial Mathematics Lead (`pra-industrial`)
The head of an industrial mathematics group that runs study groups and consultancy with companies. Institutional archetype. Why: Champions study groups, conformal uncertainty and data science. Holds at 80+: *Adopt by default* (Conformal Prediction, §3.27); *Valuable* (Industrial Study Groups, §3.36); *Welcome it* (Data Science and Statistics, §3.38). Receptive to: Receptive to heuristics, empirics-first deep learning and keeping 0.05 with context. Closed to: Closed to theory before practice. Emblem: `pra-industrial.svg`.

### The Mathematics Education Reformer (`pra-educator`)
A mathematics-education researcher who designs school statistics curricula. Why: Wants statistics before calculus, numeracy training for policymakers and limits on algorithmic decisions about individuals. Holds at 80+: *Restrict them* (Algorithms in Public Decisions, §3.28); *Statistics and data first* (Statistics Before Calculus, §3.37); *Require training* (Numeracy of Policymakers, §3.42). Receptive to: Receptive to incentive reform and to 'contest skill is not research'. Closed to: Closed to calculus as the only route. Emblem: `pra-educator.svg`.



## §5 Gap analysis

- **Positions without an archetype (computed: no archetype at 56+).** *Ministerial accountability* (Independence of Official Statistics). It has holders in practice — some ministers and legislators who argue that elected officials, not career statisticians, should answer for official numbers — but none of the modelled applied-mathematics archetypes holds it; The Central-Bank Modelling Unit Head opposes it at −10 while defending independence at 70.
- **Topics with no central (80+) holder (topic `archetype` = null; allowed, owner ruling 2026-12-01).** Agent-Based Models, Differentiable Programming and Voting Systems (3 of 42). In the first two the modelled holders split 70–75 against 70; in Voting Systems the four positions are each held at 60–70 by a different archetype (Quant: plurality; Cryptographer: instant runoff; Operations Researcher: approval; Fairness Researcher: proportional), so no method has a central champion.
- **Central-holder spread (owner request).** Central holders are spread across all 15 archetypes: eleven are central on 3 topics, two (Central-Bank Modelling Unit Head, Cryptographer) on 2 and two (Numerical Analyst, Quantitative Finance Modeller) on 1. No archetype is central on more than 3.
- **Matter carry-over.** Matter's unheld *Precaution* is now held (The Environmental Risk Statistician, 85) in *Weak Effects and Precaution* (§3.3), framed as a general statistics-and-regulation question with glyphosate as the worked example, rather than repeating Matter's radiofrequency topic. Simul's *Unfit* was again considered and not carried over (see §1).
- **Thin topics.** Of 87 poles, 43 carry "No reliable statistic found." and 11 carry no single key text — mostly the 'against' poles of method topics (single-model forecasting, empirical validation without proofs, ad hoc modelling, internal models, ministerial accountability), where the position rests on practice rather than a citable result.
- **Institutional coverage.** Three institutional archetypes (National Statistics Office Methodologist, Central-Bank Modelling Unit Head, Industrial Mathematics Lead). A public-health modelling-centre director, an insurance actuary, a standards-body cryptographer and a legislative redistricting commissioner would be natural additions.
- **Deliberately left out.** Pure mathematics, proof culture, human competitions and AI proving theorems as a question about mathematics itself (Theori); physics simulation practice and HPC (Simul); reproducibility of physics experiments (Experi); epidemiology and biology beyond modelling method (Bio); AI policy in general.
- **Method limits.** Open web sources only. Every §3 statistic was checked online on 2026-12-01; fast-moving ones (IMO AI results, HPL-MxP list, CPS response rate, state RCV bans, NGFS membership, NIST PQC standards, FRTB dates) carry *[Revision: …]* tags and were re-verified at build time from the publisher's own pages or data where reachable (hpl-mxp.org results; BLS public API; Ballotpedia News; NGFS Annual Report; NIST news). The IMO 2026 AI scores are company and press reports; no IMO statement was found, and this is said in §3.22. The 'Precaution' and 'Evidence threshold' statistics are an illustrative case and a principle, not effect-size data.



## §6 Sources

Statistics (all ✓ checked online 2026-12-01; fast-moving ones re-verified at build time; *[Revision]* tags in §3 give the release each reflects):
- ✓ Benjamin et al., *Nat. Hum. Behav.* 2, 6 (2018); Amrhein, Greenland & McShane, *Nature* 567, 305 (2019) — >800 signatories; Benjamini et al., *Ann. Appl. Stat.* 15, 1084 (2021) ASA President's Task Force. (§3.1)
- ✓ UN Rio Declaration (1992) Principle 15; IARC Monograph 112 news (March 2015) glyphosate Group 2A; EFSA, *EFSA J.* 21, e08164 (July 2023); European Commission, glyphosate second renewal (to 15 Dec 2033; Reg. (EU) 2023/2660). (§3.3)
- ✓ Nobel Prize in Economic Sciences 2021, press release and scientific background (nobelprize.org). (§3.4)
- ✓ WHI Writing Group, *JAMA* 288, 321 (2002) — CHD hazard ratio 1.29 (nominal CI 1.02–1.63). (§3.4)
- ✓ Kaplan & Irvin, *PLoS ONE* 10, e0132382 (2015) — 17/30 vs 2/25; Center for Open Science, Registered Reports page (>300 journals). (§3.5)
- ✓ Open Science Collaboration, *Science* 349, aac4716 (2015) — 97% vs 36%. (§3.6)
- ✓ BLS public data API, series LNU09300000 (CPS household response rate), fetched 2026-12-01 — 64.7% (Oct 2026), 63.9% (Mar 2026), 64.0% (Nov 2025). [Re-verified at build time.] (§3.7)
- ✓ Bradley et al., *Nature* 600, 695 (2021) — 17 points; effective sample size <10; Meng, *Ann. Appl. Stat.* 12, 685 (2018). (§3.7)
- ✓ Makridakis, Spiliotis & Assimakopoulos, *Int. J. Forecast.* 38, 1346 (2022) M5 — top-50 >14% better than best benchmark; winner 220 LightGBM models. (§3.8)
- ✓ Cramer et al., *PNAS* 119, e2113561119 (2022) — ensemble relative WIS 0.61. (§3.10)
- ✓ Bank of England (12 April 2024) Bernanke review and the Bank's response. (§3.11)
- ✓ Eurosystem staff macroeconomic projections, December 2021 (ecb.europa.eu) — 3.2% for 2022; ECB Annual Report 2022 — 8.4%. (§3.13)
- ✓ hpl-mxp.org/results.md, November 2026 list, fetched directly 2026-12-01 — El Capitan 16.680 Eflop/s mixed vs 1.809 Eflop/s HPL; LineShine 7.922 vs 2.198. [Re-verified at build time; consistent with the TOP500 November 2026 list used in Simul.] (§3.16)
- ✓ Abbas et al., *Nat. Rev. Phys.* 6, 718–735 (December 2024). (§3.18)
- ✓ Koch et al., *EURO J. Comput. Optim.* 10, 100031 (2022) — ~50× algorithmic, ~1,000× overall, 149/240; Gleixner et al., *Math. Program. Comput.* 13, 443 (2021) MIPLIB 2017 — 1,065 collection, 240 benchmark. (§3.20–§3.21)
- ✓ Google DeepMind blog (21 July 2025) — 35/42, IMO-certified; Reuters (22 July 2025) OpenAI 35/42 unofficial; dots.ai announcement (July 2026) and Huawei press release (July 2026) — 42/42; AFP via press reports — seven of 666 contestants perfect; gold cut-off 29. No IMO statement on the 2026 AI results was found. [Re-verified at build time.] (§3.22)
- ✓ ProPublica, 'Machine Bias' (23 May 2016) — 45% vs 23%; Kleinberg, Mullainathan & Raghavan (arXiv:1609.05807; ITCS 2017); Chouldechova (arXiv:1610.07524; *Big Data* 5, 153, 2017). (§3.23)
- ✓ Epoch AI, 'Clarifying the creation and use of the FrontierMath benchmark' (January 2025); TechCrunch (19 Jan 2025; 20 Apr 2025) — ~10% vs 25%+. (§3.25)
- ✓ Katz et al., Reluplex (arXiv:1702.01135; CAV 2017) — ACAS Xu, 300 ReLUs, NP-complete. (§3.26)
- ✓ GOV.UK (29 Nov 2021) Algorithmic Transparency Recording Standard launch; Ofqual / press (13 and 17 August 2020) — 39.1% downgraded, reversal. (§3.28)
- ✓ US Census Bureau press release (9 June 2021) — ε 17.14 / 2.47 / 19.61; Garfinkel, 'Differential Privacy and the 2020 US Census' (MIT case study) — >4,000-researcher petition; Ruggles, *J. Econ. Perspect.* 38(2), 201 (2024); Kenny et al., *Sci. Adv.* 7, eabk3283 (2021). (§3.29)
- ✓ *Rucho v. Common Cause*, No. 18-422 (27 June 2019), supremecourt.gov slip opinion. (§3.30)
- ✓ Ballotpedia News (1 Sep 2026) 'States enact more than 400 election-related bills…' — 19 states with RCV bans; Indiana and Ohio in 2026; Virginia SB 176. [Re-verified at build time, fetched directly.] Ballotpedia (2025 year-end report) — six bans in 2025. Alaska Lt. Governor (Dec 2024) Ballot Measure 2 recount — 50.12% / 49.88%; Ballotpedia, approval voting (Fargo 2018, St. Louis 2020); US EAC, *Alternative Voting Methods* (Maine 2018). (§3.31)
- ✓ NIST news (13 Aug 2024) FIPS 203/204/205; NIST news (11 Mar 2025) HQC; NIST IR 8547 initial public draft (Nov 2024) — deprecated after 2030, disallowed after 2035. [Re-verified at build time.] (§3.32)
- ✓ Castryck & Decru, IACR ePrint 2022/975 — SIKEp434 ~10 minutes, one core; Beullens, IACR ePrint 2022/214 and IBM Research blog — ~53 hours on a laptop; Gidney, arXiv:2505.15917 (2025). (§3.32)
- ✓ Basel Framework MAR33 (bis.org) — ES at 97.5%; European Commission (8 June 2026) temporary market-risk amendments, FRTB from 1 Jan 2027; US re-proposal (March 2026). [Re-verified at build time.] (§3.33)
- ✓ Li, *J. Fixed Income* 9(4), 43 (2000); *Wired* (23 Feb 2009) 'Recipe for disaster'; MacKenzie & Spears, *Soc. Stud. Sci.* 44, 393 (2014). (§3.33)
- ✓ NGFS Annual Report 2025 (published September 2026) — 147 members, 23 observers end-2025, five US agencies left; Federal Reserve Board press release (17 Jan 2025); NGFS statement (17 Jan 2025) — 143 members then; Federal Reserve (9 May 2024) pilot CSA summary. [Re-verified at build time.] (§3.34)
- ✓ UN A/RES/68/261 (29 Jan 2014); UNSD Fundamental Principles page; AP (1 Aug 2025); ASA 'The Nation's Data at Risk' (2025) and ISI statement on the BLS Commissioner's dismissal. (§3.35)
- ✓ Oxford Mathematical Institute, Study Groups page; ECMI ESGI handbook (2018) — Oxford 1968. (§3.36)
- ✓ *Education Week* and *Los Angeles Times* (12–13 July 2023) California Mathematics Framework; UC BOARS minutes (7 July 2023); EdSource (2023). (§3.37)
- ✓ REF 2029, *Next steps on REF 2029* (November 2026) — engagement and impact 25%. [Re-verified at build time.] (§3.39)
- ✓ CDC newsroom archive (19 April 2022) Center for Forecasting and Outbreak Analytics. (§3.40)
- ✓ Federal Reserve Board, FRB/US in EViews and FRB/US in Python pages. (§3.41)
- ✓ Royal Statistical Society (2022) 'Behind the numbers'; BBC (2012) — 40% of 97 MPs (Ipsos MORI, Nov–Dec 2011). (§3.42)

*Key results* spot-checked online on 2026-12-01 (the least-certain bibliographic details): ✓ Abbas et al. (2024, *Nat. Rev. Phys.* 6, 718); ✓ Britton, Fisher & Whitley (1998, *BoE Q. Bull.* 38, 30); ✓ Baptista et al. (2016, BoE SWP 619); ✓ Barber et al. (2021, *Inf. Inference* 10, 455); ✓ Angelopoulos & Bates (2023, *Found. Trends Mach. Learn.* 16, 494); ✓ Szollosi et al. (2020, *Trends Cogn. Sci.* 24, 94); ✓ Chambers (2013, *Cortex*) Registered Reports; ✓ Spiegelhalter (2017, *Annu. Rev. Stat. Appl.* 4, 31); ✓ Citro (2014, *Survey Methodology* 40, 137); ✓ Gidney (2025, arXiv:2505.15917); ✓ DeFord, Duchin & Solomon (2021, *HDSR* 3(1)); ✓ Kumar et al. (2020, ICML); ✓ Benjamini et al. (2021); ✓ Koch et al. (2022); ✓ Gleixner et al. (2021); ✓ Kenny et al. (2021); ✓ Ruggles (2024); ✓ Li (2000); ✓ MacKenzie & Spears (2014); ✓ Kaplan & Irvin (2015); ✓ WHI (2002); ✓ Cramer et al. (2022); ✓ Bradley et al. (2021); ✓ Meng (2018); ✓ Reluplex (2017). Outcome: none removed; two made precise during checking (the WHI hazard ratio now carries its nominal interval, since the adjusted interval crosses 1; the FrontierMath line now says OpenAI 'commissioned and owned 300 problems' as Epoch states, not the whole benchmark); one strengthened (two NS statistics replaced with verified facts: the UK ATRS launch and the public FRB/US release).

Other groundings (standard citations named in §3, not individually re-opened): Wasserstein & Lazar 2016; Lakens et al. 2018; Gelman et al. 2013; FDA 2010 Bayesian device guidance; Neyman & Pearson 1933; Mayo 2018; European Commission COM(2000) 1; Taleb et al. 2014; Sunstein 2005; Angrist & Imbens 1994; Pearl 2009; Hernán & Robins 2020; Ioannidis 2005; Nosek et al. 2018; Simmons et al. 2011; Gelman & Loken 2014; Smaldino & McElreath 2016; Cavallo & Rigobon 2016; Box 1976; Makridakis & Hibon 2000; May 2004; Breiman 2001; Bates & Granger 1969; Grimm et al. 2006; Smets & Wouters 2007; Christiano et al. 2018; Romer 2016; Blanchard 2018; Saltelli et al. 2020; Lax & Richtmyer 1956; Trefethen & Bau 1997; Higham & Mary 2022; Haidar et al. 2018; Higham 2002; Zhang et al. 2017; Belkin et al. 2019; Kaplan et al. 2020; Sutton 2019; Farhi et al. 2014; Baydin et al. 2018; Metz et al. 2021; Bengio et al. 2021; Dolan & Moré 2002; Hooker 1995; Trinh et al. 2024; Selbst et al. 2019; Lundberg & Lee 2017; Glazer et al. 2024; White et al. 2024; Vovk et al. 2005; Dwork et al. 2006; Abowd et al. 2022; Stephanopoulos & McGhee 2015; Duverger 1954; Arrow 1951; Gibbard 1973; Brams & Fishburn 1978; Lijphart 2012; Shor 1997; Artzner et al. 1999; Basel Committee 2019; Taleb 2007; Bargagliotti et al. 2020; Donoho 2017; Wilsdon et al. 2015; Stern 2016.
