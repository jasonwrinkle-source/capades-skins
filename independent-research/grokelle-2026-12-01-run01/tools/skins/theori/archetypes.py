# Theori archetypes. ratings: 42 entries "a,b[,c]|openness" in topic order.
A = {}
def a(i,name,about,me,why,open_,closed,r):
    A[i]=dict(name=name,about=about,me=me,why=why,open=open_,closed=closed,r=[x.strip() for x in r.split(";") if x.strip()])
a("thr-platonist","The Platonist",
 "A realist in the tradition of Gödel who holds that mathematical objects exist and mathematicians discover truths about them.",
 "The primes were infinite before anyone counted them.",
 "Holds Platonism, Discovered, Truth outruns proof and a determinate Continuum Hypothesis because mathematical truth is objective and prior to proof (§3.1–§3.3, §3.11).",
 "Receptive to structuralist and aesthetic arguments and to the value of understanding.",
 "Closed to nominalism, potential-only infinity and proofs nobody understands.",
 "90,-70,10|35;90,-60|35;90,-60|35;85,-50|40;70,-20|50;90,-40|40;80,20,-20|50;80,-10,10|45;85,-50|40;80,-30|45;90,-50|35;85,-30|45;60,30|55;80,10|50;40,60|60;30,30|60;20,40|60;50,40|60;40,50|60;70,20,30|55;60,20|60;85,-20|45;80,-30|45;30,60|60;60,30|60;50,30|60;30,40|60;-10,60|55;-40,85|40;80,-10|50;20,40|60;40,30|60;30,30|65;80,-20|50;20,40|60;40,30|60;30,50|60;50,40|60;60,30|60;-10,40|60;50,20|60;40,40|60")
a("thr-formalist","The Formalist",
 "A Hilbert-style formalist who treats mathematics as the rigorous manipulation of formal systems and prizes consistency and proof.",
 "Show me the axioms and the derivation; the rest is commentary.",
 "Holds Truth is proof, Certainty and Rigor first because mathematics is defined by formal derivation (§3.3, §3.15, §3.19); sees mathematics as a language (§3.7).",
 "Receptive to formal verification and to set-theoretic foundations.",
 "Closed to speculation, to experimental 'knowledge' and to Platonist metaphysics.",
 "-30,60,40|55;-40,80|45;-50,80|45;60,-10|55;-10,60|55;10,50|60;10,20,80|50;80,30,10|50;80,-40|45;75,-20|50;-20,70|50;40,20|60;80,-30|45;50,40|55;85,-10|45;70,-20|55;70,-10|55;-20,80|45;85,-40|40;30,75,40|50;40,30|60;50,30|60;20,60|55;40,40|65;50,30|60;40,40|65;30,40|65;40,30|60;70,-10|50;30,60|55;50,20|60;40,30|60;30,30|65;60,20|60;30,30|60;30,40|60;20,60|55;30,50|60;80,-10|50;20,40|60;50,20|60;40,40|60")
a("thr-constructivist","The Constructivist",
 "An intuitionist or Bishop-style constructivist for whom existence means construction and excluded middle is not a law.",
 "If you claim it exists, show me how to build it.",
 "Holds Constructive, Potential infinity, Restrict choice and Type theory because proofs must carry constructions (§3.4, §3.8–§3.10).",
 "Receptive to formal proof (proofs as programs) and to the view that foundations matter.",
 "Closed to completed infinities, the axiom of choice and unprovable 'truths'.",
 "-20,40,30|55;-30,80|45;-70,90|35;-80,90|30;20,40|60;20,50|60;40,20,40|60;-40,85,30|40;-60,95|30;-60,85|35;-70,75|40;-50,70|45;85,-30|45;30,60|55;40,70|55;50,20|55;70,-10|55;-10,70|50;70,-10|55;40,70,30|55;40,40|60;50,40|60;40,40|60;40,50|60;-10,70|55;40,40|65;20,50|65;30,40|60;40,50|55;50,40|60;30,40|60;60,20|60;30,30|65;60,30|60;20,40|60;40,30|60;40,40|60;20,50|65;60,30|60;20,40|60;40,30|60;50,30|60")
a("thr-structuralist","The Structuralist",
 "A category-minded mathematician in Grothendieck's spirit, for whom mathematics is the study of structures and the maps between them.",
 "Do not look at the object; look at how it relates to everything else.",
 "Holds Structuralism, Category theory, Abstraction and Theory building because general frameworks reveal what matters (§3.1, §3.8, §3.24, §3.25).",
 "Receptive to Platonist and aesthetic arguments and to curiosity-led funding.",
 "Closed to concrete-only approaches and to proofs without understanding.",
 "10,10,90|45;50,40|60;40,40|60;70,-10|55;50,40|60;60,30|60;40,50,40|60;10,40,90|40;70,30|55;70,-10|55;10,60|55;50,20|60;60,30|55;50,30|60;20,85|40;40,30|60;50,30|60;20,60|60;40,60|60;80,30,30|50;50,30|60;85,-30|45;80,-20|50;-40,95|30;95,-50|30;60,40|55;20,40|60;10,50|60;-30,80|45;85,-10|45;20,40|60;50,30|60;20,40|60;85,-30|40;-10,60|55;40,30|60;40,30|60;40,40|60;50,30|60;10,40|60;20,50|60;40,40|60")
a("thr-formalizer","The Formalizer",
 "A proof-assistant builder (in the line of Voevodsky and the Lean community) who wants mathematics machine-checked.",
 "If Lean accepts it, I believe it.",
 "Holds Type theory, Future standard, Fully legitimate computer proof and Formal check because human checking is fallible (§3.8, §3.16, §3.17, §3.20); thinks the literature is error-prone (§3.21).",
 "Receptive to AI progress, collaboration and open publishing.",
 "Closed to the view that formal proof is a niche tool or that computer proofs are second-class.",
 "10,30,50|60;30,50|60;20,60|60;50,20|60;30,40|65;50,30|60;50,20,60|60;10,90,40|40;70,40|55;70,20|55;20,50|60;40,30|60;85,-20|40;40,60|55;75,40|50;90,-60|30;95,-70|25;10,70|55;85,-20|45;30,90,10|40;-20,85|40;50,40|60;40,40|60;40,50|60;60,30|60;20,90|40;20,60|60;70,20|55;70,30|50;20,85|40;40,50|60;85,-20|45;30,40|60;60,40|60;30,40|60;40,30|60;50,30|60;20,50|65;60,30|60;70,-10|55;40,30|60;50,30|60")
a("thr-problem-solver","The Problem Solver",
 "A combinatorialist in Erdős's mould who loves hard, concrete problems and works with many collaborators.",
 "A good problem is worth a thousand theories.",
 "Holds Problem solving, Concrete examples and Collaboration because progress comes from attacking specific problems together (§3.24, §3.25, §3.26); values competitions (§3.41).",
 "Receptive to experimental evidence and to Platonist talk of discovery.",
 "Closed to pure theory-building and to the view that competitions distort.",
 "70,-20,10|50;85,-30|45;70,-10|55;50,20|60;30,40|65;70,20|60;40,60,10|60;50,10,-20|55;80,-20|50;60,10|60;30,30|65;30,30|65;-20,80|45;50,20|60;50,60|60;60,20|60;20,50|60;70,20|55;30,60|55;80,10,30|50;50,30|60;80,-20|50;85,-30|45;95,-40|30;-30,85|40;30,85|40;40,50|60;20,60|55;-10,70|55;70,-10|55;30,40|60;40,40|60;50,20|60;80,-20|50;-10,50|55;40,30|60;30,40|60;60,30|55;60,30|60;10,40|60;90,-50|35;40,40|60")
a("thr-aesthete","The Aesthete",
 "A Hardy-style pure mathematician for whom mathematics is an art valued for beauty and seriousness, not use.",
 "Beauty is the first test: there is no permanent place in the world for ugly mathematics.",
 "Holds Art, Intrinsic worth, Beauty guides and Curiosity funding because mathematics is valuable like art (§3.7, §3.22, §3.23, §3.34); doubts machine proofs (§3.16, §3.29).",
 "Receptive to Platonism and to lone, deep work.",
 "Closed to use-based justifications, opaque machine proofs and military work.",
 "85,-60,20|40;80,-40|45;70,-20|55;60,-10|60;40,30|60;70,20|60;20,90,10|40;30,-10,40|60;70,-20|55;50,10|60;50,20|60;50,20|60;-10,70|55;50,20|60;20,85|40;-50,80|35;-40,75|40;20,60|55;40,50|60;85,-20,20|45;50,20|60;95,-70|25;95,-70|25;30,60|60;70,30|55;70,30|55;85,-40|35;-40,80|40;-70,95|30;90,-40|40;30,40|60;30,40|60;70,-20|50;95,-60|30;-30,85|35;20,30|60;-10,70|50;80,-20|45;70,-10|55;-30,70|50;40,30|60;20,60|55")
a("thr-pragmatist","The Pragmatist",
 "A mathematician who judges mathematics by its uses in science and technology and sees it as invented to fit experience.",
 "Mathematics earns its keep by what it lets us do.",
 "Holds Invented, Explicable, Worth through use and Impact funding because mathematics is a tool built from experience (§3.2, §3.5, §3.22, §3.34); embraces technology (§3.40).",
 "Receptive to computer proofs, experimental evidence and AI.",
 "Closed to intrinsic-worth arguments and to high abstraction for its own sake.",
 "-10,50,40|60;-10,80|50;10,50|60;30,30|65;-20,85|40;10,60|60;80,-20,40|50;50,30,20|60;80,-20|50;70,-10|55;-20,60|55;-10,50|60;-30,80|45;70,10|55;70,20|55;80,-40|45;50,20|60;80,-30|45;20,70|55;60,40,40|60;40,30|60;-40,90|35;-20,70|50;70,20|55;-40,85|40;20,70|55;20,50|65;70,10|50;60,10|55;20,80|50;40,40|60;60,20|60;10,50|60;-30,85|40;70,-10|50;50,30|60;60,10|55;20,60|60;-10,70|55;85,-30|40;30,40|60;70,20|55")
a("thr-finitist","The Finitist",
 "A strict finitist (or ultrafinitist) who accepts only what can be computed or exhibited, and doubts infinite totalities.",
 "Infinity is a promise, never a thing.",
 "Holds Potential infinity, Restrict choice, Unjustified large cardinals and Genuinely open consistency because only the finite is secure (§3.4, §3.10, §3.12, §3.14); trusts computation (§3.16, §3.18).",
 "Receptive to computer proofs, experimental evidence and AI tools.",
 "Closed to actual infinity, large cardinals and set-theoretic Platonism.",
 "-60,80,10|40;-40,85|40;-60,85|35;-95,95|20;10,60|55;10,60|55;70,10,40|55;-50,40,-20|45;-40,80|45;-80,85|30;-60,70|40;-90,90|25;70,-10|50;-20,85|40;70,40|55;85,-40|40;60,10|55;80,-20|45;30,60|55;30,60,20|55;-10,70|50;20,60|60;20,60|60;80,-10|50;-60,85|35;40,40|60;20,40|60;85,-30|40;80,-20|45;20,70|50;-20,80|45;70,-10|55;20,40|60;40,40|60;20,40|60;30,40|60;30,40|60;30,40|60;30,50|60;80,-20|45;40,30|60;50,30|60")
a("thr-educator","The Mathematics Educator",
 "A teacher and education researcher who wants mathematics understood, enjoyed and open to all.",
 "Anyone can learn mathematics; how we teach it decides who does.",
 "Holds Developed skill, Teaching and culture, Structural barriers and Lifelong because ability and access are built (§3.27, §3.36, §3.38, §3.42); values understanding (§3.15).",
 "Broadly open; receptive to every view of what mathematics is.",
 "Closed to innate-talent views and to the idea that fear of mathematics is inevitable.",
 "20,20,40|65;40,60|60;30,40|65;40,30|65;60,30|60;50,40|60;50,50,60|55;50,20,20|60;60,30|60;40,20|65;20,30|65;20,30|65;-10,60|60;50,20|60;30,85|40;50,30|60;40,40|60;60,30|55;30,60|55;50,30,40|60;40,30|60;40,50|60;70,20|55;50,40|60;-10,80|45;20,80|50;-40,85|40;20,60|55;-30,85|40;85,10|45;30,60|55;70,10|55;20,50|60;50,40|60;20,40|60;85,-40|35;70,-10|55;-50,90|30;40,60|55;60,20|55;40,50|60;90,-40|35")
a("thr-ai-optimist","The AI Mathematician",
 "A researcher building AI systems for mathematics who expects machines to become research collaborators soon.",
 "The next great theorem may be found by a machine and checked by another.",
 "Holds Transformative, Verified is enough, Formal and tool skills and Fully legitimate computer proofs because machine search plus verification is reliable (§3.16, §3.28–§3.30).",
 "Receptive to formalisation, collaboration and open publishing.",
 "Closed to the view that AI is only a tool and that understanding is required.",
 "10,40,40|60;30,60|60;20,50|60;40,30|60;30,50|60;70,10|55;70,10,40|55;30,70,20|55;70,20|55;60,10|60;10,50|60;30,30|65;60,20|55;40,40|60;80,20|45;95,-80|25;85,-30|40;85,-30|40;30,70|55;20,85,10|45;-20,75|45;30,60|60;20,50|60;70,20|55;40,50|60;20,85|40;40,40|60;95,-70|25;90,-60|30;10,90|35;-30,85|40;75,-10|50;10,50|60;30,60|60;40,30|60;40,30|60;50,30|60;20,50|60;30,50|60;90,-50|35;30,50|60;50,30|60")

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
nb("thr-ethno","The Ethnomathematician",
 "A historian and educator of mathematics in Ubiratan D'Ambrosio's ethnomathematics tradition, who studies the mathematical practices of different cultures and asks who gets to take part.",
 "Every culture counts, measures and reasons; the mathematics in the textbook is one of those traditions, not the only one.",
 "Ethnomathematics (D'Ambrosio, *Ethnomathematics: Link between Traditions and Modernity*, 2006).",
 "Holds Human-contingent (§3.6) because mathematical practices differ across cultures and histories, and Diamond open access (§3.32) because paywalls and fees shut out mathematicians in poorer countries; leans Invented, Structural barriers and Distorting competitions (§3.2, §3.36, §3.41). Added in the 2026-12-02 rules retrofit.",
 "Open to teaching and culture explanations, to collaboration and to concrete, applied mathematics.",
 "Closed to the claim that one form of mathematics is universal and culture-free, and to prestige-journal gatekeeping.",
 55,D2,{2:"-20,70",6:"-40,85",7:"20,30,60",25:"20,60",32:"80,-30",36:"75,-20",38:"-40,75",41:"20,60",42:"75,-20"})
nb("thr-ethics","The Ethics-in-Mathematics Advocate",
 "A mathematician who teaches and campaigns for ethics in mathematics, in the spirit of the Cambridge Ethics in Mathematics Project.",
 "Mathematics is not neutral once it leaves the blackboard; the people who write it should think about where it goes.",
 "The ethics-in-mathematics movement (e.g. the Cambridge Ethics in Mathematics Project).",
 "Holds Duties (§3.37), Refuse (§3.35) and Acknowledge contribution (§3.31) because mathematicians' work powers surveillance, weapons, finance and AI, and honesty about who or what did the work is part of responsible practice. Added in the 2026-12-02 rules retrofit.",
 "Open to structural explanations of the gender gap, to open access and to understanding-first teaching.",
 "Closed to the view that mathematics is neutral and its makers bear no responsibility.",
 55,D2,{29:"-20,70",31:"-30,80",35:"-50,80",36:"70,-20",37:"90,-60",32:"60,20"})
nb("thr-imu","The IMU Prize Committee Officer",
 "Institutional archetype. An officer of the International Mathematical Union (IMU), which awards the Fields Medal at each International Congress of Mathematicians. Organisation claims are labelled as such.",
 "The Fields Medal was meant to honour work done and promise to come; the age rule is how it keeps that promise.",
 "International Mathematical Union, Fields Medal page (organisation claim).",
 "Holds Keep (§3.33) because the IMU's rule says 'A candidate's 40th birthday must not occur before January 1st of the year of the Congress' and the medal recognises 'outstanding mathematical achievement for existing work and for the promise of future achievement' (organisation claims). Leans Young peak only weakly (§3.27): the rule is about promise, not a claim that ability fades.",
 "Open to diversity of fields, to collaboration and to expert judgement of proofs.",
 "Closed to dropping the age rule for a medal designed around future promise.",
 60,D2,{20:"60,30,50",27:"40,40",33:"85,-30",26:"30,50",36:"50,20"})
nb("thr-clay","The Clay Institute Prize Officer",
 "Institutional archetype. An officer of the Clay Mathematics Institute (CMI), which offers the Millennium Prizes and sets the rules a claimed solution must meet. Organisation claims are labelled as such.",
 "A claimed proof is not a proof until it has been published, scrutinised and accepted.",
 "Clay Mathematics Institute, Millennium Prize rules (organisation claim).",
 "Holds Refereed publication (§3.20) and Proof only (§3.18) because CMI will not consider a solution until 'the proposed solution must be published in a Qualifying Outlet', 'at least two years must have passed since publication' and it 'must have received general acceptance in the global mathematics community' (organisation claims); numerical evidence, however vast, wins no prize. Leans Traditional journals (§3.32).",
 "Open to formal verification as extra assurance and to expert understanding.",
 "Closed to accepting proofs on announcement, on preprint alone, or on computer evidence without proof.",
 55,D2,{3:"30,50",17:"40,40",18:"-20,80",19:"70,20",20:"50,40,85",21:"60,30",31:"30,50",32:"30,60"})
nb("thr-curriculum","The National Curriculum Official",
 "Institutional archetype. A schools official working to England's national curriculum for mathematics (Department for Education). Organisation claims are labelled as such.",
 "Fluency first, then reasoning and problem solving built on it — and calculators only once the arithmetic is secure.",
 "Department for Education, National curriculum in England: mathematics programmes of study (organisation claim).",
 "Holds Restrict (§3.40) because the curriculum says 'Calculators should not be used as a substitute for good written and mental arithmetic' and should 'only be introduced near the end of key stage 2'; holds Fluency first (§3.39) because its first aim is that pupils 'become fluent in the fundamentals of mathematics' (organisation claims). Leans Developed talent and Teaching and culture (§3.38, §3.42).",
 "Open to reasoning and proof once fluency is built, and to concrete examples.",
 "Closed to early calculator use and to the idea that mathematical ability is fixed.",
 55,D2,{25:"30,60",38:"-30,70",39:"40,80",40:"-30,80",41:"60,30",42:"70,-20"})
nb("thr-researcher","The Working Research Mathematician",
 "A mid-career research mathematician in William Thurston's line, for whom proof is a vehicle for human understanding and careers do not peak at 30.",
 "What we are producing is human understanding; a proof nobody understands has not done its job.",
 "Thurston, 'On proof and progress in mathematics' (*Bulletin of the AMS*, 1994).",
 "Holds Understanding required (§3.29), Autonomous (§3.13) and Lifelong (§3.27) because working mathematicians rarely touch foundations, value understanding over certification, and keep producing late. Leans Drop the Fields age limit (§3.33) and Tools, not authors (§3.31). Added in the 2026-12-02 rules retrofit.",
 "Open to collaboration, to computer help and to expert understanding as the test of acceptance.",
 "Closed to verified-but-unexplained proofs as the goal, and to the young-genius myth.",
 55,D2,{13:"-20,80",15:"30,70",20:"70,30,40",26:"30,60",27:"-40,80",29:"-30,85",31:"60,40",33:"-20,70",23:"60,20"})

KEEP={"thr-platonist":{1,3,11},"thr-formalist":{15,19,39},"thr-constructivist":{4,9,10},"thr-structuralist":{8,24,25},
      "thr-formalizer":{17,20,21},"thr-problem-solver":{24,26,41},"thr-aesthete":{7,22,23},"thr-pragmatist":{2,5,34},
      "thr-finitist":{4,12,14},"thr-educator":{36,38,42},"thr-ai-optimist":{16,28,30}}
SET=[]
_retro(KEEP,SET)
