# Quanta archetypes. ratings: 42 entries "a,b[,c]|openness" in topic order (see topics.py).
A = {}
def a(i,name,about,me,why,open_,closed,r):
    A[i]=dict(name=name,about=about,me=me,why=why,open=open_,closed=closed,r=[x.strip() for x in r.split(";") if x.strip()])
a("qnt-string","The String Theorist",
 "A high-energy theorist who sees string theory and holography as the best route to quantum gravity and a unified theory.",
 "Holography taught us that spacetime is a hologram of entanglement.",
 "Holds Strings, Quantum gravity, Emergent spacetime, Preserved information, Final theory, Beauty as a guide, Non-empirical support and Earned dominance because string theory's internal consistency and its black-hole results are the deepest clues available (§3.8–§3.11, §3.25, §3.27, §3.29, §3.37).",
 "Receptive to emergent and information-theoretic views of spacetime and to dynamical dark energy.",
 "Closed to information loss, the 'crisis' story and the charge of monoculture.",
 "30,40,-40|55;50,20|60;-40,60|55;20,40|60;20,50|60;40,30|60;-20,60|55;95,-40,10|25;90,-70|30;-50,85|35;95,-80|25;75,-40|50;20,60|55;60,-20|55;-30,65|50;70,-30|50;65,-30|50;60,-20|55;65,-20|55;20,30|60;40,40|60;50,30|60;55,30|55;70,-30|45;80,-30|40;80,-20|45;80,-40|40;60,-20|55;20,75|40;30,60|60;-60,85|35;40,50|60;60,40|55;65,-10|55;10,40|60;40,40|60;85,-60|30;70,10|55;30,40|60;60,20|55;50,20|60;30,50|60")
a("qnt-loop","The Loop Quantum Gravity Theorist",
 "A relativist who quantises geometry directly, insists on background independence and is sceptical of string theory's dominance.",
 "Space is woven from loops; there is no stage, only the actors.",
 "Holds Loops, Quantum gravity, Passage, No beginning, Philosophy useful and Monoculture because general relativity's lesson is background independence and the field needs a plurality of approaches (§3.8, §3.14, §3.20, §3.35, §3.37).",
 "Receptive to relational readings of quantum mechanics and to testability demands.",
 "Closed to the multiverse, anthropic reasoning and string theory's claim to have earned its lead.",
 "30,-40,0|55;20,50|60;-10,40|60;10,50|60;75,-50|45;20,40|60;55,30|55;-40,95,40|25;85,-60|35;45,50|55;65,-20|50;60,10|60;50,30|60;-30,80|45;-20,60|55;-20,60|50;-50,75|40;-40,70|45;50,-10|60;-40,80|40;50,30|60;30,55|55;-20,60|55;-30,65|50;40,30|55;40,40|60;10,50|55;20,40|55;65,-30|45;60,30|55;70,-30|45;10,70|55;30,50|60;50,20|60;85,-70|35;10,70|55;-70,90|25;40,40|60;30,40|60;30,60|55;60,10|60;-20,70|50")
a("qnt-everettian","The Everettian",
 "A foundations theorist who takes the Schrödinger equation literally: no collapse, a real universal wavefunction, many branching worlds.",
 "Every outcome happens; we just find ourselves in one branch.",
 "Holds Many worlds, Ontic, No collapse, Local, Interpretation matters, Deterministic, Physical observer and Block time because unitary quantum mechanics, read literally, needs nothing added (§3.1–§3.7, §3.14).",
 "Receptive to emergent spacetime, the multiverse and the value of philosophy.",
 "Closed to physical collapse, agent-centred readings and 'shut up and calculate'.",
 "-40,95,-20|25;90,-60|30;-80,95|25;-30,80|40;90,-70|30;90,-60|30;-70,90|30;40,20,20|60;60,-20|55;30,50|60;75,-40|45;50,10|60;40,20|60;80,-50|40;-10,50|60;50,10|60;75,-50|40;60,-20|50;30,40|60;20,30|60;30,30|65;65,20|50;30,40|60;30,30|60;40,40|60;40,30|60;20,40|60;40,20|60;30,50|55;50,40|60;20,50|60;30,50|60;70,30|55;-30,60|50;85,-70|35;30,40|60;20,30|60;50,30|60;30,30|65;50,40|60;50,20|60;30,40|60")
a("qnt-bohmian","The Bohmian",
 "A mathematical physicist in the de Broglie–Bohm tradition: real particles with definite positions, a guiding wave, open nonlocality and rigour.",
 "Particles have positions all the time; the wave tells them where to go.",
 "Holds Pilot wave, Ontic, Nonlocal, Interpretation matters, Deterministic, Rigour, Information derivative and Philosophy useful because a clear ontology and rigorous mathematics are what physics owes its users (§3.1, §3.4, §3.5, §3.30, §3.34).",
 "Receptive to collapse theories as fellow clear ontologies.",
 "Closed to Copenhagen, agent-centred readings and 'it from bit'.",
 "-60,-50,95|25;85,-60|35;-30,60|50;95,-70|25;95,-80|25;85,-50|35;-70,90|30;10,10,30|60;40,20|60;60,10|55;50,10|60;40,20|60;30,30|65;40,30|60;-10,40|60;30,30|60;-20,40|55;-20,40|55;30,30|60;20,20|65;30,30|65;70,-20|50;-10,30|60;0,40|60;40,30|60;20,40|60;-20,50|55;20,30|60;60,-20|50;85,-40|35;60,-10|55;10,60|60;60,30|55;-70,85|35;90,-70|30;0,60|55;-40,65|45;40,40|60;20,40|60;20,60|55;40,20|60;-10,50|60")
a("qnt-qbist","The QBist Operationalist",
 "A quantum-information theorist who reads quantum states as an agent's degrees of belief and the theory as a tool for agents.",
 "A quantum state is my bet, not the world's furniture.",
 "Holds Copenhagen, Epistemic, Local, Special observer and It from bit because quantum theory is best understood as a calculus for agents' expectations (§3.1, §3.2, §3.4, §3.7, §3.34).",
 "Receptive to indeterminism and passage, and to information-theoretic reconstructions.",
 "Closed to a real wavefunction and to treating observers as just systems.",
 "85,-50,-60|35;-70,90|30;-40,40|55;-40,75|40;60,-20|55;-40,70|45;90,-60|30;20,20,30|60;50,10|60;20,50|60;40,10|60;40,20|60;30,20|65;-40,65|45;-10,30|65;40,20|60;-30,50|55;-20,40|60;10,40|60;10,10|65;30,30|65;30,30|65;20,30|65;20,30|65;-20,60|55;20,40|60;30,30|60;30,30|60;50,10|60;30,40|60;20,40|60;30,50|60;20,50|60;85,-60|35;70,-40|45;20,50|60;-10,40|60;40,40|60;30,40|60;40,40|60;60,10|60;20,40|60")
a("qnt-collapse","The Collapse Theorist",
 "A foundations physicist who thinks the wavefunction physically collapses — perhaps triggered by gravity — and that this can be tested.",
 "Big things don't stay in superposition, and I want to know why.",
 "Holds Physical collapse, Ontic, Nonlocal, Indeterministic, Classical gravity, Information lost, Fundamental spacetime and Required testability because definite outcomes need new dynamics that experiments can catch (§3.3, §3.6, §3.9, §3.11, §3.29).",
 "Receptive to Penrose-style cosmology without a beginning and to the role of beauty.",
 "Closed to many worlds and to observers playing a special role.",
 "-30,-60,10|45;85,-60|35;95,-80|25;70,-30|45;90,-70|30;-50,85|35;-60,80|35;-30,0,40|55;-40,70|40;60,-30|50;-30,70|45;50,10|60;30,30|60;40,60|55;-10,50|60;-20,50|55;-30,50|55;-40,60|50;60,-10|55;-30,65|50;40,30|60;70,-10|50;0,40|60;-10,40|60;50,20|60;30,40|60;60,10|55;30,30|60;80,-50|40;50,40|60;60,-10|55;0,70|55;40,50|60;-50,70|45;75,-50|45;20,50|60;-40,60|50;30,40|60;30,30|65;30,50|60;40,20|60;0,50|60")
a("qnt-phenomenologist","The Particle Phenomenologist",
 "A theorist who works closely with collider experiments, computing what the data can test and arguing for the next machine.",
 "Show me a prediction the next run can check.",
 "Holds Shut up and calculate, Dark-matter particles, Naturalness as a guide, Symmetry, Build the collider, Required testability, Intuition and Collective credit because physics progresses by predictions confronted with data (§3.5, §3.12, §3.23, §3.28–§3.30, §3.39).",
 "Receptive to effective-field-theory thinking and to big science.",
 "Closed to non-empirical confirmation and to waiting on a collider.",
 "60,10,-30|55;20,30|65;-20,40|60;20,30|65;-40,70|45;20,30|65;10,40|65;50,10,20|60;70,-30|50;30,30|65;60,-20|55;85,-50|40;50,30|60;20,20|65;-10,40|60;70,-20|55;-20,40|55;-30,50|55;50,20|60;20,20|65;50,40|60;40,20|60;75,-20|45;50,20|55;20,70|50;75,-20|50;40,40|60;90,-60|30;75,-50|40;-10,80|45;20,50|60;40,50|60;60,40|55;-10,50|60;-40,65|50;80,-20|45;40,30|60;50,50|60;80,-30|45;50,40|60;50,20|60;70,-10|50")
a("qnt-cosmologist","The Standard-Model Cosmologist",
 "A theoretical cosmologist working within ΛCDM and inflation, comfortable with anthropic and multiverse reasoning where the physics leads.",
 "The CMB is the cleanest data set we have, and it says inflation plus cold dark matter.",
 "Holds Established inflation, Dark-matter particles, Cosmological constant, Multiverse as science, Legitimate anthropics, Fine-tuning puzzle, Beginning, New physics in the Hubble tension and the Past Hypothesis because precision cosmology rewards the standard model and takes its extensions seriously (§3.12–§3.13, §3.16–§3.22).",
 "Receptive to evolving dark energy and early-dark-energy fixes.",
 "Closed to modified gravity and to dismissing inflation as untestable.",
 "40,40,-20|60;30,30|65;-20,40|60;20,30|65;20,50|60;20,30|65;-10,50|60;40,20,30|60;70,-30|50;20,40|60;60,-20|55;90,-60|30;65,40|50;30,20|65;-20,60|55;90,-60|30;60,-20|50;65,-20|50;70,-20|50;60,20|55;60,50|55;75,10|50;40,30|60;20,30|60;40,40|60;50,30|60;40,30|60;50,30|60;50,40|55;20,50|65;10,60|55;50,50|60;50,40|60;20,40|60;30,30|65;70,20|55;30,30|60;50,40|60;50,30|60;60,40|55;50,20|60;50,30|60")
a("qnt-critic","The Contrarian Critic",
 "A theorist-turned-critic who argues that fundamental physics has lost its way through untestable theories, aesthetics and groupthink.",
 "If no experiment can prove you wrong, you're not doing physics.",
 "Holds Required testability, Beauty misleading, Naturalness failed, Crisis, Monoculture, Restrain hype, Multiverse not science, Anthropic cop-out, No fine-tuning puzzle, Supersymmetry unlikely and Wait on the collider because theory without tests drifts into fashion (§3.17–§3.19, §3.23–§3.24, §3.27–§3.29, §3.31, §3.37, §3.40).",
 "Receptive to superdeterminism and to open competition for funding.",
 "Closed to non-empirical confirmation and to bold public claims.",
 "20,-30,20|55;50,20|60;20,30|60;-30,70|45;75,-50|45;80,-40|40;-30,60|55;-40,-10,50|50;40,30|60;40,40|60;40,30|60;40,40|55;40,40|60;40,30|60;-10,40|60;-10,60|50;-60,90|25;-60,85|30;-60,75|40;20,20|60;30,50|55;50,20|60;-60,85|30;-60,80|35;30,40|60;20,50|60;-70,90|25;-50,80|35;95,-80|20;60,40|55;90,-60|30;30,60|55;50,40|60;-20,50|60;60,-20|55;-20,60|50;-60,90|25;60,20|55;20,40|60;-40,90|30;40,30|60;-30,65|50")
a("qnt-emergentist","The Emergentist",
 "A condensed-matter-minded theorist who thinks new laws emerge at every level, symmetries are often emergent and there may be no final theory.",
 "More is different — and the vacuum may be the most complex material of all.",
 "Holds Emergence, Effective tower, Emergent symmetry, Emergent spacetime, Other routes to quantum gravity, Dynamical arrow and Small science because universality and emergence, not reduction, explain most of physics (§3.8, §3.10, §3.22, §3.25–§3.26, §3.33, §3.36).",
 "Receptive to AI as a tool and to open competition.",
 "Closed to reductionism, a final theory and flagship colliders.",
 "50,0,-10|60;20,30|65;-10,40|60;10,30|65;-10,50|60;10,30|65;-20,50|60;-20,0,70|50;50,20|60;-20,75|45;50,10|60;60,20|60;40,30|60;20,30|65;-10,40|60;40,30|60;-20,50|55;-20,50|55;-10,50|60;10,20|65;30,40|60;20,60|55;-30,60|50;-20,50|55;-60,90|30;-40,85|35;-20,60|55;-40,65|45;60,-10|55;-20,70|50;30,40|60;20,70|55;-70,95|25;20,40|60;20,30|60;-50,85|35;-30,60|50;40,40|60;20,40|60;20,60|55;60,20|60;-20,60|50")
a("qnt-lab-director","The Big-Lab Director",
 "An institutional archetype: the director of a major international laboratory, responsible for flagship facilities, collaborations of thousands and a decades-long roadmap.",
 "Our job is to make sure the next generation has a machine to work on.",
 "Holds Build the collider, Big science, Community roadmap, Collective credit, Engage boldly, Healthy field, AI as discoverer and Structural barriers because a laboratory lives on long-term commitments, public support and people (§3.28, §3.31–§3.32, §3.36, §3.39–§3.42).",
 "Receptive to most physics positions; leaves interpretation to others.",
 "Closed to the crisis narrative and to waiting on new facilities.",
 "40,10,-10|60;20,20|70;0,30|70;10,30|70;-10,50|60;10,20|70;0,40|65;30,10,20|65;50,10|65;20,30|65;40,10|65;75,-30|50;40,30|60;10,10|70;-10,30|70;50,10|60;-10,30|60;-10,30|60;30,20|65;10,10|70;50,40|60;20,20|70;50,20|60;40,30|60;40,40|60;60,10|60;30,30|65;95,-80|20;70,-30|50;10,40|65;-60,75|40;60,40|60;40,40|65;10,30|65;10,30|65;95,-50|25;10,20|70;30,60|60;85,-40|35;80,-30|45;65,10|55;90,-50|30")
a("qnt-programme-officer","The Funding Programme Officer",
 "An institutional archetype: a programme officer at a national science funder who must balance big and small science, accountability, careers and fairness.",
 "Every grant is a bet with public money; I need to explain the odds.",
 "Holds Journals needed, Individual credit, Structural barriers, Community roadmap, Required testability and AI as discoverer because funders answer for quality, careers and equity (§3.29, §3.32, §3.38–§3.39, §3.41–§3.42).",
 "Receptive to almost every theory position — that is not the funder's call.",
 "Closed to unrefereed preprints as the only record and to hype.",
 "20,10,0|70;10,10|75;0,20|75;0,20|75;20,40|65;0,20|75;0,30|70;30,30,30|60;30,20|70;20,20|70;30,10|70;50,10|65;30,30|65;0,10|75;-10,30|70;40,20|65;-20,40|60;-10,30|65;20,20|70;0,10|75;40,40|65;10,20|70;30,30|65;20,30|65;20,40|65;30,20|70;-10,40|65;40,40|55;70,-30|50;30,40|65;30,40|60;60,40|55;30,40|65;10,30|70;30,20|65;50,55|55;10,40|60;-30,75|45;30,60|50;-20,70|50;80,-20|45;80,-10|45")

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
nb("qnt-philcosmo","The Philosopher of Cosmology",
 "A philosopher of cosmology and statistical physics who treats the low-entropy beginning, fine-tuning and observer selection as real explanatory problems.",
 "Why the universe started so special is a question physics raised and has not answered.",
 "Philosophy of cosmology and of statistical mechanics (e.g. Albert, *Time and Chance*, 2000, on the Past Hypothesis).",
 "Holds Boundary condition (§3.22) because the arrow of time traces to a low-entropy initial state, Puzzle (§3.19) because constants poised for complexity call for explanation, and Legitimate (§3.18) because observer selection is a sound inference when the ensemble is real. Added in the 2026-12-02 rules retrofit.",
 "Open to inflation, to the multiverse as a hypothesis and to philosophy-physics collaboration.",
 "Closed to dismissing fine-tuning as a pseudo-problem and to purely dynamical arrows that smuggle in the initial condition.",
 55,D2,{14:"60,40",16:"50,40",17:"50,40",18:"80,-30",19:"80,-30",20:"50,30",22:"85,-30",35:"75,-30"})
nb("qnt-philphys","The Philosopher of Physics",
 "A philosopher of spacetime and physical theory who asks what general relativity and quantum theory actually permit, and who defends philosophy's role inside physics.",
 "If the equations allow a closed timelike curve, the burden is on you to show nature forbids it.",
 "Philosophy of spacetime and of physics (e.g. Merritt, *A Philosophical Approach to MOND*, 2020, on dark matter as a test of method).",
 "Holds Possible (§3.15) because general relativity has solutions with closed timelike curves and consistency conditions remove the paradoxes, and Useful (§3.35) because conceptual clarity has driven foundations work; leans Modified gravity on dark matter (§3.12) as a live methodological rival. Added in the 2026-12-02 rules retrofit.",
 "Open to every interpretation of quantum mechanics as a serious research programme, and to pluralism in quantum gravity.",
 "Closed to the view that philosophy is useless to physics and to declaring questions meaningless by fiat.",
 60,D2,{5:"75,-30",12:"40,60",15:"80,-20",14:"55,40",20:"30,40",35:"90,-60",37:"20,60",10:"40,50"})
nb("qnt-survey","The Survey Astronomer",
 "An observational astronomer on large distance-ladder and survey programmes who has watched exciting signals fade under better calibration.",
 "Before new physics, check the calibration — then check it again with a different method.",
 "Observational cosmology: distance-ladder cross-checks and large galaxy surveys.",
 "Holds Systematics (§3.21) because independent distance indicators disagree among themselves and cross-checks have shrunk claimed tensions before, and Restrain hype (§3.40) because premature announcements (such as early claims of primordial gravitational waves later traced to dust) erode trust. Added in the 2026-12-02 rules retrofit.",
 "Open to the cosmological constant as the working model, to collider and survey big science and to required testability.",
 "Closed to announcing new physics from a single method's tension.",
 55,D2,{13:"70,40",16:"60,30",21:"30,85",29:"75,-20",36:"70,30",38:"30,60",40:"-40,85",12:"60,30"})
nb("qnt-susy","The Supersymmetry Phenomenologist",
 "A particle phenomenologist who still sees supersymmetry and naturalness as the best guides to physics beyond the Standard Model, despite the LHC's null results so far.",
 "The Higgs mass is still unnatural; something has to protect it, and supersymmetry is the most elegant candidate.",
 "Beyond-Standard-Model phenomenology (naturalness and supersymmetry).",
 "Holds Promising (§3.24), Guide (§3.23) and Reliable guide (§3.27) because supersymmetry solves the hierarchy problem, improves gauge-coupling unification and offers dark-matter candidates; it reads the LHC's null results as narrowing, not refuting, the space. Added in the 2026-12-02 rules retrofit.",
 "Open to building the next collider, to dark-matter particles and to string-inspired model building.",
 "Closed to declaring naturalness dead and to the 'crisis' narrative.",
 55,D2,{8:"60,10,20",12:"75,-20",23:"80,-30",24:"85,-30",25:"60,30",26:"70,20",27:"80,-20",28:"75,-20",31:"-30,70",37:"60,30"})
nb("qnt-mlphys","The Machine-Learning Physicist",
 "A theorist using machine learning to search for structures, conjectures and new solutions in theoretical physics.",
 "Models are already finding patterns we missed; the open question is how fast they become collaborators.",
 "Machine learning for theoretical physics.",
 "Holds Discoverer (§3.32) because machine-learning systems have begun to suggest conjectures and solutions humans then prove, and Preprints suffice (§3.38) because the field already lives on the arXiv and open code. Added in the 2026-12-02 rules retrofit.",
 "Open to big collaborations, to open competition for funding and to bold public communication.",
 "Closed to journals as gatekeepers and to dismissing AI as a mere calculator.",
 55,D2,{31:"30,60",32:"85,-20",36:"60,40",38:"80,-30",39:"60,30",40:"60,20",42:"20,60",30:"30,60"})

KEEP={"qnt-string":{8,10,11},"qnt-loop":{8,9,20},"qnt-everettian":{1,3,14},"qnt-bohmian":{1,4,5},"qnt-qbist":{2,7,34},
      "qnt-collapse":{3,6,29},"qnt-phenomenologist":{12,28,30},"qnt-cosmologist":{12,13,16},"qnt-critic":{17,31,37},
      "qnt-emergentist":{25,26,33},"qnt-lab-director":{28,36,39},"qnt-programme-officer":{38,41,42}}
SET=[("qnt-cosmologist",13,0,65,80,"Its profile names the cosmological constant (§3.13) as a holding; the precision-cosmology standard model it defends is Lambda-CDM, so 65 understated it."),
     ("qnt-programme-officer",38,1,75,80,"Its profile names Journals needed (§3.38) as a holding; a funder answerable for quality relies on peer review, so 75 understated it.")]
_retro(KEEP,SET)
