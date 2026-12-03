# Matter archetypes. Ratings authored as a per-topic matrix (default + overrides), serialised to the standard
# 42-entry "a,b[,c,d]|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design goal (owner request 2026-12-01): spread central (80+) holders evenly — no archetype is central on more than 3 topics.
from topics import T
A = {}
ORDER=["cmt","cme","qhw","inf","syn","dev","sec","pv","nuc","med","reg","fac","rnd","fdr","tto"]
ID={k:"mat-"+v for k,v in dict(cmt="theorist",cme="experimentalist",qhw="quantum-engineer",inf="informatics",syn="solid-state",dev="device",
    sec="security",pv="photovoltaics",nuc="nuclear",med="medical",reg="regulator",fac="facility",rnd="industry-rd",fdr="founder",tto="tech-transfer").items()}
D2=((40,30),60)
M=[
 (D2,{"cmt":((80,-20),45),"cme":((-10,75),50),"inf":((60,20),55),"syn":((20,60),55)}),                       #1 RT SC
 (D2,{"cmt":((85,-30),40),"cme":((20,70),50),"syn":((10,60),55)}),                                          #2 cuprate
 (D2,{"cme":((-50,90),35),"qhw":((60,30),55),"fdr":((65,10),50),"sec":((30,40),60)}),                       #3 Majorana
 (((30,30,30,30),60),{"qhw":((85,10,20,-10),40),"rnd":((40,60,30,20),55),"cme":((20,30,60,10),55),"fdr":((10,20,30,75),45)}), #4 hardware
 (D2,{"dev":((-20,80),45),"cmt":((70,10),55),"inf":((60,20),55)}),                                          #5 2D
 (D2,{"cme":((10,75),50),"qhw":((70,10),55),"cmt":((50,40),60)}),                                           #6 topological
 (D2,{"qhw":((85,-30),40),"fdr":((75,0),50),"cme":((-20,75),45),"dev":((10,60),55)}),                       #7 timelines
 (D2,{"syn":((-40,90),35),"inf":((80,-10),45),"cme":((20,60),55)}),                                         #8 GNoME
 (D2,{"inf":((80,-10),45),"syn":((20,70),50),"cmt":((20,75),50)}),                                          #9 DFT
 (D2,{"inf":((85,-20),45),"rnd":((20,65),50),"fac":((70,10),55)}),                                          #10 databases
 (D2,{"tto":((80,-10),45),"sec":((70,0),55),"cmt":((-10,75),45),"cme":((10,65),55)}),                       #11 mission
 (((30,30,30),60),{"sec":((40,85,40),40),"syn":((70,30,30),55),"pv":((30,30,60),55)}),                     #12 critical
 (D2,{"med":((80,-10),45),"fac":((70,10),55),"cme":((65,10),55),"fdr":((-10,60),50)}),                      #13 helium
 (D2,{"fac":((85,-20),45),"cme":((10,65),50),"inf":((70,10),55)}),                                          #14 facility data
 (D2,{"dev":((-30,85),40),"rnd":((65,20),55),"fdr":((60,10),55)}),                                          #15 Moore
 (D2,{"sec":((-30,80),40),"dev":((70,10),50)}),                                                             #16 litho
 (D2,{"sec":((85,-30),40),"fdr":((-10,65),50),"dev":((60,20),55)}),                                         #17 chips policy
 (D2,{"dev":((-20,80),45),"cmt":((65,10),55),"inf":((50,20),60)}),                                          #18 beyond Si
 (D2,{"rnd":((80,-10),45),"dev":((20,60),55),"fdr":((60,10),55)}),                                          #19 optics
 (D2,{"fdr":((80,-20),45),"dev":((0,75),50),"rnd":((50,40),60)}),                                           #20 neuromorphic
 (D2,{"fdr":((70,10),55),"rnd":((20,65),50),"tto":((60,20),55)}),                                           #21 open chip
 (D2,{"pv":((85,-30),40),"syn":((10,70),50),"cme":((20,60),55)}),                                           #22 perovskite
 (D2,{"pv":((80,-10),45),"nuc":((-20,75),45),"sec":((40,50),60)}),                                          #23 solar grid
 (D2,{"fdr":((85,-20),40),"cme":((30,60),55),"fac":((60,20),55)}),                                          #24 HTS
 (D2,{"nuc":((85,-30),40),"pv":((-30,75),45),"sec":((60,20),55)}),                                          #25 SMR
 (D2,{"nuc":((85,-40),40),"pv":((10,70),50),"sec":((70,10),55),"reg":((50,20),60)}),                        #26 nuclear
 (D2,{"pv":((80,0),50),"rnd":((20,60),55),"fdr":((70,10),55)}),                                             #27 storage
 (D2,{"fdr":((65,10),55),"pv":((-30,75),45),"nuc":((-10,60),55)}),                                          #28 SBSP
 (D2,{"med":((80,10),45),"reg":((20,70),50)}),                                                              #29 proton
 (D2,{"reg":((-20,80),45),"med":((65,30),55)}),                                                             #30 FLASH
 (D2,{"reg":((90,-50),35),"nuc":((-40,80),40),"med":((60,20),55)}),                                         #31 LNT
 (D2,{"med":((80,10),50),"reg":((30,60),55)}),                                                              #32 low-field MRI
 (D2,{"reg":((85,-30),40),"med":((75,-10),45),"dev":((70,-10),50)}),                                        #33 RF
 (D2,{"nuc":((75,20),50),"fdr":((10,70),55),"med":((50,50),60),"fac":((60,30),55)}),                        #34 isotopes
 (D2,{"rnd":((85,-10),45),"fdr":((-10,75),45),"tto":((30,60),55)}),                                         #35 corporate labs
 (D2,{"fdr":((85,-30),40),"tto":((-20,80),40)}),                                                            #36 spin-out
 (D2,{"tto":((-10,80),45),"fdr":((70,40),55),"sec":((30,60),55)}),                                          #37 deep tech
 (D2,{"fac":((85,-10),45),"cme":((20,65),50),"syn":((30,60),55)}),                                          #38 neutrons
 (D2,{"fac":((80,10),50),"cmt":((10,60),55),"cme":((30,50),60)}),                                           #39 light sources
 (D2,{"rnd":((80,-10),45),"cmt":((-10,75),45),"dev":((75,0),50),"tto":((70,0),55)}),                        #40 prestige
 (D2,{"qhw":((80,-10),50),"cmt":((-10,75),45),"rnd":((75,10),50),"fdr":((70,0),55)}),                       #41 degrees
 (D2,{"cme":((85,-40),35),"fdr":((-20,65),45),"reg":((70,10),55),"syn":((75,-10),45)}),                     #42 hype
]
assert len(M)==len(T)==42
def val(i,k): (d,ov)=M[i]; return ov.get(k,d)
def ratings(k): return [",".join(map(str,val(i,k)[0]))+f"|{val(i,k)[1]}" for i in range(len(T))]
def holds(k):
    h=[]
    for i,t in enumerate(T):
        for p,x in zip(t["poles"],val(i,k)[0]):
            if x>=80: h.append(f"*{p[1].split(' (')[0]}* ({t['name']}, §3.{i+1})")
    return "; ".join(h) or "no pole at 80+"
def a(k,name,about,me,why,open_,closed):
    A[ID[k]]=dict(name=name,about=about,me=me,why=f"{why} Holds at 80+: {holds(k)}.",open=open_,closed=closed,r=ratings(k),kind="archetype")
a("cmt","The Correlated-Electron Theorist","A condensed-matter theorist who works on the Hubbard model, cuprates and hydride superconductors.",
 "The Hubbard model knows the answer; we are learning to ask it.","Believes theory is close to explaining and predicting superconductors, and defends curiosity-driven, fundamentals-first physics.",
 "Receptive to 2D channels and flagship facilities.","Closed to mission-only funding and to skills-first degrees.")
a("cme","The Quantum-Materials Experimentalist","An experimentalist who grows and measures quantum materials and has watched several headline claims collapse.",
 "Show me the raw data, the controls and the replication.","Holds the evidential line on Majorana claims and press-release hype.",
 "Receptive to neutral-atom hardware and compact neutron sources.","Closed to near-term quantum timelines and to press releases that outrun papers.")
a("qhw","The Quantum Hardware Engineer","An engineer at a superconducting-qubit company building error-corrected processors.",
 "Error correction is now an engineering problem.","Champions superconducting circuits, near-term timelines and engineering-heavy training.",
 "Receptive to topological devices and Majorana progress.","Closed to 'decades away' scepticism.")
a("inf","The Materials Informatics Researcher","A computational materials scientist who builds ML models on open DFT databases.",
 "The next superconductor is already in a database; we have to find it.","Champions ML-driven discovery, DFT screening and open data.",
 "Receptive to curiosity-driven work and facility data sharing.","Closed to proprietary data silos.")
a("syn","The Solid-State Synthesis Chemist","A synthetic materials chemist and crystallographer who makes and characterises new inorganic compounds.",
 "A compound exists when someone has made it and solved its structure.","Holds that AI-predicted crystals are overstated until synthesised and checked.",
 "Receptive to substitution of critical elements and neutron facilities.","Closed to discovery claims without characterisation.")
a("dev","The Semiconductor Device Engineer","A process and device engineer at a leading-edge logic fab.",
 "Silicon has been declared dead every decade since 1980.","Holds that silicon scaling continues and that 2D-material hype is overdone.",
 "Receptive to lithography concentration and industrial policy.","Closed to beyond-silicon timelines.")
a("sec","The Technology-Security Adviser","A government adviser on semiconductor and critical-materials supply chains. Institutional archetype.",
 "Supply chains are national security.","Speaks for the state's interest in supply security and industrial policy.",
 "Receptive to mission-driven research and nuclear power.","Closed to leaving strategic supply to markets.")
a("pv","The Photovoltaics Researcher","A solar-cell physicist developing perovskite-silicon tandems.",
 "Cheap photons beat every other energy source.","Champions perovskites, solar-led grids and long-duration storage.",
 "Receptive to recycling of critical materials.","Closed to SMR economics and space-based solar.")
a("nuc","The Nuclear Engineer","A reactor physicist working on small modular reactor design and licensing.",
 "Firm, clean power is not optional.","Champions SMRs and nuclear's role, and doubts LNT at low doses.",
 "Receptive to reactor-based isotopes.","Closed to solar-only grids.")
a("med","The Clinical Medical Physicist","A hospital medical physicist responsible for radiotherapy and MRI.",
 "Physics is how the dose lands where it should.","Champions proton therapy, low-field MRI and helium security.",
 "Receptive to FLASH trials and LNT-based protection.","Closed to demands for randomised evidence before any expansion.")
a("reg","The Radiation-Protection Regulator","A senior official at a national radiation-protection authority. Institutional archetype.",
 "Prudence is our job description.","Speaks for the regulator: LNT, RF safety within limits, and caution on FLASH.",
 "Receptive to hype controls.","Closed to threshold and hormesis claims.")
a("fac","The Neutron and Light-Source Facility Director","The director of a national neutron and synchrotron user facility. Institutional archetype.",
 "A facility is a promise to ten thousand users.","Speaks for big user facilities: flagship sources, upgrades and open facility data.",
 "Receptive to helium conservation and HTS magnets.","Closed to spreading budgets thinly.")
a("rnd","The Industrial Research Lab Head","The head of a corporate research laboratory in photonics and semiconductors. Institutional archetype.",
 "The transistor came from a corporate lab, and it can happen again.","Speaks for corporate research: revive basic research, optics now, value applied physics.",
 "Receptive to trapped-ion hardware and industry-skills degrees.","Closed to forced data openness.")
a("fdr","The Deep-Tech Startup Founder","A physicist-founder of a venture-backed hardware startup in HTS magnets and neuromorphic chips.",
 "Atoms are hard, which is why the prize is big.","Champions HTS magnets, neuromorphic hardware and low university equity.",
 "Receptive to photonic quantum computing and space solar.","Closed to slow, risk-averse funding.")
a("tto","The University Technology-Transfer Director","The head of a university technology-transfer office. Institutional archetype.",
 "Public money built this IP; the public should share the upside.","Speaks for universities: mission-driven research, fair equity and patient public capital.",
 "Receptive to open chip design and applied prestige.","Closed to giving away equity.")
assert list(A)==[ID[k] for k in ORDER]
from collections import Counter
