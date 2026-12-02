# Simul archetypes. Ratings authored as a per-topic matrix (default + overrides), then serialised to the
# standard 42-entry "a,b[,c]|openness" strings. The "Holds ..." list in each `why` is derived from the
# ratings (poles at 80+), so the prose cannot drift from the numbers.
from topics import T
A = {}
ORDER = ["lat","dat","cli","ml","qs","tn","cos","pla","rse","phi","hpc","lab","exp","adv"]
ID = {k:f"sim-{v}" for k,v in dict(lat="lattice",dat="dispersive",cli="climate",ml="ml",qs="quantum",tn="tensor",cos="cosmo",
      pla="plasma",rse="rse",phi="philosopher",hpc="centre",lab="stockpile",exp="sceptic",adv="adviser").items()}
# M[i] = (default advocacy tuple, default openness, {arch: (tuple, openness)})
M = [
 ((50,20),60,{"lab":((90,-40),40),"exp":((85,-30),45),"pla":((70,10),55),"phi":((30,65),55),"cos":((20,60),55)}),          #1 VVUQ
 ((30,40),60,{"phi":((75,-10),55),"exp":((-40,85),40),"lat":((70,10),55),"cos":((60,20),55),"lab":((60,20),55)}),          #2 sim as exp
 ((50,20),60,{"cos":((85,-20),45),"cli":((80,-10),50),"ml":((20,60),55),"rse":((60,10),55)}),                              #3 code comparison
 ((30,40),60,{"rse":((80,-20),45),"lab":((70,20),50),"cli":((10,75),50),"ml":((-20,70),50),"hpc":((30,60),55)}),           #4 bitwise
 ((40,30),60,{"exp":((80,-10),45),"dat":((60,30),55),"phi":((10,70),55),"lat":((20,60),55)}),                              #5 tuning
 ((40,30),60,{"ml":((90,-30),40),"cos":((70,20),55),"exp":((20,65),55),"phi":((30,60),55)}),                               #6 SBI
 ((60,20),60,{"rse":((90,-40),40),"phi":((70,10),55),"lab":((-30,85),40),"pla":((30,50),55)}),                              #7 open code
 ((40,40),60,{"rse":((80,-20),45),"hpc":((20,60),55),"lat":((10,65),55),"adv":((60,20),55)}),                              #8 code review
 ((30,20,50),60,{"lat":((85,-50,30),35),"dat":((-40,85,40),40),"exp":((20,40,70),55),"phi":((10,30,65),55)}),             #9 g-2
 ((40,30),60,{"lat":((80,-10),50),"dat":((30,60),55),"exp":((20,60),55)}),                                                 #10 ab initio nuclear
 ((40,30),60,{"hpc":((90,-40),40),"lab":((85,-20),45),"cli":((70,10),55),"ml":((20,60),55),"tn":((10,70),55),"exp":((10,60),55)}), #11 exascale
 ((20,40,40),60,{"qs":((85,-40,50),40),"tn":((-50,90,20),35),"exp":((10,30,70),55),"hpc":((30,50,30),60)}),               #12 quantum
 ((30,50),60,{"hpc":((80,0),50),"pla":((30,60),55),"cli":((20,70),55),"lab":((60,40),55)}),                               #13 turbulence
 ((40,40),60,{"phi":((20,80),50),"cos":((70,10),55),"lat":((60,20),55),"ml":((-10,70),55)}),                               #14 understanding
 ((20,60),60,{"ml":((85,-20),45),"exp":((-40,80),45),"cli":((10,75),55),"lab":((-20,80),45)}),                             #15 surrogates
 ((60,20),60,{"pla":((80,-20),45),"ml":((40,60),60)}),                                                                     #16 PINN
 ((30,50),60,{"ml":((85,-10),45),"cli":((10,85),40),"adv":((40,50),60)}),                                                  #17 AI weather
 ((60,20),60,{"pla":((85,-40),40),"exp":((75,-20),50),"ml":((30,60),55)}),                                                 #18 baselines
 ((30,40),60,{"ml":((85,-30),40),"tn":((-20,75),45),"exp":((-10,70),50)}),                                                 #19 foundation
 ((30,40),60,{"ml":((75,0),55),"rse":((40,40),60),"lab":((-30,80),45),"exp":((-10,60),55)}),                               #20 AI code
 ((50,30),60,{"phi":((85,-30),40),"ml":((10,70),55),"exp":((70,10),55),"adv":((70,10),55)}),                               #21 interpretability
 ((60,10),60,{"cli":((95,-60),30),"adv":((85,-30),40),"exp":((30,45),55),"phi":((60,20),55)}),                             #22 climate policy
 ((50,30),60,{"cli":((80,-10),50),"adv":((70,20),55),"phi":((30,60),55)}),                                                 #23 weighting
 ((40,40),60,{"hpc":((85,-10),45),"cli":((40,70),55)}),                                                                    #24 km-scale
 ((30,50),60,{"pla":((85,-20),40),"exp":((-30,85),40),"lab":((60,30),55)}),                                                #25 fusion codes
 ((40,40),60,{"cos":((75,20),50),"phi":((10,75),55),"exp":((10,60),55)}),                                                  #26 subgrid
 ((40,40),60,{"adv":((70,30),55),"phi":((20,70),55),"ml":((60,20),55)}),                                                   #27 society
 ((40,40),60,{"cos":((80,-10),50),"hpc":((20,75),50),"cli":((70,20),55)}),                                                 #28 archiving
 ((60,20),60,{"rse":((95,-50),30),"hpc":((85,-10),45),"lat":((30,60),55)}),                                                #29 RSE
 ((60,20),60,{"rse":((90,-40),40),"lat":((20,60),55)}),                                                                    #30 citation
 ((30,30,50),60,{"lab":((85,-10,20),40),"pla":((60,20,40),55),"ml":((-20,40,85),40),"rse":((30,60,60),60),"cli":((70,10,30),55)}), #31 languages
 ((50,30),60,{"cli":((85,-20),45),"hpc":((70,30),55),"lat":((20,60),55),"lab":((10,65),50)}),                             #32 energy
 ((20,60),60,{"ml":((80,-10),50),"hpc":((-30,90),35),"lab":((-40,85),40)}),                                                #33 cloud
 ((50,40),60,{"rse":((80,-10),50),"hpc":((70,30),55),"lat":((30,70),55),"ml":((10,75),55)}),                               #34 portability
 ((60,20),60,{"rse":((85,-30),45),"phi":((60,10),55),"lab":((20,60),55)}),                                                 #35 open/commercial
 ((40,50),60,{"hpc":((85,10),45),"lab":((80,-10),45),"ml":((10,70),55),"exp":((20,60),55)}),                               #36 allocation
 ((20,50),60,{"lab":((85,-30),40),"adv":((65,20),55),"phi":((-10,70),55),"hpc":((30,50),55),"tn":((-20,75),50)}),          #37 export controls
 ((30,40),60,{"lab":((95,-60),30),"adv":((70,10),55),"phi":((20,65),55)}),                                                 #38 weapons
 ((40,40),60,{"adv":((85,-20),40),"cli":((70,10),55),"exp":((-10,70),50),"phi":((30,65),55)}),                             #39 emergency models
 ((60,20),60,{"rse":((85,-30),45),"ml":((80,-20),45),"hpc":((80,-10),50),"exp":((10,60),55)}),                             #40 curriculum
 ((20,50),60,{"hpc":((75,10),50),"exp":((-40,90),35),"lab":((60,20),55)}),                                                 #41 funding balance
 ((30,50),60,{"hpc":((60,50),60),"rse":((20,70),55),"ml":((-10,75),55)}),                                                  #42 rankings
]
assert len(M)==len(T)==42
def ratings(k):
    out=[]
    for (d,o,ov) in M:
        v,op=ov.get(k,(d,o)); out.append(",".join(str(x) for x in v)+f"|{op}")
    return ";".join(out)
def holds(k):
    h=[]
    for i,((d,o,ov),t) in enumerate(zip(M,T),1):
        v=ov.get(k,(d,o))[0]
        for p,x in zip(t["poles"],v):
            if x>=80: h.append(f"*{p[1].split(' (')[0]}* ({t['name']}, §3.{i})")
    return "; ".join(h) if h else "no pole at 80+"
def a(k,name,about,me,why,open_,closed,kind="archetype"):
    A[ID[k]]=dict(name=name,about=about,me=me,why=f"{why} Holds at 80+: {holds(k)}.",open=open_,closed=closed,r=[x for x in ratings(k).split(";")],kind=kind)
a("lat","The Lattice QCD Theorist",
 "A member of a large lattice collaboration who computes hadronic quantities from first principles on leadership supercomputers.",
 "Give me enough GPUs and QCD answers the question itself.",
 "Lattice QCD is the clearest case of simulation replacing measurement-based inputs; this holder treats it as settled first-principles physics.",
 "Receptive to formal VVUQ and code comparison.","Closed to the view that the g-2 tension is alive.")
a("dat","The Data-Driven Hadronic Phenomenologist",
 "A theorist who builds the hadronic vacuum polarisation from measured e⁺e⁻ cross-sections and dispersion relations.",
 "Data and lattice must agree before anyone declares the case closed.",
 "Takes up Experi's unheld *Still a hint* pole: the dispersive data still disagree with experiment, and the e⁺e⁻ puzzle is itself unexplained.",
 "Receptive to generator tuning and ab initio caution.","Closed to treating WP25's lattice average as final.")
a("cli","The Climate Modeller",
 "A scientist at a national modelling centre who develops an Earth-system model and contributes to CMIP.",
 "Every projection we published since 1970 has been checked against what happened.",
 "Defends climate models' fitness for policy and their energy accountability while favouring large ensembles.",
 "Receptive to AI emulation of components.","Closed to AI replacing physics-based models and to model democracy.")
a("ml","The ML-for-Science Researcher",
 "A researcher who builds neural surrogates, learned weather models and simulation-based inference tools.",
 "The bitter lesson applies to physics too.",
 "Champions learned models across the board.",
 "Receptive to stricter baselines.","Closed to restricting AI tools and to HPL-centred rankings.")
a("qs","The Quantum Simulation Researcher",
 "A physicist on a superconducting-qubit team working towards beyond-classical simulation of quantum many-body dynamics.",
 "Nature isn't classical, so we should simulate it with quantum hardware.",
 "Holds that digital quantum processors will deliver the first useful advantage.",
 "Receptive to analogue simulators.","Closed to the claim that classical algorithms will always catch up.")
a("tn","The Tensor-Network Classicist",
 "A computational physicist who uses tensor networks and Pauli-path methods to simulate quantum devices classically.",
 "Every 'beyond-classical' claim is an invitation.",
 "Holds that classical algorithms keep pace with quantum claims, and is sceptical of hype elsewhere.",
 "Receptive to algorithmic investment.","Closed to foundation-model hype and quantum-advantage timelines.")
a("cos","The Cosmological Simulator",
 "An astrophysicist who runs large hydrodynamic galaxy-formation simulations and releases their outputs.",
 "We calibrate on three relations and predict fifty.",
 "Defends code comparisons, archived outputs and the predictive power of calibrated simulations.",
 "Receptive to simulation-based inference.","Closed to treating subgrid calibration as mere curve-fitting.")
a("pla","The Fusion Plasma Code Developer",
 "A developer of gyrokinetic and integrated-modelling codes used to design tokamaks.",
 "SPARC was designed in the computer before it was built.",
 "Holds that plasma codes are predictive and that ML-for-physics claims need strict baselines.",
 "Receptive to physics-informed ML.","Closed to experiment-only design.")
a("rse","The Research Software Engineer",
 "A professional software engineer embedded in a physics department who maintains community simulation codes.",
 "If it isn't tested, it isn't a result.",
 "Champions open code, code review, citation, portability and computational training.",
 "Receptive to Julia and Python front-ends.","Closed to closed code and to unreviewed research software.")
a("phi","The Philosopher of Simulation",
 "A philosopher of science who studies how simulations generate knowledge in physics and climate science.",
 "Ask not whether it is an experiment, but what makes it reliable.",
 "Holds that interpretability matters and that simulation alone can fail to explain.",
 "Receptive to judgement-based validation and caution about models in policy.","Closed to treating opacity as harmless.")
a("hpc","The Supercomputing Centre Director",
 "The director of a national leadership computing facility, responsible for procurement, allocations and operations. Institutional archetype.",
 "My job is to make the machine produce science every hour it runs.",
 "Speaks for the institution that buys and runs exascale machines.",
 "Receptive to energy accounting.","Closed to moving national computing to commercial clouds.",)
a("lab","The Weapons-Lab Simulation Scientist",
 "A computational physicist at a national security laboratory working on stockpile stewardship codes. Institutional archetype.",
 "We certify weapons we can no longer test.",
 "Speaks for the laboratories whose missions drove formal VVUQ and the largest machines.",
 "Receptive to code comparison and ensembles.","Closed to open release of weapons codes and to AI-written code without review.")
a("exp","The Sceptical Experimentalist",
 "An experimental physicist who uses simulations daily but holds that only measurement settles questions.",
 "A simulation is a hypothesis with good graphics.",
 "Holds that experiment leads, that simulation is not experiment, and that surrogates must stay subordinate.",
 "Receptive to generator tuning and verification.","Closed to shifting funds from experiments to computing.")
a("adv","The Government Science Adviser",
 "A senior adviser who brings models to ministers during emergencies and climate negotiations. Institutional archetype.",
 "Ministers need the best estimate today, with its error bars.",
 "Speaks for the policy institutions that consume simulation results.",
 "Receptive to model weighting and interpretability.","Closed to ignoring models in emergencies.")
assert list(A)==[ID[k] for k in ORDER]
