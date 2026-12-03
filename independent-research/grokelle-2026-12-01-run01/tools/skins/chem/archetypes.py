# Archetypes: id -> (name, about, aboutMe, research blurb dict, ratings string)
# ratings: 42 entries "a,b[,c,d]|openness" in topic order (advocacy per pole, -100..100; openness 0..100)
A = {}
def a(i,name,about,me,who,why,open_,closed,r):
    v=[x.strip() for x in r.split(";") if x.strip()]
    A[i]=dict(name=name,about=about,me=me,who=who,why=why,open=open_,closed=closed,r=v)
a("chm-reductionist","The Quantum Reductionist",
 "A theoretical and computational chemist who sees chemistry as quantum physics applied to molecules.",
 "Give me the Hamiltonian and enough computing power, and I will give you the chemistry.",
 "Theoretical/computational chemistry in the Dirac tradition.",
 "Holds Reducible and Computation first because ab initio success (§3.1, §3.9) shows physics underwrites chemical fact; treats bonds and shapes as models (§3.2, §3.3).",
 "Open to data-driven claims on reproducibility and open data, and to energy arguments framed quantitatively.",
 "Closed to the autonomy of chemical concepts and to 'natural is different' arguments, which it sees as unphysical.",
 "85,-60|35;-30,70|60;-40,60|55;70,-30|50;50,-20|60;20,75,-20|45;85,-50|40;80,30,-10|50;85,-40|40;70,-20|60;40,-10|65;75,-30|60;30,70|60;75,-20,40|55;-20,60|55;-10,70|60;50,-10|60;20,40,50|60;-10,50|60;30,40|60;50,-20|60;30,20|50;-10,60|55;20,50,40|55;30,50,30|55;40,-10|60;-20,70|60;40,40|60;50,20|55;70,30,30|60;50,10|60;30,30|60;50,20|60;30,50|60;50,-20|55;40,30|50;30,40|55;30,40|60;70,20,30,-20|55;-10,40|55;75,-10|50;40,30|55")
a("chm-synthesist","The Bench Synthesist",
 "An organic chemist in the total-synthesis tradition, for whom making complex molecules is the heart of chemistry.",
 "Chemistry is what happens in my flask; the molecule is the argument.",
 "The synthetic organic tradition (Woodward, Corey and successors).",
 "Holds Autonomous and Art of making because synthesis creates its objects and reasons in chemical concepts (§3.1, §3.6); holds Total synthesis essential and Elegance matters (§3.15, §3.20).",
 "Open to bonding pluralism, to serendipity, and to industry partnership that values synthetic skill.",
 "Closed to computation-first and AI hype, and to treating synthesis as a commodity.",
 "-40,80|40;70,-10|45;75,-20|45;40,30|55;20,30|60;40,-30,85|40;80,-30|45;-10,70,60|50;-50,85|40;-10,60|40;30,30|55;20,50|45;70,10|50;30,40,60|60;90,-60|30;85,20|40;-20,80|45;20,70,30|55;50,20|55;90,-60|35;40,10|60;10,40|50;-10,60|50;-10,60,30|50;-10,60,30|55;-20,60|45;50,20|50;10,75|40;70,-20|40;30,20,30|60;20,30|60;30,20|60;40,20|60;40,30|60;20,20|60;60,20|50;20,50|50;60,10|50;-10,-10,70,-20|45;50,10|55;85,-20|40;10,60|50")
a("chm-green","The Green Chemist",
 "A chemist committed to Anastas and Warner's twelve principles: prevent waste, design safer chemicals, use renewable feedstocks.",
 "The best waste is the waste you never make.",
 "The green chemistry movement (Anastas & Warner 1998).",
 "Holds Function first, Earth-abundant metals, Mandatory metrics and Producer proves safety because waste and hazard should be designed out (§3.16, §3.19, §3.22, §3.26).",
 "Open to enzymes and electrochemistry, to feedstock switching, and to open data that exposes waste.",
 "Closed to the neutral-toolmaker view and to precious-metal dependence.",
 "-10,50|60;20,40|65;20,20|65;10,50|65;0,40|70;60,-10,50|60;30,60|55;30,60,20|60;30,50|60;50,20|65;40,10|65;70,-20|60;60,30|60;10,10,60|65;-10,50|55;-30,90|45;60,20|60;85,30,75|50;-40,90|40;50,40|60;-10,50|60;80,-50|40;60,30|50;40,10,70|50;50,60,70|50;85,-50|35;-30,80|45;60,40|55;-10,70|50;80,30,70|50;50,30|55;50,20|55;50,60|50;-10,85|45;-20,50|50;40,40|55;85,-60|35;20,60|55;70,20,40,-30|55;-10,60|55;-10,75|50;75,-30|45")
a("chm-process","The Industrial Process Chemist",
 "A chemist who scales reactions to tonnes in plants, judged by cost, yield, safety and reliability.",
 "If it does not work at a thousand litres, it does not work.",
 "Industrial and process chemistry.",
 "Holds Function first, Utility only and Risk-based regulation because plants live on cost and real exposure (§3.16, §3.20, §3.23); favours strong patents and industry partnership (§3.38, §3.40).",
 "Open to green metrics framed as cost savings, carbon capture, and clean ammonia.",
 "Closed to class-wide bans, production caps and the 'worry is a signal' view.",
 "30,30|60;10,30|65;20,10|70;10,60|65;0,30|70;50,40,20|60;85,-60|40;20,70,30|60;40,40|60;50,20|60;20,50|55;-20,70|45;30,70|55;10,10,70|65;-20,60|55;-40,95|35;60,30|55;50,80,40|55;30,60|55;-10,85|40;-30,60|50;-50,80|35;-60,90|30;-50,85,30|35;-60,80,40|35;-20,70|40;50,30|50;85,-10|40;80,-30|35;40,70,50|50;40,40|55;40,30|55;80,-30|40;75,30|45;30,10|55;20,50|50;20,70|45;90,-40|35;10,10,40,30|55;85,-50|35;30,70|55;20,40|50")
a("chm-philosopher","The Philosopher of Chemistry",
 "A pluralist and emergentist who studies chemistry's concepts and argues they are not reducible to physics.",
 "Chemistry is not physics in disguise; its concepts earn their keep.",
 "Philosophy of chemistry (e.g. Scerri, Hoffmann, Woolley).",
 "Holds Autonomous, Model, Context-dependent shape and Pragmatic kinds because chemical concepts are irreducible and purpose-relative (§3.1–§3.4); holds Toolbox and Mechanism needed (§3.13, §3.14).",
 "Highly open across practical and policy topics; listens to all bonding pictures.",
 "Closed to strict reductionism and to utility-only views of beauty.",
 "-60,85|50;20,60|70;-10,70|65;-10,75|65;30,50|70;70,-50,50|55;30,40|65;30,40,40|70;20,40|65;20,40|65;30,30|70;50,20|65;75,-10|55;-10,-10,90|60;50,20|65;50,40|65;20,40|65;30,30,30|70;10,20|70;85,-60|50;50,10|65;40,20|65;30,40|65;30,30,30|65;30,30,30|65;30,20|65;10,40|65;20,40|65;-20,70|55;30,20,30|70;20,20|70;20,20|70;20,30|70;20,30|70;20,30|65;40,40|60;70,-40|55;20,50|65;70,10,30,-30|60;10,40|65;40,50|65;50,20|60")
a("chm-precaution","The Precautionary Regulator",
 "An environmental-health advocate and regulator who puts the burden of proof on producers and acts early on hazards.",
 "We should not have to count the bodies before we act.",
 "Environmental health and precautionary regulation (Rio Declaration Principle 15; REACH).",
 "Holds Producer proves safety, Hazard-based, Class-wide PFAS restriction and Legitimate signal because harms like CFCs and PFAS appeared long after release (§3.22–§3.24, §3.29).",
 "Open on foundational and laboratory-method topics; receptive to essential-use compromises.",
 "Closed to regulator-proves-harm, industry funding and carbon-capture-led plans.",
 "10,10|70;0,20|80;0,10|80;10,40|70;0,20|80;40,0,10|70;-30,85|35;10,50,10|65;30,50|55;20,50|55;70,-20|50;90,-60|35;50,40|60;0,0,40|80;-10,30|65;-20,80|50;30,20|65;60,30,40|60;-30,70|50;0,50|70;-20,60|60;95,-80|25;90,-40|30;90,-30,40|30;85,40,40|40;85,-60|35;-40,85|40;85,-30|35;-60,90|30;70,-30,50|40;30,40|55;-10,60|45;30,70|50;-30,80|45;-20,80|35;-10,70|45;85,-60|30;-30,85|30;80,10,30,-40|50;-20,60|50;-10,60|55;85,-40|35")
a("chm-autolab","The Automation Builder",
 "A chemist building self-driving labs and machine-learning models, convinced data and robots will remake chemistry.",
 "Let the robot run the experiments; let the model choose the next one.",
 "Lab automation and chemical machine learning.",
 "Holds Transformative, Mandatory open data, Prediction suffices and Modular synthesis because automation needs structured data and modular steps (§3.10, §3.12, §3.13, §3.17).",
 "Open on catalysis, energy and teaching topics; receptive to reductionist arguments.",
 "Closed to AI-skeptic claims and to subscription publishing that locks data away.",
 "75,-30|50;-10,60|65;-10,40|65;20,60|60;10,50|65;30,60,10|55;80,-30|50;70,40,-30|50;80,-30|45;95,-70|30;70,-20|50;95,-50|30;-20,90|40;30,0,60|60;-40,75|40;-10,85|45;85,-30|40;40,50,60|60;10,50|60;-10,70|55;20,30|60;30,40|55;10,60|55;20,50,30|55;20,50,40|55;60,10|55;-30,85|40;70,0|55;50,20|55;60,30,40|60;40,30|60;50,20|60;50,30|60;40,50|60;60,-10|55;75,-20|40;20,60|50;75,-10|45;85,20,-20,-40|45;-10,60|50;50,40|55;40,30|55")
a("chm-educator","The Chemistry Educator",
 "A teacher and public communicator who wants chemistry understood, enjoyed and trusted.",
 "Everything is chemistry; my job is to help people see it.",
 "Chemical education and public engagement.",
 "Holds Central science, Context first and Advocate because chemistry's relevance must be shown (§3.6, §3.41, §3.42); leans Misplaced fear but respects concern (§3.29).",
 "Broadly open; moderate on most policy topics and receptive to every bonding picture.",
 "Closed to principles-only teaching and to the applied-physics self-image.",
 "0,50|70;40,40|70;50,20|70;30,40|70;30,60|70;90,-20,30|50;70,-10|50;30,60,40|65;20,70|60;30,40|65;30,40|65;50,20|65;80,-10|50;50,40,50|60;40,30|65;40,40|65;50,20|65;40,40,40|70;20,40|70;80,-20|55;60,0|60;40,30|60;20,40|60;30,40,30|60;40,40,30|60;40,20|60;10,40|65;70,10|55;70,30|60;40,20,30|65;30,30|65;30,30|65;40,30|65;30,40|65;30,30|60;50,30|60;60,10|60;20,50|60;60,10,40,-20|60;10,40|60;30,85|40;60,20|60")
a("chm-openscience","The Open-Science Reformer",
 "A researcher campaigning for reproducibility, open data and open access in chemistry.",
 "If I cannot see your data, I cannot trust your result.",
 "The open-science and research-integrity movement.",
 "Holds Real crisis, Mandatory open data and Open, society-run publishing because hidden data and paywalls undermine trust (§3.11, §3.12, §3.39); holds Limited patents (§3.40).",
 "Open on foundations, catalysis and energy topics.",
 "Closed to commercial subscription publishing, editorial discretion on data, and strong patents.",
 "20,30|65;10,40|70;10,20|70;10,40|70;0,40|70;50,10,20|65;50,30|60;30,70,20|60;40,40|60;60,20|60;90,-60|35;95,-80|25;40,60|60;10,10,50|70;10,40|65;20,50|65;60,20|60;40,40,40|70;10,40|70;20,40|70;20,30|65;60,-10|55;40,30|60;50,30,40|55;40,40,30|60;70,-20|50;-10,60|60;60,20|60;20,50|60;40,20,30|65;30,30|65;30,30|65;30,40|65;20,50|65;50,-10|60;70,-10|50;60,-10|55;-10,75|45;95,10,10,-85|25;-40,85|40;40,50|65;60,20|55")
a("chm-medchem","The Medicinal Chemist",
 "A drug-discovery chemist in industry who designs molecules for biological function under clinical and commercial pressure.",
 "A molecule is only as good as what it does in a patient.",
 "Pharmaceutical medicinal chemistry.",
 "Holds Function first, Modular synthesis, Strong patents and Risk-based regulation because drug discovery is costly and failure-prone (§3.16, §3.17, §3.23, §3.40); keeps animal testing for now (§3.27).",
 "Open on foundational, energy and catalysis topics.",
 "Closed to limited patents and to hazard-based class bans that remove useful chemistry.",
 "20,50|60;40,40|65;70,10|55;20,50|65;0,30|70;50,20,50|60;85,-40|40;30,50,60|60;60,40|55;70,-10|55;50,10|60;30,40|55;30,70|55;20,10,60|65;30,50|60;-20,90|40;80,10|50;60,70,50|60;40,40|60;30,50|60;-10,50|60;40,30|55;-30,80|40;-20,60,50|45;0,40,30|65;20,40|55;70,30|45;70,20|55;70,10|45;30,30,30|65;20,20|70;20,20|70;30,20|70;30,30|70;20,20|65;30,60|45;40,50|55;85,-20|40;20,30,30,30|60;90,-50|30;60,40|60;30,40|55")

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
    a(i,name,about,me,who,why,open_,closed,";".join(r))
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

D2={2:"20,20",3:"20,20,20",4:"20,20,20,20"}
nb("chm-realist","The Structural Realist",
 "A structural chemist and crystallographer who takes measured electron density, bond lengths and the periodic law as discoveries about nature, not conventions.",
 "I have watched the electron density pile up between two atoms; the bond is there whether we name it or not.",
 "Structural chemistry, crystallography and realist philosophy of chemistry (Bader's atoms-in-molecules programme; Scerri, *The Periodic Table: Its Story and Its Significance*, 2007, 2nd ed. 2019, on an optimal periodic table).",
 "Holds Real, Essence and One table because measured density (§3.2), atomic number (§3.4) and the periodic law (§3.5) give chemistry facts with right answers; added in the 2026-12-02 rules retrofit to hold the realist poles of the foundations category, which no original archetype held centrally.",
 "Open to reductionist arguments framed as measurement, to experiment-first discovery and to valence-bond pictures that match measured densities.",
 "Closed to the view that bonds and kinds are fictions, and to 'many tables' pluralism.",
 50,D2,{1:"60,30",2:"85,-30",3:"65,30",4:"80,-20",5:"80,-40",8:"20,70,10",9:"30,60",11:"20,60",13:"70,10",14:"40,60,30",20:"50,20",21:"60,-10"})
nb("chm-iupac","The IUPAC Terminology Officer",
 "Institutional archetype. An officer of the International Union of Pure and Applied Chemistry (IUPAC), which sets chemical nomenclature and terminology and, with IUPAP, rules on claims to new elements. Organisation claims are labelled as such.",
 "Chemistry needs one shared language, and someone has to check the claims before an element gets a name.",
 "IUPAC (organisation claim): 'IUPAC announces the verification of the discoveries of four new chemical elements: The 7th period of the periodic table of elements is complete.' (IUPAC, 30 Dec 2015).",
 "Holds Pursue (§3.21) because its own joint working party verified elements 113, 115, 117 and 118 and says they 'complete the 7th row of the periodic table of the elements' (organisation claim); leans One table and Essence because a standards body publishes one reference table and defines elements by atomic number (§3.4, §3.5); endorsed the OPCW's Hague Ethical Guidelines (organisation claim reported by the OPCW), so leans Answerable (§3.37).",
 "Open on bonding pictures, teaching and society-run open publishing.",
 "Closed to treating new-element claims or names as settled before independent verification.",
 60,D2,{4:"60,30",5:"60,40",14:"30,20,60",21:"85,-30",36:"40,55",37:"70,-20",39:"60,30,40,10",41:"50,40"})
nb("chm-echa","The REACH Agency Official",
 "Institutional archetype. An official working under the EU REACH Regulation (EC) No 1907/2006 and its agency, ECHA, which puts the duty to show safety on those who make and sell substances. Organisation and legal-text claims are labelled as such.",
 "No data, no market: if you make it or sell it, you show it is safe.",
 "REACH Regulation (EC) No 1907/2006, Article 1(3) and Article 25(1), text as published on legislation.gov.uk (legal text).",
 "Holds Producer proves safety (§3.22) because REACH Article 1(3) says 'it is for manufacturers, importers and downstream users to ensure' their substances 'do not adversely affect human health or the environment' and is 'underpinned by the precautionary principle' (legal text); holds Replace (§3.27) because Article 25(1) says testing on vertebrate animals 'shall be undertaken only as a last resort' (legal text).",
 "Open to risk evidence alongside hazard classes, to grouping substances, and to open data requirements.",
 "Closed to the regulator carrying the burden of proving harm, and to routine animal testing where alternatives exist.",
 50,D2,{7:"70,10",12:"60,30",22:"90,-60",23:"65,55",24:"70,40,40",26:"50,30",27:"-40,80",29:"60,40",38:"30,50"})
nb("chm-opcw","The OPCW Ethics Officer",
 "Institutional archetype. An officer of the Organisation for the Prohibition of Chemical Weapons (OPCW), which implements the Chemical Weapons Convention and promotes The Hague Ethical Guidelines for chemistry practitioners. Organisation claims are labelled as such.",
 "Chemistry for peace only: share the science widely, and keep the weapons out of reach.",
 "The Hague Ethical Guidelines (OPCW web page) and Chemical Weapons Convention Article XI (organisation and treaty text).",
 "Holds Answerable (§3.37) because the Guidelines say 'Achievements in the field of chemistry should be used to benefit humankind and protect the environment' and that practitioners 'should report any misuse' (organisation claim); holds Restrict (§3.36) for weapon-relevant details because practitioners 'should be aware of the multiple uses of chemicals' and 'work to prevent any misuse', while still leaning Publish because Article XI commits states to 'the fullest possible exchange' of chemical information for peaceful purposes (treaty text).",
 "Open to industry partnership on safety and security culture, to rules-based lab safety, and to chemists speaking on policy.",
 "Closed to the view that knowledge is neutral and its makers bear no responsibility.",
 55,D2,{28:"70,30",36:"50,80",37:"90,-60",38:"50,30",39:"50,30,30,10",41:"30,50",42:"60,30"})
nb("chm-electro","The Electrochemical Energy Engineer",
 "An electrochemist and chemical engineer building electrolysers, electrified reactors and green-ammonia plants.",
 "Cheap clean electrons are the new feedstock; chemistry should plug into the grid.",
 "Electrochemical engineering and power-to-X research.",
 "Holds Electrify, Central and Clean ammonia because falling renewable costs make electrons and hydrogen the route to decarbonise heat, feedstocks and fertiliser (§3.30, §3.31, §3.33); leans Meaningful on CO2 use through electrochemical reduction (§3.32).",
 "Open to abundant-metal catalysts, to recycling and new battery chemistries, and to automation.",
 "Closed to capture-led plans that lock in fossil plants, and to 'use less' as the main answer.",
 55,D2,{10:"60,30",18:"30,40,75",19:"20,70",30:"85,-20,40",31:"85,30",32:"65,30",33:"85,40",34:"50,60",35:"50,20"})
nb("chm-sufficiency","The Sufficiency Campaigner",
 "An environmental scientist at a campaign group who argues that making and burning less beats technical fixes.",
 "The cleanest tonne of plastic, fertiliser or CO2 is the one we never produce.",
 "Environmental campaigning and sufficiency (degrowth-leaning) policy research.",
 "Holds Cap production, Marginal and Leave it alone because recycling, CO2 use and geoengineering can delay cuts in production and emissions (§3.25, §3.32, §3.35); leans Niche for hydrogen and Use less for nitrogen (§3.31, §3.33).",
 "Open to precaution, to recycling and substitution in batteries, and to chemists speaking out.",
 "Closed to capture-led decarbonisation, to industry money in research and to the neutral-toolmaker view.",
 40,D2,{7:"30,40",22:"70,-40",25:"85,40,30",29:"-30,70",30:"40,-50,50",31:"-20,70",32:"-30,85",33:"20,75",34:"-40,75",35:"-40,85",37:"70,-30",38:"-30,70",42:"70,-20"})
nb("chm-minerals","The Battery-Minerals Engineer",
 "A mining and metallurgical engineer who supplies lithium, nickel, cobalt and platinum-group metals to industry.",
 "You cannot recycle a battery that was never built; first we need the metal.",
 "Mining, extractive metallurgy and critical-minerals supply.",
 "Holds Mine more (§3.34) because demand outruns any recycling stream for decades; leans Precious metals because platinum-group catalysts already work at scale (§3.19), and Risk-based regulation (§3.23).",
 "Open to electrification and clean ammonia, to better recycling and to industry partnership.",
 "Closed to production caps and to hazard-based class bans.",
 50,D2,{19:"60,40",22:"-20,50",23:"10,70",25:"-30,60,30",30:"70,30,20",31:"50,40",33:"60,30",34:"85,40",38:"70,20"})

KEEP={"chm-reductionist":{1,8,9},"chm-synthesist":{6,15,20},"chm-green":{18,19,26},"chm-process":{16,28,38},
      "chm-philosopher":{1,3,14},"chm-precaution":{22,24,29},"chm-autolab":{10,13,17},"chm-educator":{6,41,42},
      "chm-openscience":{11,12,39},"chm-medchem":{7,23,40}}
SET=[("chm-philosopher",3,1,70,85,"Its profile names Context-dependent shape (§3.3) as a defining holding; 70 understated it."),
     ("chm-educator",42,0,60,80,"Its profile names Advocate (§3.42) as a defining holding; 60 understated it.")]
_retro(KEEP,SET)
