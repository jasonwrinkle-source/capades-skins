# Experi archetypes. ratings: 42 entries "a,b[,c]|openness" in topic order (see topics.py).
A = {}
def a(i,name,about,me,why,open_,closed,r):
    A[i]=dict(name=name,about=about,me=me,why=why,open=open_,closed=closed,r=[x.strip() for x in r.split(";") if x.strip()])
a("exp-collider","The Collider Experimentalist",
 "A member of a thousand-person LHC collaboration who builds detectors, runs blinded analyses and wants the next big machine.",
 "Five sigma, two experiments, then we talk.",
 "Holds Fixed 5σ, Mandatory blinding, Frequentist statistics, Internal review is enough, Circular collider, Big machines, Good collaboration careers and Resolved g-2 because the collider culture of discipline and scale has delivered (§3.1–§3.3, §3.10, §3.16–§3.17, §3.28, §3.39).",
 "Receptive to open data and machine learning.",
 "Closed to tabletop-only strategies and external-referee scepticism of collaborations.",
 "85,-60|35;85,-40|40;70,20,40|55;-10,70|50;60,20|60;70,30|55;50,50|60;-40,50|60;40,30|60;30,60|55;30,50|60;-10,50|60;40,40|60;-10,50|60;-10,60|55;85,10,30|40;-30,85|35;30,30|65;30,20|65;40,60|55;20,60|55;-10,60|55;50,30|60;75,20|50;-10,60|55;50,30|60;60,20|60;85,-40|35;20,50|60;20,50|60;20,40|60;40,50|55;50,30|60;50,30|60;70,10|55;60,20|60;30,60|55;50,30|60;80,-30|40;50,20|60;30,50|60;70,-10|55")
a("exp-precision","The Tabletop Precision Physicist",
 "An atomic and molecular physicist who probes new physics with electric-dipole-moment searches, clocks and small, fast-moving teams.",
 "A ten-person lab can see past the LHC — indirectly.",
 "Holds Tabletop precision, Diversify dark-matter searches, Blue-sky R&D, Transformative quantum sensors, Credit for instrument builders, Skills-based teaching labs and Merit access because precision measurement is the cheapest window on new physics (§3.13, §3.17, §3.20–§3.21, §3.35–§3.36, §3.38).",
 "Receptive to quantum-gravity lab tests and null results.",
 "Closed to the idea that only big machines matter.",
 "60,20|55;70,10|50;50,30,40|60;20,60|55;80,-30|45;85,-40|40;40,60|55;-10,40|60;30,30|65;30,40|60;40,60|55;-10,40|60;-30,80|40;70,-20|50;60,10|55;30,20,40|60;90,-50|30;30,40|60;30,30|65;80,-20|45;85,-30|40;30,30|60;60,20|60;30,50|60;-20,60|55;40,40|60;40,40|60;-10,50|60;20,40|60;30,30|60;20,40|60;50,30|60;50,20|60;-20,60|55;80,-20|45;85,-40|40;50,30|60;85,-30|40;-40,75|45;40,30|60;30,50|60;60,20|55")
a("exp-galaxy","The Galaxy Dynamicist",
 "An observational astronomer who studies galaxy rotation and wide binaries and takes modified gravity seriously as an empirical possibility.",
 "The data keep telling us about acceleration, not about halos.",
 "Holds MOND signal in wide binaries, Signal-first anomalies, Exploratory searches, New physics in the neutron lifetime, Diversify, Regulate satellites and Open data because surprising regularities deserve to be read as signals (§3.4, §3.7–§3.8, §3.11, §3.13, §3.19, §3.23). Considers the Quanta skin's unheld *Modified gravity* pole from the observational side.",
 "Receptive to citizen science and judgement-based blinding.",
 "Closed to dark-matter-only search strategies and to restricted data.",
 "40,40|60;30,60|55;30,60,30|55;70,-20|50;60,20|60;70,20|55;-20,80|45;90,-60|30;30,40|60;30,40|60;60,30|55;20,40|60;-50,75|40;30,40|60;30,30|60;10,10,20|65;50,30|60;30,30|65;60,20|60;70,10|55;40,30|60;20,30|65;85,-50|35;40,40|60;60,20|55;-20,70|50;-10,60|55;10,60|55;10,40|65;20,40|65;10,40|65;50,20|60;40,30|60;-10,40|60;70,10|55;50,30|60;50,30|60;50,30|60;-20,50|60;40,30|60;60,30|55;40,40|60")
a("exp-ladder","The Distance-Ladder Sceptic",
 "An observational cosmologist who calibrates distances with independent methods and suspects the Hubble tension is a systematics problem.",
 "Every rung of the ladder hides a systematic until you prove otherwise.",
 "Holds Systematics-first anomalies, Ladder systematics remain, Systematic neutron lifetime, Mandatory blinding, Required replication, Wait for peer review, Space-based detectors and Regulate satellites because precision cosmology lives or dies on calibration (§3.2, §3.4, §3.6, §3.9, §3.11, §3.18–§3.19, §3.25). Considers the Quanta skin's unheld *Systematics* pole.",
 "Receptive to open data and merit access.",
 "Closed to announcing results before review.",
 "70,-10|50;85,-40|35;40,50,40|60;-30,85|30;70,10|55;85,-50|35;30,60|55;-10,50|55;-50,85|30;20,50|60;10,70|50;-10,50|60;30,40|60;10,40|65;20,30|65;20,20,20|65;30,40|60;30,60|55;75,-10|45;50,40|60;30,40|60;20,30|65;70,10|55;20,60|55;-40,75|40;40,40|60;40,40|60;10,50|60;10,40|65;20,40|65;20,30|65;40,30|60;40,20|60;-10,40|60;75,-10|50;60,20|60;40,30|60;60,20|60;20,40|60;40,30|60;40,40|60;40,30|60")
a("exp-dm","The Dark Matter Hunter",
 "A direct-detection physicist who has spent a career building ever-larger, ever-quieter xenon detectors.",
 "Every null result tells us where it isn't — and the next detector will reach the fog.",
 "Holds Scale up, Theory-led searches, Valued null results, Mandatory blinding, Fixed 5σ and Newtonian wide binaries because a well-motivated hypothesis deserves a definitive test (§3.1–§3.2, §3.5, §3.7–§3.8, §3.13).",
 "Receptive to machine learning and big collaborations.",
 "Closed to modified-gravity readings of the data.",
 "80,-40|40;90,-50|30;60,30,40|55;30,50|55;85,-50|35;70,20|55;75,30|50;-60,70|40;30,30|65;30,40|60;40,40|60;10,40|60;80,20|45;20,40|60;20,30|65;30,20,30|65;20,60|55;30,30|65;30,20|65;50,50|60;60,30|55;10,30|65;40,40|60;60,30|55;-10,60|55;50,30|60;60,20|60;60,20|55;20,40|65;20,40|65;20,40|65;50,30|60;40,30|60;50,30|60;60,20|60;60,20|60;40,40|60;50,30|60;60,20|55;50,20|60;40,40|60;50,20|60")
a("exp-gw","The Gravitational-Wave Astronomer",
 "A member of the LIGO–Virgo–KAGRA community who lived through decades of construction before the first detection.",
 "We waited forty years for a chirp; patience is part of the method.",
 "Holds Ground-based detectors first, Accept overruns, Open data, Citizen science, Embrace ML and Credit for builders because gravitational-wave astronomy was built on patient investment and open alerts (§3.18, §3.23–§3.24, §3.34, §3.36, §3.41).",
 "Receptive to Bayesian methods and to space detectors.",
 "Closed to strict cost caps.",
 "70,10|55;60,30|55;40,70,40|50;20,50|60;60,20|60;60,40|55;40,60|55;-20,40|60;60,30|55;20,40|65;30,40|65;10,30|65;30,40|60;20,40|60;20,30|65;20,20,20|65;10,60|55;70,40|50;40,30|60;60,40|55;70,20|50;20,30|65;80,-30|40;70,20|50;30,50|55;50,30|60;60,20|60;70,10|55;20,40|65;20,40|65;10,50|60;50,30|60;50,30|60;60,20|55;60,20|60;70,10|55;40,40|60;50,30|60;60,20|55;50,20|60;80,-20|45;50,30|60")
a("exp-neutrino","The Neutrino Physicist",
 "A long-baseline and short-baseline neutrino experimentalist who has chased anomalies through several generations of detectors.",
 "Neutrinos have surprised us before; they'll do it again.",
 "Holds Required replication, Mandatory blinding, Sterile neutrinos alive in richer models, Wait for peer review and Fixed 5σ because neutrino anomalies have been both real (oscillations) and illusory, and only independent confirmation separates them (§3.1–§3.2, §3.6, §3.12, §3.25).",
 "Receptive to signal-first reading of anomalies and to machine learning.",
 "Closed to announcing before review.",
 "75,-20|45;85,-40|35;50,40,50|55;50,40|55;70,10|55;85,-40|35;50,50|60;-20,40|60;30,30|65;30,40|60;40,40|60;60,40|50;30,40|60;10,40|65;20,30|65;30,20,40|60;30,50|60;30,30|65;30,20|65;50,50|60;40,40|60;10,40|65;60,20|60;70,20|50;-20,65|50;50,30|60;50,30|60;60,20|55;20,40|65;20,40|65;20,30|65;50,30|60;40,30|60;60,20|55;60,20|60;60,20|60;50,30|60;50,30|60;50,30|60;50,20|60;30,40|60;50,30|60")
a("exp-quantum","The Quantum Foundations Experimentalist",
 "An optomechanics and matter-wave physicist pushing ever-larger objects into superposition to test collapse models and quantum gravity.",
 "Put a bigger cat in the box and see if the theory still holds.",
 "Holds Quantum gravity in the lab within reach, Collapse tests worthwhile, Tabletop precision, Blue-sky R&D, Transformative sensors and Keep collaborating across sanctions because foundations are now an experimental science (§3.14–§3.15, §3.17, §3.20–§3.21, §3.32).",
 "Receptive to exploratory searches and skills-based teaching.",
 "Closed to the view that collapse tests are a waste.",
 "60,20|55;60,20|55;30,50,50|60;50,40|55;70,10|55;80,-20|45;40,70|50;20,30|60;30,30|65;30,30|65;50,40|55;20,30|65;-10,60|55;90,-60|30;90,-60|30;10,10,30|65;85,-30|40;30,30|65;30,20|65;85,-20|40;85,-30|40;20,30|65;60,20|60;30,50|60;20,50|60;40,40|60;40,40|60;20,40|60;30,40|60;40,30|60;20,40|60;60,20|60;40,20|60;-10,50|60;70,10|55;70,20|55;50,30|60;70,20|55;-30,65|50;50,20|60;40,40|60;60,20|55")
a("exp-fusion","The Fusion Start-up Physicist",
 "A plasma physicist who left a national lab for a venture-backed fusion company racing to a pilot plant.",
 "Ignition is done; now it's engineering and speed.",
 "Holds Fusion soon, Private lead, Project-driven R&D, Announce when ready, Self-correcting science, Industry careers a success, Restricted data and Pragmatic statistics because commercial urgency rewards speed and focus (§3.3, §3.20, §3.23, §3.25–§3.26, §3.29–§3.30, §3.42).",
 "Receptive to military funding and host-priority access.",
 "Closed to the view that fusion is decades away.",
 "20,40|60;20,50|60;20,20,70|50;40,40|60;30,40|60;20,60|55;20,50|60;0,30|65;20,20|70;20,20|70;20,20|70;10,20|70;10,40|65;20,30|65;10,30|65;20,20,20|70;60,20|55;20,20|70;-20,70|50;-10,80|45;50,30|60;40,30|60;-30,70|45;85,-20|40;80,-30|40;70,-10|50;60,10|55;40,30|60;90,-70|25;90,-60|25;60,-10|55;30,40|60;30,60|55;70,-20|50;20,60|55;60,20|60;70,10|55;60,20|60;-20,60|55;10,60|55;10,60|55;90,-50|35")
a("exp-statistician","The Collaboration Statistician",
 "A physicist-statistician who chairs a collaboration's statistics committee and worries about look-elsewhere effects and black boxes.",
 "Show me the prior, the coverage and the look-elsewhere correction.",
 "Holds Bayesian statistics, Flexible discovery bar, Mandatory blinding, Systematics first, Caution on ML, Wait for peer review, Reform of misconduct handling, Reproducibility concern and Fusion distant because the numbers must survive hostile scrutiny (§3.1–§3.4, §3.24–§3.27, §3.29).",
 "Receptive to external review and open data.",
 "Closed to announcing results early.",
 "50,60|55;90,-60|30;30,85,40|40;-20,80|40;85,-40|40;80,-20|45;40,50|60;-10,40|60;20,50|60;20,60|55;20,65|50;0,60|55;30,40|60;10,60|55;30,30|65;20,20,20|70;40,40|60;20,20|70;30,20|65;50,40|60;40,40|60;20,20|70;85,-50|35;20,80|40;-40,80|35;-10,75|45;-20,70|45;20,60|55;0,65|50;20,40|65;10,40|65;50,30|60;40,30|60;-10,50|60;70,10|55;60,20|60;50,30|60;70,20|55;40,40|60;60,20|60;40,40|60;50,30|60")
a("exp-facility","The User-Facility Director",
 "An institutional archetype: director of a national synchrotron and neutron user facility serving thousands of external scientists a year.",
 "Our job is beam time for the best proposals, delivered on budget and on carbon targets.",
 "Holds Merit access, Carbon footprint a priority, Formal codes of conduct, Credit for builders, Open data, Suspend ties under sanctions, Cost caps, Public fusion and Plasma acceleration for compact sources because a facility answers to its users, funders and host country (§3.22–§3.23, §3.30, §3.32–§3.36, §3.40).",
 "Receptive to most science positions; leaves physics questions to users.",
 "Closed to host-priority access and to treating footprint as secondary.",
 "60,20|60;50,30|60;30,30,50|60;10,50|60;50,30|60;60,30|60;40,60|55;0,30|70;20,20|70;20,30|70;30,30|65;10,30|70;20,50|60;30,30|65;20,30|65;40,20,30|60;20,70|50;30,30|65;50,30|60;30,70|50;60,30|55;60,40|55;75,10|50;60,30|55;20,50|60;40,40|60;50,30|60;50,30|60;30,40|60;30,60|55;40,40|60;30,70|45;80,-10|45;40,60|50;90,-40|30;85,-20|40;50,30|60;40,30|60;50,30|60;85,-20|40;70,20|55;60,20|55")
a("exp-editor","The Journal Editor",
 "An institutional archetype: the chief editor of a leading physics journal, responsible for peer review, retractions and publication policy.",
 "Peer review is slow because it is supposed to be careful.",
 "Holds Wait for peer review, External referees essential, Valued null results, Required replication, Open data, Keep collaborating across sanctions, Formal codes and Papers as the measure because a journal's job is a trustworthy, independent record (§3.5–§3.6, §3.23, §3.25–§3.26, §3.28, §3.32, §3.36, §3.40).",
 "Receptive to reform of misconduct procedures.",
 "Closed to press-conference announcements and to internal review alone.",
 "70,30|55;60,30|55;40,40,50|60;-10,70|45;85,-30|40;85,-30|40;40,40|60;0,40|60;30,30|65;20,40|60;20,50|60;10,40|60;30,30|65;20,30|65;20,30|65;20,20,20|70;40,40|60;30,30|65;40,20|60;40,40|60;40,40|60;20,30|65;85,-40|35;30,60|55;-60,90|25;30,65|50;40,50|55;-40,85|30;10,50|60;20,40|65;30,40|60;80,-30|40;40,30|60;-10,50|60;60,20|60;40,60|55;50,30|60;50,30|60;30,40|60;70,20|55;50,30|60;40,30|60")
a("exp-early","The Early-Career Experimentalist",
 "A third-year postdoc in a large collaboration, weighing a faculty search against an industry offer.",
 "I love the physics; I'm less sure about the next five years of contracts.",
 "Holds Reform postdocs, Collaboration careers risky, Formal codes, Embrace ML, Open data, Credit for builders, Muon collider, Avoid military funding and Leaving academia is a loss because early-career researchers bear the costs of the system (§3.16, §3.23–§3.24, §3.31, §3.36–§3.37, §3.39–§3.40, §3.42).",
 "Receptive to skills-based teaching and citizen science.",
 "Closed to the claim that long postdocs are just training.",
 "60,30|60;60,30|60;40,40,60|60;40,40|60;75,-20|50;60,30|60;40,60|55;10,40|65;30,30|65;20,40|65;30,40|65;20,30|65;20,60|55;40,30|60;30,30|65;20,20,60|60;50,40|60;30,30|65;50,20|60;60,30|55;70,20|55;30,30|65;80,-20|45;85,-10|45;20,50|60;20,60|55;30,50|60;30,40|60;30,40|60;40,40|60;0,65|50;60,30|55;70,10|55;-10,50|60;75,-10|50;80,-10|45;90,-60|30;70,20|55;-40,85|35;80,-10|45;50,30|60;50,60|55")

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
nb("exp-smtheorist","The Standard-Model Theorist",
 "A precision theorist (lattice QCD and global fits) who works hand in hand with experiments and has watched most anomalies dissolve under better theory and data.",
 "Most anomalies are the Standard Model wearing a disguise; the job is to compute it well enough to tell.",
 "Precision Standard-Model theory: lattice QCD and global fits.",
 "Holds Resolved (§3.10) because lattice-QCD predictions of the muon's magnetic moment agree with experiment, and Ruled out (§3.12) because the single light sterile neutrino no longer fits the combined short-baseline data; leans Systematics first and Self-correcting (§3.4, §3.26). Added in the 2026-12-02 rules retrofit.",
 "Open to big machines, to open data and to Bayesian global fits.",
 "Closed to reading every tension as new physics before the theory error is understood.",
 55,D2,{3:"30,40,60",4:"-20,70",10:"-30,85",11:"30,60",12:"-30,80",24:"50,40",26:"60,30",27:"60,20",23:"60,20"})
nb("exp-datasteward","The Open-Data Steward",
 "A physicist who runs data preservation and open-data releases for a large experiment and argues that public money buys public data.",
 "The data outlive the collaboration; if they are not released and documented, they are lost.",
 "Data preservation and open data in physics.",
 "Holds Release (§3.23) because data released after a delay allow reuse, re-analysis and teaching long after a collaboration ends; leans Concern on reproducibility and Real research for citizen science (§3.27, §3.41). Added in the 2026-12-02 rules retrofit.",
 "Open to machine learning on public data, to external review and to citizen science.",
 "Closed to collaborations keeping publicly funded data closed indefinitely.",
 55,D2,{6:"70,20",23:"90,-50",24:"60,30",25:"40,60",27:"-20,65",28:"30,60",41:"70,20"})
nb("exp-industry","The Industry Physicist",
 "A physicist who left a postdoc for industry (sensors, semiconductors, defence-adjacent R&D) and sees that path as a success, not a loss.",
 "I still do physics every day; I just ship it.",
 "Industrial physics careers.",
 "Holds Embrace ML (§3.24), Acceptable military funding (§3.31) and leans Success on leaving academia (§3.42) because industry and defence fund large shares of applied physics and use machine learning routinely. Added in the 2026-12-02 rules retrofit.",
 "Open to project-driven R&D, to private fusion and to quantum sensors as transformative.",
 "Closed to treating industry careers as failure and to blanket refusal of defence funding.",
 55,D2,{20:"20,70",21:"70,30",24:"85,-20",29:"50,40",30:"60,40",31:"80,-20",37:"60,30",42:"75,-20"})
nb("exp-iaucps","The IAU Dark-Sky Officer",
 "Institutional archetype. An officer of the International Astronomical Union's Centre for the Protection of the Dark and Quiet Sky from Satellite Constellation Interference (IAU CPS). Organisation claims are labelled as such.",
 "The night sky is shared infrastructure for science and a heritage for everyone; it needs rules.",
 "IAU CPS home and About pages (organisation claim).",
 "Holds Regulate (§3.19) because the IAU says it 'is deeply concerned about the increasing number of launched and planned satellite constellations in mainly low Earth orbits' and that the CPS works to 'help mitigate the negative impact of satellite constellations on ground-based optical and radio astronomy observations' (organisation claims); leans Priority on facilities' carbon footprint and Formal codes (§3.33, §3.40).",
 "Open to industry cooperation on mitigation, to open data and to citizen science.",
 "Closed to leaving the sky to astronomers' software fixes alone.",
 60,D2,{19:"90,-30",23:"60,20",33:"60,30",40:"60,30",41:"60,30",32:"60,20"})
nb("exp-accelerator","The Accelerator Physicist",
 "An accelerator physicist working on plasma wakefield acceleration and the next generation of machines.",
 "Every frontier machine has cost more and taken longer than planned — and every one was worth it.",
 "Accelerator physics: plasma wakefield and advanced acceleration.",
 "Holds Plasma acceleration (§3.22) because wakefields reach gradients far beyond radio-frequency cavities, and Accept (§3.34) because overruns are the price of building what has never been built; leans Muon collider (§3.16). Added in the 2026-12-02 rules retrofit.",
 "Open to blue-sky detector and accelerator R&D, to big machines and to international collaboration.",
 "Closed to strict cost caps that cancel frontier machines midway.",
 55,D2,{16:"40,30,70",17:"-20,70",20:"70,30",22:"85,-20",34:"80,-20",32:"70,-20"})

KEEP={"exp-collider":{16,17,28},"exp-precision":{20,36,38},"exp-galaxy":{7,8},"exp-ladder":{4,9,11},"exp-dm":{1,5,13},
      "exp-gw":{18,41},"exp-neutrino":{2,6},"exp-quantum":{14,15,21},"exp-fusion":{29,30,42},"exp-statistician":{3,26,27},
      "exp-facility":{33,35,40},"exp-editor":{25,28,32},"exp-early":{37,39,40}}
SET=[("exp-ladder",11,1,70,80,"Its profile names Systematic neutron lifetime (§3.11) and its outlook is calibration first; 70 understated it."),
     ("exp-gw",18,0,70,80,"Its profile names Ground-based detectors first (§3.18) as a holding; 70 understated it."),
     ("exp-statistician",26,1,75,80,"Its profile names Reform of misconduct handling (§3.26) as a holding; 75 understated it."),
     ("exp-statistician",27,1,70,80,"Its profile names Reproducibility concern (§3.27) as a holding; 70 understated it.")]
_retro(KEEP,SET)
