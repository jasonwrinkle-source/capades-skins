# Praxi archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 42-entry "a,b[,c,d]|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics.
from topics import T
A = {}
ORDER=["fre","bay","rsk","cau","mod","num","opt","mlt","fai","cry","qnt","nso","cbk","ind","edu"]
ID={k:"pra-"+v for k,v in dict(fre="frequentist",bay="bayesian",rsk="risk",cau="causal",mod="modeller",num="numerical",opt="optimiser",
    mlt="ml-theorist",fai="fairness",cry="cryptographer",qnt="quant",nso="stats-office",cbk="central-bank",ind="industrial",edu="educator").items()}
DEF={2:((35,30),60),3:((30,30,30),60),4:((25,25,25,25),60)}
M=[
 {"bay":((40,85,20),45),"fre":((70,-20,65),50),"ind":((10,10,70),55)},                      #1 threshold
 {"fre":((-20,85),40),"bay":((75,-30),40)},                                                   #2 bayes/freq
 {"rsk":((85,-30),40),"cau":((-20,75),45)},                                                   #3 precaution
 {"cau":((85,-20),45),"fre":((-10,65),50)},                                                   #4 causal
 {"fre":((80,-20),50),"bay":((20,70),50)},                                                    #5 prereg
 {"bay":((80,30),50),"edu":((20,70),55)},                                                     #6 replication
 {"nso":((-20,85),45),"mlt":((75,-10),50)},                                                   #7 big data
 {"mod":((80,10),50),"cbk":((10,65),50)},                                                     #8 simple/complex
 {"mod":((85,-10),45),"mlt":((-10,75),45)},                                                   #9 mechanistic
 {"mod":((85,-20),45),"qnt":((-10,60),50)},                                                   #10 ensembles
 {"rsk":((80,20),50),"cbk":((20,70),50)},                                                     #11 uncertainty
 {"mod":((70,10),55),"num":((10,70),50)},                                                     #12 ABM (null)
 {"cbk":((85,-10),45),"qnt":((-10,75),45)},                                                   #13 DSGE
 {"fai":((85,-30),40),"opt":((-10,65),50)},                                                   #14 responsibility
 {"num":((90,-30),35),"mlt":((-10,75),45)},                                                   #15 convergence
 {"mlt":((80,10),50),"num":((10,75),45)},                                                     #16 low precision
 {"mlt":((85,10),50),"ind":((10,70),50)},                                                     #17 DL theory
 {"opt":((-30,85),40),"ind":((60,20),55)},                                                    #18 quantum opt
 {"mlt":((75,20),55),"num":((20,70),50)},                                                     #19 diff prog (null)
 {"opt":((80,10),50),"ind":((10,75),50)},                                                     #20 exact/heuristic
 {"opt":((80,20),50),"fai":((10,65),55)},                                                     #21 benchmarks
 {"mlt":((80,10),50),"num":((10,75),45),"edu":((20,70),50)},                                  #22 olympiad
 {"fai":((85,30),50),"edu":((30,65),55)},                                                     #23 fairness
 {"fai":((-10,80),45),"qnt":((70,10),50)},                                                    #24 Shapley
 {"fre":((80,-10),50),"mlt":((10,65),50)},                                                    #25 contamination
 {"cry":((80,-10),45),"mlt":((20,65),55)},                                                    #26 formal guarantees
 {"ind":((80,10),55),"bay":((20,70),50)},                                                     #27 conformal
 {"edu":((-10,80),45),"nso":((70,10),50)},                                                    #28 public algorithms
 {"nso":((85,-10),45),"cry":((75,-20),45),"cau":((-10,70),45)},                               #29 census DP
 {"bay":((80,-10),50),"qnt":((10,60),50)},                                                    #30 gerrymandering
 {"qnt":((60,20,20,10),55),"cry":((20,60,30,20),55),"opt":((20,30,65,20),55),"fai":((10,30,30,70),55)}, #31 voting (null)
 {"cry":((90,30),40),"qnt":((20,60),55)},                                                     #32 PQC
 {"qnt":((80,10),50),"rsk":((10,70),50)},                                                     #33 finance
 {"cbk":((85,-20),45),"qnt":((-20,75),45)},                                                   #34 climate stress
 {"nso":((90,-50),30),"cbk":((70,-10),45)},                                                   #35 independence
 {"ind":((85,-10),50),"num":((20,60),55)},                                                    #36 study groups
 {"edu":((85,-10),45),"num":((-10,75),45)},                                                   #37 stats first
 {"ind":((80,10),55),"fre":((-10,75),45)},                                                    #38 data science
 {"cau":((-10,80),45),"ind":((65,10),55)},                                                    #39 impact
 {"rsk":((80,-10),50),"opt":((10,60),55)},                                                    #40 standing units
 {"cau":((80,-10),50),"cbk":((20,70),50)},                                                    #41 open models
 {"edu":((80,-10),50),"cbk":((10,65),55)},                                                    #42 numeracy
]
assert len(M)==len(T)==42
def val(i,k):
    v=M[i].get(k,DEF[len(T[i]["poles"])]); assert len(v[0])==len(T[i]["poles"]),(i,k); return v
def ratings(k): return [",".join(map(str,val(i,k)[0]))+f"|{val(i,k)[1]}" for i in range(len(T))]
def holds(k):
    h=[]
    for i,t in enumerate(T):
        for p,x in zip(t["poles"],val(i,k)[0]):
            if x>=80: h.append(f"*{p[1].split(' (')[0]}* ({t['name']}, §3.{i+1})")
    return "; ".join(h) or "no pole at 80+"
def a(k,name,about,me,why,open_,closed):
    A[ID[k]]=dict(name=name,about=about,me=me,why=f"{why} Holds at 80+: {holds(k)}.",open=open_,closed=closed,r=ratings(k),kind="archetype")
a("fre","The Frequentist Methodologist","A biostatistician who designs and reviews confirmatory clinical trials.",
 "Control the error rate first; argue about beliefs later.","Defends error-controlled testing, preregistration and clean benchmarks.",
 "Receptive to a stricter 0.005 threshold and to the view that data science dilutes statistics.","Closed to dropping inference in favour of pure prediction.")
a("bay","The Bayesian Statistician","An academic statistician who builds hierarchical Bayesian models and writes on statistical reform.",
 "Report the whole posterior, not a yes-or-no.","Wants significance retired, blames bad statistics for the replication crisis and backs ensemble maps in redistricting.",
 "Receptive to optional preregistration and to the limits critics find in conformal coverage.","Closed to bright-line significance rules.")
a("rsk","The Environmental Risk Statistician","A statistician advising a public-health and environment agency on weak, uncertain hazards.",
 "Absence of evidence is not evidence of absence.","Holds the precautionary line on weak effects, prefers probabilistic communication and wants standing modelling units.",
 "Receptive to scepticism about financial risk models.","Closed to waiting for certainty before acting on serious or irreversible harm.")
a("cau","The Causal-Inference Economist","An applied econometrician who works with natural experiments and instruments.",
 "Good design beats big data.","Trusts design-based causal inference, wants policy models published and doubts formal impact assessment.",
 "Receptive to evidence thresholds in regulation and to census-data accuracy concerns.","Closed to 'only randomisation counts'.")
a("mod","The Infectious-Disease Modeller","A mathematical epidemiologist who contributed to pandemic forecast hubs.",
 "Simple, mechanistic and combined — then tell decision-makers the limits.","Prefers simple mechanistic models and multi-model ensembles.",
 "Receptive to agent-based models for heterogeneous contact patterns.","Closed to single black-box forecasts.")
a("num","The Numerical Analyst","A university numerical analyst working on stability, error analysis and linear algebra.",
 "If you cannot bound the error, you do not know the answer.","Requires convergence proofs and is wary of low precision, unproven differentiable codes and contest-driven AI claims.",
 "Receptive to scepticism about agent-based models and to a calculus-first school track.","Closed to 'it works on the benchmark'.")
a("opt","The Operations Researcher","An optimisation researcher who builds exact mixed-integer solvers.",
 "A bound is worth a thousand heuristics.","Champions exact solvers and benchmark libraries and is sceptical of quantum optimisation claims.",
 "Receptive to approval voting and to learned heuristics inside exact solvers.","Closed to unbenchmarked speed-up claims.")
a("mlt","The Machine-Learning Theorist","A mathematician working on the theory of deep learning and AI for mathematics.",
 "We need to understand why it works — and it is working.","Wants a theory of deep learning, embraces mixed precision and reads AI olympiad golds as a real milestone.",
 "Receptive to big data and differentiable programming.","Closed to dismissing AI progress as contest tricks.")
a("fai","The Algorithmic-Fairness Researcher","A computer scientist and mathematician who studies fairness and explanation in deployed models.",
 "Every fair algorithm is a choice; say which one.","Holds modellers accountable, insists on explicit fairness trade-offs and distrusts Shapley explanations.",
 "Receptive to proportional representation and to benchmark scepticism.","Closed to 'the model is just a neutral tool'.")
a("cry","The Cryptographer","A public-key cryptographer working on lattice schemes and their standardisation.",
 "Migrate before the adversary can decrypt.","Urges post-quantum migration and wants formal guarantees for critical systems; supports differential privacy.",
 "Receptive to instant-runoff voting.","Closed to waiting for a cryptographically relevant quantum computer.")
a("qnt","The Quantitative Finance Modeller","A risk modeller at a bank who builds market-risk and capital models.",
 "Models are tools; the danger is in forgetting their assumptions.","Defends financial risk models, doubts DSGE and climate stress tests, and prefers plurality's simplicity.",
 "Receptive to Shapley attributions for model explanation.","Closed to decades-long climate scenarios in supervision.")
a("nso","The National Statistics Office Methodologist","A senior methodologist at a national statistics office. Institutional archetype.",
 "Trusted numbers need random samples, privacy and independence.","Defends probability sampling, differential privacy and the professional independence of official statistics.",
 "Receptive to audited algorithms in public decisions.","Closed to ministerial control of methods or releases.")
a("cbk","The Central-Bank Modelling Unit Head","The head of a central bank's macroeconomic modelling and forecasting division. Institutional archetype.",
 "Structural models discipline judgement; scenarios show the risks.","Defends DSGE-style models and climate scenario analysis within mandate.",
 "Receptive to scenario communication and to complex models where data allow.","Closed to publishing internal models in full.")
a("ind","The Industrial Mathematics Lead","The head of an industrial mathematics group that runs study groups and consultancy with companies. Institutional archetype.",
 "Industry needs answers that work on Monday.","Champions study groups, conformal uncertainty and data science.",
 "Receptive to heuristics, empirics-first deep learning and keeping 0.05 with context.","Closed to theory before practice.")
a("edu","The Mathematics Education Reformer","A mathematics-education researcher who designs school statistics curricula.",
 "Every citizen needs to read data and risk.","Wants statistics before calculus, numeracy training for policymakers and limits on algorithmic decisions about individuals.",
 "Receptive to incentive reform and to 'contest skill is not research'.","Closed to calculus as the only route.")
assert list(A)==[ID[k] for k in ORDER]
