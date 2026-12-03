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

# ======================================================================================================
# Post-hoc rules retrofit — owner-approved 2026-12-02 08:51 CST (America/Chicago).
# Brings this pre-rule skin up to the standing rules adopted later in the run: cap of 3 topics per archetype
# as a central (80+) holder (owner ruling 15), >=1 central holder per topic, >=2 institutional archetypes
# (ruling 5 as applied from Bio onward). Not blind-compromising: the retrofit used only this run's own files,
# the guides already read, and official texts fetched from the open web; no production skin content and no
# earlier reconstruction was consulted. Full change log with reasons: RETROFIT-2026-12-02.md (same folder).
# Method:
#  - NEW: archetypes added below with a(...); ratings = defaults by pole count + per-topic overrides
#    (the matrix method of ruling 13). Openness is one value per new archetype unless overridden.
#  - KEEP: for each original archetype, the topics (by §3 number) on which it stays a central holder —
#    chosen from the holdings its own profile ("Why") names as defining. Every other 80+ value it holds is
#    lowered by new = min(78, old - 8): still a strong holding (>=56), no longer a defining one.
#  - SET: explicit value changes, each with its reason (applied before KEEP-lowering; old value asserted).
# ======================================================================================================
from topics import T as _T
def nb(i,name,about,me,who,why,open_,closed,op,dflt,ov):
    """New archetype from defaults by pole count (dflt: {2:'a,b',3:'a,b,c',4:'a,b,c,d'}) and overrides {sec:'a,b' or 'a,b|op'}."""
    r=[]
    for k,t in enumerate(_T,1):
        s=ov.get(k,dflt[len(t["poles"])])
        if "|" not in s: s=f"{s}|{op}"
        assert len(s.split("|")[0].split(","))==len(t["poles"]),(i,k,s)
        r.append(s)
    import inspect
    if len(inspect.signature(a).parameters)==9: a(i,name,about,me,who,why,open_,closed,";".join(r))
    else: a(i,name,about,me,why+" Grounding: "+who,open_,closed,";".join(r))
RETRO_LOG=[]
def _retro(KEEP,SET):
    for aid,sec,j,old,new,why in SET:
        advs,op=A[aid]["r"][sec-1].split("|"); v=[int(x) for x in advs.split(",")]
        assert v[j]==old,(aid,sec,j,v,old); v2=list(v); v2[j]=new
        A[aid]["r"][sec-1]=",".join(map(str,v2))+"|"+op; RETRO_LOG.append((aid,sec,v,v2,why))
    for aid,secs in KEEP.items():
        for k,s in enumerate(A[aid]["r"],1):
            if k in secs: continue
            advs,op=s.split("|"); v=[int(x) for x in advs.split(",")]
            v2=[min(78,x-8) if x>=80 else x for x in v]
            if v2!=v: A[aid]["r"][k-1]=",".join(map(str,v2))+"|"+op; RETRO_LOG.append((aid,k,v,v2,"cap"))

D2={2:"20,20",3:"20,20,20"}
def nbs(i,name,about,me,why,open_,closed,op,dflt,ov):
    """New archetype for this matrix-built skin: defaults by pole count + overrides; 'Holds at 80+' recomputed below."""
    r=[]
    for k,t in enumerate(_T,1):
        s=ov.get(k,dflt[len(t["poles"])])
        if "|" not in s: s=f"{s}|{op}"
        assert len(s.split("|")[0].split(","))==len(t["poles"]),(i,k,s)
        r.append(s)
    A[i]=dict(name=name,about=about,me=me,why=why+" Holds at 80+: (computed).",open=open_,closed=closed,r=r,kind="archetype")
nbs("sim-perf","The GPU Performance Engineer",
 "An HPC performance engineer who tunes simulation kernels for each new GPU generation and benchmarks real applications.",
 "Peak flops are marketing; time to solution on a real code is the only number that matters.",
 "Holds Native (§3.34) because hand-tuned kernels still beat portability layers on new hardware, Misleading (§3.42) because LINPACK rankings reward a dense-matrix benchmark few science codes resemble, and Brute force (§3.13) because direct simulation at scale removes closure assumptions; leans Keep Fortran/C++ (§3.31). Added in the 2026-12-02 rules retrofit.",
 "Receptive to exascale investment and to resolution-first digital twins.","Closed to judging machines by one benchmark.",
 55,D2,{11:"70,30",13:"80,20",24:"70,40",31:"75,20,30",33:"-20,70",34:"20,85",42:"-20,80"})
nbs("sim-repro","The Reproducibility Editor",
 "A journal reproducibility editor who runs artifact evaluation for computational papers.",
 "Give me the code, the inputs and the environment, and I should get your figure.",
 "Holds Bitwise (§3.4) where it can be had and Review (§3.8) because a computational result is only as good as the code behind it; leans Restrict on AI-written research code until it can be reviewed (§3.20). Added in the 2026-12-02 rules retrofit.",
 "Receptive to open code, software citation and archiving outputs.","Closed to unreviewed code behind published results.",
 55,D2,{4:"85,-20",7:"75,-20",8:"85,-30",20:"-20,70",28:"70,20",30:"75,-10",35:"70,10"})
nbs("sim-aistartup","The AI-for-Science Founder",
 "The founder of a start-up selling machine-learned surrogates and AI coding tools to engineering and physics teams, running everything on commercial cloud.",
 "The surrogate is a thousand times faster; the solver becomes the training-data generator.",
 "Holds Replace (§3.15), Welcome (§3.20) and Cloud (§3.33) because learned surrogates and AI-written code already cut cost and time, and elastic cloud suits bursty workloads better than national queues. Added in the 2026-12-02 rules retrofit.",
 "Receptive to foundation models, AI weather forecasting and simulation-based inference.","Closed to national-centre monopolies and to blanket bans on AI-written code.",
 50,D2,{6:"75,-10",15:"80,-20",17:"75,20",19:"75,-10",20:"85,-20",31:"-10,30,70",33:"80,-30",21:"20,60"})
nbs("sim-educator","The Computational Physics Educator",
 "A physics lecturer who built a department's computational curriculum around Python, notebooks and open codes.",
 "Every physics graduate should be able to write, test and share a simulation.",
 "Holds Core (§3.40), Python over compiled kernels (§3.31) and Open source (§3.35) because students learn by reading and changing real code, and teaching depends on tools anyone can install. Added in the 2026-12-02 rules retrofit.",
 "Receptive to RSE careers, code review and software citation.","Closed to computation as an optional extra.",
 60,D2,{7:"70,10",8:"65,20",29:"70,30",30:"65,20",31:"10,40,80",35:"80,-30",40:"85,-30",42:"30,50"})

KEEP={"sim-lattice":{9,10},"sim-dispersive":{9},"sim-climate":{22,23,32},"sim-ml":{6,17,19},"sim-quantum":{12},"sim-tensor":{12},
      "sim-cosmo":{3,26,28},"sim-plasma":{16,18,25},"sim-rse":{7,29,30},"sim-philosopher":{14,21},"sim-centre":{11,24,36},
      "sim-stockpile":{1,37,38},"sim-sceptic":{2,5,41},"sim-adviser":{22,27,39}}
SET=[("sim-cosmo",26,0,75,80,"Its profile defends 'the predictive power of calibrated simulations' (§3.26 is exactly that question); 75 understated it."),
     ("sim-adviser",27,0,70,80,"An adviser who brings models to ministers in emergencies relies on physicists' epidemic and network models; 70 understated Welcome (§3.27).")]
_retro(KEEP,SET)
def _holds(r):
    h=[]
    for i,(s,t) in enumerate(zip(r,_T),1):
        for p,x in zip(t["poles"],[int(v) for v in s.split("|")[0].split(",")]):
            if x>=80: h.append(f"*{p[1].split(' (')[0]}* ({t['name']}, §3.{i})")
    return "; ".join(h) if h else "no pole at 80+"
for _k,_a in A.items(): _a["why"]=_a["why"].split(" Holds at 80+:")[0]+f" Holds at 80+: {_holds(_a['r'])}."
